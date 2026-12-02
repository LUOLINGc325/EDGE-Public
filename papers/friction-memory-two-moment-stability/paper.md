# Sharp observation precision for stability decisions in positive friction memory

## Research manuscript — 30 November 2026

This manuscript continues the two-moment friction-memory study. The new mathematical results concern a prescribed loading stiffness, a fixed compact interval of strictly positive relaxation times, and deterministic finite-window observations. All claims concern the stated linear constitutive model. The manuscript presents written mathematical proofs and reproducible finite checks. The general theorems have not been verified in Lean, and the work has not undergone external peer review.

## Abstract

How accurately must a relaxation curve be measured to decide whether a fixed loading stiffness lies above or below an unknown frictional instability threshold? We consider arbitrary finite positive memory spectra with fixed first two relaxation-time moments and a common compact support bounded away from zero. Classical truncated moment theory gives an exact two-matrix description of the possible critical frequencies and stiffnesses. We use this description to determine when both positive-margin decision classes are nonempty and to construct a reference component at every prescribed interior stiffness. The main contribution is a sharp observation-precision law. If the stiffness margin is \(\rho\), the logarithm of the smallest separation of the two classes of finite-window relaxation curves is asymptotic to a specified constant times \(\log(1/\rho)\log\log(1/\rho)\). The constant is determined by the lowest frequency in the closure of a one-dimensional strictly feasible critical set. The upper result uses finitely many actual time samples; the lower result preserves positivity, both prescribed time moments, and the critical frequency exactly, and has finite positive-state realizations. The support interval, loading stiffness, and observation window remain fixed. The construction also works when the window starts at zero. A fixed upper bound on the number of memory states, uncertain moment priors, and a calibrated experimental implementation are not included.

## Main statement and reading guide

Let \(0\lt \ell\lt U\), \(B>0\), \(0\lt r=a/B\lt 1\), and \(m\ge0\). A finite positive spectrum is a probability measure \(\mu\) on \([\ell,U]\), with finitely many strictly positive weights. Its normalized relaxation is

\[
R_\mu(u)=\int e^{-u/\tau}\,d\mu(\tau).
\]

The unique positive critical frequency \(\omega_\mu\) and critical stiffness \(K(\mu)\) satisfy

\[
\int\frac{1}{1+\omega_\mu^2\tau^2}\,d\mu=r,
\qquad
K(\mu)=m\omega_\mu^2+B\int\frac{\omega_\mu^2\tau}{1+\omega_\mu^2\tau^2}\,d\mu.
\]

Fix exact moments \(\int\tau\,d\mu=T\), \(\int\tau^2\,d\mu=S\), with

\[
\ell\lt T\lt U,\qquad 0\lt S-T^2\lt (T-\ell)(U-T).
\]

Part I computes the attained interval \([K_-,K_+]\) of possible stiffnesses. Fix any \(k\in(K_-,K_+)\) **before constructing any pair**, and fix \(0\le u_0\lt L\lt \infty\). Define

\[
D_k(\rho)=\inf\left\{\|R_{\mu_-}-R_{\mu_+}\|_{C[u_0,L]}:
K(\mu_-)\le k-\rho,\quad K(\mu_+)\ge k+\rho\right\},
\]

where both spectra have the fixed support and exact moments. The infimum is over finite spectra with unrestricted finite state count. For all sufficiently small positive \(\rho\), the two classes are nonempty and \(D_k(\rho)>0\).

Write \(\alpha=1/U\), \(\beta=1/\ell\). The two explicit moment matrices \(M,L\) are given in Part I. Let

\[
\Omega_k^{\circ}=\left\{\omega>0:
M\!\left(\omega^{-2},\frac{k-m\omega^2}{B}\right)\succ0,
\quad L\!\left(\omega^{-2},\frac{k-m\omega^2}{B}\right)\succ0\right\},
\qquad \omega_*=\inf\Omega_k^{\circ},
\]

\[
\kappa(\omega)=\operatorname{arcosh}
\frac{\sqrt{\alpha^2+\omega^2}+\sqrt{\beta^2+\omega^2}}{\beta-\alpha}.
\]

The set \(\Omega_k^{\circ}\) is nonempty. For algebraic inputs its endpoint is determined by a finite list of one-variable polynomial sign conditions. With any fixed reference stiffness \(\rho_{\rm ref}>0\) and \(s=\log(\rho_{\rm ref}/\rho)\), the new main result is

\[
\boxed{\displaystyle
\lim_{\rho\downarrow0}\frac{\log(1/D_k(\rho))}{s\log s}
=\frac{1}{\kappa(\omega_*)}.}
\tag{Main}
\]

The curves \(R\) are normalized and dimensionless. Changing the fixed stiffness reference does not change this limit. The ratio defining \(\kappa\) is dimensionless as well.

Part II first proves uniform quantitative estimates, a finite-sample estimator, and the exact constant when both spectra have a common prescribed frequency. Part III then proves the full nonlinear-frequency constant above. Its localization argument uses strictly opposite sides of the loading stiffness; it does not assume that every boundary critical spectrum is approximable by interior critical spectra.

The deterministic whole-window classification noise threshold has the same asymptotic law as \(D_k(\rho)/2\). At a fixed nonzero margin this threshold is positive. As the margin tends to zero it decreases faster than every fixed positive power of the margin. This statement neither asserts impossibility at every noise level nor assumes that the relaxation spectrum itself must first be completely reconstructed.

## What changes relative to the inherited work

| Issue in the earlier manuscript | Result established in this continuation |
|---|---|
| The strongest observation example allowed relaxation times to approach zero | Every new witness lies in one fixed interval \([\ell,U]\), with \(\ell>0\) |
| The common stiffness could be selected after constructing the pair | Every prescribed \(k\) in the exactly determined attainable interior is covered |
| Only a sufficient finite-window certificate was available | A finite-sample upper construction and matching positive finite-state lower construction are proved |
| The implicit Hopf frequency could change with the unknown spectrum | The lower construction keeps it exactly fixed; the full-class theorem localizes all asymptotically hard pairs |
| The final quantitative dependence was not known | The leading logarithmic coefficient is an explicit function of a one-dimensional matrix-feasibility endpoint |

The compact moment matrices, polynomial positivity theorem, Gaussian/Radau quadrature, analytic approximation, and the general data-informativity viewpoint are established tools. They are not claimed as inventions. The contribution is their precise connection to the nonlinear, positive-spectrum, fixed-stiffness decision problem, including the matched precision law and its geometry-dependent leading constant. The related-work discussion distinguishes established tools from the new theorem and states the limits of the literature comparison.

## Notation and inherited material

In the new proof chapters, \(B\) always denotes total weakening; \(\alpha,\beta\) are the lower and upper **rates**, and \(\tau\) is a relaxation time. The measure symbol is explicitly pushed forward when changing from time to rate coordinates. Part I uses \(t=\omega^{-2}\), without the mean-time normalization of the earlier paper. Equation labels carry a part prefix.

The final appendix retains the mathematical text of the earlier two-moment study, with administrative sentences removed. Its normalized notation is local to that appendix. All earlier mathematical statements and proofs are retained.

## Applicable scope

The stability interpretation is that of the finite-dimensional local linear friction system in the inherited paper. Auxiliary continuous measures are used only for compactness and constructive arguments, and the decision witnesses are converted to finite positive spectra. Three nodes suffice for a static response pair, whereas the difficult observation witnesses use at most \(n+2\) nodes per side with \(n\) increasing as the margin shrinks. There is no assertion of the same lower bound for a known, uniformly bounded state count. The assumptions of exactly known moments, direct response, total weakening, inertia, and support cutoffs are mathematical inputs; no rock sample or laboratory instrument was calibrated in this work.

---

All asymptotic logarithms involving the dimensional stiffness margin in Parts II and III are shorthand for the fixed-unit convention \(s=\log(\rho_{\rm ref}/\rho)\) stated above. Multiplication of the margin by any fixed positive constant changes \(s\) only by an additive constant and does not affect the limits.


# Part I. Compact-support geometry and fixed-stiffness feasibility

## I.1. Definitions and scope

Fix

\[
0\lt \ell\lt U\lt \infty,\quad B>0,\quad 0\lt r\lt 1,\quad q=1-r,\quad m\ge0.
\]

Write

\[
\mathcal P(T,S)=\left\{\mu\in\mathcal P([\ell,U]):
\int\tau\,d\mu=T,\quad\int\tau^2\,d\mu=S\right\}.
\]

For each such probability measure, the strictly increasing function

\[
F_\mu(t)=\int\frac{t}{t+\tau^2}\,d\mu(\tau),\qquad t>0,
\]

has a unique solution of \(F_\mu(t)=r\). Define

\[
h_\mu=\int\frac{\tau}{t_\mu+\tau^2}\,d\mu(\tau),\qquad
K(\mu)=\frac{m}{t_\mu}+Bh_\mu.
\tag{I.1}
\]

For finite positive spectra, \(t_\mu=\omega_c^{-2}\) and \(K(\mu)=k_c\) are exactly the critical-frequency and critical-stiffness quantities in the original manuscript. Extending the functionals to all compactly supported probability measures is only a convenient optimization device; no infinite-dimensional semigroup assertion is made. Below, every attainable pair \((t,h)\), and hence every value of \(K\), is shown to have a finite positive-spectrum realization.

The moment class is nonempty exactly when

\[
\ell\le T\le U,\qquad T^2\le S\le(\ell+U)T-\ell U.
\tag{I.2}
\]

Necessity follows from variance positivity and \((\tau-\ell)(U-\tau)\ge0\). For sufficiency when \(\ell\lt T\lt U\), mix the point mass at \(T\) with the mean-\(T\) endpoint measure on \(\{\ell,U\}\); the second moment fills the interval in (I.2). The endpoint cases are immediate.

Put

\[
V=S-T^2,\qquad d_0=(\ell+U)T-S-\ell U.
\tag{I.3}
\]

The moment class is called **strict** when \(V>0\) and \(d_0>0\), equivalently

\[
\ell\lt T\lt U,\qquad 0\lt V\lt (T-\ell)(U-T).
\tag{I.4}
\]

If \(V=0\), the only measure is \(\delta_T\). If \(d_0=0\), every measure is supported on \(\{\ell,U\}\), and its weights are uniquely determined by \(T\). Thus every nonempty non-strict moment class is a singleton.

## I.2. The exact two-matrix criterion

For \(t>0\) and \(h\in\mathbb R\), define

\[
v=(v_0,v_1,v_2,v_3,v_4)
=\left(\frac rt,h,q,T-th,S-tq\right).
\tag{I.5}
\]

Let

\[
M(t,h)=
\begin{pmatrix}
r/t&h&q\\
h&q&T-th\\
q&T-th&S-tq
\end{pmatrix},
\tag{I.6}
\]

and, writing \(e=\ell+U\), \(p=\ell U\), let

\[
L(t,h)=
\begin{pmatrix}
eh-q-pr/t & eq-T+(t-p)h\\
eq-T+(t-p)h & eT-S+(t-p)q-eth
\end{pmatrix}.
\tag{I.7}
\]

**Theorem A (complete compact response region).** A pair \((t,h)\), with \(t>0\), is attained by a measure in \(\mathcal P(T,S)\) exactly when

\[
M(t,h)\succeq0,\qquad L(t,h)\succeq0.
\tag{I.8}
\]

Every feasible pair in (I.8) is attained by a probability measure supported on at most three points of \([\ell,U]\). Zero weights may be discarded, so the finite realization has strictly positive weights and strictly positive relaxation times. The number three is optimal for the whole response region: when \(M(t,h)\succ0\), a two-atom representation is impossible because its Gram matrix would have rank at most two.

### Proof of necessity

Set

\[
d\nu(\tau)=\frac{d\mu(\tau)}{t+\tau^2}.
\]

The first five moments of \(\nu\) are exactly (I.5): the zeroth follows from the frequency equation; the second from \(1-r=q\); and

\[
\int\tau^3\,d\nu=T-th,\qquad
\int\tau^4\,d\nu=S-tq.
\]

The matrix \(M\) is the Gram matrix of \(1,\tau,\tau^2\) in \(L^2(\nu)\). The matrix \(L\) is the Gram matrix of \(1,\tau\) with positive weight \((\tau-\ell)(U-\tau)\,d\nu\). Hence both are positive semidefinite.

### Proof of sufficiency

The classical degree-four truncated Hausdorff criterion states that a vector \((v_0,\ldots,v_4)\), \(v_0>0\), has a positive representing measure on \([\ell,U]\) precisely when its degree-two Hankel matrix and degree-one localizing matrix for \((\tau-\ell)(U-\tau)\) are positive semidefinite. A primary-source statement is Curto and Fialkow (2008), Proposition 3.9; see source [CF] below. This classical criterion, including all singular cases, is being applied here, not claimed as a new theorem.

For completeness, its short convex proof in the present degree is as follows. Every polynomial of degree at most four that is nonnegative on \([\ell,U]\) has a Markov–Lukács representation

\[
P=A^2+(\tau-\ell)(U-\tau)B^2,
\quad\deg A\le2,\quad\deg B\le1,
\]

or, equivalently for this purpose, a sum of such squares. Conditions (I.8) make the moment functional nonnegative on every such polynomial. The cone generated by \((1,x,x^2,x^3,x^4)\), \(x\in[\ell,U]\), is closed: its normalized section is the compact convex hull of the moment curve, and the first coordinate fixes the total mass. Separation from this cone would give a polynomial nonnegative throughout the interval but with a negative moment functional, a contradiction. Thus a positive representing measure \(\nu\) exists.

Now set \(d\mu=(t+\tau^2)d\nu\). The exact identities

\[
t v_0+v_2=r+q=1,
\quad t v_1+v_3=T,
\quad t v_2+v_4=S
\]

give the required mass and first two moments. Also \(F_\mu(t)=tv_0=r\) and \(h_\mu=v_1=h\). Uniqueness of the solution of the frequency equation identifies this \(t\) as \(t_\mu\).

### Explicit reduction to three nodes

The following left-Radau construction proves the node bound without assuming nonsingular Hankel matrices. Given any representing measure \(\nu\), form

\[
d\eta=(\tau-\ell)d\nu,\qquad
z_j=v_{j+1}-\ell v_j\quad(0\le j\le3).
\]

If \(\eta=0\), then \(\nu\) is supported at \(\ell\). If \(\eta\) is supported at one point, then \(\nu\) is supported at that point and possibly \(\ell\). Otherwise

\[
D=z_0z_2-z_1^2>0,
\]

and the monic quadratic orthogonal to \(1,\tau\) for \(\eta\) is

\[
Q(x)=x^2-cx+d,
\quad c=\frac{z_0z_3-z_1z_2}{D},
\quad d=\frac{z_1z_3-z_2^2}{D}.
\tag{I.9}
\]

Its two distinct roots \(x_1\lt x_2\) lie in \((\ell,U]\), with positive two-node Gaussian weights \(\alpha_1,\alpha_2\), exact for degrees at most three. These standard Gaussian facts also have a direct degree-two proof: if \(Q\) had fewer than two sign changes across the support, multiplying it by the product of its sign-change factors would contradict orthogonality; the resulting interpolation weights are positive because they are integrals of squared linear Lagrange polynomials. If the support has exactly two points, the roots are those two points.

Define

\[
w_i=\frac{\alpha_i}{x_i-\ell}\ (i=1,2),
\qquad w_0=v_0-w_1-w_2.
\tag{I.10}
\]

For every polynomial \(P\) of degree at most four, divide

\[
P(x)=P(\ell)+(x-\ell)\widetilde P(x),\qquad\deg\widetilde P\le3.
\]

Gaussian exactness gives

\[
\int P\,d\nu=w_0P(\ell)+w_1P(x_1)+w_2P(x_2).
\]

Moreover, apply this identity to the nonnegative degree-four polynomial

\[
P_0(x)=\left(\frac{(x-x_1)(x-x_2)}{(\ell-x_1)(\ell-x_2)}\right)^2
\]

to obtain \(w_0=\int P_0\,d\nu\ge0\). Thus the three-node measure represents all five moments. Multiplying its weights by \(t+x_i^2\) gives the desired at-most-three-node probability measure \(\mu\). This construction explicitly handles the possible zero weight at \(\ell\).

## I.3. Exact stiffness range and nonemptiness of the margin classes

Every feasible response satisfies

\[
\frac{r\ell^2}{q}\le t\le\frac{rU^2}{q}.
\tag{I.11}
\]

Indeed, \(t/(t+U^2)\le r\le t/(t+\ell^2)\). The fixed interval in (I.11) stays away from zero.

**Theorem B (complete fixed-stiffness feasibility).** If (I.2) holds, there are finite attained values \(K_-\le K_+\) such that

\[
\{K(\mu):\mu\in\mathcal P(T,S)\}=[K_-,K_+].
\tag{I.12}
\]

They are obtained exactly by minimizing and maximizing \(m/t+Bh\) over (I.8). Every value in (I.12), including both endpoints, is attained by a finite positive spectrum with at most three atoms.

For any stiffness \(k\) fixed in advance and any \(\rho>0\), define

\[
\mathcal P_- =\{\mu:K(\mu)\le k-\rho\},
\qquad
\mathcal P_+ =\{\mu:K(\mu)\ge k+\rho\}.
\tag{I.13}
\]

Then

\[
\mathcal P_-\ne\varnothing\iff K_-\le k-\rho,
\qquad
\mathcal P_+\ne\varnothing\iff K_+\ge k+\rho.
\tag{I.14}
\]

Both classes are nonempty exactly when

\[
K_-+\rho\le k\le K_+-\rho.
\tag{I.15}
\]

Thus emptiness and the position of the loading stiffness can be decided without selecting the loading stiffness after a pair of spectra has already been constructed. For finite spectra, all spectra are strictly stable exactly when \(k>K_+\), and all are strictly unstable exactly when \(k\lt K_-\). At equality a critical finite spectrum exists; strict stability must not be asserted there.

### Proof

The moment fiber is nonempty, compact in the weak topology, and convex. The map \(\mu\mapsto t_\mu\) is continuous. To see this, along any convergent sequence of measures, extract a convergent subsequence of their roots from (I.11); the integrands are jointly continuous on a compact set, and the limiting root must solve the frequency equation for the limiting measure. Uniqueness identifies it, so every subsequence has the same limit. Then \(h_\mu\) and \(K(\mu)\) are continuous as well. A continuous real-valued image of a connected compact set is a compact interval. The finite realization follows from Theorem A. Equivalences (I.14)–(I.15) follow by attained extrema.

For rational or real-algebraic input parameters, the matrix formulation is a finite semialgebraic decision problem. To test whether a prescribed value \(\kappa\) is attainable, substitute

\[
h=(\kappa t-m)/(Bt)
\]

in the two matrices, multiply each by \(Bt>0\), and require all principal minors to be nonnegative for some \(t\) in (I.11). Every resulting condition is a polynomial inequality in the single variable \(t\). This is an exact algebraic characterization, not a floating-point grid certificate. The analogous strict-principal-minor test describes interior stiffness values in Section 5.

## I.4. Only two one-parameter families are needed for the extrema

Suppose the moment class is strict, and put

\[
a=T-\frac{V}{U-T},\qquad
b=T+\frac{V}{T-\ell}.
\tag{I.16}
\]

Then \(\ell\lt a\lt T\lt b\lt U\).

Define the **two-atom family**, indexed by \(x\in[\ell,a]\), by

\[
d=T-x,\quad y=T+V/d,
\qquad
\mu^{(I.2)}_x=\frac{V}{V+d^2}\delta_x+
\frac{d^2}{V+d^2}\delta_y.
\tag{I.17}
\]

These are exactly all two-atom members of \(\mathcal P(T,S)\).

Define the **endpoint–interior–endpoint family**, indexed by \(c\in[a,b]\), by

\[
\mu^{(I.3)}_c=w_\ell(c)\delta_\ell+w_c(c)\delta_c+w_U(c)\delta_U,
\tag{I.18}
\]

where

\[
w_\ell(c)=\frac{S-(c+U)T+cU}{(c-\ell)(U-\ell)},
\quad
w_c(c)=\frac{d_0}{(c-\ell)(U-c)},
\quad
w_U(c)=\frac{S-(\ell+c)T+\ell c}{(U-\ell)(U-c)}.
\tag{I.19}
\]

All weights are nonnegative exactly on \([a,b]\), sum to one, and have the stated first two moments. In the open interval all three weights are positive. At \(c=a\), the left endpoint weight vanishes; at \(c=b\), the right endpoint weight vanishes.

**Theorem C (exact one-dimensional extremizer search).** Each measure attaining \(K_-\) or \(K_+\) lies in the union of (I.17) and (I.18). Consequently

\[
K_-=\min\left\{
\min_{x\in[\ell,a]}K(\mu_x^{(I.2)}),
\min_{c\in[a,b]}K(\mu_c^{(I.3)})\right\},
\tag{I.20}
\]

and the analogous formula with maxima gives \(K_+\). The conclusion classifies every extremizing measure; it does not assert that there is only one global extremizer.

### Proof

At an extremizing pair \((t,h)\), the matrices \(M,L\) cannot both be positive definite. If they were, fixing \(t\) and varying \(h\) slightly in either direction would preserve both inequalities, and the exact representation theorem would change \(K=m/t+Bh\) in either direction. Thus at least one matrix is singular.

If \(M\) is singular, a nonzero polynomial \(P\) of degree at most two has

\[
\int P(\tau)^2\,d\nu=0.
\]

Its real zeros support every representing measure, so there are at most two nodes. Strictness of the moment fiber excludes a single atom, and the moment equations give (I.17).

If \(L\) is singular, a nonzero affine polynomial \(Q\) satisfies

\[
\int(\tau-\ell)(U-\tau)Q(\tau)^2\,d\nu=0.
\]

The support is contained in the two endpoints and at most one interior root \(c\). A constant \(Q\), or a root outside the interior, would force an endpoint-only measure and contradict strictness. The moment equations uniquely determine (I.19), with nonnegativity giving \(c\in[a,b]\).

At every such singular pair, the representing measure is unique: its support lies in a fixed set of at most three distinct points, and mass, mean and second moment determine its weights. Different extremizing pairs may still yield the same extremal stiffness.

### Frequency calculations for the two scans

For two nodes \(x\lt y\), the positive root is explicitly

\[
t=\frac{-A+\sqrt{A^2+4qr x^2y^2}}{2q},
\quad A=q(x^2+y^2)-S.
\tag{I.21}
\]

This follows by clearing the denominators in the frequency equation; the quadratic has positive leading coefficient and negative constant term. Then use (I.1) for \(K\).

For three nodes \(x_1,x_2,x_3\), the unique positive root solves the cubic

\[
r\prod_{i=1}^3(t+x_i^2)
-t\sum_{i=1}^3w_i\prod_{j\ne i}(t+x_j^2)=0.
\tag{I.22}
\]

Uniqueness follows from the strictly increasing frequency equation, even if the cubic representation contains other real roots. The scans are over compact real intervals, with analytic algebraic objective functions in their interiors. For algebraic parameters, exact root isolation, endpoint checks and stationary-point elimination can certify them; a sampled numerical scan cannot replace that step.

## I.5. Every interior loading stiffness has a usable full-support component

This section supplies the needed nondegeneracy lemma for a separate finite-window observation lower-bound construction. Its reference measure need not be finite; subsequent finite-witness arguments are a separate obligation.

**Lemma D (strict response matrices permit a prescribed positive component).** Suppose \(M(t,h)\succ0\) and \(L(t,h)\succ0\). Let \(\mu_{\mathrm{ref}}\) be any probability measure on \([\ell,U]\). Then for some \(\varepsilon>0\) there is a measure in \(\mathcal P(T,S)\) with the same \(t,h\) of the form

\[
\mu=\varepsilon\mu_{\mathrm{ref}}+\mu_{\mathrm{res}},
\qquad \mu_{\mathrm{res}}\ge0,
\tag{I.23}
\]

where \(\mu_{\mathrm{res}}\) has at most three atoms. If the reference has full support, the constructed measure retains that positive component throughout the interval.

**Proof.** Let \(d\nu_{\mathrm{ref}}=d\mu_{\mathrm{ref}}/(t+\tau^2)\), and denote its degree-four moment vector by \(v^{\mathrm{ref}}\). Its two moment matrices are positive semidefinite and finite. For sufficiently small \(\varepsilon>0\), both matrices of

\[
v-\varepsilon v^{\mathrm{ref}}
\]

remain positive definite. For example, any

\[
0\lt \varepsilon\lt \min\left\{
\frac{\lambda_{\min}(M)}{\|M_{\mathrm{ref}}\|},
\frac{\lambda_{\min}(L)}{\|L_{\mathrm{ref}}\|}\right\}
\tag{I.24}
\]

works when both denominators are nonzero; a zero matrix imposes no restriction. Also take \(\varepsilon\lt 1\). The same compact moment criterion and the Radau reduction produce a positive at-most-three-atom measure \(\nu_{\mathrm{res}}\) with these residual moments. Set \(d\mu_{\mathrm{res}}=(t+\tau^2)d\nu_{\mathrm{res}}\). Adding the reference restores (I.5), hence all the required identities. In particular, the residual mass is exactly \(1-\varepsilon\).

A reference useful for rate-variable constructions is

\[
\lambda=1/\tau\in[\alpha,\beta]=[1/U,1/\ell],
\qquad
d\mu_{\mathrm{ref}}^\lambda
=\frac{\lambda^2}{Z\pi\sqrt{(\lambda-\alpha)(\beta-\lambda)}}\,d\lambda,
\tag{I.25}
\]

where \(Z>0\) normalizes the mass. This is finite, positive and has full support. Lemma D applies after taking its pushforward to the \(\tau\) interval. The reference need not itself have the target first moments or target frequency; the residual moment vector corrects all of those constraints simultaneously.

**Lemma E (no special choice of the fixed stiffness is necessary).** For every strict moment class and every stiffness

\[
k\in(K_-,K_+),
\tag{I.26}
\]

there is a measure with \(K(\mu)=k\) containing a positive multiple of any prescribed full-support probability reference. Its corresponding \(M(t,h)\) and \(L(t,h)\) are positive definite. Conversely, the existence of a strict pair at stiffness \(k\) implies (I.26). In particular, every strict moment fiber has \(K_-\lt K_+\).

**Proof.** The degree-two moment vector \((1,T,S)\) is interior to its interval moment cone: its Hankel matrix \(\left(\begin{smallmatrix}1&T\\T&S\end{smallmatrix}\right)\) is positive definite, and the localizing scalar is \(d_0>0\). Subtracting a sufficiently small multiple \(\varepsilon\) of the first three moments of the prescribed reference preserves these strict inequalities. By the elementary moment criterion (I.2), after normalization, a positive residual measure exists. Hence a same-moment measure

\[
\mu_{\mathrm{full}}=\varepsilon\mu_{\mathrm{ref}}+\mu_0
\]

exists. It contains a full-support positive component; it need not be purely absolutely continuous.

Let \(\mu_-\) and \(\mu_+\) attain the two stiffness extrema. For sufficiently small common \(\eta>0\), continuity gives

\[
K((1-\eta)\mu_-+\eta\mu_{\mathrm{full}})\lt k
\lt K((1-\eta)\mu_++\eta\mu_{\mathrm{full}}).
\]

Along the mixture path between those two measures, the moments remain fixed and every point contains the common component \(\eta\varepsilon\mu_{\mathrm{ref}}\). Continuity and the intermediate value theorem give a point with stiffness exactly \(k\). No monotonicity of \(K\) along this path is assumed or needed. A nonzero polynomial of degree at most two cannot vanish on the entire reference support, and similarly for an affine polynomial with the positive interior localizing weight; therefore both response matrices are positive definite.

For the converse, keep \(t\) fixed and change \(h\) slightly in either direction. Positive definiteness is open, so Theorem A realizes both changes. Their stiffnesses lie strictly below and above \(k\). Finally, the full-support measure constructed from the moment interior has strict response matrices for its own frequency, so the same perturbation proves \(K_-\lt K_+\) even before choosing a particular \(k\).

Thus the following is an exact criterion:

\[
k\in(K_-,K_+)
\quad\Longleftrightarrow\quad
\exists t>0:\ M\!\left(t,\frac{k-m/t}{B}\right)\succ0,
\quad L\!\left(t,\frac{k-m/t}{B}\right)\succ0.
\tag{I.27}
\]

The singleton boundary moment cases have no interior stiffness interval and cannot support both positive-margin classes.

## I.6. Exact rational example and constructive margins

Choose

\[
\ell=1,\ U=2,\ B=1,\ m=0,\ t=1,
\qquad
\mu_4=\tfrac14(\delta_1+\delta_{4/3}+\delta_{5/3}+\delta_2).
\]

Then

\[
T=\frac32,\quad S=\frac{43}{18},\quad
r=\frac{563}{1700},\quad q=\frac{1137}{1700},\quad
h=k=\frac{387}{850}.
\tag{I.28}
\]

These parameters, including \(k\), are fixed once and do not change with a later observation precision or stability margin.

The matrices are

\[
M=\begin{pmatrix}
563/1700&387/850&1137/1700\\
387/850&1137/1700&444/425\\
1137/1700&444/425&26317/15300
\end{pmatrix},
\quad
L=\begin{pmatrix}
59/1700&87/1700\\87/1700&1169/15300
\end{pmatrix}.
\]

The three leading principal minors of \(M\) are

\[
\frac{563}{1700},\qquad\frac{483}{34000},\qquad\frac{11}{204000},
\]

and \(L_{00}=59/1700\), \(\det L=1/30600\). Thus both are strictly positive definite by exact rational calculation.

The left-Radau construction gives an alternative exact three-atom probability realization at

\[
x_0=1,\qquad x_{1,2}=\frac{545\mp\sqrt{7369}}{324},
\]

with respective weights

\[
\frac{33}{128},\qquad
\frac{95}{256}+\frac{259\sqrt{7369}}{1886464},\qquad
\frac{95}{256}-\frac{259\sqrt{7369}}{1886464}.
\tag{I.29}
\]

All nodes lie in \([1,2]\), all weights are positive, and exact symbolic substitution checks all five transformed moments. Since \(M\) has rank three, this same response pair cannot be represented by only two atoms.

For explicit conservative reference-mixture bounds, positivity gives

\[
\lambda_{\min}(M)\ge\frac{4\det M}{(\operatorname{tr}M)^2}
=\frac{50490}{1731974689},
\qquad
\lambda_{\min}(L)\ge\frac{\det L}{\operatorname{tr}L}=\frac1{3400}.
\]

For any probability reference on \([1,2]\), with \(t=1\),

\[
\|M_{\mathrm{ref}}\|\le\operatorname{tr}M_{\mathrm{ref}}
\le\frac{21}{5},
\qquad
\|L_{\mathrm{ref}}\|\le\operatorname{tr}L_{\mathrm{ref}}
\le\frac14.
\]

The latter identity uses the cancellation
\(\operatorname{tr}L_{\mathrm{ref}}=\int(\tau-1)(2-\tau)d\mu_{\mathrm{ref}}\).
Taking \(\varepsilon=10^{-7}\) leaves both residual matrices strictly positive definite, so (I.23) can contain that positive multiple of the specific rate-squared arcsine reference (I.25) while keeping every parameter in (I.28) unchanged.

At fixed \(t=1\), the matrix derivatives with respect to \(h\) have norms \(\sqrt2\) and \(\sqrt{10}\). The preceding rational eigenvalue lower bounds therefore also show that every

\[
|h-387/850|\le10^{-6}
\]

is strictly feasible. In particular, both margin classes are nonempty for each \(0\lt \rho\le10^{-6}\), with exactly the same \(r,T,S,k,\ell,U,B,m\). These conservative constants are existence checks, not claimed to be sharp margins.

## I.7. Algebraic identities useful for implementation

The determinant of the main matrix simplifies to

\[
\det M=-\frac{r(T^2-qS)}t+2Th-(S+t)h^2-q^2.
\tag{I.30}
\]

For the localizer, if

\[
A=eh-q-pr/t,\qquad D=eq-T+(t-p)h,
\]

then

\[
L=\begin{pmatrix}A&D\\D&d_0-tA\end{pmatrix}.
\tag{I.31}
\]

For feasible moment data \(d_0\ge0\), \(L\succeq0\) is equivalent to the single inequality

\[
A(d_0-tA)-D^2\ge0.
\tag{I.32}
\]

Indeed, (I.32) forces \(0\le A\le d_0/t\) when \(d_0>0\); when \(d_0=0\), it forces \(A=D=0\). The coefficient of \(h^2\) in \(\det L\) is

\[
-(t+\ell^2)(t+U^2)\lt 0.
\]

Thus for fixed \(t\), both matrix inequalities are affine matrix constraints in \(h\), and their intersection is an interval, possibly empty or a point. Do not replace \(M\succeq0\) merely by \(\det M\ge0\): its other principal minors still matter.

## I.8. Contribution boundary and primary source

The compact Hausdorff criterion, Markov–Lukács factorization and Radau/Gaussian quadrature are classical. There is also a direct Stieltjes-value interpretation:

\[
\int\frac{d\mu(\tau)}{\tau-i\sqrt t}=h+i\frac r{\sqrt t}.
\]

Thus at fixed \(t\), the criterion is a horizontal slice of the classical truncated compact-interval Stieltjes value domain. Philipp di Dio's *Weyl Circles for one-dimensional Moment Problems*, [arXiv:1506.06589](https://arxiv.org/abs/1506.06589), Section 5, Proposition 5.1 and Theorem 5.2, explicitly describes the compact-interval domain using two circular boundary arcs. The present response-domain calculation must therefore be treated as a specialization of classical moment/Stieltjes theory rather than an independent novelty claim.

The note supplies an exact friction-memory specialization, a complete finite-state response realization, fixed-stiffness margin nonemptiness, two explicit extremizer families, and a constructive reference-component lemma valid for every interior stiffness. These resolve the compact-prior feasibility and baseline assumptions that the earlier study left open. They do not alone establish a new observation-separation rate or global priority.

The continuous-reference construction in Section 5 is a baseline device. The at-most-three-node statement applies to preserving the five transformed moments and the static pair \((t,h)\). It does not imply that three nodes suffice to reproduce an arbitrarily rich finite-window observation lower-bound witness; that atom count requires its own argument.

**[CF]** R. E. Curto and L. A. Fialkow, *An analogue of the Riesz–Haviland theorem for the truncated moment problem*, Journal of Functional Analysis 255(10), 2709–2731 (2008), DOI [10.1016/j.jfa.2008.09.003](https://doi.org/10.1016/j.jfa.2008.09.003). Author-hosted full text: [rhpub.pdf](https://cs.newpaltz.edu/~fialkowl/files/rhpub.pdf). Proposition 3.9 on printed page 2725 gives the compact interval matrix criterion and explicitly attributes the interval characterization to Krein–Nudelman; the adjacent paragraph records the Markov–Lukács representation. This exact proposition and the publisher metadata were checked on 30 November 2026. An independently checked restatement is Monique Laurent, *Sums of squares, moment matrices and optimization over polynomials*, updated 12 November 2009, Theorem 5.39(ii), [author PDF](https://homepages.cwi.nl/~monique/files/moment-ima-update.pdf). Neither source establishes a friction-memory novelty claim.


# Part II. Finite-sample bounds and matched positive-spectrum constructions

## II.1. Notation and precise scope

Throughout this part \(B\) is the physical total weakening coefficient, and \(\alpha=1/U\), \(\beta=1/\ell\) are the lower and upper rates. Put \(c=(\alpha+\beta)/2\), \(d=(\beta-\alpha)/2>0\).

Push the relaxation-time probability measure forward by \(x=1/\tau\) to a probability measure \(\mu\) on \([\alpha,\beta]\). Define

\[
F_w(x)=\frac{x^2}{x^2+w^2},\quad
G_w(x)=\frac{w^2x}{x^2+w^2},\quad
R_\mu(u)=\int e^{-ux}\,d\mu(x).
\]

There is a unique positive frequency \(w(\mu)\) satisfying \(\int F_w \,d\mu=r\), and

\[
K(\mu)=m w(\mu)^2+B\int G_{w(\mu)}\,d\mu.
\tag{II.1.1}
\]

Thus \(K\) is the physical critical stiffness. The specified moments are

\[
\int x^{-1}\,d\mu=T,\qquad \int x^{-2}\,d\mu=S.
\tag{II.1.2}
\]

Let \(\mathcal C(T,S)\) be the class with these moments and compact support; \(\mathcal C_{\rm fin}(T,S)\) restricts it to finite positive spectra, with no fixed upper bound on atom count. For a *previously specified* loading stiffness \(k\), define the observation separation

\[
D_k(\rho)=\inf\{\|R_\mu-R_\nu\|_{C[u_0,L]}:
 \mu,\nu\in C_{\rm fin}(T,S),\ K(\mu)\leq k-\rho,
 K(\nu)\geq k+\rho\}.
\tag{II.1.3}
\]

An empty admissible pair set has infimum \(+\infty\); the nonemptiness hypotheses below are essential. The theorems are about local linear stability of the original finite-state model. Neither a nonlinear fault theorem nor a material calibration is asserted.

## II.2. Main conclusions proved in this note

**Uniform upper modulus.** For constants depending only on the fixed compact interval, observation interval, \(r,B,m\), there are \(C_0,C_1,C_2>0\), \(\theta \in (0,1)\), and an integer \(n_0\) such that every two probability measures on \([\alpha,\beta]\) satisfy, for \(n\geq n_0\),

\[
 |K(\mu)-K(\nu)|\leq C_0\theta^n+
 C_1(C_2n)^n\|R_\mu-R_\nu\|_{C[u_0,L]}.
\tag{II.2.1}
\]

The right side can be computed from only the \(n+1\) equally spaced times \(u_0+j(L-u_0)/n\). Moment information is not required for this upper bound. In particular the worst inverse modulus has an upper bound of the form

\[
 |K(\mu)-K(\nu)|
 \leq C\exp\!\left[-c_0\frac{\log(1/\varepsilon)}{
 \log\log(1/\varepsilon)}\right]
\tag{II.2.2}
\]

for sufficiently small data distance \(\varepsilon\) (with constants adjusted for the elementary optimization). For stability-margin testing, the directly useful equivalent consequence is

\[
 D_k(\rho)\geq
 \exp[-C\log(1/\rho)\log\log(1/\rho)]
\tag{II.2.3}
\]

when \(\rho\) is small and the pair class is nonempty. Fixed reference units can be inserted in all logarithms without changing any asymptotic statement.

**Matching lower construction at a fixed critical baseline.** Suppose a measure \(\mu_0\) in \(\mathcal C(T,S)\) satisfies \(K(\mu_0)=k\) and

\[
 \mu_0\geq \gamma\mu_{\rm ref},\qquad \gamma>0,
\quad d\mu_{\rm ref}=\frac{x^2}{Z}\frac{d\theta}{\pi},
\quad x=c+d\cos\theta,\quad Z=c^2+d^2/2.
\tag{II.2.4}
\]

Then for every sufficiently small \(\rho>0\) there are finite positive spectra with *exactly* the prescribed first two time moments and with

\[
 w(\mu_-)=w(\mu_+)=w_0:=w(\mu_0),\qquad
 K(\mu_\pm)=k\pm\rho,
\tag{II.2.5}
\]

but

\[
 \|R_{\mu_+}-R_{\mu_-}\|_{C[0,L]}
 \leq \exp[-c\log(1/\rho)\log\log(1/\rho)].
\tag{II.2.6}
\]

The time support, window, \(r,B,m,T,S,k\) stay fixed as \(\rho\) tends to zero. Each output spectrum has at most \(n+2\) atoms, with \(n=\Theta(\log(1/\rho))\). This construction therefore works even if time zero is observed; a positive observation dead time is not its source of instability. Combining (II.2.3) and (II.2.6) proves

\[
 \log(1/D_k(\rho))
 =\Theta(\log(1/\rho)\log\log(1/\rho)).
\tag{II.2.7}
\]

**Exact leading constant on the fixed-common-frequency class.** In (II.1.3) additionally require both frequencies to be \(w_0\), and denote the separation by \(D_{k,w_0}(\rho)\). Let \(\zeta\) be the root of

\[
 \frac{iw_0-c}{d}=\frac{\zeta+\zeta^{-1}}2,
 \qquad |\zeta|\lt 1,
\quad \kappa=-\log|\zeta|>0.
\tag{II.2.8}
\]

Under (II.2.4),

\[
 \lim_{\rho\downarrow0}
 \frac{\log(1/D_{k,w_0}(\rho))}
 {\log(1/\rho)\log\log(1/\rho)}
 =\frac1\kappa.
\tag{II.2.9}
\]

Formula (II.2.9) concerns the fixed-common-frequency class. Part III establishes the full nonlinear-frequency constant from the strictly feasible critical slice; its coefficient can differ from that at any one prescribed frequency.

## II.3. Uniform frequency bounds and propagation to stiffness

Set \(q=1-r\). Monotonicity gives

\[
 w_-:=\alpha\sqrt{q/r}\leq w(\mu)\leq
 w_+:=\beta\sqrt{q/r}.
\tag{II.3.1}
\]

On this interval,

\[
 -\partial_w F_w(x)=\frac{2wx^2}{(x^2+w^2)^2}
 \geq a_F:=\frac{2w_-\alpha^2}{(\beta^2+w_+^2)^2}>0,
\tag{II.3.2}
\]

and one available upper bound is

\[
 |\partial_wG_w(x)|=\frac{2wx^3}{(x^2+w^2)^2}
 \leq a_G:=\frac{2w_+\beta^3}{(\alpha^2+w_-^2)^2}.
\tag{II.3.3}
\]

If both transforms \(F\) and \(G\) differ between two measures by at most \(E\), uniformly in \(w \in [w_-,w_+]\), the mean value theorem gives

\[
 |w(\mu)-w(\nu)|\leq E/a_F,
\quad
 |K(\mu)-K(\nu)|\leq
 \left[B+\frac{2mw_++B a_G}{a_F}\right]E.
\tag{II.3.4}
\]

This also proves weak continuity of \(w\) and \(K\) on the compact probability-measure class, since the kernels form uniformly continuous compact families.

## II.4. Constructive analytic approximation by finite time samples

Let \(\Delta=L-u_0>0\), \(h=\Delta/n\). Define

\[
 t_h(x)=\frac{\cosh(hd)-e^{-h(x-c)}}{\sinh(hd)},
\qquad
 x_h(t)=c-\frac1h\log(\cosh(hd)-t\sinh(hd)).
\tag{II.4.1}
\]

The first map sends \([\alpha,\beta]\) onto \([-1,1]\). On any fixed compact complex set, the logarithm branch near \(1\) exists for all small positive \(h\), and \(x_h(t)\) converges uniformly to \(c+dt\).

For a Bernstein ellipse \(E_R\), \(R>1\), the ellipse in the \(x\) plane is \(c+d E_R\). The poles of both \(F_w\) and \(G_w\) are \(\pm iw\). Choose \(R>1\) for which this filled closed ellipse avoids every pole for \(w \in [w_-,w_+]\); such an \(R\) exists because \([\alpha,\beta]\) is separated from the imaginary axis. Slightly enlarging this ellipse first and then taking \(h\) small ensures that

\[
 \Phi_{h,w}^{F}(t)=e^{u_0x_h(t)}F_w(x_h(t)),
\quad
 \Phi_{h,w}^{G}(t)=e^{u_0x_h(t)}G_w(x_h(t))
\tag{II.4.2}
\]

are analytic on \(E_R\) and bounded there by a finite common \(M_R\). These constants are computable from the positive distance between the enlarged ellipse and the compact pole sets, and a sufficiently small \(h_0\). No unknown measure enters them.

For completeness, the quantitative convergence of the inverse map can be bounded directly: write \(a=hd\) and \(v=\cosh(a)-t \sinh(a)-1\). If \(|v|\leq 1/2\), then

\[
 |\log(1+v)-v|\leq |v|^2,
\quad
 |v+at|\leq \tfrac12a^2e^{|a|}
       +\tfrac16|t||a|^3e^{|a|}.
\]

Consequently \(|x_h(t)-(c+dt)|\) has an explicit bound of order \(h\), uniformly for \(|t|\leq (R+R^{-1})/2\). This selects an explicit \(h_0\) from any chosen pole-clearance margin.

Expanding either function (II.4.2) in Chebyshev polynomials gives coefficients satisfying \(|a_j|\leq 2M_R R^{-j}\). This follows by writing \(t=(z+z^{-1})/2\) and applying the elementary Laurent coefficient bound on \(|z|=R\). Truncating after degree \(n\) gives

\[
 \|\Phi_{h,w}-P_{n,h,w}\|_{[-1,1]}
 \leq \frac{2M_R}{R-1}R^{-n}.
\tag{II.4.3}
\]

The monomial coefficient norm of \(T_j\) is at most \(3^j\), by the recurrence \(T_{j+1}=2tT_j-T_{j-1}\). Since

\[
 t_h(x)=\alpha_h+\beta_h e^{-hx},\quad
 \alpha_h=\coth(hd),\quad
 \beta_h=-e^{hc}/\sinh(hd),
\]

we have \(|\alpha_h|+|\beta_h|\leq C n\) for all sufficiently large \(n\). Therefore

\[
 e^{-u_0x}P_{n,h,w}(t_h(x))
 =\sum_{j=0}^{n}c_{j,n,w}e^{-(u_0+jh)x},
\qquad
 \sum_{j=0}^{n}|c_{j,n,w}|\leq C'(C''n)^n.
\tag{II.4.4}
\]

The constants may depend on \(R\), but not on the measure, frequency, or \(n\). Because \(e^{-u_0x}\leq 1\), (II.4.3) gives uniform \(F/G\) approximation error \(C_R R^{-n}\). Applying (II.4.4) to two measures yields

\[
 \left|\int F_w\,d(\mu-\nu)\right|,
 \left|\int G_w\,d(\mu-\nu)\right|
 \leq 2C_R R^{-n}+C'(C''n)^n\varepsilon,
\tag{II.4.5}
\]

where \(\varepsilon\) can be the maximum data difference at just the \(n+1\) sample times. Combining with (II.3.4) proves (II.2.1).

### II.4.1. An actual estimator, not just a continuity assertion

With noisy sample values \(Y_j\) satisfying \(|Y_j-R_\mu(u_0+jh)|\leq \varepsilon\), form \(\widehat{F}(w)\) and \(\widehat{G}(w)\) using the coefficients (II.4.4). Their uniform error from the true transforms is at most

\[
 \eta_n=C_RR^{-n}+C'(C''n)^n\varepsilon.
\]

Choose any minimizer \(\widehat{w}\) of \(|\widehat{F}(w)-r|\) on \([w_-,w_+]\) and set \(\widehat{K}=m \widehat{w}^2+B \widehat{G}(\widehat{w})\). A minimizer exists by continuity; since the actual frequency gives residual at most \(\eta_n\),

\[
 |\widehat w-w(\mu)|\leq2\eta_n/a_F,
\quad
 |\widehat K-K(\mu)|\leq
 \left[B+2\frac{2mw_++B a_G}{a_F}\right]\eta_n.
\tag{II.4.6}
\]

Thus (II.4.6) provides a constructive finite-sample margin certificate. The coefficients require exact-arithmetic or separately controlled numerical evaluation in an implementation; this note does not certify floating point evaluation.

### II.4.2. Extracting the decision-separation lower bound

Write (II.2.1) as \(|\Delta K|\leq C_0 \exp(-a n)+C_1(C_2 n)^n \varepsilon\), with \(a>0\). For \(\rho\) small choose

\[
 n_\rho=\left\lceil a^{-1}\log(C_0/\rho)\right\rceil
\]

and increase it to \(n_0\) if needed. Since a stable/unstable pair has \(|\Delta K|\geq 2\rho\),

\[
 \varepsilon\geq\frac{\rho}{C_1(C_2n_\rho)^{n_\rho}}.
\tag{II.4.7}
\]

Taking logarithms proves (II.2.3), including its precise quantifier: every admissible pair satisfies the bound, so its infimum does as well.

For fixed common frequency \(w_0\), apply the approximation only to \(G_{w_0}\); then \(\Delta K=B \int G_{w_0} d(\mu-\nu)\), with no root error. The admissible Bernstein ellipse radii are every \(1\lt R\lt |\zeta|^{-1}\). Consequently

\[
 \limsup_{\rho\downarrow0}
 \frac{\log(1/D_{k,w_0}(\rho))}
 {\log(1/\rho)\log\log(1/\rho)}
 \leq\frac1{\log R}.
\tag{II.4.8}
\]

Letting \(R\) increase to \(|\zeta|^{-1}\) proves the required upper bound \(1/\kappa\) in (II.2.9).

## II.5. Explicit moment-preserving and frequency-preserving perturbations

Let \(w_0\) and \(\mu_{\rm ref}\) be as in (II.2.4), and write \(w=w_0\). Introduce

\[
 H_n=\int_0^\pi\frac{\cos(n\theta)}{x-iw}\frac{d\theta}{\pi}.
\tag{II.5.1}
\]

The root \(\zeta\) from (II.2.8) satisfies \(|\zeta|\lt 1\) and \(\operatorname{Im} \zeta\lt 0\). Indeed taking imaginary parts in \(iw-c=d(\zeta+\zeta^{-1})/2\) gives

\[
 w=\frac d2\operatorname{Im}\zeta\,(1-|\zeta|^{-2}),
\]

so its imaginary part cannot vanish. The geometric Poisson expansion

\[
 \frac1{1-2\zeta\cos\theta+\zeta^2}
 =\frac{1+2\sum_{j\geq1}\zeta^j\cos(j\theta)}{1-\zeta^2}
\]

is absolutely convergent. It proves, including \(n=0\),

\[
 H_n=C\zeta^n,\qquad
 C=-\frac{2\zeta}{d(1-\zeta^2)}\ne0.
\tag{II.5.2}
\]

For \(n\geq 3\), elementary polynomial division gives

\[
 \int F_w(x)\cos(n\theta)\,d\mu_{\rm ref}
 =\frac{w^3}{Z}\operatorname{Im}H_n,
\quad
 \int G_w(x)\cos(n\theta)\,d\mu_{\rm ref}
 =-\frac{w^4}{Z}\operatorname{Re}H_n.
\tag{II.5.3}
\]

To check (II.5.3), use \(x^4/(x^2+w^2)=x^2-w^2+w^4/(x^2+w^2)\) and \(w^2x^3/(x^2+w^2)=w^2x-w^4x/(x^2+w^2)\). The polynomial terms vanish against \(\cos(n \theta)\) for \(n\geq 3\); the remaining kernels are \(\operatorname{Im}(1/(x-iw))/w\) and \(\operatorname{Re}(1/(x-iw))\).

Define

\[
 D_n=|H_n|+|H_{n+1}|=|C|(1+q_z)q_z^n>0,
 \qquad q_z=|\zeta|,
\]

\[
 p_n(\theta)=\frac{
 \operatorname{Im}H_{n+1}\cos(n\theta)
 -\operatorname{Im}H_n\cos((n+1)\theta)}{D_n},
\quad d\sigma_n=p_n\,d\mu_{\rm ref}.
\tag{II.5.4}
\]

The triangle inequality gives \(|p_n|\leq 1\), since the numerator is bounded by \(|\operatorname{Im} H_{n+1}|+|\operatorname{Im} H_n|\leq D_n\). Orthogonality of cosine polynomials shows

\[
 \int x^j\,d\sigma_n=0\quad(0\leq j\leq n-3),
\qquad
 \int x^{-1}\,d\sigma_n=\int x^{-2}\,d\sigma_n=0.
\tag{II.5.5}
\]

The first assertion holds because \(x^{j+2}\) has cosine degree at most \(j+2\lt n\); the other two have degrees one and zero. By the coefficient choice,

\[
 \int F_w\,d\sigma_n=0.
\tag{II.5.6}
\]

The useful stiffness coefficient is *strictly positive*:

\[
 A_n:=\int G_w\,d\sigma_n
 =-\frac{w^4|H_n|^2\operatorname{Im}\zeta}{ZD_n}>0.
\tag{II.5.7}
\]

With this normalization the coefficient is exactly geometric, rather than merely bounded above and below by geometric sequences:

\[
 A_n=A_*q_z^n,\qquad
 A_*=-\frac{w^4|C|\operatorname{Im}\zeta}{Z(1+q_z)}>0.
\tag{II.5.8}
\]

This follows directly by substituting \(|H_n|=|C|q_z^n\) and the displayed expression for \(D_n\) into (II.5.7). No singular-value lower bound or oscillatory-phase case split is needed.

Choose \(\eta_{\max}=\gamma/2\). For \(0\lt \eta\leq \eta_{\max}\), the measures

\[
 \mu_\pm^{(n,\eta)}=\mu_0\pm\eta\sigma_n
\tag{II.5.10}
\]

are nonnegative probability measures: domination (II.2.4) leaves at least \(\gamma/2\) of the reference component. They have exactly the same \(T,S\) as \(\mu_0\); (II.5.6) keeps the unique critical frequency exactly equal to \(w\). Therefore

\[
 K(\mu_\pm^{(n,\eta)})=k\pm B\eta A_n.
\tag{II.5.11}
\]

No derivative approximation or uncontrolled second-order remainder enters this equality. The inertial term is identical for the two spectra, including arbitrary fixed \(m\geq 0\).

## II.6. Any small margin, finite positive spectra, and the factorial data bound

Let \(\kappa=-\log q_z\). For \(\rho\) sufficiently small, put

\[
 n(\rho)=\left\lfloor\frac{\log(B\eta_{\max}A_*/\rho)}{\kappa}\right\rfloor\geq3,
\qquad
 \eta(\rho)=\frac{\rho}{B A_{n(\rho)}}.
\tag{II.6.1}
\]

Then \(\eta(\rho)\leq \eta_{\max}\) by (II.5.8), and (II.5.11) gives the exact margins \(k\pm \rho\) for every such \(\rho\), not just a subsequence.

Although (II.5.10) uses continuous auxiliary measures, each can be replaced by a finite measure preserving the integrals of the list

\[
 1,x,\ldots,x^{n-3},\quad x^{-1},x^{-2},F_w,G_w.
\tag{II.6.2}
\]

There are \(n+2\) functions in (II.6.2), one of which is constant. The vector of the remaining integrals lies in the convex hull of a compact curve in \(\mathbb R^{n+1}\). The elementary Caratheodory theorem therefore supplies a representation using at most \(n+2\) points of \([\alpha,\beta]\). Delete zero weights and merge identical points. All remaining weights are strictly positive. This argument preserves the two time moments, the frequency equation, and the exact critical stiffness *separately for each member* of the pair. Their rate moments through degree \(n-3\) remain equal.

For \(0\leq u\leq L\), subtract the Taylor polynomial of \(\exp(-ux)\) through degree \(n-3\). The real Taylor remainder is bounded by \((ux)^{n-2}/(n-2)!\), since the absolute value of every derivative of \(\exp(-v)\) on \(v\geq 0\) is at most one. The total variation distance of two probability measures is at most two. Thus the resulting finite spectra obey

\[
 \|R_{\mu_+}-R_{\mu_-}\|_{C[0,L]}
 \leq 2\frac{(L\beta)^{n-2}}{(n-2)!}.
\tag{II.6.3}
\]

As \(\rho\) tends to zero, \(n=\log(1/\rho)/\kappa+O(1)\). Elementary factorial bounds, or Stirling's formula, show

\[
 -\log\left(2\frac{(L\beta)^{n-2}}{(n-2)!}\right)
 =\frac1\kappa\log(1/\rho)\log\log(1/\rho)
 +O(\log(1/\rho)).
\tag{II.6.4}
\]

This proves (II.2.6) and

\[
 \liminf_{\rho\downarrow0}
 \frac{\log(1/D_{k,w_0}(\rho))}
 {\log(1/\rho)\log\log(1/\rho)}\geq1/\kappa.
\]

Combined with (II.4.8), it proves (II.2.9). It also proves that no uniform Holder bound \(|\Delta K|\leq C ||\Delta R||^\alpha\) with any fixed \(\alpha>0\) can hold on this exact moment fiber near \(k\): (II.6.3) decays factorially in \(n\), whereas the margin is geometric in \(n\).

## II.7. Removing the baseline hypothesis for any interior prescribed stiffness

Part I establishes exact compact-support feasibility. The following simple lemma already supplies the requisite nondegenerate baseline without a special choice of \(k\).

Assume the time-moment point is strictly interior:

\[
 \ell\lt T\lt U,\qquad 0\lt S-T^2\lt (T-\ell)(U-T).
\tag{II.7.1}
\]

Then the moment fiber contains a measure \(\mu_{\rm full}\geq \gamma \mu_{\rm ref}\) for some \(\gamma>0\). To see this, subtract a sufficiently small positive multiple of the reference measure from the target normalized moment vector. After renormalization, the residual moment vector remains in the feasible moment region by strict interiority; represent that residual by a probability measure. This uses only the elementary interval moment condition \(T^2\leq S\leq (\ell+U)T-\ell U\).

Let \(K_-,K_+\) be the extrema of the continuous functional \(K\) on the compact full moment fiber. Fix in advance *any* \(k \in (K_-,K_+)\). Choose spectra below and above \(k\); mix each with the same sufficiently small amount of \(\mu_{\rm full}\). Both mixtures remain on their original respective sides by continuity, and both dominate a common positive multiple of \(\mu_{\rm ref}\). Every mixture along the line segment between these two new measures has the same moments and that same domination. Continuity and the intermediate value theorem yield a \(\mu_0\) on the segment with \(K(\mu_0)=k\). This is exactly (II.2.4).

Consequently, once \(K_-,K_+\) are available from Part I, the lower construction applies to *every predetermined interior stiffness*. The argument does not choose the loading stiffness after producing a pair. At moment-boundary fibers or endpoints \(k=K_-/K_+\), the conclusion requires separate analysis and is not asserted.

## II.8. Decision meaning and scope

For deterministic whole-window observation error at most \(\varepsilon\), two opposite-label spectra can share an admissible observed curve whenever their distance is at most \(2\varepsilon\) (take their midpoint as the observed curve). If their distance is always greater than \(2\varepsilon\), the two feasible observation sets are disjoint, so perfect robust classification is possible. Thus \(D_k(\rho)/2\) is the minimax noise threshold, with strict endpoint qualifications if the finite-spectrum infimum is not attained.

The proved matching logarithmic scale is a precision law for the explicitly stated linear constitutive class. It neither verifies any rock-specimen prior nor establishes that a real laboratory has those moment constraints. The result is stronger than a mere compactness argument and than a generic inverse-problem reparametrization: it supplies a finite time sampling estimator, a matching fixed-support adversarial family, exact fixed \(k\pm \rho\) margins, and finite positive-state realizations.


# Part III. The exact leading constant for the full nonlinear-frequency class

## III.1. Setting and result

Use the notation of Part II: \(x=1/\tau\) ranges over \([\alpha,\beta]=[1/U,1/\ell]\), \(0\lt \alpha\lt \beta\), and \(B>0\) is the physical weakening coefficient. Fix \(r \in (0,1)\), \(m\geq 0\), \(0\leq u_0\lt L\lt \infty\), and a strict time-moment fiber

\[
 \ell\lt T\lt U,\qquad
 0\lt S-T^2\lt (T-\ell)(U-T).
\tag{III.1.1}
\]

Let \(\mathcal C(T,S)\) be the probability measures on \([\alpha,\beta]\) with \(\int x^{-1}\,d\mu=T\), \(\int x^{-2}\,d\mu=S\); let \(\mathcal C_{\rm fin}(T,S)\) be the finite positive spectra. Define

\[
 F_w(x)=\frac{x^2}{x^2+w^2},\quad
 G_w(x)=\frac{w^2x}{x^2+w^2},\quad
 R_\mu(u)=\int e^{-ux}\,d\mu(x),
\]

\[
 \int F_{w(\mu)}\,d\mu=r,\qquad
 K(\mu)=mw(\mu)^2+B\int G_{w(\mu)}\,d\mu.
\tag{III.1.2}
\]

Let \([K_-,K_+]\) be the complete attained stiffness interval of the compact moment fiber, as characterized by the two matrices below. Fix *in advance*

\[
 K_-\lt k\lt K_+.
\tag{III.1.3}
\]

For positive \(\rho\), define the finite-spectrum decision separation

\[
 D_k(\rho)=\inf\left\{\|R_{\mu_-}-R_{\mu_+}\|_{C[u_0,L]}:
 \mu_\pm\in C_{\rm fin}(T,S),\quad
 K(\mu_-)\leq k-\rho,\quad K(\mu_+)\geq k+\rho\right\}.
\tag{III.1.4}
\]

For all sufficiently small \(\rho\), the pair class is nonempty, the infimum is positive, and the following exact limit holds:

\[
 \boxed{\quad
 \lim_{\rho\downarrow0}
 \frac{\log(1/D_k(\rho))}
 {\log(1/\rho)\log\log(1/\rho)}
 =\frac{1}{\kappa(\omega_*)}.
 \quad}
\tag{III.1.5}
\]

Here \(\omega_*\) is the lower endpoint of an explicit one-variable strict semidefinite feasible set, defined in Section 2, and

\[
 \kappa(w)=\operatorname{arcosh}\!\left(
 \frac{\sqrt{\alpha^2+w^2}+\sqrt{\beta^2+w^2}}{\beta-\alpha}\right)>0.
\tag{III.1.6}
\]

Fixed reference units may be used to make \(\rho\) dimensionless inside logarithms; they do not affect (III.1.5). The function \(\kappa\) is continuous and strictly increasing for \(w>0\).

This is a full-class result: the two competing spectra in (III.1.4) may have different critical frequencies. The common-frequency theorem in Part II is a necessary input for the matching construction, not a restriction on (III.1.5).

## III.2. The frequency endpoint is a finite algebraic object

Write \(q=1-r\), \(e=\ell+U\), \(p=\ell U\), and, for \(t>0\), define

\[
 M(t,h)=\begin{pmatrix}
 r/t&h&q\\
 h&q&T-th\\
 q&T-th&S-tq
 \end{pmatrix},
\tag{III.2.1}
\]

\[
 L(t,h)=\begin{pmatrix}
 eh-q-pr/t&eq-T+(t-p)h\\
 eq-T+(t-p)h&eT-S+(t-p)q-eth
 \end{pmatrix}.
\tag{III.2.2}
\]

The compact-feasibility theorem states that these two matrices are positive semidefinite exactly when there is an admissible spectrum with frequency \(w=t^{-1/2}\) and stiffness \(K=m/t+B h\). Every feasible point has a finite positive-spectrum realization. In particular, the attained stiffness extrema are finite.

For the fixed \(k\), set

\[
 t(w)=w^{-2},\qquad h_k(w)=\frac{k-mw^2}{B},
\]

\[
 \Omega_k^{\circ}=
 \{w>0:M(t(w),h_k(w))\succ0,
             \ L(t(w),h_k(w))\succ0\},
 \qquad \omega_*:=\inf\Omega_k^{\circ}.
\tag{III.2.3}
\]

Section 3 proves that this set is nonempty. Every feasible frequency satisfies

\[
 w_-:=\alpha\sqrt{q/r}\leq w\leq
 w_+:=\beta\sqrt{q/r},
\tag{III.2.4}
\]

so \(0\lt w_-\leq \omega_*\leq w_+\lt \infty\).

The set in (III.2.3) is open and semialgebraic. With \(y=w^2>0\), substitute \(t=1/y\), \(h=(k-my)/B\); multiplying each matrix by \(B y>0\) gives polynomial matrix entries in \(y\). Sylvester's criterion then reduces strict positive definiteness to finitely many strict polynomial inequalities in the single variable \(y\). Thus \(\Omega_k^{\circ}\) is a finite union of open intervals; \(\omega_*\) is the square root of the smallest left endpoint. For rational or real-algebraic input data, it is determined by univariate polynomial root isolation and sign tests. It is not an optimization over an unrepresented infinite-dimensional spectrum.

The endpoint need not itself be strictly feasible. No assertion that it is attained by a positive-density critical spectrum is needed in the proof.

## III.3. Strict feasibility and full-support critical baselines

Let

\[
 x=c+d\cos\theta,\qquad c=(\alpha+\beta)/2,\quad d=(\beta-\alpha)/2,
\]

\[
 d\mu_{\rm ref}=\frac{x^2}{Z}\frac{d\theta}{\pi},
 \quad Z=c^2+d^2/2.
\tag{III.3.1}
\]

This reference probability has full support on the rate interval, and its time pushforward has full support on \([\ell,U]\).

**Lemma 3.1 (a full-support member of the exact moment fiber).** Under (III.1.1), some \(\mu_{\rm full} \in \mathcal C(T,S)\) satisfies \(\mu_{\rm full}\geq \gamma_{\rm full} \mu_{\rm ref}\) with \(\gamma_{\rm full}>0\).

**Proof.** The target first two time moments lie in the interior of the compact interval moment region \(T^2\leq S\leq (\ell+U)T-\ell U\). Subtract a sufficiently small positive multiple of the reference moment vector and renormalize; the residual moments remain in that region. Represent the residual probability and add back the reference component. All equalities are exact. This is also proved in the compact-feasibility note. \(\square\).

**Lemma 3.2 (domination gives strict matrices).** If a spectrum at parameters \((t,h)\) dominates a positive multiple of \(\mu_{\rm ref}\), then both \(M(t,h)\) and \(L(t,h)\) are positive definite.

**Proof.** In time coordinates use \(\,d\nu=\,d\mu/(t+\tau^2)\). The matrix \(M\) is the Gram matrix of \(1,\tau,\tau^2\) under \(\nu\); \(L\) is the Gram matrix of \(1,\tau\) under \((\tau-\ell)(U-\tau)\,d\nu\). A nonzero polynomial of degree at most two cannot vanish on the full interval; a nonzero polynomial of degree at most one cannot vanish throughout its interior. The full-support positive component therefore makes the two quadratic forms strictly positive. \(\square\).

**Lemma 3.3 (strict matrices give domination).** If both matrices at \((t,h)\) are positive definite, that point has a representing spectrum \(\mu_0\geq \gamma \mu_{\rm ref}\) for some \(\gamma>0\), with exactly the prescribed moments, frequency and stiffness.

**Proof.** Form \(d\nu_{\rm ref}=d\mu_{\rm ref}/(t+\tau^2)\). Subtract \(\gamma\) times its first five moments from the target five-moment vector \((r/t,h,q,T-th,S-tq)\). For sufficiently small \(\gamma>0\), the two residual moment matrices remain positive semidefinite. The exact compact-support moment criterion supplies a residual positive measure \(\nu_{\rm res}\). Then

\[
 d\mu_0=(t+\tau^2)d\nu_{\rm res}+\gamma d\mu_{\rm ref}
\]

has exactly the target normalization, time moments and response parameters, and visibly dominates \(\gamma \mu_{\rm ref}\). \(\square\).

**Lemma 3.4 (nonemptiness at every interior prescribed stiffness).** Under (III.1.1) and (III.1.3), \(\Omega_k^{\circ}\) is nonempty.

**Proof.** Choose moment-compatible spectra with stiffness respectively below and above the predetermined \(k\). Mix each with a common sufficiently small amount of \(\mu_{\rm full}\) from Lemma 3.1. The two mixtures still lie on opposite sides of \(k\), by continuity of \(K\). Every spectrum on their joining convex segment has the same time moments and dominates a common positive multiple of \(\mu_{\rm ref}\). The intermediate value theorem supplies a point with stiffness exactly \(k\); Lemma 3.2 gives strict matrices there. \(\square\).

## III.4. Exact Laplace information forces a common weak limit

The moment fiber is weakly compact. The critical frequency and stiffness are continuous on it; the frequency bounds (III.2.4) and uniqueness of the root prove this by a subsequence argument. In particular, the limit need not be a finite spectrum.

**Lemma 4.1 (injectivity on any nontrivial time interval).** If two compactly supported rate measures have identical relaxation curves on \([u_0,L]\) with \(u_0\lt L\), they are equal.

**Proof.** Their Laplace-transform difference is entire in complex time, since the rate support is bounded. Its vanishing on a real interval makes it identically zero. Its derivatives at time zero give equality of all polynomial rate moments. Polynomials are uniformly dense in continuous functions on \([\alpha,\beta]\), so the measures agree. \(\square\).

**Lemma 4.2 (strict crossing frequency localization).** For every \(\delta \in (0,\omega_*)\) there is \(\varepsilon_\delta>0\) such that

\[
 K(\mu)\lt k\lt K(\nu),\qquad
 \|R_\mu-R_\nu\|_{C[u_0,L]}\lt \varepsilon_\delta
\]

imply

\[
 \min\{w(\mu),w(\nu)\}>\omega_*-\delta.
\tag{III.4.1}
\]

The measures may be arbitrary members of the full compact moment fiber.

**Proof.** Suppose otherwise. There are strictly crossing pairs \((\mu_j,\nu_j)\) with observation differences tending to zero and with one frequency at most \(\omega_*-\delta\). By weak compactness, pass to subsequences with \(\mu_j \to  \mu_*\) and \(\nu_j \to  \nu_*\). Equality of the limiting transforms on the observed interval and Lemma 4.1 give \(\mu_*=\nu_*=:\lambda_*\). Continuity and the opposite inequalities give \(K(\lambda_*)=k\). Both endpoint frequencies converge to \(w(\lambda_*)\), so

\[
 w(\lambda_*)\leq\omega_*-\delta.
\tag{III.4.2}
\]

For each \(j\), choose a common \(\eta_j>0\), with \(\eta_j\lt 1/j\), sufficiently small that

\[
 \widetilde\mu_j=(1-\eta_j)\mu_j+\eta_j\mu_{\rm full},\qquad
 \widetilde\nu_j=(1-\eta_j)\nu_j+\eta_j\mu_{\rm full}
\]

still satisfy \(K(\widetilde \mu_j)\lt k\lt K(\widetilde \nu_j)\). This is possible because the two inequalities are strict at \(\eta=0\) and \(K\) is continuous. Along the joining segment choose a spectrum \(\lambda_j\) with \(K(\lambda_j)=k\). It dominates \(\eta_j \gamma_{\rm full} \mu_{\rm ref}\); hence Lemma 3.2 shows \(w(\lambda_j) \in \Omega_k^{\circ}\). Both endpoints of that segment converge weakly to the same \(\lambda_*\), so every point on the segment, including \(\lambda_j\), does as well. Thus

\[
 w(\lambda_j)\longrightarrow w(\lambda_*),\qquad
 w(\lambda_j)\geq\omega_*,
\]

contradicting (III.4.2). \(\square\).

**Necessary quantifier warning.** The hypothesis in Lemma 4.2 is a *strict crossing*. Replacing it with \(K(\mu)\leq k\leq K(\nu)\) would admit identical critical spectra, including potentially isolated or tangential boundary points below \(\omega_*\); the proof would then fail. Every positive-margin pair in (III.1.4) is a strict crossing, so the stated lemma covers exactly what is required. The argument does not assume that an arbitrary critical boundary point is approximable by strictly feasible critical points.

## III.5. The sharp global upper bound on logarithmic difficulty

Fix \(\delta \in (0,\omega_*)\) and put \(w_{\mathrm{lo}}=\omega_*-\delta\). Take any

\[
 1\lt R\lt \exp\kappa(w_{\rm lo}).
\tag{III.5.1}
\]

The ellipse with foci \(\alpha,\beta\) and Bernstein parameter \(R\) avoids the poles \(\pm iw\) of both response kernels for every \(w \in [w_{\mathrm{lo}},w_+]\). Indeed the sum of distances from \(iw\) to the foci is \(\sqrt{\alpha^2+w^2}+\sqrt{\beta^2+w^2}\), so its ellipse parameter is exactly \(\exp \kappa(w)\); (III.1.6) is strictly increasing.

Use the equally spaced time approximation proved in Part II, now only on the frequency interval \([w_{\mathrm{lo}},w_+]\). The constants depend on \(\delta,R\) and the fixed model, but not on the spectra or \(n\). It yields

\[
 |K(\mu)-K(\nu)|
 \leq C_0R^{-n}+C_1(C_2n)^n\varepsilon,
 \qquad n\geq n_0,
\tag{III.5.2}
\]

whenever both critical frequencies lie in that interval, with \(\varepsilon=||R_\mu-R_\nu||\). The root propagation is valid because the derivative of the frequency kernel is uniformly bounded away from zero on this positive compact frequency interval.

For an admissible positive-margin pair with \(\varepsilon\lt \varepsilon_\delta\), Lemma 4.2 puts its two frequencies in that interval. Choose

\[
 n_\rho=\max\left\{n_0,
 \left\lceil\frac{\log(C_0/\rho)}{\log R}\right\rceil\right\}.
\tag{III.5.3}
\]

Its stiffness gap is at least \(2\rho\), so (III.5.2) implies

\[
 \varepsilon\geq
 \frac{\rho}{C_1(C_2n_\rho)^{n_\rho}}.
\tag{III.5.4}
\]

Pairs with \(\varepsilon\geq \varepsilon_\delta\) already have a constant lower bound. Therefore, for every admissible pair and hence its infimum,

\[
 D_k(\rho)\geq
 \min\left\{\varepsilon_\delta,
 \frac{\rho}{C_1(C_2n_\rho)^{n_\rho}}\right\}.
\tag{III.5.5}
\]

For small \(\rho\), the second expression is smaller. Writing \(s=\log(\rho_{\rm ref}/\rho)\) with a fixed reference stiffness, we have \(n_\rho=s/\log R+O(1)\), and hence

\[
 \limsup_{\rho\downarrow0}
 \frac{\log(1/D_k(\rho))}{s\log s}\leq\frac1{\log R}.
\tag{III.5.6}
\]

First let \(R\) increase to \(\exp \kappa(\omega_*-\delta)\) and then let \(\delta\) decrease to zero. Continuity gives

\[
 \limsup_{\rho\downarrow0}
 \frac{\log(1/D_k(\rho))}{s\log s}
 \leq\frac1{\kappa(\omega_*)}.
\tag{III.5.7}
\]

The order of limits matters: for each fixed \(\delta,R\), let \(\rho\) tend to zero first. Constants may deteriorate at the ellipse boundary or as \(\delta\) shrinks; this does not affect (III.5.7). The localization threshold \(\varepsilon_\delta\) is obtained nonquantitatively by compactness, so (III.5.7) is an exact asymptotic theorem, not a claimed explicit finite-rho threshold. The earlier whole-frequency bound remains a fully constructive finite-sample certificate.

## III.6. Matching finite positive spectra and completion of the proof

Fix any \(w \in \Omega_k^{\circ}\). Lemma 3.3 supplies a baseline with exact moments, frequency \(w\), stiffness \(k\), and a positive reference component. Apply the explicit construction from Part II: for every sufficiently small \(\rho\), it gives two finite positive spectra, each with at most \(n+2\) atoms, satisfying

\[
 K(\mu_\pm)=k\pm\rho,
 \qquad w(\mu_-)=w(\mu_+)=w,
\]

\[
 n=\frac{\log(1/\rho)}{\kappa(w)}+O(1),
 \quad
 \|R_{\mu_+}-R_{\mu_-}\|_{C[0,L]}
 \leq2\frac{(L\beta)^{n-2}}{(n-2)!}.
\tag{III.6.1}
\]

These are admissible pairs for the full class (III.1.4), regardless of their shared frequency. Consequently

\[
 \liminf_{\rho\downarrow0}
 \frac{\log(1/D_k(\rho))}{s\log s}\geq\frac1{\kappa(w)}.
\tag{III.6.2}
\]

This holds for every *fixed* strictly feasible \(w\). Take strictly feasible frequencies decreasing to the infimum \(\omega_*\), after taking the \(\rho\) limit in (III.6.2). Since \(\kappa\) is continuous and increasing,

\[
 \liminf_{\rho\downarrow0}
 \frac{\log(1/D_k(\rho))}{s\log s}
 \geq\frac1{\kappa(\omega_*)}.
\tag{III.6.3}
\]

Together (III.5.7) and (III.6.3) prove (III.1.5). Neither attainment of the endpoint nor a lower bound on the reference-component mass uniform as \(w\) approaches the endpoint is needed. Each frequency is fixed before the small-margin limit.

## III.7. Interpretation and exact scope

For deterministic whole-window error \(\varepsilon\), opposite-label spectra can generate the same observed curve if their curve distance is at most \(2\varepsilon\), by taking the midpoint observation. They cannot do so if every such distance is larger than \(2\varepsilon\). Hence the critical error threshold has the same logarithmic leading term as \(D_k(\rho)/2\):

\[
 D_k(\rho)=
 \exp\left[-\left(\kappa(\omega_*)^{-1}+o(1)\right)
 \log(1/\rho)\log\log(1/\rho)\right].
\tag{III.7.1}
\]

Equivalently, the generalized inverse margin scale obeys

\[
 \rho(\varepsilon)=
 \exp\left[-\left(\kappa(\omega_*)+o(1)\right)
 \frac{\log(1/\varepsilon)}{\log\log(1/\varepsilon)}\right],
\tag{III.7.2}
\]

with strict endpoint conventions if an infimum in the finite-spectrum class is not attained. Formula (III.7.2) follows by elementary inversion of \(s \log s\); it is a consequence of the decision theorem, not an additional independent contribution.

The observation interval affects the finite constants and lower-order terms; any fixed nontrivial finite interval has the same leading expression (III.1.5). This statement relies on the window remaining fixed as \(\rho\) tends to zero. A growing observation horizon, a bounded atom-count class, uncertain \(r,B,m\), noisy moment information, boundary moment fibers, and endpoint stiffnesses are separate problems.

The exact coefficient is selected by the smallest frequency in the closure of the **strictly feasible critical slice**, not automatically by the global frequency lower bound and not automatically by every algebraically feasible boundary critical point. The strict-crossing localization proof is what makes that distinction rigorous.

# Part IV. An algebraically certified endpoint and reproducibility

## IV.1. The full-class coefficient in a fixed rational example

Use the fixed parameters from Part I:

\[
\ell=1,\quad U=2,\quad B=1,\quad m=0,\quad T=\frac32,
\quad S=\frac{43}{18},\quad r=\frac{563}{1700},\quad k=\frac{387}{850}.
\]

On the critical slice \(h=k\), the leading principal minors of \(tM,tL\), in order, are

\[
\frac{563}{1700},\quad -\frac{3t(199692t-213377)}{2890000},\quad
-\frac{t^2Q(t)}{17340000},\quad\frac{1185t-1126}{1700},\quad
-\frac{tP(t)}{26010000},
\]

\[
Q(t)=3594456t^2-7341030t+3745639,
\]

\[
P(t)=5391684t^3+3066741t^2-21784359t+13325084.
\]

Exact root counts and rational sign tests give

\[
\{t>0:M(t,k)\succ0,\ L(t,k)\succ0\}=(t_-,t_+),\qquad
t_-=\frac{15105}{14792}-\frac{\sqrt{112910961}}{399384},
\]

where \(t_+\) is the largest real root of \(P\). The three roots of \(P\) lie respectively in

\[
(-2.541326,-2.541325),\quad(0.970999,0.971000),\quad(1.001535,1.001536),
\]

and the two roots of \(Q\) lie in

\[
(0.994554,0.994555),\qquad(1.047765,1.047766).
\]

The finite decimals in these boxes denote exact terminating rationals. The sign conditions select precisely the stated interval. The executable certificate uses exact Sturm root counts and does not decide signs from floating-point eigenvalues.

Therefore \(\omega_*=t_+^{-1/2}\). Rounded decimal values are

\[
\omega_*\approx0.999233353479524934,\qquad
\kappa(\omega_*)\approx2.30501436202370166,
\]

\[
\kappa(\omega_*)^{-1}\approx0.433836776236849039.
\]

The exact expression using the specified algebraic root and \(\operatorname{arcosh}\) is the coefficient in the theorem. The rounded transcendental values are illustrative and are not interval-arithmetic enclosures. This example fixes the loading stiffness once; it is not a sequence with changing \(k\).

## IV.2. Executed checks and their limits

Four programs verify complementary finite consequences of the proofs:

1. `verify_compact_independent.py` checks transformed moment identities, both extremizer families, the three-node Radau reconstruction, rational interior certificates, and 36 deterministic finite spectra using exact arithmetic.
2. `verify_compact.py` separately checks symbolic identities and interior margins. It compares the critical-threshold formula with eigenvalues of the actual finite-state dynamical matrices, including the algebraic massless reduction, in 96 floating-point cases.
3. `verify_observation.py` checks the complex Cauchy coefficient and frequency cancellation using 110 decimal digits, compares sampled observation differences with the analytic factorial bound, and constructs two rational finite positive-spectrum pairs with exact matching moments and frequency.
4. `verify_frequency_endpoint.py` certifies IV.1 using exact polynomial identities, Sturm root counts, and rational root boxes.

The rational finite-pair examples have separately fixed parameters. They diagnose the exact constraints; they do not prove one common-parameter asymptotic sequence. That sequence and its finite-state realization are proved in Parts II and III. Sampled curve maxima are not continuum maxima. No Lean or machine-checked general theorem is supplied by these programs.

## IV.3. Scientific position and referenced methods

The positive-memory friction model, individual-spectrum Hopf condition, and inertial correction are established background; the original references remain in the historical appendix [R1–R5]. Its unrestricted-moment envelope remains valid, but its fast-time construction does not imply the fixed-support decision theorem here.

The static matrix reduction applies compact truncated moment theory [CF] and agrees with the exact Stieltjes value domains of di Dio [N1]. It closes the admissibility and nondegeneracy assumptions of the precision proof. Super-exponential spectral decay of the finite Laplace transform is established in [N2]. That operator result alone does not preserve the positive moment fiber, keep the nonlinear threshold on prescribed opposite sides, or give the full-class coefficient proved here.

Data informativity already asks whether every observation-compatible system has a desired property [N3]. The new theorem evaluates one noisy decision boundary quantitatively; it does not introduce that perspective. Nonparametric worst-case identification, analytic continuation, and approximate Stieltjes reconstruction provide additional relevant comparison settings. Mattei, Milton and Putinar [N5] treat compact positive Markov spectra, moment constraints, and Chebyshev approximation for designed transient inputs. Their response-design problem differs from passive finite-window, fixed-loading stability classification. Grabovsky [N6] studies recovery from noisy frequency-domain Stieltjes values. These works make positivity and transform geometry established ingredients; neither inspected formulation directly gives the nonlinear decision constant proved here. This comparison is restricted to the sources and formulations actually examined and does not certify global priority.

**[N1]** P. J. di Dio, *Weyl Circles for one-dimensional Moment Problems*, arXiv:1506.06589, Section 5, Proposition 5.1 and Theorem 5.2. [Original full text](https://arxiv.org/pdf/1506.06589).

**[N2]** N. Bourguiba and A. Karoui, *Weighted finite Laplace transform operator: spectral analysis and quality of approximation by its eigenfunctions*, Integral Transforms and Special Functions 29(9), 679–698 (2018). DOI [10.1080/10652469.2018.1489804](https://doi.org/10.1080/10652469.2018.1489804); [author preprint](https://arxiv.org/abs/1804.05207).

**[N3]** H. J. van Waarde, J. Eising, H. L. Trentelman and M. K. Camlibel, *Data Informativity: A New Perspective on Data-Driven Analysis and Control*, IEEE Transactions on Automatic Control 65(11), 4753–4768 (2020). DOI [10.1109/TAC.2020.2966717](https://doi.org/10.1109/TAC.2020.2966717); [institutional version of record](https://pure.rug.nl/ws/files/206449403/Data_Informativity_A_New_Perspective_on_Data_Driven_Analysis_and_Control.pdf).

**[N4]** R. R. Lederman and S. Steinerberger, *Lower Bounds for Truncated Fourier and Laplace Transforms*, Integral Equations and Operator Theory 87, 529–543 (2017). DOI [10.1007/s00020-017-2364-z](https://doi.org/10.1007/s00020-017-2364-z); [author preprint](https://arxiv.org/abs/1605.03866). Its Laplace observation domain is half-infinite, unlike this fixed finite window.

**[N5]** O. Mattei, G. W. Milton and M. Putinar, *An extremal problem arising in the dynamics of two-phase materials that directly reveals information about the internal geometry*, Communications on Pure and Applied Mathematics 76(10), 2372–2409 (2023). DOI [10.1002/cpa.22082](https://doi.org/10.1002/cpa.22082); [author preprint](https://arxiv.org/abs/2007.13964). The checked material includes Sections 2, 4, 5 and 7.

**[N6]** Y. Grabovsky, *Reconstructing Stieltjes functions from their approximate values: a search for a needle in a haystack*, SIAM Journal on Applied Mathematics 82(4), 1135–1166 (2022). DOI [10.1137/21M1392279](https://doi.org/10.1137/21M1392279); [author full text](https://sites.temple.edu/yury/files/2023/06/Stieltjes.pdf).

**Access limits.** The earlier Rice–Ruina (1983) and Gu–Rice–Ruina–Tse (1984) references were checked through indexed author text or publisher metadata and abstracts, rather than complete direct full-text retrieval. The later accessible friction papers support the background attribution. The original broad physical mechanism paper of Im et al. (2020) was checked through its institutional record, abstract and indexed author text. No new proof here depends on an uninspected theorem from these sources. Other access-limited literature leads, including early optimal-recovery and relaxation-resolution work, remain a limitation of the novelty search rather than a proof of absence.

## IV.4. Remaining boundaries

The theorem is asymptotic in the positive stability margin. The onset of the endpoint-localized regime is obtained by compactness; the whole-frequency finite-sample bound in Part II is constructive. Neither is a complete floating-point laboratory algorithm without coefficient-error control and calibrated priors. The results assume exact time moments and known constitutive coefficients. Growing observation horizons, a uniform bound on state count, uncertainty in cutoffs or moments, signed state weights, spatial faults, nonlinear rupture, and physical calibration require distinct analyses.

---


# Appendix. Earlier two-moment results and proofs

The appendix reproduces the earlier mathematical results, proofs and references. Administrative status sentences have been removed; its mathematical content is unchanged.

---

# A sharp two-moment boundary for the critical stiffness of positive friction memory

Earlier research draft, 29 November 2026. No claim of external peer review, global priority certification or formal verification is made.

## Abstract

We study an extremal problem within the classical linear stability theory of rate-and-state friction. The direct velocity response and total state weakening are fixed, together with the first two moments of a positive relaxation-time distribution. We determine the exact largest quasistatic critical stiffness over all such distributions. Below a dimensionless dispersion threshold the maximum is attained by two strictly positive relaxation times. At the threshold a finite, unattained supremum remains; above it the supremum is infinite. We also solve the joint optimization with inertia, identify a singular critical boundary, and prove both a delayed-observation obstruction and a finite-window sufficient certificate with explicit tail assumptions. The general friction-memory model and the individual-spectrum stability criterion are classical; the candidate contribution is their exact optimization under moment constraints and the specified consequences for observation.

## 1. Scope and established background

Fix \(0\lt a\lt B\), stiffness \(k>0\), mass \(m\geq0\), and a finite positive spectrum \(\{(p_j,\tau_j)\}_{j=1}^n\), where \(p_j>0\), \(\sum p_j=1\), and \(\tau_j>0\). The linear perturbation equations are
\[
\dot x=v,\qquad \tau_j\dot z_j=v-z_j,\qquad
m\dot v=-kx-av+B\sum_jp_jz_j. \tag{1.1}
\]
For \(m=0\), the final equation algebraically determines \(v\). Here \(a,B\) are coefficients of velocity in the linearized force law, not the dimensionless logarithmic friction coefficients before multiplication by normal stress and division by reference sliding speed.

Eliminating the internal states gives
\[
D(s)=ms^2+as+k-Bs\sum_j\frac{p_j}{1+s\tau_j}. \tag{1.2}
\]
Rice and Ruina [R1] studied general fading-memory friction, and Gu et al. [R2] derived the two-state critical stiffness. We make no novelty claim for (1.1), (1.2), the existence of a critical oscillation, or the fact that inertia raises the critical stiffness. The recent comparison of one- and two-state fits in [R3] explicitly allows their stiffness predictions to differ on other data sets; our theorem does not contradict that paper.

For a positive spectrum there is a unique \(\omega>0\) such that
\[
a=B\sum_j\frac{p_j}{1+\omega^2\tau_j^2}. \tag{1.3}
\]
The critical stiffness is
\[
k_c=m\omega^2+B\sum_j\frac{p_j\omega^2\tau_j}{1+\omega^2\tau_j^2}. \tag{1.4}
\]
For the finite-dimensional linear system, all eigenvalues have strictly negative real part exactly when \(k>k_c\). At \(k=k_c\) there is a simple imaginary pair, and \(k\lt k_c\) has two eigenvalues in the open right half-plane, counted with multiplicity.

For completeness: the right side of (1.3) decreases continuously from \(B\) to zero. Substitution \(s=i\omega\) yields (1.3)–(1.4), so this is the only imaginary-axis crossing for \(k>0\). At that crossing,
\[
\Re D'(i\omega)=2B\sum_j\frac{p_j\omega^2\tau_j^2}{(1+\omega^2\tau_j^2)^2}>0,
\]
hence the roots move left as \(k\) increases. For sufficiently large \(k\), the internal roots approach the stable poles \(-1/\tau_j\); the fast root is \(-k/a+O(1)\) if \(m=0\), and the fast pair is \(\pm i\sqrt{k/m}-a/(2m)+o(1)\) if \(m>0\). Combining repeated times first and retaining any decoupled stable internal modes justifies this count. Continuity of polynomial roots then gives the stated classification.

Only local linear stability of (1.1) is claimed. We do not establish nonlinear earthquake nucleation, spatial fault stability, or an infinite-dimensional semigroup theorem.

## 2. Moment-constrained problem

Let \(\mu\) be any probability measure on \((0,\infty)\) with
\[
T=\mathbb E_\mu\tau>0,\qquad S=\mathbb E_\mu\tau^2\lt \infty.
\]
This larger class is convenient for the analytic inequality. Every sharp construction below has only two atoms and therefore belongs to the finite-state physical model.

Put
\[
r=a/B,\quad q=1-r,\quad \beta=S/T^2\geq1,\quad
\delta=1-\beta q. \tag{2.1}
\]
Rescale \(\tau\) by \(T\); henceforth \(\mathbb E\tau=1\) and \(\mathbb E\tau^2=\beta\). Let
\[
t=(\omega T)^{-2}>0,\qquad
r=\mathbb E\frac{t}{t+\tau^2},\qquad
h=\mathbb E\frac{\tau}{t+\tau^2}. \tag{2.2}
\]
In the quasistatic case \(k_cT/B=h\). Existence and uniqueness of \(t\) follow from dominated convergence and strict monotonicity.

The two moments have an ideal experimental interpretation. For normalized state relaxation
\[
R(u)=\mathbb E e^{-u/\tau},
\]
Tonelli's theorem gives
\[
\int_0^\infty R(u)\,du=T,\qquad
\int_0^\infty uR(u)\,du=S. \tag{2.3}
\]
This is an infinite-time, noise-free identity, not a claim that truncated laboratory observations determine these integrals without tail control.

## 3. Main theorem

**Theorem 3.1 (exact quasistatic envelope).** Fix \(r\in(0,1)\) and \(\beta\geq1\). Over all positive spectra with normalized first two moments \(1,\beta\):

1. If \(\delta>0\),
   \[
   \max h=H(r,\beta):=
   \frac{q(1+\sqrt r)}{1+\sqrt\delta}. \tag{3.1}
   \]
   For \(\beta>1\) a two-point positive spectrum attains the maximum.
2. If \(\delta=0\),
   \[
   \sup h=q(1+\sqrt r), \tag{3.2}
   \]
   and no positive spectrum attains it. Two-point spectra approach it.
3. If \(\delta\lt 0\), \(\sup h=+\infty\), already among two-point spectra.
4. If \(\beta=1\), the only spectrum is the single atom at \(1\), with \(h=q\).

The same suprema hold when the class is restricted to arbitrary finite positive spectra. In dimensional variables multiply the right sides by \(B/T\).

### 3.1. A Gram determinant

Define the finite positive measure
\[
d\nu(\tau)=\frac{d\mu(\tau)}{t+\tau^2}.
\]
Its moments of orders zero through four are
\[
(v_0,v_1,v_2,v_3,v_4)
=(r/t,\ h,\ q,\ 1-th,\ \beta-tq). \tag{3.3}
\]
All are finite: the apparent fourth-order integral is bounded by a second moment of \(\mu\). The Gram matrix of \(1,\tau,\tau^2\) in \(L^2(\nu)\) is positive semidefinite. Its determinant is
\[
\det
\begin{pmatrix}
r/t&h&q\\ h&q&1-th\\ q&1-th&\beta-tq
\end{pmatrix}
=-\frac{r\delta}{t}+2h-(\beta+t)h^2-q^2\geq0. \tag{3.4}
\]
This is a necessary condition; we do not invoke its sufficiency for arbitrary positive-support measures.

### 3.2. Subcritical upper bound

When \(\delta>0\), (3.4) and
\[
th^2+r\delta/t\geq2h\sqrt{r\delta}
\]
give
\[
\beta h^2-2(1-\sqrt{r\delta})h+q^2\leq0. \tag{3.5}
\]
Since \(0\lt \delta\leq r\), its upper root is exactly (3.1).

To prove attainment, put \(D=\sqrt\delta\),
\[
c=\frac{1+D}{q},\qquad d=\frac{D(1+D)}q,
\]
and take the roots \(\tau_-\lt \tau_+\) of
\[
z^2-cz+d=0. \tag{3.6}
\]
For \(\beta>1\), \(c,d>0\) and the polynomial at \(z=1\) equals \(1-\beta\lt 0\); consequently \(0\lt \tau_-\lt 1\lt \tau_+\). Choose
\[
p_-=\frac{\tau_+-1}{\tau_+-\tau_-},\qquad p_+=1-p_-.
\]
Then \(\mathbb E\tau=1\) and \(\mathbb E\tau^2=c-d=\beta\). Set
\[
h=H(r,\beta),\qquad t=\sqrt{r\delta}/h.
\]
These values satisfy
\[
q-ch+dr/t=0,\qquad 1-th-cq+dh=0. \tag{3.7}
\]
For the constructed measure its actual response values \(r',h'\) obey the same equations because (3.6) vanishes on its support. These two linear equations in \(r',h'\) have determinant
\[
(d-t)^2/t+c^2>0.
\]
Hence \(r'=r,h'=h\), establishing attainment. This also proves that the Gram relaxation introduces no gap at the maximizing point.

### 3.3. Critical endpoint

For \(\delta=0\), (3.4) yields
\[
\beta h^2-2h+q^2\leq-th^2\lt 0.
\]
Since \(\beta=1/q\), the upper root is \(q(1+\sqrt r)\), and the inequality is strict.

For the approaching family, let \(0\lt \varepsilon\lt 1\),
\[
\tau_-=\varepsilon,\quad
\tau_+=y_\varepsilon=\frac{\beta-\varepsilon}{1-\varepsilon},\quad
p_\varepsilon=\frac{\beta-1}{\beta-2\varepsilon+\varepsilon^2}. \tag{3.8}
\]
Put mass \(p_\varepsilon\) at \(\varepsilon\) and the rest at \(y_\varepsilon\). Both moments are exactly \(1,\beta\).

Writing \(z=\omega^2\) in normalized units, the frequency equation becomes
\[
r\varepsilon^2y_\varepsilon^2z^2+
\bigl[r(\varepsilon^2+y_\varepsilon^2)
-p_\varepsilon y_\varepsilon^2-(1-p_\varepsilon)\varepsilon^2\bigr]z-q=0. \tag{3.9}
\]
At \(\beta=1/q\), the unique positive root satisfies
\[
\varepsilon z\longrightarrow C=q(1+1/\sqrt r). \tag{3.10}
\]
Indeed \(p_\varepsilon=r+2rq\varepsilon+O(\varepsilon^2)\) and \(y_\varepsilon=1/q+O(\varepsilon)\); substituting \(z=C/\varepsilon\) into (3.9) gives
\[
rC^2-2rqC-q^3=0
\]
after multiplying by a positive constant. Its positive root is (3.10), and the explicit quadratic formula gives convergence. For the remainder estimate used later, set \(w_\varepsilon=\varepsilon z_\varepsilon\) in (3.9). Its coefficients extend smoothly to \(\varepsilon=0\), because \((r-p_\varepsilon)/\varepsilon\) has a smooth extension. Multiplying by \(q^2\) gives the limiting polynomial \(rw^2-2rqw-q^3\), whose derivative at \(C\) is \(2rC-2rq=2q\sqrt r>0\). The positive root is therefore a smooth function near zero, so \(w_\varepsilon=C+O(\varepsilon)\) and \(z_\varepsilon=C/\varepsilon+O(1)\). Finally,
\[
h_\varepsilon
=\frac{p_\varepsilon z\varepsilon}{1+z\varepsilon^2}
+\frac{(1-p_\varepsilon)zy_\varepsilon}{1+zy_\varepsilon^2}
\longrightarrow rC+q^2=q(1+\sqrt r).
\]

### 3.4. Supercritical endpoint

When \(\beta>1/q\), the same family has \(p_\varepsilon\to p_0=1-1/\beta>r\). Equation (3.9) or direct monotonicity gives
\[
\varepsilon^2 z\longrightarrow p_0/r-1>0,\qquad
\varepsilon h_\varepsilon\longrightarrow p_0-r>0. \tag{3.11}
\]
To justify the scaling, the frequency equation implies \(z\varepsilon^2\geq p_\varepsilon/r-1\), so \(z\to\infty\); the slow-state term then vanishes and fixes the stated limit. Thus \(h_\varepsilon\to\infty\).

## 4. Interpretation and limits

The coefficient of variation satisfies \(\beta=1+\mathrm{CV}^2\). A finite quasistatic robust stiffness bound exists exactly when
\[
\mathrm{CV}^2\leq\frac{r}{1-r}. \tag{4.1}
\]
At equality the worst value is a finite supremum approached by arbitrarily fast states. Above it, keeping the direct effect, total weakening, mean memory time, and variance fixed does not give any finite universal stiffness certificate.

For \(\delta>0\), choosing \(k>(B/T)H\) guarantees strict linear stability for every admissible finite spectrum; a smaller \(k\) fails for some spectrum. At the critical endpoint, \(k=(B/T)H\) also stabilizes each individual admissible finite spectrum because the supremum is unattained. This pointwise statement does not supply a uniform spectral decay margin.

For example, \(r=1/4\) gives the threshold \(\beta=4/3\), with critical supremum \(9/8\). The monodisperse value is \(3/4\). For any fixed \(\beta>4/3\), critical stiffness can instead diverge.

We do not infer the positive-weight model from all friction data. Mixed strengthening and weakening state coefficients are excluded. Nor is a moment-matched single state the same operation as fitting an entire relaxation curve. Global nonlinear stability, spatial elasticity, radiation damping, changing normal stress, and measurements with unknown tails require separate analysis.

## 5. The exact joint envelope with inertia

This section is the substantive secondary development. The additive inertial term in the individual-spectrum formula (1.4) is classical [R5]; optimizing both contributions over the same moment-constrained spectrum is the question here.

Set
\[
\gamma=\frac{m}{BT},\qquad X=(\omega T)^2=1/t,\qquad
K=\frac{k_cT}{B}=h+\gamma X. \tag{5.1}
\]
The symbol \(X\) is a dimensionless squared frequency, distinct from displacement \(x\) in (1.1).

### 5.1. Maximum critical frequency

Cauchy–Schwarz gives
\[
1=(\mathbb E\tau)^2
\leq\mathbb E\frac{\tau^2}{t+\tau^2}\ \mathbb E(t+\tau^2)
=q(t+\beta).
\]
Thus, when \(\delta>0\),
\[
X\leq q/\delta. \tag{5.2}
\]
Equality is attained by the mean-one measure on the positive roots of
\[
z^2-z/q+\delta/q=0.
\]
For \(\beta>1\) the roots straddle one, and its response is \(h=q\). The equality follows from the pointwise relation \(z/(t+z^2)=q\). The maximum-frequency spectrum generally differs from the maximum-\(h\) spectrum.

### 5.2. Joint optimum

**Theorem 5.1 (joint sharp envelope).** Let \(\beta>1\), \(\delta>0\), and \(\gamma\geq0\). Define
\[
C(y)=2-y-\frac{r\delta}{y},\qquad
h(y)=\frac{C(y)+\sqrt{C(y)^2-4\beta q^2}}{2\beta},
\quad \delta\leq y\leq\sqrt{r\delta}. \tag{5.3}
\]
Then
\[
K_*(r,\beta,\gamma)
=\max_{\delta\leq y\leq\sqrt{r\delta}}
h(y)\left(1+\frac{\gamma}{y}\right) \tag{5.4}
\]
is the exact largest value of \(k_cT/B\), and a positive two-state spectrum attains it. When \(\gamma=0\), the maximizing point is \(y=\sqrt{r\delta}\). For \(\gamma>0\), it is the unique solution in the open interval of
\[
\gamma=\frac{r\delta-y^2}{2(\beta h(y)+y-1)}. \tag{5.5}
\]
The maximizing measure is unique, up to permutation or splitting an atom into identical times.

**Proof: an upper bound.** Equation (3.4) is
\[
G(X,h):=r\delta X+\beta h^2+\frac{h^2}{X}-2h+q^2\leq0. \tag{5.6}
\]
The set defined by (5.6), \(X>0\), is compact and contained in \(h>0\). Indeed, minimizing the quadratic over \(h\) bounds its projection by
\[
q/(\beta r)\leq X\leq q/\delta.
\]
The positive quadratic term also bounds \(h\). For \(\beta>1\), the two endpoints of this interval differ, so the sublevel set has nonempty interior.

On \(X,h>0\), the Hessian of \(G\) has positive leading entry and determinant
\[
\det\nabla^2G=4\beta h^2/X^3>0.
\]
The set is therefore strictly convex. Every nonzero linear functional has a unique maximizer, on its boundary. We have used a relaxation here: we have not asserted that every point of the set is represented by a positive spectrum.

Maximize \(h+\gamma X\). The known feasible point \((q/\delta,q)\) implies that a maximizer cannot have \(h\lt q\). The Lagrange multiplier equations are
\[
\gamma=\lambda(r\delta-y^2),\qquad
1=2\lambda(\beta h+y-1),\qquad y=h/X,\quad\lambda>0. \tag{5.7}
\]
Consequently \(y\leq\sqrt{r\delta}\lt r\). The boundary equation becomes
\[
\beta h^2-C(y)h+q^2=0. \tag{5.8}
\]
The derivative of its left side with respect to \(h\) is positive at a supporting point: it is the second equation's positive factor plus \(r\delta/y-y\). Thus \(h\) is the upper root in (5.3).

To see \(y\geq\delta\), evaluate (5.8)'s polynomial at \(h=q\):
\[
P_y(q)=\frac qy(y-r)(y-\delta).
\]
If \(y\lt \delta\), this is positive and
\[
P_y'(q)=y+r\delta/y-2\delta>0.
\]
Hence \(q\) lies to the right of the upper root, contradicting \(h\geq q\). This proves that every relevant relaxed supporting point lies on (5.3).

**Proof: unique scalar inverse.** At \(y=\delta\), \(h=q\), and at \(y=\sqrt{r\delta}\), \(h=H(r,\beta)\). On the open interval, \(C'(y)=r\delta/y^2-1>0\), so \(h(y)\) is strictly increasing. The expression \(\beta h(y)+y-1\) starts at zero and increases strictly. Therefore the right side of (5.5) is continuous and strictly decreasing from \(+\infty\) to zero: its numerator decreases strictly and its positive denominator increases strictly. This proves the asserted unique solution. A finite positive \(\gamma\) cannot maximize at \(y=\delta\), where the second equation of (5.7) would fail; the other endpoint corresponds to \(\gamma=0\).

**Proof: positive two-state realization.** For a point of (5.3), put
\[
d=\frac{y(\beta h-q)}{h(r-y)},\qquad c=\beta+d,\qquad t=y/h. \tag{5.9}
\]
Here \(d>0\), \(c>0\), and \(1-c+d=1-\beta\lt 0\). Thus the roots of \(z^2-cz+d\) are strictly positive and straddle one. Giving them the mean-one weights from Section 3 supplies the required moments.

The first identity in (3.7) follows immediately from (5.9). For the second, substitution reduces it to (5.8). The invertible two-equation argument after (3.7) therefore proves that the actual response is exactly \(r,h\). Every supporting point is genuinely feasible, closing the relaxation gap.

Finally, at an optimum (5.6) is an equality. Write \(M\) for the Gram matrix. The first two components of \(M(d,-c,1)^{\mathsf T}\) vanish by (3.7). Since \(c-d=\beta\), its third component is \(-t(q-ch+dr/t)\), which also vanishes. Thus \(z^2-cz+d\) is a null polynomial, so
\[
\int\frac{(\tau^2-c\tau+d)^2}{t+\tau^2}\,d\mu(\tau)=0.
\]
Every maximizing measure is supported on those two roots. The mean determines its weights uniquely. This proves uniqueness. \(\square\)

The same null-polynomial argument establishes uniqueness of the massless maximizing measure in Theorem 3.1 when \(\beta>1,\delta>0\).

### 5.3. Other regimes and the singular boundary

If \(\beta=1\), the only spectrum is \(\delta_1\), and
\[
K_*=q+\gamma q/r. \tag{5.10}
\]
If \(\delta\lt 0\), the supremum is infinite for every \(\gamma\geq0\). If \(\delta=0\), it is finite only at \(\gamma=0\). For every \(\gamma>0\), (3.10) gives
\[
K_\varepsilon=\gamma\,\frac{q(1+1/\sqrt r)}{\varepsilon}+O(1)
\longrightarrow\infty. \tag{5.11}
\]
These are sequences of finite positive-time systems, each with a finite threshold. No individual system is assigned infinite stiffness.

For \(\delta>0\),
\[
\gamma q/\delta+q
\leq K_*
\leq\gamma q/\delta+H(r,\beta). \tag{5.12}
\]
The upper inequality combines separate bounds and is generally not sharp; the sharp answer is (5.4). At fixed \(r\in(0,1)\) and fixed \(\gamma>0\), as \(\delta\downarrow0\),
\[
K_*=\gamma q/\delta+O(1).
\]
Thus taking a worst case over moment-compatible spectra does not commute with neglecting an arbitrarily small inertia at the critical dispersion boundary.

In terms of \(\mathrm{CV}^2=\beta-1\), a finite robust bound exists precisely for
\[
\mathrm{CV}^2\leq r/q\quad(m=0),\qquad
\mathrm{CV}^2\lt r/q\quad(m>0). \tag{5.13}
\]
Below the boundary the maximum is attained, so all finite spectra are strictly stable exactly for \(k>(B/T)K_*\). At the massless critical boundary equality with the supremum suffices for each individual spectrum, as explained in Section 4. None of these assertions claims a decay rate uniform over all spectra.

## 6. Delayed observations and a finite-window certificate

The previous section optimizes a constitutive class. We now connect it to explicitly defined observation information, keeping the assumptions visible.

### 6.1. Failure of uniform estimation after a positive dead time

**Theorem 6.1 (same moments, close observed curves, unbounded threshold ratio).** Fix \(r\in(0,1)\), \(\beta>1\), \(T=B=1\), and \(\gamma\geq0\). Suppose either \(\delta\lt 0\), or \(\delta=0\) and \(\gamma>0\). For every observation dead time \(u_0>0\), tolerance \(\eta>0\), and ratio \(Q>1\), there exist two positive two-state spectra \(\mu_1,\mu_2\), each with exactly the same first two moments \(1,\beta\), such that
\[
\sup_{u\geq u_0}|R_{\mu_1}(u)-R_{\mu_2}(u)|\lt \eta,\qquad
k_c(\mu_2)/k_c(\mu_1)>Q. \tag{6.1}
\]
The direct response \(a\), total weakening \(B\), and inertia are also identical. Thus any finite window contained in \([u_0,\infty)\) has the same obstruction.

**Proof.** Use the spectra (3.8). As \(\varepsilon\downarrow0\), \(p_\varepsilon\to p_0=1-1/\beta\), \(y_\varepsilon\to\beta\), with errors \(O(\varepsilon)\). Their relaxation curves obey
\[
R_\varepsilon(u)=p_\varepsilon e^{-u/\varepsilon}
 +(1-p_\varepsilon)e^{-u/y_\varepsilon}.
\]
They converge uniformly on \([u_0,\infty)\) to
\[
R_0(u)=\beta^{-1}e^{-u/\beta}. \tag{6.2}
\]
Indeed the fast term is bounded by \(e^{-u_0/\varepsilon}\), and the slow-term error is \(O(\varepsilon)\), uniformly for \(u\geq0\), because
\[
\sup_{u\geq0}\left|\frac{\partial}{\partial y}e^{-u/y}\right|
=1/(ey)
\]
and \(y_\varepsilon\) stays in a compact positive interval.

Take \(\mu_1=\mu_\varepsilon\), \(\mu_2=\mu_{\varepsilon^2}\). If \(\delta\lt 0\), put \(A=p_0-r=-\delta/\beta>0\). Equation (3.11) gives
\[
h_\varepsilon\sim A/\varepsilon,\qquad
X_\varepsilon\sim A/(r\varepsilon^2).
\]
The threshold ratio therefore diverges as \(1/\varepsilon\) when \(\gamma=0\), and as \(1/\varepsilon^2\) when \(\gamma>0\). On the critical boundary with \(\gamma>0\), (5.11) gives ratio asymptotic to \(1/\varepsilon\). Taking \(\varepsilon\) small proves (6.1). \(\square\)

This is a uniform instability of inference over an unrestricted fast-state class. It does not assert that two analytic curves are exactly equal, or that an individual finite spectrum is unidentifiable from exact continuous data. The limiting curve loses the fast mass at \(u=0\), where every \(R_\varepsilon(0)=1\). The limit is not an admissible all-positive-time spectrum with the same normalization at zero. A common stiffness strictly between the two constructed thresholds produces stable versus unstable finite systems, but that intermediate stiffness is chosen with the pair, not fixed beforehand at an arbitrary value.

### 6.2. Restoring a usable certificate with explicit additional information

**Proposition 6.2 (finite-window sufficient certificate).** Let \(L>0\), \(e_0\geq0\), and \(0\lt U\lt \infty\). Suppose the physical relaxation times satisfy \(0\lt \tau\leq U\), the coefficients \(a,B,m\) are known, and an observed curve \(\widetilde R\) on \([0,L]\) satisfies the deterministic error guarantee
\[
|\widetilde R(u)-R(u)|\leq e_0.
\]
Assume the observed integrals exist. Define
\[
A_0=\int_0^L\widetilde R(u)\,du,\qquad
A_1=\int_0^Lu\widetilde R(u)\,du,
\]
\[
T_-=\max(0,A_0-e_0L),\qquad
S_+=A_1+\frac{e_0L^2}{2}
  +U(L+U)e^{-L/U}. \tag{6.3}
\]
If \(T_->0\), set
\[
\beta_+=S_+/T_-^2,\qquad \delta_+=1-q\beta_+.
\]
For compatible data \(\beta_+\geq1\). If \(\delta_+>0\), every compatible finite positive spectrum satisfies
\[
k_c\leq \frac B{T_-}H(r,\beta_+)
       +\frac{mq}{T_-^2\delta_+}. \tag{6.4}
\]
For \(m=0\), the first term remains a valid bound at \(\delta_+=0\).

**Proof.** The missing tails are
\[
\int_L^\infty R(u)\,du=\mathbb E[\tau e^{-L/\tau}]
\leq Ue^{-L/U},
\]
\[
\int_L^\infty uR(u)\,du
=\mathbb E[\tau(L+\tau)e^{-L/\tau}]
\leq U(L+U)e^{-L/U}. \tag{6.5}
\]
The functions of \(\tau\) used here are increasing. Integrating the observation error proves \(T\geq T_-\) and \(S\leq S_+\), hence \(\beta\leq\beta_+\) and \(\delta\geq\delta_+\). On its finite branch, \(H(r,\beta)\) increases with \(\beta\). Apply Theorem 3.1 and (5.2), restoring dimensional units. \(\square\)

This is a sufficient data certificate, not an exact solution of the full noisy-data inverse problem. The assumption of a known upper relaxation time supplies tail information that the measured finite window alone cannot supply. Observation from \(u=0\), calibration of \(a,B\), and the stated uniform error guarantee also have to be justified independently for a real experiment.

A different regularization controls the fast end. If a known lower time \(\tau_{\min}>0\) is imposed, then
\[
\omega^2\leq\frac{q}{r\tau_{\min}^2},\qquad
k_{c,\mathrm{qs}}\leq\frac{Bq}{\tau_{\min}},\qquad
k_c\leq\frac{Bq}{\tau_{\min}}+
       \frac{mq}{r\tau_{\min}^2}. \tag{6.6}
\]
The first follows from \(r\leq1/(1+\omega^2\tau_{\min}^2)\); the second from \(k_{c,\mathrm{qs}}/B=\mathbb E[(\omega^2\tau^2/(1+\omega^2\tau^2))/\tau]\leq q/\tau_{\min}\) in physical units. No sharpness claim under the additional two-moment constraints is made for (6.4) or (6.6).

## 7. Reproducibility, novelty, and remaining scientific scope

The development began with the massless theorem in the unchanged v1 manuscript. The secondary development adds the joint inertial extremum and its unique positive two-state realization, the singular critical boundary, a quantitative delayed-observation obstruction, and an explicit sufficient finite-window certificate. None is obtained merely by rewriting the old two-state stiffness formula with different letters.

The mathematical methods themselves are established: positive Gram matrices, finite moment optimization, and two-node extremal measures have extensive precedent; [R6] is one original contribution to the moment-optimization framework. We claim no invention of these tools. The bounded novelty question is whether the exact friction-memory envelope and its stated observational consequences have appeared before. No exact predecessor was identified in the sources checked, but unexamined equivalent formulations remain a limitation.

The connection to [R3] is methodological: finite-state fitting and model selection do not by themselves certify a worst case over all positive spectra. Its specific data conclusion is not disputed. The comparison with [R4] concerns the importance of constitutive uncertainty in slow-slip studies. Our results do not reproduce that paper's mechanism-level or geodetic conclusions. Inertia-dependent critical thresholds are also established before this work [R5].

Numerical diagnostics, including fixed-seed random spectra, exact extremizer substitution, and boundary sequences, are provided with source code and honest execution records. They are not Lean proofs. No theorem is declared formally verified.

For standard logarithmic rate-and-state coefficients \(a_{\mathrm{RSF}},b_j\), at reference speed \(V_0\) and fixed effective normal stress \(\sigma\), the correspondence is \(a=\sigma a_{\mathrm{RSF}}/V_0\), \(B=\sigma\sum_jb_j/V_0\), \(\tau_j=D_{cj}/V_0\), assuming every \(b_j>0\). The results exclude signed state mixtures and changing normal stress. A spatially extended fault, radiation impedance, nonlinear rupture, or an experimentally established confidence region is not analyzed here. An actual rock-sample reanalysis is not claimed.


## References

[R1] J. R. Rice and A. L. Ruina, Stability of Steady Frictional Slipping, Journal of Applied Mechanics 50(2), 343–349 (1983). DOI: https://doi.org/10.1115/1.3167042 . Author PDF indexed at https://esag.harvard.edu/rice/105_RiceRuina_StabFrictSlip_JAM83.pdf ; direct retrieval failed during this run, so only indexed author-text excerpts were checked.

[R2] J.-C. Gu, J. R. Rice, A. L. Ruina and S. T. Tse, Slip motion and stability of a single degree of freedom elastic system with rate and state dependent friction, Journal of the Mechanics and Physics of Solids 32(3), 167–196 (1984). DOI: https://doi.org/10.1016/0022-5096(84)90007-3 . Publisher metadata and abstract checked; detailed formula attribution also checked through the explicit citation and formula in [R3].

[R3] M. J. Ikari and A. Roesner, On the Application of 1 Versus 2 State Variable Rate-and-State Friction Laws: An Example From the Nankai Trough Megasplay Fault Zone, Geophysical Research Letters 53(8), e2026GL121839 (2026). DOI: https://doi.org/10.1029/2026GL121839 . Publisher HTML full text checked, especially Eqs. (5)–(11) and Section 4.

[R4] K. Im, D. Saffer, C. Marone and J.-P. Avouac, Slip-rate-dependent friction as a universal mechanism for slow slip events, Nature Geoscience 13, 705–710 (2020). DOI: https://doi.org/10.1038/s41561-020-0627-9 . Publisher metadata and abstract checked. This is a field-level comparison concerning velocity-dependent constitutive parameters, not a theorem on the present moment-constrained class.

[R5] K. Im, C. Marone and D. Elsworth, The transition from steady frictional sliding to inertia-dominated instability with rate and state friction, Journal of the Mechanics and Physics of Solids 122, 116–125 (2019; online September 2018). DOI: https://doi.org/10.1016/j.jmps.2018.08.026 . Author-hosted PDF full text checked, especially Section 2.3. https://personal.ems.psu.edu/~fkd/publications/journals/2019_j_jmps_stability_inertia_kj.pdf

[R6] D. Bertsimas and I. Popescu, Optimal Inequalities in Probability Theory: A Convex Optimization Approach, SIAM Journal on Optimization 15(3), 780–804 (2005). DOI: https://doi.org/10.1137/S1052623401399903 . Author-hosted PDF retrieved; introduction and moment-optimization scope checked. This is a methodological antecedent, not a proof of the present physical extremum.
