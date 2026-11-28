---
title: "Global Certificates and Finite-Data Recovery for Compositional Lotka–Volterra Dynamics"
subtitle: "All-compatible-model enclosures, infinitesimal rigidity, and count observations"
date: "27 November 2026"
lang: en
---

# Abstract

We study a generalized Lotka–Volterra system when all labelled relative abundances are observed and total population is hidden. For every number of species $n\ge3$, a single positive trajectory generically determines the growth rates, interaction matrix, and state up to one positive scale, even when competing realizations are degenerate. A one-dimensional lifted kernel and a strictly convex moment inverse give a constructive path-integral recovery. We establish two finite-data consequences that address different information requirements.

First, from noisy composition values and a supplied curvature budget imposed on every candidate path, we derive an observable global enclosure for all compatible positive GLV realizations. No prior GLV parameter box or proximity to a fitted parameter is assumed. Explicit bounds propagate through the lift gap, growth contrasts, scale clock, integrated features, and convex gradient. A radial inequality then places every candidate's normalized parameters in one computed ball. The certificate can reject incompatibility, enclose all candidates, or be inconclusive; enclosure alone does not assert existence. It eventually succeeds on each fixed well-conditioned model as sampling and noise errors decrease. A periodic three-species construction exhibits unbounded uniformly sampled aliases without a uniform curvature restriction.

Second, we prove that the compositional response has exactly the infinitesimal scale ambiguity. After fixing initial total abundance, this gives a uniform stable inverse from sufficiently dense finite raw values on compact regular true-model classes, against any containing compact positive search class, including degenerate competitors. The error bound is linear in observation error and has no interpolation-bias term. We give sufficient finite certificates and prove termination of a certificate search under convergent validated ODE enclosures. Independent multinomial observations then admit honest finite-sample confidence sets and squared parameter risk of order $N^{-1}$; a matching lower rate permits adaptive observation times. A normalized signal margin gives signed-interaction recovery and a matching one-edge testing obstruction. These statistical rates use established estimation tools; the model-specific ingredients are infinitesimal rigidity and the global sampled inverse.

The original exact identification, local deterministic stability, and sharp calibration theorems are retained. Unknown constant positive species efficiencies produce a diagonal equivalence class while preserving interaction signs. Numerical checks include exact rational sensitivities and a degenerate negative control; floating-point simulations are not interval certificates. All results concern the stated deterministic fully observed model, with explicit conditioning and observation assumptions.

# 1. Introduction and contribution boundary

Population interaction models use absolute abundances, while sequencing commonly reports compositions. A positive time-dependent scale is therefore hidden in the observation map. This creates an inverse problem before sampling noise, optimization, or biological misspecification is considered: can different interaction networks generate exactly the same composition trajectory?

Remien et al. [Remien2021] computed structural-identifiability relations for two through five species and explicitly conjectured the same positive-scale conclusion for arbitrary community size. Their work also explained the distinction between identifiability in principle and estimation from imperfect data. BEEM [Li2019] had already coupled biomass and interaction estimation from relative abundances, using the same logarithmic-ratio identity that underlies our algebra. The subsequent iLV method [Huang2025] combined iterative linear approximations with nonlinear optimization. Its corrections [Sun2026, PLOS2026Correction] acknowledge BEEM and repair the correction notice's reference list. These methods and prior low-dimensional calculations motivate, but do not provide, the general global recovery and discrete stability theorem proved here.

The main contribution is the complete chain from a single compositional trajectory to a globally identifiable quotient and a stable computation on that quotient. The unknown population scale is eliminated in a lifted linear kernel. The missing common growth rate and common interaction row are then recovered by convex moment matching. The latter step is essential: simply reconstructing a scale from a numerical derivative would not establish the path-value observation guarantee.

The principal contributions and their inherited ingredients are separated below:

| Component | Prior or elementary ingredient | Result established here |
|---|---|---|
| Global information content | Positive-scale symmetry and low-dimensional calculations | A single-trajectory, all-competitor theorem for every $n\ge3$, with a nonzero polynomial genericity certificate |
| Constructive recovery | Logarithmic ratios and biomass regression | Exact one-dimensional lifted kernel followed by a globally unique convex reconstruction from path integrals |
| Discrete observations | Linear algebra perturbation and convexity | An end-to-end bound with no derivative oracle, including path roughness, cumulative moments, minimizer existence, and physical reconstruction |
| Detection bias | Fixed multiplicative efficiency models | The complete dynamic diagonal equivalence class and sharp scalar calibration rank criterion |
| Observable global error bounds | Bounded-error set estimation, singular-gap perturbation, and convexity | A certificate covering every curvature-compatible GLV without a prior parameter box or assumed nearby branch |
| Finite raw-value stability | Analytic finite-experiment theory and compactness | Scale-only infinitesimal rigidity and a uniform quantitative sampled inverse against possibly degenerate bounded competitors |
| Count observations and networks | Concentration, least squares, and testing inequalities | Explicit finite-sample confidence and signed-graph consequences for the compositional quotient |

The source conjecture concerns identifiability; the constructive, discrete, and calibration statements are explicit further questions posed in this manuscript. Ordinary logarithmic transformations, singular-vector estimates, positivity of an exponential Hessian, and the existence of multiplicative bias are not claimed as independent inventions. Nor does the method claim superior empirical performance on biological data: the included calculations check algebraic recovery and finite numerical behavior only.

General differential-algebraic identification methods provide broader decision procedures [Audoly2001, Hong2020]. Linear input-output theory also distinguishes coefficients of output equations from genuinely identifiable quantities [Ovchinnikov2023]. We address one nonlinear family with a special projective observation map and produce a direct inverse with an explicit observation-error regime. We do not claim a generic replacement for those methods. The recent structural functional-identifiability work [Loman2026] treats unknown observation functions, including a two-species Lotka–Volterra example with a different observation map and a family of initial conditions; its theorem is not the single-trajectory compositional statement considered here.

Other nearby results use different information models. The microbial structural-analysis study [DiazSeoane2023] examines finite-dimensional configurations and local rank conditions; the dynamic-modeling workflow [ParedesVazquez2025] treats absolute or partially observed states. The conservative multispecies sampled-data method [Semenov2024] assumes absolute states and derivatives at sampling times. The stochastic framework [ZapienCampos2024] uses a process-noise model and information beyond a single deterministic composition path. None of these distinctions is an empirical performance ranking. The source-access statement in Section 10 records the materials actually checked and the remaining access limitations.



The main global certificate in Section 11 asks more than whether a well-conditioned true model has a locally stable inverse: can the observations and declared error budgets themselves exclude a distant compatible model? Validated nonlinear set estimation already exists [Raissi2004], as do convex outer approximations and model falsification in biological networks [Hasenauer2010]. The specific result here uses the compositional GLV lift to put every admissible candidate into a controlled family of globally convex inverse objectives, with no supplied GLV parameter search box. Its curvature restriction is stated as part of the candidate class, and all failure outcomes remain explicit.

Section 12 addresses a different regime with a known compact search class. Generic finite experimental separation for analytic models is an established theorem of Sontag [Sontag2002]; merely applying that principle to time samples is not a new contribution. We instead prove the exact infinitesimal kernel of the compositional observation and use it to obtain uniform quantitative separation on sufficiently dense raw-value designs, including comparisons to degenerate candidates. General derivative-free ODE estimation and parametric rates are also established [DattnerKlaassen2015, QiZhao2010]. Our finite-sample statistical bounds follow from the newly proved model-specific inverse. The cLV model [Joseph2020] directly describes composition-space dynamics under different modeling assumptions; we reconstruct the parameters of a projected absolute-abundance GLV. Three-point full-state Lotka–Volterra identification in two dimensions is also prior [DuanRubinSwigon2023]. Recent robust GLV calibration [ParedesVazquez2026] addresses unstable numerical trajectories and parameter searches with moving bounds; the scope of the inspected material is stated in Section 10.

## Reading guide and the two finite-data regimes

In plain terms, observing percentages hides the total population. The exact algebra first recovers how species differ, and the convex step supplies their shared dynamics. The first finite-data result turns this mechanism into a checkable error radius for every candidate obeying a declared smoothness budget. The second shows that, within a known bounded model class, enough well-placed raw percentage measurements distinguish a regular true model stably, even from irregular alternatives. These are different sufficient routes; their assumptions are not interchangeable.

| Result | Candidate information | Output and scope |
|---|---|---|
| Sections 3–5, Theorems C5 and C15 | Exact continuous composition path; a generic true model | Global quotient identification and constructive integral inverse |
| Section 6 | Fixed well-conditioned neighborhood; noisy fine mesh | Local deterministic path-reconstruction error including interpolation |
| Section 11, Theorem G5 | Node-error and path-curvature budgets for all candidates; successful observable inequalities | One global normalized enclosure, without a prior parameter box; possible empty class or inconclusive result |
| Section 12, Theorems X1–X6 | Compact regular true class $K$ and known compact positive search class $S$ | Stable finite raw-value inversion and finite certificate search; global fitting may be expensive |
| Section 12, Theorems X7–X8 and Corollary X9 | The preceding design, independent categorical reads, and a signal margin for graph recovery | Confidence sets, fixed-dimensional risk rate, and signed-graph guarantees |

The notation $\widehat A,\widehat x$ in Sections 3–11 uses the unit lift normalization. Section 12 explicitly changes to the initial-total-one normalization, which also admits degenerate candidates. A change of normalization never identifies an unobserved physical biomass scale. Proof labels C, S, P, G, and X identify the corresponding result families; no later result silently strengthens an earlier theorem's hypotheses or information model.

# 2. Model, observations, and principal theorem

Write $x=(x_1,\ldots,x_n)^{\mathsf T}$ and consider

$$
 x_i'=x_i\left(r_i+\sum_{j=1}^n A_{ij}x_j\right),\qquad
 p_i=\frac{x_i}{N},\qquad N=\sum_jx_j. \tag{M1}
$$

The coefficients $r\in\mathbb R^n$ and $A\in\mathbb R^{n\times n}$ are unrestricted. All coordinates of the state are positive on a finite interval. The reference species is $n$, and

$$
 a_i=r_i-r_n,\quad B_i=A_i-A_n,\quad
 \ell_i=\log(p_i/p_n),\qquad 1\le i\lt n. \tag{M2}
$$

The observation is of all $n$ species with their labels preserved. There is no external input and no unobserved species. The time coordinate is observed in fixed units. A comparison realization may use any real coefficients and any positive initial state, but must use the same model family and the same observation map.

The unavoidable ambiguity is

$$
 (r,A,x)\longmapsto(r,A/c,cx),\qquad c>0. \tag{M3}
$$

For the recovery algorithm we use the equivalent convention $U=\kappa B$, $\widehat A=\kappa A$, $\widehat x=x/\kappa$. The lifted kernel vector $(U,C)$ is normalized to Euclidean norm one and oriented so that the recovered clock increases. This fixes a local and globally consistent positive gauge whenever the stated kernel condition holds. Matrix errors below use the Frobenius norm; state errors use the supremum Euclidean norm. The results do not depend on the numerical choice of these finite-dimensional norms.

**Theorem M1 (principal result).** For each integer $n\ge3$, there is a nonzero real polynomial in $(r,A,x(0))$ such that, away from its zero set and for positive initial states, the following assertions hold on every nontrivial positive interval.

1. Every other positive GLV realization with the same composition trajectory is related by (M3). In particular all growth rates are uniquely determined.
2. Finitely many composition path integrals determine a one-dimensional linear kernel. From that kernel, further observable path integrals and a strictly convex finite-dimensional objective recover a representative $(r,\widehat A,\widehat x)$ of the entire realization. No observed derivative is used in this path formulation.
3. Around each such model one can select a nondegenerate observation window and a conditioned parameter neighborhood on which the discrete estimator of Section 6 is well defined. If the observation nodes form a quasi-uniform mesh $h$, the composition error is at most $\epsilon$, and $\epsilon\le c h$, then, for sufficiently small total error,

$$
 \|\widetilde r-r\|+\|\widetilde A-\widehat A\|
 +\|\widetilde x-\widehat x\|_\infty
 \le C\left(h^2+\epsilon+\frac{\epsilon^2}{h}+q+e\right). \tag{M4}
$$

Here the state supremum is over the selected recovery interval $I$. The symbol $q$ is the controlled aggregate integration error and $e$ the controlled optimization residual in the units specified in Section 6. Constants depend on the stated positivity, excitation, spectral-gap, and local compactness bounds. They are not uniform across degeneracies. With $q+e=O(\epsilon)$ and $h\asymp\sqrt\epsilon$, the noise order is $O(\epsilon)$. On an interior conditioned parameter neighborhood, no estimator based on the same discrete compositions has uniformly smaller order under adversarial sup-norm observation errors.
4. Under the constant-efficiency observation map (P1), the complete equivalence class is (P2), and the calibration criterion is exactly $\operatorname{rank}Z=n$ in (P3).

**Proof organization.** The polynomial excitation and kernel arguments in Section 3 prove the first assertion. Sections 4–5 establish the path construction and unique convex minimizer. Section 6 proves (M4), existence and uniqueness after perturbation, and the two-point lower bound. Section 7 proves the calibration assertion. The fixed two-species calculation is supplied separately in Appendix A and is not needed for the arbitrary-dimensional path algorithm. $\square$

The exact-data statements distinguish continuum path values from a finite list of derivative observations. The discrete theorem in Section 6 supplies a local noisy-value guarantee. Sections 11 and 12 give, respectively, an observable all-candidate enclosure and a separate finite raw-value inverse on compact classes. None asserts that an arbitrary fixed coarse set of noiseless values identifies every unrestricted model.

In the exact formulation, integration and linear algebra have their usual mathematical meanings. A finite exact-rank statement is not a claim that zero testing for arbitrary real oracles is decidable. The discrete formulation uses quantitative gaps and prescribed numerical accuracy instead.

# 3. Exact identification and reconstruction for three or more species

## Model, observations, and conventions

Fix an integer $n\ge 3$. A generalized Lotka–Volterra realization consists of a vector $r\in\mathbb R^n$, a matrix $A\in\mathbb R^{n\times n}$, and a solution of

\[
\dot x_i(t)=x_i(t)\left(r_i+\sum_{j=1}^n A_{ij}x_j(t)\right),\qquad i=1,\ldots,n. \tag{C.1}
\]

We work on connected open intervals on which every coordinate is strictly positive. The observed quantities are all labelled proportions

\[
N(t)=\sum_{j=1}^n x_j(t),\qquad p_i(t)=\frac{x_i(t)}{N(t)}. \tag{C.2}
\]

The time coordinate is observed with its original scale. Initial absolute abundances are unknown. No equilibrium, sparsity, sign pattern, conserved total abundance, or known interaction coefficient is assumed. Results concern the intervals of existence of the positive solutions; global existence for all future times is not required.

Write $m=n-1$, and use row-vector notation

\[
a_i=r_i-r_n,\qquad b_i=A_i-A_n,\qquad
B=\begin{pmatrix}b_1\\\vdots\\b_m\end{pmatrix}.
\]

The logarithmic ratios and their derivatives satisfy

\[
\ell_i=\log(p_i/p_n),\qquad
q_i=\dot\ell_i=a_i+b_i x=a_i+N b_i p. \tag{C.3}
\]

The log-ratio reduction in (C.3), and biomass regression when $a,B$ are given, are established constructions in [Li et al. (2019)](https://doi.org/10.1186/s40168-019-0729-z). Our arguments below concern uniqueness and a complete reconstruction, rather than claiming this transformation itself as new.

For every $c>0$, the realization

\[
\widetilde r=r,\qquad\widetilde A=cA,\qquad
\widetilde x(t)=x(t)/c \tag{C.4}
\]

has exactly the same proportions. We call (C.4) the common positive scale ambiguity. It is already described by [Remien, Eckwright, and Ridenhour (2021)](https://doi.org/10.1098/rsos.201378). The issue is whether additional ambiguities remain.

For an integer $d\ge1$, let $Q_d$ be the space of real polynomials in $X_1,\ldots,X_n$ with zero constant coefficient and total degree at most $d$. A trajectory has **polynomial excitation of degree $d$** on an interval $J$ if

\[
P\in Q_d,\quad P(x(t))=0\text{ for every }t\in J
\quad\Longrightarrow\quad P=0. \tag{C.5}
\]

This is a sufficient information condition, not a characterization of every identifiable nongeneric trajectory. We prove below that the condition required here holds outside a proper algebraic exceptional set of GLV parameters and initial states.

## Algebraic preliminaries

**Lemma C1 (affine excitation and restriction of the observation interval).**
Suppose a positive GLV trajectory has polynomial excitation of degree at least two on a nonempty open interval $J$. Then no nonzero affine polynomial vanishes on the whole trajectory on $J$. Moreover, the same polynomial excitation holds on every nonempty open subinterval of $J$.

*Proof.* If $F(X)=v_0+v^T X$ vanishes along the trajectory, then $X_1F\in Q_2$ does too. Polynomial excitation gives $X_1F=0$ as a polynomial. Since the real polynomial ring is an integral domain and $X_1\ne0$, we obtain $F=0$.

The GLV vector field is polynomial, so its solutions are real analytic on their intervals of existence, by the analytic local existence theorem for ordinary differential equations. If a polynomial composed with the solution vanishes on an open subinterval, the identity theorem for real analytic functions makes it vanish on the connected interval $J$. Equation (C.5) then applies. $\square$

**Lemma C2 (collinearity of linear maps).**
Let $B,U:\mathbb R^n\to\mathbb R^m$ be linear maps with $\operatorname{rank}B\ge2$. If

\[
(BX)_i(UX)_j-(BX)_j(UX)_i=0
\quad\text{for every }X\in\mathbb R^n\text{ and every }i\lt j,
\]

then $U=cB$ for a unique scalar $c\in\mathbb R$.

*Proof.* Choose $v,w\in\mathbb R^n$ so that $Bv,Bw$ are linearly independent. The hypothesis implies $Uv=\alpha Bv$ and $Uw=\beta Bw$. Applying it at $v+w$, and comparing the independent vectors $Bv,Bw$, gives $\alpha=\beta=:c$.

If $Bz\ne0$, then $Bz$ is independent of at least one of $Bv,Bw$. Applying the same argument to that pair gives $Uz=cBz$. If $Bz=0$, applying the hypothesis at $z+v$ shows that $Uz\in\operatorname{span}\{Bv\}$; applying it at $z+w$ shows that $Uz\in\operatorname{span}\{Bw\}$. Thus $Uz=0=cBz$. This holds for all $z$. Since $B\ne0$, the scalar is unique. $\square$

**Lemma C3 (injectivity of the intercept equations).**
If $\operatorname{rank}U\ge2$, the linear map

\[
T_U:\mathbb R^m\longrightarrow
\prod_{1\le i\lt j\le m}\mathbb R^n,
\qquad (T_U v)_{ij}=v_iU_j-v_jU_i
\]

is injective.

*Proof.* Suppose $T_Uv=0$ and $v_i\ne0$ for some $i$. For every $j$, the corresponding equation gives $U_j=(v_j/v_i)U_i$. All rows of $U$ are proportional, contradicting its rank. Hence $v=0$. $\square$

## A one-dimensional lift and the complete ambiguity class

Introduce unknowns

\[
U\in\mathbb R^{m\times n},\qquad
V=(V_{ij})_{1\le i\lt j\le m},\quad V_{ij}\in\mathbb R^n,
\]

and the linear observation operator

\[
\mathcal L_{p,q}(U,V)_{ij}(t)
=q_i(t)U_jp(t)-q_j(t)U_ip(t)-V_{ij}p(t). \tag{C.6}
\]

The number of scalar unknowns is

\[
K=mn+n\binom m2=\frac{n^2(n-1)}2. \tag{C.7}
\]

Here the kernel of the continuous operator means that every component in (C.6) vanishes for every time in the observation interval. Define

\[
C_{ij}=a_i b_j-a_jb_i. \tag{C.8}
\]

**Theorem C4 (exact kernel of the lifted observation operator).**
Let $x$ be a positive GLV solution on a nonempty open interval $J$. If it has polynomial excitation of degree two on $J$, and $\operatorname{rank}B\ge2$, then

\[
\ker\mathcal L_{p,q}
=\{c(B,C):c\in\mathbb R\}. \tag{C.9}
\]

In particular, the kernel is exactly one-dimensional, and every nonzero vector in it has a matrix component of rank at least two.

*Proof.* Substituting (C.3) shows directly that $(B,C)$ belongs to the kernel. Conversely, let $(U,V)$ belong to the kernel. Multiplying (C.6) by the positive scalar $N(t)$ yields

\[
(a_i+b_i x)(U_jx)-(a_j+b_jx)(U_ix)-V_{ij}x=0. \tag{C.10}
\]

The left side is the evaluation of a polynomial in $Q_2$. Polynomial excitation makes it a polynomial identity. Its homogeneous quadratic part gives

\[
(b_iX)(U_jX)-(b_jX)(U_iX)=0
\quad\text{for every }X.
\]

Lemma C2 implies $U=cB$. The homogeneous linear part of (C.10) then gives

\[
V_{ij}=a_iU_j-a_jU_i=cC_{ij}.
\]

Thus every kernel vector is of the asserted form. Since $B\ne0$, the kernel generator is nonzero; if the kernel vector is nonzero, then $c\ne0$ and $\operatorname{rank}U=\operatorname{rank}B\ge2$. $\square$

**Theorem C5 (global identification against arbitrary competing realizations).**
Let $x$ be a positive $n$-species GLV solution on a connected open interval $I$, and suppose it has polynomial excitation of degree two and $\operatorname{rank}B\ge2$. Let $y$ be any other positive $n$-species GLV solution, with parameters $r^*,A^*$, on a connected open interval $I^*$. If the labelled proportions of $x$ and $y$ agree on a nonempty open subinterval of $I\cap I^*$, then there is a unique $c>0$ such that

\[
r^*=r,\qquad A^*=cA,\qquad y(t)=x(t)/c
\quad(t\in I\cap I^*). \tag{C.11}
\]

No genericity, rank, or excitation hypothesis is imposed on the competing realization.

*Proof.* Restrict first to the open interval $J$ of equal observations. Lemma C1 transfers excitation to $J$. The data $p,q$ coincide for the two realizations. Put $a_i^*=r_i^*-r_n^*$, $b_i^*=A_i^*-A_n^*$, and $C_{ij}^*=a_i^*b_j^*-a_j^*b_i^*$. Every GLV realization of $p$ satisfies the lifted equation, so $(B^*,C^*)\in\ker\mathcal L_{p,q}$. By Theorem C4,

\[
B^*=cB,\qquad C^*=cC
\]

for some real $c$. This scalar cannot be zero. If $B^*=0$, then (C.3) for the competing model makes $q=a^*$ constant; for the true model, $a+Bx=a^*$. Lemma C1 forces $B=0$, a contradiction.

After dividing the equations for $C^*$ by $c\ne0$, we have $T_B(a^*-a)=0$. Lemma C3 gives $a^*=a$. Consequently,

\[
N(t)Bp(t)=N^*(t)cBp(t). \tag{C.12}
\]

The vector $Bp(t)$ is nonzero at some time. Otherwise each row of $B$ would vanish along $x=Np$, contrary to excitation and the rank hypothesis. Choose a small open subinterval $J_0\subset J$ on which $Bp\ne0$. Equation (C.12) gives $N^*=N/c$ there. Both totals are positive, so $c>0$, and $y=x/c$ on $J_0$.

On this interval the coordinatewise logarithmic derivatives agree. Hence

\[
r_i+A_ix=r_i^*+(A_i^*/c)x,\qquad i=1,\ldots,n.
\]

These are affine identities along the true trajectory on $J_0$. Lemma C1 yields $r^*=r$ and $A^*=cA$. The function $x/c$ and $y$ now solve the same GLV equation and agree at one point of $J_0$. Uniqueness for the polynomial ODE extends their equality to the common interval $I\cap I^*$, which is connected. Finally, $x(t)>0$ at any common time makes the scalar $c$ unique. $\square$

## Polynomial certificates for generic excitation

The following lemma concerns the proof of genericity only. It is not an instruction to compute high-order derivatives of data.

**Lemma C6 (a nonzero Lie–Wronskian polynomial).**
Fix integers $n\ge1$ and $d\ge1$, a reference time $t_0$, and let

\[
M_d=\binom{n+d}{d}-1.
\]

List the monomials $\phi_\alpha(X)=X^\alpha$ with $1\le|\alpha|\le d$ in any fixed order. For the vector field $f_i(X)=X_i(r_i+A_iX)$, define

\[
W_d(r,A,x_0)
=\det\big[(L_f^k\phi_\alpha)(x_0)\big]
_{0\le k\lt M_d,\ 1\le|\alpha|\le d}, \tag{C.13}
\]

where $L_fP=\nabla P\cdot f$. Then $W_d$ is a nonzero polynomial in $r,A,x_0$. For each fixed $x_0\in(0,\infty)^n$, it remains a nonzero polynomial in $r,A$. If $W_d(r,A,x_0)\ne0$, the solution through $x_0$ at $t_0$ has polynomial excitation of degree $d$ on its whole positive existence interval and every nonempty open subinterval.

*Proof.* Lie differentiation maps polynomials in $X,r,A$ to polynomials of the same variables, so every matrix entry, and therefore its determinant, is polynomial in $r,A,x_0$.

Take $A=0$ and $r_i=(d+1)^{i-1}$. The solution is $x_i(t)=x_{0i}e^{r_i(t-t_0)}$. For each listed multi-index,

\[
\phi_\alpha(x(t))=x_0^\alpha
e^{\lambda_\alpha(t-t_0)},\qquad
\lambda_\alpha=\sum_i\alpha_i(d+1)^{i-1}.
\]

The numbers $\lambda_\alpha$ are distinct: all digits $\alpha_i$ lie between zero and $d$, so uniqueness of base-$(d+1)$ expansion applies. At this parameter point,

\[
W_d=\left(\prod_\alpha x_0^\alpha\right)
\det[\lambda_\alpha^k]_{k,\alpha},
\]

which is a nonzero Vandermonde determinant times positive column factors. This works for every fixed positive $x_0$, proving both nonvanishing claims.

If $P=\sum_\alpha c_\alpha\phi_\alpha$ vanishes along the solution on an interval containing $t_0$, its first $M_d$ time derivatives at $t_0$ give the linear system in (C.13) with right side zero. Nonvanishing of the determinant implies every $c_\alpha=0$. If the vanishing interval does not contain $t_0$, analyticity first extends the identity to $t_0$. This proves the stated excitation and restriction properties. $\square$

**Theorem C7 (generic global identification in every dimension $n\ge3$).**
For every $n\ge3$, the parameter space

\[
\mathcal P_n=\mathbb R^n\times\mathbb R^{n\times n}\times(0,\infty)^n
\]

contains a relatively Zariski-open dense subset, with Lebesgue-null complement, on which every realization is globally identifiable from its full labelled proportion trajectory up to (C.4). The assertion also holds for every fixed positive initial state, with genericity taken only over $r,A$. It remains dense and of full measure in every nonempty open parameter region, including open sign-constrained regions.

*Proof.* Let $\Delta(A)$ be the determinant of the submatrix of $B$ using its first two rows and first two columns. It is a nonzero polynomial: $A=I_n$ gives $\Delta=1$. By Lemma C6, $W_2$ is nonzero, also for each fixed positive initial state. The polynomial ring over the reals is an integral domain, so $W_2\Delta$ is nonzero. Its nonvanishing defines the desired relatively Zariski-open set. The zero set of a nonzero real polynomial has empty interior and Lebesgue measure zero; these properties persist after restricting to any nonempty open region.

On this set, $W_2\ne0$ gives the required excitation, and $\Delta\ne0$ gives $\operatorname{rank}B\ge2$. Theorem C5 then identifies the true realization against all positive competing realizations, not merely other points of this generic set. $\square$

The theorem does not assert genericity inside an arbitrary lower-dimensional constrained model, such as a prescribed conservation law or a forced rank-one interaction structure. Those submodels require their own analysis. The exceptional set used in the proof is sufficient, and need not equal the full set of unidentifiable realizations.

## Finite nodes and the exact role of derivatives

**Lemma C8 (finite evaluation of an excited trajectory).**
If a trajectory has polynomial excitation of degree $d$ on an open interval $J$, there are $M_d$ distinct times $t_1,\ldots,t_{M_d}\in J$ for which

\[
\Phi_{s,\alpha}=x(t_s)^\alpha,
\qquad1\le|\alpha|\le d, \tag{C.14}
\]

is invertible. For a GLV trajectory, the successful ordered tuples form an open dense subset of the ordered distinct-time domain, and their complement there has Lebesgue measure zero.

*Proof.* The evaluation vectors $\phi(x(t))\in\mathbb R^{M_d}$, as $t$ varies, span the full space. Otherwise a nonzero vector orthogonal to their span would define a nonzero polynomial in $Q_d$ that vanishes along the whole trajectory. Choose $M_d$ evaluation vectors forming a basis. Their times must be distinct, since repeated times give identical rows.

For GLV, the determinant in (C.14) is a real analytic function of the time tuple and is not identically zero. It is nonzero on an open set. The identity theorem implies that its zero set has no interior on each ordered domain; permutation of the selected tuple supplies a nonzero point in each such domain. The standard zero-set theorem for nonzero real analytic functions gives measure zero for the exceptional tuples. $\square$

For degree two, set

\[
D=M_2=\frac{n(n+3)}2.
\]

**Theorem C9 (finite first-derivative lift and effective nodes).**
Suppose $D$ true state nodes $x(t_s)$ have an invertible $Q_2$ evaluation matrix (C.14), and $\operatorname{rank}B\ge2$. Stack (C.6) over these nodes to obtain a finite matrix $L$ with $K$ columns. Then $\operatorname{rank}L=K-1$, and its kernel is generated by $(B,C)$. It is obtained from $p(t_s),p'(t_s)$ alone.

For any nonzero kernel vector $(U,V)=c(B,C)$, let an effective node mean one with $Up(t_s)\ne0$. The effective nodes have an affine state design matrix $[1,x(t_s)^T]$ of full column rank $n+1$. In particular, at least $n+1$ effective nodes exist.

*Proof.* A kernel vector makes every polynomial (C.10) vanish at all $D$ state nodes. Invertibility of the evaluation matrix makes these polynomial identities, so the proof of Theorem C4 applies without modification. The entries of $L$ use $p$ and $q_i=p_i'/p_i-p_n'/p_n$, hence only first-derivative data.

To prove the final assertion, suppose an affine polynomial $F$ vanishes at every effective node. Choose any nonzero row of $B$, and let $\lambda(X)=b_iX$ be its nonzero linear polynomial. At an ineffective node, $Up=0$; since $U=cB$ with $c\ne0$ and $N>0$, this implies $Bx=0$, and hence $\lambda(x)=0$. At an effective node, $F(x)=0$. Consequently $\lambda F\in Q_2$ vanishes at all $D$ nodes. The evaluation matrix makes $\lambda F=0$ as a polynomial. Its integral-domain property gives $F=0$. Thus no nonzero affine relation holds on the effective nodes, proving the rank assertion. $\square$

**Theorem C10 (complete finite-jet reconstruction and uniqueness).**
Under the assumptions of Theorem C9, the following data determine the entire GLV realization up to common positive scale: $p,p'$ at all $D$ nodes, together with $p''$ at any $n+1$ effective nodes with full affine state rank. Such $n+1$ nodes can be selected after the first stage. Every other positive GLV realization matching these jets has the same parameters and trajectory up to (C.4).

*Proof.* Compute a nonzero kernel vector $(U,V)=c(B,C)$. By Lemma C3 the linear equations

\[
\widehat a_iU_j-\widehat a_jU_i=V_{ij} \tag{C.15}
\]

have the unique solution $\widehat a=a$. At any effective node define $u=Up$ and

\[
\widehat N=\frac{u^T(q-a)}{u^Tu}. \tag{C.16}
\]

Equation (C.3) gives $\widehat N=N/c$. All these values have the same nonzero sign. Reverse the sign of $(U,V)$, if necessary, so that $c>0$, and set $\widehat x=\widehat Np=x/c$. Theorem C9 supplies $n+1$ effective nodes with full rank for $[1,\widehat x^T]$.

At the selected nodes, the second-derivative data give

\[
q_i'=\frac{p_i''}{p_i}-\left(\frac{p_i'}{p_i}\right)^2
-\frac{p_n''}{p_n}+\left(\frac{p_n'}{p_n}\right)^2.
\]

With $u'=Up'$, differentiating the true identity (C.16) yields the explicit formula

\[
\widehat N'
=\frac{(u')^T(q-a)+u^Tq'}{u^Tu}
-\frac{2(u^Tu')u^T(q-a)}{(u^Tu)^2}. \tag{C.17}
\]

All denominators are nonzero at effective nodes. Thus the data determine

\[
\eta_i=\frac{p_i'}{p_i}+\frac{\widehat N'}{\widehat N}
=\frac{\widehat x_i'}{\widehat x_i}
=r_i+(cA)_i\widehat x. \tag{C.18}
\]

The full-rank affine design identifies $r_i,(cA)_i$ uniquely for each $i$. This is an exact linear solve, not a nonlinear fit.

It remains to check uniqueness against a possibly degenerate competing realization. Its $(B^*,C^*)$ lies in the same finite kernel. This vector cannot be zero: if $B^*=0$, all observed $q(t_s)$ would be one constant vector $q_0$. But then every matrix $U$, with $V_{ij}=(q_0)_iU_j-(q_0)_jU_i$, would belong to the finite kernel. Its dimension would be at least $mn>1$, contradicting Theorem C9. Therefore the competing row-difference matrix is a nonzero scalar multiple of the recovered $U$, and (C.15) fixes the same $a$. Formulae (C.16)–(C.18), using the shared jets, then recover the same positive scale representative of the parameters and the states at every selected effective node. ODE uniqueness extends this equality, up to the common scale, over the common connected existence interval. $\square$

Theorem C10 is a theorem about finite **jets**, not about finitely many values of $p$ without derivatives. Nor does it claim that noisy numerical differentiation is well conditioned. The reconstruction below removes observation differentiation by using the whole path instead.

# 4. Integration of the lift

Fix a compact observation interval $[s_0,s_1]$ of positive length inside $I$. Since $p_i>0$ and the trajectory is smooth, $p_i$ has a positive minimum there and each $\ell_i$ has bounded variation. Every integral below against $d\ell_i$ is a Riemann–Stieltjes integral. Its definition uses function-value increments of the observed path; no pointwise observation derivative is needed to define or evaluate the integral in the exact-path limit.

For $t\in[s_0,s_1]$, define

\[
\begin{split}
\mathcal H_t(U,V)_{ij}
={}&\sum_{k=1}^n U_{jk}\int_{s_0}^t p_k\,d\ell_i
-\sum_{k=1}^n U_{ik}\int_{s_0}^t p_k\,d\ell_j\\
&-\sum_{k=1}^n V_{ij,k}\int_{s_0}^t p_k\,ds.
\end{split} \tag{C.19}
\]

**Theorem C11 (integrated lift and a finite linear certificate).**
Under the hypotheses of Theorem C4, the common kernel of $\mathcal H_t$ for all $t\in[s_0,s_1]$ is exactly $\operatorname{span}\{(B,C)\}$. At most $K-1$ prefix endpoints suffice to form a stacked integral matrix of rank $K-1$.

*Proof.* For the smooth true data, the fundamental theorem of calculus for the Stieltjes integrals gives

\[
\frac{d}{dt}\mathcal H_t(U,V)_{ij}
=\mathcal L_{p,q}(U,V)_{ij}(t).
\]

Thus vanishing of all prefixes is equivalent to vanishing of the pointwise operator; the initial prefixes are zero. Lemma C1 and Theorem C4 identify the common kernel as asserted.

The annihilator of the span of all scalar rows of all $\mathcal H_t$ is this one-dimensional kernel. Therefore those rows span a $K-1$-dimensional subspace of $\mathbb R^K$. Select a basis of $K-1$ such rows. The times attached to the selected rows give at most $K-1$ distinct prefix endpoints and a matrix with the stated rank. $\square$

The finite certificate in Theorem C11 consists of finitely many **path integrals**. Each such integral uses a whole prefix of the trajectory. Its finite matrix size must not be confused with a claim of exact recovery from finitely many raw abundance measurements.

# 5. A positive scale clock and a strictly convex recovery

Choose a nonzero vector $(U,V)$ in the kernel of a successful integrated matrix from Theorem C11. One may normalize its Euclidean norm to one; only its sign then remains free. By that theorem $(U,V)=c(B,C)$ for some $c\ne0$. Solve (C.15) for $a$.

There exists a compact interval $[s_*,s^*]\subset(s_0,s_1)$, with $s_*\lt s^*$, such that

\[
\|u(t)\|\ge\delta_u>0,\qquad
p_n(t)\ge\delta_p>0,
\qquad u(t)=Up(t). \tag{C.20}
\]

Indeed, $Bp$ is not identically zero, and continuity supplies such an interval around a nonzero point. The second inequality follows from positivity and compactness. This interval is selected after the linear lift is recovered.

**Lemma C12 (observable clock and integrated scaled states).**
On an interval satisfying (C.20), define the signed measure

\[
d\tau(t)
=\sum_{i=1}^m\frac{u_i(t)}{\|u(t)\|^2}\,d\ell_i(t)
-\frac{u(t)^Ta}{\|u(t)\|^2}\,dt. \tag{C.21}
\]

For true GLV data it has the continuous density

\[
\tau'(t)=N(t)/c. \tag{C.22}
\]

Consequently its total mass on $[s_*,s^*]$ is nonzero and has constant sign. Choosing the kernel-vector sign to make that mass positive ensures $c>0$ and makes $d\tau$ a strictly positive measure. With $\tau(s_*)=0$ and

\[
J_j(t)=\int_{s_*}^t p_j(s)\,d\tau(s),\qquad
\widehat x=x/c,\quad\widehat A=cA, \tag{C.23}
\]

one has $J'=\widehat x$ and $\dot{\widehat x}_i=\widehat x_i(r_i+\widehat A_i\widehat x)$.

*Proof.* By (C.3), $q-a=NBp=(N/c)u$. Using $d\ell=q\,dt$ only to verify the identity, (C.21) gives

\[
d\tau=\frac{u^T(q-a)}{\|u\|^2}\,dt=\frac Nc\,dt.
\]

Since $N>0$, the density has one strict sign. Replacing $(U,V)$ by its negative leaves the solution $a$ of (C.15) unchanged and negates $u,d\tau,c$. The claimed sign choice follows. Finally, differentiating (C.23) in the proof gives $J_j'=p_jN/c=x_j/c$, and the scaled GLV equation follows by substitution. $\square$

The identity (C.22) uses the fact that the path is generated by a true GLV model. For an arbitrary path, positivity of the total mass alone would not certify positivity on every subinterval. All subsequent statements retain the true-model assumption.

Define the observed feature vector

\[
g(t)=\big(1,t-s_*,J_1(t),\ldots,J_n(t)\big)^T
\in\mathbb R^{n+2}. \tag{C.24}
\]

**Lemma C13 (independence of the integrated features).**
Under the foregoing excitation hypotheses, the components of $g$ are linearly independent as functions on $[s_*,s^*]$. In particular,

\[
G=\int_{s_*}^{s^*}g(t)g(t)^T\,dt
\]

is positive definite.

*Proof.* If $v^Tg(t)=0$ for all $t$, differentiation in the proof gives

\[
v_t+\sum_{j=1}^n v_{J_j}\widehat x_j(t)=0.
\]

By Lemma C1 on this subinterval, no nonzero affine polynomial can vanish along $x$, and the same holds after positive constant scaling. Hence $v_t=0$ and every $v_{J_j}=0$; the original identity then gives $v_0=0$. For nonzero $v$, the continuous function $v^Tg$ is therefore nonzero on an open subinterval. Its squared integral is positive, proving the Gram assertion. $\square$

**Theorem C14 (strictly convex exact recovery without observation derivatives).**
Using only the path-integral quantities just defined, consider $F:\mathbb R^{n+2}\to\mathbb R$,

\[
F(\theta)=\int_{s_*}^{s^*}\frac{\exp(\theta^Tg(t))}{p_n(t)}\,dt
-\theta^T\int_{s_*}^{s^*}g(t)\,d\tau(t). \tag{C.25}
\]

This function is finite and smooth for every finite $\theta$, its Hessian is positive definite everywhere, and it has the unique global minimizer

\[
\theta_*=\big(\log\widehat x_n(s_*),r_n,
\widehat A_{n1},\ldots,\widehat A_{nn}\big)^T. \tag{C.26}
\]

Together with $a,U$, this minimizer reconstructs the full positive-scale representative by

\[
\begin{aligned}
r_i&=r_n+a_i, &\widehat A_i&=\widehat A_n+U_i \quad(i\lt n),\\
\widehat x_n(t)&=\exp(\theta_*^Tg(t)),
&\widehat x_i(t)&=\frac{p_i(t)}{p_n(t)}\exp(\theta_*^Tg(t)).
\end{aligned} \tag{C.27}
\]

The state formula holds on $[s_*,s^*]$; the recovered differential equation and any one recovered state extend it uniquely to the full observed existence interval. None of the defining computations (C.19), (C.21), (C.23), (C.25), and (C.27) requires a pointwise derivative of $p$.

*Proof.* Integrating the $n$-th equation of the scaled GLV model gives

\[
\log\widehat x_n(t)
=\log\widehat x_n(s_*)+r_n(t-s_*)+\widehat A_nJ(t)
=\theta_*^Tg(t). \tag{C.28}
\]

By (C.22), $p_n=\widehat x_n/\tau'$. Hence

\[
\frac{\exp(\theta_*^Tg(t))}{p_n(t)}=\tau'(t). \tag{C.29}
\]

On the compact interval, $g$ is bounded and $p_n$ is bounded away from zero. Differentiation under the integral with respect to finite-dimensional $\theta$ is thus justified locally by bounded domination. We obtain

\[
\begin{split}
\nabla F(\theta)
&=\int g\,\frac{\exp(\theta^Tg)}{p_n}\,dt-\int g\,d\tau,\\
\nabla^2F(\theta)
&=\int gg^T\frac{\exp(\theta^Tg)}{p_n}\,dt.
\end{split} \tag{C.30}
\]

Equation (C.29) gives $\nabla F(\theta_*)=0$. For any nonzero $v$, Lemma C13 makes $v^Tg$ nonzero on an open subinterval, and the weight $\exp(\theta^Tg)/p_n$ is strictly positive. Therefore

\[
v^T\nabla^2F(\theta)v
=\int(v^Tg)^2\frac{\exp(\theta^Tg)}{p_n}\,dt>0.
\]

Thus $F$ is strictly convex on all of $\mathbb R^{n+2}$. Its existing stationary point is its unique global minimizer. Existence follows here from the true parameter vector; no additional coercivity assertion is required. Strict positivity at each point is not a parameter-uniform strong-convexity bound.

The last $n+1$ coordinates of (C.26) give $r_n,\widehat A_n$. Since $U=cB$, the row differences give (C.27), including all diagonal interactions. Equation (C.28) and the ratios $p_i/p_n$ recover the scaled positive state. Polynomial-ODE uniqueness gives the extension. Finally, all quantities defining the reconstruction are ordinary integrals, Stieltjes integrals of observed path increments, finite-dimensional linear algebra, and the strictly convex minimization (C.25); observation derivatives were used only in proofs of identities. $\square$

**Corollary C15 (an observable sufficient certificate).**
Suppose a positive smooth proportion path on $[s_0,s_1]$ is generated by at least one positive GLV realization. Assume a finite integrated matrix from (C.19) has kernel dimension one. Let its nonzero generator be $(U,V)$, assume $\operatorname{rank}U\ge2$, and recover $a$ from (C.15). Choose a nontrivial compact subinterval on which $Up\ne0$, orient the generator by the positive total mass in (C.21), and form $J,g$. If the observable Gram matrix $\int gg^Tdt$ is positive definite, then (C.25)–(C.27) recover the unique common-positive-scale class of all positive GLV realizations of the full observed path.

*Proof.* For a true realization, $(B,C)$ belongs to the kernel. It cannot be zero. Otherwise $B=0$, so $q$ is constant, and every $U_0$, with $V_{0,ij}=q_i(U_0)_j-q_j(U_0)_i$, satisfies every integrated equation; the kernel would have dimension at least $mn>1$. Hence the true $(B,C)$ is a nonzero multiple of $(U,V)$, so its row-difference rank is at least two. Lemma C3 proves consistency and uniqueness of (C.15), and the calculation in Lemma C12 gives a positive orientation and the true scaled integrals. Positive definiteness of the observed Gram matrix supplies exactly the independence used in Theorem C14. That theorem then applies without needing an externally checked hidden-state excitation condition.

Any competing positive realization satisfies the same integral equations, cannot have zero row-difference matrix for the same reason, and yields the same oriented representative, the same $a,J,g$, and a stationary point of the same strictly convex objective. Its parameter vector therefore equals the unique minimizer, and its reconstructed state agrees. ODE uniqueness completes the claim. $\square$

## Scope of the exact results

The information conditions cannot simply be dropped. For example, with $n=3$, $r=(1,1,1)$, $A=-I_3$, and $x(0)=(1,1,1)$, the row-difference matrix has rank two, but the trajectory is constant. The model $r^*=(2,2,2)$, $A^*=-2I_3$, with the same initial state, gives the same constant proportions and is not related by (C.4), because the growth vector changes. Polynomial excitation fails in this example.

The results assume observed labels, a known time scale, all species present and measured, and the exact GLV model. Hidden species, zeros of the observed proportions, taxon-dependent observation bias, or an unknown time reparameterization are separate models. The continuous-path reconstruction alone does not imply exact recovery from finitely many derivative-free samples; Section 12 proves a separate finite-value result with its own compact-class assumptions. The finite-jet reconstruction expressly requires the indicated derivatives. Small lift singular gaps, small $\|Up\|$, or a nearly singular feature Gram matrix can cause severe conditioning. The exact results alone make no statistical-risk or empirical biological-performance claim.

# 6. Stability from noisy compositional samples

This section proves the complete discrete-observation error bound. Its observation errors are deterministic; no statistical sampling model is assumed.

## S1. Observation model, normalization, and conditioning

Let a positive solution of the autonomous generalized Lotka–Volterra system

\[
 \dot x_i=x_i(r_i+A_i x),\qquad i=1,\ldots,n,\quad n\geq3,
 \tag{S1.1}
\]

be defined on a compact observation interval \(I_0=[0,T_0]\), and let
\(p_i=x_i/\sum_jx_j\). Species labels and the time coordinate are known.
Put \(m=n-1\),

\[
 a_i=r_i-r_n,\quad B_i=A_i-A_n,\quad
 C^0_{ij}=a_iB_j-a_jB_i\quad (i\lt j).
\]

We use the following fixed normalization of the identifiable scale orbit:

\[
 \kappa=\bigl(\|B\|_F^2+\|C^0\|_F^2\bigr)^{-1/2}>0,
 \quad U=\kappa B,\quad C=\kappa C^0,
 \quad v=(U,C),\quad\|v\|_2=1.
 \tag{S1.2}
\]

The sign is chosen so that the recovered measure below has positive total
mass. Thus

\[
 \widehat x=x/\kappa,\qquad \widehat A=\kappa A.
 \tag{S1.3}
\]

Growth rates \(r\) are invariant under this normalization. The Frobenius
norms in (S1.2) mean the Euclidean norms of the listed real coefficients;
each unordered pair \(i\lt j\) is included once.

Fix finitely many integration windows \(W_\ell\subset I_0\). Their endpoints
need not coincide with observation times. For
\(\ell_i=\log(p_i/p_n)\), the exact integrated matrix \(M\) represents

\[
 (U,C)\longmapsto
 \left(
 \sum_kU_{jk}\int_{W_\ell}p_k\,d\ell_i
 -\sum_kU_{ik}\int_{W_\ell}p_k\,d\ell_j
 -\sum_kC_{ij,k}\int_{W_\ell}p_k\,dt
 \right)_{\ell,i\lt j}.
 \tag{S1.4}
\]

Assume the exact-data conditions proved in the core section hold:

1. \(\ker M=\operatorname{span}\{v\}\), and the smallest nonzero singular
   value of \(M\) is \(\sigma>0\).
2. The linear map
   \(T_U b=(b_iU_j-b_jU_i)_{i\lt j}\) has smallest singular value
   \(\chi>0\). In particular, \(\operatorname{rank}U\geq2\).
3. On a positive-length compact recovery interval
   \(I=[t_*,t_*+T]\subset I_0\),
   \(\|Up(t)\|\geq\zeta>0\).
4. With local time \(t-t_*\) renamed \(t\), the exact paths

   \[
   d\tau=\frac{Up\cdot(d\ell-a\,dt)}{\|Up\|^2},\qquad
   J_j(t)=\int_0^tp_j\,d\tau,
   \qquad g(t)=(1,t,J_1(t),\ldots,J_n(t))
   \tag{S1.5}
   \]

   satisfy
   \(G=\int_0^Tg(t)g(t)^Tdt\succ0\).

These are sufficient conditions, not a classification of every degenerate
model. The core results give them under the stated generic excitation
conditions and provide directly observable exact-data rank certificates.

The observed input consists only of noisy relative-abundance samples:

\[
 0=t_0\lt \cdots\lt t_N=T_0,\qquad
 \alpha h\leq t_j-t_{j-1}\leq h,\qquad
 \|\widetilde p_j-p(t_j)\|\leq\varepsilon,
 \tag{S1.6}
\]

where \(0\lt \alpha\leq1\) is fixed. The vectors \(\widetilde p_j\) are
positive compositions. A sufficiently small perturbation preserving the
sum of the coordinates has this property because the exact path is
strictly positive. Let \(p_h\) and \(\widetilde p_h\) be the polygonal
interpolants of the exact and noisy samples respectively. Only
\(\widetilde p_h\) is used by the algorithm. Values at window endpoints
are its interpolated values, not additional exact observations.

Throughout the main stability theorem,

\[
 \varepsilon\leq c_0h
 \tag{S1.7}
\]

for a fixed finite \(c_0\). This is one sufficient way to keep the noisy
path's variation bounded. It can be replaced by an independently supplied
uniform variation bound with the corresponding changes in constants.

All constants may depend on the fixed model and intervals, the number of
windows, \(n,\alpha,c_0\), a positive lower bound on \(p_i\), bounds on
\(p,p',p''\), and the positive margins \(\sigma,\chi,\zeta\) and
\(\lambda_{\min}G\). They do not depend on \(h\) or \(\varepsilon\).
Uniform statements hold on any compact family with the same windows and
recovery interval and with these bounds and margins uniform. The true
path, its derivatives, and the true conditioning margins enter only the
analysis of constants. They are not algorithm inputs or derivative
oracles.

## S2. A quantitative line-integral lemma

We first record the elementary estimate responsible for the noise scale.
Use Euclidean norms on the augmented path \(\gamma(t)=(t,p(t))\).
For a one-form \(\omega\), \(\|\omega\|\) is its operator norm as a
linear functional and \(\|d\omega\|\) is the operator norm of the
associated alternating bilinear form.

**Lemma S2 (ribbon estimate, including every prefix).**
Let \(\gamma_0,\gamma_1:[0,T]\to\mathbb R^d\) be continuous,
piecewise \(C^1\) paths. Set \(\Delta=\gamma_1-\gamma_0\),
\(a=\|\Delta\|_\infty\), and assume the straight homotopy
\(H(t,s)=\gamma_0(t)+s\Delta(t)\) lies in an open set where
\(\omega\) is \(C^1\). If

\[
 L_0=\sup_H\|\omega\|,\qquad L_1=\sup_H\|d\omega\|,
\]

then, for every \(t\in[0,T]\),

\[
\begin{aligned}
 \left|\int_0^t\omega(d\gamma_1)-\int_0^t\omega(d\gamma_0)\right|
 &\leq L_0\bigl(\|\Delta(0)\|+\|\Delta(t)\|\bigr)\\
 &\quad+L_1a\left[\operatorname{TV}(\gamma_0;[0,t])
          +\tfrac12\operatorname{TV}(\Delta;[0,t])\right].
 \tag{S2.1}
\end{aligned}
\]

In particular the same bound with endpoint term \(2L_0a\) and full
variations is uniform over all prefixes.

*Proof.* Write \(\omega=\sum_kf_k\,dz_k\). Differentiating
\(\int f_k(H)\partial_tH_kdt\) with respect to \(s\), and integrating
the term containing \(\partial_t\Delta_k\) by parts, gives

\[
\begin{aligned}
 \int_0^t\omega(d\gamma_1)-\int_0^t\omega(d\gamma_0)
 &=\int_0^1[\omega_{H(u,s)}(\Delta(u))]_{u=0}^{u=t}\,ds\\
 &\quad+\int_0^1\int_0^t
   d\omega_{H(u,s)}(\Delta(u),\partial_uH(u,s))\,du\,ds.
 \tag{S2.2}
\end{aligned}
\]

For polygonal paths this identity is applied on the finitely many smooth
pieces; interior endpoint terms cancel. Bound
\(\|\partial_uH\|\leq\|\gamma_0'\|+s\|\Delta'\|\) and integrate
\(s\) from zero to one. This proves (S2.1). No assumption that the path
endpoints agree was made. \(\square\)

**Corollary S3 (polygonal observations).**
Let \(\gamma=(t,p(t))\), with \(\|p''\|_\infty\leq B_2\),
\(V=\operatorname{TV}(\gamma)\), and let the mesh and noise satisfy
(S1.6). Suppose all relevant ribbons stay in a region with the bounds
\(L_0,L_1\). Put \(a_h=B_2h^2/8\). Then

\[
\begin{aligned}
 \sup_t\left|\int_0^t\omega(d\widetilde\gamma_h)
                   -\int_0^t\omega(d\gamma)\right|
 \leq&\ 2L_0(a_h+\varepsilon)\\
 &+L_1\left[a_h\left(V+\tfrac12T_0B_2h\right)
       +\varepsilon\left(V+\frac{T_0\varepsilon}{\alpha h}\right)
       \right].
 \tag{S3.1}
\end{aligned}
\]

Consequently the error is
\(O(h^2+\varepsilon+\varepsilon^2/h)\), uniformly for every prefix
and every fixed subwindow.

*Proof.* Linear interpolation of a \(C^2\) vector-valued path gives
\(\|\gamma_h-\gamma\|_\infty\leq B_2h^2/8\) and
\(\operatorname{TV}(\gamma_h-\gamma)\leq T_0B_2h\). The latter follows
by comparing the segment slope with the derivative at a point in the
same segment, whose distance is at most \(h\).
Furthermore \(\operatorname{TV}(\gamma_h)\leq V\).
The interpolated noise has supremum norm at most \(\varepsilon\) and

\[
 \operatorname{TV}(\widetilde\gamma_h-\gamma_h)
 \leq\sum_{j=1}^N\|e_j-e_{j-1}\|
 \leq2N\varepsilon\leq\frac{2T_0\varepsilon}{\alpha h}.
 \tag{S3.2}
\]

Apply Lemma S2 successively to \(\gamma,\gamma_h\) and to
\(\gamma_h,\widetilde\gamma_h\). A subwindow integral is a difference
of two prefixes, costing at most an additional factor two. \(\square\)

The \(O(\varepsilon)\) endpoint term in (S3.1) is necessary when endpoint
observations are noisy. Small uniform noise without a variation control
does not by itself control integrals of nonexact one-forms.

**Lemma S4 (perturbing the coefficients of a one-form).**
Suppose \(\omega_\eta\) is a family of one-forms and, on a fixed
neighborhood,

\[
 \|\omega_{\eta_1}-\omega_{\eta_0}\|_\infty
 \leq L_{\mathrm{par}}\|\eta_1-\eta_0\|.
\]

For any continuous path \(z\) of bounded variation in that neighborhood,

\[
 \sup_t\left|\int_0^t
       (\omega_{\eta_1}-\omega_{\eta_0})(dz)\right|
 \leq L_{\mathrm{par}}\|\eta_1-\eta_0\|\operatorname{TV}(z).
 \tag{S4.1}
\]

*Proof.* Apply the defining bound for the Riemann–Stieltjes integral on
each piece and sum. \(\square\)

For our rational/logarithmic forms, \(L_0,L_1,L_{\mathrm{par}}\) are obtained
by taking suprema of explicit continuous derivatives on a compact
neighborhood with \(p_i\geq\rho/2\) and, for the recovery forms,
\(\|Up\|\geq\zeta/2\). This gives a concrete dependence of all
constants on positivity and nonvanishing margins.

## S5. Stability of the integrated kernel and the growth contrasts

Define

\[
 \delta_0=h^2+\varepsilon+\varepsilon^2/h.
 \tag{S5.1}
\]

Construct the matrix \(\widetilde M\) from \(\widetilde p_h\) by
(S1.4). This construction uses integrals of its known polygonal segments.
For example,

\[
 p_k\,d\ell_i=p_k\left(\frac{dp_i}{p_i}-\frac{dp_n}{p_n}\right)
\]

is a smooth one-form in the positive simplex, including along a segment
where some coordinates have zero slope.

**Proposition S5.** For sufficiently small \(h,\varepsilon\),

\[
 \|\widetilde M-M\|\leq C_M\delta_0.
 \tag{S5.2}
\]

If \(M\) has \(R_M\) rows and \(K\) columns, one may take
\(C_M=2\sqrt{R_MK}\,C_\omega\), where \(C_\omega\delta_0\) is any
common prefix bound from (S3.1) for the finitely many coefficient forms.
Let \(\widetilde v=(\widetilde U,\widetilde C)\) be a unit least-right-
singular vector of \(\widetilde M\), with the sign near \(v\). Then

\[
 \|\widetilde v-v\|\leq C_v\delta_0,
 \qquad \|\widetilde a-a\|\leq C_a\delta_0,
 \tag{S5.3}
\]

where \(\widetilde a\) is the least-squares solution of
\(T_{\widetilde U}b=\widetilde C\). The constants depend in particular
on \(\sigma^{-1}\) and \(\chi^{-1}\).

*Proof.* The matrix bound follows entry by entry from Corollary S3 and
the Frobenius bound on operator norm. Put
\(e=\|\widetilde M-M\|\). Since \(Mv=0\),
\(\sigma_{\min}(\widetilde M)\leq e\), and therefore

\[
 \|M\widetilde v\|\leq
 \|(M-\widetilde M)\widetilde v\|
   +\|\widetilde M\widetilde v\|\leq2e.
\]

Write \(\widetilde v=bv+w\), where \(w\perp v\), and choose its sign
so \(b\geq0\). Then \(\sigma\|w\|\leq2e\). For small \(e\),
normalization implies \(\|\widetilde v-v\|\leq\sqrt2\|w\|\), giving
the first estimate. The least singular direction is unique up to sign
when \(e\lt \sigma/2\), because its singular value is at most \(e\),
whereas the next one is at least \(\sigma-e\).

The map \(U\mapsto T_U\) is linear in a fixed finite dimension.
Consequently \(\|T_{\widetilde U}-T_U\|\leq L_T\|\widetilde U-U\|\)
for a dimension-dependent finite constant \(L_T\). Its smallest singular
value remains at least \(\chi/2\). Since \(T_Ua=C\), the least-squares
solution satisfies

\[
 \|\widetilde a-a\|
 \leq\frac{2}{\chi}
 \left(\|\widetilde C-C\|
             +L_T\|\widetilde U-U\|\|a\|\right).
 \tag{S5.4}
\]

This proves the second estimate. No claim that the noisy equations are
exactly consistent is required. \(\square\)

The local sign convention is implementable without knowing \(v\): form
the measure for either sign and select the sign with positive total mass
on the recovery interval. Indeed \(T_{-U}b=-C\) has the same solution
\(a\), while the recovered measure changes sign. Its true total mass is
strictly positive, and the next proposition shows this rule persists
under small perturbations. It is unnecessary to force every noisy
increment to be positive.

## S6. Reconstructed measures, cumulative states, and moments

Use \(\widetilde U,\widetilde a\) and the noisy polygon to define

\[
 d\widetilde\tau=
 \frac{\widetilde U\widetilde p_h\cdot
       (d\widetilde\ell-\widetilde a\,dt)}
      {\|\widetilde U\widetilde p_h\|^2},
 \quad
 \widetilde J_j(t)=\int_0^t\widetilde p_{h,j}\,d\widetilde\tau,
 \quad \widetilde g=(1,t,\widetilde J),
 \quad \widetilde b=\int_0^T\widetilde g\,d\widetilde\tau.
 \tag{S6.1}
\]

These are ordinary Riemann–Stieltjes integrals of known piecewise smooth
paths. The resulting \(\widetilde\tau\) can be signed. In contrast,
\(d\tau=(\sum_i x_i/\kappa)dt\) is positive for the exact model.

**Proposition S6.** Under (S1.7), for sufficiently small \(h,\varepsilon\),

\[
\begin{gathered}
 \inf_I\|\widetilde U\widetilde p_h\|\geq\zeta/2,
 \qquad \operatorname{TV}(\widetilde\tau)
             +\operatorname{TV}(\widetilde J)\leq C,\\
 \|\widetilde\tau-\tau\|_\infty
   +\|\widetilde J-J\|_\infty
   +\|\widetilde b-b\|\leq C\delta_0,
 \quad b=\int_0^Tg\,d\tau.
 \tag{S6.2}
\end{gathered}
\]

*Proof.* Uniform interpolation and sample errors give
\(\|\widetilde p_h-p\|_\infty\leq\varepsilon+B_2h^2/8\).
Together with Proposition S5 this preserves the denominator margin.
On the resulting compact neighborhood the form

\[
 \omega_\tau(U,a)=
 \frac{Up\cdot\left((dp_i/p_i-dp_n/p_n)_{i\lt n}-a\,dt\right)}
      {\|Up\|^2}
 \tag{S6.3}
\]

and the forms \(p_j\omega_\tau(U,a)\) have uniformly bounded smooth
coefficients and coefficient derivatives. Moreover

\[
 \operatorname{TV}(\widetilde\gamma_h)
 \leq V+2T_0\varepsilon/(\alpha h)
 \leq V+2T_0c_0/\alpha.
 \tag{S6.4}
\]

Corollary S3 controls changing the path for the fixed exact coefficients,
and Lemma S4 controls changing \((U,a)\), with an \(O(\delta_0)\)
coefficient difference by Proposition S5. This proves the two uniform
cumulative bounds. The coefficient bounds and (S6.4) directly bound the
variations of \(\widetilde\tau\) and \(\widetilde J\).

For the moment vector, split

\[
 \widetilde b-b
 =\int_0^T(\widetilde g-g)\,d\widetilde\tau
   +\int_0^Tg\,d(\widetilde\tau-\tau).
 \tag{S6.5}
\]

The first term is at most
\(\|\widetilde g-g\|_\infty\operatorname{TV}(\widetilde\tau)\).
Integration by parts bounds the second by

\[
 \|\widetilde\tau-\tau\|_\infty
 \left(\|g(0)\|+\|g(T)\|+\operatorname{TV}(g)\right).
\]

This proves the moment bound. Uniform convergence alone would not justify
(S6.5) for arbitrary oscillatory paths; the variation estimates supply the
required control. \(\square\)

## S7. A nearby minimizer exists and is the unique global minimizer

The exact and perturbed convex functions are

\[
\begin{aligned}
 F(\theta)&=\int_0^T\frac{e^{\theta\cdot g(t)}}{p_n(t)}dt
                   -\theta\cdot b,\\
 \widetilde F(\theta)&=
   \int_0^T\frac{e^{\theta\cdot\widetilde g(t)}}
                    {\widetilde p_{h,n}(t)}dt
                   -\theta\cdot\widetilde b.
 \tag{S7.1}
\end{aligned}
\]

Let

\[
 \theta_*=(\log\widehat x_n(t_*),r_n,
              \widehat A_{n1},\ldots,\widehat A_{nn}).
 \tag{S7.2}
\]

The exact identity
\(\tau'=e^{\theta_*\cdot g}/p_n\) gives \(\nabla F(\theta_*)=0\).

**Theorem S7 (stability of convex recovery).** For all sufficiently small
\(h,\varepsilon\) satisfying (S1.7), the function \(\widetilde F\) has
a unique global minimizer \(\widetilde\theta_*\in\mathbb R^{n+2}\),
and

\[
 \|\widetilde\theta_*-\theta_*\|\leq C\delta_0.
 \tag{S7.3}
\]

No known prior box for \(\theta_*\) and no global strong-convexity
assumption are required for this perturbative existence statement.

*Proof.* On any fixed compact parameter ball around \(\theta_*\),
Proposition S6, the positive denominator bound, and the elementary mean
value estimate for the exponential give uniform \(O(\delta_0)\)
differences between the two functions, their gradients, and their
Hessians. In particular

\[
 \|\nabla\widetilde F(\theta_*)\|\leq C_1\delta_0.
 \tag{S7.4}
\]

For example, if \(\|\theta\|\leq R\) and
\(\|g\|_\infty,\|\widetilde g\|_\infty\leq G_0\), the
exponential factors and their first two parameter derivatives are bounded
by constants formed from \(e^{RG_0},G_0,\rho^{-1}\) and \(T\). These,
together with the constants in Proposition S6, are valid explicit
dependencies for the derivative-error bounds.

The perturbed unweighted Gram matrix
\(\widetilde G=\int\widetilde g\widetilde g^Tdt\) differs from
\(G\) by \(O(\delta_0)\), so it is positive definite. For every fixed
finite \(\theta\),

\[
 \nabla^2\widetilde F(\theta)=
 \int_0^T\frac{e^{\theta\cdot\widetilde g}}
                  {\widetilde p_{h,n}}
                  \widetilde g\widetilde g^Tdt\succ0.
 \tag{S7.5}
\]

Thus \(\widetilde F\) is strictly convex on all of \(\mathbb R^{n+2}\).
Signed increments of \(\widetilde\tau\) occur only in the linear term
and do not affect this conclusion.

Choose a fixed ball \(B(\theta_*,r_0)\). On this ball (S7.5) has a
uniform lower bound \(\lambda I\) for small \(\delta_0\). One may
choose \(\lambda\) from half the least eigenvalue of \(G\), multiplied
by a lower bound for \(e^{\theta\cdot\widetilde g}/\widetilde p_{h,n}\)
on the ball; for example the numerator is at least
\(e^{-(\|\theta_*\|+r_0)G_0}\), and the denominator has a finite upper
bound. Let \(r=2C_1\delta_0/\lambda\lt r_0\). For
\(w=\theta-\theta_*\) with \(\|w\|=r\),

\[
 w\cdot\nabla\widetilde F(\theta)
 \geq\lambda r^2-C_1\delta_0r>0.
 \tag{S7.6}
\]

The continuous function \(\widetilde F\) attains a minimum on the closed
ball of radius \(r\). Equation (S7.6) excludes its boundary, because
moving inward there decreases the objective. Hence there is an interior
stationary point. Global strict convexity makes it the unique global
minimizer. Finally strong monotonicity of the gradient on this ball gives

\[
 \lambda\|\widetilde\theta_*-\theta_*\|^2
 \leq-\nabla\widetilde F(\theta_*)
               \cdot(\widetilde\theta_*-\theta_*)
 \leq C_1\delta_0\|\widetilde\theta_*-\theta_*\|,
\]

which proves (S7.3). \(\square\)

The final rows are reconstructed as
\(\widetilde r_i=\widetilde r_n+\widetilde a_i\) and
\(\widetilde{\widehat A}_i=
 \widetilde{\widehat A}_n+\widetilde U_i\). A positive recovered state
path can be returned without differentiating the noisy observations:

\[
 \widetilde{\widehat x}_i(t)=
 \widetilde p_{h,i}(t)
 \frac{\exp(\widetilde\theta_*\cdot\widetilde g(t))}
      {\widetilde p_{h,n}(t)}.
 \tag{S7.7}
\]

Propositions S5–S6 and Theorem S7 imply

\[
 \|\widetilde r-r\|+
 \|\widetilde{\widehat A}-\widehat A\|_F+
 \|\widetilde{\widehat x}-\widehat x\|_\infty
 \leq C\delta_0.
 \tag{S7.8}
\]

This is an error bound in the specified normalized scale representative.
It is not an absolute-abundance calibration theorem.

## S8. Quadrature and optimization tolerances

The integrals and minimization above define an ideal algorithm on the
observed polygon. They do not require true abundances, true derivatives,
or any exact latent quantity. The following explicit computational error
budgets allow their numerical evaluation.

Let \(q_{\mathrm{num}}\geq0\) bound, in consistent fixed-dimensional norms:

- the operator error in evaluating the polygonal matrix;
- the excess residual of the chosen unit kernel vector above the least
  singular residual;
- the residual of the normal equations for the growth-contrast
  least-squares solve;
- uniform errors of the cumulative functions \(\widetilde\tau\) and
  \(\widetilde J\), including the total mass used to choose the sign,
  and the error in the separately evaluated moment vector
  \(\widetilde b\);
- uniform gradient and Hessian quadrature errors on the fixed local
  parameter ball used in the proof.

The cumulative approximations must be continuous, or piecewise continuous
with the integrals interpreted accordingly, and the moment vector must be
computed to its stated error independently. A supremum bound on an
arbitrary oscillatory approximate cumulative path alone is not a
variation bound and must not be used to justify a Stieltjes moment.
One implementation is to evaluate the ideal polygonal cumulatives and
their moments directly to certified quadrature tolerances. Their
variation is already controlled by Proposition S6.

More precisely, if \(g^{\mathrm{num}}\) and \(b^{\mathrm{num}}\) are the
computed cumulative regressor and moment, the mathematical objective is

\[
 F^{\mathrm{num}}(\theta)=
 \int_0^T\frac{\exp(\theta\cdot g^{\mathrm{num}}(t))}
                    {\widetilde p_{h,n}(t)}dt
 -\theta\cdot b^{\mathrm{num}}.
 \tag{S8.1}
\]

Small uniform cumulative errors preserve the positive regressor Gram
matrix, so this objective is strictly convex. Gradient and Hessian
quadrature are numerical oracles for (S8.1); they are not allowed to
replace it by an arbitrary nonconvex function. A positive-weight
quadrature objective is another option, provided its regressor Gram
matrix is certified positive definite and its local derivative errors
obey the same budget.

Let \(s_{\mathrm{opt}}\) bound the gradient residual at the final parameter
iterate for (S8.1); if the computed gradient has quadrature error at that
iterate, include its certified error in \(s_{\mathrm{opt}}\). The certificate
at the final iterate is needed even when it lies outside the local ball
used for the perturbation estimates.
The preceding proofs then give

\[
 \|\widetilde r-r\|+
 \|\widetilde{\widehat A}-\widehat A\|_F+
 \|\widetilde{\widehat x}-\widehat x\|_\infty
 \leq C\left(h^2+\varepsilon+\frac{\varepsilon^2}{h}
                   +q_{\mathrm{num}}+s_{\mathrm{opt}}\right).
 \tag{S8.2}
\]

Here all budgets must be small enough to retain the stated margins. To
see the kernel dependence explicitly, the exact-matrix residual becomes
at most \(2\|\Delta M\|+q_{\mathrm{num}}\), so the same singular-gap
argument applies. A residual \(q_{\mathrm{num}}\) in the contrast normal
equations changes their solution by at most
\(4q_{\mathrm{num}}/\chi^2\). Uniform cumulative and moment errors enter
the objective derivative estimates linearly.

For completeness, a small final gradient residual does not secretly
assume that the iterate is already near the unknown true parameter.
The local strong-convexity ball in Theorem S7 has fixed radius \(r_0\).
Along any ray from \(\theta_*\), convexity makes the radial derivative
nondecreasing. At radius \(r_0\) that derivative is at least
\(\lambda r_0-O(\delta_0+q_{\mathrm{num}})\). Therefore an iterate with
gradient norm below this positive number cannot lie outside the ball.
Within it, strong monotonicity gives the linear error in
\(s_{\mathrm{opt}}\) stated in (S8.2). Thus the residual stopping rule is
expressed entirely in computed quantities, while true margins govern
only its theoretical small-error threshold.

There is no assertion here of an arithmetic operation bound uniform over
arbitrarily ill-conditioned instances. Segment quadrature, evaluation of
the objective, and minimization use only the supplied polygon and the
chosen accuracy budgets.

## S9. A matching deterministic noise scale

**Theorem S9 (two-point lower bound).** Fix any model in the open
well-conditioned set of S1, and consider a sufficiently small parameter
neighborhood that preserves its positivity, interval of existence, and
conditioning margins. There are constants \(c,\varepsilon_0>0\) such
that, for every \(0\lt \varepsilon\lt \varepsilon_0\), any estimator of the
normalized scale orbit from any fixed grid of noisy relative-abundance
observations has worst-case growth-rate error at least
\(c\varepsilon\) over that neighborhood and admissible deterministic
node errors of size \(\varepsilon\).

*Proof.* Perturb one growth coordinate, say
\(r_i(s)=r_i(0)+s\), keeping the remaining physical coefficients and
the positive initial condition fixed. Growth coordinates are unchanged
by every common abundance scale transformation, so the two models are
separated by \(|s|\) in an identifiable coordinate of the quotient.
Their normalized interaction representatives may also change, which
cannot reduce this growth-coordinate separation.

On a compact neighborhood of the base trajectory, the polynomial vector
field and its parameter derivatives are uniformly bounded and locally
Lipschitz. The integral equation for the two solutions and Grönwall's
inequality give
\(\sup_{I_0}\|x_s-x_0\|\leq K|s|\). The normalization map
\(x\mapsto x/\sum_jx_j\) has bounded derivative there, so for a finite
\(L\geq1\),

\[
 \sup_{I_0}\|p_s-p_0\|\leq L|s|.
 \tag{S9.1}
\]

The parameter neighborhood can be reduced so all the S1 margins persist
along this family. Take \(s=2\varepsilon/L\) and provide the estimator
the common observations

\[
 z_j=\tfrac12\bigl(p_0(t_j)+p_s(t_j)\bigr).
\]

They are positive compositions, and by (S9.1) they lie within
\(\varepsilon\) of each of the two exact paths at every node. For the
same observed data a deterministic estimator returns the same growth
estimate. The triangle inequality forces error at least
\(|s|/2=\varepsilon/L\) in one of the two models. A randomized estimator
has the same output law under the two models; taking expectations in the
same triangle inequality gives the identical lower bound for its
worst-case expected error. This is independent of the number and
placement of grid points. \(\square\)

If \(h^2\leq C_0\varepsilon\), \(\varepsilon\leq c_0h\), and the
numerical budgets are \(O(\varepsilon)\), the upper bound (S8.2) is
\(O(\varepsilon)\), matching this local deterministic noise lower bound.
For example, an asymptotic choice \(h\asymp\sqrt\varepsilon\) lies in
this regime. This is noise-order optimality on a well-conditioned local
family. It is not joint optimality in \((h,\varepsilon)\), a statistical
minimax assertion, or a lower bound of order \(h^2\). The \(h^2\) term
is the interpolation error of this particular polygonal integration
method and is not claimed to be an information-theoretic obstruction.

## S10. Scope of the stability result

The result concerns a fixed deterministic gLV model class, positive
observations of all labelled species, known time, and explicit
conditioning margins. It makes no claim for hidden species, unknown
time reparameterizations, arbitrary model misspecification, stochastic
process noise, or a rank-degenerate trajectory. The constants may
diverge as a positivity, excitation, kernel, or convexity margin tends
to zero. Unknown constant sequencing biases are handled by the separate
gauge and calibration results; they are not silently treated as small
measurement errors here.

In particular the procedure obtains its reconstruction from noisy
relative sample values by interpolation, path integration, linear
algebra, and convex minimization. Neither \(N\), \(N'\), \(p'\), nor
\(p''\) is queried by the algorithm. Their boundedness or exact
identities appear solely in the proof of its error bound.

# 7. Unknown detection efficiencies and absolute calibration

The observation model in this section is

$$
 p_i(t)=\frac{d_i x_i(t)}{\sum_j d_jx_j(t)},\qquad d_i>0,
 \tag{P1}
$$

where the efficiencies are constant in time and unknown. Multiplicative detection bias and its overall scale ambiguity are established observation models [McLaren2019, Williamson2022]. The contribution here is the exact dynamic equivalence class and its consequences for scalar biomass calibration, after the recovery theorem has identified the observable GLV realization. No statement concerns time-varying bias, contamination, omitted species, or process noise.

## Proposition P1 (the complete positive diagonal equivalence class)

Assume that the efficiency-weighted state $z=\operatorname{diag}(d)x$ satisfies the hypotheses of the global recovery theorem. Let $(r,\widehat A,\widehat z)$ denote the normalized realization recovered from $p$, so that $\widehat z'=\operatorname{diag}(\widehat z)(r+\widehat A\widehat z)$ and $p_i=\widehat z_i/\sum_j\widehat z_j$. Then all physical realizations compatible with the complete observed path are exactly

$$
 x=\operatorname{diag}(v)\widehat z,\qquad
 A=\widehat A\operatorname{diag}(v)^{-1},\qquad
 d_i=\frac{k}{v_i},\qquad v\in(0,\infty)^n,
 \quad k>0. \tag{P2}
$$

The growth vector is the same $r$ in every realization. The scalar $k$ remains unobservable even if every physical abundance is known.

**Proof.** For a physical realization, $z_i=d_ix_i$ obeys a GLV equation with growth vector $r$ and matrix $A\operatorname{diag}(d)^{-1}$. The global theorem applies to this state and all alternative realizations. Consequently, $z=k\widehat z$ for some $k>0$, with coefficient matrix $\widehat A/k$. Set $v_i=k/d_i$. Substitution gives exactly (P2). Conversely, for any positive $v,k$, differentiating $x_i=v_i\widehat z_i$ gives

$$
 \frac{x_i'}{x_i}=r_i+\sum_j\widehat A_{ij}\widehat z_j
 =r_i+\sum_j\frac{\widehat A_{ij}}{v_j}x_j.
$$

Moreover $d_ix_i=k\widehat z_i$, so normalization gives the same $p$. This proves sufficiency as well as necessity. Multiplying every efficiency by the same positive scalar changes no normalized measurement, which proves the last assertion. Positive diagonal changes of coordinates preserve the excitation hypothesis and the rank of the row-difference matrix; thus no extra genericity assumption on a competing physical realization was used. $\square$

## Corollary P2 (what is identifiable before calibration)

The directed zero pattern and the sign of every interaction coefficient are identifiable. Within each fixed column, ratios of two nonzero entries are identifiable. The entire growth vector is identifiable. Absolute abundance, the overall interaction magnitude in each column, and the individual absolute efficiencies are not identifiable in general.

**Proof.** Every entry in column $j$ is divided by the same strictly positive $v_j$ in (P2). This preserves zeros, signs, and within-column ratios. Independent choices of $v_j$ produce the asserted ambiguities. The growth vector is unchanged by (P2). These are statements inside the specified deterministic GLV model, and are not causal assertions robust to model misspecification. $\square$

## Theorem P3 (sharp calibration rank criterion)

Suppose $m$ scalar physical measurements are available in addition to $p$:

$$
 b_\ell=w_\ell^{\mathsf T}x(t_\ell),\qquad
 w_\ell\in\mathbb R^n\text{ known},\quad 1\le\ell\le m.
$$

Define the completely determined matrix

$$
 Z_{\ell j}=w_{\ell j}\widehat z_j(t_\ell). \tag{P3}
$$

The compatible physical realizations are parametrized precisely by

$$
 \{v>0:Zv=b\}, \tag{P4}
$$

and an arbitrary common efficiency multiplier $k>0$. In particular, physical state and interaction matrix together are uniquely identified if and only if $\operatorname{rank}Z=n$. If the rank is $q\lt n$, the set (P4) has local dimension $n-q$ at the true positive vector. Consequently fewer than $n$ scalar measurements cannot identify the full physical realization. For ordinary total biomass measurements, $w_\ell=\mathbf1$, $n$ suitably chosen times suffice under the excitation hypothesis, and $n$ is sharp. Relative efficiency ratios are recovered by $d_i/d_j=v_j/v_i$; their common multiplier is not recovered.

**Proof.** Inserting (P2) into each measurement yields $Zv=b$, and no other restriction is imposed. If $Z$ has full column rank there is at most one $v$, and the true vector supplies existence. If its rank is $q\lt n$, let $v_*$ be the true vector. The affine solution set is $v_*+\ker Z$. As the positive orthant is open and $v_*>0$, a neighborhood of $v_*$ in this affine space remains positive and has dimension $n-q$. Different vectors give different strictly positive state trajectories, even in a special case where some zero interaction columns happen not to change. Thus the full physical realization is not unique.

For total biomass, the functions $\widehat z_1,\ldots,\widehat z_n$ are linearly independent by excitation. Their value vectors therefore span $\mathbb R^n$: otherwise a nonzero orthogonal vector would define a vanishing linear polynomial on the trajectory. Choose $n$ times giving a basis. The resulting $Z$ is invertible. No matrix with fewer than $n$ rows can have full column rank. The ratio formula follows from (P2). $\square$

This lower bound also covers a finite adaptive sequence of noiseless scalar measurements whose times and weights are selected from the observed path and the previously obtained scalar values. For a fixed realized sequence, all sufficiently small perturbations in the final kernel of $Z$ reproduce the same preceding values; inductively the selection rule then selects the same times and weights. Adaptation does not remove the remaining affine family. This does not count a vector-valued abundance assay as one scalar measurement.

## Corollary P4 (known relative efficiencies require one biomass value)

If the ratios $d_i/d_j$ are known, then $v$ is known up to a common positive multiplier. A single positive total biomass value determines that multiplier. In particular this applies to unbiased compositional measurements, where all efficiencies are equal. The one-calibration principle in this case was already discussed by Remien et al. [Remien2021]; the distinction here is the exact loss of that principle when all species-specific efficiencies are unknown.

**Proof.** Write $v=c v_0$ for a known positive vector $v_0$. At any time, $b=c\sum_jv_{0j}\widehat z_j>0$ determines $c$ uniquely. $\square$

## Proposition P5 (calibration perturbation)

Let $\sigma=\sigma_{\min}(Z)>0$, and suppose estimates obey $\|\widetilde Z-Z\|_2\le e_Z\lt \sigma$ and $\|\widetilde b-b\|_2\le e_b$. For the least-squares solution $\widetilde v=\widetilde Z^+\widetilde b$,

$$
 \|\widetilde v-v\|_2
 \le\frac{e_b+e_Z\|v\|_2}{\sigma-e_Z}. \tag{P5}
$$

On classes where $v_j\ge v_0>0$, this estimate and the recovery bound of Section 6 give corresponding local bounds for physical $x$, $A$, and all relative efficiencies. If the right side of (P5) is below $v_0/2$, the estimated vector is itself positive.

**Proof.** The least singular value of $\widetilde Z$ is at least $\sigma-e_Z$. Since it has full column rank,

$$
 \widetilde v-v
 =\widetilde Z^+(\widetilde b-\widetilde Z v),
$$

which proves (P5). The remaining maps are products and divisions by coordinates bounded away from zero. Their derivatives are bounded on the indicated compact region, so the stated perturbation estimates follow from the mean-value inequality. No uniform bound is asserted as $\sigma$ or $v_0$ approaches zero. $\square$

# 8. Scope and degeneracy

## Proposition P6 (two exact obstructions)

Neither arbitrary positive trajectories nor observation over an arbitrarily long interval guarantees identification without excitation and structural hypotheses.

1. At a fixed positive equilibrium $x_*$, every matrix $A$ paired with $r=-Ax_*$ produces the same constant composition. The ambiguity is much larger than a common scale.
2. If all rows of $A$ are equal, write $A=\mathbf1 b^{\mathsf T}$. The observed path obeys

$$
 \frac{d}{dt}\log\frac{p_i}{p_n}=r_i-r_n,
$$

independently of $b$, the initial total abundance, and a common additive change of all growth rates. These different parameter choices give the same composition on any shared interval of positive existence.

**Proof.** The first statement follows by substitution. For the second, the identical interaction rows cancel in the logarithmic ratios. For any positive initial total, the scalar equation

$$
 N'=N\left(\sum_i p_i r_i+N b^{\mathsf T}p\right)
$$

has a positive local solution. Combined with the common observed composition this supplies the corresponding GLV realization. A common additive change of $r$ also cancels from all ratios. $\square$

The rank-two condition is sufficient and generic for $n\ge3$; it is not claimed to be necessary in every exceptional model. The separate two-species argument in Appendix A uses additional algebraic information. The deterministic observation theorem of Section 6 controls approximation on fixed conditioned classes; its conclusion alone supplies no statistical sampling distribution. The count model and finite-sample guarantees are introduced separately in Section 12. None of these theorems guarantees uniformly stable estimation near an equilibrium, a vanishing species, a vanishing kernel gap, or a singular calibration design. It does not establish robustness to demographic or environmental process noise, hidden taxa, changing detection efficiencies, unobserved external forcing, or the correctness of GLV as a biological model.

# 9. Reproducible finite checks

The proofs above establish the general statements. Separate computations test algebraic identities, the proposed path computation, and the infinitesimal observation kernel on explicit inputs. Neither is a replacement for the proofs, a proof-assistant certificate, or an evaluation on biological data. The scripts and complete result records accompany this manuscript.

## 9.1 Exact rational finite-jet example

The script `code/verify_exact.py` uses exact rational and symbolic arithmetic. Set $r=(1,3,9)$, $A=-I_3$, and $x(0)=(1/2,1,3)$. With $z=e^t$, the positive solution is

$$
 x_1=\frac{z}{z+1},\qquad
 x_2=\frac{3z^3}{z^3+2},\qquad
 x_3=\frac{9z^9}{z^9+2}.
$$

At $z=1+k/4$, $k=0,\ldots,8$, the nine nonconstant monomials of degree at most two have a nonsingular evaluation matrix. The observation lift is a $9\times9$ matrix of rank eight. All nine nodes are effective, and the first four have full affine state rank. A rational normalization $U_{11}=-2$, oriented by positive recovered total, gives $a=(-8,-6)$, $r=(1,3,9)$, and $\widehat A=-2I_3$. All state and parameter comparisons are exact. This example deliberately uses a rational scale, rather than the unit Euclidean gauge needed for the stability estimates.

The script independently constructs the observation derivatives by symbolic $z\,d/dz$ and by the quotient rule, and checks that they agree. It also verifies the two-species factor identity (C.32) and the nonzero witness $E=16$. The complete rational determinants and matrix hashes appear in `results/exact_certificate.json`. This calculation tests the finite-jet theorem, which explicitly requires derivatives. It does not test derivative-free recovery from only nine proportion values.

## 9.2 Recovery using composition values alone

The function `recover(t,p)` in `code/verify_path_recovery.py` receives only sample times and positive composition vectors. Its construction follows Sections 4–6: integrate coefficient one-forms along the observed polygon, find a least singular direction, solve the growth contrasts, construct the clock and cumulative states, and minimize a positive-weight quadrature version of the exponential objective. The implementation whitens its feature Gram matrix to improve numerical conditioning. Neither the generating parameters nor true derivatives are supplied to this function.

For an interacting three-species example we use

$$
 A=\begin{pmatrix}
 -0.12&-1.10&0.90\\
 0.90&-0.15&-1.00\\
 -1.00&0.90&-0.10
 \end{pmatrix},\quad
 r=(0.32,0.25,0.20),\quad
 x(0)=(0.25,2.00,1.20),\quad T=16.
$$

An ODE solver creates the test observations. It is outside the recovery procedure and is used again only to measure errors. The code uses eighteen approximately equal, disjoint observation windows and eight-point Gauss–Legendre quadrature on polygon segments. The noisy inputs use a fixed pseudorandom seed, zero-sum coordinate perturbations, and maximum Euclidean node error $\epsilon$. The state error in the table is the maximum Euclidean error at sampled nodes; it is not a separately certified continuum supremum.

| Mesh $h$ | Noise bound $\epsilon$ | Growth error | Scaled interaction error | Maximum state node error |
|---:|---:|---:|---:|---:|
| $0.0100$ | $0$ | $3.5536\,10^{-5}$ | $7.6407\,10^{-6}$ | $2.5001\,10^{-4}$ |
| $0.0050$ | $0$ | $8.8837\,10^{-6}$ | $1.9101\,10^{-6}$ | $6.2513\,10^{-5}$ |
| $0.0025$ | $0$ | $2.2207\,10^{-6}$ | $4.7751\,10^{-7}$ | $1.5628\,10^{-5}$ |
| $0.0100$ | $10^{-4}$ | $3.5898\,10^{-3}$ | $6.5309\,10^{-4}$ | $6.8305\,10^{-3}$ |
| $0.0050$ | $2.5\,10^{-5}$ | $5.8415\,10^{-4}$ | $1.0609\,10^{-4}$ | $1.5866\,10^{-3}$ |
| $0.0025$ | $6.25\,10^{-6}$ | $1.5731\,10^{-4}$ | $2.9473\,10^{-5}$ | $4.1033\,10^{-4}$ |

In the three noiseless runs, halving the mesh reduces the errors by approximately a factor of four, consistent with the interpolation term in the theorem. All six runs report successful numerical minimization, with whitened gradient norms below $10^{-11}$. The smallest observed proportion is about $0.0676$, the next-to-smallest lift singular value about $0.0277$, and the minimum sampled projection norm about $0.096$. These finite diagnostics indicate that this particular example is not close to those numerical degeneracies; they do not provide rigorous lower bounds for the whole path or for other models.

The quadrature and floating-point linear algebra are not interval certified. Therefore these runs do not certify the budgets $q_{\mathrm{num}},s_{\mathrm{opt}}$ of Section S8. The noisy table is a fixed numerical check, not a statistical risk estimate, a worst-case experiment, or a comparison with BEEM or iLV. The proof of the error bound and its deterministic lower bound is independent of the chosen simulation.

## 9.3 Exact infinitesimal kernels and a negative control

The accompanying `continuation-20261127/code/check_sensitivity.py` computes Taylor sensitivities with exact rational arithmetic. It tests two interacting models with initial total one, in dimensions three and four. Both have rank at least two in the row-difference matrix and nonzero degree-two Lie–Wronskians. The full sensitivity kernel has dimension one and is exactly the scale vector $(0,A,-x_0)$; restricting to the initial-total-one tangent space gives full column rank.

| Exact instance | Unnormalized parameter dimension | Exact sensitivity rank | Unnormalized nullity | Normalized sensitivity rank |
|---|---:|---:|---:|---:|
| Three-species regular model | 15 | 14 | 1 | 14 |
| Four-species regular model | 24 | 23 | 1 | 23 |
| Three-species equilibrium with rank-two contrasts | 15 | 5 | 10 | 5 |

The rational model coefficients, nonzero maximal minors, Lie–Wronskian determinants, and script hash are recorded in `continuation-20261127/results/sensitivity_checks.json`. For the three-species regular example, the Taylor recurrence is cross-checked against direct symbolic Lie differentiation at orders zero through two: all 90 gradient entries agree exactly. The equilibrium example demonstrates why row-difference rank alone does not replace excitation.

An additional floating-point ODE sensitivity computation uses 29 raw observation times for three species and 47 for four species on $[0,3]$. The observed ranks are 14 and 23, with smallest singular values approximately $1.21008\cdot10^{-4}$ and $7.09126\cdot10^{-5}$. These are finite diagnostic values, not verified lower bounds for a parameter box, and do not instantiate the terminating interval procedure of Theorem X6. The global-enclosure theorem is supported by its analytic inequalities and nonvacuity proof; no numerical output here is represented as a completed interval certificate for Theorem G5.

# 10. Interpretation and limitations

The global identifiability statement resolves the arbitrary-dimension extension of the source conjecture in the stated generic sense. The constructive contribution is a factorization of the inverse problem: a linear observation kernel determines contrasts and a scale clock, and a strictly convex exponential moment problem determines the missing common row and growth rate. The discrete theorem supplies a local conditioned guarantee for this same inverse from sample values, including a finite perturbed minimizer and the return map to parameters and states.

The mathematical result leaves several different questions open. Optimal joint dependence on mesh spacing and bounded noise is not determined. Constants and sample requirements can be unfavorable near poorly excited trajectories, and no dimension-uniform complexity bound is given. Independent count sampling is addressed in Section 12. Process noise, unmeasured species, changing efficiencies, and departures from GLV dynamics remain separate observation and model questions. The all-candidate enclosure of Section 11 requires a supplied curvature budget; finite samples do not validate that budget. The finite-value bounds of Section 12 require a known compact search class and may involve expensive global optimization. Neither result supplies a dimension-uniform complexity or sharp sample-count theorem. A future comparison with biological data or existing software would have to address those issues on its own terms.

## Source-access and verification statement

The bibliography and source audit distinguish directly read primary texts from access limitations. The Remien et al. main text was read, but its supplementary Mathematica calculations were not independently executed. BEEM's main text and eleven-page supplementary figures were read; the supplementary data workbooks and software were not fully audited. Both iLV correction notices were read; their paired PDF versions were not compared word by word. The 2025 dynamic-modeling workflow's main text was read, but its S1 supplement could not be obtained through the returned expired signed URL. McLaren et al. was checked through accessible primary indexed passages on the mathematical bias model and calibration, while direct publisher access was restricted. The other cited claims rely on the specific primary material documented in the source audit. These limitations do not constitute evidence that an unread source lacks a related result. The additional comparison uses the author-hosted full text of Sontag for Theorem 2 and its vector-output reduction; author manuscripts of Dattner–Klaassen and Qi–Zhao for their stated estimation results; and the accessible cLV publisher text. For Raïssi–Ramdani–Candau, the inspected publisher material includes the abstract, problem formulation, prior parameter/search sets, validated-integration and set-inversion passages; the complete PDF was not acquired. For Duan–Rubin–Swigon, only primary indexed abstract and metadata were obtained. The 2026 robust-calibration journal article was checked through publisher metadata and abstract, and its author-deposited supplementary record through the file inventory and description; the technical PDFs were inaccessible. No absence-of-theorem claim is inferred from those access limits.

This manuscript is a research draft with complete written proofs and separate computational checks. It has not undergone external journal peer review. Formal proof-assistant verification is a separate, future deliverable; no theorem here is represented as already verified by a proof-assistant kernel.


# 11. Observable global enclosures from noisy compositions

## G1. The question and the admissible class

The exact inverse in Sections 3–5 and its local perturbation theorem do not, by themselves, give a numerical error radius from observations. The constants in a local perturbation theorem can depend on the unknown realization, and a locally accurate fit does not exclude a distant compatible realization. We give a sufficient certificate that addresses both issues for the compositional GLV model. The certificate uses linear algebra, integrals of the observed polygon, and a convex residual test. It does not enumerate boxes in the GLV parameter space.

Fix $n\ge3$, $I_0=[0,T_0]$, and positive composition vectors $y_j$ at nodes

$$0=t_0\lt t_1\lt \cdots\lt t_N=T_0,\qquad h=\max_j(t_j-t_{j-1}).$$

The observation budgets are $\epsilon\ge0$ and $B_2\ge0$. Let $\mathcal C$ be the class of **all** positive autonomous $n$-species GLV realizations on $I_0$ for which

$$\max_j\|p(t_j)-y_j\|_2\le\epsilon,
\qquad \|p''\|_{\infty,2}\le B_2. \tag{G1}$$

There is no parameter box, a priori bound on $r$ or $A$, excitation hypothesis, or assumed closeness to an estimated parameter in this definition. The curvature budget is an explicit assumption on every candidate. It is not inferred from finitely many values. We exclude neither rank-deficient contrasts nor distant parameter branches in advance. The certificate will either rule out this class, enclose every member, or return no conclusion. An enclosure does not establish that the class is nonempty.

Write $y$ for the polygonal interpolation of the observations, $\bar\gamma=(t,y(t))$, and

$$
E_p=\epsilon+B_2h^2/8,\quad
D_V=T_0B_2h+2N\epsilon,\quad
\bar V=\operatorname{TV}(\bar\gamma),\quad
\rho=\min_{i,j}y_{j,i}-E_p.
\tag{G2}
$$

We require $\rho>0$. All norms on coefficient vectors below are Euclidean, matrix bounds use the induced operator norm unless a Frobenius norm is displayed, and variations use Euclidean arc length. Set

$$\mathcal E(L_0,L_1)
=2L_0E_p+L_1E_p(\bar V+3D_V/2). \tag{G3}$$

All entries of (G2)–(G3) are observed or supplied quantities. On an arbitrary subinterval of $I_0$, they remain valid bounds; using the full interval makes them conservative.

**Lemma G1 (uniform, computable integral discrepancy).** For every member of $\mathcal C$,

$$\|p-y\|_\infty\le E_p,\quad
\operatorname{TV}(p-y)\le D_V,\quad
\operatorname{TV}((t,p))\le\bar V+D_V. \tag{G4}$$

If a scalar- or Euclidean-vector-valued one-form has norm at most $L_0$ and exterior derivative norm at most $L_1$ on the straight ribbon between $(t,p)$ and $(t,y)$, then the difference of its integrals on any subinterval is at most $\mathcal E(L_0,L_1)$.

*Proof.* Let $p_h$ interpolate the exact values $p(t_j)$. The interpolation bound is $\|p-p_h\|_\infty\le B_2h^2/8$. On one interval of length $h_j$, its secant slope is an average of $p'$, so the integral of the slope discrepancy is at most $B_2h_j^2$. Summing gives $\operatorname{TV}(p-p_h)\le T_0B_2h$. The polygon with vertex errors $p(t_j)-y_j$ has supremum norm at most $\epsilon$ and variation at most $2N\epsilon$. This proves (G4). Apply the ribbon identity of Lemma S2 on the subinterval, bounding its two endpoint displacements by $E_p$, the first path variation by $\bar V+D_V$, and the displacement variation by $D_V$. The same proof holds for a vector-valued form, using the norm of the alternating bilinear map. $\square$

## G2. A spectral test excludes all distant contrast vectors

Set $m=n-1$ and $K=mn+n\binom m2$. Fix finitely many windows, with a total of $R\ge K$ scalar lift rows. Form $\bar M$ from the observed polygon using (S1.4). For example, the coefficient forms are

$$\omega_{ik}=y_k(dy_i/y_i-dy_n/y_n),\qquad \nu_k=y_k\,dt.$$

On the positive-simplex ribbon their norms and exterior derivative norms are bounded by $2/\rho$; indeed

$$d\omega_{ik}=dy_k\wedge dy_i/y_i-dy_k\wedge dy_n/y_n,$$

and the apparently more singular self-wedge terms vanish. Define

$$e_M=\sqrt{RK}\,\mathcal E(2/\rho,2/\rho). \tag{G5}$$

Let $s_0\le s$ be the smallest and second-smallest singular values of $\bar M$, counting all $K$ singular values. If $s_0>e_M$, the class $\mathcal C$ is empty. Otherwise require

$$s_0\le e_M\lt s. \tag{G6}$$

Let $\bar v=(\bar U,\bar C)$ be a unit least right singular vector, and put

$$d_v=\sqrt2\,e_M/s. \tag{G7}$$

**Lemma G2 (all-candidate contrast enclosure).** Under (G6), every member of $\mathcal C$ has nonzero row-difference matrix $B$, its exact lift matrix has a one-dimensional kernel, and one sign of

$$v=\kappa(B,C^0),\qquad
\kappa=(\|B\|_F^2+\|C^0\|_F^2)^{-1/2},\quad
C^0_{ij}=a_iB_j-a_jB_i,$$

satisfies $\|v-\bar v\|\le d_v$.

*Proof.* Lemma G1 entrywise gives $\|M-\bar M\|\le e_M$. If $B\ne0$, the displayed nonzero vector belongs to $\ker M$ by the GLV log-ratio identity. If $B=0$, the log-ratio derivative is the constant vector $a$. Then every $U\in\mathbb R^{m\times n}$, paired with $C_{ij}=a_iU_j-a_jU_i$, belongs to $\ker M$; its dimension is at least $mn>1$. In either case $M$ has a nontrivial kernel. Therefore $s_0\le e_M$ is necessary for a compatible realization. Weyl's singular-value inequality and $e_M\lt s$ imply that $\dim\ker M\le1$, ruling out $B=0$ and proving equality of the kernel dimension to one.

Choose the sign of $v$ to have nonnegative inner product with $\bar v$, and decompose $v=b\bar v+w$, $w\perp\bar v$. The images of these two components under $\bar M$ are orthogonal. Thus $s\|w\|\le\|\bar Mv\|\le e_M$. Since both vectors are unit and $b\ge0$, $\|v-\bar v\|\le\sqrt2\|w\|$. This proves (G7), without a genericity assumption on any candidate. $\square$

Construct $T_{\bar U}b=(b_i\bar U_j-b_j\bar U_i)_{i\lt j}$ and define

$$\chi=\sigma_{\min}(T_{\bar U}),\quad
\bar a=T_{\bar U}^{+}\bar C.
$$

Require $\chi>d_v$ and set

$$A_*=(\chi-d_v)^{-1},\qquad
d_a=\frac{d_v(1+A_*)}{\chi}. \tag{G8}$$

**Lemma G3 (observable intercept control).** Every candidate in Lemma G2 has $\operatorname{rank}U\ge2$, $\|a\|\le A_*$, and $\|a-\bar a\|\le d_a$. Also $\|\bar a\|\le1/\chi\le A_*$.

*Proof.* The exact identity

$$\|T_Ub\|^2=\|b\|^2\|U\|_F^2-\|U^{\mathsf T}b\|^2$$

shows $\|T_U-T_{\bar U}\|\le\|U-\bar U\|_F\le d_v$. Hence $T_U$ has least singular value at least $\chi-d_v>0$, which forces $\operatorname{rank}U\ge2$. The exact equation $T_Ua=C$ and $\|C\|\le1$ give $\|a\|\le A_*$. As $T_{\bar U}^{+}T_{\bar U}$ is the identity,

$$a-\bar a=T_{\bar U}^{+}\{C-\bar C+(T_{\bar U}-T_U)a\},$$

proving the error bound. The same pseudoinverse bound gives $\|\bar a\|\le\|\bar C\|/\chi\le1/\chi$. No exact consistency of the noisy equations is assumed. $\square$

## G3. Observable clock and feature bounds

Choose a positive-length recovery interval $I=[t_*,t_*+T]\subseteq I_0$ and use the local time $t-t_*$. Compute

$$\bar z=\min_{t\in I}\|\bar U y(t)\|,
\qquad z=\bar z-d_v-E_p>0. \tag{G9}$$

The minimum of the norm of an affine vector on each polygon segment is a one-variable quadratic minimization; no true state enters (G9). This lower bound also holds when the matrix and path interpolation parameters are chosen independently. Indeed, for any matrix interpolation $U_s$ and any path interpolation $p_t$ at the same physical time, $\|U_sp_t-\bar Uy\|\le\|U_s-\bar U\|\|p_t\|+\|\bar U\|\|p_t-y\|\le d_v+E_p$. Thus every ribbon and parameter segment used below has $\|U_sp_t\|\ge z$.

Let

$$L_\ell=2\sqrt m/\rho,\quad L'_\ell=2\sqrt m/\rho^2,$$

and define the following deliberately conservative constants:

$$
L_0=\frac{A_*+L_\ell}{z},\qquad
L_1=2\left(\frac{A_*+L_\ell}{z^2}+\frac{L'_\ell}{z}\right),\qquad
D_\omega=\frac{(A_*+L_\ell)d_v}{z^2}+\frac{d_a}{z}.
\tag{G10}
$$

Compute the signed observed clock and integrated states,

$$
d\bar\tau=
\frac{\bar Uy\cdot(d\log(y_i/y_n)_{i\lt n}-\bar a\,dt)}{\|\bar Uy\|^2},
\quad \bar\tau(t_*)=0,
\quad \bar J_j(t)=\int_{t_*}^{t} y_j\,d\bar\tau,
\quad \bar g=(1,t-t_*,\bar J).
\tag{G11}
$$

Define

$$E_\tau=\mathcal E(L_0,L_1)+D_\omega\bar V,
\qquad E_g=\mathcal E(L_0,2L_0+L_1)+D_\omega\bar V. \tag{G12}$$

Orient $\bar v$ so that $\bar\tau(t_*+T)>0$, and require the stronger test

$$\bar\tau(t_*+T)>E_\tau. \tag{G13}$$

Put $\bar G=\sup_I\|\bar g\|$, $G_* =\bar G+E_g$, and choose any computed upper bound $V_\tau\ge\operatorname{TV}(\bar\tau)$, for example $V_\tau=L_0\bar V$. Finally, with $\bar b=\int_I\bar g\,d\bar\tau$, set

$$E_b=E_gV_\tau+
E_\tau\{G_*+T+\bar\tau(t_*+T)+E_\tau\}. \tag{G14}$$

**Lemma G4 (uniform clock, feature and moment enclosures).** For every member of $\mathcal C$, the sign chosen by (G13) agrees with its positive normalization $\kappa>0$. Its exact quantities in (C.21)–(C.25) obey

$$\|\tau-\bar\tau\|_\infty\le E_\tau,
\quad \|g-\bar g\|_\infty\le E_g,
\quad \|b-\bar b\|\le E_b. \tag{G15}$$

*Proof.* Write $u=Up$, $w=u/\|u\|^2$, and $D(p)dp=(dp_i/p_i-dp_n/p_n)_{i\lt n}$. The clock one-form is

$$\omega(U,a)=-w\cdot a\,dt+w^{\mathsf T}D(p)\,dp.$$

On the ribbon $\|w\|\le z^{-1}$, $\|Dw/du\|\le z^{-2}$, $\|D(p)\|\le L_\ell$, and the derivative norm of $D(p)$ is at most $L'_\ell$. Also $\|U\|\le1$ and $\|a\|\le A_*$. Thus its coefficient norm is at most $L_0$, its exterior derivative norm at most $L_1$, and its coefficient change under $(U,a)\mapsto(\bar U,\bar a)$ at a fixed path point is at most $D_\omega$. The last assertion follows by integrating the derivative of $u/\|u\|^2$ along the segment between the two matrices; (G9) bounds that entire segment away from zero. Lemma G1 and the variation bound for integrating a changed coefficient give the first part of (G15), uniformly over prefixes.

For the vector-valued form $p\omega$, the norm is at most $L_0$. Its exterior derivative has norm at most $2L_0+L_1$, since

$$d(p\omega)(v,w)=v_p\omega(w)-w_p\omega(v)+p\,d\omega(v,w).$$

Its parameter-coefficient difference is at most $D_\omega$. Applying the same argument gives $\|J-\bar J\|_\infty\le E_g$ and hence the feature bound. For a true GLV realization, the exact clock has density $N/c$, where $(U,C)=c(B,C^0)$. Its density has a constant nonzero sign. The positive total mass forced by (G13) therefore makes $c>0$ and identifies $c=\kappa$. This step does not assume that the noisy clock has positive increments.

For the moment, write

$$b-\bar b=\int_I(g-\bar g)d\bar\tau+\int_I g\,d(\tau-\bar\tau).$$

The first term is bounded by $E_gV_\tau$. The second is bounded by integration by parts by

$$E_\tau\{\|g(t_*+T)\|+\operatorname{TV}(g)\}.$$

The initial cumulative clock discrepancy is zero. Because $J'=p\tau'$ and $\tau'>0$, $\operatorname{TV}(g)\le T+\tau(t_*+T)$. Use the preceding bounds to obtain (G14). $\square$

## G4. A global convex exclusion test

Compute the unweighted observed Gram matrix

$$\bar Q=\int_I\bar g\bar g^{\mathsf T}dt,\qquad
\gamma=\lambda_{\min}(\bar Q),\qquad
\gamma_* =\gamma-TE_g(2\bar G+E_g)>0. \tag{G16}$$

Define the observed convex function

$$\bar F(\theta)=\int_I\frac{e^{\theta\cdot\bar g}}{y_n}\,dt-\theta\cdot\bar b.$$

Choose any computed center $\theta_c\in\mathbb R^{n+2}$, a proposed radius $R_\theta>0$, and an upper bound $\eta\ge\|\nabla\bar F(\theta_c)\|$. Global optimization of a GLV fit is unnecessary; the center may be found by minimizing this convex function, but the test uses its gradient residual and does not presuppose that a minimizer exists. Put $H=\|\theta_c\|$ and

$$
E_\nabla=T e^{HG_*}
\left\{\frac{(1+HG_*)E_g}{\rho}
       +\frac{G_*E_p}{\rho^2}\right\}+E_b,
\quad q=\eta+E_\nabla,
\quad \lambda=e^{-(H+R_\theta)G_*}\gamma_*.
\tag{G17}
$$

The final test is

$$q\lt \lambda R_\theta. \tag{G18}$$

**Theorem G5 (global observable enclosure without a parameter box).** Suppose $\rho>0$, (G6), $\chi>d_v$, $z>0$, (G13), $\gamma_*>0$, and (G18) hold, with constants as defined above. Then every realization in $\mathcal C$ has its positively normalized reference parameter

$$\theta_*=(\log\widehat x_n(t_*),r_n,\widehat A_{n1},\ldots,\widehat A_{nn})$$

in $B(\theta_c,R_\theta)$ and in fact

$$\|\theta_* -\theta_c\|\le E_\theta:=q/\lambda\lt R_\theta. \tag{G19}$$

There is no assumed bound on $\theta_*$ and no local-neighborhood assumption in this assertion. With

$$\bar r=(\theta_{c,t}+\bar a_1,\ldots,\theta_{c,t}+\bar a_m,\theta_{c,t}),
\quad \bar A_i=\theta_{c,J}+\bar U_i\ (i\lt n),\quad \bar A_n=\theta_{c,J},$$

every compatible normalized realization satisfies

$$\|r-\bar r\|\le\sqrt n E_\theta+d_a,
\qquad \|\widehat A-\bar A\|_F\le\sqrt n E_\theta+d_v. \tag{G20}$$

Define $\bar x_i=(y_i/y_n)e^{\theta_c\cdot\bar g}$. For every $i$ and $t\in I$,

$$
e^{-E_x}\bar x_i(t)\le\widehat x_i(t)\le e^{E_x}\bar x_i(t),
\qquad E_x=G_*E_\theta+HE_g+2E_p/\rho.
\tag{G21}
$$

*Proof.* The feature bound gives

$$\left\|\int_Igg^{\mathsf T}dt-\bar Q\right\|
\le TE_g(2\bar G+E_g),$$

so every true feature Gram has least eigenvalue at least $\gamma_*>0$. Each true function

$$F(\theta)=\int_I e^{\theta\cdot g}/p_n\,dt-\theta\cdot b$$

is therefore strictly convex on the whole Euclidean space. The GLV identity in Theorem C14 gives its stationary point $\theta_*$, which is consequently its unique global minimizer. This identity requires no genericity after the clock and Gram certificates have been verified.

For $f(g,p_n)=g e^{\theta_c\cdot g}/p_n$, the derivative norm in $g$ is at most $e^{HG_*}(1+HG_*)/\rho$, and its derivative norm in $p_n$ is at most $G_*e^{HG_*}/\rho^2$. The segment between the true and observed arguments obeys these bounds. Integration and (G15) give $\|\nabla F(\theta_c)\|\le q$.

For every $\theta\in B(\theta_c,R_\theta)$, $\|g\|\le G_*$ and $p_n\le1$ imply

$$\nabla^2F(\theta)=\int_I gg^{\mathsf T} e^{\theta\cdot g}/p_n\,dt\succeq\lambda I.$$

On the boundary, $v=\theta-\theta_c$ satisfies

$$v\cdot\nabla F(\theta_c+v)\ge\lambda R_\theta^2-qR_\theta>0.$$

Minimize $F$ on this closed ball. No boundary point can be a minimizer: its derivative in the inward radial direction is strictly negative. Thus a minimizer is interior and stationary. Global strict convexity identifies it with $\theta_*$, excluding every distant parameter branch at once. Strong monotonicity along the segment to this interior point then yields

$$\lambda\|\theta_* -\theta_c\|^2
\le-\nabla F(\theta_c)\cdot(\theta_* -\theta_c)
\le q\|\theta_* -\theta_c\|,$$

which proves (G19). Copying the reference growth and interaction row to $n$ rows and using the intercept and contrast bounds gives (G20). Finally,

$$|\theta_*\cdot g-\theta_c\cdot\bar g|
\le G_*E_\theta+HE_g,$$

and both log-composition ratios differ by at most $2E_p/\rho$. Exponentiation proves (G21). $\square$

The use of a whole-space strictly convex function in the boundary test is essential. A positive Hessian near a numerical GLV fit alone would not exclude another distant fit. Here every admissible realization has its own globally convex inverse objective, and the same observed inequalities place all their minimizers in one ball.

**Centered exponential bounds.** The sufficient test can be made less conservative without an extra assumption. Compute any bounds

$$m_c\le\inf_I\theta_c\cdot\bar g,\qquad M_c\ge\sup_I\theta_c\cdot\bar g.$$

In (G17), replace $e^{HG_*}$ by $e^{M_c+HE_g}$ and replace $e^{-(H+R_\theta)G_*}$ by $e^{m_c-HE_g-R_\theta G_*}$. All conclusions remain valid. Along the feature interpolation, $\theta_c\cdot g\le M_c+HE_g$; for every parameter in the ball, $\theta\cdot g\ge m_c-HE_g-R_\theta G_*$. These are exactly the exponential upper and lower bounds used in the proof. A chosen invertible linear feature transformation may likewise be used, provided all feature-error, Gram and output-coordinate bounds are transformed explicitly; an unaccounted numerical preconditioner is not a certificate.

**Corollary G6 (certified signs and unknown constant efficiencies).** An entry of $\bar A$ whose absolute value exceeds $\sqrt n E_\theta+d_v$ has the same sign in every normalized realization in $\mathcal C$. Under unknown constant positive detection efficiencies, the same sign statement applies to the corresponding physical interaction, because each physical interaction column is multiplied by a positive scalar. Exact zero recovery is not asserted under nonzero observation error.

## G5. Nonvacuity, numerical meaning, and a necessary limitation

**Proposition G7 (eventual success on the original good class).** Fix one realization satisfying the exact lift, intercept, clock-window, and feature-Gram conditions of Sections 3–5. Choose a finite successful set of windows and a recovery interval with a positive clock denominator. Supply any finite valid curvature bound on $I_0$. For a quasi-uniform sequence of finer meshes, if $\epsilon=O(h^2)$, all strict tests above eventually hold for centers converging to the exact convex minimizer with gradient residual tending to zero. Consequently the enclosure is not merely a conditional statement about an empty set of possible observations.

*Proof.* In this regime $E_p=O(h^2)$ and $D_V=O(h)$; the polygonal variation is bounded. Hence $e_M\to0$, and the observed singular gap converges to the positive exact gap. The subsequent contrast and intercept errors tend to zero, the clock margin stays positive, and $E_\tau,E_g,E_b\to0$. The exact positive clock mass and feature Gram imply eventual (G13) and (G16). Local existence of the noisy convex minimizer follows from the perturbation result in Section 6, or directly from the radial argument on a fixed ball around the true parameter. This proves that centers with the required residual exist and can be approximated. For any fixed positive $R_\theta$, the lower bound $\lambda$ converges to a positive number, whereas $q\to0$, proving (G18). All limits concern this fixed good realization; no dimension-uniform sample count is claimed. $\square$

For actual numerical certification, interval enclosures must be used for all inequalities. Piecewise polynomial observations stay a certified distance from the logarithmic and clock singularities, so each one-dimensional integral of the displayed smooth, computable functions admits verified quadrature to any prescribed tolerance. The quadratic denominator minimum can be bounded directly on each segment. Singular values, pseudoinverse solves, and Gram eigenvalues need verified error bounds as well. One may enclose the exact least singular vector using its isolated eigenspace, or charge its certified approximation error to $d_v$. Ordinary floating-point evaluation without such error accounting is a diagnostic only. The theorem is an explicit analytic certificate and does not claim that the accompanying diagnostic program is an interval-certified implementation.

The input curvature budget is indispensable to the stated all-candidate interpretation. It does not bound the GLV parameters directly, but it is a substantive restriction on the admissible paths.

**Proposition G8 (uniform-time aliasing and unbounded competitors).** For three species and any uniform sampling interval $h>0$, there exist one strictly positive composition vector and infinitely many GLV parameter matrices, of unbounded norm in the normalization $N(0)=1$, whose compositions equal that vector at every time $jh$. Their composition curvatures are unbounded.

*Proof.* Consider $r=0$ and

$$A_0=\begin{pmatrix}0&-1&1\\1&0&-1\\-1&1&0\end{pmatrix}.$$

The simplex $\sum_i x_i=1$ is invariant because $x^{\mathsf T}A_0x=0$. On its positive interior, $x_1x_2x_3$ is conserved because the column sums of $A_0$ vanish. For any $c\in(0,1/27)$, its level set is a compact smooth simple closed curve: it is the boundary of a strictly convex superlevel set of the strictly concave function $\sum_i\log x_i$, and the only interior critical point is $(1/3,1/3,1/3)$. The vector field is tangent and nonzero on this curve. It therefore has a positive finite period $P$. Fix an initial point $x_0$ on the curve. For each positive integer $k$, the matrix $A_k=(kP/h)A_0$ traverses the same orbit with period $h/k$, so $p_k(jh)=x_0$ for every integer $j$. Its norm diverges. A nonconstant periodic $C^2$ function has nonzero second derivative somewhere; time scaling multiplies its supremum second derivative by $(kP/h)^2$. This proves the curvature assertion. The fixed initial total removes common population scaling, and the time units are observed. $\square$

This example does not contradict finite sampling on a known compact admissible class, nor does it show aliasing near every good realization. It shows why finitely many samples alone cannot certify a universal smoothness bound or an unrestricted all-model error radius. The certificate's inconclusive outcome is scientifically necessary on such data.

## G6. Relation to earlier results

The exact lifted kernel and convex moment inverse are the starting results of this study. The line-integral ribbon estimate, singular-value perturbation, and strong convexity are established mathematical tools. Bounded-error set estimation by validated ODE integration and interval inversion also predates this work [Raissi2004]. The contribution of Theorem G5 is their specific structural combination for a hidden-total observation: every compatible GLV, without a parameter box or a presumed local branch, is reduced by observable gaps to one family of globally convex inverse objectives, and one numerical boundary inequality excludes all distant branches. The required regularity class, possible emptiness, and potential failure of the certificate are explicit. Neither a general interval-estimation method nor an unconditional identifiability claim for arbitrary finite data is being asserted as new.

# 12. Finite raw-value recovery and count observations

We study recovery from finitely many unprocessed composition values and from independent count measurements. The structural step is an infinitesimal rigidity theorem: at a degree-two excited realization with row-difference rank at least two, the complete compositional sensitivity has exactly the common-scale kernel. After fixing that scale, this gives uniform finite-sample inverse bounds on compact classes and explicit statistical consequences. The C-series and P-series labels refer to the preceding identification and calibration results.

## X1. A scale section which also contains degenerate competitors

Fix an integer $n\geq3$ and $T>0$. For a physical positive GLV trajectory, put $s=N(0)=\sum_i x_i(0)>0$, and replace

\[
 x(t)\longmapsto x(t)/s,
 \qquad A\longmapsto sA.
 \tag{X1.1}
\]

The observed proportions and the growth vector are unchanged, and the new initial total is one. This section of the common positive scaling action is unique. It contains models with zero or rank-deficient row-difference matrices. All parameters in this section of the paper use the gauge $N(0)=1$.

Write

\[
 \theta=(r,A,\xi_1,\ldots,\xi_{n-1})\in\mathbb R^d,
 \qquad d=n^2+2n-1,
 \qquad \xi_n=1-\sum_{i\lt n}\xi_i,
 \tag{X1.2}
\]

where $x_\theta(0)=\xi>0$. Let $\Omega_T$ be the open set of such parameters whose positive solution exists on a neighborhood of $[0,T]$. The response is

\[
 P(\theta,t)=p_\theta(t)=
 \frac{x_\theta(t)}{\mathbf1^Tx_\theta(t)}.
 \tag{X1.3}
\]

The polynomial ODE and its rational observation map imply that $P$ is real analytic locally in $(\theta,t)$, and is continuously differentiable to every finite order on compact subsets of its domain. Derivatives with respect to parameters can be computed by the ordinary first- and higher-order variational equations. They are not derivatives of the observed data.

A parameter is called **regular here** if its true trajectory has the degree-two polynomial excitation of C5 and its row-difference matrix $B$ has rank at least two. This is a sufficient regularity condition for the results below, not a characterization of every identifiable realization. The explicitly checkable conditions $W_2(\theta)\ne0$ and a nonzero two-by-two minor of $B$ are sufficient by C6–C7.

This gauge differs from the coefficient normalization used for the global observable enclosure. To make the relation explicit, write $C_{ij}=a_iB_j-a_jB_i$ and, for a model already in the $N(0)=1$ gauge, put
\[
 \beta=\big(\|B\|_F^2+\|C\|_F^2\big)^{1/2}.
\]
When $\beta>0$, the representative satisfying $\|(\widehat B,\widehat C)\|_2=1$ is
\[
 \widehat r=r,\qquad
 \widehat A=A/\beta,\qquad
 \widehat x(t)=\beta x(t).
\]
Conversely, a positive trajectory in that coefficient gauge returns to (X1.1) by dividing its state by its initial total and multiplying its interaction matrix by that total. These are smooth inverse changes of scale on their common domain. Error bounds can be transferred on compact subsets bounded away from $\beta=0$, with the corresponding bounds on the derivatives of these changes of coordinates. No such transfer is implicit for a search class containing $\beta=0$; the initial-total gauge is retained precisely so that those competitors remain admissible.

Neither gauge determines the physical biomass scale. Moreover, the quantifiers below differ from those of the global observable enclosure: here a regular true class $K$ and a compact candidate class $S$ are fixed in advance, and the constants depend on those classes. The observable enclosure instead uses its stated measurement and curvature budgets to bound every compatible realization without an a priori parameter box.

## X2. Infinitesimal rigidity of the compositional response

**Theorem X1 (the only zero sensitivity is the scale direction).** Consider an unnormalized positive GLV model satisfying degree-two polynomial excitation and $\operatorname{rank}B\ge2$. Let $(\dot r,\dot A,\dot x_0)$ be a parameter and initial-state variation, and let $y(t)$ be its state sensitivity. If its compositional sensitivity vanishes identically on a positive-length observation interval, then there is a constant $c\in\mathbb R$ such that

\[
 \dot r=0,\qquad \dot A=cA,
 \qquad y(t)=-c x(t),\qquad \dot x_0=-c x_0.
 \tag{X2.1}
\]

Consequently, in the initial-total-one section (X1.2), the map

\[
 S_\theta:\mathbb R^d\longrightarrow
 C([0,T];\mathbb R^n),
 \qquad v\longmapsto D_\theta P(\theta,\cdot)v
 \tag{X2.2}
\]

is injective at every regular parameter.

*Proof.* All sensitivities are analytic on the common interval. If the compositional sensitivity is zero, differentiating $p=x/N$ gives

\[
 y(t)=h(t)x(t),
 \qquad h(t)=\frac{\mathbf1^Ty(t)}{N(t)}.
 \tag{X2.3}
\]

Use $a_i=r_i-r_n$, $B_i=A_i-A_n$, and let dotted letters denote their variations. Differentiate the exact log-ratio identity $q=a+Bx$ with respect to parameters. The left side is zero because the complete proportion sensitivity is identically zero and parameter and time differentiation commute. Hence

\[
 \dot a+\dot Bx+h Bx=0. \tag{X2.4}
\]

For each $i\lt j$, eliminate $h$ by taking the corresponding two-dimensional determinant with $Bx$. The resulting polynomial, evaluated along $x$, is

\[
 (\dot a_i+\dot B_iX)(B_jX)
 -(\dot a_j+\dot B_jX)(B_iX)=0.
 \tag{X2.5}
\]

It has zero constant coefficient and degree at most two. Excitation therefore makes (X2.5) a polynomial identity. Its homogeneous quadratic part, together with C2, gives $\dot B=cB$ for a constant $c$. Its homogeneous linear part gives $T_B\dot a=0$, so C3 gives $\dot a=0$. Equation (X2.4) reduces to

\[
 (c+h(t))Bx(t)=0.
\]

The vector $Bx(t)$ is not identically zero: otherwise an individual nonzero row of $B$ would violate excitation. It is nonzero on an open subinterval. Thus $h=-c$ there and, by analyticity, everywhere. In particular $y=-cx$.

The variation of the logarithmic growth equation is now

\[
 0=h'(t)=\dot r_i+(\dot A_i-cA_i)x(t).
 \tag{X2.6}
\]

C1 excludes nonzero affine relations along the trajectory. Thus $\dot r_i=0$ and $\dot A_i=cA_i$ for every $i$. Evaluation at the initial time gives the initial-state assertion. Conversely, (X2.1) is indeed the derivative of the existing common scale action.

In the section (X1.2), a tangent variation satisfies $\mathbf1^T\dot x_0=0$, while $\mathbf1^Tx_0=1$. Equation (X2.1) then gives $c=0$, and hence every parameter variation is zero. This proves injectivity. \(\square\)

This is stronger than simply differentiating a claim of global injectivity: a globally injective analytic map can have a zero derivative. The proof identifies and removes the entire zero-sensitivity space for this observation model.

## X3. Stable comparison with all models in a bounded search class

Let $K\subset\Omega_T$ be a nonempty compact class of regular true parameters. Let $S\subset\Omega_T$ be any compact search class containing $K$. No excitation, row-difference rank, or identifiability assumption is imposed on the competing parameters in $S\setminus K$. Both classes are in the section (X1.2). They may have several connected components, and $S$ need not be a small neighborhood of the true parameter.

For a path $f$, set $\|f\|_\infty=\max_{0\le t\le T}\|f(t)\|_2$.

**Theorem X2 (uniform global inverse inequality).** There are constants $0\lt c\le C\lt \infty$, depending on $(K,S,T)$, such that

\[
 c\|\eta-\theta\|_2
 \le \|p_\eta-p_\theta\|_\infty
 \le C\|\eta-\theta\|_2
 \quad(\theta\in K,\ \eta\in S).
 \tag{X3.1}
\]

In particular this comparison includes every degenerate competitor in the search class, and does not initialize recovery in a known neighborhood of the unknown true parameter.

*Proof.* Compactness of $S\subset\Omega_T$ supplies a $\delta>0$ such that the closed $2\delta$-neighborhood of $S$ is still contained in $\Omega_T$. All relevant response derivatives are bounded there. Theorem X1 and compactness imply

\[
 \mu:=\min_{\theta\in K,\ \|v\|_2=1}
       \|D_\theta P(\theta,\cdot)v\|_\infty>0.
 \tag{X3.2}
\]

To justify strict positivity, the minimized function is continuous in $(\theta,v)$, the indexing set is compact, and its value is positive at every point by X1. Equivalently, the sensitivity Gram matrix

\[
 \mathcal G(\theta)=\int_0^T
 [D_\theta P(\theta,t)]^{\mathsf T}D_\theta P(\theta,t)\,dt
\]

is positive definite at each regular parameter; a uniform lower eigenvalue $\gamma>0$ yields $\mu\ge\sqrt{\gamma/T}$.

Let $H$ bound the operator norm of $D_\theta^2P$, as a bilinear map into the path supremum norm, on the indicated neighborhood. If $\|\eta-\theta\|\le\delta$, the connecting segment lies there. Taylor's formula gives

\[
 \|p_\eta-p_\theta-D_\theta P(\theta,\cdot)(\eta-\theta)\|_\infty
 \le \tfrac12H\|\eta-\theta\|^2.
 \tag{X3.3}
\]

Choose $r>0$ with $r\le\delta$ and $Hr\le\mu$. Then pairs at distance at most $r$ satisfy the lower bound $(\mu/2)\|\eta-\theta\|$.

Consider the remaining compact pair set

\[
 \mathcal A_r=\{(\theta,\eta)\in K\times S:
                     \|\eta-\theta\|\ge r\}.
\]

If it is nonempty, the minimum

\[
 g_r=\min_{\mathcal A_r}\|p_\eta-p_\theta\|_\infty
\]

is strictly positive. Indeed, a zero would give a competing positive GLV realization with the same complete path as a regular true realization. C5 identifies it up to a positive scale, and both initial totals are one, so $\eta=\theta$, contrary to the distance restriction. Choose $D>0$ with $D\ge\operatorname{diam}S$. The far pairs therefore satisfy the lower bound $(g_r/D)\|\eta-\theta\|$. Taking $c=\min\{\mu/2,g_r/D\}$ proves the lower inequality. If the far set is empty, use $c=\mu/2$.

For the upper inequality, nearby pairs are controlled by a uniform first-parameter-derivative bound. For pairs at distance at least $\delta$, use the bounded diameter of the probability simplex divided by $\delta$. This supplies a finite global $C$. \(\square\)

**Lemma X3 (time derivative differences).** There is a finite $L_t$ such that

\[
 \|\partial_t p_\eta-\partial_t p_\theta\|_\infty
 \le L_t\|\eta-\theta\|
 \quad(\theta\in K,\eta\in S).
 \tag{X3.4}
\]

*Proof.* At distances below $\delta$, apply the mean-value formula to $D_\theta\partial_tP$ on the same neighborhood. If $B_1=\sup_{\zeta\in S}\|\partial_t p_\zeta\|_\infty$, farther pairs have ratio at most $2B_1/\delta$. The larger of these two bounds is suitable. \(\square\)

## X4. Finite raw values with no interpolation bias term

For a finite design $\mathcal T=\{t_1,\ldots,t_k\}\subset[0,T]$, let

\[
 h(\mathcal T)=\sup_{t\in[0,T]}\min_j|t-t_j|,
 \qquad
 P_{\mathcal T}(\theta)=
 (p_\theta(t_1),\ldots,p_\theta(t_k)).
\]

Use the block maximum norm $\|z\|_{\max}=\max_j\|z_j\|_2$ for this finite response.

**Theorem X4 (finite raw-sample inverse).** With $c,L_t$ from X2–X3, every design satisfying $h(\mathcal T)L_t\lt c$ obeys

\[
 \|P_{\mathcal T}(\eta)-P_{\mathcal T}(\theta)\|_{\max}
 \ge \big(c-h(\mathcal T)L_t\big)\|\eta-\theta\|
 \quad(\theta\in K,\eta\in S).
 \tag{X4.1}
\]

Thus all designs of sufficiently small covering radius identify every true member of $K$ exactly among all competitors in $S$, using only finitely many raw composition values. No derivatives, whole-path integrals, or interpolation of the observations are queried. Arbitrarily finer designs remain valid.

*Proof.* For each fixed parameter pair choose a time $t_*$ attaining the supremum norm of the path difference. Choose a design time $t_j$ within distance $h(\mathcal T)$ of $t_*$. The fundamental theorem of calculus and X3 give

\[
 \begin{split}
 \|p_\eta(t_j)-p_\theta(t_j)\|
 &\ge \|p_\eta(t_*)-p_\theta(t_*)\|
       -h(\mathcal T)L_t\|\eta-\theta\|\\
 &\ge [c-h(\mathcal T)L_t]\|\eta-\theta\|.
 \end{split}
\]

Taking the maximum over the design proves the result. \(\square\)

Set $b=c-h(\mathcal T)L_t>0$. For noisy observations $z_j$ with $\max_j\|z_j-p_\theta(t_j)\|\le\varepsilon$, define a global residual estimator by

\[
 \widehat\theta\in\arg\min_{\eta\in S}
        \|P_{\mathcal T}(\eta)-z\|_{\max}.
 \tag{X4.2}
\]

Compactness gives a minimizer. X4 and the minimizing inequality imply

\[
 \|\widehat\theta-\theta\|\le2\varepsilon/b.
 \tag{X4.3}
\]

If the returned residual is within $a\ge0$ of the global optimum, replace the numerator by $2\varepsilon+a$. A certified response-evaluation error $e\ge0$, uniform in the candidate parameters and design nodes, replaces it by $2\varepsilon+2e+a$. These follow by inserting the approximate objective twice into the same triangle inequality.

The finite values in X4 are distinct from the finite jets of C10 and the finite path-integral matrix of C11. For this finite-dimensional exact model, there is no information-theoretic $h^2$ term: at any certified design, $\varepsilon=0$ permits exact identification. The estimator can be nonconvex and computationally expensive. X4 is not a polynomial-time guarantee or a uniform claim over unbounded parameter classes or vanishing conditioning margins.

## X5. A finite, checkable design certificate and a terminating search

The following certificate makes the global comparison verifiable without knowing which member of $K$ generated the observations. It uses validated ODE and interval optimization methods, as in the established set-estimation literature [Raissi2004].

For this algorithmic statement, take rational $T>0$, a rational compact box $S\subset\Omega_T$ in the coordinates (X1.2), and a nonempty compact regular set $K\subset S$ described by rational semialgebraic constraints. The input includes verified common existence and positive-state bounds on $[0,T]$. One sufficient description of $K$ imposes positive rational lower margins on $|W_2(\theta)|$ and on the sum of the squares of the two-by-two minors of $B$. No such margins are imposed on $S\setminus K$. The interval evaluation procedures are required to provide convergent enclosures for the response and its first two parameter derivatives. Rational finite unions can also be treated if a verified neighborhood covers every short connecting segment used in the Taylor bound; below we use a box to ensure convexity directly.

Let $F=P_{\mathcal T}\in\mathbb R^q$, where $q=nk$, with the ordinary Euclidean norm on its scalar coordinates. A **finite certificate** consists of rational bounds $\lambda>0$, $H\ge0$, $R>0$, $g>0$, and $D>0$ with $D\ge\operatorname{diam}S$, together with a finite covering of $K\times S$, verifying:

1. $\sigma_{\min}(DF(\theta))\ge\lambda$ for every $\theta\in K$.
2. $\|D^2F(\zeta)\|\le H$ for every $\zeta\in S$, and $HR\le\lambda$.
3. For each product cell in the pair covering, either its maximum parameter distance is at most $R$, or interval enclosures prove $\|F(\eta)-F(\theta)\|_2\ge g$ throughout that cell.

The third test may be verified by a single response coordinate whose interval difference is contained in $[g,\infty)$ or in $(-\infty,-g]$. Here $g$ is the actual certified coordinate gap, so the same $g$ is a valid Euclidean gap. If one starts from a Euclidean separation $\gamma$, a coordinate gap must first account for the factor $\sqrt q$; the termination proof below does so explicitly. Rational Cholesky bounds combined with interval enclosures of the Gram matrices can verify the first test. The ODE sensitivities and second sensitivities supply the derivative enclosures. Boxes disjoint from the rational semialgebraic set $K$ can be discarded by exact semialgebraic feasibility; boxes meeting $K$ are retained and subdivided.

**Proposition X5 (soundness of the certificate).** The listed finite conditions imply

\[
 \|F(\eta)-F(\theta)\|_2
 \ge b_2\|\eta-\theta\|_2,
 \quad b_2=\min\{\lambda/2,g/D\}>0,
 \quad \theta\in K,\eta\in S.
 \tag{X5.1}
\]

*Proof.* On cells assigned the near-pair test, Taylor expansion along the segment in the convex search box gives

\[
 \|F(\eta)-F(\theta)\|
 \ge\lambda\|\eta-\theta\|-
       \tfrac12H\|\eta-\theta\|^2
 \ge(\lambda/2)\|\eta-\theta\|.
\]

On all other cells, the separation test gives at least $g\ge(g/D)\|\eta-\theta\|$. The cover includes every pair. \(\square\)

In particular, a certificate in (X5.1) supplies a block-maximum inverse constant
\[
 b=\frac{b_2}{\sqrt{k}},
 \qquad
 \|F(\eta)-F(\theta)\|_{\max}\ge b\|\eta-\theta\|_2,
 \tag{X5.2}
\]
because $\|z\|_2\le\sqrt{k}\|z\|_{\max}$. This conversion uses the number of vector blocks $k$, whereas the coordinate-gap conversion in the next proof uses the scalar dimension $q=nk$.

**Proposition X6 (termination under the regular-class assumptions).** Under the stated convergence assumptions on the validated enclosures, a dovetailed search over dyadic time grids, rational strict margins, precision, and finite parameter-box subdivisions eventually finds a certificate of X5.

*Proof.* X4 supplies a sufficiently fine dyadic grid which is globally injective between $K$ and $S$. X1 and compactness imply that sufficiently fine grids also have $DF$ of full column rank uniformly on $K$. Indeed, apply the nearest-node argument to $D_\theta P(\theta,t)v$, uniformly over $\theta\in K$ and unit $v$, using the positive minimum in (X3.2) and a uniform bound on $\partial_tD_\theta P$. Fix a grid satisfying both properties. It has a positive minimum singular value on $K$, and its Hessian has a finite bound on $S$. Choose a positive rational $\lambda$ strictly below that minimum, a rational $H$ strictly above the Hessian bound, and a positive rational $R$ with $HR\lt \lambda$.

If the compact set
\[
 \mathcal A=\{(\theta,\eta)\in K\times S:
                   \|\eta-\theta\|_2\ge R/2\}
\]
is nonempty, define
\[
 \gamma=\min_{\mathcal A}\|F(\eta)-F(\theta)\|_2>0.
\]
With $q=nk$, choose one positive rational $g$ satisfying
\[
 0\lt g\lt \frac{\gamma}{2\sqrt q}.
 \tag{X5.3}
\]
For every pair in $\mathcal A$, at least one scalar response coordinate obeys
\[
 |F_\ell(\eta)-F_\ell(\theta)|
 \ge\frac{\gamma}{\sqrt q}>2g.
\]
Continuity provides a neighborhood of that pair on which the same signed coordinate difference has absolute value strictly greater than $g$. The sign and coordinate may vary between neighborhoods. Compactness supplies a finite subcover, each member carrying the same positive rational threshold $g$. Convergence of the interval enclosures makes each of these coordinate inequalities verifiable at finite precision after sufficient subdivision. This $g$, rather than $\gamma$, is the gap used in (X5.1). If $\mathcal A$ is empty, every pair has distance less than $R/2$, and any positive rational $g$ may be used because only the near-pair test is needed.

A sufficiently fine finite subdivision can classify every retained product cell by either a maximum parameter distance strictly below $R$ or a minimum parameter distance strictly above $R/2$. To see this, for a pair of distance at most $3R/4$ use the first alternative; for a pair of distance greater than $3R/4$ use the second. These alternatives remain valid in sufficiently small neighborhoods, and compactness again gives a finite cover. Cells in the second class admit the coordinate refinement just proved. The strict singular-value lower bound on $K$ persists on a neighborhood of $K$, so sufficiently small boxes meeting $K$ also verify the first test. The strict Hessian upper bound and $HR\lt \lambda$ verify the second. Exact semialgebraic feasibility removes cells disjoint from $K$, and convergent enclosures verify the remaining strict inequalities at finite precision.

These choices prove the existence of one finite successful search stage; they are not assumed to be known to the search. Dovetailing over grids, rational bounds, subdivisions, and precision prevents any failed coarse choice from being pursued forever. Hence a certificate is eventually found. \(\square\)

For computably supplied observations and a given certificate, approximate global minimization on the compact search box can likewise be certified by interval branch-and-bound to any positive objective tolerance. Uniform continuity, convergent response enclosures, and a dense sequence of feasible evaluation points supply termination for positive tolerance. Exact zero-error identification is a mathematical uniqueness statement; it is not a promise that arbitrary real parameters can be output exactly after finitely many floating-point operations.

## X6. Honest inference from independent count measurements

Fix a certified design of $k$ times and a block-maximum inverse constant $b>0$ as in X4. At time $t_j$, observe $m$ independent categorical draws with probabilities $p_\theta(t_j)$; draws at different times are independent. Equivalently, one observes $k$ independent multinomial count vectors of size $m$. The underlying trajectory remains deterministic. Let $\widehat p_j$ be the empirical proportions and $N=km$ the total read count; within the count bounds, $N$ denotes this sample size rather than the biomass function $N(t)$. Empirical zeros are allowed; neither estimator below differentiates or takes logarithms of the empirical proportions.

**Theorem X7 (finite-sample confidence and mean-square risk).** For every $\theta\in K$ and $0\lt \alpha\lt 1$, define

\[
 e_{m,\alpha}=
 \sqrt{\frac{n\log(2nk/\alpha)}{2m}}.
 \tag{X6.1}
\]

The globally minimized maximum-residual estimator satisfies

\[
 \Pr_\theta\left\{
 \|\widehat\theta-\theta\|
 \le\frac{2e_{m,\alpha}}b
 \right\}\ge1-\alpha.
 \tag{X6.2}
\]

The set

\[
 \mathcal C_\alpha=
 \left\{\eta\in S:
 \max_j\|p_\eta(t_j)-\widehat p_j\|_2
 \le e_{m,\alpha}\right\}
 \tag{X6.3}
\]

has coverage at least $1-\alpha$, uniformly over $K$. On that same coverage event, every member lies within $2e_{m,\alpha}/b$ of the true parameter, and its diameter is at most $4e_{m,\alpha}/b$. The factor four permits degenerate candidates in $S\setminus K$; a pairwise regular-class inverse inequality must not silently be assumed for two such candidates.

If $\widehat\theta_{\rm LS}$ is any global Euclidean least-squares minimizer over $S$, then

\[
 \sup_{\theta\in K}
 \mathbb E_\theta\|\widehat\theta_{\rm LS}-\theta\|^2
 \le\frac{4k}{b^2m}
 =\frac{4k^2}{b^2N}.
 \tag{X6.4}
\]

The constants are for fixed $n,K,S,\mathcal T$; no optimal dependence on dimension or on the number of design points is asserted.

*Proof.* Hoeffding's inequality for each empirical coordinate, followed by a union bound over $nk$ coordinates, gives

\[
 \Pr_\theta\{\max_j\|\widehat p_j-p_\theta(t_j)\|_2
                   \le e_{m,\alpha}\}\ge1-\alpha.
\]

X4 then proves (X6.2). It also proves coverage of (X6.3), and the triangle inequality through the true response bounds every candidate's distance to the true parameter. Applying the triangle inequality once more gives the stated diameter bound.

For least squares, write $E=(\widehat p_j-p_\theta(t_j))_{j=1}^k$. The minimizing property gives

\[
 b\|\widehat\theta_{\rm LS}-\theta\|
 \le\|P_{\mathcal T}(\widehat\theta_{\rm LS})-
       P_{\mathcal T}(\theta)\|_2\le2\|E\|_2.
\]

For each multinomial sample,

\[
 \mathbb E\|\widehat p_j-p_\theta(t_j)\|_2^2
 =\frac{1-\|p_\theta(t_j)\|_2^2}{m}\le\frac1m.
\]

Summing and squaring the preceding deterministic inequality proves (X6.4). \(\square\)

A certificate in the Euclidean form X5 can be used directly for the least-squares result, replacing $b$ in (X6.4) by $b_2$. For the block-maximum confidence and graph results, (X5.2) supplies $b=b_2/\sqrt{k}$. A uniform forward-solver tolerance and a certified global optimization tolerance enter through X4. To retain the read-count rate, their sum must be $O(N^{-1/2})$, with optimization tolerance measured in residual norm. If an implementation instead certifies an additive tolerance for the squared least-squares objective, that tolerance must be $O(N^{-1})$: an objective gap $a$ contributes at most $\sqrt a$ to the residual comparison. A local optimizer without a global residual certificate is not the estimator asserted in this theorem.

## X7. No adaptive sampling strategy improves the read-count exponent

**Theorem X8 (adaptive-design lower bound).** Suppose the true class contains a nontrivial normalized parameter segment $\theta_s=\theta_0+s v$, $0\le s\le s_0$, with $\|v\|=1$. All its trajectories are positive and exist on $[0,T]$. Assume

\[
 \min_{s,t,i}p_{\theta_s,i}(t)\ge\rho>0,
 \qquad
 \|p_{\theta_s}-p_{\theta_0}\|_\infty\le Ls,
 \qquad L\ge1.
 \tag{X7.1}
\]

These bounds hold on a sufficiently short segment contained in $K$ about any interior point of $K$. An experiment may choose each read time in $[0,T]$ using all earlier reads and arbitrary parameter-independent randomization, and may stop early, subject to at most $N$ categorical reads. Every estimator from such an experiment has, for all sufficiently large $N$,

\[
 \sup_{\theta\in K}
 \mathbb E_\theta\|\widehat\theta-\theta\|^2
 \ge \frac{\rho}{256L^2N}.
 \tag{X7.2}
\]

For a class containing such a segment in one growth-rate coordinate, the lower bound already applies with $v$ in that coordinate. In that case the obstruction occurs in a scale-invariant physical parameter and is not caused by the nuisance initial condition or the chosen scale section.

*Proof.* For probability vectors $p,q$ with $q_i\ge\rho$, the inequality $\log u\le u-1$ gives

\[
 D_{\rm KL}(p\|q)
 \le\sum_i\frac{(p_i-q_i)^2}{q_i}
 \le\rho^{-1}\|p-q\|_2^2.
 \tag{X7.3}
\]

Condition on the experiment's random seed and previous transcript. Its time-selection and stopping rule is the same function of that transcript under both parameters. Hence only the next categorical observation contributes conditional KL. X7.1 and the chain rule give

\[
 D_{\rm KL}(\mathbb P_{\theta_0}\|\mathbb P_{\theta_s})
 \le NL^2s^2/\rho.
 \tag{X7.4}
\]

Early stopping can be padded with a fixed parameter-independent symbol, whose KL contribution is zero. This proves (X7.4) for stopped experiments as well.

Take $s=\sqrt\rho/(4L\sqrt N)\le s_0$. Then the transcript KL is at most $1/16$, and Pinsker's inequality bounds total variation by $1/\sqrt{32}\lt 1/2$. Convert any parameter estimate to the test selecting the closer of the two parameters. A test error requires parameter estimation error at least $s/2$. The sum of the two testing error probabilities is at least one minus total variation. Therefore the larger of the two mean squared risks is at least

\[
 \frac{s^2}{8}(1-\operatorname{TV})\ge\frac{s^2}{16}
 =\frac{\rho}{256L^2N}.
\]

This holds for every sampling policy and estimator. \(\square\)

X7 and X8 give the rate $\Theta(N^{-1})$ for squared parameter risk on a fixed regular compact family with a nontrivial segment. The rate concerns counting noise in independent measurements of a deterministic trajectory. It does not cover demographic process noise, correlated reads, hidden species, or changing detection efficiencies. The KL chain and the parametric rate are established statistical tools; the model-specific input is the proved full sensitivity and global finite-sample separation.

## X8. Quantitative recovery of the signed interaction graph

The physical zero and sign pattern is invariant under both common positive scaling and unknown constant positive detection efficiencies, as proved in P1–P2. Thus the following statement applies to the normalized effective GLV matrix reconstructed from biased composition measurements, with the signal margin expressed in that identifiable representative.

**Corollary X9 (graph recovery from counts).** Suppose every nonzero entry of the normalized effective interaction matrix has magnitude at least $a>0$. Threshold the maximum-residual estimator at $a/2$: return zero below the threshold and the estimated sign above it. If

\[
 m\ge\frac{18n}{b^2a^2}\log\frac{2nk}{\alpha},
 \tag{X8.1}
\]

then the complete signed interaction graph is recovered with probability at least $1-\alpha$, uniformly over the stated class. This uses $N=km$ total reads and no biomass calibration.

*Proof.* The bound in X8.1 makes the parameter error in X6.2 at most $a/3$. Every interaction coordinate error is at most the parameter norm error. A true zero is therefore below $a/2$, while a nonzero coefficient of magnitude at least $a$ remains above $a/2$ with unchanged sign. P2 transfers the resulting pattern to the physical model. \(\square\)

For $0\lt \alpha\le1/4$, there is a matching $a^{-2}\log(1/\alpha)$ necessity for even one edge, whenever the regular class contains a model with that coefficient zero and the small perturbation making it $a$, while the other parameters remain fixed and the positivity and response-Lipschitz bounds in (X7.1) hold between the two models. To see this, repeat (X7.4) with $s=a$ and $v$ the edge coordinate. A method which distinguishes the absent and present edge with error at most $0\lt \alpha\lt 1/2$ under both models has, by data processing to its binary decision,

\[
 \frac{NL^2a^2}{\rho}
 \ge (1-2\alpha)\log\frac{1-\alpha}{\alpha}.
 \tag{X8.2}
\]

The exact inequality (X8.2) holds throughout $0\lt \alpha\lt 1/2$. For $0\lt \alpha\le1/4$, its right side is at least $\tfrac14\log(1/\alpha)$, since $1-2\alpha\ge1/2$ and $1-\alpha\ge\sqrt\alpha$. Thus the stated logarithmic order is uniform on that smaller confidence range; it is not asserted uniformly as $\alpha\uparrow1/2$.

This lower bound allows all adaptive read-time policies. Its conditions are substantive: the coefficient perturbation must remain in the fixed regular family. No uniform conclusion is asserted if the minimum normalized effect $a$, the positivity margin, or the identifiability margins disappear. In particular a physical coefficient magnitude cannot be used in place of the normalized margin when detection efficiencies are unrestricted and unknown.

## X9. Relation to established finite-observation and ODE estimation theory

The analytic finite-experiment theorem [Sontag2002, Theorem 2 and the vector-output reduction in Section 4] already implies that a generic set of $2d+1=2n^2+4n-1$ raw vector observation times distinguishes every pair of distinguishable parameters in $\Omega_T$. Applied to $P(\theta,t)$, C5 makes this an exact all-competitor identification statement for each regular true parameter in the initial-total-one gauge. The finite-experiment principle and the count $2d+1$ are inherited from that result; no sharp observation-count claim is made here.

Nonlinear least-squares asymptotics are classical. Integral ODE estimation at the square-root sample-size rate [DattnerKlaassen2015] and efficient generalized profiling for ODE parameters by Xin Qi and Hongyu Zhao [QiZhao2010] provide broader statistical precedents. Validated interval set estimation for nonlinear differential equations is likewise established [Raissi2004]. The confidence and risk statements here use concentration, the KL chain rule, and two-point testing in their standard forms.

The model-specific structural assertion is X1: the exact scale-only infinitesimal kernel for compositional GLV. Together with C5, it yields a uniform globally stable finite-value comparison and terminating certificates for a regular compact true class against all candidates in a possibly degenerate compact search class. The statistical and graph-recovery bounds are explicit consequences of that separation. The argument distinguishes the true-class regularity required for uniform sensitivity margins from the absence of regularity assumptions on the competing parameters.

## X10. Scope and computational verification

The results assume the stated positive deterministic GLV model, compact candidate classes where required, and explicit conditioning margins. They do not provide bounds uniform over unbounded parameter classes or over classes approaching loss of excitation or sensitivity rank. The statistical rates concern independent count measurements; process noise, correlated reads, hidden species, and time-dependent observation efficiencies require additional models.

Proposition X6 establishes termination of the specified validated search. A concrete interval certificate for a nontrivial high-dimensional search box and an optimized implementation of that global search are not supplied here. The exact rational Lie-jet sensitivity checks establish pointwise ranks for the reported examples. The numerical finite-value singular-value calculations are diagnostics: without interval enclosures they do not establish a uniform parameter-box margin or an executed certificate of X5. A dimension-sharp observation count and dimension-sharp statistical constants are also outside the claims proved in this section.

# Appendix A: the two-species information boundary

This appendix supplies a direct proof for two species so that the dimension statement is self-contained. Two-species identifiability up to a common positive scale was already established in [Remien, Eckwright, and Ridenhour (2021)](https://doi.org/10.1098/rsos.201378); that information conclusion is not counted as a new contribution here. The rank-two lifted reconstruction and convex recovery in Theorems C4–C15 are asserted only for $n\ge3$. The appendix does not extend that algorithm to two species.

Use the two-species GLV vector field

\[
f_1(X,Y)=X(r_1+A_{11}X+A_{12}Y),\qquad
f_2(X,Y)=Y(r_2+A_{21}X+A_{22}Y).
\]

Put

\[
a=r_1-r_2,\qquad b_1=A_{11}-A_{21},\qquad b_2=A_{12}-A_{22},
\]

and define the explicit polynomial

\[
E(r,A)=b_1b_2(r_1-r_2)
\big(b_1r_1A_{22}-b_2r_2A_{11}\big). \tag{C.31}
\]

The trajectory excitation condition is (C.5) with $n=2$ and $d=3$, so it concerns the nine nonconstant monomials of total degree at most three.

**Lemma C16 (exclusion of an affine factor).**
Assume $E(r,A)\ne0$. For every real $v$, the polynomial

\[
L_v(X,Y)=v+b_1X+b_2Y
\]

does not divide the polynomial $F=b_1f_1+b_2f_2$.

*Proof.* The definitions of $b_1,b_2$ give the exact identity

\[
F=(b_1X+b_2Y)(A_{11}X+A_{22}Y)
+b_1r_1X+b_2r_2Y. \tag{C.32}
\]

Indeed, the mixed quadratic coefficients agree because
$b_1(A_{12}-A_{22})+b_2(A_{21}-A_{11})=0$.

The condition $E\ne0$ implies $b_1b_2\ne0$. If $L_v$ divided $F$, there would be an affine quotient
$c_0+c_1X+c_2Y$, since $L_v$ has degree one and $F$ has degree at most two. Comparing the $X^2$ and $Y^2$ coefficients in (C.32) forces
$c_1=A_{11}$ and $c_2=A_{22}$. Comparing the remaining coefficients gives

\[
vc_0=0,\qquad
b_1c_0+vA_{11}=b_1r_1,\qquad
b_2c_0+vA_{22}=b_2r_2. \tag{C.33}
\]

If $v=0$, these equations imply $c_0=r_1=r_2$, contradicting the factor $r_1-r_2$ in (C.31). If $v\ne0$, the constant equation gives $c_0=0$, and the two linear equations imply
$b_1r_1A_{22}=b_2r_2A_{11}$, contradicting the last factor in (C.31). Both possibilities are excluded. $\square$

**Theorem C17 (two-species global identification).**
Let $x$ be a positive two-species GLV solution on a connected open interval $I$. Suppose it has polynomial excitation of degree three on $I$ and $E(r,A)\ne0$. Let $y$ be any positive two-species GLV solution with parameters $r^*,A^*$ on a connected open interval $I^*$. If the two labelled proportion paths agree on a nonempty open interval in $I\cap I^*$, then there is a unique $c>0$ such that

\[
r^*=r,\qquad A^*=cA,\qquad y(t)=x(t)/c
\quad (t\in I\cap I^*). \tag{C.34}
\]

There is no genericity or excitation assumption on the competing realization.

*Proof.* Work first on an open interval $J$ of equal proportions. Positivity gives a positive smooth scalar function $h$ such that $y=h x$. Write

\[
a^*=r_1^*-r_2^*,\qquad
b^*=(A_{11}^*-A_{21}^*,A_{12}^*-A_{22}^*),\qquad v=a-a^*.
\]

Equality of the logarithmic ratio derivatives gives, along the true trajectory,

\[
L(x)=hM(x),\qquad
L(X)=v+bX,\qquad M(X)=b^*X. \tag{C.35}
\]

Here $X=(X,Y)^T$ in matrix expressions. Let

\[
F=b f,\quad G=b^* f,\quad
d=r_2^*-r_2,\quad R(X)=A_2X,\quad S(X)=A_2^*X.
\]

The second coordinate equation of the two models gives

\[
\frac{h'}h=d-R(x)+hS(x). \tag{C.36}
\]

Differentiating (C.35), multiplying by $M(x)$, and substituting (C.35)–(C.36) yields

\[
F(x)M(x)-G(x)L(x)
=(d-R(x))L(x)M(x)+L(x)^2S(x). \tag{C.37}
\]

This derivation does not divide by $M(x)$, so it is valid even at its zeros. Every term of the difference between the two sides is a polynomial of degree at most three with zero constant coefficient: $f(0)=M(0)=R(0)=S(0)=0$. Excitation of degree three, transferred to $J$ by analyticity as in Lemma C1, therefore makes (C.37) an identity in the polynomial ring $\mathbb R[X,Y]$.

The polynomial $M$ is not zero. Otherwise (C.35) would make the nonzero affine polynomial $L=v+bX$ vanish along the true trajectory, contradicting affine excitation and $b_1b_2\ne0$.

Suppose $L$ and $M$ are not proportional. Two nonproportional nonconstant affine linear polynomials are relatively prime. Reducing the polynomial identity (C.37) modulo $L$ shows that $L$ divides $FM$. Euclid's lemma in $\mathbb R[X,Y]$, together with $\gcd(L,M)=1$, forces $L$ to divide $F$. Lemma C16 excludes this. Consequently $L=\gamma M$ for some nonzero real constant $\gamma$. The zero constant coefficient of $M$ gives $v=0$.

The linear polynomial $M$ cannot vanish along the whole trajectory, by excitation. There is therefore a nonempty open subinterval $J_0\subset J$ with $M(x)\ne0$. Equation (C.35) gives $h=\gamma$ on this interval. Since $h>0$, $\gamma>0$. Thus $y=\gamma x$ there, and equality of the coordinatewise logarithmic derivatives gives

\[
r_i+A_ix=r_i^*+\gamma A_i^*x,\qquad i=1,2.
\]

Affine excitation on $J_0$ implies $r^*=r$ and $A^*=A/\gamma$. Set $c=1/\gamma>0$. The functions $y$ and $x/c$ solve the same polynomial differential equation and agree at any point of $J_0$, so ODE uniqueness extends their equality over the connected intersection $I\cap I^*$. Positivity of $x$ makes $c$ unique. $\square$

**Corollary C18 (generic identification for every $n\ge2$).**
For two species, the conclusion of Theorem C17 holds on a relatively Zariski-open dense subset of
$\mathbb R^2\times\mathbb R^{2\times2}\times(0,\infty)^2$, with Lebesgue-null complement. For every fixed positive initial state, it also holds for generic $r,A$. Together with Theorem C7, positive GLV models are generically globally identifiable from the full labelled proportion trajectory up to a common positive scale in every dimension $n\ge2$.

*Proof.* Lemma C6 gives a nonzero polynomial $W_3(r,A,x_0)$, including after any fixed positive $x_0$ is substituted. The polynomial $E(r,A)$ is also nonzero: at

\[
r=(1,3)^T,\qquad
A=\begin{pmatrix}1&2\\3&4\end{pmatrix}
\]

its value is $16$. Hence $W_3E$ is a nonzero polynomial. Its nonvanishing ensures both hypotheses of Theorem C17. The usual empty-interior and measure-zero properties of a nonzero polynomial's zero set prove the genericity assertions, exactly as in Theorem C7. $\square$

For one species, the observed proportion is identically one for every positive trajectory, so growth and interaction parameters cannot be identified from this observation. Thus the generic information conclusion begins at two species, while the lifted linear and strictly convex reconstruction proved here begins at three species.

# References

**[Audoly2001]** S. Audoly, G. Bellu, L. D'Angiò, M. P. Saccomani, and C. Cobelli. Global identifiability of nonlinear models of biological systems. *IEEE Transactions on Biomedical Engineering* **48**(1), 55–65 (2001). DOI: [10.1109/10.900248](https://doi.org/10.1109/10.900248).

**[DiazSeoane2023]** S. Díaz-Seoane, E. Sellán, and A. F. Villaverde. Structural identifiability and observability of microbial community models. *Bioengineering* **10**(4), article 483 (2023). DOI: [10.3390/bioengineering10040483](https://doi.org/10.3390/bioengineering10040483).

**[Hong2020]** H. Hong, A. Ovchinnikov, G. Pogudin, and C. Yap. Global identifiability of differential models. *Communications on Pure and Applied Mathematics* **73**(9), 1831–1879 (2020). DOI: [10.1002/cpa.21921](https://doi.org/10.1002/cpa.21921). See also [Hong2024Erratum].

**[Hong2024Erratum]** H. Hong, A. Ovchinnikov, G. Pogudin, and C. Yap. Erratum for “Global Identifiability of Differential Models”. *Communications on Pure and Applied Mathematics* **77**(3), 2177–2179 (2024; first published online 22 September 2023). DOI: [10.1002/cpa.22163](https://doi.org/10.1002/cpa.22163).

**[Huang2025]** Y. Huang, T. Tang, X. Dai, and F. Sun. Quantifying microbial interactions based on compositional data using an iterative approach for solving generalized Lotka-Volterra equations. *PLOS Computational Biology* **21**(11), e1013691 (2025). DOI: [10.1371/journal.pcbi.1013691](https://doi.org/10.1371/journal.pcbi.1013691). See the corrections [Sun2026] and [PLOS2026Correction].

**[Li2019]** C. Li, K. R. Chng, J. S. Kwah, T. V. Av-Shalom, L. Tucker-Kellogg, and N. Nagarajan. An expectation-maximization algorithm enables accurate ecological modeling using longitudinal microbiome sequencing data. *Microbiome* **7**, article 118 (2019). DOI: [10.1186/s40168-019-0729-z](https://doi.org/10.1186/s40168-019-0729-z).

**[Loman2026]** T. E. Loman, A. P. Browning, and R. E. Baker. Structural functional identifiability of unknown differential equation observation maps. *arXiv preprint* arXiv:2611.22018v1 (17 November 2026). [Author manuscript](https://arxiv.org/pdf/2611.22018v1). No journal publication is asserted here.

**[McLaren2019]** M. R. McLaren, A. D. Willis, and B. J. Callahan. Consistent and correctable bias in metagenomic sequencing experiments. *eLife* **8**, e46923 (2019). DOI: [10.7554/eLife.46923](https://doi.org/10.7554/eLife.46923).

**[Ovchinnikov2023]** A. Ovchinnikov, G. Pogudin, and P. Thompson. Input-output equations and identifiability of linear ODE models. *IEEE Transactions on Automatic Control* **68**(2), 812–824 (2023). DOI: [10.1109/TAC.2022.3145571](https://doi.org/10.1109/TAC.2022.3145571). [Author accepted manuscript, arXiv:1910.03960v5](https://arxiv.org/html/1910.03960v5).

**[ParedesVazquez2025]** A. Paredes-Vázquez, E. Balsa-Canto, and J. R. Banga. Identification of dynamic models of microbial communities: A workflow addressing identifiability and modeling pitfalls. *PLOS Computational Biology* **21**(12), e1013204 (2025). DOI: [10.1371/journal.pcbi.1013204](https://doi.org/10.1371/journal.pcbi.1013204).

**[PLOS2026Correction]** The PLOS Computational Biology Staff. Correction: Correction: Quantifying microbial interactions based on compositional data using an iterative approach for solving generalized Lotka-Volterra equations. *PLOS Computational Biology* **22**(2), e1013971 (2026). DOI: [10.1371/journal.pcbi.1013971](https://doi.org/10.1371/journal.pcbi.1013971).

**[Remien2021]** C. H. Remien, M. J. Eckwright, and B. J. Ridenhour. Structural identifiability of the generalized Lotka–Volterra model for microbiome studies. *Royal Society Open Science* **8**(7), article 201378 (2021). DOI: [10.1098/rsos.201378](https://doi.org/10.1098/rsos.201378).

**[Semenov2024]** A. Semenov and A. Fradkov. Identification of parameters of conservative multispecies Lotka-Volterra system based on sampled data. *Mathematics* **12**(2), article 248 (2024). DOI: [10.3390/math12020248](https://doi.org/10.3390/math12020248).

**[Sun2026]** F. Sun, Y. Huang, T. Tang, and X. Dai. Correction: Quantifying microbial interactions based on compositional data using an iterative approach for solving generalized Lotka-Volterra equations. *PLOS Computational Biology* **22**(1), e1013876 (2026). DOI: [10.1371/journal.pcbi.1013876](https://doi.org/10.1371/journal.pcbi.1013876).

**[Williamson2022]** B. D. Williamson, J. P. Hughes, and A. D. Willis. A multiview model for relative and absolute microbial abundances. *Biometrics* **78**(3), 1181–1194 (2022; first published online in 2021). DOI: [10.1111/biom.13503](https://doi.org/10.1111/biom.13503).

**[ZapienCampos2024]** R. Zapién-Campos, F. Bansept, and A. Traulsen. Stochastic models allow improved inference of microbiome interactions from time series data. *PLOS Biology* **22**(11), e3002913 (2024). DOI: [10.1371/journal.pbio.3002913](https://doi.org/10.1371/journal.pbio.3002913).

**[Joseph2020]** Tyler A. Joseph, Liat Shenhav, Joao B. Xavier, Eran Halperin, Itsik Pe’er. Compositional Lotka-Volterra describes microbial dynamics in the simplex. *PLOS Computational Biology* **16**(5), e1007917 (2020). DOI: [10.1371/journal.pcbi.1007917](https://doi.org/10.1371/journal.pcbi.1007917).

**[ParedesVazquez2026]** Ana Paredes-Vázquez, Eva Balsa-Canto, Julio R. Banga. Robust calibration of generalised Lotka-Volterra models. *npj Systems Biology and Applications*, accepted early release (2026). DOI: [10.1038/s41540-026-00816-x](https://doi.org/10.1038/s41540-026-00816-x).

**[Raissi2004]** Tarek Raïssi, Nacim Ramdani, Yves Candau. Set membership state and parameter estimation for systems described by nonlinear differential equations. *Automatica* **40**(10), 1771–1777 (2004). DOI: [10.1016/j.automatica.2004.05.006](https://doi.org/10.1016/j.automatica.2004.05.006).

**[Hasenauer2010]** J. Hasenauer, S. Waldherr, K. Wagner, F. Allgöwer. Parameter identification, experimental design and model falsification for biological network models using semidefinite programming. *IET Systems Biology* **4**(2), 119–130 (2010). DOI: [10.1049/iet-syb.2009.0030](https://doi.org/10.1049/iet-syb.2009.0030).

**[DattnerKlaassen2015]** I. Dattner, C. A. J. Klaassen. Optimal rate of direct estimators in systems of ordinary differential equations linear in functions of the parameters. *Electronic Journal of Statistics* **9**(2), 1939–1973 (2015). DOI: [10.1214/15-EJS1053](https://doi.org/10.1214/15-EJS1053).

**[QiZhao2010]** Xin Qi, Hongyu Zhao. Asymptotic efficiency and finite-sample properties of the generalized profiling estimation of parameters in ordinary differential equations. *The Annals of Statistics* **38**(1), 435–481 (2010). DOI: [10.1214/09-AOS724](https://doi.org/10.1214/09-AOS724).

**[DuanRubinSwigon2023]** Xiaoyu Duan, Jonathan E. Rubin, David Swigon. Rigorous Mapping of Data to Qualitative Properties of Parameter Values and Dynamics: A Case Study on a Two-Variable Lotka-Volterra System. *Bulletin of Mathematical Biology* **85**(7), 64 (2023). DOI: [10.1007/s11538-023-01165-0](https://doi.org/10.1007/s11538-023-01165-0).

**[Sontag2002]** Eduardo D. Sontag. For Differential Equations with r Parameters, 2r+1 Experiments Are Enough for Identification. *Journal of Nonlinear Science* **12**, 553–583 (2002). DOI: [10.1007/s00332-002-0506-0](https://doi.org/10.1007/s00332-002-0506-0).
