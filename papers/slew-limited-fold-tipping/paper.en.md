# Calibrated hidden dynamics and resource-limited tipping

Exact safety frontiers, permanent basin changes, and a certified climate–forest cascade

# Abstract

We ask which information about hidden response dynamics can certify safety against every nonnegative forcing history with bounded peak, slew and total dose. The cumulative starting point is an exact triangle/trapezoid dose frontier for a fold normal form, its controlled finite-dimensional transfer, and the three resource regimes of calibrated positive memory. We now distinguish three additional information contracts. For a causal signed unit-gain response with known positive Jordan mass $P$, the exact uniform fold frontier is $A_*(PM,PR)/P$. The bound holds at every memory time scale and is sharp over smooth causal response kernels with that mass. For genuine scalar bistability the corresponding exact frontier is $D_f(PM,PR)/P$; a separate concentration law identifies the large-memory permanent-transition dose when the negative tail cannot recross a specified basin barrier. Finite low-frequency calibration and fixed hidden poles alone do not control this signed-response budget. Beyond linear feed-forward response, we construct bounded two-basin systems with identical complete equilibrium diagrams, full state-valued linear transfer functions and any prescribed finite-order response calibration, but with optimal transition dose of order $B^{-1/(p-1)}$ under fixed peak and slew. A verified nonlinear remainder budget restores a matching-order all-history safety certificate.

A finite source-model application composes a released oscillatory climate-temperature response fit with the unchanged forest equation and year-scale parameters used by Ritchie et al. (2021). Under an explicit new affine local-temperature coupling, every external history capped at 1.49 equilibrium-warming-equivalent degrees C preserves forest. More strongly, in this same dynamic cascade, every unimodal input capped at 1.69 preserves forest, independently of duration, total dose and asymmetric pulse shape, whereas a two-peak input at that same cap and slew drives permanent forest loss. The minimum required peak count is therefore exactly two. A step-response criterion and an interval-variation hierarchy explain this separation and give general shape-constrained permanent-transition frontiers. Integer interval arithmetic and rational Bernstein bounds certify the source waveform, a 60-year hot window, basin entry within 52.875976 years of that window's start, and all subsequent signed tails. All the source safety and transition statements persist for same-DC kernels within an $L^1$ distance of 0.01. The witness spans 2120 years. These are mathematical results for the stated cascade, not calibrated regional climate forecasts. The separate feedback impossibility theorem is an information-limit construction and is not attributed to the source climate model.

# Reader's map, events, and contribution boundary

Sections 1–22 develop the exact scalar dose threshold, restoring-law bounds, fixed-gap finite-dimensional and specified Cessi-model basin transfer, positive-memory resource phases, and response-error certificates. Sections 23–30 extend the analysis to signed response, nonlinear feedback, shape constraints and a source-model climate–forest cascade.

| New section | Main conclusion | Required information and event |
|---|---|---|
| 23 | Signed concentration law and fixed-pole finite-calibration ambiguity | Explicit signed kernel; permanent transition between scalar attracting equilibria |
| 24 | Exact finite-time Jordan-mass minimax frontier | Known $P$; fold escape or separately defined permanent bistable transition |
| 25 | Nonlinear feedback budget and a matching resource exponent | Complete equilibrium/linear calibration plus a specified or missing higher-order remainder bound |
| 26 | Exact response certificate for the released temperature fit | Literal source parameters, full finite input, signed tail and norm-error bounds |
| 27 | Finite-time permanent forest loss and universal safety caps | Unchanged published forest equation with an explicit new forcing-channel assumption |
| 28 | Shape-constrained response and permanent-transition frontiers | At most $m$ superlevel components, an exact interval-variation budget and a profile dose concentration |
| 29 | Every single-peak input is safe, but two peaks permanently tip the same source model | Exact all-time step bounds, complete single-peak scenario exclusion and a finite two-peak witness |
| 30 | Scientific interpretation and comparison | What is inherited, what is newly proved, and which empirical claims are outside scope |

Events are local to their stated models. The scalar-fold and positive-memory results, including the fold part of Section 24, concern strict finite-time normal-form divergence. The inherited specified Cessi-model results in Sections 10–13 also prove the actual global basin destinations in that two-state model. The new scalar bistable results concern convergence to a second attracting equilibrium; the forest result concerns finite entry into a uniform bare-state basin followed by asymptotic vegetation loss. We never infer a physical post-transition basin from Riccati divergence alone. Costs always include the entire prescribed external input, including trailing ramps and pulses after a transition has begun.

The principal distinction is between calibrated observations and a quantitative bound on the remaining dynamics. Positive response preserves a one-sided instantaneous safety ordering. Signed response needs a signed-gain budget; finite moment matching and pole locations do not provide one. True nonlinear feedback needs a finite-amplitude remainder budget; even complete linear response and finitely many higher variations do not provide it. The source cascade also shows that complete safety over all single-peak forcing scenarios cannot certify safety after a second peak. It makes this distinction within one dynamic model, in addition to the earlier DC comparison. The new cascade remains a conceptual-model construction; its composition has not been empirically validated. The written proofs and arithmetic certificates are not Lean kernel proofs.

For unambiguous cross-reference, the inherited memory equations in Sections 14–22 use the prefix MP where the previous version reused P; the inherited Cessi equations retain P. This is a pure identifier change. Theorems P1–P3 keep their names, and all mathematical formulas, hypotheses and proofs from the preceding version remain intact.

# 1. Problem, relation to earlier work, and precise claims

Temporarily crossing a static bifurcation level need not produce an irreversible transition. The response time and the forcing history matter. Ritchie et al. [R1] connect this issue to simple models of climate tipping elements. Enache et al. [R2] derive the exact rectangular-pulse boundary and comparison bounds for other forcing profiles. Faure Ragani and Dijkstra [R3] combine a global ocean model with a piecewise-linear fold reduction and Airy formulas. The Riccati/Airy technique and delayed-fold scaling already occur in Li et al. [R4] and in the inverse-square analysis of Ritchie, Karabacak and Sieber [R5]. These are antecedents, not results claimed as new here.

We ask a constrained question about **all** waveforms: given a peak cap $M$, a slew cap $R$, and a total anomaly dose $A$, can any admissible forcing cause escape? The proposed added scope is the global concentration theorem under the simultaneous three constraints, its exact threshold, and its carefully separated resource limits. Symmetric rearrangement and spectral optimization are classical tools [R6,R7]. The complete original text of the 2026 control preprint [R8] has now been checked. It treats scalar compensating control and critical-rate/cost approximation, while our control class imposes simultaneous hard peak, slew and dose constraints. Its broader cost remark and multidimensional future direction are included in the comparison below. Glendinning and Simpson [R14] already derive finite-temperature fold coefficients and higher-order normal forms for the same Cessi model; neither those coefficients nor the existence of a finite-temperature fold shift is claimed as a new discovery. No global priority claim is made.

Throughout, $M,R>0$ and

$$
\mathcal U(A,M,R)=\{u:\mathbb R\to[0,M]: u\text{ is compactly supported},\quad
\operatorname{Lip}(u)\le R,\quad \int_{\mathbb R}u=A\}.
\tag{1.1}
$$

The state is the maximal solution of

$$
x'(t)=x(t)^2-1+u(t),\qquad x(t)=-1\text{ before the forcing starts}.
\tag{1.2}
$$

There are three outcomes: **return**, meaning global existence and $x(t)\to-1$; **criticality**, meaning $x=+1$ after the forcing ends; and **escape**, meaning finite-time divergence to $+\infty$. The latter is a normal-form exit criterion, not a model of the post-transition physical state. A critical trajectory is distinct from a strictly escaping trajectory.

The dose $A=\int u$ is the anomaly relative to the negative baseline in (1.2). It is not the time-integral above the static fold, which would instead be $B=\int(u-1)_+$. Section 7 proves that these two resources have different sharp lower limits.

For $A>0$ put

$$
h=\min\{M,\sqrt{AR}\},\qquad
\ell=\frac{A-h^2/R}{2h},\qquad
g_A(t)=\begin{cases}
h,&|t|\le\ell,\\
h-R(|t|-\ell),&\ell<|t|<\ell+h/R,\\
0,&|t|\ge\ell+h/R.
\end{cases}
\tag{1.3}
$$

Thus $\ell\ge0$, $\int g_A=A$, and the peak is triangular when $A\le M^2/R$. In the other regime the pulse is a trapezoid with a plateau at the cap. At $A=0$ the only pulse is zero and return is immediate.

**Theorem 1 (global worst waveform).** For $A>0$ and every $u\in\mathcal U(A,M,R)$,

$$
\lambda_0(-\partial_t^2-g_A)\le\lambda_0(-\partial_t^2-u).
\tag{1.4}
$$

Here $\lambda_0$ denotes the bottom of the spectrum on $L^2(\mathbb R)$. Equality holds precisely for translations of $g_A$. In particular, "worst" refers to this spectral order and the escape threshold. It does not assert that a centered pulse maximizes the state at every physical time.

**Theorem 2 (sharp dose trichotomy).** If $M\le1$, every admissible finite-dose pulse returns. If $M>1$, there is a unique finite $A_*(M,R)$ such that:

1. for $A\lt A_*$ every pulse in $\mathcal U(A,M,R)$ returns;
2. for $A=A_*$ the pulse $g_A$ is critical, and every non-translate returns;
3. for $A>A_*$ the pulse $g_A$ escapes.

The third statement is existential, not universal. Arbitrarily large doses can also be safe if distributed over a sufficiently broad pulse below the static fold.

# 2. Escape and a ground-state criterion

For nonzero bounded, nonnegative, compactly supported $u$, consider the quadratic form

$$
Q_u[\phi]=\int_{\mathbb R}|\phi'|^2-\int_{\mathbb R}u|\phi|^2,
\qquad \phi\in H^1(\mathbb R).
\tag{2.1}
$$

Its self-adjoint operator has a simple lowest eigenvalue $\lambda_0<0$ and a strictly positive ground state. For completeness, negativity follows by testing a broad function proportional to $e^{-\varepsilon|t|}$: after normalization the negative potential term has order $\varepsilon$, while the derivative term has order $\varepsilon^2$. A negative minimizing sequence is compact near the bounded potential and cannot lose all its mass at infinity, where the free form is nonnegative. If the weak limit carried only mass $m<1$, local convergence of the potential term and lower semicontinuity of the derivative term would give $Q_u[\phi]\le\lambda_0<0$. Renormalizing would yield $Q_u[\phi]/m<\lambda_0$, a contradiction. Thus no partial mass is lost, and weak compactness and local strong convergence give a minimizer. Replacing it by its absolute value preserves the form; the scalar ODE and uniqueness exclude an interior zero. The Wronskian of two decaying eigenfunctions vanishes, giving simplicity. These standard one-dimensional facts are used with a bounded potential, not a distributional impulse.

Let $y=e^t$ to the left of the support and continue it by

$$
y''=(1-u)y.
\tag{2.2}
$$

Until its first zero, $x=-y'/y$ satisfies (1.2). On the right of the support,
$y=ae^t+be^{-t}$. If $y$ remains positive, then $a\ge0$. For $a>0$ the state tends to $-1$; for $a=0$ it is $+1$ there. A first zero of $y$ is simple, has negative derivative, and produces $x\to+\infty$.

**Lemma 3 (exact spectral trichotomy).** The outcomes return, criticality, and escape correspond respectively to $\lambda_0>-1$, $\lambda_0=-1$, and $\lambda_0<-1$.

*Proof.* A globally positive solution of (2.2) gives the ground-state identity, first for smooth compactly supported $\varphi$,

$$
\int\{|\varphi'|^2+(1-u)|\varphi|^2\}
=\int y^2\left|\left(\frac{\varphi}{y}\right)'\right|^2\ge0.
\tag{2.3}
$$

Hence a solution without a zero implies $\lambda_0\ge-1$. If $a=0$, $y$ decays at both ends, is positive, and is an eigenfunction at $-1$, so it is the ground state. Conversely, if $\lambda_0=-1$, the positive ground state is proportional to $e^t$ on the left. ODE uniqueness makes it proportional to $y$ everywhere, so $a=0$.

To exclude a zero when $\lambda_0>-1$, write $\lambda_0=-\kappa^2$, where $0<\kappa<1$, and let $\psi>0$ be its ground state. Before a hypothetical first zero, the Wronskian
$W=y'\psi-y\psi'$ satisfies

$$
W'=(1-\kappa^2)y\psi>0.
$$

On the left $W=(1-\kappa)y\psi>0$. At a first zero it would be $y'\psi<0$, a contradiction. Thus $y>0$ globally. The already established equality case excludes $a=0$, so return follows. Finally $\lambda_0<-1$ rules out global positivity by (2.3), hence gives a first zero and escape. $\square$

This proof avoids selecting an arbitrary zero of a transfer determinant, which could belong to an excited state. The positive ground state and the first zero are essential.

# 3. Concentration under a slope constraint

Let $f=u^*$ be the symmetric decreasing rearrangement of $u$. Nonnegativity, integral, essential maximum, and finite support measure are preserved. In one dimension the slope cap is also preserved.

**Lemma 4 (slope-preserving rearrangement).** If $u$ is nonnegative, compactly supported, and $R$-Lipschitz, then $u^*$ has an $R$-Lipschitz representative.

*Proof.* For $0\lt a\lt b<\max u$, let $E_b=\{u>b\}$ and $\mu(b)=|E_b|$. Lipschitz continuity implies

$$
E_b+\left(-\frac{b-a}{R},\frac{b-a}{R}\right)\subset E_a.
$$

Expansion of a nonempty bounded subset of the line by an interval of radius $d$ increases its measure by at least $2d$. Thus
$\mu(a)\ge\mu(b)+2(b-a)/R$. The superlevel set of $u^*$ at level $b$ is the centered interval of length $\mu(b)$. Inverting this inequality between levels gives the asserted slope bound, including a possible plateau by continuity. $\square$

**Lemma 5 (maximal concentration).** For every $s\ge0$,

$$
C(s):=\int_{-s}^{s}(g_A-f)\,dt\ge0.
\tag{3.1}
$$

*Proof.* In the triangular case let $p=f(0)$. The Lipschitz cone under the maximum has mass $p^2/R$, so $p\le\sqrt{AR}=g_A(0)$. In the trapezoidal case $f\le M=g_A$ on the plateau. On the descending ramp of $g_A$, the difference $d=f-g_A$ obeys $d'=f'+R\ge0$ almost everywhere. Beyond the ramp $d=f\ge0$. Hence $d$ can change sign only from nonpositive to nonnegative. Its half-line integral is zero because the two functions have equal total mass. All its partial half-line integrals are therefore nonpositive. This is (3.1). $\square$

For any nonnegative, even, decreasing weight $w$, layer cake, or integration by parts for a smooth weight, now gives

$$
\int f w\le\int g_Aw.
\tag{3.2}
$$

To prove Theorem 1, use the classical Hardy-Littlewood and Pólya-Szegő inequalities [R6]. If $\phi^*=|\phi|^*$, then

$$
Q_u[\phi]\ge Q_f[\phi^*]\ge Q_{g_A}[\phi^*]
\ge\lambda_0(g_A)\|\phi\|_2^2.
\tag{3.3}
$$

The first inequality rearranges both potential and test function, the second is (3.2), and the last is the variational principle. Taking the infimum proves the claimed global inequality. In this setting the standard energy inequality can also be obtained directly by coarea: at regular levels $s$, $-\mu_\phi'(s)=\sum_{\phi=s}1/|\phi'|$ and the energy density is $\sum_{\phi=s}|\phi'|$. Cauchy-Schwarz and at least two boundary points give an energy density at least $4/(-\mu_\phi')$, attained by centered intervals. Approximation gives the $H^1$ version. The potential inequality follows by writing both factors as integrals of superlevel indicators and bounding each intersection by the smaller measure.

We record the equality details rather than assuming that every spectral optimizer must automatically be symmetric. The positive normalized ground state $\psi_f$ of an even decreasing nonzero potential is strictly decreasing on $(0,\infty)$. Indeed, writing its energy as $-\kappa^2$, the coefficient in $\psi_f''=(\kappa^2-f)\psi_f$ is nondecreasing. It starts negative, otherwise a positive even solution cannot decay. The derivative first decreases from zero and subsequently increases toward zero in the exponential tail; it cannot reach zero at a finite positive point. Consequently, if $f\ne g_A$ on a set of positive measure, testing the $g_A$ form with $\psi_f$ yields

$$
\lambda_0(u)-\lambda_0(g_A)
\ge-\int_0^\infty C(s)(\psi_f(s)^2)'\,ds>0.
\tag{3.4}
$$

The strict inequality uses continuity of $C$, positivity somewhere if $f\ne g_A$, and strict decay of the weight. Thus spectral equality requires $u^*=g_A$.

If $g_A$ is triangular, a maximum of $u$ has the same height $h$, and its mandatory Lipschitz cone already uses the whole mass $h^2/R=A$; hence $u$ is its translate. If it is trapezoidal, the top-level set $K=\{u=M\}$ has measure $2\ell$ by equimeasurability. Its lower superlevel sets have exactly the lengths $2\ell+2(M-a)/R$. Lipschitz expansion of $K$ fits within these sets with equality in the one-dimensional expansion bound. If the compact set $K$ had a gap, split it into the nonempty parts on either side. For a radius $d$ smaller than half that gap, their expanded sets are disjoint and have total measure at least $|K|+4d$, contradicting the available length $|K|+2d$. Thus $K$ is an interval. The mandatory Lipschitz envelope from this interval is the translated $g_A$ and again exhausts the mass. This proves the equality assertion of Theorem 1.

The right side of (3.4) is a useful deficit certificate when $f$ is known. It depends on its ground state; it is not a positive uniform constant determined only by $A,M,R$.

# 4. Existence, uniqueness, and exact computation of the threshold

For fixed $M,R$, $g_A$ increases pointwise with $A$ and increases strictly on a set of positive measure whenever $A$ increases. Testing with a positive ground state gives strict decrease of $\lambda_0(g_A)$. The variational principle also gives
$|\lambda_0(V)-\lambda_0(W)|\le\|V-W\|_\infty$, so the dependence is continuous.

As $A\downarrow0$, the maximum of $g_A$ tends to zero, hence $\lambda_0(g_A)\to0$. As $A\to\infty$, the plateau grows without bound and $\lambda_0(g_A)\to-M$: the lower bound is $-M$, while test functions spread over the long plateau give the reverse limit. For any finite pulse the eigenvalue is strictly greater than $-M$, because equality would require an $L^2$ eigenfunction with zero derivative energy. These facts, Lemma 3, and Theorem 1 prove Theorem 2.

For the exact value it is enough to solve one monotone half-ramp problem. Define

$$
q_R'(v)=\frac{1-q_R(v)^2-v}{R},\qquad q_R(0)=1,
\quad h_R=\inf\{v>0:q_R(v)=0\}.
\tag{4.1}
$$

The solution is used only through its first zero. It strictly decreases before that zero. Its derivative starts at zero with second derivative $-1/R$; at any later zero of the first derivative the second derivative would again be $-1/R$, excluding a return from negative to positive slope. A first zero $h_R\le1$ would contradict $q_R'(h_R)=(1-h_R)/R\ge0$. For $v\ge1$ while $q_R\ge0$, integration of $q_R'\le(1-v)/R$ gives a finite zero. In particular $1\lt h_R<\infty$.

On the descending ramp of a critical pulse, $v=u(t)$ decreases at speed $R$, while $x=1$ at the outer endpoint. Thus (4.1) is exactly the state followed backward from that endpoint. If the peak is $h_R$, it matches $x=0$ at the center, giving the critical triangle. If the cap is $1\lt M\lt h_R$, put $k=\sqrt{M-1}$ and $p=q_R(M)>0$. The half-plateau solution is $x(t)=k\tan(kt)$ and joins the ramp when

$$
\ell_* = \frac{1}{k}\arctan\frac{p}{k}.
\tag{4.2}
$$

Reflecting $x$ oddly and the pulse evenly completes a positive, decaying eigenfunction. Since $0\le k\ell_*<\pi/2$, no pole or excited branch is introduced.

**Theorem 6 (complete threshold formula).** For $M>1$,

$$
A_*(M,R)=\begin{cases}
h_R^2/R,&M\ge h_R,\\[2mm]
M^2/R+\displaystyle\frac{2M}{\sqrt{M-1}}
\arctan\!\left(\frac{q_R(M)}{\sqrt{M-1}}\right),&1\lt M\lt h_R.
\end{cases}
\tag{4.3}
$$

For fixed $M>1$, $h_R$ increases strictly with $R$: a fixed-height triangle becomes pointwise weaker as its slope increases, so preserving ground energy $-1$ requires a larger height. The limits in Section 6 show $h_R\downarrow1$ as $R\downarrow0$ and $h_R\to\infty$ as $R\to\infty$. The root is simple, since $q_R'(h_R)=(1-h_R)/R<0$, so continuous ODE dependence and the implicit function theorem give continuous dependence on $R$. There is therefore a unique shape-change value $R_c(M)$, given by $h_{R_c}=M$.

## 4.1 Airy matching with a specified branch

Let $z_1=R^{-2/3}$ and define

$$
\begin{split}
W_R(z)={}&\big[R^{1/3}\operatorname{Bi}'(z_1)+\operatorname{Bi}(z_1)\big]\operatorname{Ai}(z)\\
&-\big[R^{1/3}\operatorname{Ai}'(z_1)+\operatorname{Ai}(z_1)\big]\operatorname{Bi}(z).
\end{split}
\tag{4.4}
$$

The endpoint condition is $R^{1/3}W_R'(z_1)+W_R(z_1)=0$; the Airy Wronskian gives $W_R(z_1)=R^{1/3}/\pi>0$. For $0\le v\le h_R$,

$$
q_R(v)=-R^{1/3}\frac{W_R'((1-v)R^{-2/3})}{W_R((1-v)R^{-2/3})}.
\tag{4.5}
$$

The root defining $h_R$ is the **first** derivative zero encountered from $z_1$ toward negative $z$, with $W_R$ positive throughout the intervening interval. Formula (4.1) is an unambiguous alternative to locating Airy roots. Small-$R$ implementations must scale the positive-axis Airy functions; overflow of an unscaled $\operatorname{Bi}(R^{-2/3})$ is numerical, not a physical divergence.

# 5. A simultaneous minimum-duration consequence

If the support of any admissible pulse lies in an interval of length $T$, its endpoint values are zero and the slope cap gives, after centering,

$$
u(t)\le w_T(t):=\min\{M,R(T/2-|t|)_+\}.
\tag{5.1}
$$

Let $h_* =\min(M,h_R)$ and let $\ell_*=0$ on the triangular branch or be given by (4.2) otherwise. Define

$$
T_*(M,R)=2\left(\ell_*+\frac{h_*}{R}\right).
\tag{5.2}
$$

**Corollary 7.** For $M>1$, every pulse with support duration $T\lt T_*$ returns; at $T=T_*$ the envelope $w_T$ is critical; for $T>T_*$ it escapes. The same extremal pulse simultaneously realizes the minimum total dose and the minimum support duration for criticality.

*Proof.* The family $w_T$ is exactly the triangle/trapezoid family in (1.3), parametrized by support length rather than area. It is increasing in $T$. Pointwise domination implies the ground-energy order directly, so the result follows from the unique crossing in Section 4. $\square$

Support duration is the length of a containing interval, including internal gaps; it is not just the measure of the times when $u>1$.

# 6. Three resource limits, with their quantifiers

The rectangular no-slew threshold is

$$
A_{\rm box}(M)=\frac{2M}{\sqrt{M-1}}\arctan\frac{1}{\sqrt{M-1}},\qquad M>1.
\tag{6.1}
$$

Its value is the known rectangular solution [R2]. The optimized no-slew interpretation also follows from the usual fixed-mass, bounded-height concentration argument [R7].

**Theorem 8 (fixed cap, fast slew).** For each fixed $M>1$,

$$
A_*(M,R)=A_{\rm box}(M)+\frac{M^3}{6R^2}+O_M(R^{-3})
\quad(R\to\infty).
\tag{6.2}
$$

*Proof.* On the fixed interval $0\le v\le M$, smooth dependence of (4.1) on $\varepsilon=1/R$ gives a uniform expansion. Substituting its series into the ODE determines

$$
q_R(v)=1-\frac{v^2}{2R}+\frac{v^3}{3R^2}+O_M(R^{-3}).
\tag{6.3}
$$

The residual is uniformly $O_M(R^{-3})$ and the ODE is uniformly locally Lipschitz on a fixed bounded state interval, so its error is controlled by Gronwall. For $F(p)=\arctan(p/\sqrt{M-1})/\sqrt{M-1}$, one has $F'(1)=1/M$ and $F''(1)=-2/M^2$. Therefore

$$
\ell_*=F(1)-\frac{M}{2R}+\frac{M^2}{12R^2}+O_M(R^{-3}).
$$

Inserting this into $A_*=M^2/R+2M\ell_*$ cancels the terms of order $R^{-1}$ and gives (6.2). The statement does not claim uniformity as $M\downarrow1$ or as $M$ grows with $R$. $\square$

**Theorem 9 (inactive cap, fast slew).** On the triangular branch,

$$
\frac{h_R^2}{R}=2+\frac{14\sqrt2}{15}R^{-1/2}+O(R^{-1}),\qquad
h_R=\sqrt{2R}+\frac7{15}+O(R^{-1/2}).
\tag{6.4}
$$

*Proof.* Put $A=h^2/R$, $\varepsilon=R^{-1/2}$, and $v=hy$. The half-ramp equation becomes

$$
\frac{dq}{dy}=\varepsilon\sqrt A(1-q^2)-Ay,\quad q(0)=1,\quad q(1)=0.
\tag{6.5}
$$

At $\varepsilon=0$, $q=1-Ay^2/2$ and the terminal condition gives $A=2$. The terminal value has $A$ derivative $-1/2$, so the implicit function theorem supplies a smooth solution branch. Let $A=2+c\varepsilon+O(\varepsilon^2)$. The first variation satisfies
$q_1' =\sqrt2(2y^2-y^4)-cy$ and $q_1(0)=q_1(1)=0$. Integrating gives $c=14\sqrt2/15$. Taking the square root gives the height formula. Local root uniqueness and the first-zero characterization identify this branch with $h_R$. A finite cap is compatible only if $M\ge h_R$; this is not the fast-slew limit at fixed $M$. $\square$

**Proposition 10 (slow slew).** Let $a_1'=-1.0187929716\ldots$ be the largest negative zero of $\operatorname{Ai}'$. Then

$$
h_R=1+|a_1'|R^{2/3}+o(R^{2/3}),\qquad
\frac{h_R^2}{R}=R^{-1}+2|a_1'|R^{-1/3}+o(R^{-1/3}).
\tag{6.6}
$$

*Proof.* Divide (4.4) by its $\operatorname{Ai}$ coefficient. The relative $\operatorname{Bi}$ coefficient tends to zero exponentially as $R\downarrow0$, by the positive-axis Airy asymptotics [R9]. The function and its derivative thus converge uniformly on compact $z$ intervals to $\operatorname{Ai}$ and $\operatorname{Ai}'$. The first derivative zero is simple, and stays on the positive-solution branch, so its location tends to $a_1'$. Substitution in $h_R=1-R^{2/3}z$ gives the first formula; expansion with that remainder gives precisely the second. No third dose term is inferred from a weaker remainder. $\square$

For every fixed $M>1$ the slow-slew branch is eventually triangular. The exponent $2/3$ belongs to established Airy fold scaling; here it occurs with the Neumann ground-state zero and the specified budget optimization.

# 7. Dose definitions and sharp limitations

**Proposition 11 (no above-fold-only positive bound).** Fix any $M>1$ and $R>0$. Among escaping pulses satisfying these caps,

$$
\inf\int_{\mathbb R}(u(t)-1)_+\,dt=0.
\tag{7.1}
$$

*Proof.* Choose a peak $h=1+\eta\lt M$ and the critical capped trapezoid for that actual peak. For all sufficiently small $\eta>0$, $h\lt h_R$. Since $q_R(1)>0$ and $q_R$ is continuous,

$$
\ell_\eta=\frac{1}{\sqrt\eta}
\arctan\frac{q_R(1+\eta)}{\sqrt\eta}
\sim\frac{\pi}{2\sqrt\eta}.
$$

Its above-fold-only area is $2\eta\ell_\eta+\eta^2/R\sim\pi\sqrt\eta$, which tends to zero. Increasing the full plateau length by any fixed positive amount makes the pulse strictly supercritical by spectral monotonicity, and adds only that amount times $\eta$ to this area. The total anomaly dose diverges, so there is no contradiction with Theorem 2. $\square$

Two further limitations are constructive. First, for any large prescribed $A$, a sufficiently broad trapezoid with peak $p<\min(1,M)$ and slopes at most $R$ has total dose $A$ and returns. A large total dose therefore does not decide the outcome of an individual unknown waveform. Second, (7.1) permits long episodes. A separate fixed deadline would change the optimization problem and is not covered by that zero infimum.

Nonnegativity, a constant baseline, and the initial stable branch enter the proofs. Sign-changing forcing, varying baselines, feedback, noise, or coupled tipping elements require new arguments. One cannot infer that concentrating disturbances is always worst in a different dynamical system; multiple-pulse studies such as [R10] examine other models with other basin mechanisms.

# 8. Physical scaling and reproducibility

For $\dot X=aX^2-b+F(t)$ with $a,b>0$, put $x=\sqrt{a/b}X$, $s=\sqrt{ab}\,t$ and $u=F/b$. Then

$$
M=\frac{F_{\max}}b,\quad R=\frac{\|F'\|_\infty}{b\sqrt{ab}},\quad
\int F(t)\,dt=\sqrt{\frac ba}\,A.
\tag{8.1}
$$

These identities state what must be calibrated before a physical interpretation. Sections 10-12 add a duration-uniform finite-dimensional transfer and an explicitly certified two-state Cessi example. They do not calibrate the model to contemporary observations. Model time and forcing integral are not automatically calendar time, a carbon budget, or a policy threshold.

The accompanying implementation uses scaled Airy functions and the first derivative root. A separate implementation integrates the linear second-order equation with direct $(y,y')$ shooting and a first-zero event guard to select the ground-state crossing. Both are floating-point diagnostics. They check branch selection, threshold values, asymptotic coefficients, and representative admissible non-optimal shapes. Finite-difference spectra provide supplementary diagnostics, not certified enclosures or proofs of the all-waveform theorem. The mathematical argument is in Sections 2-7; no reported sample count replaces it.

# 9. Secondary extension: uncertain restoring dynamics

The exact quadratic model is a substantial limitation if the restoring law is only bounded rather than known. This section gives a precise envelope theorem for a larger, possibly asymmetric, scalar class. It does not assert an optimal waveform for each individual nonlinear member.

Restoring-rate uncertainty in overshoot problems is already an explicit subject of Lux-Gottschalk and Ritchie [R11]. Their probabilistic constant-parameter analysis and specified forcing profile differ from the deterministic interval over state-dependent functions and the all-waveform resource class below. Our coefficient $a(x)$ changes the restoring field while keeping the two baseline equilibria fixed; it also changes the static forcing level. Comparisons across different parameter conventions must therefore use the displayed equations, not an informal rule about slower restoration.

Fix $0\lt c_-\le c_+<\infty$. Let $a:\mathbb R\to[c_-,c_+]$ be locally Lipschitz and consider

$$
x'=a(x)(x^2-1)+u(t),\qquad x=-1\text{ before the pulse}.
\tag{9.1}
$$

For example, $a(x)=1+\delta\tanh(\beta x)$, $0<\delta<1$, gives a nonlinear asymmetric restoring law with the same two baseline equilibria. Define the escape-dose infimum

$$
\mathcal D_a(M,R)=\inf\left\{\int u:0\le u\le M,\ \operatorname{Lip}(u)\le R,
\ u\text{ compactly supported and (9.1) escapes}\right\},
\tag{9.2}
$$

with $\inf\varnothing=+\infty$. The infimum concerns strictly escaping pulses; a finite boundary value is attained by a critical pulse in the constant-restoring models, not by a strictly escaping pulse.

For $c>0$ put

$$
\mathcal B_c(M,R)=\begin{cases}
A_*(M/c,R/c^2),&M>c,\\
+\infty,&M\le c.
\end{cases}
\tag{9.3}
$$

**Theorem 12 (exact uncertainty envelope).** For every admissible restoring law,

$$
\mathcal B_{c_-}(M,R)\le\mathcal D_a(M,R)\le\mathcal B_{c_+}(M,R).
\tag{9.4}
$$

Both endpoints are sharp within the stated uncertainty class. More precisely,

$$
\inf_a\mathcal D_a=\mathcal B_{c_-},\qquad
\sup_a\mathcal D_a=\mathcal B_{c_+}.
\tag{9.5}
$$

If $M>c_+$, the complete set of compatible dose infima is the closed interval between these finite endpoints. If $c_-\lt M\le c_+$, it is $[\mathcal B_{c_-},+\infty]$ in the extended real line. If $M\le c_-$, all members have infinite escape-dose infimum.

*Proof.* Until a first crossing of $+1$, the solution cannot leave $[-1,1]$ through $-1$, since the vector field there is $u\ge0$. On this interval, the sign of $x^2-1$ reverses the coefficient inequalities:

$$
c_+(x^2-1)\le a(x)(x^2-1)\le c_-(x^2-1).
\tag{9.6}
$$

Scalar comparison, stopped at a first upper crossing, orders the solution between the constant-restoring systems with coefficients $c_+$ and $c_-$. After the pulse, any interior state returns to $-1$: its derivative is negative, it is bounded below by $-1$, and a limit in $(-1,1)$ would have a strictly negative derivative bounded away from zero. Once the state strictly exceeds $+1$, the lower bound $a\ge c_->0$ implies finite-time divergence by comparison with $x'=c_-(x^2-1)$. Thus the stopped comparison is enough for the event being considered.

For constant $a=c$, change time to $s=ct$ and set $v(s)=u(s/c)/c$. The normalized model is (1.2), with amplitude cap $M/c$ and slope cap $R/c^2$. Its dose is unchanged:

$$
\int_{\mathbb R}v(s)\,ds=\int_{\mathbb R}u(t)\,dt.
\tag{9.7}
$$

Hence the constant-restoring escape infimum is exactly $\mathcal B_c$. Every pulse below $\mathcal B_{c_-}$ returns in the weakest-restoring model and therefore in all models. Conversely, when $\mathcal B_{c_+}$ is finite, a triangle/trapezoid of any dose above it makes the strongest-restoring model escape, so the same pulse makes every other member escape. To check strictness, a compared solution that has reached $+1$ cannot fall below it under $u\ge0$; if it has not yet strictly crossed, any later positive forcing makes it cross. Strict escape of the strongest-restoring solution requires such positive forcing at or after its first contact, because $+1$ is stationary when $u=0$. Thus comparison does not confuse contact with strict escape. This proves (9.4), including infinite endpoints. The two constant functions $a\equiv c_-$ and $a\equiv c_+$ belong to the uncertainty class, proving (9.5).

For completeness of the interval, $c\mapsto\mathcal B_c$ is continuous on $0\lt c\lt M$ by the explicit formula and the simple-root dependence of $h_R$. It tends to infinity as $c\uparrow M$: the active-cap term has the factor $(M/c-1)^{-1/2}$ and an arctangent tending to $\pi/2$, while the half-ramp value tends to a strictly positive number. The intermediate value theorem now realizes every intervening finite value already among constant restoring laws. No other law can leave the interval by (9.4). $\square$

The theorem identifies the exact uniform safety budget under the stated restoring-rate uncertainty. It requires an externally justified envelope $[c_-,c_+]$. This scalar-envelope theorem neither estimates that envelope from observations nor itself reduces coupled dynamics; the separate finite-dimensional transfer below addresses a different mathematical obligation. No stochastic reduction is supplied. For a known nonconstant $a$, it supplies bounds; it does not claim that the triangle/trapezoid minimizes its individual escape dose. The numerical supplement checks examples of such asymmetric laws only as a diagnostic of (9.6).

## 9.1 The resource-switch boundary is smooth to first order

An additional local result quantifies how the exact threshold changes when the amplitude cap first becomes restrictive.

**Proposition 13 (quadratic activation of the cap).** Fix $R>0$ and write $h=h_R$. As $M\uparrow h$ from below,

$$
A_*(M,R)=\frac{h^2}{R}
+\frac{(h-M)^2}{R(h-1)}+O_R((h-M)^3).
\tag{9.8}
$$

Consequently $A_*$ is $C^1$ in $M$ across the shape change, while the one-sided second derivatives are $2/[R(h-1)]$ from below and zero from above.

*Proof.* At the first zero, (4.1) gives $q(h)=0$, $q'(h)=-(h-1)/R$, and $q''(h)=-1/R$. With $d=h-M$,

$$
q(h-d)=\frac{h-1}{R}d-\frac{d^2}{2R}+O_R(d^3).
$$

Taylor expansion of the matching expression (4.2), at fixed $R$ and $h>1$, gives

$$
\ell_* =\frac dR+\frac{d^2}{2R(h-1)}+O_R(d^3).
$$

Substitution into $(h-d)^2/R+2(h-d)\ell_*$ proves (9.8). For $M\ge h$ the threshold is constant. The analytic matching expression on the left also permits differentiation of the local expansion, establishing the claimed derivative limits. $\square$

This is a statement about an exact mathematical boundary. Without an uncertainty model for estimated $M$ and $R$, it is not a statistical error bar.



# 10. Uniform threshold transfer with finite stable-state relaxation

## 10.1 What is genuinely added

The existing Theorem 12 concerns an exactly scalar equation whose restoring term has the exact factorization `a(x)(x^2-1)`. The following theorem instead permits finitely many stable hidden states, a genuine nonzero relaxation time, forcing in those states, and all the Taylor remainder terms of a smooth generic saddle-node. The comparison error is bounded on an invariant tube **uniformly in the duration of the forcing**. No error bound of the form `exp(C T)` is used. The resulting physical dose interval has width `O(delta)`, while its leading size is `O(sqrt(delta))`.

The primary conclusion is a threshold for return versus crossing a specified local outgoing section. An additional model-specific basin argument is needed to identify that section with a global physical tipping event. This distinction is essential.

The precise scalar threshold `A_*(M,R)` used below is the one already proved in the original manuscript. It is not claimed as a new result of this section.

## 10.2 Local hypotheses that can be checked on a concrete model

Let `z` be a scalar coordinate and `y` a vector in `R^(n-1)`. Let `delta > 0` measure the *projected drift deficit* from a fold, rather than an unconverted physical parameter. Consider

$$
\begin{aligned}
\dot z&=-\delta+\alpha z^2+b h(t)+R_z(z,y,\delta,h(t)),\\
\dot y&=A y+R_y(z,y,\delta,h(t)),
\end{aligned}\tag{A2.1}
$$

where `alpha,b>0` and `A` is Hurwitz. The same coordinates and the same coefficients are used for all sufficiently small `delta`. Assume that the vector field is `C^3` near the origin and its Taylor jet has the displayed form. A convenient explicit version is that, in one fixed neighborhood and for nonnegative `delta,h`,

$$
\begin{aligned}
|R_z|&\le C\{ |z|^3+|z|\|y\|+\|y\|^2
+(\delta+h)(|z|+\|y\|)+(\delta+h)^2\},\\
\|R_y\|&\le C\{z^2+\delta+h+(|z|+\|y\|)\|y\|\}.
\end{aligned}\tag{A2.2}
$$

For the return conclusion, use the corresponding first-derivative bounds

$$
\begin{aligned}
|\partial_zR_z|&\le C(z^2+\|y\|+\delta+h),\\
\|\partial_yR_z\|+\|\partial_zR_y\|+\|\partial_yR_y\|
&\le C(|z|+\|y\|+\delta+h).
\end{aligned}\tag{A2.3}
$$

Here the last term means the derivative of the remainder `R_y`, not the derivative of `Ay+R_y`. Pointwise bounds on arbitrary nonsmooth remainders do not imply (A2.3); it must follow from the actual smooth vector field or be checked separately.

Choose a fixed inner-product norm on the stable subspace in which

$$
\langle y,Ay\rangle\le-\lambda\|y\|^2
\quad (\lambda>0).\tag{A2.4}
$$

Such a norm exists for a Hurwitz matrix. For example, `P=integral_0^infinity exp(A^T t)exp(A t) dt` satisfies `A^T P+P A=-I`; use the `P` norm and absorb its norm-equivalence constants into `C`. Thus (A2.4) is a finite matrix inequality, not a zero-relaxation assumption.

The baseline is the nearby attracting equilibrium `(z_s(delta),y_s(delta))` for `h=0`. It satisfies

$$
z_s=-\sqrt{\delta/\alpha}+O(\delta),\qquad
\|y_s\|=O(\delta).\tag{A2.5}
$$

These expansions follow locally rather than being an additional dynamical approximation. Solve `Ay+R_y(z,y,delta,0)=0` by the implicit function theorem to obtain `y=phi(z,delta)=O(z^2+delta)`. Substitution yields `-delta+alpha z^2+O(|z|^3+delta|z|+delta^2)`. Put `delta=sigma^2,z=sigma w` and solve the two simple limiting roots `w=+/-1/sqrt(alpha)`. The negative root has one eigenvalue `-2 sqrt(alpha delta)+O(delta)`, and the remaining eigenvalues remain strictly stable. The positive root is a saddle. This argument uses the stated smooth Taylor jet.

Fix `M>1`, `R>0`, and any fixed local outgoing multiplier `B>1`. The physical forcing class is all compactly supported nonnegative Lipschitz functions satisfying

$$
0\le h\le\frac{\delta}{b}M,\qquad
\operatorname{Lip}(h)\le\frac{\sqrt\alpha\,\delta^{3/2}}bR.
\tag{A2.6}
$$

The support length, number of peaks, symmetry and waiting intervals are unrestricted. Only the peak, slew and total integral are constrained.

## 10.3 A quantitative invariant tube

Set `S=1+M/b`. Choose `K` strictly larger than both a baseline bound for `||y_s||/delta` and

$$
\frac{2C}{\lambda}\left(\frac{B^2}{\alpha}+S\right).
\tag{A3.1}
$$

For sufficiently small `delta`, the stopped trajectory stays in

$$
\mathcal T_\delta=\{ |z|\le B\sqrt{\delta/\alpha},\quad
\|y\|\le K\delta\}\tag{A3.2}
$$

until it first reaches the right-hand section `z=B sqrt(delta/alpha)`. It cannot leave through the stable-coordinate boundary or through the left-hand section.

**Proof.** On `||y||=K delta`, the upper Dini derivative of the norm obeys

$$
D^+\|y\|\le-\lambda K\delta
+C\delta\left\{ B^2/\alpha+S
+K B\sqrt{\delta/\alpha}+K^2\delta\right\}<0
\tag{A3.3}
$$

after reducing `delta_0`, by (A3.1). The whole tube lies in the fixed Taylor neighborhood once `delta` is small enough. On the tube, (A2.2) gives

$$
|R_z|/\delta\le C_0\sqrt\delta,\tag{A3.4}
$$

where one explicit admissible bound, for `delta<=delta_0`, is

$$
C_0=C\left\{\frac{B^3}{\alpha^{3/2}}
+\frac{B(K+S)}{\sqrt\alpha}
+(K^2+SK+S^2)\sqrt{\delta_0}\right\}.
\tag{A3.5}
$$

At the left boundary the center derivative is at least
`delta(B^2-1-C_0 sqrt(delta))>0`, since `h>=0` and `B^2-1>0` is fixed. This excludes a left exit after reducing `delta_0` if necessary. The baseline lies strictly inside the other boundaries by (A2.5), `B>1`, and the choice of `K`. First-exit continuity then proves the claim. Notice that no support duration enters the calculation. □

## 10.4 Exact comparison brackets for every waveform

Define scaled variables

$$
X=\sqrt{\alpha/\delta}\,z,\qquad
s=\sqrt{\alpha\delta}\,t,\qquad
U(s)=\frac b\delta h\left(\frac{s}{\sqrt{\alpha\delta}}\right).
\tag{A4.1}
$$

Then `0<=U<=M`, `Lip(U)<=R`, and on the stopped tube

$$
X'=X^2-1+U+\rho(s),\qquad |\rho|\le C_0\sqrt\delta.
\tag{A4.2}
$$

Choose a fixed `C_*>=C_0` large enough also to cover the baseline-coordinate error in (A2.5). More explicitly, if `|X_s+1|<=C_s sqrt(delta)`, take `C_*>=4C_s`. Write

$$
\eta=C_*\sqrt\delta,\qquad
\beta_-=\sqrt{1-\eta},\qquad
\beta_+=\sqrt{1+\eta},\tag{A4.3}
$$

and reduce `delta_0` so that

$$
\eta\le\min\{1/4,\,(M-1)/2,\,(B^2-1)/2\}.\tag{A4.3a}
$$

Then `-beta_+ <= X_s <= -beta_-`, `beta_+ < B`, and `beta_->1/2`. In particular, both comparison baselines lie strictly inside the local tube. Let

$$
\mathcal G_\pm(M,R;\eta)
=\sqrt{1\mathbin\pm\eta}\,
A_*\left(\frac M{1\mathbin\pm\eta},
\frac R{(1\mathbin\pm\eta)^{3/2}}\right).
\tag{A4.4}
$$

Both thresholds are finite under the preceding restriction on `eta`.

**Theorem 14 (uniform local transfer).** Under (A2.1)--(A2.6):

1. If `integral U < G_-`, every allowed waveform remains in the local tube and returns to the baseline attracting equilibrium after the forcing ends.
2. For each `A>G_+`, the saturated triangle/trapezoid with scaled peak cap `M`, slew cap `R` and integral `A` makes the full system cross `X=B` at a finite time.
3. If `D_exit(delta)` denotes the infimum of *physical* dose `integral h dt` over allowed controls reaching this outgoing section, then

$$
\boxed{\frac{\sqrt\delta}{b\sqrt\alpha}\mathcal G_-
\ \le\ D_{\rm exit}(\delta)\ \le\
\frac{\sqrt\delta}{b\sqrt\alpha}\mathcal G_+.}
\tag{A4.5}
$$

In particular, for fixed `M>1,R>0,B>1`,

$$
D_{\rm exit}(\delta)
=\frac{\sqrt\delta}{b\sqrt\alpha}
A_*(M,R)+O(\delta).
\tag{A4.6}
$$

The constants are independent of waveform support length. The theorem does not say that every dose exceeding the upper bracket causes exit, that the exact finite-`delta` optimizer is a trapezoid, or that the infimum is attained.

**Proof of the comparison and upper-dose witness.** Until a local exit, compare `X` with

$$
X_U'=X_U^2-\beta_-^2+U,\quad X_U(0)=-\beta_-;
\qquad
X_L'=X_L^2-\beta_+^2+U,\quad X_L(0)=-\beta_+.
\tag{A4.7}
$$

Scalar comparison gives `X_L<=X<=X_U` wherever the comparison solutions are finite. Initial time can be taken before the forcing support; no bound depends on its placement.

For `beta>0`, the equation `q'=q^2-beta^2+U`, initially `q=-beta`, becomes the original scalar fold under `q=beta w, r=beta s` and `V(r)=U(r/beta)/beta^2`. Its caps are `M/beta^2,R/beta^3`, and its dose is `A/beta`. Therefore its exact critical dose is precisely `beta A_*(M/beta^2,R/beta^3)`.

When `integral U < G_-`, the upper comparison returns. It stays strictly below `beta_-` at every time: a crossing of that unstable unforced level under nonnegative input could never return. Hence `X < B`. The invariant-tube argument prevents every other tube exit, so the stopped comparison becomes global. Conversely, for a saturated triangle/trapezoid of dose `A>G_+`, the lower comparison escapes and crosses `B` at a finite time. If the full system had not already crossed `B`, the tube bounds and comparison would remain valid up to that time, a contradiction. This gives the witness and the dose bounds. □

**Proof of actual return, not merely boundedness.** After the forcing vanishes, the upper comparison tends to `-beta_-`. The lower comparison cannot escape or become critical, since it is bounded above by an eventually negative upper comparison. It tends to `-beta_+`. Consequently the full trajectory eventually enters the strip

$$
-B\le X\le-1/2,\qquad \|y\|\le K\delta.\tag{A4.8}
$$

The entry assertion uses `beta_+ < B` and `beta_->1/2`, so both limiting comparison values lie strictly inside this strip. It is forward invariant for the unforced dynamics: at its upper boundary the scaled center drift is at most `-3/4+eta<0`, and at its lower boundary it is at least `B^2-1-eta>0` by (A4.3a); the stable-coordinate tube remains inward pointing. The baseline equilibrium also lies in the strip. On this strip, (A2.3) gives

$$
\partial_z\dot z\le-c\sqrt\delta,
\quad \mu(\partial_y\dot y)\le-\lambda/2,
\quad \|\partial_y\dot z\|+\|\partial_z\dot y\|
\le C_1\sqrt\delta,\tag{A4.9}
$$

for fixed positive constants and small enough `delta`. Subtract the baseline equilibrium and apply the mean-value formula on this convex strip. With `v=z-z_s,w=y-y_s` and `V=v^2+||w||^2`,

$$
\frac12\dot V\le-c\sqrt\delta\,v^2
-\frac\lambda2\|w\|^2+C_1\sqrt\delta|v|\|w\|
\le-\frac c2\sqrt\delta\,v^2
-\left(\frac\lambda2-\frac{C_1^2}{2c}\sqrt\delta\right)\|w\|^2.
\tag{A4.10}
$$

For sufficiently small `delta` this is a strict exponential contraction to the baseline equilibrium. Thus the first assertion genuinely proves return. Its decay rate can become small like `sqrt(delta)`; this does not affect the duration-independent threshold bound. □

**Proof of the asymptotic statement.** The original threshold is locally Lipschitz in `(M,R)` at every `M>1,R>0`. Away from the triangle/trapezoid boundary this follows from its analytic first-root formula; at that boundary the two expressions match to first order, as in original Proposition 13. The arguments in (A4.4) differ from `(M,R)` by `O(eta)`. Hence `G_+ - G_- = O(eta)` and both equal `A_*(M,R)+O(eta)`. Multiplication by `sqrt(delta)/(b sqrt(alpha))` proves (A4.6). □

### 10.4.1 What changes if the physical parameter is not the projected drift deficit?

If the actual center equation begins `dot z=-a mu+alpha z^2+b h+...`, with `a>0`, set `delta=a mu`. The dose scale is `sqrt(a mu)/(b sqrt(alpha))`. The peak and slew caps must likewise use `delta=a mu`. Omitting this projection factor changes units and gives an incorrect physical prediction.

### 10.4.2 What is not covered by the theorem?

- The peak and slew shrink with distance to the fold as specified in (A2.6). Fixed physical peak/slew as `delta->0` is a different asymptotic regime.
- `M=1` is a boundary regime; the finite threshold and local-Lipschitz argument above require fixed `M>1`.
- The stable spectrum is bounded away from the imaginary axis in the original physical time. A simultaneous second slow mode requires a separate analysis.
- Controls are nonnegative and additive to leading order, with `b>0`. Signed forcing or leading multiplicative controls are not silently included.
- No measurement, empirical parameter identification or stochastic confidence statement is supplied.
- The outgoing section gives a local bottleneck-passage event. A verified connection from it to another global basin is extra information about the physical model.

# 11. A certified transition in the full two-state Cessi model

## 11.1 Primary-source model and units

Cessi's original paper [R12], printed pp. 1913–1914, equations (2.3)–(2.7), gives

$$
\frac{d\Delta T}{dt_{\rm ph}}
  =-t_r^{-1}(\Delta T-\Theta)-Q(\Delta\rho)\Delta T,
\qquad
\frac{d\Delta S}{dt_{\rm ph}}
  =\frac{S_0}{H}F(t_{\rm ph})-Q(\Delta\rho)\Delta S.
\tag{P1}
$$

Here the symbol $\Delta\rho=\alpha_S\Delta S-\alpha_T\Delta T$ is the relative density difference in that paper's convention. It is not an unnormalized density difference in kg/m³. Among several exchange laws, Cessi uses

$$
Q(\Delta\rho)=t_d^{-1}+\frac{q}{V}(\Delta\rho)^2.
$$

Put

$$
x=\Delta T/\Theta,\quad
y=\alpha_S\Delta S/(\alpha_T\Theta),\quad
\tau=t_{\rm ph}/t_d,
$$

$$
\alpha=t_d/t_r,\quad m=qt_d(\alpha_T\Theta)^2/V,
\quad p=\frac{\alpha_S S_0t_d}{\alpha_T\Theta H}F.
$$

The exact two-state model is

$$
\dot x=\alpha(1-x)-x[1+m(x-y)^2],\qquad
\dot y=p(\tau)-y[1+m(x-y)^2],
\tag{P2}
$$

where dots in the remainder of this section mean differentiation in $\tau$. The nonlinearity in (P2) is a square, not the absolute-value exchange law of the original Stommel parametrization. Cessi's one-state model sets $x=1+O(\alpha^{-1})$; no such replacement is made below.

For the concrete certificate use

$$
\alpha=3600,\qquad m=31/5=6.2.
\tag{P3}
$$

The value $m=6.2$ appears in Cessi's Figure 2, while the dimensional order-of-magnitude discussion on p. 1913 gives a different rough estimate near 7.5. Stastna and Peltier [R13], Section 3, explicitly use $\alpha=3600,m=6.2$, and discuss $\alpha=360$ as an alternative. Thus (P3) is a published model demonstration parameter set, not a new high-precision observation-based calibration. In particular, approximate source timescales, a separate paper's timescale choices, and (P3) must not be merged into a falsely exact empirical parameter set.

## 11.2 Equilibrium curve and exact fold

Write $z=x-y$, $K(z)=1+mz^2$, and

$$
X(z)=\frac{\alpha}{\alpha+K(z)},\qquad
Y(z)=X(z)-z,\qquad
P(z)=\frac{\alpha K(z)}{\alpha+K(z)}-K(z)z.
\tag{P4}
$$

Every equilibrium of (P2) is uniquely represented by $(x,y,p)=(X(z),Y(z),P(z))$. The fold equation is

$$
P'(z)=\frac{2mz\alpha^2}{(\alpha+1+mz^2)^2}-1-3mz^2=0.
\tag{P5}
$$

Equivalently it is the polynomial equation

$$
(1+3mz^2)(\alpha+1+mz^2)^2-2mz\alpha^2=0.
\tag{P6}
$$

For (P3), exact Sturm counting gives exactly two positive roots, no negative roots, and one root in each of

$$
z_-\in[0.09393619090442,\,0.09393619090443],
$$
$$
z_*\in[0.57146831277619,\,0.57146831277620].
\tag{P7}
$$

The upper root is the warm-state fold. Set $x_*=X(z_*)$, $y_*=Y(z_*)$, $p_*=P(z_*)$, $K_*=K(z_*)$. Approximate displays, not proof inputs, are

$$
(x_*,y_*,p_*)\approx
(0.99916049108917,\,0.42769217831297,\,1.29367106962560).
$$

The vector field Jacobian at an equilibrium is

$$
J=\begin{pmatrix}
-\alpha-K-2mxz&2mxz\\
-2myz&-K+2myz
\end{pmatrix}.
$$

Its determinant and trace have exact expressions

$$
\det J=-(\alpha+K)P'(z),\qquad
\operatorname{tr}J=-\alpha-2-4mz^2.
\tag{P8}
$$

The fold has a simple zero eigenvalue and a strictly negative second eigenvalue, with

$$
\lambda=\alpha+2+4mz_*^2>0.
$$

Define

$$
c=\frac{\alpha}{\alpha+K_*}=x_*,\quad k=1-c,
\quad \rho=\frac{2m\alpha z_*}{(\alpha+K_*)^2},\quad d=1+c\rho.
$$

A right and normalized left zero eigenvector are

$$
v=(\rho,1+\rho)^T,
\qquad w=\frac1d(-k,1)^T,
\qquad w^Tv=1.
\tag{P9}
$$

For the freshwater input vector $b_{\rm in}=(0,1)^T$, the leading fold coefficients are

$$
a=w^Tb_{\rm in}=\frac1d>0,\qquad
b=\frac12w^TD^2F[v,v]= -\frac{P''(z_*)}{2d}>0.
\tag{P10}
$$

The coefficients $a,b$ use the stated dimensionless time and state convention. Physical units are restored through $t_d$ and the forcing conversion; $a,b$ cannot be set to one without transforming the resource caps. The numerical displays are

$$
a\approx0.99804040996192,\quad
b\approx4.44490219576770,\quad
\lambda\approx3610.09908560618,
\quad \sqrt{ab}\approx2.10622696063473.
$$

## 11.3 Exact coordinates and polynomial remainder

For a baseline a distance $\delta>0$ below this finite-$\alpha$ fold, write

$$
p(\tau)=p_*-\delta+h(\tau),\qquad 0\le h\le2\delta.
\tag{P11}
$$

Use the fixed affine coordinates

$$
x-x_*=\rho\xi+\eta,\qquad
y-y_*=(1+\rho)\xi+k\eta.
\tag{P12}
$$

Then $q=(x-y)-z_*=-\xi+c\eta$. Put

$$
L=\frac{c^2-z_*}{d},\qquad
H_0=\frac{c+\rho z_*}{d}.
$$

Direct expansion of the original cubic polynomial vector field gives the **exact** identities

$$
\begin{split}
\dot\xi={}&a(h-\delta)-mLq^2-2mz_*\xi q-m\xi q^2,\\
\dot\eta={}&-\lambda\eta-\rho a(h-\delta)
              -mH_0q^2-2mz_*\eta q-m\eta q^2.
\end{split}
\tag{P13}
$$

The coefficient $b$ can also be written $b=m(2z_*-L)$. No unknown center-manifold function is used in (P13); transverse dynamics remain present. The symbolic checks in the certificate verify the coordinate inverse, exact spectral diagonalization modulo the fold polynomial, and agreement of the two formulas for $b$.

Set

$$
\ell=\sqrt{a/b},\quad
X=\frac{\xi}{\ell\sqrt\delta},\quad
s=\sqrt{ab\delta}\,\tau,\quad u(s)=h(\tau)/\delta.
\tag{P14}
$$

Within a specified tube the center equation takes the form

$$
\frac{dX}{ds}=X^2-1+u(s)+r(s),
\tag{P15}
$$

with an explicit uniform bound on $r$. It is an along-trajectory remainder, not an independently chosen error that grows with elapsed time.

## 11.4 A stable tube and exact initial-state comparison for arbitrary pulse durations

Fix

$$
B=6/5,\quad J_0=1/1000,\quad\delta_0=10^{-3},\quad\varepsilon_0=4/125=0.032.
$$

Here $\sqrt{\delta_0}<\varepsilon_0$; the rational upper bound avoids inserting rounded square roots into proofs. Consider the local closed tube

$$
|\xi|\le B\ell\sqrt\delta,
\qquad |\eta|\le J_0\delta,
\qquad 0<\delta\le\delta_0.
\tag{P16}
$$

Let $K_0=B\ell$, $Q_0=K_0+cJ_0\varepsilon_0$, $Q=\varepsilon_0Q_0$. For (P3), rational interval arithmetic proves

$$
J_0[\lambda-2mz_*Q-mQ^2]
>\rho a+mH_0Q_0^2.
\tag{P17}
$$

At either transverse face $\eta=\pm J_0\delta$, equation (P13) and $|h-\delta|\le\delta$ imply that the vector field points strictly toward the interior, provided $|\xi|\le B\ell\sqrt\delta$. Indeed

$$
\frac{d}{d\tau}|\eta|
\le-[\lambda-2mz_*|q|-m q^2]|\eta|
   +\rho a\delta+mH_0q^2,
$$

and $|q|\le Q_0\sqrt\delta\le Q$. Equation (P17) is precisely the required inward inequality after division by $\delta$. This remains valid for arbitrary support length, many separated pulses, and gaps; it does not use a Gronwall bound growing in time. It also does not use a bound on $h'$.

The actual full-model warm equilibrium at $p=p_*-\delta$ lies in this tube. To verify this independently of a formal normal-form assertion, let $z_a>z_*$ be its equilibrium parameter. On $[z_*-\varepsilon_0/2,z_*+\varepsilon_0/2]$, the interval certificate proves $P''<-8$. Taylor's formula with integral remainder then shows that the equation $P(z_a)=p_*-\delta$ has a unique solution with

$$
0\lt z_a-z_*\le\tfrac12\sqrt\delta.
$$

Existence follows because the decrease in $P$ by displacement $\sqrt\delta/2$ is at least $\delta$; uniqueness follows from $P'<0$ immediately to the right of the upper fold. The saddle to the left has the analogous bound. In the coordinates (P12), the equilibrium's transverse component is

$$
\eta_a=\frac{X(z_a)-X(z_*)+\rho(z_a-z_*)}{d}.
$$

Since $X'(z_*)=-\rho$, a second-order Taylor remainder gives

$$
|\eta_a|\le\frac{\sup|X''|}{8d}\,\delta\lt J_0\delta.
\tag{P18}
$$

The same certificate proves the center bound in (P16). By (P8), the right equilibrium has positive determinant and negative trace, whereas the left equilibrium is a saddle.

Expanding the first line of (P13) gives

$$
\begin{split}
\dot\xi={}&a(h-\delta)+b\xi^2-m\xi^3
 +2mc(L-z_*)\xi\eta-mLc^2\eta^2\\
&+2mc\xi^2\eta-mc^2\xi\eta^2.
\end{split}
\tag{P19}
$$

Consequently (P15) satisfies

$$
|r(s)|\le C_*\sqrt\delta,
\qquad C_*<1.143286924<6/5.
\tag{P20}
$$

The explicit bound used is

$$
\begin{split}
C_*\le{}&\frac{m\ell^3 B^3}{a}
 +\frac{2mc|L-z_*|\ell BJ_0}{a}
 +\frac{m|L|c^2J_0^2\varepsilon_0}{a}\\
&+\frac{2mc\ell^2B^2J_0\varepsilon_0}{a}
 +\frac{mc^2\ell BJ_0^2\delta_0}{a}.
\end{split}
\tag{P21}
$$

In particular,

$$
0<\delta\le10^{-3}\quad\Longrightarrow\quad |r|<1/25=0.04.
\tag{P22}
$$

This is the main finite parameter range used below. The original narrower certificate is preserved separately: for $\delta\le10^{-6}$, it has $C_*<1.143162411$; for the subrange $\delta\le1/1440000$, the remainder is strictly less than $10^{-3}$. Both parameter ranges have exact certificate files, and the wider result does not erase the first run.

### 11.4.1 The actual stable equilibrium is between the two scalar initial states

The preceding tube bound is not used as a substitute for an initial-state estimate. Write $r_a=z_a-z_*>0$ and $\Delta X_a=X(z_a)-X(z_*)$. The exact inverse of (P12) gives

$$
\xi_a=\frac{c\Delta X_a-r_a}{d}<0,
$$

because $X'(z)=-2m\alpha z/(\alpha+K(z))^2<0$ for $z>0$. At the exact baseline equilibrium, (P15) with $u=0$ yields

$$
X_a^2=1-r_a^{\mathrm{dyn}},\qquad
|r_a^{\mathrm{dyn}}|\le\bar r,
$$

where $\bar r=1/25$ on the main range, or $1/1000$ on the narrow subrange. The superscript distinguishes the dynamic remainder from the equilibrium parameter displacement. Since $X_a<0$, this proves the exact initial bracket

$$
-\sqrt{1+\bar r}\le X_a\le-\sqrt{1-\bar r}.
\tag{P22a}
$$

Let $Z_-$ and $Z_+$ solve

$$
Z_-'=Z_-^2-(1+\bar r)+u,\quad Z_-(0)=-\sqrt{1+\bar r},
$$
$$
Z_+'=Z_+^2-(1-\bar r)+u,\quad Z_+(0)=-\sqrt{1-\bar r}.
\tag{P22b}
$$

Scalar differential-inequality comparison and (P22a) imply $Z_-\le X\le Z_+$ for as long as the full trajectory remains in the local tube. This statement uses the original full-system equilibrium, not a normal-form equilibrium substituted without a bound. The transverse inward condition prevents a transverse exit during this comparison.

At $X=-B$ the normalized center velocity is at least $B^2-1-|r|>0$, since $u\ge0$. Thus the only possible center exit is the positive one. The argument does not presume that a positive center exit is already irreversible; that issue is proved next.

## 11.5 A global invariant rectangle for the full model

Put

$$
Y_{\max}=13/10,\qquad
x_L=\frac{\alpha}{\alpha+1+mY_{\max}^2}.
\tag{P23}
$$

For (P3), $x_L>9/10$. Also $p_*+\delta_0<13/10$, so (P11) gives $0\lt p\le Y_{\max}$. The rectangle

$$
\mathcal R=[x_L,1]\times[0,Y_{\max}]
\tag{P24}
$$

is forward invariant for every allowed time-dependent input. On its faces:

- at $x=1$, $\dot x=-[1+m(1-y)^2]<0$;
- at $x=x_L$, use $|x_L-y|\le Y_{\max}$ to get $\dot x\ge0$;
- at $y=0$, $\dot y=p>0$;
- at $y=Y_{\max}$, $\dot y\le p-Y_{\max}\le0$.

The initial warm equilibrium and the entire tube (P16) lie strictly inside this rectangle, as certified by exact interval inequalities. Thus global solutions exist for all future times, even though the auxiliary scalar Riccati model can diverge.

## 11.6 A curvilinear channel from the local exit to the salt-state basin

For each $y\in[0,Y_{\max}]$, there is a unique thermal nullcline $x=\phi(y)\in[x_L,1]$ defined by $\dot x=0$. To see uniqueness, throughout the rectangle,

$$
\partial_x\dot x=-\alpha-1-m[(x-y)^2+2x(x-y)]
\le-(\alpha+1-m)<0.
\tag{P25}
$$

The inequality follows by completing a square:
$(x-y)^2+2x(x-y)=[(x-y)+x]^2-x^2\ge-1$.
The opposite signs at the two temperature faces give existence. The implicit function theorem gives smoothness. For $y\le9/10\lt x_L$,

$$
\phi'(y)=\frac{2m\phi(y)(\phi(y)-y)}{
\alpha+1+m(\phi(y)-y)^2+2m\phi(y)(\phi(y)-y)}>0.
\tag{P26}
$$

Define the baseline drift on the nullcline,

$$
G(y)=p_*-\delta-y[1+m(\phi(y)-y)^2].
$$

Choose

$$
B_g=11/10,
\quad y_g=y_*+(1+\rho)B_g\ell\sqrt\delta,
\quad E=\delta/200.
\tag{P27}
$$

The exact certificate proves

$$
G(y_g)>0.121383867\,\delta,
\tag{P28}
$$

uniformly for $0<\delta\le10^{-3}$. Here is the analytic derivation behind that finite certificate. Parametrize the thermal nullcline by $z$: $x=X(z)$, $y=Y(z)$, so that $G(Y(z))=p_*-\delta-P(z)$. Let $z_g$ correspond to $y_g$. Since $Y'(z)=-1-\rho(z)<-1$ for positive $z$, the elementary bound

$$
(1+\rho_*)B_g\ell\varepsilon_0\lt z_*-0.554
$$

places $z_g\in[0.554,z_*]$. If $\rho_{\max}$ bounds $\rho(z)$ there, then

$$
z_*-z_g\ge
\frac{(1+\rho_*)B_g\ell}{1+\rho_{\max}}\sqrt\delta.
\tag{P29}
$$

Taylor's integral remainder at the fold, with a certified negative upper bound on $P''$, gives

$$
G(y_g)\ge\left[
\frac{\inf(-P'')}{2}
\left(\frac{(1+\rho_*)B_g\ell}{1+\rho_{\max}}\right)^2-1
\right]\delta,
$$

which is (P28). This uses interval bounds over an entire parameter interval, not a sample of $\delta$'s.

Moreover $G$ increases on $[y_g,9/10]$. Indeed its nullcline parameter remains between the two roots in (P7): at the upper endpoint $z=\phi(0.9)-0.9\ge x_L-0.9>z_-$, and everywhere it is below $z_*$. By the Sturm count and the sign of (P5), $P'>0$ throughout that interval. Since $Y'<0$, $dG/dy=-P'/Y'>0$.

Consider the curvilinear channel

$$
\mathcal C_\delta=\{(x,y)\in\mathcal R:
y_g\le y\le9/10,\quad x-\phi(y)\le E\}.
\tag{P30}
$$

Inside it, $x>y$, and increasing $x$ reduces the salinity velocity. Hence

$$
\begin{split}
\dot y&\ge G(y)-my[2(\phi(y)-y)E+E^2]\\
&\ge G(y_g)-\tfrac9{10}m(2E+E^2)
>\tfrac3{50}\delta.
\end{split}
\tag{P31}
$$

The last inequality is again an exact rational interval check, including the term $E^2$ for all $\delta\le\delta_0$. On the curved upper-temperature face $e=x-\phi(y)=E$, (P25), (P26) and (P31) give

$$
\dot e=\dot x-\phi'(y)\dot y
\le-(\alpha+1-m)E-\phi'(y)\dot y<0.
$$

At $y=y_g$, the flow points inward by (P31). The left temperature face is inward by global invariance. Therefore a trajectory entering the channel cannot leave before reaching $y=9/10$, and it reaches that face in finite time, at most

$$
\frac{0.9-y_{\rm entry}}{3\delta/50}.
\tag{P32}
$$

This estimate is deliberately conservative; its purpose is a finite-time implication, not a practical timescale forecast.

### 11.6.1 Every positive local exit enters the channel

At $X=B=6/5$ and $|\eta|\le J_0\delta$, equation (P12) and the certified inequality

$$
(1+\rho)(B-B_g)\ell-kJ_0\varepsilon_0>0
$$

give $y>y_g$. The local tube is below $y=0.9$.

It remains to control the temperature's offset from the actual nullcline. From (P25), the mean-value theorem gives

$$
|x-\phi(y)|\le\frac{|F_1(x,y)|}{\alpha+1-m}.
$$

The exact Taylor expansion of the first original component has linear term $-\lambda\eta$ and nonlinear term

$$
-m[x_*q^2+2z_*(x-x_*)q+(x-x_*)q^2].
$$

With $Q_0$ as above and $X_0=\rho B\ell+J_0\varepsilon_0$, this implies

$$
|x-\phi(y)|\le
\frac{\lambda J_0+m[x_*Q_0^2+2z_*X_0Q_0+
\varepsilon_0X_0Q_0^2]}{\alpha+1-m}\,\delta.
\tag{P33}
$$

The coefficient is less than $0.001562815<1/200$. Thus the positive local exit belongs to $\mathcal C_\delta$. The proof controls the entire path from that exit to the global salt-state region; it does not extrapolate the local Taylor approximation across a large basin.

## 11.7 The terminal region is genuinely a different attracting basin

Let

$$
\mathcal H=[x_L,1]\times[9/10,13/10].
\tag{P34}
$$

It is forward invariant under every future input satisfying (P11). The three non-bottom faces are already covered by the global rectangle argument. On its bottom face,

$$
\dot y\ge p_*-\delta-\frac9{10}\left[1+
\frac{31}{5}\left(\frac1{10}\right)^2\right]
=p_*-\delta-0.9558>0.
\tag{P35}
$$

Once the compactly supported pulse ends, all four faces are strictly inward for the autonomous baseline system. In particular, on the left face $ |x_L-y|\le\max(x_L,Y_{\max}-x_L)\lt Y_{\max}$, which sharpens the global rectangle's non-strict left-face estimate to a strict one. There is exactly one equilibrium in $\mathcal H$:

1. Existence follows by evaluating the salinity drift on the thermal nullcline at the two salinity faces and applying the intermediate value theorem.
2. If an equilibrium had $z\ge0$, then $0\le z\le0.1$. But
   $$
   P(z)\le(1+mz^2)(1-z)\le1,
   $$
   since $mz(1-z)<1$ there. This contradicts $p_*-\delta>1$.
3. For $z<0$, (P5) is strictly negative. Thus $P(z)=p_*-\delta$ has at most one negative solution. This proves uniqueness, with $x-y<0$.

By (P8), this equilibrium has positive determinant and negative trace and is an asymptotically stable sink. On the whole plane, the exact divergence is

$$
\partial_xF_1+\partial_yF_2=-\alpha-2-4m(x-y)^2<0.
\tag{P36}
$$

The rectangle is compact, its post-pulse boundary is strictly inward, and the vector field is smooth. Every omega-limit set therefore lies in its interior. If an omega-limit set contains the unique equilibrium, asymptotic stability implies convergence to that equilibrium. If it contains no equilibrium, the planar Poincaré–Bendixson theorem would make it a periodic orbit, excluded by (P36) and the Bendixson criterion. There are no other equilibria to form a heteroclinic graph, and the sole equilibrium is a sink, so a nontrivial homoclinic graph cannot arise. Every trajectory in $\mathcal H$ consequently converges to the salt-dominated equilibrium after the pulse ends.

Combining the channel and terminal-region arguments proves:

> **Full-model basin implication.** For the published parameter set (P3), all $0<\delta\le10^{-3}$, and any nonnegative compactly supported pulse with $h\le2\delta$, a first positive exit $X=6/5$ from the certified local tube leads, under the same remaining pulse, to the salt-dominated attracting equilibrium of the original two-dimensional system after forcing ends.

Thus the positive local exit has a genuine permanent basin interpretation in this model. It is not merely circulation reversal at one instant, a large salinity fluctuation, or finite-time blow-up of the auxiliary fold equation.

### 11.7.1 A safe comparison really returns to the warm equilibrium

Suppose the upper scalar comparison in (P22b) strictly returns. Nonnegative $u$ keeps $Z_-\ge-\sqrt{1+\bar r}>-6/5$; a strictly returning upper comparison stays below its positive unstable equilibrium $\sqrt{1-\bar r}<6/5$, since crossing it under nonnegative input would force escape. The comparison and transverse inward faces therefore prevent every exit of the full trajectory from (P16). By comparison with the returning upper solution, the lower scalar solution cannot be escaping or remain at its positive unstable equilibrium after the pulse; it too returns to its negative stable equilibrium.

Consequently the full trajectory enters, in finite time after the pulse, the strip

$$
\mathcal N_\delta=\{ -11/10\le X\le-1/2,\quad |\eta|\le J_0\delta\}.
\tag{P36a}
$$

At its left center face, $X'=X^2-1+r\ge0.21-0.04>0$; at its right center face, $X'\le-0.75+0.04<0$. The transverse faces are strictly inward by (P17). It is a compact invariant parallelogram in the original variables. Every point in it has

$$
z-z_*=-\xi+c\eta\ge
\left(\frac\ell2-cJ_0\varepsilon_0\right)\sqrt\delta>0.
\tag{P36b}
$$

For $z>z_*$, (P5) is strictly negative: the Sturm count gives no further root, and its large-$z$ sign is negative. Therefore this strip has only the already identified warm equilibrium. That equilibrium lies strictly inside the strip by (P22a), and is a sink by (P8). A constant invertible coordinate transformation preserves divergence, and the positive rescaling of time preserves its sign. The strict inward boundary, the unique sink, and the same planar-limit argument used for $\mathcal H$ now prove convergence to the full-model warm equilibrium. Thus the safety half means asymptotic recovery in the original two-dimensional system, not merely failure to reach the positive local exit.

## 11.8 Transfer of normalized resources and use with a scalar certificate

Under (P14), the class $0\le u\le M$, $\operatorname{Lip}(u)\le R$ corresponds exactly to

$$
0\le h\le\delta M,\qquad
\operatorname{Lip}_\tau(h)\le\sqrt{ab}\,\delta^{3/2}R.
\tag{P37}
$$

The input dose transforms as

$$
\int h(\tau)\,d\tau
=\frac{\sqrt\delta}{\sqrt{ab}}\int u(s)\,ds.
\tag{P38}
$$

The separately authored and actually executed `reproduction/certify_scalar_bracket.py` supplies the following strict scalar signs in `reproduction/scalar-bracket-certificate.json`. It uses exact rational intervals, a complex-circle Cauchy tail bound, and Bernstein polynomial bounds over the whole rising ramp. Its all-waveform interpretation additionally uses the original manuscript's concentration and first-root theorem; that theorem is an explicit dependency, not reproved by the present physical certificate.

| Full-model range | Scalar remainder bound | Every admissible waveform returns if normalized dose is at most | A saturated trapezoid permanently switches if normalized dose is |
|---|---:|---:|---:|
| $0<\delta\le10^{-3}$ | $1/25$ | $361/100=3.61$ | $9/2=4.5$ |
| $0<\delta\le1/1440000$ | $1/1000$ | $4$ | $41/10=4.1$ |

Here all waveforms have $M=2,R=1$. The first line's safe extremal shape is triangular with peak $19/10$; the unsafe shape has peak 2, ramps of slope magnitude 1, and total plateau length $1/4$. It starts at zero, rises for time 2, stays at 2 for time $1/4$, and falls for time 2. Its normalized area is $2+1/2+2=9/2$. The narrow unsafe trapezoid has total plateau length $1/20$. The positive lower-comparison escape forces the full solution to reach $X=6/5$ in finite time. the channel and terminal-region arguments then place it in the salt-state basin under the same remaining pulse. The upper-comparison return and Section 11.7.1 prove full warm-state recovery for the safe dose range.

Equivalently, if $D_{\rm salt}(\delta)$ is the infimum of $\int h\,d\tau$ over the stated physical input class that reaches the salt equilibrium after forcing ends, the main range proves the finite, nonasymptotic bracket

$$
\frac{361}{100}\frac{\sqrt\delta}{\sqrt{ab}}
\le D_{\rm salt}(\delta)
\le\frac92\frac{\sqrt\delta}{\sqrt{ab}},
\quad 0<\delta\le10^{-3}.
\tag{P38a}
$$

For the narrow subrange, replace $361/100,9/2$ by $4,41/10$. No equality claim at either endpoint is needed: the safe certificate is strict and the supplied unsafe waveform is strict.

The physical freshwater anomaly satisfies

$$
\int(F-F_0)\,dt_{\rm ph}
=\frac{\alpha_T\Theta H}{\alpha_SS_0}
\frac{\sqrt\delta}{\sqrt{ab}}\int u(s)\,ds.
\tag{P39}
$$

The physical peak and slope caps are respectively

$$
\frac{\alpha_T\Theta H}{\alpha_SS_0t_d}\,\delta M,
\qquad
\frac{\alpha_T\Theta H}{\alpha_SS_0t_d^2}
\sqrt{ab}\,\delta^{3/2}R.
\tag{P40}
$$

These are unit conversions, not inferred freshwater limits for today's ocean. Very small $\delta$ in this conservative certificate can correspond to extremely long dimensional pulse durations. The existence of an explicit nonzero parameter range does not establish that this range is empirically relevant. Establishing a scientifically calibrated ocean application requires additional observations and model validation absent from the present work.

## 11.9 A certified safety misclassification by the unrecalibrated frozen-temperature approximation

The approximation obtained by setting $x=1$ in (P2) is

$$
\dot{\widetilde y}=p(\tau)-\widetilde y[1+m(1-\widetilde y)^2].
\tag{P41}
$$

Retain exactly the same $m,p(\tau)$ and the same initial salinity $\widetilde y(0)=y_a$ as in the full model. This is a comparison with the unrecalibrated approximation. It does not adjust its baseline or fold to agree with the original model.

Its warm fold satisfies

$$
z_\infty=\frac{1+\sqrt{1-3/m}}3,\qquad
p_\infty=(1+mz_\infty^2)(1-z_\infty).
\tag{P42}
$$

The exact radical interval and finite-fold enclosure give

$$
p_\infty\approx1.29621836044020,\qquad
p_\infty-p_*\in
[0.00254729081453,\,0.00254729081468],
\quad p_\infty-p_*>1/400.
\tag{P43}
$$

Finite-$\alpha$ fold shifts and center-manifold coefficients for this same full model were already studied by Glendinning and Simpson [R14], especially Sections 7 and 9. Their Section 9 notes that the $\alpha=3600$ and limiting fold curves are visually indistinguishable at the figure's scale. The shift itself is not new, and no new tipping mechanism is claimed here. Equation (P43) is a new rigorous numerical enclosure used in the following nonautonomous comparison.

For the whole main range $0<\delta\le10^{-3}$, use the constant barrier $\widetilde y=11/25=0.44$. At this value,

$$
\widetilde y[1+m(1-\widetilde y)^2]
=\frac{101211}{78125}=1.2955008
>p_*+10^{-3}\ge p(\tau).
\tag{P44}
$$

The inequality is strict, with a certified margin greater than $0.0008297$. The actual full-model warm starting salinity satisfies $y_a\lt y_*<0.44$. The zero face has positive velocity, so $[0,0.44]$ is a forward invariant interval for (P41) for **every** allowed waveform, whatever its duration, number of pulses, or total dose.

After the pulse, the frozen scalar model has exactly one equilibrium in this interval and converges to it. To check uniqueness directly, its flux curve increases from zero to its warm maximum at $1-z_\infty$, then decreases up to 0.44 while remaining at least its value (P44), which is greater than the baseline $p_*-\delta$. Thus it has only its lower, thermally dominated equilibrium in the interval.

Combine this invariant barrier with the $9/2$ trapezoid in Section 11.8. The full two-dimensional model permanently changes to the salt equilibrium, while the frozen-temperature approximation with the **same projected initial salinity and exactly the same forcing** always returns to its thermal equilibrium. The difference remains for arbitrarily small $\delta>0$ at fixed finite $\alpha=3600$. This demonstrates failure of uniformity of that unrecalibrated approximation near the true finite-$\alpha$ fold. It is a quantitative model counterexample, not a prediction for the observed AMOC.

The comparison does not say that every scalar reduction fails. A scalar fold approximation that uses the true finite-$\alpha$ fold, the true $a,b$, and the explicit remainder control above does recover the leading scaled threshold and gives the rigorous dose brackets. The distinction is precisely whether the small static reduction error has been controlled relative to the still smaller distance to the actual fold.

## 11.10 Certificate scope, reproducibility, and provenance

Run the main wide-range certificate and, separately, the preserved narrow certificate:

```sh
python legacy/cessi/code/cessi_physical_wide_certificate.py
python legacy/cessi/code/cessi_physical_certificate.py
```

The main output is `reproduction/cessi_physical_wide_certificate.json`: the actual run passed 41 checks for the whole interval $0<\delta\le10^{-3}$, including the initial-state comparison signs, the negative return strip, the frozen fold gap, and the same-initial-state frozen barrier. The preserved `reproduction/cessi_physical_certificate.json` passed its original 30 checks on the narrower range. All sign decisions use exact rational interval arithmetic or exact symbolic/Sturm operations. Decimal displays are not proof inputs. The certificate checks the algebraic fold, coefficient identities, local-tube margins, initial equilibria, residual bound, channel entry, channel drift, fold ordering, and global trapping inequalities. It contains no floating-point ODE integration and makes no Lean-kernel claim. The derivation supplies the analytic ODE and planar-limit arguments; the program supplies finite sufficient-inequality evidence, not a substitute for those arguments.

The standard ingredients—linear algebra at a generic saddle-node, implicit-function differentiation, scalar differential inequalities, inward-pointing invariance, Sturm counting, and planar limit-set theorems—are not claimed as inventions. The candidate addition is their explicitly certified connection for the original finite-relaxation two-state physical model, with an error tube uniform in pulse duration, exact initial-state bounds, both proved basin destinations, and a nonautonomous safety misclassification counterexample to the unrecalibrated approximation. The finite-relaxation fold shift and autonomous center-manifold reduction are prior work [R14].

# 12. Exact scalar certificates for two finite parameter ranges

## 12.1 The reference equation and the first-root requirement

For a positive barrier parameter $a$, consider

$$
q'=q^2-a+u(s),\qquad q=-\sqrt a\quad\hbox{before the pulse}.
\tag{C1}
$$

The original all-waveform theorem rescales exactly: its critical total dose under caps $M,R$ is

$$
\sqrt a\, A_*(M/a,R/a^{3/2}).
\tag{C2}
$$

For a saturated rising ramp of slope one, let $v=u$. The substitution $q=-Y'/Y$ gives

$$
Y''=(a-v)Y,\qquad Y(0)=1,\quad Y'(0)=\sqrt a.
\tag{C3}
$$

For a symmetric triangle or trapezoid, the critical dose occurs at the first zero of the derivative at its centre while $Y>0$. Verifying only an arbitrary zero of an Airy expression would not exclude an excited branch. The certificates below prove positivity on the entire ramp and identify the first derivative crossing on a short plateau.

## 12.2 Exact enclosure on a whole ramp

Write $Y(v)=\sum_{n\ge0} c_n v^n$. Then

$$
c_0=1,\quad c_1=\sqrt a,\quad
c_{n+2}=\frac{a c_n-c_{n-1}}{(n+2)(n+1)},\qquad c_{-1}=0.
\tag{C4}
$$

For each rational $a$, an integer square root provides rational lower and upper bounds for $\sqrt a$ with denominator $10^{45}$; the program verifies their squared inequalities. All subsequent coefficients are rational intervals propagated through (C4).

Here is a uniform analytic tail estimate valid for $3/4\le a\le5/4$. On the complex disc $|v|\le4$, the first-order system for $(Y,Y')$ has maximum-norm matrix bound $21/4$. Its initial norm is less than 2. Integrating along a radial line of length at most 4 gives

$$
|Y(v)|\le2e^{21}<2\,3^{21}=B_0.
$$

The coefficients therefore satisfy $|c_n|\le B_0/4^n$ by Cauchy's estimate. For the degree-$N$ Taylor polynomial $P_N$, throughout $0\le v\le2$,

$$
|Y-P_N|\le B_0 2^{-N},\qquad
|Y'-P_N'|\le B_0(N+2)2^{-N-1}.
\tag{C5}
$$

The derivative estimate follows by summing $\sum_{n=N+1}^{\infty} n2^{-n-1}$. The program uses $N=80$. These are analytic whole-interval tails, not local truncation estimates from a numerical ODE solver.

For a polynomial $P(v)=\sum_{i=0}^N c_i v^i$ on $[0,H]$, its Bernstein coefficients are

$$
b_k=\sum_{i=0}^k c_i H^i
\frac{\binom{k}{i}}{\binom{N}{i}},\qquad 0\le k\le N.
\tag{C6}
$$

Since the Bernstein basis is nonnegative and sums to one, $\min_k b_k$ bounds the whole polynomial below. Subtracting (C5) from the rational lower endpoints proves positivity of $Y$ and, in the safe cases, of $Y'$ on the entire ramp. Point values are evaluated with interval Horner arithmetic.

## 12.3 Certified plateau signs

At peak two put $k^2=2-a>0$. A plateau of half-length $\ell$ propagates the ramp endpoint by

$$
Y_c=Y(2)\cos(k\ell)+Y'(2)\frac{\sin(k\ell)}k,
$$
$$
Y'_c=Y'(2)\cos(k\ell)-k^2Y(2)\frac{\sin(k\ell)}k.
\tag{C7}
$$

Twelve terms of the alternating cosine and sine series, together with the next term, enclose both factors with rational endpoints. Here $0\lt k^2\ell^2<1$, so the terms decrease. Both factors stay positive throughout the plateau. The ramp solution is positive, and its derivative is initially and finally positive; because $Y''=(a-v)Y$, its derivative first increases and then decreases, so it has no earlier zero. On the plateau $Y''=-k^2Y<0$; a negative centre derivative proves that exactly the first derivative zero has already occurred while the solution is still positive.

The actual rational assertions give the following displays. Decimal values in this table are explanatory only; signs are determined from fractions.

| Tolerated drift error | Safe reference barrier | Safe dose | Safe ramp endpoint derivative, lower bound | Escaping reference barrier | Witness dose | Centre derivative, upper bound |
|---|---:|---:|---:|---:|---:|---:|
| $1/1000$ | $999/1000$ | $4$ | $0.0201363857$ | $1001/1000$ | $41/10$ | $-0.0625360581$ |
| $1/25$ | $24/25$ | $361/100$ | $0.2165633967$ | $26/25$ | $9/2$ | $-0.2759584784$ |

Both rows use caps $M=2,R=1$. In the second safe row, the saturated triangle has height $19/10$, hence dose $(19/10)^2=361/100$. The escaping trapezoids have half-plateau lengths $1/40$ and $1/8$, respectively. All shapes of dose at most the safe dose return by the global concentration theorem and monotonicity of its critical frontier. Each escaping dose supplies one explicit witness; it does not imply that every pulse of that dose tips.

## 12.4 How the certificate combines with an actual finite-dimensional model

Suppose an actual trajectory, up to its positive local exit, obeys

$$
X'=X^2-1+u+r,\qquad |r|\le\epsilon,
$$

and its initial warm equilibrium satisfies

$$
-\sqrt{1+\epsilon}\le X_s\le-\sqrt{1-\epsilon}.
$$

Scalar comparison then places it between (C1) with barriers $1+\epsilon$ and $1-\epsilon$. The table supplies a universal safe dose and an escaping witness only after the invariant tube, initial bounds, post-pulse return, and the model's exit-to-basin implication have separately been established. Those are the duties of the preceding analytic model proofs and the distinct physical parameter certificate. This separation prevents a successful scalar sign check from being misrepresented as a complete physical-model proof.

Run `python reproduction/certify_scalar_bracket.py` from the accompanying package directory to regenerate `reproduction/scalar-bracket-certificate.json`. The script contains no sampled-trajectory proof, floating-point sign assertion, or claim of Lean compilation.

# 13. Scope and limitations of the physical-model transfer

## 13.1 A finite-dimensional resource frontier

The original exact scalar frontier is retained rather than counted again as a new discovery. Theorem 14 adds a quantified bridge from a smooth finite-dimensional fold with stable hidden states to that frontier. Its essential quantifier is uniformity over *all* nonnegative compactly supported pulses satisfying the caps, without a support-duration bound. The tube remains valid through long low-amplitude tails, multiple separated pulses and arbitrarily long near-critical dwell times. The lower statement is a guarantee for every such waveform; the upper statement is an explicit existence result. Absolute physical-dose error is $O(\delta)$, while the leading dose is $O(\sqrt\delta)$. An exact optimizer for the finite-$\delta$ multidimensional problem is not proved.

This uses standard saddle-node coordinates, stable-subspace estimates and scalar comparison. It does not claim a new center-manifold theorem. Glendinning and Simpson [R14] already give extended normal forms, local differentiable conjugacy and finite-temperature Cessi fold calculations. Their autonomous results do not by themselves supply the simultaneous hard-peak/hard-slew, arbitrary-duration, all-waveform dose bounds proved here. The distinction is a theorem's input class, error quantifiers and outcome, not its use of the name of a climate model.

## 13.2 The full model's destination and a precise approximation disagreement

The full Cessi analysis goes beyond a local normal-form exit. It proves that the outgoing section enters a one-way curvilinear channel, reaches a positively invariant salt-state region, and converges to that region's unique attracting equilibrium after the forcing ends. All constants refer to the original two-dimensional vector field with finite $\alpha=3600$, not to a trajectory numerically relabeled after scalar divergence.

For the wide certified range $0<\delta\le10^{-3}$, the peak-two, slope-one normalized class has the rigorous physical-dose bracket

$$
\frac{361}{100}\frac{\sqrt\delta}{\sqrt{ab}}
\ \le\ D_{\rm salt}(\delta)\ \le\
\frac92\frac{\sqrt\delta}{\sqrt{ab}},
\tag{D1}
$$

where $D_{\rm salt}$ is the infimum of anomaly dose over inputs producing the permanent model salt-state transition. The lower endpoint itself is safe for every admissible waveform; the upper endpoint supplies an escaping trapezoid. The inequality follows because every smaller dose returns to the warm equilibrium, and the constructed upper witness reaches the salt attractor. The narrow certificate sharpens the corresponding normalized interval to $[4,4.1]$ for the smaller range stated in Section 11.

At the same $m=6.2$, the unadjusted frozen-temperature equation is

$$
\dot y=p(\tau)-y[1+m(1-y)^2].
\tag{D2}
$$

At $y=11/25=0.44$, its restoring term is exactly

$$
\frac{11}{25}\left[1+\frac{31}{5}
\left(\frac{14}{25}\right)^2\right]=1.2955008.
$$

Throughout the wide certified range, $p(\tau)\le p_*+10^{-3}<1.294672$. Thus $y=0.44$ is a strict upper barrier for (D2) for **every** allowed pulse. Starting at the projection of the full warm equilibrium or at its own corresponding warm equilibrium, (D2) remains on the warm side and returns to its warm attractor after the pulse. Yet the same physical parameter history includes a certified full-model salt-transition witness. This is a precise failure of uniform basin classification by the unadjusted frozen approximation near the true fold.

The static fold shift itself is not new: [R14] computes finite-$\alpha$ fold branches and shows the difference at an expanded visual scale. Nor has this comparison isolated a new dynamic-memory mechanism. The static shift already accounts for the classification disagreement. The scientifically useful statement here is a rigorously certified pulse family and basin outcome, with the exact range and resource restrictions specified.

| Model used with the stated physical forcing | What its calculation decides | Relation to the new proof |
|---|---|---|
| Unadjusted $x=1$ frozen-temperature equation | All allowed pulses stay below its fixed warm-side barrier | Can misclassify the full model in the certified near-fold regime |
| Scalar fold re-centered and scaled at the true finite-$\alpha$ fold | Predicts the leading all-waveform frontier $\sqrt\delta A_*/\sqrt{ab}$ | The duration-uniform tube gives an explicit finite-$\delta$ error guarantee |
| Original two-state Cessi system | Safe pulses return to the warm sink; the witness reaches the salt sink permanently | The channel and terminal-region proof establish the destination in the full model |

This three-way comparison prevents a false inference that scalar modeling is intrinsically incapable of recovering the leading threshold. Correct fold location and scaling recover it; the new analysis supplies the validity range and the outcome bridge.

## 13.3 Effective scales and unresolved physical relevance

For a saturated peak-two, slope-one trapezoid of dose $A\ge4$, the normalized support length is $2+A/2$. In the wide example $A=4.5$, it is $4.25$; at $\delta=10^{-3}$ this corresponds to about $63.8$ diffusion times, using the actual coefficient $\sqrt{ab}\approx2.10623$. In the narrow example $A=4.1$, the support is $4.05$ and the permitted smaller $\delta$ makes the duration much longer. These are long model episodes.

A dimensional duration cannot be assigned without choosing a consistent physical parameter set. Cessi's rough $t_d\approx219$ years would make the wide duration about fourteen thousand years, solely as a dimensional illustration. The separate 180-year value used in [R1] would give a different illustration and must not be merged into the original parameters. No uncertainty analysis here establishes that the fold displacement or the certified forcing window is larger than uncertainty in real ocean parameters. No claim about a safe contemporary AMOC freshwater budget or a collapse date follows.

The physical certificate holds at one published conceptual-model parameter set. A robust empirically relevant parameter region, extension to a substantially richer ocean model, a quantitatively sharp finite-$\delta$ optimizer, and effects of noise remain outside the proved scope. These limits matter when assessing disciplinary significance separately from mathematical correctness.

## 13.4 Primary-source comparisons and status

Ritchie et al. [R1], *Nature* 592, 517-523, DOI 10.1038/s41586-021-03263-2, is the published flagship comparison. It studies transient overshoot across four prescribed climate tipping-element models and draws comparative conclusions about response times. The present addition offers stronger mathematical control over waveform freedom and finite-state reduction in one specified model; it does not match that paper's breadth of climate consequences simply by citing it. This is a technical comparison object, not a journal-quality endorsement.

The closest control preprint [R8] studies compensation of a prescribed forcing in a scalar fold. Its Remark 4.4 permits more general control-only costs, and its Theorem 4.8 already controls cost errors through critical-rate approximations. Thus a claim that prior work only considered quadratic costs or had no error control would be incorrect. The new constraints, finite-dimensional invariant tube, and global two-state basin certificate distinguish the present statements. The preprint's multidimensional future direction is evidence of an open research direction, not evidence that its authors posed this exact triple-constraint theorem.

The source audit also retains the rectangle and broader-profile results of [R2], global-ocean and local-fold analysis of [R3], and parameter uncertainty and physical-unit analysis of [R11]. Recent work on relaxation-aware quasi-steady approximations is recorded in the supplementary source audit and is not silently treated as novel here. Search and original-text comparison are bounded investigations, not a proof that every equivalent result in all literature has been excluded.

The manuscript supplies written proofs and executable rational sufficient-inequality certificates. Floating-point diagnostics retained separately are explanatory checks. Neither type is represented as a Lean proof. Successful execution checks the stated finite inequalities; the all-history and global-basin conclusions also require the analytic arguments given above.


# 14. Calibrated response memory and the resource definition

Fix a peak cap $M>1$ and a slew cap $R>0$. An admissible input is a nonnegative compactly supported Lipschitz function $u$ on the real line, with $u\le M$ and $\operatorname{Lip}(u)\le R$. Its total external dose is $A(u)=\int u$. Before its support the state is $x=-1$ and all response modes are at zero. Escape means divergence of $x$ to $+\infty$ at a finite time. The dose is charged for the entire specified input, including any terminal ramp after escape. We optimize an infimum over strictly escaping controls and do not assert that the infimum is attained.

Let $k$ be a nonnegative probability density supported on $[0,\infty)$, and put $k_\tau(t)=\tau^{-1}k(t/\tau)$. For $0\le\alpha\le1$, $\beta=1-\alpha$, consider

$$x'=x^2-1+\alpha u+\beta y,\qquad y=k_\tau*u.\tag{MP1}$$

Write $D_{\tau,\alpha}^{k}(M,R)$ for the least escaping dose. In the main phase theorem assume that $k$ is nonincreasing on $[0,\infty)$, is right continuous at zero, and has $0\lt k_0:=k(0)<\infty$. Define $F(s)=\int_0^s k(r)\,dr$. Every finite positive mixture of stable exponential responses satisfies these assumptions. For example,

$$k(r)=\sum_{j=1}^{n}\frac{w_j}{a_j}e^{-r/a_j}\mathbf1_{r\ge0},\quad w_j>0,\ \sum_jw_j=1,\ a_j>0,\tag{MP2}$$

is realized exactly by $\tau a_j y_j'=-y_j+u$, $y=\sum_jw_jy_j$. The case $k(r)=e^{-r}\mathbf1_{r\ge0}$ has a single response state.

All these systems have the same static response gain one and the same equilibria $x=\pm\sqrt{1-u}$ for constant $u<1$. Their static fold is exactly $u=1$, the coefficient of $x^2$ in the stated equation is one, and the derivative of its equilibrium drift with respect to a constant input after substituting the static response is one. Replacing the response by its equilibrium value gives the same calibrated scalar equation $x'=x^2-1+u$ for every $\alpha,k,\tau$. This equality concerns the stated feed-forward model; it does not assert equality of its full frequency-dependent transfer function.

We denote the inherited scalar peak/slew optimal dose by $A_*(m,r)$ for $m>1$, $r>0$, as proved in the baseline Sections 1–6. For $m\le1$ it is infinite. The baseline supplies its exact formula and continuity on $m>1,r>0$.

# 15. A three-phase optimum over all waveforms

**Theorem P1 (three resource scales).** Under the model and kernel assumptions stated above, with $M,R$ fixed and $\tau\to\infty$:

1. If $\alpha M>1$, then
   $$D_{\tau,\alpha}^{k}(M,R)\longrightarrow \frac1\alpha A_*(\alpha M,\alpha R).\tag{MP3}$$
2. If $\alpha M<1$, let $s_\alpha>0$ be the unique solution of
   $$F(s_\alpha)=\frac{1-\alpha M}{(1-\alpha)M}.$$
   Then
   $$\frac{D_{\tau,\alpha}^{k}(M,R)}\tau\longrightarrow M s_\alpha.\tag{MP4}$$
   In fact $D_{\tau,\alpha}^{k}\ge M\tau s_\alpha$ at every $\tau>0$.
3. If $\alpha M=1$, then
   $$\frac{D_{\tau,\alpha}^{k}(M,R)}{\tau^{1/3}}\longrightarrow
   \frac{M\zeta}{[(M-1)k_0]^{1/3}},\tag{MP5}$$
   where $\zeta$ is the first positive zero of the solution
   $$\phi''+s\phi=0,\qquad \phi(0)=0,\quad\phi'(0)=1.$$
   Numerically $\zeta\simeq2.66635269040693788069$; the definition by an ODE, not this decimal, is authoritative.

The lower bounds optimize over the entire input class, including separated pulses, arbitrary waiting, arbitrary support length and arbitrary asymmetry. The upper bounds are realized asymptotically by finite-slew saturated pulses. The theorem does not identify the exact finite-$\tau$ optimizer. The constants and convergence assertions in different fixed-parameter regimes are not claimed jointly uniform as $\alpha M$ approaches one; the transition is treated in Theorem P2.

For the single exponential response, (MP4) becomes

$$D_{\tau,\alpha}(M,R)/\tau\longrightarrow
M\log\frac{M(1-\alpha)}{M-1}\qquad(\alpha M<1).\tag{MP6}$$

The logarithm is positive precisely in this regime. The logarithmic charging relation is classical; the claim here is its status as the optimum for nonlinear escape over all admissible waveforms, together with the other regimes and the transition below.

## Proof of the fast branch

For any input of dose $A$, positivity and $k\le k_0$ give

$$0\le y(t)\le k_0 A/\tau.\tag{MP7}$$

An input for which the scalar equation $x'=x^2-1+\alpha u$ escapes also makes (MP1) escape, by scalar comparison. The exact scalar optimum with $v=\alpha u$ is $B=\alpha^{-1}A_*(\alpha M,\alpha R)$. Therefore $D_{\tau,\alpha}^{k}\le B$ for every $\tau$; one uses scalar controls of doses tending to $B$ from above, not a critical control claimed to escape.

For the lower limit it suffices to consider escaping controls with $A\le B+1$. Put $\varepsilon_\tau=\beta k_0(B+1)/\tau$ and $b=1-\varepsilon_\tau>0$. The solution of (MP1) is no larger than the solution of $X'=X^2-b+\alpha u$ started at $X=-\sqrt b$, because $x=-1\le-\sqrt b$ and (MP7) bounds its drift. If the former escapes then the latter does. Scaling $X=\sqrt b\,z$, $s=\sqrt b\,t$ shows that its critical dose is

$$\frac{\sqrt b}{\alpha} A_*\!\left(\frac{\alpha M}{b},\frac{\alpha R}{b^{3/2}}\right).\tag{MP8}$$

The expression tends to $B$ by the inherited scalar continuity. Inputs of dose $>B+1$ cannot improve this lower limit. This proves (MP3). It includes $\alpha=1$, where equality with the scalar problem holds at every $\tau$.

## Proof of the slow branch

At any time $t$, a nonincreasing causal kernel and the bathtub inequality give

$$y(t)\le M F\!\left(\frac{A(t)}{M\tau}\right),\qquad
A(t)=\int_{-\infty}^t u(s)\,ds.\tag{MP9}$$

To see this directly, at fixed past mass and bound $u\le M$, place that mass at height $M$ in the latest interval preceding $t$; every earlier piece of mass has a no larger kernel weight. The formula also follows from layer cake. Thus an input with total dose at most $M\tau s_\alpha$ has

$$\alpha u+\beta y\le\alpha M+\beta M F(s_\alpha)=1.$$

Starting at $x=-1$, the state cannot cross zero and returns to $-1$ when the response decays. In detail, comparison with $z'=z^2$ keeps it negative at finite time; once the forcing is uniformly below $\eta>0$, comparison with $z'=z^2-(1-\eta)$ and then $\eta\downarrow0$ yields return. This proves the nonasymptotic lower bound.

The target level in the definition of $s_\alpha$ lies strictly between zero and one. Since a nonincreasing nonnegative density remains positive until its support is exhausted, its cumulative integral is strictly increasing before reaching one. The required solution is consequently unique and finite.

For the upper limit fix $s>s_\alpha$. Start with a slope-$R$ ramp from zero to $M$, of duration $t_r=M/R$, followed by a plateau. At plateau time $t_r+\tau s$, the contribution from the plateau alone is $M F(s)$; during the following plateau it is no smaller. Hence the total force is at least $1+\eta$, where $\eta=\alpha M+\beta M F(s)-1>0$. Every solution not already escaped has $x\ge-1$. On a further interval of length $\pi/\sqrt\eta$, comparison with $z'=z^2+\eta$ forces finite-time escape. Complete the prescribed input with a slope-$R$ down-ramp. Its dose is at most

$$M\tau s+\frac{\pi M}{\sqrt\eta}+\frac{M^2}{R}.$$

Divide by $\tau$ and let first $\tau\to\infty$, then $s\downarrow s_\alpha$. This proves (MP4).

# 16. The exact critical crossover

For real $\xi$ let $\Theta(\xi)$ be the first positive zero of

$$\phi_\xi''+(s+\xi)\phi_\xi=0,\qquad \phi_\xi(0)=0,\quad\phi_\xi'(0)=1.\tag{MP10}$$

The solution is positive immediately after zero. It has a finite first zero: for sufficiently large $s$, its coefficient is bounded below by a positive constant, so elementary Sturm comparison forces a zero. That first zero is simple by uniqueness of the second-order initial-value problem, and its derivative is negative. Ordinary continuous dependence and simplicity imply that $\Theta$ is continuous (indeed smooth) on the real line. In Airy notation,

$$\phi_\xi(s)=\pi\{\operatorname{Bi}(-\xi)\operatorname{Ai}(-s-\xi)
-\operatorname{Ai}(-\xi)\operatorname{Bi}(-s-\xi)\}.\tag{MP11}$$

The Wronskian verifies the initial derivative one. The first positive zero is essential; an arbitrary later root has no threshold interpretation.

**Theorem P2 (all-waveform critical window).** Let $\alpha=\alpha_\tau\in[0,1]$ and suppose

$$\tau^{2/3}(\alpha_\tau M-1)\longrightarrow\sigma\in\mathbb R.$$

Then

$$\boxed{\displaystyle
\frac{D_{\tau,\alpha_\tau}^{k}(M,R)}{\tau^{1/3}}
\longrightarrow
\frac{M}{[(M-1)k_0]^{1/3}}
\Theta\!\left(\frac{\sigma}{[(M-1)k_0]^{2/3}}\right).}\tag{MP12}$$

For the exact parametrization $\alpha_\tau=(1+\sigma\tau^{-2/3})/M$, convergence is locally uniform in $\sigma$. This statement concerns $\tau$ large enough that $0\le\alpha_\tau\le1$. Taking $\sigma=0$ proves (MP5).

## The cumulative-dose comparison: the universal lower bound

Choose a fixed $b\in(0,1)$, for example $b=1/2$. Abbreviate $\delta=\alpha M-1$ and $\beta=1-\alpha$. For a given total dose $A$, (MP7) holds with the already spent dose $a(t)=\int_{-\infty}^t u$:

$$y(t)\le k_0 a(t)/\tau.$$

Consider the comparison equation in the dose variable,

$$\frac{dZ}{da}=\frac{Z^2+\delta+\beta k_0 a/\tau}{M},\qquad Z(0)=-b.\tag{MP13}$$

For all sufficiently large $\tau$, its right-hand side at $Z=-b$ is positive for $a\ge0$, so it cannot cross below $-b$. It reaches $+b$ in finite dose, as also follows from the scaled linear equation below. Let that first dose be $a_b(\tau)$.

For a comparison contact $x=Z\in[-b,b]$, elementary algebra gives

$$\begin{aligned}
x'-u\frac{dZ}{da}
&\le x^2-1+\alpha u+\frac{\beta k_0a}{\tau}
-\frac uM\left(x^2+\delta+\frac{\beta k_0a}{\tau}\right)\\
&=\left(1-\frac uM\right)
\left(x^2-1+\frac{\beta k_0a}{\tau}\right).\tag{MP14}
\end{aligned}$$

On every range $0\le a\le C\tau^{1/3}$ the last expression is nonpositive for sufficiently large $\tau$, since $b^2<1$. The comparison is valid even when $u=0$: waiting cannot move the trajectory upward through this moving barrier. To state the contact argument without assuming a strictly positive clock speed, on the set where $x>Z\ge-b$ and both are at most $b$, subtraction of their equations gives $(x-Z)'\le (x+Z)(x-Z)$ plus the nonpositive term in (MP14). The positive-part Gronwall argument prohibits a first positive difference. If $x$ drops below $-b$, it is already below the barrier; re-entry causes no problem. Initially $x=-1<-b=Z(0)$. Hence escape, which must pass through $x=b$, requires $a(t)\ge a_b(\tau)$, provided the latter is $O(\tau^{1/3})$. That order is established next. Inputs with a larger fixed multiple of $\tau^{1/3}$ already satisfy the resulting asymptotic lower bound, so the comparison never assumes an a priori duration bound.

Set

$$T_\tau=\left(\frac{\tau}{\beta M k_0}\right)^{1/3},\qquad
\xi_\tau=\delta T_\tau^2,\qquad a=M T_\tau s,\quad Z=T_\tau^{-1}z.$$

Equation (MP13) becomes exactly

$$z'=z^2+s+\xi_\tau,\qquad z(0)=-bT_\tau.\tag{MP15}$$

Write $z=-\psi'/\psi$, with

$$\psi''+(s+\xi_\tau)\psi=0,\quad
\psi(0)=\frac1{bT_\tau},\quad\psi'(0)=1.$$

As $\tau\to\infty$, $T_\tau\to\infty$ and $\xi_\tau\to\sigma/[(M-1)k_0]^{2/3}$. The solutions converge in $C^1$ on compact intervals to (MP10). The first encounter $z=bT_\tau$ occurs immediately before the first zero of $\psi$. It converges to $\Theta(\xi)$: away from that zero the limiting positive solution and its logarithmic derivative are bounded on compact subsets of $(0,\Theta)$; near $s=0$, $\psi'>0$ uniformly for a fixed small interval, so the logarithmic derivative is negative rather than a premature positive crossing. Near the simple terminal zero $\psi'<0$, and $-\psi'/\psi$ tends to $+\infty$. Continuous dependence and the sign change place the first encounter between $\Theta-\varepsilon$ and $\Theta+\varepsilon$ for every fixed $\varepsilon>0$ and sufficiently large $\tau$.

It follows that

$$\frac{a_b(\tau)}{M T_\tau}\to\Theta(\xi).\tag{MP16}$$

This also justifies the $O(\tau^{1/3})$ range used in the barrier. Equations (MP14)–(MP16) prove the desired lower limit. The argument applies uniformly when $\sigma$ lies in a compact interval: the limiting first zeros stay in a compact positive interval, their derivatives at the zeros are bounded away from zero, and all continuous-dependence estimates are uniform there.

## A finite-slew pulse attaining the upper limit

Use a ramp of slope $R$ from zero to $M$ over $t_r=M/R$, followed by a plateau. At the end of the ramp, $y=O(\tau^{-1})$ because $k\le k_0$ and the ramp has fixed dose. On that fixed time interval, the equation converges to $x'=x^2-1+u/M$. Its terminal state $x_r$ is a fixed negative number: it is at least $-1$, and comparison with $z'=z^2$, $z(0)=-1$, gives $x_r\le-1/(1+t_r)<0$. Consequently the actual ramp terminal state tends to a negative finite number.

During the plateau, at time $t_r+t$, the response contributed by the plateau is $M F(t/\tau)$; the preceding ramp contributes a quantity between zero and $k_0M^2/(2R\tau)$. On each compact $s$ interval, with $t=T_\tau s$, right continuity of $k$ at zero gives

$$T_\tau^2\{\alpha M-1+\beta y(t_r+T_\tau s)\}
=\xi_\tau+s+o(1),\tag{MP17}$$

uniformly. The coefficient of $s$ is one because $\beta M k_0T_\tau^3/\tau=1$. The ramp contribution after multiplication by $T_\tau^2$ is $O(\tau^{-1/3})$.

After scaling $X=T_\tau x$, its Riccati equation is $X'=X^2+q_\tau(s)$ with $q_\tau\to s+\xi$. Its linear representative has initial conditions $\psi_\tau(0)=-1/[T_\tau x(t_r)]\to0^+$, $\psi_\tau'(0)=1$. The scaled first zero therefore converges to $\Theta(\xi)$. This is an actual first zero, so the original state has finite-time divergence, not merely a small positive excursion. A plateau of length $T_\tau(\Theta(\xi)+\varepsilon)$ is sufficient for large $\tau$. Complete it with the prescribed down-ramp. The total dose is at most

$$M T_\tau(\Theta(\xi)+\varepsilon)+M^2/R.$$

Taking the upper limit and then $\varepsilon\downarrow0$ completes (MP12), including the locally uniform assertion. No infinite-slope or impulsive input is used in this proof. QED.

## Properties and interpretation of the crossover

Differentiating the linear initial-value problem and integrating its Wronskian gives

$$\Theta'(\xi)=-\frac{\int_0^{\Theta(\xi)}\phi_\xi(s)^2\,ds}
{\phi_\xi'(\Theta(\xi))^2}<0.\tag{MP18}$$

Indeed the derivative with respect to $\xi$ has zero initial data and solves the inhomogeneous equation with right-hand side $-\phi_\xi$; the boundary identity at its first zero gives (MP18). Thus the critical resource profile decreases strictly with the excess instantaneous gain.

For orientation, ordinary rescaling and the positive-axis Airy asymptotics give

$$\Theta(\xi)\sim\pi/\sqrt\xi\quad(\xi\to+\infty),\qquad
\Theta(-a)-a\to |a_1|\quad(a\to+\infty),\tag{MP19}$$

where $a_1$ is the largest negative zero of $\operatorname{Ai}$. For the first limit put $r=\sqrt\xi s$ in (MP10); the coefficient becomes $1+r/\xi^{3/2}$ and the normalized solution tends to $\sin r$. For the second, use (MP11) and $\operatorname{Ai}(a)/\operatorname{Bi}(a)\to0$; positivity up to the first zero and Airy first-root simplicity place that root at $a+|a_1|+o(1)$. These limits describe the crossover function. They do not upgrade (MP12) to an unproved uniform joint limit with unbounded $\sigma$.

The Airy equation and the exponents $1/3,2/3$ are established saddle-node tools [R4,N4]. The specific contribution is that the Dirichlet-start first-root profile is both a lower bound for every allowed forcing history and attainable under the physical peak and slew constraints. It differs from the pullback Airy-zero condition for a ramp imposed since the distant past.

# 17. Finite response calibration cannot determine the optimal dose

For a finite exponential mixture (MP2), its transfer function is

$$G_\tau(z)=\sum_{j=0}^{m+1}\frac{w_j}{1+\tau a_jz},\qquad
G_\tau^{(r)}(0)=(-1)^r r!\tau^r\sum_j w_ja_j^r.\tag{MP20}$$

All poles are simple at $-1/(\tau a_j)$ when the lifetimes are distinct and every weight is positive.

**Theorem P3 (same poles and arbitrarily many matched response derivatives, unbounded resource ratio).** Fix $M>1,R>0$, an integer $m\ge0$ and any $Q>1$. There are two positive mixtures with exactly $m+2$ distinct relaxation modes, with identical pole locations, identical gain and identical transfer derivatives at zero through order $m$, for which at the same instantaneous fraction $\alpha=1/M$,

$$\lim_{\tau\to\infty}
\frac{D_{\tau,\alpha}^{k_-}(M,R)}{D_{\tau,\alpha}^{k_+}(M,R)}>Q.\tag{MP21}$$

The lifetimes and weights of each pair are fixed before taking $\tau\to\infty$. They are finite-dimensional positive response systems. The theorem does not claim equality of the full transfer functions, or uniformity in a simultaneous vanishing-lifetime and large-$\tau$ limit.

*Proof.* Take lifetimes $a_0=\varepsilon$, $a_i=i$ for $1\le i\le m+1$, with $0<\varepsilon<1/2$. Let $L_i$ be the Lagrange polynomials for the nodes $1,\ldots,m+1$. The identities

$$\sum_{i=1}^{m+1} L_i(\varepsilon)i^r=\varepsilon^r\qquad(0\le r\le m)\tag{MP22}$$

follow by interpolation of each monomial. Put $b_i=1/(m+1)$. Since the finitely many $L_i$ are bounded on $[0,1/2]$, choose a fixed $\eta>0$ so small that $\eta|L_i(s)|\lt b_i/2$ there. For $c\in\{1,\varepsilon^2\}$, set

$$w_0(c)=\eta c,\qquad w_i(c)=b_i-\eta cL_i(\varepsilon).\tag{MP23}$$

Every weight is strictly positive. Equation (MP22) with $r=0$ makes their sum one, and for $r\le m$,

$$\sum_{j=0}^{m+1} w_j(c)a_j^r
=\sum_{i=1}^{m+1}b_i i^r,\tag{MP24}$$

independently of $c$ and $\varepsilon$. The two mixtures have the same modes and therefore the same poles; no pole cancels because its residue is positive. Their derivatives in (MP20) agree exactly. However,

$$k_+(0)=\eta/\varepsilon+O_m(1),\qquad
k_-(0)\to\frac1{m+1}\sum_{i=1}^{m+1}\frac1i>0\quad(\varepsilon\downarrow0),\tag{MP25}$$

where $k_+$ uses $c=1$ and $k_-$ uses $c=\varepsilon^2$. By (MP5), the limit ratio in (MP21) equals $[k_+(0)/k_-(0)]^{1/3}$, which diverges as $\varepsilon\downarrow0$. Choose a fixed sufficiently small $\varepsilon$ to make it exceed $Q$, and only then take $\tau\to\infty$. QED.

An entirely rational example for matching the gain and mean response time is $m=1$, $\eta=1/8$, lifetimes $(\varepsilon,1,2)$ and

$$\begin{aligned}
w^+&=(1/8,\ 1/2-(2-\varepsilon)/8,\ 1/2+(1-\varepsilon)/8),\\
w^-&=(\varepsilon^2/8,\ 1/2-\varepsilon^2(2-\varepsilon)/8,\ 1/2+\varepsilon^2(1-\varepsilon)/8).
\end{aligned}\tag{MP26}$$

Both have mean lifetime $3/2$. Their zero-time response heights are

$$k_+(0)=\frac1{8\varepsilon}+\frac9{16}+\frac\varepsilon{16},\qquad
k_-(0)=\frac34+\frac\varepsilon8-\frac{3\varepsilon^2}{16}+\frac{\varepsilon^3}{16}.\tag{MP27}$$

This rules out a multiplicative resource guarantee that is uniform over pole configurations and uses only these finite calibration data. For one fixed pole set, positivity still gives $1/a_{\max}\le k(0)\le1/a_{\min}$, hence the limiting critical-dose ratio is bounded by $(a_{\max}/a_{\min})^{1/3}$. The counterexample pairs have identical poles within each pair, while their common pole span grows across the family. The missing information is the response weighting that controls $k(0)$ in the critical regime, and its integrated concentration in the slow regime. Moment nonuniqueness itself is classical [N13,N14]; (MP21) gives its precise operational consequence for an all-waveform escape resource, in a common positive finite-dimensional realization class. The theorem does not negate reduction results that additionally provide frequency-band or time-domain error bounds.

# 18. What the new theorem does and does not transfer

For $\dot X=X^2-\delta+\alpha U+(1-\alpha)Y$ and positive response modes $T a_j\dot Y_j=-Y_j+U$, use $s=\sqrt\delta\,t$, $x=X/\sqrt\delta$, $u=U/\delta$. Then $\tau=T\sqrt\delta$, the physical dose is $\sqrt\delta\,A$, the cap is $U\le\delta M$, and the physical slew bound is $\operatorname{Lip}(U)\le\delta^{3/2}R$. The statically recalibrated scalar model is the same for all response modes.

At a fixed physical stable spectral gap, $T$ is fixed and $\delta\downarrow0$ gives $\tau\downarrow0$. The inherited finite-dimensional theorem applies to that regime. In a near-fold joint limit with $\delta\downarrow0$, the new large-memory phases require $T\sqrt\delta\to\infty$, so the uniform-gap premise does not hold; the results do not contradict it. For $\alpha M\le1$, the ratio of the true optimum to the fully calibrated scalar prediction diverges, at order $\tau^{1/3}$ or $\tau$ according to the phase. For $\alpha M>1$, the ratio stays bounded and has the exact finite limit obtained from (MP3).

The state escape criterion is a normal-form event. The old Cessi basin theorem remains valid only for its stated model and parameters. This continuation does not prove a new global-basin theorem for the mixed-response system in an empirical ocean model, nor does it provide a present-day AMOC threshold. The source comparison must assess the general dynamical contribution without converting model calculations into an observation-based claim.

# 19. Sharp-order corrections and general response kernels

## 19.1. Model and admissible controls

Fix $M>1$, $R>0$, and $\tau>0$. The physical input is any nonnegative compactly supported Lipschitz function $u$ with $u\le M$ and $\operatorname{Lip}(u)\le R$. Its dose is $A=\int_{\mathbb R}u$. Start before the input with

$$
x=-1,\qquad v=0,\qquad
x'=x^2-1+v,\qquad \tau v'=-v+u. \tag{F1}
$$

Thus

$$
v(t)=\int_{-\infty}^t \tau^{-1}e^{-(t-s)/\tau}u(s)\,ds.
\tag{F2}
$$

Let $D_\tau(M,R)$ be the infimum of the doses of such controls for which $x$ escapes to $+\infty$ at finite time. An infimum is used: criticality need not be strict escape, and no optimizer is assumed. The construction below proves finiteness for every $\tau>0$. If $M\le 1$, no admissible control causes escape.

The instantaneous comparison is $x'=x^2-1+u$. Both systems have exactly the same static input-output equilibria: at constant input $u$, $v=u$ and $x=\pm \sqrt{1-u}$ when $u<1$. Their fold is exactly at $u=1$, and the center coefficient is exactly one. There is no static fold shift or gain-calibration mismatch.

For compactly supported $u$, the filtered $v$ has an exponential right tail rather than compact support. It is continuous, bounded, nonnegative, integrable, zero sufficiently far to the left, and tends to zero on the right. These facts are used explicitly below.

## 19.2. Elementary escape and quadratic-form facts

Before any escape, comparison with the unforced equation gives $x\ge -1$. If $v\le 1$ for all time, the upper barrier $x=0$ cannot be crossed from below: at a hypothetical contact the derivative is nonpositive. Equivalently, $x'\le x^2$ up to contact and the solution of that comparison starting negative remains negative at finite time. Because $v(t)\to 0$, comparison after a large time with $x'=x^2-1+\eta$, for every fixed $\eta>0$, then gives $x(t)\to -1$. Thus $v\le 1$ guarantees genuine return, not merely absence of finite-time blowup.

For $w=v$, define on $H^1(\mathbb R)$

$$
Q_w[\phi]=\int_{\mathbb R}\{|\phi'|^2+(1-w)|\phi|^2\}.
\tag{F3}
$$

**Necessary form condition.** Finite-time escape implies the existence of $\phi \in H^1(\mathbb R)$ with $Q_w[\phi]<0$.

**Proof.** Let $y=e^t$ before the input and continue by $y''=(1-w)y$. Until its first zero, $x=-y'/y$. Escape gives a first zero $t_*$, with $y'(t_*)<0$. The function $Y=y$ on $(-\infty,t_*]$ and $Y=0$ afterwards belongs to $H^1(\mathbb R)$ and integration by parts gives $Q_w[Y]=0$. Choose a smooth compactly supported real function $\eta$ with $\eta(t_*)>0$. The associated bilinear form satisfies

$$
B_w(Y,\eta)=y'(t_*)\eta(t_*)<0.
$$

Hence $Q_w[Y+\epsilon \eta]=2\epsilon B_w(Y,\eta)+\epsilon^2 Q_w[\eta]<0$ for sufficiently small positive $\epsilon$. This proof only uses the exponential left behavior and a finite first zero; no compact-support assumption on $w$ is used. QED.

**Finite supercritical interval.** If $v\ge 1+\eta$, $\eta>0$, on an interval of length $\pi/\sqrt{\eta}$, escape occurs by the end of that interval. Indeed, if escape has not already occurred, its initial value is at least $-1$, and $x'\ge x^2+\eta$. The solution of $z'=z^2+\eta$, $z(0)=-1$, diverges after

$$
\frac{\pi/2+\arctan(1/\sqrt\eta)}{\sqrt\eta}
<\frac\pi{\sqrt\eta}.
\tag{F4}
$$

## 19.3. A sharp peak-versus-dose bound for exponential memory

For every admissible input of dose $A$, at every time,

$$
v(t)\le M\bigl(1-e^{-A/(M\tau)}\bigr). \tag{F5}
$$

This is the bathtub principle in its elementary one-dimensional form. At fixed $t$, the kernel $\tau^{-1}\exp(-(t-s)/\tau)$ is increasing in $s\le t$; among densities $0\le u\le M$ of a prescribed mass, its integral is maximized by filling the interval immediately preceding $t$ at height $M$. Using all the total mass $A$ before $t$ can only increase this upper bound. A direct proof is to write $a=A/M$, compare $u$ with $M\mathbf1_{[t-a,t]}$, and use that the weight is no larger than its value at $t-a$ on the outside-left interval and no smaller on the filled interval. The slope constraint is unnecessary for this bound.

Define

$$
c_M=M\log\frac M{M-1},\qquad a_M=\frac{M-1}{M}.
\tag{F6}
$$

If $A\le c_M \tau$, (F5) gives $v\le 1$, so return follows. In particular,

$$
D_\tau(M,R)\ge c_M\tau. \tag{F7}
$$

This leading lower bound is an all-waveform statement. It permits arbitrarily many pulses, waiting periods, arbitrarily long support, and asymmetric profiles.

## 19.4. A positive sharp-order correction

**Theorem F-A (all-waveform large-memory frontier).** For every fixed $M>1$, $R>0$, and every $\tau\ge 1$,

$$
\boxed{
c_M\tau+
\left(\frac{M}{16(M-1)}\right)^{1/3}\tau^{1/3}
\ \le\ D_\tau(M,R)
\ \le\ c_M\tau+
\left(M+\pi M\sqrt{\frac{2}{M-1}}\right)\tau^{1/3}
+\frac{M^2}{R}.}
\tag{F8}
$$

Consequently, at fixed $M,R$,

$$
D_\tau(M,R)=c_M\tau+\Theta_{M,R}(\tau^{1/3}),\qquad
\lim_{\tau\to\infty}\frac{D_\tau(M,R)}\tau=c_M.
\tag{F9}
$$

The constants in the $\tau^{1/3}$ term are not claimed optimal. The exact optimizer at finite $\tau$, finite cap and finite slew is not identified.

### Lower bound

Consider an escaping control. By (F7), write $A=c_M \tau+\Delta$, with $\Delta>0$, and put

$$
\epsilon=a_M\Delta/\tau.
\tag{F10}
$$

From (F5), using $1-e^{-r}\le r$,

$$
v\le1+(M-1)\{1-e^{-\Delta/(M\tau)}\}\le1+\epsilon.
\tag{F11}
$$

First suppose $\epsilon\le 1/2$. Let $E=\{t:v(t)>1-\epsilon\}$, and write $L=|E|$. If $E$ is empty, the form in (F3) is strictly positive, so escape is impossible. Otherwise let $t_0=\inf E$. Since $v$ is continuous and tends to zero at both ends, $t_0$ is finite and $v(t_0)=1-\epsilon$. The dose consumed before $t_0$ is at least

$$
\tau M\log\frac M{M-1+\epsilon},
\tag{F12}
$$

by (F5) applied to the truncated past input. Every connected component $(a,b)$ of $E$ has finite endpoints with $v(a)=v(b)=1-\epsilon$. Integrating $u=v+\tau v'$ on that component yields

$$
\int_a^b u=\int_a^b v\ge(1-\epsilon)(b-a).
$$

Sum over the countably many disjoint components. Nonnegativity makes countable summation valid. The pre-$t_0$ interval is disjoint from $E$, hence

$$
(1-\epsilon)L
\le A-\tau M\log\frac M{M-1+\epsilon}
=\Delta+\tau M\log\left(1+\frac\epsilon{M-1}\right)
\le2\Delta.
\tag{F13}
$$

Therefore $L\le 4\Delta$.

For any real or complex $\phi \in H^1(\mathbb R)$ of unit $L^2$ norm put $k=\|\phi'\|_2$. The one-dimensional estimate

$$
\|\phi\|_\infty^2\le\|\phi\|_2\|\phi'\|_2=k
\tag{F14}
$$

follows by integrating the derivative of $|\phi|^2$ to the left and right and averaging the two identities. Using (F11) on $E$ and $v\le 1-\epsilon$ on its complement gives

$$
Q_v[\phi]\ge k^2+\epsilon-2\epsilon\int_E|\phi|^2
\ge k^2+\epsilon-2\epsilon Lk
\ge\epsilon-\epsilon^2L^2.
\tag{F15}
$$

The necessary negative-form condition therefore requires $L>1/\sqrt{\epsilon}$. Combining with $L\le 4\Delta$ and (F10) gives

$$
\Delta^3>\frac\tau{16a_M}.
\tag{F16}
$$

If instead $\epsilon>1/2$, then $\Delta>\tau/(2a_M)$. For $\tau\ge 1$ and $0\lt a_M<1$, this is larger than $(\tau/(16a_M))^{1/3}$, because $2\tau^2>a_M^2$. Thus every strictly escaping control has dose strictly larger than the lower expression in (F8), and the infimum has the claimed non-strict bound.

### Upper bound

Set

$$
\eta=\frac{M-1}{2}\tau^{-2/3}.
\tag{F17}
$$

Use a control rising from zero to $M$ with slope $R$, then staying at $M$, then falling with slope $-R$. The two ramps together consume dose $M^2/R$. During the plateau, regardless of the nonnegative filter value reached at the end of the initial ramp,

$$
v(t_0+s)\ge M(1-e^{-s/\tau}).
$$

After plateau time

$$
s_1=\tau\log\frac M{M-1-\eta}
\tag{F18}
$$

the filter is at least $1+\eta$. Continue the plateau for another $\pi/\sqrt{\eta}$; escape follows by (F4). The total dose is at most

$$
\frac{M^2}{R}+M\tau\log\frac M{M-1-\eta}
+\frac{\pi M}{\sqrt\eta}.
\tag{F19}
$$

Since $\eta/(M-1)\le 1/2$, $-\log(1-r)\le 2r$ gives

$$
M\tau\log\frac{M-1}{M-1-\eta}\le M\tau^{1/3}.
$$

Substitution of (F17) proves the upper bound. The full input, including its terminal ramp, is an admissible compactly supported Lipschitz input even if the state has already escaped before that terminal ramp. QED.

## 19.5. General positive response kernels

Let $k$ be a nonnegative causal probability density: $k=0$ on $(-\infty,0)$, $k \in L^1(\mathbb R)$, and $\int k=1$. For the concentration formula below it is convenient, but not necessary for the construction, to assume $k \in L^\infty$. Put

$$
K_\tau(t)=\tau^{-1}k(t/\tau),\qquad v=K_\tau*u,
\qquad x'=x^2-1+v.
\tag{F20}
$$

Define $D_\tau^k(M,R)$ as before. Causality ensures that $v=0$ before the input starts. The convolution of $k \in L^1$ with a compact continuous input is continuous and tends to zero as $t\to +\infty$.

For $\ell\ge 0$, define the concentration function

$$
H_k(\ell)=\sup_{|E|\le\ell}\int_E k(r)\,dr
=\int_0^\ell k^*(s)\,ds,
\tag{F21}
$$

where $k^*$ is the nonincreasing rearrangement on the positive half-line. The bathtub formula also permits fractional selectors $0\le w\le 1$ with $\int w\le \ell$. The function $H_k$ is continuous, starts at zero, tends to one, and is strictly increasing until it reaches one. Hence for $M>1$ there is a unique finite positive $\ell_k(M)$ satisfying

$$
H_k(\ell_k(M))=1/M.
\tag{F22}
$$

**Theorem F-B (concentration-quantile resource law).** For every fixed $M>1,R>0$,

$$
\boxed{
D_\tau^k(M,R)\ge M\tau\ell_k(M),\qquad
\lim_{\tau\to\infty}\frac{D_\tau^k(M,R)}\tau
=M\ell_k(M).}
\tag{F23}
$$

The result does not require a finite mean delay, complete monotonicity, a rational transfer function, or a finite-dimensional realization. It is a theorem for positive distributed response kernels.

**Proof of the bound.** At every $t$, apply the bathtub formula to $w(r)=u(t-\tau r)/M$, which satisfies $0\le w\le 1$ and $\int w=A/(M \tau)$. Then

$$
v(t)\le M H_k\left(\frac A{M\tau}\right).
\tag{F24}
$$

If $A\le M \tau \ell_k$, then $v\le 1$, so return follows by Section 19.2.

**Proof of sharpness.** Fix $\eta>0$ and take $\ell>\ell_k$ such that $M \ell\lt M \ell_k+\eta/2$. By strict increase, $M H_k(\ell)>1$. Choose a bounded measurable set $E$ of measure at most $\ell$ whose kernel mass is sufficiently close to $H_k(\ell)$ that $M \int_E k>1$. Such a bounded approximation is possible by $k \in L^1$. Approximate the selector $M\mathbf1_E$, in the measure $k(r)dr$ and in Lebesgue integral, by a smooth compactly supported function $q$ with $0\le q\le M$, so that

$$
\int q\lt M\ell_k+\eta,
\qquad \int k(r)q(r)\,dr>1.
\tag{F25}
$$

This can be done by first truncating to a finite interval, approximating a measurable set by finite unions of intervals up to small Lebesgue and $k dr$ error, and smoothing their indicators. Define $w(s)=q(-s)$. The continuous function $V=k*w$ obeys $V(0)>1$, hence $V\ge 1+\epsilon$ on an interval of some positive length $b$, with $\epsilon,b>0$ independent of $\tau$. Set $u_\tau(t)=w(t/\tau)$. Then $0\le u_\tau\le M$, $\operatorname{Lip}(u_\tau)=\operatorname{Lip}(w)/\tau\le R$ for all sufficiently large $\tau$, its dose is $\tau \int w$, and $(K_\tau*u_\tau)(t)=V(t/\tau)$. Its supercritical interval has length $\tau b$, which eventually exceeds $\pi/\sqrt{\epsilon}$. Escape follows. Thus $\limsup D_\tau^k/\tau\le M \ell_k+\eta$; let $\eta$ decrease to zero. QED.

### 19.5.1. Mixtures of finitely many stable relaxation modes

For

$$
k(r)=\sum_{j=1}^m\frac{w_j}{a_j}e^{-r/a_j}1_{r\ge0},
\quad w_j>0,\quad\sum_jw_j=1,\quad a_j>0,
\tag{F26}
$$

the kernel is strictly decreasing. It is exactly the response of the positive finite-dimensional system

$$
\tau a_jv_j'=-v_j+u,\qquad v=\sum_jw_jv_j.
\tag{F27}
$$

Its concentration quantile is the unique solution of

$$
\sum_jw_je^{-\ell/a_j}=1-1/M. \tag{F28}
$$

Therefore the exact leading optimal dose is $\tau M \ell$. In particular, writing $a_{\min}=\min_j a_j$, $a_{\max}=\max_j a_j$,

$$
a_{\min}\log\frac M{M-1}\le\ell
\le a_{\max}\log\frac M{M-1}.
\tag{F29}
$$

Jensen's inequality in the rates also gives

$$
\ell\ge
\frac{\log(M/(M-1))}{\sum_jw_j/a_j}.
\tag{F30}
$$

These are explicit computable bounds for any number of positive stable modes, not repetitions of the single-mode formula.

### 19.5.2. Same mean delay need not imply the same threshold

For a delayed exponential,

$$
k_{a,d}(r)=a^{-1}e^{-(r-d)/a}1_{r\ge d},\qquad a>0,d\ge0,
\tag{F31}
$$

rearrangement removes the delay $d$, so $\ell=a \log(M/(M-1))$. In fact the entire filtered response is only translated by $d \tau$ relative to the undelayed exponential with memory $a \tau$; translation does not change escape or input dose. Holding the mean delay $a+d=\mu$ fixed while varying $a \in (0,\mu]$ changes the leading coefficient from values arbitrarily close to zero up to $\mu c_M$. A pure deterministic delay changes no dose threshold at all. Thus delay mean and static gain alone cannot select the instantaneous approximation or predict the long-memory resource law.

## 19.6. Any finite collection of response moments is insufficient

**Theorem F-C (finite-response-moment nonidentifiability).** Fix $M>1$ and any integer $m\ge 0$. There are two causal probability densities $k_+$, $k_-$ that are strictly positive and strictly decreasing on the nonnegative half-line, and each equals $e^{-r}$ there outside a common compact subinterval of $(0,\infty)$, such that

$$
\int_0^\infty r^j k_+(r)\,dr
=\int_0^\infty r^j k_-(r)\,dr=j!
\quad(0\le j\le m),
\tag{F32}
$$

but their concentration quantiles and hence their exact leading optimal tipping doses are different:

$$
\ell_{k_+}(M)<\log\frac M{M-1}<\ell_{k_-}(M).
\tag{F33}
$$

Their Laplace response functions therefore have the same derivatives at zero through order $m$. This does not assert that the kernels have an identical full transfer function or an identical finite-dimensional realization.

**Proof.** Let $\ell_0=\log(M/(M-1))$. Choose a smooth cutoff $\chi$ supported strictly inside $(0,\infty)$ and equal to one on a neighborhood of $\ell_0$. Put

$$
\phi(r)=\frac{(r-\ell_0)^m}{m!}\chi(r),\qquad
h(r)=\phi^{(m+1)}(r).
\tag{F34}
$$

For $0\le j\le m$, integration by parts $m+1$ times gives $\int r^j h=0$; all boundary terms vanish because $\phi$ is compactly supported away from zero. On the other hand,

$$
\int_0^{\ell_0}h(r)\,dr=\phi^{(m)}(\ell_0)=1.
\tag{F35}
$$

Choose $\theta>0$ small enough that $e^{-r}\pm \theta h(r)>0$ and its derivative $-e^{-r}\pm \theta h'(r)<0$ throughout the compact support. This is possible because $e^{-r}$ has a positive lower bound there and $h,h'$ are bounded. Outside the support the two kernels equal the exponential. Let $k_+=e^{-r}+\theta h$, $k_-=e^{-r}-\theta h$ for $r\ge 0$, and zero for $r<0$. The moments follow from the zero-moment identities. Strict decrease means $H_k(\ell)=\int_0^\ell k$, and at $\ell_0$ these integrals equal $1/M\pm \theta$. Their unique level-$1/M$ crossings therefore lie on opposite sides of $\ell_0$. QED.

More quantitatively, the implicit function theorem for $k_\theta=e^{-r}+\theta h$ gives

$$
\left.\frac{d\ell_{k_\theta}(M)}{d\theta}\right|_{\theta=0}
=-\frac M{M-1},\qquad
\left.\frac{d[M\ell_{k_\theta}(M)]}{d\theta}\right|_{\theta=0}
=-\frac{M^2}{M-1}.
\tag{F36}
$$

The perturbation is fixed before $\tau$ varies. By Theorem F-B, the dose difference is a nonzero multiple of $\tau+o(\tau)$, despite agreement of all specified low-frequency response derivatives.

## 19.7. Relation to the inherited fixed-gap reduction

For the unscaled two-state system

$$
\dot z=z^2-\delta+y,\qquad
T\dot y=-y+h(t),\qquad \delta>0,
\tag{F37}
$$

set $s=\sqrt{\delta}t$, $x=z/\sqrt{\delta}$, $v=y/\delta$, $u=h/\delta$. Then the dimensionless memory in (F1) is

$$
\tau=T\sqrt\delta,
\qquad \int h(t)\,dt=\sqrt\delta\int u(s)\,ds.
\tag{F38}
$$

The calibrated instantaneous equation has exactly the same static fold $h=\delta$ and center coefficient one. If $T$ stays fixed while $\delta\to 0$, then $\tau\to 0$; the inherited theorem with a fixed physical stable spectral gap is compatible with this regime. In a near-fold joint limit with $\delta\to 0$, if $T \sqrt{\delta}$ stays of order one or diverges, that theorem's uniform-gap premise no longer applies. For $T \sqrt{\delta}\to \infty$, Theorem F-A gives a physical minimum-dose leading term

$$
\delta T\,M\log\frac M{M-1},
\tag{F39}
$$

whereas the calibrated instantaneous model predicts $\sqrt{\delta} A_*(M,R)$. Their ratio diverges as $T \sqrt{\delta}$ times the fixed positive factor $c_M/A_*$. This difference is caused by dynamic response spreading; it persists under exact static recalibration. The peak and slew scales are the original normal-form scales $h\le \delta M$ and $\operatorname{Lip}(h)\le \delta^{3/2} R$.

## 19.8. Limitations and evidence status

- The single-exponential theorem supplies matching order of the first correction, not its sharp constant or a complete finite-parameter optimizer.
- General-kernel results are exact asymptotic resource laws for a positive linear response feeding a scalar fold. They do not cover signed kernels, nonlinear hidden dynamics, noise, multidimensional basin destinations, finite control horizon, or an empirical climate model without separate validation.
- The general moment-matching construction is not claimed to be a finite-dimensional completely monotone realization.
- The inherited global Cessi basin results remain correctly scoped; no new Cessi or AMOC application is asserted here.
- The results in this section are written mathematical proofs; the accompanying finite diagnostics are not Lean kernel verification.

# 20. Spectral response comparison and model certificates

## 20.1. An exact spectral criterion with a decaying response tail

Let $v$ be a bounded, continuous, nonnegative, integrable function, zero before some finite time and tending to zero at $+\infty$. Consider $x'=x^2-1+v$, with $x=-1$ before $v$ starts. Write

$$\lambda(v)=\inf_{\|f\|_2=1,\ f\in H^1(\mathbb R)}\int_{\mathbb R}(|f'|^2-v|f|^2).\tag{S1}$$

**Lemma S1 (tail-compatible trichotomy).** If $\lambda(v)>-1$, the solution is global and returns to $-1$. If $\lambda(v)=-1$, it is global and tends to $+1$. If $\lambda(v)<-1$, it escapes to $+\infty$ in finite time. Criticality in the tail case means convergence to $+1$, not exact equality after a finite stopping time.

*Proof.* The Riccati substitution $x=-\psi'/\psi$ gives

$$\psi''=(1-v)\psi,\qquad \psi(t)=e^t\text{ sufficiently far to the left},\tag{S2}$$

up to an irrelevant positive multiplier. Before the first zero, $\psi>0$; any first zero is simple with negative derivative and gives the stated escape. If $\psi$ has no zero, the ground-state identity

$$\int(|f'|^2+(1-v)|f|^2)=\int\psi^2|(f/\psi)'|^2\ge0\tag{S3}$$

for compactly supported smooth $f$ shows $\lambda(v)\ge-1$. Conversely, if its first zero is at $t_0$, truncate $\psi$ to zero to the right of $t_0$. The resulting $g\in H^1$ has zero value for the quadratic form on the left of (S3). For any smooth compactly supported $h$ with $h(t_0)>0$, integration by parts gives the cross term $\psi'(t_0)h(t_0)<0$. Thus $g+\epsilon h$ has negative form for small positive $\epsilon$, proving $\lambda(v)<-1$. This proves the equivalence between strict escape and $\lambda(v)<-1$.

For completeness, any nonzero bounded integrable potential with $v\ge0$ has a simple positive eigenfunction at its negative spectral bottom; pointwise decay is not required for this spectral assertion. Negativity follows by testing with the normalized broad exponential $f_\epsilon=\sqrt\epsilon e^{-\epsilon|t|}$: its kinetic energy is $\epsilon^2$ and its potential energy is $\epsilon\int e^{-2\epsilon|t|}v\sim\epsilon\int v$. The potential quadratic form is compact relative to the $H^1$ norm: on a fixed bounded interval, the one-dimensional Rellich embedding gives uniform subsequential convergence, while on its complement $\int v|f|^2\le\|f\|_\infty^2\int_{|t|>L}v$ tends uniformly to zero for an $H^1$-bounded sequence. Thus the essential spectrum remains $[0,\infty)$ and the negative infimum is attained, equivalently by the standard variational compactness argument below that spectrum. Taking the absolute value of a minimizer, the second-order equation and uniqueness give strict positivity and simplicity. These are the standard spectral facts also used for the compactly supported baseline.

For a global Riccati solution, scalar comparison gives $x\ge-1$. It cannot exceed $1$, since from any $x>1$ the inequality $x'\ge x^2-1$ forces escape. Since $v\to0$, the derivative is eventually strictly negative on each fixed compact subinterval of $(-1,1)$; it follows that the only possible limiting states are $-1$ and $+1$. More explicitly, for every $\eta>0$, at all sufficiently large times $x'<-c_\eta<0$ on $[-1+\eta,1-\eta]$. The solution either stays above $1-\eta$ eventually, or crosses this strip downward and can never recross it upward. Letting $\eta\downarrow0$ gives the dichotomy.

If $x\to+1$, (S2) decays exponentially at both ends, so it is an $L^2$ eigenfunction with eigenvalue $-1$; this is impossible when $\lambda(v)>-1$. If $\lambda(v)=-1$, its positive ground state agrees with (S2) on the left and hence everywhere. Its square integrability excludes $x\to-1$ and gives $x\to+1$. The zero potential is immediate. QED.

For every admissible compact Lipschitz input $u$ and every causal probability measure $\mu$, $v=\mu*u$ satisfies these hypotheses: it is nonnegative, integrable, bounded and uniformly continuous, vanishes before the start of $u$, and tends to zero at infinity. The last assertion follows by splitting the finite measure into a bounded-delay part and a small-mass tail. Thus S1 applies to both atoms and distributed response times.

## 20.2. Smoothing can only raise the escape resource

**Proposition S2 (spectral response comparison).** For any nonzero nonnegative compactly supported bounded $u$ and any probability measure $\mu$ on the real line,

$$\lambda(\mu*u)\ge\lambda(u).\tag{S4}$$

The inequality is strict unless $\mu$ is a point mass. For a point mass it is equality, by translation invariance. For causal $\mu$ and admissible Lipschitz inputs, the inequality orders the associated dynamical escape tests through Lemma S1.

*Proof.* For each normalized test function $f$, Fubini gives

$$\int(|f'|^2-(\mu*u)|f|^2)=\int\left[\int(|f'|^2-u(t-s)|f(t)|^2)\,dt\right]d\mu(s)\ge\lambda(u).$$

Taking the infimum proves (S4). Suppose equality holds. The convolved nonzero integrable potential has a positive normalized ground state $f$. The integrand above must attain $\lambda(u)$ for $\mu$-almost every $s$, so the same $f$ is a ground state for all those translated potentials. Subtracting their eigenvalue equations and using $f>0$ shows $u(t-s)=u(t-r)$ almost everywhere for all $r,s$ in a set of full $\mu$ measure. A nonzero integrable compactly supported function cannot have a nonzero period. Hence that set contains only one point, and $\mu$ is a point mass. QED.

The argument is an application of concavity of the lowest spectral energy, not a newly discovered property of that functional. It supplies a useful global model comparison: a pulse safe in the instantaneous model is safe with any positive response distribution, whereas the instantaneous model may overpredict escape. A pure delay changes the time of the event and leaves the dose threshold unchanged. Mean delay and response spreading must therefore be distinguished.

## 20.3. Two uniform certificates for using an instantaneous approximation

**Proposition S3 (error bounds for every pulse duration).** Suppose $u$ is a nonnegative compactly supported $R$-Lipschitz input as above, and $\mu$ is a causal probability measure with finite mean $m=\int s\,d\mu(s)$. Then

$$0\le\lambda(\mu*u)-\lambda(u)\le Rm.\tag{S5}$$

If in addition $u\in C^2$ with $\|u''\|_\infty\le L$ and $\mu$ has finite variance $V$, then

$$0\le\lambda(\mu*u)-\lambda(u)\le \tfrac12 LV.\tag{S6}$$

*Proof.* The pointwise Lipschitz estimate gives $\|\mu*u-u\|_\infty\le Rm$. The variational principle gives $|\lambda(v)-\lambda(w)|\le\|v-w\|_\infty$, while S2 gives the lower bound. For (S6), Taylor expansion about $t-m$ gives

$$\left|u(t-s)-u(t-m)+(s-m)u'(t-m)\right|\le\tfrac12 L(s-m)^2.$$

Integrate over $\mu$. The linear term vanishes and $\|\mu*u-u(\cdot-m)\|_\infty\le LV/2$. Translation invariance of $\lambda$ completes the proof. QED.

For the mixed response $\mu=\alpha\delta_0+(1-\alpha)k_\tau(s)ds$, with the corresponding finite moments $m_j=\int_0^\infty s^j k(s)ds$,

$$m=(1-\alpha)\tau m_1,\quad V=\tau^2\{(1-\alpha)m_2-(1-\alpha)^2m_1^2\}.\tag{S7}$$

Let $B$ be either applicable bound in (S5) or (S6). If $\lambda(u)>-1$, the true response is safe. If $\lambda(u)<-1-B$, the true response escapes. Between those margins the certificate makes no decision. The bound is independent of support length or waiting times. Pure deterministic delay has $V=0$ and is detected exactly by (S6). These sufficient certificates coexist with Theorem P3: matching finitely many low-frequency derivatives alone supplies no uniform, pole-span-independent optimal-dose ratio, while a quantitative response-error bound can still validate a particular model and input class.

## 20.4. The free-input benchmark and its classical Bessel representation

Here only, remove the peak and slew constraints. The admissible inputs are nonnegative compactly supported smooth functions of prescribed mass $A>0$ (the zero-mass case is immediate). Let $K$ be any bounded causal probability density. Then

$$\inf_{u\ge0,\ \int u=A}\lambda(K*u)=\lambda(AK).\tag{S8}$$

The infimum is approached by narrow smooth pulses; it need not be attained by an ordinary input. To prove the lower bound, view $K*u$ as the average of translates of $AK$ with the probability density $u/A$ and repeat S2. For the upper bound, use an approximate identity $u_\epsilon/A$. Then $K*u_\epsilon\to AK$ in $L^1$, with uniformly bounded potentials. Testing against the fixed bounded ground state of $AK$ gives the required upper limit. The opposite limit is already bounded below by (S8). A bounded $L^1$ density need not tend to zero pointwise, but the spectral ground-state argument just given uses integrability, not pointwise decay. The dynamical criterion is applied to the continuous decaying potentials $K*u$, not to an arbitrary unsmoothed $AK$. For the piecewise continuous exponential potential below, the standard a.e. ODE interpretation of Lemma S1 suffices.

The map $A\mapsto\lambda(AK)$ is continuous, strictly decreasing from zero to $-\infty$. Continuity follows from the $L^\infty$ variational bound, strict decrease by evaluating at a positive ground state, and divergence by testing a fixed function with $\int K|f|^2>0$. Consequently it has a unique value $A_K$ at which $\lambda(A_KK)=-1$, and (S8) makes $A_K$ the free-input escaping-dose infimum. For $A>A_K$, narrow smooth pulses actually escape; for $A\le A_K$ none can strictly escape. The impulsive limit is a variational benchmark, not an admissible cap/slew construction.

For the exponential response $K(t)=\tau^{-1}e^{-t/\tau}\mathbf1_{t\ge0}$,

$$D_\tau^{\mathrm{free}}=\frac{j_{2\tau-1,1}^2}{4\tau},\tag{S9}$$

where $j_{\rho,1}$ is the first strictly positive zero of $J_\rho$, with $\rho=2\tau-1>-1$. To verify this formula, on $t\ge0$ the critical bound-state equation is

$$\psi''+\left((A/\tau)e^{-t/\tau}-1\right)\psi=0.$$

Set $z=2\sqrt{A\tau}\,e^{-t/(2\tau)}$ and $\nu=2\tau$. The solution decaying at $+\infty$ is proportional to $J_\nu(z)$, since $J_\nu(z)\sim(z/2)^\nu/\Gamma(\nu+1)$ gives $e^{-t}$. At $t=0$ it must match the left solution proportional to $e^t$. This gives

$$zJ_\nu'(z)+\nu J_\nu(z)=zJ_{\nu-1}(z)=0.\tag{S10}$$

For the first positive root $z=j_{\nu-1,1}$, $J_\nu$ is still positive. A direct argument covering also $0<\nu<1$ uses

$$\frac{d}{dz}[z^\nu J_\nu(z)]=z^\nu J_{\nu-1}(z).$$

The function in brackets starts from zero, is positive and increasing sufficiently near zero, and returns to zero at the first zero of $J_\nu$. Its first stationary point therefore precedes that zero. Thus matching at the first root produces an everywhere positive $L^2$ solution, which is the ground state, and uniqueness of $A_K$ yields (S9). This reasoning does not incorrectly apply a positive-order interlacing statement to the negative order $2\tau-1$ when $\tau<1/2$.

The exponential-response quadratic integrate-and-fire model and its Riccati-to-Bessel solution are established in Tonnelier, Belmabrouk and Martinez (2007), equations (9)–(10) and Appendix 5.1 [N1]. The Bessel representation is retained as a checked benchmark and credited accordingly. The resource optimization over arbitrary positive inputs in (S8), its precise relation to the constrained problem, and the phase/crossover theorems require separate arguments. No claim of first discovery of the filtered model or Bessel equation is made.

As finite numerical checks, the threshold in (S9) is approximately $2.19401681668$ at $\tau=0.1$, $3.67049266053$ at $\tau=1$, and $14.8087598683$ at $\tau=10$. The independent diagnostics also integrate the Riccati equation backward to check the same threshold without evaluating the Bessel matching equation. Floating-point agreement is supporting evidence, not a substitute for the proof or a Lean kernel certificate.

# 21. Contribution relative to the closest sources

The comparison concerns exact statements, admissible controls, events and costs. It is not based on the number of displayed theorems. Exponential-input quadratic integrate-and-fire equations and their Bessel integration appear in Tonnelier, Belmabrouk and Martinez [N1], equations (9)–(10) and Appendix 5.1. Classical strength-duration charging laws already contain the logarithmic coefficient used in the slow branch [N2]. Airy reduction and the cube-root/two-thirds saddle-node scales are established in [R4,N4]. Neither the filtered model nor these special functions or exponents is claimed as a discovery here. The added obligation is to prove a lower bound for every constrained input history and match it with an admissible upper construction. The dose-clock identity (MP14) supplies that missing all-history step in the critical window.

Theorem P3 concerns a different distinction. Moment-matching model families, prescribed spectra and positive realizations are established model-reduction subjects; Astolfi [N13], Sections II-C.2 and II-C.7, is a direct antecedent. Data-driven matching with prescribed eigenvalues is also developed in [N14], Section 2.5; its full text was obtained during the final source check, after the initial abstract-level review. Section 3.4 also discusses the limited transient fidelity of a moment-matched nonlinear reduced model. Our finite Lagrange construction is elementary and is not presented as a new model-reduction paradigm. Its proved consequence is an arbitrarily large ratio of nonlinear all-waveform escaping resources despite the listed calibration agreements. Positive frequency-limited norm-error reduction [N15] has stronger error information than finite Taylor matching and is not invalidated by this counterexample. Proposition S3 provides compatible positive certificates.

Ritchie et al. [R1,N9], a formally published Nature Review, is the retained discipline-level technical comparator. Its accepted manuscript, PDF page 8 counting the institutional cover, lines 218–223, explicitly identifies the need to extend the predominantly single-time-scale examples to multivariable, multiple-time-scale models. That is a published open direction, not an assertion that those authors posed our exact peak/slew/dose problem. The new results answer a precise subquestion: even with exact static calibration, when does input-response spreading change the optimal pulse resource, what response information determines the leading answer, and which calibration data fail to determine it? They do not establish observational parameter relevance or a new destination basin for this added response family. The inherited complete Cessi result remains limited to Sections 11–13.

The 2026 nonautonomous saddle-node control preprint [R8,N6] has been read in its original 40-page form; its compensating-control objective, admissible forcing and cost differ from ours. The QSSA transition study [N7] is another reason not to claim the general phenomenon of approximation error near a transition as new. The finite source search found no identical theorem with the present full control class, dose clock and critical crossover. This is bounded-search evidence, not a proof of worldwide novelty. `the source citations below` records the corresponding source versions, original-text locations and access limits. The initially limited access to [N14] was resolved during the final check; its earlier abstract-level review remains in the source history. No claim of an exhaustive exclusion of all related work follows.

## 21.1 The remaining scientific boundary

Theorems P1–P3 are a closed mathematical response to the prior static-recalibration objection: the disagreement is caused by a positive dynamical response, with the fold location and equilibrium drift coefficients exactly fixed. They extend to any number of positive stable modes and, in the pure-memory theorem, to general positive kernels. Their application to a physical system requires a justified response model and quantitative calibration error bounds.

Within the positive-memory results of Sections 14–20, the exact constrained optimizer at finite memory, the sharp constant of the exponential slow-branch correction, and a transfer of those regimes to a concrete multidimensional global-basin model remain unresolved. Signed and feedback response are addressed separately in Sections 23–25; the climate–forest basin certificate in Sections 26–29 has its own stated assumptions. The current arguments give no uniform joint limit as the shortest matched lifetime vanishes simultaneously with increasing memory. For a single fixed pole set, the finite span bounds the limiting critical resource ratio. These restrictions are part of the result, not omitted qualifiers.

# 22. Reproducibility and illustration

The complete claims rest on the written proofs. The development programs serve three narrower purposes: to catch algebraic mistakes in finite instances, to check independent implementations of the special-function first roots, and to visualize already proved limiting formulas. They do not search an infinite input class or certify the full theorem computationally.

The coauthor's frontier checker records 45 exact symbolic assertions, 60 high-precision finite inequalities and five mixture-quantile examples. The phase checker records 89 exact symbolic assertions at orders zero through five, 241 crossover samples and 361 ratio samples. Thirteen first roots are cross-checked with an 80-digit Airy calculation and an independently formulated initial-value ODE. Separate non-author diagnostics use backward Riccati integration for the exponential threshold, dose-clock ODE crossings, and finite spectral comparisons. These finite floating-point discrepancies are observed consistency measures, not interval-certified error bounds. The Cessi rational certificates are included under `legacy/cessi/`; the positive-memory diagnostics are included under `legacy/positive_memory/`.

The numerical examples below illustrate the proved limiting formulas. They are not numerical solutions of the finite-memory all-waveform optimization problem.

At $\varepsilon=10^{-6}$, the explicit three-mode pair has the same gain, the same mean lifetime $3/2$, and the same three lifetimes $(10^{-6},1,2)$ within the pair. Equations (MP26)–(MP27) give a limiting critical-dose ratio of about $55.03$. This illustrates a quantified response-identification ambiguity; it is not an estimate for an empirical climate system. The general theorem covers every fixed finite calibration order, with its own $m+2$-mode pair.

Reproduction commands and package requirements appear in `REPRODUCTION.md` and the checked output JSON files. Exact rational assertions, high-precision diagnostics and written analytic proofs are distinguished throughout.


# 23. Signed response and permanent basin change

## 23.1. Scope and relation to the inherited manuscript

The inherited positive-kernel concentration result (F-B) and spectral ordering
(S2) do not cover signed kernels. Extending the bathtub inequality to the
positive part is straightforward and should not by itself be described as a
major new technique. The more consequential result below is a permanent
change between two actual attractors under arbitrarily small external input,
despite exact agreement of equilibrium curves, full equilibrium eigenvalue
spectra, and any prescribed finite number of low-frequency response
derivatives. The hidden poles are fixed across the counterexample family.

The models remain linear feed-forward hidden response systems coupled to a
nonlinear scalar state. They are not general nonlinear feedback systems,
passive systems, climate-calibrated ocean models, or stochastic switching
models. The unbounded family uses unbounded signed output gains; the theorem
does not conceal that resource. It proves that the stated finite calibration
data do not control that missing resource.

## 23.2. Bistable setting and exact dynamical event

Let `f` be continuously differentiable on the real line and have exactly
three zeros `a < b < c`, with `f'(a)<0`, `f'(b)>0`, and `f'(c)<0`. Assume

$$
f>0\text{ on }(-\infty,a),\quad f<0\text{ on }(a,b),\quad
f>0\text{ on }(b,c),\quad f<0\text{ on }(c,\infty),
$$

and

$$
\lim_{x\to-\infty}f(x)=+\infty,\qquad
\lim_{x\to+\infty}f(x)=-\infty.
$$

These hypotheses ensure a globally confining scalar bistable system under
every bounded forcing. Define the directional static barriers

$$
h_+=-\min_{[a,b]}f>0,\qquad h_-=\max_{[b,c]}f>0.
\tag{B1}
$$

Consider

$$
\dot x=f(x)+v(t),\qquad x=a\text{ before the input begins},
\qquad v=K_\tau*u,
\quad K_\tau(t)=\tau^{-1}k(t/\tau),
\tag{B2}
$$

where `k` is real, causal, integrable, and has unit integral; `u` is
nonnegative, compactly supported, globally `R`-Lipschitz, and at most `M`.
No positivity of `k` is assumed. Put

$$
P=\int k_+,
\qquad N=\int k_-,
\qquad P-N=1.
\tag{B3}
$$

Convolution gives a bounded continuous response, zero before a finite time
and tending to zero at positive infinity. For example, continuity follows
from uniform continuity of the compactly supported input and `k in L1`;
decay follows by truncating the kernel tail. The response satisfies

$$
-MN\le v(t)\le MP.
\tag{B4}
$$

All solutions are global: choose `L < a` and `U>c` with
`f(L)>MN` and `f(U)<-MP`; the interval `[L,U]` is forward invariant.

The target event is **permanent switching**:

$$
\lim_{t\to\infty}x(t)=c.
\tag{B5}
$$

This is stronger than crossing a local fold section or observing finite-time
Riccati divergence. In particular, a negative response tail must be handled.

## 23.3. Two elementary invariant-barrier facts

### Lemma B1: global safe barrier

If `v(t) <= h_+` for every `t`, then the solution stays below some fixed
`p in (a,b)` and tends to `a`.

**Proof.** Choose `p` attaining the minimum of `f` on `[a,b]`, so
`f(p)=-h_+`. It lies strictly between `a` and `b`. At this section the vector
field is `f(p)+v <= 0`; scalar comparison makes `(-infinity,p]` invariant.
The solution starts at `a < p`. The bounds from Section 23.2 provide a lower
invariant section `L`. For any sufficiently small `eta>0`, the signs of `f`
on the compact sets `[L,a-eta]` and `[a+eta,p]`, together with `v(t)->0`,
eventually point strictly toward `[a-eta,a+eta]`. The solution enters that
interval in finite time and cannot leave it after the response is sufficiently
small. Let `eta` decrease to zero. This proves convergence to `a`. QED.

### Lemma B2: permanent-switch certificate

Suppose that for all time `v(t) >= -B` with `0 <= B < h_-`, and on an interval
`I` the response satisfies `v(t) >= h_+ + eta` with `eta>0`. Choose
`q in (b,c)` satisfying `f(q)>B`, and `L < a` satisfying `f(L)>B`.
If the length of `I` is greater than `(q-L)/eta`, then permanent switching
occurs.

**Proof.** The lower section `L` is invariant for every time. On `[L,q]`,
`f >= -h_+` because `f` is positive to the left of `a` and on `(b,c)`.
During `I`, the state therefore moves right at speed at least `eta` until it
crosses `q`; it must cross before `I` ends. At all later times the vector
field at `q` is at least `f(q)-B>0`, so it cannot cross back. An upper
invariant section follows from dissipativity and bounded response. On the
resulting invariant compact interval to the right of `b`, the sole zero of
`f` is `c`. The same eventual inward-direction argument as in Lemma B1 gives
`x(t)->c`. QED.

No claim about all exit paths in a higher-dimensional basin is made.

## 23.4. Exact large-memory permanent-switch resource

Define the positive concentration function

$$
H_+(\ell)=\sup_{|E|\le\ell}\int_E k_+
=\int_0^\ell(k_+)^*(s)\,ds.
\tag{B6}
$$

For integrable `k_+`, this is continuous and strictly increasing until its
total mass `P` is reached. Fractional selectors `0<=w<=1` with `int w<=ell`
give the same supremum. A direct proof uses the layer-cake formula:
`int k_+ w = int_0^infty int_{k_+>r} w dr`, whose inner integral is at most
`min(ell, |{k_+>r}|)`; threshold selectors attain or approximate the resulting
integral. This also covers unbounded densities; no `L-infinity` assumption on
the kernel is needed.

For `MP>h_+`, let `ell=ell_k(M,h_+)` be the unique finite positive solution of

$$
H_+(\ell)=h_+/M.
\tag{B7}
$$

Let `D_tau^{perm}(M,R)` be the infimum of the full dose of permanently
switching admissible inputs, with value `+infinity` if none exists.

### Theorem B3

1. If `MP<=h_+`, every admissible input returns to `a`, for every `tau>0`.
2. If `MP>h_+`, every permanently switching input has dose strictly greater
   than `M tau ell`; hence `D_tau^{perm} >= M tau ell`.
3. If in addition `MN < h_-`, then

$$
\boxed{\lim_{\tau\to\infty}
\frac{D_\tau^{\rm perm}(M,R)}{\tau}=M\ell_k(M,h_+).}
\tag{B8}
$$

All parameters `f,k,M,R` are fixed before `tau` grows.

**Proof of 1 and 2.** Part 1 is (B4) and Lemma B1. For an input of dose `A`,
the selector `w_t(r)=u(t-tau r)/M` obeys `0<=w_t<=1` and
`int w_t=A/(M tau)`. Consequently

$$
v(t)\le\int k_+(r)u(t-\tau r)\,dr
\le M H_+\!\left(\frac{A}{M\tau}\right).
\tag{B9}
$$

If `A<=M tau ell`, the right side is at most `h_+`, so return follows by
Lemma B1. This proves the strict inequality for every successful input and
the non-strict infimum lower bound.

**Proof of 3.** Fix any `rho>0`. Choose `ell'>ell` so close that
`M ell' < M ell+rho/2` and `M H_+(ell')>h_+`. A bounded measurable selector
supported where `k>0` can be chosen with measure at most `ell'` and actual
signed-kernel integral strictly greater than `h_+/M`. Approximate its
indicator by a smooth compactly supported selector `q`, with `0<=q<=M`, so
that

$$
\int q\lt M\ell+\rho,
\qquad \int k(r)q(r)\,dr>h_+.
\tag{B10}
$$

Here the approximation must be in both Lebesgue measure and `|k|dr`;
approximating only in `k_+dr` would not control leakage onto the negative
part. Truncation followed by bounded approximation and smoothing supplies
the required simultaneous approximation, since `k in L1`.

Put `w(s)=q(-s)`. The continuous response `V=k*w` has
`V(0)>h_+`, so on a fixed nonempty interval it is at least `h_+ + eta` for
some `eta>0`. With `u_tau(t)=w(t/tau)`, the response is `V(t/tau)`; the
positive interval has length proportional to `tau`. For large `tau`, the
input satisfies the original fixed slew cap and its dose is
`tau int w < tau(M ell+rho)`. The all-time negative bound is `v>=-MN`.
Because `MN < h_-`, Lemma B2 applies once `tau` is large enough. Thus
`limsup D_tau^{perm}/tau<=M ell+rho`; let `rho` tend to zero and combine with
the lower bound. QED.

### Corollary B4: genuine false safety under a substatic peak

If

$$
\frac{h_+}{P}\lt M\le h_+,
\qquad MN\lt h_-,
\tag{B11}
$$

the instantaneous equation `x'=f(x)+u` returns to `a` for every input
obeying the peak cap, irrespective of dose or duration. Nevertheless, for
all sufficiently large memory scales there is an input obeying the same
peak and fixed slew caps for which the signed-response model permanently
switches to `c`. No temporary excursion is substituted for the target event.

For the symmetric cubic `f(x)=x-x^3`, one has
`h_+=h_-=2/(3sqrt(3))`. For every `N>0` there is a nonempty peak interval
between `h_+/(1+N)` and `min(h_+,h_+/N)` on which (B11) holds (use strict
upper inequalities if desired). Hence every genuine negative response mass
permits this kind of false safety at a suitable substatic peak and large
memory. This contrasts with the inherited positive-response safety inclusion.

The condition `MN < h_-` is sufficient for permanence and is not claimed
necessary. Outside it, the positive concentration law still bounds any
forward crossing from below, but the proof does not prevent a later reversal.

## 23.5. Any finite low-frequency calibration fails to control permanence

The following theorem is at a **fixed** time scale and a **fixed** collection
of stable poles. It does not take a hidden joint limit in pole span while
claiming fixed calibration.

### Theorem B5

Fix a bistable `f` satisfying Section 23.2 and an integer `m>=0`. There exist:

- a fixed set of `m+2` distinct negative real poles;
- a positive unit-mass exponential-mixture kernel `k_0` using all those poles;
- real causal exponentially decaying unit-gain kernels `k_C`, using exactly
  the same poles for every sufficiently large `C`;
- a fixed nonnegative compact Lipschitz function `w` and a constant `K>0`;

such that the inputs `u_C=K w/C` satisfy all of the following:

1. Their peak, slew, and full dose tend to zero as `C->infinity`.
2. The instantaneous and positive-response `k_0` models return to `a` for all
   sufficiently large `C`.
3. The `k_C` model permanently switches from `a` to `c` for all sufficiently
   large `C`.
4. The transfer functions satisfy

$$
\widehat k_C^{(j)}(0)=\widehat k_0^{(j)}(0),
\qquad 0\le j\le m.
\tag{B12}
$$

5. Every constant-input equilibrium curve and every eigenvalue of the full
   equilibrium linearization agree between all models. In a diagonal
   filter realization these eigenvalues are the fixed stable filter poles
   together with `f'(x_*)`, where `f(x_*)+U=0`.

**Proof.** Choose `m+1` distinct positive numbers `lambda_j`. For a small
positive number `epsilon`, define

$$
H_\epsilon(s)=\frac{s^{m+1}}
{(s+1)\prod_{j=1}^{m+1}(s+\epsilon\lambda_j)}.
\tag{B13}
$$

Take `epsilon lambda_max<=1/2`. Its real inverse Laplace transform is

$$
h_\epsilon(t)=
B_\epsilon e^{-t}+
\sum_{j=1}^{m+1}r_j(\epsilon)e^{-\epsilon\lambda_jt},
\qquad t\ge0,
\tag{B14}
$$

where

$$
B_\epsilon=\prod_j(1-\epsilon\lambda_j)^{-1}\ge1,
$$

$$
r_j(\epsilon)=
\epsilon\frac{(-1)^{m+1}\lambda_j^{m+1}}
{(1-\epsilon\lambda_j)\prod_{\ell\ne j}(\lambda_\ell-\lambda_j)}.
\tag{B15}
$$

Thus all slow residue amplitudes are bounded by `epsilon` times constants
depending only on the chosen `lambda_j,m`. In particular

$$
\sum_j|r_j(\epsilon)|\le C_m\epsilon,
\quad C_m=2\sum_j
\frac{\lambda_j^{m+1}}{\prod_{\ell\ne j}|\lambda_\ell-\lambda_j|}.
\tag{B16}
$$

The zero of order `m+1` in (B13) gives
`int t^j h_epsilon(t)dt=0` for `0<=j<=m`, including total mass zero.
The slow tails compensate the positive fast response; their small amplitudes
do not imply small total absolute mass or small long-time moments.

Choose `B_0=h_-/2`, a lower section `L < a` with `f(L)>B_0`, and a guard
`q in (b,c)` with `f(q)>B_0`. Set

$$
K=2(h_++B_0+1).
\tag{B17}
$$

Choose once and for all a nonnegative compact Lipschitz `w<=1` that rises
to one by time `1` and remains one over an interval long enough that, after
one additional `log 2` unit of time, a further duration greater than `q-L`
remains. It then returns to zero in a finite ramp. Write `A_w=int w`.
For the fast filter `z=e^{-t}1_{t>=0}*w`, positivity gives
`z(t)>=1-e^{-(t-1)}>=1/2` on that latter interval.

Now choose **one** sufficiently small `epsilon>0` so that

$$
K C_m\epsilon A_w\lt B_0.
\tag{B18}
$$

Keep this epsilon and the resulting pole set fixed for the rest of the
construction. Let `k_0` be any strictly positive-weight mixture of the
normalized exponentials with rates `1,epsilon lambda_1,...,epsilon lambda_{m+1}`;
its integral is one and all poles are present. Set

$$
k_C=k_0+C h_\epsilon,
\qquad u_C=K w/C.
\tag{B19}
$$

The actual response is

$$
v_C=K(h_\epsilon*w)+(K/C)(k_0*w).
\tag{B20}
$$

The last term is nonnegative. At all times, (B14)-(B18) imply
`v_C>=-B_0`. On the sufficiently long plateau interval,

$$
v_C\ge K/2-B_0=h_++1.
\tag{B21}
$$

Lemma B2 therefore gives permanent switching. Its proof is uniform for all
`C>=1`; an upper invariant section can also be chosen uniformly because
the response in (B20) is uniformly bounded for `C>=1`.

The external peak, slew and dose are respectively
`K||w||_infinity/C`, `K Lip(w)/C`, and `K A_w/C`. For large `C`, the peak is
below `h_+`, and Lemma B1 gives safety for the instantaneous model. It also
gives safety for `k_0`, since a positive unit-mass kernel cannot raise the
peak. Equation (B12) is the zero at the origin in (B13).

Every residue of `H_epsilon` at the selected simple poles is nonzero.
The residue of `K_C` at a given pole can therefore vanish for at most one
`C`. Above the finite collection of such cancellations all selected poles
are present. A minimal diagonal realization uses states
`y_j'=-a_j y_j+u` and output `sum_j d_j(C)y_j`, with
`sum_j d_j(C)/a_j=1`. For constant input `U`, the output equilibrium is
exactly `U`, hence `f(x_*)+U=0` in every model. Its Jacobian is upper block
triangular, with diagonal blocks `f'(x_*)` and `diag(-a_j)`, proving the
full equilibrium-spectrum assertion. QED.

### What this theorem establishes, and does not establish

This is an exact calibration counterexample at every prescribed finite
Taylor order, with actual permanent basin change and a fixed pole set in
each family. The stability of every hidden mode and exact static matching
do not control transient signed amplification. The poles may depend on
the requested order and on `f`; the claim is not a common pole set for all
orders at once. The output residues grow with `C`, and the class is not
positive or passive. A uniform residue/gain bound would be additional
information, not information encoded by (B12) and the pole locations.

## 23.6. A complete exact cubic certificate with three fixed poles

Take

$$
f(x)=x-x^3,\quad (a,b,c)=(-1,0,1),\quad
h_+=h_-={2\over3\sqrt3},\quad {1\over3}\lt h_+<{1\over2}.
\tag{E1}
$$

Set `epsilon=1/1024` and

$$
H(s)={s^2\over(s+1)(s+\epsilon)(s+2\epsilon)}.
\tag{E2}
$$

Its impulse response is

$$
h(t)={524288\over522753}e^{-t}
      +{1\over1023}e^{-t/1024}
      -{2\over511}e^{-t/512},\qquad t\ge0.
\tag{E3}
$$

Let

$$
k_0(t)={1\over3}
\left(e^{-t}+{1\over1024}e^{-t/1024}
                   +{1\over512}e^{-t/512}\right),
\quad k_C=k_0+C h.
\tag{E4}
$$

All kernels have the same DC gain one and first derivative
`K_C'(0)=-1537/3`, and the same three poles. Indeed `H(0)=H'(0)=0`.
For `C>=16` no pole cancels.

Use the explicit waveform

$$
w(t)=\begin{cases}
t,&0\le t\le1,\\
1,&1\le t\le5,\\
6-t,&5\le t\le6,\\
0,&\text{otherwise},
\end{cases}
\qquad u_C=4w/C.
\tag{E5}
$$

Its peak is `4/C`, slew is `4/C`, and full dose is `20/C`. For all `C>=16`
the peak is at most `1/4 < h_+`, so the instantaneous and `k_0` models return
to `-1` for every such waveform. For any prescribed positive peak, slew,
and dose budgets, sufficiently large `C` obeys all three simultaneously.

For the signed model,

$$
v_C=4(h*w)+(4/C)(k_0*w).
$$

The only negative exponential term in (E3), together with `int w=5`, gives
the all-time bound

$$
v_C(t)\ge-4\,{2\over511}\,5
=-{40\over511}>-{1\over8}.
\tag{E6}
$$

Consequently `x=-2` is a lower invariant section because `f(-2)=6`.
For `2<=t<=5`, the fast response obeys
`e^{-t}*w>=1-e^{-1}>1/2`. The fast residue is greater than one and the
remaining nonnegative terms can be discarded. Hence

$$
v_C(t)\ge 2-{40\over511}={982\over511}.
\tag{E7}
$$

For `-2<=x<=1/2`, one has `f(x)>=-h_+>-1/2`; therefore during this interval

$$
\dot x>{982\over511}-{1\over2}={1453\over1022}.
\tag{E8}
$$

If it has not already crossed `1/2`, the solution must do so by time

$$
2+{5/2\over1453/1022}=2+{2555\over1453}<5.
\tag{E9}
$$

At the section `x=1/2`, the drift is `3/8`. In view of (E6), the total
derivative there is always positive, even throughout the entire negative
tail. Thus it can never cross back below `1/2`.

For completeness an explicit upper bound is available. Discarding the
negative term in (E3), use `w<=1` and the positive kernels' masses to obtain
for `C>=16`

$$
v_C(t)\le
4\,{524288\over522753}+4\,{1024\over1023}+{1\over4}
={16895\over2044}<9.
\tag{E10}
$$

At `x=3`, `f(3)=-24`, so `3` is an upper invariant section. The solution
is global in `[-2,3]`, eventually stays in `[1/2,3]`, and `v_C(t)->0`
because the finite input is filtered by decaying exponentials. The unique
zero of `f` in that latter interval is `1`. The inward-direction argument
therefore proves

$$
\boxed{x_C(t)\longrightarrow+1.}
\tag{E11}
$$

All displayed rational identities and inequalities except the elementary
`e>2` and `1/3<2/(3sqrt3)<1/2` are checked in
`reproduction/verify_signed_memory.py`. The latter inequalities follow by positive
squaring. No numerical integration is used to certify the basin outcome.

## 23.7. Useful robust transfer statement

Suppose a validated hidden-state model gives a response
`v_true=K_tau*u+e[u]`, with a **uniform-in-history and duration** bound
`||e[u]||_infinity<=delta`, and suppose this error tends to zero after an
input ends (or, more generally, the actual response tends to zero).
The safe concentration certificate becomes

$$
M H_+\!\left({A\over M\tau}\right)+\delta\le h_+.
\tag{R1}
$$

For a particular constructed input, permanence follows if its positive
plateau remains above `h_+` by a positive margin after subtracting `delta`,
and `MN+delta < h_-`. This is an immediate application of the invariant
sections and requires no replacement of local escape by permanent
transition. It is a certificate conditional on an independently established
error bound; finite moment matching does not supply such a bound.

In the explicit example, a perturbation of size `delta=1/32` preserves the
proof: the all-time negative level is at most
`40/511+1/32<1/8`, the plateau is still above `3/2`, and the crossing bound
remains shorter than the three-unit plateau. To conclude the exact limit
`+1`, the perturbation must itself vanish asymptotically; a permanent
nonzero error permits a nearby invariant neighborhood instead.

# 24. Finite-time safety under a signed-response mass budget

## 24.1. Response class and input conventions

For `M,R>0`, let `U(M,R)` consist of nonnegative compactly supported functions
on the real line with maximum at most `M` and global Lipschitz constant at
most `R`. Write `A=int u` for the **full prescribed input dose**, including
any trailing ramp or subsequent pulse. Time translation is immaterial, and
an input can always be translated to start at zero.

Let `mu` be a real finite signed Borel measure supported in `[0,infinity)`,
with total mass one. Its Jordan decomposition is

$$
\mu=\mu^+-\mu^-,\qquad
P=\mu^+(\mathbb R),\quad N=\mu^-(\mathbb R)=P-1.
\tag{FJ1}
$$

Necessarily `P>=1`. When the corresponding mass is nonzero write
`nu_+=mu^+/P` and `nu_-=mu^-/N`; both are probability measures. The filtered
response is

$$
v=\mu*u=P\nu_+*u-N\nu_-*u.
\tag{FJ2}
$$

If `N=0`, omit the last term rather than introducing a fictitious probability
measure. The nonnegative envelope

$$
w=P\nu_+*u
\tag{FJ3}
$$

satisfies `v<=w`, `0<=w<=PM`, `Lip(w)<=PR`, and `int w=PA`.

Both `v,w` are bounded and continuous, have finite absolute integral,
vanish before a finite time, and tend to zero at positive infinity. For
example, the absolute integral is at most `(P+N)A`; the uniform Lipschitz
bound of `v` is `(P+N)R`. For decay, if `u` is supported in `[0,L]`, its
value at time `t` is bounded by `M` times the total variation mass of `mu`
in `[t-L,t]`, which tends to zero. No finite first moment or finite response
duration is required.

The sharpness class used later is smaller:

$$
\mathcal K_P=\{k\in C_c^\infty(\mathbb R):
\operatorname{supp}k\subset[0,\infty),\quad
\int k=1,\quad\int k_+=P,\quad\int k_-=P-1\}.
\tag{FJ4}
$$

All lower bounds hold for the full measure class. The sharp constructions
already lie in the smooth compact density class (FJ4).

## 24.2. The exact signed-potential escape criterion

Let `v` be any real bounded continuous integrable function, zero before a
finite time and tending to zero at positive infinity. Nonnegativity is
**not** assumed. Define

$$
\lambda(v)=\inf_{\|\phi\|_2=1,\ \phi\in H^1(\mathbb R)}
\int_{\mathbb R}(|\phi'|^2-v|\phi|^2).
\tag{SC1}
$$

Consider the maximal solution

$$
x'=x^2-1+v(t),\qquad x=-1\text{ before }v\text{ begins}.
\tag{SC2}
$$

### Theorem SC: signed tail-compatible trichotomy

The following alternatives are exact:

$$
\begin{array}{c|c}
\lambda(v)>-1&x\text{ is global and }x(t)\to-1,\\
\lambda(v)=-1&x\text{ is global and }x(t)\to+1,\\
\lambda(v)<-1&x\to+\infty\text{ in finite time}.
\end{array}
\tag{SC3}
$$

The middle alternative describes the unstable limiting state, not a finite
time equality after the input ends. The filter response may have an
infinite tail and may change sign.

### Proof, part A: zero crossing and negative quadratic form

Let `psi` be the global solution of

$$
\psi''=(1-v)\psi,
\qquad \psi(t)=e^t\text{ to the left of the response}.
\tag{SC4}
$$

An irrelevant positive multiplier fixes the left normalization. On every
interval on which `psi>0`, the Riccati substitution `x=-psi'/psi` solves
(SC2). If `psi` has a first zero `t_0`, it is simple and has negative
derivative: a zero with zero derivative would give the identically zero
solution by uniqueness of the linear initial-value problem. Its sign before
the first zero then determines the derivative sign. Consequently
`x(t)~1/(t_0-t)` as `t` increases to `t_0`, giving positive finite-time
escape. There is no other finite-time singularity before that zero.

If `psi` is positive everywhere, then for every smooth compactly supported
test function

$$
\int(|\phi'|^2+(1-v)|\phi|^2)
=\int\psi^2\left|\left({\phi\over\psi}\right)'\right|^2\ge0.
\tag{SC5}
$$

Boundedness of `v` extends the inequality by density to `H1`, and gives
`lambda(v)>=-1`. Neither the identity nor this extension requires a sign
condition on `v`.

Conversely suppose a first zero occurs at `t_0`, and set `g=psi` on
`(-infinity,t_0]` and `g=0` to its right. Then `g in H1`: its left tail is
exponentially decaying and the remaining interval is compact. Integration
by parts in (SC4) gives

$$
\mathfrak a_v[g]:=\int(|g'|^2+(1-v)g^2)=0.
$$

For a real smooth compactly supported `h` with `h(t_0)>0`, the corresponding
bilinear form obeys

$$
\mathfrak a_v(g,h)=\psi'(t_0)h(t_0)<0.
\tag{SC6}
$$

Thus `a_v[g+eta h]<0` for every sufficiently small positive `eta`, proving
`lambda(v)<-1`. This proves, without any positivity assumption on `v`,
the equivalence between strict finite-time escape and `lambda(v)<-1`.

### Proof, part B: bounded global solutions have only two possible limits

Write `V=||v_-||_infinity` and `L=sqrt(1+V)`. The constant `-L` is a lower
barrier, since the vector field there is `V+v>=0`, and the initial state is
`-1>=-L`. A solution which ever exceeds `L` must escape by comparison with
`z'=z^2-L^2`; hence a global solution is bounded on both sides.

For every `delta in (0,1/2)`, take time sufficiently large that `|v|` is
smaller than half the relevant positive margins below. A global solution
cannot reach `1+delta` thereafter: at that boundary the vector field points
strictly right and comparison with `z'=z^2-1-epsilon` would force finite
escape. Below `-1-delta` the vector field is uniformly positive, so the
state enters and subsequently stays above that boundary. Therefore every
global solution has

$$
-1\le\liminf x\le\limsup x\le1.
\tag{SC7}
$$

On the strip `[-1+delta,1-delta]`, its derivative is eventually bounded
above by a fixed negative number, because

$$
x^2-1\le-\delta(2-\delta).
\tag{SC8}
$$

If the limit inferior is less than one, choose a `delta_0>0` such that the
solution enters below `1-delta_0` after these bounds have become valid.
It cannot recross that boundary upward, traverses the strip downward, and
thereafter remains below `-1+delta_0`. Applying the same argument with
arbitrarily small positive `delta` gives convergence to `-1`. If the limit
inferior is not less than one, (SC7) gives convergence to `+1`. This step
replaces the invalid signed-forcing assertion `x>=-1` used for positive
responses in the inherited lemma.

### Proof, part C: the limiting state is determined by the spectral value

If a global solution tends to `+1`, (SC4) and `psi'=-x psi` show exponential
decay of `psi` and `psi'` at positive infinity. They also decay at negative
infinity by the left normalization. Thus `psi` is a positive `H1` and `L2`
eigenfunction at eigenvalue `-1`. Identity (SC5) then gives
`lambda(v)=-1`. In particular, when `lambda(v)>-1`, the sole possible global
limit is `-1`.

For the reverse equality implication, if `lambda(v)=-1`, the infimum is
attained by a positive ground state. Here is a direct justification valid
for a signed potential. A normalized minimizing sequence is bounded in
`H1` because `v` is bounded. Along a subsequence it converges weakly in
`H1` and uniformly on each bounded interval. The potential integrals
converge: on bounded intervals use uniform convergence; on the complement
use the uniform one-dimensional `H1` supremum bound and the small tail
integral of `|v|`. The negative infimum makes the weak limit nonzero. If
its squared `L2` norm were `m<1`, renormalizing its form value, which is at
most `lambda(v)<0`, would produce a value at most `lambda(v)/m < lambda(v)`,
a contradiction. Thus it is a normalized minimizer. Replacing it by its
absolute value preserves the form. The Euler–Lagrange equation and linear
ODE uniqueness make this nonnegative minimizer strictly positive.

On the far left, the `L2` solution of `phi''=phi` is a positive multiple
of `e^t`; uniqueness therefore makes this ground state a multiple of
`psi` everywhere. The Riccati solution is global. Its alternative limit
`-1` would make `psi` grow exponentially at positive infinity and contradict
square integrability. It must tend to `+1`. This completes the proof. QED.

## 24.3. The finite-time Jordan-mass certificate for the fold

### Lemma JC: spectral Jordan comparison

For every response measure in Section 24.1 and every nonnegative compact
input,

$$
\boxed{\lambda(\mu*u)\ge\lambda(P\nu_+*u)\ge\lambda(Pu).}
\tag{JC1}
$$

**Proof.** The first inequality follows pointwise from `v<=w`. For any
normalized `phi in H1`, Fubini and the fact that `nu_+` has mass one give

$$
Q_w[\phi]
=\int\left[\int\bigl(|\phi'(t)|^2-Pu(t-s)|\phi(t)|^2\bigr)dt\right]
d\nu_+(s).
\tag{JC2}
$$

For every `s`, the bracket is at least `lambda(Pu)`, by translation
invariance of the spectral bottom. Taking the infimum proves (JC1).
The spectral concavity/translation argument is classical and is already
used for probability kernels in the inherited manuscript; it is not
presented as a newly invented variational principle. QED.

Let `g_A^{M,R}` denote the inherited symmetric triangle/trapezoid of dose
`A`, peak cap `M` and slew cap `R`. Scaling gives

$$
P g_A^{M,R}=g_{PA}^{PM,PR}.
\tag{JC3}
$$

Define

$$
T_P(M,R)=
\begin{cases}
\infty,&PM\le1,\\
A_*(PM,PR)/P,&PM>1.
\end{cases}
\tag{JC4}
$$

### Theorem JF: finite-time, all-history safety

For every fixed causal signed response with positive Jordan mass `P`,
every input in `U(M,R)` of dose `A < T_P(M,R)` returns to `-1` in the fold
equation. At `A=T_P(M,R) < infinity`, no input strictly escapes, although
criticality is allowed in the statement. If `PM<=1`, all admissible inputs
return, regardless of their finite dose.

**Proof.** The inherited worst-waveform result and (JC1) imply

$$
\lambda(\mu*u)\ge\lambda(Pu)
\ge\lambda(g_{PA}^{PM,PR}).
\tag{JC5}
$$

Below the inherited threshold the last value is greater than `-1`; at
threshold it equals `-1`. Apply Theorem SC. If `PM<=1`, the inherited
instantaneous theorem states that every finite compact input with that cap
returns, so `lambda(Pu)>-1` for each such input, and (JC1) applies again.
QED.

This guarantee has no large-memory limit, no restriction on pulse number,
and no finite response-moment assumption. It uses a true Jordan-mass
bound, which finite calibration derivatives and stable pole locations do
not provide.

If only an upper bound `P<=P_bar` is known, use `P_bar` in the certificate.
Indeed `v<=P nu_+*u<=P_bar nu_+*u` and the same proof applies. Sharpness
below concerns an exact value of `P`.

## 24.4. Sharpness over the unknown-response class

### Theorem JM: exact smooth-kernel minimax frontier

For fixed `P>=1` and `M,R>0`,

$$
\inf_{k\in\mathcal K_P}\;
\inf_{\substack{u\in\mathcal U(M,R)\\
\text{fold strictly escapes under }k*u}}
\int u
=T_P(M,R).
\tag{JM1}
$$

An empty infimum is infinity. If `T_P` is finite, for **every exact dose**
`A>T_P` there is a smooth causal compact signed kernel with the required
Jordan masses and an admissible input of that dose which escapes.

**Proof.** Theorem JF gives the lower bound. Suppose `PM>1` and fix `A>T_P`.
Take `u=g_A^{M,R}`, translated to start at zero. The input `Pu` has spectral
bottom strictly below `-1`. Let `rho_epsilon` be a nonnegative smooth
probability density supported in `(0,epsilon)`. Uniform continuity with the
known slew gives

$$
\|P\rho_\epsilon*u-Pu\|_\infty\le PR\epsilon.
\tag{JM2}
$$

For bounded potentials the variational principle gives
`|lambda(v)-lambda(z)|<=||v-z||_infinity`. Hence for sufficiently small
epsilon the positive response `P rho_epsilon*u` still has spectral bottom
below `-1`, and by Theorem SC escapes at some finite time `t_e`.

If `N=P-1>0`, choose `T>max(epsilon,t_e)` and put

$$
k(t)=P\rho_\epsilon(t)-N\rho_\epsilon(t-T).
\tag{JM3}
$$

The two supports are disjoint, so its Jordan masses are exactly `P,N` and
its total mass is one. Causality and the translated input imply that the
negative convolution is zero before time `T`. The actual signed trajectory
therefore agrees with the positive-response trajectory up to its escape.
The kernel is in `K_P`. If `P=1`, retain only the positive term. The input
has exactly the selected dose and the original peak and slew. This proves
the upper bound and the stronger exact-dose assertion. QED.

The outer infimum allows the response kernel to depend on `A`. It does not
say that one fixed response kernel simultaneously attains this frontier
for all doses. No bound is imposed on response delay, support length, or
kernel height beyond the fixed Jordan masses. Adding such information
can improve the guaranteed threshold. In the fold model the target is
finite-time escape; the delayed negative term is not used to claim a
permanent transition in a bounded physical system.

## 24.5. The corresponding finite-R theorem for actual bistable basins

Use the continuously differentiable, globally confining bistable drift of
Section 23.2, with exactly three zeros `a < b < c`, the stated
sign pattern, and directional barriers `h_+,h_-`. All trajectories under
bounded response are global. The target event is convergence to `c`.

Define the **instantaneous bistable** threshold

$$
D_f(B,S)=\inf\left\{\int q:
q\in\mathcal U(B,S),\quad
x'=f(x)+q,\ x(-\infty)=a,\ x(t)\to c\right\}.
\tag{BF1}
$$

It is a different quantity from the inherited Riccati `A_*`. No equality
between them is asserted. For `B<=h_+`, it is infinite by the invariant
section at the minimum of `f` on `[a,b]`. For `B>h_+` and `S>0`, it is finite:
raise the input to `B` with slope at most `S`, hold it there long enough to
cross `b`, then lower it in an admissible ramp. During the plateau on
`[a,b]`, speed is at least `B-h_+>0`. A strict crossing of `b` under a
nonnegative input leads permanently to `c`, because the section `b` cannot
be crossed back and the input eventually vanishes.

### Lemma BT: trimming a noncompact positive response

Suppose a nonnegative forcing `w` is bounded by `B`, is `S`-Lipschitz, has
finite integral, vanishes before a finite time, and its bistable trajectory
is strictly above `b` at a finite time `t_*`. Then

$$
\int w>D_f(B,S).
\tag{BF2}
$$

**Proof.** Choose `T>t_*+B/S` and set

$$
\widetilde w(t)=\min\{w(t),\ S(T-t)_+\}.
\tag{BF3}
$$

The minimum of two `S`-Lipschitz functions is `S`-Lipschitz. This new
forcing is compactly supported, nonnegative, bounded by `B`, agrees with
`w` for all `t<=t_*`, and has integral at most `int w`. Its trajectory
therefore crosses `b` and converges to `c`. Continuous dependence on
forcing on the finite time interval through `t_*` implies that
`(1-eta) tilde w` still crosses `b` for all sufficiently small positive
eta: the original crossing is strict, so it has a positive state margin.
The scaled input respects both caps and has strictly smaller dose than
`int w`. This proves (BF2). QED.

### Theorem BS: finite-time bistable safety

For every causal signed unit-gain response with positive Jordan mass `P`
and every input of dose `A`,

$$
PA\le D_f(PM,PR)
\quad\Longrightarrow\quad
x(t)\le b\text{ for every time, and no permanent switch to }c.
\tag{BF4}
$$

If `PM<=h_+`, the stronger conclusion is return to `a` for all finite-dose
inputs.

**Proof.** The response `w=P nu_+*u` dominates the signed response pointwise.
Scalar comparison gives `x_w(t)>=x_v(t)`. The comparison does not require
monotonicity of `f`: on a common compact invariant interval, the difference
satisfies `z'=a(t)z+(w-v)` with a bounded divided difference `a(t)`, and
variation of constants gives `z>=0` from zero initial difference.

If `x_v(t_*)>b`, then `x_w(t_*)>b`. Apply Lemma BT with `B=PM`, `S=PR` and
`int w=PA` to obtain `PA>D_f(PM,PR)`, the contrapositive of (BF4).
For `PM<=h_+`, the pointwise bound `v<=PM` and the invariant-section return
lemma in the signed-response development (Section 23.3 of the cumulative manuscript) give return to `a`. QED.

The finite-dose statement (BF4) is deliberately phrased as exclusion of a
strict forward crossing and permanent basin change. It does not silently
call an approach to the unstable separator `b` a return to `a`.

### Theorem BM: sharp permanent-transition minimax at finite slew

For every `P>=1`, `M,R>0`,

$$
\boxed{
\inf_{k\in\mathcal K_P}\;
\inf_{\substack{u\in\mathcal U(M,R)\\
x_{k*u}(t)\to c}}\int u
={D_f(PM,PR)\over P}.}
\tag{BF5}
$$

When the right side is finite, every exact dose strictly above it can be
realized by an admissible input and a kernel in the same class which produce
a permanent transition. The negative response tail is fully controlled.

**Proof.** The lower bound is Theorem BS. Set `D=D_f(PM,PR) < infinity` and
fix `A>D/P`. By the definition of the infimum choose a compact input
`q in U(PM,PR)` which permanently switches the instantaneous system and
has dose `B < PA`. Put `u_0=q/P`, translated to start at zero.

Choose a guard `xi in (b,c)` with `f(xi)>0`. Since the instantaneous
trajectory tends to `c`, at a finite time `t_*` it lies strictly above
`xi`. Let `rho_epsilon` be as in Theorem JM. The positive-response forcing
`P rho_epsilon*u_0=rho_epsilon*q` converges uniformly to `q`. Continuous
dependence on the finite interval through `t_*` ensures that its trajectory
also lies strictly above `xi` at `t_*`, for epsilon small enough. Thereafter
a nonnegative forcing alone cannot push it back through `xi`, because
`f(xi)>0`.

If an exact input dose `A` is desired, append after `t_*` and after the
support of `u_0` a separate nonnegative compact Lipschitz pulse `p` of dose
`A-B/P`, maximum at most `M`, and slew at most `R`. Such a pulse exists for
every positive dose by taking a sufficiently broad low plateau with
admissible ramps. Let `u=u_0+p`; disjoint supports with zero values between
them preserve the peak and global slew caps. By causality this appended
pulse does not alter the already established crossing at `t_*`.

For `N=P-1>0`, take a nonnegative smooth compact probability density
`sigma_L` supported in `[0,L]` whose supremum is sufficiently small that

$$
N A\|\sigma_L\|_\infty<\tfrac12 f(\xi).
\tag{BF6}
$$

This is possible by dilating any fixed smooth probability bump. Choose
`T>max(t_*,epsilon)` and set

$$
k(t)=P\rho_\epsilon(t)-N\sigma_L(t-T).
\tag{BF7}
$$

The supports are disjoint, so `k in K_P`. Before time `T` the negative
response vanishes, hence the true trajectory has crossed `xi` by `t_*`.
For **all** later times, including the responses to the appended pulse,

$$
(k*u)(t)\ge-N\|\sigma_L\|_\infty\int u
> -\tfrac12 f(\xi).
\tag{BF8}
$$

The vector field at `xi` is therefore always positive. The state cannot
return through the guard. It remains bounded by dissipativity, and the
response is compactly supported and eventually zero, so it converges to
the unique equilibrium `c` in that basin. If `P=1`, omit the negative part;
the same construction is simpler. This proves permanent switching at
every dose `A>D/P` and completes the minimax equality. QED.

The breadth and delay of the negative response are available design
variables in this **unknown-response minimax** theorem. It is not a claim
that a specified negative tail with known support or amplitude will be
harmless. The explicit fixed three-pole example in Section 23.6 of the cumulative manuscript
provides a separate fixed-kernel-family permanent-transition certificate.

## 24.6. A computable one-dimensional bistable dose certificate

The finite-slew baseline `D_f` need not have a closed form. A simpler
explicit certificate follows from removing the slew constraint from the
instantaneous baseline while keeping the peak cap.

For `B>h_+`, set

$$
J_f(B)=B\int_a^b{dx\over B+f(x)}.
\tag{BI1}
$$

For `B<=h_+`, define `J_f(B)=infinity`.

### Theorem BI: exact peak-only baseline and signed-response certificate

`J_f(B)` is the infimum of the dose of nonnegative compact inputs of peak
at most `B` that permanently switch the instantaneous bistable system,
when no fixed slew cap is imposed. In particular,

$$
D_f(B,S)\ge J_f(B)
\quad(S>0),
\tag{BI2}
$$

and for every response measure of positive Jordan mass `P`,

$$
A\le {J_f(PM)\over P}
=M\int_a^b{dx\over PM+f(x)}
\tag{BI3}
$$

prevents a strict crossing of the bistable separator when `PM>h_+`.
For `PM<=h_+`, all inputs return to `a`.

**Proof.** For the instantaneous positive input `q`, the state cannot go
below `a`. Assume `B>h_+`. On `[a,b]`, define

$$
V(x)=\int_a^x{B\,ds\over B+f(s)}.
\tag{BI4}
$$

Its denominator is strictly positive. Before the first hit of `b`, the
state lies in `[a,b]` and, for almost every time,

$$
{d\over dt}V(x(t))
={B(q(t)+f(x(t)))\over B+f(x(t))}
\le q(t),
\tag{BI5}
$$

because

$$
q-{B(q+f)\over B+f}={(q-B)f\over B+f}\ge0
\tag{BI6}
$$

when `0<=q<=B` and `f<=0`. No monotonicity of the trajectory is assumed.
Integration to the first hit proves dose at least `V(b)=J_f(B)` for any
strictly switching input.

Conversely the constant input `B` reaches `b` in time
`T_B=int_a^b dx/(B+f(x))`. Holding it for an additional arbitrarily short
time and then setting it to zero produces a permanent transition with dose
arbitrarily close to `B T_B`. This rectangular control establishes the
infimum in the bounded measurable class. If continuous or smooth compact
controls are required but no fixed slew cap is imposed, approximate its
two edges with increasingly short bounded ramps. These modifications are
small in `L1`; the finite-time Gronwall estimate for additive forcing
therefore preserves a strictly supercritical crossing, and the doses
approach the same infimum. If `B<=h_+`, the static invariant section rules
out crossing at any finite dose.

The finite-slew class is a subset of the peak-only class, giving (BI2).
Combining it with Theorem BS proves (BI3). QED.

This last integral is an explicit safety certificate for every finite slew
cap, but it is **not claimed sharp at a fixed finite slew cap**. The sharp
finite-slew minimax value remains (BF5).

For the cubic `f(x)=x-x^3`, `a=-1`, `b=0`, one may use

$$
{J_f(PM)\over P}
=M\int_{-1}^{0}{dx\over PM+x-x^3},
\quad PM>{2\over3\sqrt3}.
\tag{BI7}
$$

Its denominator is positive throughout the integration interval. The
certificate is a one-dimensional rational integral in a specified drift,
not an empirically fitted climate threshold. Exact integration or certified
quadrature can be used when numerical parameter values are supplied.

# 25. True nonlinear feedback and the limits of local calibration

## 25.1. What this note adds, and what it does not

The inherited `slew-limited-fold-tipping` manuscript has duration-uniform fixed-gap reduction and positive **feed-forward** response results. The construction below has feedback from an actual hidden state. It preserves the entire static equilibrium diagram and every linear transfer function of the observed and hidden states. For any prescribed finite order, it can also preserve all local nonlinear response coefficients through that order at every stable equilibrium. Nevertheless its least dose for a permanent basin transition decreases to zero as a higher-order feedback coefficient grows.

A positive companion theorem gives an all-history safety budget when a bound on that nonlinear coefficient is known. Its power of the coefficient is sharp. This addresses a mathematical gap about genuine feedback and the missing information in calibration. It does not derive this feedback equation from CESM or establish an empirical AMOC threshold.

## 25.2. General all-history certificate under a nonlinear feedback budget

Let `p >= 2` be an integer, `a > 0`, `c,B >= 0`, and `rho > 0`. Let `mu` be any probability measure on `[0,infinity)`. A state displacement `d(t)` is initially zero for all `t <= 0`, and its hidden memory is

$$
e(t)=\int_{[0,\infty)}d(t-s)\,d\mu(s).
$$

Suppose the scalar state obeys, as long as `|d|,|e| <= rho`,

$$
\dot d=-a d+q(d)+u(t)+E(d,e),\qquad
|q(d)|\le c d^2,\qquad |E(d,e)|\le B|d-e|^p. \tag{NF1}
$$

Assume the terms are locally Lipschitz so that solutions are well posed. The input may have either sign; set

$$
A=\int_0^\infty |u(t)|\,dt<\infty.
$$

For the return statement, `u` is compactly supported (the same argument works for an integrable input with a vanishing stable-filter response).

### Theorem NF1 — duration-independent nonlinear budget

If

$$
A<\rho,\qquad cA+2^p B A^{p-1}\lt a, \tag{NF2}
$$

then the solution exists for all positive time, never leaves the stipulated local region, satisfies

$$
|d(t)|\le\int_0^t |u(s)|\,ds\le A,
\qquad |e(t)|\le A, \tag{NF3}
$$

and returns to `d=e=0` after the input ends. No restriction is imposed on support duration, pulse count, waiting intervals, or the memory mean. In particular the safety radius is uniform over arbitrarily slow stable averaging memories and over all feedbacks satisfying the displayed budget.

#### Proof of the all-history bound

Let `m(t)=sup_{0<=s<=t}|d(s)|`. For a general locally integrable input, the solution is understood in the Carathéodory sense. Both `|d|` and its running maximum `m` are locally absolutely continuous; every derivative inequality in this proof is interpreted almost everywhere, and is then integrated. For continuous inputs the corresponding upper-right Dini inequalities also hold. Positivity and unit mass of `mu` imply `|e(t)| <= m(t)`. At almost every time when `|d(t)|=m(t)`,

$$
D^+|d|\le-am+cm^2+2^pBm^p+|u|.
$$

The almost-everywhere derivative of the running maximum is zero when the current state does not create a new maximum, and is bounded by the positive part of the expression above otherwise. While `m <= A`, the first three terms have a nonpositive sum by (NF2). Therefore `m' <= |u|` almost everywhere before any possible first violation. Integrating, or using the first-contact argument with an arbitrarily small strict barrier, gives `m(t) <= integral_0^t |u|`. Since the total is strictly below both bounds in (NF2), a first departure from this region is impossible. This proves (NF3) and prevents finite-time loss of existence.

#### Proof of return

Put `b=B(2A)^(p-1)` and `a0=a-cA-b`. Since `|d-e| <= 2A`,

$$
D^+|d|\le-a_0|d|+b|e|+|u|,
\qquad a_0>b\ge0. \tag{NF4}
$$

Let `L=limsup_{t->infinity}|d(t)|`. Boundedness and the probability-kernel convolution imply `limsup |e(t)| <= L`: split the integral at a fixed lag, use the definition of the limsup on the bounded lag interval, and then let the probability in the remaining lag tail go to zero. The stable scalar variation-of-constants bound in (NF4), after the input has ended, gives `L <= (b/a0) limsup |e| <= (b/a0)L`. Since `b/a0<1`, `L=0`. Dominated convergence in the memory integral gives `e(t)->0` as well. This proves return. No exponential-in-duration error estimate is used.

#### Quantitative consequence

For fixed `a,c,p,rho`, the positive root of `c r + 2^p B r^(p-1)=a` has order `B^(-1/(p-1))` as `B->infinity`. Thus an explicit nonlinear response budget yields a guaranteed positive safety dose of this order, even if the memory scale is unknown. The constant here is sufficient, not universally optimal. The next smooth construction proves that the exponent cannot be improved over the class for every even `p`. For odd `p`, replacing its polynomial by `|x-z|^p` gives the same resource statement in the locally Lipschitz class of Theorem NF1, but has only `p-1` continuous derivatives at the diagonal.

## 25.3. A bounded two-basin family with exactly identical calibration

Choose a fixed smooth function `chi:R->[0,1]` such that

- `chi(x)=1` for `x <= 5/4`;
- `chi(x)=0` for `x >= 3/2`.

Define

$$
f(x)=\chi(x)(x^2-1)+(1-\chi(x))(2-x). \tag{NF5}
$$

Then `f=x^2-1` for `x <= 5/4`, `f=2-x` for `x >= 3/2`, and `f>0` for `1 < x<2`. For `u=0` it has precisely the three zeros `-1,1,2`; the first and last are stable, while `1` is unstable. Fix `tau>0` and an even integer `p>=2`. For each `B>=0` consider the genuine feedback system

$$
\boxed{\quad
\dot x=f(x)+u(t)+B\chi(x)(x-z)^p,
\qquad \tau\dot z=x-z.
\quad} \tag{NF6}
$$

The initial state is `(x,z)=(-1,-1)`. Let admissible controls be all nonnegative compactly supported, globally `R`-Lipschitz functions with `u<=M`, where **any** fixed `M,R>0` are allowed. Let `D_B(M,R)` be the infimum of their total dose among inputs whose trajectory ultimately converges to `(2,2)`.

The even exponent makes the nonlinear feedback nonnegative. This is an explicitly defined mathematical model family. No empirical parameter identification is claimed.

### Theorem NF2 — exact equilibrium and response identity

For every constant input `v`, all members of the family have exactly the same equilibrium set:

$$
z=x,\qquad f(x)+v=0. \tag{NF7}
$$

At every equilibrium their Jacobian and forcing vector are exactly

$$
J(x_*)=
\begin{pmatrix}f'(x_*)&0\\1/\tau&-1/\tau\end{pmatrix},
\qquad b=\begin{pmatrix}1\\0\end{pmatrix}. \tag{NF8}
$$

Thus every eigenvalue, the complete state-valued linear input response, and the linear response of every fixed linear observation of `(x,z)` are independent of `B`. At a stable equilibrium the two state transfer functions are

$$
H_x(s)=\frac1{s-f'(x_*)},
\qquad H_z(s)=\frac1{(\tau s+1)(s-f'(x_*))}. \tag{NF9}
$$

Moreover the full vector-field jets through order `p-1` at **every** equilibrium are independent of `B`. Consequently all local input-response variations of orders `1,...,p-1` at each stable equilibrium agree, on every fixed finite time interval. By choosing even `p` larger than any prescribed finite calibration order, the whole family defeats that order of local calibration.

#### Proof

The second equation at equilibrium forces `z=x`, so the feedback term vanishes identically and proves (NF7). All partial derivatives of `chi(x)(x-z)^p` of total order less than `p` vanish on the diagonal. This proves (NF8), the jet assertion, and the transfer functions. The finite-order response statement follows by differentiating the solution with respect to the perturbation amplitude: at order `j`, the variational equation depends only on vector-field derivatives of orders at most `j` and the lower-order variations. Induction gives identity through order `p-1`. This assertion concerns the actual finite-order local variations, not an equality of finite-amplitude nonlinear input-output maps.

In particular the lower equilibrium branch for `0<=v<1` is always `x=z=-sqrt(1-v)`, with the same fold at `v=1`, the same quadratic coefficient and unit static forcing gain. No `B`-dependent equilibrium, linear instability, or changed static fold explains the effect below.

### Theorem NF3 — all-history safety and a matching resource exponent

For `B>=1`, let `r_B in (0,1]` be the unique positive root

$$
r_B+B r_B^{p-1}=2. \tag{NF10}
$$

Then every admissible input with dose strictly below `r_B` returns to `(-1,-1)`, independent of pulse duration and waiting intervals. Hence

$$
D_B(M,R)\ge r_B. \tag{NF11}
$$

Set

$$
\epsilon=B^{-1/(p-1)},
\qquad C=(8+2/\tau)^{1/(p-1)}. \tag{NF12}
$$

For all sufficiently large `B` (with `M,R,tau,p` fixed), a triangular pulse of total dose `2C epsilon`, slope `R`, and peak `sqrt(2CR epsilon)` causes a permanent transition to `(2,2)`. Therefore

$$
r_B\le D_B(M,R)\le 2C B^{-1/(p-1)},\qquad
D_B(M,R)=\Theta_{p,\tau,M,R}(B^{-1/(p-1)}). \tag{NF13}
$$

The lower asymptotic constant in (NF11) satisfies `B^(1/(p-1))r_B -> 2^(1/(p-1))`. The exact optimal leading constant is not identified.

An explicit sufficient range for the upper bound is obtained by putting `T0=min{log(4/3)/2,tau/8}` and requiring

$$
B\ge\max\left\{1,
\left(\frac{2CR}{M^2}\right)^{p-1},
\left(\frac{8C}{R T_0^2}\right)^{p-1}\right\}. \tag{NF13a}
$$

This is a conservative finite certificate, not a claim that the transition needs such a large coefficient.

#### Safety proof

Write `d=x+1`, `e=z+1`. The nonnegative quadrant `d,e>=0` is invariant: at `d=0`, `d'=u+B e^p>=0`, and at `e=0`, `e'=d/tau>=0`. Before `d` reaches `9/4`,

$$
\dot d=-2d+d^2+u+B(d-e)^p,
\qquad \tau\dot e=d-e. \tag{NF14}
$$

Let `m(t)=sup_{s<=t}d(s)`. The stable filter gives `0<=e(t)<=m(t)`. At a current maximum `d=m`, `(d-e)^p<=m^p`. While `m<=r_B`,

$$
\dot d\le m[-2+m+Bm^{p-1}]+u\le u.
$$

The same running-maximum argument as before gives `m(t)<=integral_0^t u`. If the total dose `A < r_B<=1`, no first contact with `r_B` is possible. Thus `(d,e)` remains in `[0,A]^2` and (NF14) is valid globally.

After the input ends, the locally Lipschitz function `V=max(d,e)` is nonincreasing. If `d=V>e`, then `d'<=V[-2+V+BV^(p-1)]<0` for `V>0`. If `e=V>d`, then `e'<0`. At `d=e=V>0`, `d'=-2V+V^2<0`, while `e'=0`; the trajectory immediately leaves the diagonal into the region where `e>d`, so `V` subsequently decreases. A compact omega-limit set with `V` equal to a positive constant would contradict these facts. Therefore the only invariant subset with constant `V` is `(0,0)`, and `(d,e)->(0,0)`. This proves actual return, not just boundedness.

#### Injection by an admissible triangle

Take `A_B=2C epsilon` and `T_B=2sqrt(A_B/R)`, and define

$$
u_B(t)=
\begin{cases}
Rt,&0\le t\le T_B/2,\\
R(T_B-t),&T_B/2\lt t\le T_B,\\
0,&\text{otherwise}.
\end{cases} \tag{NF15}
$$

Its dose is `A_B`, its peak is `sqrt(A_B R)`, and its global Lipschitz constant is `R`. For sufficiently large `B` its peak is at most `M`, and

$$
T_B\le\min\{\tfrac12\log(4/3),\tau/8\}. \tag{NF16}
$$

If the trajectory already reaches `x=5/4` during this pulse, the permanent-transition argument below applies immediately. Otherwise (NF14) holds up to `T_B`. Since `d' >= -2d+u`,

$$
d(T_B)\ge e^{-2T_B}A_B\ge\tfrac34A_B.
$$

Also `d' >= -2d` implies `d(s)<=e^{2(T_B-s)}d(T_B)` for `s<=T_B`. Hence

$$
e(T_B)=\frac1\tau\int_0^{T_B}e^{-(T_B-s)/\tau}d(s)\,ds
\le\frac{T_B}{\tau}e^{2T_B}d(T_B)
\le\tfrac16d(T_B). \tag{NF17}
$$

With `w=d-e`, this gives `0<=e<=w` and

$$
w(T_B)\ge\tfrac56\cdot\tfrac34\cdot2C\epsilon
=\tfrac54C\epsilon>C\epsilon. \tag{NF18}
$$

#### A forward-invariant escape cone

After the pulse and until `x=5/4`, consider

$$
\mathcal C_B=\{e\ge0,\quad e\le w,\quad w\ge C\epsilon\}.
$$

Equation (NF14) yields

$$
\dot w=-2(w+e)+(w+e)^2+B w^p-w/\tau
\ge B w^p-(4+1/\tau)w.
$$

Since `B w^(p-1)>=C^(p-1)=8+2/tau`,

$$
\dot w\ge\tfrac12B w^p>0. \tag{NF19}
$$

The boundary `w=C epsilon` is inward pointing. At `e=w`,

$$
\frac d{dt}(e-w)\le(4+2/\tau)w-Bw^p<0,
$$

and at `e=0`, `e'=w/tau>0`. The cone is therefore invariant until the outgoing section is reached. If the section were never reached, (NF19) would force `w` to diverge within time at most

$$
\frac{2}{B(p-1)w(T_B)^{p-1}}
\le\frac{2}{(p-1)C^{p-1}},
$$

contradicting `d=w+e<9/4`. Thus `x=5/4` is reached in finite time.

#### Permanent basin change and global boundedness

On `[5/4,3/2]`, both `x^2-1` and `2-x` are strictly positive, so `f` has a strictly positive minimum. The forcing and the feedback are nonnegative. Consequently `x` reaches `3/2` in finite time and can never cross it downwards. For `x>=3/2` the feedback is exactly zero and `x'=2-x+u`. After the forcing has ended, `x->2`; the stable filter then gives `z->2`. All trajectories under the bounded inputs in question are globally bounded: `x>=-1`, and for `x>=max(3/2,2+M)` the drift is nonpositive; the stable filter bounds `z` by the past range of `x`.

This proves a permanent change between genuine attracting states of a bounded system. Riccati divergence is used only as a contradiction inside a stopped cone, not as the physical outcome.

## 25.4. Consequences for finite response calibration

1. If `0 < M<=1`, the `B=0` member has the universal barrier `x<=0`, so it can never change basin under any admissible input, regardless of dose. For arbitrarily large `B`, a pulse with that **same subthreshold peak cap** and fixed slew cap changes basin at a dose tending to zero.
2. The counterexample remains when the observer knows the complete static equilibrium diagram, all equilibrium linear spectra, all state-valued linear transfer functions, and any prescribed finite number of nonlinear response variations along the stable branches.
3. A known higher-order feedback bound restores a duration-independent safety budget, as Theorem NF1 states. The power `B^(-1/(p-1))` cannot be replaced by a uniformly larger power-order budget over the same smooth-feedback class, by Theorem NF3.
4. The family has no uniform high-order derivative bound as `B->infinity`. That absence is the specific missing information. The theorem does not negate a calibrated model that supplies a verified nonlinear remainder bound, or observations that actually probe finite-amplitude transverse states.
5. The construction does not show that arbitrary naturally occurring climate models have this mechanism or have arbitrarily small safe budgets. It shows what the specified calibration information cannot logically certify without such extra bounds.

## 25.5. Primary-source relation and limits

Börner and Dijkstra, *To tip or not to tip*, Earth System Dynamics 17, 1671–1686 (2026), DOI [10.5194/esd-17-1671-2026](https://doi.org/10.5194/esd-17-1671-2026), provides a direct contemporary context for distinguishing linear response of an observable from nonlinear feedback and persistent transitions. The source comparison uses the article's Sections 3–4 and Appendix B. Its damped-oscillator null model is a model of observable response, not a proven forcing kernel for a separate scalar fold. The present theorem must not identify those two objects.

The source's retrospective test also demands a nonlinear residual and a causal positive-feedback interpretation. The constructed transition would supply such a nonlinear residual; this note does **not** refute the source's test. Its claim is instead the predictive limitation of a finite-order local calibration and the exact additional type of budget that produces a safety certificate.

The scoped primary-source comparison in the cumulative manuscript includes basin stability with unchanged local stability coefficients [NR14] and the limits of finite-order response polynomials for strong driving [NR15]. The generic fact that local jets do not determine global dynamics is classical. The additional quantified claim here is the joint preservation of the entire equilibrium diagram and any prescribed finite order of local response data, together with a globally bounded two-basin realization and the matching all-history resource exponent under fixed peak/slew constraints. The source comparison is not a certification of global priority.

# 26. A certified source temperature-response model

## 26.1. Model contract, sources, and units

The upstream component is the CESM104 abrupt-CO2-doubling fit distributed with Fredriksen, Eiselt and Good [NR2]. The eight decimal values below are treated as exact constants of a mathematical response model. They are neither exact properties of the climate system nor a statistical confidence set. We use the author's released fitting function, including its parameter naming: the code's `Sosc1` and `Sosc2` labels occur in the reverse display order in the article's equation (5). The released data blob is `1f0587c94ad3b24c09dd65bbebb736e8e735296e`; the fitting notebook blob is `a6746653e4c3a6dc25b98aa33df9a6acdf9b1376`.

| Constant | Exact decimal model value | Unit |
|---|---:|---|
| $S_1$ | 1.969931798761249 | degree C |
| $S_2$ | 0.9407683762943453 | degree C |
| $A$ (`Sosc1`) | 0.08973017911898218 | degree C |
| $B$ (`Sosc2`) | 0.03164025675279136 | degree C |
| $t_1$ | 6.641318491035528 | year |
| $t_2$ | 638.9513040877425 | year |
| $t_p$ | 619.2816183261913 | year |
| $T_q$ | 409.64023896192066 | year |

Put $p=-1/t_p$, $q=2\pi/T_q$, $G_0=S_1+S_2+A+B$, and

$$
C=-2pA-(p-q^2/p)B,\qquad D=(p^2/q-q)A-2qB.
\tag{CK1}
$$

The causal normalized impulse response is

$$
K(t)=\frac{S_1t_1^{-1}e^{-t/t_1}+S_2t_2^{-1}e^{-t/t_2}
+e^{pt}(C\cos qt-D\sin qt)}{G_0}\,\mathbf1_{t\ge0}.
\tag{CK2}
$$

Every exponent has negative real part. Integrating the oscillatory part gives $A+B$, because $Cp+Dq=-(p^2+q^2)(A+B)$. Hence $\int K=1$ exactly. The forcing $u$ has units of *equilibrium-warming-equivalent degrees C*: this is the forcing coordinate whose steady-state temperature gain is one. The fitted doubling amplitude $G_0$ is not a gain per watt per square metre, and no conversion to emissions or atmospheric concentration is claimed.

The new cascade uses $T_f(t)=33+(K*u)(t)$ as the forest model's local full-cover temperature. The local-temperature response to one degree of global warming is chosen to be one degree. That affine coupling and baseline are explicit new modeling choices. Both component sources motivate their own equations; neither source empirically validates this particular cascade. The downstream equation and its unchanged published year-scale parameters appear in the next section. We do not identify the linear temperature-response system itself as a tipping element.

## 26.2. A finite, admissible, complete input

Define $u$ by linear interpolation through the following vertices and set it to zero outside their span:

| Time (years) | 0 | 20 | 1541 | 1561 | 1685 | 1705 | 2100 | 2120 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $u$ (degree C equivalent) | 0 | $169/100$ | $169/100$ | 0 | 0 | $169/100$ | $169/100$ | 0 |

Its peak, global slew and full area are exactly

$$
M=\frac{169}{100},\qquad R=\frac{169}{2000},\qquad
\int u=\frac{82641}{25}\quad\text{degree C years}.
\tag{CK3}
$$

The full cost includes both descending ramps and the final years after the transition. The construction uses 2120 years. It supplies a finite mathematical counterexample and does not represent a proposed near-term mitigation pathway.

### Theorem CK: certified response bounds and a nonzero perturbation neighborhood

For (CK2), the negative response mass satisfies

$$
N=\int_0^\infty K_-(t)\,dt<\frac{27}{200}.
\tag{CK4}
$$

For the input (CK3),

$$
\inf_{1970\le t\le2030}(K*u)(t)>
\frac{87}{50}+\frac{169}{20000}.
\tag{CK5}
$$

Consequently, for every real causal integrable kernel $\widetilde K$ with

$$
\int\widetilde K=1,\qquad
\|\widetilde K-K\|_1\le\frac1{200},
\tag{CK6}
$$

one has $\widetilde N<7/50$, $\widetilde P<57/50$, and

$$
33+(\widetilde K*u)(t)>34.74
\quad(1970\le t\le2030).
\tag{CK7}
$$

For every nonnegative input bounded by $169/100$, regardless of duration, splitting or waiting, its associated temperature is also bounded below by

$$
33-(169/100)(7/50)=\frac{163817}{5000}>32.76.
\tag{CK8}
$$

The norm neighborhood is a robustness theorem for the mathematical model. No empirical error estimate is asserted to lie in it.

### Proof and finite-certificate arithmetic

All finite inequalities are proved by the accompanying `reproduction/certify_temperature_kernel.py`. Its proof path uses integers, rational constants and outward interval endpoints at scale $10^{42}$; floating-point conversions are used only when displaying final bounds. For multiplication it encloses the minimum and maximum of the four endpoint products, dividing down and up respectively. Division inverts an interval only after excluding zero.

The value of $\pi$ is enclosed using Machin's identity
$\pi=16\arctan(1/5)-4\arctan(1/239)$ and 60 terms of each alternating series, with the next omitted term as an exact error bound. Exponentials are reduced by powers of two to arguments in $[-1/2,0]$, evaluated through degree 60 with remainder at most $2/61!$, and squared back. Sines and cosines are reduced by an integer multiple of $\pi/2$; the residual interval is explicitly checked to lie in $[-1,1]$. Their degree-61 and degree-60 Taylor polynomials have error at most $1/61!$. All rounding enlarges the intervals. These formulas give a finite, reproducible enclosure proof, not a sample-only numerical check.

For the negative mass, partition $[0,10000]$ into 2000 intervals of width 5 years. On each cell interval arithmetic bounds the *entire* kernel. A nonnegative cell contributes zero; on a nonpositive cell integrate (CK2) using its exact elementary primitive; on an undecided cell use the interval's negative lower bound times the width. Finally add the all-sign absolute tail bound

$$
\frac{S_1e^{-10000/t_1}+S_2e^{-10000/t_2}
+(|C|+|D|)e^{10000p}/(-p)}{G_0}.
\tag{CK9}
$$

The exact rational sum in the machine-readable certificate is strictly below $27/200$; its decimal display is $0.13418829260251874$. This enclosure is deliberately wider than the exploratory quadrature value $0.1307097045$. The proof uses the enclosure, not the latter decimal estimate. The 1232 positive, 695 negative and 73 undecided cells exhaust the partition.

For the waveform, let $t_j$ be the eight vertices and $a_j$ the jump in slope there. Write $Z=p+iq$. The twice-integrated causal kernel is

$$
J(t)=\frac{S_1[t+t_1(e^{-t/t_1}-1)]
+S_2[t+t_2(e^{-t/t_2}-1)]
+\Re\left((C+iD)\frac{e^{Zt}-1-Zt}{Z^2}\right)}{G_0}
\quad(t>0),\qquad J(t)=0\ (t\le0).
\tag{CK10}
$$

Thus $(K*u)(t)=\sum_j a_jJ(t-t_j)$ exactly. The code evaluates the real and imaginary parts using real interval arithmetic. Since $\|K\|_1=1+2N<32/25$, the response is globally Lipschitz with constant at most $(169/2000)(32/25)=0.10816$. Evaluate (CK10) at the 601 points $1970+j/10$, $0\le j\le600$, and subtract $0.10816/20$ from the smallest certified lower endpoint. Every point in the window lies within $1/20$ of one of these nodes, so this procedure bounds the full continuum. The resulting exact rational lower bound has decimal display $1.74981953590036$, and exceeds $87/50+169/20000=1.74845$. This proves (CK5).

Finally, $\int\widetilde K_-\le N+\|\widetilde K-K\|_1<27/200+1/200=7/50$, and the unit total mass gives $\widetilde P=1+\widetilde N<57/50$. Young's inequality gives
$\|\widetilde K*u-K*u\|_\infty\le M/200=169/20000$. It preserves the strict thermal window. The pointwise lower bound for arbitrary capped inputs is $\widetilde K*u\ge-M\widetilde N$. This proves every assertion. QED.

## 26.3. Which existing scientific conclusion is tested

Ritchie et al. [R1] prescribe temperature histories for simple tipping-element models. Munday et al. [NR10] already combine a forcing-to-temperature model, regional climate patterns and a vegetation model to study forest effects of overshoot. Bathiany et al. [NR13] already show that oscillation amplitude and frequency can alter ecological transitions. Rate-induced forest tipping and climate–ecosystem feedback are also established topics [NR11,NR12]. The mere existence of an upstream cascade, oscillations or path dependence is therefore not a new claim.

The distinct question here is whether a *DC-equivalent external forcing cap* can certify safety for every constrained history, and what response information is needed to make that certificate valid. The next theorem supplies an explicit disagreement under unchanged source parameters and a norm-controlled response neighborhood. Its actual local temperature does exceed the forest's static fold. It must not be described as forest collapse with actual local temperature everywhere below that fold. Nor does this source instance share the complete linear transfer function of its instantaneous comparator: the stronger full-transfer calibration impossibility belongs to the separate nonlinear-feedback construction.

# 27. Permanent transition in the published forest equation

## 27.1. Exact model and the new coupling assumption

The forest equation and parameter values are taken without modification from Box 1 of Ritchie, Clarke, Cox and Huntingford (2021), *Overshooting tipping point thresholds in a changing climate*, Nature 592, 517–523, DOI [10.1038/s41586-021-03263-2](https://doi.org/10.1038/s41586-021-03263-2). The [accepted manuscript](https://nora.nerc.ac.uk/id/eprint/530416/1/N530416PP.pdf), PDF page index 10, gives the equation and explains the meaning of the forest-covered temperature forcing. The main text assumes a linear relation between its local forcing parameters and global warming.

Writing the vegetation fraction as $v$, the forest-covered local temperature as $T$, and time in years, the source equation is

$$
 \dot v=f(v,T)=v h(v,T),\qquad
 h(v,T)=\left[2-\frac{(T-23-5v)^2}{50}\right](1-v)-\frac15.
 \tag{FT1}
$$

Thus $g_0=2\,\mathrm{yr}^{-1}$, $\gamma=1/5\,\mathrm{yr}^{-1}$, $\alpha=5^\circ\mathrm C$, $\beta=10^\circ\mathrm C$, and $T_{\mathrm{opt}}=28^\circ\mathrm C$. The actual local temperature entering the growth factor is $T+5(1-v)$. In particular, changing vegetation changes its own local temperature: this feedback is retained exactly in (FT1).

The new, explicitly stated serial coupling is

$$
 T(t)=T_0+(K*u)(t),\qquad
 (K*u)(t)=\int_0^t K(s)u(t-s)\,ds,\qquad T_0=33.
 \tag{FT2}
$$

Here $K$ is the causal normalized derivative of the unchanged published CESM104 fitted step response, with $\int_0^\infty K=1$. Its source and exact certificate are recorded in `reproduction/cesm104-source-parameters.json`, `reproduction/certify_temperature_kernel.py`, and `reproduction/temperature_kernel_certificate.json`. The original article DOI is [10.1029/2024GL113994](https://doi.org/10.1029/2024GL113994), and the code archive DOI is [10.5281/zenodo.16810693](https://doi.org/10.5281/zenodo.16810693).

The input $u$ is measured in equilibrium-warming-equivalent **local** temperature units. Equation (FT2) transports the shape of the fitted linear GMST response to this local forcing with a fixed linear conversion absorbed into those units. Neither cited source establishes this particular forest–CESM cascade empirically. This coupling is a stated mathematical hypothesis, not a claim that the temperature fit is already a fitted forest forcing channel. The baseline $T_0=33$ is a selected model parameter, not an inferred regional temperature.

For comparison define the DC or instantaneous model

$$
 T_{\mathrm{DC}}(t)=33+u(t)
 \tag{FT3}
$$

with exactly the same forest equation (FT1). For constant input, (FT2) and (FT3) have the same limiting temperature and hence the same full static forest equilibrium diagram.

## 27.2. Physical state space, equilibria, and exact fold

The interval $[0,1]$ is forward invariant under every bounded continuous temperature history: $f(0,T)=0$ and $f(1,T)=-1/5$. A solution starting with $v>0$ stays strictly positive at every finite time by uniqueness, or by the identity $v(t)=v(0)\exp(\int_0^t h(v(s),T(s))ds)$. Consequently, the event proved below is asymptotic convergence to the bare state after finite-time entry into a uniform attracting neighborhood. It is not finite-time arrival at $v=0$.

Set

$$
 w=1-v,\qquad a=\frac{T-28}{5}.
$$

Then

$$
 h=2w-\frac12w(a+w)^2-\frac15.
 \tag{FT4}
$$

For a positive equilibrium, $0\lt w<1$ and

$$
 w\bigl[4-(a+w)^2\bigr]=\frac25.
 \tag{FT5}
$$

On the relevant hot branch $T>28$,

$$
 h_w=2-\frac12(a+w)(a+3w),\qquad
 h_{ww}=-2a-3w<0.
 \tag{FT6}
$$

There is therefore at most one maximum of $h$ on the physical interval. At the forest fold both $h=0$ and $h_w=0$. With $b=a+w$, eliminating $a$ gives

$$
 b w^2=\frac15,\qquad b^2+2bw=4,
$$

and therefore

$$
 \boxed{100w_f^4-10w_f^3-1=0},\qquad
 \boxed{v_f=1-w_f},\qquad
 \boxed{T_f=28+\frac1{w_f^2}-5w_f}.
 \tag{FT7}
$$

The quartic has exactly one positive root. Its derivative is $10w^2(40w-3)$, it is negative at zero and decreases until $w=3/40$, and thereafter it increases strictly to infinity. Exact rational evaluation gives

$$
 0.3445276104630\lt w_f<0.3445276104631,
$$

$$
 \boxed{34.70201328\lt T_f<34.70201329}.
 \tag{FT8}
$$

For orientation only, $v_f\approx0.655472389536989$ and $T_f\approx34.7020132801900$. These decimals are not inputs to any proof.

The bare equilibrium has linearization

$$
 f_v(0,T)=h(0,T)=\frac95-\frac{(T-23)^2}{50}.
 \tag{FT9}
$$

On the hot side it is asymptotically stable precisely when

$$
 T>T_d:=23+3\sqrt{10}\approx32.4868329805.
 \tag{FT10}
$$

For every $T_d\lt T\lt T_f$, (FT4) is negative at both endpoints and positive at its interior maximum. It has exactly two roots in $0\lt w<1$. The smaller $w$, or larger $v$, is a stable forest equilibrium; the other positive equilibrium is unstable. This proves the exact hot-side bistability interval

$$
 \boxed{23+3\sqrt{10}\lt T\lt T_f}.
 \tag{FT11}
$$

There is no additional cold-side bistability interval in the physical state space. One way to check the entire diagram is to solve (FT5) as

$$
 T_\pm(w)=28-5w\pm5\sqrt{4-\frac{2}{5w}},
 \qquad \frac1{10}\le w\le1.
 \tag{FT12}
$$

The minus branch is strictly decreasing from $27.5$ to $23-3\sqrt{10}$. The plus branch increases from $27.5$ to the unique maximum (FT7), then decreases to $23+3\sqrt{10}$. Thus the cold transition at $23-3\sqrt{10}$ introduces one stable positive equilibrium while the bare equilibrium becomes unstable; it does not introduce a second attracting state. At the endpoints of (FT11), hyperbolic bistability is lost. In particular the positive fold equilibrium is semistable, not an additional asymptotically stable branch.

At the selected baseline $T_0=33$, the stable high-vegetation equilibrium $v_s$ satisfies

$$
 \frac{17}{20}\lt v_s<\frac{43}{50},
 \tag{FT13}
$$

because

$$
 h(17/20,33)=13/16000>0,\qquad
 h(43/50,33)=-2743/250000<0,
$$

and the branch classification above identifies this root as the stable one. Both models are initialized at $v(0)=v_s$, with input history zero before time zero.

## 27.3. All-history temperature inequalities

For any causal real $K\in L^1(0,\infty)$, write

$$
 P=\int_0^\infty K_+(s)ds,\qquad
 N=\int_0^\infty K_-(s)ds.
$$

If $\int K=1$, then $P=1+N$. Every input history satisfying $0\le u\le M$ obeys, at every time,

$$
 -MN\le K*u\le MP.
 \tag{FT14}
$$

This is an entire-history inequality. It is uniform over arbitrary waiting periods, arbitrarily many pulses, and arbitrary support length; it does not discard the response after the final input pulse. It also applies to noncompact bounded histories whenever only safety is claimed.

The separate temperature certificate establishes the stronger literal-source bounds

$$
 N<0.135=\frac{27}{200},
 \tag{FT15}
$$

and, for the explicit input in Section 27.6,

$$
 (K*u)(t)>1.7498195359>\frac{87}{50},
 \qquad1970\le t\le2030.
 \tag{FT16}
$$

The forest proof only needs the weaker bounds

$$
 \boxed{N\le\frac7{50},\qquad
 T(t)\ge\frac{1737}{50}=34.74
 \text{ on }[1970,2030].}
 \tag{FT17}
$$

All displayed decimal reductions of the temperature certificate are summaries. Its JSON contains the exact rational endpoints; its script uses integer outward interval arithmetic and explicit analytic remainders.

## 27.4. Direct/DC safety for every admissible history

Fix the external cap and slew cap

$$
 M=\frac{169}{100}=1.69,\qquad
 R=\frac{169}{2000}=0.0845\ {}^\circ\mathrm C\,\mathrm{yr}^{-1}.
 \tag{FT18}
$$

The static distance to the forest fold is $T_f-33>1.70201328$, so this external cap is strictly substatic:

$$
 M\lt T_f-33.
 \tag{FT19}
$$

For the DC model, $33\le T_{\rm DC}(t)\le34.69$. At the fixed barrier $b=33/50=0.66$, the local deviation $T-23-5b$ is positive throughout this temperature interval, and

$$
 \partial_T h(b,T)=-\frac{(T-23-5b)(1-b)}{25}<0.
$$

Exact substitution yields

$$
 h\left(\frac{33}{50},\frac{3469}{100}\right)
 =\frac{33343}{25000000}>0.
 \tag{FT20}
$$

Hence the vector field points upward at $v=b$ for every DC history with $0\le u\le1.69$. Starting from (FT13), the solution satisfies

$$
 \boxed{v_{\rm DC}(t)\ge0.66\quad\text{for every }t\ge0.}
 \tag{FT21}
$$

This holds for every number of pulses, every waiting time, every total dose, and every finite or infinite support length. In particular it holds for all inputs satisfying the additional finite slew cap (FT18). If the input has compact support, the final autonomous trajectory returns to $v_s$, because the invariant barrier lies above the unstable baseline equilibrium. No argument based solely on crossing or not crossing a plotted curve is being used.

## 27.5. A uniform bare-state basin that survives every negative tail

For the memory model under (FT17)–(FT18), (FT14) gives the whole-history lower bound

$$
 T(t)\ge33-\frac{169}{100}\frac7{50}
 =\frac{163817}{5000}=32.7634
 >\frac{819}{25}=32.76.
 \tag{FT22}
$$

Let $q=1/25=0.04$. For $0\le v\le q$,

$$
 T+5(1-v)-28\ge\frac{819}{25}+\frac{24}{5}-28
 =\frac{239}{25}>0.
$$

Consequently the bracketed growth coefficient in (FT1) is at most

$$
 c=2-\frac{(239/25)^2}{50}=\frac{5379}{31250}>0.
$$

Its product with $1-v\in[0,1]$ is at most $c$: if that coefficient is negative the product is nonpositive, and if it is nonnegative multiplication by $1-v$ can only decrease it. Therefore

$$
 h(v,T)\le c-\frac15=-\frac{871}{31250}
 =:-\kappa<0
 \quad(0\le v\le q).
 \tag{FT23}
$$

It follows that $[0,q]$ is forward invariant under **every** later admissible temperature history satisfying (FT22). If the trajectory enters it at time $t_1$, then

$$
 \boxed{0\lt v(t)\le\frac1{25}
 \exp\!\left[-\frac{871}{31250}(t-t_1)\right]
 \longrightarrow0.}
 \tag{FT24}
$$

This proves permanence against the complete signed tail and against any further admissible external pulses. Bare-state stability at the baseline alone would not prove this assertion; the uniform inequalities (FT22)–(FT23) are essential.

## 27.6. A finite input and a finite-time transition certificate

Let $u$ be the continuous piecewise-linear interpolant of the following knots, extended as zero before time zero and after time 2120:

| Time, years | 0 | 20 | 1541 | 1561 | 1685 | 1705 | 2100 | 2120 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Input, °C equivalent | 0 | 1.69 | 1.69 | 0 | 0 | 1.69 | 1.69 | 0 |

It satisfies

$$
 0\le u\le\frac{169}{100},\qquad
 |u'|\le\frac{169}{2000}\quad\text{a.e.},\qquad
 \int_0^\infty u(t)dt=\frac{82641}{25}=3305.64.
 \tag{FT25}
$$

The temperature-kernel certificate proves (FT17) for this fixed waveform. No source parameter is changed to obtain that certificate.

For $T\ge T_h:=1737/50$ and $0\le v\le1$, $T-23-5v>0$, so (FT1) is nonincreasing in $T$. At $T=T_h$, define

$$
 g(v)=-f(v,T_h)
 =\frac{119569v-388069v^2+356000v^3-62500v^4}{125000}.
 \tag{FT26}
$$

The exact certificate in `reproduction/certify_forest_transfer.py` proves

$$
 g(v)>0\quad\text{on }[1/25,1],\qquad
 \int_{1/25}^1\frac{dv}{g(v)}
 \le\frac{6609497}{125000}=52.875976<60.
 \tag{FT27}
$$

Here is the complete arithmetic construction of (FT27). Partition $[1/25,1]$ into 5000 equal subintervals of width $\delta=3/15625$. On a subinterval $[a,a+\delta]$, write

$$
 g(a+\delta s)=\sum_{j=0}^4 A_j s^j
 =\sum_{k=0}^4 B_k\binom4k s^k(1-s)^{4-k},
 \qquad0\le s\le1,
$$

where, if $g(v)=\sum_{i=0}^4 c_i v^i$,

$$
 A_j=\delta^j\sum_{i=j}^4 c_i\binom ij a^{i-j},\qquad
 B_k=\sum_{j=0}^k A_j\frac{\binom kj}{\binom4j}.
 \tag{FT28}
$$

Every quantity in (FT28) is rational. The Bernstein basis is nonnegative and sums to one, so $m_i:=\min_k B_k$ is a lower bound for $g$ on that interval. Exact rational arithmetic verifies $m_i>0$ for all 5000 intervals; the smallest such lower bound is

$$
 \frac{5513420550092551}{1907348632812500000}>0.
$$

Therefore the integral on interval $i$ is at most $\delta/m_i$. Round each of these upper bounds **upward** to an integer multiple of $10^{-6}$ year. Their exact sum is $52875976/10^6=6609497/125000$. No floating-point ODE solver, numerical quadrature, or inferred interpolation accuracy enters this proof. The Python standard-library `Fraction` implementation recomputes every inequality; it has not been verified by the Lean kernel.

To obtain the finite-time conclusion, suppose $v(1970)>q$, since otherwise (FT24) already applies. Until the first entry into $[0,q]$, define

$$
 F(v)=\int_q^v\frac{dr}{g(r)}.
$$

Throughout the certified hot interval, $v'\le-g(v)<0$, whence

$$
 \frac{d}{dt}F(v(t))=\frac{v'(t)}{g(v(t))}\le-1.
$$

As $v(1970)\le1$, (FT27) forces entry by

$$
 \boxed{t_1\le1970+52.875976=2022.875976<2030.}
 \tag{FT29}
$$

Equations (FT22)–(FT24) then prove $v(t)\to0$ permanently. Together with (FT19)–(FT21), this gives a finite support, finite dose, fixed cap and fixed slew witness for which the instantaneous/DC forest model is safe for all admissible histories at that cap while the retained published temperature response drives the exact published forest equation into its bare-state basin.

## 27.7. A positive all-history safety result for the memory model

The result is not limited to an unsafe example. If $0\le u\le M_s:=149/100=1.49$ and $N\le7/50$, then (FT14) gives

$$
 T(t)\le33+\frac{149}{100}\frac{57}{50}
 =\frac{173493}{5000}=34.6986,
$$

while $T(t)\ge33-(149/100)(7/50)=32.7914>28$. The same barrier $b=33/50$ satisfies

$$
 h\left(\frac{33}{50},\frac{173493}{5000}\right)
 =\frac{21995167}{62500000000}>0.
 \tag{FT30}
$$

Thus

$$
 \boxed{0\le u\le1.49\implies v(t)\ge0.66\quad\forall t\ge0}
 \tag{FT31}
$$

for every full admissible history, without any restriction on pulse count, waiting time, total dose, or slew. For compactly supported input, $K*u\to0$ because $K\in L^1$; scalar sign trapping around the unique stable baseline equilibrium above the barrier then gives $v(t)\to v_s$. This proves a certified safe cap and a certified unsafe cap; it does **not** identify the optimal critical cap or optimal dose.

More generally, whenever a baseline is on the high forest branch, a bound $T_0+MP\le T_f$, together with a lower temperature bound ensuring monotonicity in $T$ at $v_f$, makes $v_f$ an invariant lower barrier. The exact rational barrier in (FT30) is convenient for this source-specific certificate, not a necessary criterion.

## 27.8. Uniform perturbation of the complete kernel

Let $\widetilde K$ be any causal real $L^1$ kernel with the same DC calibration $\int\widetilde K=1$ and

$$
 \|\widetilde K-K\|_1\le\frac1{200}=0.005.
 \tag{FT32}
$$

Then the negative-mass map is 1-Lipschitz in $L^1$, and (FT15) gives

$$
 \widetilde N\le N+\|\widetilde K-K\|_1
 <\frac{27}{200}+\frac1{200}=\frac7{50}.
$$

For the fixed input (FT25), uniformly over the entire history,

$$
 |((\widetilde K-K)*u)(t)|
 \le\frac{169}{100}\frac1{200}=\frac{169}{20000}=0.00845.
$$

The stricter certified lower bound in (FT16), minus this error budget, exceeds $1.7413695359>1.74$. Hence (FT17), the irreversible-basin proof, the transition time bound, and the safe cap (FT31) all hold unchanged throughout the kernel ball (FT32). This is a nonzero mathematical robustness domain for the **entire** response kernel. It is not a claim that published fitting uncertainty or actual local climate uncertainty lies inside that domain.

## 27.9. Quantifiers, event, and limits of the conclusion

- **Initial state:** the baseline high-forest equilibrium $v_s\in(0.85,0.86)$, with zero prehistory.
- **Unsafe existence claim:** the single finite waveform (FT25), with equivalent-temperature cap 1.69°C and slew 0.0845°C per year, enters $v\le0.04$ by time 2022.875976 and then converges exponentially to the bare equilibrium.
- **DC universal claim:** every history with cap 1.69 remains above $v=0.66$. Compact histories return to the baseline forest equilibrium.
- **Memory universal claim:** every history with cap 1.49 remains above $v=0.66$, including arbitrary waits and multiple pulses. No eventual-convergence claim is made for arbitrary endlessly varying histories.
- **Tail claim:** the lower temperature bound and (FT23) control all future times, not just a plotted finite interval.
- **Robustness:** every same-DC causal $L^1$ kernel in (FT32) obeys all three preceding mathematical conclusions.
- **Scope:** a serial composition of two unchanged source models under an explicit local/global transfer hypothesis. The centuries-long support and selected baseline are features of this mathematical witness. They are not a calibrated intervention scenario or an empirical forecast.
- **Novelty limit:** neither rate-induced tipping, forest bistability, nor the generic possibility of failure of a static threshold is claimed as new. The deliverable is a source-specific, parameter-fixed, finite-time transfer with a uniform full-history safety cap, an actual bounded permanent-state event, and an exact reproducible certificate. The mathematical and empirical scopes remain distinct.

# 28. Shape-constrained signed-response frontiers

## 28.1. The admissible shape class

Let `k` be a real causal `L1` response density with integral one. Write

$$
P=\int k_+,
\qquad N=\int k_-=P-1,
\qquad S(t)=\int_0^t k(r)\,dr\quad(t\ge0).
\tag{PC1}
$$

Thus `S` is absolutely continuous, `S(0)=0`, and `S(t)->1`. The extra bound
`0<=S<=1` will be imposed only where it is explicitly stated.

For an integer `m>=1`, a nonnegative compactly supported Lipschitz input
belongs to the class `U_m(M,R)` if it is bounded by `M`, has global
Lipschitz constant at most `R`, and for **every** level `y>0` its strict
superlevel set

$$
\{t:u(t)>y\}
\tag{PC2}
$$

is a union of at most `m` intervals. Empty levels are permitted. For a
continuous input these sets are open, so endpoints have no effect on the
integrals below. The case `m=1` is the usual one-dimensional nonnegative
unimodal/quasiconcave class, allowing a plateau. Two separated positive
pulses of equal height are in the class `m=2` and are not in `m=1`.

This definition does not count local maxima in sampled data. It is a
statement about all positive levels of the whole continuous history.

## 28.2. Maximum response available to m-level-component inputs

Define

$$
G_m(k)=\sup_{0\le a_1\le b_1\le\cdots\le a_m\le b_m<\infty}
\sum_{j=1}^{m}\int_{a_j}^{b_j}k(r)\,dr.
\tag{PC3}
$$

Zero-length intervals are allowed, so this is equivalent to using at most
`m` intervals. Importantly, the integrand is the **signed** kernel `k`;
negative pieces inside a selected interval are not discarded.

### Lemma PC1: basic gain properties

$$
1\le G_m(k)\le G_{m+1}(k)\le P,
\qquad \lim_{m\to\infty}G_m(k)=P.
\tag{PC4}
$$

**Proof.** The intervals `[0,T]` have integrals tending to one, giving the
first bound. Adding a zero-length interval gives monotonicity. Every
selected union has signed integral at most the positive Jordan mass `P`.
To prove the limit, approximate the measurable positive set `{k>0}` by a
bounded finite union of intervals in the finite measure `|k(r)|dr`, with
arbitrarily small error. One may first truncate the tail, approximate a
bounded measurable set by a finite union of intervals in Lebesgue measure,
and use absolute continuity of the integral of `|k|`. The signed integral
over the resulting union tends to `P`, and its interval count is finite.
QED.

### Theorem PC2: all-history peak certificate

For every `tau>0`, put `K_tau(t)=tau^{-1}k(t/tau)`. Every input in
`U_m(M,R)` satisfies

$$
\boxed{(K_\tau*u)(t)\le M G_m(k)\quad\text{for every }t.}
\tag{PC5}
$$

The statement is independent of the input duration, dose, waiting times,
and the particular finite positive slew cap.

**Proof.** For fixed `t`, use layer cake and signed Fubini:

$$
(K_\tau*u)(t)
=\int_0^M\left[\int_{\{r\ge0:u(t-\tau r)>y\}}k(r)\,dr\right]dy.
\tag{PC6}
$$

Signed Fubini is valid because the absolute integrand is bounded by
`M|k|`. Reflection, translation, positive dilation, and intersection with
the positive half-line preserve the property of being a union of at most
`m` intervals. Thus the inner signed integral is at most `G_m(k)` at every
level. Integrating proves (PC5). QED.

## 28.3. Exact drawdown formula when the step response never overshoots

Assume in this section that

$$
0\le S(t)\le1\quad(t\ge0).
\tag{PC7}
$$

For `n>=1`, define the largest sum of `n` ordered disjoint drawdowns by

$$
\Delta_n(S)=
\sup_{0\le r_1\le s_1\le\cdots\le r_n\le s_n<\infty}
\sum_{j=1}^n\bigl(S(r_j)-S(s_j)\bigr),
\quad \Delta_0(S)=0.
\tag{PC8}
$$

Zero-length intervals permit a nonnegative value and permit fewer than
`n` effective drawdowns. This is a standard finite-variation selection
functional; no claim is made that the variation identity itself is a new
mathematical technique.

### Theorem PC3: exact m-component gain

$$
\boxed{G_m(k)=1+\Delta_{m-1}(S).}
\tag{PC9}
$$

In particular,

$$
G_1(k)=1,
\qquad
G_2(k)=1+\sup_{0\le r\le s<\infty}\{S(r)-S(s)\}.
\tag{PC10}
$$

**Proof of the upper bound.** For any admissible interval collection,

$$
\begin{aligned}
\sum_{j=1}^m\bigl(S(b_j)-S(a_j)\bigr)
&=S(b_m)-S(a_1)
 +\sum_{j=1}^{m-1}\bigl(S(b_j)-S(a_{j+1})\bigr)\\
&\le1+\Delta_{m-1}(S),
\end{aligned}
\tag{PC11}
$$

using (PC7) for the first difference and the ordered drawdown intervals
`[b_j,a_{j+1}]` for the remaining sum.

**Proof of the lower bound.** Fix any collection in (PC8) with `n=m-1`.
Select the complementary interval pieces

$$
[0,r_1],\ [s_1,r_2],\ldots,\ [s_{m-2},r_{m-1}],\ [s_{m-1},T],
\tag{PC12}
$$

with `T>s_{m-1}`. Their signed integrals sum to
`S(T)+sum_j(S(r_j)-S(s_j))`. Let `T` tend to infinity and then take the
supremum over the drawdowns. For `m=1`, the same argument simply uses
`[0,T]`. This proves equality. QED.

For every `n`, `Delta_n(S)<=N`, because each drawdown is at most the
negative variation on its interval and those intervals are disjoint.
Together with Lemma PC1, the formula also implies `Delta_n(S)->N`.

Consequently, a step response confined to `[0,1]` cannot amplify the peak
of **any nonnegative unimodal history**, even if its impulse response has
negative lobes. Two pulses can use one decline of the step response;
`m` pulses can use up to `m-1` such separated declines. These are full-history
shape conclusions, not checks of one rectangular input or sampled waveform.

## 28.4. Permanent basin change and the sharp large-memory peak boundary

Use the bistable signed-response setting in Section 23: a continuously
differentiable globally confining drift `f` with stable equilibria `a < c`,
one intermediate unstable equilibrium `b`, the stated sign pattern, and

$$
h_+=-\min_{[a,b]}f>0,
\qquad h_-=\max_{[b,c]}f>0.
\tag{PC13}
$$

The system starts at `a` before the input and evolves according to
`x'=f(x)+K_tau*u`. Permanent conversion means `x(t)->c`.

### Theorem PC4: shape-sensitive all-history safety and attainment

1. If `M G_m(k)<=h_+`, every input in `U_m(M,R)` returns to `a`, for every
   `tau>0`.
2. If

$$
M G_m(k)>h_+,
\qquad MN\lt h_-,
\tag{PC14}
$$

then, for every fixed `R>0` and all sufficiently large `tau`, there is an
input in `U_m(M,R)` which permanently converts to `c`.

**Proof of 1.** Theorem PC2 bounds the response by `h_+`. Choose a point
`p in (a,b)` attaining `f(p)=-h_+`; the section `p` is forward invariant
from the left. Boundedness follows from the global confining drift and
`-MN<=K_tau*u<=MP`. As the response tends to zero and the solution remains
strictly to the left of `b`, the eventual inward-direction argument gives
convergence to `a`. This is the safe-barrier proof of Lemma B1 in
the signed-response setting in Section 23.

**Proof of 2.** By strictness in (PC14), choose a bounded union `E` of at
most `m` intervals with

$$
M\int_E k>h_+.
\tag{PC15}
$$

Merge touching intervals and omit degenerate ones. Approximate each
remaining indicator from inside by a trapezoidal or smooth single-plateau
bump. The sum `q` of these disjoint bumps can be chosen compactly supported,
Lipschitz, with `0<=q<=M`, every superlevel set containing at most `m`
intervals, and

$$
\int k(r)q(r)\,dr>h_+.
\tag{PC16}
$$

The weighted convergence follows from the absolute continuity of the
integral of `|k|` as the finitely many boundary strips shrink. This handles
both signs of `k` and does not require its boundedness.

Put `w(s)=q(-s)` and `V=k*w`. Continuity gives a fixed positive-length
interval on which `V>=h_++eta` for some `eta>0`. Set
`u_tau(t)=w(t/tau)`. Its superlevel sets still have at most `m` components,
and its slew is `Lip(w)/tau`, hence is at most the original fixed `R` once
tau is large. Its response is `V(t/tau)`, so the supercritical interval has
length proportional to tau. At all times its response is at least `-MN`.

Choose a guard `xi in (b,c)` with `f(xi)>MN`, possible by (PC14), and a
lower section `L < a` with `f(L)>MN`. On `[L,xi]`, `f>=-h_+`, so the positive
interval moves the state right at speed at least eta. When tau is large
enough it crosses xi. Thereafter its derivative at xi is always positive,
including the entire negative response tail, so it cannot return through
the guard. Boundedness and response decay then give convergence to c.
QED.

### Precise cap-limit statement

Let `C_{m,tau}(R)` be the infimum of input peak caps permitting permanent
conversion with the specified `m`, kernel `K_tau`, and fixed slew `R`.
If

$$
h_+N\lt h_-G_m(k),
\tag{PC17}
$$

then

$$
\boxed{\lim_{\tau\to\infty}C_{m,\tau}(R)
={h_+\over G_m(k)}.}
\tag{PC18}
$$

The lower bound is Theorem PC4(1). The strict compatibility condition
(PC17) permits caps arbitrarily close above `h_+/G_m` that still satisfy
the negative-tail guard in (PC14); Theorem PC4(2) supplies the matching
upper limit. For `N=0` the compatibility condition holds automatically.
Without (PC17), the all-history lower bound remains valid, but this proof
does not assert the permanent-transition limit (PC18).

For a fixed larger allowed cap, a constructed input may use a smaller
effective cap. Thus under (PC17), every allowed cap strictly exceeding
`h_+/G_m` eventually permits permanent conversion, even if the loose bound
`M N < h_-` fails for the allowed cap itself: choose an effective cap in the
nonempty interval between `h_+/G_m` and `min(M,h_-/N)`.

### Minimum pulse count at large memory

When `MN < h_-` and `MP>h_+`, define

$$
m_* = \min\{m\ge1:M G_m(k)>h_+\}.
\tag{PC19}
$$

It is finite by Lemma PC1. No input with fewer level-set components can
convert at **any** memory scale, while for all sufficiently large memory
there is a converting input with `m_*` components. If `MP<=h_+`, no finite
component count can convert. Equalities in the gain threshold belong to
the safe side, not to the converting side.

For an unscaled, specific source response, proving (PC7) gives safety for
all unimodal histories with cap `M<=h_+`. Combining that theorem with an
independently certified **finite-parameter** two-pulse permanent transition
at the same cap and hardware proves exact minimum count two for that
specific experiment. The asymptotic construction is not needed to infer
this finite-parameter minimum once that explicit two-pulse witness exists.

## 28.5. Fixed-dose caution: interval concentration alone is insufficient

A tempting definition is

$$
H_m(\ell)=\sup\left\{\int_E k:
E\subset[0,\infty)\text{ is a union of at most }m\text{ intervals},
\ |E|\le\ell\right\}.
\tag{PC20}
$$

Unlike the unrestricted positive-part rearrangement concentration, this
function need not be concave. Therefore one cannot generally deduce

$$
K_\tau*u\le M H_m\!\left({A\over M\tau}\right)
\tag{PC21, invalid in general}
$$

from layer cake. Different levels have different nested interval sets and
different lengths.

### Explicit counterexample to (PC21)

Take the positive unit-mass kernel

$$
k(r)=\tfrac12\mathbf1_{[0,1]}(r)
      +\tfrac12\mathbf1_{[3,4]}(r).
\tag{PC22}
$$

Any one interval of length at most two captures kernel mass at most `1/2`,
so `H_1(2)=1/2`. But the unimodal profile

$$
q(r)=\begin{cases}
1,&0\le r\le1,\\
1/3,&1\lt r\le4,\\
0,&\text{otherwise}
\end{cases}
\tag{PC23}
$$

has area two and

$$
\int kq=\tfrac12+\tfrac16=\tfrac23>H_1(2).
\tag{PC24}
$$

Every positive superlevel set of q is one interval. Continuous Lipschitz
unimodal profiles lying below this q are obtained by a short initial rise,
a downward ramp before r=1, and a terminal downward ramp before r=4.
They have area at most two and their kernel integrals approach `2/3`.
For sufficiently short ramps they still exceed `1/2`. By monotonicity of
H1, their own areas at most two also contradict (PC21). Reflection supplies
an admissible unimodal input in the convolution formula. A sufficiently
large common time dilation enforces any prescribed positive finite slew
cap. Thus the defect is not caused by discontinuous test inputs.

## 28.6. Correct fixed-dose static reduction

There is an exact replacement for (PC20), although it is a profile
optimization rather than a simple interval-length formula.

Let `Q_m` consist of all compactly supported Lipschitz profiles on the
**whole real line**, valued in `[0,1]`, with at most m superlevel-set
intervals at each positive level. There is no fixed bound on their finite
Lipschitz constants. Define

$$
\mathcal C_m^k(a)=\sup\left\{\int_\mathbb R k(r)q(r)\,dr:
q\in Q_m,\quad \int_\mathbb R q\le a\right\},\quad a\ge0.
\tag{PC25}
$$

The whole-line domain is intentional. For a true compact Lipschitz input,
the reflected profile `u(t-tau r)/M` lies in this domain without introducing
an artificial discontinuity at r=0. The kernel itself is still causal.
Profiles may waste area outside the kernel support, but the supremum and
the proofs below remain exact.

### Lemma PC5: profile concentration properties

`C_m` is nonnegative, nondecreasing, continuous on `[0,infinity)`, is at
most `G_m`, vanishes at zero, and tends to `G_m` as its argument grows.

**Proof.** The zero profile is admissible and larger area budgets enlarge
the feasible set. Layer cake as in Theorem PC2 gives `C_m<=G_m`.
For `0 < a' < a`, amplitude scaling of each feasible profile by `a'/a`
preserves all the shape conditions, and yields

$$
\mathcal C_m(a')\ge{a'\over a}\mathcal C_m(a).
\tag{PC26}
$$

Together with monotonicity and the bound by Gm, this proves continuity at
every positive argument. At zero, the unrestricted positive-part bathtub
bound gives `C_m(a)<=int_0^a(k_+)^*`, which tends to zero. Finally, the
smoothed interval selectors used in the proof of Theorem PC4 approximate
any value below Gm and have finite area, proving convergence to Gm. QED.

The function need not be declared concave or strictly increasing. Use the
following upper edge of its subcritical region instead of assuming a
unique solution of an equality:

$$
\ell_m(M,h_+)=
\inf\{a>0:M\mathcal C_m^k(a)>h_+\}.
\tag{PC27}
$$

When `M G_m>h_+`, this number is finite and strictly positive. Continuity
and monotonicity imply

$$
M\mathcal C_m^k(a)\le h_+\quad(a\le\ell_m),
\qquad
M\mathcal C_m^k(a)>h_+\quad(a>\ell_m).
\tag{PC28}
$$

In particular `M C_m(ell_m)=h_+`. If a level plateau exists, ell_m denotes
its right endpoint. A first equality crossing would not be a safe substitute.

### Theorem PC6: exact large-memory dose with the shape constraint

Assume `MG_m>h_+` and `MN < h_-`, and let `D_{m,tau}^{perm}(M,R)` be the
minimum-dose infimum for permanent conversion using inputs in `U_m(M,R)`.
Then

$$
\boxed{
D_{m,\tau}^{\rm perm}(M,R)\ge M\tau\ell_m,
\qquad
\lim_{\tau\to\infty}{D_{m,\tau}^{\rm perm}(M,R)\over\tau}
=M\ell_m.}
\tag{PC29}
$$

The parameters `f,k,M,R,m` are fixed before the memory scale grows.

**Proof of the lower bound.** For any input of dose A and any t,
`q_t(r)=u(t-tau r)/M` belongs to Qm and has area `A/(M tau)`. Therefore

$$
(K_\tau*u)(t)\le
M\mathcal C_m^k\!\left({A\over M\tau}\right).
\tag{PC30}
$$

For `A<=M tau ell_m`, (PC28) bounds the response by `h_+` at all times.
The invariant section forces return to a. Every successful input therefore
has dose strictly above `M tau ell_m`, and its infimum has the stated
non-strict lower bound.

**Proof of attainment in the limit.** For every `rho>0`, (PC27)-(PC28)
permit a finite `a < ell_m+rho` and a profile `q in Q_m` of area at most a
with `M int kq>h_+`. This follows from the defining supremum because the
inequality is strict. Set `w(s)=M q(-s)` and `u_tau(t)=w(t/tau)`. It has
the required m-component shape and eventually respects the fixed slew cap.
Its response at rescaled time zero is strictly above h+, and continuity
provides a fixed positive-width rescaled interval with a positive margin.
The all-time lower response bound is `-MN`, so the same invariant-guard
argument as Theorem PC4 gives permanent switching for sufficiently large
tau. Its dose is at most `M tau (ell_m+rho)`. Let rho decrease to zero and
combine with the lower bound. QED.

This theorem reduces a nonlinear, duration-unrestricted control problem to
a static shape-constrained linear profile problem. It does not claim a
closed formula for that profile problem for an arbitrary signed kernel.

### Useful computable envelopes

With Hm defined in (PC20), let `cav(Hm)` be its least nondecreasing concave
majorant. Then

$$
H_m(a)\le\mathcal C_m^k(a)\le\operatorname{cav}(H_m)(a)
\le\int_0^a(k_+)^*(s)\,ds.
\tag{PC31}
$$

The lower bound follows by smoothing interval indicators from inside,
preserving the area cap. For the middle bound, apply Hm to each positive
level set, then Jensen's inequality to its concave majorant; layer cake
gives the mean level-set length `int q`. The last inequality holds because
the unrestricted positive-part concentration is a nondecreasing concave
majorant of Hm. The chain also shows such a bounded majorant exists.
These inequalities are bounds, not a claimed universal equality. If the
kernel is nonnegative and nonincreasing on the positive half-line, all
three concentration descriptions coincide with `int_0^a k`.

# 29. All single-peak histories are safe, but two peaks permanently tip the same model

## 29.1. The complete step response stays between zero and its DC limit

Use the constants in (CK1)–(CK2), and put

$$
z=p+iq,\qquad Q=-\frac{C+iD}{p+iq},\qquad
Q_r=A+B,\quad Q_i=\frac{Cq-Dp}{p^2+q^2},\qquad L=|Q|.
\tag{SP1}
$$

The identity for $Q_r$ follows from $Cp+Dq=-(p^2+q^2)(A+B)$. Define the step response by $S(t)=0$ for $t<0$ and $S(t)=\int_0^t K(s)\,ds$ for $t\ge0$. Direct integration gives

$$
S(t)=1-\frac{S_1e^{-t/t_1}+S_2e^{-t/t_2}
+e^{pt}\{(A+B)\cos(qt)-Q_i\sin(qt)\}}{G_0}.
\tag{SP2}
$$

### Theorem SP: all-time source step bound

For the unchanged literal source constants,

$$
S(0)=0,\qquad 0\lt S(t)\lt 1\quad(t>0),\qquad
\lim_{t\to\infty}S(t)=1.
\tag{SP3}
$$

In particular the impulse response has negative lobes even though its complete step response never overshoots its steady-state value or falls below its original baseline.

**Proof.** The accompanying exact interval program verifies

$$
S_1>\frac{19}{10},\quad S_2>\frac9{10},\quad
A+B>\frac3{25},\quad 6\lt t_1<7,\quad t_p\lt t_2,
$$

$$
C^2+D^2<\frac1{10000},\qquad
L^2=\frac{C^2+D^2}{p^2+q^2}<\frac{64}{625}.
\tag{SP4}
$$

All are finite strict rational-interval comparisons using the same literal parameter file and outward arithmetic as Theorem CK. Thus $L<8/25\lt S_2$. Since $t_p\lt t_2$, the numerator of the deficit $1-S(t)$ is at least

$$
S_1e^{-t/t_1}+S_2e^{-t/t_2}-Le^{-t/t_p}
\ge S_1e^{-t/t_1}+(S_2-L)e^{-t/t_2}>0.
\tag{SP5}
$$

This proves $S(t)<1$ for every finite nonnegative time.

For $0\le t\le1$, the unnormalized kernel satisfies

$$
G_0K(t)\ge\frac{S_1}{t_1}e^{-t/t_1}-\sqrt{C^2+D^2}
>\frac{19}{70}\frac56-\frac1{100}
=\frac{227}{1050}>0.
\tag{SP6}
$$

Here $e^{-t/t_1}\ge1-t/t_1\ge5/6$; the omitted second exponential is positive, and $e^{pt}\le1$. Hence $S(t)>0$ on $(0,1]$.

For every $t\ge1$, rewrite (SP2) as

$$
G_0S(t)=S_1(1-e^{-t/t_1})+S_2(1-e^{-t/t_2})
+A+B-e^{pt}\Re(Qe^{iqt}).
$$

The standard inequality $e^{-x}\le1/(1+x)$ for $x\ge0$, together with $t_1<7$, gives $e^{-t/t_1}\le7/8$. Consequently

$$
G_0S(t)>\frac{19}{10}\frac18+\frac3{25}-\frac8{25}
=\frac3{80}>0.
\tag{SP7}
$$

The exponentially decaying terms in (SP2) give the limit one. This proves the complete time-axis statement without a truncated-time simulation or extrapolation from a grid. QED.

## 29.2. Exact characterization of one-peak nonamplification

A nonnegative compactly supported input is called *unimodal* when every nonempty strict superlevel set is an interval, up to null sets. Continuous inputs that rise to a single peak or plateau and then fall are included; the rising and falling rates need not agree and can vary arbitrarily.

### Proposition UP: an exact step-response criterion

Let $K$ be any real causal $L^1$ kernel with $\int K=1$. The following are equivalent:

1. Its causal step response satisfies $0\le S(t)\le1$ at every time.
2. Every nonnegative bounded compactly supported unimodal input satisfies
   $$
   (K*u)(t)\le\|u\|_\infty\qquad\text{for every }t.
   \tag{UP1}
   $$

The necessity is for the whole unimodal class, which includes box functions, or their Lipschitz approximations with unrestricted finite slew bounds. No necessity claim is made at one prescribed finite slew bound. The sufficiency applies unchanged to any additional fixed peak, slew or dose restriction.

**Proof.** If a superlevel interval is $(a_h,b_h)$, then its response is

$$
\int_{a_h}^{b_h}K(t-s)\,ds=S(t-a_h)-S(t-b_h)\le1.
\tag{UP2}
$$

Using $u(s)=\int_0^{\|u\|_\infty}\mathbf1_{\{u>h\}}(s)\,dh$, Fubini is justified by $\|u\|_\infty\|K\|_1<\infty$. Integrating (UP2) over levels proves (UP1).

Conversely, apply (UP1) to unit-height boxes. Every interval integral of $K$ must then be at most one. The intervals $[0,t]$ give $S(t)\le1$. For any fixed $t$, the intervals $[t,T]$ give $S(T)-S(t)\le1$; sending $T$ to infinity gives $S(t)\ge0$. Box functions can instead be approximated by single-peak Lipschitz trapezoids in the convolution pairing, because $K\in L^1$. QED.

Positivity of the *kernel* is therefore sufficient but is not necessary for one-peak nonamplification. In the source example the step criterion is satisfied while kernel positivity fails. The distinction is relevant to what a family of single-peak scenarios can or cannot exclude.

## 29.3. The same dynamic forest model has a minimum of two peaks

Retain the published forest equation, baseline $T_0=33$, initial high-forest equilibrium, cap $M=169/100$, and fixed slew cap $R=169/2000$ used in the preceding certified example.

### Theorem PF: robust one-peak safety and two-peak irreversible transition

For the literal source kernel $K$:

1. **Every** admissible unimodal input with peak at most $1.69$ preserves $v(t)\ge0.66$, regardless of its total dose, duration, start time, asymmetric shape or waiting on a plateau. Compact inputs return to the initial forest equilibrium.
2. The already certified two-peak piecewise-linear input, with vertices
   $$
   (0,0),(20,1.69),(1541,1.69),(1561,0),
   (1685,0),(1705,1.69),(2100,1.69),(2120,0),
   \tag{PF1}
   $$
   obeys that same cap and slew, has full dose $82641/25$, and permanently drives $v(t)$ to zero.

Thus the minimum number of unimodal pulses needed for permanent transition in this stated cap/slew class is **exactly two**. This is a statement about the fixed dynamic source cascade, not an instantaneous approximation.

The same two conclusions hold for every causal real $L^1$ kernel $\widetilde K$ with unit DC gain and

$$
\|\widetilde K-K\|_1\le\frac1{200}.
\tag{PF2}
$$

**Proof.** Theorem SP and Proposition UP give $K*u\le M$ for every unimodal input. The whole-history negative bound $K*u\ge-MN$ from Theorem CK places its temperature above $32.76$. At $v=0.66$ the source forest drift decreases with temperature throughout this range. Its previously proved positive barrier at temperature $34.69$ therefore applies, giving $v(t)\ge0.66$. The compact-input return follows from the same asymptotically autonomous sign trapping already proved for the source forest equation.

For a perturbed kernel satisfying (PF2), Young's inequality gives

$$
\widetilde K*u\le M+M/200,
\qquad T(t)\le33+\frac{169}{100}\frac{201}{200}
=\frac{693969}{20000}=34.69845.
\tag{PF3}
$$

Theorem CK still gives $\widetilde N<7/50$, so the lower temperature remains above $32.76$. The temperature in (PF3) is strictly below $34.6986$, where the same forest barrier was certified with positive exact margin $21995167/62500000000$. Hence every unimodal history remains safe throughout the complete norm ball.

For (PF1), the existing full-temperature and forest certificates prove a hot interval of length 60 years, entry into $v\le0.04$ no later than year $2022.875976$, and the all-future inequality $v'\le-(871/31250)v$. They hold throughout the same norm ball (PF2). Its input has precisely two disjoint superlevel intervals for every level strictly between zero and $1.69$, and exactly two nonzero unimodal pulse components with an intervening zero interval. The universal one-peak exclusion and this two-peak witness establish the exact minimum. QED.

No claim is made that every two-peak input is dangerous, that the exhibited dose is optimal, or that the forecast scenario family of a cited paper was intended to include every possible waveform. The theorem shows that **even complete safety over all one-peak forcings** does not imply safety over two-peak forcings in this explicitly sourced dynamic model. The published component model limitations and the 2120-year duration remain unchanged.

## 29.4. A sharper same-DC robustness corollary

There is a simple improvement of the norm neighborhood, which can be adopted without changing the physical model or any proof of the hot-window and forest bounds. If $H=\widetilde K-K$ and both kernels have unit total mass, then $\int H=0$. For every $0\le u\le M$,

$$
|(H*u)(t)|
=\left|\int H(s)\{u(t-s)-M/2\}\,ds\right|
\le\frac M2\|H\|_1.
\tag{DC1}
$$

Also $N_K=(\|K\|_1-1)/2$, and therefore

$$
|N_{\widetilde K}-N_K|\le\frac12\|H\|_1.
\tag{DC2}
$$

Consequently all stated forest-safety and permanent-transition conclusions, including their quantitative temperature and basin margins, persist under the larger same-DC condition $\|H\|_1\le1/100=0.01$: (DC1) gives the identical error $M/200$, and (DC2) gives the identical negative-mass allowance $1/200$. The exact step bound $0\le S\le1$ in Theorem SP is asserted for the literal source kernel. Perturbed kernels use the additive unimodal-gain margin $M/200$; the forest barrier tolerates that margin even when the perturbed step response leaves $[0,1]$. This is a refinement of a calibrated error bound, not a separate major novelty claim. The preceding $0.005$ statements are therefore strengthened by this same-DC corollary.

# 30. What the added results establish

## 30.1. A safety-information hierarchy

The full-history safety question is stronger than testing one temperature trajectory or one named pulse shape. Nevertheless it must be posed under a quantitative model contract. The results establish the following hierarchy without asserting that one contract is known for every climate system.

| Information held fixed | What it certifies here | What remains unbounded without another assumption |
|---|---|---|
| Positive causal response, unit DC gain | The instantaneous fold model supplies a one-sided safe ordering | Memory can substantially raise the resource required for transition |
| Causal signed response, unit DC gain, positive mass $P$ | Exact robust fold frontier $A_*(PM,PR)/P$; permanent-basin analogue $D_f(PM,PR)/P$ | The waveform and fixed-kernel optimal resource are not determined by $P$ alone |
| Fixed hidden poles and finitely many low-frequency derivatives | The specified calibration is reproduced exactly | Signed residues and the permanent-transition dose can be arbitrarily different |
| Complete equilibrium diagram and full linear response, even a fixed finite-order local jet | All stated local calibration data | A higher-order transverse feedback budget and its finite-amplitude consequences |
| A certified local nonlinear remainder bound | A duration- and memory-independent safe dose of the stated order | Behavior outside that verified neighborhood or beyond its budget |
| The source temperature kernel in a stated $L^1$ ball, coupled to the source forest equation | Universal forest safety at cap 1.49 and a permanent-transition witness at cap 1.69 | The exact optimal cap/dose, real-world parameters, or an empirical regional forcing law |
| A complete dynamic response satisfying $0\le S\le1$, tested on every single-peak forcing | A universal amplitude bound over that entire scenario family | Repeated peaks: the same source cascade has exact minimum dangerous peak count two |

The exact minimax statements quantify over an unknown-response class. Their attaining sequences may choose the response kernel after the budget is specified; they do not solve the finite-time optimum of each fixed fitted kernel. Likewise the scalar integral $J_f$ is an exact peak-only benchmark and a certified lower bound under finite slew; it is not relabeled as the finite-slew optimum. These distinctions are necessary for using the results as safety certificates.

## 30.2. Relation to the closest scientific comparisons

Ritchie et al. [R1] show why finite response time can allow temporary temperature overshoot without irreversible transition in prescribed tipping-element models. The inherited scalar and positive-memory results quantify different resource contracts; the new source cascade asks the upstream question of whether a DC-equivalent forcing restriction controls the actual temperature delivered to that same forest equation. In this cascade the actual temperature does overshoot its fold. The failure is in the external static safety certificate, not in the scalar comparison principle.

The released climate-temperature fit [NR2] supplies an actual finite signed response rather than an arbitrarily enlarged residue construction. Oscillatory climate forcing and its ecological consequences already appear in Bathiany et al. [NR13]. Munday et al. [NR10] already couple climate and vegetation models and find persistent forest impacts under overshoot. Forest rate-induced tipping [NR11], dynamic tipping activation and carbon feedback [NR12], and climate-tipping cascades [NR5] are also antecedents. We do not claim those mechanisms or couplings as discoveries. The added result is the all-history cap comparison, complete finite-slew permanent witness, explicitly certified tail and nonzero response-error neighborhood under unchanged component parameters.

The stronger comparison in Section 29 now keeps the full dynamic temperature response on both sides. It proves safety for *every* single-peak external forcing, including arbitrarily long plateaus and unbounded total dose, at a cap where two peaks permanently change the forest basin. Thus no enlargement of the single-peak scenario family can detect this particular allowed risk. The missing scenario information is the number and ordering of excursions. Section 28 identifies the corresponding signed interval-variation budget and the correct shape-constrained dose functional; its distinction between superlevel components and sampled maxima is explicit.

Basak et al. [R10] already study sequential environmental pulses that produce ecological tipping, including a first pulse that recovers followed by a second pulse that changes state. The available original figure captions also show single pulses at the same amplitude that tip when slowed, so those checked examples do not establish the universal single-peak exclusion proved here. Access to that source is limited to its publisher abstract, first-page preview and original figure captions; we do not claim an exhaustive full-text exclusion. Grussler and Sepulchre [NR16] study preservation of output unimodality and its relation to positivity. Our step criterion bounds amplitude on the unimodal input class and permits a signed kernel; we do not claim to have introduced layer cake, variation budgets or unimodality theory. The new source consequence and permanent-transition resource quantifiers are stated separately from those tools.

Börner and Dijkstra [NR3] compare linear response models with nonlinear transition evidence. The feedback construction in Section 25 addresses a different, prospective question: whether finite local calibration alone logically provides a uniform nonzero intervention budget across all compatible nonlinear dynamics. Its transitions do generate nonlinear deviations, so it does not refute an a posteriori residual test. The constructive missing quantity is a bound on the higher-order feedback term, and the accompanying positive theorem states how such a bound restores a safety guarantee.

Menck, Heitzig, Marwan and Kurths [NR14] already distinguish basin stability from linear stability, including a forest example with unchanged local stability coefficient but changing resilience to finite perturbations. Failure of linear stability as a global safety proxy is therefore an explicit antecedent. Section 25 retains the entire constant-input equilibrium diagram, full state-valued linear transfer and any prescribed finite number of response variations simultaneously; its additional claim is the matched all-history input-dose order under fixed peak and slew, together with the complementary nonlinear-budget certificate. It does not claim the general local-versus-global distinction as new.

Classical rearrangement, scalar comparison, variation of constants, moment matching, small-gain estimates and finite-jet nonidentifiability are mathematical antecedents. A signed bathtub estimate or the sentence that local data do not determine global dynamics is not counted as the primary innovation. The proposed contribution is their quantified resource frontier, actual permanent-basin event, matched constrained-resource order, and the finite source-model consequence. The literature check is scoped to the identified primary sources and recorded searches. Absence of an equivalent result in that search is not a proof of worldwide priority.

## 30.3. Limits and reproducibility

The new climate–forest cascade is deterministic, serial and noise-free. Its local/global affine conversion, baseline and complete external waveform are part of the new modeling hypothesis. Neither component paper validates their composition. The response constants are literal decimal fit values; the norm ball is not a confidence region derived from the data. The 2120-year input is useful as a finite counterexample to an all-duration claim, and is not presented as a practical intervention schedule. No optimal fixed-kernel forest dose is claimed. The exact peak count refers to the external equilibrium-warming-equivalent forcing, not to emissions or to the vegetation-dependent actual local temperature. No cited scenario study is alleged to have promised universal coverage of all forcing histories.

The feedback family is smooth and globally bounded for the allowed inputs, but its high-order coefficient is not uniformly bounded as the transition budget tends to zero. This is precisely the missing information in that theorem. The fixed-pole signed family similarly has no uniform signed-residue bound. Neither family is asserted to be a physically calibrated AMOC or forest realization. The separate source example uses finite unaltered response coefficients.

The finite certificates distinguish exact arithmetic from numerical illustration. The temperature proof uses outward integer intervals, explicit transcendental remainders and a continuum correction to its finite mesh. The forest proof uses rational Bernstein bounds for the entire state interval and an upper bound on an integral travel time. Diagnostic ODE integrations and plots illustrate these proofs and do not replace them. Full reproduction commands, exact result files and source parameter records accompany the manuscript. No finite collection of tests is used as a proof of the general all-history theorems.

# References



[R1] P. D. L. Ritchie, J. J. Clarke, P. M. Cox and C. Huntingford. *Overshooting tipping point thresholds in a changing climate*. Nature 592, 517-523 (2021). DOI: [10.1038/s41586-021-03263-2](https://doi.org/10.1038/s41586-021-03263-2). [Author accepted manuscript](https://nora.nerc.ac.uk/id/eprint/530416/1/N530416PP.pdf).

[R2] E. Enache, O. Kozak, N. Wunderling and J. Vollmer. *Constraining safe and unsafe overshoots in saddle-node bifurcations*. Chaos 35, 013157 (2025). DOI: [10.1063/5.0197940](https://doi.org/10.1063/5.0197940). [Preprint text read](https://arxiv.org/html/2401.07712v2).

[R3] A. Faure Ragani and H. A. Dijkstra. *Physical characterization of the boundary separating safe and unsafe AMOC overshoot behavior*. Earth System Dynamics 16, 1287-1301 (2025). DOI: [10.5194/esd-16-1287-2025](https://doi.org/10.5194/esd-16-1287-2025).

[R4] J. H. Li, F. X.-F. Ye, H. Qian and S. Huang. *Time-dependent saddle-node bifurcation: breaking time and the point of no return in a non-autonomous model of critical transitions*. Physica D 395, 7-14 (2019). DOI: [10.1016/j.physd.2019.02.005](https://doi.org/10.1016/j.physd.2019.02.005).

[R5] P. Ritchie, O. Karabacak and J. Sieber. *Inverse-square law between time and amplitude for crossing tipping thresholds*. Proceedings of the Royal Society A 475, 20180504 (2019). DOI: [10.1098/rspa.2018.0504](https://doi.org/10.1098/rspa.2018.0504).

[R6] G. Bianchi, R. J. Gardner, P. Gronchi and M. Kiderlen. *The Pólya-Szegő inequality for smoothing rearrangements*. Journal of Functional Analysis 287(2), 110422 (2024). DOI: [10.1016/j.jfa.2024.110422](https://doi.org/10.1016/j.jfa.2024.110422). [Preprint](https://arxiv.org/abs/2206.09833).

[R7] I. Mazari. *Quantitative inequality for the eigenvalue of a Schrödinger operator in the ball*. Journal of Differential Equations 269(11), 10181-10238 (2020). DOI: [10.1016/j.jde.2020.06.057](https://doi.org/10.1016/j.jde.2020.06.057). [Preprint](https://arxiv.org/abs/2005.07417).

[R8] C. Beekmann and K. Lux-Gottschalk. *Optimal Control of Nonautonomous Saddle Node Bifurcations*. arXiv:2607.10217v1 (11 July 2026), 40 pp. DOI: [10.48550/arXiv.2607.10217](https://doi.org/10.48550/arXiv.2607.10217). Original PDF read for Problem 1, Sections 3-6, Remark 4.4 and Theorems 4.8/5.1. This is a preprint, not a claimed peer-reviewed publication.

[R9] NIST Digital Library of Mathematical Functions, Chapter 9, especially [Section 9.7: Asymptotic Expansions](https://dlmf.nist.gov/9.7). Used for standard Airy asymptotics.

[R10] A. Basak, S. K. Dana, N. Bairagi and U. Feudel. *When do multiple pulses of environmental variation trigger tipping in an ecological system?* Chaos 34, 093105 (2024). DOI: [10.1063/5.0205410](https://doi.org/10.1063/5.0205410). Abstract-level scope comparison only.

[R11] K. Lux-Gottschalk and P. D. L. Ritchie. *Uncertainty quantification for overshoots of tipping thresholds*. Earth System Dynamics 16, 1153-1168 (2025). DOI: [10.5194/esd-16-1153-2025](https://doi.org/10.5194/esd-16-1153-2025). [Official text](https://esd.copernicus.org/articles/16/1153/2025/).

[R12] P. Cessi. *A Simple Box Model of Stochastically Forced Thermohaline Flow*. Journal of Physical Oceanography 24(9), 1911-1920 (1994). DOI: [10.1175/1520-0485(1994)024<1911:ASBMOS>2.0.CO;2](https://doi.org/10.1175/1520-0485%281994%29024%3C1911%3AASBMOS%3E2.0.CO%3B2). [Original scan](https://webspace.science.uu.nl/~dijks101/EW1-CE/Cessi1994.pdf). Printed pp. 1912-1914, equations (2.3)-(2.8), and Section 3 checked.

[R13] M. Stastna and W. R. Peltier. *On box models of the North Atlantic thermohaline circulation: Intrinsic and extrinsic millennial timescale variability in response to deterministic and stochastic forcing*. Journal of Geophysical Research: Oceans 112(10) (2007). DOI: [10.1029/2006JC003938](https://doi.org/10.1029/2006JC003938). Section 3 checked for the exact model and finite-relaxation parameter sets.

[R14] P. A. Glendinning and D. J. W. Simpson. *Normal forms for saddle-node bifurcations: Takens' coefficient and applications in climate models*. Proceedings of the Royal Society A 478, 20220548 (2022). DOI: [10.1098/rspa.2022.0548](https://doi.org/10.1098/rspa.2022.0548). [Original preprint](https://arxiv.org/abs/2208.09633). Sections 7-9 checked for the same two-state Cessi model, the finite-temperature fold and the normal-form coefficients; the source audit records the precise comparison limits.

[N1] A. Tonnelier; H. Belmabrouk; D. Martinez. *Event-driven simulations of nonlinear integrate-and-fire neurons*. Neural Computation 19(12), 3226–3238 (2007). DOI: [10.1162/neco.2007.19.12.3226](https://doi.org/10.1162/neco.2007.19.12.3226). [Primary source](https://bipop.inrialpes.fr/publis/ToBeMa2007NC.pdf). Checked scope: §2, equations (9)–(10), threshold curve discussion; Appendix 5.1 equations (15)–(17); PDF pp4,7,8 visually checked.

[N2] B. Bezekci; V. N. Biktashev. *Strength-Duration relationship in an excitable medium*. Communications in Nonlinear Science and Numerical Simulation 80, 104954 (2020). DOI: [10.1016/j.cnsns.2019.104954](https://doi.org/10.1016/j.cnsns.2019.104954). [Primary source](https://empslocal.ex.ac.uk/people/staff/vnb262/publ/ists/ists.pdf). Checked scope: §1.3 equation (9), article abstract and conclusion; author PDF equation (9) on PDF page4.

[N3] Jeremiah H. Li; Felix X.-F. Ye; Hong Qian; Sui Huang. *Time-dependent saddle-node bifurcation: Breaking time and the point of no return in a non-autonomous model of critical transitions*. Physica D 395, 7–14 (2019). DOI: [10.1016/j.physd.2019.02.005](https://doi.org/10.1016/j.physd.2019.02.005). [Primary source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6836434/). Checked scope: Author full-text main sections, especially §3 equations (14),(24)–(26), Airy solution and pullback boundary.

[N4] Jielin Zhu; Rachel Kuske; Thomas Erneux. *Tipping Points Near a Delayed Saddle Node Bifurcation with Periodic Forcing*. SIAM Journal on Applied Dynamical Systems (2015). DOI: [10.1137/140992229](https://doi.org/10.1137/140992229). [Primary source](https://arxiv.org/html/1410.5101v2). Checked scope: §2 equations (2)–(4), §§3–5 key asymptotic equations and applications, conclusion.

[N5] Christoph Börgers; Jie Li; Nancy Kopell. *Approximate, not Perfect Synchrony Maximizes the Downstream Effectiveness of Excitatory Neuronal Ensembles*. Journal of Mathematical Neuroscience 4, article10 (2014). DOI: [10.1186/2190-8567-4-10](https://doi.org/10.1186/2190-8567-4-10). [Primary source](https://link.springer.com/article/10.1186/2190-8567-4-10). Checked scope: §§1–2 models; §3.3 Theorem2; §4 Theorem4 and §4.2 charge cutoff definition.

[N6] Christopher Beekmann; Kerstin Lux-Gottschalk. *Optimal Control of Nonautonomous Saddle Node Bifurcations*. arXiv:2607.10217 v1, 2026-07-11; no peer-reviewed publication asserted (2026). [Primary source](https://arxiv.org/pdf/2607.10217). Checked scope: Problem1 p4; Remark4.4 and Theorem4.8 pp19–20; §6 p28; keyword inspection of original40-page PDF; p28 visually checked.

[N7] Pan-Jun Kim. *Widespread quasi-steady state assumption in biological interaction modeling mischaracterizes system transitions*. arXiv:2605.28652 v1, 2026-05-27; no peer-reviewed publication asserted (2026). [Primary source](https://arxiv.org/pdf/2605.28652). Checked scope: Main pp1–5, equation(6) visually checked; Discussion pp17–18; SI §D opening and stated transition correction.

[N8] P. A. Glendinning; D. J. W. Simpson. *Normal forms for saddle-node bifurcations: Takens’ coefficient and applications in climate models*. Proceedings of the Royal Society A 478, 20220548 (2022). DOI: [10.1098/rspa.2022.0548](https://doi.org/10.1098/rspa.2022.0548). [Primary source](https://arxiv.org/html/2208.09633v1). Checked scope: §§7–9 full finite-temperature Cessi model, static folds and autonomous coefficients; §10.

[N9] Paul D. L. Ritchie; Joseph J. Clarke; Peter M. Cox; Chris Huntingford. *Overshooting tipping point thresholds in a changing climate*. Nature 592, 517–523 (2021). DOI: [10.1038/s41586-021-03263-2](https://doi.org/10.1038/s41586-021-03263-2). [Primary source](https://nora.nerc.ac.uk/id/eprint/530416/1/N530416PP.pdf). Checked scope: Main comparison Figures2–4; discussion PDF page8 including institutional cover, manuscript lines218–234; Box2/Table2.

[N10] Kerstin Lux-Gottschalk; Paul D. L. Ritchie. *Uncertainty quantification for overshoots of tipping thresholds*. Earth System Dynamics 16, 1153–1168 (2025). DOI: [10.5194/esd-16-1153-2025](https://doi.org/10.5194/esd-16-1153-2025). [Primary source](https://esd.copernicus.org/articles/16/1153/2025/). Checked scope: Original HTML §§2–5; scalar reduction, prescribed overshoot, parameter uncertainty and physical units.

[N11] Faure Ragani; Dijkstra. *Physical characterization of the boundary separating safe and unsafe AMOC overshoot behavior*. Earth System Dynamics 16, 1287–1301 (2025). DOI: [10.5194/esd-16-1287-2025](https://doi.org/10.5194/esd-16-1287-2025). [Primary source](https://esd.copernicus.org/articles/16/1287/2025/). Checked scope: Original HTML §§2–4, equations(11)–(16), global ocean model and local fold discussion.

[N12] Kestutis Pyragas; Augustinas P. Fedaravičius; Tatjana Pyragienė; Peter A. Tass. *Entrainment of a network of interacting neurons with minimum stimulating charge*. Physical Review E 102, 012221 (2020). DOI: [10.1103/PhysRevE.102.012221](https://doi.org/10.1103/PhysRevE.102.012221). [Primary source](https://med.stanford.edu/content/dam/sm/tass-lab/documents/tass-lab-Pyragas-PRE-2020.pdf). Checked scope: Author PDF abstract/introduction and publisher abstract/metadata; phase-reduction scope only.

[N13] Alessandro Astolfi. *Model Reduction by Moment Matching for Linear and Nonlinear Systems*. IEEE Transactions on Automatic Control 55(10), 2321–2336 (2010). DOI: [10.1109/TAC.2010.2046044](https://doi.org/10.1109/TAC.2010.2046044). [Primary source](https://spiral.imperial.ac.uk/server/api/core/bitstreams/e32b9da4-a95f-438d-9655-51788d6b662e/content). Checked scope: Original author PDF §§II-A,B; Proposition1; §II-C.2 prescribed eigenvalues; §II-C.7 Theorem6 positive diagonal realization; selected nonlinear statements.

[N14] Giordano Scarciotti; Alessandro Astolfi. *Data-driven model reduction by moment matching for linear and nonlinear systems*. Automatica 79, 340–351 (2017). DOI: [10.1016/j.automatica.2017.01.014](https://doi.org/10.1016/j.automatica.2017.01.014). [Primary source](https://spiral.imperial.ac.uk/server/api/core/bitstreams/6bb35006-6dd4-4ce3-8a95-0c02823c13b3/content). Checked scope: Original published 12-page PDF obtained; abstract/introduction, §2.1, §2.5 (printed p346), §3.4 final discussion and §4 (printed p350) read. The source is not merely abstract-level in the final audit. No claim of line-by-line exclusion of every theorem.

[N15] Xianwei Li; Changbin Yu; Huijun Gao. *Frequency-Limited H-infinity Model Reduction for Positive Systems*. IEEE Transactions on Automatic Control 60(4), 1093–1098 (2015). DOI: [10.1109/TAC.2014.2352751](https://doi.org/10.1109/TAC.2014.2352751). [Primary source](https://openresearch-repository.anu.edu.au/bitstreams/96d51ef4-eb48-4a84-8dd1-09147e97d026/download). Checked scope: Author original PDF §§I–II Problem1 and Theorem1; frequency-limited H-infinity error definition and positivity realization.

[N17] NIST Digital Library of Mathematical Functions. [Bessel recurrence and derivative identities, Section 10.6](https://dlmf.nist.gov/10.6); [Airy asymptotics, Section 9.7](https://dlmf.nist.gov/9.7). Standard identities and asymptotic forms only.

[NR1] Ritchie, Clarke, Cox, Huntingford. *Overshooting tipping point thresholds in a changing climate* (2021). DOI: [10.1038/s41586-021-03263-2](https://doi.org/10.1038/s41586-021-03263-2). [Primary source](https://nora.nerc.ac.uk/id/eprint/530416/1/N530416PP.pdf). Read scope: Accepted manuscript, discussion lines 218–235; Box 1/Table 1 (PDF p11, zero-based 10), visually checked; Box 2/Table 2; main local-driver mapping lines 98–107.

[NR2] Fredriksen, Eiselt, Good. *Exploring Global Temperature Oscillations Using a Generalized Linear Box Model* (2025). DOI: [10.1029/2024GL113994](https://doi.org/10.1029/2024GL113994). [Primary source](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024GL113994). Read scope: Official full HTML, sections 2–6, equations 1–5, data availability; author code release v1.0.0 model fit and fitting notebook.

[NR3] Börner, Dijkstra. *To tip or not to tip* (2026). DOI: [10.5194/esd-17-1671-2026](https://doi.org/10.5194/esd-17-1671-2026). [Primary source](https://esd.copernicus.org/articles/17/1671/2026/esd-17-1671-2026.html). Read scope: Official full HTML, CESM cases and Appendix B; Appendix B1 checked.

[NR4] Alkhayuon, Ashwin, Jackson, Quinn, Wood. *Basin bifurcations, oscillatory instability and rate-induced thresholds for AMOC in a global oceanic box model* (2019). DOI: [10.1098/rspa.2019.0051](https://doi.org/10.1098/rspa.2019.0051). [Primary source](https://arxiv.org/pdf/1901.10111). Read scope: Original author full PDF, sections 1–4, equations 4–9, bifurcation Table 2 and discussion of oscillatory recovery.

[NR5] Klose, Donges, Feudel, Winkelmann. *Rate-induced tipping cascades arising from interactions between the Greenland Ice Sheet and the Atlantic Meridional Overturning Circulation* (2024). DOI: [10.5194/esd-15-635-2024](https://doi.org/10.5194/esd-15-635-2024). [Primary source](https://esd.copernicus.org/articles/15/635/2024/esd-15-635-2024.html). Read scope: Official full HTML, equations 4–7 and 12–13, sections 3–4.

[NR6] Faure Ragani, Dijkstra. *Physical characterization of the boundary separating safe and unsafe AMOC overshoot behavior* (2025). DOI: [10.5194/esd-16-1287-2025](https://doi.org/10.5194/esd-16-1287-2025). [Primary source](https://esd.copernicus.org/articles/16/1287/2025/). Read scope: Official full HTML, piecewise-linear hosing protocols, salt-flux recovery mechanism, local fold equations 11–16.

[NR7] Lohmann, Ditlevsen. *Risk of tipping the overturning circulation due to increasing rates of ice melt* (2021). DOI: [10.1073/pnas.2017989118](https://doi.org/10.1073/pnas.2017989118). [Primary source](https://pmc.ncbi.nlm.nih.gov/articles/PMC7936283/). Read scope: Primary full text returned in search, abstract and ocean-forcing scenario descriptions; did not validate displayed oscillator equations.

[NR8] Stocker, Schmittner. *Influence of CO2 emission rates on the stability of the thermohaline circulation* (1997). DOI: [10.1038/42224](https://doi.org/10.1038/42224). [Primary source](https://www.nature.com/articles/42224). Read scope: Official publisher abstract only.

[NR9] Bochow et al.. *Overshooting the critical threshold for the Greenland ice sheet* (2023). DOI: [10.1038/s41586-023-06503-9](https://doi.org/10.1038/s41586-023-06503-9). [Primary source](https://www.nature.com/articles/s41586-023-06503-9). Read scope: Official publisher abstract and selected main text returned by search; full open failed.

[NR10] Munday et al.. *Risks of unavoidable impacts on forests at 1.5 °C with and without overshoot* (2025). DOI: [10.1038/s41558-025-02327-9](https://doi.org/10.1038/s41558-025-02327-9). [Primary source](https://nora.nerc.ac.uk/id/eprint/539468/1/N539468JA.pdf). Read scope: Published PDF main text, discussion, PRIME Methods on PDF p7 (zero-based 6), data/code availability; no exhaustive supplement read.

[NR11] Ravi Kumar K, Partha Sharathi Dutta. *Rate-induced tipping in savanna–forest ecosystems: effects of fast-varying fitness parameters in the framework of compactification* (2026). DOI: [10.1098/rspa.2025.0803](https://doi.org/10.1098/rspa.2025.0803). [Primary source](https://royalsocietypublishing.org/rspa/article-pdf/doi/10.1098/rspa.2025.0803/6139929/rspa.2025.0803.pdf). Read scope: Primary publisher PDF text from indexed pages 1,16,22; full open failed; abstract, woodland compactification equations (4.6), conclusion inspected.

[NR12] Deutloff, Held, Lenton. *High probability of triggering climate tipping points under current policies modestly amplified by Amazon dieback and permafrost thaw* (2025). DOI: [10.5194/esd-16-565-2025](https://doi.org/10.5194/esd-16-565-2025). [Primary source](https://esd.copernicus.org/articles/16/565/2025/esd-16-565-2025.html). Read scope: Official full HTML introduction and methods, sections 2.2–2.4 and discussion; dynamic triggering assumption stated in introductory paragraphs before section 2.

[NR13] Bathiany, Scheffer, van Nes, Williamson, Lenton. *Abrupt Climate Change in an Oscillating World* (2018). DOI: [10.1038/s41598-018-23377-4](https://doi.org/10.1038/s41598-018-23377-4). [Primary source](https://www.nature.com/articles/s41598-018-23377-4). Read scope: Original full text supplied by search: equations 1–3, periodic forcing and terrestrial vegetation discussion; direct open blocked.

[NR14] Menck, Heitzig, Marwan, Kurths. *How basin stability complements the linear-stability paradigm* (2013). DOI: [10.1038/nphys2516](https://doi.org/10.1038/nphys2516). [Primary source](https://www.pik-potsdam.de/members/kurths/recent-selected-publications/nphys2516.pdf). Read scope: Original published four-page PDF read, with particular attention to pp. 89–90, Fig. 1, forest–savanna example, invariant local stability coefficient, basin stability definition and Methods. Supplement not read..

[NR15] Thümler, Schröder, Timme. *Nonlinear and divergent responses of fluctuation-driven systems* (2022). DOI: [10.1016/j.ifacol.2022.11.061](https://doi.org/10.1016/j.ifacol.2022.11.061). [Primary source](https://cfaed.tu-dresden.de/files/user/chair_nd/CFND_Publications/Thuemler_IFAC_2022.pdf). Read scope: Original six-page PDF abstract/introduction, sections 2–4 and conclusion; formulas and model setting on printed pp. 255–257 visually checked from screenshots. Text extractor duplicated the first page, so reading scope does not imply clean complete PDF text extraction..

[NR16] Christian Grussler and Rodolphe Sepulchre. *Strongly unimodal systems* (2018 preprint). [Primary source](https://arxiv.org/abs/1811.03986). DOI: [10.48550/arXiv.1811.03986](https://doi.org/10.48550/arXiv.1811.03986). Scoped comparison: unimodal-output preservation, positivity and total positivity; no exhaustive priority claim.
