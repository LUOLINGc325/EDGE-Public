---
title: "Relaxation constraints on entropy skewness in reversible-gated diffusion"
subtitle: "Sharp bounds, smooth finite-time realizations, and an occupation-bias counterexample"
author: "Collaborative theoretical research manuscript"
date: "29 November 2026"
lang: en
---

# Abstract

A reversible conformational coordinate can modulate a driven mobility without contributing a stationary irreversible current of its own. The resulting entropy current has correlated increments. For this class we prove a sharp constraint on the third cumulant rate using the mean entropy rate, the excess variance rate, and the spectral gap of the gate. If these quantities are respectively \(\sigma>0\), \(W>0\), and \(\gamma>0\), then

\[
C_3\ge 6W+\frac{3W^2}{2\sigma}-\frac{3\sigma W}{\gamma}.
\]

The bound applies to arbitrary bounded positive activities of stationary reversible gates with an \(L^2\) spectral gap; it is not restricted to a single relaxation mode. Smooth, strictly elliptic diffusions on a fixed two-dimensional torus approach the bound while keeping all three constraints exact. For a single activity mode with decay rate \(\lambda\), we also determine the sharp finite-time lower envelope. The smooth sharpness family preserves the entire mean and variance curves, and its activity decay rate is proved to equal the actual gate gap along a tail of the sequence. A sphere-gated model gives an explicit finite-parameter counterexample to the proposed universal below-mean occupation bias: its expected above-mean occupation fraction exceeds \(817/1600\). These statements retain the detailed fluctuation theorem and the parabolic cumulant-generating-function bound. They identify which additional relaxation information constrains a third cumulant, and why a positive variance constraint alone does not determine its sign.

**Scope.** The spectral gap is that of the autonomous reversible gate, not the full driven generator. The finite-time sharp envelope requires an exact activity eigenfunction. In a general model its decay rate need not equal the gate gap; Section 6.4 proves that equality for the smooth sharpness sequence. Ellipticity holds for each model, without a common constant over the limiting family. A separate Jacobi construction provides a simpler continuous, boundary-degenerate realization. This is a theoretical manuscript, without experimental validation or external peer review.

# 1. Research question and relation to prior work

Conformational modulation of mobility is a useful mathematical setting for transport in theoretical chemistry. A driven coordinate moves rapidly or slowly according to an autonomous equilibrium gate. The basic random-diffusivity equation and its conditional Gaussian representation are established constructions; Wang and Chen [3], for example, study the same fluctuation-dissipation-consistent forcing structure. We use this structure to ask a more constrained question: how much can the third entropy cumulant vary when both dissipation and noise have already been measured, and what additional relaxation measurement gives a sharp restriction?

The immediate open-question target is the finite-time occupation conjecture in Manikandan et al. [1], Section III, printed page 043067-5. The authors explicitly acknowledge that they have not proved the positivity of \(1/2-\mathbb E T_+(T)\) in a general setting. Here

\[
T_+(T)=\frac1T\int_0^T\mathbf1_{\{S_s>\mathbb ES_s\}}\,ds.
\tag{1.1}
\]

This is a time fraction, not the probability of being above the mean at the final observation time. Our finite-parameter construction addresses (1.1) directly. It does not decide the distinct conjecture concerning the time of the global maximum. It disproves an unrestricted universal interpretation of the occupation claim, without claiming that the examples or experimental measurements in [1] were incorrect.

Negative entropy skewness is already known. Salazar [4] derives distributional restrictions compatible with negative skewness under a detailed fluctuation theorem. Padmanabha et al. [5] exhibit sign changes of an entropy third cumulant in a run-and-tumble jump model. Classical work by Frankel [6] studies long-time skewness in Brownian sedimentation; its full text was not obtained in this investigation, so we do not claim originality for the sphere model's long-time dispersion mechanism. An unrefereed 2026 public manuscript [9] gives unbounded negative thermal-current cumulant ratios and a product amplification construction. Those results rule out broad priority claims for negative skewness or for uncontrolled negative divergence.

Our positive comparison is with two different kinds of fluctuation constraint. Delvenne and Van Brandt [2] determine moment restrictions for thermodynamically consistent white-noise output, with stationary independent increments. Their third-cumulant result does not apply to a correlated gate output. Bakewell-Smith et al. [7] derive general upper bounds for trajectory fluctuations in jump processes. Vo, Dechant and Saito [8] connect variance upper bounds to entropy production and a symmetrized spectral gap. Thus using relaxation to constrain fluctuations is established. The candidate increment here is the exact lower boundary for a third entropy cumulant in the reversible-gating class, together with constrained continuous realizations and a full-time smooth envelope. We make no claim that the same boundary holds for all nonequilibrium diffusions or that a literature search proves global priority.

Several mathematical ingredients also have explicit antecedents. Lezaud [12] develops reduced-resolvent expansions and spectral-gap bounds for Markov additive functionals. The static nonnegative-variable third-moment inequality used in Section 6 is established, for example in Meer and Weeks [13], which credits earlier work by Smołalski. Its single-eigenmode time rescaling is not a new static inequality. Pigolotti et al. [14] introduce entropic-time drift-diffusion and a Fano relation in a broader thermodynamic setting. Our independent gate makes conditioning on that clock particularly simple; it does not originate the random-clock idea. The substantive question is the constrained dynamic infimum, its actual-gap realization, and the finite-time smooth realizability.

# 2. Model, entropy, and the random clock

## 2.1 Stationary gate and driven coordinate

Let \(Y_t\) be a stationary, conservative Markov process with invariant probability law \(\pi\), with a progressively measurable activity process \(a(Y_t)\). Its strongly continuous semigroup \(P_t\) is self-adjoint on \(L^2(\pi)\). Let the measurable activity \(a\) satisfy

\[
0< a_{\min}\le a(y)\le a_{\max}< \infty,
\qquad \sigma:=\mathbb E_\pi a>0.
\tag{2.1}
\]

Every particular physical example below satisfies (2.1), though the positive lower bound need not remain uniform over a sequence of models. Let \(B\) be a Brownian motion independent of the entire gate, and start \(X_0\) uniformly on a circle, independently. In units where temperature and the driving force equal one, define the continuous lift by

\[
dX_t=a(Y_t)\,dt+\sqrt{2a(Y_t)}\,dB_t.
\tag{2.2}
\]

The physical coordinate is \(X_t\) modulo the circumference; all increments in this paper refer to its continuous lift, including winding. The invariant joint law is the product of the uniform circle law and \(\pi\). The gate is autonomous: there is no feedback from \(X\) into \(Y\).

For a force \(F\ne0\) and mobility \(D\), one instead has \(dX=FD\,dt+\sqrt{2D}\,dB\), entropy \(S=F\Delta X\), and activity \(a=F^2D\). All results reduce to the normalization above.

## 2.2 The current is total stationary path entropy

**Proposition 2.1 (path entropy).** With all coordinates even under time reversal, the logarithmic ratio of the stationary forward path law to its time reverse is

\[
S_t=X_t-X_0.
\tag{2.3}
\]

**Proof.** The gate path law is invariant under reversal. Conditional on a gate path, the coordinate has time-dependent diffusivity \(a(Y_s)\) and drift \(+a(Y_s)\). Its circle density is uniform at every time. Reversing the stationary joint path changes the coordinate drift to \(-a(Y_s)\), after reversing the gate path, and leaves the reversible gate unchanged. The two conditional laws have the same quadratic variation \(2a(Y_s)ds\). Their drift difference divided by that quadratic-variation rate is one. The Girsanov log likelihood is therefore

\[
\int_0^t\frac{a-(-a)}{2a}\,dX_s
-\frac12\int_0^t\frac{a^2-(-a)^2}{2a}\,ds
=X_t-X_0.
\]

Boundedness of \(a\) ensures the required exponential integrability, and positivity ensures equivalence of the coordinate path measures. Applying the conditional calculation and integrating over the reversible gate proves the statement for the full path law. For the Jacobi examples this argument uses reversibility of the path measure directly, so no singular potential boundary term has to be evaluated. In a smooth potential representation the gate's medium-entropy boundary term cancels its stationary system-entropy boundary term; the medium term alone need not vanish on a path. \(\square\)

For a smooth gate, (2.2) has no missing noise-induced coordinate drift: the derivative of the coordinate diffusion coefficient in the coordinate direction is zero. Dependence on the other, independently driven coordinate does not change that fact.

## 2.3 Conditional Gaussian law and cumulants

Set

\[
A_t=\int_0^t a(Y_s)\,ds.
\]

Independence of \(B\) gives, conditional on the gate path,

\[
S_t\mid Y_{[0,t]}\sim N(A_t,2A_t),
\qquad K_{S_t}(z)=K_{A_t}(z+z^2).
\tag{2.4}
\]

All the generating functions exist for real \(z\), because \(A_t\) lies in a compact interval. Differentiating at zero yields

\[
\begin{split}
\kappa_1(S_t)&=\sigma t,\\
\kappa_2(S_t)&=2\sigma t+\operatorname{Var}(A_t),\\
\kappa_3(S_t)&=6\operatorname{Var}(A_t)+\kappa_3(A_t).
\end{split}
\tag{2.5}
\]

The conditional Gaussian density satisfies \(p(s\mid A)/p(-s\mid A)=e^s\). Integrating preserves this identity, so \(p_t(s)=e^s p_t(-s)\) and \(\mathbb E e^{-S_t}=1\). Jensen's inequality also gives

\[
K_{S_t}(z)\ge \sigma t(z+z^2),\qquad z\in\mathbb R.
\tag{2.6}
\]

Equations (2.5)--(2.6) allow a negative third cumulant. A pointwise inequality between analytic functions does not order their Taylor coefficients individually. In particular, a strictly positive quadratic difference can dominate either sign of its cubic term near zero. The negative examples below retain the entire bound (2.6), not just its quadratic consequence.

# 3. A general spectral-gap bound

Assume the gate has a spectral gap of at least \(\gamma>0\): for every centered \(u\in L^2(\pi)\),

\[
\|P_tu\|_2\le e^{-\gamma t}\|u\|_2.
\tag{3.1}
\]

Write \(g=a-\sigma\), and define the convergent Bochner integral

\[
h=\int_0^\infty P_sg\,ds=(-L)^{-1}g,
\qquad W=2\langle g,h\rangle.
\tag{3.2}
\]

Here \(L\) is the gate generator on centered functions. Nonconstant \(a\) implies \(W>0\); constant activity gives \(W=C_3=0\). The quantity \(W\) is the long-time variance rate in excess of the Brownian contribution \(2\sigma\).

**Theorem 3.1 (sharp rate inequality).** Under (2.1) and (3.1), the first three entropy cumulant rates exist and satisfy

\[
C_1=\sigma,\quad C_2=2\sigma+W,\quad
C_3=6W+6\mathbb E_\pi[g h^2],
\tag{3.3}
\]

and, for \(W>0\),

\[
\boxed{C_3\ge B(\sigma,W,\gamma)
:=6W+\frac{3W^2}{2\sigma}-\frac{3\sigma W}{\gamma}.}
\tag{3.4}
\]

Every strictly positive activity has a strict inequality in (3.4). The right side is nevertheless the exact infimum at any prescribed \((\sigma,W,\gamma)\), already among smooth, strictly elliptic models on the closed torus constructed in Section 6.4, each with actual gate gap \(\gamma\). Section 4 gives a simpler continuous Jacobi realization as well.

The strictness assertion here concerns \(W>0\); constant activity has \(W=C_3=0\).

## 3.1 Rate identities without spectral perturbation

Put \(I_t=A_t-\sigma t\). Stationarity gives

\[
\operatorname{Var}(I_t)
=2\int_0^t(t-u)\langle g,P_ug\rangle\,du.
\tag{3.5}
\]

The integrand is dominated by \(\|g\|_2^2e^{-\gamma u}\), so division by \(t\) and dominated convergence give the variance rate \(W\).

For three ordered times with gaps \(u,v\), the Markov property and reversibility give

\[
\mathbb E[g(Y_0)g(Y_u)g(Y_{u+v})]
=\langle P_ug,\,gP_vg\rangle.
\tag{3.6}
\]

This expression has absolute value at most
\(\|g\|_\infty\|g\|_2^2e^{-\gamma(u+v)}\). The time diagonals have measure zero. Integrating the six time orderings yields

\[
\frac{\kappa_3(I_t)}t
=6\int_{\substack{u,v\ge0\\u+v\le t}}
\left(1-\frac{u+v}{t}\right)
\langle P_ug,gP_vg\rangle\,du\,dv
\longrightarrow6\langle h,gh\rangle.
\tag{3.7}
\]

The integrable bound just given justifies both this limit and the two Bochner integrations. Combining with (2.5) proves (3.3). No compact-resolvent assumption, analyticity of a scaled generating function, or differentiability of \(g\) is needed.

## 3.2 Weighted positivity and relaxation

The function \(h\) is centered and satisfies \(-Lh=g\). Consequently

\[
\mathbb E[ah]=\mathbb E[gh]=W/2.
\]

Weighted Cauchy--Schwarz and the gap inequality respectively give

\[
\mathbb E[ah^2]\ge\frac{W^2}{4\sigma},
\qquad
\mathbb E[h^2]\le\frac{\langle h,-Lh\rangle}{\gamma}
=\frac{W}{2\gamma}.
\tag{3.8}
\]

Since \(\mathbb E[gh^2]=\mathbb E[ah^2]-\sigma\mathbb E[h^2]\), insertion into (3.3) proves (3.4). Weighted equality would require \(h\) constant wherever \(a>0\). For a strictly positive activity this makes \(h\) constant almost surely, hence zero, contradicting \(W>0\). This proves strictness. The relaxation inequality itself may attain equality if \(g\) is a lowest eigenmode. \(\square\)

**Corollary 3.2 (sharp existence boundary).** Within the class of strictly positive, continuous reversible-gated models with prescribed \(\sigma,W,\gamma\), a negative third cumulant rate is possible if and only if

\[
\gamma< \frac{2\sigma^2}{4\sigma+W}.
\tag{3.9}
\]

Indeed, the reverse inequality makes (3.4) nonnegative, whereas the sharpness family approaches a negative bound when (3.9) holds. This is an existence criterion over the constrained class, not a claim that every model below that gap has negative skewness. At equality in (3.9), all strictly positive members have \(C_3>0\), with infimum zero.

# 4. Continuous sharpness at the actual gate gap

Fix \(\sigma,W,\gamma>0\) and put \(v=\gamma W/2\). Choose \(0< r< \sigma\) and \(s>0\). Define

\[
p=\frac{(\sigma-r)^2}{(\sigma-r)^2+v(s+1)},
\quad b=\frac{\sigma-r}{p},\quad
\alpha=sp,\quad\beta=s(1-p).
\tag{4.1}
\]

Let the gate be the stationary Jacobi diffusion on \([0,1]\),

\[
dY_t=\frac\gamma s(\alpha-sY_t)dt
+\sqrt{\frac{2\gamma}sY_t(1-Y_t)}\,dB_t^{(y)},
\tag{4.2}
\]

with the standard conservative solution and invariant \(\operatorname{Beta}(\alpha,\beta)\) law. Its activity is \(a(Y)=r+bY\).

For all \(\alpha,\beta>0\), the SDE has a continuous conservative solution on the closed interval [11, Section 2.1]. The inward drifts at the endpoints and the square-root coefficient specify the usual nonsticky Jacobi process; endpoints can be accessible when parameters are small. The invariant density can diverge there, and the diffusion coefficient vanishes there. We do not describe this construction as uniformly elliptic or as a smooth diffusion on a compact manifold without boundary.

To verify reversibility, write the generator in divergence form with its Beta density. Integration by parts for polynomials has vanishing boundary term, since \(y(1-y)\pi(y)\) is proportional to \(y^\alpha(1-y)^\beta\). The orthogonal Jacobi polynomials form a complete basis in \(L^2(\pi)\); the degree-\(n\) eigenvalue of \(-L\) is

\[
\gamma_n=\frac\gamma s n(n+s-1),\qquad n=0,1,2,\ldots.
\tag{4.3}
\]

One can verify (4.3) without an explicit polynomial formula: the generator preserves each polynomial-degree subspace, has the stated leading coefficient, and is self-adjoint; Gram--Schmidt then makes the degree-\(n\) orthogonal polynomial an eigenfunction. Polynomial density gives completeness. Thus \(\gamma_1=\gamma\) is the actual gap, and \(Y-p\) is its eigenfunction. Standard Jacobi process constructions and the polynomial spectral representation are also discussed in [10].

The stationary moments satisfy

\[
\mathbb EY=p,\qquad
\operatorname{Var}(Y)=\frac{p(1-p)}{s+1}.
\]

Hence (4.1) gives exactly \(\mathbb Ea=\sigma\), \(\operatorname{Var}(a)=v\), and \(W=2v/\gamma\) for every \((r,s)\). The centered third moment is

\[
m_3=\mathbb E(a-\sigma)^3
=\frac{2(1-2p)b^3p(1-p)}{(s+1)(s+2)}.
\tag{4.4}
\]

Let \(r,s\downarrow0\), for example \(r=\sigma/n\), \(s=1/n\), \(n\ge2\). Then

\[
p\to\frac{\sigma^2}{\sigma^2+v},\qquad
m_3\to\frac{v^2}{\sigma}-\sigma v.
\tag{4.5}
\]

Because the activity is an eigenfunction after centering, \(h=(a-\sigma)/\gamma\). Its third cumulant rate therefore converges to

\[
6W+\frac{6}{\gamma^2}
\left(\frac{v^2}{\sigma}-\sigma v\right)
=B(\sigma,W,\gamma).
\]

All constraints stay exact before taking the limit. Every member has strictly positive bounded activity and continuous gate paths. The limiting two-point stationary activity law is only a description of the infimum, not a substitution of a jump process for a diffusion. Proposition 2.1 applies to each member through stationary gate path reversibility.

# 5. Exact finite-time formula for one activity mode

Assume now that \(g=a-\sigma\) is an eigenfunction:

\[
P_tg=e^{-\lambda t}g,\qquad
v=\mathbb Eg^2>0,\quad m_3=\mathbb Eg^3,
\tag{5.1}
\]

where \(\lambda>0\) need not be the gate's smallest eigenvalue. Define

\[
f(x)=x-1+e^{-x},\qquad
j(x)=x-2+(x+2)e^{-x},\qquad
q=-\frac{m_3}{2v\lambda}.
\tag{5.2}
\]

**Theorem 5.1 (full-time formula and unique crossing).** At every \(t>0\),

\[
\begin{split}
\kappa_1(S_t)&=\sigma t,\\
\kappa_2(S_t)&=2\sigma t+\frac{2v}{\lambda^2}f(\lambda t),\\
\kappa_3(S_t)&=\frac{12v}{\lambda^2}
\big[f(\lambda t)-qj(\lambda t)\big].
\end{split}
\tag{5.3}
\]

If \(q\le1\), the third cumulant is strictly positive at all positive times. If \(q>1\), there is exactly one positive zero, before which it is positive and after which it is negative. Standardized skewness has the same sign because the variance is positive.

**Proof.** Equations (3.5)--(3.6) become

\[
\mathbb E[g(Y_u)g(Y_v)]=v e^{-\lambda(v-u)},
\quad
\mathbb E[g(Y_u)g(Y_v)g(Y_w)]
=m_3e^{-\lambda(w-u)}
\]

for \(u\le v\le w\). Integration gives

\[
\operatorname{Var}(A_t)=\frac{2v}{\lambda^2}f(\lambda t),
\qquad
\kappa_3(A_t)=\frac{6m_3}{\lambda^3}j(\lambda t),
\]

and (2.5) gives (5.3). For \(x>0\), the integral formulas

\[
f(x)=\int_0^x(x-u)e^{-u}du,
\qquad j(x)=\int_0^x(x-u)u e^{-u}du
\]

give positivity. Also \(f-j=1-(x+1)e^{-x}>0\), and direct differentiation gives

\[
j'f-jf'=e^{-x}(2\cosh x-2-x^2)>0.
\tag{5.4}
\]

The strict inequality follows by differentiating twice or expanding the even exponential series. Thus \(j/f\) increases strictly from zero to one as \(x\) increases from zero to infinity. Solving \(j/f=1/q\) proves the classification. \(\square\)

As an example, \(q=2\) gives a unique zero \(x\approx2.149125799907\), with a rigorous bracket \(2< x< 3\). At generic \(q\ne1\), standardized skewness decays as \(t^{-1/2}\) at large time. At \(q=1\), the third cumulant tends a positive constant and the decay is \(t^{-3/2}\). These statements concern each fixed model.

# 6. A smooth sharp finite-time envelope

Fix \(\sigma,W,\lambda>0\), where now \(W=2v/\lambda\). Among strictly positive single-mode activities, the established static moment inequality [13]

\[
(\mathbb Ea^2)^2\le\mathbb Ea\,\mathbb Ea^3
\]

implies

\[
m_3\ge\frac{v^2}{\sigma}-\sigma v,
\qquad
q\le q_{\max}:=\frac{\sigma}{2\lambda}-\frac{W}{4\sigma}.
\tag{6.1}
\]

The inequality is strict for a positive nonconstant activity. The following theorem shows that its infimum is realizable within smooth compact diffusion, not merely among abstract two-point activity laws.

**Theorem 6.1 (smooth full-time infimum).** Consider smooth, strictly positive, uniformly elliptic diffusions on \(\mathbb S^1\times\mathbb S^1\) of the form (2.2), with a reversible gate and a single-mode activity satisfying the prescribed \((\sigma,W,\lambda)\). The first two cumulants are fixed for the entire class:

\[
\kappa_1(S_t)=\sigma t,\qquad
\kappa_2(S_t)=2\sigma t+\frac W\lambda f(\lambda t).
\tag{6.2}
\]

At each \(t>0\), the exact infimum is

\[
\boxed{\inf\kappa_3(S_t)
=\frac{6W}{\lambda}
\big[f(\lambda t)-q_{\max}j(\lambda t)\big].}
\tag{6.3}
\]

The corresponding rate infimum is \(B(\sigma,W,\lambda)\). Neither infimum is attained, and one smooth family approaches them all while preserving (6.2) exactly. Section 6.4 proves, additionally, that the actual gate gap equals \(\lambda\) for every sufficiently late member of this family.

## 6.1 Inverse construction of the gate

Let \(\rho\) be a smooth, positive, even, periodic probability density on the circle, and let \(\mu=\int\cos\theta\rho(\theta)d\theta\). For \(0< \theta< \pi\), set

\[
H(\theta)=\int_0^\theta(\cos u-\mu)\rho(u)du,
\qquad K(\theta)=\frac{\lambda H(\theta)}{\rho(\theta)\sin\theta}.
\tag{6.4}
\]

The centered integrand has zero half-circle integral. Because \(\cos\theta-\mu\) changes sign exactly once, \(H\) is strictly positive inside that half-circle and vanishes at its ends. The even periodic extension of \(K\) is smooth and positive, with

\[
K(0)=\lambda(1-\mu),\qquad K(\pi)=\lambda(1+\mu).
\tag{6.5}
\]

For completeness, near each endpoint the numerator and sine factor are smooth odd functions with nonzero first derivative; division extends smoothly and evenly. At zero this follows explicitly from \(H(\theta)/\theta=\int_0^1(\cos(s\theta)-\mu)\rho(s\theta)ds\). Evenness about \(\pi\) follows from periodicity and evenness about zero. Positivity and compactness give a strictly positive minimum for each member.

The generator

\[
L_\rho u=\frac1\rho\frac d{d\theta}
\left(K\rho\frac{du}{d\theta}\right)
\tag{6.6}
\]

is reversible in \(L^2(\rho)\), and differentiating (6.4) gives
\(L_\rho(\cos\theta-\mu)=-\lambda(\cos\theta-\mu)\).
It defines a smooth elliptic circle diffusion. Coupling it to (2.2) gives the required torus model.

## 6.2 A density family with exact moment constraints

For \(0< r< 1\), let

\[
P_r(\theta)=\frac{1-r^2}{2\pi(1-2r\cos\theta+r^2)},
\qquad
\rho_{r,p}(\theta)=pP_r(\theta)+(1-p)P_r(\theta-\pi).
\tag{6.7}
\]

The uniformly convergent Fourier series of \(P_r\) gives, for \(Z=\cos\Theta\),

\[
\mu=\mathbb EZ=r(2p-1),\quad
\mathbb EZ^2=(1+r^2)/2,\quad
\mathbb EZ^3=\mu(3+r^2)/4.
\tag{6.8}
\]

Write \(v=\lambda W/2\), \(R=v/\sigma^2\), and \(M=(1-R)/(1+R)\). For small \(h>0\), choose

\[
r=\sqrt{1-h^2},\quad \mu=M-h,\quad
p=\tfrac12(1+\mu/r),\quad
w=(1+r^2)/2-\mu^2,\quad b=\sqrt{v/w},
\tag{6.9}
\]

and set \(a(\theta)=\sigma+b(\cos\theta-\mu)\).
For example, it is enough to take

\[
0< h< \min\{(1-|M|)/4,\,1/(3+2R)\}.
\tag{6.10}
\]

These inequalities ensure \(|\mu|< r< 1\), so \(p\in(0,1)\) and \(w>0\). The activity is strictly positive because

\[
w-R(1+\mu)^2=2h-(3/2+R)h^2>0,
\]

which is precisely \(\sigma>b(1+\mu)\). Its mean, variance and exact decay rate are \(\sigma,v,\lambda\) for every \(h\). Its centered third moment is

\[
m_{3,h}=b^3\left[2\mu^3-\frac{\mu(3+5r^2)}4\right]
\longrightarrow \frac{v^2}{\sigma}-\sigma v.
\tag{6.11}
\]

Substitution into (5.3) proves (6.3); convergence is uniform on compact time intervals. The moment inequality is strict for each positive nonconstant activity, proving nonattainment. Every member is smooth and uniformly elliptic, but no common ellipticity or coefficient bound over the limiting family is asserted. \(\square\)

## 6.3 Sharp time and sign boundaries

Negative skewness at some finite time is possible in this smooth class exactly when

\[
\lambda< \frac{2\sigma^2}{4\sigma+W}.
\tag{6.12}
\]

When this holds, let \(x_*\) be the unique positive solution of
\(f(x_*)=q_{\max}j(x_*)\), and put \(\tau_*=x_*/\lambda\).
Every member has positive third cumulant for \(0< t\le\tau_*\). At each \(t>\tau_*\), some member of the family has a negative third cumulant. Thus \(\tau_*\) is an unattained infimum of achievable sign-change times. This follows directly from the strict envelope inequality and its smooth approximation. It is not a bound for arbitrary multimode gates.

## 6.4 Full spectral control of the smooth sharpness family

**Theorem 6.2 (actual-gap smooth sharpness).** For the sequence (6.7)--(6.10), the smallest positive eigenvalue of \(-L_\rho\) is exactly \(\lambda\) for all sufficiently small \(h>0\). Consequently Theorem 3.1 is sharp within the smooth, strictly elliptic closed-torus class at exactly fixed \(\sigma,W,\gamma\), by taking \(\lambda=\gamma\).

**Proof.** We give the spectral argument for the slightly more general limit \(r\uparrow1\), \(p\to p_0\in(0,1)\), so \(\mu=r(2p-1)\to M\in(-1,1)\), with fixed \(\lambda\). Reflection commutes with the generator, splitting the circle spectrum into even and odd sectors. On \([0,\pi]\) the even sector has Neumann boundary conditions and the odd sector has Dirichlet conditions. Conversely, reflected interval eigenfunctions yield periodic eigenfunctions, so these two spectra exhaust the circle spectrum.

For each member, the interval problem is regular, with positive smooth weights \(\rho\) and \(c=K\rho\). The Neumann eigenfunction \(\cos\theta-\mu\) has exactly one interior zero. The regular Sturm oscillation theorem [15, Theorem 5.17] therefore makes its eigenvalue \(\lambda\) the first positive Neumann eigenvalue. It remains to exclude a lower odd eigenvalue.

Write \(\delta=1-r\) and define

\[
H_0(\theta)=\int_0^\theta\frac{du}{c(u)},\quad
H_\pi(\theta)=\int_\theta^\pi\frac{du}{c(u)},\quad
\mathcal B_\delta=\int_0^\pi\rho(\theta)
\min\{H_0(\theta),H_\pi(\theta)\}\,d\theta.
\tag{6.13}
\]

Weighted Cauchy--Schwarz from either endpoint gives, for \(u\in H^1_0(0,\pi)\),

\[
|u(\theta)|^2\le
\left(\int_0^\pi c|u'|^2\right)
\min\{H_0(\theta),H_\pi(\theta)\}.
\]

Thus the first Dirichlet eigenvalue satisfies
\(\lambda_{D,1}\ge\mathcal B_\delta^{-1}\). We now show \(\mathcal B_\delta=O(\delta)\), with constants allowed to depend on the fixed \(p_0,M,\lambda\).

Choose \(|M|< m< 1\) and \(p_*>0\) so that eventually \(|\mu|\le m\), \(p\in[p_*,1-p_*]\) and \(r\ge1/2\). Set
\(\eta=\arccos((1+m)/2)\) and \(\kappa=(1-m)/2\).
On \([0,\eta]\), \(\cos\theta-\mu\ge\kappa\); on \([\pi-\eta,\pi]\), \(\mu-\cos\theta\ge\kappa\). The elementary estimates

\[
\frac1{2\pi}\frac{\delta}{\delta^2+\theta^2}
\le P_r(\theta)\le
\frac\pi2\frac{\delta}{\delta^2+\theta^2}
\qquad(0\le\theta\le\pi)
\tag{6.14}
\]

follow from the denominator \(\delta^2+2r(1-\cos\theta)\), the numerator \(\delta(1+r)\), and
\(2\theta^2/\pi^2\le1-\cos\theta\le\theta^2/2\).
For the primitive \(H\) in (6.4), these bounds imply

\[
H(\theta)\ge c_1\arctan(\theta/\delta)
\quad(0\le\theta\le\eta),\qquad
c_1=\kappa p_*/(2\pi)>0.
\tag{6.15}
\]

The analogous estimate near \(\pi\) uses \(\pi-\theta\). Since \(H\) increases then decreases, it is at least \(c_1\pi/4\) in the central interval for \(\delta\le\eta\). Using
\(\arctan z\ge z/(1+z)\), \(\sin\theta\le\theta\), and \(c=\lambda H/\sin\theta\), we obtain

\[
\frac1{c(\theta)}\le\frac{\delta+\theta}{\lambda c_1}
\quad(0< \theta\le\eta),
\qquad
H_0(\theta)\le C(\delta\theta+\theta^2).
\tag{6.16}
\]

The symmetric bounds hold near \(\pi\). In the central interval, \(1/c\) is uniformly bounded; hence \(H_0,H_\pi\) are uniformly bounded on the whole interval. Near zero, the other Poisson peak is a fixed distance away, so

\[
\rho(\theta)\le C\left(\frac\delta{\delta^2+\theta^2}+\delta\right).
\]

Multiplying by (6.16), and using
\(\delta\theta\le(\delta^2+\theta^2)/2\), gives
\(\rho(\theta)H_0(\theta)\le C'\delta\). The corresponding product near \(\pi\) has the same bound. In the central interval \(\rho\le C\delta\) and the resistance functions are uniformly bounded. Integrating proves \(\mathcal B_\delta\le C''\delta\to0\).

It follows that \(\lambda_{D,1}\to\infty\), while the first positive even-sector eigenvalue remains exactly \(\lambda\). For all sufficiently late members the full gate gap is therefore \(\lambda\). In (6.9), \(p\to(1+M)/2\in(0,1)\); all the hypotheses apply. Taking \(\lambda=\gamma\) and using (6.11) gives the claimed constrained smooth infimum. This controls the spectrum of the gate alone. \(\square\)

# 7. No bound from the first two long-time rates alone

The role of the relaxation constraint can also be demonstrated with a particularly simple smooth torus family. Take

\[
\rho(\theta)=\frac{1+\tfrac12\cos\theta}{2\pi},\quad
K(\theta)=\lambda\frac{7+2\cos\theta}{8+4\cos\theta},\quad
B_\theta(\theta)=-\frac{\lambda\sin\theta}{4+2\cos\theta}.
\tag{7.1}
\]

The gate SDE has drift \(B_\theta\) and noise \(\sqrt{2K}\). Directly, \((K\rho)'=B_\theta\rho\), and \(L(\cos\theta-1/4)=-\lambda(\cos\theta-1/4)\). Under \(\rho\), the centered cosine has variance \(7/16\) and third moment \(-5/32\).

Choose \(0< b< 4\sigma/5\), activity
\(a=\sigma+b(\cos\theta-1/4)\), and \(\lambda=7b^2/(8W)\). Then every model is smooth and elliptic on the torus, and

\[
C_1=\sigma,\qquad C_2=2\sigma+W,\qquad
C_3=6W-\frac{60W^2}{49b}\longrightarrow-\infty.
\tag{7.2}
\]

The limit is taken after defining each model's long-time rate. The activity becomes nearly constant while the gate becomes slow enough to keep its integrated covariance fixed. The gate's actual gap tends to zero with its overall speed; therefore (7.2) does not contradict Section 3. Nor does it hold the entire finite-time variance curve fixed as \(b\) varies. Prior jump-process constructions already motivate this sort of divergence [9]; the purpose of (7.2) is an explicit smooth, two-dimensional, full-entropy realization with exactly fixed rates.

# 8. Explicit finite-time occupation reversal

Let \(U_t\) be stationary Brownian motion on the unit sphere with generator \(\varepsilon\Delta_{\mathbb S^2}\), and define

\[
Y_t=1-U_{t,z}^2,\qquad a(Y)=1/3+Y.
\tag{8.1}
\]

Uniform sphere measure makes \(U_z\) uniform on \([-1,1]\). Thus

\[
\mu:=\mathbb EY=2/3,\quad v_Y=4/45,\quad
\mathbb E(Y-\mu)^3=-16/945,
\]

and \(Y-\mu\) is a spherical-harmonic eigenfunction with decay \(\lambda=6\varepsilon\). The activity lies in \([1/3,4/3]\) and has mean one. The full model (2.2) on circle times sphere is smooth and elliptic. The gate's actual gap is \(2\varepsilon\), not \(6\varepsilon\).

**Theorem 8.1 (strict occupation counterexample).** With

\[
\varepsilon=2^{-36},\qquad T=2^{20},
\tag{8.2}
\]

the expected above-mean occupation fraction satisfies

\[
\boxed{\mathbb ET_+(T)>817/1600>1/2.}
\tag{8.3}
\]

**Proof.** Fix \(\delta>0\) with \(\mu+\delta< 1\), and write \(M_s=S_s-A_s\). The gate's initial lower-tail probability is

\[
p_\delta=\mathbb P(Y_0< \mu+\delta)
=1-\sqrt{1-\mu-\delta}.
\tag{8.4}
\]

For \(s>0\), Jensen's inequality in time, stationarity, and the exponential covariance give

\[
\mathbb E\!\left[\left(\frac1s\int_0^s(Y_u-Y_0)du\right)^2\right]
\le\frac1s\int_0^s2v_Y(1-e^{-\lambda u})du
\le v_Y\lambda s.
\tag{8.5}
\]

If \(Y_0\ge\mu+\delta\), the gate average drops by no more than \(\delta/2\), and \(M_s/s\ge-\delta/2\), then \(S_s\ge s\). A union bound, Chebyshev's inequality and the conditional Gaussian tail therefore yield

\[
\mathbb P(S_s< s)
\le p_\delta+\frac{4v_Y\lambda s}{\delta^2}
+\exp\left(-\frac{s\delta^2}{16a_{\max}}\right),
\quad a_{\max}=4/3.
\tag{8.6}
\]

In the Gaussian step the conditional variance is \(2A_s\le2a_{\max}s\), so the exponent in (8.6) follows from the threshold \(\delta s/2\). Integrating from zero to \(T\) gives

\[
\mathbb ET_-(T)
\le p_\delta+\frac{2v_Y\lambda T}{\delta^2}
+\frac{16a_{\max}}{\delta^2T}.
\tag{8.7}
\]

Take \(\delta=1/16\) and (8.2). The last two terms are exactly \(1/240\) and \(1/192\). Also
\(p_\delta=1-\sqrt{13/48}< 12/25\), since \(13/48>(13/25)^2\). Thus

\[
\mathbb ET_-(T)< 12/25+1/240+1/192=783/1600.
\]

For every \(s>0\), the conditional Gaussian variance is positive, so \(\mathbb P(S_s=s)=0\). Tonelli's theorem gives \(\mathbb ET_++\mathbb ET_-=1\), proving (8.3). \(\square\)

The parameters are finite and strictly positive. The bound has a strict margin, and its explicit right side depends continuously on \(\varepsilon\) and \(T\); it therefore persists in a parameter neighborhood. The large separation of time scales is a mathematical witness, not a claim of an experimentally convenient time or a fitted molecular parameter. Equation (8.3) concerns the expectation of a time fraction; it does not assert a probability bound for a majority of individual trajectories.

# 9. Interpretation and limitations

The mean and long-time noise constrain only two integrated statistics. Within this model class they do not determine the sign, or a finite lower bound, of the third cumulant rate. A lower bound on the gate spectral gap restores a sharp restriction. A measured single exponential activity covariance supports the stronger finite-time classification only when the exact eigenfunction condition is justified; it cannot generally be substituted for a global gap estimate.

The third cumulant is an asymmetric fluctuation statistic, not an entropy cost. A negative value is compatible with positive mean entropy, the detailed fluctuation theorem, and the thermodynamic variance bound. Likewise, no inference from its sign alone establishes an above-mean occupation bias; Section 8 proves the occupation result separately.

The results cover an autonomous reversible gate, an independent coordinate Brownian noise, stationary initial conditions and bounded positive activity. They do not cover feedback from the driven coordinate, irreversible hidden gates, correlated driving noises, arbitrary nonstationary preparation, underdamped time-reversal parities, or all electrical and chemical devices. They supply analytical counterexamples and constraints, not a parameter-calibrated molecular mechanism. Uniform regularity of a singular sharpness limit is not claimed. The full-time envelope is proved for the single-mode class, while the long-time gap inequality covers multimode activity. Section 6.4 identifies the actual gap of the sharpness sequence, not the gap of an arbitrary single-mode gate or of the full driven process.

Numerical checks and figures accompanying this manuscript verify constants, limiting families and finite-dimensional moment identities; the analytical arguments above establish the statements. A formal proof assistant has not verified these results at this manuscript stage. A precise record of review, novelty scope and reproduction is maintained separately from this academic text.

# References

1. S. K. Manikandan, B. Das, A. Kundu, R. Dey, A. Banerjee and S. Krishnamurthy, **Nonmonotonic skewness of currents in nonequilibrium steady states**, *Physical Review Research* **4**, 043067 (2022). DOI: [10.1103/PhysRevResearch.4.043067](https://doi.org/10.1103/PhysRevResearch.4.043067). Official full text, especially Sections II--III.
2. J.-C. Delvenne and L. Van Brandt, **Moments of Entropy Production in Dissipative Devices**, *Physical Review Letters* **134**, 237101 (2025). DOI: [10.1103/jqsx-ycjv](https://doi.org/10.1103/jqsx-ycjv). Published full text available through the authors' institutional repository.
3. X. Wang and Y. Chen, **Random diffusivity processes in an external force field**, *Physical Review E* **106**, 024112 (2022). DOI: [10.1103/PhysRevE.106.024112](https://doi.org/10.1103/PhysRevE.106.024112). Author manuscript: [arXiv:2204.00211](https://arxiv.org/abs/2204.00211).
4. D. S. P. Salazar, **Thermodynamic skewness relation from detailed fluctuation theorem**, *Physical Review E* **106**, L042101 (2022). DOI: [10.1103/PhysRevE.106.L042101](https://doi.org/10.1103/PhysRevE.106.L042101). Author manuscript: [arXiv:2208.11206](https://arxiv.org/abs/2208.11206).
5. P. Padmanabha, D. M. Busiello, A. Maritan and D. Gupta, **Fluctuations of entropy production of a run-and-tumble particle**, *Physical Review E* **107**, 014129 (2023). DOI: [10.1103/PhysRevE.107.014129](https://doi.org/10.1103/PhysRevE.107.014129). Author manuscript: [arXiv:2207.12091](https://arxiv.org/abs/2207.12091).
6. I. Frankel, **The approach to normality in the dispersion of sedimenting nonspherical Brownian particles**, *Journal of Colloid and Interface Science* **142**(1), 179--203 (1991). DOI: [10.1016/0021-9797(91)90046-B](https://doi.org/10.1016/0021-9797(91)90046-B). Bibliographic and abstract-level comparison only; full text not obtained.
7. G. Bakewell-Smith, F. Girotti, M. Guţă and J. P. Garrahan, **General Upper Bounds on Fluctuations of Trajectory Observables**, *Physical Review Letters* **131**, 197101 (2023). DOI: [10.1103/PhysRevLett.131.197101](https://doi.org/10.1103/PhysRevLett.131.197101). Official full text.
8. V. T. Vo, A. Dechant and K. Saito, **Inverse Thermodynamic Uncertainty Relation and Entropy Production**, *Physical Review Letters* **135**, 237104 (2025). DOI: [10.1103/mf9f-nf7g](https://doi.org/10.1103/mf9f-nf7g). Author manuscript: [arXiv:2503.14204](https://arxiv.org/abs/2503.14204), version 3.
9. **Thermal heat-current cumulant ratios can be arbitrarily negative: three-state counterexamples to two sign conjectures**, Evidence Press release, 27 October 2026. [Release and original manuscript](https://evidencepress.org/releases/thermal-cumulant-sign-counterexamples/). Public unrefereed source, including its six-state product extension; not used as a formal journal benchmark.
10. Y. S. Song and M. Steinrücken, **A Simple Method for Finding Explicit Analytic Transition Densities of Diffusion Processes with General Diploid Selection**, *Genetics* **190**(3), 1117--1129 (2012). DOI: [10.1534/genetics.111.136929](https://doi.org/10.1534/genetics.111.136929). Neutral Jacobi spectrum, equations (27)--(28).
11. J. Sant, P. A. Jenkins, J. Koskela and D. Spanò, **Convergence of likelihood ratios and estimators for selection in nonneutral Wright--Fisher diffusions**, *Scandinavian Journal of Statistics* **49**(4), 1728--1760 (2022). DOI: [10.1111/sjos.12572](https://doi.org/10.1111/sjos.12572). Section 2.1, strong solution, boundary behavior and invariant density.
12. P. Lezaud, **Chernoff and Berry--Esséen inequalities for Markov processes**, *ESAIM: Probability and Statistics* **5**, 183--201 (2001). DOI: [10.1051/ps:2001108](https://doi.org/10.1051/ps:2001108). Section 2, reduced-resolvent expansion and spectral-gap estimates.
13. D. J. Meer and E. R. Weeks, **Bounded distributions place limits on skewness and larger moments**, *PLOS ONE* **19**(2), e0297862 (2024). DOI: [10.1371/journal.pone.0297862](https://doi.org/10.1371/journal.pone.0297862). Equation (4) and the discussion of prior static bounds, including G. Smołalski, *Measurement* (2020), 106968, DOI [10.1016/j.measurement.2019.106968](https://doi.org/10.1016/j.measurement.2019.106968); the latter's full text was not obtained.
14. S. Pigolotti, I. Neri, É. Roldán and F. Jülicher, **Generic Properties of Stochastic Entropy Production**, *Physical Review Letters* **119**, 140604 (2017). DOI: [10.1103/PhysRevLett.119.140604](https://doi.org/10.1103/PhysRevLett.119.140604). Entropic-time representation and Fano relation, equations (15)--(17).
15. G. Teschl, **Ordinary Differential Equations and Dynamical Systems**, Graduate Studies in Mathematics **140**, American Mathematical Society (2012). [Author-hosted preliminary edition](https://radon.mat.univie.ac.at/~gerald/ftp/book-ode/ode.pdf), Section 5.5, Theorem 5.17, printed page 169. Used only for the classical nodal theorem for regular separated Sturm--Liouville problems.
