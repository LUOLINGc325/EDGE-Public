# Sharp spectral-atom recovery and the cost of inferring boundary memory

Research manuscript, 4 December 2026.

## Abstract

We study how accurately a separated spectral atom can be inferred from noisy imaginary-frequency or imaginary-time observations. The mathematical object is a positive normalized spectrum with an isolated atom at zero. Exact finite-frequency laws, clustered precision transitions, specified tail priors and adaptive Gaussian precision budgets are developed with constructive estimators and matching positive-spectrum lower witnesses.

The compact-spectrum obstruction has a direct microscopic realization. Fix a positive temperature, a nonzero energy gap $\Delta$, a bandwidth $\Omega>\Delta$, and a uniform local interaction bound. There are connected nearest-neighbor free-fermion, or XX, chains with the same full one-particle and many-body energy spectra, hence the same thermodynamics, whose boundary zero-mode weights differ. Both weights lie in $[1/4,3/4]$, and both zero modes have uniform exponential localization. Any fixed finite number of exact polynomial spectral moments can also coincide. The hopping coefficients are not supplied to the estimator.

For the actual boundary Green function, the sharp logarithmic risk under a uniformly perturbed complete imaginary-time path is
$$
\log R_\tau(\delta)
=-\left(\frac{\kappa}{2}+o(1)\right)
\frac{\log(1/\delta)}{\log\log(1/\delta)},
\qquad
\kappa=\log\frac{\Omega+\Delta}{\Omega-\Delta}.
$$
With independent Gaussian point observations and arbitrary adaptive time selection, precision allocation and almost surely finite stopping under expected total precision $B$, the corresponding coefficient is $\kappa/4$ in $\log B/\log\log B$. Under the same base side information, real-time observations attain precision risk of order $B^{-1/2}$ when an additional evolution window of order $\log B/\Delta$ is available through classical random-time filtering. Precision and evolution time are separate resources. The real-time lower bound does not include an extra exact moment oracle.

The results are uniform over arbitrary finite chain lengths, not a small-noise asymptotic for one fixed chain. The target is boundary zero-mode residue, or time-averaged boundary memory. Its interpretation differs from the optical Drude atom treated by the separate Kubo experiment. Classical approximation, inverse spectral and statistical tools are attributed explicitly, and literature-access limitations are retained.

## Scope, notation and reading route

Each part specifies its own state class and observation experiment. In particular, an unrestricted positive-tail class, a fixed complete moment fiber, a compact spectral interval and a given exponential-tail budget are different classes. Symbols other than the target $\theta=\mu\{0\}$ are local to each part. Equation numbers are qualified by part when referenced across parts. Negative scope statements in Parts I--VI concern the experiments of those parts; Part VII supplies the separate microscopic realization.

| Part | Question and principal content |
| --- | --- |
| I | Exact arbitrary finite-frequency recovery, heterogeneous bounded errors, leakage, clustered critical experiments, fixed-temperature Matsubara bounds and finite semidefinite descriptions |
| II | Fixed tail envelopes and a complete moment fiber for unbounded spectra |
| III | The sharp compact-window law and its joint prefix/precision limit |
| IV | Adaptive Gaussian frequency measurements, repetitions, prices and exact scope of statistical transfers |
| V | A stronger exponential-tail prior and its sharp logarithmic law |
| VI | The critical exponential-frequency prior and its exact additive exponent |
| VII | Isospectral local-chain realization, localized zero modes and actual raw fermionic observations |
| VIII | Complete imaginary time, adaptive point sampling and the separately resourced real-time comparison |
| O and R | The distinct optical Kubo interface, current related work and source-access boundaries |

For the main physical consequence, begin with Part VII, Sections 1--3, then Sections 5--8 and Part VIII. Parts I--VI supply the broader recovery theory and all retained results. Appendix R positions the physical theorem against recent noisy-continuation and conditioning results. A separate Chinese guide provides an introductory route.

## Part I. Exact finite-data and Matsubara recovery

### Sharp Recovery of an Isolated Spectral Atom from Noisy Imaginary-Frequency Data

### Exact finite-data laws, clustered precision limits, and a fixed-temperature Matsubara minimax rate


### Abstract

We study the recovery of an isolated atom of a positive, normalized spectral measure from finitely many Stieltjes-type observations. The spectrum is supported on $\{0\}\cup[a,\infty)$, where $a>0$ is known, and the observations are integrals of $s_j/(s_j+t)$, with distinct positive squared frequencies $s_j$. Errors are deterministic and bounded separately in each coordinate; the minimax infimum ranges over all estimators. We give a complete explicit risk formula for two frequencies and arbitrary heterogeneous error bounds. Its regimes are certified by a fixed rational extremal function, a moving double-zero function, and a single-coordinate or constant estimator. Matching positive spectral pairs prove optimality in every regime. A finite-support correction argument removes compactification atoms after adding a common probability buffer: it preserves each buffered spectrum's observations exactly and scales the original pair's observation and target differences by the same factor tending to one, including at coordinates with zero error tolerance.

For an arbitrary fixed number of frequencies $s+h z_j$, we prove a sharp hierarchy as the spacing $h$ and error bound $\delta$ vanish. Between successive scales $h^k$, the limiting risk equals the exact risk of a lower-order moment experiment. At $\delta\sim\lambda h^k$, the limiting experiment observes the first $k$ moments exactly and the next moment with error $\lambda s^k/d_k$, where $d_k$ is a discrete monic-polynomial approximation constant of the offsets. We solve the first transition completely and determine, for every order, the exact error at which the highest moment becomes redundant. Classical Chebyshev extremal nodes consequently give a weakly optimal local design at a prescribed critical scale.

For fixed-temperature Matsubara frequencies, we also determine the joint minimax order in prefix length and precision. With $c=\Delta/(2\pi T)>0$ fixed and errors bounded by $\delta$ in the normalized observations, the risk is comparable to $[1+\min\{m,\log(1/\delta)\}]^{-2c}$. The full infinite noisy transcript has risk of order $[\log(1/\delta)]^{-2c}$. An explicit damped rational product is realized as a signed Stieltjes measure of controlled variation, then embedded into positive probability spectra and approximated by finite spectra uniformly over every Matsubara coordinate. This gives an obstruction for all estimators, including adaptive reading of the transcript. The same order persists on known separated frequency grids with bounded displacement from the integer lattice.

For completeness, we establish the exact arbitrary-frequency noiseless radius, its Matsubara asymptotics, the no-gap obstruction, and sharp leakage formulas. General convex duality and univariate polynomial positivity give exact finite semidefinite characterizations; these are classical tools, rather than claims of new general optimization machinery. The results concern an externally specified positive-spectrum experiment and an isolated optical atom. They do not identify superfluid stiffness, establish experimental performance, or resolve general analytic continuation. Priority relative to some older Stieltjes approximation results remains incompletely checked.

### 1. Problem, motivation, and relation to earlier work

Imaginary-frequency data constrain a positive real-frequency spectrum without usually determining a stable, unique reconstruction at finite precision. Positivity-preserving Nevanlinna continuation provides a structured description of compatible responses [1]. More recent causal-bootstrap and kernel-transformation approaches directly bound spectral observables using positivity and uncertainty information [2,3]. We ask for an exact worst-case guarantee for one particular observable: the mass of an isolated zero-frequency atom when the total mass and a positive gap to the remaining spectrum are supplied in advance.

This target has a natural optical interpretation but requires care. A zero-frequency optical atom can represent nondissipative or Drude spectral weight under a specified conductivity convention. It is not automatically the superfluid stiffness. The distinction depends on response limits and physical assumptions, as emphasized in the analysis of Drude weight and superfluid density [4]. Gap assumptions also require external justification. For example, phase-mode absorption in disordered superconductors provides a reason to consider spectral weight inside an idealized gap [7,8]. Our leakage model quantifies the effect of an assumed budget for such weight; it does not infer that budget from the same finite data.

Several mathematical ingredients used below are established. Rational Chebyshev constructions and their Blaschke-product representations belong to classical rational approximation [5,6]. Optimization of probabilities under moment constraints and positivity has a general convex framework [9]. Limited-range optical sum-rule analysis is also an existing subject [10]. In particular, dual kernel bounds, coefficient penalties for bounded data errors, and finite-dimensional positivity certificates are already present in relevant spectral work [2,3]. We use these ideas to derive explicit constants and matching adversarial spectra for the experiment defined here.

There are closer precedents for the precision question than noiseless analytic continuation alone. Osipenko studied optimal recovery of bounded analytic functions from inaccurate values, including thresholds for how much of the available information remains useful [14]. Osipenko and Stessin obtained exact noisy two-point recovery laws and spacing tradeoffs for analytic differentiation [15]. Thus neither optimality among all estimators nor the general phenomenon that increasing noise makes some information redundant originates in this manuscript. The class, target, and error geometry here are different: normalized positive Stieltjes measures, an isolated atom, and a coordinatewise additive error box. A conformal or fractional-linear correspondence between analytic classes does not, without a further argument, preserve that entire experiment. Our statements therefore concern these specific positive-measure constants and witnesses, not a new general principle of noisy analytic recovery.

Other neighboring problems must also be distinguished. Uncertain Nevanlinna–Pick data have been studied directly [13]. Positive-source super-resolution addresses clustered unknown source positions under Fourier observations [16]; here the measurement frequencies cluster, while the unknown spectrum may have arbitrary continuous or discrete support. These distinctions delimit the theorem, but do not by themselves establish novelty. In particular, Barnsley's work on multipoint Stieltjes Padé bounds [11] is a direct priority concern for the noiseless component. Its full text was not available for a theorem-by-theorem comparison. The full author manuscript of *Positivity, Noise, and Cones* [12] was subsequently inspected on a public mirror. Its Gaussian moment-cone experiment and stochastic repetition threshold differ from the deterministic frequency-prefix experiment used here; official-file byte identity was not verified. No global priority claim is made for the collection of results.

The organization separates four conclusions. Sections 2–4 establish the model, exact physical lower bounds, and the noiseless reference problem. Sections 5–7 solve the noisy two-frequency problem and its leakage extension. Sections 8–11 prove the clustered-frequency experiment, its precision hierarchy, exact first transition, and all-order redundancy threshold. Section 12 proves the joint fixed-temperature Matsubara rate and its positive-spectrum lower bound, with an extension to known perturbed grids. Appendix A records the general semidefinite formulations and their scope.

### 2. The spectral experiment and exact physical approximation

#### 2.1. States, observations, and loss

Fix $a=\Delta^2>0$. Let

$$
X_a=\{0\}\cup[a,\infty),\qquad
\mathcal P_a=\operatorname{Prob}(X_a),
$$

where probability measures are Borel measures. The variable $t$ may be interpreted as the square of a real frequency. No finite upper cutoff, smoothness assumption, or higher moment bound is imposed. At distinct positive squared imaginary frequencies $s_1,\ldots,s_m$, set

$$
f_j(t)=\frac{s_j}{s_j+t},\qquad
F_j(\mu)=\int f_j\,d\mu,\qquad
\theta(\mu)=\mu(\{0\}).
\tag{2.1}
$$

For example, the convention

$$
\sigma(z)=\int\frac{iz}{z^2-t}\,d\mu(t),
\qquad \operatorname{Im}z>0,
$$

gives $\xi\sigma(i\xi)=\int \xi^2/(\xi^2+t)\,d\mu(t)$. Each kernel is a positive combination of the two responses at real frequencies $\pm\sqrt t$, and its real part is nonnegative in the upper half-plane. This supplies a passive causal response model, not a microscopic realization theorem for every measure in $\mathcal P_a$.

The observed vector is

$$
y_j=F_j(\mu)+\eta_j,\qquad |\eta_j|\le\varepsilon_j,
$$

with known $\varepsilon_j\ge0$. Define

$$
\mathcal R_m(a;s,\varepsilon)
=\inf_{\widehat\theta:\mathbb R^m\to\mathbb R}
\ \sup_{\substack{\mu\in\mathcal P_a\\|\eta_j|\le\varepsilon_j}}
\left|\widehat\theta(F(\mu)+\eta)-\theta(\mu)\right|.
\tag{2.2}
$$

Estimators are unrestricted functions. There is no stochastic error distribution, independence assumption, or computational budget. With no observations, the risk is $1/2$. Exact repeated frequencies provide no additional information and must be removed before using the distinct-frequency formulas. Known physical total weight $W>0$ is accommodated by normalization: atom masses and absolute target errors scale by $W$, while data-error bounds must be expressed in the same normalization.

For compact arguments we use

$$
\overline X_a=\{0\}\cup[a,\infty],\qquad
f_j(\infty)=0,\qquad g(t)=\mathbf 1_{\{0\}}(t).
$$

This is a compact metric space, and $g,f_j$ are continuous on it. An atom at $\infty$ is a proof device and is excluded from physical states.

#### 2.2. The diameter principle

**Lemma 2.1 (minimax diameter).** For any state class, real target, and additive coordinatewise error box,

$$
2\mathcal R_m
=\sup\left\{|\theta(\mu)-\theta(\nu)|:
|F_j(\mu)-F_j(\nu)|\le2\varepsilon_j\quad\text{for all }j\right\}.
\tag{2.3}
$$

**Proof.** Two error boxes intersect exactly when their centers differ by at most $2\varepsilon_j$ in every coordinate. The midpoint of the two centers is then a common possible observation. Any estimate at that vector has error at least half the target separation for one of the two states. This proves the lower bound.

Conversely, at any observation having a nonempty compatible-state fiber, choose the midpoint of the infimum and supremum of the target on that fiber. Every two states in the fiber satisfy the inequalities in (2.3), so the error of this estimator is at most half the displayed supremum. Define the estimate arbitrarily on empty fibers. This argument does not require compactness, attainment, or a measurable-selection assertion. $\square$

#### 2.3. Removing compactification atoms without losing exact coordinates

**Lemma 2.2 (finite physical spectra).** Let $\mu_+,\mu_-\in\operatorname{Prob}(\overline X_a)$. For every $0<\rho<1$, there exist finite-support measures $\nu_+,\nu_-\in\mathcal P_a$ such that

$$
F(\nu_+)-F(\nu_-)
=(1-\rho)\bigl(F(\mu_+)-F(\mu_-)\bigr),
\tag{2.4}
$$

$$
\theta(\nu_+)-\theta(\nu_-)
=(1-\rho)\bigl(\theta(\mu_+)-\theta(\mu_-)\bigr).
\tag{2.5}
$$

Each $\nu_\pm$ can have at most $2m+3$ support points. Consequently compactification does not change the supremum in (2.3), even when some or all $\varepsilon_j$ vanish.

**Proof.** The compact moment image is the convex hull of
$(f_1(t),\ldots,f_m(t),g(t))\in\mathbb R^{m+1}$. Finite-dimensional convex-hull reduction replaces each $\mu_\pm$ by at most $m+2$ atoms with exactly the same observations and target. Choose $m+1$ distinct finite points $r_0,\ldots,r_m\ge a$ and put

$$
\tau=\frac1{m+1}\sum_{i=0}^m\delta_{r_i},\qquad
\widetilde\mu_\pm=(1-\rho)\mu_\pm+\rho\tau.
$$

Every correction point has a reserved mass of at least $\rho/(m+1)$ in each measure. Move any infinity mass to a sufficiently large finite $M$. This preserves total mass and target and changes the observations by a vector tending to zero as $M\to\infty$.

The matrix whose columns are

$$
\bigl(1,f_1(r_i),\ldots,f_m(r_i)\bigr)^{\mathsf T}
$$

is invertible. Indeed, a row dependence would give a function

$$
c_0+\sum_{j=1}^m c_jf_j(t)=\frac{p(t)}{D(t)},
\qquad D(t)=\prod_{j=1}^m(t+s_j),\quad \deg p\le m,
$$

vanishing at $m+1$ distinct points. Hence $p=0$. Residues at the distinct poles $-s_j$, followed by the constant term, show that every coefficient vanishes. Solve this fixed matrix system to cancel the observation error, with zero change in total mass, by adjusting only the reserved masses. The correction tends to zero, so sufficiently large finite $M$ preserves nonnegativity. The target is untouched. The resulting measures reproduce all moments of $\widetilde\mu_\pm$ exactly, proving (2.4)–(2.5). The support count follows from the $m+2$ original and $m+1$ reserved atoms. Taking $\rho\downarrow0$ proves the equality of suprema. $\square$

The exact correction is essential. Merely replacing infinity by a large number would not prove feasibility for a coordinate with zero error tolerance.

We will also allow leakage,

$$
\mathcal P_{a,\kappa}
=\left\{\mu\in\operatorname{Prob}([0,\infty)):
\mu((0,a))\le\kappa\right\},\qquad 0\le\kappa\le1.
\tag{2.6}
$$

For this class, use a disjoint compact union of the target point, the tail $[a,\infty]$, and a labeled copy of $[0,a]$ representing the closure of the leakage interval. The label $0^+$ has the same $f_j$-values as the target point but target value zero. The other labeled endpoint represents approach to $a$ from below. The leakage indicator is one on the labeled component and zero elsewhere.

**Lemma 2.3 (leakage version).** The diameter supremum over $\mathcal P_{a,\kappa}$ is unchanged by this labeled compactification. Any compact pair can be approximated by physical finite pairs with both its data difference and target difference multiplied by $1-\rho$, for arbitrarily small $\rho>0$, while maintaining the leakage budget exactly as an inequality.

**Proof.** First reduce each compact measure to finitely many atoms preserving $(F,\theta,\text{leakage mass})$. Mix both with weight $\rho$ on the same tail correction points as in Lemma 2.2. Move infinity to finite $M$, $0^+$ to small positive $\eta$, and the other labeled endpoint to $a-\eta$. All data changes tend to zero. Correct their mass and $F$-coordinates on the reserved tail points by the same invertible system. Neither target nor leakage mass is changed by that correction. The physical leakage mass is $(1-\rho)$ times the original mass and is at most $\kappa$. Positivity follows from the reserved masses. Letting $\rho\downarrow0$ proves the assertion. $\square$

### 3. The exact noiseless reference problem

**Theorem 3.1 (arbitrary distinct frequencies, exact data).** Define

$$
A_j=\sqrt{a+s_j},\qquad
\varrho=\prod_{j=1}^m\frac{A_j-\sqrt a}{A_j+\sqrt a},\qquad
C=\frac{\varrho+\varrho^{-1}}2.
$$

Then

$$
\boxed{
\mathcal R_m(a;s,0)
=\frac1{1+C}
=\frac{2\varrho}{(1+\varrho)^2}
=\frac12\operatorname{sech}^2\!\left(
\sum_{j=1}^m\operatorname{arsinh}\sqrt{\frac a{s_j}}\right).
}
\tag{3.1}
$$

An affine estimator attains this risk. The matching lower bound holds against every estimator using physical finite spectra as a supremum.

#### 3.1. Rational upper certificate

**Proof of the upper bound.** Write

$$
D(t)=\prod_{j=1}^m(t+s_j),\qquad
P(r)=\prod_{j=1}^m(r+A_j),\qquad
Q(r)=\prod_{j=1}^m(r-A_j),
$$

and define

$$
\mathscr T(t)=\frac12\left(\frac{P(r)}{Q(r)}+
\frac{Q(r)}{P(r)}\right),\qquad r^2=a-t.
\tag{3.2}
$$

Because $P(-r)=(-1)^mQ(r)$, the numerator $P^2+Q^2$ is even. Also

$$
P(r)Q(r)=\prod_j(r^2-A_j^2)=(-1)^mD(t).
$$

Thus $\mathscr T$ is a real rational function of $t$, independent of the square-root branch, with numerator degree at most $m$. Distinct poles give

$$
V_m=\left\{\frac pD:\deg p\le m\right\}
=\operatorname{span}\{1,f_1,\ldots,f_m\}.
\tag{3.3}
$$

For $t=a+u^2$, take $r=iu$. Each factor $(iu+A_j)/(iu-A_j)$ has modulus one, so $|\mathscr T(t)|\le1$ on the tail. At zero,

$$
\frac{P(\sqrt a)}{Q(\sqrt a)}=(-1)^m\varrho^{-1},
\qquad \mathscr T(0)=(-1)^mC.
$$

Set $e=(1+C)^{-1}$ and

$$
h(t)=e(-1)^m\mathscr T(t).
\tag{3.4}
$$

Then $g(0)-h(0)=e$ and $|g(t)-h(t)|\le e$ everywhere on $\overline X_a$. Expand $h=c_0+\sum_jc_jf_j$. The estimator $c_0+\sum_jc_jy_j$ has error at most $e$ for every probability measure. $\square$

#### 3.2. Alternation and matching spectra

**Proof of the lower bound.** For $u>0$, put

$$
\Phi(u)=2\sum_{j=1}^m\arctan\frac{A_j}{u}.
$$

It decreases strictly from $m\pi$ to zero, and
$\mathscr T(a+u^2)=\cos\Phi(u)$. Consequently there are unique ordered tail nodes

$$
a=x_0< x_1<\cdots< x_{m-1}< x_m=\infty
$$

with $\Phi(\sqrt{x_k-a})=(m-k)\pi$, interpreted by limits at the endpoints, and

$$
(-1)^m\mathscr T(x_k)=(-1)^k.
\tag{3.5}
$$

Let $z_0=0$ and $z_i=x_{i-1}$ for $1\le i\le m$. Define

$$
b_i=\frac{D(z_i)}{\prod_{\substack{0\le\ell\le m\\\ell\ne i}}(z_i-z_\ell)},
\qquad b_\infty=-1.
\tag{3.6}
$$

Lagrange interpolation gives, for $\deg p\le m$,

$$
\sum_{i=0}^m\frac{p(z_i)}{\prod_{\ell\ne i}(z_i-z_\ell)}=[t^m]p.
$$

Since $D$ is monic, the right-hand side equals $(p/D)(\infty)$. Hence the signed measure with weights $b_i,b_\infty$ annihilates $V_m$, including constants. After multiplication by $(-1)^m$, its signs agree with those of $g-h$: the finite-node signs are $(-1)^i$, and the infinity sign is $(-1)^{m+1}$. Let $L>0$ be the common positive and negative total mass and normalize these two parts to probabilities $\mu_+,\mu_-$. Their observations agree exactly. Moreover,

$$
\begin{aligned}
\theta(\mu_+)-\theta(\mu_-)
&=\int(g-h)\,d(\mu_+-\mu_-)\\
&=e\bigl(\mu_+(\overline X_a)+\mu_-(\overline X_a)\bigr)=2e.
\end{aligned}
$$

Lemma 2.2 converts this compact pair into physical finite pairs with exact matching observations and target gaps approaching $2e$. Lemma 2.1 proves the lower bound.

An alternative explicit finite construction replaces the last node by $M>x_{m-1}$. On the $m+2$ finite nodes $z_0,\ldots,z_m,z_{m+1}=M$, use the weights

$$
\beta_i(M)=\frac{D(z_i)}{\prod_{\substack{0\le\ell\le m+1\\\ell\ne i}}(z_i-z_\ell)},
\qquad 0\le i\le m+1,
$$

where the product now includes all $m+2$ nodes. The leading-coefficient identity in degree $m+1$ shows that these weights annihilate $p/D$ for every $\deg p\le m$. After multiplication by $-M$, the old finite weights converge to (3.6) and the last weight converges to $-1$. Their normalized positive and negative parts therefore give the same physical limiting lower bound.

Finally,

$$
\frac{\sqrt{a+s}-\sqrt a}{\sqrt{a+s}+\sqrt a}
=\exp\!\left(-2\operatorname{arsinh}\sqrt{a/s}\right),
$$

which proves all expressions in (3.1). $\square$

#### 3.3. Algebraic certificate and low-order examples

The uniform tail bound also has a polynomial certificate. Write
$P(r)=E(r^2)+rO(r^2)$, with real polynomials $E,O$, and put $v=a-t$. The two identities are

$$
D(t)=E(v)^2-vO(v)^2,
\qquad
\widetilde N(t)=E(v)^2+vO(v)^2=(-1)^m\mathscr T(t)D(t).
$$

Indeed, $P(r)P(-r)=E(v)^2-vO(v)^2=D(t)$. Consequently

$$
D(t)^2-\widetilde N(t)^2
=4(t-a)E(a-t)^2O(a-t)^2.
\tag{3.7}
$$

For $t\ge a$ this proves $|\mathscr T(t)|\le1$ directly. It is an algebraic version of the same classical rational certificate.

For one frequency,

$$
\mathcal R_1(a;s,0)=\frac{s}{2(a+s)}.
\tag{3.8}
$$

For two frequencies, let $c=a+\sqrt{(a+s_1)(a+s_2)}$. Then

$$
\mathcal R_2(a;s_1,s_2,0)=\frac{s_1s_2}{2c^2}.
\tag{3.9}
$$

At $a=1,s_1=3,s_2=8$, one has $c=7$ and risk $12/49$. The compact matching pair is

$$
\mu_+=\frac{24}{49}\delta_0+\frac{25}{49}\delta_7,
\qquad
\mu_-=\frac67\delta_1+\frac17\delta_\infty.
$$

Both give $F=(9/14,16/21)$. The affine estimator has coefficients
$(c_0,c_1,c_2)=(12,160,-135)/49$. Lemma 2.2 supplies physical, exactly indistinguishable approximating spectra. The infinity-supported display alone is not a physical attainment statement.

### 4. Sampling laws, absence of a gap, and noiseless leakage

#### 4.1. Matsubara sampling

**Corollary 4.1.** In units with $\hbar=k_B=1$, take the first $m$ positive bosonic Matsubara frequencies $\xi_j=2\pi Tj$, and define

$$
c=\frac{\Delta}{2\pi T},\qquad
\mathcal C(c)=c\gamma_{\mathrm E}+
\sum_{j=1}^{\infty}\left(\operatorname{arsinh}\frac cj-\frac cj\right).
\tag{4.1}
$$

For each fixed $c>0$, the series converges absolutely and

$$
\mathcal R_m
=2e^{-2\mathcal C(c)}m^{-2c}(1+o(1)).
\tag{4.2}
$$

Among choices of $m$ distinct positive Matsubara indices, the first $m$ minimize the noiseless risk. For any infinite distinct positive frequency sequence, its finite-prefix risks tend to zero if and only if

$$
\sum_{j=1}^{\infty}\operatorname{arsinh}\frac{\Delta}{\xi_j}=\infty.
\tag{4.3}
$$

**Proof.** For fixed $c$, the summand in (4.1) is $O(j^{-3})$. The harmonic-sum expansion gives

$$
\sum_{j=1}^m\operatorname{arsinh}(c/j)
=c\log m+\mathcal C(c)+o(1).
$$

Substitute into (3.1) and use
$\tfrac12\operatorname{sech}^2 x=2e^{-2x}(1+e^{-2x})^{-2}$. Each term $\operatorname{arsinh}(\Delta/\xi)$ decreases strictly with $\xi$, proving the prefix optimality. The same formula proves (4.3). $\square$

The asymptotic statement fixes $c$; it is not asserted uniformly for unbounded gap-to-temperature ratios. The exponent in angular-frequency units is $\hbar\Delta/(\pi k_BT)$; if $\Delta$ denotes an energy gap instead, it is $\Delta/(\pi k_BT)$. Equation (4.3) concerns a sequence of finite-experiment worst-case risks. It is not a uniqueness theorem for a fixed pair of measures given an entire infinite data sequence.

#### 4.2. No uniform positive gap

**Corollary 4.2.** If the state class is all probability measures on $[0,\infty)$, every finite collection of positive frequencies has noiseless minimax risk $1/2$.

**Proof.** The constant estimate $1/2$ gives the upper bound. For every $a>0$, this class contains $\mathcal P_a$; hence its risk is at least (3.1). For fixed finite frequencies, that expression tends to $1/2$ as $a\downarrow0$. $\square$

#### 4.3. An exact leakage floor

Let $\mathcal R_{m,\kappa}(a;s,\varepsilon)$ denote the risk over (2.6).

**Theorem 4.3 (arbitrary-frequency noiseless leakage).** For all $m\ge1$, distinct $s_j>0$, and $0\le\kappa\le1$,

$$
\boxed{
\mathcal R_{m,\kappa}(a;s,0)
=\frac\kappa2+(1-\kappa)\mathcal R_m(a;s,0).
}
\tag{4.4}
$$

**Proof.** Use $h$ from (3.4) and write $e=\mathcal R_m(a;s,0)$. For $0< t< a$, the real variable $r=\sqrt{a-t}$ lies in $(0,\sqrt a)$. The product

$$
B(r)=\prod_j\frac{A_j+r}{A_j-r}
$$

increases from one to $\varrho^{-1}$. Thus
$(-1)^m\mathscr T(t)=(B(r)+B(r)^{-1})/2$ lies between one and $C$. Consequently

$$
e\le h(t)\le1-e\qquad (0< t< a).
$$

On the target and tail, $g-h\in[-e,e]$; on the open gap it lies in $[-(1-e),-e]$. For a measure with at most $\kappa$ gap mass,

$$
-e-\kappa(1-2e)
\le \int(g-h)\,d\mu\le e.
$$

The affine estimator obtained by subtracting $\kappa(1-2e)/2$ from the noiseless estimator therefore has bias at most
$e+\kappa(1-2e)/2=\kappa/2+(1-\kappa)e$.

For the lower bound, take the compact pair from Theorem 3.1, oriented so that its negative member has no target atom. In the labeled compactification form

$$
\widetilde\mu_+=(1-\kappa)\mu_++\kappa\delta_0,
\qquad
\widetilde\mu_-=(1-\kappa)\mu_-+\kappa\delta_{0^+}.
\tag{4.5}
$$

The data agree exactly because $f_j(0)=f_j(0^+)=1$. The leakage budget is respected, and the target gap is
$2(1-\kappa)e+\kappa$. Lemma 2.3 gives physical finite pairs preserving the exact matching and approaching this gap. The diameter principle proves the bound. At $\kappa=1$, either the same limiting construction or the subclasses $\kappa'<1$ give risk $1/2$. $\square$

For fixed $T,\Delta,\kappa$, (4.2) becomes

$$
\mathcal R_{m,\kappa}
=\frac\kappa2+(1-\kappa)2e^{-2\mathcal C(c)}m^{-2c}(1+o(1)).
\tag{4.6}
$$

For $\kappa<1$ and a requested radius $q$ satisfying $\kappa/2< q<1/2$, the exact necessary and sufficient sampling condition is

$$
\sum_j\operatorname{arsinh}\frac{\Delta}{\xi_j}
\ge\operatorname{arcosh}\sqrt{\frac{1-\kappa}{2q-\kappa}}.
\tag{4.7}
$$

For $q\ge1/2$, no data are required; for $q\le\kappa/2$ and $\kappa<1$, no finite positive-frequency set suffices. The case $\kappa=1$ has constant risk $1/2$. The floor is a statement about the supremum over the spectral class at each finite sample size, not an assertion that a single fixed indistinguishable pair persists for all infinite data.

### 5. General bounded-noise recovery

#### 5.1. Exact affine duality

The following theorem applies classical convex optimal-recovery duality to the present experiment. Its role is to identify the exact optimization problem and justify affine optimality, not to claim a new general duality principle [2,3,9].

**Theorem 5.1 (all-estimator risk and affine certificate).** For arbitrary nonnegative coordinatewise errors,

$$
\boxed{
\mathcal R_m(a;s,\varepsilon)
=\min_{c_0,c_1,\ldots,c_m}
\left\{
\left\|g-c_0-\sum_{j=1}^mc_jf_j\right\|_{\infty,\overline X_a}
+\sum_{j=1}^m\varepsilon_j|c_j|
\right\}.
}
\tag{5.1}
$$

A minimizing coefficient vector exists. Its affine estimator is minimax among all estimators.

**Proof.** Any coefficient vector gives an estimator whose spectral bias is bounded by the displayed uniform norm and whose noise error is bounded by $\sum_j\varepsilon_j|c_j|$. This proves the upper inequality for the risk.

For equality, let $C\subset\mathbb R^{m+1}$ be the compact convex image of $\operatorname{Prob}(\overline X_a)$ under $(F,\theta)$. The diameter problem from Lemma 2.1 is

$$
\max\{z:(x,z)\in C-C,\ |x_j|\le2\varepsilon_j\}.
\tag{5.2}
$$

If every $\varepsilon_j>0$, the zero difference satisfies the box constraints strictly. Finite-dimensional convex separation, or equivalently Lagrange duality with this strict feasibility condition, gives

$$
\min_{c\in\mathbb R^m}
\left\{
\operatorname{osc}_{\overline X_a}\left(g-\sum_jc_jf_j\right)
+2\sum_j\varepsilon_j|c_j|
\right\}.
\tag{5.3}
$$

To see the dual expression directly, the support function of $C-C$ in direction $(-c,1)$ is the maximum of $g-\sum_jc_jf_j$ minus its minimum. The support function of the error box is $2\sum_j\varepsilon_j|c_j|$. Strict feasibility ensures that this upper support bound has no duality gap. The intercept $c_0$ centers the residual range, so minimizing its uniform norm is exactly half its oscillation. Dividing (5.3) by two proves (5.1) for strictly positive errors.

For zero error coordinates, replace $\varepsilon$ by $\varepsilon+\delta\mathbf1$, with $\delta\downarrow0$. Compactness of $C-C$ shows that the maxima in (5.2) decrease to the exact-box maximum: any sequence of maximizers has a convergent subsequence, whose limit satisfies the unperturbed constraints. The dual minimizers can also be chosen uniformly bounded. The constant estimate $1/2$ gives objective at most $1/2$; hence any minimizing fitted function $h=c_0+\sum_jc_jf_j$ satisfies $\|h\|_\infty\le3/2$. Evaluate $h$ at $m+1$ distinct finite tail points. The invertible evaluation matrix from Lemma 2.2 bounds every coefficient uniformly. A convergent subsequence therefore supplies a minimizer at $\delta=0$, and continuity of its objective proves the equality. Lemma 2.2 transfers the compact diameter to physical spectra. $\square$

This theorem also explains why the noiseless coefficients alone need not solve the noisy problem. Their penalty $\sum_j\varepsilon_j|c_j|$ can make a different uniform approximation preferable.

#### 5.2. Single-frequency calibration and saturation

**Proposition 5.2.** For one frequency, with $z=s/(a+s)$,

$$
\mathcal R_1(a;s,\varepsilon)
=\min\left\{\frac12,\frac z2+\varepsilon\right\}.
\tag{5.4}
$$

**Proof.** The function $h=f_s-z/2$ has uniform error $z/2$ against $g$, so its noisy error is at most $z/2+\varepsilon$. The constant estimate gives $1/2$. For the matching compact lower pair, put

$$
\vartheta=\min\{1,z+2\varepsilon\},\qquad
\mu_+=\vartheta\delta_0+(1-\vartheta)\delta_\infty,
\qquad \mu_-=\delta_a.
$$

Its observation difference is $\vartheta-z\in[0,2\varepsilon]$, and its target gap is $\vartheta$. Lemmas 2.1–2.2 complete the proof, including $\varepsilon=0$. $\square$

**Corollary 5.3 (complete saturation criterion).** For arbitrary $m$,

$$
\mathcal R_m(a;s,\varepsilon)=\frac12
\quad\Longleftrightarrow\quad
\varepsilon_j\ge\frac{a}{2(a+s_j)}\quad\text{for every }j.
\tag{5.5}
$$

**Proof.** Under all the stated inequalities, $\delta_0$ and $\delta_a$ have overlapping error boxes and target gap one. If one inequality fails, the estimator based on that coordinate alone has radius strictly below $1/2$ by (5.4). $\square$

### 6. A complete two-frequency law at arbitrary precision

Assume $0< s_1< s_2$, and define

$$
z_j=\frac{s_j}{a+s_j},\qquad d=z_2-z_1>0,
\qquad \tau_0=a+\sqrt{(a+s_1)(a+s_2)},
\tag{6.1}
$$

$$
N=ad+2s_1\varepsilon_1+2s_2\varepsilon_2.
\tag{6.2}
$$

For $\tau\ge\tau_0$, set

$$
J(\tau)
=\frac{z_1z_2}{2}\left(1-\frac a\tau\right)^2
+\frac{s_2\varepsilon_1(1+s_1/\tau)^2
+s_1\varepsilon_2(1+s_2/\tau)^2}{s_2-s_1}.
\tag{6.3}
$$

**Theorem 6.1 (exact heterogeneous two-frequency risk).** If
$\varepsilon_1+\varepsilon_2< d/2$, put

$$
\tau_*=
\max\left\{\tau_0,
\frac{N}{d-2(\varepsilon_1+\varepsilon_2)}\right\}.
\tag{6.4}
$$

Then

$$
\boxed{\mathcal R_2(a;s_1,s_2,\varepsilon_1,\varepsilon_2)=J(\tau_*).}
\tag{6.5}
$$

If $\varepsilon_1+\varepsilon_2\ge d/2$, then

$$
\boxed{
\mathcal R_2
=\min\left\{\frac12,\frac{z_1}2+\varepsilon_1,
\frac{z_2}2+\varepsilon_2\right\}.
}
\tag{6.6}
$$

Within the first region, the original noiseless certificate remains optimal precisely when

$$
2(s_1+\tau_0)\varepsilon_1+2(s_2+\tau_0)\varepsilon_2
\le(\tau_0-a)d.
\tag{6.7}
$$

Otherwise its double zero moves to $\tau_*>\tau_0$. All displayed boundary values agree.

#### 6.1. Upper certificates and their optimization

For $\tau\ge\tau_0$, define

$$
q_\tau(t)=\frac{s_1s_2(t-\tau)^2}
{\tau^2(t+s_1)(t+s_2)}.
\tag{6.8}
$$

It satisfies $q_\tau(0)=1$, decreases to zero on $[a,\tau]$, and increases from zero on $[\tau,\infty]$, approaching $s_1s_2/\tau^2$. For example, away from its zero, the logarithmic derivative has the sign of $t-\tau$, since its numerator after multiplication by $(t-\tau)(t+s_1)(t+s_2)$ is

$$
(s_1+s_2+2\tau)t+2s_1s_2+\tau(s_1+s_2)>0.
$$

The condition $\tau\ge\tau_0$ is equivalent to

$$
\frac{s_1s_2}{\tau^2}\le q_\tau(a),
$$

because $\tau>a$ and $(\tau-a)^2\ge(a+s_1)(a+s_2)$. Thus

$$
0\le q_\tau(t)\le q_\tau(a)\quad(t\ge a),\qquad
E_\tau=\frac{q_\tau(a)}2
=\frac{z_1z_2}{2}\left(1-\frac a\tau\right)^2.
$$

The function $h_\tau=q_\tau-E_\tau$ approximates $g$ with uniform error $E_\tau$. Partial fractions give

$$
q_\tau(t)=\frac{s_1s_2}{\tau^2}
+c_1(\tau)\frac{s_1}{t+s_1}
+c_2(\tau)\frac{s_2}{t+s_2},
\tag{6.9}
$$

$$
c_1(\tau)=\frac{s_2(s_1+\tau)^2}{\tau^2(s_2-s_1)}>0,
\qquad
c_2(\tau)=-\frac{s_1(s_2+\tau)^2}{\tau^2(s_2-s_1)}<0.
\tag{6.10}
$$

The resulting noisy error is $J(\tau)$. With $v=1/\tau\in[0,1/\tau_0]$, this is the convex quadratic

$$
J=C_0+
\frac{s_1s_2}{s_2-s_1}\bigl(2(\varepsilon_1+\varepsilon_2)-d\bigr)v
+\frac{s_1s_2N}{2(s_2-s_1)}v^2,
\tag{6.11}
$$

where

$$
C_0=\frac{z_1z_2}{2}
+\frac{s_2\varepsilon_1+s_1\varepsilon_2}{s_2-s_1}.
$$

If the sum of errors is below $d/2$, the minimizing reciprocal is the smaller of $1/\tau_0$ and $[d-2(\varepsilon_1+\varepsilon_2)]/N$, proving the upper bound (6.5). Condition (6.7) is exactly the condition that this reciprocal is $1/\tau_0$. In the other region, the constant and single-coordinate estimators prove (6.6) as an upper bound. Optimizing a proposed family is not yet a minimax proof; the following pairs supply the matching lower bounds.

#### 6.2. Matching pair in the fixed-certificate region

Put

$$
x_j=\frac{s_j}{s_j+\tau_0},\qquad
D_*=z_2(1-x_1)-z_1(1-x_2)>0,
$$

and define

$$
\vartheta=
\frac{z_1x_2-z_2x_1+2z_2\varepsilon_1+2z_1\varepsilon_2}{D_*},
\tag{6.12}
$$

$$
p=
\frac{x_2-x_1+2(1-x_2)\varepsilon_1+2(1-x_1)\varepsilon_2}{D_*}.
\tag{6.13}
$$

In the region (6.7), use

$$
\mu_+=\vartheta\delta_0+(1-\vartheta)\delta_{\tau_0},
\qquad
\mu_-=p\delta_a+(1-p)\delta_\infty.
\tag{6.14}
$$

We verify both feasibility and the target separation. Since $\tau_0>a$,
$z_1x_2-z_2x_1>0$, and
$D_*=d+z_1x_2-z_2x_1>0$. Also $x_2>x_1$, so $p,\vartheta>0$. Substituting (6.12)–(6.13) gives

$$
F_1(\mu_+)-F_1(\mu_-)=2\varepsilon_1,
\qquad
F_2(\mu_+)-F_2(\mu_-)=-2\varepsilon_2.
\tag{6.15}
$$

Moreover,

$$
D_*(1-p)=
\frac{\tau_0}{(s_1+\tau_0)(s_2+\tau_0)}
\left[(\tau_0-a)d-2(s_1+\tau_0)\varepsilon_1
-2(s_2+\tau_0)\varepsilon_2\right]\ge0.
$$

The second equation in (6.15) then gives
$\vartheta(1-x_2)+x_2=pz_2-2\varepsilon_2\le z_2<1$, so $\vartheta<1$. These are probability measures.

The residual $g-h_{\tau_0}$ equals $+E_{\tau_0}$ at both positive-support points $0,\tau_0$ and equals $-E_{\tau_0}$ at both negative-support points $a,\infty$. Combining this equality with (6.10) and (6.15),

$$
\vartheta
=2E_{\tau_0}+2c_1(\tau_0)\varepsilon_1
-2c_2(\tau_0)\varepsilon_2
=2J(\tau_0).
$$

Lemma 2.2 removes infinity while preserving zero-noise coordinates. The diameter principle gives the asserted risk in the entire fixed region.

#### 6.3. Matching pair in the moving-certificate region

Suppose $\varepsilon_1+\varepsilon_2< d/2$ and $\tau_* >\tau_0$. Let

$$
U=z_1+2\varepsilon_1,\qquad L=z_2-2\varepsilon_2,
\qquad \tau=\tau_*=\frac{N}{L-U}.
$$

Then $U< L<1$. Define

$$
\vartheta=\frac{U-f_1(\tau)}{1-f_1(\tau)}
=U-\frac{s_1(1-U)}{\tau},
\qquad
\mu_+=\vartheta\delta_0+(1-\vartheta)\delta_\tau,
\qquad \mu_-=\delta_a.
\tag{6.16}
$$

Because $\tau>a$, we have $f_1(\tau)< z_1\le U<1$, and therefore $0<\vartheta<1$. These spectra already have finite physical support. The definition of $\tau$ gives

$$
\frac{1-U}{1-L}=\frac{s_2+\tau}{s_1+\tau}.
\tag{6.17}
$$

The first coordinate of $\mu_+$ is $U$ by construction; (6.17) makes its second coordinate $L$. Hence (6.15) holds again. The residual $g-h_\tau$ equals $+E_\tau$ at $0,\tau$ and $-E_\tau$ at $a$. The same integration gives

$$
\vartheta=2E_\tau+2c_1(\tau)\varepsilon_1
-2c_2(\tau)\varepsilon_2=2J(\tau).
$$

This proves the exact moving-branch lower bound against arbitrary estimators.

#### 6.4. Matching pair when two-frequency improvement is lost

Suppose $\varepsilon_1+\varepsilon_2\ge d/2$. Set

$$
\vartheta=\min\{1,z_1+2\varepsilon_1,z_2+2\varepsilon_2\},
\qquad
\mu_+=\vartheta\delta_0+(1-\vartheta)\delta_\infty,
\qquad \mu_-=\delta_a.
\tag{6.18}
$$

The upper constraints $\vartheta-z_j\le2\varepsilon_j$ are immediate. Every entry in the minimum is at least $z_1$, so the first lower constraint holds. Every entry is also at least $z_2-2\varepsilon_2$: the only nontrivial comparison is

$$
z_1+2\varepsilon_1\ge z_2-2\varepsilon_2,
$$

which is exactly the assumed sum condition. Thus both error boxes overlap, and the target gap is twice (6.6). Apply Lemma 2.2 if $\vartheta<1$. If $\vartheta=1$, the pair is simply $\delta_0,\delta_a$. This proves (6.6).

At (6.7) the fixed and moving descriptions coincide with $p=1$. At $\varepsilon_1+\varepsilon_2=d/2$, the moving contact tends to infinity, and the limit of (6.3) equals $z_1/2+\varepsilon_1$, which is the minimum in (6.6) on that boundary. Thus the formulas are continuous there. The proof of Theorem 6.1 is complete. $\square$

#### 6.5. What the phase law adds to coefficient instability

At zero noise, (6.10) reduces to the noiseless two-frequency coefficients. As $s_2-s_1\downarrow0$, their absolute sum grows on the order of $(s_2-s_1)^{-1}$. For the example in Section 3.3 it is $295/49$. This shows instability of that particular exact-data estimator. Theorem 6.1 is stronger: it identifies when a different certificate is preferable and proves a matching information lower bound for every estimator. In particular, keeping the noiseless coefficients and merely adding their noise penalty does not give the full minimax law.

### 7. Leakage with bounded errors

#### 7.1. Single-frequency formula

**Proposition 7.1.** For all $0\le\kappa\le1$ and $\varepsilon\ge0$,

$$
\boxed{
\mathcal R_{1,\kappa}(a;s,\varepsilon)
=\min\left\{\frac12,
\frac\kappa2+\frac{(1-\kappa)s}{2(a+s)}+\varepsilon\right\}.
}
\tag{7.1}
$$

**Proof.** Put $z=s/(a+s)$ and $q=\kappa+(1-\kappa)z$. The estimator $y-q/2$ has bias at most $q/2$: the uncentered residual $g-f_s$ lies between $-q$ and zero after integration over the class. Adding noise gives $q/2+\varepsilon$, and the constant estimate gives $1/2$.

For the lower bound use, in the labeled compactification,

$$
\vartheta=\min\{1,q+2\varepsilon\},\qquad
\mu_+=\vartheta\delta_0+(1-\vartheta)\delta_\infty,
\qquad
\mu_-=(1-\kappa)\delta_a+\kappa\delta_{0^+}.
$$

Their data difference is $\vartheta-q\in[0,2\varepsilon]$, and their target gap is $\vartheta$. Lemma 2.3 gives physical finite approximants with exact data differences scaled by $1-\rho$, including the case $\varepsilon=0$. The diameter principle proves (7.1). $\square$

#### 7.2. Exact two-frequency scaling

**Theorem 7.2 (two frequencies, leakage and arbitrary noise).** If $0\le\kappa<1$,

$$
\boxed{
\mathcal R_{2,\kappa}(a;s,\varepsilon)
=\frac\kappa2+(1-\kappa)
\mathcal R_2\!\left(a;s,\frac{\varepsilon}{1-\kappa}\right).
}
\tag{7.2}
$$

For $\kappa=1$, the risk is $1/2$. Substituting Theorem 6.1 gives the complete explicit law for this class.

**Proof.** Every nonconstant optimal certificate needed in Theorem 6.1 has the form $h=q-M/2$, where $q(0)=1$, $0\le q\le M$ on the tail, and $0\le q\le1$ in the gap. For $q=q_\tau$, the last assertion follows from its decrease on $[0,a]$, because $\tau\ge\tau_0>a$. For a selected single frequency, it follows from $q=f_j$. Also $M\le1$ in these cases.

On the leakage class, the integrated residual $g-q$ is between
$-[\kappa+(1-\kappa)M]$ and zero. Centering therefore gives bias at most $[\kappa+(1-\kappa)M]/2$, with the same data coefficients. Choose the hard-gap optimum for scaled errors $\varepsilon/(1-\kappa)$. Its noisy bound becomes exactly the right side of (7.2). If that hard-gap optimum is the constant branch, the right side is $1/2$, attained by the constant estimate.

For the lower bound, take a matching compact hard-gap pair from Section 6 at errors $\varepsilon/(1-\kappa)$, oriented as displayed there. Every negative member has zero target mass. Apply the construction (4.5). The data differences are multiplied by $1-\kappa$ and obey the original error bounds. The target gap is

$$
\kappa+2(1-\kappa)
\mathcal R_2\!\left(a;s,\frac{\varepsilon}{1-\kappa}\right).
$$

Lemma 2.3 removes both artificial endpoints while preserving the required inequalities, and Lemma 2.1 proves the lower bound. Finally, $\kappa'<1$ subclasses with $\kappa'\uparrow1$ have risk at least $\kappa'/2$, so the $\kappa=1$ class has risk $1/2$. $\square$

The simple scaling (7.2) has been proved for the entire two-frequency optimal family. We do not assert it for arbitrary noisy $m$-frequency experiments: a general optimal rational certificate need not satisfy the required bound throughout the excluded gap. Appendix A gives an exact convex formulation for that general problem without assuming such a bound.

### 8. A limiting experiment for clustered frequencies

Fix $m$, $a,s>0$, and distinct real offsets $z_1,\ldots,z_m$. The squared frequencies are now

$$
s_j(h)=s+h z_j,
$$

with $h>0$ small enough to keep them positive. All coordinates have the same absolute error bound $\delta(h)$. Write $\mathcal R_h$ for the corresponding physical-spectrum risk. Introduce

$$
u=\frac{s}{s+t},\qquad b=\frac{s}{s+a},\qquad
K_b=[0,b]\cup\{1\}.
\tag{8.1}
$$

The physical states are probabilities on $(0,b]\cup\{1\}$. The target point is $u=1$; $u=0$ represents infinity only. The target $g(u)=\mathbf1_{\{1\}}(u)$ is continuous on $K_b$. The response at offset $z$ is

$$
F_h(z,u)=\frac{u(1+hz/s)}{1+hzu/s}
=\sum_{\ell=0}^k h^\ell z^\ell\phi_\ell(u)+O(h^{k+1}),
\tag{8.2}
$$

where

$$
\phi_0(u)=u,\qquad
\phi_\ell(u)=(-1)^{\ell-1}s^{-\ell}u^\ell(1-u)
\quad(\ell\ge1).
\tag{8.3}
$$

The remainder is uniform on $K_b$ and the fixed finite offset set, by the geometric series for sufficiently small $h$. In particular,

$$
\operatorname{span}\{1,\phi_0,\ldots,\phi_{k-1}\}
=\mathbb R_k[u],
\tag{8.4}
$$

where $\mathbb R_k[u]$ denotes polynomials of degree at most $k$.

#### 8.1. A general critical-scale theorem

We first prove the limiting statement in a form that makes the necessary physical approximation and lower-order corrections explicit. Its ingredients are ordinary Taylor expansion, moment matching, and finite-dimensional approximation. It is not an assertion that those methods are new.

Let $K$ be a compact metric space and $K_{\mathrm{phys}}\subset K$ a dense Borel subset. Let $g,\phi_0,\ldots,\phi_k$ be continuous real functions on $K$. Assume that $1,\phi_0,\ldots,\phi_{k-1}$ have an invertible evaluation matrix at $k+1$ points of $K_{\mathrm{phys}}$. Suppose bounded Borel responses at the distinct offsets $z_1,\ldots,z_m$, with $m\ge k+1$, satisfy the uniform expansion (8.2). For $k\ge1$, set

$$
d_k(z)=\min_{p\in\mathbb R_{k-1}[z]}
\max_{1\le j\le m}|z_j^k-p(z_j)|.
\tag{8.5}
$$

For $k=0$, put $d_0=1$ and omit lower-order functions and polynomial corrections. The minimum in (8.5) exists: bounded values at any $k$ distinct offsets bound the coefficients of a degree-$(k-1)$ polynomial. It is positive because a monic polynomial of degree $k$ cannot vanish at $m\ge k+1$ distinct points.

**Theorem 8.1 (critical precision experiment).** If

$$
\frac{\delta(h)}{h^k}\longrightarrow\lambda\in(0,\infty),
$$

then the minimax risk for states in $\operatorname{Prob}(K_{\mathrm{phys}})$ converges to

$$
\frac12\max\left\{
\left|\int g\,d(\mu_+-\mu_-)\right|:
\begin{array}{l}
\mu_\pm\in\operatorname{Prob}(K),\\
\displaystyle\int\phi_\ell\,d(\mu_+-\mu_-)=0\quad(0\le\ell< k),\\
\displaystyle\left|\int\phi_k\,d(\mu_+-\mu_-)\right|
\le\dfrac{2\lambda}{d_k(z)}
\end{array}
\right\}.
\tag{8.6}
$$

The same limit holds if the original state class is already $\operatorname{Prob}(K)$.

**Proof: upper bound.** Along any sequence $h\downarrow0$, choose approximately maximizing pairs in the diameter formula. Compactness and metrizability of $K$ give weakly convergent subsequences for both probability measures. Write

$$
\Delta_\ell(h)=\int\phi_\ell\,d(\mu_+^h-\mu_-^h).
$$

Their response differences are $O(h^k)$. On any $k+1$ offset rows, the Vandermonde matrix $(z_j^\ell)$ is invertible. Applying its inverse to the expansion gives

$$
h^\ell\Delta_\ell(h)=O(h^k),\qquad 0\le\ell\le k.
\tag{8.7}
$$

Thus $\Delta_\ell(h)\to0$ for $\ell< k$. After passing to another subsequence, the bounded quantities $h^{\ell-k}\Delta_\ell(h)$ converge to numbers $c_\ell$, while $\Delta_k(h)$ converges to the $\phi_k$-difference $\Delta_k$ of the limiting pair. Dividing every response constraint by $h^k$ yields

$$
\left|\sum_{\ell< k}c_\ell z_j^\ell+\Delta_k z_j^k\right|
\le2\lambda\qquad(1\le j\le m).
$$

By (8.5), $|\Delta_k|d_k(z)\le2\lambda$. Weak convergence preserves the $g$-integral because $g$ is continuous. The diameter principle proves the upper bound in (8.6). For $k=0$, the same argument simply takes the common limiting response $\phi_0$.

**Physical approximation with exact lower moments.** Consider any feasible compact pair in (8.6), oriented with nonnegative target difference. First mix both measures with weight $\rho>0$ on a common probability measure assigning positive mass to each of the $k+1$ invertible evaluation points. This multiplies every difference by $1-\rho$, creates a positive buffer, and makes the final constraint strict because $\lambda>0$. Approximate the remaining measures weakly by finite measures on the dense set $K_{\mathrm{phys}}$, leaving the buffer atoms fixed. Such approximation is available on a compact metric space by a finite cover and point choices from the dense subset.

Solve the fixed evaluation system for a signed correction on the buffer points with mass zero and lower moments equal to the negatives of the residual lower-moment differences. Its coefficients tend to zero with the approximation error. Adding it to the positive member preserves nonnegativity once the approximation is sufficiently accurate. Total mass and all lower equalities are then exact; the changes in target and last moment tend to zero. The last constraint remains strict. Taking the approximation error and then $\rho$ to zero shows that such buffered physical pairs approximate the compact objective arbitrarily well. For $k=0$, no moment correction is needed.

**Lower bound and cancellation of nuisance terms.** Fix one such physical pair with exact lower moments and
$|\Delta_k|d_k(z)<2\lambda$. Let $p(z)=\sum_{\ell< k}p_\ell z^\ell$ attain (8.5). On the buffer points, solve for a mass-zero signed perturbation $\sigma_h$ satisfying

$$
\int\phi_\ell\,d\sigma_h
=-h^{k-\ell}\Delta_k p_\ell,
\qquad 0\le\ell< k.
\tag{8.8}
$$

Its coefficients are $O(h)$, so adding it to the positive member preserves positivity for small $h$. Its effects on $\phi_k$ and $g$ are also $O(h)$. The response difference of this perturbed pair, divided by $h^k$, is therefore

$$
\Delta_k\bigl(z_j^k-p(z_j)\bigr)+O(h),
$$

uniformly in $j$. Strict slack and $\delta(h)/h^k\to\lambda$ make the error boxes intersect for every sufficiently small $h$. The target gap converges to that of the chosen buffered pair. The diameter principle and the preceding approximation give the lower bound. For $k=0$, use the fixed strict pair without a perturbation. This proves the theorem. $\square$

The perturbation (8.8) is part of the lower bound. A divided-difference estimate alone does not establish the limiting experiment, since lower-order moment differences may be small without being zero and can cancel part of the highest-order signal.

#### 8.2. The limiting moment risk

For $n\ge1$, $0< b<1$, and $\gamma\ge0$, define

$$
\mathcal C_n(b,\gamma)=\frac12\max\left\{
|\mu_+(\{1\})-\mu_-(\{1\})|:
\begin{array}{l}
\mu_\pm\in\operatorname{Prob}(K_b),\\
\displaystyle\int u^\ell\,d(\mu_+-\mu_-)=0\quad(1\le\ell< n),\\
\displaystyle\left|\int u^n\,d(\mu_+-\mu_-)\right|\le2\gamma
\end{array}
\right\}.
\tag{8.9}
$$

This is the risk of observing the first $n-1$ moments exactly and the $n$-th moment with error $\gamma$. It has the same supremal value on physical states with no mass at $u=0$. To verify this last statement, reserve positive mass on $n+1$ points of $(0,b)$, move any zero atom to a small positive point, and correct normalization and all $n$ moments using the invertible polynomial Vandermonde matrix. The proof is exactly the mass-buffer argument of Lemma 2.2; the target at $u=1$ is untouched.

**Corollary 8.2 (all critical scales for the spectral atom).** For $1\le k\le m-1$, if $\delta(h)/h^k\to\lambda\in(0,\infty)$, then

$$
\boxed{
\lim_{h\downarrow0}\mathcal R_h
=\mathcal C_{k+1}\!\left(b,\frac{\lambda s^k}{d_k(z)}\right).
}
\tag{8.10}
$$

For $k=0$, if $\delta(h)\to\lambda>0$, the limit is

$$
\mathcal C_1(b,\lambda)=\min\{1/2,b/2+\lambda\}.
\tag{8.11}
$$

**Proof.** By (8.4), the lower equalities in Theorem 8.1 are exactly equality of the first $k$ raw moments. Under these equalities,

$$
\int\phi_k\,d(\mu_+-\mu_-)
=(-1)^k s^{-k}\int u^{k+1}\,d(\mu_+-\mu_-).
$$

The evaluation condition holds at $k+1$ distinct points of $(0,b)$. Apply Theorem 8.1. For $k=0$, the elementary one-moment certificate $u-b/2$ and the compact pair
$\vartheta\delta_1+(1-\vartheta)\delta_0$, $\delta_b$, with $\vartheta=\min\{1,b+2\lambda\}$, give (8.11). $\square$

The useful dual formula is

$$
\mathcal C_n(b,\gamma)
=\min_{c_0,\ldots,c_n}
\left\{
\left\|g-\sum_{\ell=0}^nc_\ell u^\ell\right\|_{\infty,K_b}
+\gamma|c_n|
\right\}.
\tag{8.12}
$$

To justify it, repeat Theorem 5.1 for the compact moment image with observables $u,\ldots,u^n$ and error vector $(0,\ldots,0,\gamma)$. Approximate all zero coordinates by strictly positive errors, then use compactness of the primal pair set and the invertible polynomial evaluation matrix to bound the minimizing coefficients. This proves equality and attainment, including $\gamma=0$. No claim that the risk is a convex function of $\gamma$ is needed; indeed, (8.12) exhibits it as an infimum of affine functions of $\gamma$, hence as a concave, nondecreasing function.

### 9. Exact moment constants and the precision staircase

Let $T_n$ be the ordinary Chebyshev polynomial, defined by $T_n(\cos\vartheta)=\cos(n\vartheta)$. Write

$$
x_0=\frac2b-1,\qquad
\alpha=\operatorname{arsinh}\sqrt{a/s},\qquad
e_n=\frac1{1+T_n(x_0)}
=\frac12\operatorname{sech}^2(n\alpha).
\tag{9.1}
$$

The second equality holds because $x_0=1+2a/s=\cosh(2\alpha)$.

**Proposition 9.1 (exact moment observations).** For every $n\ge1$,

$$
\mathcal C_n(b,0)=e_n.
\tag{9.2}
$$

**Proof.** The polynomial

$$
p_n(u)=\frac{T_n(2u/b-1)}{1+T_n(x_0)}
\tag{9.3}
$$

has magnitude at most $e_n$ on $[0,b]$, while $1-p_n(1)=e_n$. It is an estimator based on the first $n$ moments and gives the upper bound.

For a lower pair, take the $n+1$ ordered Chebyshev extrema

$$
v_i=\frac b2\left(1-\cos\frac{i\pi}{n}\right),
\qquad 0\le i\le n,
$$

and the target point $1$. On these $n+2$ nodes $z_i$, the signed weights

$$
w_i=\frac{C}{\prod_{\ell\ne i}(z_i-z_\ell)},\qquad C>0,
\tag{9.4}
$$

annihilate every polynomial of degree at most $n$ by the highest-coefficient identity in Lagrange interpolation. Their signs agree with the residual $g-p_n$, including the positive sign at $1$. Constants are annihilated, so positive and negative total masses agree. Choose $C$ to make each one. Integration of the residual gives target gap $2e_n$. This proves the compact lower bound.

For an entirely finite physical construction, replace the node $v_0=0$ by $\eta\in(0,v_1)$ and use (9.4) at the perturbed nodes. The moment equalities remain exact and the alternating signs remain unchanged. The normalized target gap tends to $2e_n$ as $\eta\downarrow0$. Thus the same risk holds for physical spectra. $\square$

**Theorem 9.2 (sharp precision staircase).** Fix $m,a,s$ and the distinct offsets as in Section 8.

1. If $\delta(h)=o(h^{m-1})$, then $\mathcal R_h\to e_m$. This includes identically zero error.
2. If $0\le k\le m-2$, $\delta(h)=o(h^k)$, and $h^{k+1}=o(\delta(h))$, then

   $$
   \mathcal R_h\longrightarrow e_{k+1}.
   \tag{9.5}
   $$

For $k=0$, the first condition in part 2 means $\delta(h)\to0$.

**Proof.** For an upper bound in part 2, retain any $k+1$ offsets and use the exact-data rational certificate from Theorem 3.1 at their actual frequencies $s+h z_j$. Its bias tends to $e_{k+1}$. Its data coefficients are $O(h^{-k})$. Indeed, if the certificate is $p_h/D_h$, the numerator coefficients remain bounded as $h\to0$ by the explicit construction (3.2)–(3.4), whereas the residue formula is

$$
c_j(h)=\frac{p_h(-s_j(h))}{s_j(h)D_h'(-s_j(h))}.
$$

The denominator contains $k$ distinct pole differences, each proportional to $h$, and the other factors remain bounded away from zero. Thus the noise penalty is $O(\delta(h)h^{-k})=o(1)$. The same reasoning with all $m$ offsets proves the upper bound in part 1.

For the lower bound in part 1, noisy risk is at least noiseless risk. The formula (3.1), at the clustered but distinct frequencies, tends to $e_m$.

For part 2, choose a physical finite pair from Proposition 9.1 matching the first $k+1$ moments and with target gap arbitrarily close to $2e_{k+1}$. It annihilates $\phi_0,\ldots,\phi_k$ by (8.3). The response differences are therefore uniformly $O(h^{k+1})$, whereas $\delta(h)/h^{k+1}\to\infty$. The error boxes overlap for small $h$, and Lemma 2.1 gives the desired lower bound. Let the chosen target gap approach $2e_{k+1}$. $\square$

The staircase gives an exact all-estimator counterpart of noise amplification in numerical differentiation. If $m>1$, exact data followed by coalescence have limit $e_m$. Along a path with $h=o(\delta(h))$ and $\delta(h)\to0$, the same number of observations has limit $e_1$. These are different because $e_m< e_1$. The conclusion concerns deterministic coordinatewise errors, whose signs can be chosen adversarially. It does not describe averaging repeated independent stochastic measurements.

### 10. The complete first critical transition

**Theorem 10.1 (one exact moment and one noisy moment).** For $0< b<1$, define

$$
\gamma_0=\frac{b(1-b)}4,\qquad
\gamma_1=\frac{b(1-b)}2,\qquad
e_2=\frac{b^2}{2(2-b)^2}.
$$

Then

$$
\boxed{
\mathcal C_2(b,\gamma)=
\begin{cases}
\displaystyle e_2+\frac{4\gamma}{(2-b)^2},
&0\le\gamma\le\gamma_0,\\[6pt]
\displaystyle\frac{\gamma}{(1-b)^2+2\gamma},
&\gamma_0\le\gamma\le\gamma_1,\\[6pt]
\displaystyle\frac b2,
&\gamma\ge\gamma_1.
\end{cases}
}
\tag{10.1}
$$

**Proof: upper bounds.** The degree-two certificate (9.3) has leading coefficient $4/(2-b)^2$, so its error plus noisy-moment penalty gives the first branch as an upper bound. In the middle range, put

$$
r=b-\frac{2\gamma}{1-b}\in[0,b/2],\qquad
A=\frac1{(1-r)^2},\qquad
E=\frac{(b-r)^2}{2(1-r)^2},
$$

$$
p_r(u)=A(u-r)^2-E.
\tag{10.2}
$$

On $[0,b]$, its minimum is $-E$, its value at $b$ is $E$, and its value at zero is at most $E$, because $r\le b/2$. Also $p_r(1)=1-E$. Its risk is therefore at most

$$
E+\gamma A
=\frac{\gamma}{(1-b)^2+2\gamma}.
$$

In the last range, ignore the second moment and use $p_1(u)=u-b/2$, whose error is $b/2$.

**Middle and upper lower bounds.** For $r\in[0,b/2]$, let

$$
w=\frac{b-r}{1-r},\qquad
\mu_+=w\delta_1+(1-w)\delta_r,\qquad
\mu_-=\delta_b.
\tag{10.3}
$$

Both first moments equal $b$. Their second-moment difference is

$$
w+(1-w)r^2-b^2=(1-b)(b-r)=2\gamma.
$$

Their target gap is $w$, and
$w/2=\gamma/[(1-b)^2+2\gamma]$. This proves the middle branch. At $r=0$, the same compact pair has target gap $b$, second-moment difference $b(1-b)=2\gamma_1$, and remains feasible for every $\gamma\ge\gamma_1$. The physical moment-correction argument after (8.9), with an arbitrarily small common mixture, preserves exact first moments and the noisy inequality while approaching this gap. It applies also at $\gamma=\gamma_1$.

**Low-noise lower bound.** At $\gamma=0$, use the degree-two alternating pair from Proposition 9.1. Its positive support is $\{b/2,1\}$, its negative support is $\{0,b\}$, and its target gap is $2e_2$. At $\gamma=\gamma_0$, the middle pair (10.3) has $r=b/2$, second-moment difference $2\gamma_0$, and target gap $b/(2-b)$. Interpolate the positive measures and negative measures separately with coefficient $\gamma/\gamma_0$. Their first moments continue to agree; the second-moment difference is exactly $2\gamma$; and the target gap is the linear interpolation

$$
2\left(e_2+\frac{4\gamma}{(2-b)^2}\right).
$$

The compact lower bound follows. For $\gamma>0$, shrink the difference slightly and use physical moment correction; for $\gamma=0$, use the exact finite-node perturbation from Proposition 9.1. These constructions prove the physical supremal lower bounds. The branches agree at both endpoints by substitution. $\square$

For two offsets $(0,1)$, the best constant approximation to these two nodes gives $d_1=1/2$. Therefore, at squared frequencies $s,s+h$ with $\delta(h)/h\to\lambda$,

$$
\lim_{h\downarrow0}\mathcal R_h
=\mathcal C_2(b,2s\lambda).
\tag{10.4}
$$

The transitions occur at

$$
\lambda_0=\frac{a}{8(a+s)^2},\qquad
\lambda_1=\frac{a}{4(a+s)^2}.
\tag{10.5}
$$

This limiting law also follows by taking the corresponding limit in Theorem 6.1. The direct moment proof establishes the same constants without treating coincident frequencies as distinct exact observations.

### 11. The exact all-order redundancy threshold and local design

#### 11.1. When the highest moment ceases to improve the risk

The entire function $\mathcal C_n(b,\gamma)$ need not be written in elementary form to identify exactly when its last observation becomes redundant.

**Theorem 11.1 (sharp highest-moment redundancy threshold).** Let $n\ge2$, put $r=n-1$, and define the $r+1$ tail nodes

$$
v_i=\frac b2\left(1-\cos\frac{i\pi}{r}\right),\qquad 0\le i\le r.
$$

With $e_r$ from (9.1), set

$$
\Gamma_n=e_r\prod_{i=0}^r(1-v_i).
\tag{11.1}
$$

Then

$$
\boxed{
\mathcal C_n(b,\gamma)=e_{n-1}
\quad\Longleftrightarrow\quad
\gamma\ge\Gamma_n.
}
\tag{11.2}
$$

In particular, $\mathcal C_n(b,\gamma)< e_{n-1}$ for every $0\le\gamma<\Gamma_n$, and $\mathcal C_n(b,0)=e_n$.

**Proof.** The degree-$r$ certificate

$$
h_r(u)=\frac{T_r(2u/b-1)}{1+T_r(x_0)}
$$

has residual $+e_r$ at $u=1$. On the tail, the residual is $-e_rT_r(2u/b-1)$; its only points of magnitude $e_r$ are $v_0,\ldots,v_r$. In increasing order, the tail residual signs are $(-1)^{r+i+1}$.

Let $z_i=v_i$ for $0\le i\le r$, $z_{r+1}=1$, and

$$
W(u)=\prod_{i=0}^{r+1}(u-z_i).
$$

The signed weights $w_i=C/W'(z_i)$, with $C>0$, annihilate degrees at most $r$. Their signs match the residual, and their positive and negative masses agree. Normalize each mass to one, producing the old exact-$r$-moment optimal pair. Integrating the residual gives target gap $2e_r$, so its weight at the target is

$$
w_{r+1}=2e_r.
$$

Since $W'(1)=\prod_i(1-v_i)$, the normalization constant is

$$
C=2e_r\prod_{i=0}^r(1-v_i)=2\Gamma_n.
$$

Apply the Lagrange highest-coefficient identity to the monomial $u^{r+1}$. Its coefficient is one, hence

$$
\int u^{r+1}\,d(\mu_+-\mu_-)
=\sum_{i=0}^{r+1}w_i z_i^{r+1}=C=2\Gamma_n.
\tag{11.3}
$$

The oriented old optimal pair is unique. To prove this, suppose two probability measures match their first $r$ moments and have target gap $2e_r$. Equality in the residual upper bound forces the positive measure to be supported on the residual's $+e_r$ set and the negative measure on its $-e_r$ set. These sets are disjoint and consist exactly of the $r+2$ nodes above. The evaluation matrix of $1,u,\ldots,u^r$ at those nodes has rank $r+1$, so its nullspace is one-dimensional. Matching moments fixes the signed weights up to scale, and probability normalization fixes the scale. A common component is impossible because the two extremal sets are disjoint.

Ignoring the last observation always gives risk at most $e_r$. If $\gamma\ge\Gamma_n$, the unique old pair obeys the last-moment constraint by (11.3) and gives equality. Conversely, if $\gamma<\Gamma_n$ and the new compact risk equaled $e_r$, compactness of the feasible pair set would give a maximizer with target gap $2e_r$. Uniqueness would force the old pair, contradicting (11.3). Thus the inequality is strict. Proposition 9.1 gives the zero-noise value, and physical moment correction transfers the compact risk as already proved after (8.9). $\square$

Let $U_j$ denote the Chebyshev polynomial of the second kind. The threshold also has the closed forms

$$
\Gamma_n
=e_{n-1}\frac{b^n}{2^{2n-2}}(x_0^2-1)U_{n-2}(x_0),
\tag{11.4}
$$

and, on writing $x_0=\cosh\tau$,

$$
\Gamma_n=
\frac{b^n}{2^{2n-2}}\sinh\tau\,
\tanh\frac{(n-1)\tau}{2}.
\tag{11.5}
$$

For completeness, the product identity used here is

$$
\prod_{i=0}^r\left(x-\cos\frac{i\pi}{r}\right)
=2^{1-r}(x^2-1)U_{r-1}(x).
$$

Both sides have the same distinct roots and leading coefficient, including $r=1$. Rescaling $1-v_i$ proves (11.4). The identity
$U_{r-1}(\cosh\tau)=\sinh(r\tau)/\sinh\tau$, together with
$e_r=(1+\cosh(r\tau))^{-1}$, proves (11.5). In particular,

$$
\Gamma_2=\frac{b(1-b)}2,
\qquad
\Gamma_3=\frac{b^2(1-b)}{4(2-b)}.
\tag{11.6}
$$

For $1\le k\le m-1$, combining Theorems 8.1 and 11.1 at the critical scale $\delta\sim\lambda h^k$, the limiting $(k+1)$-st moment loses all improvement over $k$ exact moments precisely at

$$
\lambda_{\mathrm{loss}}=
\frac{d_k(z)\Gamma_{k+1}}{s^k}.
\tag{11.7}
$$

Below that positive threshold the limiting risk is strictly less than $e_k$. This is an exact threshold for the limiting experiment, not an elementary formula for every intermediate higher-order risk curve.

#### 11.2. The offset constant and Chebyshev design

Throughout this subsection, $k\ge1$; its critical-scale applications have $k\le m-1$. For exactly $k+1$ distinct offsets, the discrete approximation constant has a simple barycentric expression:

$$
d_k(z)=
\left(
\sum_{j=1}^{k+1}
\left|\frac1{\prod_{\ell\ne j}(z_j-z_\ell)}\right|
\right)^{-1}.
\tag{11.8}
$$

To prove it, let $\omega_j=1/\prod_{\ell\ne j}(z_j-z_\ell)$. The highest-coefficient functional of the interpolating polynomial is $\sum_j\omega_jr(z_j)$. For every monic polynomial $r$ of degree $k$,

$$
1=\sum_j\omega_jr(z_j)
\le\|r\|_{\{z_j\},\infty}\sum_j|\omega_j|.
$$

Equality is achieved by interpolating the values
$r(z_j)=d\operatorname{sign}(\omega_j)$, with $d=(\sum_j|\omega_j|)^{-1}$. The interpolant has leading coefficient one and is therefore $z^k-p(z)$ for a polynomial of degree at most $k-1$. This proves (11.8). For offsets $0,1,\ldots,k$, it gives

$$
d_k=\frac{k!}{2^k}.
\tag{11.9}
$$

If instead all offsets are constrained to $[-1,1]$, with $m\ge k+1$, then

$$
d_k(z)\le2^{1-k}.
\tag{11.10}
$$

The monic polynomial $2^{1-k}T_k$ proves the upper bound. Equality holds whenever the offset set contains all $k+1$ Chebyshev extrema $\cos(i\pi/k)$, $0\le i\le k$. Indeed, a monic polynomial having strictly smaller magnitude at all these extrema would differ from $2^{1-k}T_k$ by a degree-$(k-1)$ polynomial with alternating signs at $k+1$ ordered points. It would have at least $k$ distinct zeros, a contradiction. Existence of the minimizer in (8.5) then gives equality.

Maximizing $d_k$ minimizes the effective last-moment error $\lambda s^k/d_k$. Since $\mathcal C_{k+1}$ is nondecreasing in that error, designs containing the Chebyshev extrema are weakly optimal for the limiting risk at the prescribed scale, subject to the fixed offset interval. The Chebyshev node property is classical. Its role here is to translate the exact limiting experiment into a local measurement-design consequence. It is not a claim about globally optimal Matsubara schedules or designs in a simultaneous $m\to\infty$ limit.

### 12. Fixed-temperature Matsubara data at finite precision

This section closes the joint frequency-count and deterministic-noise problem for the same spectral class. It does not change the spectrum when the number of frequencies changes, impose a finite upper cutoff, or interpret deterministic errors as independent statistical samples. The preceding clustered-frequency limits remain separate results.

#### 12.1. Experiment and main theorem

Put $b=2\pi T>0$, $c=\Delta/b>0$, and rescale the spectral variable by $b^2$. The state class becomes
$$
X_c=\{0\}\cup[c^2,\infty),\qquad \mathcal P_c=\operatorname{Prob}(X_c).
$$
The data, target, and common error bound are
$$
f_j(t)=\frac{j^2}{j^2+t},\quad
F_j(\mu)=\int f_j(t)\,d\mu(t),\quad
\theta(\mu)=\mu(\{0\}),\quad |\eta_j|\le\delta .
\tag{M.1}
$$
Write $R_m(c,\delta)$ for (2.2) in this experiment, using the first $m$ positive indices. For an infinite transcript define
$$
R_\infty(c,\delta)=
\inf_{\widehat\theta:\mathbb R^{\mathbb N}\to\mathbb R}
\sup_{\substack{\mu\in\mathcal P_c\\
\eta\in[-\delta,\delta]^{\mathbb N}}}
\left|\widehat\theta\bigl((F_j(\mu)+\eta_j)_{j\ge1}\bigr)-\theta(\mu)\right|.
\tag{M.2}
$$
The infimum is over unrestricted maps; the constructive upper estimators below are finite-coordinate continuous maps. Restricting to product-Borel measurable estimators therefore leaves all the asserted upper and lower bounds valid.

Define
$$
S_n(c)=\sum_{k=1}^n\operatorname{arsinh}(c/k),\qquad
\rho_n(c)=e^{-2S_n(c)},\qquad
e_n(c)=\frac{2\rho_n(c)}{(1+\rho_n(c))^2}.
\tag{M.3}
$$
By Theorem 3.1, $R_n(c,0)=e_n(c)$. Put
$$
r_* = 3+2\sqrt2,\qquad
C_c=(1+c^2)e^{c^2},\qquad
n_\delta=\max\left\{1,\left\lceil\tfrac12\log(1/\delta)\right\rceil\right\}
\quad(0<\delta<1).
$$

**Theorem M1 (joint minimax law).** For every fixed $c>0$, every integer $m\ge1$, and $0<\delta<1$,
$$
\max\left\{e_m(c),\frac{e^{-c}}4\rho_{n_\delta}(c)\right\}
\le R_m(c,\delta)
\le
\min\left\{\frac12,
\min_{1\le n\le m}e_n(c)
 \left[1+\delta C_c n^{c^2}r_*^n\right]\right\}.
\tag{M.4}
$$
The noise-dependent lower bound is valid even for $R_\infty$. It has positive, normalized, finite-support spectral witnesses with no atom at infinity.

Consequently there exist positive constants $a_c,A_c,\delta_c$, depending only on $c$, such that
$$
a_c[1+\min\{m,\log(1/\delta)\}]^{-2c}
\le R_m(c,\delta)
\le A_c[1+\min\{m,\log(1/\delta)\}]^{-2c}
\tag{M.5}
$$
for all $m\ge1$ and $0<\delta\le\delta_c$. For the full infinite transcript,
$$
R_\infty(c,\delta)\asymp_c[\log(1/\delta)]^{-2c}
\quad\text{as }\delta\downarrow0.
\tag{M.6}
$$
These statements give matching orders and the exact power $2c$, rather than an exact leading minimax constant or an exact crossover location.

We prove the upper certificate, the positive-spectrum obstruction, and the joint limits separately. The all-frequency lower construction is essential: instability of one estimator alone would not prove (M.5).

#### 12.2. Coefficients of the exact-data certificate

Let $h_n=c_0+\sum_{j=1}^n c_j f_j$ be the rational certificate in (3.4), now with $a=c^2$ and $s_j=j^2$, and set $B_n=\sum_{j=1}^n|c_j|$.

**Lemma M2 (exact residues and exponential amplification).** With $A_j=\sqrt{c^2+j^2}$,
$$
|c_j|=
2e_n(c)\left(1+\frac{c^2}{j^2}\right)
\prod_{\substack{1\le k\le n\\k\ne j}}
\frac{(A_j+A_k)^2}{|j^2-k^2|}.
\tag{M.7}
$$
If
$$
D_n=\sum_{j=0}^n\binom nj^2\,2^j,
$$
then
$$
e_n(c)(D_n-1)\le B_n
\le e_n(c)C_c n^{c^2}(D_n-1)
\le e_n(c)C_c n^{c^2}r_*^n .
\tag{M.8}
$$
In particular,
$$
\lim_{n\to\infty}\frac{\log B_n}{n}=\log(3+2\sqrt2).
\tag{M.9}
$$

**Proof.** In (3.2), the pole $t=-j^2$ corresponds to $r=A_j$, and $dr/dt=-1/(2A_j)$. The residue of $\mathscr T$ is
$$
-2A_j^2\prod_{k\ne j}\frac{A_j+A_k}{A_j-A_k}.
$$
Multiplication by $e_n(-1)^n$ and division by the residue $j^2$ of $f_j$ gives (M.7), using
$$
|A_j-A_k|=\frac{|j^2-k^2|}{A_j+A_k}.
$$
The elementary product identity
$$
\prod_{k\ne j}\frac{j+k}{|j-k|}
=\frac{(n+j)!}{2(j!)^2(n-j)!}
\tag{M.10}
$$
and $A_j\ge j$ give the lower bound in (M.8). For the upper bound,
$$
\frac{A_j+A_k}{j+k}\le1+\frac{c^2}{2jk},
$$
so its squared product is at most
$$
\exp\left(\frac{c^2}{j}\sum_{k\ne j}\frac1k\right)
\le e^{c^2}n^{c^2}.
$$
Also $1+c^2/j^2\le1+c^2$.

To sum (M.10), Vandermonde's identity gives
$$
\sum_{j=0}^n\binom nj\binom{n+j}{j}
=\sum_{k=0}^n\binom nk^2\,2^{n-k}=D_n .
$$
For completeness, expand
$\binom{n+j}{j}=\sum_k\binom nk\binom jk$, and then use
$\binom nj\binom jk=\binom nk\binom{n-k}{j-k}$ before summing over $j$.
Finally, positivity and Cauchy-Schwarz give
$$
\frac{r_*^n}{n+1}\le D_n
\le\left[\sum_{j=0}^n\binom nj(\sqrt2)^j\right]^2=r_*^n.
\tag{M.11}
$$
Together with $e_n(c)\asymp_c(n+1)^{-2c}$, these inequalities prove (M.8) and (M.9). $\square$

The growth rate in (M.9) concerns this particular optimal exact-data certificate. It does not state that every estimator has these coefficients or that $1/\log r_*$ is the exact noisy minimax transition constant.

Using $h_n$ on the first $n\le m$ observations bounds the error by $e_n+\delta B_n$. The constant estimate $1/2$ gives the other upper option. Equation (M.8) proves the upper bound in (M.4).

#### 12.3. A signed Stieltjes witness with a physical spectral representation

**Lemma M3 (all-frequency hiding measure).** For $n\ge1$, define in the right half-plane
$$
G_n(w)=(-1)^n\frac{c}{c+w}e^{-w}
 \prod_{k=1}^n\frac{w-A_k}{w+A_k},
\qquad
H_n(z)=\frac{G_n(\sqrt{z+c^2})}{z}.
\tag{M.12}
$$
Use the principal square root on $\mathbb C\setminus(-\infty,-c^2]$. Then $H_n$ is the Stieltjes transform of the finite signed measure
$$
\sigma_n=\vartheta_n\delta_0+q_n(t)\,dt,\qquad
\vartheta_n=\frac12e^{-c}\rho_n(c)>0,
\tag{M.13}
$$
where the density on $t>c^2$ is
$$
q_n(t)=\frac{\operatorname{Im}G_n(i\sqrt{t-c^2})}{\pi t}.
\tag{M.14}
$$
More precisely,
$$
H_n(z)=\frac{\vartheta_n}{z}
 +\int_{c^2}^{\infty}\frac{q_n(t)}{z+t}\,dt .
\tag{M.15}
$$
The measure has zero total mass and
$$
|q_n(t)|\le\frac{c}{\pi t^{3/2}},\qquad
\|\sigma_n\|_{\mathrm{TV}}
\le\vartheta_n+\frac2\pi
<2 .
\tag{M.16}
$$

**Proof.** The factors in (M.12) have no poles in the closed right half-plane. When $\operatorname{Re}w\ge0$, the Blaschke factors have modulus at most one, $|e^{-w}|\le1$, and $|c+w|\ge|w|$. On a large circle $|z|=R>2c^2$, including the limiting banks of the slit,
$$
|H_n(z)|\le\sqrt2 c R^{-3/2}.
$$
Near $z=-c^2$, the function is bounded. The only pole off the slit is $z=0$, with residue
$$
G_n(c)=\frac12e^{-c}
 \prod_{k=1}^n\frac{A_k-c}{A_k+c}
=\frac12e^{-c}\rho_n(c).
$$
On the upper bank, $z=-t+i0$ and $\sqrt{z+c^2}=i\sqrt{t-c^2}$. Thus
$\operatorname{Im}H_n(-t+i0)=-\pi q_n(t)$; the lower boundary is its complex conjugate. Cauchy's formula on a keyhole contour, with the residue at zero included, now gives (M.15). The large-circle contribution vanishes by the displayed decay, and the circle around the branch endpoint vanishes by boundedness. These bounds also justify taking the limits of the two slit integrals.

On the cut, the exponential and every Blaschke factor have modulus one. Since
$|c+i\sqrt{t-c^2}|=\sqrt t$, (M.14) gives the density bound in (M.16). Its integral is $2/\pi$, so the Stieltjes integral is absolutely convergent away from the cut. Multiply (M.15) by positive real $z$ and let $z\to\infty$. Dominated convergence applies to the finite total variation measure, whereas $G_n(\sqrt{z+c^2})\to0$. Hence
$\vartheta_n+\int q_n(t)\,dt=0$. Finally $\vartheta_n<1/2$, which proves (M.16). $\square$

This construction uses a standard analytic product and Stieltjes inversion. The use made of it here is a quantitative spectral pair for this exact observation and target, not a claim to invent those analytic tools.

**Lemma M4 (positive probabilities and a uniform hidden transcript).** There exist $\mu_n^+,\mu_n^-\in\mathcal P_c$ with atom-mass difference $\vartheta_n$, with
$$
F_j(\mu_n^+)-F_j(\mu_n^-)=0\quad(1\le j\le n),
$$
and
$$
|F_j(\mu_n^+)-F_j(\mu_n^-)|
\le\frac12e^{-2\sqrt{n(n+1)}}\le\frac12e^{-2n}
\quad\text{for every }j>n.
\tag{M.17}
$$

**Proof.** Write $L_n=\sigma_n^+(X_c)=\sigma_n^-(X_c)<1$, and set
$$
\mu_n^\pm=\sigma_n^\pm+(1-L_n)\delta_{c^2}.
\tag{M.18}
$$
Both measures are nonnegative and normalized, their difference is $\sigma_n$, and their target difference is $\vartheta_n$. Equation (M.15) gives
$$
F_j(\mu_n^+)-F_j(\mu_n^-)=j^2H_n(j^2)=G_n(A_j).
$$
For $j\le n$, a factor vanishes. For $j>n$, use
$\log((1-x)/(1+x))\le-2x$ for $0\le x<1$ and $A_k\ge k$:
$$
|G_n(A_j)|
\le\frac{c}{c+A_j}
 \exp\left(-A_j-\frac{2\sum_{k=1}^nA_k}{A_j}\right)
\le\frac12\exp\left(-A_j-\frac{n(n+1)}{A_j}\right).
$$
Arithmetic-geometric mean yields (M.17), uniformly in every remaining index. $\square$

#### 12.4. Finite spectra with the same target gap

The preceding probabilities are already physical states in the specified model: they have no mass at infinity. The next step shows that the noise obstruction also has genuinely finite-support witnesses.

**Lemma M5 (uniform finite-support realization).** For every $0<\delta<1$, there are finite-support $\nu_\delta^+,\nu_\delta^-\in\mathcal P_c$ satisfying
$$
\theta(\nu_\delta^+)-\theta(\nu_\delta^-)=\vartheta_{n_\delta},
\qquad
\sup_{j\ge1}|F_j(\nu_\delta^+)-F_j(\nu_\delta^-)|
\le\frac32\delta<2\delta .
\tag{M.19}
$$

**Proof.** Take the pair from Lemma M4 with $n=n_\delta$. Its data discrepancies are at most $\delta/2$. For $t\ge c^2$,
$$
\sup_{j\ge1}|f_j'(t)|
\le\sup_{s>0}\frac{s}{(s+t)^2}
=\frac1{4t}\le\frac1{4c^2}.
\tag{M.20}
$$
For each measure, leave the atom at zero unchanged, move the tail above $M$ to $M$, and map $[c^2,M]$ onto a finite mesh with displacement at most $h$. These pushforwards preserve positivity, normalization, the gap, and the target atom. By (M.16) and (M.20), the error in every observation of either measure is at most
$$
\frac{h}{4c^2}+\frac{2c}{\pi\sqrt M}.
\tag{M.21}
$$
Choose
$$
h=c^2\delta,\qquad
M=\max\left\{c^2,\left(\frac{8c}{\pi\delta}\right)^2\right\}.
$$
Then (M.21) is at most $\delta/2$, proving (M.19). $\square$

This particular construction uses $O(\delta^{-3})$ mesh points and a largest dimensionless spectral point $O_c(\delta^{-2})$. These are sufficient construction bounds, not optimal support-complexity results. Each constructed spectrum has finite moments, but no common moment bound or fixed cutoff is asserted as $\delta\downarrow0$.

The midpoint of the two full observation sequences in (M.19) is admissible for both spectra. Every estimator, including one receiving the entire infinite sequence, must have error at least $\vartheta_{n_\delta}/2$ on one of them. The noiseless lower bound $e_m(c)$ remains valid because zero noise is permitted. This proves the lower bound in (M.4).

#### 12.5. Uniform joint order and explicit asymptotic brackets

**Proof of (M.5)-(M.6).** Corollary 4.1 gives
$$
e_n(c)\asymp_c(n+1)^{-2c},\qquad
\rho_n(c)\asymp_c(n+1)^{-2c}.
$$
The two lower terms in (M.4), together with
$n_\delta\asymp1+\log(1/\delta)$, therefore give the lower inequality in (M.5).

For an explicit upper selection put
$K_c=r_*2^{c^2}C_c>1$.
Since $n^{c^2}\le2^{nc^2}$ and $C_c\le C_c^n$,
$$
C_cn^{c^2}r_*^n\le K_c^n .
$$
For $L=\log(1/\delta)\ge2\log K_c$, choose
$$
n=\min\left\{m,\left\lfloor\frac{L}{2\log K_c}\right\rfloor\right\}.
$$
It is positive and comparable, with $c$-dependent constants, to $\min\{m,L\}$. The noise multiplier in (M.4) is at most $\sqrt\delta$. This proves the upper inequality in (M.5).

For (M.6), use the all-index lower pair in Lemma M5 and the finite-prefix upper estimator with the chosen $n$. No interchange of an infimum with $m\to\infty$, and no identity $R_\infty=\lim_mR_m$, is needed. $\square$

**Corollary M6 (nonsharp constants and a sufficient exact-data regime).** With $\mathcal C(c)$ as in (4.1),
$$
\begin{split}
\frac{e^{-2\mathcal C(c)}}4\left(\frac4e\right)^c
&\le
\liminf_{\delta\downarrow0}[\log(1/\delta)]^{2c}R_\infty(c,\delta),\\
\limsup_{\delta\downarrow0}[\log(1/\delta)]^{2c}R_\infty(c,\delta)
&\le
2e^{-2\mathcal C(c)}[\log(3+2\sqrt2)]^{2c}.
\end{split}
\tag{M.22}
$$
For any $m\to\infty$ and $\delta\to0$ satisfying
$$
\delta C_c m^{c^2}r_*^m\longrightarrow0,
\tag{M.23}
$$
one has $R_m(c,\delta)/e_m(c)\to1$.

**Proof.** The lower bound follows by substituting $n_\delta\sim L/2$ into (M.4) and $\rho_n\sim e^{-2\mathcal C(c)}n^{-2c}$. For the upper bound choose
$$
n=\left\lfloor\frac{L-(c^2+2)\log L}{\log r_*}\right\rfloor .
$$
For sufficiently large $L$, it is positive, $n/L\to1/\log r_*$, and
$\delta C_c n^{c^2}r_*^n=O_c(L^{-2})$.
The asymptotic formula for $e_n$ proves the second line of (M.22).
Finally $e_m\le R_m\le e_m[1+\delta C_cm^{c^2}r_*^m]$ proves the last assertion. $\square$

The constants in (M.22) need not coincide, and (M.23) is only a sufficient condition. No necessity or exact noisy transition constant is claimed.

#### 12.6. Known separated perturbations of the grid

The logarithmic exponent does not require perfectly integer sampling positions.

**Theorem M7 (bounded known grid perturbations).** Let $B\ge0$, $d>0$, and let a known infinite sequence $x_j$ satisfy
$$
x_1\ge d,\qquad x_{j+1}-x_j\ge d,\qquad |x_j-j|\le B
\quad(j\ge1).
\tag{M.24}
$$
Keep the same state class $\mathcal P_c$ and target, and replace the kernels by
$f_j^x(t)=x_j^2/(x_j^2+t)$.
Then, uniformly over all sequences satisfying (M.24),
$$
R_m^x(c,\delta)\asymp_{c,B,d}
[1+\min\{m,\log(1/\delta)\}]^{-2c}
\tag{M.25}
$$
for $m\ge1$ and sufficiently small positive $\delta$. The full-transcript risk has the corresponding logarithmic order.

**Proof.** Since $x_j\ge dj$, all poles are distinct and positive. Theorem 3.1 gives the exact-data radius with
$$
S_n^x(c)=\sum_{j=1}^n\operatorname{arsinh}(c/x_j).
$$
For $j\ge2B+1$, the derivative of $\operatorname{arsinh}(c/x)$ and the mean-value theorem give
$$
|\operatorname{arsinh}(c/x_j)-\operatorname{arsinh}(c/j)|
\le \frac{4cB}{j^2}.
$$
The finitely many earlier terms are uniformly bounded using $x_j\ge dj$. Thus
$S_n^x-c\log(n+1)$ is bounded in terms of $c,B,d$, and
$e_n^x\asymp_{c,B,d}(n+1)^{-2c}$.

Set $D^2=1+c^2/d^2$ and $K_0=D^2(1+B)/d$. With
$A_j^x=\sqrt{c^2+x_j^2}$, the residue formula is (M.7) with $j$ replaced by $x_j$. Moreover,
$$
\frac{(A_j^x+A_k^x)^2}{|x_j^2-x_k^2|}
\le D^2\frac{x_j+x_k}{|x_j-x_k|}
\le K_0\frac{j+k}{|j-k|}.
$$
Therefore
$$
B_n^x\le e_n^xD^2K_0^{n-1}(D_n-1).
$$
This exponential upper bound suffices for the same logarithmic truncation argument.

For the lower bound use (M.12) with $A_k=A_k^x$. The analytic representation, total variation bound, and positive-probability embedding are unchanged, while
$$
\sum_{k=1}^n A_k^x
\ge \frac{n(n+1)}2-Bn\ge\frac{n^2}4
\quad\text{if }n\ge\max\{1,\lceil4B\rceil\}.
$$
For every $j>n$, the corresponding transcript difference is at most
$$
\frac12\exp\left(-A_j^x-\frac{n^2}{2A_j^x}\right)
\le\frac12e^{-\sqrt2 n}.
$$
Choose
$$
n=\max\left\{1,\lceil4B\rceil,
\left\lceil\frac{\log(1/\delta)}{\sqrt2}\right\rceil\right\}.
$$
Its atom gap is $\tfrac12e^{-c}e^{-2S_n^x}\asymp_{c,B,d}(n+1)^{-2c}$.
The derivative estimate (M.20) holds for every positive squared frequency, so Lemma M5's finiteization also applies. These lower witnesses and the truncated upper estimates prove (M.25). $\square$

The frequencies in (M.24) are known exactly. The theorem does not model unknown frequency-calibration errors, vanishing separation, unbounded perturbations, or variation of $c,B,d$ with precision. Fixed shifts of the grid are included when they satisfy the stated positive-separation conditions; no new physical interpretation of an optical atom on a different field's frequency grid is implied.

#### 12.7. Resolution resources and an adaptive-reading obstruction

**Corollary M8 (frequency and precision resources).** At fixed $c>0$, a target error scale $\epsilon\downarrow0$ can be guaranteed by the first $m$ coordinates only if
$$
m\gtrsim_c\epsilon^{-1/(2c)},\qquad
\log(1/\delta)\gtrsim_c\epsilon^{-1/(2c)}.
\tag{M.26}
$$
Conversely, sufficiently large constants in these two requirements suffice. Thus the required deterministic precision is exponentially small in $\epsilon^{-1/(2c)}$, whereas the required prefix length has that power order.

**Proof.** Invert the two inequalities in (M.5), absorbing the additive one for small $\epsilon$. $\square$

These are information requirements in a deterministic experiment. No relation between $\delta$ and Monte Carlo repetitions, device cost, or computational time has been assumed. In physical units used here, $2c=\Delta/(\pi T)$; the known total spectral weight and error normalization must be restored as described in Section 2.

**Corollary M9 (a common-transcript noise obstruction).** The noise-dependent lower bound in (M.4) also holds for any procedure that adaptively reads coordinates of one full noisy Matsubara transcript, including procedures with arbitrarily many reads. With internal randomization, it holds for worst-case expected absolute error.

**Proof.** The pair from Lemma M5 admits the same full transcript, namely the coordinatewise midpoint. Every deterministic adaptive procedure receives the same values in both states. A randomized procedure, conditioned on this fixed transcript, has the same output distribution in both states. For any output $Z$,
$$
\mathbb E|Z-\theta(\nu_\delta^+)|
+\mathbb E|Z-\theta(\nu_\delta^-)|
\ge|\theta(\nu_\delta^+)-\theta(\nu_\delta^-)| .
$$
One of the two risks is therefore at least half the target gap. $\square$

This corollary is not a sharp finite-query noiseless adaptivity theorem and is not a confidence-probability statement. Repeated reads of a fixed transcript do not create independent observations.

#### 12.8. Interpretation and relation to earlier work

The noiseless power law $m^{-2c}$ becomes the precision law
$[\log(1/\delta)]^{-2c}$ when all positive fixed-temperature Matsubara data have bounded error. The same positive, normalized spectral class supports both statements. A lower construction whose differences are small at every unmeasured frequency rules out overcoming the noise floor merely by collecting more coordinates or changing the reconstruction algorithm.

Joint finite-data and noise limits in thermal analytic continuation predate this work: Cuniberti, De Micheli, and Viano [17] prove convergence of a regularized reconstruction in an appropriate function norm. No claim of the first joint limit is made here. The present theorem is a uniform all-estimator rate for an isolated spectral atom under a specified positive-probability class and deterministic coordinatewise error box. It is not a rate for their full Green-function reconstruction target.

Ying [18] develops fixed-temperature noisy Matsubara reconstruction algorithms with sparse or approximate-pole priors. Grabovsky [19] treats approximate Stieltjes data through least squares and certificates. Hovsepyan [20] studies optimal analytic continuation in reproducing-kernel Hilbert spaces. Derevyagin and Meynig [21] analyze rational approximation and illustrate logarithmic noise-limited order. General optimal recovery, coefficient penalties, rational products, and the idea of logarithmic instability are therefore established background. The candidate contribution here is the matching exponent for this precise atom functional, the full noisy-transcript lower pair realized by positive finite spectra, and the uniform joint and perturbed-grid conclusions.

The model has a known gap and normalization but no common upper spectral cutoff, common higher-moment bound, regularity constraint, or microscopic Hamiltonian realization requirement. Such restrictions may remove the adversarial spectra and change the rate. The atom represents optical spectral weight in the stated response convention, not a universal certificate of superconductivity. The constants in (M.22), exact finite-noise phase boundaries for general $m$, and stochastic observation models remain unresolved.

### 13. Reproducible checks and their evidentiary scope

The quantified claims in this manuscript are carried by the proofs. The accompanying computations provide exact examples and diagnostic comparisons. In particular, a finite floating-point grid cannot by itself certify a continuum inequality or an extremum on an unbounded spectral domain.

#### 13.1. Preserved two-frequency checks

The following results are preserved from the preceding manuscript. They have not been relabeled as new executions in the present continuation. The two-frequency reproduction bundle records the following checks.

| Check | Actual scope | Result and limitation |
|---|---|---|
| Rational arithmetic for compact pairs | 10 parameter cases, covering exact coordinates, fixed and moving branches, boundaries, single-coordinate selection, and saturation | The displayed pairs satisfy probability, observation, and target identities exactly; cases containing infinity are compact certificates |
| Rational arithmetic for physical pairs | 28 finite physical pairs, hence 56 spectra; 32 checks of coordinates with zero tolerance | All positivity, normalization, leakage-budget, exact-moment, and target-gap assertions pass without a floating tolerance |
| Two-probability primal linear programs | 72 floating-point cases; supports contain endpoints, a logarithmic grid, and the analytically predicted moving contact | Maximum absolute discrepancy from the formula is approximately $2.78\times10^{-16}$; maximum normalization residual is approximately $3.34\times10^{-13}$, and maximum noise-box violation approximately $3.61\times10^{-16}$ |

The primal programs implement a formulation different from the affine upper-certificate calculation, but their support includes the predicted analytic contact. They are not a blind discovery of the worst support, an independent author review, or a proof for all parameters. The finite physical examples directly check the correction mechanism used to preserve zero-error coordinates. The symbolic derivations and the all-parameter proofs remain necessary outside the tested cases.

The supporting finite-check records include two_frequency_primal_checks.py, finiteization_exact.py and two_frequency_figures.py, together with exact outputs and parameter records. Their original commands and dependency descriptions belong to those supporting records. The noiseless rational and finite-pair conclusions are proved in Sections 2–4; the mathematical arguments do not depend on running historical scripts.

**Illustration of the two-frequency formulas.** At a = 1, s1 = 3 and s2 = 8, the analytic regions distinguish fixed, moving, single-coordinate and constant certificates. Under a common error bound, the minimum of the noiseless-certificate guarantee and 1/2 uses the constant estimator on its plateau; it does not assert that the original affine estimator's own error is capped at 1/2. These are evaluations of the proved formulas, not experimental data or an additional proof.

#### 13.2. Checks of the fixed-temperature theorem

The new numerical bundle distinguishes exact finite instances from floating-point diagnostics. The theorem for all $c,m,\delta$ and all frequencies is proved in Section 12; the following checks do not replace those proofs.

| Check | Actual scope | Interpretation |
|---|---|---|
| Symbolic residue reconstruction and combinatorial bounds | 8 rational parameter/degree cases and $1\le n\le50$; 1,361 exact assertions | Independently reconstructs the rational certificate rather than assuming the residue formula being tested |
| Exact recheck of finite positive LP witnesses | 40 parameter cases; 992 observed-coordinate inequalities | Floating-point LP candidates are converted to rational probabilities and contracted by an exactly checked common-mixture factor; resulting lower witnesses are exact for those finite experiments |
| Signed Stieltjes witness quadrature | 12 choices of $c,n$; 114 transform comparisons | Oscillatory quadrature agrees with the analytic transform to about $1.2\times10^{-14}$; total-mass residual is about $1.1\times10^{-15}$. This is a diagnostic, not a proof of an infinite integral identity |
| Finite-precision bracket plot | $c=1,2$, $m=64$, a range of $\delta$ | Shows certified analytic inequalities and finite-instance rational lower bounds; it is not an exact minimax risk curve |

The LP grid contains 1,800 tail locations from $a$ to $10^8a$, in addition to the zero atom. Positivity and total mass are checked using rational arithmetic after separately normalizing the two extracted measures. Mixing both with the same atom at $a$ enforces every finite error-box inequality exactly. The support-grid search alone supplies neither an upper bound nor an infinite-coordinate witness. The upper bound in the figure instead uses the proved rational certificate; its all-frequency lower line uses the analytic witness of Section 12.

As examples of finite-coordinate lower bounds, for $c=1$, $m=64$, and $\delta=10^{-2},10^{-4},10^{-6},10^{-8}$, the exact rational witnesses give radii at least $0.1367912,\ 0.0335211,\ 0.0139900,\ 0.0075575$, respectively (numbers rounded downward). These values concern normalized atom mass, not relative error in an experimental conductivity. They illustrate that collecting a sizable prefix does not by itself remove the precision constraint.

The scripts check_residue_exact.py, verify_lp_witnesses.py, and check_continuous_witness.py are in code/; their data and machine-readable outputs are in results/. REPRODUCTION.md records commands, versions, exact scope, and the distinction between source computations and layout-only reruns.

**Illustration of the Matsubara bounds.** With 64 Matsubara frequencies, truncated exact-data certificates give attainable upper guarantees, the analytic construction gives lower bounds, and exactly checked rational finite spectra give additional finite-experiment lower witnesses. These bounds bracket the generally unknown exact risk. The parameter and arithmetic records belong to the supporting checks; the quantified theorem follows from the written proof.

### 14. Interpretation, limitations, and remaining questions

The two-frequency theorem distinguishes three mechanisms that a fixed-coefficient error estimate combines. At small errors, the noiseless alternation pattern remains optimal. At intermediate errors, the upper certificate changes together with a finite, positive matching spectrum. Beyond an exact boundary, using both coordinates cannot improve on the best single-coordinate guarantee. Complete saturation is a separate event, characterized in any dimension by (5.5). These conclusions concern the worst possible observation and state, not a promise that every observed dataset has the same uncertainty interval.

The clustered-frequency result explains exactly which moment order survives at a given precision scale. Its scope is a general imaginary-frequency observation oracle with adjustable squared frequencies $s+h z_j$. At a fixed temperature, positive Matsubara frequencies lie on a fixed discrete grid, so they cannot realize arbitrary fixed offsets around a fixed $s$ with $h\downarrow0$. The precision staircase is therefore not automatically a fixed-temperature Matsubara sample-budget law or an experimentally implementable query schedule. The noiseless Matsubara-prefix theorem in Section 4 and the joint finite-precision theorem in Section 12 are separate results. The latter works on one fixed-temperature grid and allows the prefix length to grow; it does not rely on realizing the clustered experiment.

All clustered limits fix $m,a,s$, and the offsets. Their constants are not claimed uniform when the number of observations grows, the gap closes, offsets merge with one another, or the normalization changes. The compact limiting maximizers may vary with the precision scale; the theorem does not require one fixed physical pair to realize every scale. Supremal physical lower bounds also do not imply that a single finite spectrum attains every compact optimum.

The normalization, gap, leakage allowance, and error box are externally specified inputs. The model permits arbitrary positive Borel spectra, including atoms and no known upper cutoff. An imposed frequency cutoff, smoothness condition, finite-source model, higher moments, or a microscopic Hamiltonian may remove the adversarial spectra and lower the minimax risk. Conversely, failure of the gap or error assumptions can invalidate the stated guarantee. No claim is made that these prior quantities can be certified from the same finite observations.

The equal error bound in Section 12 is imposed on $F_j=\int j^2/(j^2+t)\,d\mu$. For unnormalized Stieltjes coordinates $G_j=F_j/j^2$, it corresponds to bounds $\delta/j^2$, not a common error bound in $G_j$. Any other measured response convention must carry its normalization and uncertainty through explicitly.

The results are deterministic. They neither supply statistical confidence levels nor incorporate covariance, stochastic dependence, or repeated-sample costs. They identify an optical atom within the stated response convention, without establishing superconductivity, superfluid stiffness, or performance for a particular material. The phase diagram and other numerical curves evaluate theorems; they do not constitute experimental validation.

The specific mathematical conclusions should be assessed after deducting the established methods. General minimax diameter arguments, affine duality, positive-measure optimization, rational alternation, and semidefinite representations are classical. Earlier analytic-recovery work already establishes precision-dependent usefulness of information and exact noisy two-point examples [14,15]. The statements supplied here are the particular complete heterogeneous two-frequency law, its positive physical witnesses and leakage scaling, the precise clustered positive-spectrum limiting experiment, and its explicit constants and redundancy thresholds. Section 12 adds the uniform two-parameter Matsubara law, the infinite-transcript noise obstruction realized by finite positive spectra, and stability under known bounded separated-grid perturbations. Their importance and priority require comparison at that level of specificity. The incomplete full-text comparison with [11] remains a limitation. Source [12] was inspected on a mirror, with its stochastic observation geometry kept distinct; no unproved reduction or global novelty certificate is asserted.

Questions left unresolved in this manuscript include an elementary description of all higher-order critical curves, an elementary general noisy leakage law, exact leading minimax constants and exact crossover locations for the large-prefix Matsubara experiment, rates under a common upper cutoff or moment budget, and design under an experimentally justified stochastic or computational cost model. These are boundaries of the present results, not claims that a particular public open problem has been solved.

### Appendix A. Exact finite semidefinite formulations

This appendix gives finite optimization descriptions when an elementary risk formula is not available. The underlying duality and univariate positivity representations are established methods [2,3,9]. Exactness refers to the mathematical optimization problem; it does not mean that an arbitrary floating-point solver output is a certified exact answer.

#### A.1. Hard-gap bounded-noise risk

Let $D(t)=\prod_j(t+s_j)$. Every $h\in V_m$ is $h=p/D$, with $\deg p\le m$, and its nonconstant coefficients satisfy

$$
c_j=\frac{p(-s_j)}{s_jD'(-s_j)}.
\tag{A.1}
$$

This follows by comparing residues at $-s_j$, since the residue of $c_jf_j$ is $c_js_j$. Theorem 5.1 is therefore exactly the minimization of

$$
r+\sum_j\varepsilon_jv_j
\tag{A.2}
$$

over $p,r,v$, subject to

$$
|D(0)-p(0)|\le rD(0),\qquad
v_j\ge\pm\frac{p(-s_j)}{s_jD'(-s_j)},
\tag{A.3}
$$

and

$$
rD(t)+p(t)\ge0,\qquad rD(t)-p(t)\ge0
\quad(t\ge a).
\tag{A.4}
$$

The atom constraint enforces the uniform error at the target; the two tail constraints enforce it everywhere else, including the limiting value at infinity.

For a polynomial $P$ of degree at most $m$, nonnegativity on $[0,\infty)$ is equivalent to the following finite Gram representations. Set $v_n(x)=(1,x,\ldots,x^n)^{\mathsf T}$. If $m=2n$, then

$$
P(x)=v_n(x)^{\mathsf T}Av_n(x)
+xv_{n-1}(x)^{\mathsf T}Bv_{n-1}(x),
\qquad A\succeq0,\ B\succeq0.
\tag{A.5}
$$

If $m=2n+1$, then

$$
P(x)=v_n(x)^{\mathsf T}Av_n(x)
+xv_n(x)^{\mathsf T}Bv_n(x),
\qquad A\succeq0,\ B\succeq0.
\tag{A.6}
$$

Here is a completeness proof. If $P(x)\ge0$ for $x\ge0$, the polynomial $P(y^2)$ is nonnegative on the whole real line. Its real roots have even multiplicity, and its nonreal roots occur in conjugate pairs. Factoring and selecting one root from each conjugate pair expresses it as $A_0(y)^2+B_0(y)^2$, with real polynomials of degree at most $m$; the zero polynomial is immediate. Average this identity under $y\mapsto-y$. The even and odd parts of each polynomial separate into squares. Writing each even part as a polynomial in $y^2$ and each odd part as $y$ times such a polynomial yields

$$
P(x)=\sum_\ell A_\ell(x)^2+x\sum_\ell B_\ell(x)^2.
$$

The degree bounds are $\deg A_\ell\le n,\deg B_\ell\le n-1$ for even $m$, and both at most $n$ for odd $m$. Sums of squares are equivalent to positive semidefinite Gram matrices. The converse is immediate from the displayed representations.

Apply these forms to (A.4) after $x=t-a$. Matching polynomial coefficients is linear in all decision variables. Together with (A.2)–(A.3), this is an exact finite semidefinite program, with absolute values represented by the variables $v_j$. No discretization of the spectral half-line is used.

#### A.2. Arbitrary-frequency leakage and bounded errors

For general $m$, let $h(t)=\sum_jc_jf_j(t)$; an intercept will be chosen by centering the bias range. Introduce real $B_+,B_-$ and nonnegative $\lambda_+,\lambda_-$. The exact leakage risk is the minimum of

$$
\frac{B_++B_-+\kappa(\lambda_++\lambda_-)}2
+\sum_j\varepsilon_j|c_j|
\tag{A.7}
$$

subject to

$$
1-h(0)\le B_+,
\qquad h(0)-1\le B_-,
\tag{A.8}
$$

$$
-h(t)\le B_+,
\qquad h(t)\le B_-
\quad(t\in[a,\infty]),
\tag{A.9}
$$

$$
-h(t)\le B_++\lambda_+,
\qquad h(t)\le B_-+\lambda_-
\quad(t\in[0,a]).
\tag{A.10}
$$

The endpoint $t=0$ in (A.10) is the non-target label $0^+$; it is deliberately distinct from (A.8). The other endpoint is likewise the closure of the leakage interval.

**Proof of the exact formulation.** For any continuous function $\psi$ on the labeled compactification, let $M_0$ be its maximum on the target and tail, and $M_1$ its maximum on the leakage component. A probability measure with leakage mass at most $\kappa$ has maximum possible $\psi$-integral

$$
M_0+\kappa\max\{M_1-M_0,0\}
=\min_{\substack{B\ge M_0,\ \lambda\ge0\\B+\lambda\ge M_1}}
(B+\kappa\lambda).
\tag{A.11}
$$

The first equality follows by choosing how much mass, between zero and $\kappa$, to place at the better component maximum. The second follows by taking $B=M_0$ and $\lambda=\max\{M_1-M_0,0\}$; increasing $B$ cannot decrease the objective below this value for $0\le\kappa\le1$.

Apply (A.11) to $\psi=g-h$ and $-\psi$. Equations (A.8)–(A.10) are precisely their two budget-dual constraints. Centering the maximum and minimum integrated biases gives half their sum, namely the first term in (A.7). Noise contributes the remaining coefficient penalty.

For equality with the risk over all estimators, take the compact convex image of the leakage-constrained probabilities under $(F,\theta)$, apply the diameter principle, and repeat the finite-dimensional support-function proof of Theorem 5.1. Strictly positive errors give strong duality. Zero errors follow by the same positive perturbation and compactness argument. Coefficients can again be bounded: the hard-gap probabilities form a subclass, so a bounded bias width bounds the oscillation of $g-h$ on $\overline X_a$; its value at infinity is zero because $h(\infty)=0$. Values at fixed independent tail points then bound all coefficients. The multipliers in (A.11) may be chosen from the corresponding finite component maxima, so minimizers exist. Finally, Lemma 2.3 transfers the compact diameter to physical finite spectra. This proves (A.7)–(A.10). $\square$

Multiplying (A.9)–(A.10) by the positive polynomial $D$ reduces them to polynomial nonnegativity on a half-line or on $[0,a]$. The half-line forms are (A.5)–(A.6). The interval forms, for degree at most $2n$, are

$$
P(t)=\sigma_0(t)+t(a-t)\sigma_1(t),
\quad \deg\sigma_0\le2n,\quad \deg\sigma_1\le2n-2,
\tag{A.12}
$$

and, for degree at most $2n+1$,

$$
P(t)=t\sigma_0(t)+(a-t)\sigma_1(t),
\quad \deg\sigma_0,\deg\sigma_1\le2n,
\tag{A.13}
$$

where each $\sigma_i$ is a sum of squares. To prove completeness, transform

$$
Q(x)=(1+x)^mP\!\left(\frac{ax}{1+x}\right),
$$

which is nonnegative on $[0,\infty)$. Apply the half-line representation and substitute $x=t/(a-t)$. Multiplication by $(a-t)^m/a^m$ produces (A.12) for even $m$ and (A.13) for odd $m$; the cleared factors are polynomials with the stated degree bounds. The identity extends to the endpoint by polynomial continuity. These forms again give finite positive semidefinite Gram constraints. The result is an exact finite characterization for arbitrary $m,\kappa,\varepsilon$, without asserting the elementary scaling (7.2) beyond the cases proved in the main text.

### References

1. J. Fei, C.-N. Yeh, and E. Gull, “Nevanlinna Analytical Continuation,” *Physical Review Letters* **126**, 056402 (2021). [doi:10.1103/PhysRevLett.126.056402](https://doi.org/10.1103/PhysRevLett.126.056402).

2. R. Abbott, S. Fields, W. I. Jay, P. Oare, and M. Saccardi, “Causal bootstrap: Bounding smeared spectral functions from nonperturbative Euclidean data,” *Physical Review D* **114**, 074510 (2026). [doi:10.1103/m9kj-y6t3](https://doi.org/10.1103/m9kj-y6t3); [author full text](https://arxiv.org/html/2605.20509v1).

3. W. I. Jay and M. Saccardi, “Kernel transformations and bounds for smeared spectral functions,” *Physical Review D* **114**, 094510 (2026). [doi:10.1103/f4h2-pg8m](https://doi.org/10.1103/f4h2-pg8m).

4. D. J. Scalapino, S. R. White, and S. C. Zhang, “Superfluid density and the Drude weight of the Hubbard model,” *Physical Review Letters* **68**, 2830 (1992). [doi:10.1103/PhysRevLett.68.2830](https://doi.org/10.1103/PhysRevLett.68.2830).

5. T. S. Mardvilko, “Uniform rational approximation of the odd and even Cauchy transforms,” *Sbornik: Mathematics* **216**(2), 239–256 (2025). [doi:10.4213/sm10116e](https://doi.org/10.4213/sm10116e).

6. A. L. Lukashov, “On Chebyshev-Markov Rational Functions over Several Intervals,” *Journal of Approximation Theory* **95**, 333–352 (1998). [doi:10.1006/jath.1997.3225](https://doi.org/10.1006/jath.1997.3225). Metadata and abstract were checked; no theorem-level full-text comparison is claimed here.

7. T. Cea, D. Bucheli, G. Seibold, L. Benfatto, J. Lorenzana, and C. Castellani, “Optical excitation of phase modes in strongly disordered superconductors,” *Physical Review B* **89**, 174506 (2014). [doi:10.1103/PhysRevB.89.174506](https://doi.org/10.1103/PhysRevB.89.174506).

8. U. S. Pracht et al., “Optical signatures of the superconducting Goldstone mode in granular aluminum: Experiments and theory,” *Physical Review B* **96**, 094514 (2017). [doi:10.1103/PhysRevB.96.094514](https://doi.org/10.1103/PhysRevB.96.094514).

9. D. Bertsimas and I. Popescu, “Optimal Inequalities in Probability Theory: A Convex Optimization Approach,” *SIAM Journal on Optimization* **15**(3), 780–804 (2005). [doi:10.1137/S1052623401399903](https://doi.org/10.1137/S1052623401399903).

10. A. B. Kuzmenko, D. van der Marel, F. Carbone, and F. Marsiglio, “Model-independent sum rule analysis based on limited-range spectral data,” *New Journal of Physics* **9**, 229 (2007). [doi:10.1088/1367-2630/9/7/229](https://doi.org/10.1088/1367-2630/9/7/229).

11. M. Barnsley, “The bounding properties of the multipoint Padé approximant to a series of Stieltjes on the real line,” *Journal of Mathematical Physics* **14**, 299–313 (1973). [doi:10.1063/1.1666314](https://doi.org/10.1063/1.1666314). Full text was not obtained; possible direct overlap remains unresolved.

12. R. Abbott, C. X. Davis, S. Fields, W. I. Jay, P. Oare, and M. Saccardi, “Positivity, Noise, and Cones,” [arXiv:2611.23982](https://arxiv.org/abs/2611.23982) (2026). The 33-page author manuscript was inspected at a [public mirror](https://borowiecki.dev/pdf/2611.23982); official-file byte identity was not verified. Comparisons concern its stated Gaussian moment-cone experiment.

13. S. Fields and N. Christ, “Nevanlinna-Pick interpolation from uncertain data,” *Physical Review D* **113**, 054502 (2026). [doi:10.1103/brwx-k3xf](https://doi.org/10.1103/brwx-k3xf); [author full text](https://arxiv.org/html/2510.12136v2).

14. K. Yu. Osipenko, “Best methods for approximating analytic functions given with an error,” *Mathematics of the USSR-Sbornik* **46**(3), 353–374 (1983); Russian original, 1982. [doi:10.1070/SM1983v046n03ABEH002939](https://doi.org/10.1070/SM1983v046n03ABEH002939); [official English full-text entry](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=eng&paperid=2256&what=fullteng).

15. K. Yu. Osipenko and M. I. Stessin, “On some problems of optimal recovery of analytic and harmonic functions from inaccurate data,” *Journal of Approximation Theory* **70**(2), 206–228 (1992). [doi:10.1016/0021-9045(92)90085-3](https://doi.org/10.1016/0021-9045(92)90085-3); [author full text](https://osipenko.rstu.ru/Trudy/Some.pdf).

16. P. Liu and H. Ammari, “Super-resolution of positive near-colliding point sources,” *Information and Inference* **12**(4), 3087–3111 (2023). [doi:10.1093/imaiai/iaad048](https://doi.org/10.1093/imaiai/iaad048); [institutional report](https://www.sam.math.ethz.ch/sam_reports/reports_final/reports2023/2023-03.pdf).

17. G. Cuniberti, E. De Micheli, and G. A. Viano, “Reconstructing the Thermal Green Functions at Real Times from Those at Imaginary Times,” *Communications in Mathematical Physics* **216**(1), 59–83 (2001). [doi:10.1007/s002200000324](https://doi.org/10.1007/s002200000324); [author full text](https://arxiv.org/pdf/cond-mat/0109175).

18. L. Ying, “Analytic continuation from limited noisy Matsubara data,” *Journal of Computational Physics* **469**, 111549 (2022). [doi:10.1016/j.jcp.2022.111549](https://doi.org/10.1016/j.jcp.2022.111549); [author full text](https://web.stanford.edu/~lexing/matsubara.pdf).

19. Y. Grabovsky, “Reconstructing Stieltjes Functions from Their Approximate Values: A Search for a Needle in a Haystack,” *SIAM Journal on Applied Mathematics* **82**(4), 1135–1166 (2022). [doi:10.1137/21M1392279](https://doi.org/10.1137/21M1392279); [author full text](https://sites.temple.edu/yury/files/2023/06/Stieltjes.pdf).

20. N. Hovsepyan, “On the optimal analytic continuation from discrete data,” *Houston Journal of Mathematics* **48**(2), 281–293 (2022). [author manuscript](https://arxiv.org/abs/2106.01471).

21. M. Derevyagin and M. Meynig, “A remark on Chebyshev rational functions, multipoint Padé approximants and Noise,” [arXiv:2606.13965v2](https://arxiv.org/abs/2606.13965) (2026). The 24-page author manuscript was inspected at a [public mirror](https://arxiv.cnoctave.top/pdf/2606.13965); official-file byte identity was not verified.


---

## Part II. Tail budgets and a fixed complete moment fiber

### T.1. Model and an admissible tail envelope

Fix $c>0$, put $a=c^2$, and retain the original observations
$$
X_c=\{0\}\cup[a,\infty),\qquad
f_j(t)=\frac{j^2}{j^2+t},\qquad
F_j(\mu)=\int f_j\,d\mu,\qquad
\theta(\mu)=\mu(\{0\}).
$$
Let $\Phi:X_c\to[0,\infty)$ satisfy $\Phi(0)=0$. On $[a,\infty)$, assume it is nondecreasing and continuously differentiable on every compact interval. Assume
$$
\mathcal J_\Phi=\int_0^\infty
\frac{\log(1+\Phi(a+u^2))}{1+u^2}\,du<\infty.                 \tag{T.1}
$$
The prior class, for a fixed $M>0$, is
$$
\mathcal P_{\Phi,M}
=\{\mu\in\operatorname{Prob}(X_c):\int\Phi\,d\mu\le M\}.       \tag{T.2}
$$
All constants below may depend on $c,\Phi,M$, but not on the prefix length, precision, or measurement budget. The prior is fixed before precision tends to zero. It is an additional assumption, not an inference about a material from the same observations.

Write $R_m^{\Phi,M}(c,\delta)$ for the deterministic minimax absolute risk over (T.2), with the first $m$ observations and errors bounded by $\delta$ in each normalized coordinate. The definition of $R_\infty^{\Phi,M}$ uses the whole infinite sequence. The infimum is over all estimators. Define, as in the baseline,
$$
A_j=(c^2+j^2)^{1/2},\quad
\rho_n=\prod_{k=1}^n\frac{A_k-c}{A_k+c},\quad
e_n=\frac{2\rho_n}{(1+\rho_n)^2},\quad
n_\delta=\max\{1,\lceil\tfrac12\log(1/\delta)\rceil\}.
$$

**Theorem T1 (tail-budget persistence).** For every envelope satisfying (T.1) and every $M>0$, there is a constant $b_{\Phi,M,c}>0$ such that, for every $m\ge1$ and $0<\delta<1$,
$$
R_m^{\Phi,M}(c,\delta)\ \ge\
b_{\Phi,M,c}\max\{\rho_m,\rho_{n_\delta}\}.                  \tag{T.3}
$$
The second term also lower-bounds the risk for the entire infinite transcript. For $\delta>0$, its lower bound can be witnessed by finite positive spectra that satisfy the same fixed budget. Together with the unchanged baseline affine upper bound, this gives
$$
R_m^{\Phi,M}(c,\delta)
\asymp_{c,\Phi,M}[1+\min\{m,\log(1/\delta)\}]^{-2c},          \tag{T.4}
$$
uniformly in $m\ge1$ for sufficiently small $\delta>0$, and
$$
R_\infty^{\Phi,M}(c,\delta)
\asymp_{c,\Phi,M}[\log(1/\delta)]^{-2c}.                     \tag{T.5}
$$
Also $R_m^{\Phi,M}(c,0)\asymp_{c,\Phi,M}(m+1)^{-2c}$.

Thus the additional tail budget does not improve the asymptotic exponent for this experiment. It can change constants substantially. The theorem makes no assertion at weights failing (T.1), nor does it assert that (T.1) is a necessary criterion for persistence.

### T.2. A classical half-plane outer multiplier

The analytic multiplier in the proof is a standard outer-function construction. We give its formula and the required boundary calculation so that the application does not depend on an unstated analytic-class equivalence.

Set
$$
h(u)=\log(1+\Phi(a+u^2))\quad(u\ge0),\qquad
Q(w)=\frac2\pi\int_0^\infty\frac{w\,h(u)}{w^2+u^2}\,du,
\qquad E(w)=e^{-Q(w)},\quad \operatorname{Re}w>0.            \tag{T.6}
$$
For a compact set of $w$'s in the open right half-plane, the integrand and all its $w$-derivatives are dominated at infinity by a constant times $h(u)/(1+u^2)$. There are no poles on the integration line. Local boundedness of $h$ handles finite intervals. Hence the integral defines a holomorphic function.

For $w=x+iy$, $x>0$, the real part can be written as the Poisson integral
$$
\operatorname{Re}Q(x+iy)=
\frac1\pi\int_{-\infty}^{\infty}
\frac{x\,h(|u|)}{x^2+(y-u)^2}\,du\ge0.                    \tag{T.7}
$$
Consequently $|E(w)|\le1$. The real coefficients imply
$E(\overline w)=\overline{E(w)}$. At the positive real point $c$,
$$
E(c)=\exp\left[-\frac{2c}{\pi}\int_0^\infty
\frac{h(u)}{c^2+u^2}\,du\right]\in(0,1].                  \tag{T.8}
$$
The finiteness follows because $c>0$ is fixed and the denominators in (T.1) and (T.8) are comparable.

For every $v>0$, local $C^1$ regularity allows a boundary value at $w=iv$. In the imaginary part, subtract $h(v)$ around $u=v$; the remaining local numerator is $O(|u-v|)$, so the principal value exists. Away from $v$ there is ordinary convergence, and the paired kernel in (T.6) is $O(h(u)/u^2)$ at infinity. In the real part, the approximate-identity calculation in (T.7) gives $h(v)$. Thus
$$
|E(iv)|=e^{-h(v)}
=\frac1{1+\Phi(a+v^2)}.                                  \tag{T.9}
$$
One may instead use almost-everywhere Poisson boundary limits, which give exactly the same measure identities below. All estimates are independent of any derivative growth of $\Phi$ at infinity.

### T.3. A signed spectral difference with uniform tail control

For $n\ge1$, let
$$
G_n(w)=(-1)^n E(w)\frac{c}{c+w}e^{-w}
\prod_{k=1}^n\frac{w-A_k}{w+A_k},\qquad
H_n(z)=\frac{G_n(\sqrt{z+c^2})}{z},                         \tag{T.10}
$$
where the square root is the principal branch on
$\mathbb C\setminus(-\infty,-c^2]$. Define
$$
\vartheta_n=\frac12 e^{-c}E(c)\rho_n,\qquad
q_n(t)=\frac{\operatorname{Im}G_n(i\sqrt{t-c^2})}{\pi t},
\quad t>c^2,                                              \tag{T.11}
$$
and
$$
r(t)=\frac{c}{\pi t^{3/2}[1+\Phi(t)]}\quad(t\ge c^2).
$$

**Lemma T2 (uniform signed representation).** The finite signed measure
$$
\sigma_n=\vartheta_n\delta_0+q_n(t)\,dt
$$
has zero total mass and Stieltjes transform $H_n$. Moreover,
$$
|q_n(t)|\le r(t),\qquad
R:=\int_a^\infty r(t)\,dt\le\frac2\pi,\qquad
V:=\int_a^\infty \Phi(t)r(t)\,dt\le\frac2\pi.               \tag{T.12}
$$
Its observations satisfy
$$
\int f_j\,d\sigma_n=0\quad(1\le j\le n),\qquad
\left|\int f_j\,d\sigma_n\right|\le\tfrac12e^{-2n}
\quad(j>n).                                               \tag{T.13}
$$

**Proof.** On the slit banks, all the Blaschke factors and the exponential $e^{-iv}$ have modulus one, while $|c+iv|=(c^2+v^2)^{1/2}$. Formula (T.9) therefore proves $|q_n(t)|\le r(t)$. The two integral bounds follow from
$$
\int_a^\infty \frac{c}{\pi t^{3/2}}\,dt=\frac2\pi
$$
and $\Phi/(1+\Phi)\le1$.

The only isolated pole of $H_n$ off its slit is zero, with residue $\vartheta_n$. For $|z|=L>2c^2$, $|E|\le1$ and the same half-plane factor bounds as in baseline Lemma M3 give
$$
|H_n(z)|\le\sqrt2cL^{-3/2}.
$$
Near the branch endpoint the function is bounded: $|E|\le1$, the other factors are bounded, and $z$ is bounded away from zero. Applying Cauchy's formula to a keyhole contour, letting its outer radius tend to infinity and its inner endpoint circle tend to zero, gives
$$
H_n(z)=\frac{\vartheta_n}{z}
+\int_a^\infty\frac{q_n(t)}{z+t}\,dt.                      \tag{T.14}
$$
The sign follows from
$\operatorname{Im}H_n(-t+i0)=-\pi q_n(t)$.
For the boundary passage one uses an envelope before taking the limit, not just the stronger limiting density bound in (T.12). If $z=-t+i\varepsilon$, $t>a$, and $w=\sqrt{z+a}$, then $|z|\ge t$, $|w|\ge\sqrt{t-a}$, and $|c+w|\ge\max\{c,|w|\}$. All other half-plane factors have modulus at most one. Hence
$$
|H_n(-t+i\varepsilon)|
\le\frac1t\min\left\{1,\frac c{\sqrt{t-a}}\right\}.
$$
This envelope is integrable on $[a,\infty)$, uniformly in $\varepsilon>0$. For a fixed point off the slit, its Cauchy kernel is also bounded along sufficiently close banks. Dominated convergence therefore justifies the boundary passage. The sharper $r(t)$ bound in (T.12) applies to the resulting boundary density. Multiplying (T.14) by positive real $z$ and taking $z\to\infty$ proves zero total mass by dominated convergence, since
$G_n(\sqrt{z+c^2})\to0$.

Finally $\int f_j\,d\sigma_n=G_n(A_j)$. The first $n$ values vanish. For $j>n$, $|E(A_j)|\le1$ and
$$
\left|\prod_{k=1}^n\frac{A_j-A_k}{A_j+A_k}\right|
\le \exp\left[-\frac{2\sum_{k=1}^n A_k}{A_j}\right]
\le \exp[-n(n+1)/A_j].
$$
Here $\log((1-x)/(1+x))\le-2x$, $0\le x<1$, and $A_k\ge k$ were used. Since $c/(c+A_j)<1/2$, arithmetic-geometric mean gives
$$
|G_n(A_j)|\le
\tfrac12\exp[-A_j-n(n+1)/A_j]
\le\tfrac12e^{-2\sqrt{n(n+1)}}\le\tfrac12e^{-2n}.
$$
This proves the lemma. $\square$

### T.4. Fixed-budget positive pairs and finite physical witnesses

The same positive reference spectrum can be used for every $n$, an observation that will matter when exact moment information is supplied.

Set
$$
\lambda=\min\{1,\pi M/6\},\qquad
\mu_*=(1-\lambda R)\delta_0+\lambda r(t)\,dt,\qquad
\mu_n^\pm=\mu_*\pm\frac{\lambda}{2}\sigma_n.                \tag{T.15}
$$
Their tail densities are
$\lambda(r\pm q_n/2)\ge\lambda r/2$. Their zero masses are at least
$$
1-\lambda R-\lambda\vartheta_n/2
\ge1-2/\pi-1/4>0.
$$
Their total masses are one by Lemma T2. Thus both are positive probability spectra. Since $\Phi(0)=0$,
$$
\int\Phi\,d\mu_n^\pm
\le\lambda V+\frac{\lambda}{2}\int\Phi|q_n|
\le\frac{3\lambda}{\pi}\le M/2.                           \tag{T.16}
$$
They lie in a strict part of the prescribed budget, without making $M$ depend on $n$.
Their target separation and observations are
$$
\theta(\mu_n^+)-\theta(\mu_n^-)=\lambda\vartheta_n,\qquad
F_j(\mu_n^+)-F_j(\mu_n^-)=\lambda G_n(A_j).                 \tag{T.17}
$$

Take $n=m$. The first $m$ data are exactly identical, so the diameter principle gives
$$
R_m^{\Phi,M}(c,\delta)\ge
\tfrac{\lambda}{4}e^{-c}E(c)\rho_m
\quad(\delta\ge0).                                        \tag{T.18}
$$
Take $n=n_\delta$. The differences of all remaining coordinates are at most $\delta/2$, and the first $n$ differences vanish. A common full noisy transcript gives the same lower bound with $m$ replaced by $n_\delta$.
Hence (T.3) holds with
$$
b_{\Phi,M,c}=\frac{\lambda}{4}e^{-c}E(c)>0.
$$

Here is a finite-support realization for each positive error tolerance; it is not required for the continuous-state lower bound, but ensures that the result does not depend on unphysical compactification atoms. Leave zero untouched. On each tail measure, move every $t>L$ down to $L$, then round points in $[a,L]$ down to a finite mesh with displacement at most $h$. Both operations do not increase $\Phi$, so (T.16) is preserved. They leave the target unchanged. The tail density of either measure is at most $3\lambda r/2$, and
$$
\sup_{j\ge1}|f_j'(t)|\le\frac1{4a}.
$$
Consequently the error in every observation of either measure is at most
$$
\frac{h}{4a}+\frac{3\lambda c}{\pi\sqrt L}.                \tag{T.19}
$$
Choose $h=a\delta$ and
$L\ge\max\{a,(12\lambda c/(\pi\delta))^2\}$.
Each single-measure error is at most $\delta/2$. For $n=n_\delta$, the finite pair therefore has all data discrepancies at most $3\delta/2<2\delta$, with exactly the same target gap as in (T.17). For $n=m$, the finite pair has first-$m$ discrepancies at most $\delta<2\delta$, again with unchanged target gap. This proves the finite-positive-spectrum assertion for every $\delta>0$. The downward mesh, rather than an arbitrary nearest-point mesh, is essential for preserving the budget.

At $\delta=0$ the continuous pairs already prove (T.18). If finite exact-prefix witnesses are desired, the vector
$(f_1,\ldots,f_m,g,\Phi)$, where $g=\mathbf1_{\{0\}}$, is integrable for each pair. The elementary finite-dimensional barycenter principle represents its integral by a convex combination of at most $m+3$ finite state points. One proof is to place the barycenter in the closed convex hull; if it lies on a supporting hyperplane, nonnegativity of the corresponding affine functional forces the measure onto that hyperplane, reducing dimension. Once in the relative interior, it lies in the convex hull itself, and Carathéodory's theorem applies. Thus each $\mu_m^\pm$ can be replaced by a finite spectrum preserving all $m$ observations, its atom, and its $\Phi$-moment exactly. No point at infinity is introduced.

The baseline upper estimator is valid on the larger unconstrained class, hence also on (T.2). Since $\rho_n\asymp_c(n+1)^{-2c}$, (T.18), the all-index bound, and baseline (M.4) imply (T.4), (T.5), and the zero-noise comparison. This completes the proof of Theorem T1. $\square$

### T.5. Concrete budget classes

**Corollary T3 (finitely many power-moment budgets).** Fix any finite list $r_i>0$, $M_i>0$, $1\le i\le k$, and impose
$$
\int t^{r_i}\,d\mu(t)\le M_i\quad(1\le i\le k).
$$
The same rates (T.4)–(T.5) hold. Indeed the class contains the subclass with
$\Phi(t)=\sum_i t^{r_i}/M_i$ and $\int\Phi\,d\mu\le1$, which satisfies (T.1). The upper bound still follows by inclusion in the original class. These are moment upper bounds, not supplied exact moment values.

**Corollary T4 (a fixed stretched-exponential budget).** Fix $\eta>0$, $0<\beta<1/2$, and $B>1$. The same rates hold on
$$
\left\{\mu\in\operatorname{Prob}(X_c):
\int e^{\eta t^\beta}\,d\mu(t)\le B\right\}.                \tag{T.20}
$$
Take $\Phi(t)=e^{\eta t^\beta}-1$ and $M=B-1$.
Then $h(u)=\eta(a+u^2)^\beta$, whose weighted integral in (T.1) is finite precisely in the stated range. In particular, (T.20) gives uniform bounds on every positive power moment, not just on a preselected finite list. When $B=1$, the class is the singleton $\delta_0$; its risk is zero, so the strict inequality is necessary for this corollary.

Weights closer to the square-root scale are also allowed whenever (T.1) holds. For example, a nondecreasing smooth modification of
$\Phi(t)=\exp[\eta\sqrt t/\log^p(e+t)]-1$ for large $t$, with $p>1$, meets the condition because the tail integral reduces to convergence of
$\int^\infty du/[u\log^p u]$.
This observation is an application of the stated integral criterion. It is not a complete classification at its divergent boundary.

### T.6. A single fixed moment sequence remains hard

For (T.20), the reference density $r$ from (T.12) and every $|q_n|$ have finite moments of all orders. The rapid decay on the positive real axis gives more than just zero total mass.

**Lemma T5 (all moment differences vanish).** Under (T.20),
$$
\int t^k\,d\sigma_n(t)=0\quad\text{for every integer }k\ge0.
                                                                    \tag{T.21}
$$
**Proof.** For every $K\ge0$, the finite geometric expansion of $1/(z+t)$, $z>0$, and absolute finiteness of the next moment give
$$
H_n(z)=\sum_{k=0}^K
\frac{(-1)^k}{z^{k+1}}\int t^k\,d\sigma_n(t)
+O_{n,K}(z^{-K-2}).
$$
On the other hand, (T.10), $|E|\le1$, and the positive-real factor bounds give
$H_n(z)=O_c(z^{-3/2}e^{-\sqrt{z+c^2}})$.
Successive multiplication by powers of $z$, starting at $K=0$, proves (T.21). The constants in the expansion need not be uniform in $n$; each identity is exact for its fixed $n$. $\square$

Let
$$
\mathbf m_*=(m_{*,k})_{k\ge0},\qquad
m_{*,k}=\int t^k\,d\mu_*(t),
$$
where the single $\mu_*$ in (T.15) depends on $c,\eta,\beta,B$ but not on $n,\delta,m$. Define its budget-constrained moment fiber
$$
\mathcal F_*=
\{\mu\in\operatorname{Prob}(X_c):
\int e^{\eta t^\beta}\,d\mu\le B,\
\int t^k\,d\mu=m_{*,k}\ \text{for every }k\ge0\}.             \tag{T.22}
$$

**Theorem T6 (fixed-fiber quantitative nonidentification).** The bounds (T.4)–(T.5), with constants depending on $c,\eta,\beta,B$, hold with the state class replaced by $\mathcal F_*$. Thus even after the entire exact moment sequence $\mathbf m_*$ is fixed and supplied at no cost, the same noisy Matsubara rate can remain necessary.

**Proof.** By Lemma T5, every $\mu_n^\pm$ in (T.15) belongs to this one and the same fiber. The upper bound is inherited by class inclusion. For the lower bound, use these exact-fiber pairs in (T.17), once with $n=m$ and once with $n=n_\delta$. No discretization is performed: general Borel probability spectra are allowed by the model. All the pairs share $\mathbf m_*$ exactly, so a rule receiving that sequence has identical side information on each hard pair. The diameter argument is unchanged. $\square$

This is an existence statement about an explicit hard moment fiber. It does not assert a lower bound on every moment fiber; many fibers are singletons. Nor does it assert finite-support hard pairs with the same entire moment sequence. Such a claim would be false for distinct finitely supported positive spectra. The finite-support assertions of Theorem T1 apply to the experiment without the exact infinite moment restriction.

For comparison, the classical Hardy condition says that
$\int e^{\eta\sqrt t}\,d\mu<\infty$ for some $\eta>0$ makes the Stieltjes moment sequence determinate. Therefore, when the entire exact sequence is supplied at no cost on that class, an unrestricted information-theoretic estimator can identify $\mu$, and hence its atom, with zero error without noisy Matsubara data. This is a consequence of a known determinacy theorem, not a new result about numerical recoverability. It neither supplies an algorithm from infinitely many exact numbers nor resolves the stability rate at $\beta=1/2$ when only noisy Matsubara data are supplied.

### T.7. Attribution and exact limits of the increment

The outer multiplier, Poisson representation, Stieltjes inversion, positive-measure embedding, and moment indeterminacy mechanisms are classical. Krein-type logarithmic integrability and the Hardy square-root determinacy boundary are prior theory. The candidate increment established here is their explicit quantitative coupling to a fixed-gap, normalized positive-spectrum experiment: simultaneous first-prefix cancellation, an all-frequency $e^{-2n}$ observation bound, an $n^{-2c}$ isolated-atom separation, a fixed tail budget, and, for (T.20), one fixed full moment fiber.

Direct predecessors for the method include Marcos López-García, *Krein condition and the Hilbert transform*, Electronic Communications in Probability 25, Paper 71 (2020), DOI [10.1214/20-ECP351](https://doi.org/10.1214/20-ECP351), [author manuscript](https://arxiv.org/pdf/2007.07402), and *Operators on the vanishing moments subspace and Stieltjes classes for M-indeterminate probability distributions*, Arab Journal of Mathematical Sciences 28(2), 229–242 (2022), DOI [10.1108/AJMS-04-2021-0083](https://doi.org/10.1108/AJMS-04-2021-0083). These already give explicit outer-function or Hilbert-transform constructions of same-moment classes. The Hardy comparison is attributed to J. Stoyanov and G. D. Lin, *Hardy's Condition in the Moment Problem for Probability Distributions*, Theory of Probability and Its Applications 57(4), 699–708 (2013), DOI [10.1137/S0040585X9798631X](https://doi.org/10.1137/S0040585X9798631X). The original author's full text for this last article was not read in this continuation; its official abstract and the accessible follow-up by Lin–Stoyanov, Probability and Mathematical Statistics 36(1), 21–33 (2016), §2.1, were checked. These source limitations do not change the self-contained quantitative proofs above.

The result does not apply a new name to the baseline unconstrained theorem: it replaces its growing-support unbounded-moment adversaries by a single common tail envelope and one common moment sequence. Conversely it does not prove that every physically motivated constraint is ineffectual. A fixed compact spectral cutoff lies outside the finite-valued envelope hypotheses and has a different rate, analyzed separately. The exact-noise-free fixed-fiber obstruction at any finite prefix and the vanishing noisy risk as the full sequence precision improves are compatible.

The paper does not identify optical atom mass with superfluid stiffness. It assumes a hard spectral gap and a fixed state-independent tail prior. It establishes no experimental material realization, no physical Gaussian-noise law, and no assertion of global novelty or publication acceptance.


---

## Part III. A fixed spectral cutoff changes the sharp precision law

### 1. Scope and exact statement

Fix real numbers $0< a< b<\infty$, $\lambda>0$, and $p>0$. The physical state class in this supplement is

$$
\mathcal P_{a,b}=\operatorname{Prob}(\{0\}\cup[a,b]).
$$

The upper cutoff $b$, like the gap $a$ and the total mass one, is supplied as external information. It is not inferred from the observations. At the known squared frequencies

$$
s_j=\lambda j^p,\qquad j\geq1,
$$

observe

$$
F_j(\mu)=\int\frac{s_j}{s_j+t}\,d\mu(t),\qquad
y_j=F_j(\mu)+\eta_j,\qquad |\eta_j|\leq\delta.
$$

The target is $\theta(\mu)=\mu(\{0\})$. Denote by $R_{m,p}(\delta)$ the worst-case absolute-error minimax risk over all estimators of the first $m$ coordinates. The suppressed fixed parameters are $a,b,\lambda$. Allow $m=\infty$, in which case an estimator may use the entire sequence. The data are one bounded-error transcript; repeated access does not create a fresh independent measurement.

Set

$$
\kappa=\operatorname{arcosh}\frac{a+b}{b-a}
=\log\frac{\sqrt b+\sqrt a}{\sqrt b-\sqrt a}>0.
\tag{C.1}
$$

All limits below hold with $a,b,\lambda,p$ fixed.

**Theorem C1 (sharp compact-spectrum precision constant).** As $\delta\downarrow0$, with $L=\log(1/\delta)$,

$$
\boxed{\lim_{\delta\downarrow0}
\frac{\log R_{\infty,p}(\delta)\,\log L}{L}
=-\frac{\kappa}{p}.}
\tag{C.2}
$$

More generally, for every sequence $\delta_\ell\downarrow0$ and $m_\ell\in\mathbb N\cup\{\infty\}$ with $m_\ell\to\infty$, define

$$
N_\ell=\min\left\{m_\ell,\,
\frac{\log(1/\delta_\ell)}
{p\log\log(1/\delta_\ell)}\right\}.
$$

Then

$$
\boxed{\frac{\log R_{m_\ell,p}(\delta_\ell)}{N_\ell}
\longrightarrow-\kappa.}
\tag{C.3}
$$

This is a joint logarithmic asymptotic along every such path. It is not asserted when $m$ stays fixed, and it does not assert a multiplicative $1+o(1)$ equivalent for the risk itself.

For exact observations,

$$
\boxed{\lim_{m\to\infty}-\frac1m\log R_{m,p}(0)=\kappa.}
\tag{C.4}
$$

Every lower bound in the proof uses two positive probability spectra whose combined support has at most $n+2$ finite points, all in $\{0\}\cup[a,b]$. No atom at infinity, limiting nonphysical state, or signed physical spectrum is used.

For bosonic Matsubara data in the original units, $p=2$, $\lambda=(2\pi T)^2$, $a=\Delta^2$, and $b=\Omega^2$, with $0<\Delta<\Omega$ and $T>0$. Therefore

$$
\log R_{\infty,2}(\delta)
=-\left[
\frac12\log\frac{\Omega+\Delta}{\Omega-\Delta}+o(1)
\right]\frac{\log(1/\delta)}{\log\log(1/\delta)}.
\tag{C.5}
$$

At fixed positive temperature, the leading coefficient depends on the ratio of the gap to the cutoff. Temperature affects the finite bounds and lower-order terms. No uniformity as $T$ varies or tends to zero is claimed.

The rest of this note proves the theorem through explicit finite inequalities. The noiseless interval geometry and Chebyshev interpolation are classical ingredients. The candidate contribution to assess separately is their combination with the discrete sampling geometry, positive-spectrum indistinguishability, and the sharp noisy minimax constant.

### 2. Explicit bounds valid before taking limits

For $n\geq1$, define

$$
D_n(t)=\prod_{j=1}^n\left(1+\frac{t}{\lambda j^p}\right),
\quad M_n=D_n(b),\quad C_n=\cosh(n\kappa),
\quad E_n=\frac1{1+C_n}.
\tag{C.6}
$$

Let

$$
\gamma_p=\min\{1,p\},\qquad
B_p=\frac{2e^{(1-p)_+}}{\gamma_p},\qquad
K_p=\frac{2B_p(a+b+2\lambda)}{b-a}.
\tag{C.7}
$$

These are fixed positive constants, and $K_p>1$. Also put

$$
H_n=\frac{(b/\lambda)^{n+1}}{((n+1)!)^p}.
\tag{C.8}
$$

**Proposition C2 (finite upper and lower certificates).** For any $m\in\mathbb N\cup\{\infty\}$, any $\delta\geq0$, and every integer $1\leq n\leq m$,

$$
R_{m,p}(\delta)
\leq
\min\left\{\frac12,\,
E_n\left[1+n\delta(K_p n^p)^n\right]\right\}.
\tag{C.9}
$$

For finite $m$,

$$
R_{m,p}(\delta)\geq\frac1{1+M_mC_m}.
\tag{C.10}
$$

Whenever $n\geq1$ satisfies $H_n\leq2\delta$, for every $m$, including infinity,

$$
R_{m,p}(\delta)\geq\frac1{1+M_nC_n}.
\tag{C.11}
$$

There is a slightly stronger computable version of (C.11): the construction below supplies an exact number $\theta_n$, and the sufficient condition can be replaced by $\theta_n H_n\leq2\delta$, with lower bound $\theta_n/2$.

For $p=2$, (C.9) has the sharper elementary bound

$$
R_{m,2}(\delta)\leq
\min\left\{\frac12,\,
E_n\left[1+2n\delta(K_2^\circ n^2)^n\right]\right\},
\qquad
K_2^\circ=\frac{2(a+b+2\lambda)}{b-a},
\tag{C.12}
$$

and $M_n\leq e^{2b/\lambda}$. Consequently the exact-data risk in this case is bounded above and below by positive fixed multiples of $e^{-\kappa m}$. The constants in these bounds are not claimed optimal.

### 3. Constructive upper bound

#### 3.1. The rational certificate

Let $T_n$ be the Chebyshev polynomial characterized by

$$
T_n(\cos u)=\cos(nu).
$$

Put

$$
P_n(t)=T_n\left(\frac{a+b-2t}{b-a}\right),
\qquad h_n(t)=\frac{P_n(t)}{(1+C_n)D_n(t)}.
\tag{C.13}
$$

The standard continuation $T_n(\cosh u)=\cosh(nu)$ gives $P_n(0)=C_n$. On the tail interval, $|P_n|\leq1$ and $D_n\geq1$. Hence, for $g=\mathbf1_{\{0\}}$,

$$
|h_n(0)-1|=E_n,\qquad
\sup_{t\in[a,b]}|h_n(t)|\leq E_n.
\tag{C.14}
$$

The rational function $h_n$ has denominator $D_n$, numerator degree at most $n$, and distinct poles $-s_1,\ldots,-s_n$. Partial fractions therefore give real coefficients

$$
h_n(t)=\alpha_0+\sum_{j=1}^n
\alpha_j\frac{s_j}{s_j+t}.
\tag{C.15}
$$

The affine estimate $\alpha_0+\sum_j\alpha_jy_j$ has worst-case error at most

$$
E_n+\delta\sum_{j=1}^n|\alpha_j|.
\tag{C.16}
$$

The intercept uses the exactly known total mass one and incurs no data error. This assumption is essential to the stated experiment.

#### 3.2. A coefficient bound for every power grid

Residues yield the exact identity

$$
\alpha_j=
\frac{P_n(-s_j)}
{(1+C_n)s_jD_n'(-s_j)}.
\tag{C.17}
$$

Write

$$
Q_{j,n}=|s_jD_n'(-s_j)|
=\prod_{\substack{1\leq k\leq n\\k\ne j}}
\left|1-\left(\frac jk\right)^p\right|.
$$

For $x\geq1$, one has

$$
x^p-1\geq\gamma_p x^{p-1}(x-1),
$$

and for $0\leq x\leq1$,

$$
1-x^p\geq\gamma_p(1-x).
$$

For $p\geq1$, these follow from $x^p-1\geq x^{p-1}(x-1)$ and $1-x^p\geq1-x$. For $0< p<1$, the first follows by integrating $p u^{p-1}$ from $1$ to $x$, and the second from concavity at $x=1$.

Applying them separately to $k< j$ and $k>j$ gives

$$
Q_{j,n}\geq
\gamma_p^{\,n-1}
\left(\frac{j^{j-1}}{(j-1)!}\right)^{p-1}
\binom nj^{-1}.
\tag{C.18}
$$

The elementary factorial bound $r!\geq(r/e)^r$, together with $(1+1/r)^r\leq e$, implies

$$
1\leq\frac{j^{j-1}}{(j-1)!}\leq e^j\leq e^n,
$$

with $j=1$ checked directly. Since $\binom nj\leq2^n$, (C.18) proves

$$
Q_{j,n}^{-1}\leq B_p^n.
\tag{C.19}
$$

For $x\geq1$, $T_n(x)\leq(2x)^n$. Moreover, for $j\leq n$,

$$
\frac{a+b+2s_j}{b-a}
\leq \frac{a+b+2\lambda}{b-a}\,n^p.
$$

Inserting these bounds into (C.17) gives

$$
\sum_{j=1}^n|\alpha_j|
\leq n E_n(K_p n^p)^n.
\tag{C.20}
$$

This proves (C.9); the alternative constant estimator $1/2$ gives the displayed truncation.

#### 3.3. The squared-frequency simplification

When $p=2$, direct product cancellation gives

$$
|s_jD_n'(-s_j)|
=\frac{(n-j)!(n+j)!}{2(n!)^2},
$$

and hence

$$
|\alpha_j|=
\frac{2(n!)^2P_n(-\lambda j^2)}
{(1+C_n)(n-j)!(n+j)!}.
\tag{C.21}
$$

The ratio $(n!)^2/[(n-j)!(n+j)!]\leq1$. The same Chebyshev estimate proves (C.12). Finally,

$$
\log M_n
=\sum_{j=1}^n\log\left(1+\frac b{\lambda j^2}\right)
\leq\frac b\lambda\sum_{j=1}^{\infty}\frac1{j^2}
\leq \frac{2b}{\lambda}.
\tag{C.22}
$$

No coefficient estimate is being asserted uniformly as $a,b,\lambda$ vary.

### 4. Positive finite spectra that hide from the whole sequence

#### 4.1. Nodes and interpolation weights

Fix $n\geq1$. Take the $n+1$ increasing Chebyshev–Lobatto nodes

$$
t_i=\frac{a+b}{2}-\frac{b-a}{2}\cos\frac{i\pi}{n},
\qquad i=0,\ldots,n.
\tag{C.23}
$$

They lie in $[a,b]$ and are distinct. Let

$$
L_i(t)=\prod_{\substack{0\leq r\leq n\\r\ne i}}
\frac{t-t_r}{t_i-t_r}
$$

be the corresponding Lagrange polynomials. All $t_i>0$, so

$$
\operatorname{sgn}L_i(0)=(-1)^i.
$$

Also $P_n(t_i)=(-1)^i$. Exact polynomial interpolation therefore gives

$$
\sum_{i=0}^n|L_i(0)|
=\sum_{i=0}^n L_i(0)P_n(t_i)
=P_n(0)=C_n.
\tag{C.24}
$$

#### 4.2. The null signed measure and its positive realization

Define the finite signed measure

$$
\zeta_n=\delta_0-\sum_{i=0}^nD_n(t_i)L_i(0)\delta_{t_i}.
\tag{C.25}
$$

Here the Dirac atom at zero is separate from the tail node indexed by $i=0$, which is $t_0=a>0$.

Since $D_n$ is a polynomial of degree $n$ with $D_n(0)=1$, interpolation shows

$$
\zeta_n(\{0\}\cup[a,b])=1-\sum_iD_n(t_i)L_i(0)=0.
\tag{C.26}
$$

For $1\leq j\leq n$, the product

$$
D_n(t)\frac{s_j}{s_j+t}
=\prod_{\substack{1\leq k\leq n\\k\ne j}}
\left(1+\frac{t}{s_k}\right)
$$

is a polynomial of degree $n-1$, also equal to one at zero. Thus

$$
\int\frac{s_j}{s_j+t}\,d\zeta_n(t)=0,\qquad 1\leq j\leq n.
\tag{C.27}
$$

Its total variation is the explicitly computable number

$$
V_n=\|\zeta_n\|_{\mathrm{TV}}
=1+\sum_{i=0}^nD_n(t_i)|L_i(0)|.
\tag{C.28}
$$

Since $1\leq D_n(t_i)\leq M_n$, (C.24) implies

$$
1+C_n\leq V_n\leq1+M_nC_n.
\tag{C.29}
$$

The total mass is zero, so the positive and negative Jordan parts of $\zeta_n$ each have mass $V_n/2$. Consequently

$$
\mu_n^+=\frac{2\zeta_n^+}{V_n},
\qquad
\mu_n^-=\frac{2\zeta_n^-}{V_n}
\tag{C.30}
$$

are actual positive probability measures supported in the prescribed compact physical set. Only the positive part contains the isolated atom. Their target difference is

$$
\theta_n=\theta(\mu_n^+)-\theta(\mu_n^-)=\frac2{V_n},
\qquad
\frac2{1+M_nC_n}\leq\theta_n\leq\frac2{1+C_n}\leq1.
\tag{C.31}
$$

Their first $n$ data coordinates coincide exactly. Taking $n=m$ proves (C.10) by the two-point indistinguishability argument, even in the presence of additional allowed noise.

This construction does not assert that these nodes are the exact rational-Chebyshev extremal nodes. Exact finite-$m$ minimax constants are not needed for the sharp logarithmic theorem.

#### 4.3. Exact transcript difference away from the cancelled coordinates

For any $s>0$, direct interpolation gives

$$
\frac1s-\sum_{i=0}^n\frac{L_i(0)}{s+t_i}
=\frac{\prod_{i=0}^nt_i}
{s\prod_{i=0}^n(s+t_i)}.
\tag{C.32}
$$

For completeness, multiply by $s\prod_i(s+t_i)$. The left side becomes a polynomial of degree at most $n$, because $\sum_iL_i(0)=1$ cancels its leading term. At each $s=-t_i$, that polynomial equals $\prod_it_i$. Its $n+1$ distinct interpolation values therefore prove (C.32).

Divide $sD_n(t)$ by $s+t$. The quotient has degree $n-1$, and the remainder is $sD_n(-s)$. Applying (C.32) and exact interpolation to the quotient yields

$$
\int\frac{s}{s+t}\,d\zeta_n(t)
=D_n(-s)
\frac{\prod_{i=0}^nt_i}{\prod_{i=0}^n(s+t_i)}.
$$

Therefore the probability pair has the exact difference

$$
F_s(\mu_n^+)-F_s(\mu_n^-)
=\theta_nD_n(-s)
\frac{\prod_{i=0}^nt_i}{\prod_{i=0}^n(s+t_i)}.
\tag{C.33}
$$

This identity includes the cancelled coordinates $s=s_j$, because $D_n(-s_j)=0$.

For $k>n$, all $s_k>s_j$, and hence

$$
|D_n(-s_k)|
=\prod_{j=1}^n\frac{s_k-s_j}{s_j}
\leq\frac{s_k^n}{\prod_{j=1}^ns_j}.
$$

Using $t_i\leq b$, $s_k+t_i\geq s_k$, and $s_k\geq s_{n+1}$ gives

$$
|F_k(\mu_n^+)-F_k(\mu_n^-)|
\leq\theta_n\frac{b^{n+1}}{s_{n+1}\prod_{j=1}^ns_j}
=\theta_n H_n\leq H_n.
\tag{C.34}
$$

Combining (C.27) and (C.34) proves a bound uniform over every coordinate of the infinite transcript.

If $H_n\leq2\delta$, the sequence

$$
y_j=\frac{F_j(\mu_n^+)+F_j(\mu_n^-)}2
$$

is compatible with both probability spectra at every coordinate. No estimator seeing this common sequence can have worst-case error smaller than $\theta_n/2$. This proves (C.11). For an internally randomized estimator, the triangle inequality after averaging its randomness gives the same lower bound on worst-case expected absolute loss.

The same common sequence also defeats adaptive access to its entries. It does not model fresh independent errors on repeated queries, and it makes no assertion about that different statistical experiment.

### 5. Proof of the sharp logarithmic asymptotics

For all fixed $p>0$,

$$
\frac1n\log M_n
=\frac1n\sum_{j=1}^n
\log\left(1+\frac b{\lambda j^p}\right)\longrightarrow0
\tag{C.35}
$$

by the elementary Cesàro fact that the summands tend to zero. Also

$$
\log E_n=-\kappa n+O(1).
\tag{C.36}
$$

Thus (C.9) at $\delta=0$ and (C.10) give (C.4). For $p=2$, the bound (C.22) strengthens the lower subexponential factor to a fixed constant.

For the noisy upper bound, let $u_\delta$ be the largest integer $n\geq1$ such that

$$
\log n+n\log K_p+pn\log n\leq L.
\tag{C.37}
$$

For sufficiently small $\delta$, this integer exists. The left side is increasing and equals $pn\log n+O(n)$. Elementary inversion gives

$$
u_\delta\sim\frac{L}{p\log L}.
\tag{C.38}
$$

Indeed, substituting $n=(1\pm\epsilon)L/(p\log L)$ makes the left side divided by $L$ tend to $1\pm\epsilon$; monotonicity then proves (C.38).

With $n=\min\{m,u_\delta\}$, (C.9) gives

$$
R_{m,p}(\delta)\leq2E_n,\qquad
\log R_{m,p}(\delta)\leq-\kappa n+O(1).
\tag{C.39}
$$

For the lower bound, choose a fixed integer $n_b\geq1$ so that $H_n$ is decreasing for $n\geq n_b$. This is possible since

$$
\frac{H_{n+1}}{H_n}=\frac{b/\lambda}{(n+2)^p}.
$$

Let $v_\delta$ be the first integer $n\geq n_b$ with $H_n\leq2\delta$. The standard integral bounds for the logarithm of a factorial imply

$$
-\log H_n
=p(n+1)\log(n+1)+O(n),
$$

so the same inversion proves

$$
v_\delta\sim\frac{L}{p\log L}.
\tag{C.40}
$$

For finite $m$, combine (C.10) and (C.11). Since $M_nC_n$ increases with $n$, with $k=\min\{m,v_\delta\}$,

$$
R_{m,p}(\delta)\geq\frac1{1+M_kC_k},
\qquad
\log R_{m,p}(\delta)\geq-\kappa k-o(k)-O(1).
\tag{C.41}
$$

For $m=\infty$, use $k=v_\delta$ directly. Along any joint path in Theorem C1, both $n/N_\ell\to1$ and $k/N_\ell\to1$, because $u_\delta$ and $v_\delta$ have the same asymptotic effective count. Moreover $N_\ell\to\infty$. Dividing (C.39) and (C.41) by $N_\ell$ proves (C.3); taking $m=\infty$ gives (C.2).

This argument covers, without an additional relation between the variables, the regimes $m=o(L/\log L)$, $m\asymp L/\log L$, and $m\gg L/\log L$, including paths oscillating between them. It deliberately excludes a fixed finite $m$ from the logarithmic equivalent. The finite inequalities remain valid for such $m$.

### 6. Consequences, endpoints, and limits of interpretation

1. For Matsubara sampling, the exact-data information scale is exponential in the number of coordinates, whereas the usable number at error $\delta$ is asymptotically $L/(2\log L)$. The superexponential coefficient amplification is balanced by a finite positive pair that is almost invisible at every remaining frequency.

2. In the fixed compact class, a target risk $\epsilon\downarrow0$ has the leading precision requirement

$$
\log(1/\delta)
\sim\frac{p}{\kappa}\log(1/\epsilon)
\log\log(1/\epsilon)
$$

when the number of frequencies does not bind. This is an inversion of the logarithmic asymptotic, not an optimal finite-precision constant or a stochastic sampling-cost law.

3. A common upper cutoff is a different state class from a finite collection of finite moment budgets. The improved rate must not be reported as improving the unrestricted-state theorem or as deriving a cutoff from finitely many observations. The present lower witnesses obey the cutoff exactly.

4. The restriction $a< b$ matters. If $a=b>0$, the spectrum has only two possible sites. The first coordinate identifies the target linearly, and for $m\geq1$,

$$
R_{m,p}(\delta)
=\min\left\{\frac12,\,
\delta\frac{\lambda+a}{a}\right\}.
$$

Indeed $F_j=s_j/(s_j+a)+[a/(s_j+a)]\theta$, and the first coordinate has the largest slope. The two-point error-box diameter gives equality. This parametric endpoint is not obtained by substituting $\kappa=\infty$ into (C.2).

5. A positive gap is also essential. If the allowed positive support reaches zero and $\delta>0$, the pair $\delta_0,\delta_t$, with $t>0$ arbitrarily small, has atom-mass difference one and uniform data difference at most $t/(\lambda+t)$. Thus the whole noisy sequence has minimax risk $1/2$. This observation concerns positive noise; no claim about infinite exact-data nonidentifiability is made.

6. The limits are not uniform in the cutoff, gap, temperature, or sampling exponent. In particular $b\to\infty$ makes the constants used here diverge and $\kappa\to0$. One cannot recover the unbounded-support rate by interchanging these limits.

7. The theorem does not establish an exact finite-$m$, nonzero-noise formula, a microscopic realization theorem, recovery of superfluid stiffness, an optimal computational complexity, or experimental performance.

### 7. Provenance and prior-work boundary

The identities for $T_n$, its extrema, and its exponential exterior growth are classical; a current authoritative reference is NIST DLMF §18.5, in particular equation 18.5.1:

https://dlmf.nist.gov/18.5

The close general residual-rational framework is:

Benjamin Eichinger, Milivoje Lukić, and Giorgio Young, *Asymptotics of Chebyshev Rational Functions with Respect to Subsets of the Real Line*, Constructive Approximation 59, 541–581 (2024), DOI 10.1007/s00365-023-09670-0; preprint arXiv:2101.01744.

https://doi.org/10.1007/s00365-023-09670-0

https://arxiv.org/abs/2101.01744

The preprint's residual point-evaluation formulation and root-asymptotic result were inspected; those belong to the prior-work baseline. In particular, no claim of a new general Chebyshev method or new general noiseless interval exponent is made here. The present proof is elementary and self-contained, but self-contained derivation does not establish novelty. The noisy positive-spectrum minimax statement, its all-coordinate finite-support lower pair, and the coefficient $ \kappa/p $ are the specific statements to compare with classical optimal-recovery literature. Source-access limitations remain explicit; no exhaustive priority claim is made.


---

## Part IV. Adaptive Gaussian measurement budgets

### 1. Scope and baseline inputs

Fix `c > 0`. The state, target and Matsubara coordinates are exactly those of the retained manuscript, §12:

$$
 X_c=\{0\}\cup[c^2,\infty),\qquad
 \mathcal P_c=\operatorname{Prob}(X_c),\qquad
 F_j(\mu)=\int\frac{j^2}{j^2+t}\,d\mu(t),\qquad
 \theta(\mu)=\mu(\{0\}).
$$

The fixed temperature, positive gap and normalization remain external model information. No freely selectable frequencies tending to zero are allowed: available indices are positive integers. Changing that experiment can change the conclusions.

The earlier mathematical results used below supply the following inputs.

1. Set
   $$
   S_n(c)=\sum_{j=1}^n\operatorname{arsinh}(c/j),\quad
   \rho_n=e^{-2S_n(c)},\quad e_n=\frac{2\rho_n}{(1+\rho_n)^2}.
   $$
   Theorem 3.1 and Lemma M2 give an affine function
   $h_n(\mu)=a_{n,0}+\sum_{j=1}^n a_{n,j}F_j(\mu)$ with
   $$
   \sup_{\mu\in\mathcal P_c}|h_n(\mu)-\theta(\mu)|\le e_n,
   \qquad L_n:=\sum_{j=1}^n|a_{n,j}|
   \le e_n C_c n^{c^2}r_*^n,
   \tag{S.1}
   $$
   where $C_c=(1+c^2)e^{c^2}$ and $r_*=3+2\sqrt2$. Both $e_n$ and $\rho_n$ are comparable, with constants depending only on $c$, to $(1+n)^{-2c}$.

2. Lemma M5 gives, for every $0<\delta<1$, **finite-support positive probability spectra** $\nu_\delta^+,\nu_\delta^-$ with
   $$
   \theta(\nu_\delta^+)-\theta(\nu_\delta^-)=v_{k_\delta},\quad
   v_k=\tfrac12e^{-c}\rho_k,\quad
   k_\delta=\max\{1,\lceil\tfrac12\log(1/\delta)\rceil\},
   $$
   $$
   \sup_{j\ge1}|F_j(\nu_\delta^+)-F_j(\nu_\delta^-)|\le\tfrac32\delta.
   \tag{S.2}
   $$
   These pairs have no atom at infinity. Their cutoff and moments need not be bounded uniformly as $\delta\downarrow0$.

3. For a fixed accessible prefix $1,\ldots,m$, the exact-data radius is $e_m$, with finite positive indistinguishable spectra attaining target gaps arbitrarily close to $2e_m$. This is a supremum statement; exact attainment by a particular finite pair is not needed.

Only these baseline results are invoked. In particular, the deterministic error bound is not silently interpreted as a sampling standard error.

### 2. An explicitly stochastic experiment

Let $m\in\mathbb N\cup\{\infty\}$ and $B>0$. A procedure has parameter-independent internal randomness. Before its $\ell$-th observation, it selects an index $J_\ell\in\{1,\ldots,m\}$ and a finite precision $\tau_\ell>0$, measurably from its earlier observations and its internal randomness. It observes

$$
Y_\ell=F_{J_\ell}(\mu)+\tau_\ell^{-1/2}Z_\ell,
\qquad Z_\ell\stackrel{\rm iid}{\sim}N(0,1).
\tag{S.3}
$$

The noises are conditionally independent of the previous history. Repeating a frequency gives a **new** observation with new noise. The procedure stops at an almost surely finite stopping time $K$, under every admissible state, and outputs a measurable estimate. The resource constraint is

$$
\sup_{\mu\in\mathcal C}\mathbb E_\mu\sum_{\ell=1}^K\tau_\ell\le B,
\tag{S.4}
$$

where $\mathcal C\subseteq\mathcal P_c$ is the chosen state class. A pathwise precision constraint implies (S.4), so the lower bounds apply to either convention. There is no bound on the number of stages, except almost sure finiteness, and there is no restriction to a nonadaptive design or an affine estimator.

If one observation of effort $u$ has known variance $\sigma^2/u$, total expected effort $E$ means $B=E/\sigma^2$. This is a specified idealized Gaussian instrument, not a claim that real optical or Monte Carlo data automatically have this distribution. Unknown variance, unknown covariance, systematic bias and frequency-calibration errors are different models.

For $p=1,2$, define

$$
\mathfrak R_{p,m}(B;\mathcal C)
=\inf_{\mathcal A}\sup_{\mu\in\mathcal C}
\mathbb E_\mu|\widehat\theta_\mathcal A-\theta(\mu)|^p.
\tag{S.5}
$$

Thus $p=2$ denotes mean **squared** error, not its square root. Projection of any estimate onto $[0,1]$ cannot increase either loss.

### 3. A sharp design identity for the constructive upper bound

**Lemma S1 (precision allocation).** Let $a_1,\ldots,a_n$ be real and $L=\sum_j|a_j|>0$. Observe each coordinate with precision

$$
\tau_j=B|a_j|/L\quad\text{when }a_j\ne0,
\tag{S.6}
$$

and omit zero coefficients. Then the variance of $\sum_j a_jY_j$ equals $L^2/B$. This is the smallest variance among positive deterministic allocations with total precision at most $B$.

**Proof.** Independence gives variance $\sum_j a_j^2/\tau_j$. Cauchy--Schwarz yields

$$
\left(\sum_j|a_j|\right)^2
\le\left(\sum_j\frac{a_j^2}{\tau_j}\right)
   \left(\sum_j\tau_j\right).
$$

Allocation (S.6) attains equality and uses exactly $B$. This is an elementary optimal-allocation identity, not a new general optimal-design principle. $\square$

Apply it to the coefficients in (S.1). The unprojected estimate has error

$$
b_\mu+W,\qquad |b_\mu|\le e_n,
\qquad W\sim N(0,L_n^2/B).
$$

Consequently, for every $\mathcal C\subseteq\mathcal P_c$,

$$
\mathfrak R_{1,m}(B;\mathcal C)
\le\min\left\{\tfrac12,
\inf_{1\le n\le m}\left(e_n+\sqrt{\tfrac2\pi}\frac{L_n}{\sqrt B}\right)\right\},
\tag{S.7}
$$

$$
\mathfrak R_{2,m}(B;\mathcal C)
\le\min\left\{\tfrac14,
\inf_{1\le n\le m}\left(e_n^2+\frac{L_n^2}{B}\right)\right\}.
\tag{S.8}
$$

The constant estimates give the first alternatives. The squared bound uses the centered Gaussian noise, so its cross term is zero. These are upper bounds supplied by an explicit nonadaptive estimator; no exact global optimality of that estimator is claimed.

### 4. Complete adaptive lower bound

**Lemma S2 (a uniform pair controls an adaptive Gaussian experiment).** Suppose $\mu_+,\mu_-\in\mathcal C$, their target gap is $D=|\theta(\mu_+)-\theta(\mu_-)|$, and

$$
\sup_{1\le j\le m}|F_j(\mu_+)-F_j(\mu_-)|\le d.
\tag{S.9}
$$

For any admissible procedure, let $P_+,P_-$ be its laws of the stopped transcript, including the internal randomness and output. Then

$$
\operatorname{KL}(P_+\Vert P_-)
\le\frac12\mathbb E_+\sum_{\ell=1}^K
\tau_\ell\bigl(F_{J_\ell}(\mu_+)-F_{J_\ell}(\mu_-)\bigr)^2
\le\frac{Bd^2}{2},
\tag{S.10}
$$

and

$$
\|P_+-P_-\|_{\rm TV}\le\frac{d\sqrt B}{2}.
\tag{S.11}
$$

Here total variation is $\sup_A|P_+(A)-P_-(A)|$.

**Proof.** First stop no later than a deterministic stage $r$, padding stopped histories with an absorbing stop symbol. Conditional on the same history, the action-selection distribution is identical under both states. Its likelihood contribution is therefore zero. For a chosen $(j,\tau)$, the conditional Gaussian relative entropy is

$$
\operatorname{KL}\bigl(N(F_j(\mu_+),1/\tau)
\Vert N(F_j(\mu_-),1/\tau)\bigr)
=\tfrac12\tau(F_j(\mu_+)-F_j(\mu_-))^2.
$$

The chain rule proves (S.10) at horizon $K\wedge r$. The expectation is under the plus state, exactly as in the chain rule; it is not replaced by a deterministic allocation. Parameter-independent randomization contributes zero initial relative entropy. The bound is at most $Bd^2/2$ by (S.4).

Relative entropy on the increasing sigma fields of padded finite histories increases to that on their generated sigma field. Equivalently, for the total-variation conclusion one can avoid this entropy limit: every event in the finite stopped experiment, intersected with $\{K\le r\}$, is measurable at horizon $r$, and the discarded probabilities tend to zero under both states. Apply Pinsker's inequality at finite horizon and let $r\to\infty$. This gives (S.11) for the full stopped experiment. Further parameter-independent output randomization is a Markov kernel and cannot increase either discrepancy. $\square$

**Lemma S3 (two-point loss).** If $\|P_+-P_-\|_{\rm TV}\le v<1$, then every estimate satisfies, for $p=1,2$,

$$
\max_{\epsilon\in\{+,-\}}
\mathbb E_\epsilon|\widehat\theta-\theta(\mu_\epsilon)|^p
\ge 2^{-p}D^p(1-v).
\tag{S.12}
$$

**Proof.** Take a common dominating measure with densities $p_+,p_-$. For every real $z$, convexity gives

$$
|z-\theta(\mu_+)|^p+|z-\theta(\mu_-)|^p
\ge2^{1-p}D^p.
$$

Integrating against $\min(p_+,p_-)$, whose integral is $1-v$, lower-bounds the sum of the two risks by $2^{1-p}D^p(1-v)$. At least one risk is at least half that sum. Internal output randomization is included in the underlying law. $\square$

These are standard statistical change-of-measure and two-point methods, proved here to specify precisely the allowed policies and stopping convention. They do not require a fixed nonadaptive list of sampled frequencies.

### 5. Matching rates for the original positive-spectrum class

Define

$$
\delta_B=\frac1{3\sqrt{1+B}},\qquad k_B=k_{\delta_B},
\tag{S.13}
$$

and set $e_\infty=0$.

**Theorem S4 (finite-prefix and full-grid Gaussian budget law).** For every $c>0$, $m\in\mathbb N\cup\{\infty\}$, and $B>0$,

$$
\mathfrak R_{1,m}(B;\mathcal P_c)
\ge\max\{e_m,\tfrac38v_{k_B}\},
\tag{S.14}
$$

$$
\mathfrak R_{2,m}(B;\mathcal P_c)
\ge\max\{e_m^2,\tfrac3{16}v_{k_B}^2\}.
\tag{S.15}
$$

Both lower mechanisms use finite positive probability spectra, as suprema where appropriate. Combined with (S.7)--(S.8), they imply

$$
\boxed{
\mathfrak R_{p,m}(B;\mathcal P_c)
\asymp_c
\bigl[1+\min\{m,\log(1+B)\}\bigr]^{-2cp},
\qquad p=1,2.
}
\tag{S.16}
$$

The constants can be chosen independent of $m$ and $B>0$. At $m=\infty$, the right side is $[1+\log(1+B)]^{-2cp}$. No exact leading minimax constant is asserted.

**Proof.** In (S.2) choose $\delta=\delta_B$. The pair has mean differences at most

$$
d_B=\tfrac32\delta_B=\frac1{2\sqrt{1+B}}.
$$

Lemma S2 gives KL at most $B/[8(1+B)]\le1/8$, and TV at most $1/4$. Lemma S3 gives the second terms of (S.14)--(S.15). The pair is independent of the chosen algorithm and is close at **every** positive index; arbitrarily large chosen frequencies and sample-dependent choices are therefore covered.

For the prefix term, choose the baseline finite spectra with equal first $m$ means and target gap approaching $2e_m$. Their entire adaptive Gaussian transcript laws are identical, whatever the precisions, repeats or stopping rule. Lemma S3 with $v=0$, followed by the supremum limit, gives $e_m^p$.

Since $v_{k_B}\asymp_c[1+\log(1+B)]^{-2c}$, these give the required lower order. For the upper order put

$$
K_c=r_*2^{c^2}C_c>1.
$$

The coefficient bound gives $L_n\le e_nK_c^n$. For sufficiently large $B$, choose

$$
n=\min\left\{m,\left\lfloor\frac{\log B}{4\log K_c}\right\rfloor\right\}.
\tag{S.17}
$$

This is positive and comparable, in terms of $c$ alone, to $\min\{m,\log B\}$. Also $K_c^n/\sqrt B\le B^{-1/4}$. Equations (S.7)--(S.8) therefore give the asserted upper order. For the remaining bounded range of $B$, the constant estimate covers the upper bound after increasing the $c$-dependent constant; the displayed lower bound covers that range as well. $\square$

The statement is a precision-budget theorem. It permits fractional effort. The following separate result handles integer repetitions, without hiding that distinction.

### 6. Exactly counted independent repetitions

At each of at most $N$ stages an algorithm chooses an arbitrary positive integer $J_\ell$ and observes

$$
Y_\ell=F_{J_\ell}(\mu)+\sigma Z_\ell,
\qquad 0<\sigma<\infty\text{ known}.
\tag{S.18}
$$

This is a subclass of (S.3)--(S.4) with $B=N/\sigma^2$, so its minimax risk is at least the noise term of (S.14)--(S.15), even for adaptive randomized algorithms.

For any $1\le n< N$, allocate

$$
N_j=1+\left\lfloor\frac{(N-n)|a_{n,j}|}{L_n}\right\rfloor
\quad (1\le j\le n).
\tag{S.19}
$$

Then $\sum_jN_j\le N$, and $N_j\ge(N-n)|a_{n,j}|/L_n$. Apply the affine certificate to the independent sample means at these indices. Its variance satisfies

$$
\sigma^2\sum_{j=1}^n\frac{a_{n,j}^2}{N_j}
\le\frac{\sigma^2L_n^2}{N-n}.
\tag{S.20}
$$

Thus, if $n\le N/2$, the variance is at most $2L_n^2/B$. Choose (S.17), additionally truncated at $\lfloor N/2\rfloor$. For $N=1$ use the constant estimate. For $N\ge2$ this proves the explicit upper bounds

$$
R_{1,N}^{\rm rep}(\sigma)\le
\min\left\{\tfrac12,
\min_{1\le n< N}
\left(e_n+\sqrt{\tfrac2\pi}\frac{\sigma L_n}{\sqrt{N-n}}\right)\right\},
\tag{S.21}
$$

$$
R_{2,N}^{\rm rep}(\sigma)\le
\min\left\{\tfrac14,
\min_{1\le n< N}
\left(e_n^2+\frac{\sigma^2L_n^2}{N-n}\right)\right\}.
\tag{S.22}
$$

**Corollary S5.** For every fixed $c>0$ and fixed known $\sigma>0$,

$$
R_{1,N}^{\rm rep}(\sigma)\asymp_{c,\sigma}(1+\log N)^{-2c},
\qquad
R_{2,N}^{\rm rep}(\sigma)\asymp_{c,\sigma}(1+\log N)^{-4c}
\tag{S.23}
$$

as $N\to\infty$. The upper design uses only $O_c(\log(N/\sigma^2))$ distinct low indices and nonuniform repetition counts. It attains the order of every adaptive strategy.

When $\sigma$ varies with $N$, (S.14)--(S.15) and (S.21)--(S.22) remain valid with their displayed quantities. We do **not** claim a joint matching theorem in the extreme regime $\log(N/\sigma^2)\gg N$. A separate finite-query near-noiseless adaptivity lower bound would be needed there. In particular, this report does not silently extend the fixed-$\sigma$ result to $\sigma=0$.

### 7. General transfer to physical spectrum restrictions

The preceding argument can be used without reproducing the Stieltjes construction.

**Theorem S6 (statistical transfer).** Let $\mathcal C\subseteq\mathcal P_c$. Suppose:

- Fix one exponent $\gamma>0$, used in both hypotheses and in the conclusion. For every $n\ge1$, an affine certificate has bias at most $C(1+n)^{-\gamma}$ and coefficient norm at most that bias bound times $C'(1+n)^r e^{\kappa n}$, for fixed positive constants. The estimates (S.1) supply this hypothesis specifically with $\gamma=2c$.
- For every sufficiently small $\delta>0$, the class contains a pair $\mu_\delta^\pm$ whose full mean sequences differ by at most $\delta$, with target gap at least $a[1+\log(1/\delta)]^{-\gamma}$, where $a>0$ is independent of $\delta$.

Then, in the full-grid Gaussian precision-budget experiment,

$$
\mathfrak R_{p,\infty}(B;\mathcal C)
\asymp [1+\log(1+B)]^{-p\gamma},\qquad p=1,2,
\tag{S.24}
$$

as $B\to\infty$. Constants may depend on the fixed class and its stated bounds. The conclusion applies to the fixed-variance repetition experiment with $B=N/\sigma^2$ and fixed $\sigma>0$.

**Proof.** The upper proof of Theorem S4 uses only the affine bias and coefficient estimates. For the lower bound take a pair at $\delta=1/[2\sqrt{1+B}]$. Lemmas S2--S3 yield TV at most $1/4$ and a constant multiple of the gap to power $p$. The integer allocation (S.19) transfers the upper bound to repetitions. $\square$

If the second hypothesis has finite-support witnesses satisfying a common cutoff, moment or tail budget, the Gaussian lower bound has exactly those same witnesses. If it only has infinite-support witnesses, finite support must not be asserted. If the class also has exactly equal first-$m$ mean pairs with target gap at least $a_0(1+m)^{-\gamma}$, the full joint rate in (S.16), with $2c$ replaced by $\gamma$, follows by the same proof.

Part II, Theorem T1 and its budget-preserving finiteization, verifies the required hypotheses for every envelope in (T.1). Thus this transfer gives the corresponding statistical rate on those fixed-budget classes.

### 8. Application to an entire fixed moment sequence

This section states the precise interface SC1--SC4 and proves the statistical consequence. For the fixed stretched-exponential class of Part II, Lemmas T2 and T5 and construction (T.15) verify all four conditions, with the notation A(c) here equal to E(c) there. The resulting application is unconditional under the hypotheses of Theorem T6.

Fix $c>0$, a nonnegative nondecreasing weight $\Phi$ with $\Phi(0)=0$, and $M>0$. Suppose that there is a nonnegative density

$$
r(t)=\frac{c}{\pi t^{3/2}(1+\Phi(t))},\quad t\ge c^2,
$$

and for every $n\ge1$ a signed measure

$$
\sigma_n=\vartheta_n\delta_0+q_n(t)\,dt
$$

with:

**SC1.** $\vartheta_n=\frac12 e^{-c}A(c)\rho_n$, where $0< A(c)\le1$ is independent of $n$, and $|q_n(t)|\le r(t)$.

**SC2.** Every absolute polynomial moment of $r(t)dt$ is finite, and
$\int t^k\,d\sigma_n(t)=0$ for every integer $k\ge0$.

**SC3.** $F_j(\sigma_n)=0$ for $j\le n$, and
$\sup_{j>n}|F_j(\sigma_n)|\le\frac12e^{-2n}$.

**SC4.** With $R=\int r(t)dt$ and $V=\int\Phi(t)r(t)dt$, one has $R,V\le2/\pi$.

Set

$$
\lambda=\min\{1,\pi M/6\},\qquad
\mu_*=(1-\lambda R)\delta_0+\lambda r(t)dt,
\qquad
\mu_n^\pm=\mu_*\pm\frac\lambda2\sigma_n.
\tag{S.25}
$$

**Proposition S7 (one fixed moment fiber is already hard).** Under SC1--SC4, $\mu_n^\pm$ are positive normalized spectra, all their polynomial moments are finite, and **for all $n$** both have the same moment sequence as the same $\mu_*$. They satisfy $\int\Phi\,d\mu_n^\pm\le M/2$, and

$$
\theta(\mu_n^+)-\theta(\mu_n^-)=\lambda\vartheta_n,
\quad F_j(\mu_n^+)=F_j(\mu_n^-)\ (j\le n),
\quad \sup_j|F_j(\mu_n^+)-F_j(\mu_n^-)|
\le\tfrac\lambda2e^{-2n}.
\tag{S.26}
$$

**Proof.** The tail densities are $\lambda(r\pm q_n/2)\ge\lambda r/2$. At zero, the smaller mass is at least

$$
1-\lambda R-\lambda\vartheta_n/2
>1-2/\pi-1/4>0.
$$

SC2 at $k=0$ proves normalization and at every $k\ge1$ proves equality to the fixed moments of $\mu_*$. The tail budget is at most
$\frac32\lambda V\le3\lambda/\pi\le M/2$. The target and observations follow directly from (S.25) and SC3. $\square$

Define the single fixed fiber

$$
\mathcal C_*=
\left\{\mu\in\mathcal P_c:
 \int\Phi\,d\mu\le M,
 \int t^k\,d\mu=\int t^k\,d\mu_*\quad\text{for every }k\ge0\right\}.
\tag{S.27}
$$

This fiber, its exact moment sequence and the tail budget may all be given to the algorithm for free. Their supplied values do not vary with $n$ or with its measurement budget.

**Corollary S8 (Gaussian recovery remains difficult with exact all-moment information).** Under SC1--SC4, for this one fixed fiber,

$$
\mathfrak R_{p,m}(B;\mathcal C_*)
\asymp_{c,\Phi,M,A(c)}
\bigl[1+\min\{m,\log(1+B)\}\bigr]^{-2cp},\qquad p=1,2.
\tag{S.28}
$$

For fixed $\sigma>0$, the full-grid integer-repetition risk is respectively of order $(1+\log N)^{-2c}$ and $(1+\log N)^{-4c}$.

**Proof.** The upper estimates ignore the extra information and hold on the larger class. For the precision lower bound choose

$$
n_B^*=\max\{1,\lceil\tfrac14\log(1+B)\rceil\}.
$$

The pair (S.25) has uniform mean difference at most $1/[2\sqrt{1+B}]$, hence KL at most $1/8$, TV at most $1/4$, and target gap $\lambda\vartheta_{n_B^*}\asymp[1+\log(1+B)]^{-2c}$. Extra moment information is **identical in the two states**, so it contributes zero discrepancy and the action-selection kernels in Lemma S2 still agree at every common history. For a prefix of length $m$, use the pair with $n=m$, which gives exactly identical laws and gap comparable to $(1+m)^{-2c}$. Combine the two lower mechanisms with the inherited upper. Integer repetition follows as before. $\square$

The spectra in this corollary have a continuous tail and must not be advertised as finite-support spectra. Distinct finite-support probability measures on the half-line cannot share every polynomial moment: a polynomial can separate their finite union of support points. The separate no-oracle lower bound uses the budget-preserving finiteization proved in Part II, Theorem T1; that operation is not used inside the exact full-moment fiber.

The concrete case $\Phi(t)=e^{\eta t^\beta}-1$, with $\eta>0$ and $0<\beta<1/2$, satisfies SC1--SC4 by Part II. Hence Corollary S8 applies to the single fixed fiber constructed there. The equality of all moments is stronger than knowing a finite list; it is not an assertion that polynomial moments determine every positive spectrum.

### 9. Known nonuniform measurement prices

One useful extension makes the resource interpretation explicit. Suppose measuring at index $j$ with precision $\tau$ costs $w_j\tau$, where $w_j>0$ is known. Let the expected total cost be at most $B$. For a deterministic affine certificate, define

$$
L_{n,w}=\sum_{j=1}^n |a_{n,j}|\sqrt{w_j}.
$$

Cauchy--Schwarz gives the exactly optimal variance $L_{n,w}^2/B$, attained by

$$
\tau_j=\frac{B|a_{n,j}|}{\sqrt{w_j}L_{n,w}}.
\tag{S.29}
$$

The adaptive lower argument applies whenever a pair has
$\sup_j |F_j(\mu_+)-F_j(\mu_-)|/\sqrt{w_j}\le d$; its KL is at most $Bd^2/2$. In particular, if

$$
0< w_0\le w_j\le W(1+j)^s,
\qquad W<\infty,\quad s\ge0,
\tag{S.30}
$$

the same logarithmic powers hold, with constants depending on $w_0,W,s$. Indeed, uniform pairs control the lower bound with effective precision $B/w_0$, whereas
$L_{n,w}\le\sqrt W(1+n)^{s/2}L_n$, which only adds a polynomial factor to the upper certificate amplification. The cutoff $n\asymp\log B$ still suffices. If measurement effort $u$ has variance $v_j/u$ and monetary or time price $\kappa_j u$, then $w_j=\kappa_jv_j$ is the relevant effective price.

No assertion is made when effective prices vanish at large indices or grow outside the stated class. The assumptions are experimentally specified inputs, not conclusions of the spectral model.

### 10. Necessary distinction from direct microscopic samples

An observation distribution cannot be inferred from its mean alone. Here is a complete counterexample to interpreting (S.23) as a universal Monte Carlo complexity law.

Suppose instead that the experiment observes independent draws $T_i\sim\mu$, or equivalently their exact values $X_i=1/(1+T_i)$. Then
$\mathbf1_{\{X_i=1\}}=\mathbf1_{\{T_i=0\}}$ are Bernoulli observations with parameter $\theta$. This is a different experiment from Gaussian measurements of $\mathbb E X_i$.

For every $N\ge1$, the minimax squared error over the full class $\mathcal P_c$ in this direct-sampling experiment is exactly

$$
\boxed{\frac1{4(\sqrt N+1)^2}.}
\tag{S.31}
$$

**Proof.** With $K=\sum_i\mathbf1_{\{T_i=0\}}$, take
$\widehat\theta=(K+\sqrt N/2)/(N+\sqrt N)$. Its squared risk is

$$
\frac{N\theta(1-\theta)+(N/4)(1-2\theta)^2}
     {(N+\sqrt N)^2}
=\frac1{4(\sqrt N+1)^2}
$$

for every state. For the lower bound restrict to $\mu_\theta=\theta\delta_0+(1-\theta)\delta_{c^2}$. A $\operatorname{Beta}(\sqrt N/2,\sqrt N/2)$ prior makes the displayed estimator its posterior mean, hence a Bayes rule for squared loss. Its constant risk is the Bayes risk and therefore lower-bounds every maximum risk. $\square$

This is the classical Bernoulli estimation calculation, included only to delimit the observation model. It is not claimed as a new Bernoulli minimax theorem. It shows why one must specify fresh measurement noise, available sample-level outputs and their covariance before converting a deterministic precision parameter into a repetition count.

### 11. Attribution, novelty limits, and use in the cumulative manuscript

- The spectral certificates and uniform hidden positive spectra used in Sections 1--6 are retained earlier project results. Their proofs and limitations remain attributed to the baseline version.
- Statistical estimation and optimal recovery, affine bias--variance tradeoffs, and modulus-of-continuity lower bounds are established theory. David L. Donoho, *Statistical Estimation and Optimal Recovery*, **Annals of Statistics 22(1), 238--270 (1994)**, DOI **10.1214/aos/1176325367**, is a direct methodological predecessor. The author-hosted PDF was opened; it is a 33-page scanned file with no extracted text in the web interface, so no theorem-by-theorem novelty exclusion is claimed from that access alone. Primary locations: https://projecteuclid.org/journals/annals-of-statistics/volume-22/issue-1/Statistical-Estimation-and-Optimal-Recovery/10.1214/aos/1176325367.full and https://web.stanford.edu/dept/statistics/cgi-bin/donoho/wp-content/uploads/2018/08/SEOR.pdf .
- Adaptive sampling change-of-measure arguments are also established. Emilie Kaufmann, Olivier Cappé and Aurélien Garivier, *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*, **JMLR 17(1), 1--42 (2016)**, Lemma 1 and Appendix A.1, give a closely related finite-arm stopped-experiment argument. The journal PDF and relevant statement/proof were retrieved: https://www.jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf . The proof above explicitly handles arbitrary positive integer indices and selected precisions; it does not claim to invent the change-of-measure method.
- The proved increment in Sections 2--6 is an operational, all-algorithm statistical resource theorem for the specified positive spectral atom problem, including adaptive frequency selection, precision allocation, stopping, integer repetition and the exact loss exponents. It is not an exact leading-constant theorem or a universal assertion about physical measurement noise.
- Section 8 applies the fixed-moment-fiber construction proved in Part II through the explicit conditions SC1--SC4. The zero-moment signed spectral construction, not the generic Gaussian change-of-measure lemma, is the essential extra input. It must be independently checked and compared with classical Stieltjes moment indeterminacy.


### Reproducible exact arithmetic checks

The supporting stochastic-check script is invoked from its supporting-material directory:

```sh
python3 code/stochastic_checks.py
```

The script uses only Python's standard library and `fractions.Fraction`. It checks rational instances of the exact precision-allocation equality; integer repetition counts and their variance bound; weighted allocation; the constants in the KL--Pinsker--two-point chain; finite-distribution two-point inequalities; the logarithmic truncation power bookkeeping; and the classical Bernoulli constant-risk identity. It also checks negative controls for dropping absolute values in the coefficient norm and for counting uniform allocation as optimal when coefficients have unequal magnitudes.

Results are written to `reproduction/stochastic_checks.json`, with the report and script SHA-256. The script does not simulate data, certify the analytic Stieltjes construction, or replace the quantified proofs. Its finite tests explicitly report their coverage.


---

## Part V. A sharp exponential-tail law without a moment oracle

### E.1. Fixed class, observation model, and main theorem

Fix constants $a>0$, $\lambda>0$, $M>1$, $\gamma>0$, and $p>1$. Throughout this part, none of them changes with the error tolerance or number of observations. Define
$$
 X_a=\{0\}\cup[a,\infty),\qquad
 \mathcal P_{a,\lambda,M}=\left\{\mu\in\operatorname{Prob}(X_a):
       \int e^{\lambda t}\,d\mu(t)\le M\right\}.
 \tag{E.1}
$$
The external information is the support gap, normalization, and the single exponential budget in (E.1). No polynomial moments, let alone a complete exact moment sequence, are supplied. At the known nodes $s_j=\gamma j^p$, the data and target are
$$
 F_j(\mu)=\int\frac{s_j}{s_j+t}\,d\mu(t),\qquad
 y_j=F_j(\mu)+\epsilon_j,\quad |\epsilon_j|\le\delta,
 \qquad \theta(\mu)=\mu(\{0\}).                         \tag{E.2}
$$
Write $R_{m,p}(\delta)$ for the minimax worst absolute error over (E.1), using the first $m$ coordinates, with $m=\infty$ allowed. The infimum is over all estimators; the upper estimators constructed below are affine, continuous, and use finitely many coordinates. The lower bounds therefore apply also to any nonlinear estimator, and to an adaptive reading of a single bounded-error transcript. Independent fresh noisy measurements are a different experiment.

**Theorem E1 (sharp joint exponential-budget law).** Let
$$
 K=2\sqrt{2\lambda a}.
$$
For exact observations,
$$
 \lim_{m\to\infty}\frac{-\log R_{m,p}(0)}{\sqrt m}=K.       \tag{E.3}
$$
For every sequence $\delta_\ell\downarrow0$ and $m_\ell\in\mathbb N\cup\{\infty\}$ with $m_\ell\to\infty$, put
$$
 L_\ell=\log(1/\delta_\ell),\qquad
 N_\ell=\min\left\{m_\ell,\frac{L_\ell}{(p-1)\log L_\ell}\right\}.
$$
Then
$$
 \boxed{\displaystyle
 \frac{-\log R_{m_\ell,p}(\delta_\ell)}{\sqrt{N_\ell}}
       \longrightarrow 2\sqrt{2\lambda a}.}               \tag{E.4}
$$
In particular,
$$
 \boxed{\displaystyle
 \log R_{\infty,p}(\delta)
 =-\left(2\sqrt{\frac{2\lambda a}{p-1}}+o(1)\right)
       \sqrt{\frac{\log(1/\delta)}{\log\log(1/\delta)}}.}    \tag{E.5}
$$
These are precise asymptotics for the logarithm of the risk, not multiplicative $1+o(1)$ equivalents for the risk itself. Constants in finite inequalities depend on the fixed parameters. In particular, independence of $M$ and $\gamma$ in the leading coefficient does not imply uniform finite-error bounds in these parameters.

Every lower-bound pair is a pair of nonnegative probability spectra in the same fixed class (E.1). For positive noise, the complete infinite-transcript lower bound can be witnessed by finite-support spectra. Exact finite-prefix witnesses can also be made finite by the barycenter argument in Section E.8. No atom at infinity or signed physical spectrum is admitted.

For bosonic Matsubara observations in the original frequency variable, take $p=2$, $\gamma=(2\pi T)^2$, and $a=\Delta^2$. The prior is a Gaussian-frequency budget $\int e^{\lambda\omega^2}\,d\mu\le M$, and the coefficient in (E.5) is $2\Delta\sqrt{2\lambda}$. Temperature is fixed and positive. This prior is stronger than an exponential-in-frequency budget $\int e^{\eta\omega}\,d\mu\le M$; no result about that critical prior is inferred here.

### E.2. Classical Laguerre inputs and an elementary exterior-growth proof

Use the standard ordinary Laguerre polynomials
$$
 L_n(x)=\sum_{k=0}^n\binom nk\frac{(-x)^k}{k!}.
$$
Their orthogonality, normalization, and pointwise estimate are classical:
$$
 \int_0^\infty L_k(x)L_l(x)e^{-x}\,dx=\mathbf1_{k=l},
 \qquad |L_n(x)|\le e^{x/2}\quad (x\ge0).                 \tag{E.6}
$$
The first identity is the $\alpha=0$ case of NIST DLMF Table 18.3.1; the second is DLMF 18.14.8 [E-R1,E-R2]. Orthogonality also follows by integration by parts in Rodrigues' formula. Neither fact is a new result of this work.

For completeness, the only negative-argument asymptotic needed below has an elementary proof. For each fixed $z>0$,
$$
 \log L_n(-z)=2\sqrt{nz}+O_z(\log(n+1)).                 \tag{E.7}
$$
Indeed, $\binom nk\le n^k/k!$ gives
$$
 L_n(-z)\le\sum_{k\ge0}\frac{(nz)^k}{(k!)^2}
           \le e^{2\sqrt{nz}};
$$
the final inequality retains the diagonal terms in the product of two positive exponential series. For a lower bound keep only $k=\lfloor\sqrt{nz}\rfloor$. For sufficiently large $n$, $k\le n/2$, and
$$
 \log\!\left(\binom nk\frac{z^k}{k!}\right)
 =k\log(nz)-2\log(k!)+\sum_{r=0}^{k-1}\log(1-r/n)
 =2\sqrt{nz}+O_z(\log(n+1)).
$$
Here Stirling's formula handles the factorial, and the last sum is $O_z(1)$, because $k=O_z(\sqrt n)$. This proves (E.7). The stronger classical Perron asymptotics are discussed in [E-R3]; they are not required for this proof.

### E.3. A constructive weighted rational upper bound

Put
$$
 D_n(t)=\prod_{j=1}^n\left(1+\frac{t}{\gamma j^p}\right),
 A_n=L_n(-2\lambda a),\qquad
 h_n(t)=\frac{L_n(2\lambda(t-a))}{A_n D_n(t)}.             \tag{E.8}
$$
We have $h_n(0)=1$. On the tail, (E.6) and $D_n(t)\ge1$ imply
$$
 |h_n(t)|\le\frac{e^{\lambda(t-a)}}{A_n}\quad (t\ge a).
$$
Consequently, with $g=\mathbf1_{\{0\}}$,
$$
 \sup_{\mu\in\mathcal P_{a,\lambda,M}}
 \left|\int(g-h_n)\,d\mu\right|
 \le\frac{M e^{-\lambda a}}{A_n}.                         \tag{E.9}
$$
The denominator has distinct simple poles, and the numerator has degree $n$. Hence there are real coefficients satisfying
$$
 h_n(t)=\alpha_0+\sum_{j=1}^n\alpha_j\frac{s_j}{s_j+t},
 \quad
 \alpha_j=\frac{L_n(-2\lambda(a+s_j))}
                 {A_n s_jD_n'(-s_j)}.                   \tag{E.10}
$$
The intercept uses the known total mass one. The estimator $\alpha_0+\sum_{j=1}^n\alpha_j y_j$, optionally clipped to $[0,1]$, has risk at most the bias in (E.9) plus $\delta\sum_j|\alpha_j|$.

We now bound the actual noise coefficients. For $p>1$,
$$
 |s_jD_n'(-s_j)|
  =\prod_{k\ne j}|1-(j/k)^p|
  \ge\prod_{k\ne j}\frac{|k-j|}{k}
  =\binom nj^{-1}.                                      \tag{E.11}
$$
For $k>j$, use $1-(j/k)^p\ge1-j/k$; for $k< j$, use $(j/k)^p-1\ge j/k-1$. Thus the inverse product is at most $2^n$. Let $X_n=2\lambda(a+\gamma n^p)$. The positive coefficients of $L_n(-x)$ show that every numerator in (E.10) is at most $L_n(-X_n)$. Reversing the finite sum gives, for every $X>0$,
$$
 L_n(-X)\le\frac{X^n}{n!}\exp(n^2/X).                   \tag{E.12}
$$
In fact, the term with index $n-r$, divided by $X^n/n!$, is
$\binom nr\,[n!/(n-r)!]X^{-r}\le n^{2r}/(r!X^r)$, whose sum is bounded by the exponential.

Define the explicit finite coefficient bound
$$
 U_n=\frac{n2^nX_n^n}{n!}\exp(n^2/X_n).
$$
For every $1\le n\le m$, including $m=\infty$, we have
$$
 \boxed{\displaystyle
 R_{m,p}(\delta)\le
 \min\left\{\frac12,\frac{M e^{-\lambda a}+\delta U_n}{A_n}\right\}.}
                                                               \tag{E.13}
$$
Since all parameters are fixed and $p>1$,
$$
 \log U_n=(p-1)n\log n+O(n),\qquad
 \log A_n=2\sqrt{2\lambda a n}+O(\log(n+1)).              \tag{E.14}
$$
The first statement follows from $X_n\asymp n^p$, Stirling's formula, and $n^2/X_n=O(n^{2-p})=o(n)$. The exact coefficient sum may be smaller; only this upper estimate is used.

### E.4. A fixed-weight reproducing kernel and an exact null measure

Fix an auxiliary $\eta>2\lambda$, independent of $m$ and $\delta$, and set
$$
 w_\eta(dt)=\eta e^{-\eta(t-a)}\mathbf1_{[a,\infty)}(t)\,dt,
 \quad K_n(0,t)=\sum_{k=0}^nL_k(-\eta a)L_k(\eta(t-a)),
 \quad \kappa_n^2=\sum_{k=0}^nL_k(-\eta a)^2.             \tag{E.15}
$$
By (E.6), for every polynomial $P$ of degree at most $n$,
$$
 \int P(t)K_n(0,t)\,w_\eta(dt)=P(0),\qquad
 \int K_n(0,t)^2\,w_\eta(dt)=\kappa_n^2.                 \tag{E.16}
$$
This is the classical orthogonal-polynomial reproducing identity; see [E-R4] for the general Christoffel-Darboux framework. Evaluation at zero is outside the tail support, as required by the isolated target atom.

Define the intermediate signed measure
$$
 \nu_n=\delta_0-D_n(t)K_n(0,t)w_\eta(dt).                 \tag{E.17}
$$
It is finite, has total mass zero, and $\nu_n(\{0\})=1$. For $j\le n$, $f_jD_n$ is a polynomial of degree $n-1$ and value one at zero. Thus
$$
 \int f_j\,d\nu_n=0\quad(1\le j\le n).                 \tag{E.18}
$$
The signed measure is an algebraic device; it is not used as a physical state.

To control its weighted variation uniformly in the degree, let
$$
 A_p^*=\int_0^\infty\log(1+x^{-p})\,dx<\infty.
$$
The integral is finite because the singularity at zero is logarithmic and the integrand is $O(x^{-p})$ at infinity. A decreasing rectangle bound and a change of scale give
$$
 \log D_n(t)\le A_p^*(t/\gamma)^{1/p}\quad(t\ge0).       \tag{E.19}
$$
Set
$$
 C=\left[\int e^{2\lambda t+2A_p^*(t/\gamma)^{1/p}}
                       w_\eta(dt)\right]^{1/2}<\infty.   \tag{E.20}
$$
Finiteness uses both $p>1$ and $\eta>2\lambda$. By Cauchy-Schwarz,
$$
 W_n:=\int e^{\lambda t}\,d|\nu_n|(t)\le1+C\kappa_n.     \tag{E.21}
$$
For Matsubara spacing $p=2$, the integral $A_2^*=\pi$ yields the elementary bound $D_n(t)\le e^{\pi\sqrt{t/\gamma}}$. The exact value of $A_p^*$ is not needed in the theorem.

### E.5. Nonnegative spectra with a fixed exponential budget

Put $b_0=\min\{1,M-1\}>0$, and let
$$
 q_n=\frac{b_0}{1+C\kappa_n},\qquad
 \ell_n=\nu_n^+(X_a)=\nu_n^-(X_a)=\tfrac12\|\nu_n\|_{\rm TV}.
$$
Define
$$
 \mu_n^\pm=q_n\nu_n^\pm+(1-q_n\ell_n)\delta_0.           \tag{E.22}
$$
Since $q_n\ell_n\le q_nW_n/2\le b_0/2\le1/2$, both measures are nonnegative probabilities. Moreover,
$$
 \int e^{\lambda t}\,d\mu_n^\pm
 =1+q_n\int(e^{\lambda t}-1)\,d\nu_n^\pm
 \le1+q_nW_n\le1+b_0\le M.                              \tag{E.23}
$$
The difference is $q_n\nu_n$; the atom-mass gap is exactly $q_n$; and their first $n$ observations agree exactly. The error-box diameter principle therefore gives
$$
 R_{n,p}(\delta)\ge q_n/2\quad(\delta\ge0).               \tag{E.24}
$$
Indeed, whenever two states have coordinate differences at most $2\delta$, their error boxes share a transcript, and any estimate at that transcript errs by at least half their target difference on one of the states.

The positive coefficients of $L_n(-z)$ imply monotonicity in $n$. Hence
$$
 L_n(-\eta a)\le\kappa_n\le\sqrt{n+1}L_n(-\eta a),
 \quad -\log q_n=2\sqrt{\eta a n}+O(\log(n+1)).           \tag{E.25}
$$
Thus $q_n$ is decreasing. The same $a,\lambda,M$ and the same auxiliary $\eta$ work at every depth. No budget is enlarged as precision improves.

### E.6. The hard pair hides from every later coordinate

For arbitrary $s>0$, divide $D_n(t)$ by $s+t$. Polynomial reproduction gives the exact identity
$$
 I_n(s):=\int\frac{s}{s+t}\,d\nu_n(t)
 =D_n(-s)\left[1-\int\frac{s}{s+t}K_n(0,t)\,w_\eta(dt)\right].
                                                               \tag{E.26}
$$
The finite geometric identity
$$
 \frac{s}{s+t}=\sum_{r=0}^n(-t/s)^r+(-t/s)^{n+1}\frac{s}{s+t}
$$
is valid for every $t\ge0$; no assumption $t< s$ is made. Reproduction cancels its polynomial part, so
$$
 \left|1-\int\frac{s}{s+t}K_nw_\eta\right|
 \le s^{-n-1}\int t^{n+1}|K_n|\,dw_\eta.                 \tag{E.27}
$$
For $s=s_j=\gamma j^p$ and $j>n$,
$$
 |D_n(-s_j)|\le\frac{s_j^n}{\gamma^n(n!)^p},\qquad
 |I_n(s_j)|\le
 \frac{\kappa_n\sqrt{\int t^{2n+2}dw_\eta}}
      {\gamma^{n+1}((n+1)!)^p}.                          \tag{E.28}
$$
The moment bound
$$
 \int t^{2r}\,dw_\eta
 =\eta e^{\eta a}\int_a^\infty t^{2r}e^{-\eta t}\,dt
 \le e^{\eta a}\frac{(2r)!}{\eta^{2r}}
$$
therefore yields, with
$$
 H_{n,p}=\frac{e^{\eta a/2}\sqrt{(2n+2)!}}
                 {(\eta\gamma)^{n+1}((n+1)!)^p},
$$
the bound on the **whole infinite sequence**
$$
 \sup_{j\ge1}|F_j(\mu_n^+)-F_j(\mu_n^-)|
 \le q_n\kappa_n H_{n,p}\le(b_0/C)H_{n,p}.               \tag{E.29}
$$
The first $n$ coordinates vanish by (E.18). Writing $r=n+1$, Stirling's formula gives
$$
 \log H_{n,p}=-(p-1)r\log r
       +r\{\log(2/(\eta\gamma))+p-1\}+O(\log r).         \tag{E.30}
$$
For sufficiently small $\delta>0$, one may consequently choose integers
$$
 n_\delta\sim\frac{\log(1/\delta)}{(p-1)\log\log(1/\delta)}
 \quad\hbox{with}\quad (b_0/C)H_{n_\delta,p}\le\delta/2.
                                                               \tag{E.31}
$$
For example, take the least sufficiently large integer satisfying an inequality
$(p-1)n\log n-C_1n\ge\log(1/\delta)+C_2$, with constants large enough to dominate (E.30). Its asymptotic inverse is the scale in (E.31). The pair has a common noisy entire transcript, proving
$$
 R_{\infty,p}(\delta)\ge q_{n_\delta}/2.                  \tag{E.32}
$$
This conclusion is a lower bound for every estimator, rather than a statement about the failure of the estimator in Section E.3.

### E.7. Matching the logarithmic constants on every joint path

At zero noise, (E.13) with $n=m$ and (E.14) give
$$
 \liminf_{m\to\infty}\frac{-\log R_{m,p}(0)}{\sqrt m}
       \ge2\sqrt{2\lambda a}.
$$
Equations (E.24)-(E.25) give the reverse limsup bound $2\sqrt{\eta a}$ for every fixed $\eta>2\lambda$. Taking the infimum over such $\eta$ **after** the limit proves (E.3).

For the noisy upper bound, fix $0<\varepsilon<1$ and choose
$n_\ell=\lfloor(1-\varepsilon)N_\ell\rfloor$. Then $n_\ell\le m_\ell$, $n_\ell\to\infty$, and (E.14) gives
$$
 \log(\delta_\ell U_{n_\ell})
 \le- L_\ell+(p-1)n_\ell\log n_\ell+O(n_\ell)
 \le-\varepsilon L_\ell/2
$$
for all sufficiently large $\ell$. The latter term is negligible in the numerator of (E.13). Therefore
$$
 \liminf_\ell\frac{-\log R_{m_\ell,p}(\delta_\ell)}{\sqrt{N_\ell}}
 \ge2\sqrt{2\lambda a(1-\varepsilon)}.
$$
Let $\varepsilon\downarrow0$.

For the lower bound, a finite $m$ has the exactly cancelling pair at depth $m$, while every $m$, including infinity, has the all-coordinate pair at depth $n_\delta$. Since $q_n$ decreases,
$$
 R_{m,p}(\delta)\ge\tfrac12q_{\min\{m,n_\delta\}},         \tag{E.33}
$$
with the evident convention at infinity. By (E.31),
$\min\{m_\ell,n_{\delta_\ell}\}/N_\ell\to1$, even when the path crosses between frequency-limited and noise-limited regimes. Thus (E.25) gives the corresponding limsup at most $2\sqrt{\eta a}$. Take $\eta\downarrow2\lambda$ after the limit. This proves (E.4) and its special case (E.5).

### E.8. Finite positive witnesses and exact finite-prefix representation

For positive noise, leave zero fixed, move every tail point above $R$ to $R$, and round $[a,R]$ downward on a mesh of spacing $h$. This map preserves positivity, normalization, the gap, and atom mass, and it does not increase the exponential budget. For every $s>0$ and $t\ge a$,
$$
 \left|\frac{d}{dt}\frac{s}{s+t}\right|\le\frac1{4a},
 \qquad \mu((R,\infty))\le M e^{-\lambda R}.
$$
Thus the displacement changes every observation by at most
$h/(4a)+M e^{-\lambda R}$, uniformly over the infinite grid. With
$$
 h=a\delta/2,\qquad
 R\ge\max\{a,\lambda^{-1}\log(8M/\delta)\},
$$
the change is at most $\delta/4$ for each spectrum. Apply this to the pair from (E.31), whose original coordinate difference is at most $\delta/2$. The finite pair differs by at most $\delta$ on every coordinate, still has target gap $q_{n_\delta}$, and belongs to exactly the same fixed-budget class. This proves the finite-support assertion for positive noise.

For exact finite-prefix data, use the following elementary barycenter fact: the integral of an integrable map $v$ with values in $\mathbb R^d$ is a convex combination of at most $d+1$ actual values of $v$, after discarding a null set. To see that the barycenter lies in the convex hull, first note that it lies in its closure. If it is in the relative interior, it lies in the convex hull itself. At a relative boundary, a supporting affine functional is nonnegative on the range and has integral zero, so the range lies almost surely in its zero hyperplane. Reduce the dimension and repeat. Caratheodory's theorem then gives at most $d+1$ points. This is a classical finite-dimensional moment representation, not a new theorem here.

Apply the fact separately to each $\mu_m^\pm$ with
$$
 v(t)=(f_1(t),\ldots,f_m(t),\mathbf1_{\{0\}}(t),e^{\lambda t}).
$$
The map is integrable by (E.1). At most $m+3$ finite support points per spectrum preserve the first $m$ observations, the atom mass, and the exponential moment exactly. No infinite family of moments is preserved or supplied to the estimator.

### E.9. Operational resolution scales and strict limits of the claim

For Matsubara spacing $p=2$, write a desired error as $\epsilon=e^{-x}$, $x\to\infty$. The joint theorem identifies the leading frequency threshold and deterministic precision threshold as
$$
 m\sim\frac{x^2}{8\lambda a},\qquad
 \log(1/\delta)\sim\frac{x^2\log x}{4\lambda a}.           \tag{E.34}
$$
The precise threshold interpretation uses a fixed margin: for any fixed $\tau\in(0,1)$, increasing both right-hand sides by a factor $1+\tau$ suffices eventually for risk at most $e^{-x}$; decreasing either by a factor $1-\tau$ makes that guarantee impossible eventually. For $p>1$, the second right-hand side is multiplied by $p-1$. This follows by substituting the proposed scales into (E.4), noting $\log L\sim2\log x$, and using monotonicity of risk in prefix size and error bound. No assertion at the margin-free transition point is made.

At any fixed positive $a,\lambda$, (E.5) implies
$$
 R_{\infty,p}(\delta)=o\bigl([\log(1/\delta)]^{-r}\bigr)
 \quad\hbox{for every }r>0,
$$
whereas $R_{\infty,p}(\delta)/\delta^r\to\infty$ for every $r>0$. Thus a fixed exponential budget improves the earlier logarithmic-power obstruction without yielding a Holder-stable inverse in this error norm. These are consequences of the proved formula, not independent inventions.

The following boundaries remain explicit.

- The critical prior $e^{\eta\sqrt t}$, and general powers $e^{\eta t^\alpha}$ with $1/2\le\alpha<1$, are not classified by this part. The old outer-function condition is sufficient, not asserted necessary.
- The theorem is for a fixed externally known budget. It neither infers that budget from the same data nor proves its realization by a Hamiltonian or material. In particular, the exponential-in-physical-frequency locality bound in [E-R5] does not imply our stronger Gaussian-frequency assumption.
- A gap is essential. If positive support can approach zero and $\delta>0$, then $\delta_0$ and $\delta_t$, for sufficiently small positive $t$, satisfy the same budget and differ by at most $2\delta$ on every coordinate, while their atom masses differ by one. The risk is then $1/2$.
- The case $M=1$ contains only $\delta_0$ and has risk zero; it is excluded. No uniformity as $M\downarrow1$, $\lambda\downarrow0$, $p\downarrow1$, $a\downarrow0$, or temperature varies is claimed.
- The zero-frequency optical atom need not equal superfluid stiffness. The theorem does not certify superconductivity.
- The conclusions concern the stated mathematical experiment. No global priority or external peer-review outcome is asserted, and no Lean verification has been performed.

### E.10. Attribution and net increment

The Laguerre formulas, orthogonality, exterior growth, reproducing kernels, Jordan decomposition, Cauchy-Schwarz, finite geometric identity, and finite-dimensional moment representation are classical. Existing Christoffel-function atom estimates are part of the prior-work baseline [E-R4]. General rational optimal recovery and positive Stieltjes interpolation remain important comparison classes.

Relative to the exact inherited manuscript, the new assertion is the sharp joint law (E.3)-(E.5) on one fixed, unbounded exponential-budget class, with a constructive estimator and an admissible positive pair that hides from the entire noisy grid. Part II's logarithmic-integrability hypothesis excludes this budget. Part III requires one fixed finite upper cutoff. Neither of those established results alone gives this theorem. The denominator-weighted Laguerre kernel supplies prefix cancellation, fixed weighted variation, and future-coordinate factorial smallness together; those three obligations are verified in Sections E.4-E.6.

The power-grid statement describes the range of the same proof; it is not counted as multiple separate discoveries. The resource statement is a corollary. The contribution must be assessed after subtracting these classical mechanisms. Failure to locate an identical formula is not evidence of priority.

### E.11. References added in this continuation

[E-R1] NIST Digital Library of Mathematical Functions, Section 18.3, Table 18.3.1, Laguerre orthogonality and normalization. https://dlmf.nist.gov/18.3 . Accessed 30 November 2026.

[E-R2] NIST Digital Library of Mathematical Functions, Section 18.14, equation 18.14.8, Laguerre pointwise inequality. https://dlmf.nist.gov/18.14.E8 . Accessed 30 November 2026.

[E-R3] D. Borwein, J. M. Borwein and R. E. Crandall, Effective Laguerre Asymptotics, SIAM Journal on Numerical Analysis 46 (2008), 3285-3312, DOI 10.1137/07068031X. Author manuscript: https://www.reed.edu/physics/faculty/crandall/papers/Laguerre-f.pdf . The elementary proof (E.7) is included, so the argument does not rely on importing the stronger expansion.

[E-R4] B. Simon, The Christoffel-Darboux Kernel, in Perspectives in Partial Differential Equations, Harmonic Analysis and Applications, Proceedings of Symposia in Pure Mathematics 79 (2008), 295-335. Author version: https://arxiv.org/abs/0806.1528 . Reproducing and variational kernel methods and their relation to point masses are prior work.

[E-R5] D. A. Abanin, W. De Roeck and F. Huveneers, Exponentially Slow Heating in Periodically Driven Many-Body Systems, Physical Review Letters 115, 256803 (2015), DOI 10.1103/PhysRevLett.115.256803. Author version: https://arxiv.org/abs/1507.01474 . This motivates the distinct critical physical-frequency tail boundary; it is not a justification for the stronger prior (E.1).

### E.12. Reproduction scope

The accompanying exact-arithmetic script checks finite-degree reproducing identities, the kernel norm, zero total signed mass, prefix cancellation, the partial-fraction residual identity, and the upper coefficient bound on explicitly listed cases. A separate numerical script can visualize the asymptotic certificate exponents. These finite checks are diagnostics for algebra and implementation; the quantified theorem is supported by the proof above. Neither script is Lean validation or a proof of the general theorem.


---

## Part VI. Critical exponential-frequency priors

This part resolves the critical square-root-tail recovery problem left open in Part V. Earlier parts are preserved verbatim as historical mathematical content; their open-status remarks about this particular critical case are superseded by Theorem 1 below. Other unresolved ranges and physical-realization limitations remain open.

### Critical exponential-frequency priors for noisy isolated-atom recovery

### Abstract

We determine the minimax order for the mass of an isolated atom from a finite or infinite quadratic grid of normalized Stieltjes observations with bounded coordinatewise errors. The unknown is a probability measure on $\{0\}\cup[a,\infty)$, with fixed $a>0$, satisfying one fixed budget $\int e^{\eta\sqrt t}\,d\mu\le M$, where $\eta>0$ and $M>1$. At the nodes $s_j=\gamma j^2$, the risk is of order $[1+\min\{m,\log(1/\delta)\}]^{-r}$, with $r=2\sqrt a(\gamma^{-1/2}+\eta/\pi)$. The constants are uniform in the number of observations and sufficiently small positive noise. A rational Chebyshev certificate combined with classical Meixner–Pollaczek polynomials gives an estimator whose actual observation coefficients have at most exponential growth. The lower bound uses a reproducing kernel at the exterior atom, retains the algebraic factor in the exact infinite pole product, and constructs positive measures with a uniform budget that cancel a prefix and hide from every later coordinate. Finite positive spectra suffice. We also give the corresponding adaptive Gaussian precision law and a precisely limited local-Hamiltonian source of the exponential-frequency budget. The theorem identifies the sharp exponent and matching multiplicative order, not the leading minimax constant.

### 1. Observation experiment and main theorem

Fix $a,\eta,\gamma>0$ and $M>1$. Let

$$
X_a=\{0\}\cup[a,\infty),\qquad
\mathcal P_{a,\eta,M}=\left\{\mu\in\operatorname{Prob}(X_a):
\int e^{\eta\sqrt t}\,d\mu(t)\le M\right\}.
$$

The target is $\theta(\mu)=\mu(\{0\})$. For each positive integer $j$, put

$$
s_j=\gamma j^2,\qquad f_j(t)=\frac{s_j}{s_j+t},\qquad
F_j(\mu)=\int f_j(t)\,d\mu(t).
$$

We observe $y_j=F_j(\mu)+e_j$, $|e_j|\le\delta$, for $1\le j\le m$. The value $m=\infty$ means the entire countable grid with the same coordinatewise error guarantee. Normalization, the gap, and the single tail budget are the only side information. No exact moment values are supplied.

The minimax absolute error is

$$
R_m(\delta)=\inf_A\sup_{\mu\in\mathcal P_{a,\eta,M}}
\sup_{\|e\|_\infty\le\delta}|A(F(\mu)+e)-\theta(\mu)|.
$$

The infimum is over all estimators on the indicated transcript, with no restriction to linear or rational procedures. Allowing randomized estimators and expected absolute loss gives the same lower and upper orders, by the identical-data two-point argument and the deterministic upper construction. The constant estimate $1/2$ has risk at most $1/2$.

Write

$$
c=\sqrt{a/\gamma},\qquad \tau=2\eta/\pi,\qquad
y=\tau\sqrt a,\qquad r=2c+y
=2\sqrt a\left(\frac1{\sqrt\gamma}+\frac\eta\pi\right).
\tag{1.1}
$$

In Section 2, $y$ denotes this fixed scalar; an observed transcript is always written with a subscript $y_j$. Section 3 explicitly redefines $y$, $c$, and $r$ as local integration or recurrence variables; those local meanings end with that section, and the rate exponent elsewhere is always (1.1).

**Theorem 1 (critical-tail minimax order).** There exist constants $c_0,C_0,\delta_0>0$, depending only on $(a,\eta,\gamma,M)$, such that for every positive integer $m$,

$$
c_0(1+m)^{-r}\le R_m(0)\le C_0(1+m)^{-r},
\tag{1.2}
$$

and for all $m\in\mathbb N\cup\{\infty\}$ and $0<\delta\le\delta_0$,

$$
c_0[1+\min\{m,\log(1/\delta)\}]^{-r}
\le R_m(\delta)\le
C_0[1+\min\{m,\log(1/\delta)\}]^{-r}.
\tag{1.3}
$$

The upper bound uses finitely many actual noisy observations. The lower bound holds for every estimator; at positive noise it has finite-support positive witnesses even when all coordinates are observed. At zero noise and finite $m$, at most $m+3$ support points per witness suffice. The complete exact infinite transcript has risk zero.

All class parameters are fixed. No uniformity is asserted as $a\downarrow0$, $\eta\downarrow0$, $M\downarrow1$, or $\gamma$ changes. The notation $u_n\asymp v_n$ denotes upper and lower bounds by fixed positive constants, and does not denote a ratio converging to one. The result includes arbitrary joint paths of the frequency count and precision.

#### 1.1. Interpretation and contribution boundary

The gap separates the target atom from the remaining spectrum. The exponential-frequency budget limits how much mass can be hidden at large $\sqrt t$. In this critical class the two pieces of information add their contributions to the algebraic exponent, while bounded errors still cause logarithmic stability. To reduce the error to $\epsilon$, both the number of accessible frequencies and the logarithm of reciprocal measurement error must be of order $\epsilon^{-1/r}$, up to fixed constants.

The tools have substantial classical antecedents. Optimal recovery with noisy linear data and a dual coefficient penalty is classical [R3]. Positive Stieltjes interpolation and Nevanlinna continuation have established theory [R4,R5]. Noisy Matsubara reconstruction with Pollaczek polynomials, including a joint data/noise convergence theorem, appears in [R6]. Direct pole and residue recovery by Pollaczek expansions is treated in [R7]. Multipoint Pade theory already treats isolated atoms and convergence controlled by support, moments and nodes [R8,R9]. The special functions and infinite product used here are classical [R1,R2].

The precise result established here is the fixed-budget exponent in (1.2)–(1.3), including actual coefficient stability and positive lower pairs hidden from all later coordinates. It is not a claim to have introduced noisy continuation, Pollaczek expansions, isolated-pole recovery or optimal-recovery duality. The inspected prior theorems do not state (1.3) for this same class and error norm; the literature comparison remains limited by the unavailable original Barnsley residue-bounding article [R10] and incompletely inspected weighted-rational approximation leads. Absence of a matching result in the inspected material is not a claim of exhaustive priority verification.

#### 1.2. Proof structure

Section 2 constructs a rational certificate and controls every noisy coefficient. Section 3 proves a fixed-budget positive lower bound. Their combination proves (1.2)–(1.3). Section 4 transfers the result to a Gaussian precision experiment, using standard information inequalities. Section 5 derives a sufficient microscopic tail budget by a classical local-commutator argument and states the extra gap and observation assumptions needed to use the recovery theorem. Section 6 treats boundary cases.

### 2. Constructive upper bound

#### U.2. Two elementary bounds for classical Meixner–Pollaczek polynomials

Use the standard symmetric Meixner–Pollaczek polynomials, abbreviated by
$P_N^{(\lambda)}(x)=P_N^{(\lambda)}(x;\pi/2)$. Their classical generating function is

$$
 \sum_{N\ge0}P_N^{(\lambda)}(x)z^N
 =(1-iz)^{-\lambda+ix}(1+iz)^{-\lambda-ix}
 =(1+z^2)^{-\lambda}\exp(2x\arctan z),\qquad |z|<1.
\tag{U.4}
$$

This is NIST DLMF 18.23.7. It may equally be used as the definition here. Differentiation gives

$$
 (N+1)P_{N+1}^{(\lambda)}(x)
 =2xP_N^{(\lambda)}(x)-(N+2\lambda-1)P_{N-1}^{(\lambda)}(x),
\quad P_0=1,\ P_1=2x.
\tag{U.5}
$$

Thus $P_{2k}$ is an even real polynomial of degree $2k$. The recurrence agrees with DLMF 18.22.8 at $\varphi=\pi/2$.

**Lemma U2 (global real-axis estimate, parameter two).** For $N\ge1$, $x\in\mathbb R$,

$$
 |P_N^{(2)}(x)|\le e(N+1)e^{\pi|x|/2}.
\tag{U.6}
$$

**Proof.** For $|z|<1$, the Möbius map $(1+iz)/(1-iz)$ has positive real part. Therefore $|\Re\arctan z|<\pi/4$. The exponential in (U.4) has modulus at most $e^{\pi|x|/2}$. On $|z|=q$, Cauchy's coefficient formula gives

$$
 |P_N^{(2)}(x)|\le
 q^{-N}e^{\pi|x|/2}\frac1{2\pi}\int_0^{2\pi}
          |1+q^2e^{2i\phi}|^{-2}\,d\phi
 =\frac{q^{-N}}{1-q^4}e^{\pi|x|/2}.
$$

The integral identity follows by expanding the two geometric series; only matching Fourier modes survive. Choose $q=N/(N+1)$. Then $q^{-N}\le e$ and $(1-q^4)^{-1}\le(1-q)^{-1}=N+1$. This proves (U.6). No large-$x$ or fixed-$x$ asymptotic is used. $\square$

For $u>0$, put

$$
 Q_N^{(\lambda)}(u)=i^{-N}P_N^{(\lambda)}(iu).
$$

It is real and has the positive-coefficient generating function

$$
 \sum_{N\ge0}Q_N^{(\lambda)}(u)z^N
 =(1-z^2)^{-\lambda}\left(\frac{1+z}{1-z}\right)^u.
\tag{U.7}
$$

The coefficients are nonnegative because the last factor equals
$\exp(2u\sum_{j\ge0}z^{2j+1}/(2j+1))$; they are positive for $u>0$.

**Lemma U3 (exterior growth with no imported asymptotic theorem).** For every fixed $u>0$,

$$
 Q_{2k}^{(1)}(u)\asymp_u(k+1)^u,\qquad
 Q_{2k}^{(2)}(u)\asymp_u(k+1)^{u+1}.
\tag{U.8}
$$

Also $Q_{2k}^{(2)}(u)\ge k+1$, and for every $u\ge0$,

$$
 Q_{2k}^{(2)}(u)\le\frac{16}{9}\,4^k3^u.
\tag{U.9}
$$

**Proof.** At parameter one, (U.5) becomes

$$
 Q_{N+1}^{(1)}=Q_{N-1}^{(1)}+\frac{2u}{N+1}Q_N^{(1)}.
$$

Write $E_k=Q_{2k}^{(1)}$, $O_k=Q_{2k+1}^{(1)}$, so $(E_0,O_0)=(1,2u)$ has positive entries. Two steps give

$$
 \binom{E_{k+1}}{O_{k+1}}=
 \begin{pmatrix}
 1&u/(k+1)\\
 u/(k+3/2)&1+u^2/((k+1)(k+3/2))
 \end{pmatrix}\binom{E_k}{O_k}.
\tag{U.10}
$$

Both row sums are $1+u/(k+1)+O_u((k+1)^{-2})$. Positivity implies that the minimum of the two entries at step $k+1$ is at least the smaller row sum times the preceding minimum, and the maximum is at most the larger row sum times the preceding maximum. The logarithms of either row-sum product equal $u\log(k+1)+O_u(1)$, since the error series is summable. This proves the first equivalence in (U.8), for both $E_k$ and $O_k$.

Equation (U.7) gives the exact convolution

$$
 Q_{2k}^{(2)}(u)=\sum_{j=0}^kQ_{2j}^{(1)}(u).
\tag{U.11}
$$

Summing the first estimate proves the second one. The positive recurrence gives $Q_{2j}^{(1)}(u)\ge1$, hence $Q_{2k}^{(2)}(u)\ge k+1$. Finally, evaluate the positive series (U.7), with $\lambda=2$, at $z=1/2$. A single coefficient is at most the sum:
$$
 2^{-2k}Q_{2k}^{(2)}(u)\le (1-1/4)^{-2}3^u=\tfrac{16}{9}3^u.
$$
This proves (U.9). $\square$

#### U.3. A product certificate with two complementary resources

Let $n\ge2$, $\ell=\lfloor n/2\rfloor$, $k=n-\ell$. Split the actual measured poles into the first $\ell$ poles and the remaining $k$ poles. Put

$$
 A_i=\sqrt{a+\gamma i^2},\quad
 C_\ell=\cosh\left(2\sum_{i=1}^\ell\operatorname{arsinh}(c/i)\right),
\quad D_n(t)=\prod_{i=1}^n(1+t/s_i).
$$

The inherited rational Chebyshev construction, normalized to equal one at the target atom, is

$$
 W_\ell(t)=\frac{(-1)^\ell}{2C_\ell}
 \left(\prod_{i=1}^\ell\frac{v+A_i}{v-A_i}
        +\prod_{i=1}^\ell\frac{v-A_i}{v+A_i}\right),
 \qquad v^2=a-t.
\tag{U.12}
$$

It is independent of the square-root branch, belongs to
$\{N(t)/D_\ell(t):\deg N\le\ell\}$, satisfies $W_\ell(0)=1$, and

$$
 |W_\ell(t)|\le C_\ell^{-1}\quad(t\ge a),\qquad
 C_\ell\asymp_c(\ell+1)^{2c}.
\tag{U.13}
$$

Indeed, on $t=a+v_0^2$, the two products in (U.12) have unit modulus and are conjugate. The value at zero follows from
$(A_i-\sqrt a)/(A_i+\sqrt a)=\exp[-2\operatorname{arsinh}(c/i)]$.
Finally $\operatorname{arsinh}(c/i)=c/i+O_c(i^{-3})$, so the sum equals $c\log(\ell+1)+O_c(1)$. This is the previously established rational certificate; it is not new in this continuation.

Define

$$
 J_k(t)=\frac{P_{2k}^{(2)}(\tau\sqrt{t-a})}
                   {P_{2k}^{(2)}(i\tau\sqrt a)},\qquad
 H_n(t)=W_\ell(t)\frac{J_k(t)}{\prod_{i=\ell+1}^n(1+t/s_i)}.
\tag{U.14}
$$

Since $P_{2k}$ is even, $J_k(t)$ is a real polynomial of degree $k$, including for $t< a$. Its normalization is nonzero by Lemma U3. Hence

$$
 H_n(0)=1,\qquad
 H_n(t)=N_n(t)/D_n(t),\quad\deg N_n\le n.
$$

For $t\ge a$, the last denominator in (U.14) is at least one. Lemmas U2–U3 give

$$
 |H_n(t)|\le
 \frac{e(2k+1)}{C_\ell Q_{2k}^{(2)}(y)}
 e^{\eta\sqrt{t-a}}
 \le\frac{e(2k+1)}{C_\ell Q_{2k}^{(2)}(y)}e^{\eta\sqrt t}.
\tag{U.15}
$$

Thus the affine estimator represented by $H_n$ has deterministic bias at most

$$
 b_n:=\frac{Me(2k+1)}{C_\ell Q_{2k}^{(2)}(y)}
 \le C_{a,\eta,\gamma,M}(n+1)^{-r}.
\tag{U.16}
$$

This uses the prior once, as an integral bound; it never treats a moment as measured data. The separate factors contribute exponents $2c$ and $y$, respectively.

#### U.4. Actual coefficient growth, uniformly over both pole blocks

Because all poles are simple and $\deg N_n\le n$, write

$$
 H_n(t)=\alpha_0+\sum_{j=1}^n\alpha_j\frac{s_j}{s_j+t},
 \quad \alpha_j=\frac{N_n(-s_j)}{s_jD_n'(-s_j)}.
\tag{U.17}
$$

The intercept multiplies known total mass one. Every other coefficient multiplies an actual noisy coordinate, so the additional worst error is $\delta\sum_j|\alpha_j|$.

Here is one explicit exponential bound; it is deliberately not optimized. Define

$$
 K_0=\frac{16}{9}3^{\tau\sqrt a},\qquad
 H=128(1+c)^2 3^{\tau\sqrt\gamma}>1.
\tag{U.18}
$$

Then

$$
 \boxed{\sum_{j=1}^n|\alpha_j|\le K_0 nH^n.}
\tag{U.19}
$$

**Proof.** Write $N_\ell^{\rm Ch}=W_\ell D_\ell$. Formula (U.12) gives the genuine polynomial identity

$$
 N_\ell^{\rm Ch}(t)=
 \frac{\prod_{i=1}^\ell(v+A_i)^2+
       \prod_{i=1}^\ell(v-A_i)^2}
       {2C_\ell\prod_{i=1}^\ell s_i},\qquad v^2=a-t.
\tag{U.20}
$$

Unlike the unfactored rational expression, this identity is valid at every pole. Consequently it handles $j\le\ell$ and $j>\ell$ with the same estimate, without evaluating a singular rational expression.

At $t=-s_j$, put $v=A_j$. Since $|A_j-A_i|\le A_j+A_i$, $C_\ell\ge1$, and
$$
 A_j+A_i\le \sqrt\gamma(j+i+2c)
 \le\sqrt\gamma(1+c)(n+i),\qquad1\le i\le\ell,\ 1\le j\le n,
$$
we have
$$
 |N_\ell^{\rm Ch}(-s_j)|
 \le (1+c)^{2\ell}\binom{n+\ell}{\ell}^{\!2}
 \le[16(1+c)^2]^n.
\tag{U.21}
$$

The last inequality uses $n+\ell\le2n$. From (U.9), $Q_{2k}^{(2)}(y)\ge1$, and
$\tau\sqrt{a+s_j}\le\tau\sqrt a+\tau\sqrt\gamma n$,
$$
 |J_k(-s_j)|
 =\frac{Q_{2k}^{(2)}(\tau\sqrt{a+s_j})}{Q_{2k}^{(2)}(y)}
 \le K_0 4^k3^{\tau\sqrt\gamma n}
 \le K_0[4\,3^{\tau\sqrt\gamma}]^n.
\tag{U.22}
$$

The full numerator is $N_n=N_\ell^{\rm Ch}J_k$. Finally,
$$
 |s_jD_n'(-s_j)|
 =\prod_{i\ne j}|1-(j/i)^2|
 \ge\prod_{i\ne j}|1-j/i|
 =\binom nj^{-1}\ge2^{-n}.
\tag{U.23}
$$

Inserting (U.21)–(U.23) into (U.17), then summing $n$ terms, proves (U.19). $\square$

#### U.5. Finite certificate and joint-path consequence

For every $n\ge2$ with $n\le m$, the constructed estimator satisfies

$$
 \boxed{R_m(\delta)\le
 \min\left\{\frac12,
 \frac{Me(2k+1)}{C_\ell Q_{2k}^{(2)}(y)}
       +\delta K_0nH^n\right\}.}
\tag{U.24}
$$

Every quantity in this bound is explicit: $Q_{2k}^{(2)}$ can be evaluated by the positive recurrence (U.5). No continuum optimization or unknown smoothness norm is required. Taking $n=m$ proves the finite exact-data upper bound, with $m=1$ absorbed into the fixed constant.

For $0<\delta\ll1$, set $L=\log(1/\delta)$ and take
$$
 n=\min\{m,\lfloor L/(2\log H)\rfloor\},
$$
with the usual infinity convention. When $m\ge2$ and $L$ is sufficiently large, this gives $n\ge2$ and $n\asymp_H\min(m,L)$. The noise term obeys
$\delta K_0nH^n\le K_0n e^{-L/2}$, which is at most a constant multiple of $(n+1)^{-r}$. Equation (U.24) therefore proves the noisy upper bound in Theorem 1. The finitely many smaller-prefix or larger-error cases are absorbed by the constant estimate $1/2$.

This upper proof remains valid along arbitrary joint paths $m\to\infty$, $\delta\downarrow0$, including paths crossing between frequency and precision limitations. The next section constructs positive spectra with the same fixed budget and controls the entire later noisy grid to prove the matching lower bound.

### 3. Matching lower bound

Put $B=\eta+\pi/\sqrt\gamma$, $\beta=2B$, and $r_*=r$. Thus $\beta\sqrt a/\pi=r$.

#### L.2. A classical orthogonal family, with the needed identities derived

Use the Meixner–Pollaczek polynomials $P_k(x)=P_k^{(1/2)}(x;\pi/2)$. This is a classical family [R1]. To fix normalization without importing an asymptotic theorem, define them by
$$
\sum_{k\ge0}P_k(x)z^k
=(1-iz)^{-1/2+ix}(1+iz)^{-1/2-ix}
=\frac{\exp(2x\arctan z)}{\sqrt{1+z^2}}.
\tag{L.5}
$$
For real $z$ sufficiently close to zero the formula and its derivatives are dominated by an integrable exponential when multiplied by $\operatorname{sech}(\pi x)$. The beta integral, after the substitution $u=e^{2\pi x}$, gives
$$
\int_{\mathbb R}e^{vx}\operatorname{sech}(\pi x)\,dx
=\frac{1}{\cos(v/2)},\qquad |v|<\pi.
\tag{L.6}
$$
Consequently the integral of the product of the two generating functions at small real $z,w$ is
$$
\frac{1}{\sqrt{1+z^2}\sqrt{1+w^2}
\cos(\arctan z+\arctan w)}=\frac1{1-zw}.
$$
Differentiating at $z=w=0$ establishes
$$
\int_{\mathbb R}P_k(x)P_l(x)\operatorname{sech}(\pi x)\,dx
=\mathbf1_{k=l}.
\tag{L.7}
$$
Differentiating (L.5) also yields
$$
(k+1)P_{k+1}(x)=2xP_k(x)-kP_{k-1}(x),\quad
P_0=1,\ P_1=2x.
\tag{L.8}
$$
Thus $P_k$ has degree $k$, nonzero leading coefficient, and parity $k$.

Fix $\beta=2B$. The endpoint value is justified in Section L.4 by the exact Euler product. Let $w_\beta$ be the probability law obtained by sending a real variable with density $\operatorname{sech}(\pi x)$ to
$$
t=a+(\pi x/\beta)^2.
$$
Equivalently, with $y=\sqrt{t-a}$, its density in $y\ge0$ is
$$
\frac{2\beta}{\pi}\operatorname{sech}(\beta y)\,dy
\le\frac{4\beta}{\pi}e^{-\beta y}\,dy.
\tag{L.9}
$$
The functions
$$
U_k(t)=(-1)^kP_{2k}\!\left(\frac{\beta}{\pi}\sqrt{t-a}\right)
\tag{L.10}
$$
are actual real polynomials of degree $k$ in $t$. They are orthonormal for $w_\beta$, and they span all polynomials through their respective degrees.

#### L.3. Elementary sharp exterior kernel growth

Set $c=\beta\sqrt a/\pi>0$, and define $Q_k=i^{-k}P_k(ic)$. Equation (L.8) gives the positive recurrence
$$
(k+1)Q_{k+1}=2cQ_k+kQ_{k-1},\quad Q_0=1,\ Q_1=2c.
\tag{L.11}
$$
Every $Q_k$ is positive. Put $d=c-1/2>-1/2$, and group two consecutive values as $v_n=(Q_{2n},Q_{2n+1})^T$. The recurrence gives $v_{n+1}=A_nv_n$, with a matrix whose entries are nonnegative. With $k=n+1$, the first and second row sums are exactly
$$
r_{1,k}=1+\frac d k,\qquad
r_{2,k}=1+\frac d k+\frac{2d^2}{k(2k+1)}.
\tag{L.12}
$$
For clarity, the first row is $((2n+1)/(2n+2),2c/(2n+2))$, and the second row is $2c/(2n+3)$ times the first row plus $(0,(2n+2)/(2n+3))$. Both row sums are positive, with $r_{1,k}\le r_{2,k}$. Therefore the minimum component is bounded below by $\min(1,2c)\prod_{k=1}^n r_{1,k}$, and the maximum is bounded above by $\max(1,2c)\prod_{k=1}^n r_{2,k}$. Since
$$
\prod_{k=1}^n r_{1,k}
=\frac{\Gamma(n+1+d)}{\Gamma(1+d)\Gamma(n+1)}\asymp_c(n+1)^d,
\quad
\prod_{k=1}^n\frac{r_{2,k}}{r_{1,k}}
\le\exp\!\left(\sum_{k=1}^\infty
\frac{2d^2}{k(2k+1)(1+d/k)}\right)<\infty,
$$
we obtain $Q_{2n}\asymp_c(n+1)^{c-1/2}$. The power estimate for the first product follows directly by summing $\log(1+d/k)=d/k+O_c(k^{-2})$, so even the displayed gamma identity is optional.

Because $U_k(0)=Q_{2k}$, the reproducing kernel and its norm obey
$$
K_n(0,t)=\sum_{k=0}^n U_k(0)U_k(t),\qquad
\kappa_n^2=\sum_{k=0}^n U_k(0)^2,
$$
$$
\int p(t)K_n(0,t)\,dw_\beta=p(0)\quad(\deg p\le n),
\quad \int K_n(0,t)^2\,dw_\beta=\kappa_n^2,
\quad \kappa_n\asymp_c(n+1)^c.
\tag{L.13}
$$
The last estimate follows by summing $(k+1)^{2c-1}$, whose exponent is greater than $-1$. This argument avoids an imported Darboux asymptotic and has no arbitrarily small exponent loss.

#### L.4. Exact prefix cancellation and a fixed weighted variation budget

Define
$$
D_n(t)=\prod_{j=1}^n\left(1+\frac{t}{\gamma j^2}\right),
\qquad \nu_n=\delta_0-D_n(t)K_n(0,t)w_\beta(dt).
\tag{L.14}
$$
Polynomial reproduction gives $\nu_n(X_a)=0$, $\nu_n\{0\}=1$, and
$$
\int f_j\,d\nu_n=0\quad(1\le j\le n),
\tag{L.15}
$$
because $D_n$ is of degree $n$, whereas $f_jD_n$ is of degree $n-1$, and both take the value one at zero.

The classical Euler product for the hyperbolic sine [R2] gives, for $t>0$,
$$
D_n(t)\le D_\infty(t)=\frac{\sinh(\pi\sqrt{t/\gamma})}{\pi\sqrt{t/\gamma}}
\le\frac{e^{\pi\sqrt{t/\gamma}}}{2\pi\sqrt{t/\gamma}}.
\tag{L.16}
$$
The denominator factor is essential at the endpoint $\beta=2B$. Indeed, writing $y=\sqrt{t-a}$, equations (L.9) and (L.16) imply
$$
\int e^{2\eta\sqrt t}D_\infty(t)^2dw_\beta(t)
\le\frac{\beta\gamma}{\pi^3}
\int_0^\infty\frac{e^{\beta(\sqrt{a+y^2}-y)}}{a+y^2}\,dy
\le\frac{\beta\gamma e^{\beta\sqrt a}}{2\pi^2\sqrt a}.
$$
The equality $\beta=2(\eta+\pi/\sqrt\gamma)$ has cancelled the exponential tails; the remaining inverse quadratic factor is integrable. Define
$$
C_\beta^2=\frac{\beta\gamma e^{\beta\sqrt a}}{2\pi^2\sqrt a}.
\tag{L.17}
$$
Cauchy–Schwarz then gives
$$
W_n:=\int e^{\eta\sqrt t}\,d|\nu_n|(t)
\le1+\kappa_n\left(\int e^{2\eta\sqrt t}D_\infty(t)^2dw_\beta\right)^{1/2}
\le1+C_\beta\kappa_n.
\tag{L.18}
$$
The auxiliary $\beta$ is fixed, not changed with the number of observations. In particular, the exponential budget of the admissible positive spectra below does not grow with precision.

Put $b_0=\min\{1,M-1\}>0$,
$$
q_n=\frac{b_0}{1+C_\beta\kappa_n},\qquad
\ell_n=\nu_n^+(X_a)=\nu_n^-(X_a)=\tfrac12\|\nu_n\|_{\rm TV},
$$
$$
\mu_n^\pm=q_n\nu_n^\pm+(1-q_n\ell_n)\delta_0.
\tag{L.19}
$$
Since $q_n\ell_n\le b_0/2\le1/2$, these are nonnegative probabilities. Their budgets satisfy
$$
\int e^{\eta\sqrt t}\,d\mu_n^\pm
=1+q_n\int(e^{\eta\sqrt t}-1)\,d\nu_n^\pm
\le1+q_nW_n\le1+b_0\le M.
\tag{L.20}
$$
Their difference is $q_n\nu_n$, so their target gap is exactly $q_n$, and their first $n$ data coordinates coincide. Equations (L.13) and (L.19) give
$$
q_n\asymp_{a,\eta,\gamma,M}(n+1)^{-c},\qquad c=r_*.
\tag{L.21}
$$
Hence $R_n(0)\ge q_n/2$. This is a lower bound for every estimator, not only for a particular reconstruction method.

#### L.5. The same pair hides from every later Matsubara coordinate

For $f_s(t)=s/(s+t)$, polynomial division and reproduction give the exact identity
$$
I_n(s):=\int f_s\,d\nu_n
=D_n(-s)\left(1-\int f_s(t)K_n(0,t)\,dw_\beta\right).
\tag{L.22}
$$
For completeness, divide $D_n(t)=D_n(-s)+(s+t)A(t)$. The polynomial part $sA$ has integral against $K_n$ equal to its value $sA(0)=1-D_n(-s)$, proving (L.22).

The finite geometric identity, valid for every $t\ge0$, reads
$$
\frac{s}{s+t}=\sum_{k=0}^n(-t/s)^k
+(-t/s)^{n+1}\frac{s}{s+t}.
$$
Its polynomial terms reproduce the value one at zero. Thus
$$
\left|1-\int f_sK_n\,dw_\beta\right|
\le s^{-n-1}\kappa_n\left(\int t^{2n+2}dw_\beta\right)^{1/2}.
\tag{L.23}
$$
For $j>n$, $s_j=\gamma j^2$ and
$$
|D_n(-s_j)|\le\frac{s_j^n}{\gamma^n(n!)^2},\qquad
\frac{|D_n(-s_j)|}{s_j^{n+1}}
\le\frac{1}{\gamma^{n+1}((n+1)!)^2}.
\tag{L.24}
$$
Set $r=n+1$. From (L.9),
$$
\int t^{2r}dw_\beta
\le\frac{4\beta}{\pi}\int_0^\infty(\sqrt a+y)^{4r}e^{-\beta y}dy
\le\frac4\pi e^{\beta\sqrt a}\frac{(4r)!}{\beta^{4r}}.
\tag{L.25}
$$
Since the multinomial coefficient $(4r)!/(r!)^4$ is at most $4^{4r}$,
$$
\frac{\sqrt{(4r)!}}{(r!)^2}\le16^r.
\tag{L.26}
$$
Define
$$
H_0=\frac{2}{\sqrt\pi}e^{\beta\sqrt a/2},\qquad
\rho=\frac{16}{\beta^2\gamma}.
$$
Crucially, $\beta=2(\eta+\pi/\sqrt\gamma)$ implies
$\beta\sqrt\gamma>2\pi>4$, so $0<\rho<1$ with no extra condition that would lose the limiting exponent. Combining all the preceding inequalities and $q_n\kappa_n\le b_0/C_\beta$ proves
$$
\boxed{\quad\sup_{j\ge1}|F_j(\mu_n^+)-F_j(\mu_n^-)|
\le\frac{b_0H_0}{C_\beta}\rho^{n+1}.\quad}
\tag{L.27}
$$
The first $n$ coordinates are exactly zero; the bound controls every later coordinate simultaneously.

Take $n_\delta$ to be the least nonnegative integer for which the right side of (L.27) is at most $\delta/2$. Then
$$
n_\delta=\frac{\log(1/\delta)}{\log(1/\rho)}+O(1).
\tag{L.28}
$$
The entire error boxes of the pair intersect. Consequently $R_{\infty}(\delta)\ge q_{n_\delta}/2$. Since $\kappa_n$ increases, $q_n$ decreases, and for all $m$,
$$
R_m(\delta)\ge\tfrac12q_{\min\{m,n_\delta\}}.
\tag{L.29}
$$
Here $\beta=2B$ and $c=r_*$ are fixed. Equations (L.21), (L.28), and (L.29), absorbing fixed multiplicative rescalings of $\log(1/\delta)$ into constants, prove both lower bounds of Theorem 1. No auxiliary limit or exponent loss is needed.

#### L.6. Finite positive spectra, with no loss of the fixed budget

For positive noise, keep zero fixed, move every tail point above $R$ to $R$, and round $[a,R]$ down on a mesh of size $h$. The map preserves normalization, positivity, gap and atom mass; it does not increase $e^{\eta\sqrt t}$. Moreover
$$
|f_s'(t)|\le1/(4a)\quad(t\ge a,s>0),\qquad
\mu((R,\infty))\le M e^{-\eta\sqrt R}.
$$
The resulting observation change is at most $h/(4a)+M e^{-\eta\sqrt R}$, simultaneously for every positive frequency. Choose $h=a\delta/2$ and $R\ge\max\{a,[\eta^{-1}\log(8M/\delta)]^2\}$. Each spectrum changes by at most $\delta/4$; the already slackened pair in (L.27) then has coordinate gaps at most $\delta$, still below the $2\delta$ overlap threshold. Its target gap remains $q_{n_\delta}$.

For exact finite prefixes, apply the ordinary finite-dimensional barycenter/Caratheodory representation separately to each probability measure using the integrable vector
$$
(f_1,\ldots,f_m,\mathbf1_{\{0\}},e^{\eta\sqrt t}).
$$
At most $m+3$ actual finite support points preserve the first $m$ observations, atom mass and exponential budget. Here is a self-contained justification of the finite-dimensional step. If an integrable random vector takes values in a set S in R^d, its mean lies in the closed convex hull of S by separation. Work inside the affine hull of that closed convex hull. If the mean is on its relative boundary, a supporting affine functional is nonnegative on S and has expectation zero; hence the vector lies almost surely in the supporting hyperplane. Restrict to that full-measure set and repeat, reducing dimension each time. Eventually the mean is in the relative interior of the closed convex hull of the retained range. For a convex set, its relative interior agrees with that of its closure and is contained in the set itself; hence the mean lies in the convex hull of the retained actual values. Caratheodory's theorem represents it by at most d+1 of them. Apply this with d=m+2. Every chosen support point belongs to X_a, and all displayed functions are integrable. This proves the asserted m+3 bound and does not add a moment oracle.

### 4. Resource consequences and statistical precision

#### C.1. Frequency count and precision

Consequently risk at most epsilon requires m at least c_1 epsilon^{-1/r} and log(1/delta) at least c_2 epsilon^{-1/r}, for sufficiently small epsilon. It suffices to take both quantities at least C_1 epsilon^{-1/r}, with fixed constants. Necessity is up to constants; neither threshold is an exact minimax constant. The exponential-frequency prior improves the exponent relative to the previously proved no-tail exponent 2 sqrt(a/gamma), while the infinite-data inverse still has logarithmic, rather than Holder, stability in the coordinatewise error norm.

#### C.2. Independent Gaussian observations and arbitrary adaptive designs

This is an application of the statistical transfer already established in Part IV of the inherited manuscript, not a new general testing principle. To make the statement self-contained, a policy chooses a finite random sequence of indices j_t<=m and positive precisions v_t, each measurable in the preceding observations and its independent random seed. It receives

$$
Y_t=F_{j_t}(\mu)+v_t^{-1/2}Z_t,
\quad Z_t\overset{\mathrm{iid}}\sim N(0,1),
\quad \sum_t v_t\le B\quad\hbox{almost surely}.
$$

The policy may stop adaptively; countably many observations are also allowed if their total precision is bounded by B and the statistical experiment is defined by the increasing observation sigma-fields. There is no free exact-data transcript. Indices can be any positive integers when m=infinity. Define the minimax expected absolute error A_m(B) and root-mean-square error Q_m(B) over this experiment, including arbitrary randomized estimators and policies.

**Corollary C2.** For B sufficiently large and every m in the positive integers union {infinity},

$$
A_m(B)\asymp Q_m(B)
\asymp[1+\min\{m,\log B\}]^{-r}.
$$

The implicit constants depend only on the same fixed class parameters. The two risks are separate minimax quantities; their comparability follows from the bounds below, not from interchanging infima.

**Upper proof.** At depth n>=2 the upper construction has bias at most C(n+1)^{-r} and coefficient sum S_n<=K_0 nH^n. If S_n>0, take independent measurements with v_j=B|alpha_j|/S_n for each nonzero coefficient. Then the noise in the affine estimate has variance S_n^2/B. (If all coefficients vanish, the estimator is constant and has no noise.) Clipping to [0,1] cannot increase either pointwise absolute or squared error. Choose n=min{m,floor(log B/(4 log H))}. For sufficiently large B and m>=2, its standard deviation is at most K_0 n B^{-1/4}, which is bounded by a fixed multiple of (n+1)^{-r}. The triangle inequality gives the expected absolute error; Minkowski's inequality gives the same root-mean-square bound. The case m=1 is absorbed by a fixed constant. This policy is nonadaptive, so it is an admissible upper competitor for the larger class.

**Lower proof.** The lower construction supplies a pair with target gap q_n>=c(n+1)^{-r}, exact equality of the first n coordinates, and all-coordinate discrepancy at most A rho^{n+1}, where 0< rho<1 and A is fixed. If m is smaller than a chosen noise-limited depth, use n=m: the two adaptive transcript laws then agree exactly, regardless of how the first m indices are selected. Otherwise choose n_B=ceil(log(4A^2B)/(2 log(1/rho))), increased to be nonnegative. The conditional Gaussian relative entropy for a measurement of precision v_t is v_t times its squared mean difference divided by two. The chain rule therefore bounds the relative entropy of the entire adaptive transcript by

$$
\mathrm{KL}(P_+\Vert P_-)\le (B/2)A^2\rho^{2(n_B+1)}\le1/8.
$$

Random seeds have the same distribution under both states. For countably many measurements, relative entropy is the supremum of that of the finite observation sigma-fields, so the same bound holds. Pinsker's inequality yields total variation at most 1/4. Testing the two target values by thresholding any estimator at their midpoint gives maximum expected absolute error at least q_{n_B}(1-TV)/4; root-mean-square error is at least expected absolute error for each state. Choose the exact-prefix pair when m<=n_B, and the uniformly hidden pair otherwise. Since n_B is comparable to 1+log B, the asserted lower order follows.

If finite-support witness spectra are desired, round the pair with all-coordinate perturbation at most one fourth of its discrepancy allowance. Section L.6 gives such a downward rounding that preserves the fixed budget and target gap. Choosing n_B with a larger fixed additive slack keeps the same entropy bound and order. Thus the result does not rely on nonphysical signed states or infinitely supported hard pairs.

### 5. Locality and the exponential-frequency prior

#### C.3. A locality-based exponential-frequency budget

The factorial nested-commutator mechanism is classical; in particular it appears in Abanin, De Roeck and Huveneers, PRL 115,256803 (2015), equations (5)--(9), https://arxiv.org/pdf/1507.01474. Their dissipative commutator response is not the positive spectral probability below. At a tracial state its expectation of a commutator vanishes. We use the positive transition measure and give its own elementary normalization and bound.

Consider a finite tensor-product spin system with self-adjoint H=sum_Z h_Z, each h_Z supported on at most k>=1 sites, and

$$
\sup_i\sum_{Z\ni i}\|h_Z\|\le J<\infty.
$$

Let a nonzero observable O be supported on at most s>=1 sites. Let rho be a density matrix commuting with H and set q=Tr(rho O^*O)>0, K=||O||^2/q>=1, b=max{s,k-1,1}, Lambda=2Jb. The case J=0 is trivial (all frequencies are zero); assume J>0 below. In a simultaneous eigenbasis for H and rho define the probability spectral measure on the real frequency axis by

$$
\sigma(d\omega)=q^{-1}\sum_{i,j}\rho_i|O_{ji}|^2
                  \delta_{E_j-E_i}(d\omega).
$$

Let mu be its pushforward under t=omega^2. These are positive probabilities, not the dissipative response sigma used in the cited paper.

**Lemma C3 (explicit prior).** For each 0< eta<2/Lambda, with z=(eta Lambda/2)^2<1,

$$
\int e^{\eta\sqrt t}\,d\mu(t)
\le 2K\frac{1+z}{(1-z)^2}=:M_{\rm loc}.
$$

If J,k,s and K are uniform in system size, this prior is uniform in system size. The constants are sufficient, not optimal.

**Proof.** Expand ad_H^n(O) into ordered local commutator strings. A nonzero new commutator must meet the union of the supports already selected. After l terms this union has at most s+l(k-1) sites. Summing the norms of the possible next terms is at most J times that size. The commutator inequality ||[A,B]||<=2||A||||B|| therefore gives by induction on the string length

$$
\|\operatorname{ad}_H^n(O)\|
\le\|O\|(2J)^n\prod_{l=0}^{n-1}(s+l(k-1))
\le\|O\|\Lambda^n n!.
$$

In the energy basis, (ad_H^n O)_{ji}=(E_j-E_i)^n O_{ji}. Consequently

$$
\int\omega^{2n}\,d\sigma
=q^{-1}\operatorname{Tr}\rho(\operatorname{ad}_H^nO)^*
                                      \operatorname{ad}_H^nO
\le K\Lambda^{2n}(n!)^2.
$$

For u>=0, exp(u)<=2 cosh(u). Also binom(2n,n)>=4^n/(2n+1), because it is the largest of the 2n+1 binomial coefficients with sum 4^n. Termwise summation of the nonnegative series gives

$$
\int e^{\eta|\omega|}\,d\sigma
\le2K\sum_{n\ge0}(\eta\Lambda)^{2n}\frac{(n!)^2}{(2n)!}
\le2K\sum_{n\ge0}(2n+1)z^n
=2K\frac{1+z}{(1-z)^2}.
$$

This proves the lemma. The identical argument works for a state supported on a degenerate ground eigenspace. It does not require a thermal Gibbs state.

#### C.4. What this supplies, and what it does not

If the positive transition spectrum additionally has no nonzero frequency below a known Delta>0, then mu belongs to P with a=Delta^2 and M=M_loc. A gapped ground-state transition measure satisfies this support condition when rho is supported on the ground eigenspace; for a general finite-temperature or tracial state a many-body ground-state gap alone does not imply a transition-frequency gap. In all cases normalization q and a valid K bound must be known as side information if they are to set the estimator's constants.

The quantities F_j=q^{-1}Tr[rho O^* f_j(ad_H^2)O] are positive-resolvent data in operator Hilbert space, where the expression is equivalently the explicit energy-basis sum above. They should not be identified with a conventional conductivity or Matsubara Green function without deriving the response convention and its normalization. A grid gamma=(2pi T)^2 can be chosen in that experiment, but this does not turn a ground-state correlation into a finite-temperature state.

The upper reconstruction guarantee from Theorem 1 applies to this subclass whenever these specific data are supplied with the stated errors. The positive hard pairs of the full class have not been realized by local Hamiltonians with the same microscopic budgets. Accordingly the theorem does not supply a matching minimax lower bound for all such Hamiltonians, does not infer the gap from noisy data, and does not identify the atom with superfluid stiffness. The local prior calculation and its use are a delimited applicability corollary, not an additional independent originality claim.

### 6. Boundaries

If M=1, the only allowed state is delta_0 and the risk is zero. If M>1 is fixed and a uniform positive gap is removed, then for every delta>0, delta_0 and delta_t with t>0 sufficiently small have target difference one, satisfy the same exp(eta sqrt(t)) budget, and differ by at most 2delta in all coordinates; hence the worst error is 1/2. In the genuine critical class with a,eta,gamma>0 and M>1 fixed, the full exact infinite transcript has risk zero: the finite-prefix upper bounds tend to zero. This last conclusion uses explicit finite estimators, not an interchange of an infimum with an infinite-coordinate limit.

### 7. References and verification scope

The mathematical proof above uses the displayed classical identities and elementary estimates; it does not depend on an unverified large-degree special-function asymptotic. The finite exact checks supplied with this draft test recurrence, orthogonality, polynomial reproduction, normalization, and actual partial fractions. Such finite calculations cannot certify an infinite-dimensional theorem. No result in this draft has been verified by the Lean kernel, and no external peer-review outcome is asserted.

- **[R1]** NIST Digital Library of Mathematical Functions, §§18.19, 18.22 and 18.23, especially equations 18.22.8 and 18.23.7. https://dlmf.nist.gov/18.19 ; https://dlmf.nist.gov/18.22.E8 ; https://dlmf.nist.gov/18.23.E7 . Classical Meixner–Pollaczek definitions, recurrence and generating function.
- **[R2]** NIST Digital Library of Mathematical Functions, equation 4.36.1. https://dlmf.nist.gov/4.36.E1 . Euler product for the hyperbolic sine.
- **[R3]** K. Yu. Osipenko, *Best methods for approximating analytic functions given with an error*, Mathematics of the USSR-Sbornik 46(3), 353–374 (1983). https://doi.org/10.1070/SM1983v046n03ABEH002939 . Theorem A provides the general optimal-recovery framework; it does not by itself evaluate the weight and nodes in this paper.
- **[R4]** Y. Grabovsky, *Reconstructing Stieltjes functions from their approximate values: a search for a needle in a haystack*, SIAM Journal on Applied Mathematics 82(4), 1135–1166 (2022). https://doi.org/10.1137/21M1392279 . Positive interpolation and approximate-data uncertainty.
- **[R5]** J. Fei, C.-N. Yeh and E. Gull, *Nevanlinna Analytical Continuation*, Physical Review Letters 126, 056402 (2021). https://doi.org/10.1103/PhysRevLett.126.056402 . Positive spectral continuation from Matsubara data; this has a different target and does not state the current fixed-class atom-risk theorem.
- **[R6]** G. Cuniberti, E. De Micheli and G. A. Viano, *Reconstructing the Thermal Green Functions at Real Times from Those at Imaginary Times*, Communications in Mathematical Physics 216, 59–83 (2001). https://doi.org/10.1007/s002200000324 ; https://arxiv.org/abs/cond-mat/0109175 . Theorem 5 includes joint finite-data/noise convergence in its reconstruction norm.
- **[R7]** E. De Micheli and G. A. Viano, *Numerical recovery of location and residue of poles of meromorphic functions*, Numerische Mathematik 117, 147–183 (2011). https://doi.org/10.1007/s00211-010-0345-0 ; https://arxiv.org/abs/1409.1145 . The deposited preprint was inspected; its half-integer sample grid, relative noisy samples and boundary regularity differ from the full class here.
- **[R8]** A. A. Gonchar and G. Lopez Lagomasino, *On Markov's theorem for multipoint Pade approximants*, Mathematics of the USSR-Sbornik 34(4), 449–459 (1978). https://doi.org/10.1070/SM1978v034n04ABEH001218 . Compact-support convergence and isolated poles.
- **[R9]** G. Lopez Lagomasino, *Conditions for convergence of multipoint Pade approximants for functions of Stieltjes type*, Mathematics of the USSR-Sbornik 35(3), 363–376 (1979). https://doi.org/10.1070/SM1979v035n03ABEH001537 . Moment/node conditions for exact convergence on unbounded support.
- **[R10]** M. Barnsley, *The bounding properties of the multipoint Pade approximant to a series of Stieltjes on the real line*, Journal of Mathematical Physics 14(3), 299–313 (1973). https://doi.org/10.1063/1.1666314 . Bibliographic identity verified from primary records; the original article was not available for theorem-level comparison. No inference of noncoverage is made from this access limitation.
- **[R11]** D. A. Abanin, W. De Roeck and F. Huveneers, *Exponentially Slow Heating in Periodically Driven Many-Body Systems*, Physical Review Letters 115, 256803 (2015). https://doi.org/10.1103/PhysRevLett.115.256803 ; https://arxiv.org/abs/1507.01474 . Factorial local-commutator estimates motivate the explicitly derived prior in Section 5; neither a transition hard gap nor the current normalized resolvent experiment follows from that paper alone.

Source conditions and availability were checked on 30 November 2026. The limits recorded above remain part of the scientific scope.


## Part VII. Isospectral local chains and raw fermionic observations

### Data-based recovery of a boundary zero-mode residue in local free-fermion chains


### 1. Result and exact scope

The compact-spectrum lower bounds can be realized by genuine one-dimensional nearest-neighbour Hamiltonians, with two-dimensional local Hilbert spaces, uniformly bounded local interactions, a uniform many-body gap above a two-dimensional ground space, and an exponentially localized conserved boundary fermion. The hard Hamiltonians can have the same chain length and **the same entire one-particle and many-body energy spectra**. Their boundary zero-mode residues differ even when any fixed number of exact spectral sum rules is supplied.

At a fixed inverse temperature beta, the observed data are the actual boundary fermionic Matsubara Green function. For uniformly bounded absolute errors in that *unscaled* Green function, the sharp leading minimax law is

$$
\log R_m(\epsilon)
=-(\kappa+o(1))\min\left\{m,
\frac{\log(1/\epsilon)}{2\log\log(1/\epsilon)}\right\},
\qquad
\kappa=\log\frac{\Omega+\Delta}{\Omega-\Delta}.
\tag{1.1}
$$

Here epsilon tends to zero and m tends to infinity along any joint path. In particular

$$
\lim_{\epsilon\downarrow0}
\frac{\log R_\infty(\epsilon)\log\log(1/\epsilon)}
{\log(1/\epsilon)}=-\frac\kappa2.
\tag{1.2}
$$

The lower bound continues to hold if the estimator receives the chain length, all energy levels, all partition functions, and any fixed finite collection of spectral moments as side information. It already holds among chains whose boundary zero-mode residue lies between 1/4 and 3/4. Complete continuous imaginary-time observations admit the same lower construction; the exact estimate needed for that extension is proved in Section 7.

More formally let C_loc be the union, over all odd finite N, of the matrices in Section 2 with theta in [1/4,3/4]. Let S_r(J) consist of N, the multiset spec(J), and the numbers <e_1,J^(2k)e_1> for 1<=k<=r. Define

$$
R^{\rm or}_{m,r}(\epsilon)=\inf_A\sup_{J\in\mathcal C_{\rm loc}}
\sup_{\|\xi\|_\infty\le\epsilon}
\left|A\left(S_r(J),(G_J(i\nu_j)+\xi_j)_{j\le m}\right)-\theta(J)\right|.
\tag{1.3}
$$

For m=infinity, the sequence is the entire positive fermionic grid. The same definition without S_r gives the data-only risk. Formulae (1.1)--(1.2) hold for both risks. Giving all many-body energies or all partition functions adds no information to S_r for these quadratic chains. The exact moment assertion concerns polynomial spectral sum rules; any fixed finite set of polynomial moments is contained in the above finite r after enlarging r. It does not concern arbitrary extra observables or the hopping coefficients. The continuous-time risk replaces the sequence by the entire measurable Green-function curve and uses an L-infinity error bound.

This is an information limit for inference from specified correlation data and side information. The hopping matrix elements are **not** supplied. If the entire Hamiltonian is an input and computation is unrestricted, diagonalization determines the residue. No computational lower bound for known-Hamiltonian QMC algorithms is asserted.

All constants and limiting statements fix 0 < Delta < Omega, beta > 0 and the finite number r of supplied squared-frequency moments. No limit uniform in temperature, the gap, bandwidth, or r is claimed. Chain size is unrestricted; explicit witnesses have length O(log(1/epsilon)/log log(1/epsilon)). A fixed-dimensional inverse problem can have a different small-noise asymptotic.

### 2. The microscopic model and observable

Let J be an N by N real symmetric tridiagonal matrix with zero diagonal and strictly positive off-diagonal entries b_1,...,b_{N-1}. Assume

$$
\operatorname{spec}J\subset[-\Omega,-\Delta]\cup\{0\}
\cup[\Delta,\Omega].
\tag{2.1}
$$

The chain Hamiltonian is

$$
H_J=\sum_{k=1}^{N-1}b_k(c_k^\dagger c_{k+1}
+c_{k+1}^\dagger c_k),
\qquad\{c_i,c_j^\dagger\}=\delta_{ij},\quad
\{c_i,c_j\}=0.
\tag{2.2}
$$

Jordan--Wigner transforms this into the open XX spin chain

$$
H_J=\frac12\sum_{k=1}^{N-1}b_k
(X_kX_{k+1}+Y_kY_{k+1}).
\tag{2.3}
$$

The local two-site term has norm b_k. Since b_k is a matrix entry of J, b_k <= ||J|| <= Omega. Thus every interaction has norm at most Omega and the sum of interaction norms touching a site is at most 2 Omega, independently of N. The on-site Hilbert space has dimension two. The boundary fermion c_1 is a one-site spin lowering operator, with no Jordan--Wigner string.

Write rho_beta = exp(-beta H_J)/Tr exp(-beta H_J), and define the ordinary boundary thermal fermionic Green function by

$$
G_J(\tau)=-\operatorname{Tr}(\rho_\beta c_1(\tau)c_1^\dagger),
\quad 0<\tau<\beta,
\quad c_1(\tau)=e^{\tau H_J}c_1e^{-\tau H_J},
\tag{2.4}
$$

with fermionic Matsubara transform

$$
G_J(i\nu_j)=\int_0^\beta e^{i\nu_j\tau}G_J(\tau)d\tau,
\quad \nu_j=\frac{(2j-1)\pi}{\beta},\quad j\ge1.
\tag{2.5}
$$

Let rho_J be the spectral measure of J at e_1, and let mu_J be its pushforward under E -> E^2. The target is

$$
\theta(J)=\rho_J\{0\}=\mu_J\{0\}
=\langle e_1,P_{\ker J}e_1\rangle.
\tag{2.6}
$$

The zero diagonal gives chiral symmetry SJS=-J, where S=diag(1,-1,1,...). Since Se_1=e_1, rho_J is symmetric. It is a probability because ||e_1||=1. Thus mu_J is a probability on {0} union [a,b], with a=Delta^2 and b=Omega^2.

#### Lemma 2.1. The actual Green function equals the resolvent

For every beta > 0,

$$
G_J(i\nu_j)=\langle e_1,(i\nu_j-J)^{-1}e_1\rangle
=-\frac i{\nu_j}F_j(\mu_J),
\quad
F_j(\mu)=\int\frac{\nu_j^2}{\nu_j^2+t}d\mu(t).
\tag{2.7}
$$

In imaginary time,

$$
G_J(\tau)=-\frac12\int
\frac{\cosh((\beta/2-\tau)\sqrt t)}
{\cosh(\beta\sqrt t/2)}d\mu_J(t).
\tag{2.8}
$$

**Proof.** Orthogonally diagonalize J. A mode with energy E has occupation (1+exp(beta E))^{-1}. Its imaginary-time contribution is -exp(-E tau)/(1+exp(-beta E)). Integration against exp(i nu_j tau), using exp(i nu_j beta)=-1, gives 1/(i nu_j-E). Sum with boundary weights. Pair the equal weights at E and -E to obtain (2.7) and (2.8). The atom at E=0 contributes -theta/2 in (2.8) and theta/(i nu_j) in (2.7). These statements include the zero mode without taking a singular-temperature limit. The total spectral weight equals one by the canonical anticommutation relation; no additional normalization oracle is needed. QED.

#### Lemma 2.2. Physical interpretation and uniform localization

If N is odd, J has one simple zero eigenvalue. Let u be its real unit eigenvector, chosen with u_1>0. Then d_0=sum_k u_k c_k is a conserved zero-energy fermion, and

$$
\Gamma=d_0+d_0^\dagger,
\quad \Gamma^2=1,
\quad[H_J,\Gamma]=0,
\quad\{\Gamma,(-1)^{\sum c_k^\dagger c_k}\}=0.
\tag{2.9}
$$

Moreover theta=u_1^2 is the infinite-time averaged symmetrized boundary-Majorana autocorrelation:

$$
\lim_{T\to\infty}\frac1T\int_0^T
\frac12\operatorname{Tr}\rho_\beta
\{X_1(t),X_1\}\,dt=\theta,
\qquad X_1=c_1+c_1^\dagger.
\tag{2.10}
$$

If theta >= 1/4, then for every integer ell >= 0, with

$$
q=1-\Delta^2/\Omega^2\in(0,1),
$$

the zero-mode vector obeys

$$
\left(\sum_{k>2\ell+1}|u_k|^2\right)^{1/2}\le2q^\ell.
\tag{2.11}
$$

Consequently truncating Gamma to the first 2 ell+1 sites has operator-norm error at most 2 q^ell.

**Proof.** Irreducible real Jacobi matrices have simple spectrum: an eigenvector is uniquely determined by its first component through the tridiagonal recurrence, and that component cannot vanish. Chiral symmetry pairs nonzero eigenvalues, so odd N leaves exactly one zero eigenvalue. Diagonalizing the quadratic Hamiltonian proves conservation and the CAR identities in (2.9). The symmetrized correlation in (2.10) is the scalar function sum_E rho_J{E} cos(Et), independently of beta. Its time average removes all nonzero E.

For localization put p_ell(J)=(I-J^2/Omega^2)^ell. Its difference from the zero-mode projection has norm at most q^ell by (2.1). The vector p_ell(J)e_1 is supported on sites 1,...,2 ell+1 because J is tridiagonal. Since P_0 e_1=u_1 u and u_1>=1/2, the tail estimate follows. For a real coefficient vector v, the CAR imply (sum_k v_k(c_k+c_k^dagger))^2=||v||_2^2 I; hence its operator norm is ||v||_2. Under Jordan--Wigner, the truncated sum is supported on the first 2 ell+1 spin sites. This proves the last assertion. QED.

The term “localized conserved boundary zero mode” here refers to (2.9)--(2.11). It does not assert a topological invariant, a particular interacting universality class, or robustness to arbitrary symmetry-breaking perturbations.

### 3. Exact inverse spectral realization

#### Lemma 3.1. Every finite symmetric spectrum with positive weights gives a local chain

Let mu be a probability on the finite set {0,t_0,...,t_q}, where 0< a<=t_0<...< t_q<=b and every point has positive mass. Define the symmetric probability rho by placing mass mu{0} at zero and mass mu{t_i}/2 at each of plus and minus sqrt(t_i). There is a unique real Jacobi matrix with positive off-diagonal entries whose boundary spectral measure is rho. It has size N=2q+3, zero diagonal, norm at most Omega, and spectrum exactly

$$
0,\quad\pm\sqrt{t_0},...,\pm\sqrt{t_q}.
\tag{3.1}
$$

**Proof.** Apply Gram--Schmidt to 1,E,...,E^{N-1} in L^2(rho), choosing positive leading coefficients. These vectors are linearly independent because a nonzero polynomial of degree at most N-1 cannot vanish at N distinct points. Multiplication by E is a self-adjoint operator on this N-dimensional space. Orthogonality makes its matrix tridiagonal; the ratios of successive positive leading coefficients make the off-diagonal entries positive. Symmetry of rho gives the kth polynomial parity (-1)^k, so each diagonal coefficient is zero. The initial polynomial is the constant one because rho is a probability. The multiplication operator's spectral measure at that vector is exactly rho. Its eigenvalues and norm are the support points and their largest absolute value. The same construction determines the recurrence coefficients uniquely. QED.

This is the classical Jacobi/orthogonal-polynomial chain mapping, reproved here to control its exact assumptions. It is not counted as a new mathematical discovery. Primary sources for related exact physical chain mappings are Chin--Rivas--Huelga--Plenio, J. Math. Phys. 51, 092109 (2010), DOI 10.1063/1.3490188, arXiv:1006.4507, and Vinet--Zhedanov, Phys. Rev. A 85, 012323 (2012), DOI 10.1103/PhysRevA.85.012323, arXiv:1110.6474. The latter's perfect-transfer restrictions are not imposed here.

If two measures have the same support but different positive weights, the resulting chains are isospectral. Their second-quantized many-body spectra are also identical: each many-body energy is the sum of an occupied subset of their common one-particle energies, with the same multiplicity. Hence all partition functions at all inverse temperatures agree. If t_0=a, their ground-space dimension is exactly two and their first excitation energy above that ground space is Delta. The two ground states differ only in occupation of the unique zero mode. This is a gap above the ground space, not a claim that all many-body transition frequencies exceed Delta.

### 4. A constructive upper bound on the genuine fermionic grid

Set

$$
\lambda=(2\pi/\beta)^2,\quad
s_j=\nu_j^2=\lambda(j-1/2)^2,
\quad
\kappa=\operatorname{arcosh}\frac{a+b}{b-a}.
\tag{4.1}
$$

For n>=1 define

$$
D_n(t)=\prod_{j=1}^n(1+t/s_j),
\quad P_n(t)=T_n((a+b-2t)/(b-a)),
\quad C_n=\cosh(n\kappa),\quad E_n=(1+C_n)^{-1}.
\tag{4.2}
$$

The rational function h_n=P_n/[(1+C_n)D_n] satisfies

$$
|h_n(0)-1|=E_n,\qquad
\sup_{t\in[a,b]}|h_n(t)|\le E_n.
\tag{4.3}
$$

Write its partial fractions as

$$
h_n(t)=\alpha_0+\sum_{j=1}^n\alpha_j\frac{s_j}{s_j+t}.
\tag{4.4}
$$

For K=2(a+b+2 lambda)/(b-a),

$$
\sum_{j=1}^n|\alpha_j|\le4n^2 E_n(Kn^2)^n.
\tag{4.5}
$$

**Proof of the coefficient bound.** The residue formula gives

$$
|\alpha_j|=E_n\frac{|P_n(-s_j)|}{Q_{j,n}},
\quad
Q_{j,n}=\prod_{k\ne j}\left|1-\frac{(j-1/2)^2}{(k-1/2)^2}\right|.
$$

Elementary factorial cancellation yields

$$
Q_{j,n}=\frac{(2j-1)(n-j)!(n+j-1)!}
{4\prod_{k=1}^n(k-1/2)^2}.
\tag{4.6}
$$

Since the product in the denominator of the reciprocal is at most (n!)^2 and (n-j)!(n+j-1)! >= (n-1)!n!, one has Q_{j,n}^{-1} <= 4n. The standard elementary inequality T_n(x)<=(2x)^n for x>=1 gives |P_n(-s_j)|<=(K n^2)^n. Summing proves (4.5). QED.

Suppose z_j=G_J(i nu_j)+xi_j with |xi_j|<=epsilon. Form y_j=-nu_j Im z_j. The actual normalized errors satisfy |y_j-F_j|<=nu_j epsilon; they are not uniformly epsilon. The estimate

$$
\widehat\theta_n=\alpha_0+\sum_{j=1}^n\alpha_j y_j
$$

therefore obeys the explicit physical-data bound

$$
|\widehat\theta_n-\theta|
\le E_n[1+4\sqrt\lambda\,n^3\epsilon(Kn^2)^n].
\tag{4.7}
$$

No data beyond n are used. Clipping to [0,1] cannot increase the error. If normalized F rather than raw G is observed with a uniform error delta, replace the n^3 sqrt(lambda) term by n^2. These are different experiments, although they have the same leading logarithmic rate.

Also

$$
1\le D_n(t)\le D_n(b)\le M_*:=e^{6b/\lambda},
\qquad t\in[a,b],
\tag{4.8}
$$

because sum_{j>=1}(j-1/2)^{-2} <= 6. The constant 6 is a convenient nonsharp bound.

### 5. Isospectral hard chains with fixed exact sum rules

Fix a nonnegative integer r, the number of additionally supplied squared-frequency moments. For n>=1 put q=n+r and take the increasing Chebyshev--Lobatto nodes

$$
t_i=\frac{a+b}{2}-\frac{b-a}{2}\cos\frac{i\pi}{q},
\quad i=0,...,q.
\tag{5.1}
$$

Let ell_i(t)=product_{k neq i}(t-t_k)/(t_i-t_k). Then

$$
\operatorname{sgn}\ell_i(0)=(-1)^i,
\quad
\sum_{i=0}^q|\ell_i(0)|=\cosh(q\kappa)=C_q.
\tag{5.2}
$$

Indeed interpolate the degree-q polynomial T_q((a+b-2t)/(b-a)), whose values at t_i are (-1)^i.

Define the signed measure

$$
\zeta_{n,r}=\delta_0-\sum_{i=0}^q
D_n(t_i)\ell_i(0)\delta_{t_i},
\quad
V_{n,r}=\|\zeta_{n,r}\|_{\rm TV}.
\tag{5.3}
$$

It obeys

$$
\zeta_{n,r}(X)=0,\qquad
\int t^k d\zeta_{n,r}=0\quad(1\le k\le r),
\quad
\int\frac{s_j}{s_j+t}d\zeta_{n,r}=0\quad(1\le j\le n),
\tag{5.4}
$$

and

$$
1+C_q\le V_{n,r}\le1+M_*C_q.
\tag{5.5}
$$

**Proof.** For mass use polynomial interpolation of D_n, of degree n<=q. For the kth moment use t^k D_n, of degree n+k<=q and value zero at zero. For the jth coordinate use D_n(t)s_j/(s_j+t), a polynomial of degree n-1 with value one at zero. The variation identity is 1+sum_i D_n(t_i)|ell_i(0)|, so (4.8) and (5.2) give (5.5). QED.

Both Jordan parts have mass V_{n,r}/2. Let

$$
\mu^{\pm}_{\rm hard}=2\zeta_{n,r}^{\pm}/V_{n,r},
\quad
\chi_q=\tfrac12\delta_0+
\frac1{2(q+1)}\sum_{i=0}^q\delta_{t_i},
\quad
\widetilde\mu^{\pm}=\tfrac12\mu^{\pm}_{\rm hard}
+\tfrac12\chi_q.
\tag{5.6}
$$

These are genuine probabilities, strictly positive at every point of the common set {0,t_0,...,t_q}. Their difference is zeta_{n,r}/V_{n,r}. Thus their first n Matsubara coordinates and their first r positive squared-frequency moments coincide exactly, while

$$
\widetilde\mu^{-}\{0\}=\frac14,
\quad
\widetilde\mu^{+}\{0\}=\frac14+\frac1{V_{n,r}},
\quad
\frac14\le\widetilde\mu^\pm\{0\}\le\frac34.
\tag{5.7}
$$

For the last bound use V_{n,r}>=2. Applying Lemma 3.1 gives two irreducible chiral chains J^+,J^- with the same length 2(n+r)+3 and the same entire spectrum 0, plus/minus sqrt(t_i). All microscopic bounds, the exact many-body gap Delta, and the uniform localization bound (2.11) hold for both. Their boundary residues differ by

$$
\theta(J^+)-\theta(J^-)=1/V_{n,r}
\asymp e^{-\kappa(n+r)}.
\tag{5.8}
$$

Their first boundary hopping is also bounded below: b_1^2=int t d mu >= a(1-theta)>=a/4, so b_1>=Delta/2. No lower bound is asserted for all other hoppings.

The supplied r moments correspond to the first r nontrivial even moments of the one-particle Green function. All odd moments vanish by chiral symmetry. The common moment values may depend on n; the statement grants these exact values as side information for each pair. It does not claim a single fixed infinite moment sequence across all n. In a compact spectral class, an entire exact moment sequence would determine the measure.

### 6. The entire later frequency transcript remains hidden

For every s>0,

$$
\int\frac{s}{s+t}d\zeta_{n,r}(t)
=D_n(-s)\frac{\prod_{i=0}^q t_i}{\prod_{i=0}^q(s+t_i)}.
\tag{6.1}
$$

**Proof.** Lagrange interpolation gives the resolvent identity

$$
\frac1s-\sum_i\frac{\ell_i(0)}{s+t_i}
=\frac{\prod_i t_i}{s\prod_i(s+t_i)}.
$$

It follows either by multiplication by the denominator and evaluation at its q+1 poles, or directly by interpolating t -> 1/(s+t). Divide the polynomial sD_n(t) by s+t. Its quotient has degree n-1<=q and its remainder is sD_n(-s). The quotient cancels under interpolation. Substituting the displayed resolvent identity proves (6.1). QED.

For j>n the product in D_n(-s_j) is bounded by s_j^n/product_{k<=n}s_k. Consequently the two physical chains satisfy

$$
|G_{J^+}(i\nu_j)-G_{J^-}(i\nu_j)|
\le
\frac{b^{n+r+1}}{V_{n,r}\,\nu_j^{2r+3}
\prod_{k=1}^n\nu_k^2},
\qquad j>n,
\tag{6.2}
$$

and the difference vanishes at j<=n. Define the explicit uniform bound

$$
B^G_{n,r}=\frac{b^{n+r+1}}
{\nu_{n+1}^{2r+3}\prod_{k=1}^n\nu_k^2}.
\tag{6.3}
$$

If B^G_{n,r}<=2 epsilon, the coordinatewise midpoint of the two actual complex Green functions is an admissible epsilon-error transcript for both at every Matsubara frequency. Every estimator, even randomized with expected absolute loss and even given the common side information in Section 1, has worst-case error at least

$$
\frac1{2V_{n,r}}\ge\frac1{2(1+M_*C_{n+r})}.
\tag{6.4}
$$

For only m exact coordinates, take n=m and use (5.4); no noise condition is needed. This establishes a physically realized lower bound for the finite exact-data experiment as well.

### 7. The complete continuous imaginary-time difference

For the pair above the difference Delta G(tau) has the fermionic Fourier representation

$$
\Delta G(\tau)=\frac1\beta\sum_{k\in\mathbb Z}
e^{-i(2k+1)\pi\tau/\beta}
\Delta G(i(2k+1)\pi/\beta).
\tag{7.1}
$$

This series is absolutely and uniformly convergent. One direct justification is that each finite spectral Green function has the stated Fourier coefficients by Lemma 2.1. Their difference has zero endpoint jump because both measures have total mass one. Estimate (6.2), and its complex-conjugate version at negative frequencies, is summable. The uniformly convergent series has the same Fourier coefficients as the continuous difference; uniqueness of Fourier coefficients gives equality. Equivalently multiply by exp(i pi tau/beta) and use ordinary Fourier-series uniqueness on [0,beta].

Hence

$$
\|G_{J^+}-G_{J^-}\|_{L^\infty(0,\beta)}
\le\frac{2b^{n+r+1}}{\beta V_{n,r}\prod_{k=1}^n\nu_k^2}
\sum_{j>n}\nu_j^{-2r-3}.
\tag{7.2}
$$

An entirely explicit sufficient bound, dropping the helpful factor 1/V, is

$$
B^\tau_{n,r}:=
\frac{2b^{n+r+1}}
{\beta\lambda^{r+3/2}(2r+2)(n-1/2)^{2r+2}
\prod_{k=1}^n\nu_k^2}.
\tag{7.3}
$$

The integral comparison sum_{j>n}(j-1/2)^{-2r-3} <= (n-1/2)^{-2r-2}/(2r+2) proves (7.3). Thus if B^tau_{n,r}<=2 epsilon, the midpoint of the entire two imaginary-time functions is within epsilon of both uniformly. The same lower bound (6.4) holds even for access to the whole continuous interval, not merely finitely many time points.

Conversely, a function observed with uniform error epsilon has each unscaled Matsubara Fourier coefficient within beta epsilon of its exact value. Substitution into the explicit estimator (4.7) therefore gives the same leading upper bound. No assertion is made that uniform time-domain and uniform frequency-domain noise balls are identical; these direct estimates establish their matching leading rates for this target.

The physical values at tau=0+ and beta- are both -1/2 for all symmetric spectra and are equal for the hard pair. Exact endpoint normalization therefore supplies no extra distinguishing datum.

### 8. Proof of the sharp logarithmic laws

The elementary product identity

$$
\prod_{k=1}^n\nu_k^2
=\lambda^n\left[\frac{(2n)!}{4^n n!}\right]^2
\tag{8.1}
$$

and integral bounds for log(n!) give, for fixed r,

$$
-\log B^G_{n,r}=2n\log n+O(n),
\qquad
-\log B^\tau_{n,r}=2n\log n+O(n).
\tag{8.2}
$$

The sequences are eventually decreasing. For B^G this follows explicitly from

$$
\frac{B^G_{n+1,r}}{B^G_{n,r}}
=\frac b{\nu_{n+1}^2}
\left(\frac{\nu_{n+1}}{\nu_{n+2}}\right)^{2r+3}\to0.
$$

For B^tau the displayed explicit bound has ratio b/nu_{n+1}^2 times a factor tending to one. If n_epsilon is the first sufficiently large n for which either bound is at most 2 epsilon, with L=log(1/epsilon), then

$$
n_\epsilon\sim L/(2\log L).
\tag{8.3}
$$

For the upper bound choose u_epsilon as the largest integer n with

$$
\log(4\sqrt\lambda n^3)+n\log K+2n\log n\le L.
\tag{8.4}
$$

Then u_epsilon has the same asymptotic (8.3). For m observations use n=min(m,u_epsilon) in (4.7), so log R_m(epsilon) <= -kappa min(m,u_epsilon)+O(1). For the lower bound take n=min(m,n_epsilon). If n=m, exact prefix equality applies. Otherwise the whole transcript is hidden by the noise bound. Equation (6.4) yields log R_m(epsilon) >= -kappa min(m,n_epsilon)+O_r(1). Because both effective counts have the same asymptotic, their minima with any m tending to infinity have ratio tending to one relative to min(m,L/(2 log L)). This proves (1.1)--(1.2). The time-domain result follows by (7.2)--(7.3) and the beta epsilon Fourier upper bound. Exact finite-prefix observations have risk bounded above and below by fixed positive multiples of exp(-kappa m).

The same proof covers the experiment supplied with or without the side information: the estimator for the upper bound ignores it, and the pair for the lower bound has the same side information. The localized-zero-mode and theta-in-[1/4,3/4] restrictions retain the lower pair, while the upper bound holds over the larger class.

### 9. What is new here, and what is not

The parent compact-spectrum minimax theorem, Chebyshev interpolation, signed-measure two-point bounds, Gram--Schmidt inverse spectral realization, Jordan--Wigner transformation, free-fermion Green functions, and the localization estimate by polynomial functional calculus are established ingredients or inherited results. None is represented as independently new.

The candidate increment is a complete same-experiment physical realization: isospectral, uniformly bounded, gapped local chains with localized conserved boundary modes; actual finite-temperature raw fermionic or complete imaginary-time data; explicit all-frequency/all-time indistinguishability; a sharp leading error exponent even after revealing all energies and any fixed finite set of spectral sum rules. The primary-literature comparison and its limits are stated in Appendix R; no exhaustive priority claim is made.

Specific exclusions are essential: no optical-current identification, no Drude or superfluid stiffness claim, no interacting-universality claim, no topological-phase classification, no claim of zero-mode presence/absence discrimination, no lower bound with fully known Hamiltonian coefficients, no fixed-size small-noise asymptotic, no uniform strictly positive bound on every bond, and no free infinite-moment oracle. Both hard chains contain a zero mode with order-one boundary overlap; the hard quantity is its precise residue.

### 10. Finite algebraic checks

The accompanying exact-rational checks verify finite instances of the algebra, not the asymptotic theorem. They construct common-support pairs, check moment/prefix cancellation and the exact rational residual, recover positive Jacobi recurrence coefficients from moments, and check the common characteristic polynomial and exact boundary resolvent. General statements above depend on the written proofs. No Lean verification or external peer-review result is claimed.

The exact-rational check_halfshift.py record contains 78 product identities, 78 reciprocal bounds, 12 summed-coefficient bounds and 60 rational-function reconstructions, all passing, for n=1,...,12. These finite checks test the half-integer-grid residue formulas and their use in the real-noise coefficients.

The separate check_local_chain_exact.py record reports 12 isospectral pairs, 30 exactly cancelled coordinates, 24 exact moment matches, 108 rational residual identities and 132 boundary-resolvent identities. It also checks positivity of Jacobi recurrence coefficients. These finite checks do not prove the continuous-parameter theorem, the asymptotic constant, or a physical novelty claim.


## Part VIII. Whole imaginary time, adaptive precision and real-time comparison

### Complete imaginary-time data do not remove the boundary-memory obstruction


### 1. Exact experiment and the theorem

Fix `0 < a < b < infinity` and `beta > 0`, and write

$$
X=\{0\}\cup[a,b],\qquad \mathcal P=\operatorname{Prob}(X),\qquad
\theta(\mu)=\mu\{0\},
$$
$$
\kappa=\operatorname{arcosh}\frac{a+b}{b-a}
=\log\frac{\sqrt b+\sqrt a}{\sqrt b-\sqrt a}.
$$

For `0 <= tau <= beta`, define the real, continuous function

$$
g_\mu(\tau)=-\frac12\int_X
\frac{\cosh((\beta/2-\tau)\sqrt t)}{\cosh(\beta\sqrt t/2)}\,d\mu(t).
\tag{1}
$$

Its endpoint values are both `-1/2`, independently of the measure, and
`-1/2 <= g_mu(tau) < 0`. The observable is the *ordinary complete thermal
imaginary-time boundary fermionic Green function* of the realizations
specified below, not a freely stipulated positive resolvent.

An observation is a bounded measurable real path `y` with

$$
\|y-g_\mu\|_{L^\infty[0,\beta]}\le\delta.
$$

The minimax risk `R_tau(delta)` is the infimum over all estimators, including
nonlinear ones, of their worst absolute error for `theta`. Internal
randomization is allowed if risk is averaged over that randomization.

**Theorem 1 (whole imaginary-time experiment).** With `L=log(1/delta)`,

$$
\boxed{
\lim_{\delta\downarrow0}
\frac{\log R_\tau(\delta)\,\log L}{L}=-\frac\kappa2.
}
\tag{2}
$$

The same limit holds on the class `C_loc` defined in Part VII, Section 1:
the union over all odd finite lengths of connected, zero-diagonal
positive-nearest-neighbor free-fermion chains with the stated spectral
gap and bandwidth and `theta in [1/4,3/4]`. This class includes the
three-site family used below. The limit holds even if the observer is additionally given the chain
length and the complete one-particle spectrum. Denote this baseline side
information by `I_base = (chain length, complete one-particle spectrum)`;
all thermodynamic quantities determined by that spectrum may also be
supplied. This note's observation-model comparison uses precisely this
side information, without extra exact boundary spectral moments. Each lower-bound pair has
the same length and the same complete spectrum, hence also the same
many-body spectrum and partition function at every temperature. These data
therefore cannot separate that pair. The upper bound uses no such side
information. This is a statement uniform over arbitrary finite chain
lengths, **not** an asymptotic assertion for one fixed finite dimension.

The finite gap and bandwidth specify the nonzero one-particle energies:
`sqrt(a) <= |energy| <= sqrt(b)`. For the second-quantized Hamiltonian at
chemical potential zero, the gap *above its possibly degenerate ground
space* is at least `sqrt(a)`. A unique ground state is neither assumed nor
claimed. The target is boundary zero-mode residue, equivalently the
Cesaro-averaged boundary anticommutator memory. It is not optical Drude
weight, bulk conductivity, a topological invariant, or superfluid density.

### 2. Why (1) is the actual thermal Green function

Let `h` be a finite Hermitian one-particle matrix, and
`H = sum_{r,s} h_{rs} c_r^* c_s`. The equilibrium state at inverse
temperature `beta` is the normalized Gibbs state on fermionic Fock space.
For `0 < tau < beta`, define

$$
G_{11}(\tau)=-\langle c_1(\tau)c_1^*\rangle_\beta,
\qquad c_1(\tau)=e^{\tau H}c_1e^{-\tau H}.
$$

Diagonalize `h=U diag(omega_l) U^*` and set
`rho = sum_l |U_{1l}|^2 delta_{omega_l}`. In the corresponding independent
modes, the Gibbs occupation is `1/(1+exp(beta omega_l))`. Hence directly

$$
G_{11}(\tau)=-\int\frac{e^{-\tau\omega}}{1+e^{-\beta\omega}}
\,d\rho(\omega).
\tag{3}
$$

For a zero-diagonal nearest-neighbor chain, the alternating-sign diagonal
unitary `S` obeys `ShS=-h` and fixes the boundary vector. Thus `rho` is
symmetric. Let `mu` be its pushforward by `omega -> omega^2`. Pairing the
two signs in (3) gives (1), including the zero-energy contribution
`-theta/2`. Formula (3) holds for every positive temperature and every
finite chain; no low-temperature or thermodynamic approximation is used.

For later interpretation, the canonical anticommutation relations give

$$
\langle\{c_1(t),c_1^*\}\rangle_\beta
=(e^{-iht})_{11}=\int e^{-it\omega}\,d\rho(\omega).
$$

Its Cesaro mean converges to `rho{0}=theta`. The unsymmetrized thermal
correlation has Cesaro mean `theta/2`. These are time-averaged statements;
a finite discrete spectrum generally does not have a pointwise
long-time limit. At the endpoint of the Jordan-Wigner map, `c_1` is a
single-spin lowering operator, so the boundary probe is local.

### 3. Exact fermionic Fourier interface, including endpoints

Put

$$
\nu_j=(2j-1)\pi/\beta,\qquad s_j=\nu_j^2,
\qquad \gamma=(2\pi/\beta)^2,\quad j\ge1.
$$

The transform convention is

$$
\widehat g_\mu(\nu)=\int_0^\beta e^{i\nu\tau}g_\mu(\tau)\,d\tau.
$$

Since `exp(i nu_j beta)=-1`, integrating (3) at a single energy gives
`1/(i nu_j-omega)`. Symmetry then yields

$$
\widehat g_\mu(\nu_j)
=-\frac{i}{\nu_j}\int\frac{\nu_j^2}{\nu_j^2+t}\,d\mu(t)
=-\frac{i}{\nu_j}F_j(\mu).
\tag{4}
$$

In particular,

$$
F_j(\mu)=-\nu_j\int_0^\beta\sin(\nu_j\tau)g_\mu(\tau)\,d\tau.
\tag{5}
$$

The cosine transform vanishes by reflection around `beta/2`. This is the
fermionic, half-integer grid, not the bosonic grid of the inherited optical
problem. For an `L^infty`-perturbed observed path, the same integral defines
`Fhat_j`, and

$$
|\widehat F_j-F_j|\le\beta\nu_j\delta.
\tag{6}
$$

The sharper constant `2 beta nu_j delta/pi` is also valid but unnecessary.
Thus the raw measured errors are *not* silently treated as uniform errors
after multiplication by frequency.

For two probability spectra, their difference `d=g_mu-g_mu'` has zero
endpoint values. Its antiperiodic extension is continuous. Since mass
normalization cancels the individual `1/nu` Fourier term, (4) implies

$$
\widehat d(\nu_j)=O(\nu_j^{-3}),
$$

uniformly for the compact class. Therefore the fermionic Fourier series
for the difference is absolutely and uniformly convergent. One can
justify identification without a pointwise Fourier theorem: multiply by
`exp(i pi tau/beta)` to obtain the complete ordinary Fourier system; the
uniformly convergent series and `d` have identical Fourier coefficients,
so they agree in `L^2`, then everywhere by continuity. Consequently

$$
\|d\|_\infty
\le\frac2\beta\sum_{j\ge1}
\frac{|F_j(\mu)-F_j(\mu')|}{\nu_j}.
\tag{7}
$$

An individual `g_mu` has the conventional fermionic endpoint jump under
antiperiodic extension. It is the *difference*, not each individual path,
whose series is absolutely summable. This distinction is essential.

### 4. Constructive upper bound for the actual path noise

Define

$$
D_n(t)=\prod_{j=1}^n(1+t/s_j),\quad
P_n(t)=T_n\left(\frac{a+b-2t}{b-a}\right),\quad
C_n=\cosh(n\kappa),\quad E_n=(1+C_n)^{-1}.
$$

The rational function `q_n=E_n P_n/D_n` is within `E_n` of the indicator
of zero at every point of `X`: it equals `1-E_n` at zero and has absolute
value at most `E_n` on `[a,b]`. Its partial fractions have the form

$$
q_n(t)=c_{0,n}+\sum_{j=1}^nc_{j,n}\frac{s_j}{s_j+t},\qquad
c_{j,n}=\frac{E_nP_n(-s_j)}{
\prod_{k\ne j}(1-s_j/s_k)}.
\tag{8}
$$

The constant term uses only the supplied normalization of the spectrum.
For `Q_n=prod_{k=1}^n(k-1/2)`, an exact factorial calculation gives

$$
\left|\prod_{k\ne j}(1-s_j/s_k)\right|^{-1}
=\frac{4Q_n^2}{(2j-1)(n-j)!(n+j-1)!}\le4n.
\tag{9}
$$

Indeed `Q_n<=n!`, and
`n!^2/[(n-j)!(n+j-1)!] <= n`, by pairing the descending and ascending
factors. Furthermore, for a fixed constant `A=A(a,b,gamma)>1`,

$$
|P_n(-s_j)|\le(A n^2)^n,
$$

because `T_n(x)<= (2x)^n` for `x>=1` and `s_j<=gamma n^2`. Equations
(8)-(9) imply

$$
\sum_{j=1}^n\nu_j|c_{j,n}|
\le4\sqrt\gamma\,n^3 E_n(A n^2)^n.
\tag{10}
$$

Apply (8) to the reconstructed values (5) and clip the result to `[0,1]`.
For all measures and admissible errors,

$$
R_\tau(\delta)\le
E_n\{1+4\beta\sqrt\gamma\,n^3\delta(A n^2)^n\}.
\tag{11}
$$

For fixed `0< zeta<1`, choose
`n=floor((1-zeta)L/(2 log L))`. The logarithm of the noise factor inside
braces is `-zeta L+o(L)`, so it tends to zero. Since
`log E_n=-kappa n+O(1)`, (11), followed by `zeta -> 0`, gives the
upper-risk half of (2).

### 5. A common continuous-time transcript for the hard pairs

The required finite-measure construction is recorded here so that the
time-domain lower bound does not rely on an unproved equivalence of
observation models. Take the `n+1` increasing Chebyshev-Lobatto points

$$
t_i=(a+b)/2-(b-a)\cos(i\pi/n)/2,\quad 0\le i\le n,
$$

and their Lagrange polynomials `L_i`. Put

$$
\zeta_n=\delta_0-\sum_{i=0}^nD_n(t_i)L_i(0)\delta_{t_i},
\qquad V_n=\|\zeta_n\|_{TV}.
\tag{12}
$$

Polynomial interpolation gives zero total mass and exact cancellation of
the first `n` rational kernels. Alternating signs at the Chebyshev nodes
give `sum_i |L_i(0)|=C_n`. Thus

$$
1+C_n\le V_n\le1+M_\infty C_n,
\quad M_\infty=\prod_{j\ge1}(1+b/s_j)<\infty.
\tag{13}
$$

For example, convergence and a usable bound follow from
`log M_infinity <= (b/gamma) sum_j(j-1/2)^(-2)`.
The normalized Jordan parts
`mu_n^+=2 zeta_n^+/V_n` and `mu_n^-=2 zeta_n^-/V_n` are probabilities.
Their zero-atom difference is `theta_n=2/V_n`, hence
`theta_n >= c exp(-kappa n)` for a fixed `c>0`.

For every positive `s`, the exact interpolation identity is

$$
F_s(\mu_n^+)-F_s(\mu_n^-)
=\theta_nD_n(-s)
\frac{\prod_{i=0}^nt_i}{\prod_{i=0}^n(s+t_i)}.
\tag{14}
$$

It vanishes for `s=s_j`, `j<=n`. For `j>n`, every factor `s_j-s_k` is
positive, and consequently

$$
|F_j(\mu_n^+)-F_j(\mu_n^-)|
\le\frac{\theta_n b^{n+1}}
{s_j\prod_{k=1}^n s_k}.
\tag{15}
$$

To make *both* spectra have the same full support and retain an order-one
zero-mode weight, choose the specific common probability from Part VII,
`r_n=chi_n=(1/2)delta_0+[1/(2(n+1))]sum_i delta_{t_i}`, and replace the pair by

$$
\widetilde\mu_n^\pm=\tfrac12\mu_n^\pm+\tfrac12r_n.
\tag{16}
$$

This halves all differences and preserves the exact cancellations. It
also gives zero weights `1/4` and `1/4+1/V_n`, both in `[1/4,3/4]`. It
also makes their symmetric frequency spectra positive at precisely the
same `2n+3` points `0, +/-sqrt(t_i)`, the interface used by the companion
Jacobi-chain realization. No infinitesimal or limiting weight is needed.

Combining (7), (15), and (16),

$$
\|g_{\widetilde\mu_n^+}-g_{\widetilde\mu_n^-}\|_\infty
\le
\frac{\theta_n b^{n+1}}{\beta\prod_{k=1}^ns_k}
\sum_{j>n}\nu_j^{-3}.
\tag{17}
$$

The constants are deliberately conservative: (7) times the factor `1/2`
in (16) gives precisely the displayed prefactor. The positive-frequency
tail satisfies

$$
\sum_{j>n}\nu_j^{-3}
\le\frac{\gamma^{-3/2}}{2(n-1/2)^2}.
\tag{18}
$$

Finally,

$$
\prod_{k=1}^ns_k=\gamma^n
\left[\frac{\Gamma(n+1/2)}{\Gamma(1/2)}\right]^2,
\qquad
\log\left(\prod_{k=1}^ns_k\right)=2n\log n+O(n).
\tag{19}
$$

Equations (17)-(19) bound the path separation by
`exp(-2n log n+O(n))`. Choose
`n=ceil((1+zeta)L/(2 log L))` for fixed `zeta>0`. The paths then differ
by at most `2 delta` for sufficiently small `delta`. Their arithmetic
mean is one single observed continuous path admissible for both states.
Their target separation is `theta_n/2 >= c' exp(-kappa n)`. Every
estimator must therefore incur worst error at least `theta_n/4`, which
proves the lower-risk half of (2) on letting `zeta -> 0`.

All common side information in Theorem 1 is exactly the same for this
pair, by the companion realization. The argument also covers randomized
estimators by applying the triangle inequality after averaging their
randomness. It covers adaptive reading of a bounded-error path, because
the *entire observed path* is shared, not only the queried coordinates.

### 6. Independent noisy time samples and arbitrary adaptive policies

Here errors are fresh independent Gaussian noises, a distinct experiment
from a bounded-error path. At each step the policy chooses a time
`tau_l in [0,beta]` and a precision `q_l>0`, using its previous observations
and internal randomness. It then observes

$$
Y_l=g_\mu(\tau_l)+q_l^{-1/2}Z_l,
\qquad Z_l\stackrel{ind}{\sim}N(0,1).
$$

Stopping is almost surely finite. Require
`sup_mu E_mu sum_l q_l <= B`. The observer may also receive the baseline
side information `I_base` defined in Theorem 1. Let `R_G(B)` be minimax
expected absolute error over all policies and estimators.

There are two precise versions of this notation: `R_G^P` takes the supremum
over `P=Prob(X)` with no microscopic side information, whereas
`R_G^loc` takes it over `C_loc` and supplies `I_base=(N,spec(h))`.
Theorem 2 holds for each version. In Section 7 and its budget inverse,
`R_G` always means `R_G^loc`; the real-time risk is likewise on
`C_loc` with `I_base`. The full-path risk in Theorem 1 has the same two
versions. In every case the upper estimate holds on `P`, while the
common-reference lower pair lies in `C_loc` and has identical `I_base`.

**Theorem 2 (total precision in the true time-sampling experiment).**

$$
\boxed{
\lim_{B\to\infty}
\frac{\log R_G(B)\,\log\log B}{\log B}=-\frac\kappa4.
}
\tag{20}
$$

**Upper bound.** The affine certificate (8) equals

$$
c_{0,n}+\int_0^\beta A_n(\tau)g_\mu(\tau)\,d\tau,
\quad A_n(\tau)=-\sum_{j=1}^nc_{j,n}\nu_j\sin(\nu_j\tau).
\tag{21}
$$

Take `N=floor(B)` independent uniform times on `[0,beta]` and precision
one at each point. The estimator

$$
c_{0,n}+\frac\beta N\sum_{l=1}^N A_n(\tau_l)Y_l
\tag{22}
$$

is an unbiased estimator of (21). Its variance is at most
`(5/4) beta^2 ||A_n||_infinity^2/N`, since `|g_mu|<=1/2`.
This includes random-quadrature variability as well as measurement noise;
no exact continuous integral is supplied for free. By Cauchy-Schwarz and
(10), expected absolute error after clipping is at most

$$
E_n+C B^{-1/2}n^3E_n(A n^2)^n.
\tag{23}
$$

Choose `n=floor((1-zeta)log B/(4 log log B))` and let `zeta -> 0`.

**Lower bound.** For any two candidate paths `g_+`, `g_-`, the usual
conditional Gaussian likelihood calculation, first at bounded stopping
and then by monotone truncation, gives

$$
\operatorname{KL}(P_+\Vert P_-)
=\tfrac12\mathbb E_+\sum_lq_l
|g_+(\tau_l)-g_-(\tau_l)|^2
\le\tfrac B2\|g_+-g_-\|_\infty^2.
\tag{24}
$$

For rigor under arbitrary almost surely finite stopping, the identity may
be replaced by `<=` in the limit; the upper bound is sufficient. Control
or stopping rules contribute no extra likelihood factor, since they
are the same functions of the transcript and the common side information.
Choose the pair (16) with
`n=ceil((1+zeta)log B/(4 log log B))`. Equations (17)-(19) make the right
side of (24) tend to zero. Pinsker's inequality and the two-point absolute
loss bound then give
`R_G(B)>= (theta_n/8)(1-o(1))`. The constant is inessential; the exponential
scale gives the other half of (20).

Equation (20) does not assert a noise model for every Monte Carlo method.
It is a fully specified sampling experiment. It proves that adaptively
choosing time points, reallocating precision or stopping cannot improve
the leading rate within that experiment. Integer independent samples
of unit variance are already sufficient for the upper bound.

### 7. A precise separation from real-time memory measurements

This comparison uses the same microscopic class, the same target, the
same baseline side information `I_base`, and the same calibrated
independent Gaussian readout convention, but a different accessible
time domain. Both observers may know the chain length, the complete
energy spectrum and its thermodynamic consequences. Neither observer in
this comparison is given additional exact boundary spectral moments or
the Hamiltonian's hopping coefficients. The extra real-time evolution
window is recorded as its own resource. No comparison of total laboratory
cost, hardware capabilities, circuit depth or wall-clock runtime is asserted.

The companion microscopic theorem also strengthens the imaginary-time
lower bound by fixing any specified finite number `r` of spectral moments.
That strengthening is a separate claim. **Theorem 3 does not include
those extra exact moments in its side information.** In particular, in
the three-site lower family below, the first moment
`integral u dmu_p(u) = (1-p)omega^2` would reveal `p` exactly if supplied.
The real-time lower bound must not be transferred to that stronger
oracle model.

The real-time observable is the boundary anticommutator

$$
A_\mu(t)=\langle\{c_1(t),c_1^*\}\rangle_\beta
=\int\cos(t\sqrt u)\,d\mu(u),\qquad t\ge0.
\tag{25}
$$

It is real by chiral symmetry, bounded in absolute value by one and
independent of temperature. Its Cesaro mean is the same `theta` as above.
At selected times `t_l in [0,T]`, allow observations
`Y_l=A_mu(t_l)+q_l^(-1/2)Z_l`, with arbitrary adaptive selection and
stopping and the same uniform expected total precision budget `B`.
Write `R_RT(B,T)` for minimax expected absolute error, with exactly the
baseline side information `I_base` allowed. Set `Delta=sqrt(a)`.

**Theorem 3 (precision separation with an explicit evolution window).**
There are fixed positive constants `c,C` such that, for `B>=2` and all
`T>0`,

$$
\frac c{\sqrt B}\le R_{RT}(B,T)
\le\min\left\{\frac12,\frac1{\Delta T}+
\frac C{\sqrt B}\right\}.
\tag{26}
$$

In particular,

$$
R_{RT}(B,\sqrt B/\Delta)\asymp B^{-1/2},
\quad
\log R_G(B)=-\left(\frac\kappa4+o(1)\right)
\frac{\log B}{\log\log B}.
\tag{27}
$$

The imaginary-time rate is slower than every fixed negative power of
`B`, whereas real-time precision attains the parametric order when the
stated growing evolution window is available. This is not a claim that
both methods use equal physical time.

**Upper proof.** For the zero atom, the time-average kernel is one. For
every `u>=a`,

$$
\left|\frac1T\int_0^T\cos(t\sqrt u)\,dt\right|
=\left|\frac{\sin(T\sqrt u)}{T\sqrt u}\right|
\le\frac1{\Delta T}.
$$

Choose `N=floor(B)` independent uniform times in `[0,T]`, with unit
precision per observation. The average of the `Y_l` is an unbiased
estimator of the time average of `A_mu`. Its variance is at most `2/N`,
including both random-time variability and readout noise. Clip the
estimate to `[0,1]` and use Cauchy-Schwarz. The constant estimator `1/2`
supplies the other bound in the minimum. This proves the upper bound
with, for example, `C=2`.

**Lower proof, including unrestricted real-time adaptivity.** Fix any
`omega` in `[Delta,sqrt(b)]`. The measures

$$
\mu_p=p\delta_0+(1-p)\delta_{\omega^2},
\quad 1/4\le p\le3/4,
$$

are realized by the explicitly local three-site chains

$$
h_p=\begin{pmatrix}
0&\omega\sqrt{1-p}&0\\
\omega\sqrt{1-p}&0&\omega\sqrt p\\
0&\omega\sqrt p&0
\end{pmatrix}.
\tag{28}
$$

Their common spectrum is `{-omega,0,omega}`. The normalized zero vector
is `(sqrt(p),0,-sqrt(1-p))`, so its boundary weight is exactly `p`.
The signal is `A_p(t)=p+(1-p)cos(omega t)`, and

$$
\sup_{t\ge0}|A_p(t)-A_{p'}(t)|\le2|p-p'|.
$$

The same adaptive likelihood calculation as (24) bounds the transcript
KL divergence by `2B(p-p')^2`, even if there is no restriction on the
queried real times. Choose
`p_+=1/2+1/(8sqrt(B))`, `p_-=1/2-1/(8sqrt(B))`. They remain in the
stated interval for `B>=1`; KL is at most `1/8` and total variation at
most `1/4`. For two target values separated by `d`, the sum of the two
expected absolute losses is at least `d(1-TV)`, by integrating the
pointwise triangle inequality against the minimum of their densities.
Their maximum is therefore at least `d(1-TV)/2`, giving, for example,
`3/(32sqrt(B))`. The full spectral and dimensional side information is
identical. This proves (26).

**Resolution-cost reading, under the baseline oracle.** Define the
generalized inverse
`B_IT(epsilon) = inf {B >= 2 : R_G(B) <= epsilon}`, where `R_G` uses
`I_base` and no extra exact spectral moments. The set is nonempty for
all sufficiently small positive `epsilon` by the constructive upper
bound. As `epsilon` decreases to zero, monotonicity and the two-sided
asymptotic (20) imply

$$
\log B_{IT}(\epsilon)=
\left(\frac4\kappa+o(1)\right)
\log(1/\epsilon)\,\log\log(1/\epsilon).
\tag{29}
$$

Explicitly, put `E=log(1/epsilon)` and fix `0< zeta<1`. At budgets
`B_+=exp[(4/kappa)(1+zeta)E log E]` and
`B_-=exp[(4/kappa)(1-zeta)E log E]`, (20) gives respectively
`log R_G(B_+)=-(1+zeta+o(1))E` and
`log R_G(B_-)=-(1-zeta+o(1))E`. For all sufficiently large `E`, the
first risk is below `epsilon` and the second is above it. Monotonicity
therefore brackets the generalized inverse between `B_-` and `B_+`;
letting `zeta` decrease to zero proves (29) without assuming that an
optimal budget or an optimal estimator is attained.

For all sufficiently small positive `epsilon`, the real-time experiment
with the same baseline oracle attains expected absolute error at most
`epsilon` with precision `O(epsilon^(-2))` and maximum evolution time
`O(1/(Delta epsilon))`; the precision order is necessary even with an
unrestricted time window. The latter necessity is only for this baseline
oracle and does not assert a lower bound after extra exact moments are
supplied.
Equation (29) is a worst-case uniform complexity statement over chain
lengths. Neither (29) nor the real-time bound is a claim about a
particular Monte Carlo algorithm's noise law or universal hardware cost.

### 7.1. A logarithmic sufficient real-time window

#### Statement

Fix `0 < Delta < Omega` and the finite local chain class `C_loc` used in the
microscopic realization: the one-particle Hamiltonian `h` is a finite,
odd-dimensional, real Jacobi matrix with zero diagonal and strictly positive
nearest-neighbor entries, and

$$
\operatorname{spec}(h)\subset
[-\Omega,-\Delta]\cup\{0\}\cup[\Delta,\Omega],
\qquad
\theta(h)=\langle e_1,P_{\ker h}e_1\rangle\in[1/4,3/4].
$$

The chain length is not fixed uniformly over the class. The zero eigenvalue
is simple. The associated spinless-fermion Hamiltonian is
`H = sum_l h_(l,l+1)(c_l^* c_(l+1) + c_(l+1)^* c_l)`.
Let `mu` be the squared-frequency pushforward of the boundary spectral
probability measure of `h`. Thus `mu` is supported on
`{0} union [Delta^2,Omega^2]` and `theta = mu({0})`. At every finite inverse
temperature, the real boundary anticommutator is

$$
A_\mu(t)=\langle\{c_1(t),c_1^*\}\rangle_\beta
=\int\cos(t\sqrt u)\,d\mu(u),\qquad t\ge0,
\quad |A_\mu(t)|\le1.
\tag{W1}
$$

The baseline information is exactly `I_base=(N,spec(h))`, with the fixed
class parameters known. No hopping coefficients or additional exact
boundary spectral moments are supplied. A policy may choose
`t_l in [0,T]` and `q_l > 0` adaptively and randomly, observe

$$
Y_l=A_\mu(t_l)+q_l^{-1/2}Z_l,
\qquad Z_l\stackrel{\rm ind}{\sim}N(0,1),
$$

and stop almost surely in finitely many steps. It must satisfy the uniform
expected precision budget
`sup_(h in C_loc) E_h sum_l q_l <= B`.
Write `R_RT(B,T)` for the minimax expected absolute error in estimating
`theta`, over this policy class and this baseline information.

**Theorem (logarithmic sufficient evolution window).** For every `B >= 2`
and `T > 0`, put `k=floor(Delta T/2)`, including the case `k=0`. Then

$$
\frac{3}{32\sqrt B}\le R_{RT}(B,T)
\le \min\left\{\frac12,
2^{-\lfloor\Delta T/2\rfloor}+\frac2{\sqrt B}\right\}.
\tag{W2}
$$

In particular, the finite window

$$
T_B=\frac2\Delta\left\lceil\log_2\sqrt B\right\rceil
\tag{W3}
$$

satisfies

$$
\frac{3}{32\sqrt B}\le R_{RT}(B,T_B)\le\frac3{\sqrt B}.
\tag{W4}
$$

For `0 < epsilon <= 1`, the explicit choices

$$
B_\epsilon=16\epsilon^{-2},\qquad
T_\epsilon=\frac2\Delta
\left\lceil\log_2(2/\epsilon)\right\rceil
\tag{W5}
$$

achieve expected absolute error at most `epsilon`. Thus precision
`Theta(epsilon^(-2))` is sufficient with maximum evolution time
`O(Delta^(-1) log(1/epsilon))`; the precision order is necessary even if
real times are unrestricted. The bound on the evolution window is a
sufficient bound, and no matching lower bound in `T` is asserted.

#### Proof

**A probability distribution over allowed times.** Let `h_0=2/Delta`.
For `k>=1`, draw independent random variables
`U_1,...,U_k`, each uniform on `[-h_0,h_0]`, and set

$$
S=U_1+\cdots+U_k,\qquad t=|S|.
$$

For `k=0`, use the empty sum `S=0` and hence `t=0`. In both cases
`0 <= t <= k h_0 <= T`. This is a positive probability distribution
over allowed query times, determined by the known gap and window alone.
It does not require the unknown spectral weights or Hamiltonian entries.
The folding to `t=|S|` is legitimate because (W1) is a cosine signal:
`cos(omega |S|)=cos(omega S)` pointwise.

For `omega != 0`, direct integration gives

$$
\mathbb E e^{i\omega U_1}
=\frac1{2h_0}\int_{-h_0}^{h_0}e^{i\omega v}\,dv
=\frac{\sin(h_0\omega)}{h_0\omega}.
\tag{W6}
$$

At `omega=0` the expectation equals one. Independence, followed by taking
real parts, therefore yields, for `k>=1`,

$$
\mathbb E\cos(\omega t)
=\left[\frac{\sin(2\omega/\Delta)}{2\omega/\Delta}\right]^k.
\tag{W7}
$$

For `k=0`, the same expectation is identically one; the right side is
understood as the empty product. Whenever `|omega|>=Delta`,

$$
\left|\frac{\sin(2\omega/\Delta)}{2\omega/\Delta}\right|
\le\frac{\Delta}{2|\omega|}\le\frac12.
\tag{W8}
$$

Boundedness of the cosine permits interchanging expectations and the
spectral integral. The zero atom contributes exactly `theta`, whereas
the remaining contribution has absolute value at most
`(1-theta)2^(-k)`. Consequently, including `k=0`,

$$
\left|\mathbb E A_\mu(t)-\theta\right|\le2^{-k}.
\tag{W9}
$$

**An estimator with the stated precision budget.** Independently repeat
the above time draw `M=floor(B)` times and use precision one at each time.
Write `bar Y = M^(-1) sum_(l=1)^M Y_l`. The number of observations is
deterministic and finite, and the total precision `M` is at most `B`.
The draws and readout noises are independent across observations. Each
observation has variance

$$
\operatorname{Var}(Y_l)
=\operatorname{Var}(A_\mu(t_l))+1\le2,
\qquad
\operatorname{Var}(\overline Y)\le\frac2M.
\tag{W10}
$$

This includes the variability of the sampled times, rather than supplying
an exact time integral. Since `B>=2`, `M>=B/2`. The triangle inequality
and Cauchy--Schwarz give

$$
\mathbb E|\overline Y-\theta|
\le2^{-k}+\sqrt{2/M}
\le2^{-k}+2/\sqrt B.
\tag{W11}
$$

Projection of `bar Y` onto `[0,1]` cannot increase its distance to `theta`.
The constant estimator `1/2` has risk at most `1/2`, so choosing the better
of these two policies proves the upper bound in (W2). The argument is
uniform over the entire class and uses no additional side information.

**The existing parametric lower bound remains applicable.** To give the
argument independently, fix any `omega in [Delta,Omega]` and consider
the three-site Hamiltonians

$$
h_p=\begin{pmatrix}
0&\omega\sqrt{1-p}&0\\
\omega\sqrt{1-p}&0&\omega\sqrt p\\
0&\omega\sqrt p&0
\end{pmatrix},\qquad p\in[1/4,3/4].
\tag{W12}
$$

They have the same dimension and spectrum `{-omega,0,omega}`. Their
offdiagonal entries are positive and at most `Omega`, and their normalized
zero vector is `(sqrt(p),0,-sqrt(1-p))`. Thus they belong to `C_loc`,
their zero-mode boundary weights are `theta_p=p`, and their squared
boundary spectral measures and signals are

$$
\mu_p=p\delta_0+(1-p)\delta_{\omega^2},\qquad
A_p(t)=p+(1-p)\cos(\omega t).
\tag{W13}
$$

For any `p,p'`, the difference of the signals is at most `2|p-p'|` at
every real time, without a restriction on `T`.

Let `P_p` denote the law of the entire stopped transcript of any admissible
policy, including its randomization. At each step before stopping, the
conditional sampling and control rules are the same functions of the
observed history under both parameters. Only the Gaussian mean changes.
The Gaussian conditional relative entropy is one half of the precision
times the squared mean difference. Applying the chain rule first to a
bounded number of steps gives

$$
\operatorname{KL}(P_p\Vert P_{p'})
\le2(p-p')^2\mathbb E_p\sum_lq_l
\le2B(p-p')^2.
\tag{W14}
$$

For almost surely finite unbounded stopping, pad the stopped transcript
with a common terminal symbol and take its increasing finite prefixes.
Relative entropy of the full transcript is the supremum of the prefix
relative entropies; the displayed uniform bound therefore persists.
The controls and stopping rule introduce no additional likelihood
factors. The known dimension and complete energy spectrum are identical
in (W12) and also introduce no distinguishing information.

Choose
`p_+=1/2+1/(8sqrt(B))` and `p_-=1/2-1/(8sqrt(B))`.
These parameters lie in `[1/4,3/4]` for `B>=2`. Their separation is
`d=1/(4sqrt(B))`; (W14) is at most `1/8`, so Pinsker's inequality gives
`TV(P_+,P_-)<=1/4`. For any estimator, integration of
`|x-p_+|+|x-p_-|>=d` against the minimum of the two transcript densities
shows that the sum of its two expected absolute errors is at least
`d(1-TV)`. Its maximum error is consequently at least

$$
\frac d2(1-\operatorname{TV})\ge\frac3{32\sqrt B}.
$$

This proves the lower bound in (W2) for arbitrary adaptive policies and
stopping, including an unrestricted real-time window. It uses precisely
the baseline oracle. In particular, if the exact first boundary moment
were supplied, it would equal `(1-p)omega^2` and would determine `p` in
this family; that stronger oracle is outside this comparison.

**Window and resolution consequences.** At (W3),
`floor(Delta T_B/2)=ceil(log_2 sqrt(B))`, so the bias term in (W2) is
at most `B^(-1/2)`. This proves (W4). At the choices (W5), the bias term
is at most `epsilon/2`, and `2/sqrt(B_epsilon)=epsilon/2`; (W2) proves
the asserted error bound. Conversely, the lower bound in (W2) implies
that any precision budget achieving risk at most `epsilon` must satisfy
`B >= (3/(32epsilon))^2`, even with no restriction on the queried times.
These two inequalities establish the claimed precision order. They do
not establish a necessary order for the maximum time window. $\square$

#### Relation to established filtering methods and scope

The uniform-distribution characteristic function and the multiplication
of characteristic functions under independent convolution are classical.
Boixo, Knill and Somma [WRef1, Section 2.2, equation (6), Lemma 2]
already use independent random-time repetitions to obtain exponential
suppression; their Section 2.3, Example 3 gives logarithmic accuracy cost
using repeated discrete uniform times. The present argument is an
elementary application of that mechanism to the specified scalar
Gaussian observation experiment. Its role here is to sharpen the
sufficient window in the real-time comparison, with an explicit positive
query distribution and its sampling variance. It is not a new general
spectral-filter construction.

Polynomial quantum eigenstate filtering also has established
logarithmic precision dependence [WRef2]. Its block-encoding and state
preparation oracles differ from the scalar readout model used here.
No comparison of quantum circuit costs follows from (W2).

This refinement leaves the imaginary-time bounds and the local
isospectral lower constructions unchanged. It does not add exact
moments to the real-time observer, identify the boundary residue with
an optical Drude weight, or claim a lower bound for an algorithm given
all Hamiltonian entries. The known gap is used in the sampling law.
The maximum real evolution time is recorded separately from the sum
of precisions. Classical random-time generation, state preparation,
control, measurement implementation, wall-clock time and hardware
resources are not included in that statistical precision budget.
Neither optimality of the logarithmic window nor a universal hardware
advantage is claimed.

#### References

[WRef1] Sergio Boixo, Emanuel Knill and Rolando Somma,
*Eigenpath traversal by phase randomization*, Quantum Information &
Computation **9**, 833--855 (2009).
Primary author-institution full text:
[NIST author-institution PDF](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=901135).

[WRef2] Lin Lin and Yu Tong, *Optimal polynomial based quantum eigenstate
filtering with application to solving quantum linear systems*, Quantum
**4**, 361 (2020), DOI: 10.22331/q-2020-11-11-361.
Publisher: [Quantum article](https://quantum-journal.org/papers/q-2020-11-11-361/);
author manuscript: [arXiv PDF](https://arxiv.org/pdf/1910.14596).

### 8. What is new relative to the inherited compact theorem

The inherited result gives a fixed discrete squared-frequency law for
an abstract positive spectrum. The microscopic realization, the exact
fermionic finite-temperature observation map, the full-path indistinguishability
bound (17), and the time-domain sampling theorem jointly give a lower and
upper limit in an actual local Hamiltonian experiment. Full time data and
even the complete Hamiltonian energy spectrum cannot avoid the bound.
This realizes the compact positive-spectrum obstruction in the specified
physical observation experiment. Neither the CAR diagonalization, Jacobi inverse spectral theory,
Chebyshev interpolation nor the Gaussian change-of-measure principle is
claimed to be a new general method.

The exact physical class and observation restrictions matter. The
Hamiltonian matrix entries are unknown; supplying all entries would
make the target computable without noisy data. The exact known spectrum
does not supply the boundary spectral weights. The theorem does not
say an individual, fixed-size chain has a nonparametric asymptotic rate,
or that every interacting or disordered condensed-matter model is
equally hard. It does not identify optical and fermionic experiments.

### 9. Source and validation boundary

The formulas above are derived explicitly. Relevant primary literature
for the separate optical interpretation is S. Kirchner, H. G. Evertz and
W. Hanke, *Transport properties of one-dimensional Hubbard models*,
Physical Review B **59**, 1825 (1999), DOI
`10.1103/PhysRevB.59.1825`, author-hosted original:
`https://itp.tugraz.at/~evertz/Pubs/1999_PRB59_1825_cm9804148_Transport_Hubbard.pdf`.
Its equations (A4)-(A7) distinguish the analytic nonzero-frequency
response from the extra exactly-zero Matsubara contribution. Section V
explicitly discusses ill conditioning of finite Matsubara extrapolation.
This source does not prove Theorems 1 or 2, and does not turn their
boundary fermionic residue into optical Drude weight.

Finite arithmetic and numerical checks accompany this note. They verify
normalizations and identities for selected finite examples; they do not
replace the uniform analytic bounds or constitute Lean verification.


## Appendix O. The separate optical Kubo observation interface

### Exact optical mapping and its finite-temperature boundary

Research note, 4 December 2026. This is a conditional observation mapping,
not a microscopic realization of arbitrary positive optical spectra, and
not an independent claim of a new Kubo principle.

### 1. Conventions and the exact reduction

Let a passive, causal, scalar conductivity have an even real part

$$
\operatorname{Re}\sigma(\omega)=D\delta_0(\omega)
+\sigma_{\mathrm{reg}}(\omega),
\qquad D\ge0,\quad\sigma_{\mathrm{reg}}\ge0,
$$

with finite positive total optical sum

$$
K=\frac D\pi+\frac2\pi\int_0^\infty
\sigma_{\mathrm{reg}}(\omega)\,d\omega>0.
\tag{1}
$$

An absolutely continuous regular part is written for convenience;
the identical argument applies to a positive regular measure. Assume
the standard unsubtracted spectral representation

$$
\sigma(z)=\frac{iD}{\pi z}
+\frac{2iz}{\pi}\int_{(0,\infty)}
\frac{\sigma_{\mathrm{reg}}(\omega)}{z^2-\omega^2}\,d\omega,
\qquad \operatorname{Im}z>0.
\tag{2}
$$

This fixes both the normalization of the delta function and the contact
term. At an imaginary frequency `xi>0`,

$$
\frac{\xi\sigma(i\xi)}K
=\frac D{\pi K}
+\frac2{\pi K}\int_{(0,\infty)}
\frac{\xi^2}{\xi^2+\omega^2}\sigma_{\mathrm{reg}}(\omega)\,d\omega.
\tag{3}
$$

Define a probability measure on squared frequency by

$$
\mu=\frac D{\pi K}\delta_0
+(\omega\mapsto\omega^2)_\#
\left[\frac2{\pi K}\sigma_{\mathrm{reg}}(\omega)\,d\omega\right].
$$

Then (3) is exactly the inherited observation

$$
F_\xi(\mu)=\int\frac{\xi^2}{\xi^2+t}\,d\mu(t),
\qquad \theta(\mu)=D/(\pi K).
\tag{4}
$$

In the Kubo convention `sigma(z)=i[K-Lambda(z)]/z`, this becomes

$$
F_\xi=1-\Lambda(i\xi)/K.
\tag{5}
$$

At temperature `1/beta`, the usual *bosonic* nonzero Matsubara values
are `xi_j=2 pi j/beta`, and hence the inherited grid is precisely
`s_j=(2 pi/beta)^2 j^2`. No change of temperature or zero-temperature
state is involved in this algebraic reduction.

If the regular optical spectrum has a supplied hard gap `omega>=Delta`,
then `mu` has the required support `{0} union [Delta^2,infinity)`. A
supplied exponential-frequency optical budget maps to the corresponding
`integral exp(eta sqrt(t)) dmu` budget. These assumptions must be verified
for the *conductivity spectrum*: a many-body ground-state gap, a
single-particle quasiparticle gap or an exponential tail bound for an
unweighted different correlator does not establish them automatically.

### 2. Actual noise, including an uncertain optical sum

If `K` is known exactly and `|Lambdahat_j-Lambda_j|<=v_j`, (5) has
coordinate error `v_j/K`. A common systematic error or arbitrary
cross-frequency correlation is compatible with the deterministic box
model; independence is unnecessary. Conversely, a fixed-`K` lower pair
for (4) has current-response differences exactly `K` times as large.
This equivalence is within the positive optical-response class in (1)-(2),
not a proof that the pair belongs to a prescribed interacting Hamiltonian
family.

If `|Khat-K|<=u< K`, then positivity gives `0<=Lambda(i xi)<=K`, so

$$
\left|1-\frac{\widehat\Lambda_j}{\widehat K}
-F_j\right|\le\frac{v_j+u}{K-u}.
\tag{6}
$$

The error in the common normalization is thus retained explicitly.
For a clipped estimate `0<=thetahat<=1`, the corresponding physical
Drude-weight estimate `Dhat=pi Khat thetahat` satisfies

$$
|\widehat D-D|\le\pi\{K|\widehat\theta-\theta|+u\}.
$$

### 3. Exactly zero Matsubara frequency is not the extrapolated limit

The response `Lambda(i xi)` in (5) is the analytic, nonzero-frequency
current response continued towards zero. For a finite equilibrium
Hamiltonian, the exactly zero Matsubara Fourier coefficient of the
imaginary-time correlator can also contain energy-degenerate diagonal
matrix elements. That extra static term is absent from the analytic
retarded limit. Substituting the zero coefficient directly into (5)
would therefore silently change the target and can be wrong.

Kirchner, Evertz and Hanke explicitly display this distinction in
their Eqs. (A4)-(A7), and discuss the separate Meissner fraction. Their
Section V points out that fitting a finite Matsubara prefix remains
ill conditioned even when direct continuation to real frequencies is
avoided. This is a precise original physical motivation for studying
finite-precision imaginary-frequency Drude-weight extrapolation.
It is not evidence that the present exact minimax formula was itself
posed there, or that the supplied gap and tail assumptions hold in
every Hubbard-model regime.

### 4. Separation from the new microscopic theorem

The new local-chain theorem concerns a boundary *fermionic Green
function* on the half-integer Matsubara grid and its zero-mode residue.
That function is not `Lambda`, and its measured spectral weight is not
`D/(pi K)`. The optical mapping above explains the original problem's
legitimate response meaning, while the local-chain theorem provides a
different, fully realized physical consequence of the atom-recovery
method. Neither consequence can be relabeled as the other.

### Primary source actually inspected

S. Kirchner, H. G. Evertz and W. Hanke,
*Transport properties of one-dimensional Hubbard models*,
Physical Review B **59**, 1825-1833 (1999),
DOI `10.1103/PhysRevB.59.1825`.

Author-hosted original PDF:
`https://itp.tugraz.at/~evertz/Pubs/1999_PRB59_1825_cm9804148_Transport_Hubbard.pdf`.
Read sections II and V and Appendix A; verified relevant spectral,
normalization and zero-frequency distinctions from the original text.


## Appendix R. Positioning of the local-chain precision theorem

Analytic continuation with positivity constraints and noisy input is an established subject. Fei, Yeh and Gull describe the family of Nevanlinna interpolants compatible with finite Matsubara data [N1]. Fields and Christ explicitly propagate uncertain Euclidean inputs through Nevanlinna--Pick interpolation and examine noise scaling for their examples [N2]. The latter comparison is essential: finite-precision input is not a problem first introduced here.

Abbott, Jay and Oare relate matrix-valued Euclidean correlation data to moment problems and discuss the additional issues caused by finite precision in Section VII [N3]. Hofmann and coauthors derive bounds for discretized inverse-Laplace condition numbers, including super-exponential growth with reconstruction dimension on equidistant grids, with and without detailed balance [N4, Theorems 3.1 and 4.1]. Their conclusion identifies the role of further physical constraints as a direction for investigation. These are public motivations for studying a precisely specified constrained experiment; neither source is represented as having stated the complete isospectral-chain proposition proved here.

The severe conditioning scale itself is therefore not claimed as new. A full coefficient-vector condition number in a prescribed discretization does not by itself give a matching modulus for one isolated-atom mass in a positive probability class. It also does not ensure that the adverse vectors are realizable by connected local Hamiltonians with the same entire energy spectrum, a uniform gap and an order-one localized zero-mode weight. Parts VII--VIII establish those properties simultaneously, with a constructive upper bound and matching lower bound for every estimator in the stated experiment. They determine the leading constants `kappa/2` for uniform complete imaginary-time error and `kappa/4` for arbitrary adaptive Gaussian time sampling.

Lederman and Steinerberger obtain sharp stability estimates for truncated Laplace and Fourier transforms on specified Sobolev classes [N5]. Those results already connect analytic smoothing with instability. Their density norms and target are distinct from positive measures containing a separated atom. We do not identify generic inverse-transform instability or its regularization as an original principle.

The finite Jacobi construction is classical inverse spectral theory [N6]. Orthogonal-polynomial mappings to physical nearest-neighbor chains and spectral constructions of XX chains are also established [N7,N8]. Here these tools are used to transfer the explicit signed-interpolation witnesses into the same physical observation experiment. Their use alone is not the contribution. The comparison of real and imaginary time further concerns only calibrated readout precision: the sharper real-time scheme separately uses a sufficient evolution window of order `log(1/epsilon)/Delta`, by the classical random-time filtering construction cited in Part VIII, Section 7.1. It makes no statement about equal total experimental cost.

The optical current-response model is separate. Appendix O states its Kubo and normalization conventions using [N9]; it does not turn the boundary fermionic residue into an optical Drude weight. The inherited statements in Parts I--VI retain their own assumptions and attributions.

The inspected results support a bounded distinction between these statements and the stated nearest results. They do not establish exhaustive priority. In particular, the original Barnsley residue-bounding article cited in Part I and some classical prescribed-pole approximation sources were not obtained in full. All quantitative claims used in the present proofs are proved in the text; absence of access to a predecessor is not evidence of originality.

### References and material inspected

- **[N1]** J. Fei, C.-N. Yeh and E. Gull, *Nevanlinna Analytical Continuation*, Physical Review Letters **126**, 056402 (2021). https://doi.org/10.1103/PhysRevLett.126.056402 . Publisher accepted manuscript inspected, including the spectral representation and finite Matsubara interpolation construction.
- **[N2]** S. Fields and N. Christ, *Nevanlinna--Pick interpolation from uncertain data*, Physical Review D **113**, 054502 (2026). https://doi.org/10.1103/brwx-k3xf . Author text: https://arxiv.org/html/2510.12136v1 . Sections III--V, especially V.3, and the conclusion inspected; journal metadata checked separately.
- **[N3]** R. Abbott, W. I. Jay and P. R. Oare, *Moment problems and bounds for matrix-valued smeared spectral functions* (2025). https://arxiv.org/html/2508.01377v1 . Sections I, III, VI--VIII inspected, including the finite-precision discussion. No claim that our local-chain theorem solves the full matrix-valued reconstruction problem is made.
- **[N4]** P.-A. Hofmann, T. Chuna, T. Dornheim and M. Hecht, *Analysis of the Ill-Conditioning of the Discrete Inverse Laplace Transform in Monte Carlo Simulations of Quantum Many-Body Systems* (2026). https://arxiv.org/pdf/2609.07208 . Original 34-page manuscript available; the abstract, setup, Theorems 3.1 and 4.1, and Section 5 inspected. We rely on those stated results for comparison, not on an independent certification of every proof in that work.
- **[N5]** R. R. Lederman and S. Steinerberger, *Lower Bounds for Truncated Fourier and Laplace Transforms*, Integral Equations and Operator Theory **87**, 529--543 (2017). https://doi.org/10.1007/s00020-017-2364-z . The author manuscript uses the earlier title *Stability Estimates for Truncated Fourier and Laplace Transforms*: https://arxiv.org/pdf/1605.03866 ; Section 2's main statements and their function-space assumptions inspected.
- **[N6]** F. Gesztesy and B. Simon, *m-Functions and inverse spectral analysis for finite and semi-infinite Jacobi matrices*, Journal d'Analyse Mathematique **73**, 267--297 (1997). https://doi.org/10.1007/BF02788147 . Institutional bibliographic record and abstract inspected; the finite construction used here is proved directly in Part VII, Lemma 3.1.
- **[N7]** A. W. Chin, A. Rivas, S. F. Huelga and M. B. Plenio, *Exact mapping between system-reservoir quantum models and semi-infinite discrete chains using orthogonal polynomials*, Journal of Mathematical Physics **51**, 092109 (2010). https://doi.org/10.1063/1.3490188 ; https://arxiv.org/abs/1006.4507 . The orthogonal-polynomial nearest-neighbor mapping is a prior tool.
- **[N8]** L. Vinet and A. Zhedanov, *How to construct spin chains with perfect state transfer*, Physical Review A **85**, 012323 (2012). https://doi.org/10.1103/PhysRevA.85.012323 ; https://arxiv.org/abs/1110.6474 . Spectral construction of XX chains is prior work; the perfect-transfer restrictions of that paper are not imposed in Part VII.
- **[N9]** S. Kirchner, H. G. Evertz and W. Hanke, *Transport properties of one-dimensional Hubbard models*, Physical Review B **59**, 1825 (1999). https://doi.org/10.1103/PhysRevB.59.1825 . Author manuscript https://itp.tugraz.at/~evertz/Pubs/1999_PRB59_1825_cm9804148_Transport_Hubbard.pdf ; Sections II and V and Appendix A inspected.
