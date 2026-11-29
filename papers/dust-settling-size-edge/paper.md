---
title: "Distribution uncertainty in polydisperse dust settling"
subtitle: "Sharp growth frontiers under exact finite measurements"
date: "29 November 2026"
---

## Abstract

For the complete finite-sound-speed continuum dust-settling equations, we determine how accurately a size distribution must be known to control the fastest linear growth. We retain the physical parameter slice and all-horizontal-wavenumber optimization of the preceding size-edge study. Let a finite, fixed collection of continuous measurements include normalization and the two equilibrium drag integrals, and let all measurements agree exactly with the uniform reference distribution. For every fixed finite p at least one, the supremum of growth over distributions within \(L^p\) distance \(\epsilon\) is bounded above and below by constant multiples of \(\mu\) log(1/\(\mu\)) plus (\(\mu\) \(\epsilon\))^(p/(p+1)), uniformly in both sufficiently small parameters. The lower bound is attained in order by actual growing modes of individual smooth, bounded densities; the maximizing density may depend on loading. Thus finitely many exact moments and even exact equilibrium data do not make the fixed-distribution asymptotic uniform. We separately construct fixed, moment-matched densities arbitrarily close in total variation whose integrable upper-edge singularities give any growth exponent between one-half and one. A complete-response finite-part equation improves the original hard-edge frequency approximation to absolute error O(\(\mu\)^2 log^2(1/\(\mu\))). A separate general-parameter result proves that an interior stationary size resonance is dissipative at its leading singular order, and gives an \(O(\mu)\) upper bound for sufficiently smooth tapered densities. These are results for the specified inviscid linear model; they do not predict nonlinear clumping or account for dust diffusion.

## Notation and proof guide

The main theorem uses one fixed physical geometry. The general-parameter bounds in Supplement S and the incompressible joint limit in Appendix A are separate statements with their own hypotheses. Familiarity with finite-dimensional spectral theory, Lebesgue integration and elementary complex analysis is sufficient to follow the argument.

| Symbol | Meaning |
|---|---|
| $\mu$, $L=\log(1/\mu)$ | Dust loading and its logarithmic scale |
| $\rho$, $\rho_0$ | Mass-weighted stopping-time probability density and uniform reference |
| $x$, $m$, $K$ | Horizontal, fixed vertical and total wavenumbers |
| $\lambda$, $\gamma=\operatorname{Im}\lambda$ | Gas-advection-shifted frequency and growth |
| $p$, $\epsilon$ | Fixed density-error norm exponent and error radius |
| $\Gamma_\rho$, $G_p$ | Full-spectrum growth supremum for a density and its uncertainty class |
| $h$, $\omega_+$ | Positive low and high gas-wave frequencies |

The upper bound first localizes every potentially large growing root by a mass-only matrix estimate; it then uses regular phase coordinates and Hölder's inequality. The lower bound preserves the measurements by a finite collection of smooth correction functions, builds a narrow but genuine density, and locates a root of the full determinant by a Schur complement and Rouché's theorem. The two estimates meet at the error scale in (3.6). A fixed smooth density and a sequence of increasingly concentrated densities have different quantifiers; this distinction is part of the theorem.

For the original reference density, Sections 6.1 and 7 recover its hard-edge branch and improve its frequency approximation by a convergent finite-part integral. Supplement S retains the complex sign of an interior stationary resonance, because its absolute size alone would give a false interpretation of growth. Appendix A preserves a different limiting model and must be read with its own parameter path.

# 1. Question and contribution

Continuous size spectra change the resonant feedback between dust advection and gas waves. The underlying resonant-drag mechanism, the continuum integral formulation, and the survival of growth near a largest-grain edge belong to prior work [1–9]. The previous version of this project proved a fixed-distribution, fixed-parameter result: with uniform stopping-time density on [0.03,0.17], sound and settling parameters c=Z=\(\sqrt{1000}\), and vertical wavenumber m=100, the largest positive normal-mode growth over every horizontal wavenumber is of order \(\mu\) log(1/\(\mu\)). That conclusion and its exact physical scope are retained here.

The new main question is an information requirement for that prediction. Suppose finitely many measurements of the size distribution are known exactly, even including all data needed for the loaded equilibrium. How does a small distribution error change the worst possible growth? A local integral exponent by itself does not answer this question: one must keep the measurements, positivity, normalization, full gas-density feedback, every horizontal wavenumber, and every upper-half-plane root under control. Theorem 3.1 gives matching bounds with all these constraints. Its lower bound uses smooth finite densities, rather than treating a \(\delta\) mass as an admissible continuum density.

The elementary singular-integral balances used here are not claimed as new general mathematics. Related nonanalytic continuum-coupling scales and structural sensitivity of continuous spectra occur in the literature discussed in the source comparison. The proposed increment is the sharp, measurement-constrained, two-parameter growth frontier for the original settling equations, together with the distinction between fixed densities and a worst-case class. The finite-part and stationary-resonance results give additional quantitative and sign information in the same model.

Throughout, an assertion about a supremum over densities permits a different density at each loading. It is never presented as the asymptotic of one fixed smooth density. Neither the asymptotic constants nor the sufficiently-small-loading threshold are asserted to be uniform over the number or conditioning of the prescribed measurements.

# 2. The complete linear model

## 2.1 Reference parameters and admissible densities

Use orbital-frequency units and the length and velocity units of the source equations [4]. Let

$$b=3/100,\quad a=17/100,\quad I=[b,a],\quad \rho_0=1/(a-b)=50/7,
\qquad c=Z=\sqrt{1000},\quad m=100. \tag{2.1}$$

A density is a nonnegative Lebesgue-integrable real function on I with integral one. Its dust mass density relative to gas is \(\mu\) times \(\rho\). Put

$$J_0(\mu,\rho)=\mu\int_I\frac{\rho(s)}{1+s^2}\,ds,
\quad J_1(\mu,\rho)=\mu\int_I\frac{s\rho(s)}{1+s^2}\,ds,
\quad U=1+J_0,\quad V=J_1,\quad D=U^2+V^2. \tag{2.2}$$

The exact relative drift is

$$w_x=-\frac{2s(U+sV)}{D(1+s^2)},\qquad
w_y=\frac{s(Us-V)}{D(1+s^2)},\qquad w_z=Zs. \tag{2.3}$$

Let x be a nonnegative horizontal wavenumber, k=(x,0,m)^T, K=(x^2+m^2)^(1/2), and \(d_\mu\)(s,x)=k^T w(s). Frequencies are shifted by the real equilibrium gas advection: \(\lambda\)=\(\omega\)-x v_(g,x)^(0). The convention is exp(i k dot X-i \(\omega\) t), so positive \(\operatorname{Im}\lambda\) is growth. The exact equilibrium, rather than its zero-loading approximation, is used in all root statements.

## 2.2 Four-state determinant and exact reconstruction

Set y=(r,v_x,v_y,\(v_z\))^T, where r is the gas density perturbation divided by the equilibrium gas density. Define

$$C_d=\begin{pmatrix}0&2i&0\\-i/2&0&0\\0&0&0\end{pmatrix},\quad
B_s(z)=\frac{i}{s}\big((z+i/s)I_3-C_d\big)^{-1},\quad
R_s=[-w(s),I_3],\quad V_g=[0,I_3]. \tag{2.4}$$

The dust amplitudes are exactly

$$\widehat u=B_s(z)(v-rw),\qquad
\widehat\sigma/\sigma^{(0)}=k^TB_s(z)(v-rw)/z,
\qquad z=\lambda-d_\mu(s,x). \tag{2.5}$$

In particular the gas-density forcing -rw is retained. Let

$$H(x)=\begin{pmatrix}0&x&0&m\\c^2x&0&2i&0\\0&-i/2&0&0\\c^2m&0&0&0\end{pmatrix}, \tag{2.6}$$

$$\mathcal M_{\mu,\rho}(\lambda,x)=i\mu\int_I\frac{\rho(s)}s
\begin{pmatrix}0_{1\times4}\\(I_3+w k^T/z)B_s(z)R_s-V_g\end{pmatrix}ds,\quad
F_{\mu,\rho}(\lambda,x)=\det(H+\mathcal M_{\mu,\rho}-\lambda I_4). \tag{2.7}$$

These equations are the original source linearization [4, arXiv v1, equations (22)–(26)] after elimination. In the open upper half-plane all eliminations are legitimate: the dust momentum poles are -i/s and plus or minus 1-i/s, while z has positive imaginary part. Local domination by an integrable multiple of \(\rho\) makes every matrix entry holomorphic. A nonzero null vector reconstructs all dust amplitudes by (2.5), giving an actual normal mode. Conversely every growing normal mode produces a determinant zero. No division by the gas frequency is made, and no root is manufactured by multiplication through a dust pole.

Define

$$\Gamma_\rho(\mu)=\sup\big(\{\operatorname{Im}\lambda:x\ge0,\ \operatorname{Im}\lambda>0,
\ F_{\mu,\rho}(\lambda,x)=0\}\cup\{0\}\big). \tag{2.8}$$

This definition does not require that a maximizing wavenumber exist.

## 2.3 Gas spectrum and a useful mass bound

The transformation T=diag(c,1,2,1) makes H Hermitian. Its eigenvalues are plus or minus h(x) and plus or minus omega_+(x), where

$$A=1+c^2K^2,\quad
h^2=\frac{2c^2m^2}{A+\sqrt{A^2-4c^2m^2}},\quad
\omega_+^2=A-h^2. \tag{2.9}$$

For x>0, 0< h< m/K and omega_+>cK. Hermitian similarity of C_d also gives ||\(B_s\)(z)||\(\le\)2 for \(\operatorname{Im}z\)\(\ge\)0. If N=T M T^(-1), every growing determinant zero satisfies

$$\operatorname{dist}(\lambda,\operatorname{spec}H)\le\|N\|,
\qquad \gamma:=\operatorname{Im}\lambda\le\|N\|. \tag{2.10}$$

Indeed, a strict reverse first inequality would make I+(THT^(-1)-\(\lambda\) I)^(-1)N invertible by a Neumann series. The second follows because the gas spectrum is real.

All probability densities on I have 0\(\le\)\(J_0\)\(\le\)\(\mu\) and |\(J_1\)|\(\le\)a \(\mu\). Thus the drift and its fixed-order s derivatives are uniformly bounded and approach their zero-loading values uniformly over these densities. From |z|\(\ge\)\(\gamma\) and (2.7),

$$\|N\|\le C\mu(1+K/\gamma). \tag{2.11}$$

Here and in the proof below, constants are independent of the density whenever only its mass is used. On a bounded x interval, a root with \(\gamma\)\(\ge\)\(\mu\) L, L=log(1/\(\mu\)), lies within O(\(\mu\)+1/L) of the gas spectrum. For unbounded x bounded away from zero, its distance divided by x is O(\(\mu\)/x+1/L). This deliberately coarse bound is sufficient for localization; a square-root sublevel estimate is not needed for the main uncertainty theorem.

# 3. Sharp measurement-constrained uncertainty frontier

Fix any finite collection of real continuous functions f_1,...,f_n on I whose linear span contains

$$1,\qquad (1+s^2)^{-1},\qquad s(1+s^2)^{-1}. \tag{3.1}$$

The collection is fixed independently of \(\mu\) and \(\epsilon\). It can contain any finite set of ordinary moments and other continuous measurements. Exact matching of the last two functions makes the entire loaded drift (2.3) identical to that of \(\rho_{0}\), for every \(\mu\); matching only ordinary moments would not imply this.

For 1\(\le\)p< infinity define

$$\mathcal C_p(\epsilon)=\{\rho\ge0:\ \int_I f_j\rho=\int_I f_j\rho_0\ (1\le j\le n),
\quad\|\rho-\rho_0\|_{L^p(I)}\le\epsilon\}, \tag{3.2}$$

and

$$G_p(\mu,\epsilon)=\sup_{\rho\in\mathcal C_p(\epsilon)}\Gamma_\rho(\mu). \tag{3.3}$$

Normalization is already included by (3.1). The densities in (3.2) are ordinary functions, not measures with atoms.

**Theorem 3.1 (uniform two-parameter frontier).** For each fixed finite p\(\ge\)1 and each fixed measurement family satisfying (3.1), there are positive \(c_p\),\(C_p\),\(\mu_{0}\),\(\epsilon_{0}\) such that, for every 0<\(\mu\)<\(\mu_{0}\) and 0\(\le\)\(\epsilon\)\(\le\)\(\epsilon_{0}\),

$$c_p\left[\mu\log(1/\mu)+(\mu\epsilon)^{p/(p+1)}\right]
\le G_p(\mu,\epsilon)
\le C_p\left[\mu\log(1/\mu)+(\mu\epsilon)^{p/(p+1)}\right]. \tag{3.4}$$

The lower bound is unchanged in order if the supremum is restricted to densities in C^infinity([b,a]) that are finite and bounded for each choice of mu,epsilon. Those densities have no uniform height or derivative bound. At epsilon=0 the unique density is rho_0 almost everywhere, so (3.4) includes the original fastest-growth law.

For the analogous \(L^\infty\) ball with \(\epsilon\)\(\le\)\(\epsilon_{0}\), there are positive constants independent of \(\mu\),\(\epsilon\) such that

$$c\mu\log(1/\mu)\le G_\infty(\mu,\epsilon)\le C\mu\log(1/\mu). \tag{3.5}$$

The assertions concern precisely the source model and the full optimization (2.8), not a surrogate scalar response.

### Consequences and quantifiers

For total variation, \(d_{\rm TV}(\rho,\rho_0)=\|\rho-\rho_0\|_1/2\), so the p=1 frontier is of order \(\mu\) L+sqrt(\(\mu\) \(\epsilon\)), up to the harmless factor two in the radius convention. The enhanced term becomes comparable to the original term at

$$\epsilon\asymp\mu^{1/p}L^{1+1/p}. \tag{3.6}$$

This is a sharp order-level uncertainty scale, not a theorem that a specified leading coefficient has small relative error. At any fixed positive \(\epsilon\) and finite p, the uncertainty term eventually dominates. All prescribed measurements and the loaded equilibrium remain exactly unchanged.

The worst-case density can depend on loading. In fact each smooth density constructed in the proof has \(\rho\)(a)=\(\rho_{0}\) and hence has the ordinary hard-edge law when that density is subsequently held fixed and \(\mu\) tends further to zero. The stronger supremum law therefore establishes nonuniformity of the small-loading approximation. It does not assign the exponent p/(p+1) to each fixed smooth member of the class.

# 4. Proof of the uncertainty upper bound

## 4.1 Separation geometry on the original parameter slice

At zero loading, G=mZ and

$$d_0(s,x)=Gs-\frac{2xs}{1+s^2},\quad
d_0'=G-\frac{2x(1-s^2)}{(1+s^2)^2},\quad
d_0''=\frac{4xs(3-s^2)}{(1+s^2)^3}. \tag{4.1}$$

For 0\(\le\)x\(\le\)1000, d_0'>G-2000>1100. On 1000\(\le\)x\(\le\)X=20000 a stationary point obeys

$$d_0=-\frac{2Gs^3}{1-s^2}\le-\frac{2Gb^3}{1-b^2}<-0.17. \tag{4.2}$$

Consequently \(d_\mu\)' is bounded away from zero wherever |\(d_\mu\)|\(\le\)0.15, uniformly for small \(\mu\) and for this compact x interval. This follows by compactness from (4.2) and uniform \(C^1\) convergence. The strict convexity in (4.1) persists, so there are at most two monotone inverse pieces. Meanwhile h<0.1 on this x interval. In a sufficiently small fixed neighborhood of a low gas frequency, |Re \(\lambda\)|<0.12; on |\(d_\mu\)|>0.15 the denominator is at least 0.03, and elsewhere it has those uniformly regular inverse pieces.

For the acoustic branches, the actual full vector includes \(w_y\). One may use

$$|w(s;0)|^2=\frac{4s^2+s^4}{(1+s^2)^2}+1000s^2
\le4s^2+1000s^2<0.2^2c^2\quad(s\le0.17), \tag{4.3}$$

and preserve the strict inequality at small \(\mu\). Thus |\(d_\mu\)|<0.2cK<0.2 omega_+, leaving a fixed separation on the compact interval. This explicit bound retains the azimuthal velocity component.

Finally, for x\(\ge\)X, d_0/x=s(G/x-2/(1+s^2)) lies strictly inside [-0.4,-0.05]. The same bounds hold at small \(\mu\). The normalized low gas frequencies have magnitude at most 1/X, whereas the high ones have magnitude greater than c>31. Their distance from that drift interval exceeds 0.04.

These statements depend only on the fixed geometry and the two loaded-equilibrium integrals, not on unresolved details of a matched density.

## 4.2 Localization includes every real frequency and all large wavenumbers

Consider any growing root. If \(\gamma\)<\(\mu\) L, it already satisfies the desired bound. Otherwise (2.11) localizes it near the gas spectrum on every compact x interval, uniformly over the whole uncertainty class. No real-frequency window has been assumed in advance.

For x\(\ge\)X, divide (2.10) and (2.11) by x. The distance to the normalized gas spectrum tends to zero uniformly, since K/x is bounded and \(\mu\)/\(\gamma\)\(\le\)1/L. The separation just established implies

$$|\lambda-d_\mu(s,x)|\ge0.02x\qquad(s\in I). \tag{4.4}$$

Inserting (4.4) in the full response (2.7) gives ||N||\(\le\)C \(\mu\), because the density has mass one and K/x is bounded. Thus every such root also obeys \(\gamma\)\(\le\)C \(\mu\). This closes the possibility of roots escaping to arbitrarily large x, including x depending arbitrarily on \(\mu\) and on the density.

On the compact acoustic neighborhoods the same argument, without division by x, gives \(O(\mu)\). It remains to bound the compact, regular low-frequency pieces identified in Section 4.1, together with x\(\le\)1000. Roots with \(\gamma\)\(\ge\)1 on this compact set are excluded for small \(\mu\) by (2.11), so take 0<\(\gamma\)<1.

## 4.3 The sharp dependence on the \(L^p\) error

Because the equilibrium is matched, write \(\rho\)=\(\rho_{0}\)+e in the same matrix integrand. The uniform part satisfies

$$\|T\mathcal M_{\mu,\rho_0}T^{-1}\|
\le C\mu(1+\log(1/\gamma)) \tag{4.5}$$

on each regular region. Here \(\rho_{0}\) is evaluated with its actual matched loaded drift. A change of variables on each of the at most two inverse pieces proves (4.5), using the integral of (t^2+\(\gamma\)^2)^(-1/2) over a bounded interval; the separated portion contributes \(O(\mu)\).

For 1< p< infinity put q=p/(p-1). The same change of variables and Hölder’s inequality give

$$\int_I\frac{|e(s)|}{|\lambda-d_\mu(s,x)|}ds
\le C_p\|e\|_p\gamma^{-1/p}+C_p\|e\|_p, \tag{4.6}$$

because the integral of (t^2+\(\gamma\)^2)^(-q/2) over the real line equals a finite constant times \(\gamma\)^(1-q). For p=1 the direct bound is \(\epsilon\)/\(\gamma\). The nonsingular velocity terms contribute at most C \(\mu\) ||e||_1, which is controlled by the \(L^p\) norm on I. Hence, at the root and for \(\gamma\)\(\ge\)\(\mu\) L,

$$\gamma\le C_p\mu L+C_p\mu\epsilon\gamma^{-1/p}. \tag{4.7}$$

If \(\gamma\)\(\le\)2C_p \(\mu\) L there is nothing further to show. Otherwise (4.7) implies \(\gamma\)^(1+1/p)\(\le\)2C_p \(\mu\) \(\epsilon\), which proves the upper bound in (3.4). Every previous threshold in this argument can be chosen uniformly for 0\(\le\)\(\epsilon\)\(\le\)\(\epsilon_{0}\): localization used only probability mass, and the drift is exactly shared.

For p=infinity, replace (4.6) by C \(\epsilon\)(1+log(1/\(\gamma\))); the same argument gives (3.5). Its lower bound follows from the reference density. This proves all claimed upper bounds.

# 5. Exact measurements, smooth concentrations, and actual roots

## 5.1 A finite-measurement correction lemma

**Lemma 5.1.** Let a finite set of real continuous functions on I include 1 in its span. There exist smooth functions \(\psi_{1}\),...,psi_d with compact supports in the interior of I, away from the upper endpoint, and a linear map \(\nu\) -> \(U_\nu\) such that

$$\int_I f_jU_\nu=\int_I f_j\,d\nu\quad\text{for every }j, \tag{5.1}$$

for every probability measure \(\nu\) on I. All fixed C^k and \(L^p\) norms of \(U_\nu\) are bounded independently of \(\nu\). \(U_\nu\) need not be nonnegative.

**Proof.** Select a basis \(F_1\),...,\(F_d\) of the measurement span. Their value vectors at interior points span \(\mathbb R^d\): a linear relation vanishing on the open interval would also vanish on the closed interval by continuity, contradicting independence. Choose d interior points with an invertible evaluation matrix. Choose nonnegative normalized smooth bumps \(\psi_{i}\) in sufficiently small neighborhoods of those points, all with compact interior support. The matrix \(B_{ji}=\int F_j\psi_i\) remains invertible by continuity of the determinant. Set

$$U_\nu=\sum_i(B^{-1}v_\nu)_i\psi_i,\qquad
(v_\nu)_j=\int_I F_j\,d\nu. \tag{5.2}$$

This proves (5.1). The coefficients are bounded because each \(F_j\) is bounded on I and \(\nu\) is a probability measure. The claimed norms follow from the fixed smooth bumps. No uniform bound over a changing measurement family is asserted. End of proof.

Choose a nonnegative smooth function \(\phi\) compactly supported in (0,1), with integral one. For small w>0 let

$$\nu_w(s)=w^{-1}\phi((a-s)/w),\qquad U_w=U_{\nu_w}. \tag{5.3}$$

The density

$$\rho_{\eta,w}=\rho_0+\eta(\nu_w-U_w) \tag{5.4}$$

matches every measurement exactly. The background \(\rho_{0}\)-\(\eta\) \(U_w\) is at least \(\rho_{0}\)/2 for a fixed sufficiently small upper bound on \(\eta\). The full density is then nonnegative, smooth on the closed interval, normalized, and equals \(\rho_{0}\) at both endpoints. Its height may grow when w decreases. For every fixed finite p,

$$\|\rho_{\eta,w}-\rho_0\|_p
\le\eta\left(w^{1/p-1}\|\phi\|_p+C_p\right). \tag{5.5}$$

## 5.2 The exact upper-edge tuning and a nonzero residue

For the shared uniform-reference equilibrium there is a unique \(x_\mu\) in (1400,1800) such that

$$d_\mu(a,x_\mu)=h_\mu:=h(x_\mu). \tag{5.6}$$

At zero loading the left minus right side has opposite signs at the two endpoints. Its x derivative is \(w_x\)(a)-h'(x)<0 there: \(w_x\)(a;0)<-0.33 and |h'|\(\le\)h/x<0.000052. These strict bounds persist at small loading. The implicit function theorem gives \(x_\mu\)=\(x_0\)+\(O(\mu)\), \(h_\mu\)=\(h_0\)+\(O(\mu)\). The endpoint test at x=1600 shows \(x_0\)>1600. The phase is strictly below \(h_\mu\) for every s< a, by its strict convexity and \(d_\mu\)(b,\(x_\mu\))<0. Its derivative at a is uniformly positive.

Use W=diag(c^2,1,4,1). At \(\mu\)=0, x=\(x_0\), h=\(h_0\), choose

$$v=(r,1,-i/(2h),v_z)^T,\quad
r=(h^2-1)/(hc^2x_0),\quad v_z=m(h^2-1)/(h^2x_0),
\quad\ell=v^*W/(v^*Wv). \tag{5.7}$$

Define the full density-response residue without a density factor by

$$\mathcal A(s,z)=\frac1s\begin{pmatrix}0_{1\times4}\\w(s)k^TB_s(z)R_s\end{pmatrix},\qquad
\alpha_0=\ell\mathcal A(a,0)v. \tag{5.8}$$

Then \(\operatorname{Re}\alpha_0\)>0. Here is an algebraic sign proof, retained from the original endpoint argument. Write S=\(w_x\)+\(v_z\) \(w_z\)<0, P=1+4ar/(1+a^2)>0, and \(N_v\)=v^*Wv. The bound h>1/20 gives |r|<1/70000, hence P>0. Gas continuity and endpoint resonance yield

$$\operatorname{Re}\alpha_0=
\frac{x_0\{-aSP+2w_y/h^2\}}{(1+a^2)N_v}>0,\qquad w_y=a^2/(1+a^2)>0. \tag{5.9}$$

The terms in braces are strictly positive. The principal square root

$$\zeta_0=(i\alpha_0)^{1/2} \tag{5.10}$$

therefore lies strictly in the upper half-plane. All statements use the density forcing -rw in \(R_s\); deleting it would change \(\alpha_{0}\).

## 5.3 Smooth spike lower bound with uniform constants

Fix p and put R=(\(\mu\) \(\epsilon\))^(p/(p+1)). The case \(\epsilon\)=0 is handled by the reference density below. Choose positive constants \(\tau\) and \(\kappa\), independent of \(\mu\),\(\epsilon\), as follows. First take \(\tau\) small enough that (5.5), with

$$w=\kappa R,\qquad \eta=\tau\epsilon w^{1-1/p}, \tag{5.11}$$

is at most \(\epsilon\) for all sufficiently small w. Choose \(\epsilon_{0}\) and \(\mu_{0}\) so that the background in (5.4) is positive, all supports lie in I, and \(\eta\) remains below the bound in Section 5.1. These choices can be made uniformly over the allowed two-parameter rectangle. Now set

$$t=\sqrt{\mu\eta}=a_pR,\qquad
a_p=\sqrt\tau\,\kappa^{(p-1)/(2p)}. \tag{5.12}$$

For p=1 this means \(a_1\)=\(\sqrt{\tau}\). In every case w/t=\(\kappa\)^((p+1)/(2p))/\(\sqrt{\tau}\), which can be made as small as needed by taking \(\kappa\) small.

Fix a small closed disk D centered at zeta_0, contained in the upper half-plane and avoiding zero. At lambda=h_mu+t zeta, zeta in D, the smooth spike part of the full feedback obeys

$$\mathcal M_{\rm spike}
=\frac{i\mu\eta}{t\zeta}\mathcal A_\mu(a,0)
+O(t^2+w), \tag{5.13}$$

uniformly. To verify this estimate, the phase changes by at most Cw on the spike, and every denominator is at least c_D t. Replacing 1/(t zeta+h_mu-d_mu(s)) by 1/(t zeta) costs at most Cw/t^2. The residue varies by O(w+t) and the velocity part is bounded. Multiplication by mu eta=t^2 gives (5.13). Also A_mu(a,0)=A_0(a,0)+O(mu). This is an estimate of the original integral with a genuine smooth density, not use of an atomic model as an admissible result.

The remaining background rho_0-eta U_w has uniformly bounded C^1 norm and is exactly rho_0 near a. Its complete response on this disk is O(mu(1+|log t|)), by the regular endpoint change of variables; its constants are uniform in w,eta. The other three gas eigenvalues have a fixed positive gap from h_mu. A Schur reduction onto its simple gas eigenspace is therefore legitimate once the full feedback is small. Dividing that scalar Schur complement by t yields

$$-\zeta+\frac{i\alpha_0}{\zeta}
+O\left(\frac{\mu(1+|\log t|)}t+t+\frac wt+\mu\right). \tag{5.14}$$

The quadratic off-diagonal Schur term contributes O(t) after division, provided the regular background is O(t). This provision is enforced in the next paragraph, not assumed independently.

Choose kappa first so that the w/t term is as small as required on the boundary of D. Next choose a fixed large K_p. In the regime R>=K_p mu L, (5.12) gives t>=a_p K_p mu L and |log t|<=L+C for small mu. Thus the background term in (5.14) is uniformly as small as required by increasing K_p. Finally reduce mu_0 so that t and mu are small uniformly for epsilon<=epsilon_0. The limiting function -zeta+i alpha_0/zeta has one simple zero zeta_0 in D and is bounded away from zero on its boundary. Rouche's theorem gives one simple zero of the actual determinant in h_mu+tD. Reconstruction in Section 2.2 makes it a true growing mode. Its growth is at least c_p t, hence at least c_p R.

In the complementary regime R<\(K_p\) \(\mu\) L, the reference density belongs to the class and supplies a lower bound c \(\mu\) L by Section 6. Combining the two regimes yields a fixed constant times \(\mu\) L+R. This completes the lower bound in (3.4). There is no exchange of an unattained density limit with a claimed normal mode: for each parameter pair, (5.4) is itself a smooth finite density and (5.14) gives its root.

# 6. Fixed singular densities and nonidentifiability of an exponent

## 6.1 Hard edges retain the original theorem

For \(\rho_{0}\) at the tuning (5.6), write \(\delta\)=\(\lambda\)-\(h_\mu\). Let

$$Q_\mu=\frac{\mathcal A_\mu(a,0)}{d_\mu'(a,x_\mu)},\qquad
\mathfrak b_\mu=\ell_\mu Q_\mu v_\mu. \tag{6.1}$$

The eigenvectors and left projections are normalized as in (5.7) at the loaded tuning. On any fixed closed sector strictly inside the upper half-plane,

$$\mathcal M_{\mu,\rho_0}
=-i\mu\rho_0Q_\mu\Log\delta+O(\mu). \tag{6.2}$$

Indeed, write \(B_s\)(z)=\(B_s\)(0)+z C_s(z), with bounded removable quotient. In a fixed upper-endpoint neighborhood set u=\(h_\mu\)-\(d_\mu\)(s), with derivative with respect to a-s uniformly positive. Subtract the value of the resulting smooth coefficient at u=0. The remainder is bounded because it is O(u)/(\(\delta\)+u), and the constant part is the difference of two principal logarithms. Away from the endpoint the denominator is separated. The coefficient and sign in (6.2) follow without suppressing any velocity or density response.

The Schur complement is

$$-\delta-i\mu\rho_0\mathfrak b_\mu\Log\delta
+O(\mu)+O(\mu^2|\Log\delta|^2). \tag{6.3}$$

Put \(\delta\)=\(\mu\) L \(\zeta\). It converges after division by \(\mu\) L to -\(\zeta\)+i \(\rho_{0}\) \(\mathfrak b_0\). Its zero is simple and lies in the upper half-plane by (5.9). Rouché’s theorem on a fixed small disk proves

$$\frac{\lambda_\mu-h_\mu}{\mu L}\longrightarrow i\rho_0\mathfrak b_0,
\quad\frac{\operatorname{Im}\lambda_\mu}{\mu L}\longrightarrow
c_*:=\rho_0\operatorname{Re}\mathfrak b_0>0. \tag{6.4}$$

The upper bound already proved at \(\epsilon\)=0 closes the original \(\Gamma_{\rho_0}=\Theta(\mu L)\) theorem. Numerically \(c_*\) is about 3.56437689338. As before, this is one constructed branch's coefficient, not a proved exact leading coefficient for the global supremum. Every fixed smooth density with positive upper endpoint has the same argument, with its own loaded drift and positive endpoint factor; the strict geometry is unchanged at zero loading and remains valid for small \(\mu\).

## 6.2 Integrable power edges in the full settling model

**Theorem 6.1 (fixed-density power law).** Fix \(\beta\) in (0,1). Suppose a probability density satisfies \(\rho\)(s)\(\le\)C(a-s)^(-\(\beta\)) almost everywhere on I and, in a neighborhood of a,

$$\rho(s)=(a-s)^{-\beta}q(s)+r(s),\quad q,r\in C^1,\quad q(a)>0. \tag{6.5}$$

Use the actual loaded equilibrium of this fixed density. Then

$$\Gamma_\rho(\mu)=\Theta(\mu^{1/(1+\beta)}). \tag{6.6}$$

More precisely, a simple growing root at its positive upper-edge tuning satisfies

$$\frac{\lambda_\mu-h_\mu}{\mu^{1/(1+\beta)}}\longrightarrow
\left[i\frac{\pi q(a)}{\sin(\pi\beta)}
d_0'(a,x_0)^{\beta-1}\alpha_0\right]^{1/(1+\beta)}, \tag{6.7}$$

where the power uses the upper-half-plane argument of i \(\alpha_{0}\). Its imaginary part is strictly positive. Constants in this theorem may depend on the fixed density and \(\beta\); no uniformity at \(\beta\)=0 or \(\beta\)=1 is asserted.

**Proof of the upper bound.** The mass bound (2.11) localizes every root with \(\gamma\)\(\ge\)\(r_\beta\)=\(\mu\)^(1/(1+\(\beta\))), since \(\mu\)/\(\gamma\) tends to zero. The large-x separation (4.4) and the acoustic separation apply uniformly over probability densities and give \(O(\mu)\) bounds. On the remaining compact pieces the phase has a uniformly nonzero derivative. An interval of size t in its image has a preimage of length at most Ct on each branch. For any measurable set E of length l,

$$\int_E\rho(s)ds\le\frac C{1-\beta}\,l^{1-\beta}, \tag{6.8}$$

by comparison with the terminal interval of that length, where the decreasing-distance power weight is largest. Partition into |Re \(\lambda\)-\(d_\mu\)|\(\le\)\(\gamma\) and dyadic shells. Equation (6.8) yields

$$\int_I\frac{\rho(s)}{|\lambda-d_\mu(s,x)|}ds\le C_\beta\gamma^{-\beta}+C_\beta, \tag{6.9}$$

because the shell contributions form a convergent geometric series with ratio 2^(-\(\beta\)). Thus \(\gamma\)\(\le\)C \(\mu\)(1+\(\gamma\)^(-\(\beta\))), which proves \(\gamma\)\(\le\)C \(r_\beta\). Roots below \(r_\beta\) need no further estimate.

**Proof of existence.** Near the tuned upper endpoint use t=\(h_\mu\)-\(d_\mu\)(s). The singular coefficient becomes q(a)\(d_\mu\)'(a)^(\(\beta\)-1) \(\mathcal A_\mu\)(a,0)t^(-\(\beta\)), plus an O(t^(1-\(\beta\))) remainder. For \(\delta\) in a fixed upper sector,

$$\int_0^{t_0}\frac{t^{-\beta}}{\delta+t}dt
=\frac\pi{\sin(\pi\beta)}\delta^{-\beta}+O(1). \tag{6.10}$$

This is Euler's \(\beta\) integral on the positive axis and its holomorphic continuation to the upper half-plane; the tail from t_0 to infinity is uniformly bounded. The singular coefficient remainder, the \(B_s\)(z)-\(B_s\)(0) terms, and the velocity part contribute O(1) before multiplication by \(\mu\). The bounded smooth summand r contributes at most O(1+|Log \(\delta\)|). Projecting the full response and using the gapped complementary block gives

$$-\delta+i\mu K_\beta\delta^{-\beta}
+O(\mu(1+|\Log\delta|))+O(\mu^2|\delta|^{-2\beta})=0,
\quad K_\beta=\frac{\pi q(a)}{\sin(\pi\beta)}d_0'(a,x_0)^{\beta-1}\alpha_0+o(1). \tag{6.11}$$

With \(\delta\)=\(r_\beta\) \(\zeta\), the errors divided by \(r_\beta\) tend to zero; in particular \(\mu\)^2 \(r_\beta\)^(-2beta)=\(r_\beta\)^2. The limiting equation is -\(\zeta\)+i K_beta,0 \(\zeta\)^(-\(\beta\))=0. Since \(\operatorname{Re}\alpha_0\)>0, its stated root has argument in (0,pi/(1+\(\beta\))), and derivative -(1+\(\beta\)). Rouché’s theorem proves (6.7), and reconstruction proves it is a true mode. This completes the proof.

**Corollary 6.2 (finite exact measurements do not determine the exponent).** Given any measurement family in (3.1), any \(\beta\) in (0,1), and any \(\epsilon\)>0, there is a fixed density satisfying all measurements exactly, with \(\|\rho-\rho_0\|_1\)<\(\epsilon\), for which (6.6) holds. To prove this, choose a nonnegative normalized density g_beta with the power behavior (6.5), use Lemma 5.1 to construct its bounded smooth correction U_(g_beta), and put \(\rho\)=\(\rho_{0}\)+\(\eta\)(g_beta-U_(g_beta)). Sufficiently small positive \(\eta\) gives positivity and the specified \(L^1\) distance. Near a the correction vanishes and the singular coefficient remains positive. The global envelope in Theorem 6.1 holds, and every measurement, including the two equilibrium kernels, is matched exactly. The original uniform density has exponent one with a logarithm, while this fixed perturbed density has exponent 1/(1+\(\beta\)).

The same construction can be arbitrarily small in \(L^p\) whenever \(\beta\) p<1. It does not apply to \(L^\infty\) perturbations, consistently with (3.5). Singular endpoint powers and their elementary exponents alone are not claimed as a new continuum-coupling mechanism; the exact measurement constraint and the full-spectrum settling statement are essential parts of this corollary.

## 6.3 An explicit exact-measurement example

The corollary can be made entirely explicit when the prescribed functions are

$$1,\quad s,\quad s^2,\quad (1+s^2)^{-1},\quad s(1+s^2)^{-1}. \tag{6.12}$$

Set \(W=a-b=7/50\), \(t=(a-s)/W\), and

$$q_*(t)=\tfrac13 t^{-2/3},\qquad
P_4(t)=\frac{1980t^4-4480t^3+3465t^2-1056t+110}{13}. \tag{6.13}$$

For \(0<\eta\le1/1000\), define the ordinary integrable density

$$\rho_\eta(s)=\frac{1+\eta(1+s^2)(q_*(t)-P_4(t))}{W}. \tag{6.14}$$

The polynomial \(P_4\) is the unique polynomial of degree at most four with the same first five monomial integrals as \(q_*\). This moment-matching definition only uses \(q_*\in L^1\); no \(L^2\) membership is asserted. Direct rational integration gives

$$\int_0^1t^jP_4(t)\,dt=\frac1{3j+1}=\int_0^1t^jq_*(t)\,dt\qquad(0\le j\le4). \tag{6.15}$$

Multiplication of each function in (6.12) by \(1+s^2\) produces a polynomial of degree at most four in \(t\). Hence (6.15) proves exact equality of all five measurements with those of \(\rho_0\). In particular the loaded equilibrium is unchanged for every \(\mu\).

The Bernstein coefficients of \(P_4\), in degree four, are \(110/13,-154/13,319/26,-139/26,19/13\). Their absolute maximum is \(319/26\), and the Bernstein basis is nonnegative with sum one on \([0,1]\). Since \(q_*\ge0\),

$$\rho_\eta/\rho_0\ge1-\eta(1+a^2)\frac{319}{26}
\ge\frac{256717809}{260000000}>\frac12. \tag{6.16}$$

Furthermore

$$d_{\rm TV}(\rho_\eta,\rho_0)
\le\frac{\eta(1+a^2)}2\left(1+\frac{319}{26}\right)
\le\frac{709941}{104000000}<0.006827. \tag{6.17}$$

For every fixed positive \(\eta\), (6.14) has the form (6.5) with \(\beta=2/3\), a positive \(C^1\) singular coefficient, and a \(C^1\) bounded remainder. Theorem 6.1 therefore gives \(\Gamma_{\rho_\eta}(\mu)=\Theta(\mu^{3/5})\). Taking \(\eta\) arbitrarily small makes the total variation arbitrarily small while preserving all five exact measurements. The companion rational-arithmetic program verifies (6.15), the measurement identities and (6.16); it computes no spectral roots and supplies no numerical onset threshold.

# 7. A finite-part correction with a controlled root error

This section returns to the original uniform density, with the exact loaded tuning \(x_\mu\),\(h_\mu\). It gives an approximation to the constructed branch, not the global maximum.

Let \(B_{\rm fp}\)=\(\rho_{0}\) \(Q_0\), \(b_{\rm fp}\)=\(\ell\) \(B_{\rm fp}\) v=\(\rho_{0}\) \(\mathfrak b_0\), and write u=a-s, \(W_I\)=a-b, t(u)=\(h_0\)-d_0(a-u,\(x_0\)). Define the scalar full-response projections, all at zero loading and x=\(x_0\),

$$V_{\rm fp}(s,z)=\frac{\rho_0}s\ell
\begin{pmatrix}0\\B_s(z)R_sv-v_{\rm velocity}\end{pmatrix},\qquad
A_{\rm fp}(s,z)=\rho_0\ell\mathcal A(s,z)v. \tag{7.1}$$

The letter \(V_{\rm fp}\) is a projected scalar, not the equilibrium integral V. The finite part is

$$\chi=i\left[\int_0^{W_I}\left(V_{\rm fp}(a-u,t(u))+
\frac{A_{\rm fp}(a-u,t(u))}{t(u)}-\frac{b_{\rm fp}}u\right)du
+b_{\rm fp}\log(d_0'(a,x_0)W_I)\right]. \tag{7.2}$$

The apparent endpoint singularity in the integrand is removable. Since \(A_{\rm fp}\)(a,0)=d_0'(a)\(b_{\rm fp}\), subtracting the explicit \(b_{\rm fp}\)/u term gives its finite limit by differentiability. This is a convergent integral definition, not a fit to computed unstable roots.

**Theorem 7.1 (renormalized edge root).** For all sufficiently small \(\mu\), the equation

$$\widehat\delta_\mu=-i\mu b_{\rm fp}\Log\widehat\delta_\mu+\mu\chi \tag{7.3}$$

has a unique solution in a sufficiently small fixed relative neighborhood of i \(b_{\rm fp}\) \(\mu\) L in the upper half-plane. The full determinant has a simple root with

$$|\lambda_\mu-h_\mu-\widehat\delta_\mu|
\le C\mu^2L^2. \tag{7.4}$$

Furthermore,

$$\widehat\delta_\mu=
\mu\{i b_{\rm fp}(L-\log L-\Log(i b_{\rm fp}))+\chi\}
+O(\mu\log L/L). \tag{7.5}$$

The frequency prediction is \(h_\mu\)+\(\widehat\delta\), with the true loaded \(h_\mu\). Replacing \(h_\mu\) by \(h_0\) would generally lose an \(O(\mu)\) real shift, much larger than the error in (7.4).

**Proof.** In matrix form, endpoint subtraction of the smooth rational integrand in (2.7) gives

$$\mathcal M_{\mu,\rho_0}(h_\mu+\delta,x_\mu)
=-i\mu B_{\rm fp}\Log\delta+\mu H_{\rm fp}
+O(\mu|\delta|(1+|\Log\delta|)+\mu^2(1+|\Log\delta|)). \tag{7.6}$$

Here \(H_{\rm fp}\) is defined by the matrix analogue of (7.2), and \(\ell\) \(H_{\rm fp}\) v=chi. For completeness, near the endpoint the change of variables t=\(h_\mu\)-\(d_\mu\)(s) makes the residue a smooth function of t,\(\delta\),\(\mu\). Subtract its value at t=\(\delta\)=\(\mu\)=0. The t-linear remainder has a finite limiting integral; subtract that limit once more and use \(\delta\)/(\(\delta\)+t) to bound the change by C|\(\delta\)|(1+|Log \(\delta\)|). The \(\delta\)-dependent numerator contributes the same bound. The exact equilibrium and the tuned eigenprojections vary by \(O(\mu)\), giving the second error in (7.6). Outside the endpoint neighborhood all denominators are separated and their changes are Lipschitz. These bounds hold uniformly on every fixed closed upper sector used in the root disk. All functions in the uniform case have the required bounded derivatives; no assertion at the cut \(\delta\)\(\le\)0 is used.

The complementary gas block stays uniformly invertible. Its Schur product is O(\(\mu\)^2(1+|Log \(\delta\)|)^2). On a disk \(\delta\) of order \(\mu\) L, projection of (7.6) therefore gives the scalar equation

$$-\delta-i\mu b_{\rm fp}\Log\delta+\mu\chi+E_\mu(\delta)=0,
\qquad |E_\mu(\delta)|\le C\mu^2L^2. \tag{7.7}$$

The reduced fixed-point map in (7.3) has derivative -i \(\mu\) \(b_{\rm fp}\)/\(\delta\)=O(1/L) on a small fixed relative disk centered at i \(b_{\rm fp}\) \(\mu\) L. It maps this disk into itself for small \(\mu\), because the displacement of its center is O(\(\mu\) log L). The contraction theorem gives its unique root there. Inserting the first estimate into the logarithm proves (7.5).

On a circle of radius R \(\mu\)^2 L^2 centered at \(\widehat\delta\), the difference of the reduced left side from its linear term has relative size O(1/L). Taking R larger than twice the constant in (7.7), and then reducing \(\mu_{0}\), makes the reduced term strictly larger than \(E_\mu\) on the circle. Rouché’s theorem gives one simple original root inside it, proving (7.4). The circle is strictly in the upper half-plane because its radius is o(\(\mu\) L). End of proof.

Equation (7.4) is an analytic asymptotic error theorem. The present numerical computations are high-precision diagnostics, not interval certification of an explicit loading threshold or a numerical value of C. A finite-parameter certificate can be obtained from (7.7): on a proposed disk of radius r, a bound q<1 for |\(\mu\) \(b_{\rm fp}\)/\(\delta\)| and an error bound \(E_0\)<(1-q)r suffice for the same Rouche argument. Such outward-rounded bounds have not been evaluated here.

# 8. Numerical consequences and interpretation

Direct regularized integration, with 60- and 80-digit settings, gives

$$b_{\rm fp}\approx3.56437689338059987253+170.842647764600553491i,$$
$$\chi\approx-389.430548945982820252-397.201623002419619907i. \tag{8.1}$$

The finite-part coefficient already includes \(\rho_{0}\). It must not be multiplied by \(\rho_{0}\) a second time. The 60/80-digit difference in these constants was less than 2.4 times \(10^{-57}\). This is internal convergence evidence, not an interval enclosure.

The complete original four-state roots were recomputed at the original three loadings. The relative error in growth, relative to the complete-root value, is shown below as a dimensionless ratio in both columns:

| \(\mu\) | Original \(c_*\) \(\mu\) L approximation | Finite-part equation (7.3) |
|---|---:|---:|
| \(10^{-6}\) | 0.669155 | 0.0190298 |
| \(10^{-10}\) | 0.550386 | 3.21152 times \(10^{-6}\) |
| \(10^{-20}\) | 0.381772 | 5.30838 times \(10^{-16}\) |

The last comparison used an 80-digit implementation of the complete integral with 80/160-node checks, because the original mixed-precision implementation could not resolve that small correction. Its complex frequency error was approximately 3.6463044 times \(10^{-32}\), or about 171933.9 times \(\mu\)^2 L^2. The doubled-order residual and matrix difference were much smaller than the measured correction at that point. These computations support, and do not replace, Theorem 7.1. They concern one constructed branch and do not maximize \(\Gamma\). Their loading values are small; no claim is made that this establishes a reliable formula at an arbitrary astrophysical dust abundance.

For the uncertainty theorem, the density error radius refers to the mass-weighted stopping-time probability density, not an unweighted grain count distribution. Rescaling or changing that convention changes the measurements and norm constants. The exact equality of the drag integrals is a deliberately strong information assumption: the instability ambiguity persists even when uncertainty in the equilibrium has been removed. The theorem identifies missing local distribution control, rather than asserting that every physical disk realizes the adversarial densities.

All results concern positive normal-mode growth in the stated inviscid, pressureless-dust, locally imposed settling model. They do not include vertical stratification, viscosity, diffusion, nonlinear saturation, dust-fluid breakdown, or planetesimal formation. The uncertainty lower bounds allow increasingly narrow smooth concentrations and therefore explicitly require the absence of an imposed uniform height or regularity constraint. The \(L^\infty\) conclusion shows that imposing such a constraint changes the asymptotic guarantee.


# 9. Prior work, comparison, and retained results

The original RDI theory [1,2] supplies the gas-wave resonance mechanism. The size-integral response, numerical branch-cut issues and distribution sensitivity are established in [3,4,6–9]. In particular [9, published Appendix A3.2.2] already discusses cancellation in the interior and surviving growth at a largest-size edge. We do not claim that qualitative mechanism. Reference [4, Section 4.1] leaves the precise small-loading dependence of the broad-distribution peak open; its finite-loading curves are not refuted by an asymptotic theorem.

Nonanalytic fractional powers from singular continuum spectra also have prior forms. The g^(4/3) band-edge scale in [10] and the generalized (\(\epsilon\)^2)^(1/(2-s)) characteristic frequency in [11] have algebraic correspondences to some powers discussed here. Those papers concern continuum decay or broadening, not a positive-growth dust mode. Continuous-spectrum structural sensitivity under function-space perturbations is studied in [12], and finite-parameter growth-rate uncertainty in [13]. The new claim is the complete combination in Theorem 3.1: nonnegative densities with arbitrary fixed finite measurements exactly preserved, unchanged loaded equilibrium, \(L^p\) error radius, actual upper-half-plane modes, all horizontal wavenumbers, and a uniform two-parameter matching bound. An exponent balance or generic statement of distribution sensitivity is not presented as equivalent to that result.

No equivalent theorem was identified within the references and version-specific comparisons documented here. The comparison with [9] uses published Appendix A3.2.2; limited-access articles are compared only on verifiable relevant passages. This restricted literature scope does not establish global priority.

Supplement S supplies an independent mathematical scope extension to fixed c=Z\(\ge\)2, m>0, supports inside (0,1/2], and fixed regular densities. It explicitly excludes a stationary resonance exactly at a support endpoint. Its O(\(\mu\) log(1/\(\mu\))) and tapered \(O(\mu)\) bounds are upper bounds, not a complete instability phase diagram. They are not uniform over the concentrating density families in Theorem 3.1.

Appendix A preserves the previously proved incompressible joint-limit statements and their proofs, including the separate square-root logarithmic branch, the sector-restricted tapering exclusion, and the complete-response cancellation identity. Their distinct limiting parameters are unchanged. The finite-sound original theorem is retained in Sections 4 and 6.1, with its branch coefficient and original limitations. No old result is reclassified as a newly established theorem.

# Supplement S. Stationary resonances and smooth tapering

## 1. Exact model, new scope, and exclusions

Use the complete four-state finite-sound determinant in Sections 2.1–2.2 of this manuscript, including the loaded equilibrium and gas-density term. Thus

\[
J_0=\mu\int_b^a\frac{\rho(s)}{1+s^2}\,ds,
\quad J_1=\mu\int_b^a\frac{s\rho(s)}{1+s^2}\,ds,
\quad U=1+J_0,\quad V=J_1,\quad D=U^2+V^2,
\]

\[
w_x=-\frac{2s(U+sV)}{D(1+s^2)},\qquad
w_y=\frac{s(Us-V)}{D(1+s^2)},\qquad w_z=Zs.
\]

For \(k=(x,0,m)^T\), let \(d_\mu(s,x)=k^Tw(s)\), and retain the exact matrices

\[
H(x)=\begin{pmatrix}
0&x&0&m\\ c^2x&0&2i&0\\0&-i/2&0&0\\c^2m&0&0&0
\end{pmatrix},\quad
B_s(z)=\frac{i}{s}\big((z+i/s)I-C_d\big)^{-1},
\quad
C_d=\begin{pmatrix}0&2i&0\\-i/2&0&0\\0&0&0\end{pmatrix}.
\]

Put \(R_s=[-w(s),I_3]\), \(V_g=[0,I_3]\), and

\[
\mathcal M_\mu(\lambda,x)
=i\mu\int_b^a\frac{\rho(s)}s
\begin{pmatrix}0\\ (I_3+w k^T/(\lambda-d_\mu))B_s(\lambda-d_\mu)R_s-V_g\end{pmatrix}\,ds.
\tag{S1}
\]

The growing normal modes are exactly the zeros in \(\operatorname{Im}\lambda>0\) of
\(\det(H+\mathcal M_\mu-\lambda I)\). Define \(\Gamma(\mu)\) as in (2.8), by taking the supremum over every \(x\ge0\) and every such root, adjoining zero to the set before taking the supremum.

In this supplement, the parameters range over

\[
c=Z\ge2,\qquad m>0,\qquad 0< b< a\le\tfrac12,
\qquad \rho\ge0,\quad\rho\in C^1([b,a]),\quad\int_b^a\rho=1.
\tag{S2}
\]

The parameters and the density are fixed as \(\mu\downarrow0\). The value \(c=Z\) is a concrete physically interpretable height slice, not a claim about every settling model. In particular, the theorem below is not uniform over densities with unbounded heights or derivative norms, over supports with \(b\downarrow0\), or over arbitrary \(\mu\)-dependent narrow spikes.

Let \(h(x)=\omega_-(x)>0\), where

\[
h(x)^2=\frac{2c^2m^2}{A+\sqrt{A^2-4c^2m^2}},\qquad
A=1+c^2(x^2+m^2).
\tag{S3}
\]

For \(s\in(0,1)\), define

\[
x_c(s)=\frac{mZ(1+s^2)^2}{2(1-s^2)},\qquad
q(s)=\frac{2mZs^3}{1-s^2}.
\tag{S4}
\]

There is one and only one \(s_*\in(0,1)\) for which

\[
q(s_*)=h(x_c(s_*)).
\tag{S5}
\]

The theorem explicitly assumes

\[
s_*\notin\{b,a\}.
\tag{S6}
\]

It allows \(s_*\) strictly inside the support, strictly outside it, or above \(1/2\). A stationary gas-size resonance lying exactly at a support endpoint requires a separate estimate and is not included. No instability or stability assertion about that excluded equality case is made here.

### Theorem S1 (all-wavenumber upper bound, including an interior stationary resonance)

Under (S2) and (S6), there exist finite \(C\) and positive \(\mu_0\), depending on the fixed data, such that

\[
\Gamma(\mu)\le C\mu\log(1/\mu),\qquad 0<\mu<\mu_0.
\tag{S7}
\]

If, in addition, \(\rho\in C^{1,\alpha}([b,a])\) for some \(\alpha\in(0,1]\) and
\(\rho(b)=\rho(a)=0\), then

\[
\Gamma(\mu)\le C\mu.
\tag{S8}
\]

Neither bound asserts existence of a growing root, a fastest root, or a matching lower bound. The new content relative to the original fixed-parameter upper bound is that a nondegenerate stationary dust-advection frequency is allowed to coincide with a gas inertial frequency inside the support. An absolute-value estimate alone would give the weaker order \(\mu^{2/3}\); the exact projected coefficient instead has a dissipative sign.

## 2. Geometry, uniqueness, and preliminary norm bounds

At zero loading, set \(G=mZ\). Then

\[
d_0(s,x)=Gs-\frac{2xs}{1+s^2},\quad
\partial_sd_0=G-\frac{2x(1-s^2)}{(1+s^2)^2},\quad
\partial_s^2d_0=\frac{4xs(3-s^2)}{(1+s^2)^3}.
\tag{S9}
\]

For \(0< s<1\), a stationary point must have \(x=x_c(s)\), at which
\(d_0=-q(s)<0\). Both \(x_c(s)\) and \(q(s)\) are strictly increasing; the latter tends from zero to infinity. For \(x>0\), \(h(x)\) is strictly decreasing, is positive, and tends to zero as \(x\to\infty\). Thus \(q(s)-h(x_c(s))\) is strictly increasing, negative at the left limit and positive at the right limit. This proves the existence and uniqueness in (S5). A stationary phase can meet only the negative low gas branch in the regime at issue, because its value is negative and the acoustic branches are separated as shown below.

Let \(T=\operatorname{diag}(c,1,2,1)\). The matrix \(THT^{-1}\) is Hermitian, with eigenvalues \(\pm h(x),\pm\omega_+(x)\). For \(x>0\),

\[
0< h(x)<\frac m{\sqrt{x^2+m^2}}\le1,\qquad
\omega_+(x)>c\sqrt{x^2+m^2}.
\tag{S10}
\]

The possible accidental coincidence of gas frequencies at \(x=0\) is irrelevant to the argument: the small-\(x\) region below is treated by a norm bound without a one-mode Schur reduction. If \(N=T\mathcal M_\mu T^{-1}\), every upper-half-plane determinant zero satisfies

\[
\operatorname{dist}(\lambda,\operatorname{spec}H(x))\le\|N\|,
\qquad \gamma:=\operatorname{Im}\lambda\le\|N\|.
\tag{S11}
\]

The dust response satisfies \(\|B_s(z)\|\le2\) whenever \(\operatorname{Im}z\ge0\). These statements follow by Hermitian similarity and the Neumann resolvent argument as in Section 2.3; no spectral assumption about the gas-wave neighborhood is made before applying (S11).

Because the support is separated from zero and lies below one, (S9) and uniform convergence of the loaded equilibrium imply

\[
\partial_s^2d_\mu(s,x)\ge \kappa x\qquad (x>0)
\tag{S12}
\]

for all sufficiently small \(\mu\), with \(\kappa>0\) independent of \(x\). This remains uniform for unbounded \(x\), since \(\partial_s^2d_\mu/x=\partial_s^2w_x\) depends only on \(s,\mu\).

Here is a direct sublevel proof, including the bound used below. Let \(g\in C^2([b,a])\) satisfy \(g''\ge k_0>0\). For any real \(u\) and \(t>0\), put \(v=\sqrt{k_0t}\). Since \(g'\) is increasing at rate at least \(k_0\), the set \(\{|g'|\le v\}\) has length at most \(2v/k_0\). On each of the at most two remaining monotone pieces, the part of \(\{|g-u|\le t\}\) has length at most \(2t/v\), by change of variable from \(s\) to \(g(s)\). Consequently

\[
\big|\{s\in[b,a]:|g(s)-u|\le t\}\big|\le6\sqrt{t/k_0}.
\tag{S12a}
\]

Write \(\lambda=u+i\gamma\). The contribution of \(\{|g-u|\le\gamma\}\) to the integral of \(|\lambda-g|^{-1}\) is at most \(6/\sqrt{k_0\gamma}\). On the dyadic shell \(2^j\gamma<|g-u|\le2^{j+1}\gamma\), it is at most \(6\sqrt{2}\,2^{-j/2}/\sqrt{k_0\gamma}\). Summing the convergent geometric series and taking \(g=d_\mu(\cdot,x)\), \(k_0=\kappa x\) from (S12), proves

\[
\int_b^a\frac{ds}{|\lambda-d_\mu(s,x)|}
\le \frac{C}{\sqrt{x\gamma}}
\qquad(x>0,\ \gamma>0).
\tag{S13}
\]

On every fixed compact interval \(\varepsilon\le x\le X\), it follows that

\[
\|N\|\le C\mu(1+\gamma^{-1/2}).
\tag{S14}
\]

At zero loading,

\[
|w(s;0)|^2=\frac{4s^2+s^4}{(1+s^2)^2}+c^2s^2
\le4a^2+c^2a^2\le1+c^2/4\le c^2/2.
\tag{S15}
\]

Choose any fixed \(\eta\in(1/\sqrt2,1)\). Uniform convergence preserves \(|w(s;\mu)|\le\eta c\) for all small \(\mu\). Hence

\[
|d_\mu(s,x)|\le\eta c\sqrt{x^2+m^2}<\eta\omega_+(x).
\tag{S16}
\]

This provides uniform separation from acoustic gas frequencies on every compact horizontal-wavenumber interval.

## 3. Exact sign of the stationary gas projection

Evaluate at the zero-loading stationary coincidence \(s=s_*\in[b,a]\), \(x=x_c(s_*)>0\), and write the negative gas eigenvalue as \(\ell=-h(x)\in(-1,0)\). In this section the letter \(s\) denotes \(s_*\). Resonance and stationarity give

\[
x=-\frac{\ell(1+s^2)^2}{4s^3},\qquad
G=-\frac{\ell(1-s^2)}{2s^3}.
\tag{S17}
\]

A right eigenvector of \(H(x)\) at \(\ell\) is

\[
v=(r,1,-i/(2\ell),v_z)^T,
\quad r=\frac{\ell^2-1}{\ell c^2x}>0,
\quad v_z=\frac{m(\ell^2-1)}{\ell^2x}<0.
\tag{S18}
\]

Let \(W=T^*T\), \(N_v=v^*Wv>0\), and \(v_w=(0,w_x,w_y,w_z)^T\). Define the scalar projection of the complete density-response residue, before its Morse-coordinate and density factors, by

\[
\mathcal B=\frac{(v^*Wv_w)\,k^TB_s(0)R_sv}{sN_v}.
\tag{S19}
\]

No density-forcing term has been dropped: \(R_sv=v_{\rm velocity}-rw\). Put

\[
S=w_x+v_zw_z,\qquad P=1+\frac{4sr}{1+s^2}.
\tag{S20}
\]

Gas continuity and \(k^Tw=\ell\) give exactly

\[
v^*Wv_w=S+\frac{2iw_y}{\ell},\qquad
k^TB_s(0)R_sv=-\frac{xs^2P}{1+s^2}
-i\frac{xs}{(1+s^2)\ell}.
\tag{S21}
\]

Thus

\[
\operatorname{Re}\mathcal B
=\frac{x\{-sSP+2w_y/\ell^2\}}{(1+s^2)N_v},
\qquad
\operatorname{Im}\mathcal B
=-\frac{x\{S+2sw_yP\}}{(1+s^2)\ell N_v}.
\tag{S22}
\]

Here \(w_y=s^2/(1+s^2)>0\), and (S17) implies

\[
S=-\frac{2s(1-s^2+2\ell^2s^2)}{\ell^2(1+s^2)^2}<0,
\quad
P=1+\frac{16s^4(1-\ell^2)}{\ell^2c^2(1+s^2)^3}>1.
\tag{S23}
\]

Consequently \(\operatorname{Re}\mathcal B>0\). To determine the imaginary sign, multiply \(S+2sw_yP\) by its positive denominator:

\[
\frac{\ell^2(1+s^2)^4}{2s}\{S+2sw_yP\}
=-(1-s^2)(1+\ell^2s^2)(1+s^2)^2
 +\frac{16s^6(1-\ell^2)}{c^2}.
\tag{S24}
\]

For \(s\le1/2\) and \(c\ge2\), the first term is at most \(-3/4\), and the second is at most \(1/16\). The right side is therefore strictly negative. Since \(\ell<0\), (S22) proves

\[
\operatorname{Re}\mathcal B>0,
\qquad \operatorname{Im}\mathcal B<0.
\tag{S25}
\]

This is an algebraic sign proof, independent of decimal computation. By continuity, the same strict signs hold for the loaded core residue projected onto the negative gas eigenvector when \(\mu\) is sufficiently small and \(x\) is in a fixed sufficiently small neighborhood of the critical \(x_*\). More explicitly, the core coefficient is the exact expression (S19) with the loaded velocity, the actual critical point \(s_c(\mu,x)\), and the gas eigenvector at \(-h(x)\). It is continuous in \(\mu,x\), because the critical point is interior, the gas eigenvalue is simple, \(s_c>0\), and the normalization is positive. Formula (S22) is only used to determine its signs at \(\mu=0,x=x_*\); it is not falsely asserted at off-resonant points. No off-resonance error is discarded or moved into the singular coefficient. The density factor is nonnegative; it may be zero, in which case the corresponding singular projected term vanishes.

## 4. Uniform Morse extraction, including tangential approach to the real axis

Assume first that \(s_*\in(b,a)\). By (S6), it is separated from the endpoints. For \(x\) in a sufficiently small fixed interval \(I\) around \(x_*\) and small \(\mu\), strict convexity gives a unique critical point \(s_c=s_c(\mu,x)\) strictly inside the support. It is smooth in \(\mu,x\), because \(\partial_s^2d_0(s_*,x_*)>0\). Let

\[
d_c=d_\mu(s_c,x),\qquad
q_c=\tfrac12\partial_s^2d_\mu(s_c,x)>0,
\qquad \delta=\lambda-d_c.
\tag{S26}
\]

There is a fixed neighborhood of \(s_c\) in which

\[
t=\operatorname{sgn}(s-s_c)\sqrt{d_\mu(s,x)-d_c}
\tag{S27}
\]

is a smooth increasing coordinate, with smooth inverse and
\((ds/dt)_{t=0}=q_c^{-1/2}\). Bounds on the coordinate and its derivatives are uniform on the indicated compact parameter neighborhood. Select a smooth even cutoff \(\vartheta(t)\), equal to one near zero and with compact support inside this neighborhood. In the formulas below, \(A_{\mu,x}(t)\) denotes the amplitude before multiplication by this cutoff.

First write

\[
B_s(z)=B_s(0)+zC_s(z).
\tag{S28}
\]

The quotient \(C_s\) has a removable singularity at zero and is uniformly bounded throughout the closed upper half-plane. Indeed, Hermitian similarity of \(C_d\) gives \(\|B_s'(z)\|\le2s\) there; integrate \(B_s'\) on the line from zero to \(z\) to obtain \(\|C_s(z)\|\le2s\le2a\). All dust poles remain below that half-plane. The velocity term in (S1), and the \(C_s\) contribution to the density term, are bounded by \(C\mu\) on compact wavenumber regions, without first restricting the real part of \(\lambda\).

After (S27), the local singular density term, with its cutoff retained, is

\[
i\mu\int\frac{\vartheta(t)A_{\mu,x}(t)}{\delta-t^2}\,dt,
\quad
A_{\mu,x}(0)=\frac{\rho(s_c)}{s_c\sqrt{q_c}}
v_{w,c}\,k^TB_{s_c}(0)R_{s_c}.
\tag{S29}
\]

The amplitude is \(C^1\), with uniformly bounded norm for fixed \(\rho\). Integrating the constant part on the whole real line uses the exact identity

\[
\int_{\mathbb R}\frac{dt}{\delta-t^2}
=-\frac{i\pi}{\sqrt\delta},\qquad\operatorname{Im}\delta>0,
\tag{S30}
\]

where the square root has positive real and imaginary parts. A contour closed in the upper half-plane, with the pole at \(\sqrt\delta\), proves (S30). Replacing the cutoff constant integral by (S30) changes it by a uniformly bounded term when \(|\delta|\) is smaller than a fixed fraction of the cutoff radius squared.

The constant part is \(A(0)\vartheta(t)\). For the remaining amplitude \(\vartheta(t)(A(t)-A(0))\), use \(|A(t)-A(0)|\le C|t|\). The change \(u=t^2\) therefore bounds its absolute integral by

\[
C\int_0^{r^2}\frac{du}{|\delta-u|}
\le C(1+\log(1/\gamma)),
\quad 0<\gamma=\operatorname{Im}\delta\le1,
\tag{S31}
\]

uniformly over the real part of \(\delta\) in the small disk. Parts away from the critical neighborhood are separated from \(d_c\), so their contributions are bounded. It follows that

\[
\mathcal M_\mu(\lambda,x)
=\frac{\mu\pi A_{\mu,x}(0)}{\sqrt\delta}
 +\mu\mathcal R_\mu(\lambda,x),
\quad
\|\mathcal R_\mu\|\le C(1+\log(1/\gamma)).
\tag{S32}
\]

The estimate is valid throughout the upper part of a fixed disk, including arbitrarily tangential approaches to the positive or negative real axis. It is not merely a non-tangential asymptotic expansion.

Let \(v_-(x)\) be a negative-low-gas eigenvector. Its projected singular coefficient in (S32) has the form

\[
\frac{\pi\rho(s_c)}{\sqrt{q_c}}
\frac{(v_-^*Wv_{w,c})\,k^TB_{s_c}(0)R_{s_c}v_-}
{s_c\,v_-^*Wv_-}
=\rho(s_c)(\alpha_{\mu,x}-i\beta_{\mu,x}),
\tag{S33}
\]

where \(\alpha_{\mu,x}>0\), \(\beta_{\mu,x}>0\), after shrinking the neighborhood using (S25). If \(\sqrt\delta=p+iq\) with \(p,q>0\), then

\[
\operatorname{Im}\frac{\alpha-i\beta}{\sqrt\delta}
=-\frac{\alpha q+\beta p}{p^2+q^2}<0.
\tag{S34}
\]

Multiplication by the nonnegative density preserves the inequality, with equality permitted when the density is zero. Thus the entire leading stationary singularity is dissipative in the gas projection.

### The improved remainder for \(C^{1,\alpha}\) amplitudes

For the tapered conclusion, suppose \(\rho\in C^{1,\alpha}\). The amplitude in (S29) has the same regularity. On a symmetric cutoff, its odd part integrates to zero. If

\[
E(t)=A(t)+A(-t)-2A(0),
\]

then

\[
\frac{E(t)}t=\int_0^1[A'(ut)-A'(-ut)]\,du
\tag{S35}
\]

extends to zero as a \(C^{0,\alpha}\) function of \(t\ge0\). Indeed, the difference of the right side at \(t_1,t_2\) is bounded by \(2[A']_{C^{0,\alpha}}|t_1-t_2|^\alpha/(1+\alpha)\), and its value at zero is zero. In the variable \(u=t^2\), the residual Cauchy density is exactly \(\vartheta(\sqrt u)E(\sqrt u)/(2\sqrt u)\), including the Jacobian and cutoff. It is \(C^{0,\alpha/2}\) because \(|\sqrt{u_1}-\sqrt{u_2}|\le|u_1-u_2|^{1/2}\), and vanishes at zero. The smooth even cutoff is constant near zero and makes this density vanish also at its other endpoint. All these Hölder bounds are uniform in the fixed small parameter neighborhood, by the uniform bounds on the inverse Morse coordinate. They do not involve \(\gamma\).

For completeness, if \(f\in C^{0,\nu}([A,B])\), \(\nu>0\), and \(f(A)=f(B)=0\), then

\[
\sup_{\operatorname{Im}z>0}\left|\int_A^B\frac{f(t)}{z-t}\,dt\right|<\infty.
\tag{S36}
\]

When \(u=\operatorname{Re}z\in[A,B]\), subtract \(f(u)\). The residual is bounded by
\(C\int_A^B |t-u|^{\nu-1}dt\). The explicit logarithm multiplying \(f(u)\) is bounded, since \(|f(u)|\le C\min\{u-A,B-u\}^{\nu}\) and \(r^\nu|\log r|\) is bounded on a bounded interval. If \(u\) lies outside the interval, use the vanishing value at the nearest endpoint and integrate \(r^\nu/(r+\operatorname{dist}(u,[A,B]))\). The argument of each logarithm is bounded by \(\pi\). For large imaginary part the direct integral bound applies. This proves (S36) uniformly, without a restriction on the angle of approach.

Applying (S36) to the residual in (S35) strengthens (S32) to

\[
\|\mathcal R_\mu\|\le C.
\tag{S37}
\]

This improvement is stated for \(C^{1,\alpha}\), not for arbitrary \(C^1\). A merely continuous derivative need not have a Dini modulus, so the stronger bounded-remainder claim is not inferred from \(C^1\) alone.

## 5. Compact horizontal-wavenumber region

Choose \(\varepsilon>0\) small enough that \(\partial_sd_0\ge G/2\) on \(0\le x\le\varepsilon\); for example \(\varepsilon=G/4\) works. Loaded convergence preserves a positive derivative bound. All coefficients in (S1) are bounded on this region. A change of variable from \(s\) to \(d_\mu\) gives

\[
\|N\|\le C\mu(1+\log(1/\gamma))
\qquad(0<\gamma\le1).
\tag{S38}
\]

For \(\gamma\ge1\) the right side is \(C\mu\), which excludes such roots for sufficiently small \(\mu\). If the density vanishes at both endpoints, transformed residue amplitudes vanish at the two phase endpoints, and (S36), together with (S28), replaces (S38) by \(\|N\|\le C\mu\).

Now fix a large \(X>\varepsilon\), to be specified in Section 6. Let \(L=\log(1/\mu)\). For the general \(C^1\) claim, roots with \(\gamma<\mu L\) already obey (S7). At any remaining root in \([\varepsilon,X]\), (S14) gives

\[
\operatorname{dist}(\lambda,\operatorname{spec}H(x))
\le C\{\mu+\sqrt{\mu/L}\}\longrightarrow0
\tag{S39}
\]

uniformly in \(x\). In the tapered case it suffices to consider \(\gamma\ge\mu\), which gives uniform localization with right side \(C(\mu+\sqrt\mu)\). Thus every root considered is near a gas branch, and its imaginary part tends to zero.

Acoustic branches are separated from the dust phase by (S16). Their feedback is \(O(\mu)\).

For the low gas branches, the only point where phase stationarity can coincide with a gas frequency is the unique pair in (S5). If it is outside the support, compactness implies a positive derivative lower bound wherever the dust phase is near either low gas frequency. If it is inside, apply that compactness statement outside the interval \(I\) used in Section 4. On such nonstationary frequency regions the phase has at most two monotone inverse branches, by strict convexity. Their Cauchy integrals satisfy the logarithmic bound (S38); parts with phase separated from the gas frequency are bounded. This proves the desired growth estimate there.

For the tapered improvement, use smooth cutoffs subordinate to those noncritical regions. Artificial cutoff endpoints have zero amplitudes. At actual support endpoints the density vanishes. The resulting phase-variable amplitudes are Hölder and vanish at their endpoints, so (S36) gives \(O(\mu)\), uniformly for all approaching roots.

It remains to handle negative-low-gas roots with \(x\in I\), when an interior coincidence exists. The negative low gas eigenvalue is \(\ell(x)=-h(x)\). It is simple and has a positive gap from the other three eigenvalues on the compact neighborhood. Use the orthogonal eigenprojection after similarity by \(T\). By (S39), (S14), and the gap, the complementary block is uniformly invertible. Its Schur complement is

\[
\lambda-\ell(x)
=\frac{\mu b_\mu(x)}{\sqrt{\lambda-d_c(\mu,x)}}
 +\mu r_\mu(\lambda,x)+E_\mu(\lambda,x),
\tag{S40}
\]

where \(b_\mu\) is the coefficient in (S33), and

\[
|E_\mu|\le C\|N\|^2
\le C\mu^2(1+\gamma^{-1}).
\tag{S41}
\]

This is an exact local factorization of the original four-state determinant with a nonzero complementary factor. In the general case, \(|r_\mu|\le C(1+\log(1/\gamma))\); in the tapered regularity case, \(|r_\mu|\le C\).

Since \(d_c\) and \(\ell\) are real, (S34) and imaginary parts in (S40) give

\[
\gamma\le C\mu(1+\log(1/\gamma))
 +C\mu^2(1+\gamma^{-1}).
\tag{S42}
\]

For \(\gamma\ge\mu L\), one has \(\log(1/\gamma)\le L\) and \(\mu^2/\gamma\le\mu/L\). Therefore \(\gamma\le C'\mu L\). Together with the roots below \(\mu L\), this establishes (S7) on the compact interval.

For the tapered case, (S37) replaces (S42) by

\[
\gamma\le C\mu+C\mu^2(1+\gamma^{-1}).
\tag{S43}
\]

At \(\gamma\ge\mu\), the right side is at most \(C'\mu\). Roots below \(\mu\) already satisfy the required bound. This proves (S8) on the compact interval. In particular, the Schur remainder has been bounded at the actual root height; it has not been discarded at a tangential critical-layer limit.

## 6. Unbounded horizontal wavenumber

The compact proof must not be substituted for a statement about the entire half-axis. Here the same escape argument as in Section 4.2 works with parameter-dependent cutoffs and no numerical constants tied to the old support.

The function \(w_x(s;0)=-2s/(1+s^2)\) is strictly negative and bounded away from zero on the fixed support. It also has magnitude at most \(4/5<1\), because \(s\le1/2\). Choose \(X\) sufficiently large that, for all \(x\ge X\),

\[
\frac{d_0(s,x)}x=w_x(s;0)+\frac{Gs}x
\]

lies in a fixed interval \([-1,-\zeta]\), with \(\zeta>0\), and \(1/X<\zeta/2\). Shrink \(\mu_0\) so that the same phase interval with slightly smaller margins contains \(d_\mu/x\). The normalized low gas frequencies have modulus at most \(1/x\), while normalized high gas frequencies have modulus at least \(c\ge2\). Their distance from the phase interval therefore has a strictly positive lower bound.

By (S13) and \(|k|\le Cx\),

\[
\|N\|\le C\mu(1+\sqrt{x/\gamma}).
\tag{S44}
\]

For roots with \(\gamma\ge\mu L\), or with \(\gamma\ge\mu\) in the tapered proof, divide (S11) and (S44) by \(x\). The resulting bound tends to zero uniformly over \(x\ge X\):

\[
\frac{\operatorname{dist}(\lambda,\operatorname{spec}H)}x
\le C\left(\frac\mu x+\frac\mu{\sqrt{x\gamma}}\right)=o(1).
\tag{S45}
\]

The normalized spectral separation then implies
\(|\lambda-d_\mu(s,x)|\ge\zeta_1x\) for all \(s\), with \(\zeta_1>0\). In (S1), the factor \(|k|/|\lambda-d_\mu|\) is bounded, and every other coefficient is bounded. Thus \(\|N\|\le C\mu\), and (S11) gives \(\gamma\le C\mu\). This completes both all-wavenumber claims in Theorem S1.

## 7. Concrete coverage and reproducibility

For \(c=Z=\sqrt{1000}\), \(m=100\), the unique stationary coincidence has the following diagnostic values:

| Quantity | Numerical value |
|---|---:|
| \(s_*\) | 0.0215167707709324827544180047825 |
| \(x_*\) | 1583.33625262240153784201948067 |
| \(\ell_*\) | −0.0630321886880537890190893172771 |
| \(\tfrac12d_0''(s_*,x_*)\) | 204.094552826503120668041215178 |
| \(\operatorname{Re}\mathcal B\) | 1.46404782711055891539263004851 |
| \(\operatorname{Im}\mathcal B\) | −539.491354259058530050875909815 |

The support \([0.03,0.17]\) in the original parameter slice excludes this point. The open class of supports with \(b< s_*< a\le1/2\), such as \([0.01,0.17]\), includes it and is covered by this theorem. A smooth positive density on such a support still obeys the all-wavenumber \(O(\mu\log(1/\mu))\) bound. A \(C^{1,\alpha}\) density that vanishes at both endpoints obeys \(O(\mu)\). These are upper bounds for the exact finite-sound model, not statements about an incompressible surrogate.

The companion diagnostic script independently constructs the complete matrix residue using \(R_s=[-w,I_3]\), checks it against (S22), and evaluates the unique critical pair. The signs in (S25) and the theorem are established analytically, not by the script. No original determinant roots are numerically computed by this diagnostic, and no interval certificate or nonlinear physical prediction is claimed.

## 8. Relation to the false \(\mu^{2/3}\) inference and remaining boundaries

At an interior quadratic size resonance, a norm estimate gives \(\|\mathcal M_\mu\|=O(\mu\gamma^{-1/2})\), suggesting the scale \(\gamma\asymp\mu^{2/3}\). That argument ignores the phase of the gas projection. The coefficient here lies strictly in the fourth quadrant. Since division by the upper-half-plane square root preserves a negative imaginary part, the leading resonance damps that gas projection. The bounded or logarithmic remainder, plus the controlled Schur correction, yields (S7)–(S8).

The proof does not claim that every stationary resonance in every drag system has this sign. It uses (S2), including finite sound speed and the complete density forcing. It does not cover the equality \(s_*=b\) or \(s_*=a\), densities with integrable endpoint divergences, wavevectors outside the stated fixed-\(m\) optimization, viscosity or diffusion, or \(\mu\)-dependent families without uniform regularity bounds. These limitations must remain attached to the theorem.



# Appendix A. Retained joint-limit results for an incompressible gas

This appendix uses a distinct family of models. The total normalized wavenumber $K>0$ is fixed, the direction cosine $q$ tends to zero, and the settling parameter $Z$ is selected by exact upper-edge alignment. The support $[b,a]$ and density need not equal (2.1). This preserves the exact propositions in the initial manuscript, with corrected units and local-uniqueness wording. No finite-sound-speed convergence is claimed for this appendix. In particular, its square-root logarithmic branch is not an alternative formula for the fixed-parameter optimum in Theorem 3.1.

# A2. Exact model and elimination

## A2.1 Normalization and equilibrium

Use the time, length, and velocity units specified in Section 2.1 of the main text. Set orbital and epicyclic frequencies to one and use Keplerian shear $3/2$. In this appendix the gas is explicitly incompressible. Stopping time is denoted by $s$. Fix $0< b< a<\infty$ and a nonnegative probability density $\rho$ on $[b,a]$:

$$\int_b^a\rho(s)\,ds=1.$$

The dust-to-gas mass ratio is $\mu>0$. Define

$$
J_0=\mu\int_b^a\frac{\rho(s)}{1+s^2}\,ds,\qquad
J_1=\mu\int_b^a\frac{s\rho(s)}{1+s^2}\,ds,
\quad U=1+J_0,\quad V=J_1,\quad D=U^2+V^2.
\tag{A2.1}
$$

Subtracting the exact gas equilibrium velocity from the dust equilibrium in [4, arXiv v1 equations (12)–(17)] gives

$$
w_x(s)=-\frac{2s(U+sV)}{D(1+s^2)},\qquad
w_y(s)=\frac{s(Us-V)}{D(1+s^2)},\qquad
w_z(s)=Zs.
\tag{A2.2}
$$

Thus the equilibrium is not frozen at zero dust loading. Uniformly on the fixed support, $U=1+O(\mu)$, $V=O(\mu)$, and $D=1+O(\mu)$.

Let

$$
n=(p,0,q)^T,\quad p=\sqrt{1-q^2},\quad 0< q<1,\quad k=Kn,
\qquad
E=\begin{pmatrix}q&0\\0&1\\-p&0\end{pmatrix}.
\tag{A2.3}
$$

The columns of $E$ are an orthonormal basis of the gas incompressibility subspace: $E^TE=I_2$ and $n^TE=0$. Frequencies use the convention $\exp(ik\cdot x-i\omega t)$; growth means positive imaginary part. Write

$$\lambda=\omega-k_xv_{g,x}^{(0)},\quad f(s)=n^Tw(s),\quad z_s=\lambda-Kf(s).$$

The frequency shift is real and therefore does not change growth rates.

## A2.2 Complete dust response

Define

$$
C_d=\begin{pmatrix}0&2i&0\\-i/2&0&0\\0&0&0\end{pmatrix},
\qquad
B_s(z)=\frac{i}{s}\big((z+i/s)I_3-C_d\big)^{-1}.
\tag{A2.4}
$$

The dust momentum equation becomes $\widehat u=B_s(z_s)Ev$ when the gas velocity amplitude is $Ev$. The dust continuity equation gives

$$\widehat\sigma/\sigma_0=K n^TB_s(z_s)Ev/z_s.$$

All inverses are legitimate for $\operatorname{Im}\lambda>0$: $f$ is real, $z_s\ne0$, and the three dust-response poles are $-i/s$ and $\pm1-i/s$. Inserting these expressions into the gas drag force gives the exact two-dimensional determinant

$$
F_{\mu,q,K}(\lambda)=\det(\lambda I_2-C_g-M_K(\lambda)),
\qquad C_g=E^TC_dE=\begin{pmatrix}0&2iq\\-iq/2&0\end{pmatrix},
\tag{A2.5}
$$

$$
M_K(\lambda)=i\mu\int_b^a\frac{\rho(s)}s E^T
\left[B_s(z_s)-I_3+
\frac{K w(s)n^TB_s(z_s)}{z_s}\right]E\,ds.
\tag{A2.6}
$$

Conversely, a nonzero vector in the nullspace of (A2.5) reconstructs the dust amplitudes above and the pressure projection, hence is an unstable normal mode of the stated linear system. The determinant does not manufacture a root by multiplying through a singular denominator. Its entries are holomorphic in the upper half-plane by local domination of the integrand.

# A3. Upper-edge geometry and exact algebra

Align the *upper support edge* with zero relative advection by choosing

$$
qZ=\frac{2p(U+aV)}{D(1+a^2)}.
\tag{A3.1}
$$

This is an exact condition at each $\mu$. Define $h(s)=(U+sV)/(1+s^2)$. Then

$$
f(s)=\frac{2ps}{D}\{h(a)-h(s)\}
=\frac{2ps(s-a)\{U(s+a)+V(as-1)\}}
{D(1+a^2)(1+s^2)}.
\tag{A3.2}
$$

For all sufficiently small $\mu$ and $q$, $h$ is strictly decreasing on $[b,a]$, since

$$h'(s)=\frac{V(1-s^2)-2Us}{(1+s^2)^2}<0$$

uniformly on a support bounded away from zero. Consequently $f(s)<0$ for $s< a$. With

$$T=2Ua-V(1-a^2),\qquad d_\mu=f'(a)=\frac{2paT}{D(1+a^2)^2},$$

one has $T>0$ and $d_\mu\to d_0=4a^2/(1+a^2)^2>0$ as $\mu,q\to0$.

At zero frequency,

$$B_s(0)=\frac1{1+s^2}
\begin{pmatrix}1&2s&0\\-s/2&1&0\\0&0&1+s^2\end{pmatrix}.$$

The residue matrix before rescaling is

$$
R_\mu=\frac{E^Tw(a)n^TB_a(0)E}{a d_\mu}.
\tag{A3.3}
$$

Use the invertible amplitude change $S=\operatorname{diag}(q,1)$ and denote similar matrices by a tilde. Direct multiplication gives

$$
\widetilde C_g=\begin{pmatrix}0&2iq^2\\-i/2&0\end{pmatrix},\qquad
\widetilde R_\mu=\frac1T
\begin{pmatrix}
a(U+aV)&-2(U+aV)\\
-a(Ua-V)/2&Ua-V
\end{pmatrix}.
\tag{A3.4}
$$

In particular,

$$
\operatorname{tr}\widetilde R_\mu=1,\qquad
\det\widetilde R_\mu=0,\qquad
\operatorname{tr}(\widetilde C_g\widetilde R_\mu)=iA_\mu,
\tag{A3.5}
$$

where

$$A_\mu=\frac{U+aV-q^2a(Ua-V)}T
=\frac1{2a}+O(\mu+q^2).\tag{A3.6}$$

The trace identity follows because its numerator is exactly $T$; the determinant identity follows either from (A3.3) or by multiplication. These are exact identities for the loaded equilibrium. They remove the pure squared-logarithm term in the determinant expansion.

# A4. Logarithmic edge theorem

**Theorem A4.1 (local growing branch).** Fix $b,a,K$ as above and a probability density $\rho\in C^1([b,a])$ with $\rho_a:=\rho(a)>0$. Let $\mu\downarrow0$, choose $q=q(\mu)>0$ so that

$$\frac{q^2}{\mu L_\mu}\longrightarrow\ell,\qquad
L_\mu=\log(1/\mu),\qquad
0\le\ell<\frac{\rho_a}{4a},\tag{A4.1}$$

and use the exact alignment (A3.1). Then for all sufficiently small $\mu$, (A2.5) has a simple upper-half-plane zero $\lambda_\mu$ satisfying

$$
\frac{\lambda_\mu}{\sqrt{\mu L_\mu}}
\longrightarrow i\sqrt{\frac{\rho_a}{4a}-\ell}.
\tag{A4.2}
$$

For every sufficiently small fixed $\varepsilon>0$, the disk centered at $r\zeta_*$ with radius $\varepsilon r$, where $r=\sqrt{\mu L_\mu}$, contains exactly one simple root for all sufficiently small $\mu$. This is local uniqueness, not a count of the whole unstable spectrum.

## A4.1 Uniform endpoint extraction

Fix $0<\theta_0<\pi/2$ and a small $r_0>0$. Work in

$$\Sigma=\{\lambda:0<|\lambda|< r_0,\quad
\theta_0\le\arg\lambda\le\pi-\theta_0\}.$$

The principal logarithm is holomorphic on the open upper half-plane. We claim that

$$
\widetilde M_K(\lambda)
=-i\mu\rho_a\widetilde R_\mu\Log\lambda
+\mu H_{\mu,q,K}(\lambda),\qquad
\|H_{\mu,q,K}(\lambda)\|\le C,
\tag{A4.3}
$$

uniformly in $\Sigma$ and sufficiently small $\mu,q$. Here $K$ is fixed; $C$ may depend on $K$, the support, the density, and the sector. The remainder is holomorphic for $\operatorname{Im}\lambda>0$ where defined; analyticity at zero is not asserted.

First, every apparent $1/q$ in the integral cancels in the scaled coordinates. Writing $B=B_s(z)$, direct calculation gives

$$
S E^Tw(s)=
\binom{q^2w_x(s)-2p^2s h(a)/D}{w_y(s)},
\tag{A4.4}
$$

$$
n^T B E S^{-1}=\big(p(B_{xx}-B_{zz}),\ pB_{xy}\big),
\tag{A4.5}
$$

$$
S E^TBE S^{-1}=\begin{pmatrix}
q^2B_{xx}+p^2B_{zz}&q^2B_{xy}\\B_{yx}&B_{yy}
\end{pmatrix}.
\tag{A4.6}
$$

All coefficients and their required local derivatives are uniformly bounded. The dust poles stay below a fixed negative imaginary part because $s\in[b,a]$. Thus the velocity part of (A2.6) is $O(\mu)$.

Near $a$, $f'$ is uniformly positive. Set $t=-f(s)$; the inverse $s=s_\mu(t)$ has a uniformly bounded derivative on a fixed endpoint neighborhood. Away from that neighborhood, $-f(s)$ has a uniform positive lower bound, so the density contribution is also $O(\mu)$ after taking $r_0$ small enough.

Use the exact analytic decomposition

$$B_s(z)=B_s(0)+z C_s(z).$$

The quotient defining $C_s$ has a removable singularity at zero and is uniformly bounded in the region used here. Its contribution is $O(\mu)$. The remaining integral is

$$i\mu\int_0^{t_\mu}\frac{K G_\mu(t)}{\lambda+Kt}\,dt,$$

where

$$G_\mu(t)=\frac{\rho(s)}{s f'(s)}
S E^Tw(s)n^TB_s(0)E S^{-1}.$$

Both endpoints of the allowed range of $t_\mu$ are positive constants. Moreover

$$G_\mu(0)=\rho_a\widetilde R_\mu,\qquad
\|G_\mu(t)-G_\mu(0)\|\le Ct.$$

Since $|\lambda+Kt|\ge c_{\theta_0}(|\lambda|+Kt)$ in the sector, subtracting $G_\mu(0)$ leaves a bounded integral. The constant part is exactly

$$i\mu G_\mu(0)\{\Log(\lambda+Kt_\mu)-\Log\lambda\}.$$

The first logarithm is bounded. This proves (A4.3).

## A4.2 Determinant and root existence

For $t=-i\mu\rho_a\Log\lambda$, identities (A3.5) yield

$$\det(\lambda I_2-\widetilde C_g-t\widetilde R_\mu)
=\lambda^2-q^2-t\lambda-iA_\mu t.$$

The exact two-by-two determinant expansion after adding the bounded remainder in (A4.3) gives

$$
F(\lambda)=\lambda^2-q^2-\mu\rho_a A_\mu\Log\lambda
+i\mu\rho_a\lambda\Log\lambda
+O\!\left(\mu+\mu^2(1+|\Log\lambda|)\right).
\tag{A4.7}
$$

The constants are uniform in $q$. To see the remainder bound explicitly, the entries of the unperturbed matrix are $O(1+|\lambda|+|t|)$; the terms linear and quadratic in $\mu H$ are bounded respectively by $C\mu(1+|\lambda|+|t|)$ and $C\mu^2$.

Set $r=\sqrt{\mu L_\mu}$ and $\lambda=r\zeta$. On a small fixed closed disk centered at

$$\zeta_* = i\sqrt{\rho_a/(4a)-\ell},$$

contained in the upper half-plane,

$$\Log(r\zeta)=-\tfrac12L_\mu+\tfrac12\log L_\mu+\Log\zeta.$$

Divide (A4.7) by $\mu L_\mu$. Equations (A3.6) and (A4.1) give uniform convergence on that disk:

$$\frac{F(r\zeta)}{\mu L_\mu}
\longrightarrow\zeta^2-\ell+\frac{\rho_a}{4a}.$$

The limiting polynomial has exactly one simple zero in a sufficiently small disk about $\zeta_*$. It is bounded away from zero on the circle. Rouché's theorem therefore gives exactly one zero of the original determinant there, counted with multiplicity, for all small $\mu$. It is simple. Repeating with arbitrarily smaller circles proves (A4.2). Reconstruction in Section A2 shows that this is a genuine normal mode of the stated system. This completes the proof.

# A5. Vanishing edge density removes this enhancement

**Proposition A5.1 (tapering exclusion).** Keep fixed $b,a,K$ and exact edge alignment. Suppose instead that $\rho$ is integrable, nonnegative, normalized, and, near $a$,

$$\rho(s)\le C(a-s)^\alpha,\qquad\alpha>0.$$

Then $\widetilde M_K(\lambda)=O(\mu)$ uniformly on a fixed sector $\Sigma$ as above for all sufficiently small $\mu,q$; constants may depend on the support, $K$, the density bound, and that sector. Every zero in this sector and a fixed small frequency disk satisfies

$$|\lambda|=O(q+\sqrt\mu),\qquad
\operatorname{Im}\lambda=O(\sqrt\mu).\tag{A5.1}$$

In particular, when $q^2=o(\mu L_\mu)$ there is no zero in that sector with modulus comparable to $\sqrt{\mu L_\mu}$.

**Proof.** The only potentially singular integral is bounded by a constant times

$$\int_0^{t_0}\frac{Kt^\alpha}{|\lambda+Kt|}\,dt
\le C\int_0^{t_0}t^{\alpha-1}\,dt<\infty.$$

The rest of Section A4.1 applies. The determinant then satisfies

$$F(\lambda)=\lambda^2-q^2+O(\mu(1+|\lambda|)+\mu^2).$$

For a zero in a fixed disk, $|\lambda|^2\le q^2+C\mu$, which proves the first bound. Since $q$ is real,

$$|\lambda^2-q^2|=|\lambda-q|\,|\lambda+q|
\ge(\operatorname{Im}\lambda)^2,$$

which proves the growth bound. No existence or instability assertion is made for the tapered case. The sector restriction is essential to the stated uniform estimate and is not silently extended to the whole upper half-plane.

# A6. Interior cancellation and the order of approximations

**Proposition A6.1 (frozen-response identity).** For $s>0$ and $\operatorname{Im}\lambda>0$,

$$\int_{\mathbb R}\frac{B_s(\lambda-x)}{\lambda-x}\,dx=0.\tag{A6.1}$$

**Proof.** The spectral projectors $P_j$ of $C_d$, $j\in\{-1,0,1\}$, give

$$\frac{B_s(z)}z=\frac{i}{s}\sum_j\frac{P_j}{b_j}
\left(\frac1{z-b_j}-\frac1z\right),\qquad b_j=j-i/s.$$

The integrand is holomorphic above the real axis and decays quadratically. Closing the horizontal integration line in its upper half-plane proves the identity; absolute convergence follows from the same decay. The finite-dimensional projector expansion supplies an alternative direct antiderivative proof.

For comparison, a half-line has the nonzero value

$$\int_0^\infty\frac{B_s(\lambda-x)}{\lambda-x}\,dx
=\frac{i}{s}\sum_j\frac{P_j}{b_j}
\{\Log(\lambda-b_j)-\Log\lambda\}.$$

Its coefficient of $\Log\lambda$ is $B_s(0)$. The other half-line has the opposite sign. This is the distinction between an interior simple resonance and an aligned support edge.

As a bounded consequence, fix $\mu>0,q,Z$. Assume that all zeros of $f$ on the support are finitely many simple interior zeros, and that the density is smooth near them. On any compact subset of $\operatorname{Im}\lambda>0$,

$$M_K(\lambda)=-i\mu\left(\int_b^a\rho(s)/s\,ds\right)I_2
+O(\mu\log K/K).\tag{A6.2}$$

To prove this, partition the support into neighborhoods of the zeros and their complement. In each neighborhood use $x=Kf(s)$. The frozen density-response term vanishes by (A6.1); varying its coefficients changes the integrand by $O(|x|/K)$ times a quadratically decaying kernel, producing $O(\log K/K)$. Truncation of the frozen full-line integral has $O(1/K)$ tails. The velocity response is $O(\log K/K)$, and the complement is nonsingular. All estimates are uniform on the chosen compact set, whose distance from the real axis is positive.

The limiting determinant has roots only at $\pm q-i\mu\int\rho/s$. Consequently no unstable roots remain in that *fixed compact upper-half-plane set* at large $K$. This does not exclude roots approaching the real axis, roots whose real parts diverge, or support-edge branches. It does not continue the integral identity into the lower half-plane, where a pole crosses the integration line. Replacing $B_s(z)$ prematurely by $B_s(0)$ loses its decay and may destroy (A6.1).

# A7. Direct numerical checks

The accompanying [endpoint program](reproduction/endpoint_verify.py) evaluates (A2.6), rather than only the asymptotic scalar equation. It uses the exact equilibrium, the scaled matrices (A4.4)-(A4.6), and positive-growth root variables. For a uniform density on $[0.1,0.2]$ with $K=100$, we checked both $q=\mu$ and $q^2=3.125\mu L_\mu$.

For $q=\mu$, representative ratios of computed growth to the leading prediction $\sqrt{12.5\mu L_\mu}$ are:

| $\mu$ | Computed growth | Ratio to leading prediction |
|---|---:|---:|
| $10^{-4}$ | $8.86077044\times10^{-2}$ | 0.825807 |
| $10^{-8}$ | $1.35130297\times10^{-3}$ | 0.890522 |
| $10^{-14}$ | $1.86219330\times10^{-6}$ | 0.927679 |
| $10^{-20}$ | $2.26794315\times10^{-9}$ | 0.945267 |

Convergence is slow, as expected from the $\log L_\mu/L_\mu$ terms omitted in the leading asymptotic. These rows are finite-precision checks, not interval certificates or substitutes for Section A4.

An initial direct-$s$ quadrature became unreliable at $\mu=10^{-20}$ even though the nonlinear solver reported success; a tighter independent residual evaluation rejected those rows. The implemented coordinate $s=a-(a-b)e^{-u}$ resolves the endpoint layer and avoids subtracting nearly equal stopping times in the drift phase. The final records retain residuals and integration estimates. Solver success alone is not an acceptance criterion.


The reported integration estimate is measured before multiplication by $i\mu$ and does not include the finite upper-limit truncation. The exact edge alignment forces $Z\to\infty$ as $q\to0$. This need not require a divergent physical height: with $h=z_0/H$ fixed and $\epsilon$ defined by $\epsilon=\eta/(c_{\rm phys}\Omega)$, one has $Z=h/\epsilon$, so reducing radial pressure support can produce this path. This interpretation is not a proof of uniform convergence from the finite-sound-speed model to the incompressible appendix.


# References

1. J. Squire and P. F. Hopkins, *Resonant Drag Instability of Grains Streaming in Fluids*, Astrophysical Journal Letters **856**, L15 (2018). DOI: [10.3847/2041-8213/aab54d](https://doi.org/10.3847/2041-8213/aab54d). Author manuscript: [arXiv:1706.05020v5](https://arxiv.org/abs/1706.05020v5).
2. J. Squire and P. F. Hopkins, *Resonant drag instabilities in protoplanetary discs: the streaming instability and new, faster growing instabilities*, Monthly Notices of the Royal Astronomical Society **477**, 5011-5040 (2018). DOI: [10.1093/mnras/sty854](https://doi.org/10.1093/mnras/sty854). [arXiv:1711.03975v2](https://arxiv.org/abs/1711.03975v2).
3. S.-J. Paardekooper and H. Aly, *Resonant drag instabilities for polydisperse dust. I. The acoustic resonant drag instability*, Astronomy & Astrophysics **696**, A53 (2025). DOI: [10.1051/0004-6361/202453495](https://doi.org/10.1051/0004-6361/202453495). Author manuscript: [arXiv:2503.05359v1](https://arxiv.org/abs/2503.05359v1).
4. S.-J. Paardekooper and H. Aly, *Resonant drag instabilities for polydisperse dust. II. The streaming and settling instabilities*, Astronomy & Astrophysics **697**, A40 (2025). DOI: [10.1051/0004-6361/202453496](https://doi.org/10.1051/0004-6361/202453496). [arXiv:2503.09265v1](https://arxiv.org/abs/2503.09265v1).
5. H. Aly and S.-J. Paardekooper, *Non-linear evolution of the unstratified polydisperse dust settling instability*, Astronomy & Astrophysics **701**, A105 (2025). DOI: [10.1051/0004-6361/202554415](https://doi.org/10.1051/0004-6361/202554415). [arXiv:2507.10719v1](https://arxiv.org/abs/2507.10719v1).
6. S.-J. Paardekooper, C. P. McNally, and F. Lovascio, *Polydisperse streaming instability — II. Methods for solving the linear stability problem*, Monthly Notices of the Royal Astronomical Society **502**, 1579–1595 (2021). DOI: [10.1093/mnras/stab111](https://doi.org/10.1093/mnras/stab111). [arXiv:2101.04763v1](https://arxiv.org/html/2101.04763v1).
7. S.-J. Paardekooper, C. P. McNally, and F. Lovascio, *Polydisperse streaming instability — I. Tightly coupled particles and the terminal velocity approximation*, Monthly Notices of the Royal Astronomical Society **499**, 4223–4238 (2020). DOI: [10.1093/mnras/staa3162](https://doi.org/10.1093/mnras/staa3162). [arXiv:2010.01145v1](https://arxiv.org/html/2010.01145v1).
8. C. P. McNally, F. Lovascio, and S.-J. Paardekooper, *Polydisperse streaming instability — III. Dust evolution encourages fast instability*, Monthly Notices of the Royal Astronomical Society **502**, 1469–1486 (2021). DOI: [10.1093/mnras/stab112](https://doi.org/10.1093/mnras/stab112). [arXiv:2101.04761v1](https://arxiv.org/html/2101.04761v1).
9. J. Squire, S. Moroianu, and P. F. Hopkins, *The acoustic resonant drag instability with a spectrum of grain sizes*, Monthly Notices of the Royal Astronomical Society **510**, 110–130 (2022). DOI: [10.1093/mnras/stab3377](https://doi.org/10.1093/mnras/stab3377). [arXiv:2110.11422v2](https://arxiv.org/html/2110.11422v2).

10. S. Tanaka, S. Garmon, and T. Petrosky, *Nonanalytic enhancement of the charge transfer from adatom to one-dimensional semiconductor superlattice and optical absorption spectrum*, Physical Review B **73**, 115340 (2006). DOI: [10.1103/PhysRevB.73.115340](https://doi.org/10.1103/PhysRevB.73.115340). [Author manuscript](https://arxiv.org/abs/cond-mat/0601463).
11. I. Sela, J. Aisenberg, T. Kottos, A. Elgart, and D. Cohen, *Anomalous decay of a prepared state due to non-Ohmic coupling to the continuum*, Physical Review E **81**, 036219 (2010). DOI: [10.1103/PhysRevE.81.036219](https://doi.org/10.1103/PhysRevE.81.036219). [Author manuscript](https://arxiv.org/abs/1003.1645).
12. G. I. Hagstrom and P. J. Morrison, *On Krein-Like Theorems for Noncanonical Hamiltonian Systems with Continuous Spectra: Application to Vlasov-Poisson*, Transport Theory and Statistical Physics **39**, 466–501 (2010 volume; published online 2011). DOI: [10.1080/00411450.2011.566484](https://doi.org/10.1080/00411450.2011.566484). [Author-hosted published paper](https://web2.ph.utexas.edu/~morrison/10TTSP_morrison.pdf).
13. S. Terrab and S. Pankavich, *Global sensitivity analysis of plasma instabilities via active subspaces*, Communications in Nonlinear Science and Numerical Simulation **134**, 107994 (2024). DOI: [10.1016/j.cnsns.2024.107994](https://doi.org/10.1016/j.cnsns.2024.107994).
