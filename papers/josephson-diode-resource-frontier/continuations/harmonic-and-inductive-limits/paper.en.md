# Harmonic, inductive and finite-device resource frontiers for Josephson diodes

4 December 2026 · cumulative research manuscript

## Abstract

The efficiency of a Josephson diode waveform does not by itself determine whether a finite circuit can supply a useful forward current. We study three distinct restrictions: harmonic degree, full-period squared phase slope with a static inductive constraint, and microscopic arm count at fixed Josephson energy. The harmonic and inductive results are retained in full. The new result solves the joint current/count problem for a specified finite circuit: each arm contains two equal positive sinusoidal Josephson energies, with freely chosen positive strength and phase shift. If $A$ and $B$ are the forward and reverse critical currents in energy units, $W$ is the total bare Josephson energy, and at most $m$ arms are allowed, a reverse/forward ratio at most $\delta\le1$ is possible precisely when $m\delta^2\ge1$. For $m\ge2$ in that feasible range the exact largest forward current is

$$
\frac{A_{\max}}W=
\frac{1+m\delta+\sqrt{(m-1)(m\delta^2-1)}}{m(1+\delta)^2}.
$$

The proof obtains an all-array inequality by combining a conserved square balance between microscopic cusps with a sharp bound on downward level-crossing multiplicity. A scalar phase-closure equation constructs an attaining finite positive array under the same count and energy constraints. The exact all-count supremum is $2\delta/(1+\delta)^2$, and the joint limit $m\delta^2\to s\ge1$ gives $A_{\max}/(\delta W)\to1+\sqrt{1-1/s}$. Thus the first feasible count and the count needed to recover the unrestricted leading current coefficient are different regimes. Every fixed attaining array has a smooth same-resource approximation, but the count bound is specific to the balanced endpoint kernel: an explicit two-arm weak-transparency family has efficiency tending to $1/3$ and excludes extension of the endpoint theorem to arbitrary transparencies. All statements concern static equilibrium critical currents in their declared classes, not switching dynamics or dissipated power.

## Reading map and contribution boundaries

Parts I--VII retain the complete earlier harmonic, static-inductive, critical-limit, endpoint-cusp, and finite-dimensional convex analysis. Their text is reproduced without deleting a mathematical statement or proof. Descriptions of questions left open there refer to the scope of those earlier parts. Part VIII adds the finite balanced-arm theorem and its consequences. It does not identify an arm count with a Fourier cutoff, and it imposes no simultaneous inductive or harmonic condition not included in its own model.

| Constraint | Object optimized | Established result retained or added |
|---|---|---|
| Finite Fourier degree | Efficiency and squared slope of a waveform | Parts I--II, V--VII: sharp endpoint, solved low orders, sharp limiting and cusp laws, unique finite optimizer |
| Static positive series inductance | Complete external-port response | Parts III--IV: exact feasible range, full slope frontier and distinct stability-margin supremum |
| Positive balanced microscopic arms, fixed total energy and count | Forward current at a reverse/forward ratio target | Part VIII: exact feasibility, joint finite-count/current boundary, and finite-array attainment |

The new physical consequence is a count obstruction that cannot be removed by rescaling the total junction energy. At efficiency $\eta$, this model requires at least $((1+\eta)/(1-\eta))^2$ balanced arms, each implemented by two ordinary junctions. The exact joint frontier quantifies the additional forward-current loss when count is only a finite multiple of this threshold. This addresses a finite-device feasibility question left unrestricted by the earlier synthesis theorems.

Fixed-kernel positive synthesis and the two-junction arm are established circuit ingredients. The separate earlier current-resource draft already proved the unrestricted-count leading law $A/W\sim2\delta$ at the balanced endpoint, as well as a sufficient $O(\delta^{-2})$ discretization scale for a fixed fraction of that current. Those statements are credited, not counted as new. Part VIII adds the universal finite-count converse, the full exact finite-$m$ boundary with matching hardware, the exact all-$\delta$ supremum, and the distinction between finite and diverging $m\delta^2$. The scope counterexample is included to keep the physical hypotheses explicit; harmonic cancellation itself is not a claimed innovation.

The physical normalization in Part VIII uses $\bar\Phi=\hbar/(2e)$: a phase derivative of an energy becomes electrical current after division by $\bar\Phi$. Earlier parts using the full flux quantum $\Phi_0$ retain their stated $2\pi/\Phi_0$ conversion. No fluctuation, finite-temperature, geometric-control, charging-energy, or dynamical claim is inferred from these static theorems. The article is a mathematical research draft, without a claim of external peer review or exhaustive priority certification.

---

## Complete retained text of Parts I--VII

# Critical harmonic budgets and the endpoint resource cusp in Josephson diode waveforms

29 November 2026 · complete research continuation

## Abstract of the continuation

Finite harmonic order and full-period mean-square phase slope constrain different aspects of a Josephson current waveform. The limit of large harmonic order at fixed efficiency does not control waveforms whose efficiency approaches the sharp harmonic endpoint. We resolve the entire critical regime. With $d=N+1$ and $s=d(1-\eta)/2$, the exact finite-degree slope minimum divided by $d$ converges to the minimum energy attained by a unique nonnegative bandlimited variational profile of prescribed mass. After centering at a peak and rescaling phase, all nearly optimal waveforms converge to that profile in mass and derivative energy. The resulting ratio to the unrestricted waveform bound is continuous, nonincreasing and strictly larger than one at every finite critical allowance. It equals $3\pi^2/20$ at the harmonic endpoint and tends to one as the allowance grows. At $s=1+\varepsilon$ we obtain explicit finite-order square-root and linear coefficients, with errors uniform in harmonic order. In the limiting frontier,

$$
F(1+\varepsilon)=\frac1{15}-\sqrt{\frac{\varepsilon}{525}}
+\frac{353}{19305}\varepsilon+O(\varepsilon^{3/2}).
$$

The finite-order theorem supplies a genuine globally range-constrained construction, including a proven zero of its nonnegative spectral polynomial. A separate convex reduction proves uniqueness of the original finite-order optimizer for every feasible efficiency, up to translation and orientation. These are static waveform statements. The mean-square slope corresponds to the mean square inverse differential inductance in the stated port coordinate; it is not identified with dissipated power or a junction-count budget.

## Reading this cumulative manuscript

Parts I--IV below reproduce the complete earlier manuscript, with its correct statements, proofs, numerical scope and references retained exactly. Their historical statements about what those parts do not cover remain correct descriptions of those parts. Parts V--VII provide the new critical-limit, endpoint-cusp and exact-convex-reduction results. In particular, the critical moving-endpoint regime left open in Part II is resolved here; an elementary formula for the arbitrary interior limiting profile and a closed formula for every finite high-order frontier remain unclaimed.

| Item | Earlier result retained | New result |
|---|---|---|
| Harmonic efficiency endpoint | Fejér bound and equality waveform | Uniform first and second resource coefficients on moving endpoint scales |
| Large cutoff | Fixed efficiency expansion | Entire critical curve $s=d(1-\eta)/2$ and exact finite-constraint recovery |
| Near optimal shape | Norm stability near the Fejér equality case | Unique critical profile, strong convergence of all near optimizers, optimal leading factor direction |
| Finite high-order problem | Explicit initial branch; full orders two and three | Exact convex reduction of the remaining branch and global uniqueness |
| Physical resource | Full-period squared phase slope, static-inductance results, and a tail certificate already implying a persistent critical penalty | The sharp critical resource function, optimizer structure, and uniform endpoint release law |

A qualitative persistent bandwidth penalty at fixed finite critical allowance already follows from the inherited finite-order tail certificate, Theorem F.4. The new contribution is its sharp variational frontier and shape convergence, not the bare existence of a positive penalty.

The classical Fejér factorization, positive polynomial cones, Poisson periodization, Bernstein bounds and sharp one-dimensional Gagliardo--Nirenberg reference inequality are attributed as tools. The added claims concern their application to the simultaneous nonnegativity, exact mean, exact peak and exact valley constraints of this problem. No global priority or external peer-review certification is asserted.

## Retained complete manuscript

# Sharp spectral and static-inductive resource frontiers for Josephson diodes

Research manuscript · 29 November 2026

## Abstract

We determine sharp restrictions on static Josephson diode efficiency when either a finite Fourier spectrum or a positive series inductance limits the current–phase relation. The spectral problem has complete closed solutions for two and three harmonics, an exact initial branch for every cutoff, and a sharp fixed-efficiency correction of order $1/N$ to the unrestricted mean-square slope minimum. For a smooth bare element with a globally single-valued static phase response through an inductance $L$, we solve the full external-port slope minimization problem at prescribed current range $S$ and efficiency $\eta$. With $r=LS/\Phi_0$, feasibility is exactly $\eta<1-r$. The resource frontier is specified by elementary integrals and unique scalar parameters; it includes clipped ascending arcs, a bottom plateau, and all equality cases. It diverges as $8/[9(1-r-\eta)]$, whereas the unconstrained resource remains finite at this efficiency. A separate sharp law bounds the minimum internal static Hessian margin by $1-r/(1-\eta)$. Constructive positive short-contact approximation proves that the slope frontier and margin supremum remain sharp for finite ideal arrays when component count and total bare strength may grow. The Fourier cutoff class and the finite-array class are distinct. The conclusions concern complete static phase branches and global CPR extrema; no dynamical switching, fixed-chip-cost, or experimental-optimality claim is made.

## Introduction and contribution boundaries

A large difference between the positive and negative extrema of a periodic current–phase relation (CPR) can be obtained by reshaping its harmonics. The corresponding engineering question is what resources, phase-coordinate conventions, and stability conditions must accompany that asymmetry. For a nonzero zero-mean response, write $M=\max I$, $B=-\min I$, $S=M+B$, and $\eta=(M-B)/S\ge0$. A harmonic count and an average squared derivative constrain different aspects of the same waveform. A series inductance adds a further restriction because the phase at the bare junction and the externally imposed port phase differ.

The relevant circuit ingredients are established. Interferometric diode models use nonsinusoidal junction CPRs [B-R2]. Double-Fourier engineering constructs prescribed Josephson energy profiles from phase-shifted nonlinear branches and already includes a discrete squared-slope objective on a selected plateau [B-R3]. The series phase map and the relation between its monotonicity and static circuit extrema are established [R1]. Recent measurements distinguish harmonics caused by metallic trace inductance from intrinsic tunnel-junction harmonics [R2]. These precedents motivate an exact question: at fixed $L$, full current range $S$, and true phase period $2\pi$, how asymmetric can a complete single-valued static response be, how much external-port slope resource is unavoidable, and can the bounds be approached in a specified positive circuit-element class?

We answer that question in Part III. The main physics result is a common fixed-parameter constraint, not a comparison of currents defined in different phase coordinates. Define

$$
r=\frac{LS}{\Phi_0},\qquad
\mathcal E_\phi=\frac{4\pi^2}{S^2}\frac1{2\pi}
\int_0^{2\pi}|J'(\phi)|^2\,d\phi,
$$

where $J$ is the loaded port CPR. Then every admissible complete branch satisfies

$$
\eta<1-r,\qquad
\mathcal E_\phi\ge\mathcal F\bigl((1-\eta)/2,r\bigr),\qquad
\mu<1-\frac{r}{1-\eta}.
$$

Here $\mu=\min_\theta(1+\ell I'(\theta))$, with $\ell=2\pi L/\Phi_0$, is a precisely defined static Hessian margin. The energy minimum and margin supremum are separate optimization problems. Part III gives the full function $\mathcal F$, rather than only its feasible set or a numerical relaxation. The proof treats arbitrary oscillatory competitors and identifies all extremizers in the closed $H^1$ class. A constructive density argument transfers sharpness to finite positive short-contact arrays with exact range and efficiency calibration. The number of elements and their total strength are deliberately unrestricted; they can increase substantially during approximation.

The resource penalty is observable in dimensionless design specifications even before approaching unit efficiency. For example, at $r=0.2$ and $\eta=0.79$, the unrestricted-spectrum, zero-inductance lower resource is $16.93122$, while the series-loaded complete-branch infimum is $93.88772$. A specification $\mathcal E_\phi\le20$ therefore remains compatible with the unrestricted waveform problem and is impossible in the stated series-loaded class. The minimum Hessian margin must also be below $0.047620$. These numbers follow from the analytic formulas, not from fitted experimental data. The sharpness theorem explains what additional circuit resources can approach the permitted frontier; it does not turn the excluded specification into a feasible one.

Part II solves a separate spectral-resource problem. For degree at most $N$, let $e_N(\eta)$ be the normalized slope minimum. The full functions are determined for $N=2$ and $N=3$ by explicit polynomials and nonnegative dual certificates. For every fixed $\eta<1$,

$$
e_N(\eta)=e_\infty(\eta)+\frac{C(\eta)}N+O_\eta(N^{-2}),
\qquad
C(\eta)=
\begin{cases}
(16+144\eta^2)/\pi^2,&\eta\le1/3,\\
128/[9\pi^2(1-\eta)^2],&\eta\ge1/3.
\end{cases}
$$

The construction retains exactly the prescribed efficiency after truncation and range normalization. The result does not cover a moving endpoint with $N(1-\eta)=O(1)$, and it does not give the entire finite-$N$ frontier for $N\ge4$. A finite number of short contacts usually has infinitely many harmonics, so neither $N$ nor its resource penalty can be read as a junction-count bound.

Part I retains the full harmonic and unrestricted-spectrum foundation: the all-order Fejér efficiency theorem and equality classification, sharp tail certificates, divisibility filtering, quantitative rigidity, the piecewise periodic $H^1$ resource frontier, exact-efficiency smooth approximation, and the limits of abstract two-response decompositions. The classical Fejér and Gagliardo–Nirenberg structures are explicit antecedents, not newly claimed general inequalities. Keeping the complete proofs also makes clear which hypotheses the later spectral and inductive arguments inherit.

### Relation to constrained variational and circuit literature

Gradient clipping and multiplier selection are classical methods. Cardone, Corbo Esposito, and Zhikov [R3] minimize a weighted derivative square with prescribed endpoint difference and a given position-dependent two-sided derivative bound. Their explicit solution clips a reciprocal weight at the derivative cap. The present problem instead couples a periodic return, an exact mean, prescribed minimum and maximum, and a one-sided cap, with unknown rising, falling, and stationary intervals. Its new assertions are the resulting full frontier, global equality classification, parameter transitions, and circuit consequences. The existence of a clipped profile or a dual certificate by itself is not the novelty claim.

The finite-dimensional positivity tools also have predecessors. The sine-sum positivity used in Part II is the classical Fejér–Jackson inequality [R4]. Nonnegative trigonometric interpolation and general convex formulations predate this work [R5]. The spectral contribution is the solved low-order branches and the matched sharp cutoff correction, rather than a reformulation as a cone program. Likewise, the short-contact atom and Fourier engineering architecture are inherited [B-R3]. The additional argument needed here is approximation in a derivative-controlling norm, preservation of strict static stability, and exact simultaneous calibration of current range and efficiency. Matching finitely many Fourier samples alone would not justify those conclusions.

Finally, CPR reconstruction can itself be sensitive to derivative constraints [R6]. A lower bound on a full-period squared slope is neither a measurement protocol nor an upper bound inferred from finitely many measured harmonics. The physically interpreted quantities in this paper use an explicitly stated phase, period, static branch, and current range. If a different coordinate, internal branch, or switching process is used, the appropriate conversion or model must be supplied first.

### Structure and notation

Part I uses labels B for the retained baseline theorems and equations. Part II uses theorem labels F and equation labels F.A, F.B, and so on. Part III uses I. Local polynomial parameters named $r$ in Part II are unrelated to the physical inductance parameter $r=LS/\Phi_0$ introduced afresh in Part III. Part IV gives fixed-parameter design comparisons and describes finite computational checks. All general conclusions follow from the written analytic proofs.

# Part I. Harmonic and unrestricted-spectrum foundations

## B1. Model, units, and scope

### B1.1. Mathematical setting

Fix a period $T>0$. Let $I$ be a real, continuous, nonzero, $T$-periodic function with zero mean:

$$
\frac1T\int_0^T I(x)\,dx=0.
$$

Define

$$
M=\max_x I(x),\qquad B=-\min_x I(x),\qquad S=M+B.
$$

Continuity, nontriviality, and the zero-mean condition imply $M,B>0$. Replace $I$ by $-I$ if necessary so that $M\ge B$. Throughout this part, the efficiency is nonnegative:

$$
\eta=\frac{M-B}{M+B}\in[0,1),\qquad
q=\frac{B}{S}=\frac{1-\eta}{2}\in(0,1/2].
\tag{B1}
$$

Harmonic analysis uses the normalized phase $\phi=2\pi x/T$, whereas the variational results retain $T$. A highest harmonic order at most $N$ means that, in the normalized phase coordinate,

$$
I(\phi)=\sum_{n=1}^N\{a_n\cos(n\phi)+b_n\sin(n\phi)\}.
\tag{B2}
$$

The number $N$ is not the number of junctions, the number of branches, or the number of nonzero Fourier coefficients in a general circuit.

### B1.2. Phase slope and its physical interpretation

For $I\in H^1_{\mathrm{per}}(0,T)$, use its continuous, absolutely continuous representative and define

$$
E[I]=\frac1T\int_0^T |I'(x)|^2\,dx,\qquad
\mathcal E[I]=\frac{T^2 E[I]}{S^2}.
\tag{B3}
$$

The quantity $\mathcal E$ is invariant under multiplication of the current by a nonzero constant and under a linear rescaling of the phase coordinate. When $x=\Theta$ is the physical phase difference across the port, the differential Josephson inductance satisfies

$$
L_J^{-1}(\Theta)=\frac{2\pi}{\Phi_0}\frac{dI}{d\Theta},\qquad
\left\langle(L_J^{-1})^2\right\rangle
=\left(\frac{2\pi}{\Phi_0}\right)^2E[I].
\tag{B4}
$$

Here $\Phi_0=h/(2e)$ is the full flux quantum, with $h$ the Planck constant and $e>0$ the elementary charge. If the reduced flux quantum $\hbar/(2e)$ is used instead, the prefactor in (B4) is its reciprocal. The average extends over the entire specified current–phase relation (CPR), including any intervals with negative slope. It is not a dissipated power, an energy expenditure, a stability criterion, or a time average during operation of a device.

The Haenel–Can model uses the phase $\phi_1$ across an individual junction in a branch. On the branch specified in that model, the port phase is $\Theta=n_1\phi_1$. Consequently, the mean-square slope with respect to the port phase is smaller by a factor of $n_1^2$ than the corresponding quantity in the $\phi_1$ coordinate, and the period becomes $2\pi n_1$. This coordinate conversion is necessary when interpreting an absolute device-resource bound.

All extrema in this part are global extrema of a specified CPR. Thermal activation, hysteresis, retrapping, alternating-current driving, nonzero current bias, and transitions between internal branches can alter the relation to experimentally measured switching currents. These effects are outside the present model.

## B2. The original optimization problem and related work

Haenel and Can [B-R1] constructed $N$ consecutive harmonics in a flux-tunable array and obtained the efficiency $(N-1)/(N+1)$. After equation (15) on page 3 of their original preprint, they reported numerical optimality checks only for $N\le5$. Section B3 resolves, for every $N$, the Fourier optimization problem specified by their equations (9)–(10). The attaining construction itself is already present in that work.

Seoane Souto, Leijnse, and Schrade [B-R2] studied interferometric diodes in microscopic junction models. The results here provide necessary conditions on the resources of a curve; they do not replace analyses of quantum dots, Andreev levels, or device dynamics. The geometric construction in Appendix II.3 of their author preprint and the abstract response-function question in Section B9 concern different classes of admissible components.

Bozkurt et al. [B-R3] used double-Fourier engineering to construct energy–phase relations. An individual branch can itself contain infinitely many harmonics. High efficiency with a small number of branches therefore does not violate a bound stated in terms of the highest harmonic order.

The analytic tools also have established antecedents. The Fejér extremal principle and Fejér–Riesz factorization are classical; page 760 of [B-R6] records the relevant kernel and extremal properties. Sharp one-dimensional Gagliardo–Nirenberg inequalities and their extremizers have been studied systematically, for example in [B-R4, B-R5]. The compact quadratic cap in Section B7 belongs to this classical structure. The specific scope of the present derivation is the complete periodic, piecewise boundary with prescribed positive and negative extrema and prescribed mean, together with the accompanying resource certificates. No claim is made to have originated these underlying inequalities.

## B3. Finite highest harmonic order: exact efficiency and all equality cases

**Theorem B.1 (optimality for every order).** For every nonzero real current of the form (B2), with $N\ge1$,

$$
M\le NB,\qquad \eta\le\eta_N:=\frac{N-1}{N+1}.
\tag{B5}
$$

Equality holds if and only if there is a point of maximum $\phi_0$ such that

$$
I(\phi)=B\{K_N(\phi-\phi_0)-1\},\qquad
K_N(t)=\frac1{N+1}\left|\sum_{j=0}^N e^{ijt}\right|^2.
\tag{B6}
$$

If the positive direction has not been fixed in advance, an overall minus sign must also be allowed.

**Proof.** Set $d=N+1$ and sample on the equally spaced grid through a point of maximum. None of the frequencies $1\le |n|\le N$ is divisible by $d$, so the sum over roots of unity gives

$$
\sum_{j=0}^{d-1}I(\phi_0+2\pi j/d)=0.
\tag{B7}
$$

The first term is $M$, and each of the remaining $N$ terms is at least $-B$. Thus $M\le NB$. Substitution into (B1) gives the efficiency bound.

If equality holds, then $Q=I+B\ge0$ vanishes at each of the other $N$ grid points. Its derivative also vanishes at every such point. Write $Q$ as a Laurent polynomial in $z=e^{i\phi}$ and multiply by $z^N$. The result is a nonzero ordinary complex polynomial of degree at most $2N$, with these $N$ distinct points on the unit circle as roots of multiplicity at least two. The polynomial $z^N K_N(\phi-\phi_0)$ has precisely the same $2N$ roots, counted with multiplicity. The two polynomials are therefore proportional. Their period averages, $B$ for $Q$ and $1$ for $K_N$, fix the proportionality constant as $B$.

Conversely, $K_N\ge0$, its mean is $1$, its maximum is $N+1$, and it vanishes at the nontrivial $d$th roots of unity. All these properties follow directly from (B6), and they verify equality. $\square$

For $N=1$, the result says that every nonzero single-harmonic curve is reciprocal, with $\eta=0$. The zero current is excluded because its efficiency is undefined.

## B4. Necessary certificates for unobserved higher harmonics

### B4.1. A sharp uniform-norm tail bound

**Theorem B.2 (sharp tail bound).** Suppose a continuous zero-mean current has the decomposition $I=J_N+R$, where $J_N$ is a zero-mean trigonometric polynomial of degree at most $N$ and $\|R\|_\infty\le\tau$. Then

$$
M\le NB+(N+1)\tau,\qquad
\eta\le\eta_N+\frac{2\tau}{S}.
\tag{B8}
$$

Consequently, if $\mathcal T_N^0$ denotes the space of zero-mean trigonometric polynomials of degree at most $N$, then

$$
\operatorname{dist}_\infty(I,\mathcal T_N^0)
\ge\frac{(M-NB)_+}{N+1}.
\tag{B9}
$$

**Proof.** Apply (B7) to $J_N$ on the grid through a point of maximum of $I$. This gives

$$
M\le NB+\sum_jR(\phi_0+2\pi j/d)\le NB+d\tau.
$$

The efficiency estimate follows from

$$
\eta-\eta_N=\frac{2(M-NB)}{dS}.
$$

Taking the infimum over $J_N$ gives (B9). The proof does not require $J_N$ to be nonzero.

Sharpness of the constants is attained even by a single harmonic strictly above the cutoff. Choose any $B_0>0$ and $0<\tau\le B_0/(2d)$, and set

$$
I(\phi)=B_0\{K_N(\phi)-1\}+\tau\cos(d\phi).
\tag{B10}
$$

For $\phi\notin2\pi\mathbb Z$,

$$
I+B_0-\tau=(1-\cos(d\phi))
\left\{\frac{B_0}{d(1-\cos\phi)}-\tau\right\}\ge0.
\tag{B11}
$$

At zero phase, the expression is defined by continuity and equals $dB_0$. Since $1-\cos\phi\le2$, the term in braces is nonnegative. At every other $d$th root of unity, the expression is zero. Using also $K_N\le d$ and $\cos(d\phi)\le1$, we obtain

$$
B=B_0-\tau,\qquad M=NB_0+\tau,\qquad S=dB_0.
$$

Both inequalities in (B8) are therefore equalities. Neither $d$ nor $2$ in those inequalities can be replaced by a smaller universal constant. $\square$

### B4.2. Divisibility as a frequency filter

**Proposition B.3.** For any continuous zero-mean current and any integer $d\ge2$, define

$$
A_dI(\theta)=\sum_{j=0}^{d-1}I(\theta+2\pi j/d).
$$

Then

$$
M\le(d-1)B+\max_\theta A_dI(\theta).
\tag{B12}
$$

**Proof.** Expand the sum at a point where $I$ attains its maximum. The remaining $d-1$ terms are at least $-B$. $\square$

If the Fourier series is absolutely convergent, then

$$
A_dI(\theta)=d\sum_{\ell\ne0}\widehat I_{\ell d}e^{i\ell d\theta}.
\tag{B13}
$$

Thus only frequencies divisible by $d$ contribute to this certificate. In particular, if all such frequencies are absent, then $M\le(d-1)B$. Applying the same argument to $-I$ gives the reverse-direction bound. For $d=2$, a current containing only odd harmonics therefore satisfies $M=B$. This is not a bound based only on the number of nonzero harmonics.

## B5. Quantitative rigidity near the optimal waveform

**Theorem B.4.** Under the hypotheses of Theorem B.1, let $\phi_0$ be a point of maximum, set $d=N+1$, and define

$$
\delta=\frac{NB-M}{dB}
=\frac{\eta_N-\eta}{1-\eta}.
$$

Use the normalized measure $d\phi/(2\pi)$ for all norms. Put

$$
f(\phi)=\frac{I(\phi)}B-\{K_N(\phi-\phi_0)-1\}.
$$

Then

$$
\|f\|_1\le2\sqrt\delta,\qquad
\|f\|_\infty\le d\sqrt\delta,\qquad
\|f\|_2\le\sqrt{2d\delta}.
\tag{B14}
$$

The square-root order of the deficit cannot in general be replaced by a higher power. We do not assert simultaneous optimality of all three constants.

**Proof.** Classical Fejér–Riesz factorization gives $1+I/B=|P|^2$, where the coefficient vector $a\in\mathbb C^d$ of $P$ satisfies $\|a\|=1$. For completeness, multiply a nonnegative Laurent polynomial of actual degree $\ell$ by $z^\ell$. Its roots off the unit circle occur in reciprocal-conjugate pairs $\alpha,1/\bar\alpha$, and every root on the unit circle has even multiplicity. Selecting half of the roots in this factorization gives a spectral factor of degree $\ell$; positivity at a point where the polynomial is nonzero fixes a positive proportionality factor. Padding with zeros gives a coefficient vector in $\mathbb C^d$.

Let $u$ be the unit coefficient vector generating $K_N(\phi-\phi_0)$. Adjust the overall phase of $P$ so that

$$
\langle a,u\rangle=\sqrt{1-\delta}.
$$

Parseval's identity and Cauchy–Schwarz imply

$$
\||P|^2-|P_u|^2\|_1
\le\|P-P_u\|_2\|P+P_u\|_2
=2\sqrt\delta.
$$

The Hermitian matrix $aa^*-uu^*$ has rank at most two, with nonzero eigenvalues $\pm\sqrt\delta$ when $\delta>0$; it is zero when $\delta=0$. Evaluating its quadratic form on the vector $(1,e^{-i\phi},\ldots,e^{-iN\phi})$, whose squared norm is $d$, gives the uniform-norm bound. Finally,

$$
\|f\|_2^2\le\|f\|_1\|f\|_\infty
$$

gives the $L^2$ estimate.

To show sharpness of the exponent, take $N=2$ and

$$
a(t)=\cos t\frac{(1,1,1)}{\sqrt3}
+\sin t\frac{(1,-2,1)}{\sqrt6},
\qquad I_t=|P_t|^2-1.
$$

For sufficiently small $|t|$, all coefficients are positive, so a maximum occurs at $0$. The first and last coefficients are equal, and

$$
P_t=e^{i\phi}(a_1+2a_0\cos\phi)
$$

still has zeros on the unit circle. Therefore

$$
B=1,\qquad M=2-3\sin^2t,\qquad \delta=\sin^2t.
$$

The first complex Fourier coefficient is

$$
\widehat I_t(1)=\frac23\cos(2t)-\frac{\sqrt2}{6}\sin(2t).
$$

Its difference from the corresponding coefficient of $K_2-1$ has a nonzero term of first order in $t$. The absolute value of this Fourier-coefficient difference is at most the $L^1$ distance. Hence $\|f_t\|_1\ge c|t|$ for some $c>0$ and sufficiently small $|t|$. $\square$

## B6. The complete phase-slope boundary without a harmonic cutoff

**Theorem B.5 (sharp variational boundary at fixed efficiency).** Every $H^1$ current satisfying the assumptions in Section B1 obeys

$$
\boxed{\mathcal E[I]\ge e(\eta):=
\begin{cases}
4(1+3\eta^2),&0\le\eta\le1/3,\\[2pt]
\dfrac{32}{9(1-\eta)},&1/3\le\eta<1.
\end{cases}}
\tag{B15}
$$

An equality case exists for every $\eta$. Up to translation, overall amplitude, and the choice of orientation, all equality cases are the following curves. Place the maximum at $0$, use $x\in[-T/2,T/2]$, and write $I_*=S(y_*-q)$.

For the low-efficiency branch, $1/3\le q\le1/2$,

$$
y_*(x)=1+(6q-4)t+(3-6q)t^2,
\qquad t=2|x|/T.
\tag{B16}
$$

For the high-efficiency branch, $0\lt q\le1/3$,

$$
a=\frac{3qT}{2},\qquad
y_*(x)=\left(1-\frac{|x|}{a}\right)_+^2.
\tag{B17}
$$

The two formulas agree at $q=1/3$. On the high-efficiency branch, the negative-current plateau $I_*=-B$ has length

$$
T-2a=T(1-3q)=\frac T2(3\eta-1).
\tag{B18}
$$

In the coordinate with $T=2\pi$, write $\mathcal R=E/S^2$. Then (B15) becomes

$$
\mathcal R_{\min}(\eta)=
\begin{cases}
(1+3\eta^2)/\pi^2,&0\le\eta\le1/3,\\[2pt]
8/[9\pi^2(1-\eta)],&1/3\le\eta<1.
\end{cases}
\tag{B19}
$$

### B6.1. Complete proof on the low-efficiency branch

There are two arcs from a chosen maximum to a chosen minimum. Denote their lengths by $a_0,b_0>0$, with $a_0+b_0=T$, and parameterize each from $M$ to $-B$. Put $D=M-B$ and

$$
c=\frac{3TD}{a_0^3+b_0^3}.
$$

On an arc of length $l\in\{a_0,b_0\}$, define

$$
Q_l(s)=M-\frac{S}{l}s+c\,s(s-l).
\tag{B20}
$$

The two pieces form a continuous periodic function $Q$. Its endpoint values agree with those of $I$, and

$$
\int_0^TQ=\frac{TD}{2}-\frac c6(a_0^3+b_0^3)=0.
$$

Let $w=I-Q$. It vanishes at the endpoints of both arcs and has zero integral over the period. Integration by parts on the two arcs gives

$$
\int Q'w'=-2c\int w=0,
$$

and hence

$$
E[I]=E[Q]+\frac1T\int|w'|^2.
\tag{B21}
$$

Direct integration of $Q_l'$ yields

$$
E[Q]=\frac{S^2}{a_0b_0}
+\frac{3TD^2}{a_0^3+b_0^3}
=\frac{S^2}{T^2}
\left\{\frac1z+\frac{3\eta^2}{1-3z}\right\},
\qquad z=\frac{a_0b_0}{T^2}\in(0,1/4].
\tag{B22}
$$

For $0\le\eta\le1/3$, the expression in braces decreases on $0\lt z\le1/4$: its derivative is

$$
-z^{-2}+9\eta^2(1-3z)^{-2}\le0,
$$

because $(3+3\eta)z\le1$. The decrease is strict for $z<1/4$, including when $\eta=1/3$. The minimum is therefore attained at $a_0=b_0=T/2$ and has value $4+12\eta^2$.

At this choice of arc lengths, (B20) becomes exactly (B16). For $q\in[1/3,1/2]$, the profile $y_*$ decreases monotonically from $1$ to $0$ and has mean $q$. It is therefore admissible for the original extremal constraints. The identity (B21) and the strict decrease in $z$ also establish the asserted classification of all equality cases on this branch.

### B6.2. Complete proof and stability on the high-efficiency branch

If $q\le1/3$, then $a\le T/2$. The profile (B17) satisfies $0\le y_*\le1$, has maximum $1$ and minimum $0$, and obeys

$$
\frac1T\int y_*=\frac{2a}{3T}=q.
$$

Translate any competing curve so that a point of maximum is at $0$, and set $w=I-I_*$ and $P=\{|x|\ge a\}$. Then $w(0)=0$ and $\int w=0$. On $P$, one has $w=I+B\ge0$. Within the nonzero support and away from the peak, (B17) satisfies $I_*''=2S/a^2$. The derivative is continuous and zero at the edges of the support. The jump in derivative at the peak contributes a boundary term multiplied by $w(0)=0$, and thus makes no contribution. Consequently,

$$
\int I_*'w'=\frac{2S}{a^2}\int_Pw\ge0.
$$

Expanding the square gives the stronger, exact certificate

$$
E[I]-E[I_*]
=\frac1T\int|w'|^2+\frac{4S}{Ta^2}\int_Pw.
\tag{B23}
$$

Moreover,

$$
E[I_*]=\frac{8S^2}{3Ta}
=\frac{16S^3}{9BT^2},
$$

which gives the second branch of (B15) after normalization. Equality forces $w'=0$; together with $w(0)=0$, this implies $w=0$ and proves uniqueness.

The certificate (B23) also gives quantitative stability on the high-efficiency branch. For any $T$-periodic $H^1$ function with $w(0)=0$, Cauchy–Schwarz on the two arcs gives

$$
\|w\|_\infty^2\le\frac T4\int|w'|^2.
$$

Thus

$$
\frac{\|I-I_*\|_\infty}{S}
\le\frac12\sqrt{\mathcal E[I]-e(\eta)}.
\tag{B24}
$$

At $\eta=1/3$, the plateau has measure zero, so the second term in (B23) vanishes. The argument therefore includes the joining point.

## B7. Exact relation to classical inequalities

For the nonnegative function $u=I+B$, one has $\|u\|_\infty=S$ and $\int u=BT$. Cut the periodic interval at a zero of $u$ and extend by zero to the real line. The high-efficiency branch of (B15) is equivalent to

$$
\|u\|_\infty^3\le\frac9{16}
\left(\int_{\mathbb R}u\right)
\left(\int_{\mathbb R}|u'|^2\right).
\tag{B25}
$$

This is a sharp one-dimensional inequality of Gagliardo–Nirenberg type, and its quadratic-cap extremizer is an established analytic structure [B-R4, B-R5]. When $q>1/3$, the real-line extremizer would need support longer than the prescribed period. The prescribed minimum prevents its realization on that period, and the complete boundary is instead given by (B16). The two-arc quadratic completion of the square in Section B6 proves this finite-period branch directly, without treating (B25) as an unproved input.

At $\eta=1/3$, the boundary (B15) and its first derivative are continuous. Both one-sided second derivatives are $24$, whereas the one-sided third derivatives are $0$ and $108$. The boundary is therefore $C^2$ but not $C^3$. This regularity statement follows by differentiation of the displayed formulas; it is not a statement about a thermodynamic phase transition.

## B8. Smooth approximation and the distinction between the two resources

### B8.1. The infimum in the smooth class

The profiles (B16)–(B17) have a nonzero jump in their one-sided slopes at the peak. They belong to $H^1$ but not to $C^1$. The equality classification therefore implies that equality in (B15) is not attained by a smooth nonzero CPR.

**Proposition B.6.** For each fixed $\eta\in[0,1)$, there is a sequence of zero-mean trigonometric polynomials whose efficiencies are exactly $\eta$ and whose normalized phase-slope resources tend to $e(\eta)$. Thus the infimum in the smooth class is still (B15), although the highest harmonic order is not fixed.

**Proof.** Take the extremal family $I_\xi$ with $S=1$, with $\xi$ varying in a compact interval near the fixed target $\eta$. The explicit formulas show that this family is continuous in both $H^1$ and the uniform norm. Convolution with Fejér kernels produces zero-mean trigonometric polynomials $J_{m,\xi}$. Convergence in both norms is uniform on this compact family. Efficiency is a continuous function of the maximum and minimum of a nonzero continuous function, so

$$
\eta(J_{m,\xi})\longrightarrow\xi
$$

uniformly in $\xi$.

If $\eta>0$, choose parameters on both sides of $\eta$ and apply the intermediate value theorem. For all sufficiently large $m$, there is $\xi_m$ with

$$
\eta(J_{m,\xi_m})=\eta.
$$

Uniform convergence implies $\xi_m\to\eta$. Rescale the full current range to $S=1$. The resulting $H^1$ convergence gives convergence of the normalized resource to $e(\eta)$. If $\eta=0$, the extremal triangular wave is antiperiodic under a half-period shift. Fejér convolution preserves this property, so every nonzero approximant has exactly $M=B$. $\square$

This proposition concerns approximation in a function space. It is not an exact realization theorem for specified materials or finite circuits.

### B8.2. Optimal harmonic order does not imply optimal phase slope

In the standard $2\pi$ phase coordinate, a Fejér extremizer has $S=dB$. Its Fourier coefficients in (B6) and Parseval's identity give

$$
\mathcal R_{\mathrm F}
=\frac{2}{d^4}\sum_{n=1}^{d-1}n^2(d-n)^2
=\frac{d-d^{-3}}{15}.
\tag{B26}
$$

Here the finite-sum identity is

$$
\sum_{n=1}^{d-1}n^2(d-n)^2=\frac{d(d^4-1)}{30}.
$$

For $N\ge2$, comparison at the same efficiency $\eta_N=1-2/d$ yields

$$
\frac{\mathcal R_{\mathrm F}}{\mathcal R_{\min}(\eta_N)}
=\frac{3\pi^2}{20}(1-d^{-4})
\longrightarrow\frac{3\pi^2}{20}\approx1.48044.
\tag{B27}
$$

Thus the finite-cutoff shape that maximizes efficiency has a quantifiable slope cost relative to the minimum available with unrestricted harmonics. This comparison by itself does not determine the full joint optimum under simultaneous constraints on a fixed finite $N$ and on the slope budget.

## B9. Reciprocity of constituent responses alone gives no junction-count bound

**Proposition B.7 (representation by two odd responses).** Given any zero-mean trigonometric polynomial (B2), and any phase offset $\alpha$ satisfying $\sin(n\alpha)\ne0$ for $1\le n\le N$, there are two odd trigonometric polynomials $F,G$ such that

$$
I(\phi)=F(\phi)+G(\phi+\alpha).
\tag{B28}
$$

One explicit choice is

$$
G(t)=\sum_{n=1}^N\frac{a_n}{\sin(n\alpha)}\sin(nt),\qquad
F(t)=\sum_{n=1}^N[b_n-a_n\cot(n\alpha)]\sin(nt).
\tag{B29}
$$

**Proof.** Expand $\sin(n(\phi+\alpha))$ term by term to obtain (B2). Both constituent functions are odd, so each has positive and negative global extrema of equal magnitude. Their individual periodic potentials can be chosen even. $\square$

For example, take $N=4$, $\alpha=\pi/10$, and $I=K_4-1$. Then $a_n=2(1-n/5)$ and $b_n=0$, all denominators are nonzero, and the resulting efficiency is $3/5>1/2$. More generally, taking $I=K_N-1$ makes the efficiency of the superposition of two abstract reciprocal responses tend to $1$.

This observation rules out a universal bound on the number of response functions derived solely from the oddness of each constituent CPR. A response with arbitrary Fourier coefficients need not be realizable by one specified single-channel quantum point contact (QPC) or one microscopic junction. Counting an entire complex composite circuit as one response can conceal its actual component count. The proposition is therefore not a counterexample to the QPC numerical results of [B-R2], and it does not establish that two ordinary junctions can approach an ideal diode arbitrarily closely. A hardware-count bound must retain the microscopically allowed CPR class, its parameter restrictions, and the actual number of components.

## B10. Necessary conditions that can be used directly

If the full CPR is known and the physical assumptions in Section B1 apply, a target efficiency gives the following necessary conditions. The normalization of $\mathcal E$ is specified in (B3).

| Target efficiency $\eta$ | Minimum possible finite highest harmonic order | Minimum unrestricted-spectrum slope resource $e(\eta)$ |
| :---: | :---: | :---: |
| $1/2$ | $3$ | $64/9$ |
| $4/5$ | $9$ | $160/9$ |
| $9/10$ | $19$ | $320/9$ |
| $99/100$ | $199$ | $3200/9$ |

The harmonic-order requirement follows from $N\ge(1+\eta)/(1-\eta)$. For a real curve without an exact cutoff, use (B8)–(B9) instead of applying the integer-order bound directly. Measuring a finite set of Fourier coefficients generally gives only a lower bound on the full-spectrum slope resource. Without a controlled tail, the truncated estimate is not an upper bound on the full-spectrum resource.

On the high-efficiency branch, $e(\eta)\asymp(1-\eta)^{-1}$. The corresponding lower bound on the root-mean-square inverse inductance grows as $(1-\eta)^{-1/2}$, provided that the actual port-phase period and the full current range $S$ are fixed. If $S$, the period, or the phase coordinate also changes, the interpretation must be made using (B3)–(B4).

## B11. Scope of the baseline results

This part establishes three distinct resource statements: the exact bound on the highest harmonic order, its sharp correction in the presence of a bounded tail, and the complete mean-square phase-slope boundary without a harmonic cutoff. The proofs do not replace global extrema with finite sampling or infer general theorems from numerical examples.

The accompanying computations check rational and polynomial identities, give numerical diagnostics for finite Fourier examples, verify the explicit variational equality cases, and generate figures. Numerical diagnostics address selected instances. Sharpness, the full parameter ranges, and the function-space statements are established by the proofs above.

These baseline results do not establish realization of every mathematical extremizer in a specified microscopic Josephson model. They do not determine the full joint boundary for arbitrary fixed finite harmonic order and slope resource, and they do not give a complete device optimum in the presence of thermal noise, branch stability constraints, finite geometric inductance, or experimental measurement errors. The classical Fejér and Gagliardo–Nirenberg extremal principles remain essential antecedents of the analysis.

## Baseline figure: the two resource constraints

![Sharp resource boundary, equality profiles, and the Fejér cost. The blue curve in the upper panel is given by (B15), open points are numerical diagnostics for finite-dimensional discretizations, and filled orange points are the analytic resource values of Fejér curves. The middle panel shows the normalized equality profiles (B16)–(B17). The lower panel is given by (B27). The discrete points and plots do not replace the proofs.](figures/baseline_resource_boundary.png)

## References for Part I

**[B-R1]** R. Haenel and O. Can. *Superconducting diode from flux biased Josephson junction arrays*. arXiv:2212.02657v1 (2022). Preprint. The cited version is the author preprint; a subsequent journal publication is not assumed here. <https://arxiv.org/abs/2212.02657>; <https://arxiv.org/pdf/2212.02657>.

**[B-R2]** R. Seoane Souto, M. Leijnse, and C. Schrade. *Josephson Diode Effect in Supercurrent Interferometers*. Physical Review Letters **129**, 267702 (2022). DOI: <https://doi.org/10.1103/PhysRevLett.129.267702>. Complete author preprint and appendices: <https://arxiv.org/abs/2205.04469>; <https://arxiv.org/html/2205.04469v1>. Statements about the scope of the appendices refer to the author version.

**[B-R3]** A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov. *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*. SciPost Physics **15**, 204 (2023). DOI: <https://doi.org/10.21468/SciPostPhys.15.5.204>. Source versions: the complete author manuscript arXiv:2307.04830v4 and the relevant sections of the final published version in the Delft institutional repository. <https://arxiv.org/pdf/2307.04830>; <https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf>.

**[B-R4]** J. H. Petersson. *Best constants for Gagliardo–Nirenberg inequalities on the real line*. Nonlinear Analysis: Theory, Methods & Applications **67**(2), 587–600 (2007). DOI: <https://doi.org/10.1016/j.na.2006.06.002>. The bibliographic record and abstract provide context; no dependence on an unexamined full-text statement is required. The constant used here is proved directly in Section B6.

**[B-R5]** V. H. Nguyen. *A mass transportation proof of the sharp one-dimensional Gagliardo–Nirenberg inequalities*. Journal of the Mathematical Society of Japan **73**(2), 633–647 (2021). DOI: <https://doi.org/10.2969/jmsj/82258225>. The publisher's bibliographic record and abstract provide an entry point to the related literature. We do not assert that this reference explicitly covers the precise $L^\infty$ endpoint used here; the proof above is independent.

**[B-R6]** R. Andreani and D. K. Dimitrov. *An extremal nonnegative sine polynomial*. Rocky Mountain Journal of Mathematics **33**(3), 759–774 (2003). Full text from the authors' institution: <https://www.ime.unicamp.br/~andreani/papers/andr.pdf>. Page 760 reviews the classical Fejér extremal principle and Fejér–Riesz representation. These classical results are not attributed as original discoveries to the authors of that review.

# Part II. Finite Fourier cutoff and the sharp resource correction

## F1. Definitions and main results

Work on a period of length $2\pi$. Write

$$
I(x)=\sum_{n=1}^{N}(a_n\cos nx+b_n\sin nx),\qquad
E(I)=\frac1{2\pi}\int_{-\pi}^{\pi}|I'(x)|^2\,dx.
$$

After orientation and amplitude normalization, require

$$
\max I=\frac{1+\eta}{2},\qquad
\min I=-\frac{1-\eta}{2},\qquad 0\le\eta<1.
$$

The full range is one. Define $E_N(\eta)$ as the minimum of $E(I)$ over this set; define it as $+\infty$ when the set is empty. Theorem B.1 proves feasibility exactly when $0\le\eta\le(N-1)/(N+1)$. Define

$$
e_N(\eta)=4\pi^2E_N(\eta).
$$

This is precisely the original invariant $T^2\langle |I'|^2\rangle/(\max I-\min I)^2$, for any period $T$ after changing coordinates.

Put

$$
S_o(N)=\sum_{\substack{1\le n\le N\\n\text{ odd}}}\frac1{n^2},\quad
S_e(N)=\sum_{\substack{1\le n\le N\\n\text{ even}}}\frac1{n^2},\quad r_N=\frac{S_e(N)}{S_o(N)}.
$$

**Theorem F.1 — an exact finite-cutoff branch.** For $N\ge2$ and $0\le\eta\le r_N$,

$$
E_N(\eta)=\frac18\left\{\frac1{S_o(N)}+\frac{\eta^2}{S_e(N)}\right\}. \tag{F.A1}
$$

Apart from translation and orientation, the unique minimizer is

$$
I_{N,\eta}(x)=\frac1{2S_o(N)}\sum_{n\text{ odd}}\frac{\cos nx}{n^2}
+\frac{\eta}{2S_e(N)}\sum_{n\text{ even}}\frac{\cos nx}{n^2}. \tag{F.A2}
$$

The branch has a larger, explicitly characterizable positivity interval. Define

$$
O_N(x)=S_o(N)^{-1}\sum_{n\text{ odd}}\frac{\cos nx}{n^2},\quad
V_N(x)=S_e(N)^{-1}\sum_{n\text{ even}}\frac{\cos nx}{n^2},
$$

$$
h_N=\inf_{0\lt x<\pi}\frac{1+O_N(x)}{1-V_N(x)}. \tag{F.A3}
$$

Then $r_N\le h_N\le(N-1)/(N+1)$, and (F.A1)–(F.A2) hold throughout $0\le\eta\le h_N$. The quotient has a well-defined finite one-sided limit at $\pi$; at zero it diverges. This is a finite algebraic positivity test after writing $u=\cos x$, not a claim that the entire remaining frontier has been solved for arbitrary $N$.

**Theorem F.2 — complete two- and three-harmonic frontiers.** For $N=2$,

$$
E_2(\eta)=\frac18+\frac{\eta^2}{2},\qquad 0\le\eta\le\frac14. \tag{F.B1}
$$

For $1/4\le\eta\le1/3$, let

$$
r=\frac{\eta-1-\sqrt{1-3\eta}}{1+\eta}\in[-1,-1/2].
$$

Then

$$
E_2(\eta)=\frac{1/2+2r^2}{(1-r)^4},\qquad
I(x)=\frac{(\cos x-r)^2}{(1-r)^2}-\frac{1-\eta}{2}. \tag{F.B2}
$$

For $N=3$, put $\eta_*=(\sqrt{10}-1)/5$. Then

$$
E_3(\eta)=\frac9{80}+\frac{\eta^2}{2},\qquad 0\le\eta\le\eta_*. \tag{F.B3}
$$

For $\eta_*\le\eta\le1/2$, let

$$
r=\frac{2\eta-1-\sqrt{1-2\eta}}{2\eta}\in[1-\sqrt{10}/2,0].
$$

Then

$$
E_3(\eta)=\frac{8r^4-32r^3+76r^2-56r+17}{64(1-r)^4}, \tag{F.B4}
$$

$$
I(x)=\frac{(1+\cos x)(\cos x-r)^2}{2(1-r)^2}-\frac{1-\eta}{2}. \tag{F.B5}
$$

The displayed curves are the unique minimizers up to translation and orientation. Their minima can split into several points; no monotonicity assumption is imposed on competitors.

**Theorem F.3 — sharp finite-cutoff cost.** For every fixed $0\le\eta<1$, as $N\to\infty$,

$$
e_N(\eta)=e_\infty(\eta)+\frac{C(\eta)}{N}+O_\eta(N^{-2}), \tag{F.C1}
$$

where the original continuum boundary is

$$
e_\infty(\eta)=
\begin{cases}4(1+3\eta^2),&0\le\eta\le1/3,\\
32/[9(1-\eta)],&1/3\le\eta<1,
\end{cases}
$$

and the new coefficient is

$$
\boxed{C(\eta)=
\begin{cases}
(16+144\eta^2)/\pi^2,&0\le\eta\le1/3,\\
128/[9\pi^2(1-\eta)^2],&1/3\le\eta<1.
\end{cases}} \tag{F.C2}
$$

The high-efficiency remainder is uniform on compact subsets of $1/3\le\eta<1$, including the left endpoint. The low-efficiency remainder is uniform on every $0\le\eta\le1/3-\epsilon$. No uniform assertion is made when efficiency approaches one with $N$, or across a shrinking neighborhood of $\eta=1/3$.

**Theorem F.4 — an explicit finite-$N$ lower certificate.** Let $1/3\le\eta<1$, $q=(1-\eta)/2$, and $a=3\pi q$. Every feasible degree-$N$ current satisfies

$$
e_N(\eta)\ge e_\infty(\eta)
+\frac{32}{a^2}\sum_{n>N}\frac{(1-\operatorname{sinc}(na))^2}{n^2}. \tag{F.D1}
$$

The right-hand increment is strictly positive. It is computable using only $N$ elementary terms: if

$$
c_n(q)=\frac4{\pi a n^2}\left(1-\frac{\sin na}{na}\right),\qquad
E_\infty(q)=\frac4{9\pi^2q},
$$

then the same lower bound is

$$
E_N(\eta)\ge2E_\infty(q)-\frac12\sum_{n=1}^N n^2c_n(q)^2. \tag{F.D2}
$$

These are necessary resource bounds for the mathematical current class; they do not assert that an arbitrary microscopic junction family attains the curves.

## F2. Existence and the elementary sine lemma

The feasible set with range one has bounded coefficients (each is an integral of a function bounded by one). Its conditions are closed under coefficient convergence; hence it is compact and its energy attains a minimum. Feasibility throughout the allowed interval follows, for example, by a continuous interpolation from a single cosine to the normalized Fejér extremizer, followed by range normalization and the intermediate value theorem. Endpoint feasibility and impossibility outside the interval are already established in Part I. For $N=1$, only $\eta=0$ is feasible and $E_1(0)=1/8$.

We use the classical Fejér–Jackson inequality, with a short self-contained proof here:

$$
\mathcal S_N(x)=\sum_{n=1}^N\frac{\sin nx}{n}>0\quad(0\lt x<\pi). \tag{F.L1}
$$

Induct on $N$. The assertion for $N=1$ is immediate. If $\mathcal S_N$ were nonpositive at an interior point, its minimum on $[0,\pi]$, whose endpoints are zero, would be attained at an interior stationary point with nonpositive value. At such a point,

$$
0=\mathcal S_N'(x)=\frac{\sin(Nx/2)\cos((N+1)x/2)}{\sin(x/2)}.
$$

If the first numerator factor vanishes, $\sin Nx=0$, so $\mathcal S_N(x)=\mathcal S_{N-1}(x)>0$. If the second vanishes, $(N+1)x=(2j+1)\pi$, so $\sin Nx=\sin x>0$ and again $\mathcal S_N(x)>0$. Both contradict the chosen minimum. This proves (F.L1).

Consequently

$$
K_N(x)=\sum_{n=1}^N\frac{\cos nx}{n^2}
$$

strictly decreases on $(0,\pi)$. Its maximum is $S=S_o+S_e$, and its minimum is $K_N(\pi)=S_e-S_o$.

This lemma is not an originality claim. A primary journal source explicitly states the classical inequality: H. Alzer and M. K. Kwong, *A Generalization of the Fejér–Jackson Inequality and Related Results*, Moscow Mathematical Journal **20**(3), 441–451 (2020), journal page <https://www.mathjournals.org/mmj/2020-020-003/2020-020-003-001.html>. The displayed new proofs below do not rely on any unquoted theorem from that paper.

## F3. Proof of the exact first branch

Let a current have its maximum at zero and a minimum at $\theta\in(0,2\pi)$. Reflection permits $0<\theta\le\pi$. Let $p=(1+\eta)/2$ and $q=(1-\eta)/2$, so the two current values are $(p,-q)$. The minimum energy among all degree-$N$, mean-zero functions taking these two values follows by completing squares in the $2N$ Fourier coefficients, or by inverting the two-by-two evaluation Gram matrix. It equals

$$
G_\eta(K)=\frac1{4(S-K)}+\frac{\eta^2}{4(S+K)},\qquad K=K_N(\theta). \tag{F.P1}
$$

For completeness, the evaluation representers in the energy inner product have Gram matrix

$$
2\begin{pmatrix}S&K\\K&S\end{pmatrix}.
$$

Its quadratic form at $(p,-q)$ is (F.P1), and any function with those values differs from the minimizing representer by an energy-orthogonal vector. The matrix is positive definite for $N\ge2$ and $0<\theta<2\pi$, since harmonics one and two cannot both identify the two evaluation functionals up to a sign.

When $0\le\eta\le r_N$,

$$
G_\eta'(K)=\frac1{4(S-K)^2}-\frac{\eta^2}{4(S+K)^2}\ge0
$$

for $K\ge S_e-S_o$. Equality of the resulting minimum forces $K=S_e-S_o$, hence $\theta=\pi$. Substitution in (F.P1) proves the lower bound (F.A1).

The candidate (F.A2) has the required endpoint values. To check the full range, write $P_\eta=I_{N,\eta}+q$. At zero efficiency, $P_0=(1+O_N)/2\in[0,1]$. At $\eta=r_N$,

$$
P_{r_N}(x)=\frac{K_N(x)-K_N(\pi)}{2S_o}\in[0,1].
$$

The affine interpolation in $\eta$ preserves both bounds and endpoint values. Its energy gives (F.A1), and equality in the strictly convex coefficient minimization gives uniqueness.

For the extension, all coefficients in (F.A2) are nonnegative, so zero is always a global maximum with value $p$, and $P_\eta(\pi)=0$. Positivity at all other points is exactly $\eta\le h_N$. Let $P$ be any nonnegative competitor with mean $q$ and $P(0)=1$, without imposing any other upper or lower-extremum restrictions. Write $H=P-P_\eta$. If $U$ and $V$ are the sums of its odd and even cosine coefficients, $H(0)=0$ gives $U+V=0$, and $H(\pi)=-2U\ge0$. Therefore

$$
E(P)-E(P_\eta)
=E(H)+\frac14\left(\frac{\eta}{S_e}-\frac1{S_o}\right)H(\pi). \tag{F.P2}
$$

For $\eta\ge r_N$ the coefficient is nonnegative. This proves global optimality through the entire positivity interval, with equality only for $H=0$. It also proves $h_N\ge r_N$; the upper bound on $h_N$ follows from the original finite-cutoff efficiency inequality.

## F4. Proof of the complete $N=2$ frontier

The first-branch positive polynomial is

$$
P_\eta(x)=\frac{1-\eta}{2}+\frac12\cos x+\frac\eta2\cos2x
=(1+u)\left(\frac12-\eta+\eta u\right),\quad u=\cos x.
$$

It is nonnegative exactly for $\eta\le1/4$. Thus (F.B1) follows from Theorem F.1, including its extension.

For the second branch put $P_r=(u-r)^2/(1-r)^2$. Its mean is

$$
q=\frac{r^2+1/2}{(1-r)^2},\qquad \eta=1-2q,
$$

which gives the stated parameter formula. For $-1\le r\le-1/2$, the maximum is one at $u=1$, and the minimum is zero at $u=r$. Its energy is the expression in (F.B2).

For $-1\le r<-1/2$, set $\theta=\arccos r$, and compare any nonnegative competitor of degree at most two with mean $q$ and value one at zero. If $H=P-P_r$, its cosine coefficients $(A,C)$ satisfy $A+C=0$. Hence

$$
H(\theta)+H(-\theta)=2A(1-r)(1+2r).
$$

Direct coefficient expansion gives the exact global certificate

$$
E(P)-E(P_r)=E(H)+\lambda_r\{P(\theta)+P(-\theta)\},\quad
\lambda_r=-\frac{r+1}{(1-r)^3(1+2r)}\ge0. \tag{F.P3}
$$

This proves optimality and uniqueness without assuming competitor symmetry. At $r=-1$, the coefficient is zero and the first-branch formula agrees. At $r=-1/2$, the efficiency is its finite-cutoff maximum; Fejér uniqueness from Part I proves the endpoint, without using a divergent multiplier.

## F5. Proof of the complete $N=3$ frontier

Here $S_o=10/9$, $S_e=1/4$, and the first-branch polynomial factors as

$$
P_\eta(u)=(u+1)\left\{\frac15u^2+(\eta-\tfrac15)u+\frac12-\eta\right\}. \tag{F.P4}
$$

The first interior zero of the quadratic occurs at

$$
\eta_*=(\sqrt{10}-1)/5,\qquad r_*=1-\sqrt{10}/2.
$$

Elementary minimization of the quadratic on $[-1,1]$ shows positivity exactly up to this threshold. Theorem F.1 proves (F.B3).

For $r_*\le r<0$, put $c=[2(1-r)^2]^{-1}$ and $P_r(u)=c(u+1)(u-r)^2$. It is nonnegative, with zeros at $u=-1,r$. Its cosine coefficients are

$$
a_1=c(r^2-2r+3/4),\quad a_2=c(1-2r)/2,\quad a_3=c/4.
$$

All are positive; hence the global maximum is at zero and equals one. Its mean and efficiency are

$$
q=c(r^2-r+1/2),\qquad \eta=\frac{1-2r}{2(1-r)^2}.
$$

The efficiency is strictly increasing on $[r_*,0)$, with the endpoint values stated in Theorem F.2. Parseval gives (F.B4).

For a nonnegative competitor $P$ with the same mean and $P(0)=1$, write $H=P-P_r$, $\theta=\arccos r$. The following identity follows by comparing its three cosine coefficients; all sine terms cancel between $\theta$ and $-\theta$:

$$
E(P)-E(P_r)=E(H)+\mu_r P(\pi)+\nu_r\{P(\theta)+P(-\theta)\}, \tag{F.P5}
$$

$$
\mu_r=-\frac{8r^4+20r^3+12r^2+3}{32r(r-1)^2(r+1)},
\qquad
\nu_r=-\frac{2r^2-4r-3}{32r(r-1)^3(r+1)}.
$$

Both multipliers are nonnegative on the stated interval. For the first, the numerator is $4r^2(2r+3)(r+1)+3>0$, while its denominator is negative. For the second, its denominator is positive, and $2r^2-4r-3\le0$ for $r\ge r_*$. Thus (F.P5) proves global optimality and uniqueness. At $r=r_*$, $\nu_r=0$, and the two candidate polynomials agree. At $r=0$, use the original endpoint Fejér uniqueness. This proves the complete frontier for three harmonics.

## F6. Exact spectral obstruction for the high-efficiency range

Set $q=(1-\eta)/2\in(0,1/3]$, $a=3\pi q$, and use the normalized continuum extremizer

$$
P_q(x)=(1-|x|/a)_+^2,\quad -\pi\le x\le\pi.
$$

Its mean is $q$, its range is one, and its energy is $E_\infty(q)=4/(9\pi^2q)$. Two integrations by parts give the exact cosine coefficients

$$
c_n(q)=\frac4{\pi a n^2}\left(1-\frac{\sin na}{na}\right)>0. \tag{F.F1}
$$

For any competing normalized current $I$, shift its maximum to zero and write $P=I+q$. Part I's exact nonnegative deficit identity is

$$
E(P)-E(P_q)=E(P-P_q)+\frac{2}{\pi a^2}\int_{|x|\ge a}P(x)\,dx. \tag{F.F2}
$$

The coefficient is obtained directly from the original formula $4/(Ta^2)$ with $T=2\pi$. The integral is nonnegative. Since $P$ has no frequencies above $N$, Parseval yields

$$
E(P-P_q)\ge \tau_N(q):=\frac12\sum_{n>N}n^2c_n(q)^2.
$$

This proves (F.D1)–(F.D2), with a strictly positive correction because every $c_n(q)>0$. It is a full-function lower bound, not a bound restricted to an approximation ansatz.

For $q$ in a fixed compact subinterval of $(0,1/3]$, elementary tail estimates give, uniformly,

$$
\delta_N(q):=\sum_{n>N}c_n(q)=\frac4{3\pi^2qN}+O(N^{-2}), \tag{F.F3}
$$

$$
\tau_N(q)=\frac8{9\pi^4q^2N}+O(N^{-2}). \tag{F.F4}
$$

Indeed $\sum_{n>N}n^{-2}=N^{-1}+O(N^{-2})$. The remaining terms in (F.F3) are bounded by a constant times $\sum_{n>N} n^{-3}=O(N^{-2})$; in (F.F4), expand the square in (F.F1) and use the same bound and $\sum_{n>N} n^{-4}=O(N^{-3})$.

## F7. Matching high-efficiency construction with exact efficiency

Let

$$
P_{N,q}(x)=q+\sum_{n=1}^N c_n(q)\cos nx.
$$

All coefficients are positive, so its global maximum occurs at zero and equals

$$
m_N(q)=1-\delta_N(q).
$$

Its global minimum $\ell_N(q)$ satisfies

$$
\ell_N(q)=O(N^{-2}) \tag{F.F5}
$$

uniformly when $q$ stays in the compact set above. To see this, on $|x|\le a/2$ the cap is at least $1/4$, while the Fourier tail is uniformly $O(N^{-1})$, so the minimum cannot occur there for large $N$. On $|x|\ge a/2$, summation by parts gives

$$
\left|\sum_{n>N}\frac{\cos nx}{n^2}\right|
\le \frac{C}{N^2|\sin(x/2)|}\le C_qN^{-2}.
$$

The $n^{-3}$ part of (F.F1) has absolute tail $O(N^{-2})$. Since $P_q\ge0$, this bounds the minimum below by $-C_qN^{-2}$; evaluation at $x=\pi$, where $P_q=0$, bounds it above by $C_qN^{-2}$. This proves (F.F5), including $a=\pi$.

Normalize its actual range:

$$
\widetilde P_{N,q}=\frac{P_{N,q}-\ell_N(q)}{m_N(q)-\ell_N(q)}.
$$

This has exact minimum zero and maximum one. Its mean is

$$
Q_N(q)=\frac{q-\ell_N(q)}{m_N(q)-\ell_N(q)}
=q+\frac4{3\pi^2N}+O(N^{-2}), \tag{F.F6}
$$

uniformly on each compact $q$-interval. All ingredients are continuous in $q$: in particular the minimum of a continuous function on a compact phase interval is continuous in its parameter.

Fix a target $q\in(0,1/3]$. By applying (F.F6) to the two points $q-4/(3\pi^2N)\pm A/N^2$, with $A$ larger than its uniform remainder bound, the intermediate value theorem provides

$$
q_N=q-\frac4{3\pi^2N}+O(N^{-2}),\qquad Q_N(q_N)=q. \tag{F.F7}
$$

For the endpoint target $q=1/3$, both bracketing parameters lie below $1/3$ for sufficiently large $N$, so the cap family is still admissible. Thus $\widetilde P_{N,q_N}-q$ has exactly the required efficiency; no approximate-constraint substitution is made.

Its energy is

$$
\frac{E_\infty(q_N)-\tau_N(q_N)}{[m_N(q_N)-\ell_N(q_N)]^2}.
$$

Substitute (F.F3)–(F.F7). The source-parameter correction contributes $16/(27\pi^4q^2N)$, the range rescaling contributes $32/(27\pi^4q^2N)$, and removing the Fourier tail contributes $-8/(9\pi^4q^2N)$. Hence

$$
E_N(\eta)\le E_\infty(q)+\frac8{9\pi^4q^2N}+O(N^{-2}). \tag{F.F8}
$$

The coefficient matches the lower certificate (F.F4). Multiplication by $4\pi^2$ and $q=(1-\eta)/2$ proves Theorem F.3 for $\eta\ge1/3$, including the transition point.

## F8. Low-efficiency asymptotics and transition

For every fixed $\eta<1/3$, $r_N\to1/3$, so Theorem F.1 is exact for all sufficiently large $N$. The elementary parity-separated tails satisfy

$$
S_o(N)=\frac{\pi^2}{8}-\frac1{2N}+O(N^{-2}),\quad
S_e(N)=\frac{\pi^2}{24}-\frac1{2N}+O(N^{-2}).
$$

Inverting these positive quantities in (F.A1) gives

$$
E_N(\eta)=\frac{1+3\eta^2}{\pi^2}
+\frac{4+36\eta^2}{\pi^4N}+O(N^{-2}).
$$

This proves the other branch of (F.C1)–(F.C2). Both correction formulas equal $32/\pi^2$ at $\eta=1/3$, and their first derivatives there equal $96/\pi^2$. Their second derivatives differ, so the correction coefficient is $C^1$ but not $C^2$ at this mathematical transition. This is a regularity statement about a resource curve, not a claim of a thermodynamic phase transition.

## F9. Precisely what remains open

Theorem F.2 gives the whole joint frontier only for $N=2,3$. Theorem F.1 gives an explicit initial branch for every $N$. Theorems F.3–F.4 quantify the necessary and asymptotically sufficient extra resource for every fixed efficiency. None of this supplies a closed all-parameter formula for the full finite-$N\ge4$ frontier.

The expansion must not be applied uniformly to the Fejér endpoint $\eta_N=1-2/(N+1)$. At that endpoint the original exact normalized resource is

$$
e_N(\eta_N)=\frac{4\pi^2}{15}\{N+1-(N+1)^{-3}\},
$$

and its ratio to $e_\infty(\eta_N)$ tends to $3\pi^2/20$. Substitution of a moving endpoint into the fixed-efficiency expansion is not licensed by its remainder. The joint scaling $N(1-\eta)=O(1)$ remains a distinct unsolved asymptotic regime beyond the exact endpoint.

Physical realizability, finite series inductance, dynamics, and noisy switching must be addressed in their own models. No claim about dissipation or device count follows from the bare Fourier cutoff or Dirichlet normalization.

# Part III. The complete static-inductive frontier

## I1. Exact physical and mathematical model

Let the bare nonlinear element have a real, nonzero, continuously differentiable, zero-mean, $2\pi$-periodic current $I(\theta)$. Its equilibrium energy satisfies $U_J'(\theta)=\bar\Phi I(\theta)$, where $\bar\Phi=\Phi_0/(2\pi)$. Add a positive lumped series inductance $L$. At prescribed external phase $\phi$, the static energy is

$$
 U(\theta;\phi)=U_J(\theta)+\frac{\bar\Phi^2}{2L}(\phi-\theta)^2.
$$

Put $\ell=L/\bar\Phi$. Stationarity and the internal static Hessian are

$$
 \phi=\theta+\ell I(\theta)=F(\theta),\qquad
 U_{\theta\theta}=\frac{\bar\Phi^2}{L}(1+\ell I'(\theta)).
$$

Throughout this section assume the complete-branch condition

$$
 1+\ell I'(\theta)>0\quad\text{for every }\theta.                 \tag{I1}
$$

This is a global single-valued static phase condition. It is not a statement about current-biased RCSJ switching, thermal activation, retrapping, or capacitance-dependent dynamical hysteresis. The phase map and its use for static uniqueness are established circuit theory [R1]; the optimization under this condition is the object here.

Since $F(\theta+2\pi)=F(\theta)+2\pi$, (I1) makes $F$ a $C^1$ increasing bijection of the real line. Define the loaded, externally parametrized CPR

$$
 J(\phi)=I(F^{-1}(\phi)).
$$

It has the same extrema as $I$, is $2\pi$-periodic, and is zero-mean because

$$
 \int_0^{2\pi}J(\phi)\,d\phi
 =\int_{\theta_0}^{\theta_0+2\pi}I(\theta)(1+\ell I'(\theta))\,d\theta=0.
$$

The change-of-variables interval may start at any $\theta_0$; periodicity makes the integral independent of that choice. Moreover,

$$
 J'(\phi)=\frac{I'(\theta)}{1+\ell I'(\theta)}<\frac{1}{\ell}.         \tag{I2}
$$

Conversely, every $C^1$, zero-mean, nonzero periodic $J$ satisfying (I2) defines $G(\phi)=\phi-\ell J(\phi)$, a strictly increasing degree-one lift. Setting $I(\theta)=J(G^{-1}(\theta))$ gives a zero-mean bare CPR satisfying (I1), since

$$
 I'=\frac{J'}{1-\ell J'},\qquad
 1+\ell I'=\frac{1}{1-\ell J'}>0.
$$

The zero-mean assertion in the converse follows from
$\int I\,d\theta=\int J(1-\ell J')\,d\phi=\int J\,d\phi$.

Set $M=\max J$, $B=-\min J$, $S=M+B$. Reverse both current and phase orientation when needed, $J(\phi)\mapsto-J(-\phi)$, so $M\ge B>0$; this preserves (I2). Define

$$
 q=\frac{B}{S}=\frac{1-\eta}{2},\qquad
 r=\frac{\ell S}{2\pi}=\frac{LS}{\Phi_0},\qquad
 \mathcal{E}_\phi=\frac{4\pi^2}{S^2}\frac{1}{2\pi}\int_0^{2\pi}|J'|^2.
                                                               \tag{I3}
$$

With $t=\phi/(2\pi)$, $p(t)=(J(2\pi t)+B)/S$, the normalized problem is

$$
 \min p=0,\quad\max p=1,\quad \int_0^1p=q,\quad
 p'(t)\lt k=\frac{1}{r},\quad \mathcal{E}_\phi=\int_0^1|p'|^2.           \tag{I4}
$$

The two slope energies must not be identified:

$$
 \frac{1}{2\pi}\int|J'|^2\,d\phi
 =\frac{1}{2\pi}\int \frac{|I'|^2}{1+\ell I'}\,d\theta.               \tag{I5}
$$

The phase-slope resource in Part I applies to the phase variable specified there. Here the main new resource is explicitly the external port quantity in (I3).

## I2. Feasibility and the sharp variational problem

For $r>0$, let $\mathcal A(q,r)$ be the periodic $H^1$ functions obeying the first three constraints of (I4) and $p'\le1/r$ almost everywhere. Define

$$
 \mathcal{F}(q,r)=\inf_{p\in\mathcal A(q,r)}\int_0^1|p'|^2.
$$

### Theorem I1 (exact feasible region)

For $0\lt q\le1/2$, the closed derivative-constraint class is nonempty if and only if $0\lt r<2q$. The same region is feasible for smooth functions with a strict derivative bound. Consequently any loaded CPR satisfying (I1) obeys

$$
 \boxed{\eta<1-\frac{LS}{\Phi_0}.}                                \tag{I6}
$$

For every interior point, the optimal value in the closed $H^1$ class equals the infimum over the smooth strict class. It also equals the infimum over finite positive phase-shifted short-contact arrays with unrestricted number and total bare strength, as established in Section I7.

**Feasibility proof.** Follow any arc from a minimum to a maximum. On the part where $p'>0$, $p\ge rpp'$. On the negative-derivative part $p\ge0\ge rpp'$. Thus on the entire arc
$\int p\,dt\ge r\int pp'\,dt=r/2$.
On the complementary arc, continuity from 1 down to 0 gives strictly positive integral. Therefore $q>r/2$. Conversely choose a triangular rise of duration $a\in(r,2q)$, a fall of duration $2q-a>0$, and a bottom plateau of length $1-2q$. Its mean is $q$, range is 1, and its rise slope is strictly below $1/r$. Smooth strict feasibility and preservation of exact mean-to-range ratio are proved in Section I6. $\square$

The inequality concerns the sum $S=I_c^++I_c^-$ of the global extrema of this single-valued static CPR. It does not replace the full switching-current experiment by static extrema. It also does not extend unchanged to a multivalued branch or to a different true phase period.

### Exact complete parametrization

For $0\lt r<2q$, put $k=1/r$. For $0\le a\le b$, define, with finite improper integrals when $a=0\lt b$,

$$
 u(y)=\sqrt{a^2+(b^2-a^2)y},\qquad v(y)=\min\{u(y),k\},
$$
$$
 T(a,b)=\int_0^1(1/u+1/v)\,dy,\quad
 Q(a,b)=\int_0^1y(1/u+1/v)\,dy,\quad
 E(a,b)=\int_0^1(u+v)\,dy.                                     \tag{I7}
$$

The ascent has speed $v$; the descent has speed $u$. Choose the unique parameters satisfying

$$
 Q(a,b)=q,\qquad T(a,b)\le1,\qquad a(1-T(a,b))=0.                \tag{I8}
$$

The endpoint $q=1/2$ uses $a=b$. All other cases use $b>a$.

### Theorem I2 (full sharp frontier and equality)

The parameters in (I8) exist and are unique. The minimum in the closed $H^1$ class is

$$
 \boxed{\mathcal{F}(q,r)=E(a,b).}                                 \tag{I9}
$$

A minimizer rises from 0 to 1 with speed $v(p)$, falls from 1 to 0 with speed $u(p)$, and spends the remaining time $1-T(a,b)$ at 0. Apart from translation on the circle this describes every minimizer. In particular all the constraints hold for one complete periodic waveform; independently optimized upper and lower bounds are not being combined.

## I3. Global proof, including arbitrary oscillatory competitors

Put $\alpha=a^2$, $\beta=b^2-a^2$, and $h(y)=\alpha+\beta y$. Define

$$
 \psi_k(h)=
 \begin{cases}2\sqrt h,&h\le k^2,\\ k+h/k,&h\ge k^2.\end{cases}
$$

For $0\lt s\le k$, $s+h/s\ge\psi_k(h)$, with equality precisely at $s=\min(\sqrt h,k)$. For $s>0$, $s+h/s\ge2\sqrt h$, with equality at $s=\sqrt h$. Therefore every competitor satisfies pointwise

$$
 |p'|^2+h(p)\ge
 \psi_k(h(p))(p')_++2\sqrt{h(p)}(p')_-.                         \tag{I10}
$$

At $p'=0$ the same inequality is simply $h(p)\ge0$.

For any nonnegative continuous $f$ on $[0,1]$, a periodic absolutely continuous path which visits 0 and 1 satisfies

$$
 \int_0^1 f(p)(p')_+\,dt\ge\int_0^1f(y)\,dy,\quad
 \int_0^1 f(p)(p')_-\,dt\ge\int_0^1f(y)\,dy.                    \tag{I11}
$$

Indeed apply the absolutely continuous chain rule to an antiderivative of $f$ on an arc from a minimum to a maximum, and use the positive and negative variation decomposition. The corresponding descending arc gives the second assertion. This argument does not assume the competitor is unimodal.

Integrating (I10) and using (I11) gives the global certificate

$$
 \int_0^1|p'|^2\ge
 \int_0^1\{\psi_k(h(y))+2\sqrt{h(y)}\}\,dy-\alpha-\beta q.        \tag{I12}
$$

The waveform specified by (I7)--(I8) is absolutely continuous, has finite energy $E(a,b)$, and satisfies all constraints. On its moving pieces equality holds pointwise in (I10); on the bottom plateau equality holds because either $\alpha=0$ or its length is zero. Each level is traversed exactly once in each direction. Thus the certificate is attained and proves (I9).

For equality, the nonnegative pointwise defects in (I10) vanish. At every positive level the two functions in (I11) are positive, so an additional positive-amplitude oscillation would make at least one variation inequality strict. The rise and fall speeds are consequently fixed almost everywhere. A stationary segment can occur only at a zero of $h$, hence only at level 0 when $\alpha=0$. Integration of the prescribed speeds proves the stated uniqueness. The case $\beta=0$ has positive $h$ and is covered by the same reasoning.

## I4. Existence, uniqueness, and explicit algebraic branches

Let

$$
 q_c(r)=
 \begin{cases}
 1/3,&0\lt r\le1/4,\\
 1-\dfrac2{3\sqrt r}+\dfrac1{6r},&1/4\le r<1.
 \end{cases}                                                  \tag{I13}
$$

This number is strictly between $r/2$ and $1/2$, except that its limit at $r=1$ is $1/2$.

If $r/2\lt q\le q_c(r)$, set $a=0$ and choose the unique $b>0$ with $Q(0,b)=q$. The resulting $T(0,b)\le1$. If $q_c(r)\lt q<1/2$, there is a unique $a>0,b>a$ with $T=1,Q=q$. At $q=1/2$,

$$
 a=b=
 \begin{cases}2,&r\le1/2,\\ 1/(1-r),&r\ge1/2,\end{cases}
\qquad
 \mathcal{F}(1/2,r)=
 \begin{cases}4,&r\le1/2,\\ \frac{1}{r(1-r)},&r\ge1/2.\end{cases} \tag{I14}
$$

**Existence and uniqueness proof.** Write
$w(h)=h^{-1/2}+\max(h^{-1/2},r)$.
At $\alpha=0$, $T$ and $Q$ strictly decrease with $b$, with limits $r$ and $r/2$ as $b\to\infty$. There is one $b_0$ with $T(0,b_0)=1$. It equals 4 for $r\le1/4$, and equals $1/[\sqrt r(1-\sqrt r)]$ for $r>1/4$. Substitution into $Q$ gives (I13).

For $\alpha>0$, increase $\alpha$ while choosing the unique $\beta\ge0$ such that $\int w(\alpha+\beta y)\,dy=1$. This choice exists until $\beta=0$, where (I14) holds. One can justify the implicit differentiation despite the one possible clipping interface by splitting the integral there; $w$ is continuous and piecewise continuously differentiable, so the interface terms cancel. Put
$W_j=\int_0^1 y^j[-w'(\alpha+\beta y)]\,dy$.
They are finite and $W_1>0$. Along the constant-time curve,

$$
 \frac{dQ}{d\alpha}=\frac{W_0W_2-W_1^2}{W_1}>0.                 \tag{I15}
$$

Strictness follows because the positive weight $-w'$ has support of positive length, so $y$ is not almost everywhere constant. Thus $Q$ runs continuously and strictly from $q_c(r)$ to $1/2$. At the $\alpha=0$ endpoint, the constant-time solutions obey $2\le b(a)\le b_0$: the lower bound follows from $T\ge2/b$, and the upper bound follows from $T(a,b_0)\le T(0,b_0)=1$. For $a$ sufficiently small, $b(a)^2-a^2$ is bounded away from zero, so the time and mean integrands are bounded by $C/\sqrt y+r$, an integrable function. Every subsequential limit therefore satisfies $T(0,b)=1$ by dominated convergence and equals the unique $b_0$. Dominated convergence also gives the limit of $Q$. No monotonicity of $h$ along the constant-time curve is assumed, and no differentiation at this endpoint is needed. This proves all existence and uniqueness assertions.

For numerical or exact algebraic evaluation no variational optimization is left. Let

$$
 T_+=\frac2{a+b},\quad
 Q_+=\frac{2(b+2a)}{3(a+b)^2},\quad
 E_+=\frac{2(a^2+ab+b^2)}{3(a+b)}.                              \tag{I16}
$$

These are the unsaturated descent integrals. When $b\le k$, the ascent gives identical terms. When $a\lt k\lt b$, the ascent gives

$$
 T_-=\frac{1}{k}+\frac{(k-a)^2}{k(b^2-a^2)},\quad
 Q_-=\frac{1}{2k}+\frac{(k-a)^3(k+3a)}{6k(b^2-a^2)^2},
$$
$$
 E_-=k-\frac{(k-a)^2(k+2a)}{3(b^2-a^2)}.                         \tag{I17}
$$

When $a\ge k$, its terms are $T_-=r,Q_-=r/2,E_-=1/r$. Sum the two terms in each category. The labels $+$ and $-$ in (I16)--(I17) label the formula groups, not the current direction.

These formulas produce four useful explicit regions:

1. **Inactive cap.** The old frontier is unchanged when
$$
 r\le
 \begin{cases}
 3q/4,&q\le1/3,\\
 1/(8-12q),&q\ge1/3.
 \end{cases}
$$
Then $\mathcal{F}=16/(9q)$ for $q\le1/3$, and
$\mathcal{F}=4+12(1-2q)^2$ for $q\ge1/3$.

2. **Bottom plateau and clipped ascent.** If $a=0\lt b$ and $b>k$, let $z=k/b\in(0,1)$. It is the unique root
$$
 \frac{q}{r}=\frac{1}{2}+\frac{2z}{3}+\frac{z^4}{6},                  \tag{I18}
$$
with $r(1+z)^2\le1$. Then
$$
 \boxed{\mathcal{F}(q,r)=\frac{1}{r}
       \left(1+\frac{2}{3z}-\frac{z^2}{3}\right).}                 \tag{I19}
$$

3. **No plateau and partly clipped ascent.** Use the unique two-scalar solution $0\lt a\lt k\lt b$ of $T=1,Q=q$ with the explicit rational formulas (I16)--(I17). This is a complete uniquely specified algebraic branch, not an unspecified optimization problem.

4. **Entire ascent clipped.** This occurs precisely when
$$
 \frac{1}{2}\le r<1,\qquad
 0\le\eta\le\frac{(1-r)(2r-1)}{3r}.
$$
In this region
$$
 \boxed{\mathcal{F}((1-\eta)/2,r)
 =\frac{1}{r}+\frac{1}{1-r}+\frac{3\eta^2}{(1-r)^3}.}               \tag{I20}
$$

The boundaries agree by direct substitution. The quantities in (I16)--(I17) also give a stable implementation at each interface. Formula (I20) follows from $a+b=2/(1-r)$ and $b-a=6\eta/(1-r)^2$.

## I5. A new finite-efficiency singularity

### Theorem I3 (sharp approach to the inductive ceiling)

Fix $0\lt r<1$. As $\eta\uparrow1-r$, within the feasible region,

$$
 \boxed{\mathcal{F}((1-\eta)/2,r)
 =\frac{8}{9[(1-r)-\eta]}+\frac{1}{r}
  +O_r([(1-r)-\eta]^2).}                                     \tag{I21}
$$

In particular the ratio to $8/[9((1-r)-\eta)]$ tends to 1. This divergence occurs at a finite efficiency $1-r<1$, where the unconstrained frontier of Part I remains finite.

**Proof.** Let $\varepsilon=(1-r)-\eta>0$, so $q=r/2+\varepsilon/2$. For sufficiently small $\varepsilon$, the plateau branch applies. Equation (I18) becomes
$\varepsilon/(2r)=2z/3+z^4/6$.
It gives $z=3\varepsilon/(4r)+O_r(\varepsilon^4)$. More precisely,
$1/z=4r/(3\varepsilon)+O_r(\varepsilon^2)$, since the correction is cubic relative to $z$. Insert in (I19). $\square$

For any bound $K$ on the normalized external slope resource, the exact attainable efficiency supremum at fixed $r$ is obtained by inverting the monotone function $\mathcal{F}(q,r)$ as $q$ decreases from $1/2$ to $r/2$. Its monotonicity is strict away from the even endpoint: the certificate derivative in $q$ is $-\beta<0$ for $q<1/2$; equivalently the value strictly increases with $\eta$. If $K<\mathcal{F}(1/2,r)$, there is no waveform of range $S$ satisfying that resource bound. At equality, interpret possible smooth attainment separately from the closed-class optimum.

## I6. Smooth strict sharpness with exact efficiency and current range

The clipped and cornered minimizers belong to $H^1$ and need not correspond to a smooth finite bare element. The following argument establishes an infimum rather than falsely asserting smooth attainment.

Fix an interior $(q,r)$ with $q<1/2$. Pick $r_j>r$ tending to $r$, still below $2q$, and take the minimizer for $(q,r_j)$. Its rise slope is at most $1/r_j<1/r$, leaving a uniform margin for each fixed $j$. Convolve periodically with a nonnegative even smooth approximate identity. Convolution preserves the mean and the upper derivative bound, while converging in $H^1$ and uniformly. Normalize its range to 1 by subtracting its minimum and dividing by its range. The latter tends to 1, so the strict slope margin survives for sufficiently small smoothing. The new mean-to-range ratio tends to $q$, but is not asserted to equal it automatically.

To restore exact $q$, perform this construction continuously for source parameters $q'$ in a small closed interval strictly containing $q$ and lying inside $(r_j/2,1/2)$. The parameter formulas above and integration of their speeds give a continuous $H^1$ and uniform family of waveforms, using a common minimum as the time origin. Uniform convergence after smoothing on this compact family implies the normalized means at the two endpoints bracket $q$. The intermediate value theorem supplies a parameter with normalized mean exactly $q$. Shrink the interval and then take $r_j\downarrow r$. Continuity of (I7)--(I20) makes its energy tend to $\mathcal{F}(q,r)$.

For $q=1/2$, use the triangular minimizers in (I14), with the slightly stronger cap $r_j>r$ when necessary. Each has an antisymmetry $p(t)+p(a_0-t)=1$ about the midpoint of its rising arc. Even convolution preserves this identity. Thus its normalized mean is exactly $1/2$; the range normalization and strict-margin argument proceed as above.

These constructions also establish smooth strict feasibility used in Theorem I1. Multiplying $J$ by the requested $S$ and adding the required zero-mean normalization restores the physical scale. Both extrema and the efficiency are exact for every member of the final sequence.

## I7. Finite positive short-contact arrays: a self-contained density bridge

The architecture is established in the double-Fourier engineering literature [B-R3]. The $C^1$ approximation and stability transfer below are proved here because interpolation at finitely many phase points alone would not suffice.

For $0<\tau<1$, use the ideal zero-temperature short-contact energy
$$
 U_\tau(\theta)=-\sqrt{1-\tau\sin^2(\theta/2)}
$$
and its current shape $K_\tau=U_\tau'$. Overall positive physical scales are unrestricted. A phase-shifted parallel array has bare CPR
$$
 I_m(\theta)=\sum_{j=1}^m w_jK_\tau(\theta-\alpha_j),\qquad w_j>0.
                                                               \tag{I22}
$$
The equivalent ideal two-junction series-arm energy is an inherited implementation of the same atom; no new microscopic model is claimed. Its explicit parameter map also clarifies the meaning of an arbitrary positive weight. For an arm with ordinary sinusoidal junction energies $E_1,E_2>0$, minimizing over its internal phase gives

$$
 \min_\chi\{-E_1\cos\chi-E_2\cos(\theta-\chi)\}
 =-\sqrt{E_1^2+E_2^2+2E_1E_2\cos\theta}
 =\bar\Phi w\,U_\tau(\theta),
$$
$$
 E_{1,2}=\frac{\bar\Phi w}{2}\bigl(1\pm\sqrt{1-\tau}\bigr),\qquad
 \tau=\frac{4E_1E_2}{(E_1+E_2)^2}.
$$

The first equality follows by maximizing the real part of a complex number of fixed modulus. For $\tau<1$, its minimizing internal phase is unique modulo $2\pi$, and the internal curvature is at least $|E_1-E_2|>0$. Thus the weight is a continuously adjustable Josephson-energy scale in this ideal arm implementation; it is not identified with one fixed-gap, single-channel contact. An $m$-atom construction may be implemented by $m$ such two-junction arms with the stated phase offsets, requiring $2m$ ideal sinusoidal junctions before phase-control overhead. Phase offsets are externally fixed, loop self-inductances are neglected inside the synthesized element, and the sole added inductance here is the specified common series $L$.

### Lemma I4 (positive array $C^1$ density)

Every smooth real zero-mean periodic $I$ is a $C^1$ limit of arrays (I22). More generally the approximation can be made in any specified finite $C^m$ norm. Each finite array uses a common $\tau$, but this common value may change along the approximation sequence. The number of atoms and their total weight are not held fixed. Density for an arbitrary preassigned value of $\tau$ is not required or asserted here.

**Proof.** First approximate $I$ in $C^1$ by a real zero-mean trigonometric polynomial $P$ of degree $N$, for example by Fejér convolution applied to $I$ and its derivative.

For each $1\le n\le N$, the $n$-th cosine coefficient of $U_\tau$, viewed as an analytic function of $\tau$ near 0, has a nonzero leading coefficient at order $\tau^n$. Indeed the expansion
$$
 -\sqrt{1-x}=-1+\sum_{j\ge1} c_jx^j,\qquad c_j>0
$$
with $x=\tau\sin^2(\theta/2)$ has no $n$-th harmonic for $j\lt n$; at $j=n$, the $n$-th cosine coefficient of $\sin^{2n}(\theta/2)$ is $(-1)^n2^{1-2n}\ne0$. Therefore a sufficiently small common $\tau>0$ makes the first $N$ current Fourier coefficients of $K_\tau$ all nonzero.

Invert these finitely many coefficients to choose a real trigonometric density
$$
 \rho(\alpha)=C+\sum_{n=1}^N(A_n\cos n\alpha+B_n\sin n\alpha)
$$
such that normalized circle convolution $K_\tau*\rho=P$. Choose $C>\sum_n(|A_n|+|B_n|)$, so $\rho>0$. The added constant contributes no current because $K_\tau$ has zero mean.

Replace the convolution by the equidistant Riemann sum with weights
$w_j=\rho(2\pi j/m)/m>0$. Since $K_\tau$, $K_\tau'$, and $\rho$ are smooth on a compact circle, these Riemann sums converge uniformly in the output phase both for the current and its derivative. For example the uniform $C^1$ error is at most $2\pi/m$ times a finite bound for the $\alpha$-derivatives of the two convolution integrands. Higher derivatives are identical in principle. This proves the lemma. $\square$

### Theorem I5 (sharpness in the ideal finite-array circuit class)

For every $L>0,S>0,0\le\eta<1-LS/\Phi_0$, the infimum of the normalized external slope energy over finite arrays (I22) connected to that $L$, satisfying (I1), and having exactly the specified $S,\eta$, equals
$\mathcal{F}((1-\eta)/2,LS/\Phi_0)$.

**Proof.** The lower bound is Theorems I1--I2. For the reverse direction first choose a smooth strict loaded $J$ from Section I6 and invert the phase map to a smooth bare $I$. On the compact circle its static stability margin is positive. Lemma I4 gives positive arrays converging to $I$ in $C^1$, preserving that margin for sufficiently accurate approximations. Their loaded CPRs converge to $J$ in $C^1$: the degree-one phase maps and their inverses converge uniformly, their derivatives are uniformly bounded away from zero, and (I2) transfers derivative convergence. Consequently extrema, normalized energy, and efficiency converge.

Exact calibration needs a little more than this convergence. For $\eta>0$, use the continuous family in Section I6 before its final intermediate-value selection: fix $r_j>r$, take the explicitly parameterized minimizers for all source $q'$ in a small compact interval around the target, smooth with one common kernel, and normalize their ranges. Their means approximate $q'$ uniformly, so their endpoint efficiencies bracket the target. This pre-selection family is continuous and has one common strict derivative margin; invert it pointwise to obtain a continuous bare family with a common static stability margin. No continuous selection of the roots used at the end of Section I6 is assumed. Approximate its entire compact family in $C^1$ by a common finite Fourier cutoff, select one sufficiently small $\tau$ for that cutoff, and choose a common positive offset $C$ in the density construction. The Riemann-sum weights then depend continuously on the source parameter and remain positive. Rescale each bare array by $S/S_m$, where $S_m$ is its current range; this factor tends uniformly to 1, hence preserves strict stability. Its efficiency is unchanged by scaling. The endpoint efficiencies bracket the desired one for sufficiently accurate approximation, so an intermediate source parameter gives it exactly. The external energy converges to the optimum.

For $\eta=0$, choose the odd-about-a-center smooth construction of Section I6. Its inverse bare CPR has the same odd symmetry. Use cosine-only even phase densities after centering, and equidistant quadrature paired under $\alpha\mapsto-\alpha$; the array CPR stays odd. Thus its efficiency is exactly zero, and only the positive range rescaling is needed. $\square$

The theorem does not give a uniform bound on channel count, total bare Josephson energy, flux-control complexity, or internal parasitic inductance. A fixed-resource chip need not approach the infimum. The finite-harmonic results in Part II constrain a different class; finite numbers of short-contact atoms generally possess infinite intrinsic Fourier spectra.


## I8. A sharp limit on the complete-branch stability margin

For a smooth admissible bare element define the dimensionless static Hessian margin

$$
 \mu(I)=\min_\theta\{1+\ell I'(\theta)\}.
$$

It satisfies $0<\mu<1$. Strictness of the upper inequality follows from periodicity: a nonconstant differentiable current has a negative derivative somewhere.

### Theorem I6 (best possible static margin at fixed efficiency and current range)

For fixed $0\lt r<1$ and $0\le\eta<1-r$, over the same smooth complete-branch circuit class,

$$
 \boxed{\sup_I\mu(I)=1-\frac{r}{1-\eta}.}                        \tag{I23}
$$

Every individual element satisfies the strict inequality
$\mu(I)<1-r/(1-\eta)$. The same supremum holds over finite positive short-contact arrays with unrestricted number and total weight. This is a separate optimization from the energy optimum; simultaneous attainment of both frontiers is not asserted.

**Proof.** By definition
$I'\ge-(1-\mu)/\ell$. Normalize the bare current by its own phase (whose period, mean, and extrema are the same as for the loaded current), and reverse its phase coordinate to convert this into an upper derivative bound. The feasibility argument of Theorem I1 with effective parameter $r/(1-\mu)$ gives
$$
 \frac{r}{1-\mu}<2q=1-\eta,
$$
which is precisely the strict upper bound in (I23). Conversely, choose any
$0<\delta<1-r/(1-\eta)$. The effective parameter
$r_\delta=r/(1-\delta)$ is below $2q$. Smooth strict feasibility from Section I6, after phase reversal, gives a bare current with exactly the target range and efficiency and with
$I'>-(1-\delta)/\ell$. Its margin is greater than $\delta$. Taking $\delta$ to the bound proves the supremum. The continuous-family positive-array approximation and exact calibration in Theorem I5 preserve any strictly smaller margin, so the same supremum holds in that ideal finite-array class. $\square$

Writing $\varepsilon=(1-r)-\eta$, the pointwise consequence is
$$
 \mu(I)<\frac{\varepsilon}{r+\varepsilon}.                       \tag{I24}
$$
Thus approaching the maximum allowed static rectification forces the minimum internal Hessian margin to zero at least linearly in the efficiency gap. This conclusion has a directly specified circuit quantity; it does not identify the Hessian margin with a thermal escape rate, a fabrication yield, or a dynamic stability exponent.

## I9. Relation to the harmonic and continuum results

The results of Part I concern a Fourier cutoff alone, controlled Fourier tails, an unconstrained periodic $H^1$ frontier, and abstract combinations of reciprocal responses. The additional results here are the exact single-valued series-inductor feasible region; the complete exterior-port slope frontier (I7)--(I20), including saturated rising arcs and bottom-plateau transitions; the finite-efficiency singularity (I21); a rigorous positive finite-contact approximation with exact efficiency/range calibration preserving the static stability margin; and the sharp optimal Hessian-margin law (I23). The phase map, basic short-contact energy, Fourier engineering architecture, and generic completion-of-squares or control-duality principles are attributed to prior work. Physical interpretation remains limited to the stated static ideal circuit class.

# Part IV. Quantitative consequences, diagnostics, and limitations

## D1. Fixed-parameter design exclusions

The following examples keep the dimensionless inductance $r=LS/\Phi_0$, the full current range, and the physical port-phase period fixed. Both energies use the same normalized port derivative convention. The unrestricted value $e_\infty$ is the comparison class without the complete-branch series-inductor restriction. The series-loaded value is the sharp infimum in Theorem I2; the last column is the separate, unattained margin supremum of Theorem I6.

| $r$ | $\eta$ | $e_\infty$ | $\mathcal F((1-\eta)/2,r)$ | $\sup\mu$ |
| :---: | :---: | ---: | ---: | ---: |
| 0.20 | 0.70 | 11.851852 | 13.773189 | 0.333333 |
| 0.20 | 0.75 | 14.222222 | 22.748529 | 0.200000 |
| 0.20 | 0.79 | 16.931217 | 93.887717 | 0.047619 |
| 0.50 | 0.45 | 6.464646 | 19.775903 | 0.090909 |
| 0.80 | 0.19 | 4.433200 | 90.138871 | 0.012346 |

These values are evaluations of explicit analytic branches. For $(r,\eta)=(0.2,0.79)$, a port budget of 20 is excluded by a factor of more than four relative to that budget, although the unconstrained smooth waveform class can satisfy it. This comparison holds even when the synthesized bare element is allowed arbitrary finite component count and total strength. It is therefore a necessary restriction on that ideal circuit class, not a failure of one low-dimensional device search.

For each interior pair, Theorem I5 provides a sequence of finite positive short-contact arrays whose external energy approaches the corresponding $\mathcal F$. To construct it, choose a slightly stronger upper derivative cap, smooth the explicitly prescribed rising and falling waveform, normalize its range, invert the monotone phase map, approximate the resulting bare current in $C^1$ by a positive phase density, and replace the density by positive finite quadrature weights. A final intermediate-value calibration fixes the efficiency exactly. The written proof controls the entire circle and supplies the infimum; finite samples only illustrate selected constructions.

An explicit numerical finite-array construction at $r=0.2$, $\eta=0.7$, and $S=1$ uses 8192 positive phase-shifted short-contact atoms of common transmission $\tau=0.99999$. The weights sum to $3109.4672$ in the normalized kernel units, and their minimum is $0.0279033$. The computed external-port resource is $\mathcal E_\phi=14.8413673$, compared with the sharp value $\mathcal F(0.15,0.2)=13.7731885$, an excess of $7.7555\%$. The refined numerical minimum of $1+\ell I'$ is $0.2557971$. Re-evaluating the same saved array on grids from 16384 to 262144 points changes the external resource by at most $1.85\times10^{-8}$; the observed efficiency and range residuals remain below $2.6\times10^{-12}$. Direct summation of the complete array at 17 selected phases agrees with the Fourier evaluation within $8.8\times10^{-13}$ in current and $6.2\times10^{-11}$ in phase derivative. These are finite floating-point checks with local extremum refinement, not an interval-arithmetic certification of stability on the entire circle. They illustrate approach to the analytic bound while making the atom count and total bare strength explicit. In the inherited two-junction arm realization of Section I7, 8192 atoms correspond to 16384 ideal sinusoidal junctions before phase-control overhead. The bare normalized slope resource, $\mathcal E_\theta=430.7725$, is distinct from the reported external-port resource.

The construction uses a positive Fejér Fourier approximation of the inverted bare profile. A direct hard truncation at degrees 32, 64, 128, and 256 gave negative minimum static margins in the preliminary numerical construction and was rejected. This failure demonstrates why derivative control and explicit stability checks are needed when transferring a designed external waveform to a finite approximation. The proof of Theorem I5 supplies the general limiting statement; these particular finite computations do not certify exact real-arithmetic calibration.

The stability penalty is distinct from the slope penalty. At fixed $r$, write $\varepsilon=1-r-\eta$. The least possible external squared slope grows like $8/(9\varepsilon)$, while every bare element satisfies $\mu<\varepsilon/(r+\varepsilon)$. A high-efficiency complete phase branch therefore requires both a large external-port slope resource and a small minimum static Hessian margin. No inference about thermal escape rates or dynamical lifetimes is made from the latter.

## D2. What the finite computations verify

The accompanying spectral computation checks 82 exact symbolic identities and 20 finite diagnostic cases. The exact identities include the polynomial branch formulas, parameter inversions, coefficient expansions, and dual certificates. The finite cases evaluate low-efficiency exact branches and high-efficiency lower certificates and constructive upper curves. At $N=256$ and $\eta=1/3$, the computed lower and upper values of $N(e_N-e_\infty)$ are approximately 3.235954 and 3.246216, bracketing the limiting coefficient $32/\pi^2\approx3.242278$. These floating-point diagnostics illustrate the theorem; they are not interval-certified replacements for its asymptotic proof.

The inductive computation checks 20 exact symbolic identities, 99 parameter cases against independent quadrature, 120 random finite Fourier competitors, 20 near-ceiling asymptotic cases, and four positive-array approximation examples. The maximum time-or-mean residual in the quadrature comparison is below $9.6\times10^{-15}$. The quadrature integrates in the speed variable and splits at the clipping interface; direct level-variable quadrature near a singular endpoint was numerically unstable in one preliminary check. Changing that integration variable corrected the diagnostic without changing an analytic formula.

An independent finite-dimensional search minimizes the discretized convex energy over all possible maximum grid locations, allowing arbitrary oscillations between the fixed minimum and maximum. Refinement produces no energy below the analytic limit in the examined cases. Alignment matters: for $\eta=0,r=0.8$, the exact triangular rising duration is 0.8; a 40-point aligned grid reproduces $\mathcal F=6.25$, while incompatible grids overestimate it. Separate linear programs examine the static-margin bound. These finite searches are tests for counterexamples, not proofs covering an infinite function class.

## D3. Remaining scope boundaries

The finite-cutoff and finite-array problems are different mathematical classes. The paper does not give a simultaneous closed formula for arbitrary cutoff $N$, series inductance $L$, and fixed component count. The finite-$N\ge4$ frontier outside the proved initial branch, and the moving high-efficiency spectral scaling $N(1-\eta)=O(1)$, remain open beyond the exact Fejér endpoint.

The ideal array theorem permits its number of contacts, total bare strength, and phase-control resources to increase. Each finite array uses one common transparency, which may vary along the sequence. Internal loop parasitics, parameter uncertainty, finite temperature, and capacitance are absent from that synthesis theorem. The series inductance is a specified common external element. Dynamic Josephson models or fractional-period branches require a separate admissible class.

For a fixed chip, the relevant next quantitative question is how close one can approach the boundary while bounding component count, total positive weight, transparency range, and internal parasitic inductance simultaneously. The sharp universal lower bounds proved here remain necessary under those added restrictions; the unrestricted sharpness construction does not promise a low-cost design. No experimental validation or machine-checked proof is claimed in this manuscript.

## D4. Figures

![Complete two- and three-harmonic slope frontiers and the unrestricted reference. The endpoints are attained Fejer extremizers. Hatched regions are infeasible for the respective spectral cutoff. All curves evaluate analytic formulas; no experimental data are shown.](figures/finite_order_frontiers.png)

![The sharp finite-cutoff correction. The twenty saved finite diagnostics are shown against the coefficient C(eta). For eta=0 and 0.2 the exact branch is evaluated; other panels show the analytic lower certificate and calibrated constructive upper curve. The connecting lines guide the eye. Floating-point diagnostics do not replace the analytic bounds.](figures/cutoff_correction_diagnostics.png)

![The external-port slope frontier and strict static feasible region. The logarithmic energy axis resolves the divergence at eta=1-r. The resource is computed in the external phase, with r=LS/Phi_0; the boundary of the feasible region is excluded.](figures/inductive_port_frontier.png)

![The sharp static Hessian-margin supremum. Every individual admissible element lies strictly below the corresponding dashed curve. These suprema concern a separate optimization from the external energy minimum. Open terminal points are outside the feasible region.](figures/static_margin_supremum.png)

## Additional references

**[R1]** A. Miano, V. R. Joshi, G. Liu, W. Dai, P. D. Parakh, L. Frunzio, and M. H. Devoret. *Hamiltonian Extrema of an Arbitrary Flux-Biased Josephson Circuit*. PRX Quantum **4**, 030324 (2023). DOI: <https://doi.org/10.1103/PRXQuantum.4.030324>. Complete publisher PDF: <https://journals.aps.org/prxquantum/pdf/10.1103/PRXQuantum.4.030324>. The static phase-map discussion is in Sections II–III.

**[R2]** J. Kim, M. Hays, I. T. Rosen, et al. *Higher-order harmonics in Josephson tunnel junctions due to series inductance*. Nature Physics **22**, 897–902 (2026). DOI: <https://doi.org/10.1038/s41567-026-03285-5>. Publisher metadata and abstract were checked. The complete author version, including its supplement, was inspected under the earlier title *Emergent Harmonics in Josephson Tunnel Junctions Due to Series Inductance*: <https://arxiv.org/html/2507.08171v1>. No byte identity between that author version and the final publisher text is assumed.

**[R3]** G. Cardone, A. Corbo Esposito, and V. V. Zhikov. *A one-dimensional variational problem with gradient constraint*. Applicable Analysis **83**(7), 747–756 (2004). DOI: <https://doi.org/10.1080/00036810410001658151>. Complete paper inspected through the authors' institutional record: <https://www.iris.unina.it/handle/11588/949817>. The main formula, Lemmas 1–2, and proof concern the specified endpoint-difference problem.

**[R4]** H. Alzer and M. K. Kwong. *A Generalization of the Fejér–Jackson Inequality and Related Results*. Moscow Mathematical Journal **20**(3), 441–451 (2020). Publisher page: <https://www.mathjournals.org/mmj/2020-020-003/2020-020-003-001.html>. Used for attribution of the classical sine-sum inequality; the needed statement is proved directly in Part II.

**[R5]** Y. Hachez and Y. Nesterov. *Optimization problems over nonnegative trigonometric polynomials with interpolation constraints*. 15th IFAC World Congress, Barcelona (2002). Complete proceedings paper: <https://skoge.folk.ntnu.no/prost/proceedings/ifac2002/data/content/01650/1650.pdf>. General cone and interpolation methods are antecedents; its numerical example is not identified with the complete derivative-energy frontier proved here.

**[R6]** I. Babich, A. Kudriashov, D. Baranov, and V. Stolyarov. *Limitations of the Current-Phase Relation Measurements by an Asymmetric dc-SQUID*. Nano Letters **23**, 6713 (2023). DOI: <https://doi.org/10.1021/acs.nanolett.3c01970>. Complete author main text: <https://arxiv.org/html/2302.02705v1>. The associated supporting information was not used; the cited constraint discussion is in the main text.


# Part V. The critical spectral resource function and convergence of optimizers

## L1. Precise normalization and main theorems

Let $d=N+1$ and retain the original definition of $E_N(\eta)$: the minimum mean square derivative among real, mean-zero trigonometric polynomials of degree at most $N$, with range one, maximum $(1+\eta)/2$, and minimum $-(1-\eta)/2$, on a period of length $2\pi$. Put

$$
s=\frac{d(1-\eta)}2,
\qquad
\Phi_d(s)=\frac1d E_{d-1}\!\left(1-\frac{2s}{d}\right).
$$

Feasibility is exactly $1\le s\le d/2$. Translate a maximum to zero and add $q=s/d$. The resulting polynomial $P$ satisfies $0\le P\le1$, $P(0)=1$, $\min P=0$, and $\langle P\rangle=s/d$. Define

$$
f_d(t)=P(t/d),\qquad D_d=[-\pi d,\pi d].
$$

When integrating the rescaled periodic function, restrict it to $D_d$. Then

$$
\int_{D_d}f_d(t)\,dt=2\pi s,
\qquad
\frac1{2\pi}\int_{D_d}|f_d'(t)|^2\,dt=\frac{E(P)}d.
$$

The Fourier transform convention is

$$
\widehat f(\xi)=\int_{\mathbb R}f(t)e^{-i\xi t}\,dt;
$$

the inverse transform has the factor $1/(2\pi)$.

For a real parameter $s$, define $\mathcal A_s$ to be the class of real functions $f$ satisfying

$$
\begin{gathered}
f\in L^1(\mathbb R)\cap H^1(\mathbb R),\qquad
0\le f\le1,\qquad f(0)=1,\\
\operatorname{supp}\widehat f\subseteq[-1,1],\qquad
\int_{\mathbb R}f(t)\,dt\le2\pi s.
\end{gathered}
$$

Fourier support is understood distributionally, and functions use their continuous $H^1$ representatives. Set

$$
F(s)=\min_{f\in\mathcal A_s}J(f),
\qquad
J(f)=\frac1{2\pi}\int_{\mathbb R}|f'(t)|^2\,dt.
$$

### Theorem L1. Complete critical limiting frontier

The class $\mathcal A_s$ is nonempty precisely when $s\ge1$. For every $s\ge1$, it has a unique energy minimizer $f_s$. This minimizer is real and even, extends to an entire function of exponential type at most one, and satisfies

$$
\int_{\mathbb R}f_s(t)\,dt=2\pi s.
$$

For every sequence $d\to\infty$ and $s_d\to s\ge1$ with $1\le s_d\le d/2$,

$$
\Phi_d(s_d)\longrightarrow F(s).
$$

For $s>1$, recovery preserves the exact finite-degree mean, maximum, and minimum. At $s=1$, the endpoint theorem supplies the exact limiting value. These are convergence statements for the minima and their optimizers; no full functional $\Gamma$-convergence assertion is required.

The function $F$ is continuous on $[1,\infty)$, strictly decreasing, and strictly convex. It satisfies

$$
\frac4{9\pi^2s}\lt F(s)\le\frac1{15s},
\qquad F(1)=\frac1{15},
$$

and

$$
F(s)=\frac4{9\pi^2s}\left[1+O\!\left(s^{-1}\right)\right]
\qquad(s\to\infty).
$$

Thus its unique minimizer gives an exact characterization of the entire limiting frontier. An elementary closed expression for $F(s)$ at arbitrary $s>1$ is not asserted.

### Theorem L2. Convergence of every nearly optimal shape

Let $P_d$ be exactly feasible polynomials, translated so that $P_d(0)=1$, with $s_d\to s\ge1$ and $E(P_d)/d\to F(s)$. Extend $P_d(t/d)$ by zero outside $D_d$ for the $L^1$ comparison, and extend $d^{-1}P_d'(t/d)$ by zero for the $L^2$ comparison. Then

$$
\left\|P_d(\,\cdot\,/d)\mathbf1_{D_d}-f_s\right\|_{L^1(\mathbb R)}
\longrightarrow0,
$$

$$
\left\|d^{-1}P_d'(\,\cdot\,/d)\mathbf1_{D_d}-f_s'\right\|_{L^2(\mathbb R)}
\longrightarrow0.
$$

On every fixed compact interval, the unextended periodic functions converge to $f_s$ with every fixed derivative. Neither the number nor the positions of finite-degree contacts are assumed in advance. The zero extensions are not asserted to lie in $H^1$; their boundary jumps do not enter the two stated norms.

## L2. The minimum mass and its equality case

We establish the real-line version of the classical Fejér mass inequality. If $f\ge0$ belongs to $L^1(\mathbb R)$ and is bandlimited to $[-1,1]$, Fourier inversion gives an entire extension satisfying

$$
|f(x+iy)|\le\frac{\|\widehat f\|_{L^1(\mathbb R)}}{2\pi}e^{|y|}.
$$

The transform is continuous and vanishes at $\xi=\pm1$, because it is zero outside $[-1,1]$. Poisson summation, justified below, gives

$$
\int_{\mathbb R}f(t)\,dt
=2\pi\sum_{k\in\mathbb Z}f(2\pi k).
\tag{L.1}
$$

In particular, $\int_{\mathbb R}f\ge2\pi f(0)$. To justify (L.1) without a decay assumption, apply Schwartz Poisson summation to $f(t)e^{-\epsilon t^2}$. All derivatives of $f$ are bounded because $\widehat f$ has compact support. On the Fourier side, the transform is the convolution of $\widehat f$ with the normalized Gaussian approximate identity, evaluated at the integers. The term with $n=0$ tends to $\widehat f(0)$; the terms with $n=\pm1$ tend to zero by continuity at the support endpoints. The sum over $|n|\ge2$ tends to zero by a Gaussian-tail bound uniform on the support. On the real side, monotone convergence applies to the nonnegative samples as $\epsilon\downarrow0$. This proves both the identity and finiteness of its sample sum.

If $f(0)=1$ and $\int_{\mathbb R}f=2\pi$, then $f(2\pi k)=0$ for every nonzero integer $k$. Nonnegativity implies $f'(2\pi k)=0$. Also, $f'(0)=0$ when $f\le1$ and $f(0)=1$. Let

$$
f_1(t)=\left(\frac{\sin(t/2)}{t/2}\right)^2,
$$

with the continuous value at zero. The difference $g=f-f_1$ has double zeros at every $2\pi k$, including zero. Hence

$$
h(z)=\frac{g(z)}{\sin^2(z/2)}
$$

is entire. It is bounded on $|\operatorname{Im}z|\ge1$ by the exponential-type bound and the lower bound for $|\sin(z/2)|$ there. In the strip $|\operatorname{Im}z|\le1$, it is uniformly bounded outside fixed disjoint disks around the points $2\pi k$; the maximum modulus principle bounds it inside those disks. Liouville's theorem makes $h$ constant. Since $f,f_1\in L^1(\mathbb R)$, a nonzero constant multiple of $\sin^2(t/2)$ is impossible. Thus $f=f_1$. Direct Fourier integration gives $J(f_1)=1/15$.

The mass inequality excludes $\mathcal A_s$ when $s<1$. For $s\ge1$, the dilations $f_1(t/s)$ belong to $\mathcal A_s$, have mass $2\pi s$, and have energy $1/(15s)$.

## L3. Existence, uniqueness, saturation, and value properties

Take a minimizing sequence in $\mathcal A_s$. Its squared $L^2$ norms are bounded by $\int_{\mathbb R}f\le2\pi s$, because $0\le f\le1$, and its derivatives have uniformly bounded $L^2$ norms. Weak $H^1$ compactness and local uniform compactness give a limit satisfying $f(0)=1$, $0\le f\le1$, and the same Fourier-support restriction. Fatou's lemma bounds its mass, while weak lower semicontinuity bounds its energy. This proves existence.

The admissible set is convex. Equality in the strictly convex derivative energy for two minimizers would make their derivatives equal. Their difference would be constant, which membership in $L^1(\mathbb R)$ forces to be zero. The minimizer is therefore unique. Reflection preserves all conditions, so the minimizer is even.

Write

$$
m=\frac1{2\pi}\int_{\mathbb R}f_s(t)\,dt.
$$

If $m\lt s$, the dilation $f_s(t/a)$ with $a=s/m>1$ remains bandlimited to $[-1,1]$, has exactly the allowed mass, and has energy $J(f_s)/a\lt J(f_s)$. The energy is positive: a zero derivative would make the integrable function constant zero, contradicting $f_s(0)=1$. Thus the mass constraint is saturated.

For $s_2>s_1\ge1$, dilation of $f_{s_1}$ gives

$$
F(s_2)\le\frac{s_1}{s_2}F(s_1)\lt F(s_1).
\tag{L.2}
$$

Convex combinations of the two distinct exact-mass minimizers prove strict convexity of $F$, since their derivative vectors differ. A finite convex function is continuous on $(1,\infty)$. At one, weak compactness gives the lower-limit bound $F(1)$, while $1/(15s)$ gives the upper-limit bound. Hence $F$ is right-continuous there.

## L4. A strict bandwidth penalty at every finite critical budget

Let $a=3\pi s$ and

$$
c_s(t)=\left(1-\frac{|t|}{a}\right)_+^2.
$$

This function has peak one and mass $2\pi s$. For every nonnegative $H^1$ function $f$ of that exact mass with $f(0)=1$, integration by parts gives

$$
\begin{aligned}
J(f)-\frac4{9\pi^2s}
&=\frac1{2\pi}\int_{\mathbb R}|(f-c_s)'(t)|^2\,dt\\
&\quad+\frac2{\pi a^2}\int_{|t|\ge a}f(t)\,dt.
\end{aligned}
\tag{L.3}
$$

Indeed,

$$
c_s''=\frac2{a^2}\mathbf1_{(-a,a)}-\frac4a\delta_0
$$

in the sense of distributions, and its derivative vanishes at the two support endpoints. Expanding the square and using the prescribed mass and value at zero proves (L.3). Apply it to $f_s$. Equality would force $f_s=c_s$, whereas an entire nonzero function cannot equal a compactly supported cap. Consequently

$$
F(s)>\frac4{9\pi^2s}.
$$

The compact cap and its unrestricted sharp inequality belong to the classical Gagliardo–Nirenberg structure retained in Part I. The identity proves strict separation for the sharp limiting function. The qualitative persistence of a positive penalty is already a consequence of the inherited finite-order tail certificate, Theorem F.4. Indeed, for $d\ge3s$ that certificate gives

$$
\frac{\Phi_d(s)}{4/(9\pi^2s)}
\ge1+\frac{2d}{\pi^2s}
\sum_{n\ge d}\frac{[1-\operatorname{sinc}(3\pi sn/d)]^2}{n^2}
\ge1+\frac2{\pi^2s}\left(1-\frac1{3\pi s}\right)^2>1.
$$

Here $|\operatorname{sinc}(3\pi sn/d)|\le1/(3\pi s)$ and
$\sum_{n\ge d}n^{-2}\ge1/d$. Thus no new priority is assigned to the bare
existence of this critical penalty. The additional statements identify its
sharp limiting value, prove exact-constraint recovery, and determine the
unique profile approached by every near optimizer.

## L5. Compactness lower bound for the original finite-degree problem

Let exactly feasible polynomials $P_d$ satisfy bounded $E(P_d)/d$ and $s_d\to s$. The classical trigonometric Bernstein inequality gives, for every integer $k\ge0$,

$$
\sup_{t\in\mathbb R}
\left|\frac{d^k}{dt^k}P_d(t/d)\right|
\le\left(\frac{d-1}{d}\right)^k\le1.
$$

Every subsequence therefore has a further subsequence converging, with all fixed derivatives on compact intervals, to a function $f$ satisfying $0\le f\le1$ and $f(0)=1$. The bound

$$
|P_d(z/d)|\le\exp\!\left(\frac{d-1}{d}|\operatorname{Im}z|\right)
$$

gives a common exponential-type bound. Alternatively, distributional Fourier convergence shows that the limit is bandlimited to $[-1,1]$. Fatou's lemma on increasing finite intervals gives

$$
\int_{\mathbb R}f(t)\,dt\le2\pi s,
\qquad
J(f)\le\liminf_{d\to\infty}\frac{E(P_d)}d.
$$

Thus $f\in\mathcal A_s$, and the lower bound is $F(s)$.

This argument does not assume that all finite-domain mass remains near zero. Absence of escaping mass follows later from optimality and saturation, in Section L8.

## L6. Positive, fast-decaying approximation of the limiting minimizer

Fix $s>1$. We seek nonnegative Schwartz functions $g$ with

$$
0\le g\le1,\qquad g(0)=1,\qquad
\operatorname{supp}\widehat g\subseteq[-b,b]\quad(b<1),
\qquad \int_{\mathbb R}g=2\pi s,
$$

and with $J(g)$ arbitrarily close to $F(s)$.

Choose $s_0\in(1,s)$. For small $\alpha>0$, set

$$
h_\alpha=(1-\alpha)f_s+\alpha f_{s_0},
\qquad
m_\alpha=(1-\alpha)s+\alpha s_0\lt s.
$$

The function $h_\alpha$ has mass $2\pi m_\alpha$, peak one, bandwidth at most one, and energy tending to $F(s)$. Dilate it by a factor $a$ in a compact interval strictly above one whose interior contains $s/m_\alpha$. The dilated bandwidth is at most $1/a<1$.

Choose a real, even, nonnegative $C^\infty$ probability density $\psi$ of compact support in frequency space. Its Fourier integral

$$
v(t)=\int_{\mathbb R}\psi(u)e^{iut}\,du
$$

is a real Schwartz function, with $v(0)=1$ and $|v|\le1$. The multiplier

$$
w_\delta(t)=v(\delta t)^2
$$

is nonnegative and Schwartz, satisfies $w_\delta(0)=1$ and $w_\delta\le1$, and has arbitrarily small compact Fourier support as $\delta\downarrow0$. Choose $\delta$ so that the sum of this support and the interval $[-1/a,1/a]$ stays strictly inside $[-1,1]$, uniformly throughout the chosen interval of $a$.

For each such $a$, define

$$
g_{\alpha,\delta,a}(t)=h_\alpha(t/a)w_\delta(t).
$$

Every derivative of $h_\alpha$ is bounded, so $g_{\alpha,\delta,a}$ is Schwartz. Its mass tends uniformly over the compact interval of $a$ to $2\pi a m_\alpha$, by dominated convergence after the change of variable $t=au$. At the two endpoints bracketing $s/m_\alpha$, these limiting masses lie on opposite sides of $2\pi s$. Continuity and the intermediate value theorem give $a=a(\alpha,\delta)$ with mass exactly $2\pi s$. This factor remains greater than one and tends to $s/m_\alpha$ as $\delta\downarrow0$.

For the derivative norm, the term

$$
a^{-1}h_\alpha'(t/a)w_\delta(t)
$$

converges in $L^2$ to the dilated derivative. The additional term $h_\alpha(t/a)w_\delta'(t)$ has $L^2$ norm at most

$$
C\delta\,\|h_\alpha(\,\cdot\,/a)\|_2,
$$

because $w_\delta'$ is uniformly $O(\delta)$. Thus $J(g_{\alpha,\delta,a})$ tends to $J(h_\alpha)/(s/m_\alpha)$, and this tends to $F(s)$ as $\alpha\downarrow0$. This proves the required positive approximation without a density assumption on spectral factors.

## L7. Periodization and exact recovery of all finite constraints

Fix such a function $g$, with mass $2\pi s$, Fourier support in $[-b,b]$ for some $b<1$, and maximum one at zero. For $\lambda$ in a fixed sufficiently small interval about one, let

$$
P_{d,\lambda}(x)=\sum_{k\in\mathbb Z}
 g\!\left(\frac{d(x+2\pi k)}\lambda\right).
$$

Schwartz decay gives normal convergence with all derivatives. Poisson summation shows that this is a nonnegative real trigonometric polynomial whose $n$th Fourier coefficient is

$$
\frac{\lambda}{2\pi d}\,
\widehat g\!\left(\frac{\lambda n}{d}\right).
$$

Its degree is at most $bd/\lambda$, and hence at most $d-1$ for all sufficiently large $d$, uniformly in the chosen interval. Its mean is $\lambda s/d$.

Let $A_{d,\lambda}$ and $B_{d,\lambda}$ denote its actual global maximum and minimum. Uniformly in $\lambda$, for every chosen positive integer $K$,

$$
A_{d,\lambda}=1+O_K(d^{-K}),
\qquad
0\le B_{d,\lambda}=O_K(d^{-K}).
\tag{L.4}
$$

To bound the maximum, select the term whose real argument lies in $[-\pi d/\lambda,\pi d/\lambda]$. This term is at most one, and the remaining terms have a summable Schwartz tail. Evaluation at zero gives a lower bound of one. Evaluation at $\pi$ bounds the minimum. Therefore

$$
Q_{d,\lambda}(x)=
\frac{P_{d,\lambda}(x)-B_{d,\lambda}}
{A_{d,\lambda}-B_{d,\lambda}}
$$

has exact minimum zero and maximum one. Its rescaled mean satisfies

$$
d\langle Q_{d,\lambda}\rangle
=\lambda s+O_K(d^{1-K}).
\tag{L.5}
$$

This expression is continuous in $\lambda$, because extrema of a continuous family on a compact phase circle depend continuously on the parameter. For a fixed target $s$ and sufficiently large $d$, the values at $\lambda=1-1/d$ and $\lambda=1+1/d$ lie on opposite sides of $s$, using (L.5) with $K>2$. The intermediate value theorem supplies $\lambda_d$ between them such that $\langle Q_{d,\lambda_d}\rangle=s/d$ exactly.

For targets $s_d\to s$, use instead the two endpoints

$$
\lambda=\frac{s_d}{s}-\frac1d,
\qquad
\lambda=\frac{s_d}{s}+\frac1d.
$$

The same estimate brackets $s_d$ and gives $\lambda_d=s_d/s+O(d^{-1})\to1$, while preserving the bandwidth condition.

After the change of variable $t=dx$, Schwartz decay of $g$ and $g'$ gives

$$
\frac1dE(Q_{d,\lambda_d})\longrightarrow J(g).
$$

For example, on $D_d$ the derivative of the rescaled periodization differs from $\lambda_d^{-1}g'(t/\lambda_d)$ by a uniformly $O_K(d^{-K})$ tail. Its $L^2$ norm tends to zero, and the omitted real-line derivative tail does likewise. The range normalization tends to one by (L.4). Subtracting $s_d/d$ and translating an actual maximum to zero produces an exactly feasible original current. Translation changes neither energy nor extrema. First take $d\to\infty$, then choose $g$ with energy arbitrarily close to $F(s)$. This proves the upper-limit bound, and hence Theorem L1 for $s>1$.

At $s=1$, use the exact Fejér endpoint. When $s_d\to1$ but $s_d>1$, the uniform finite-$d$ endpoint construction in Part VI provides exactly feasible currents with $\Phi_d(s_d)\to1/15$. This direct uniform construction handles the endpoint without a diagonal argument that might lose the prescribed means.

## L8. Strong convergence of all nearly optimal sequences

Compactness in Section L5 makes every local limit $f$ admissible, with energy at most $F(s)$. Uniqueness forces $f=f_s$ and equality of the energies. Every subsequence therefore has the same local limit, proving convergence of the entire sequence with all fixed derivatives on compact intervals.

Mass saturation gives

$$
\int_{\mathbb R}f_s=2\pi s
=\lim_{d\to\infty}2\pi s_d.
$$

Apply Scheffé's argument to the nonnegative, zero-extended finite-window functions. The integral of their absolute difference from $f_s$ equals the sum of their total masses minus twice the integral of their pointwise minimum with $f_s$. The latter integral tends to $\int_{\mathbb R}f_s$ by dominated convergence. This proves the asserted $L^1$ convergence.

The zero-extended ordinary derivatives have $L^2$ norms tending to $\|f_s'\|_2$. Local convergence and uniformly bounded global $L^2$ norms give weak $L^2$ convergence to $f_s'$. Weak convergence together with convergence of norms implies strong convergence. No assertion identifies these zero-extended ordinary derivatives with distributional derivatives across the interval endpoints.

## L9. The large-allowance connection and an explicit positive construction

Write $\operatorname{sinc}x=\sin x/x$, with its continuous value at zero. Let

$$
K(t)=c\,\operatorname{sinc}^4(t/4),
$$

where $c>0$ is chosen so that $\int_{\mathbb R}K=1$. This function is nonnegative, even, bandlimited to $[-1,1]$, and has finite second absolute moment. Its Fourier transform is nonnegative, because the transform of the fourth power of a sinc function is a convolution of four nonnegative interval indicators.

For

$$
c_\tau(t)=\left(1-\frac{|t|}{3\pi\tau}\right)_+^2,
\qquad a=3\pi\tau,
$$

the Fourier transform is

$$
\widehat c_\tau(\xi)=
\frac4{a\xi^2}\bigl[1-\operatorname{sinc}(a\xi)\bigr],
$$

with its continuous value at zero. It too is nonnegative. Thus $H_\tau=c_\tau*K$ has a nonnegative Fourier transform, implying $H_\tau(t)\le H_\tau(0)$ for every real $t$. It is also nonnegative. Put $A_\tau=H_\tau(0)$.

The finite moments of $K$ and the elementary cap formula give

$$
A_\tau=1-\frac{2m_1}{3\pi\tau}+O(\tau^{-2}),
\qquad
\frac\tau{A_\tau}=\tau+\frac{2m_1}{3\pi}+O(\tau^{-1}),
\tag{L.6}
$$

where $m_1=\int_{\mathbb R}|t|K(t)\,dt$. By the second moment, the omitted region $|t|>a$ contributes $O(a^{-2})$ to the required bound; no pointwise tail expansion is used. Continuity and bracketing therefore show that, for every sufficiently large $s$, there is $\tau=s-O(1)$ with $\tau/A_\tau=s$. Then $H_\tau/A_\tau$ belongs to $\mathcal A_s$, has exact mass and maximum one, and has Fourier support in $[-1,1]$. Young's inequality yields

$$
\begin{aligned}
J(H_\tau/A_\tau)
&\le\frac{J(c_\tau)}{A_\tau^2}
=\frac4{9\pi^2\tau A_\tau^2}\\
&=\frac4{9\pi^2s}\left[1+O\!\left(s^{-1}\right)\right].
\end{aligned}
\tag{L.7}
$$

Together with the strict lower bound, this proves the large-$s$ asymptotic in Theorem L1. No sharp second asymptotic coefficient is asserted in this regime.

## L10. A universal resource penalty and its physical meaning

For $d\ge3s$, the original unrestricted periodic waveform minimum at the same efficiency is

$$
e_\infty\!\left(1-\frac{2s}{d}\right)=\frac{16d}{9s}.
$$

This condition holds automatically for every fixed $s$ and sufficiently large $d$; for smaller $d$, the appropriate branch of the original piecewise periodic formula must be used. Consequently the exact limiting ratio of the finite-spectrum resource to the unrestricted periodic minimum is

$$
R(s)=\frac{9\pi^2s}{4}F(s).
$$

It is continuous and nonincreasing by (L.2), and

$$
1\lt R(s)\le\frac{3\pi^2}{20},
\qquad
R(1)=\frac{3\pi^2}{20},
\qquad
R(s)\longrightarrow1\quad(s\to\infty).
$$

Every finite critical harmonic allowance therefore retains a strictly positive resource excess, and all nearly optimal rescaled waveforms approach the single profile $f_s$. This characterizes the critical resource frontier and its optimizer. Numerical plots approximate this definition and do not replace its analytic proof.

The quantity $E$ is the full-cycle mean square phase slope. As in Part I, it is proportional to the mean square inverse differential Josephson inductance at the same specified port and phase coordinate. It is not dissipated power, operating energy, junction count, or a switching-current quantity. The conclusions do not establish performance for a specified microscopic fabrication family. The static-inductance results in Part III remain valid, but their nonlinear phase map generally changes bandwidth, so the two admissible classes are not automatically combined.

## L11. Scope and inherited results

The results establish the full critical limiting regime, a unique limiting optimizer, and convergence of all nearly optimal shapes. They do not give an elementary closed solution of the finite-$N$ frontier for every $N\ge4$, an elementary formula for $F(s)$ at general $s>1$, a sharp large-$s$ second correction, or a construction with arbitrary fixed microscopic array resources. Part VI supplies the explicit sharp endpoint expansion and finite-$d$ uniform error bounds.

The underlying Fejér inequalities, Paley–Wiener compactness, positive multipliers, Poisson periodization, Hilbert-space lower semicontinuity, and unrestricted Gagliardo–Nirenberg cap structure are classical tools. All correct conclusions of Parts I–IV are retained.


# Part VI. Uniform endpoint expansion at finite harmonic cutoff

## E1. Exact finite-order statement

Use the original normalization, with $I$ ranging over real trigonometric polynomials:

$$
\begin{aligned}
E_N(\eta)=\min\Bigl\{&\frac1{2\pi}\int_{-\pi}^{\pi}|I'(x)|^2\,dx:\\
&\deg I\le N,\quad \langle I\rangle=0,\\
&\max I=\frac{1+\eta}{2},\quad
\min I=-\frac{1-\eta}{2}\Bigr\}.
\end{aligned}
$$

Set $d=N+1\ge3$, and parameterize distance from the exact Fejér efficiency endpoint by

$$
q=\frac{1-\eta}{2}=\frac{1+\varepsilon}{d},\qquad
\eta=1-\frac{2(1+\varepsilon)}d,
\qquad 0\le\varepsilon\le\frac1{100}.
\tag{E.1}
$$

Thus the efficiency gap below the endpoint is exactly $2\varepsilon/d$. Define

$$
F_d(\varepsilon)=\Phi_d(1+\varepsilon)
=\frac1dE_{d-1}\left(1-\frac{2(1+\varepsilon)}d\right),
\qquad b_d=\frac{1-d^{-4}}{15},
$$

$$
\sigma_d^2=
\frac{(d-2)(d-1)(d+1)(d+2)(3d^4+25d^2+92)}{1575d^8}.
\tag{E.2}
$$

**Theorem E1 (uniform square-root law).** For every integer $d\ge3$ and every $0\le\varepsilon\le1/100$,

$$
\boxed{\left|F_d(\varepsilon)-b_d+\sigma_d\sqrt\varepsilon\right|
\le5\varepsilon.}
\tag{E.3}
$$

Both sides compare the actual optimization over all real trigonometric currents, with their exact global maximum and minimum. The upper estimate is witnessed by an explicit admissible polynomial described below; it is not merely a lower-cone relaxation or a sampled phase construction. The number 5 is an explicit convenient remainder constant, not an optimal constant. In particular,

$$
\lim_{\varepsilon\downarrow0}
\frac{F_d(0)-F_d(\varepsilon)}{\sqrt\varepsilon}=\sigma_d
\quad\text{for each }d\ge3,
$$

and the estimate is uniform in the cutoff $d$.

Since

$$
\sigma_d^2=\frac1{525}+\frac2{315d^2}-\frac1{75d^4}
-\frac8{35d^6}+\frac{368}{1575d^8},
\tag{E.4}
$$

any sequence $d\to\infty$, $\varepsilon_d\downarrow0$ obeys the sharp joint endpoint law

$$
F_d(\varepsilon_d)
=\frac{1-d^{-4}}{15}-\sqrt{\frac{\varepsilon_d}{525}}
+O\left(\varepsilon_d+\frac{\sqrt{\varepsilon_d}}{d^2}\right),
\tag{E.5}
$$

with universal constants. Retaining $b_d$ matters if $\varepsilon_d$ is extremely small; replacing it by $1/15$ incurs a further $1/(15d^4)$ error.

## E2. Spectral factor parameterization

Translate a maximum of an admissible current to zero and put $P=I+q$. Then

$$
0\le P\le1,\qquad P(0)=1,\qquad \min P=0,\qquad\langle P\rangle=q.
$$

The classical finite Fejér–Riesz factorization, proved in the preceding parts, supplies

$$
P(x)=|A(x)|^2,\qquad A(x)=\sum_{j=0}^{d-1}a_je^{ijx}.
$$

Multiply all $a_j$ by a common unit complex number to arrange $A(0)=1$. Parseval gives

$$
\sum_j a_j=1,\qquad \sum_j|a_j|^2=\frac{1+\varepsilon}{d}.
$$

For $\varepsilon>0$, write exactly

$$
a_j=\frac{1+\sqrt\varepsilon\,v_j}{d},
\qquad \frac1d\sum_jv_j=0,
\qquad \frac1d\sum_j|v_j|^2=1.
\tag{E.6}
$$

Let

$$
A_0(x)=\frac1d\sum_{j=0}^{d-1}e^{ijx},
\qquad V(x)=\frac1d\sum_{j=0}^{d-1}v_je^{ijx}.
$$

Then $P=P_0+\sqrt\varepsilon P_1+\varepsilon P_2$, where

$$
P_0=|A_0|^2,\qquad P_1=2\operatorname{Re}(A_0\overline V),
\qquad P_2=|V|^2.
\tag{E.7}
$$

For any real degree-$d-1$ trigonometric polynomial $R$, put
$J_d(R)=d^{-1}\langle|R'|^2\rangle$.
Direct Parseval summation gives $J_d(P_0)=b_d$.

## E3. Explicit gradient and exact norm

Define

$$
T_d(m)=\sum_{k=1}^m k^2(d-k)
=\frac{dm(m+1)(2m+1)}6-\frac{m^2(m+1)^2}4,
$$

$$
\begin{aligned}
H_{d,j}&=\frac4{d^4}\{T_d(j)+T_d(d-1-j)\},\\
\bar H_d&=\frac1d\sum_{j=0}^{d-1}H_{d,j}=4b_d,
\qquad h_{d,j}=H_{d,j}-\bar H_d.
\end{aligned}
\tag{E.8}
$$

Expansion of the autocorrelations of $A$ yields the linear energy term

$$
J_d(P)=b_d+\sqrt\varepsilon L_d(v)+R_d,
\qquad L_d(v)=\frac1d\sum_jh_{d,j}\operatorname{Re}v_j.
\tag{E.9}
$$

For clarity, the positive-frequency coefficient of $P_0$ is $(d-k)/d^2$; the corresponding coefficient of $P_1$ is
$d^{-2}\sum_{j=0}^{d-1-k}(v_{j+k}+\overline v_j)$. Therefore the derivative of
$2d^{-1}\sum_{k=1}^{d-1}k^2|\widehat P(k)|^2$ at $P_0$ equals (E.9), with (E.8).

Finite polynomial sums give

$$
\frac1d\sum_jh_{d,j}^2=\sigma_d^2.
\tag{E.10}
$$

All identities in (E.8)–(E.10) follow by expanding finite power sums; they are rational polynomial identities in the positive integer $d$. In particular $\sigma_d>0$ for $d\ge3$. Cauchy–Schwarz on the real part of the complex vector gives

$$
L_d(v)\ge-\sigma_d,
\tag{E.11}
$$

with equality exactly for

$$
v_j^*=-h_{d,j}/\sigma_d.
\tag{E.12}
$$

These coefficients are real and palindromic because $H_{d,j}=H_{d,d-1-j}$.

## E4. A remainder bound independent of the cutoff

All norms below use $dx/(2\pi)$. Cauchy–Schwarz and (E.6) imply

$$
\|A_0\|_\infty\le1,\quad \|V\|_\infty\le1,
\quad \|V\|_2=d^{-1/2}.
$$

Thus $\|P_1\|_2\le2d^{-1/2}$ and $\|P_2\|_2\le d^{-1/2}$.
The Fourier support gives $\|R'\|_2\le(d-1)\|R\|_2$, hence

$$
J_d(P_1)\le4,\qquad J_d(P_2)\le1,\qquad J_d(P_0)\le1/15.
$$

Expanding the quadratic energy and bounding its bilinear terms by Cauchy–Schwarz gives

$$
|R_d|\le\varepsilon\left(4+\frac2{\sqrt{15}}
+4\sqrt\varepsilon+\varepsilon\right)\le5\varepsilon
\quad(0\le\varepsilon\le1/100).
\tag{E.13}
$$

This applies to every admissible current and, more generally, every factor vector satisfying (E.6). Combining (E.9), (E.11), and (E.13) proves the lower half of (E.3).

## E5. Exact upper construction: positivity, peak and a genuine zero

Use (E.12) in (E.6), and define $P^*=|A^*|^2$.
The mean is exactly $(1+\varepsilon)/d$ and $A^*(0)=1$.
Its global range requires both the maximum and a genuine zero, as verified next.

First, for all $d\ge3$,

$$
\sigma_d^2\ge1/525,\qquad |h_{d,j}|\le4/15.
\tag{E.14}
$$

To check the first inequality, write $y=d^2\ge9$. The numerator of
$\sigma_d^2-1/525$, after multiplication by $1575d^8$, is
$10y^3-21y^2-360y+368$. It is positive since
$y^2(10y-21)-360y+368\ge69y^2-360y+368>0$.
For the second inequality, $H_{d,j}\ge0$, and

$$
H_{d,j+1}-H_{d,j}
=\frac4{d^4}(j+1)(d-1-j)(2j+2-d),
$$

so the maximum of $H_{d,j}$ is at an endpoint. There
$h_{d,0}=1/15-1/(3d^2)+4/(15d^4)\le1/15$; below, $h_{d,j}\ge-\bar H_d\ge-4/15$.
Consequently $|v_j^*|\le4\sqrt{525}/15=4\sqrt{21}/3$. For
$\sqrt\varepsilon\le1/10$, every $a_j^*$ is strictly positive. Therefore
$|A^*(x)|\le\sum_ja_j^*=1$ for every real $x$, and $P^*(0)=1$ is a global maximum.

The centered factor

$$
Q^*(x)=e^{-i(d-1)x/2}A^*(x)
$$

is real for real $x$ because the coefficients are real and palindromic. It satisfies $Q^*(0)=1$. At $x_d=3\pi/d\in(0,\pi]$,

$$
Q_0(x_d)=\frac{\sin(dx_d/2)}{d\sin(x_d/2)}
=-\frac1{d\sin(3\pi/(2d))}\le-\frac2{3\pi}.
$$

The perturbation in the centered factor is bounded by
$\sqrt\varepsilon\,d^{-1}\sum_j|v_j^*|\le\sqrt\varepsilon$.
Hence

$$
Q^*(x_d)\le-2/(3\pi)+1/10<0.
\tag{E.15}
$$

The intermediate value theorem provides $x_0\in(0,x_d)$ with $Q^*(x_0)=0$. Thus $P^*(x_0)=0$, so its exact minimum is zero.
The current $I^*=P^*-(1+\varepsilon)/d$ has mean zero, exact range one, and exactly the efficiency in (E.1). Since $L_d(v^*)=-\sigma_d$, (E.13) proves the upper half of (E.3). The sign argument applies uniformly to every integer $d\ge3$.

## E6. Quantitative leading-shape rigidity

For $0<\varepsilon\le1/100$, let $I$ be any admissible competitor, with factor vector $v$ normalized as in (E.6), and put
$\Delta=J_d(P)-F_d(\varepsilon)\ge0$. From (E.3), (E.9) and (E.13),

$$
\sqrt\varepsilon\{L_d(v)+\sigma_d\}\le\Delta+10\varepsilon.
$$

Since $\|v\|_{\ell_d^2}=\|v^*\|_{\ell_d^2}=1$,

$$
\boxed{\frac1d\sum_j|v_j-v_j^*|^2
\le\frac{2(\Delta+10\varepsilon)}{\sigma_d\sqrt\varepsilon},
\qquad 0<\varepsilon\le1/100.}
\tag{E.16}
$$

Here $\ell_d^2$ denotes the normalized discrete norm, and the phase of the factor is fixed by $A(0)=1$.
In particular, any family with energy excess $o(\sqrt\varepsilon)$ is forced toward the same leading spectral-factor direction as $\varepsilon\downarrow0$, uniformly in $d\ge3$. For exact minimizers (E.16) gives an explicit $O(\varepsilon^{1/4})$ bound in the normalized factor norm; it does not claim that this rigidity rate is optimal.

The limiting normalized direction is

$$
h(u)=\frac1{15}-2u^2(1-u)^2,
\qquad v_*(u)=-\sqrt{525}\,h(u),\quad 0\le u\le1,
$$

with $\int_0^1h=0$ and $\int_0^1h^2=1/525$. Thus the most efficient first movement away from the Fejér waveform increases middle spectral-factor weights and decreases endpoint weights. These are spectral-factor coefficients, not independently controlled Josephson junction amplitudes; no device-count interpretation is attached.

## E7. Consequence for the joint spectral penalty

For $d\ge4$ and the range (E.1), one has $d\ge3(1+\varepsilon)$, so the high-efficiency unrestricted-spectrum reference is
$e_\infty=16d/[9(1+\varepsilon)]$ and $e_N=4\pi^2dF_d$.
Hence

$$
\frac{e_N}{e_\infty}
=\frac{9\pi^2}{4}(1+\varepsilon)
\left\{\frac{1-d^{-4}}{15}-\sigma_d\sqrt\varepsilon+O(\varepsilon)\right\},
\tag{E.17}
$$

with a uniform remainder. In the joint large-cutoff, near-endpoint regime this becomes

$$
\frac{e_N}{e_\infty}
=\frac{3\pi^2}{20}
-\frac{9\pi^2}{20\sqrt{21}}\sqrt\varepsilon
+O\left(\varepsilon+d^{-4}+d^{-2}\sqrt\varepsilon\right).
\tag{E.18}
$$

The inherited endpoint penalty $3\pi^2/20$ is retained. Equations (E.17)–(E.18) quantify its sharp square-root relaxation and finite-cutoff coefficient with a uniform error and an exactly feasible construction. The endpoint result alone does not determine the full fixed-$s>1$ critical curve, which is characterized in Part V, or provide a finite-component physical realization theorem.

## E8. Attribution and limits

Fejér–Riesz factorization, Cauchy–Schwarz, Parseval, and elementary Fourier derivative bounds are classical inputs. The endpoint Fejér waveform and energy are inherited from the preceding parts. The results identify the exact coefficient $\sigma_d$, a uniform two-sided error, a construction with the exact global range, and leading-factor rigidity for the coupled efficiency/slope problem. Section E9 additionally identifies $\gamma_d$ and proves a uniform $O(\varepsilon^{3/2})$ remainder. The explicit construction is second-order accurate: its energy agrees with the minimum through the term proportional to $\varepsilon$, with an $O(\varepsilon^{3/2})$ error uniform in $d$. These statements do not characterize the full optimizer for positive $\varepsilon$. Its existence follows from finite-dimensional compactness.

## E9. A sharper second-order law, with a uniform explicit remainder

The first-order theorem can be sharpened without identifying the exact nonlinear optimizer. Put

$$
\gamma_d=
\frac{353d^8+9240d^6+80109d^4+102610d^2-2049912}
{6435d^4(3d^4+25d^2+92)}.
\tag{E.19}
$$

**Theorem E2 (uniform second-order law).** On the same entire parameter range as Theorem E1,

$$
\boxed{\left|F_d(\varepsilon)-b_d+\sigma_d\sqrt\varepsilon
-\gamma_d\varepsilon\right|\le1151\varepsilon^{3/2}.}
\tag{E.20}
$$

Again the constant is convenient rather than optimal. In particular $\gamma_d\to353/19305$.

**Proof.** Set $t=\sqrt\varepsilon$ and define the quadratic coefficient

$$
Q_d(v)=J_d(P_1(v))+2\mathcal B_d(P_0,P_2(v)),
\quad \mathcal B_d(R,S)=d^{-1}\langle R'S'\rangle.
$$

Expansion of (E.7) yields

$$
J_d(P)=b_d+tL_d(v)+t^2Q_d(v)+\mathcal R_3,
\qquad |\mathcal R_3|\le4t^3+t^4\le5t^3.
\tag{E.21}
$$

For two normalized vectors $v,w$ in (E.6), write
$D=\|v-w\|_{\ell_d^2}$. The Fourier polynomial bounds used in Section E4 imply

$$
J_d(P_1(v)-P_1(w))^{1/2}\le2D,
\quad J_d(P_2(v)-P_2(w))^{1/2}\le2D.
$$

The second inequality follows from
$\||V|^2-|W|^2\|_2\le(\|V\|_\infty+\|W\|_\infty)\|V-W\|_2
\le2D/\sqrt d$, followed by the Fourier derivative bound.
Consequently

$$
|Q_d(v)-Q_d(w)|\le(8+4/\sqrt{15})D\le10D.
\tag{E.22}
$$

For $w=v^*$, the exact linear identity is
$L_d(v)=-\sigma_d+\sigma_d D^2/2$.
Thus (E.21)–(E.22) give

$$
J_d(P)\ge b_d-\sigma_dt+t^2Q_d(v^*)
+\frac{\sigma_dt}{2}D^2-10t^2D-5t^3
\ge b_d-\sigma_dt+t^2Q_d(v^*)
-(5+50/\sigma_d)t^3.
$$

Since $\sigma_d\ge1/\sqrt{525}$, one has
$5+50/\sigma_d\le5+50\sqrt{525}<1151$.
The explicit globally feasible construction $v=v^*$ from Section E5 gives the reverse inequality with error $5t^3$. It remains to evaluate $Q_d(v^*)$.

Let

$$
H_1(k)=\sum_{j=0}^{d-1-k}(h_{d,j+k}+h_{d,j}),
\qquad H_2(k)=\sum_{j=0}^{d-1-k}h_{d,j+k}h_{d,j}.
$$

The quadratic coefficient is exactly

$$
Q_d(v^*)=\frac{2}{d^5\sigma_d^2}
\sum_{k=1}^{d-1}k^2\{H_1(k)^2+2(d-k)H_2(k)\}.
\tag{E.23}
$$

Substitution of (E.8) and finite power sums reduces this rational expression to (E.19). This proves (E.20). In the independently known exact low-order frontiers, $\gamma_3=4/81$ and $\gamma_4=5/128$, agreeing with direct expansion of their closed formulas. $\square$

Combining the critical scaling limit $F(s)=\lim_{d\to\infty}F_d(s-1)$ from Theorem L1 with (E.20) gives

$$
\boxed{F(1+\varepsilon)=\frac1{15}-\sqrt{\frac{\varepsilon}{525}}
+\frac{353}{19305}\varepsilon+O(\varepsilon^{3/2}),}
\tag{E.24}
$$

with the same explicit error constant 1151. The finite-order statement (E.20) does not depend on Theorem L1.


# Part VII. Exact finite-order convex reduction, certificates, and local inverse design

## G1. A faithful convex reduction and uniqueness

For $d=N+1\ge3$, define

$$
S=\sum_{n=1}^{N}\frac1{n^2},
\qquad
K(x)=\sum_{n=1}^{N}\frac{\cos(nx)}{n^2},
$$

$$
S_o=\sum_{\substack{1\le n\le N\\n\text{ odd}}}\frac1{n^2},
\qquad
S_e=\sum_{\substack{1\le n\le N\\n\text{ even}}}\frac1{n^2},
\qquad
r_N=\frac{S_e}{S_o},
\qquad
q_c=\frac{1-r_N}{2}.
$$

The inherited Fejér–Jackson lemma states that $K$ has its unique maximum $S$ at zero modulo $2\pi$ and its minimum $S_e-S_o$ at $\pi$. Let $\mathcal T_N^{\mathbb R}$ denote the real trigonometric polynomials of degree at most $N$. For $q\in[1/d,1/2]$, define

$$
\mathcal X_N(q)=
\left\{
P\in\mathcal T_N^{\mathbb R}:
\langle P\rangle=q,\quad P(0)=1,\quad 0\le P\le1
\right\}.
\tag{G.1}
$$

Here $\langle P\rangle=(2\pi)^{-1}\int_{-\pi}^{\pi}P(x)\,dx$. Write

$$
E(P)=\frac1{2\pi}\int_{-\pi}^{\pi}|P'(x)|^2\,dx,
\qquad
G_N(q)=\min_{P\in\mathcal X_N(q)}E(P).
$$

The set is nonempty. Indeed, if $P_{\mathrm F}$ is the normalized Fejér polynomial of mean $1/d$ and maximum one, then

$$
P=\alpha+(1-\alpha)P_{\mathrm F},
\qquad
\alpha=\frac{dq-1}{d-1},
$$

has mean $q$, value one at zero, and values in $[0,1]$. The coefficient set is compact, and derivative energy is strictly convex after fixing the mean. Thus there is a unique minimizer $P_{N,q}$. Reflection $x\mapsto-x$ preserves every constraint, so this minimizer is even. This argument includes arbitrary nonsymmetric competitors.

**Theorem G1 (exact high-efficiency reduction).** If $1/d\le q\le q_c$, the convex minimizer satisfies $\min P_{N,q}=0$, and hence

$$
E_N(1-2q)=G_N(q).
\tag{G.2}
$$

For $q_c\le q\le1/2$, the inherited initial-branch formula gives the unique optimizer of the original problem. Consequently the original finite-order problem with its exact range constraint has a unique optimizer up to phase translation and orientation, for every $N\ge2$ and every feasible $\eta$. The convex formulation gives an exact finite-dimensional characterization of the remaining high-efficiency branch; it does not provide an elementary formula for its solution.

**Proof of the zero-minimum assertion.** Without the two range inequalities, the unique minimizer with mean $q$ and value one at zero is

$$
Q_q(x)=q+(1-q)\frac{K(x)}{S}.
\tag{G.3}
$$

Its cosine coefficients follow by minimizing

$$
\frac12\sum_{n=1}^{N}n^2a_n^2
\quad\text{subject to}\quad
\sum_{n=1}^{N}a_n=1-q;
$$

all sine coefficients vanish. Since $K\le S$, one always has $Q_q\le1$. Its minimum equals

$$
\min Q_q=q+(1-q)\frac{S_e-S_o}{S_o+S_e},
$$

which is negative for $q\lt q_c$ and zero at $q=q_c$. Suppose the convex minimizer $P$ had strictly positive minimum for $q\lt q_c$. For sufficiently small $t>0$, the polynomial

$$
P_t=(1-t)P+tQ_q
$$

remains nonnegative. Both $P$ and $Q_q$ satisfy the upper bound one, and their fixed mean and value at zero are preserved. The unique unconstrained minimizer $Q_q$ differs from $P$, so strict convexity gives $E(P_t)\lt E(P)$, a contradiction. At $q=q_c$, the unconstrained minimizer itself is feasible and has a zero. At $q=1/d$, the inherited Fejér equality classification also applies. $\square$

To obtain uniqueness in the original problem, translate any maximum to zero. If $q\le q_c$, every translated optimal polynomial lies in $\mathcal X_N(q)$ and equals its unique minimizer. For $q\ge q_c$, use the inherited initial-branch equality classification. The two ranges meet at $\eta=1-2q_c=r_N$. This is consistent with the explicit $N=2,3$ solutions. No monotonicity between extrema or restriction to a single minimum is asserted.

Quadratic convex optimization and polynomial positivity are classical. The structural point of (G.2) is that the optimizer satisfies the original exact minimum constraint.

## G2. A convergent finite hierarchy of lower certificates

Since the minimizer is even, write

$$
P(x)=q+\sum_{n=1}^{N}a_n\cos(nx).
$$

For a finite phase set $\Xi$ containing zero, consider the quadratic program

$$
\begin{aligned}
&\text{minimize} &&\frac12\sum_{n=1}^{N}n^2a_n^2,\\
&\text{subject to}&&\sum_{n=1}^{N}a_n=1-q,\\
&&&-q\le\sum_{n=1}^{N}a_n\cos(nx)\le1-q
\qquad(x\in\Xi).
\end{aligned}
\tag{G.4}
$$

Every such problem gives a lower bound for $G_N(q)$. If the phase sets are nested and their union is dense in the phase circle, these bounds increase to $G_N(q)$. Indeed, the lower-bound energies are bounded above by the energy of a feasible continuous competitor, so the coefficient vectors are bounded. Every convergent subsequence satisfies the inequalities at the dense union and therefore everywhere. Energy continuity identifies its limit with the full minimum. A fixed full-rank initial grid is convenient, but unnecessary once this energy bound is used.

A floating-point minimum reported for (G.4) is not by itself a certified lower bound: certification requires a valid dual certificate or a rigorous enclosure of the optimization error.

An upper certificate requires the actual continuous extrema. With $u=\cos x$, an even candidate is a polynomial of degree at most $N$ in $u$. Its extrema occur at $u=\pm1$ or at real roots of its derivative in $[-1,1]$. Exact algebraic root isolation or interval polynomial bounds can verify its global minimum and maximum; a dense phase grid alone cannot. An admissible original current also requires exact minimum zero and exact mean calibration. The construction in Part VI meets these requirements analytically. Numerical optimization plots serve as diagnostics.

## G3. An exact sufficient optimality certificate

Suppose the even candidate

$$
P_*(x)=q+\sum_{n=1}^{N}a_n^*\cos(nx)
$$

has the required mean, global maximum one at zero, and minimum zero. Let $\theta_j$ be lower contacts and $\psi_k$ upper contacts:

$$
P_*(\theta_j)=0,
\qquad
P_*(\psi_k)=1.
$$

If nonnegative weights $\lambda_j,\mu_k$ and a real number $\beta$ satisfy

$$
n^2a_n^*
=\beta+\sum_j\lambda_j\cos(n\theta_j)
-\sum_k\mu_k\cos(n\psi_k),
\qquad 1\le n\le N,
\tag{G.5}
$$

then every even feasible $P$ obeys

$$
\begin{aligned}
E(P)-E(P_*)
&=E(P-P_*)
 +\sum_j\lambda_jP(\theta_j)
 +\sum_k\mu_k\bigl[1-P(\psi_k)\bigr]\\
&\ge0.
\end{aligned}
\tag{G.6}
$$

To see this, expand the quadratic energy. The cross term is
$\sum_n n^2a_n^*(a_n-a_n^*)$. Substitute (G.5), use the shared peak equality to cancel the $\beta$ term, and use the contact values. Equality forces the derivative of $P-P_*$ to vanish; the common mean then gives $P=P_*$. Reflection symmetrization extends optimality to all nonsymmetric competitors. This proves global optimality and uniqueness.

This is a sufficient certificate. It does not assert that every optimizer has a certificate using evaluation functionals alone. In particular, upper-constraint contact at the pinned peak may require derivative functionals in a complete conic-dual description. No completeness theorem or fixed contact-count assertion is needed here.

## G4. A local inverse-design consequence of the endpoint expansion

The following is a direct corollary of the endpoint theorem in Part VI. It quantifies the efficiency sacrifice needed for a prescribed small relative reduction of the optimal full-period slope resource.

Let

$$
\eta_N=1-\frac2d,
\qquad
b_d=\Phi_d(1)=\frac{1-d^{-4}}{15},
$$

and define the relative reduction $\zeta$ by

$$
\Phi_d(1+\varepsilon)=b_d(1-\zeta).
\tag{G.7}
$$

For every integer $d\ge3$ and every $0\le\zeta\le1/700$, this equation has a unique solution in $0\le\varepsilon\le1/52500$. Uniformly in $d$ as $\zeta\downarrow0$,

$$
\boxed{
\varepsilon
=\frac{b_d^2}{\sigma_d^2}\zeta^2
 +\frac{2\gamma_d b_d^3}{\sigma_d^4}\zeta^3
 +O(\zeta^4).
}
\tag{G.8}
$$

The remainder in (G.8) is bounded by one universal constant times $\zeta^4$ on this common interval. The coefficients $\sigma_d$ and $\gamma_d$ are those in (E.2) and (E.19).

**Proof.** First, $G_N(q)$ is continuous and strictly decreasing on its relevant high-efficiency branch. If $q_1\lt q_2<1$, the affine transformation

$$
P\longmapsto\alpha+(1-\alpha)P,
\qquad
\alpha=\frac{q_2-q_1}{1-q_1},
$$

maps $\mathcal X_N(q_1)$ into $\mathcal X_N(q_2)$ and multiplies derivative energy by $(1-\alpha)^2<1$. The minimum energy is positive, which proves strict decrease. Interior continuity follows from convexity of the value function; at the Fejér endpoint, compactness gives lower semicontinuity and this same affine competitor gives the upper bound for right continuity.

The interval $q=(1+\varepsilon)/d$, $0\le\varepsilon\le1/100$, lies within the range $q\le q_c$ of Theorem G1. For $d\ge5$, this follows from $S_e<1/2$, $S_o\ge1$, and hence $q_c>1/4$. For $d=3,4$, use the exact values $q_c=3/8$ and $q_c=31/80$, respectively. Consequently $\varepsilon\mapsto\Phi_d(1+\varepsilon)$ is continuous and strictly decreasing on that interval.

Put $t=\sqrt\varepsilon$ and $\tau=1/(10\sqrt{525})$. The first endpoint estimate (E.3) yields, for $0\le t\le\tau$,

$$
b_d\zeta\ge\sigma_dt-5t^2
\ge\frac{t}{2\sqrt{525}},
\qquad
b_d\le\frac1{15}.
$$

At $t=\tau$, this gives $\zeta\ge1/700$. Continuity and strict monotonicity therefore give the claimed common interval and uniqueness. The same estimate shows

$$
t\le\frac{2\sqrt{525}}{15}\zeta.
\tag{G.9}
$$

Write $\delta=b_d\zeta$. The second endpoint estimate (E.20) becomes

$$
\delta=\sigma_dt-\gamma_dt^2+r_d(t),
\qquad
|r_d(t)|\le1151t^3.
$$

All constants needed for inversion are uniform: $16/243\le b_d\le1/15$, $\sigma_d\ge1/\sqrt{525}$, and $|\gamma_d|\le4+2/\sqrt{15}<5$, the last bound following directly from the quadratic coefficient in Section E9. The displayed equation first gives

$$
t-\frac\delta{\sigma_d}=O(t^2),
\qquad
t^2-\frac{\delta^2}{\sigma_d^2}=O(t^3),
$$

with constants independent of $d$. Substitution back gives

$$
t=\frac\delta{\sigma_d}
  +\frac{\gamma_d\delta^2}{\sigma_d^3}
  +O(t^3)
=\frac{b_d}{\sigma_d}\zeta
  +\frac{\gamma_db_d^2}{\sigma_d^3}\zeta^2
  +O(\zeta^3),
$$

where (G.9) controls the last remainder. Squaring proves (G.8), including its uniform fourth-order remainder. No differentiability of the value function is required. $\square$

For the limiting frontier, define $\zeta$ by $F(1+\varepsilon)=(1-\zeta)/15$. Theorem L1 and the endpoint limits give

$$
\boxed{
\varepsilon
=\frac73\zeta^2
 +\frac{34594}{11583}\zeta^3
 +O(\zeta^4).
}
\tag{G.10}
$$

At finite cutoff, the exact efficiency sacrifice is

$$
\begin{aligned}
\eta_N-\eta&=\frac{2\varepsilon}{d}\\
&=\frac{2b_d^2}{d\sigma_d^2}\zeta^2
 +\frac{4\gamma_db_d^3}{d\sigma_d^4}\zeta^3
 +O\!\left(\frac{\zeta^4}{d}\right).
\end{aligned}
\tag{G.11}
$$

The leading coefficient is $14/(3d)+O(d^{-3})$ as $d\to\infty$. Equivalently, in the joint regime,

$$
\eta_N-\eta
=\frac{14}{3d}\zeta^2
 +O\!\left(\frac{\zeta^2}{d^3}+\frac{\zeta^3}{d}\right).
$$

This inverse relation concerns the same static full-period mean square phase slope used throughout the manuscript. It makes no claim about a reduction of dissipated power or operating energy.


# Numerical illustrations of the new critical regime

The accompanying computations illustrate the analytic results. There are 38
finite-order points, including ten comparisons against the inherited exact
two- and three-harmonic formulas. For the high-efficiency branch, a whitened
quadratic program is refined by adding extrema located through the derivative
of a Chebyshev polynomial. Floating-point root finding and optimizer success
are diagnostics, not exact primal or dual certificates. The plotted
$\Phi_d(s)$ curves are finite-order values, not certified evaluations of the
infinite-dimensional minimum $F(s)$.

The reference $4/(9\pi^2s)$ is the critical unrestricted limit. At finite $d$,
it equals the periodic unrestricted normalized reference only when $d\ge3s$;
the numerical program uses the correct other branch when that condition fails.
The endpoint expansion is asserted only on $0\le s-1\le1/100$.

![Finite-order diagnostics for the critical slope frontier. The left panel compares finite cutoffs with the analytic unrestricted lower reference and the stretched Fejér upper reference. The right panel shows the corresponding critical normalized ratio; these are finite-order curves. Exact limiting statements are proved in Part V.](figures/finite_critical_frontiers.png)

![Diagnostic comparison of the exact finite-order square-root coefficient and the second-order endpoint expansion. The formulas and uniform error estimates are proved in Part VI. Floating-point residuals support implementation checks and are not proof of the all-parameter statements.](figures/endpoint_cusp_diagnostics.png)

Exact symbolic checks independently evaluate the finite power sums, endpoint
coefficients, limiting constants, and the inherited low-order formulas.
Rational checks supplement those identities. Neither a finite sample nor a
symbolic simplifier replaces the written uniform estimates, the true-zero
construction, or the exact finite-constraint recovery.


# Additional primary-source comparison for Parts V--VII

The source ledger records precisely which versions and portions were retrieved. The following comparison supplements, rather than silently replaces, the earlier references.

- R. Seoane Souto, M. Leijnse and C. Schrade, *Josephson Diode Effect in Supercurrent Interferometers*, Physical Review Letters **129**, 267702 (2022), DOI [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). Its microscopic circuit and junction-count assertions are distinct from a highest-harmonic constraint. Official metadata and the relevant author-preprint sections were inspected; the final publisher body was not retrieved.
- A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*, SciPost Physics **15**, 204 (2023), DOI [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). Fourier construction and a sampled slope objective on a selected interval are prior. The final author-institution PDF was inspected. The present full-period exact-range critical resource law is a different optimization statement.
- Y. Hachez and Y. Nesterov, *Optimization Problems over Non-negative Polynomials with Interpolation Constraints*, in Positive Polynomials in Control, LNCIS **312**, 239--271 (2005), DOI [10.1007/10997703_13](https://doi.org/10.1007/10997703_13), and the 2002 IFAC precursor. Nonnegative polynomial cones, interpolation and general semidefinite representations are prior; no novelty is assigned to merely writing a convex program. The complete six-page 2002 paper and the 2005 metadata were inspected, not the final 2005 chapter body.
- J.-G. Liu and J. Wang, *The best constant for $L^\infty$-type Gagliardo--Nirenberg inequalities*, Quarterly of Applied Mathematics **82**, 305--338 (2024), DOI [10.1090/qam/1645](https://doi.org/10.1090/qam/1645); author preprint [arXiv:1712.10208](https://arxiv.org/abs/1712.10208). The one-dimensional sharp family includes $\|f\|_\infty^3\le(9/16)\|f\|_1\|f'\|_2^2$ and the compact squared cap, attributed there to Sz. Nagy. The unrestricted reference constant and cap are not new here. Relevant final-offprint introductory statements and the author-preprint endpoint formula and proof were inspected.
- W. M. Lawton, *Note on Spectral Factorization Results of Krein and Levin*, [arXiv:2104.08917v1](https://arxiv.org/abs/2104.08917) (2021). The classical factorization and Fourier-support principles are background, not contributions of this continuation. The present real-line endpoint proof uses a direct Poisson/double-zero argument instead of importing an unverified factorization variant.

- E. Levin and D. S. Lubinsky, *Asymptotic Behavior of Nikolskii Constants for Polynomials on the Unit Circle*, Computational Methods and Function Theory **15**, 459--468 (2015), DOI [10.1007/s40315-015-0113-3](https://doi.org/10.1007/s40315-015-0113-3), and M. I. Ganzburg and S. Yu. Tikhonov, *On Sharp Constants in Bernstein--Nikolskii Inequalities*, Constructive Approximation **45**, 449--466 (2017), DOI [10.1007/s00365-016-9363-1](https://doi.org/10.1007/s00365-016-9363-1). Polynomial-to-entire-function limits for sharp norm constants are prior. The present constrained derivative-energy frontier requires its own recovery preserving the exact mean, peak, and valley. The author PDF introduction and initial proof lemmas of the former and the official abstract of the latter were inspected; no full reading of both papers is claimed.
- D. V. Gorbachev, *Nikolskii--Bernstein constants for nonnegative entire functions of exponential type on the axis*, Trudy Instituta Matematiki i Mekhaniki UrO RAN **24**(4), 92--103 (2018), DOI [10.21538/0134-4889-2018-24-4-92-103](https://doi.org/10.21538/0134-4889-2018-24-4-92-103). The unweighted mass/peak endpoint belongs to established nonnegative entire-function inequalities. Official metadata and the English abstract were inspected; the full text was unavailable, so no detailed interior-energy theorem is attributed to it.

The newer *Optimal concentration in the Paley--Wiener space*, arXiv:2607.19192v1, was screened only at abstract level because direct full-text retrieval failed. It is not a technical dependency and is not used to claim that any specific new theorem here is already known. More mature circle-to-line norm-constant literature is recorded in the source ledger; the general limiting method is not claimed as new.


---

# Part VIII. Finite balanced-arm resources: a sharp current and cardinality law

This part concerns a specified static microscopic circuit class. It does not assume that the number of arms equals the Fourier cutoff in Parts I--VII.

## J1. The fixed physical class

An ideal arm contains two positive sinusoidal Josephson junction energies E_1=E_2=w/2. Minimizing over the internal phase gives the ground-branch energy

$$
U_w(\theta)=-w|\cos(\theta/2)|.
$$

The current in energy units is its phase derivative. Write the 2π-periodic, right-continuous kernel

$$
K(\theta)=\tfrac12\sin(\theta/2)\operatorname{sgn}\cos(\theta/2),
$$

using its right limit at a cusp. Every cusp has downward jump one. The right-continuous convention selects a representative only; global critical currents below include both one-sided limits. For at most m arms,

$$
g(\theta)=\sum_{j=1}^r w_jK(\theta-\alpha_j),\qquad
1\le r\le m,\quad w_j>0,\quad \sum_jw_j=W>0.
$$

Equal phases may be merged. Thus r counts distinct nonzero atoms in the current representation, while m is the allowed number of arms. Set

$$
A=\mathop{\rm ess\,sup}g,\qquad B=-\mathop{\rm ess\,inf}g.
$$

Both are positive: g has zero mean and cannot vanish identically for a nonempty finite positive array, since each distinct cusp has a nonzero downward jump. Reflection of the phase offsets reverses the diode orientation. We use A≥B for the chosen forward orientation. The diode efficiency is η=(A−B)/(A+B), and the reverse/forward ratio is δ=B/A. When δ is a constraint rather than the actual ratio, write B/A≤δ.

The physical current is $g/\bar\Phi$, where $\bar\Phi=\hbar/(2e)$; W is the total bare Josephson energy. There are two ordinary tunnel junctions per ideal arm. External phase biases are freely set and their overhead is not included. There is no charging energy, self-inductance, temperature, switching dynamics, or claim of internal nondegeneracy at a cusp. These hypotheses are part of the theorem.

Define

$$
\mathcal A_m(\delta)=
\sup\left\{\frac{A}{W}: r\le m,\; B/A\le\delta\right\}.
$$

The admissible set is empty in the infeasible range specified next; no numerical value is assigned to its supremum there.

## J2. Exact finite-cardinality frontier

**Theorem J1 (complete current--arm-count frontier).**
For m≥2 and 0<δ≤1, the admissible set is nonempty if and only if δ≥m^{-1/2}. In the nonempty range,

$$
\boxed{\quad
\mathcal A_m(\delta)=
\frac{1+m\delta+\sqrt{(m-1)(m\delta^2-1)}}
     {m(1+\delta)^2}
=\frac1{1+m\delta-\sqrt{(m-1)(m\delta^2-1)}} .
\quad}                                                    \tag{J1}
$$

For m^{-1/2}≤δ<1, a positive array with exactly m distinct phases attains the bound and has actual B/A=δ. For δ=1, a single atom attains A/W=1/2. Consequently

$$
\boxed{\quad \eta_{\max,m}=
\frac{\sqrt m-1}{\sqrt m+1}.\quad}                          \tag{J2}
$$

For m=1 the only possible ratio is δ=1 and the efficiency is zero.

At the most efficient point δ=m^{-1/2},

$$
A/W=\frac1{\sqrt m+1},\quad
B/W=\frac1{\sqrt m(\sqrt m+1)}.                             \tag{J3}
$$

The equality array has one arm of weight $W/\sqrt m$ and m−1 arms of weight $W/[\sqrt m(\sqrt m+1)]$. In general the attaining weights are

$$
w_{\rm large}=A+B,\qquad
w_{\rm small}=\frac{W-A-B}{m-1}>0.                         \tag{J4}
$$

Their phases are determined by the constructive scalar equation in Section J4. This is one array obeying both constraints; separate amplitude and count optima have not been combined.

For a fixed physical forward current J>0 and ratio target δ<1, the exact minimum total energy within this class is

$$
W_{\min}=\bar\Phi J/\mathcal A_m(\delta),
$$

provided mδ²≥1; below that threshold no total energy scale makes the design feasible.

## J3. A jump-coverage bound

Put

$$
H(\theta)=\sum_jw_j|\cos((\theta-\alpha_j)/2)|.
$$

Away from a cusp,

$$
H'=-g,\qquad g'=H/4>0,\qquad
(H^2+4g^2)'=0.                                           \tag{J5}
$$

For r≥2 distinct phases H is everywhere positive. For r=1 it only vanishes at its cusp, and g still strictly increases on the open complementary interval. At each cusp H is continuous and g jumps down by w_j. If U_j and L_j denote its pre-jump and post-jump values, periodicity of the invariant in (J5) gives the exact square balance

$$
\sum_{j=1}^r(U_j^2-L_j^2)=0.                              \tag{J6}
$$

The global extrema occur among these one-sided cusp values because g increases between cusps.

Here is the elementary ingredient that imposes a cardinality cost.

**Lemma J2 (covering intervals with a moment budget).**
Let at most m≥2 downward intervals [l_j,u_j] lie in [0,S], and suppose their union covers (0,S) up to a null set. If their total length is W, then W≥S and

$$
\sum_j(u_j^2-l_j^2)\ge
S^2+\frac{(W-S)^2}{m-1}.                                 \tag{J7}
$$

When S>0, W>S and equality holds with m intervals, all start at zero, one ends at S, and the other m−1 end at x=(W−S)/(m−1), apart from zero-length degeneracies.

*Proof.*
Let n(y) be the number of intervals containing y, ignoring endpoints. Then 1≤n≤m almost everywhere on (0,S), and

$$
\int_0^Sn(y)\,dy=W,\qquad
\sum_j(u_j^2-l_j^2)=\int_0^S2y n(y)\,dy.
$$

For e=n−1, 0≤e≤m−1 and $\int e=W−S=(m−1)x$, with 0≤x≤S. The pointwise sign of
(y−x)[e(y)−(m−1)1_{(0,x)}(y)] is nonnegative. Integrating and using the equal masses yields

$$
\int_0^S2y e(y)\,dy\ge(m-1)x^2.
$$

This proves (J7). Equality requires e=m−1 almost everywhere below x and e=0 above x. All intervals therefore begin at zero, all but one end at x, and the remaining one ends at S. The same inequality holds for fewer than m intervals because n≤m remains valid. ∎

Apply the lemma to y=g+B and S=A+B. Each cusp supplies the downward interval

$$
[l_j,u_j]=[L_j+B,U_j+B]\subset[0,S].
$$

These intervals cover (0,S): start at a global maximum and traverse the circle until a global minimum. Between cusps y only increases. Every intermediate level must therefore be crossed downwards at at least one cusp. Their lengths are w_j, so their total length is W. By (J6),

$$
\sum_j(u_j^2-l_j^2)
=\sum_j(U_j^2-L_j^2)+2B\sum_jw_j=2BW.
$$

Hence every allowed array satisfies

$$
\boxed{\quad
2BW\ge(A+B)^2+
\frac{(W-A-B)^2}{m-1}.
\quad}                                                   \tag{J8}
$$

This is the joint inequality before choosing a ratio. In normalized variables a=A/W and b=B/W it reads

$$
m(a+b)^2-2(a+mb)+1\le0.                                  \tag{J9}
$$

Also a≤1/2, since each K≤1/2. Suppose b≤δa with δ≤1. For fixed a, the left side of (J9) is nonincreasing as b runs from b to δa: its derivative is 2m(a+b−1)≤0 throughout, because a+b≤2a≤1. Thus

$$
m(1+\delta)^2a^2-2(1+m\delta)a+1\le0.                    \tag{J10}
$$

Its discriminant divided by four is (m−1)(mδ²−1). Nonemptiness requires mδ²≥1, and solving the quadratic gives the upper bound in (J1). No statement about a Fourier truncation has entered this proof.

## J4. Constructing an attaining finite microscopic array

Fix m≥2 and m^{-1/2}≤δ<1. Begin in the normalization B=1 and write

$$
a=1/\delta\in(1,\sqrt m],\qquad
c=\sqrt{\frac{m-a^2}{m-1}}\in[0,1),\qquad
d=1-c^2>0.                                               \tag{J11}
$$

There will be one peak a, m−1 peaks −c, and every post-jump valley will be −1. The large jump is a+1 and each small jump is 1−c. Their total is

$$
W_0=a+m-(m-1)c.                                         \tag{J12}
$$

Use $u=\theta/2$ and $h=H/2$. Between jumps the equations are

$$
\dot g=h,\qquad \dot h=-g,                               \tag{J13}
$$

where dot denotes derivative in u. For t>0 put $h_j=\sqrt{t^2+jd}$, $j=0,\ldots,m-1$. Start just after the large jump at (g,h)=(-1,t). For $j=0,\ldots,m-2$, follow (J13) until g=−c; the endpoint is (-c,h_{j+1}). Make a downward jump of size 1−c, leaving h fixed, and continue. The last arc goes from (-1,h_{m−1}) to (a,t), after which the large jump closes the path.

The total u-length is

$$
D(t)=
\sum_{j=0}^{m-2}\int_{-1}^{-c}
 \frac{dz}{\sqrt{t^2+jd+1-z^2}}
+\int_{-1}^{a}
 \frac{dz}{\sqrt{t^2+a^2-z^2}}.                           \tag{J14}
$$

It is finite, continuous and strictly decreasing for t>0; each integral has fixed endpoints and its positive integrand strictly decreases with t. It tends to zero as t tends to infinity. Evaluating the endpoint limit gives

$$
D(0+)=\pi+
\sum_{j=1}^{m-1}
\left[
 \arctan\frac1{\sqrt{jd}}
-\arctan\frac c{\sqrt{jd}}
\right]>\pi.                                             \tag{J15}
$$

Thus exactly one t>0 satisfies D(t)=π. All arcs have positive length and h>0. The resulting path is π-periodic in u, equivalently 2π-periodic in θ, and has m distinct jump phases.

It remains to verify that this path really is an allowed positive array, rather than a formal waveform. At a jump of g by −w_j, h remains continuous and $\dot h=-g$ jumps by +w_j. In distributions on the circle of length π,

$$
\ddot h+h=\sum_jw_j\delta_{u_j}.                          \tag{J16}
$$

The unique π-periodic solution is

$$
h(u)=\frac12\sum_jw_j|\sin(u-u_j)|.
$$

Indeed each summand has derivative jump w_j, solves the homogeneous equation off its cusp, and is π-periodic. The difference of two solutions is a smooth solution of $\ddot h+h=0$, hence $C\cos u+D\sin u$; π-periodicity forces C=D=0. Therefore H=2h and $g=-\dot h$ are precisely the positive balanced-arm array with phase shifts $\alpha_j=2u_j-\pi$ modulo $2\pi$.

The extrema are A=a and B=1. Dividing by W_0 and rationalizing gives exactly (J1); scaling all weights makes W any prescribed positive value. At δ=m^{-1/2}, c=0, which gives (J3)--(J4). At δ=1, take one atom instead of using the degenerate formula d=0. This proves the theorem.

Equality in (J8) also identifies the structure of any amplitude-optimal array in the nondegenerate range: all valleys are −B, the large peak is A, the other peaks are $C=w_{\rm small}-B\le0$, and the weights are (J4). After fixing the location of the large jump, the unique scalar solution (J14) fixes the intervening phases. Relabeling identical small arms does not change the array.

## J5. Unlimited count and the joint near-ideal transition

**Corollary J3 (exact all-count current frontier).**
If an arbitrary finite number of balanced arms is permitted, then for every 0<δ≤1, with the supremum taken over feasible finite m,

$$
\boxed{\quad
\sup_{m<\infty}\mathcal A_m(\delta)
=\frac{2\delta}{(1+\delta)^2}.
\quad}                                                   \tag{J17}
$$

The value at δ=1 is attained by a single arm. For 0<δ<1 it is an all-count supremum and is strictly larger than every finite-m value.

*Proof.*
Dropping the nonnegative second term in (J8) gives
2BW≥(A+B)^2. The function 2r/(1+r)^2 increases on 0\lt r≤1, so B/A≤δ yields the upper bound (J17). The explicit expression (J1), with m→∞, gives the matching supremum. Equality with finite m and δ<1 in the dropped term would require W=A+B; the ratio equality then forces 2B(A+B)=(A+B)^2, hence A=B, contrary to δ<1. Equivalently this follows directly from (J1). ∎

The prior fixed-energy result established the leading law 2δ as δ↓0. Equation (J17) supplies the exact full interval, while J1 supplies the finite hardware obstruction. The older positive-density quadrature already supplies an O(δ^{-2}) sufficient count for a fixed fraction of the near-ideal current; that order is not claimed anew here.

**Corollary J4 (joint count--ratio scaling).**
Let δ_k↓0 and integers m_k≥2 satisfy m_kδ_k²≥1. If m_kδ_k²→$s\in[1,\infty)$, then

$$
\frac{\mathcal A_{m_k}(\delta_k)}{\delta_k}
\longrightarrow 1+\sqrt{1-\frac1s}.                      \tag{J18}
$$

If $m_k\delta_k^2\to\infty$, the limit is 2. Moreover attaining the all-count leading constant,

$$
\mathcal A_{m_k}(\delta_k)/(2\delta_k)\to1,
$$

is equivalent to $m_k\delta_k^2\to\infty$.

*Proof.*
From (J1),

$$
\frac{\mathcal A_m(\delta)}{\delta}
=
\frac{1+\frac1{m\delta}
+\sqrt{(1-\frac1m)(1-\frac1{m\delta^2})}}
     {(1+\delta)^2}.
$$

Since mδ²≥1, 1/(mδ)≤δ and m→∞ along every sequence under consideration. This proves the limits. If mδ² fails to diverge, a bounded subsequence has a further subsequence converging to some finite s≥1, whose limiting coefficient in (J18) is strictly less than 2. ∎

Thus even allowing an arbitrarily large total energy cannot produce η with fewer than

$$
m\ge\left(\frac{1+\eta}{1-\eta}\right)^2                  \tag{J19}
$$

balanced arms. For example the exact counts required by efficiency alone are 361 arms for η=0.9 and 39601 arms for η=0.99. These are 722 and 79202 ordinary tunnel junctions in the stated ideal two-junction-arm implementation, before phase-control overhead. They are model-specific necessary counts, with equality constructions; they are not bounds for arbitrary microscopic Josephson devices.

At fixed finite s=mδ², the amplitude coefficient is less than the all-count value by a nonvanishing factor. This separates mere efficiency feasibility, retention of a fixed fraction of the available forward current, and asymptotic attainment of the complete current-resource optimum.

## J6. Smooth approximation and the necessity of the model boundary

**Lemma J5 (smooth approach with the same finite resources).**
For a fixed finite array of positive weights and distinct offsets, replace K by

$$
K_\tau(\theta)=\frac{\tau\sin\theta}
 {4\sqrt{1-\tau\sin^2(\theta/2)}},\qquad 0<\tau<1.
$$

Let $g_\tau=\sum_jw_jK_\tau(\theta-\alpha_j)$. As $\tau$ increases to one,

$$
\max g_\tau\longrightarrow A,\qquad
-\min g_\tau\longrightarrow B.                           \tag{J20}
$$

The number of arms and their total energy are unchanged. The two junction energies in each smooth arm can be chosen as
$E_{1,j}=w_j(1+\sqrt{1-\tau})/2$ and $E_{2,j}=w_j(1-\sqrt{1-\tau})/2$; then $E_{1,j}+E_{2,j}=w_j$ and $4E_{1,j}E_{2,j}/w_j^2=\tau$.

*Proof.*
Off the finite cusp set, $K_\tau$ tends uniformly on compact sets to K. Also $|K_\tau|\le1/2$ everywhere. To see this, put $z=\sin^2(\theta/2)$; the squared inequality reduces to

$$
1-\tau z-\tau^2z(1-z)
=(1-\tau z)^2+\tau(1-\tau)z\ge0.
$$

Choose disjoint small neighborhoods of the finitely many cusps. On the complement convergence is uniform. Near a cusp belonging to arm j, every other atomic term converges uniformly to a continuous background and its variation tends to zero with the neighborhood width. The j-th term remains between -w_j/2 and w_j/2, its two limiting one-sided values. Thus no limiting maximum exceeds the old one-sided maximum A and no limiting minimum lies below -B. Conversely, choose a fixed noncusp point sufficiently close to either extremal one-sided limit; convergence at this point gives the opposite inequalities. First let $\tau$ tend to one and then shrink the neighborhoods. This proves (J20). The displayed junction energies establish the same-resource smooth realization. ∎

This lemma establishes approximation of each fixed finite endpoint design. It gives no rate uniform in m or $\delta$, no exact ratio preservation at a fixed $\tau<1$, and no extension of the endpoint upper bound to a larger design class.

**Proposition J6 (two smooth arms can violate the endpoint count law).**
There is a family of two positive smooth arms of total energy one, with a common transparency $\tau$ tending to zero, whose efficiency tends to 1/3. In particular the upper efficiency in (J2) for m=2 does not hold for all common transparencies.

*Proof.*
For $0<\tau\le1/2$, uniformly in $\theta$,

$$
K_\tau(\theta)=\frac\tau4\sin\theta
 +\frac{\tau^2}{16}\sin\theta
 -\frac{\tau^2}{32}\sin2\theta+R_\tau(\theta),
\qquad \|R_\tau\|_\infty\le\frac{3\sqrt2}{8}\tau^3.       \tag{J21}
$$

Indeed Taylor-expand $(1-\tau z)^{-1/2}$ at zero for $z\in[0,1]$. Its second derivative with respect to $\tau$ is bounded by $(3/4)2^{5/2}$; multiplication by $\tau\sin\theta/4$ gives this remainder and elementary trigonometry gives the two second-order terms.

Set

$$
\phi_0=\pi/4,\quad q=-\sqrt2/16,\quad e=-\sqrt2/4,
\quad \alpha_1=\phi_0+e\tau,\quad \alpha_2=\phi_0+\pi,
\quad w_1=1/2+q\tau,\quad w_2=1/2-q\tau.
$$

These weights are positive and sum to one. With $\chi=\theta-\phi_0$, cancellation of the leading sinusoid gives

$$
\frac{g_\tau(\theta)}{\tau^2}
=\frac q2\sin\chi-\frac e8\cos\chi-\frac1{32}\sin2\chi
 +O(\tau)
=J(\theta)+O(\tau),
\quad J(\theta)=\frac1{16}\cos\theta+\frac1{32}\cos2\theta. \tag{J22}
$$

All errors here are uniform in $\theta$. Explicitly, the sine-shift estimates
$|\sin(x-t)-\sin x+t\cos x|\le t^2/2$ and
$|\sin(x-t)-\sin x|\le|t|$, together with (J21), give

$$
\|g_\tau-\tau^2J\|_\infty
\le \frac{4+103\sqrt2}{256}\tau^3<\tau^3.                \tag{J23}
$$

For completeness the error coefficient is bounded by
$3\sqrt2/8+e^2/16+|qe|/4+|e|/32+|q|/8+|e|/32+|q|/16$,
which equals the stated constant. These terms bound, respectively, the atomic remainder, the first-order phase correction, the second-order fundamental term, and the second-harmonic shift and weight terms.

Writing $x=\cos\theta$ gives $J=(2x^2+2x-1)/32$. Hence $\max J=3/32$ and $\min J=-3/64$. Uniform convergence of $g_\tau/\tau^2$ passes to its extrema, so

$$
A_\tau/\tau^2\to3/32,\qquad B_\tau/\tau^2\to3/64,
\qquad B_\tau/A_\tau\to1/2,\qquad\eta_\tau\to1/3.
$$

This exceeds $(\sqrt2-1)/(\sqrt2+1)$. The family uses adjustable positive junction energies, and its absolute current vanishes quadratically with $\tau$ at fixed total energy. ∎

The proposition is a scope check using harmonic cancellation, not a claim that such cancellation or the general two-arm diode mechanism is new. It prevents treating the sharp balanced-arm theorem as a universal junction-count law.

## J7. Scope and comparison

The endpoint kernel is not a finite-harmonic polynomial, and arm count m is unrelated to the cutoff N in the earlier parts. The new count law therefore does not follow from the Fejér harmonic bound by substituting m for N. Its proof uses the positive increase between microscopic cusps, the exact square balance, and the multiplicity limit on downward level crossings.

The physical arm and positive phase synthesis are inherited from Bozkurt et al., SciPost Physics 15, 204 (2023), DOI 10.21468/SciPostPhys.15.5.204. The earlier fixed-energy comparison is *Sharp current-resource laws for phase-engineered Josephson diode arrays*, analytic manuscript version 2 (28 November 2026), available at its [earlier public article](https://github.com/LUOLINGc325/EDGE-Public/blob/2de57b49d85a44bc9cac2b7862f3c6e44b249e17/papers/josephson-diode-resource-frontier/paper.md). Its fixed-τ<1 exponential law, τ=1 leading coefficient, inverse positive-measure criterion, and finite approximation remain prior results. The present contribution is the all-array finite-count converse, exact finite-m joint current optimum, attaining finite microscopic designs, and the full-ratio all-count value. This neighboring research draft is not represented as an externally peer-reviewed publication.

The broader interferometer comparison of Seoane Souto, Leijnse and Schrade, Physical Review Letters 129, 267702 (2022), DOI 10.1103/PhysRevLett.129.267702, uses other shape and transparency freedoms. Its geometric count comparator is (N_J-1)/N_J. Here an arm contains two ordinary junctions with a fixed balanced ground-branch kernel; N_J in that comparison cannot be substituted for m. No claim is made that (J2) holds after its model freedoms are restored. Proposition J6 provides an explicit boundary counterexample with a uniform error estimate.

These are equilibrium critical-current restrictions in a specified ideal circuit class. They do not measure dissipation, guarantee dynamical switching, impose a finite control budget, or treat a general reciprocal response as one microscopic junction.
