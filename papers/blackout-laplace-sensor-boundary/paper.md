---
title: "Sharp observation costs for randomly missed reaction events"
subtitle: "Finite-frequency recovery, calibration, hidden cycles, and full-record information"
author: "Collaborative research manuscript"
date: "29 November 2026"
lang: en-US
---

# Abstract

Finite reaction-state networks can be identifiable from randomly missed, endpoint-labelled transitions and yet require far longer observation than the detected event count suggests. We quantify this distinction on fixed positive compact classes. If each selected directional efficiency is an unknown multiplier of a small scale \(\varepsilon\), and the sensor endpoints cover all but at most one physical state, the worst-case squared error for the generator and relative efficiencies is of order \(\min\{1,(T\varepsilon^2)^{-1}\}\). A normalized one- or two-frequency inverse supplies the upper bound. For the lower bound, a common-stationary-distribution, fixed-detected-rate family has identical one-event intensities, while a filtered-intensity argument controls the relative entropy of the entire timed marked record, including its initial and final silent intervals, by \(CT\varepsilon^2\theta^2\). Consequently, detecting state-level entropy production at least \(\Delta\) has worst-case observation cost \(\Theta((\varepsilon^2\Delta)^{-1})\). If the two directions of each sensor have equal efficiency, the cost improves to \(\Theta((\varepsilon\Delta)^{-1})\) exactly when the unmonitored physical edges form a forest; with a hidden cycle it remains quadratic in inverse efficiency. The graph criterion and the linear current signal-to-noise mechanism have established precedents. Our contribution is their matching finite-record statistical cost under an explicit common experiment. We also derive a general rare-detection Fisher information coefficient for fixed-detected-rate families and an exact three-state benchmark, \(\frac49(\zeta(3)-1)\). The previous finite-frequency identification, sensor-coverage, and finite-risk results are retained in a complete appendix. We make no claim for unknown state dimension, vanishing physical rate margins, detector memory, coarse timestamps, or unresolved channel-level dissipation.

# 1. Problem, prior results, and precise main statements

## 1.1. What is measured

The physical chain has a known state set \(V=\{1,\ldots,n\}\), \(n\ge3\), and row-convention generator \(Q\). Every physical off-diagonal rate is positive. A fixed, nonempty undirected sensor set \(E\subseteq\binom V2\) determines the instrumented transitions. On a selected directed edge, an independently generated detection coin retains the jump with probability

\[
 \eta_{ij}=\varepsilon b_{ij},\qquad
 b_-\le b_{ij}\le b_+,
 \qquad 0<\varepsilon\le\bar\varepsilon\le\min\{1,1/b_+\}.
\]

Every retained event gives its exact time, source, and destination. An unretained event gives no record. There are no external state resets or extra initial-state observations. The experimental output on the deterministic window \([0,T]\) consists of the entire marked point process, including zero-event records and the final silent interval. The design/class scale \(\varepsilon\) is known; the relative efficiencies \(b_{ij}\) are unknown. Knowledge of a scale is not knowledge of the actual directional efficiencies.

Fix positive constants \(\kappa,\Lambda,b_-,b_+\), with

\[
 q_{ij}\ge\kappa\ (i\ne j),\qquad
 \sum_{j\ne i}q_{ij}\le\Lambda.
\]

These bounds define a fixed compact parameter class \(\Theta\), independent of \(\varepsilon\). Constants in the results may depend on this class, the fixed graph, and fixed positive Laplace frequencies, but not on \(T\), \(\varepsilon\), the unknown parameters, or the initial state unless explicitly specified. Empty parameter classes are excluded. The minimax lower bounds require a nontrivial parameter class containing the displayed hard subfamily; a singleton or an exactly calibrated subclass is not claimed to have the same lower bound.

Let \(O\) be the sensor endpoint set. A state outside \(O\) is called blind. The recovery and slow-regime testing upper bounds assume \(|O|\ge n-1\). The retained identification theorem explains this restriction: two or more blind states allow exact hidden-state similarity equivalences in the unrestricted positive-generator class. The general statistical indistinguishability lemma itself needs no endpoint-coverage assumption.

## 1.2. Thermodynamic target and risk

Let \(\pi\) be the stationary law and write

\[
 J_{ij}=\pi_iq_{ij}-\pi_jq_{ji},\qquad
 \sigma(Q)=\sum_{i< j}J_{ij}
     \log\frac{\pi_iq_{ij}}{\pi_jq_{ji}}.
\]

The target is state-level entropy production. If multiple unresolved reaction channels or reservoirs connect the same states, their full channel-resolved dissipation is not identified by this quantity. Detailed balance is equivalent to \(J=0\), or \(\sigma=0\).

For recovery define the squared maximum-coordinate loss on \((Q,b)\), and let

\[
 R_{T,\varepsilon}
 =\inf_{\widehat\theta}\sup_{\theta\in\Theta}
   \mathbb E_{\theta}\|\widehat\theta-\theta\|_{\max}^2.
\]

The supremum may include every initial distribution for the upper bound. Stationary initial distributions are used for the lower-bound subfamilies, and are therefore also legitimate subfamilies of that larger experiment.

For testing, a procedure \(\varphi\in\{0,1\}\) uses the same entire record. Its two errors are the worst probability of \(\varphi=1\) on \(\sigma=0\), and the worst probability of \(\varphi=0\) on \(\sigma\ge\Delta\). Observation-cost orders below are for a fixed error level, for example both errors at most \(1/3\). The upper bounds also give explicit exponential error control. This is a fixed-horizon problem, not a claim that repeated applications automatically form an anytime-valid test.

## 1.3. Main results

**Theorem R (uniform recovery).** If \(|O|\ge n-1\), then

\[
 R_{T,\varepsilon}\le C\min\{1,(T\varepsilon^2)^{-1}\}.
 \tag{R}
\]

For every fixed nonempty sensor set satisfying this endpoint condition, there are fixed positive compact classes, with unknown directional efficiency multipliers, on which the matching lower bound holds. In particular take \(\kappa\le3/4\), \(\Lambda\ge n-1\), and a multiplier interval containing \([2/5,2/3]\), together with the cycle family proved below. Thus the rate is a uniform worst-case law for such classes, not a claim that every individual parameter direction is equally hard.

**Theorem T (equilibrium testing and calibration).** For all sufficiently small \(\Delta>0\), on the same fixed classes and fixed graph with \(|O|\ge n-1\), the required deterministic observation time has the following matching orders:

| Efficiency information | Unmonitored graph \(U=K_n\setminus E\) | Observation cost at fixed error |
|:--|:--|:--|
| Unknown separate directional multipliers | Any \(U\) | \(\Theta((\varepsilon^2\Delta)^{-1})\) |
| Equal efficiency in the two directions of each sensor, with the common pair multiplier still unknown | Forest | \(\Theta((\varepsilon\Delta)^{-1})\) |
| Equal efficiency in the two directions of each sensor | Contains a cycle | \(\Theta((\varepsilon^2\Delta)^{-1})\) |

These matching statements concern sufficiently small \(\varepsilon\) within a fixed interval \((0,\varepsilon_0]\), with constants independent of \(T,\varepsilon,\Delta\); the uniform upper bounds hold throughout their stated compact class. The lower bounds hold for the full timed marked record, not just the moments or the net-current statistic proposed for the upper bounds. A known symmetric efficiency is already enough for the slow-regime lower bound when an unmonitored cycle remains. Conversely, adding sensors all the way to full coverage does not remove the quadratic worst-case cost if arbitrary directional efficiency uncertainty is retained.

**Theorem I (information coefficient).** For a linear, common-stationary-law family \(Q_\theta=Q_0+\theta C\) and a fixed detected-rate matrix \(A=\varepsilon B\), the long-time Fisher information rate has a finite \(\varepsilon^2\) coefficient determined by the time-resolved transition kernel. Its precise formula, finite-window identity, and the qualifications on zero coefficients are proved below. For the explicit three-state circulation family at equilibrium,

\[
 \lim_{\varepsilon\downarrow0,\ T\to\infty}
 \frac{\mathcal I_{T,\varepsilon}(0)}{T\varepsilon^2}
 =\frac49\bigl(\zeta(3)-1\bigr).
 \tag{I}
\]

No local asymptotic normality or efficient-estimator constant is inferred from this Fisher calculation alone. The minimax orders in R and T have separate finite-time lower and upper proofs.

## 1.4. Why previous results do not already give these costs

The retained manuscript proves exact recovery from one positive frequency without blind states, two frequencies with one blind state, and fixed-class \(O(T^{-1})\) risk. That risk statement absorbs efficiency dependence into an unspecified constant. Applying a range-only concentration inequality to an inverse whose raw moments vanish with \(\varepsilon\) can introduce artificial inverse-efficiency powers. Here the normalized inverse remains regular as \(\varepsilon\downarrow0\), while the second moment of each bounded Laplace observation is \(O(\varepsilon)\). The two factors, \(T\varepsilon\) detected intervals and \(\varepsilon\) informative short-gap probability, lead to \(T\varepsilon^2\). The complete-record lower bound is needed to prove that this is a statistical obstruction rather than a poor choice of estimator.

Maier, Häsler and Seifert's 2026 PRL paper [N1] corrects unknown random blackouts by short-time waiting densities and explicitly studies the effect of symmetric efficiencies on current signal-to-noise ratios. Its Eqs. (8)--(9) already contain the linear efficiency mechanism. Van der Meer, Ertel and Seifert [N2] relate hidden cycles and spanning forests to entropy visibility. These established mechanisms are not claimed as new. Kiilerich and Mølmer [N3] analyze low-efficiency photon-counting information; some parameter directions retain first-order information, so a universal claim that all information must be quadratic would be false. Gingrich and collaborators [N4] study noisy state measurements and Poisson photon sampling, including resolvent and rate-dependent thermodynamic quantities. Those observations are not the endpoint-labelled jump-thinning experiment used here. The source ledger records the inspected versions and exact comparison scope.

The new assertions are the matched finite-time costs, their dependence on calibration and unmonitored cycles in one explicit experiment, and the full-record information coefficient. Finite-frequency inversion, Markov sampling, Poisson-equation concentration, cycle-space algebra, filtered point-process likelihoods, and two-point testing are used with their established mathematical meaning. Absence of an exact match in the inspected literature does not certify worldwide novelty.

# 2. Uniform recovery from rare finite-frequency observations

## 2.1. A fixed class with an unknown directional efficiency profile

Fix a finite state count \(n\), a bidirectional monitored edge set \(E\), and positive constants \(\kappa,\Lambda,b_-,b_+\). Its endpoint set \(O\), of size \(m\ge2\), leaves zero or one state unmonitored. The physical generator satisfies

\[
q_{ij}\ge\kappa\quad(i\ne j),\qquad
\sum_{j\ne i}q_{ij}\le\Lambda.
\]

On monitored directions the actual detection probabilities are

\[
\eta_{ij}=\varepsilon b_{ij},\qquad
b_-\le b_{ij}\le b_+,\qquad
0<\varepsilon\le\bar\varepsilon\le\min\{1,b_+^{-1}\}.
\]

The scale \(\varepsilon\) is known. The direction-specific coefficients \(b_{ij}\) are unknown and need not agree in opposite directions. Knowing the scale therefore does not mean that the detection efficiencies have been calibrated. Let \(\Theta\) be this nonempty compact class of physical off-diagonal rates and relative detection coefficients. Constants below may depend on the fixed class, \(n,E\), and two fixed frequencies \(0< s_1< s_2\), but not on \(\varepsilon,T\), the unknown parameter, or the physical initial distribution.

Set \(B_{ij}=b_{ij}q_{ij}\) on monitored directions and zero otherwise, and define

\[
\delta_i=\sum_jB_{ij},\qquad
D_\delta=\operatorname{diag}(\delta_i:i\in O),\qquad
A=\varepsilon B.
\]

Every visible row satisfies

\[
\kappa b_-\le\delta_i\le\Lambda b_+.
\]

The observations are the exact timestamps and ordered endpoint labels of detected transitions in one natural trajectory up to deterministic time \(T\). No external state resets are supplied.

## 2.2. Uniform regularity of the normalized inverse

For \(H=Q-\varepsilon B\), define

\[
\overline F_\ell=\frac{F(s_\ell)}\varepsilon
=\bigl[(s_\ell I-Q+\varepsilon B)^{-1}\bigr]_{OO}D_\delta,
\qquad P_{ij}=\frac{B_{ij}}{\delta_i}.
\]

The right-hand side extends continuously to \(\varepsilon=0\). This extension is an algebraic device; an experiment with zero detection produces no identifying record.

**Lemma U1.** Let \(y_\varepsilon(\theta)=(\overline F_1,\overline F_2,P)\), omitting \(\overline F_2\) when there is no blind state. There is a constant \(L<\infty\) such that, for every \(\varepsilon\in[0,\bar\varepsilon]\) and \(\theta,\theta'\in\Theta\),

\[
\|\theta-\theta'\|_{\max}
\le L\|y_\varepsilon(\theta)-y_\varepsilon(\theta')\|_{\max}.
\tag{U.0}
\]

**Proof.** First suppose \(O=V\), and put \(\overline G=\overline F^{-1}\). The reconstruction formulas are

\[
\delta_i=\frac{s}{(\overline G\mathbf1)_i-\varepsilon},
\qquad H=sI-D_\delta\overline G,
\qquad Q=H+\varepsilon D_\delta P,
\qquad b_{ij}=\frac{\delta_iP_{ij}}{q_{ij}}.
\]

They are the finite-frequency inverse after the substitution \(d_i=\varepsilon\delta_i\), with no artificial pole at \(\varepsilon=0\).

When exactly one state is blind, write

\[
H=\begin{pmatrix}C&u\\v^{\mathsf T}&-c\end{pmatrix},
\qquad c=\sum_jv_j,
\qquad \overline G_\ell=\overline F_\ell^{-1},
\qquad \Delta=s_2-s_1.
\]

Define

\[
r_\ell=\frac{\overline G_\ell\mathbf1-\varepsilon\mathbf1}{s_\ell},
\qquad z=r_1-r_2.
\]

Choose a fixed visible index \(i(j)\ne j\) for each \(j\), possible because \(m\ge2\). The exact inverse, including its value at \(\varepsilon=0\), is

\[
\begin{aligned}
v_j&=\frac{(\overline G_2-\overline G_1)_{i(j),j}}{z_{i(j)}},
&c&=\sum_jv_j,\\
\delta_i^{-1}&=r_{1,i}-z_i\frac{s_2+c}{\Delta},
&u_i&=\delta_i z_i\frac{(s_1+c)(s_2+c)}{\Delta},\\
C&=s_1I-D_\delta\overline G_1-\frac{uv^{\mathsf T}}{s_1+c},
&Q_{OO}&=C+\varepsilon D_\delta P,\\
Q_{Oh}&=u,
&Q_{hO}&=v^{\mathsf T},\qquad Q_{hh}=-c,\\
b_{ij}&=\frac{\delta_iP_{ij}}{q_{ij}}.
\end{aligned}
\]

The Schur complement supplies the uniform margins

\[
\begin{aligned}
\|\overline G_\ell\|_\infty
&\le\frac{s_2+2\Lambda}{\kappa b_-},\\
z_i&\ge\frac{\kappa}{\Lambda b_+}
\frac{\Delta}{(s_1+\Lambda)(s_2+\Lambda)},\\
\delta_i^{-1}&\ge(\Lambda b_+)^{-1},
\qquad c\ge m\kappa,
\qquad q_{ij}\ge\kappa.
\end{aligned}
\]

The inverse without a blind state has the corresponding positive margins. Both inverses are rational functions of \((\varepsilon,y)\). The union of their true images over the compact augmented parameter set \([0,\bar\varepsilon]\times\Theta\) avoids every pole. A uniform open neighborhood consequently has bounded inverse derivatives, giving a common local Lipschitz radius \(\rho>0\) and constant. For two image points separated by at least \(\rho\), the parameter diameter divided by \(\rho\) gives a global bound. This proves (U.0) without assuming that a segment joining two distant image points remains in a pole-free neighborhood. \(\square\)

## 2.3. The variance of a rare finite-frequency observation

For a row starting at physical state \(i\), put

\[
X_{\ell,ij}=e^{-s_\ell\tau}\mathbf1_{\{J=j\}},
\]

where \(\tau\) is the next detected-event time and \(J\) its source. The killed semigroup is substochastic, so

\[
\begin{aligned}
\mathbb E_iX_{\ell,ij}^2
&=\varepsilon\delta_j\int_0^\infty
e^{-2s_\ell t}(e^{Ht})_{ij}\,dt\\
&\le\frac{\varepsilon\Lambda b_+}{2s_1}
=:\varepsilon V.
\end{aligned}
\]

From each row, use the first \(N\) detected arrivals at that row and the intervals to their next detections. Conditional on the entire past at each selected start, the physical state is exactly \(i\). The successive selected intervals do not overlap in their interiors. The strong Markov property gives iid samples within that row; independence between different rows is unnecessary. Bernstein's inequality [N6] gives

\[
\Pr\!\left(
|\widehat{\overline F}_{\ell,ij}-\overline F_{\ell,ij}|>x
\right)
\le2\exp\!\left\{
-\frac{N\varepsilon x^2}{2(V+x/3)}
\right\},\qquad x>0.
\tag{U.1}
\]

To estimate \(P\), use destination indicators for the first \(N\) detections from each source. Reveal each event's time and source before its destination. The conditional destination probabilities are then the fixed row \(P_{j\cdot}\), so bounded martingale Hoeffding concentration applies. These averages are not assumed independent of the finite-frequency observations.

There are a fixed finite number of coordinates. Hence, for any fixed \(R<\infty\), a union bound gives

\[
\Pr\!\left(
\|\widehat y-y_\varepsilon(\theta)\|_{\max}>x
\right)
\le C_R e^{-c_RN\varepsilon x^2},
\qquad 0< x\le R.
\tag{U.2}
\]

The first-\(N\) statistics in this assertion are defined on the infinite natural path. Their distribution has not been conditioned on completion before \(T\).

## 2.4. A physical estimator with no logarithmic loss in risk

Choose a minimum-distance estimate in the compact physical class:

\[
\widehat\theta_N\in
\operatorname*{argmin}_{v\in\Theta}
\|y_\varepsilon(v)-\widehat y\|_{\max}.
\]

A measurable selection may be used. A finite alternative takes a deterministic sieve of \(\Theta\) whose observable image has covering radius \(h=(N\varepsilon)^{-1}\). Compactness and uniform continuity give such a finite sieve; a fixed tie-breaking rule makes the estimator measurable. No claim of computational efficiency is made. The sieve adds at most \(h\) to the objective, and therefore

\[
\|\widehat\theta_N-\theta\|_{\max}
\le L\bigl(2\|\widehat y-y_\varepsilon(\theta)\|_{\max}+h\bigr).
\]

The estimate also has a fixed diameter bound because it remains in \(\Theta\). Integrating (U.2) over that bounded loss range gives, for \(p=2,4\) and \(N\varepsilon\ge1\),

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta
\|\widehat\theta_N-\theta\|_{\max}^{p}
\le C_p(N\varepsilon)^{-p/2}.
\]

For \(p=2\), summing coordinate variances gives the same conclusion directly. The squared sieve error is \(O((N\varepsilon)^{-2})\), below the main risk term. Thus the squared-risk bound has no logarithmic factor.

## 2.5. Completion within a deterministic observation time

Divide time into \(b=\lfloor T\Lambda/2\rfloor\) blocks of length \(2/\Lambda\). For every visible target row, select one monitored incoming edge. Conditional on any history at a block's start, a suitable physical jump in the first half followed by that detected jump in the second half has probability at least

\[
a\varepsilon,
\qquad a=b_-e^{-2}(\kappa/\Lambda)^2.
\]

If the chain already starts at the required intermediate state, use no physical jump in the first half. The same bound holds for a monitored departure from each specified visible source. The construction uses the complete positive physical graph; the detector graph need not be connected.

Take \(N=\lfloor ba\varepsilon/4\rfloor\). For \(ba\varepsilon\ge4\), conditional block-success domination by a binomial random variable and a union bound over the \(2m\) targets give

\[
\Pr\!\left(
\text{the required first-}N\text{ samples are not all complete by }T
\right)
\le2m e^{-ba\varepsilon/8}.
\tag{U.3}
\]

In this argument \(N+1\) detected arrivals at row \(i\) ensure that the first \(N\) following intervals are complete. Terminal censoring is therefore accounted for. Use a fixed parameter in \(\Theta\) when completion fails. Apply the infinite-path moment bounds on the completion event and add the bounded loss times (U.3); do not condition the moment concentration theorem on completion.

**Theorem U2.** Based only on the natural marked record, an estimator can be chosen so that, for every \(\varepsilon\in(0,\bar\varepsilon]\), every \(T>0\), and every physical initial distribution,

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta
\|\widehat\theta_T-\theta\|_{\max}^{2}
\le C\min\!\left\{1,\frac1{T\varepsilon^2}\right\}.
\tag{U.4}
\]

Writing \(r=\min\{1,(T\varepsilon^2)^{-1}\}\), it also satisfies

\[
\sup_{\theta\in\Theta}
\mathbb E_\theta
\|\widehat\theta_T-\theta\|_{\max}^{4}
\le Cr^2.
\tag{U.5}
\]

When \(T\varepsilon^2\) exceeds a fixed class-dependent threshold, the exact minimum-distance version has the finite-radius tail bound

\[
\Pr_\theta\!\left(
\|\widehat\theta_T-\theta\|_{\max}>x
\right)
\le Ce^{-cT\varepsilon^2x^2}+Ce^{-cT\varepsilon}.
\tag{U.6}
\]

The finite-sieve version has the same bound with an additional deterministic error \(O((T\varepsilon^2)^{-1})\).

**Proof.** Above a fixed threshold for \(T\varepsilon^2\), the quantity \(ba\varepsilon\) is large, \(N\ge cT\varepsilon\), and \(N\varepsilon\ge cT\varepsilon^2\). Equations (U.2) and (U.3) prove (U.6) and the moment estimates. The completion term is bounded by \(C_p(T\varepsilon^2)^{-p/2}\), since \(T\varepsilon\ge T\varepsilon^2/\bar\varepsilon\). Below that threshold, a bounded fallback gives (U.4) and (U.5) after increasing constants. \(\square\)

The estimated parameter includes both \(Q\) and the unknown relative coefficients \(b\). Absolute efficiencies \(\varepsilon b\), considered alone, have a correspondingly smaller coordinate loss. The theorem does not optimize dimension, weak-coupling, rate-floor, or frequency-spacing constants.

## 2.6. Entropy geometry and reversibility testing

Let \(\pi\) be the unique stationary law. Stationarity gives

\[
\pi_i\Lambda
\ge\sum_{j\ne i}\pi_j\kappa
=\kappa(1-\pi_i),
\qquad
\pi_i\ge p_*:=\frac\kappa{\Lambda+\kappa}.
\]

Write \(f_{ij}=\pi_iq_{ij}\), \(J_{ij}=f_{ij}-f_{ji}\) for \(i< j\), and \(a_*=p_*\kappa\). Every directed stationary flow belongs to \([a_*,\Lambda]\). The mean-value theorem for the logarithm yields

\[
\frac1\Lambda\|J\|_2^2
\le\sigma(Q)
\le\frac1{a_*}\|J\|_2^2.
\tag{U.7}
\]

The maps \(Q\mapsto\pi\) and \(Q\mapsto J\) are uniformly Lipschitz on the class. For example, the finite matrix-tree expression is rational with a denominator bounded away from zero on this positive compact set.

Fix a feasible separation \(\Delta>0\), bounded above by the class's finite maximal entropy, and reject reversibility when

\[
\|J(\widehat Q_T)\|_2>\tfrac12\sqrt{a_*\Delta}.
\]

Under reversibility \(J=0\). Under \(\sigma(Q)\ge\Delta\), (U.7) gives \(\|J\|_2\ge\sqrt{a_*\Delta}\). Either testing error therefore requires rate-estimation error at least \(c\sqrt\Delta\).

**Corollary U3.** For \(\alpha\in(0,1/2)\), both the worst-case type-I error over reversible models and the worst-case type-II error over \(\sigma(Q)\ge\Delta\) are at most \(\alpha\) whenever

\[
T\varepsilon^2\Delta\ge C\log(C/\alpha).
\tag{U.8}
\]

**Proof.** Apply (U.6) at error radius \(c\sqrt\Delta\). The completion term is absorbed because \(\varepsilon\) and feasible \(\Delta\) have fixed upper bounds. Use either the exact minimum-distance selection or a sieve sufficiently fine for the prescribed separation. \(\square\)

The initial physical distribution remains arbitrary. This is a fixed-horizon test; repeatedly applying it without an additional error allocation does not produce an anytime-valid test.

## 2.7. Quadratic improvement at equilibrium

On the rectangle \([a_*,\Lambda]^2\), put

\[
h(x,y)=(x-y)(\log x-\log y).
\]

Its gradient is bounded by \(C|x-y|\), and its Hessian is uniformly bounded. Taylor expansion in the directed stationary-flow coordinates, followed by the Lipschitz flow map, therefore gives

\[
|\sigma(\widehat Q)-\sigma(Q)|
\le C\left[
\sqrt{\sigma(Q)}\,\|\widehat Q-Q\|_{\max}
+\|\widehat Q-Q\|_{\max}^2
\right].
\]

Combining this with (U.4) and (U.5), the physical plug-in entropy estimate satisfies

\[
\mathbb E_\theta
\bigl[\sigma(\widehat Q_T)-\sigma(Q)\bigr]^2
\le C\bigl[\sigma(Q)r+r^2\bigr],
\qquad r=\min\!\left\{1,\frac1{T\varepsilon^2}\right\}.
\tag{U.9}
\]

At exact equilibrium the squared entropy loss is thus \(O((T\varepsilon^2)^{-2})\); at fixed nonzero dissipation the bound is \(O((T\varepsilon^2)^{-1})\). This upper bound reflects the quadratic thermodynamic target and the rare-detection effective sample size. A corresponding local lower bound requires a separate observational construction.

The conclusions require fixed positive physical-rate and relative-efficiency margins as \(\varepsilon\downarrow0\). They cover zero or one blind state; the exact identification obstruction with at least two blind states remains. They concern observation budgets rather than computational efficiency, and neither efficient detection-intensity estimation nor its ordinary event-count rate alone proves a rate for the physical generator.

# 3. Complete-record indistinguishability

## 3.1. A matched-intensity family

Let
\[
Q_\theta=Q_0+\theta C,\qquad \theta\in[-\theta_0,\theta_0],
\]
be generators in the row-vector convention on a fixed set of \(n\ge2\) states. Suppose every off-diagonal rate is at least \(\kappa>0\), and every generator in the family has the same strictly positive stationary probability row \(\pi\). Consequently
\[
C\mathbf1=0,\qquad \pi C=0.
\]

Let \(B\) be a fixed, nonnegative, nonzero matrix with zero diagonal. A direction \(j\to k\) is instrumented precisely when \(B_{jk}>0\). Its detected transition rate is \(\varepsilon B_{jk}\), so each physical transition in that direction is independently recorded with probability
\[
\frac{\varepsilon B_{jk}}{q_{\theta,jk}}.
\]
Other directions are never recorded. Each recorded transition reveals both endpoints and its exact time. The physical initial state is sampled from \(\pi\) and is not separately revealed to the observer.

Write \(P_\theta^{T,\varepsilon}\) for the law of the entire marked record on \([0,T]\), including the possibility of an empty record, the first waiting interval, every recorded endpoint and timestamp, and the final interval with no further detection.

**Theorem K.1 (Complete-record divergence bound).** There are constants \(\varepsilon_0>0\) and \(K<\infty\), depending only on the fixed family and \(B\), such that, for all \(0<\varepsilon\le\varepsilon_0\), all \(\theta,\phi\in[-\theta_0,\theta_0]\), and all \(T\ge0\),
\[
\boxed{
\mathsf D\!\left(P_\theta^{T,\varepsilon}\middle\Vert P_\phi^{T,\varepsilon}\right)
\le K T\varepsilon^2(\theta-\phi)^2.
}
\tag{K.1}
\]
Here \(\mathsf D\) denotes relative entropy. No endpoint-coverage assumption is required: some physical states may be blind. The detected-rate matrix \(B\) and the stationary distribution \(\pi\) must be identical across the compared models. Equality of the average detection rate alone is insufficient for the argument.

We prove the result with reference parameter zero. For a general reference \(\phi\), replace the parameter by its displacement from \(\phi\) and work along the segment joining \(\phi\) and \(\theta\). Every constant below is uniform on the original parameter interval, so this re-centering yields (K.1).

## 3.2. Uniform contraction and normalized killed filters

Set
\[
b=B\mathbf1,\qquad b_*:=\max_i b_i>0,\qquad
B_*:=\max_{i,j}B_{ij}>0,\qquad \lambda:=n\kappa.
\]
Choose
\[
0<\varepsilon_0\le
\min\left\{1,\frac{\lambda}{6b_*},\frac{\kappa}{2B_*}\right\},
\qquad \gamma:=\frac{\lambda}{2}.
\]
Every undetected off-diagonal rate of
\[
H_\theta:=Q_\theta-\varepsilon B
\]
is then at least \(\kappa/2\).

For every zero-sum signed row \(v\),
\[
\|v e^{Q_\theta t}\|_1\le e^{-\lambda t}\|v\|_1.
\tag{K.2}
\]
To see this, let \(J\) be the all-ones matrix and define
\[
R_\theta:=Q_\theta-\kappa(J-nI).
\]
This is a conservative generator. Multiplication by \(J\) vanishes on zero-sum rows, and therefore
\[
v e^{Q_\theta t}=e^{-n\kappa t}v e^{R_\theta t}.
\]
The stochastic semigroup \(e^{R_\theta t}\) contracts the \(\ell^1\) norm of signed rows, proving (K.2).

Given an initial probability row \(\mu\), the conditional distribution after observing no detected event for duration \(t\) is
\[
\rho_\theta^\mu(t)
=\frac{\mu e^{H_\theta t}}
       {\mu e^{H_\theta t}\mathbf1}.
\]
It solves
\[
\rho'=\rho Q_\theta+\varepsilon h(\rho),
\qquad h(\rho):=-\rho B+(\rho b)\rho.
\tag{K.3}
\]
For probability rows \(\rho,\widetilde\rho\),
\[
\|h(\rho)\|_1\le2b_*;
\qquad
\|h(\rho)-h(\widetilde\rho)\|_1
\le3b_*\|\rho-\widetilde\rho\|_1.
\tag{K.4}
\]
The second inequality follows by expanding the quadratic term. The same bound applies to the Jacobian of \(h\) on tangent rows of the probability simplex. Duhamel's formula, (K.2), and Gronwall's inequality consequently give
\[
\begin{aligned}
\|\rho_\theta^\mu(t)-\rho_\theta^\nu(t)\|_1
&\le e^{-(\lambda-3\varepsilon b_*)t}\|\mu-\nu\|_1\\
&\le e^{-\gamma t}\|\mu-\nu\|_1.
\end{aligned}
\tag{K.5}
\]

Because \(\pi\) is stationary for every \(Q_\theta\), Duhamel's formula and the first inequality in (K.4) also imply
\[
\begin{aligned}
\|\rho_\theta^\pi(t)-\pi\|_1
&\le\frac{2\varepsilon b_*}{\lambda}(1-e^{-\lambda t})\\
&\le A\varepsilon\min\{t,1\},
\qquad A:=2b_*\max\{1,\lambda^{-1}\}.
\end{aligned}
\tag{K.6}
\]
For the unit probability row \(e_i\), combining (K.5) and (K.6) yields
\[
\|\rho_\theta^{e_i}(t)-\pi\|_1
\le2e^{-\gamma t}+A\varepsilon\min\{t,1\}.
\tag{K.7}
\]

## 3.3. Parameter sensitivity and the first waiting interval

The finite-dimensional matrix formula makes the filters differentiable in \(\theta\). For a parameter-independent initial distribution, put
\[
z:=\partial_\theta\rho,
\qquad C_*:=\max_i\sum_j|C_{ij}|.
\]
Differentiating (K.3) and using \(\pi C=0\) gives
\[
z'=zQ_\theta+\varepsilon Dh(\rho)[z]+(\rho-\pi)C,
\qquad z(0)=0.
\tag{K.8}
\]
The homogeneous evolution on zero-sum rows contracts by at least
\(e^{-\gamma(t-s)}\), by the same Duhamel and Gronwall argument used in (K.5). Equations (K.6)--(K.8) therefore give
\[
\|\partial_\theta\rho_\theta^\pi(t)\|_1
\le\frac{AC_*}{\gamma}\varepsilon\min\{t,1\},
\tag{K.9}
\]
and
\[
\|\partial_\theta\rho_\theta^{e_i}(t)\|_1
\le2C_*t e^{-\gamma t}
+\frac{AC_*}{\gamma}\varepsilon\min\{t,1\}.
\tag{K.10}
\]
For the second term, we use
\[
\int_0^t e^{-\gamma(t-s)}\min\{s,1\}\,ds
\le\gamma^{-1}\min\{t,1\}.
\]
The first term in (K.10) is the convolution of the two exponential terms. The mean-value theorem converts (K.9)--(K.10) into differences between filters at \(\theta\) and zero, with the additional factor \(|\theta|\).

Before the first detection, the observer has the common stationary prior, so (K.9) applies without the transient term in (K.10). After a detected event, its destination is known and the filter resets to the corresponding unit row. This distinction is needed to avoid introducing a spurious first-interval contribution of order \(\varepsilon\theta^2\).

## 3.4. Uniform lower bounds for filter coordinates

Let
\[
M:=\max_{\theta,i}(-q_{\theta,ii})<\infty.
\]
For \(0< t\le1\), the no-jump path gives
\((e^{H_\theta t})_{ii}\ge e^{-Mt}\). For \(i\ne j\), a path with exactly one undetected jump gives
\[
(e^{H_\theta t})_{ij}\ge\frac{\kappa}{2}t e^{-Mt}.
\]
The survival denominator in the normalized filter is at most one. Hence
\[
\min_j\rho_0^{e_i}(t)_j\ge c\min\{t,1\},
\qquad c:=e^{-M}\min\{1,\kappa/2\}>0.
\tag{K.11}
\]
For \(t\ge1\), apply the preceding one-unit transition bound to the normalized row at \(t-1\). The numerator after the final unit is at least \(c\) in every coordinate, and the denominator remains at most one. This proves (K.11) for every positive \(t\).

With the stationary initial prior, the no-jump contribution gives a positive floor also for \(0\le t\le1\). The same final-unit argument then yields
\[
\min_j\rho_0^\pi(t)_j\ge
c_\pi:=e^{-M}\min\{\pi_{\min},1,\kappa/2\}>0,
\qquad t\ge0.
\tag{K.12}
\]

## 3.5. Likelihood of the complete record

Conditional on the observed past, the intensity of a mark \(j\to k\) is
\[
\lambda_{\theta,jk}(t)=\varepsilon B_{jk}\rho_{\theta,j}(t).
\]
Before the first recorded event, \(\rho_\theta\) is the filter initialized at \(\pi\). Afterward it is the filter initialized at the last detected destination, evaluated at the elapsed time since that event. These are intensities for the full observation filtration.

The log likelihood ratio of the marked point process is the sum of its event log-intensity ratios minus the integrated difference in total intensities. The latter term includes the initial waiting interval and the final censored interval. Taking expectation with the compensator gives
\[
\begin{aligned}
\mathsf D(P_\theta^{T,\varepsilon}\Vert P_0^{T,\varepsilon})
=\mathbb E_\theta\int_0^T\sum_{j,k}
\left[
\lambda_{\theta,jk}\log\frac{\lambda_{\theta,jk}}{\lambda_{0,jk}}
-\lambda_{\theta,jk}+\lambda_{0,jk}
\right]dt.
\end{aligned}
\]
For positive \(x,y\),
\[
x\log(x/y)-x+y\le\frac{(x-y)^2}{y}.
\]
Applying this inequality and summing over \(k\) gives
\[
\mathsf D(P_\theta^{T,\varepsilon}\Vert P_0^{T,\varepsilon})
\le\varepsilon b_*\mathbb E_\theta\int_0^T
\sum_j\frac{(\rho_{\theta,j}-\rho_{0,j})^2}{\rho_{0,j}}\,dt.
\tag{K.13}
\]
Directions with \(B_{jk}=0\) are absent under both models and are omitted. Some intensities can vanish exactly at a reset time, but these isolated times have zero Lebesgue measure. Equation (K.11) controls every positive elapsed time.

By (K.9) and (K.12), the contribution from the first waiting interval is at most \(K_1\varepsilon^3\theta^2T\). After a reset, (K.10)--(K.11), the squared-sum inequality, and \(\|v\|_2\le\|v\|_1\) bound the instantaneous contribution by
\[
K_2\varepsilon\theta^2g(u)+K_3\varepsilon^3\theta^2,
\qquad
g(u):=\frac{u^2e^{-2\gamma u}}{\min\{u,1\}}.
\tag{K.14}
\]
The function \(g\) is integrable: it equals \(u e^{-2\gamma u}\) before time one and \(u^2e^{-2\gamma u}\) afterward. If \(N_T\) is the number of detected events, integration over all intervals following detected events, including the final censored interval, is bounded pathwise by
\[
N_T\int_0^\infty g(u)\,du.
\]
The total detection intensity is at most \(\varepsilon b_*\), so
\[
\mathbb E_\theta N_T\le\varepsilon b_*T.
\tag{K.15}
\]
Combining (K.13)--(K.15), and using \(\varepsilon\le1\), proves
\[
\begin{aligned}
\mathsf D(P_\theta^{T,\varepsilon}\Vert P_0^{T,\varepsilon})
&\le K_4T\varepsilon^2\theta^2+K_5T\varepsilon^3\theta^2\\
&\le KT\varepsilon^2\theta^2.
\end{aligned}
\]
Re-centering the reference parameter proves Theorem K.1. The argument applies to every \(T\ge0\), including windows containing zero or one detection, and makes no spectral diagonalizability assumption.

## 3.6. Scope of the indistinguishability bound

The common stationary distribution is substantive. A change in \(\pi\) can produce first-order mark-intensity information and a divergence term of order \(T\varepsilon(\theta-\phi)^2\). Likewise, \(B\) must be identical across the compared models. Unknown directional detection efficiencies can conceal changes in physical rates while keeping \(B\) fixed; known common efficiencies generally cannot.

A separately revealed, nonstationary physical starting state can contribute a boundary term of order \(\varepsilon(\theta-\phi)^2\). The stationary experiment in Theorem K.1 does not include such information. The kinetic floor is also fixed: if physical mixing degenerates with \(\varepsilon\), the constants need not remain uniform.

Finally, Theorem K.1 bounds statistical distinguishability from above. On its own, it neither supplies a recovery estimator nor implies identifiability for arbitrary detector coverage.

# 4. Matching lower bounds and the calibration-dependent cost

## 4.1. A circulation family with fixed one-event intensities

Fix any simple cycle of length \(\ell\ge3\) in \(K_n\). Let \(Q_0\) have off-diagonal entries one and diagonal entries \(-(n-1)\). Let \(C\) have entry \(+1\) on the forward cycle edges, \(-1\) on their reverses, and zero elsewhere. Thus

\[
 C\mathbf1=0,\qquad \mathbf1^TC=0,\qquad
 Q_\theta=Q_0+\theta C,\qquad |\theta|\le1/4.
 \tag{L.1}
\]

All physical rates lie in \([3/4,5/4]\), all exit rates equal \(n-1\), and every member has \(\pi_i=1/n\). For the fixed sensor set \(E\), put

\[
 B_{ij}=\tfrac12\mathbf1_{\{\{i,j\}\in E\}},\qquad A=\varepsilon B.
 \tag{L.2}
\]

The actual efficiency on a selected direction is

\[
 \eta_{ij}(\theta)=\frac{\varepsilon}{2q_{\theta,ij}}
 \in[2\varepsilon/5,2\varepsilon/3].
 \tag{L.3}
\]

Every stationary directed mark intensity is exactly \(\varepsilon/(2n)\), independently of \(\theta\). In particular mean event totals and first-order directional intensities cannot distinguish the family. We do not infer identical complete time-count laws on an irregular sensor graph from this fact. The complete-record KL lemma, which allows nonconstant detection hazards, supplies the required comparison instead:

\[
 D(\mathbb P_\theta^{T,\varepsilon}\Vert
    \mathbb P_\phi^{T,\varepsilon})
 \le C T\varepsilon^2(\theta-\phi)^2.
 \tag{L.4}
\]

For the pair \(\theta,\phi\), re-centering the linear family preserves the same stationary distribution and detected-rate matrix, so the lemma applies with their difference. All constants can be uniform on the compact interval. Reduce the fixed upper rarity scale if required by that lemma.

The state-level entropy production is

\[
 \sigma(Q_\theta)
 =\frac{2\ell\theta}{n}\log\frac{1+\theta}{1-\theta},
 \qquad
 \frac{4\ell}{n}\theta^2
 \le\sigma(Q_\theta)
 \le\frac{64\ell}{15n}\theta^2.
 \tag{L.5}
\]

Indeed every affected unoriented edge has current \(2\theta/n\). Also \(\log((1+\theta)/(1-\theta))=2\operatorname{artanh}\theta\), and \(1\le\operatorname{artanh}(\theta)/\theta\le16/15\) for \(|\theta|\le1/4\). All unaffected edges have zero current.

## 4.2. Rate recovery and entropy-separated testing

Take \(\theta=h\) and \(\phi=-h\), where

\[
 h=\min\{h_0,c(T\varepsilon^2)^{-1/2}\},\qquad 0< h_0\le1/4.
\]

Choose the fixed constant \(c\) small enough that (L.4) and Pinsker's inequality keep the total variation distance at most \(1/2\). A changed physical rate differs by \(2h\). Turning an estimator into the nearest of the two parameter points proves the usual elementary two-point bound

\[
 \inf_{\widehat Q}\max_{\theta\in\{-h,h\}}
 \mathbb E_\theta\|\widehat Q-Q_\theta\|_{\max}^2
 \ge c_1h^2
 \ge c_2\min\{1,(T\varepsilon^2)^{-1}\}.
 \tag{L.6}
\]

For clarity, an estimator on which a coordinate error is smaller than half the two-point separation gives the correct nearest-point test; the sum of testing errors is at least \(1-\mathrm{TV}\). Markov's inequality on each squared loss yields (L.6), with a harmless universal constant. This lower bound already concerns a coordinate of \(Q\), so it also applies to the joint loss on \((Q,b)\). Combined with Theorem U2, it proves Theorem R for every graph with at most one blind state and for every parameter class containing the subfamily (L.1)--(L.3).

For equilibrium testing, compare \(\theta=0\) to a small positive \(\theta_\Delta\) chosen by \(\sigma(Q_{\theta_\Delta})=\Delta\). The map in (L.5) is continuous and strictly increasing on \([0,1/4]\), so this choice exists for all sufficiently small \(\Delta\). Equation (L.5) gives \(\theta_\Delta^2\asymp\Delta\), and (L.4) gives

\[
 D(\mathbb P_{\theta_\Delta}^{T,\varepsilon}\Vert
   \mathbb P_0^{T,\varepsilon})
 \le C T\varepsilon^2\Delta.
 \tag{L.7}
\]

If both testing errors are at most \(1/3\), their sum is at most \(2/3\), hence total variation is at least \(1/3\). Pinsker and (L.7) therefore require \(T\varepsilon^2\Delta\ge c\). Corollary U3 gives sufficiency. This proves the first row of Theorem T using the same target, same unknown-efficiency class and same full deterministic-time experiment. The conversion uses the stationary-current vector and a threshold proportional to \(\sqrt\Delta\), not a linear-in-\(\Delta\) error bound for the generator.

The result concerns a worst case. A direction that changes first-order detected intensities can be estimable with \(T\varepsilon\) information, as prior photon-counting and current studies also demonstrate. The hard family proves that unknown directional efficiencies can conceal the first-order signal while retaining a finite, nonzero second-order information channel.

## 4.3. Forests and currents

Give \(K_n\) an arbitrary fixed orientation and let \(D\) be its incidence matrix. Partition its columns as \(D=(D_E,D_U)\), where \(U=K_n\setminus E\). Steady currents satisfy

\[
 DJ=0,\qquad D_UJ_U=-D_EJ_E.
 \tag{G.1}
\]

**Lemma G1 (classical cycle-space criterion).** The following are equivalent: \(U\) is a forest; a divergence-free current is determined by its entries on \(E\); and there is a finite constant \(K_E\) such that

\[
 \|J\|_2\le K_E\|J_E\|_2\qquad(DJ=0).
 \tag{G.2}
\]

**Proof.** The incidence columns of a forest are independent. This follows by removing a leaf and using its unique incident edge column, then inducting. Therefore \(D_U\) is injective, and finite-dimensional linear inversion on its range gives (G.2) from (G.1). An explicit bound is \(K_E^2\le1+|U||E|\): deleting an unmonitored forest edge determines a cut of its component; its current equals a signed sum of monitored currents across the cut. Cauchy--Schwarz bounds its square by \(|E|\|J_E\|_2^2\), then one sums over \(U\). If \(U\) contains a cycle, a unit oriented circulation on that cycle is nonzero, divergence-free, and zero on \(E\), disproving the other two statements. QED.

This lemma and the physical importance of hidden cycles are established graph and stochastic-thermodynamic ideas [N1,N2]. Their role here is to identify when the observable current supplies a first-order statistical signal of every possible nonequilibrium alternative.

Under the additional information \(b_{ij}=b_{ji}=b_e\) on a selected pair, the expected detected net current divided by \(\varepsilon\) is

\[
 g_e=b_eJ_e.
 \tag{G.3}
\]

The common \(b_e\) remains unknown, but has positive fixed bounds. Thus if \(U\) is a forest, (G.2), the flux--entropy equivalence, and (G.3) yield

\[
 \|(g_e)_{e\in E}\|_2\ge c_E\sqrt{\sigma(Q)}.
 \tag{G.4}
\]

The counting-martingale result in the next section proves a test using \((N_{ij}-N_{ji})/(T\varepsilon)\) with both errors at most \(\alpha\) once \(T\varepsilon\Delta\ge C\log(C/\alpha)\). It allows arbitrary initial physical states and does not require independent counts. This proves the forest upper bound.

## 4.4. Hidden cycles remain slow even with calibrated efficiencies

Suppose \(U\) contains a cycle and choose that cycle in (L.1). The rates on every selected edge remain exactly one. Therefore the hard family's selected efficiencies are all exactly \(\varepsilon/2\): they are symmetric, fixed across the compared models, and may even be revealed to the statistician. Nevertheless the complete-record bound (L.7) still holds, because \(\pi\) and \(B\) remain fixed. Hence a constant-error test requires \(T\varepsilon^2\Delta\ge c\).

When \(|O|\ge n-1\), the uniform finite-frequency inverse still supplies the matching \(\varepsilon^2\) upper bound. This proves the third row of Theorem T. It does not assert that arbitrary sensor sets with multiple blind states become identifiable: those fall outside the upper theorem and retain exact-observation obstructions in the original model.

## 4.5. The forest rate also has a full-record lower bound

The faster cost cannot improve uniformly to a smaller inverse-efficiency exponent. Use any cycle in (L.1) and let every selected edge have the known, symmetric efficiency \(\varepsilon/2\). Compare this with the richer experiment that records *every* physical directed edge with that same efficiency. Deleting the recorded marks outside \(E\) is a deterministic, parameter-independent map, so data processing bounds the original experiment's KL by the richer experiment's KL. The underlying physical trajectories are unchanged.

In the richer experiment, the physical exit rate is the constant \(n-1\). Split each physical jump into a detected rate \((\varepsilon/2)q_{\theta,ij}\) and an undetected rate \((1-\varepsilon/2)q_{\theta,ij}\). The total detection hazard is the constant

\[
 r=\varepsilon(n-1)/2.
\]

The detection times form a Poisson process of rate \(r\), independent in their marginal law of \(\theta\). From a detected destination \(i\), after a gap \(t\) the next source has row distribution

\[
 e_i\exp\bigl((1-\varepsilon/2)Q_\theta t\bigr),
\]

and its next recorded destination has categorical probabilities \(q_{\theta,jk}/(n-1)\). The first source is uniform, while its destination can depend on \(\theta\); the last survival segment is parameter-independent.

Every destination categorical KL against \(\theta=0\) is at most \(C\theta^2\), since the finite probabilities are uniformly positive and linear in \(\theta\). Every source-row KL is uniformly at most \(C\theta^2\) as well. To verify this last assertion, the common-stationary-law Duhamel argument gives

\[
 \left\|\partial_\theta e_i e^{cQ_\theta t}\right\|_1
 \le C t e^{-\gamma t},\qquad c=1-\varepsilon/2\ge1/2.
\]

The reference row probabilities have a lower bound \(c_1\min(t,1)\). The chi-square bound is consequently at most

\[
 C\theta^2\frac{t^2e^{-2\gamma t}}{\min(t,1)},
\]

whose supremum over \(t>0\) is finite. The KL chain rule over the Poisson times and ordered marks now yields

\[
 D(\mathbb P_\theta^{T,\varepsilon}\Vert
   \mathbb P_0^{T,\varepsilon})
 \le C\,\mathbb EN_T\,\theta^2
 \le C T\varepsilon\theta^2.
 \tag{G.5}
\]

The first destination is included among the \(N_T\) terms, so no fixed boundary term is added. Terminal censoring has already been included. Choose \(\theta=\theta_\Delta\) and use the same testing argument as in Section 4.2 to obtain \(T\varepsilon\Delta\ge c\). Together with the count test, this proves the second row of Theorem T. The richer observation device is only a proof device for a lower bound; it is not supplied to the proposed estimator.

## 4.6. Sensor numbers and examples

For the complete physical graph, the fast calibrated regime requires

\[
 |E|\ge\binom n2-(n-1)=\frac{(n-1)(n-2)}2.
 \tag{G.6}
\]

Equality is attained exactly when the unmonitored graph is a spanning tree. This is a minimum detector count for the *efficiency exponent*, not an optimization of leading constants or instrument prices. A forest complement automatically covers at least \(n-1\) states: if two states were blind, those two and any third vertex would form a triangle of unmonitored edges.

By contrast, universal generator identification requires only \(\lfloor n/2\rfloor\) appropriately placed bidirectional sensors, as proved in the retained original manuscript. With three physical states, a single monitored pair leaves one blind state and an unmonitored path: it is in the fast calibrated regime. With four states, two disjoint monitored pairs cover every state but leave an unmonitored four-cycle: even calibrated detectors are in the slow regime. Adding one edge that breaks this last hidden cycle changes the rarity exponent. These examples illustrate the theorem rather than replace its all-graph proof.

Adding detectors cannot remove the directional-uncertainty lower bound by itself: (L.1)--(L.4) work even when \(E=K_n\). The two physical interventions, recording more edge pairs and calibrating directional efficiencies, therefore address different obstructions.

# 5. Direction-symmetric counting and the fast upper bound

## 5.1. The observation model

Retain a fixed finite complete physical graph with \(q_{ij}\ge\kappa\) for \(i\ne j\) and exit rates bounded by \(\Lambda\). On each monitored undirected edge \(e=\{i,j\}\), the two directions are detected independently with the same unknown probability \(\varepsilon b_e\), where

\[
b_-\le b_e\le b_+,
\qquad
0<\varepsilon\le\bar\varepsilon\le\min\{1,b_+^{-1}\}.
\]

Orient \(e\) from \(i\) to \(j\), and write

\[
D_e(T)=N_{ij}(T)-N_{ji}(T),
\qquad
J_e=\pi_iq_{ij}-\pi_jq_{ji},
\]

where \(\pi\) is the physical stationary distribution. Define

\[
g_e(x)=b_eq_{ij}\mathbf1_{\{x=i\}}
-b_eq_{ji}\mathbf1_{\{x=j\}},
\qquad
\mu_e=\pi g_e=b_eJ_e.
\]

For a stationary initial distribution,
\(\mathbb E D_e(T)=T\varepsilon\mu_e\) exactly. The concentration result below permits every physical initial distribution.

## 5.2. A uniform Poisson equation

Decompose the physical generator as

\[
Q=\kappa(\mathbf1\mathbf1^{\mathsf T}-nI)+R,
\]

where \(R\) is a conservative generator. A refresh to a uniform state at rate \(n\kappa\) couples all initial states. It follows that

\[
|P_tg(x)-\pi g|
\le\operatorname{osc}(g)e^{-n\kappa t}.
\]

The refresh construction allows self-refresh events, which do not change the physical generator. It is a coupling argument, not an additional source of observations.

Consequently

\[
h_e(x)=\int_0^\infty\bigl(P_tg_e(x)-\mu_e\bigr)\,dt
\]

is well defined, satisfies \(Qh_e=-(g_e-\mu_e)\), and obeys

\[
\|h_e\|_\infty
\le H:=\frac{2b_+\Lambda}{n\kappa}.
\]

## 5.3. A joint bounded-jump martingale

In the filtration generated by the physical path and the independent detection coins, let

\[
M_e(T)=D_e(T)-\varepsilon\int_0^Tg_e(X_t)\,dt
\]

and

\[
M_h(T)=h_e(X_T)-h_e(X_0)
-\int_0^TQh_e(X_t)\,dt.
\]

Both processes are martingales. Therefore

\[
D_e(T)-T\varepsilon\mu_e
=Z_e(T)+\varepsilon\bigl(h_e(X_0)-h_e(X_T)\bigr),
\qquad
Z_e=M_e+\varepsilon M_h.
\]

At a physical jump \(x\to y\), the jump of \(Z_e\) is the signed detected-edge indicator plus
\(\varepsilon(h_e(y)-h_e(x))\). Its magnitude is at most

\[
L=1+2\bar\varepsilon H.
\]

Its predictable quadratic-variation rate is at most

\[
2\varepsilon b_+\Lambda+8\varepsilon^2\Lambda H^2
\le V\varepsilon,
\qquad
V=2b_+\Lambda+8\bar\varepsilon\Lambda H^2.
\]

These are bounds for the joint martingale. The count and state martingales are generally correlated; the inequality
\((a+b)^2\le2a^2+2b^2\) accounts for their interaction without an independence assumption.

The bounded-jump exponential-supermartingale argument [N5] gives, for \(x>0\),

\[
\Pr\!\left(
|D_e(T)-T\varepsilon b_eJ_e|>x+2\varepsilon H
\right)
\le2\exp\!\left\{
-\frac{x^2}{2(VT\varepsilon+Lx/3)}
\right\}.
\tag{S.1}
\]

For clarity, this continuous-time form follows by compensating the jump exponential. For \(0< u<3/L\),

\[
 e^{uz}-1-uz\le\frac{u^2z^2}{2(1-uL/3)}\qquad(|z|\le L).
\]

Consequently the exponential with exponent \(uZ_e-u^2\langle Z_e\rangle/[2(1-uL/3)]\) is a supermartingale. Its expectation bound and the deterministic bracket bound \(\langle Z_e\rangle_T\le VT\varepsilon\), optimized at \(u=x/(VT\varepsilon+Lx/3)\), prove each one-sided bound; use \(-Z_e\) for the other tail. This verifies the version needed for the continuous-time count process directly.

For a stationary initial distribution, a direct second-moment argument also gives

\[
\operatorname{Var}(D_e(T))\le CT\varepsilon,
\qquad T>0.
\tag{S.2}
\]

Indeed the count martingale has second moment \(O(T\varepsilon)\). The refresh estimate bounds stationary additive-functional covariance exponentially, so
\[
\operatorname{Var}\!\left(\int_0^Tg_e(X_t)\,dt\right)
\le C\min\{T^2,T\}.
\]

Thus

\[
\begin{aligned}
\operatorname{Var}(D_e(T))
&\le
2\mathbb E M_e(T)^2+
2\varepsilon^2
\operatorname{Var}\!\left(\int_0^Tg_e(X_t)\,dt\right)\\
&\le CT\varepsilon,
\end{aligned}
\]

using \(\varepsilon\le1\). Independence is not needed.

## 5.4. Forest visibility and a linear detection budget

Let \(U\) be the graph of unmonitored physical edges and suppose that \(U\) is a forest. With arbitrary fixed edge orientations, stationary flow conservation gives

\[
\mathcal B_UJ_U=-\mathcal B_EJ_E,
\]

where \(\mathcal B_U,\mathcal B_E\) are the corresponding incidence matrices. The incidence columns of a forest are linearly independent, and hence

\[
\|J\|_2\le K_E\|J_E\|_2.
\]

One explicit bound is

\[
K_E^2\le1+|U||E|.
\]

To prove it, delete an unmonitored edge \(u\) and take one side of the resulting cut in its forest component. Summing flow conservation over this set expresses \(J_u\) as a signed sum of monitored currents crossing the cut. Therefore
\[
|J_u|\le\sqrt{|E|}\,\|J_E\|_2.
\]

Summation over \(u\in U\), followed by addition of the monitored-edge norm, proves the bound.

Set \(a_*=\kappa^2/(\Lambda+\kappa)\). The entropy comparison in (U.7) gives

\[
\sigma(Q)\le a_*^{-1}\|J\|_2^2.
\]

Thus every alternative with \(\sigma(Q)\ge\Delta\) satisfies

\[
\|(b_eJ_e)_{e\in E}\|_2
\ge
\frac{b_-}{K_E}\sqrt{a_*\Delta}
=:s_\Delta.
\]

The individual unknown coefficients \(b_e\) need not be estimated. Form the observed vector

\[
Y_T=\left(\frac{D_e(T)}{T\varepsilon}\right)_{e\in E}
\]

and reject reversibility if \(\|Y_T\|_2>s_\Delta/2\). Its centering vector is zero under detailed balance and has norm at least \(s_\Delta\) under the alternative. Either error requires some coordinate deviation at least
\[
\frac{s_\Delta}{2\sqrt{|E|}}.
\]

Apply (S.1) and union-bound the fixed number of monitored edges. For feasible \(\Delta>0\) within the class's finite entropy range and \(\alpha\in(0,1/2)\), both uniform testing errors are at most \(\alpha\) whenever

\[
T\varepsilon\Delta\ge C\log(C/\alpha).
\tag{S.3}
\]

For completeness, the endpoint term in (S.1) is absorbed as follows. The stated condition implies
\[
T\sqrt\Delta
\ge\frac{C\log(C/\alpha)}{\varepsilon\sqrt\Delta},
\]

and \(\varepsilon\sqrt\Delta\) has a fixed upper bound. After increasing the class-dependent constant, the desired deviation exceeds twice the endpoint term. At \(x\) proportional to \(T\varepsilon\sqrt\Delta\), the exponent in (S.1) is at least \(cT\varepsilon\Delta\), again because feasible \(\Delta\) is bounded. No stationary approximation or assumption on the initial state is used in (S.3).

The forest assertion concerns thermodynamic current testing. In a complete physical graph with \(n\ge3\), a forest of unmonitored edges necessarily leaves at most one state blind: two blind vertices and any third vertex would form an entirely unmonitored triangle. Thus this model does not provide a forest example with two blind states. When \(U\) is a forest, zero monitored current forces zero current everywhere. A converse requires a separate lower bound for the full marked record.

The argument combines the classical Poisson-equation martingale decomposition with incidence-graph linear algebra. The resulting observation bound has constants depending on the fixed graph and kinetic class; it is not a large-\(n\) or vanishing-rate optimum. Direction symmetry is essential: independently unknown efficiencies in opposite directions can cancel physical current even on monitored edges.

# 6. The rare-detection information coefficient

## 6.1. Experiment and notation

Let
\[
Q_\theta=Q_0+\theta C
\]

be a family of row-convention generators on \(n\) fixed states, for \(\theta\) in a compact interval. The off-diagonal physical rates have a uniform positive lower bound and the exit rates a uniform finite upper bound. Evaluate Fisher information at interior parameter values. Assume that the stationary distribution is the same fixed known row \(\pi\) throughout the family, so

\[
C\mathbf1=0,\qquad \pi C=0.
\]

Start the physical chain from \(\pi\).

Let \(B\) be a fixed nonzero nonnegative matrix with zero diagonal. The detected rate of direction \(j\to k\) is \(\varepsilon B_{jk}\), with \(\varepsilon>0\) sufficiently small that \(\varepsilon B_{jk}< q_{\theta,jk}\) uniformly. This is independent thinning with probability \(\varepsilon B_{jk}/q_{\theta,jk}\). Each observed event has exact time and source and destination labels. Zero rows and columns of \(B\) are allowed; the information identities do not require endpoint coverage.

Write

\[
d=B\mathbf1,\qquad c=\pi B,\qquad
H_{\theta,\varepsilon}=Q_\theta-\varepsilon B,
\]

and define

\[
S_i^\varepsilon(t)=e_i e^{H_{\theta,\varepsilon}t}\mathbf1,
\qquad
\rho_i^\varepsilon(t)=
\frac{e_i e^{H_{\theta,\varepsilon}t}}{S_i^\varepsilon(t)}.
\]

Use \(S_\pi^\varepsilon,\rho_\pi^\varepsilon\) when the initial row is \(\pi\). A dot denotes differentiation in \(\theta\) with the realized observation history fixed. For \(t>0\), put

\[
f_i^\varepsilon(t)
=\sum_{j:d_j>0}d_j
\frac{\bigl(\dot\rho_{i,j}^\varepsilon(t)\bigr)^2}
{\rho_{i,j}^\varepsilon(t)},
\]

and define \(f_\pi^\varepsilon\) similarly. The denominators are positive for every positive age because all undetected off-diagonal rates remain positive. Isolated reset instants have zero Lebesgue measure. Coordinates with \(d_j=0\) are omitted rather than interpreted as a zero divided by zero.

Let \(\mathcal I_{T,\varepsilon}(\theta)\) denote Fisher information in the entire marked record on \([0,T]\): the expected squared derivative of its log density. The dominating measure, support, and physical initial law are independent of \(\theta\).

## 6.2. An exact finite-window identity

**Theorem F1.** For every admissible \(\varepsilon>0\) and \(T\ge0\),

\[
\begin{aligned}
\mathcal I_{T,\varepsilon}(\theta)
={}&\varepsilon\int_0^T
S_\pi^\varepsilon(t)f_\pi^\varepsilon(t)\,dt\\
&+\varepsilon^2\sum_i c_i
\int_0^T(T-t)S_i^\varepsilon(t)f_i^\varepsilon(t)\,dt.
\end{aligned}
\tag{F.1}
\]

**Proof.** Conditional on the observation history, the intensity of mark \(j\to k\) is

\[
\lambda_{jk}(t)=\varepsilon B_{jk}\rho_j(t).
\]

Before the first detection, the filter starts from \(\pi\); after a detection ending at \(i\), it starts from the exactly observed state \(e_i\). Its intensity derivative is \(\varepsilon B_{jk}\dot\rho_j(t)\). Differentiating the event log intensities and the integrated hazard gives the score martingale

\[
\mathcal S_T
=\sum_{j,k:B_{jk}>0}
\int_0^T
\frac{\dot\lambda_{jk}(t)}{\lambda_{jk}(t)}
\bigl(dN_{jk}(t)-\lambda_{jk}(t)\,dt\bigr).
\]

The integrated-hazard term includes the initial waiting interval and the terminal censored interval. Distinct marks do not occur simultaneously. The martingale square identity therefore yields

\[
\mathcal I_{T,\varepsilon}(\theta)
=\varepsilon\,
\mathbb E_\theta
\int_0^T\sum_jd_j\frac{\dot\rho_j(t)^2}{\rho_j(t)}\,dt.
\tag{F.2}
\]

The required integrals are finite. The augmented physical trajectory, including detection indicators, has jump-channel rates
\[
q_{\theta,jk}-\varepsilon B_{jk}
\quad\text{and}\quad
\varepsilon B_{jk}.
\]

The first channel has a common positive rate floor and bounded parameter derivative; the second has zero parameter derivative. Its finite-window Fisher information is finite, and the marked record is a parameter-independent projection of this augmented experiment. The physical trajectory alone would not justify this argument, since the thinning probabilities vary with \(\theta\). Alternatively, the filter estimates in Section 6.4 give a direct integrability bound. Finite-interval truncation and square-integrable limits justify the score identity.

Before the first event, survival to age \(t\) has probability \(S_\pi^\varepsilon(t)\); this gives the first term of (F.1).

An event ending at state \(i\) has stationary occurrence rate

\[
\varepsilon\sum_j\pi_jB_{ji}=\varepsilon c_i.
\]

It resets the physical state exactly to \(i\). By the strong Markov property, its following interval survives for \(t\) units with probability \(S_i^\varepsilon(t)\). Summing the expected contribution over all event starts \(u\in(0,T]\) gives

\[
\varepsilon^2\sum_i c_i
\int_0^T\int_0^{T-u}
S_i^\varepsilon(t)f_i^\varepsilon(t)\,dt\,du.
\]

Tonelli's theorem on this triangular integration region gives the second term in (F.1). Each interval contributes only up to its next event, so intervals are neither overlapped nor assumed independent. Stationarity supplies the constant rate of event starts. \(\square\)

## 6.3. Information rate and occupation normalization

The killed chain is transient. A uniformly positive finite physical chain repeatedly reaches a positive-\(B\) edge and is eventually detected. More quantitatively, the last-unit filter bound gives
\(\rho_{i,j}^\varepsilon(t)\ge a>0\) for \(t\ge1\), uniformly in \(i,j,\theta\) and sufficiently small \(\varepsilon\). Its detection hazard is therefore at least
\(\varepsilon a\sum_jd_j\), implying \(\mathbb E_i\tau\le C/\varepsilon\).

An exact normalization is also available:

\[
\varepsilon\sum_i c_i
\int_0^\infty S_i^\varepsilon(t)\,dt=1.
\tag{F.3}
\]

Indeed
\[
\pi H_{\theta,\varepsilon}=-\varepsilon\pi B=-\varepsilon c,
\qquad
\int_0^\infty e^{H_{\theta,\varepsilon}t}\,dt
=-H_{\theta,\varepsilon}^{-1}.
\]

Multiplying \(\pi=-\varepsilon cH_{\theta,\varepsilon}^{-1}\) by \(\mathbf1\) proves (F.3).

**Corollary F2.** The long-time information rate exists and equals

\[
\mathcal I_\varepsilon(\theta)
:=\lim_{T\to\infty}\frac{\mathcal I_{T,\varepsilon}(\theta)}T
=\varepsilon^2\sum_i c_i
\int_0^\infty S_i^\varepsilon(t)f_i^\varepsilon(t)\,dt.
\tag{F.4}
\]

**Proof.** The first integral of (F.1) is finite for fixed \(\varepsilon\) and vanishes after division by \(T\). In the second term, the factor
\((1-t/T)_+\) converges to one. The nonnegative integrand is integrable by the estimates below, so dominated or monotone convergence applies. \(\square\)

This is the information rate of the full observed record, not only of selected finite-frequency summaries.

## 6.4. The low-efficiency limit

Put \(P_\theta(t)=e^{Q_\theta t}\). The matched-intensity filter estimates provide constants \(A,\gamma,a,a_\pi>0\), uniform over the compact family and sufficiently small \(\varepsilon\), such that

\[
\begin{aligned}
\|\dot\rho_i^\varepsilon(t)\|_1
&\le A\bigl(te^{-\gamma t}+\varepsilon\min\{t,1\}\bigr),\\
\rho_{i,j}^\varepsilon(t)&\ge a\min\{t,1\},\\
\|\dot\rho_\pi^\varepsilon(t)\|_1
&\le A\varepsilon\min\{t,1\},\\
\rho_{\pi,j}^\varepsilon(t)&\ge a_\pi.
\end{aligned}
\]

Consequently

\[
f_i^\varepsilon(t)
\le Kg(t)+K\varepsilon^2\min\{t,1\},
\qquad
g(t)=\frac{t^2e^{-2\gamma t}}{\min\{t,1\}},
\tag{F.5}
\]

and

\[
f_\pi^\varepsilon(t)
\le K\varepsilon^2\min\{t,1\}^2.
\tag{F.6}
\]

The function \(g\) is integrable: it is \(O(t)\) near zero and decays exponentially at infinity. After multiplication by survival and summation over reset states, (F.3) bounds the remainder in (F.5) by

\[
K\varepsilon^2\sum_i c_i\int_0^\infty S_i^\varepsilon(t)\,dt
=K\varepsilon.
\tag{F.7}
\]

For fixed \(t>0\), differentiation of finite-dimensional matrix exponentials gives

\[
S_i^\varepsilon(t)\longrightarrow1,\qquad
\rho_i^\varepsilon(t)\longrightarrow e_iP_\theta(t),\qquad
\dot\rho_i^\varepsilon(t)\longrightarrow e_i\dot P_\theta(t).
\]

The last convergence includes the differentiated survival denominator. At \(\varepsilon=0\) it is identically one and its \(\theta\) derivative is zero, since \(Q_\theta\) is conservative. Thus the integrand converges to

\[
f_i^0(t)=
\sum_{j:d_j>0}d_j
\frac{\dot P_\theta(t)_{ij}^{\,2}}{P_\theta(t)_{ij}}.
\]

For \(R\ge1\), equations (F.5)–(F.7) give the uniform tail estimate

\[
\sum_i c_i\int_R^\infty
S_i^\varepsilon(t)f_i^\varepsilon(t)\,dt
\le K\int_R^\infty g(t)\,dt+K\varepsilon.
\tag{F.8}
\]

On \((0,R]\), (F.5) is an integrable uniform bound. Apply dominated convergence there, then let \(R\to\infty\) in (F.8).

**Theorem F3.** The normalized information rate satisfies

\[
\lim_{\varepsilon\downarrow0}
\frac{\mathcal I_\varepsilon(\theta)}{\varepsilon^2}
=
\sum_{i,j}c_i d_j
\int_0^\infty
\frac{\bigl(\partial_\theta P_\theta(t)_{ij}\bigr)^2}
{P_\theta(t)_{ij}}\,dt
=:\mathcal J_B(\theta).
\tag{F.9}
\]

Terms with zero weight are omitted. Convergence is uniform on compact parameter intervals satisfying the stated common-stationary-law and positivity hypotheses. The coefficient is finite but can be zero; the formula by itself does not establish identifiability.

The same limit also holds jointly as \(\varepsilon\downarrow0\) and \(T\to\infty\):

\[
\frac{\mathcal I_{T,\varepsilon}(\theta)}{T\varepsilon^2}
\longrightarrow\mathcal J_B(\theta).
\tag{F.10}
\]

There is no additional condition on \(T\varepsilon\). For the post-event term, use (F.8) and the convergence of \((1-t/T)_+\) on each fixed finite interval. By (F.6) and \(\mathbb E_\pi\tau\le C/\varepsilon\), the initial term of (F.1), after division by \(T\varepsilon^2\), is at most \(C/T\). This proves (F.10). It is a statement about expected Fisher information, including sparse regimes in which the unnormalized total information tends to zero; it is not a normal approximation.

## 6.5. A degree-profile consequence

Suppose \(\pi\) is uniform and the fixed detected-rate matrix \(B\) is symmetric. Then \(c_i=d_i/n\), and

\[
\mathcal J_B(\theta)
=\frac1n\sum_{i,j}d_i d_jK_{\theta,ij},
\qquad
K_{\theta,ij}
=\int_0^\infty
\frac{\dot P_\theta(t)_{ij}^{\,2}}{P_\theta(t)_{ij}}\,dt.
\tag{F.11}
\]

For the same fixed physical one-parameter family \(Q_\theta\), two symmetric matrices \(B,B'\) with the same row-sum vector \(d\) therefore have the same leading \(\varepsilon^2\) information coefficient. Their finite-\(\varepsilon\) information, higher-order terms, and larger nuisance-parameter inference problems need not agree.

The vector \(d\) is a weighted detected-rate degree profile. Symmetry of \(B\) is not symmetry of detection probabilities: the latter equal
\(\varepsilon B_{ij}/q_{\theta,ij}\) and generally differ in opposite directions for a nonreversible \(Q_\theta\). Thus (F.11) describes a different family from the forest theorem for unknown but direction-symmetric detection efficiencies. It does not make topology irrelevant to thermodynamic testing, identifiability, or minimax risk in a larger class.

If \(B\) has bidirectional support covering all but at most one state and \(C\ne0\), then \(\mathcal J_B(\theta)>0\). Otherwise, nonnegativity and analyticity would force
\(\dot P_\theta(t)_{ij}=0\) for all \(t>0\) and all \(i,j\in O\). The derivatives of both positive-frequency \(O\)-by-\(O\) resolvent blocks would vanish. The normalized inverse at \(\varepsilon=0\) in Lemma U1 is a smooth left inverse for \(Q\) and the relative profile \(b_{ij}=B_{ij}/q_{\theta,ij}\). Differentiating that identity would force \(C=0\), a contradiction. With more blind states, observationally invisible directions can have zero coefficient while (F.1)–(F.10) remain valid.

## 6.6. Agreement with the three-state calculation

For the three-state circulant family at \(\theta=0\), with \(B_{ij}=1/2\) for \(i\ne j\), one has \(d_i=1\) and \(c_i=1/3\). A transition row and its derivative are

\[
\left(
\frac{1+2e^{-3t}}3,\,
\frac{1-e^{-3t}}3,\,
\frac{1-e^{-3t}}3
\right),
\qquad
\left(0,te^{-3t},-te^{-3t}\right).
\]

Therefore

\[
\mathcal J_B(0)
=\int_0^\infty
\frac{6t^2e^{-6t}}{1-e^{-3t}}\,dt
=\frac49\bigl(\zeta(3)-1\bigr),
\]

as in the separate explicit full-record calculation.

## 6.7. A uniform base and a circulation tangent

More generally, let
\[
Q_0=r(\mathbf1\mathbf1^{\mathsf T}-nI),\qquad r>0,
\]

and assume
\[
C\mathbf1=0,\qquad
\mathbf1^{\mathsf T}C=0,\qquad
C_{ii}=0.
\]

This includes a skew circulation tangent. The uniform projector
\(\Pi=\mathbf1\mathbf1^{\mathsf T}/n\) satisfies \(\Pi C=C\Pi=0\), giving

\[
\dot P_0(t)=te^{-nrt}C,
\qquad
P_0(t)_{ij}=\frac{1-e^{-nrt}}n\quad(i\ne j).
\]

For symmetric fixed \(B\), (F.11) becomes

\[
\mathcal J_B(0)
=\frac{2\bigl(\zeta(3)-1\bigr)}{n^3r^3}
\sum_{i\ne j}d_i d_jC_{ij}^2.
\tag{F.12}
\]

Indeed the off-diagonal kernel integral is

\[
n\int_0^\infty
\frac{t^2e^{-2nrt}}{1-e^{-nrt}}\,dt
=\frac{2n}{(nr)^3}\sum_{m=2}^\infty m^{-3}.
\]

Monotone convergence justifies termwise integration of the nonnegative geometric series. Diagonal contributions vanish because \(C_{ii}=0\). Equation (F.12) is an exact coefficient for this specified one-parameter experiment.

These results assert neither local asymptotic normality nor estimator efficiency, semiparametric efficient information, or a universal minimax constant. The fixed common stationary initial law and the fixed matrix \(B\) are substantive assumptions. Fixed efficiencies generally produce a \(\theta\)-dependent \(B\) and a different score; an externally revealed nonstationary initial state can add another boundary contribution. The kinetic floor and mixing bounds stay fixed as \(\varepsilon\) vanishes. Equal leading coefficients do not establish equivalence of the full statistical experiments.

# 7. An exact three-state benchmark

## 7.1. Model and normalization

Let the physical states be the residues modulo three. For \(|\theta|\le1/4\), define
\[
q_{i,i+1}=1+\theta,\qquad
q_{i,i-1}=1-\theta,\qquad q_{ii}=-2.
\]
The stationary distribution is \(\pi=(1,1,1)/3\). Instrument all three undirected pairs, with directional detection probabilities
\[
\eta_{ij}(\theta,\varepsilon)
=\frac{\varepsilon}{2q_{ij}(\theta)},
\qquad 0<\varepsilon\le\frac12.
\]
The detected transition-rate matrix is independent of \(\theta\):
\[
A_{ij}=\frac\varepsilon2\quad(i\ne j),\qquad A_{ii}=0.
\]
All physical rates lie in \([3/4,5/4]\), physical exit rates equal two, and stationary masses equal \(1/3\). Detection probabilities lie in \([2\varepsilon/5,2\varepsilon/3]\) and are strictly less than one. Thus the kinetic family remains in a fixed positive compact class while detection becomes rare. Every physical state is an endpoint of a detector.

All six stationary directed mark intensities equal \(\varepsilon/6\). The complete unmarked detection clock is also identical across the family: it is a homogeneous Poisson process of rate \(\varepsilon\), because the total detection hazard is constant in every state.

Define
\[
L_{\theta,\varepsilon}=Q_\theta-A+\varepsilon I,
\qquad H_{\theta,\varepsilon}=L_{\theta,\varepsilon}-\varepsilon I.
\]
The matrix \(L_{\theta,\varepsilon}\) is a conservative circulant generator with zero column sums, so its semigroup is doubly stochastic. Its clockwise and anticlockwise rates are \(1+\theta-\varepsilon/2\) and \(1-\theta-\varepsilon/2\), respectively, and its exit rate is \(2-\varepsilon\). Set
\[
a:=3(1-\varepsilon/2),\qquad b:=\sqrt3\,\theta.
\]
The row of \(e^{L_{\theta,\varepsilon}t}\) starting at zero is
\[
p_{\theta,j}^{\varepsilon}(t)
=\frac13+\frac23e^{-at}\cos(bt-2\pi j/3),
\qquad j\in\{0,1,2\}.
\tag{B.1}
\]
The orientation agrees with the generator, since
\[
\left.\frac{d}{dt}p_{\theta,1}^{\varepsilon}(t)\right|_{t=0}
=1+\theta-\varepsilon/2,
\qquad
\left.\frac{d}{dt}p_{\theta,2}^{\varepsilon}(t)\right|_{t=0}
=1-\theta-\varepsilon/2.
\]

## 7.2. Exact finite-window likelihood and relative entropy

Let \(P_\theta^{T,\varepsilon}\) be the law of the entire endpoint-labelled detection record on \([0,T]\). The physical initial state is drawn from the uniform stationary law and is not revealed separately. The record includes absence of detections, the first waiting time, all endpoint labels and timestamps, and the final censored interval.

**Proposition B.1 (Exact record likelihood).** For exactly \(N\ge1\) events at times \(0< t_1<\cdots< t_N< T\), with valid directed marks \((s_\ell,d_\ell)\), the density is
\[
e^{-\varepsilon T}\varepsilon^N\frac16
\prod_{\ell=2}^N
\left[
\frac12p_{\theta,\,s_\ell-d_{\ell-1}\bmod3}^{\varepsilon}
(t_\ell-t_{\ell-1})
\right].
\tag{B.2}
\]
The empty-record probability is \(e^{-\varepsilon T}\).

**Proof.** Insert
\[
e^{H_{\theta,\varepsilon}t}
=e^{-\varepsilon t}e^{L_{\theta,\varepsilon}t}
\]
and the elementary event matrices into the marked-path density. The initial uniform row is invariant under \(e^{L_{\theta,\varepsilon}t}\). Every detected direction has rate \(\varepsilon/2\), and the final survival is \(e^{-\varepsilon(T-t_N)}\). Between detections, the row transition from the preceding detected destination to the next detected source gives the corresponding factor in (B.2). This also proves the empty-record formula.

There is consequently no parameter-dependent first-event or censored-tail likelihood term. Conditional on the timestamps, the variables
\[
Z_\ell:=s_\ell-d_{\ell-1}\bmod3,\qquad \ell\ge2,
\]
are independent, with categorical distributions
\(p_\theta^\varepsilon(t_\ell-t_{\ell-1})\). The first mark and every detected jump direction are ancillary. Independence follows by successively summing the factorized density (B.2), using the circulant translation to express \(Z_\ell\).

Define
\[
d_{\theta,\phi}^{\varepsilon}(t)
:=\mathsf D\!\left(p_\theta^{\varepsilon}(t)
\middle\Vert p_\phi^{\varepsilon}(t)\right).
\]
Then, for every \(T\ge0\),
\[
\mathsf D\!\left(P_\theta^{T,\varepsilon}
\middle\Vert P_\phi^{T,\varepsilon}\right)
=\varepsilon^2\int_0^T(T-t)e^{-\varepsilon t}
d_{\theta,\phi}^{\varepsilon}(t)\,dt.
\tag{B.3}
\]
Indeed, the log likelihood ratio from (B.2) is the sum of the conditional log ratios for consecutive events. At a gap of length \(t\), its expected contribution is \(d_{\theta,\phi}^{\varepsilon}(t)\), independent of the previous destination. The intensity of consecutive ordered Poisson event pairs at \((u,u+t)\) is
\[
\varepsilon^2e^{-\varepsilon t}\,du\,dt:
\]
there must be an event at each endpoint and none between them. Integrating \(u\) over \([0,T-t]\) proves (B.3). The calculation uses the actual complete record and adds no unobserved physical jumps. \(\square\)

## 7.3. A uniform full-record divergence bound

For every \(t>0\), \(|\phi|\le1/4\), and \(0<\varepsilon\le1/2\),
\[
\min_jp_{\phi,j}^{\varepsilon}(t)
\ge\frac13(1-e^{-3t/2}).
\tag{B.4}
\]
Both off-diagonal rates of \(L_{\phi,\varepsilon}\) are at least \(1/2\). Hence
\[
L_{\phi,\varepsilon}=\frac12(J-3I)+R,
\]
where \(J\) is the all-ones matrix and \(R\) is a circulant conservative generator with zero column sums. The uniform projector \(\Pi:=J/3\) commutes with \(R\), and
\[
e^{L_{\phi,\varepsilon}t}
=(1-e^{-3t/2})\Pi+e^{-3t/2}e^{Rt}.
\]
This is entrywise at least its first term, proving (B.4).

Fourier orthogonality in (B.1) gives
\[
\begin{aligned}
\sum_j\left(p_{\theta,j}^{\varepsilon}(t)
-p_{\phi,j}^{\varepsilon}(t)\right)^2
&=\frac43e^{-2at}
\left[1-\cos\!\left(\sqrt3(\theta-\phi)t\right)\right]\\
&\le2(\theta-\phi)^2t^2e^{-2at}.
\end{aligned}
\tag{B.5}
\]
Relative entropy is bounded by chi-square divergence. Equations (B.4)--(B.5) therefore imply
\[
d_{\theta,\phi}^{\varepsilon}(t)
\le\frac{6(\theta-\phi)^2t^2e^{-2at}}
         {1-e^{-3t/2}}.
\tag{B.6}
\]
The right-hand side is \(O((\theta-\phi)^2t)\) near zero and decays exponentially at infinity. Since \(a\ge9/4\), Tonelli's theorem and
\(\int_0^\infty t^2e^{-ct}\,dt=2/c^3\) give
\[
\begin{aligned}
\int_0^\infty d_{\theta,\phi}^{\varepsilon}(t)\,dt
&\le\frac{32}{9}(\theta-\phi)^2
\sum_{m=3}^{\infty}m^{-3}\\
&\le\frac{32}{9}(\theta-\phi)^2
\left(\frac1{27}+\int_3^\infty x^{-3}\,dx\right)\\
&=\frac{80}{243}(\theta-\phi)^2.
\end{aligned}
\]

**Proposition B.2 (Uniform divergence bound).** For every allowed parameter pair and every \(T\ge0\),
\[
\boxed{
\mathsf D\!\left(P_\theta^{T,\varepsilon}
\middle\Vert P_\phi^{T,\varepsilon}\right)
\le\frac{80}{243}T\varepsilon^2(\theta-\phi)^2
\le\frac13T\varepsilon^2(\theta-\phi)^2.
}
\tag{B.7}
\]
This follows from (B.3) and \((T-t)e^{-\varepsilon t}\le T\). The numerical constants satisfy \(80/243<1/3\); non-strict inequalities in (B.7) include \(T=0\) and \(\theta=\phi\).

The unobserved stationary initialization is material. If the initial physical state is revealed separately, the first waiting interval can contribute a boundary term of order \(\varepsilon\). Equation (B.7) is not asserted unchanged for that experiment.

## 7.4. Exact information at equilibrium

At \(\theta=0\), let \(r=e^{-at}\). The conditional row and its parameter derivative are
\[
p_0^\varepsilon(t)
=\left(\frac{1+2r}{3},\frac{1-r}{3},\frac{1-r}{3}\right),
\qquad
\left.\partial_\theta p_\theta^\varepsilon(t)\right|_{\theta=0}
=(0,tr,-tr).
\]
Thus its conditional Fisher information, for \(t>0\), is
\[
I_\varepsilon(t;0)
=\frac{6t^2e^{-2at}}{1-e^{-at}},
\tag{B.8}
\]
with continuous value zero at \(t=0\).

**Proposition B.3 (Full-window Fisher information).** At equilibrium,
\[
\mathcal I_{T,\varepsilon}(0)
=\varepsilon^2\int_0^T(T-t)e^{-\varepsilon t}
\frac{6t^2e^{-2at}}{1-e^{-at}}\,dt.
\tag{B.9}
\]
Scores from distinct intervals have zero conditional cross moments by (B.2). Alternatively, (B.9) follows by differentiating (B.3) twice at equality; (B.6) supplies domination. For each fixed \(\varepsilon\),
\[
\lim_{T\to\infty}\frac{\mathcal I_{T,\varepsilon}(0)}{T}
=12\varepsilon^2\sum_{m=2}^{\infty}(\varepsilon+ma)^{-3}.
\tag{B.10}
\]
Consequently
\[
\boxed{
\lim_{\varepsilon\downarrow0}\lim_{T\to\infty}
\frac{\mathcal I_{T,\varepsilon}(0)}{T\varepsilon^2}
=\frac49\bigl(\zeta(3)-1\bigr)>0.
}
\tag{B.11}
\]
The same limit holds jointly as \(\varepsilon\downarrow0\) and \(T\to\infty\), without a condition on \(T\varepsilon\). Uniform exponential integrability controls the integrand, and the boundary factor is \((1-t/T)_+\).

This information calculation does not by itself establish local asymptotic normality, estimator efficiency, or a minimax upper bound. The latter is proved directly below.

## 7.5. Dissipation and necessary observation time

The state-level entropy production is
\[
\sigma_\theta
=2\theta\log\frac{1+\theta}{1-\theta}
=4\theta\operatorname{artanh}\theta.
\]
For \(|\theta|\le1/4\),
\[
4\theta^2\le\sigma_\theta\le\frac{64}{15}\theta^2.
\tag{B.12}
\]
Thus \(\theta=0\) is reversible and every nonzero \(\theta\) is irreversible, although all single-mark intensities and the entire unmarked detection law agree.

For \(0< s\le1/4\), choose \(\theta=\sqrt{s}/2\). Then
\(s\le\sigma_\theta\le16s/15\), and (B.7) gives
\[
\mathsf D(P_\theta^{T,\varepsilon}\Vert P_0^{T,\varepsilon})
\le\frac{T\varepsilon^2s}{12}.
\]
If a test has both error probabilities at most \(1/4\), the total variation distance between these two laws must be at least \(1/2\). Pinsker's inequality then forces relative entropy to be at least \(1/2\). Therefore
\[
T\ge\frac6{\varepsilon^2s}.
\tag{B.13}
\]
This is a lower bound for testing reversibility against entropy production at least \(s\), using the entire record in the fixed compact kinetic family. It remains valid if \(\varepsilon\), the complete detected-rate matrix \(A\), the physical exit rates, and the stationary distribution are supplied to the statistician. The initial physical state is still unobserved. The original model's unknown directional efficiencies permit precisely this family.

For parameter estimation with \(T>0\), take the two parameters zero and
\[
h:=\min\left\{\frac14,\frac1{2\varepsilon\sqrt{T}}\right\}.
\]
Their relative entropy is at most \(1/12\). The nearest-parameter test induced by an estimator has a sum of error probabilities at least one minus the total variation distance. Hence every estimator satisfies
\[
\sup_{|\theta|\le1/4}
\mathbb E_\theta(\widehat\theta-\theta)^2
\ge\frac{h^2}{8}\left(1-\frac1{\sqrt{24}}\right)
\ge\frac1{256}\min\left\{1,\frac1{T\varepsilon^2}\right\}.
\tag{B.14}
\]
The constant is conservative. Since
\[
\|Q_\theta-Q_\phi\|_F^2=6(\theta-\phi)^2,
\]
orthogonal projection onto this affine generator family gives the corresponding generator-recovery lower bound.

## 7.6. A matching estimator and test

The estimator in this subsection is for the preceding parametric family. The scale \(\varepsilon\) is supplied to the statistician, and \(\theta\in[-1/4,1/4]\) is the only unknown generator parameter. This is a smaller class than the general unknown-generator model.

Partition \([0,T]\) into \(K:=\lfloor T/2\rfloor\) full blocks of length two. Retain a block when it contains exactly one detection in its first half-unit, exactly one detection between relative times one and one-and-a-half, and no other detection. These indicators are independent, with common probability
\[
p_\varepsilon=\frac{\varepsilon^2}{4}e^{-2\varepsilon}
\ge\frac{\varepsilon^2}{4e}.
\]
In a retained block, the observed gap \(t\) lies in \([1/2,3/2]\). Set \(Y=1\) when the second source is the clockwise neighbor of the first destination, \(Y=-1\) for the anticlockwise neighbor, and \(Y=0\) when they coincide. Conditional on the clock,
\[
\mathbb E_\theta[Y\mid t]
=g_\theta(t)
:=\frac2{\sqrt3}e^{-at}\sin(\sqrt3\theta t).
\]
By (B.2), all retained observations are conditionally independent, including those from adjacent retained blocks. Throughout the parameter and gap ranges,
\[
\partial_\theta g_\theta(t)
=2t e^{-at}\cos(\sqrt3\theta t)
\ge m_0:=e^{-9/2}\cos(3\sqrt3/8)>0.
\tag{B.15}
\]

If \(M\ge1\) blocks are retained, define \(\widehat\theta\) by applying the inverse of the increasing map
\[
\theta\longmapsto\frac1M\sum_{\ell=1}^M g_\theta(t_\ell)
\]
to \(M^{-1}\sum_{\ell=1}^M Y_\ell\), with clipping to the endpoint values of \([-1/4,1/4]\) when necessary. If \(M=0\), set \(\widehat\theta=0\). The mean-value theorem and clipping give
\[
|\widehat\theta-\theta|
\le m_0^{-1}
\left|\frac1M\sum_{\ell=1}^M
\bigl(Y_\ell-g_\theta(t_\ell)\bigr)\right|
\qquad(M\ge1).
\]
The conditional mean-square risk is at most \(m_0^{-2}/M\). Since
\(M\sim\operatorname{Binomial}(K,p_\varepsilon)\),
\[
\mathbb E\frac1{M+1}
=\frac{1-(1-p_\varepsilon)^{K+1}}{(K+1)p_\varepsilon}.
\]
Moreover, \(1/M\le2/(M+1)\) on \(M\ge1\), and
\(\mathbb P(M=0)\le((K+1)p_\varepsilon)^{-1}\). Thus, for \(T>0\),
\[
\begin{aligned}
\sup_\theta\mathbb E_\theta(\widehat\theta-\theta)^2
&\le\frac{2m_0^{-2}+1/16}{(K+1)p_\varepsilon}\\
&\le\frac{8e(2m_0^{-2}+1/16)}{T\varepsilon^2}.
\end{aligned}
\]

**Theorem B.4 (Matched recovery and detection orders).** In this three-state family,
\[
\inf_{\widehat\theta}\sup_{|\theta|\le1/4}
\mathbb E_\theta(\widehat\theta-\theta)^2
\asymp\min\left\{1,\frac1{T\varepsilon^2}\right\},
\qquad T>0.
\tag{B.16}
\]
This follows from the preceding bound, the bounded range of the clipped estimator, and (B.14). The constants are absolute and are not optimized. The retained-block construction establishes attainability rather than practical efficiency.

To test dissipation, threshold \(|\widehat\theta|\). If \(\sigma_\theta\ge s\), (B.12) implies
\[
|\theta|\ge\sqrt{15s/64}.
\]
Use half this lower bound as the threshold. The mean-square bound and Markov's inequality make both error probabilities at most \(1/4\) whenever \(T\ge C/(\varepsilon^2s)\). Together with (B.13), this yields
\[
T_{\mathrm{test}}(\varepsilon,s)
\asymp\frac1{\varepsilon^2s},
\qquad 0<\varepsilon\le\frac12,
\quad 0< s\le\frac14.
\tag{B.17}
\]
Here \(T_{\mathrm{test}}\) denotes the minimum observation time for a test whose null error and worst-case alternative error are both at most \(1/4\).

These benchmark statements do not assert a result for arbitrary detector topologies, arbitrary unknown generators, unknown \(\varepsilon\), optimal leading constants, or separately observed initial physical states.

# 8. Scope, consequences, and remaining questions

The efficiency exponent is an operational distinction. With all other class constants fixed, reducing the detection scale by a factor of ten multiplies the worst-case observation time by a factor of one hundred in the unknown-directional or hidden-cycle regime, and by a factor of ten in the direction-symmetric forest regime. This follows from the proved asymptotic orders; it is not a calibrated prediction of absolute laboratory hours. The constants can depend substantially on the number of states, the selected graph, mixing margins, and the frequencies used by the estimator.

The recovery upper bound includes an unknown relative directional profile. The fixed-detected-rate lower family is a legal subfamily of that nuisance-parameter problem. Its detection probabilities change with the physical parameter, which is precisely why a first-order intensity signal can be hidden. By contrast, the calibrated hidden-cycle construction changes only unmonitored physical rates and leaves the instrumented efficiencies fixed. These are two different mechanisms leading to the same quadratic observation cost.

The graph classification requires the complete positive physical graph specified in the model. It does not classify an arbitrary externally known sparse physical graph, a model with two or more blind states, or a model in which the kinetic floor degenerates together with detection efficiency. The zero- and one-blind-state reconstruction results, the multi-blind-state counterexamples, the division-free reversibility certificate, and the reverse-rate-floor obstruction are retained below. None is discarded to obtain a simpler new theorem.

The present statistical guarantees use exact event labels and times, independent memoryless detection, a known number of physical states, and a known common rarity scale with bounded but potentially unknown multipliers. They do not cover false detections, dead time, merged states, timestamp bins, or adaptive experimental redesign. The minimum-distance estimator proves an observation-budget upper bound, without a polynomial-time computational guarantee. An implementation-oriented estimator, a dimension-dependent minimax theory, simultaneous loss of kinetic and detection margins, and local asymptotic normality remain separate problems.

The complete-record Fisher identities specify expected information in a fixed one-parameter family; they are not a substitute for the two-point minimax proof. Equal leading coefficients for two degree profiles do not prove equivalence of their finite-efficiency experiments, or equality of efficient information when unknown nuisance directions are added. The equilibrium entropy-risk improvement is a proved upper bound and is not labelled a pointwise minimax equality.

The numerical and exact-arithmetic companion programs test finite instances, not universal probability statements. They check the normalized inverse through its zero-efficiency algebraic extension, the exact three-state transition kernel and information constant, and independently selected irregular graphs and full-window filter calculations. The arguments above establish the continuum and finite-record statements.

# References for the new results

The numerical reference labels in Appendix A retain their original meanings. Labels N1--N6 refer to this part of the manuscript.

- **[N1]** Alexander M. Maier, Benjamin Häsler, and Udo Seifert. *Compensating Random Transition-Detection Blackouts in Markov Networks*. Physical Review Letters **136**, 247101 (2026). [doi:10.1103/p8yf-12yz](https://doi.org/10.1103/p8yf-12yz). Publisher full text was available; the transition-thinning model, Eqs. (2)--(9), and the concluding finite-statistics discussion were inspected.
- **[N2]** Jann van der Meer, Benjamin Ertel, and Udo Seifert. *Thermodynamic Inference in Partially Accessible Markov Networks: A Unifying Perspective from Transition-Based Waiting Time Distributions*. Physical Review X **12**, 031025 (2022). [doi:10.1103/PhysRevX.12.031025](https://doi.org/10.1103/PhysRevX.12.031025). The hidden-cycle/forest discussion in Section V and Appendix D supplies direct conceptual precedent.
- **[N3]** Alexander Holm Kiilerich and Klaus Mølmer. *Estimation of atomic interaction parameters by photon counting*. Physical Review A **89**, 052110 (2014). [doi:10.1103/PhysRevA.89.052110](https://doi.org/10.1103/PhysRevA.89.052110). The author version [arXiv:1403.1192](https://arxiv.org/abs/1403.1192), Sections IV B--C, was inspected for low-efficiency information; its quantum photon model differs from the present classical jump-endpoint experiment.
- **[N4]** Todd R. Gingrich, Oleg A. Igoshin, Anatoly B. Kolomeisky, and Dmitrii E. Makarov. *Thermodynamic inference from noisy single-molecule time series*. The Journal of Chemical Physics **165**, 124124 (2026). [doi:10.1063/5.0354355](https://doi.org/10.1063/5.0354355). The author-hosted accepted manuscript was inspected, particularly Section IV and Eqs. (34)--(35), (44)--(48); both Poisson photon sampling and regularly spaced measurements are treated there.
- **[N5]** David A. Freedman. *On Tail Probabilities for Martingales*. The Annals of Probability **3**(1), 100--118 (1975). [doi:10.1214/aop/1176996452](https://doi.org/10.1214/aop/1176996452). Classical bounded-increment martingale concentration is background for the exponential-supermartingale calculation used here.
- **[N6]** Stéphane Boucheron, Gábor Lugosi, and Pascal Massart. *Concentration Inequalities: A Nonasymptotic Theory of Independence*. Oxford University Press (2013). [doi:10.1093/acprof:oso/9780199535255.001.0001](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001). Bernstein and Hoeffding bounds are used as standard probability inequalities, not as new results. Publisher metadata were verified; a new complete read of this monograph is not claimed.

# Appendix A. Retained identification and finite-record theory

This appendix retains the previous complete mathematical treatment, including its assumptions, proofs, negative examples, and reference list. Its internal section and equation labels are local to the appendix. Statements referring to the previous contribution boundary describe that treatment; Sections 1--8 above give the new rarity-dependent results and their present limitations. The original text is also supplied separately for exact comparison. The appendix's symbol \(\epsilon\) in concentration radii is local and is not the detection scale \(\varepsilon\) used in the new results.

## Abstract

We study finite, time-homogeneous reaction-state Markov networks observed through independently thinned, direction-labelled transitions. The number of physical states is known and all off-diagonal physical rates are positive. When every state is incident to a detected pair, a single positive Laplace frequency determines all transition rates and unknown detection efficiencies. When exactly one state is not incident to any detector, two distinct positive frequencies suffice. We give explicit reconstruction formulas and a single-frequency nonuniqueness family for the precisely specified compressed statistic. With two or more blind states, positive hidden-state similarity families preserve the full stationary marked history. Thus covering all but at most one state is necessary and sufficient for universal identification; on a complete set of instrumentable pairs the minimum is floor(n/2) bidirectional detectors. An explicit minimal four-state family has one fixed observed law, bounded exit rates, nonvanishing stationary masses, fixed spectrum, and entropy production ranging from zero to arbitrarily large values. We also provide a protocol using one natural marked trajectory, finite-sample concentration, uniformly stable inversion on positive compact parameter classes, and matching inverse-time mean-square risk order. A secondary result expresses detailed balance by division-free polynomials in a single-frequency observable matrix, yielding an anytime non-equilibrium certificate and an exact rational design example. A separate three-state, fully endpoint-covered family has infinite finite-time uniform dissipation risk without a positive reverse-rate floor, even under complete physical observation. The claims concern state-level dissipation; unresolved parallel reaction channels, unknown state counts, sparse known topologies, detector memory and time discretization remain outside the theorem.

## 0. Scientific context and attribution

Random missed transitions can corrupt both a current's direction and thermodynamic estimates. Maier, Haesler and Seifert [1] identify detectable-edge rates and unknown directional detection efficiencies from short-time waiting-density limits; their full-generator result assumes every link is detectable. They explicitly identify finite-statistics uncertainty as a remaining issue. Our question concerns sparse endpoint-resolving detectors and a fixed finite collection of bounded Laplace observables.

Resolvent estimation and random state-dependent observation are classical [2,3]. Hidden-state similarity and the failure of full visible statistics to determine dissipation are also established [4,5]. We use these methods with attribution. The proposed incremental content is the explicit two-positive-frequency inverse with one genuinely unmarked state and unknown efficiencies, its same-model endpoint-coverage boundary, and the operational statistical consequences. Neither a new general theory of hidden-Markov identification nor invention of resolvent inversion is claimed.

The observation is richer than an unlabelled photon-count stream: every recorded transition identifies both endpoints. It is weaker than a continuously observed state trajectory: undetected transitions are entirely absent. The known state count is a prior physical specification. A finite conformation network with one molecule switching between labelled chemical states realizes this mathematical model; interpreting state-level entropy as total chemical dissipation additionally requires resolved reaction channels or a justified thermodynamic coarse graining.

Gu [8] reconstructs boundary dynamics from complete waiting-time kernels under source--target closure. That work assumes every occurrence of a selected transition is detected. Equations (3), (4) and (9) use zero-time densities, their derivatives, and the full kernel; a strongly connected detector graph is not required. It also explicitly obtains exact entropy production with one hidden state. Since its reconstructed boundary path is then the full physical path, full-generator identification in that setting follows as well; this last statement is our inference from its path-law construction, rather than a quotation of a separately stated theorem. Thus sparse endpoint coverage, disconnected detectors, and the physical identifiability of one hidden state are not claimed here as first discoveries.

The remaining candidate increment is narrower: explicit recovery using only one or two fixed positive Laplace frequencies, jointly with unknown detection efficiencies, plus finite-record guarantees for these bounded observables. The short-time boundary algebra in [8] is close enough that merely adding independent thinning is not treated as a decisive conceptual advance. Our polynomial certificate combines a determinant identity with the classical cycle criterion for reversibility; our risk obstruction uses classical coupling and two-point testing. Both additions are stated as concrete consequences for this observation model, without a general priority claim. Finite-statistics effects for other estimators [6] and first-passage confidence bounds [10] are prior work.

## Part I. Exact identification and its boundary

### 1. Model and exactly specified observations

Let the known physical state set be `V={1,...,n}`, `n>=2`. Use row-vector probabilities and a continuous-time generator `Q`, with `q_ij>0` for every `i!=j`, and `Q 1=0`. Strict positivity is a substantive assumption: this draft does not claim the same universal classification on an externally specified sparse graph. The physical state count is known, rather than estimated from the records.

An undirected sensor set `E` selects some physical state pairs. For every selected pair both directed transitions are distinguishably labelled; each occurrence of `i -> j` is detected independently with a fixed unknown probability `eta_ij in (0,1]`. Detection probabilities may differ by direction. Unselected transitions have detection probability zero. Each mark identifies both its physical source and destination. False marks, detector memory, timestamp errors, lumped labels and time-dependent rates are outside the model.

Write `O` for the union of sensor endpoints, `m=|O|`, and call the remaining states blind. A nonempty undirected sensor set has `m>=2`. Define

\[
a_{ij}=\eta_{ij}q_{ij}\quad((i,j)\in\vec E),\qquad
A_{ij}=a_{ij}\mathbf1_{(i,j)\in\vec E},\qquad A_{ii}=0,
\]

\[
H=Q-A,\qquad d_i=\sum_jA_{ij}\quad(i\in O),\qquad D=\operatorname{diag}(d_i:i\in O).
\]

Thus `H` is the generator killed when a detected event occurs; `H 1=-A 1`. Every `d_i>0` on `O` and `A` has support entirely inside `O x O`.

After any detected transition whose destination is `i in O`, the physical state is exactly `i`. The strong Markov property and independent thinning make the law of the next detected event independent of the preceding history, conditional on this reset state. Let `tau` be the next detection time and `e=(j,k)` its mark. For `s>0`, define the observable transforms

\[
W_{i,e}(s)=\mathbb E_i[e^{-s\tau}\mathbf1_{\{e\text{ is next}\}}],\qquad
F_{ij}(s)=\sum_{e:\,\operatorname{src}(e)=j}W_{i,e}(s).
\]

Both the initial row `i` and next source `j` are observable physical labels. The event destination is used to identify the initial state of the next interval. This is stronger information than an unlabelled point process.

The standard killed-semigroup calculation gives

\[
W_{i,(j,k)}(s)=[(sI-H)^{-1}]_{ij}a_{jk},\qquad
F(s)=[(sI-H)^{-1}]_{OO}D. \tag{1}
\]

The branching probabilities

\[
p_{jk}=a_{jk}/d_j
\]

are already determined by any one finite-frequency marked transform:

\[
p_{jk}=W_{j,(j,k)}(s)/F_{jj}(s). \tag{2}
\]

Here `F_jj(s)>0`, since the first physical jump out of `j` can itself be a detected jump. More explicitly `F_jj(s)>=d_j/(s+q_j)`, with `q_j=-Q_jj`. The scalar killing rate and mark branching factorize because all detected channels at source `j` have the same propagator factor.

The next detection occurs almost surely and has finite mean: a finite irreducible chain visits sensor endpoints repeatedly and detection has positive probability on each selected transition. The stronger statement that all conditional data can be estimated at a uniform physical-time rate needs quantitative assumptions and is not asserted here.

### 2. No blind state: one finite frequency reconstructs the full generator

**Theorem 1.** If `O=V`, a single full marked transform `W(s)` at any fixed `s>0` uniquely determines every rate of `Q`, the detection rates `A`, and all selected-edge efficiencies `eta`. It suffices to use `F(s)` and the branching matrix `P` in (2).

**Proof.** Here `F=(sI-H)^(-1)D`. Both factors are invertible, and

\[
G:=F^{-1}=D^{-1}(sI-H).
\]

Since `H 1=-d`,

\[
G\mathbf1=\mathbf1+sD^{-1}\mathbf1.
\]

Consequently the strictly positive quantities `d_i` are recovered by

\[
d_i=\frac{s}{(G\mathbf1)_i-1},\qquad
H=sI-DG,\qquad A_{ij}=d_i p_{ij},\qquad Q=H+A. \tag{3}
\]

For each selected edge, `eta_ij=A_ij/Q_ij`; all denominators are positive by the model. These formulas recover hidden transitions as well as detected transitions. The observed edge graph need not be connected: it only needs to cover all physical states. No short-time derivative is used. QED.

This theorem is a direct resolvent inversion. Its scientific value should not be judged from the algebra alone; it supplies the constructive sufficiency side of the sensor theorem below and a route to bounded-observable statistics.

### 3. Exactly one blind state: two finite frequencies suffice

Order states as `O` followed by the one blind state `h`. Write

\[
H=\begin{pmatrix}B&u\\v^T&-c\end{pmatrix},\qquad
c=v^T\mathbf1,\qquad B\mathbf1+u=-d. \tag{4}
\]

Strict positivity gives `u_i>0`, `v_j>0`, and `c>0`.

**Theorem 2.** Suppose `m>=2` and there is exactly one blind state. At any two distinct positive frequencies `s_1< s_2`, the two marked transforms `W(s_1),W(s_2)` uniquely determine `Q`, `A`, and `eta`.

**Proof.** The Schur complement in (1) gives

\[
F(s)=\left(sI-B-\frac{uv^T}{s+c}\right)^{-1}D,
\]

\[
G(s):=F(s)^{-1}=D^{-1}\left(sI-B-\frac{uv^T}{s+c}\right). \tag{5}
\]

Invertibility follows because `sI-H` and its scalar blind block `s+c` are invertible, so their Schur complement is invertible. Define

\[
r_\ell=\frac{G(s_\ell)\mathbf1-\mathbf1}{s_\ell},\qquad
z=r_1-r_2,\qquad \Delta=s_2-s_1>0.
\]

Using both row-sum identities in (4),

\[
r(s)=D^{-1}\mathbf1+\frac{D^{-1}u}{s+c},
\]

\[
z_i=\frac{u_i}{d_i}\frac{\Delta}{(s_1+c)(s_2+c)}>0. \tag{6}
\]

For different indices `i!=j`, the diagonal term `Delta D^-1` disappears from the matrix difference, leaving

\[
(G(s_2)-G(s_1))_{ij}=z_i v_j. \tag{7}
\]

For each `j`, choose any `i!=j`; this is possible because `m>=2`. Then reconstruct in the following order:

\[
v_j=\frac{(G(s_2)-G(s_1))_{ij}}{z_i},\qquad c=\sum_jv_j,
\]

\[
b_i:=\frac{u_i}{d_i}=z_i\frac{(s_1+c)(s_2+c)}{\Delta},
\]

\[
\frac1{d_i}=r_{1,i}-\frac{b_i}{s_1+c},\qquad u=Db,
\]

\[
B=s_1I-DG(s_1)-\frac{uv^T}{s_1+c}. \tag{8}
\]

Finally reconstruct `A` from (2), with a zero blind row/column, and `Q=H+A`. Every expression is forced by the observed transforms, proving uniqueness. QED.

**Scope of the positivity assumption.** The off-diagonal extraction only needs, for each `j`, a different index `i` with `u_i>0`. In particular at least two visible states must enter the blind state. Strictly positive rates ensure this. If only one visible state enters it, the two-frequency argument does not establish uniqueness; a third-frequency scalar fit can sometimes replace it. No sparse-graph extension is claimed here.

### 4. One frequency is insufficient with one blind state

This is a lower bound for an explicitly restricted statistic, not for full experimental data. The statistic is exactly `W(s)`, or equivalently `F(s)` and `P`, at one prescribed `s>0`. Stationary event intensities, zero-frequency kernels, waiting-time moments, and any other frequencies are **not** included.

**Proposition 3.** For any admissible one-blind model with all selected efficiencies strictly below one, there is a continuum of distinct nearby admissible generators with the same single-frequency statistic `W(s)`.

**Proof.** Put `w=u/(s+c)` and fix the original `D,A,G(s)` and hence `P`. Choose a positive vector `v'` sufficiently close to `v` and define

\[
c'=\mathbf1^Tv',\qquad u'=(s+c')w,
\]

\[
B'=sI-DG(s)-w(v')^T. \tag{9}
\]

Then

\[
sI-B'-\frac{u'(v')^T}{s+c'}=DG(s),
\]

so the new `F(s)` is the same. The new row sums are correct because

\[
B'\mathbf1+u'=s\mathbf1-DG(s)\mathbf1+s w=-d,
\]

where the last equality is the original row identity. The blind row also sums to zero by the definition of `c'`. Let `H'` have blocks `(B',u';(v')^T,-c')` and `Q'=H'+A`. Small perturbations preserve all strictly positive off-diagonal rates and `Q'_ij>A_ij` on observed edges, because the starting efficiencies were below one. Thus the new efficiencies `A_ij/Q'_ij` lie in `(0,1)`. Different choices of `v'` change `Q'`, but `P` and `F(s)` and therefore `W(s)` remain fixed. QED.

**Exact three-state witness.** Take `s=2`, observe the pair `{1,2}`, and put `A_12=A_21=1`. The two generators

\[
Q=\begin{pmatrix}-5&2&3\\4&-9&5\\6&7&-13\end{pmatrix},\qquad
Q'=\begin{pmatrix}-251/50&2&151/50\\119/30&-9&151/30\\61/10&7&-131/10\end{pmatrix}
\]

have exactly the same `F(2)` and branch probabilities. Their stationary event intensities are not asserted to agree. The example does not support any claim that a single frequency plus extra stationary statistics must be insufficient.

### 5. Two or more blind states: complete marked histories are not universally identifying

The following is the standard hidden similarity mechanism, specialized to this experiment. Related HMM nonidentifiability and masked thermodynamic inverse problems are established prior work [4,5]; the following self-contained specialization does not claim a new similarity mechanism.

**Lemma 4 (stationary marked-law invariance).** Let `T=diag(I_O,S)` be invertible and satisfy `T 1=1`. Suppose `Q'=T^-1QT` is a valid irreducible generator, `pi'=pi T` is a positive probability row, and every detected event matrix `A_e` is unchanged under the similarity. Then the complete stationary marked point-process laws agree, including finite observation windows and their censored final intervals.

**Proof.** The observed support lies within `O`, so `T^-1 A_e T=A_e` automatically. Set `H'=Q'-A=T^-1HT`. Stationarity holds because `pi'Q'=pi QT=0`, and normalization follows from `T 1=1`.

On a finite interval `[0,L]`, the joint density of exactly the marks `e_1,...,e_k` at ordered times `0< t_1<...< t_k< L`, with no other detected events, is

\[
\pi e^{Ht_1} A_{e_1}e^{H(t_2-t_1)}\cdots A_{e_k} e^{H(L-t_k)}\mathbf1. \tag{10}
\]

For `k=0`, the probability is `pi e^(HL) 1`. Substituting `pi'`, `H'`, and the unchanged `A_e` telescopes every `T` and `T^-1`, and the final `T 1` equals `1`. This proves equality of all these densities/probabilities, including the final no-detection period. Finite-interval marked path laws are determined by them. QED.

**Proposition 5.** If there are at least two blind states, every strictly positive-rate model has a continuum of distinct nearby generators producing the same complete stationary marked law. The state count and efficiencies on the observed edges can remain unchanged.

**Proof.** Choose two blind coordinates and let their similarity block be

\[
S_t=\begin{pmatrix}1-t&t\\0&1\end{pmatrix},\qquad 0\le t<1,
\]

with identity on all other blind coordinates. The transformed generator is continuous at `t=0`, where all off-diagonal rates are strictly positive. Thus it remains a strictly positive generator for all sufficiently small positive `t`; row sums remain zero. Likewise `pi T_t` remains positive. All rates on observed edges remain unchanged, hence their efficiencies remain unchanged.

When the sensor set is nonempty, for any visible state `i`, the rate from `i` to the first transformed blind state becomes `(1-t)q_ih`, so the generators are distinct. Lemma 4 gives exact stationary observational equivalence. Hidden-state permutations form only a finite group, whereas this is a nonconstant continuous family; it is not removed by the usual relabeling convention. QED.

If the sensor set is empty, the record is identically empty for every generator. For any `n>=2`, even a positive scalar rescaling of a generator gives a distinct model with the same empty record. This separately covers the case in which the visible-row argument is unavailable.

This proposition does not say that an externally known sparse topology is never identifiable. Such topology constraints may exclude these similarities. It also does not claim that every physically relevant parameter changes along every equivalence family.

### 6. A minimal four-state family: zero to unbounded entropy at one fixed observed law

**Theorem 6.** There is a single stationary marked transition law admitting four-state, strictly positive-rate realizations whose entropy production is zero and realizations whose entropy production is arbitrarily large. Along the family the physical state count is four, all exit rates are at most 16, all stationary state masses are at least `1/12`, and both observed detection efficiencies equal `1/2`. The detected transfer has linear realization dimension four, so this is not an attached dynamically invisible spectator construction.

**Construction and proof.** Start with the symmetric generator

\[
Q_0=\begin{pmatrix}
-6&1&2&3\\
1&-10&4&5\\
2&4&-12&6\\
3&5&6&-14
\end{pmatrix}.
\]

Only transitions `1 -> 2` and `2 -> 1` are detected; their detected rates are `1/2`, so both efficiencies are `1/2`. For `0<=t<2/3`, use `T_t=diag(I_2,S_t)` from Proposition 5. Direct multiplication yields

\[
Q_t=\begin{pmatrix}
-6&1&2(1-t)&3+2t\\
1&-10&4(1-t)&5+4t\\
\frac{2-3t}{1-t}&\frac{4-5t}{1-t}&-12-6t&\frac{6+2t-6t^2}{1-t}\\
3&5&6(1-t)&-14+6t
\end{pmatrix}. \tag{11}
\]

All off-diagonal entries are strictly positive for the entire stated range. For the potentially nonobvious entry, `6+2t-6t^2>0` on `[0,2/3]`. Its row sums vanish because it is similar to `Q_0` through a row-sum-preserving matrix. The exit rates are `6,10,12+6t,14-6t`, hence at most 16.

The stationary row is

\[
\pi_t=(1/4,\ 1/4,\ (1-t)/4,\ (1+t)/4). \tag{12}
\]

Every mass is at least `1/12`. Observed rates and efficiencies remain fixed, and Lemma 4 proves identical complete stationary marked histories. In particular the two stationary detected-mark intensities are both `1/8`, and total detected intensity is `1/4`, for all `t`.

Use the conventional entropy-production rate for even-variable time reversal,

\[
\sigma(Q)=\sum_{i< j}(\pi_iq_{ij}-\pi_jq_{ji})\log\frac{\pi_iq_{ij}}{\pi_jq_{ji}}. \tag{13}
\]

Every summand is nonnegative. Symmetry of `Q_0` and uniform stationarity give `sigma(Q_0)=0`. On edge `{1,3}` the two stationary fluxes are

\[
\pi_1q_{13}=(1-t)/2,\qquad \pi_3q_{31}=(2-3t)/4,
\]

and their difference is `t/4`. Therefore

\[
\sigma(Q_t)\ge\frac t4\log\frac{2(1-t)}{2-3t}\longrightarrow+\infty
\qquad(t\uparrow2/3). \tag{14}
\]

No divergent exit rate, vanishing stationary mass, growing hidden dimension, or shrinking detection efficiency is involved. One unobserved reverse rate approaches zero; a common positive lower bound on every physical directed rate is deliberately not assumed.

For linear minimality, put `H_0=Q_0-A` and let `E_O` consist of the first two coordinate columns. The matrices

\[
[E_O,H_0E_O],\qquad\begin{bmatrix}E_O^T\\E_O^TH_0\end{bmatrix}
\]

both have rank four: their lower/right off-diagonal blocks are respectively

\[
\begin{pmatrix}2&4\\3&5\end{pmatrix},\qquad
\begin{pmatrix}2&3\\4&5\end{pmatrix},
\]

and both determinants equal `-2`. Hence the rational transfer `E_O^T(sI-H_0)^(-1)E_O D` is controllable and observable, with minimal linear realization dimension four. Similarity preserves these ranks for all `t`. This rules out a lower-dimensional linear transfer realization within the specified reset-observation model. It does not address arbitrary alternative observation mechanisms that lump several physical transitions into one mark. QED.

For the exact rational instance `t=1/10`,

\[
\sigma(Q_{1/10})=\frac1{40}\left[
\log\frac{18}{17}+\log\frac{33}{32}+\log\frac{36}{35}
+\log\frac{55}{54}+2\log\frac{307}{297}\right]>0.
\]

The equality follows by listing the five nonzero stationary edge currents; the observed edge has zero current. It is not needed for the divergence argument.

### 7. Exact universal sensor criterion and complete-graph budget

**Corollary 7.** For a known `n>=2`, strictly positive physical transition rates, and the bidirectional individually labelled sensor experiment above, a nonempty sensor set universally identifies the full generator and selected-edge detection efficiencies from the complete stationary marked law if and only if its endpoints leave at most one physical state blind.

**Proof.** At most one blind state is sufficient by Theorems 1 and 2, since full marked laws determine all the finite-frequency transforms. At least two blind states is insufficient by Proposition 5. QED.

If any physical pair may be instrumented, the minimum number of undirected sensors for this universal guarantee is

\[
\left\lceil\frac{n-1}{2}\right\rceil=\lfloor n/2\rfloor.
\]

Each sensor covers at most two states, so fewer cannot cover `n-1`. A matching attains the count: for even `n` it covers all states, and for odd `n` it leaves one blind. The observed sensor graph can therefore be disconnected. This is a worst-case guarantee over an otherwise unrestricted strictly positive generator class; it is not a claim that a particular sparse physical network always requires this many sensors.

For a restricted set of instrumentable pairs, the correct graph problem is to choose edges covering at least `n-1` vertices, not automatically a spanning tree. No new graph-algorithm claim is made.


## Part II. A single-record statistical protocol

### S1. Experiment and model class

Let the known state set have size n, and let the known undirected sensor set \(E\) have endpoint set \(O\) of size \(m\), with associated directed set \(\vec E\). Assume n-m is zero or one and m>=2. The row generator Q has q_ij>0 for i!=j. A physical jump \((i,j)\in\vec E\) is independently detected with probability eta_ij>0. Undetected jumps and nonmarked jumps are not recorded. The data are exact detection times and ordered endpoint labels. No external state resets are assumed. Define a_ij=eta_ij q_ij, d_i=sum_j a_ij and p_ij=a_ij/d_i on O. A contains the a_ij and H=Q-A. The no-detection kernel is exp(tH).

For fixed 0< s1< s2, the matrices F_l have entries E_i[exp(-s_l tau) 1{J=j}], where tau is the next detection time and J its origin. Their exact rational inverse, together with P=(p_ij), is denoted R. In the no-blind case only s1 is needed. An exact positive timestamp is an assumption; neither dead time nor timestamp binning is silently included.

For a uniform statement, fix kappa,Lambda,eta0>0 and use the compact class Theta in which q_ij>=kappa, sum_{j!=i}q_ij<=Lambda, and eta_ij in [eta0,1] for marked edges. Its interior must be nonempty. State labels, E and n are fixed. These hypotheses do not assert that a physical experiment can certify the class from its own data.

### S2. Samples extracted without independence fiction

For each i in O, select in chronological order the first N detected jumps ending at i. After each selected jump record the delay and origin of the next detected jump. The last selected interval must be completed before using it. Every selected jump is a stopping time at which the physical state is exactly i. Conditional on its entire past, the next-interval vector has the same law determined by i. Consecutive selected intervals for one i cannot overlap in their interiors: the next selected start is a detected event at or after the preceding interval's end. The strong Markov property therefore gives independent, identically distributed next-interval vectors within each row. Different rows need not be independent and are never treated as such.

For P, take the destinations of the first N detected jumps with origin j. Use a filtration that first reveals the detected event's time and source, and only then its destination. Conditional on the first stage and all previous events, the destination distribution is p_jk. This follows directly from competing detected rates a_jk: each event density is a_jk times the same pre-j survival factor. The successive destination indicators have constant conditional mean p_jk, so the bounded martingale version of Hoeffding applies even without claiming independence across origins or between P and F.

Use the empirical averages

\[
\widehat F_{\ell,ij}=\frac1N\sum_{r=1}^N e^{-s_\ell\tau_{i,r}}
 \mathbf1_{\{J_{i,r}=j\}},\qquad
\widehat p_{jk}=\frac1N\sum_{r=1}^N\mathbf1_{\{K_{j,r}=k\}}.
\]

There are at most \(K=2m^2+|\vec E|\) scalar averages (or \(m^2+|\vec E|\) when only one frequency is used). Each lies in [0,1]. For any epsilon>0,

\[
\Pr\!\left\{\max_{\ell,i,j}|\widehat F_{\ell,ij}-F_{\ell,ij}|>\varepsilon
\ \text{or}\ \max_{(j,k)\in\vec E}|\widehat p_{jk}-p_{jk}|>\varepsilon\right\}
\le 2K e^{-2N\varepsilon^2}. \tag{A.S.1}
\]

This is a union bound over the rowwise concentration statements. No independence between the K averages is required. It is valid for the completed N-samples protocol; it is not a bound obtained by conditioning on having achieved N visits by a fixed time.

### S3. Uniformly regular inverse and valid estimates

Write Delta=s2-s1, dmin=eta0*kappa and

\[
K_0=\frac{s_2+2\Lambda}{d_{\min}},\qquad
\beta=\frac{\kappa}{\Lambda}\frac{\Delta}{(s_1+\Lambda)(s_2+\Lambda)}.
\]

For zero or one blind state, ||F_l^-1||_infinity <= K0. To see this for one blind state, write H=[[B,u],[v^T,-c]]. Its Schur matrix S=sI-B-uv^T/(s+c) is a nonsingular M-matrix. Off-diagonal entries are nonpositive, its diagonal is at most s+Lambda, and its row sum is d+s*1+s*u/(s+c). Hence each absolute row sum of S is at most s+2Lambda; multiplication by D^-1 gives the bound. The no-blind case is the same estimate without the last Schur term.

The exact one-blind inverse uses

\[
\begin{aligned}
r_\ell&=(G_\ell\mathbf1-\mathbf1)/s_\ell,& z&=r_1-r_2,\\
v_j&=(G_2-G_1)_{i(j),j}/z_{i(j)},& c&=\sum_j v_j,\\
\rho_i&=r_{1,i}-z_i(s_2+c)/\Delta,&d_i&=1/\rho_i,\\
u_i&=(s_1+c)(d_i r_{1,i}-1),&
B&=s_1I-DG_1-\frac{uv^\top}{s_1+c}.
\end{aligned} \tag{A.S.2}
\]

where i(j) is any fixed visible index different from j. On Theta,

\[
z_i=\frac{u_i}{d_i}\frac{\Delta}{(s_1+c)(s_2+c)}\ge\beta,\qquad
\rho_i=1/d_i\ge1/\Lambda,\qquad c\ge m\kappa.
\]

Thus every denominator in R is separated from zero uniformly on the compact image of Theta. The inverse is rational on an open neighborhood of that image, and its derivatives are continuous there. Compactness supplies epsilon0>0 and L< infinity for which

\[
\|R(\widehat y)-\theta\|_{\max}\le L\|\widehat y-y(\theta)\|_{\max}. \tag{A.S.3}
\]

whenever the data error is at most epsilon0. This is a local uniform Lipschitz statement. For completeness, cover the compact image by finitely many open balls whose doubled closures avoid all poles of R, take the minimum radius and the maximum derivative norm, and integrate the derivative along the segment from y(theta) to yhat. The stated positive lower bounds prove that such balls exist. The constants depend on n,E,kappa,Lambda,eta0,s1,s2, not on the unknown theta.

These constants can also be certified by interval evaluation of the finitely many rational expressions. For example, if ||Fhat-F||_infinity<=m epsilon and K0*m*epsilon<=1/2, then

\[
\|\widehat G-G\|_\infty\le 2K_0^2m\varepsilon.
\]

The denominator margin beta explicitly displays the deterioration when the blind state is rarely entered or when s2-s1 is small. This text does not claim the resulting condition constants are optimal.

A noisy inverse need not be a physical generator. Define a safe estimate as follows: return a fixed allowed parameter if a required matrix is singular, a computed quantity is nonfinite, or a required denominator margin fails. In the one-blind case require every estimated z_i to be at least beta/2, the estimated c to be at least m*kappa/2, every estimated rho_i to be at least 1/(2*Lambda), and every selected raw q_ij used to compute eta_ij to be at least kappa/2. In the no-blind case require rho_i=(G*1-1)_i/s to be at least 1/(2*Lambda), together with the selected-rate checks. These thresholds are strictly below their true compact-class margins. Reduce epsilon0 if necessary so every data point in the good-event neighborhood passes them. Otherwise compute the raw off-diagonal rates and detection probabilities, clip each rate to [kappa,Lambda], clip each detection probability to [eta0,1], and set each diagonal to minus its off-diagonal row sum. Clipping cannot increase coordinate error relative to a true parameter in those intervals. The resulting chain is strictly positive, with row exits at most (n-1)Lambda; it need not retain the tighter original exit bound, and no such claim is made. This larger compact set suffices for thermodynamic calculations. The raw rational formula is used for the good-event error bound only. If the maximum norm includes diagonal rates, resetting each diagonal introduces at most a fixed factor n-1, absorbed in the constants.

With a bounded fallback the expected squared maximum coordinate error satisfies

\[
\sup_{\theta\in\Theta}\mathbb E_\theta\|\widehat\theta_N-\theta\|_{\max}^2
\le C/N. \tag{A.S.4}
\]

Proof: on the good event use (A.S.3), integrate the tail bound (A.S.1), and bound the bad-event loss by the fixed diameter times 2K exp(-2N epsilon0^2). All constants are fixed in the model class. This is the ordinary parametric order, obtained here from the explicit identified marked-data moments, not claimed as a new statistical principle.

### S4. A deterministic observation-time budget

The N-sample protocol can be completed from a single record with explicit uniform probability. Partition time into blocks of length ell=2/Lambda. For every visible i choose one marked incoming edge j->i. From an arbitrary state x!=j, require precisely a jump x->j in the first half-block and precisely the marked jump j->i in the second half, with no other physical jumps. The integrated probability is at least

\[
p_0=\eta_0e^{-2}(\kappa/\Lambda)^2. \tag{A.S.5}
\]

If x=j, require no jump in the first half and the marked jump in the second; this has probability at least eta0 exp(-2) kappa/Lambda >=p0. The same construction for one marked outgoing edge from j gives a blockwise lower bound p0 for an event with origin j. All statements are conditional on the history at the block's start. They remain valid with arbitrary initial state and arbitrary past detected marks.

For any of these 2m targets, its block-success count stochastically dominates Binomial(b,p0). This follows, for instance, by sequentially coupling its conditional Bernoulli successes to independent uniforms. Consequently

\[
\Pr\{\text{count}< bp_0/2\}\le e^{-bp_0/8}.
\]

If

\[
bp_0\ge2(N+1),\qquad bp_0\ge8\log(2m/\alpha). \tag{A.S.6}
\]

then with probability at least 1-alpha, a record of length T=2b/Lambda contains at least N+1 starts for every row and N origin samples for every visible origin. The N+1 row visits ensure that the first N next-detection intervals are complete, including at the end of the record. The statistics can be computed whenever completion occurs; otherwise report insufficient record and use the bounded fallback. Do not condition (A.S.1) on completion. Instead, apply it to the infinite-path first-N samples and union-bound it with failure of (A.S.6).

Choosing N=floor(b*p0/4) for sufficiently large b yields uniform mean squared error C'/T. The completion failure is exponentially small, and the first-N estimation error is O(1/N). This time bound is conservative; it is not an optimal dependence on kappa, eta0 or n.

### S5. Thermodynamic output and certification

For the state-level chain define

\[
\sigma(Q)=\sum_{i< j}(\pi_iq_{ij}-\pi_jq_{ji})
\log\frac{\pi_iq_{ij}}{\pi_jq_{ji}}. \tag{A.S.7}
\]

where pi is the unique stationary distribution. Each summand is nonnegative, so sigma=0 exactly when detailed balance holds. This is the entropy production of the resolved-state generator. If different chemical reservoirs drive indistinguishable parallel channels, their channel-resolved dissipation is not determined by Q and is not covered.

On the compact positive rate box used above, pi and sigma are continuously differentiable functions of the off-diagonal rates with bounded derivatives. A self-contained justification is the matrix-tree formula: each pi_i is a positive spanning-tree polynomial divided by the sum of those polynomials, whose denominator is uniformly positive; the logarithms in (A.S.7) have positive arguments bounded away from zero. The mean-square rate O(1/T) therefore transfers to sigma.

A nonasymptotic certificate can avoid an unphysical plug-in interval. Form the closed confidence set

\[
\mathcal C_\varepsilon=\{\theta\in\Theta:
\|y(\theta)-\widehat y\|_{\max}\le\varepsilon\}.
\]

On the concentration/completion good event it contains the true model. The smallest closed interval containing its feasible entropy values is [min_C sigma, max_C sigma]; extrema exist by compactness. This does not assert that every intermediate value is attained. If min_C sigma>0, nonequilibrium is certified with the stated coverage. An empty set signals either the confidence failure or incompatibility with the specified model class. The definition alone does not assert an efficient global solver. Small examples may instead use verified rational interval propagation of (A.S.2), followed by interval stationary probabilities and (A.S.7).

### S6. The time exponent cannot be improved uniformly

Let Theta contain a scaling interval {theta Q0: theta in [1-delta0,1+delta0]} around a strictly positive interior generator Q0 and fixed eta. The stationary law pi0 is independent of theta. On a complete physical record of length T, the likelihood ratio gives

\[
\begin{aligned}
D_{\mathrm{KL}}(\mathbb P_1\Vert\mathbb P_{1+\delta})
&=Ta_0[-\log(1+\delta)+\delta]\le Ta_0\delta^2,\\
a_0&=\sum_i\pi_{0,i}\sum_{j\ne i}q_{0,ij}.
\end{aligned} \tag{A.S.8}
\]

for |delta|<=1/2, after enlarging the harmless constant if needed. One proof expands the path likelihood: each jump contributes -log(1+delta), while the integrated escape term contributes delta times the integrated escape rate. Stationarity makes both expectations T a0. Independent thinning with the same eta is a parameter-independent observation channel, so data processing gives the same upper bound on KL for the detected record.

Choose delta=c/sqrt(T) with c small enough that total variation is at most 1/2 by Pinsker. If two scalar target values differ by Delta_g, the elementary two-point testing bound gives maximal squared risk at least Delta_g^2(1-TV)/8. For any nonzero rate coordinate Delta_g is proportional to |delta|. If sigma(Q0)>0, then sigma(theta Q0)=theta sigma(Q0), so the same holds for entropy production. Thus uniform mean squared error cannot be o(1/T) on such an interior class. Together with S4 this matches the T exponent.

The lower bound holds even when the estimator uses the entire detected record, not merely the proposed moments. It assumes stationary initial conditions only for the lower-bound subfamily; the upper bound permits arbitrary initial states. It does not claim optimal dependence of the risk constants on detection probability, coupling strength, dimension or thermodynamic distance from equilibrium. In particular the local entropy problem exactly at equilibrium can have a different rate.

### S7. What remains outside these results

The lower speed bound, known state count, independent memoryless detection and exact timestamps are substantive. No minimax statement over unknown hidden dimension, arbitrary sparse topology, arbitrarily rare reverse rates or detector dead time follows. The proof does not validate the Markov chemical model from its data. Standard strong Markov sampling, concentration, perturbation and two-point testing arguments are inherited tools; the candidate contribution is their explicit integration with the finite-frequency blackout inverse and its sensor boundary.

## Part III. Finite-record certification and its limitation

## C. A polynomial certificate for non-equilibrium

### C1. Scope and observable polynomial

Use the no-blind-state model of Theorem 1 in Part I: `n>=2` known states, strictly positive finite off-diagonal rates, a bidirectional marked edge set covering every state, independent direction-specific detection with unknown positive efficiencies, and exact labelled detection times. No common lower bound on rates or efficiencies, and no common upper rate bound, is assumed in this section. The numerical frequency `s>0` is fixed before using the data.

Recall the observable matrices

\[
F_{ij}(s)=\mathbb E_i[e^{-s\tau}\mathbf1_{\{\text{next detected source}=j\}}],
\qquad P_{ij}=a_{ij}/d_i.
\]

`F` is entrywise nonnegative and row-substochastic, and `P` is row-stochastic. Write

\[
\delta=\det F,\qquad
M_{ij}(F,P)=\delta P_{ij}-\operatorname{adj}(F)_{ij}\quad(i\ne j). \tag{A.C.1}
\]

The adjugate uses the standard transposed-cofactor convention. These are polynomials in bounded data coordinates and do not require inversion of empirical matrices.

**Lemma C1.** For true admissible observations, `delta>0` and

\[
M_{ij}=\delta\,q_{ij}/d_i>0\quad(i\ne j). \tag{A.C.2}
\]

**Proof.** The exact inverse gives `Q=sI+D(P-F^-1)`. Thus its off-diagonal entries satisfy `q_ij=d_i(P_ij-(F^-1)_ij)`, and (A.C.2) follows once `delta>0` is established. Put `H=Q-A`. For `0<=t<=1`, the matrix `sI-tH` has positive diagonal `s+tq_i` and nonpositive off-diagonal entries whose absolute row sum is `t(q_i-d_i)`. Its strict diagonal dominance margin is `s+td_i>0`. To prove nonsingularity without a spectral assumption, if `(sI-tH)x=0`, choose a component of maximal absolute value. Its row equation gives

\[
(s+tq_i)|x_i|\le t(q_i-d_i)|x_i|,
\]

which is impossible for nonzero `x`. The determinant is continuous, nowhere zero along this path, and equals `s^n>0` at `t=0`; hence `det(sI-H)>0`. Since `F=(sI-H)^(-1)D` and `D` is positive diagonal, `detF>0`. QED.

For an anchor state 1 and `2<=i< j<=n`, define

\[
Z_{ij}(F,P)=M_{1i}M_{ij}M_{j1}-M_{i1}M_{ji}M_{1j}. \tag{A.C.3}
\]

**Theorem C2 (observable balance criterion).** The resolved-state generator satisfies detailed balance if and only if every anchored polynomial `Z_ij(F,P)` is zero. In particular any nonzero `Z_ij` implies strictly positive resolved-state entropy production.

**Proof.** For a triangle `1 -> i -> j -> 1`, substitution of (A.C.2) gives

\[
Z_{ij}=\frac{\delta^3}{d_1d_id_j}
\left(q_{1i}q_{ij}q_{j1}-q_{i1}q_{ji}q_{1j}\right). \tag{A.C.4}
\]

Detailed balance makes each rate product agree with its reverse. Conversely, suppose every `Z_ij=0`. Set `mu_1=1` and `mu_i=M_1i/M_i1>0` for `i>1`. The anchored equalities imply `mu_i M_ij=mu_j M_ji` for all distinct `i,j`, including pairs touching the anchor. Normalize the positive weights `mu_i/d_i` to obtain a probability row `pi`. Equation (A.C.2) then gives `pi_i q_ij=pi_j q_ji`, proving detailed balance and stationarity. For a finite positive chain, the standard resolved-state entropy formula is a sum of nonnegative terms `(x-y) log(x/y)` and vanishes exactly at detailed balance. QED.

This is Kolmogorov's cycle criterion expressed in the finite-frequency blackout data. The reduction to anchored triangles uses the complete positive physical graph. On a sparse graph, an absent anchor edge makes this particular triangle family inadequate; no extension is silently claimed. For `n=2` the family is empty and every irreducible two-state generator is reversible, as it should be.

The unknown detection rates `d_i` cancel from cycle products. The certificate tests their physical consequence without estimating them, and without a numerical lower bound on a reconstruction denominator. It does not estimate the magnitude of entropy production.

### C2. Explicit global polynomial error bound

Let `(F,P)` and `(Fhat,Phat)` be pairs of nonnegative row-substochastic matrices, with stochastic `P` and `Phat` permitted as a special case. Suppose all coordinate differences are at most `epsilon`. Define

\[
C_M(n)=n^2+(n-1)^2+1,\qquad
C_Z(n)=24C_M(n)=48(n^2-n+1). \tag{A.C.5}
\]

**Lemma C3.** For every anchored triangle,

\[
|Z_{ij}(Fhat,Phat)-Z_{ij}(F,P)|\le C_Z(n)\epsilon. \tag{A.C.6}
\]

**Proof.** Every square minor of a nonnegative row-substochastic matrix has absolute determinant at most one: each of its rows has Euclidean norm at most its row sum, at most one, so Hadamard's inequality applies. Determinants of order `k` vary by at most `k^2 epsilon` between the corresponding submatrices. One direct proof interpolates linearly between them; each partial derivative is a cofactor of absolute value at most one, and there are `k^2` entries. The interpolation remains row-substochastic. The empty minor convention gives the same statement when `k=0`.

It follows that `|detF-detFhat|<=n^2 epsilon` and each adjugate entry varies by at most `(n-1)^2 epsilon`. Since `|detF|,|detFhat|,P_ij,Phat_ij<=1`,

\[
|M_{ij}-\widehat M_{ij}|\le C_M(n)\epsilon.
\]

Each true or empirical `M` entry has absolute value at most two, without requiring the empirical matrix to be invertible. Telescoping either product of three entries in (A.C.3) gives at most `3*2^2*C_M epsilon=12C_M epsilon`; adding the two products proves (A.C.6). QED.

The constant is intentionally conservative. For four states it equals 624. Interval polynomial evaluation can give a much narrower enclosure for an actual data box, as the explicit example below demonstrates.

### C3. A valid single-record sequential test

For every physical reset state `i`, take the first `N` **completed** intervals following detected jumps ending at `i`, and estimate its row of `F` by bounded averages. For each marked origin, estimate its `P` row from the first `N` detected jumps with that origin. This is exactly the first-N sampling protocol justified in Section S2: within each `F` row the next-interval variables are iid by the strong Markov property; for `P` the destination indicators have the fixed conditional mean given the origin. Different rows, the two kinds of averages, and different sample counts need not be independent.

Let `K=n^2+|E_directed|` be an upper bound on the number of estimated scalar coordinates. Coordinates known from the sensor structure may be omitted. At each integer `N>=1`, Hoeffding's bounded-variable or bounded-martingale inequality and a union bound give

\[
\Pr\{\|\widehat y_N-y\|_\infty>\varepsilon\}\le2K e^{-2N\varepsilon^2}.
\]

For a prescribed overall error probability `alpha in (0,1)`, define

\[
\varepsilon_N=\sqrt{\frac{\log(2KN(N+1)/\alpha)}{2N}}. \tag{A.C.7}
\]

Then

\[
\Pr\{\exists N\ge1:\|\widehat y_N-y\|_\infty>\varepsilon_N\}
\le\alpha\sum_{N\ge1}\frac1{N(N+1)}=\alpha. \tag{A.C.8}
\]

This is a simultaneous event, not a fixed-N bound applied after optional stopping. One may stop at a data-dependent row count, look repeatedly, choose the anchor triangle after seeing the data, or inspect the record at arbitrary times. If different rows are used at their own counts, allocate the same per-coordinate bound to each coordinate/count pair; the identical union argument remains valid. For the scalar threshold (A.C.9), then use the maximum of the applicable coordinate radii; alternatively propagate their individual radii through a coordinatewise confidence box. The frequency `s` must remain fixed or belong to a prespecified finite list already counted in `K`; a data-selected continuum of frequencies is not covered.

**Theorem C4 (anytime non-equilibrium certificate).** Declare detailed-balance violation when, for some available sample count and some anchored triangle,

\[
|\widehat Z_{ij,N}|>C_Z(n)\varepsilon_N. \tag{A.C.9}
\]

For every admissible detailed-balance model, the probability of ever making this declaration is at most `alpha`. The conclusion is uniform over the positive rate/detection class without known common kinetic bounds.

**Proof.** On the simultaneous confidence event (A.C.8), Lemma C3 holds for all available `N` and all triangles. A true detailed-balance model has every `Z_ij=0` by Theorem C2, so (A.C.9) never occurs. The complement of that event has probability at most `alpha`. QED.

For each fixed nonequilibrium model, some `Z_ij` is nonzero, its empirical polynomial converges almost surely, and `epsilon_N -> 0`; hence the procedure eventually declares violation almost surely. Each reset and origin count diverges almost surely for the finite irreducible positive chain with positive detection probabilities. This gives pointwise eventual power and an almost-sure finite stopping time under each fixed alternative. It gives **no uniform physical-time deadline**, no uniform expected stopping-time bound, and no uniform power over alternatives approaching equilibrium or arbitrarily rare detection.

A sharper valid procedure may instead enclose `Z_ij` over the whole simultaneous data confidence box and declare when zero is excluded. This still depends only on the same confidence event and permits data-dependent choice of a rigorously certified polynomial box. Empirical inverses need never be formed. A coefficient-level interval calculation is therefore an implementation alternative, not an additional statistical assumption.

### C4. Exact four-state design certificate

Consider the following rational generator, the `t=3/5` member of the family in Part I:

\[
Q=\begin{pmatrix}
-6&1&4/5&21/5\\
1&-10&8/5&37/5\\
1/2&5/2&-78/5&63/5\\
3&5&12/5&-52/5
\end{pmatrix}. \tag{A.C.10}
\]

This experiment uses **two** bidirectional sensors, `{1,2}` and `{3,4}`, with efficiency `1/2` on all four selected directions. It is therefore a no-blind experiment, different from the one-sensor experiment that produced the same-law family in Theorem 6. Every state has exactly one marked outgoing transition, so its branching matrix is known exactly from the sensor structure:

\[
P=\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}.
\]

At the fixed frequency `s=1/10`, direct rational inversion gives

\[
\det F_0=225/333826,
\qquad
Z_{34}(F_0,P)=\frac{20}{3}(\det F_0)^3
=\frac{18984375}{9300375524820994}>0. \tag{A.C.11}
\]

The full rational `F_0` is saved in `secondary_certificate_results.json`. It is a model-based nominal design point, not an empirical estimate.

#### Exact interval arithmetic

For a rational center matrix `C` of size `k` and entrywise perturbation `|E_ab|<=r`, the all-minor expansion gives

\[
\det(C+E)=\det C+
\sum_{\ell=1}^k\sum_{|I|=|J|=\ell}
(-1)^{\sum I+\sum J}\det C_{I^c,J^c}\det E_{I,J}.
\]

The Leibniz formula bounds each error minor by `ell! r^ell`. Thus an explicit rational enclosure is

\[
\det(C+E)\in[\det C-R_C(r),\det C+R_C(r)],
\]

\[
R_C(r)=\sum_{\ell=1}^k\ell!r^\ell
\sum_{|I|=|J|=\ell}|\det C_{I^c,J^c}|. \tag{A.C.12}
\]

Apply this to `F_0` and to each cofactor submatrix; then perform ordinary interval products and subtraction in (A.C.1) and (A.C.3). All operations in the supplied verifier use standard-library `Fraction` arithmetic. Centering preserves cancellations in the known minors and is materially sharper than independently interval-evaluating every uncentered Leibniz product.

For the box

\[
\|F-F_0\|_\infty^{\rm entry}\le r=3/2000,
\]

the exact interval proof yields

\[
0<\frac{136}{10^{12}}< L\le Z_{34}(F,P)\le U<\frac{413}{10^{11}}. \tag{A.C.13}
\]

The exact rational endpoints L and U are stored in the reproduction JSON; the displayed outer bounds are rational outward bounds. The endpoints are approximately `1.3667775e-10` and `4.1260242e-9`. Positivity is established by the exact integer numerators, not those decimal approximations.

#### Turning the design box into a data certificate

Use this as a **fixed certified template**. On a real record, certify only after the data-centered confidence box is contained in the proved template:

\[
\|\widehat F_N-F_0\|_\infty^{\rm entry}+\varepsilon_N\le r. \tag{A.C.14}
\]

On the simultaneous confidence event, the true `F` then belongs to the positive box in (A.C.13), which proves detailed-balance violation. This containment rule avoids assuming that centered Taylor interval enclosures computed about two different centers are automatically ordered.

For the nominal model `F=F_0`, if `epsilon_N<=r/2` then the confidence event guarantees (A.C.14). Choose

\[
\alpha=1/20,\quad K=16,\quad
\varepsilon=r/2=3/4000,\quad N=40{,}000{,}000.
\]

There are only sixteen uncertain coordinates because `P` is exactly known here. To verify `epsilon_N<=epsilon`, note

\[
2N\varepsilon^2=45,
\qquad 2KN(N+1)/\alpha=1024000025600000000.
\]

The verifier proves with rational arithmetic that

\[
\sum_{k=0}^{33}\frac{45^k}{k!}
\ge 1024000025600000000,
\]

which implies the required exponential/logarithmic inequality. No floating-point logarithm decides the sample-count claim.

The result is a pathwise design guarantee on the simultaneous confidence event, whose unconditional probability is at least `0.95`: under the nominal model, whenever the record has completed `N` samples in every starting-state row, the template test succeeds. No `0.95` claim is obtained by conditioning on completion within a fixed observation window. The same test's false-positive bound holds under every admissible equilibrium model, because it is based on confidence-set containment. **No such record was simulated or collected.** The count is per completed row, not total events or elapsed time. Forty million samples per row is a conservative mathematical budget, not a practical-performance claim or an optimized sample-complexity result.

### C5. What this secondary result adds and does not add

The compact-class reconstruction theorem needs kinetic and detection margins to give uniform numerical rate recovery. Here the decision is narrower—whether detailed balance is violated—and a polynomial in bounded observables gives valid optional-stopping control without those numerical margins. It supplies a mathematical example in which qualitative thermodynamic certification can remain valid even when a uniform stable reconstruction bound has not been assumed.

It does not certify the Markov model or the physical state count from the data. It does not cover hidden parallel chemical channels, detector memory, arbitrary sparse topology, or unresolved timestamps. It does not give a positive numerical lower bound on entropy production, a finite upper bound on it, or an efficient experiment in the rare-event regime. Absence of a certificate is inconclusive and is not a declaration of equilibrium.

The clean closed form in this note is for zero blind states. It must not be read as a theorem that all qualitative inference fails with one blind state; the two-frequency inverse can also support local confidence analysis. No such impossibility is claimed.


The polynomial cycle criterion and its algebraic formulation are classical [11,12]. Determinant multilinearity, bounded-variable concentration and summable error spending are inherited tools; the claim is their explicit specialization to the bounded finite-frequency blackout data.


## L. Structural recovery and uniform entropy estimation

### Model and statement

Retain the same independently thinned labelled-event experiment. Take three known states, observe both directions of pairs {1,2} and {2,3}, and set every selected detection efficiency to 1/2. Every state is incident to a detector, so the one-frequency reconstruction theorem applies. For 0< epsilon<=1, define

\[
Q_\epsilon=\begin{pmatrix}
-2&1&1\\
1&-2&1\\
\epsilon&1&-1-\epsilon
\end{pmatrix}.
\]

All physical off-diagonal rates are positive. Every exit rate is at most 2, the number of states is fixed, and the selected detected rates are all 1/2. Its stationary row and state-level entropy production are

\[
\pi_\epsilon=\left(\frac{1+2\epsilon}{3(2+\epsilon)},\frac13,
\frac1{2+\epsilon}\right),\qquad
\sigma_\epsilon=\frac{1-\epsilon}{3(2+\epsilon)}\log\frac1\epsilon. \tag{A.L.1}
\]

In particular every stationary mass is at least 1/6. The same raw record would identify every fixed positive epsilon with unlimited data. Nevertheless, for every fixed finite observation time T>0, every real-valued estimator of sigma based on that entire record has infinite worst-case absolute risk and infinite worst-case squared risk over this family.

This result also holds if the statistician is given the complete physical state trajectory, because the proof bounds the more informative experiment. It therefore does not arise from an avoidable choice of moment estimator or an unobserved state-count ambiguity.

### Proof

Direct multiplication verifies \(\pi_\epsilon Q_\epsilon=0\) and \(\pi_\epsilon\mathbf1=1\). The directed stationary currents around the cycle \(1\to3\to2\to1\) all equal

\[
J_\epsilon=\frac{1-\epsilon}{3(2+\epsilon)}.
\]

The product of rate ratios around this cycle is \(1/\epsilon\); the stationary-mass ratios telescope. Summing the three edge contributions yields (A.L.1).

Let \(\mathbb P^T_\epsilon\) be the stationary full physical path law on [0,T]. For two parameters epsilon and delta, the stationary rows differ only in coordinates 1 and 3. Since the derivative of \(\pi_{\epsilon,1}\) is \(1/(2+\epsilon)^2\),

\[
\|\pi_\epsilon-\pi_\delta\|_{\rm TV}\le\tfrac14|\epsilon-\delta|.
\]

Couple the initial states maximally. On a common state, use the same clocks for all equal transitions and one extra clock of rate \(|\epsilon-\delta|\) for the differing 3->1 transition, active only at state 3. Until that extra clock rings the two physical paths agree. Thus

\[
\|\mathbb P^T_\epsilon-\mathbb P^T_\delta\|_{\rm TV}
\le(T+\tfrac14)|\epsilon-\delta|. \tag{A.L.2}
\]

Independent marked thinning is a common observation channel, so the detected path laws obey the same bound. Take delta=epsilon^2 and epsilon down to zero. Their path total variation tends to zero, whereas

\[
\sigma_{\epsilon^2}-\sigma_\epsilon
=\left(\tfrac16+o(1)\right)\log(1/\epsilon)\longrightarrow\infty. \tag{A.L.3}
\]

For any two target values separated by D and any estimator, thresholding the estimate at their midpoint constructs a test. The two error probabilities sum to at least 1-TV. On a wrong test decision at least one absolute error is at least D/2. Therefore the larger absolute risk is at least \(D(1-\mathrm{TV})/4\), and the larger squared risk at least \(D^2(1-\mathrm{TV})/8\). Apply this to (A.L.2)-(A.L.3) and let epsilon tend to zero. QED.

### Consequence for honest finite-record upper confidence bounds

Fix \(0<\alpha<1\). Suppose \(U(Y)\in\mathbb R\cup\{+\infty\}\) is an upper confidence bound satisfying

\[
\Pr_\epsilon\{U(Y)\ge\sigma_\epsilon\}\ge1-\alpha
\quad\text{for every }0<\epsilon\le1.
\]

Define the limiting irreducible chain \(Q_0\) by setting epsilon=0. It is used only as an analytical limit and is not asserted to belong to the strictly positive parameter class. Equation (A.L.2) remains valid relative to this limit. For any finite M, choose a sequence epsilon tending to zero with sigma_epsilon>=M. Transferring the coverage probability by total variation shows \(\Pr_0\{U\ge M\}\ge1-\alpha\). Let M tend to infinity to obtain

\[
\Pr_0\{U=+\infty\}\ge1-\alpha.
\]

For each positive epsilon, transfer once more:

\[
\Pr_\epsilon\{U=+\infty\}
\ge1-\alpha-(T+\tfrac14)\epsilon. \tag{A.L.4}
\]

The lower bound is interpreted as zero when its right side is negative. This theorem quantifies the practical need for a positive reverse-rate floor, an affinity bound or another physical restriction before reporting a uniform finite upper interval for dissipation. It does not forbid pointwise consistent estimation or a finite upper bound justified on a stated positive compact class.

### Contribution boundary

The singularity of relative entropy near a vanishing reverse probability and the two-point testing method are classical. Bu et al. [13, Theorem 1] already prove infinite finite-sample minimax quadratic risk for unrestricted finite-alphabet KL-divergence estimation. The present result gives a continuous-time three-state realization with the stated kinetic and observation constraints, and the explicit upper-confidence consequence (A.L.4). The concrete result here is an exact three-state instance inside the fully endpoint-covered, independently thinned model: fixed state count, bounded exit speed, nonvanishing stationary masses, constant nonzero detection efficiency and full-generator structural identifiability coexist with infinite finite-time uniform entropy risk. It separates this finite-statistics obstruction from the exact two-blind-state same-law obstruction. No claim of a new general impossibility method is made.


## References and access scope

[1] A. M. Maier, B. Haesler and U. Seifert. Compensating Random Transition-Detection Blackouts in Markov Networks. *Physical Review Letters* **136**, 247101 (2026). DOI: [10.1103/p8yf-12yz](https://doi.org/10.1103/p8yf-12yz). Published full PDF, equations (2)-(6) and concluding perspective checked.

[2] D. Duffie and P. Glynn. Estimation of Continuous-Time Markov Processes Sampled at Random Time Intervals. *Econometrica* **72**(6), 1773-1808 (2004). DOI: [10.1111/j.1468-0262.2004.00553.x](https://doi.org/10.1111/j.1468-0262.2004.00553.x). Author-hosted full text; state-dependent Cox observations and resolvent identification examined.

[3] P. Metzner, E. Dittmer, T. Jahnke and Ch. Schuette. Generator estimation of Markov jump processes. *Journal of Computational Physics* **227**(1), 353-375 (2007). DOI: [10.1016/j.jcp.2007.07.032](https://doi.org/10.1016/j.jcp.2007.07.032). Publisher abstract, introduction and resolvent-section extracts checked; complete published text not obtained.

[4] R. Weiss and B. Nadler. Learning Parametric-Output HMMs with Two Aliased States. *Proceedings of ICML*, PMLR **37**, 635-644 (2015). [Official proceedings paper](https://proceedings.mlr.press/v37/weiss15.pdf). Section 4.2, Lemma 2 and Equation (9) checked. This supplies prior context for hidden similarities, not a premise used without proof.

[5] J. Ehrich. Tightest bound on hidden entropy production from partially observed dynamics. *Journal of Statistical Mechanics: Theory and Experiment*, 083214 (2021). DOI: [10.1088/1742-5468/ac150e](https://doi.org/10.1088/1742-5468/ac150e). [Author manuscript](https://arxiv.org/pdf/2105.08803), v2, Sections 4-5 checked; formal published version not compared word for word.

[6] J. H. Fritz, B. Ertel and U. Seifert. Entropy estimation for partially accessible Markov networks based on imperfect observations: Role of finite resolution and finite statistics. *Physical Review E* **111**, 044106 (2025). DOI: [10.1103/PhysRevE.111.044106](https://doi.org/10.1103/PhysRevE.111.044106). Publisher metadata and the full author manuscript arXiv:2412.04102v2 checked; the finite-resolution and finite-statistics discussion concerns other estimators.

[7] X. Zhao, D. E. Makarov and A. Godec. Towards Markov-state holography. *New Journal of Physics* **27**, 125002 (2025). DOI: [10.1088/1367-2630/ae24a2](https://doi.org/10.1088/1367-2630/ae24a2). Revised author manuscript Section 2.1 and memory-inference setting examined; the data discard waiting times.

[8] J. Gu. Excursion-Resolved Thermodynamic Inference without Observing Reverse Transitions. [arXiv:2609.39205](https://arxiv.org/abs/2609.39205), 2026. Version 2 full PDF obtained and examined: pp. 1-4 and End Matter, in particular Eqs. (3), (4), (9) and (31), source--target closure, perfect selected-edge detection, the one-hidden-state case and finite-statistics limitations. It is a preprint, not a verified peer-reviewed publication.

[9] Xiang, Zhou, Deng and Yang. Identifying the generator matrix of a stationary Markov chain using partially observable data. *Chaos* **34**, 023132 (2024). DOI: [10.1063/5.0156458](https://doi.org/10.1063/5.0156458). Metadata and abstract only; precise theorem comparison remains limited.


[10] R. Bebon and A. Godec. Controlling Uncertainty of Empirical First-Passage Times in the Small-Sample Regime. *Physical Review Letters* **131**, 237101 (2023). DOI: [10.1103/PhysRevLett.131.237101](https://doi.org/10.1103/PhysRevLett.131.237101). Publisher abstract and stated finite-sample first-passage scope checked; detailed equivalence to every theorem is not asserted.

[11] G. Pistone and M. P. Rogantin. The algebra of reversible Markov chains. *Annals of the Institute of Statistical Mathematics* **65**, 269-293 (2013). DOI: [10.1007/s10463-012-0368-7](https://doi.org/10.1007/s10463-012-0368-7). Primary published PDF, Section 2.5 and Theorem 1 checked for the algebraic cycle criterion.

[12] F. P. Kelly. *Reversibility and Stochastic Networks*. Wiley, 1979. Chapter 1. [Author-hosted text](https://www.statslab.cam.ac.uk/~fpk1/BOOKS/kelly_book.html). Standard background for reversibility; the needed finite-state criterion is proved in Section C1.


[13] Y. Bu, S. Zou, Y. Liang and V. V. Veeravalli. Estimation of KL Divergence: Optimal Minimax Rate. *IEEE Transactions on Information Theory* **64**(4), 2648-2674 (2018). DOI: [10.1109/TIT.2018.2805844](https://doi.org/10.1109/TIT.2018.2805844). [Author manuscript](https://arxiv.org/pdf/1607.02653), v4; model, Theorem 1 and Section II proof checked.
