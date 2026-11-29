---
title: "Observation noise and startup information in the stimulation cost of hidden dissipation"
subtitle: "Uniform composite testing frontiers for a calibrated inhibitory circuit"
date: "29 November 2026"
---

# Abstract

We ask how much controlled input is needed to detect hidden entropy production when all passive records have the same law and the measured signal is noisy. The model is a complete class of two-node linear diffusions with positive damping, strictly inhibitory cross couplings, calibrated independent diffusion, and one forced and observed coordinate. A bound \(G\) on squared cross couplings and a target entropy-production rate \(s\) define the unknown alternative class. The controller sees only \(dY_t=X_tdt+\sqrt{2\eta}\,dV_t\) on \([0,T]\); it has neither a passive prehistory nor an initial state reading. Both testing errors are bounded by \(\varepsilon\), and the stimulus obeys a hard pathwise quadratic budget.

We obtain matching lower and constructive upper bounds, including all admissible observation feedback in the lower bounds. With \(z=\Phi^{-1}(1-\varepsilon)\), \(\kappa^2=\lambda^2+1/\eta\), and a causal filter \(L_w\) fixed by the sensor's initialization, the short-hidden-window budget is asymptotic to \(8\eta z^2/(s^2\|L_wJ\|^2)\), uniformly over simultaneous sensor scalings. In the fast-hidden regime it is asymptotic to
\[
 \frac{2z^2}{25}\frac{G^2}{s^4}\,
 \eta(\kappa^2+k_w^2),
 \qquad k_w\cot(k_wT)=-w(0),\quad \pi/2<k_wT<\pi.
\]
The latter identifies the exact sensor and finite-duration multiplier of the inverse-fourth-power threshold cost. In the detector-limited short-window regime the duration cost changes from the ideal-observation \(T^{-2}\) law to a \(T^{-4}\) law. Its sharp constant depends continuously on the initially unknown offset; neglecting that uncertainty can underestimate the cost by a factor approaching \(2.5306847\). An explicitly additional calibrated initial reading can also reduce the fast-regime stimulation cost by a factor approaching four. These are comparisons between stated observation protocols, not claims that instrumentation or initialization is free. We retain the complete ideal-observation results as a reference and give constant-coefficient spectral problems for all new coefficients. The full intermediate finite-parameter composite optimum, uncertain calibration, and total apparatus thermodynamics remain outside the conclusions.

# 1. A resource question with an explicit observation channel

## 1.1 Scientific question

A scalar stationary Gaussian record can look reversible even when a larger source is irreversible [1]. Compatible-realization optimization makes that ambiguity explicit [2], and complete response/covariance information does not remove every calibrated ambiguity in larger realization classes [3]. Timescale separation can conceal dissipation behind a small visible response violation [4]. These facts motivate a different question once an intervention is identifiable in a specified class: what is the necessary and attainable experimental input budget at a prescribed probability of error?

Measurement noise changes that question twice. It attenuates the forced response relative to the observation covariance, and it determines how quickly the unknown initial signal can be learned. Treating a filtered signal as if its initial state were already known can therefore give a wrong sharp cost even when its long-time noise spectrum is correct. We analyze both effects while preserving the same hidden alternative class and the same finite observation window. A deterministic design independent of the unknown mechanism must attain the composite upper bound; optimizing a different stimulus for every alternative would only furnish a lower bound.

## 1.2 Contribution and retained reference problem

Sections 2–8 retain the complete ideal-observation benchmark: the passive-equivalence chart, calibrated entropy and coupling formulas, feedback-inclusive simple-pair cost, exact resource minimizer, finite composite bounds, and two sharp limits. Their correct conclusions are not replaced by the noisy-observation extension. In these sections \(X\) is observed directly and \(\mathcal E_\varepsilon\) denotes that reference experiment. The scalar reference process called \(Y\) in (2.2) is unrelated to the sensor output introduced in Section 9.

Sections 9–13 give the extension. The main protocol observes only an integrated signal plus independent Gaussian white sensor noise, starting at time zero with no reading of \(X_0\). A second, explicitly different protocol adds a finite-noise reading of \(X_0\). A common causal whitening argument reduces both experiments, including nonlinear observation feedback, to the same family of Volterra response defects. Two positive-operator designs then give matching bounds over the entire continuous nuisance class. The resulting contribution consists of:

- a short-hidden-window minimax law uniform in arbitrary sensor scalings, with a constant-coefficient fourth-order problem for its coefficient;
- a continuous startup-uncertainty transition and its sharp two endpoint constants in the detector-limited short-window regime;
- a uniform fast-hidden minimax law with an explicit sensor multiplier and a sharp factor-four comparison between the two initialization protocols.

The inherited ideal-observation coefficient is \(2z^2/25\). Its fourth power in \(s^{-1}\) comes from constrained optimization of the hidden response, followed by the classical Gaussian square law. The new sensor multipliers and startup transitions describe when the same thermodynamic threshold requires substantially different interventions under different specified readouts. The results concern necessary and attainable stimulation budgets, not a new definition of thermodynamic dissipation.

## 1.3 Closest work and boundaries of the claim

The completion perspective and exact passive ambiguity in [2,3] are prior work. Proposition 2.1 specializes that perspective and is not presented as a new universal hiding mechanism. Wang et al. [4] analyze the relation between hidden dissipation and visible fluctuation-response violations under timescale separation. Our quantified target is instead the worst-case testing error of a finite input experiment under a coupling constraint. The ordinary peak-energy Gaussian feedback principle is established by Shepp et al. [5]; Kalman–Bucy filtering [8], covariance-weighted response discrimination [12,13], and Gaussian composite testing [14] are tools, not new methods claimed here.

Bi and Calhoun [6] treat a different passive two-channel cross-spectral geometry. Nicoletti et al. [7] analyze information and dissipation with partially observed fluctuating signals. Their published model and finite-observation conclusions rule out any broad claim that noisy biochemical readout is new. Gingrich et al. [10] explicitly analyze measurement noise, finite sampling and memory in entropy inference. Fritz et al. [11] study imperfect observations of partially accessible Markov networks. Decision-theoretic thermodynamic lower bounds [17] and finite-resolution dissipative scaling [18] also predate this work. Our contribution must therefore be assessed at the level of the matched active-input resource laws for the unchanged constrained alternative class, rather than at the level of adding noise or solving a filter.

The nonlinear dependence of the constant on startup information is an experimental-design conclusion. The ordinary cantilever and centered-double-integration eigenvalues used to express it are classical spectral quantities. Neither their numerical values nor their characteristic equations are offered as independent mathematical discoveries. Likewise, an optimal singular-vector input for a known Gaussian pair is established methodology [12,13]; the nontrivial quantifier here is one design and one test that work uniformly over all admissible hidden rates and entropy rates, with a lower bound allowing every admissible feedback competitor.

The comparison is limited to the primary materials actually inspected. Formal publication metadata, inspected sections and access limitations are recorded in the references and accompanying source audit. No worldwide priority certificate, external peer review, experimental validation or formal verification is asserted.

## 1.4 Units and observation resources

Both state coordinates are even under reversal and have independently calibrated unit diffusion. The path entropy-production rate is \(\sigma\), its target threshold is \(s\), and \(G\) bounds only the sum of squared cross-coupling coefficients. The stimulus budget is \(E=\int u^2dt\) in those coordinates. For a known physical diffusion \(D\), a consistently transformed scalar forcing has normalized budget \(\int u_{\rm phys}^2dt/D\). A heat, electrical energy or metabolic interpretation requires an additional physical calibration; it cannot be inferred from the word “budget.”

In Section 9 the sensor intensity \(\eta\) has units of time squared, so \(\eta\lambda^2\), \(\kappa T\), \(\eta/T^2\), and \(a=2\eta\lambda/T\) are dimensionless. A sensor is observed on exactly \([0,T]\), and all policies satisfy a pathwise, rather than expected, energy cap. No post-stimulus tail or passive prehistory is included. The additional initial sample in the second protocol is a separate observation resource whose acquisition cost is not included in stimulation energy. This distinction is essential to the protocol comparisons.


# 2. The complete calibrated same-output model class

Let \(X\) and \(Z\) be real fluctuation coordinates, both even under time reversal. The physical calibration fixes independent diffusion coefficients equal to one:
\[
 \begin{pmatrix}dX_t\\dZ_t\end{pmatrix}
 =
 -A\begin{pmatrix}X_t\\Z_t\end{pmatrix}dt
 +\begin{pmatrix}u_t\\0\end{pmatrix}dt
 +\sqrt2\,dW_t,\qquad
 A=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
 \tag{2.1}
\]
We require \(a,b,c,d>0\) and \(ad>bc\). Thus \(-A\) is Hurwitz and both inter-population interactions are inhibitory. Coordinates represent deviations about a baseline; (2.1) is not a nonnegative spiking or firing-rate process. The phrase “dissipation” below means the stationary all-even path entropy-production rate of this calibrated stochastic model.

At time zero the unforced two-coordinate process is initialized in its stationary Gaussian law. A controller observes only \(X\), with continuous noiseless readout, and applies an additive force only to \(X\). It may use an independent random seed. An admissible policy is nonanticipative, has a well-defined controlled law, and satisfies the stipulated energy constraint.

Fix \(\lambda>0\). The passive reference is
\[
 dY_t=-\lambda Y_tdt+\sqrt2\,dB_t,\qquad
 Y_0\sim N(0,1/\lambda).
 \tag{2.2}
\]
The active reference adds the same policy \(u\) to its drift.

**Equilibrium-null interpretation (classical fluctuation-dissipation theory).**
The null may include every finite-dimensional stable all-even equilibrium OU realization with calibrated identity diffusion, collocated observed input/output \(e_1\), and the same passive covariance \(C_X(t)=e^{-\lambda t}/\lambda\), not merely a physically one-dimensional source. Detailed balance implies a symmetric positive drift \(A\) and covariance \(A^{-1}\). Its response obeys
\[
 R(t)=e_1^Te^{-At}e_1=-C_X'(t)=e^{-\lambda t}.
\]
Equivalently, the positive spectral mixture for this single exponential forces \(Ae_1=\lambda e_1\); the observed coordinate therefore decouples and obeys the reference scalar controlled OU under every admissible feedback. Thus these equilibrium realizations define the same observed statistical experiment. This does not cover unknown diffusion calibration, odd time-reversal variables, unmodeled detector memory, or equilibrium nulls with a different passive law. The fluctuation-dissipation identity is background, not a new claim.

**Proposition 2.1 (complete same-passive-law class).**
Among the stable matrices in (2.1), the unforced scalar output \(X\) has exactly the stationary path law (2.2) if and only if there exist \(\mu,d\) with
\[
 \mu>d>\lambda,\quad
 a=\lambda+\mu-d,\quad
 b=\sqrt{\mu^2-d^2},\quad
 c={(d-\lambda)(\mu-d)\over b}.
 \tag{2.3}
\]
The two decay eigenvalues are \(\lambda,\mu\). The deterministic system with input \(e_1\) and output \(e_1^T\) is both controllable and observable.

**Proof.**
The stationary output spectral density is
\[
 S_X(\omega)=
 {2(\omega^2+d^2+b^2)\over
  (ad-bc-\omega^2)^2+(a+d)^2\omega^2}.
 \tag{2.4}
\]
Equality with \(2/(\omega^2+\lambda^2)\) is equivalent to polynomial equality
\[
 (ad-bc-\omega^2)^2+(a+d)^2\omega^2
 =(\omega^2+\lambda^2)(\omega^2+d^2+b^2).
\]
Set \(\mu=\sqrt{d^2+b^2}>d\). Positivity of \(ad-bc\) gives \(ad-bc=\lambda\mu\); the remaining coefficient gives \((a+d)^2=(\lambda+\mu)^2\), hence \(a+d=\lambda+\mu\). Therefore
\(bc=ad-\lambda\mu=(d-\lambda)(\mu-d)\).
Since \(b,c,\mu-d>0\), we have \(d>\lambda\), which proves (2.3). The converse follows by substitution into (2.4). A centered stationary Gaussian law is determined by its covariance, so spectral equality yields equality of all finite-dimensional distributions and of the continuous path laws. The observability matrix has determinant \(-b\), and the controllability matrix has determinant \(-c\), both nonzero. \(\square\)

The exact cancellation mechanism in Proposition 2.1 is used as a benchmark class, not claimed as a new general hidden-entropy principle.

## 2.2 Covariance, entropy production, and physical parameter chart

Put
\[
 r=\mu-d,\qquad
 \alpha={r\over b}=\sqrt{r\over\mu+d},\qquad
 q={r\over\mu}.
 \tag{2.5}
\]
The stationary covariance is
\[
 C={1\over\lambda}
 \begin{pmatrix}
 1&-\alpha\\
 -\alpha&{r+2\lambda\over\mu+d}
 \end{pmatrix},
 \qquad
 \det C={2\over\lambda(\mu+d)}>0.
 \tag{2.6}
\]
Indeed direct multiplication gives \(AC+CA^T=2I\), and the positive determinant together with \(C_{11}>0\) proves positivity. Hurwitz stability makes the stationary covariance unique.

For identity diffusion the standard current-square convention [9] gives the stationary entropy-production rate
\[
 \sigma=\operatorname{tr}(ACA^T)-\operatorname{tr}A
        ={(b-c)^2\over a+d}.
 \tag{2.7}
\]
The first equality is obtained by expanding the Gaussian current-square formula
\(\int\|(-A+C^{-1})x\|^2\,N(0,C)(dx)\), using
\(\operatorname{tr}C^{-1}=\operatorname{tr}A\), itself a consequence of the Lyapunov equation. The second equality can be verified directly in dimension two, or from (2.3),(2.6).

Within (2.3),
\[
 b-c=(\lambda+\mu)\sqrt{r\over2\mu-r},\qquad
 \boxed{\sigma=(\lambda+\mu){r\over2\mu-r}
                    =(\lambda+\mu){q\over2-q}}.
 \tag{2.8}
\]
Consequently each \(\sigma>0\) is realized exactly by choosing
\[
 \mu>\lambda+\sigma,\qquad
 r={2\mu\sigma\over\lambda+\mu+\sigma},\qquad
 d=\mu-r.
 \tag{2.9}
\]
The inequality \(\mu>\lambda+\sigma\) is equivalent to \(d>\lambda\). Thus (2.9) is a complete one-to-one chart for the strict bidirectional class at fixed \(\lambda,\sigma\). In particular
\[
 \sigma<r<2\sigma,\qquad 0<q<1.
 \tag{2.10}
\]

The metric calibration matters. Rescaling the hidden coordinate while keeping its noise declared equal to one would change the physical class and the later coupling budget. No uncalibrated coordinate change is allowed.

# 3. Exact innovations under observed feedback

**Proposition 3.1 (controlled observed law).**
For every admissible output-feedback policy,
\[
 dX_t=(-\lambda X_t+u_t-r(K_\mu u)(t))\,dt+\sqrt2\,dB_t,
 \qquad
 (K_\mu u)(t)=\int_0^t e^{-\mu(t-v)}u_v\,dv,
 \tag{3.1}
\]
where \(B\) is Brownian motion in the observed filtration augmented by the independent controller seed.

**Proof using the controlled Kalman-Bucy filter [8].**
The stationary conditional law of \(Z_0\) given \(X_0\) is Gaussian, with
\[
 m_0=-\alpha X_0,\qquad
 P_0=C_{22}-{C_{12}^2\over C_{11}}={2\over\mu+d}.
\]
The scalar filtering Riccati equation is
\[
 \dot P=-2dP+2-\tfrac12b^2P^2.
\]
The displayed \(P_0\) is its constant positive solution because \(b^2=(\mu-d)(\mu+d)\). The observation gain is
\(-bP_0/2=-\alpha\). Known observation-adapted controls do not alter this covariance equation; this is the standard filtering separation property. Let \(m_t=E[Z_t\mid\mathcal F_t^X]\), including the seed when present. Then
\[
 dX_t=(-aX_t-bm_t+u_t)\,dt+\sqrt2\,dB_t,\qquad
 dm_t=(-cX_t-dm_t)\,dt-\alpha\sqrt2\,dB_t.
\]
For \(w_t=m_t+\alpha X_t\), the noise terms cancel. The identities
\(d+\alpha b=\mu\) and \(c+\alpha a=\alpha\mu\) give
\[
 dw_t=-\mu w_tdt+\alpha u_tdt,\qquad w_0=0.
\]
Therefore \(m_t=-\alpha X_t+\alpha(K_\mu u)(t)\). Substitution and \(a-r=\lambda,\ b\alpha=r\) yield (3.1). \(\square\)

The conditional hidden distribution is Gaussian even for nonlinear feedback. The unconditional controlled state generally is not. This distinction should be retained.

# 4. Finite-horizon simple experiments

## 4.1 The Volterra gain

For \(\mu,T>0\), let \(k=k(\mu,T)\) be the unique solution
\[
 k\cot(kT)=-\mu,\qquad {\pi\over2}<kT<\pi.
 \tag{4.1}
\]

**Proposition 4.1.**
\[
 \|K_\mu\|_{L^2(0,T)\to L^2(0,T)}
 ={1\over\sqrt{\mu^2+k^2}}.
 \tag{4.2}
\]
All nonzero maximizers are multiples of
\[
 u_*(t)=k\cos(kt)+\mu\sin(kt).
 \tag{4.3}
\]

**Proof.**
Writing \(y=K_\mu u\) identifies \(L^2\) inputs with \(H^1\) functions satisfying \(y(0)=0\), via \(u=y'+\mu y\). Integration by parts gives
\[
 \int_0^T u^2
 =\mu^2\int_0^Ty^2+\int_0^T(y')^2+\mu y(T)^2.
\]
The lowest Robin-Dirichlet eigenvalue of the last quadratic form is \(k^2\). This may be shown directly by minimizing the coercive Rayleigh quotient, giving
\(-y''=k^2y,\ y(0)=0,\ y'(T)+\mu y(T)=0\).
Its first eigenfunction is \(\sin kt\), positive in \((0,T)\); the first root is precisely (4.1). All further roots give larger quotients. Hence (4.2) and (4.3). Equivalently, for smooth \(y\) with \(y(0)=0\), the ground-state identity is
\[
 \int_0^T(y')^2+\mu y(T)^2-k^2\int_0^Ty^2
 =\int_0^T\sin^2(kt)\left[\frac d{dt}\frac{y(t)}{\sin(kt)}\right]^2dt\ge0.
\]
At zero the boundary term tends to zero, and the terminal term uses \(k\cot(kT)=-\mu\). Density extends the inequality to the stated \(H^1\) class; equality gives scalar multiples of \(\sin(kt)\). \(\square\)

Define
\[
 \gamma(\mu,T)={\mu\over\sqrt{\mu^2+k(\mu,T)^2}}\in(0,1).
 \tag{4.4}
\]
Then \(\gamma\to1\) if \(\mu T\to\infty\), while \(kT\to\pi/2\) if \(\mu T\to0\).

## 4.2 Likelihood and the exact simple-pair error

The null active observed process is
\(dX=(-\lambda X+u)dt+\sqrt2\,dB\).
The alternative is (3.1). Both begin with the same observed initial law. The same policy functional and same independent seed distribution are used under both hypotheses.

Under a **pathwise** energy cap
\[
 \int_0^T u_t^2dt\le E\quad\text{almost surely under each hypothesis},
 \tag{4.5}
\]
Girsanov gives likelihood bracket
\[
 Q_T={r^2\over2}\int_0^T(K_\mu u)^2dt
 \le V:={Er^2\over2(\mu^2+k^2)}.
 \tag{4.6}
\]
All relevant exponential martingales are true martingales because this quadratic variation is bounded. The maximal KL divergence is \(V/2\).

**Proposition 4.2 (exact simple-pair error).**
The minimum equal-prior Bayes error over all admissible feedback policies and tests under (4.5) is
\[
 \boxed{p_*(E;\lambda,\mu,\sigma,T)
 =\Phi\left(-{r\sqrt E\over2\sqrt{2(\mu^2+k^2)}}\right)}.
 \tag{4.7}
\]
A normalized deterministic stimulus (4.3) attains it, and its two conditional errors are equal. In particular the same value is the minimum maximal conditional error for this known simple pair. For \(0<\varepsilon<1/2\), with \(z_\varepsilon=\Phi^{-1}(1-\varepsilon)\),
\[
 \boxed{E_{\varepsilon,\mathrm{pair}}
 ={8z_\varepsilon^2(\mu^2+k^2)\over r^2}
 ={8z_\varepsilon^2\over q^2\gamma(\mu,T)^2}.}
 \tag{4.8}
\]

**Proof of the feedback lower bound.**
Use the convention that under the null the log likelihood is
\(L_T=M_T-Q_T/2\), where \(M\) is a continuous martingale with bracket \(Q\). Enlarge the experiment after time \(T\) by an auxiliary conditionally Gaussian observation. Under the null its log-likelihood increment, conditional on the original observed path, is
\(N(-(V-Q_T)/2,V-Q_T)\); under the alternative it is
\(N(+(V-Q_T)/2,V-Q_T)\). These are a valid pair of probability kernels with likelihood ratio equal to the exponential of that increment.

Represent the auxiliary null increment using an independent Brownian interval with amplitude \(\sqrt{V-Q_T}\). The total continuous martingale has deterministic terminal bracket \(V\). Its moment generating function is that of \(N(0,V)\): the bounded-bracket exponential-martingale identity holds for every real exponential parameter. Thus the augmented log likelihood is \(N(-V/2,V)\) under the null, and exponential tilting gives \(N(V/2,V)\) under the alternative. The augmented experiment has Bayes error \(\Phi(-\sqrt V/2)\). Discarding its auxiliary data cannot lower the error, proving the bound. For deterministic (4.3), \(Q_T=V\), and the original log likelihood already has exactly these normal laws, proving attainment. \(\square\)

This Gaussian peak-energy no-feedback advantage is an application of a classical principle, prominently Shepp-Wolf-Wyner-Ziv (1969). The present work should not count Proposition 4.2's generic feedback argument as an independent original discovery.

**Expected-energy boundary.** The proofs and exact testing formula use a hard pathwise cap. No identical Bayes-error assertion is made under the weaker condition that only the expected input budget is bounded.


# 5. A uniform, physically calibrated parameter constraint

Throughout this section the diffusion of both coordinates is the identity, the observation is the first coordinate, and the applied input enters that same coordinate with unit calibration. A diagonal rescaling of the hidden coordinate changes its noise intensity and is therefore not an admissible relabeling. Within the two-coordinate model the remaining hidden orthogonal change is a sign; it preserves the squared-coupling quantity
\[
 K=b^2+c^2.
\]
This quantity is a calibrated bound on cross-coupling coefficients. It is not a claim about the number of synapses, ATP consumption, dissipated heat in an amplifier, or the total fabrication cost of a circuit.

Fix \(\lambda,G,s,T>0\). The alternative class consists of all members of the family in Section 2 with
\[
 \sigma\ge s,\qquad K\le G .
 \tag{5.1}
\]
The entire passive output law is the same for all alternatives and the null. No passive data, even knowledge of the complete passive law, distinguishes them. The task is to decide whether the *controlled* output follows the compatible equilibrium law or one of (5.1).

## 5.1 Exact resource geometry

**Proposition 5.1 (feasibility and least response amplitude).** The alternative class is nonempty if and only if
\[
 G>s(2\lambda+s).
 \tag{5.2}
\]
Assume (5.2). For each fixed entropy rate \(\sigma>0\), write
\[
 r=\frac{2\mu\sigma}{\lambda+\mu+\sigma},\qquad
 K_\sigma(\mu)
   =\sigma(\lambda+\mu)+2r(\mu-\lambda-r).
 \tag{5.3}
\]
On the domain \(\mu>\lambda+\sigma\), \(K_\sigma\) is strictly increasing, has lower limit \(\sigma(2\lambda+\sigma)\), and tends to infinity. Let \(M=\mu_G(s)\) be the unique solution of
\[
 K_s(M)=G,\qquad M>\lambda+s,
 \tag{5.4}
\]
and put
\[
 q_*=\frac{2s}{\lambda+M+s}.
 \tag{5.5}
\]
Then
\[
 \min_{\sigma\ge s,\;K\le G}q=q_*.
 \tag{5.6}
\]
The minimizer is uniquely \(\sigma=s,\mu=M\) within the positive inhibitory parametrization.

*Proof.* The identity \(K=(b-c)^2+2bc\), the entropy identity
\((b-c)^2=\sigma(\lambda+\mu)\), and \(bc=r(\mu-\lambda-r)\) prove (5.3).
For fixed \(\sigma\),
\[
 r'=\frac{2\sigma(\lambda+\sigma)}
              {(\lambda+\mu+\sigma)^2}<\frac12.
\]
Both \(r\) and \(v=\mu-\lambda-r\) are positive, \(r'>0\), and
\(v'=1-r'>0\). Thus \(K_\sigma'=\sigma+2r'v+2rv'>0\).
At the excluded endpoint \(\mu\downarrow\lambda+\sigma\), \(r\to\sigma\) and \(v\to0\), giving the stated lower limit. At infinity \(r\to2\sigma\) and \(K_\sigma(\mu)\sim5\sigma\mu\). Since \(\sigma(2\lambda+\sigma)\) increases with \(\sigma\), (5.2) follows, including its strictness. The equality case in (5.2) would require a zero coupling, outside the model class.

It remains to prove the minimization over unknown \(\sigma\); fixing \(\sigma=s\) without justification would not suffice. For fixed \(q\), the same model can be written
\[
 \mu=\frac{\sigma(2-q)}q-\lambda,\qquad
 K=q(2-q)\mu^2+
       \frac q{2-q}\big[(1-q)\mu-\lambda\big]^2 .
 \tag{5.7}
\]
Its domain is \(0<q<1\), \(\mu>\lambda/(1-q)\), equivalently
\(\sigma>\lambda q/(1-q)\). Both terms in (5.7) strictly increase with
\(\mu\) on this domain. Hence \(K\) strictly increases with \(\sigma\)
at fixed feasible \(q\).

Now \(q_*<s/(\lambda+s)\). If a feasible alternative had \(q<q_*\),
then \(\sigma=s\) would also be feasible for that \(q\), and (5.7) gives
\(K(q,\sigma)\ge K(q,s)\). At fixed \(s\), decreasing \(q\) increases
\(\mu\), so strict monotonicity in (5.3) gives \(K(q,s)>G\), a contradiction.
At \(q=q_*\), a value \(\sigma>s\) would also violate \(K\le G\).
The displayed candidate attains the minimum. \(\square\)

In particular, the possible entropy rates under a fixed \(G\) form exactly
\[
 0<\sigma<\sqrt{\lambda^2+G}-\lambda.
 \tag{5.8}
\]
The upper endpoint is a supremum, not an attainable bidirectionally coupled model. Also every admissible alternative obeys
\[
 \mu<\frac Gs,\qquad r>\sigma\ge s,\qquad
 q>\frac{\sigma}{\mu}\ge\frac s\mu .
 \tag{5.9}
\]
These inequalities use \(\mu>\lambda+\sigma\) and \(K>\sigma(\lambda+\mu)\).

## 5.2 What is minimized

A policy uses the measured path and an optional independent random seed. It applies a predictable, well-posed input on exactly \([0,T]\). The same policy functional is used under every hypothesis. Its admissibility includes the hard, pathwise constraint
\[
 \int_0^T u_t^2\,dt\le E
 \tag{5.10}
\]
under all hypotheses. Tests use the observed path, the realized input, and the seed by time \(T\). There is no uncharged observation tail after \(T\), no direct access to the hidden coordinate, and no control of a model coefficient.

Let \(\mathcal E_\varepsilon(\lambda,G,s,T)\) be the infimum of budgets
\(E\) for which one such policy and one test \(\varphi\in\{0,1\}\) have
\[
 P_0(\varphi=1)\le\varepsilon,\qquad
 \sup_{\theta\in\Theta(\lambda,G,s)}P_\theta(\varphi=0)\le\varepsilon,
 \qquad 0<\varepsilon<\frac12 .
 \tag{5.11}
\]
The null observation experiment is the controlled scalar OU law in Section 3; equivalently it is the class of calibrated equilibrium completions described in Section 2. The alternative nuisance parameters are unknown to the policy and test. Set \(z_\varepsilon=\Phi^{-1}(1-\varepsilon)>0\).

The following bounds solve the two limiting regimes while keeping the entire finite-horizon composite problem explicit.

# 6. Finite-horizon bounds for every admissible feedback policy

Define
\[
 h(x)=1-\frac{1-e^{-x}}x=\int_0^1(1-e^{-xt})\,dt,\qquad x>0 .
 \tag{6.1}
\]
It is positive and strictly increasing, \(h(x)\sim x/2\) as \(x\downarrow0\), and \(h(x)\to1\) as \(x\to\infty\). Moreover
\[
 \frac{h(x)}x
  =\int_0^1\int_0^1t e^{-xtv}\,dv\,dt
 \tag{6.2}
\]
is strictly decreasing. These are elementary integral comparisons, not asymptotic assumptions on the unknown model.

Let \(k(\mu,T)\) denote the unique root from Section 4, and abbreviate
\[
 k_M=k(M,T),\quad
 \gamma_M=\frac M{\sqrt{M^2+k_M^2}},\quad
 \mu_0=\lambda+s,\quad k_0=k(\mu_0,T).
\]

**Theorem 6.1 (constructive finite-horizon minimax bounds).** Under (5.2),
\[
 \mathcal E_\varepsilon\ge
 \max\left\{
 \frac{8z_\varepsilon^2}{q_*^2\gamma_M^2},
 \frac{8z_\varepsilon^2(\mu_0^2+k_0^2)}{s^2}
 \right\},
 \tag{6.3}
\]
and
\[
 \mathcal E_\varepsilon\le
 \min\left\{
 \frac{8z_\varepsilon^2}
      {q_*^2h(sT/q_*)^2},
 \frac{2\pi^2z_\varepsilon^2}{s^2T^2}
          \exp\!\left(\frac{2GT}s\right)
 \right\}.
 \tag{6.4}
\]
Both upper bounds use deterministic stimuli. All lower bounds allow the complete feedback class in (5.10)-(5.11).

*Proof of the lower bounds.* Any test satisfying (5.11) has equal-prior error at most \(\varepsilon\) against each individual alternative. The exact simple-pair bound of Section 4, applied to \(\sigma=s,\mu=M\), therefore gives the first term of (6.3). For the second, use \(\sigma=s\) and let \(\mu\downarrow\lambda+s\) through strictly feasible models. The strict inequality (5.2) guarantees such models satisfy \(K_s(\mu)<G\). Their \(r\) tends to \(s\), and continuity of the Robin root gives the second term. The boundary model is used only as a limit of admissible alternatives.

*Constant-stimulus construction.* Set \(u_t=\sqrt{E/T}\) and compute the observable statistic
\[
 Z_T=\frac{X_T-X_0+\lambda\int_0^T X_t\,dt-\int_0^T u_t\,dt}
              {\sqrt{2T}} .
 \tag{6.5}
\]
By the innovation equation, \(Z_T\) is \(N(0,1)\) under the null and is
\[
 N\!\left(-\sqrt{\frac E2}\,q\,h(\mu T),\,1\right)
 \tag{6.6}
\]
under an alternative. Thus no hidden parameter is needed to compute it.

Uniformly over the entire alternative class,
\[
 qh(\mu T)\ge q_*h(sT/q_*).
 \tag{6.7}
\]
If \(\mu\ge s/q_*\), use \(q\ge q_*\) and monotonicity of \(h\).
If \(\mu<s/q_*\), use \(q>s/\mu\) from (5.9) and decreasing
\(h(x)/x\):
\[
 qh(\mu T)\ge \frac s\mu h(\mu T)
              \ge q_*h(sT/q_*).
\]
This argument is uniform in both unknown parameters and does not assume that the least-\(q\) model is exactly least favorable at finite \(T\).

Put \(L=q_*h(sT/q_*)\). The test
\(\varphi=1\) when \(Z_T<-\sqrt{E/2}\,L/2\) has both errors at most
\(\Phi(-\sqrt E\,L/(2\sqrt2))\). Setting this bound to \(\varepsilon\)
gives the first upper bound in (6.4).

*Short-stimulus construction.* Write \(J=K_0\) for ordinary integration,
\((Ju)(t)=\int_0^t u_v\,dv\); here the subscript zero is a kernel rate,
not the symbol \(\mu_0\). Choose
\[
 u_t=\sqrt{\frac{2E}T}\cos\!\left(\frac{\pi t}{2T}\right),\qquad
 g(t)=(Ju)(t).
 \tag{6.8}
\]
Then \(u,g\ge0\), \(\int u^2=E\), and
\(\|g\|_2^2=4ET^2/\pi^2\). The alternative forcing defect satisfies
\[
 r(K_\mu u)(t)\ge s\,e^{-GT/s}\,g(t)
 \tag{6.9}
\]
because \(r\ge s\) and \(\mu<G/s\). The statistic
\[
 Z_g=\frac{\int_0^Tg(t)
       \{dX_t+\lambda X_t\,dt-u_t\,dt\}}{\sqrt2\,\|g\|_2}
 \tag{6.10}
\]
is a standard normal under the null. Under every alternative its mean is at most
\(-s e^{-GT/s}\|g\|_2/\sqrt2\), and its variance is one. The integral has a deterministic smooth weight and is measurable from the continuously observed path; it may equivalently be computed by integration by parts.

Thresholding halfway between zero and this certified mean gives the second upper bound in (6.4). \(\square\)

The inequalities are deliberately not advertised as an exact formula for the composite minimax problem at every finite parameter value. A finite-duration least favorable model can differ from the model minimizing \(q\). In particular the low-coupling boundary is relevant for very short observations.

# 7. Two sharp experimental regimes

The parameters in the next statements may vary along any sequence satisfying the stated conditions. The target error \(\varepsilon\in(0,1/2)\) is fixed.

**Theorem 7.1 (fast-hidden-rate regime).** If
\[
 \frac{G}{s(\lambda+s)}\longrightarrow\infty,\qquad
 \frac{GT}{s}\longrightarrow\infty,
 \tag{7.1}
\]
then
\[
 \boxed{\quad
 \frac{s^4}{G^2}\,
  \mathcal E_\varepsilon(\lambda,G,s,T)
 \longrightarrow \frac{2}{25}z_\varepsilon^2 .
 \quad}
 \tag{7.2}
\]
The constant stimulus (6.5) and its explicit threshold attain the same leading constant as the lower bound over all feedback policies.

*Proof.* We first justify the scale of \(M\), rather than assuming that the hidden variable is fast. From (5.3) and its definition of \(r\),
\[
 K_s(\mu)-5s\mu
 =s\lambda-\frac{4s\mu(2\lambda+s)}{\lambda+\mu+s}
             -\frac{8s^2\mu^2}{(\lambda+\mu+s)^2}<0
 \tag{7.3}
\]
for \(\mu>\lambda+s\); indeed
\(\mu/(\lambda+\mu+s)>1/2\).
Consequently \(M>G/(5s)\), and the first condition in (7.1) implies
\(M/(\lambda+s)\to\infty\). Directly from (5.3),
\[
 \frac{K_s(M)}{sM}
 =1+\frac\lambda M
   +2\frac rs\left(1-\frac\lambda M-\frac rM\right)
 \longrightarrow5.
\]
It follows that
\[
 M\sim\frac G{5s},\qquad
 r\sim2s,\qquad q_*\sim\frac{10s^2}G.
 \tag{7.4}
\]
The second condition in (7.1) gives \(MT\to\infty\).
Since \(\pi/(2T)<k_M<\pi/T\), we get \(\gamma_M\to1\).
Also \(sT/q_*\sim GT/(10s)\to\infty\), so
\(h(sT/q_*)\to1\). The first lower and upper bounds in Theorem 6.1 therefore have the same limit after multiplication by \(s^4/G^2\), namely \(8z_\varepsilon^2/100\). \(\square\)

Two straightforward instances of (7.1) are fixed \(\lambda,G,T>0\) with
\(s\downarrow0\), and fixed \(\lambda,s,T>0\) with \(G\to\infty\).
The weaker condition \(G/s^2\to\infty\) alone is insufficient. For example,
\(G=c\lambda s\), with fixed \(\lambda>0\) and \(c>2\), satisfies that weaker condition as \(s\to0\), but need not yield a hidden rate asymptotically large compared with \(\lambda\).

The least-response family also satisfies the sharp allocation limits
\[
 \frac{b^2}G\longrightarrow\frac45,\qquad
 \frac{c^2}G\longrightarrow\frac15,\qquad
 \frac bc\longrightarrow2.
 \tag{7.5}
\]
Indeed \(b^2=r(2M-r)\sim4sM\), whereas
\(c^2=r(M-\lambda-r)^2/(2M-r)\sim sM\).
Thus the constant 5 arises from a constrained division of the *same calibrated coupling budget* between the two directions. The fourth power in (7.2) comes from the additional constrained response attenuation \(q_*\asymp s^2/G\), followed by the classical quadratic Gaussian detection cost. Neither the Gaussian square law nor the generic feedback theorem is claimed as new.

**Theorem 7.2 (short-observation regime).** If
\[
 G>s(2\lambda+s),\qquad \frac{GT}s\longrightarrow0,
 \tag{7.6}
\]
then
\[
 \boxed{\quad
 s^2T^2\,\mathcal E_\varepsilon(\lambda,G,s,T)
      \longrightarrow2\pi^2z_\varepsilon^2 .
 \quad}
 \tag{7.7}
\]
The cosine stimulus (6.8) is asymptotically minimax, including against arbitrary admissible feedback competitors.

*Proof.* By feasibility,
\((\lambda+s)T<GT/s\to0\).
Let \(x_0=k(\lambda+s,T)T\). Its defining equation is
\(x_0\cot x_0=-(\lambda+s)T\), with
\(x_0\in(\pi/2,\pi)\). Hence \(x_0\to\pi/2\).
The second lower bound in (6.3), multiplied by \(s^2T^2\),
therefore tends to \(8z_\varepsilon^2(\pi/2)^2\).
The second upper bound in (6.4) has the same limit because its exponential factor tends to one. \(\square\)

The two regimes expose an actual experimental choice. A long-enough window relative to the most difficult hidden relaxation scale is limited by a weak response amplitude and has the quartic threshold law. A window shorter than every allowed hidden scale is limited by the build-up of the response and has the inverse-square duration law. The full crossover \(GT/s\) of order one is not solved exactly here; Theorem 6.1 remains a finite, reproducible bracket.

# 8. Consequences, checks, and boundaries

## 8.1 A finite calibrated coupling bound is essential to uniform detection

Remove \(K\le G\), keeping any fixed \(\lambda,s,T,E>0\).
In the family \(\sigma=s,\mu\to\infty\), \(q\to0\).
Section 4 bounds the equal-prior error of any admissible experiment below by a quantity tending to \(1/2\). Thus no finite pathwise stimulation budget achieves a uniform error below \(1/2\) across all such hidden rates. The stronger fact that passive outputs agree exactly is inherited from the established completion construction; the present observation is its controlled finite-budget consequence.

Under a fixed \(G\), this impossibility becomes a finite and asymptotically sharp cost. Reducing the certified threshold \(s\) by a factor of two at fixed \(\lambda,G,T\), once (7.1) is accurate, multiplies the required budget by approximately sixteen. This is a within-model design comparison, not a quantitative prediction for actual neural tissue.

## 8.2 Replication permits bounded stimulus amplitude

The divergence of the optimal total budget need not be implemented by increasing the amplitude of one stimulus without bound. Consider independent trials, each initialized at its own unforced stationary state, each of duration \(T\), with the same unknown model. A constant stimulus of amplitude \(A>0\) gives the statistic (6.5) in each trial; averaging the independent standard normals yields the same calculation with total budget \(nA^2T\).

The feedback lower bound also extends to a policy adapting across trials with a hard bound on the *total* squared input: the likelihood brackets add, and each trial has the same Volterra norm. Therefore, in the regime (7.1), deterministic constant-amplitude independent trials with suitable \(n\) attain the leading total-budget constant (7.2), up to the vanishing relative rounding cost when \(n\to\infty\). The initialization and independence requirements are explicit. Resetting time, preparation work and total wall-clock time are not counted in this resource objective.

## 8.3 What survives model enlargement

Any larger alternative class that includes these exact calibrated completions inherits the lower bounds. Thus a tolerance class around the passive OU law cannot defeat the impossibility by simply allowing approximate rather than exact agreement. The matching upper bounds need the stated equations and calibrations; they do not automatically extend to that larger class. This distinction prevents a fine-tuned exact subfamily from being promoted into a robustness theorem that has not been proved.

## 8.4 Interpretation for linear noisy circuits and neural rate models

The equations describe two stable overdamped noisy units with negative cross couplings. They can be read as an ideal calibrated linear transconductance circuit or as a linear stochastic rate model for two inhibitory neural populations. The mathematical object \(\sigma\) is the stationary path-reversal entropy-production rate of those two *resolved, even* variables, in nats per unit time. It equals a thermodynamic dissipation rate only under a compatible physical reversal and a complete local detailed-balance model.

Consequently the results do not estimate ATP consumption, whole-brain metabolic power, or the power supply of omitted active circuit elements. The budget \(\int u^2dt\) is a quadratic forcing budget in the specified units; it becomes an energy only with an additional calibrated conversion. The calibration \(D=I\) rules out freely rescaling a hidden coordinate to evade \(K\le G\). Fixed signs are not a substitute for calibration.

The reference theorems in Sections 2–8 assume ideal continuous observation, known \(\lambda\), known noise and input normalization, known \(G\), and the stated family of hidden alternatives. They do not cover hidden odd variables, state-dependent noise, uncertain sensor dynamics, arbitrary multi-neuron networks, nonlinear saturation, spiking mechanisms, or a second measurement channel. The existence of a mathematically implementable stimulus is not an experimental demonstration.

## 8.5 Reproducibility and status

The accompanying program checks exact algebraic identities, covariance and filtering residuals, the response minimization, finite bounds, and both asymptotic constants. These computations diagnose signs, normalization and finite-parameter behavior. They do not replace the proofs, do not constitute external peer review, and do not constitute Lean verification. No claim of formal verification follows from these computational checks.



# 9. Noisy readout and the startup contract

## 9.1 Two explicitly different experiments

The alternative class, stationary initialization of the circuit, and resource parameters \(\lambda,G,s,T\) remain those of Sections 2 and 5. Assume throughout that \(G>s(2\lambda+s)\) and \(0<\varepsilon<1/2\). We now replace direct observation of \(X\) by
\[
 dY_t=X_t\,dt+\sqrt{2\eta}\,dV_t,
 \qquad Y_0=0,\quad 0\le t\le T,\quad \eta>0,                 \tag{9.1}
\]
where \(V\) is independent of the state noise, initial state, and any independent controller seed \(U\). In the **startup protocol**, the controller observes only \((Y,U)\); there is no observation before zero and no reading of \(X_0\). In the **calibrated-initial-reading protocol**, it also receives
\[
 W_0=X_0+\xi,
 \qquad \xi\sim N\!\left(0,\frac{2}{\kappa-\lambda}\right),
 \qquad \kappa=\sqrt{\lambda^2+1/\eta},                         \tag{9.2}
\]
with independent \(\xi\). This sample has the same marginal law under every hypothesis but is correlated with future data. Its information is real. Its acquisition cost is separate from \(\int u^2dt\).

An admissible policy is the same predictable causal functional of its stated observation history and independent seed under every hypothesis. It satisfies \(\int_0^T u^2dt\le E\) almost surely under every hypothesis. We require strong causal well-posedness: the controlled linear system, or equivalently its observation Volterra equation driven by the uncontrolled observation and seed, has a unique causal measurable solution. This condition makes the observation filtrations and common-policy likelihoods well defined; arbitrary nonunique implicit feedback equations are not experiments in this class. Deterministic square-integrable stimuli are admissible. The controller has no access to the latent \(X\) in (9.1), and the test uses only its stated observations by \(T\).

Write \(\mathcal E_{\varepsilon,\mathrm{start}}\) and \(\mathcal E_{\varepsilon,\mathrm{cal}}\) for the infimum budgets satisfying the two error requirements (5.11) under the respective protocols. The hidden \((\mu,\sigma)\) are unknown to the policy and test; \(\lambda,G,s,T,\eta\) and the observation protocol are known. All limits keep \(\varepsilon\) fixed. We continue to abbreviate \(z=\Phi^{-1}(1-\varepsilon)\).

## 9.2 A common causal innovation

Define a deterministic function \(w\) and its initial value \(w_0\) by
\[
\begin{array}{c|c|c}
 \text{protocol}&w_0&w(t)\\ \hline
 \mathrm{start}&\lambda+1/(2\eta\lambda)&
       \kappa\coth(\kappa t+c)\\
 \mathrm{cal}&\kappa&\kappa
\end{array}
\qquad
 c=\log\frac{\kappa+\lambda}{\kappa-\lambda}>0.                \tag{9.3}
\]
In both cases \(w'+w^2=\kappa^2\), and \(w(t)\ge\kappa\). Put
\[
 (L_wf)(t)=\int_0^t
  \exp\!\left(-\int_v^t w(a)\,da\right)f(v)\,dv.             \tag{9.4}
\]
Thus \(y=L_wf\) solves \(y'+wy=f\), \(y(0)=0\). For startup its kernel is \(\sinh(\kappa v+c)/\sinh(\kappa t+c)\); for calibrated initialization \(L_w=K_\kappa\). All these kernels are positive.

**Proposition 9.1 (noisy observation bridge).** A common causal whitening of the measured path, followed by subtraction of its computable null response, yields an observable residual \(I^0\) satisfying
\[
 \begin{aligned}
 dI_t^0&=dB_t &&(H_0),\\
 dI_t^0&=-\frac r{\sqrt{2\eta}}(L_wK_\mu u)(t)\,dt+dB_t
       &&(H_\theta).
 \end{aligned}                                                \tag{9.5}
\]
Here \(B\) is Brownian in the stated observation filtration, including the seed and the initial sample when present. The assertion includes nonlinear observation feedback and does not assert that the unconditional controlled state is Gaussian.

*Proof.* First consider the uncontrolled visible process. Its law under every hypothesis is stationary scalar OU. The scalar Kalman error variance for (9.1) obeys
\[
 P'=2-2\lambda P-P^2/(2\eta).
\]
For startup \(P(0)=1/\lambda\). With \(w=\lambda+P/(2\eta)\), this gives (9.3) and \(w'+w^2=\kappa^2\). For (9.2), elementary Gaussian conditioning gives
\[
 P(0)=\frac{2}{\kappa+\lambda}=2\eta(\kappa-\lambda),
 \qquad m_0=\frac{\kappa-\lambda}{\kappa+\lambda}W_0.           \tag{9.6}
\]
This is the stationary Riccati solution, so \(w=\kappa\). For startup take \(m_0=0\). These are classical filtering calculations [8].

To justify feedback without assuming a common hidden conditional distribution, use variation of constants in the full linear system. Pathwise,
\[
 X=X^0+H_\theta u,\qquad
 H_\theta=K_\lambda(I-rK_\mu),\quad H_0=K_\lambda.             \tag{9.7}
\]
The transfer identity follows from
\((p+d)/[(p+\lambda)(p+\mu)]
 =(1-r/(p+\mu))/(p+\lambda)\).
The uncontrolled visible path \(X^0\) has the same law under every model. Its joint law with \(W_0\), if present, is also common. Set
\(Y^0=JX^0+\sqrt{2\eta}V\), with \(J=K_0\) ordinary integration. Then \(Y=Y^0+JH_\theta u\). Causal well-posedness makes \(Y\) a causal function of \((Y^0,U,W_0)\); conversely the displayed equation computes \(Y^0\) causally from \((Y,U,W_0)\). Their augmented filtrations therefore agree under each model. The Brownian innovations of the common Gaussian observation noise remain Brownian in the controlled observation filtration.

On an observed path compute the linear filter and transform
\[
 dm=-\lambda m\,dt+(w-\lambda)(dY-m\,dt),\qquad
 dZ=\frac{dY-m\,dt}{\sqrt{2\eta}},                             \tag{9.8}
\]
with the initial mean above. This map is causally invertible: given \(Z\), solve \(dm=-\lambda m\,dt+(w-\lambda)\sqrt{2\eta}\,dZ\), then recover \(Y\).

For a mean signal \(g=K_\lambda f\), its filtered component \(h\) obeys \(h'=-wh+(w-\lambda)g\), with zero initial response. Hence \(e=g-h\) solves \(e'=f-we\), \(e(0)=0\), so the transformed mean rate is \(L_wf\). This is a pathwise linear calculation and applies to adapted finite-energy inputs. Applying it to (9.7) gives
\[
 dZ=\frac{L_wu-rL_wK_\mu u}{\sqrt{2\eta}}\,dt+dB.
\]
Subtracting \(L_wu\,dt/\sqrt{2\eta}\) defines \(I^0\) and proves (9.5). Common-policy likelihoods can be taken on the original observation space; the whitening and causal reconstruction introduce no extra data. \(\square\)

## 9.3 Exact known-pair cost

All norms below are operators from \(L^2(0,T)\) to itself.

**Proposition 9.2.** For a known null/alternative pair under either protocol,
\[
 p_{\mathrm{pair}}(E)
 =\Phi\!\left(-\frac{r\sqrt E\,\|L_wK_\mu\|}
                         {2\sqrt{2\eta}}\right),\qquad
 E_{\varepsilon,\mathrm{pair}}
 =\frac{8\eta z^2}{r^2\|L_wK_\mu\|^2}.                       \tag{9.9}
\]
The first expression is both the minimum equal-prior Bayes error and the minimum maximal conditional error, allowing all admissible feedback.

*Proof.* The log-likelihood bracket is pathwise bounded by
\[
 Q_T=\frac{r^2}{2\eta}\|L_wK_\mu u\|^2
 \le V=\frac{Er^2\|L_wK_\mu\|^2}{2\eta}.
\]
Bounded brackets justify the likelihood exponential martingales. The Gaussian completion argument proved in Section 4.2, an application of the classical peak-energy principle [5], gives error at least \(\Phi(-\sqrt V/2)\). The common initial sample contributes no initial likelihood ratio. Its conditional future information is already incorporated in \(w\). The proof-device auxiliary observation in Section 4.2 is not an observation granted to the actual experiment.

The nonzero compact integral operator \(L_wK_\mu\) has a maximizing unit input. A deterministic stimulus in that direction makes its bracket equal to \(V\) and yields a Gaussian shift with equal conditional errors. Since the maximal conditional error is at least their average, both optimizations give (9.9). \(\square\)

# 10. Spectral coefficients that can be computed without hidden parameters

## 10.1 First-order coefficient

Write \(N_1=\|L_w\|\). The Riccati identity removes the time-dependent coefficient from the relevant bulk differential equation.

**Proposition 10.1.** Let \(k_w\) be the unique root
\[
 k_w\cot(k_wT)=-w_0,\qquad \pi/2<k_wT<\pi.
\]
Then
\[
 N_1=(\kappa^2+k_w^2)^{-1/2},\qquad
 v(t)=C\sin(k_w(T-t)),\quad \|v\|_2=1,                        \tag{10.1}
\]
is a positive maximizing right singular input. Moreover
\[
 \|v\|_\infty^2\le2/T,
 \qquad \|v'\|_2\le\pi/T.                                   \tag{10.2}
\]

*Proof.* If \(y=L_wv\) and \(L_w^*y=N_1^2v\), the adjoint equation is \(-h'+wh=y\), \(h(T)=0\). Thus \(y=N_1^2(wv-v')\), and
\[
 -v''+(w'+w^2)v=N_1^{-2}v,\quad
 v'(0)=w_0v(0),\quad v(T)=0.
\]
Equivalently minimize
\(\int(v')^2+\kappa^2\int v^2+w_0v(0)^2\)
over unit \(H^1\) functions with \(v(T)=0\). Its positive ground state gives (10.1). If \(x=k_wT\in(\pi/2,\pi)\), then
\(\int_0^T\sin^2(k_wt)dt=T/2-\sin(2x)/(4k_w)\ge T/2\)
and \(\int\cos^2\le\int\sin^2\). These give (10.2). \(\square\)

## 10.2 Second-order coefficient and general pair computation

Let \(A_\mu=L_wK_\mu\), now allowing \(\mu=0\), and
\(\mathcal D=\{v\in H^2(0,T):v(T)=v'(T)=0\}\).

**Proposition 10.2.** The reciprocal squared norm of \(A_\mu\) is the attained minimum
\[
\begin{split}
 \|A_\mu\|^{-2}
 =\min_{v\in\mathcal D\setminus\{0\}}
 \frac{1}{\int v^2}\bigg\{&\int(v'')^2
 +(\kappa^2+\mu^2)\int(v')^2+\kappa^2\mu^2\int v^2\\
 &+\mu v'(0)^2+\kappa^2\mu v(0)^2
 +w_0[\mu v(0)-v'(0)]^2\bigg\}.
\end{split}                              \tag{10.3}
\]
Writing this value as \(\Lambda\), the minimizing function solves
\[
 v''''-(\kappa^2+\mu^2)v''+\kappa^2\mu^2v=\Lambda v,           \tag{10.4}
\]
with terminal conditions \(v(T)=v'(T)=0\) and initial conditions
\[
\begin{aligned}
 v''(0)-(w_0+\mu)v'(0)+w_0\mu v(0)&=0,\\
 v'''(0)-\mu v''(0)-\kappa^2v'(0)+\mu\kappa^2v(0)&=0.
\end{aligned}                                                \tag{10.5}
\]

*Proof.* The adjoints of \(K_\mu\) and \(L_w\) solve their backward first-order equations with zero terminal values. The range of \(A_\mu^*=K_\mu^*L_w^*\) is exactly \(\mathcal D\), and
\[
 (A_\mu^*)^{-1}v=(-D+w)(-D+\mu)v.
\]
Set \(h=\mu v-v'\); then \(h(T)=0\). Integration by parts gives
\[
 \int(-h'+wh)^2=\int(h')^2+\kappa^2\int h^2+w_0h(0)^2.
\]
Expanding \(h\) and integrating its two cross terms proves (10.3), since \(\|A_\mu^*\|=\|A_\mu\|\). Compactness of the integral operator gives attainment. The Euler equation and the two natural initial boundary conditions give (10.4)–(10.5). No boundary condition has been added to the original norm problem. \(\square\)

In particular \(N_2=\|L_wJ\|\) satisfies
\[
 N_2^{-2}=
 \min_{v\in\mathcal D\setminus\{0\}}
 \frac{\int(v'')^2+\kappa^2\int(v')^2+w_0v'(0)^2}{\int v^2},    \tag{10.6}
\]
with equation and boundary conditions
\[
 \begin{gathered}
 v''''-\kappa^2v''=\Lambda v,\qquad v(T)=v'(T)=0,\\
 v''(0)=w_0v'(0),\qquad v'''(0)=\kappa^2v'(0).
 \end{gathered}                                               \tag{10.7}
\]
This constant-coefficient beam problem gives the entire finite-parameter sensor coefficient. Under startup, an independent integral-kernel representation is
\[
 (L_wJf)(t)=\int_0^t
 \frac{\cosh(\kappa t+c)-\cosh(\kappa v+c)}
      {\kappa\sinh(\kappa t+c)}f(v)\,dv.                      \tag{10.8}
\]
For calibrated initialization it is
\(\int_0^t(1-e^{-\kappa(t-v)})f(v)\,dv/\kappa\).
These representations provide two computational checks on the same coefficient. The spectral method and ordinary Volterra norms are established analysis [15,16]; the next sections establish their role in a composite resource frontier.

# 11. A short-hidden-window law uniform over sensor accuracy

Define
\[
 H=GT/s,
 \qquad B_w=\frac{8\eta z^2}{s^2N_2^2},\quad N_2=\|L_wJ\|.
                                                                    \tag{11.1}
\]

**Theorem 11.1 (uniform finite bracket).** Under either observation protocol and every feasible finite parameter choice,
\[
 \boxed{\quad B_w\le\mathcal E_{\varepsilon,w}
                    \le e^{2H}B_w.\quad}                     \tag{11.2}
\]
Consequently, along every feasible sequence with \(H\to0\),
\[
 \mathcal E_{\varepsilon,w}/B_w\longrightarrow1,               \tag{11.3}
\]
uniformly over arbitrary simultaneous changes in the sensor and initialization parameters. The upper bound uses one deterministic stimulus and one linear test for the whole alternative class. The lower bound includes every admissible observation-feedback policy.

*Proof.* For the lower bound use \(\sigma=s\) and let \(\mu\downarrow\lambda+s\) through strict alternatives, as in Theorem 6.1. Their \(r\to s\). Operator-norm continuity and Proposition 9.2 imply
\[
 \mathcal E_{\varepsilon,w}\ge
 \frac{8\eta z^2}{s^2\|L_wK_{\lambda+s}\|^2}\ge B_w.
\]
The final inequality follows from positivity:
\(|L_wK_\mu f|\le L_wK_\mu|f|\le L_wJ|f|\).
The excluded zero-coupling endpoint is only used as a limit of feasible models.

For the upper bound choose a unit maximizing input \(v\ge0\) of \(L_wJ\); compactness gives a maximizer and replacing it by its absolute value cannot reduce its norm. Let \(g=L_wJv\), so \(g\ge0\), \(\|g\|=N_2\), and apply \(u=\sqrt E\,v\). From \(r>s\) and \(\mu<G/s\),
\[
 rL_wK_\mu v\ge s e^{-H}L_wJv=s e^{-H}g.                      \tag{11.4}
\]
Compute \(Z_g=\int_0^T g\,dI^0/\|g\|\). Under the null it is exactly \(N(0,1)\); under each alternative its variance is one and its mean is at most
\(-s e^{-H}\sqrt E\,N_2/\sqrt{2\eta}\).
The input is deterministic, so this normal-law assertion does not rely on Gaussianity under general feedback. Thresholding halfway between zero and this certified negative mean bounds both errors by
\(\Phi[-s e^{-H}\sqrt E\,N_2/(2\sqrt{2\eta})]\).
The resulting budget is the right side of (11.2). Squeezing gives (11.3). \(\square\)

The relative gap is at most \(e^{2H}-1\), independent of sensor intensity. Thus the complete sensor crossover is resolved in this asymptotic regime even when its scales vary with the hidden class. Rescaling (10.6) shows that startup depends on the two dimensionless numbers \(\kappa T\) and \(w_0T\). The calibrated protocol restricts them to the diagonal \(w_0T=\kappa T\).

## 11.2 Calibrated-initial-reading sensor crossover

For the calibrated protocol put
\[
 n(x)=\|K_xJ\|_{L^2(0,1)\to L^2(0,1)}.
\]
Rescaling gives \(N_2=T^2n(\kappa T)\). The function is positive and continuous, and
\[
 n(0)=\beta_\infty^{-2},\qquad
 x n(x)\longrightarrow2/\pi\quad(x\to\infty),                 \tag{11.5}
\]
where \(\beta_\infty\) is the first positive root of
\(1+\cosh\beta\cos\beta=0\), approximately \(1.8751040687\).
The first identity is the classical norm of double integration [15,16]. Kernel convergence proves continuity at zero. The identity \(xK_xJ=J-K_x\), together with \(\|K_x\|\le1/x\) and \(\|J\|=2/\pi\), proves the other limit in operator norm.

Combining with Theorem 11.1, under \(H\to0\),
\[
 \begin{array}{ll}
 \kappa T\to0:&
 \displaystyle \mathcal E_{\varepsilon,\mathrm{cal}}
    \sim\frac{8\eta\beta_\infty^4z^2}{s^2T^4},\\[3pt]
 \kappa T\to\infty:&
 \displaystyle \mathcal E_{\varepsilon,\mathrm{cal}}
    \sim\frac{2\pi^2z^2}{s^2T^2}.
 \end{array}                                                  \tag{11.6}
\]
For the second line, feasibility implies \(\lambda T<H\to0\), hence \(\lambda/\kappa\to0\) and \(\eta\kappa^2\to1\). Finite nonzero \(\kappa T\) is covered by \(n\) without another limiting approximation. The second line is a result about the calibrated protocol; it must not be silently transferred to an unmeasured initial state without checking its startup coefficient.

# 12. The unknown initial offset changes the short-time constant

In the startup protocol define
\[
 x=\kappa T,\qquad y=\lambda T,\qquad
 a=\frac{2\eta\lambda}{T}>0.                                  \tag{12.1}
\]
For finite \(a\ge0\), let \(\mathcal B_a\) act on \(L^2(0,1)\) by
\[
 (\mathcal B_af)(t)=\int_0^t
 \frac{(t^2-v^2)/2+a(t-v)}{t+a}f(v)\,dv,                      \tag{12.2}
\]
using the limiting kernel for \(a=0,t>0\). Set \(\mathcal B_\infty=J^2\). The value at \(t=0\) is immaterial. The kernels are nonnegative and bounded by \(t-v\).

**Theorem 12.1 (continuous startup law).** Along any feasible sequence with \(H\to0\) and \(x\to0\),
\[
 \boxed{\quad
 \mathcal E_{\varepsilon,\mathrm{start}}
 \sim\frac{8\eta z^2\beta_a^4}{s^2T^4},\quad}                 \tag{12.3}
\]
uniformly even when \(a\) varies without a limit. Here \(\|\mathcal B_a\|=\beta_a^{-2}\), and for finite \(a\ge0\), \(\beta_a\) is the first positive root of
\[
 \cosh\beta\sin\beta+\sinh\beta\cos\beta
 +a\beta(1+\cosh\beta\cos\beta)=0.                            \tag{12.4}
\]
For \(0<a<\infty\) it lies strictly between \(\beta_\infty\) in (11.5) and \(\beta_0\), the first positive solution of \(\tan\beta=-\tanh\beta\), approximately \(2.3650203724\). The root decreases continuously and strictly as \(a\) increases from zero to infinity. Both endpoint spectral constants have classical antecedents [15,16]; their role in (12.3) is the present operational statement.

*Proof of uniform scaling.* Under unitary interval rescaling, \(L_wJ\) equals \(T^2\) times an operator with kernel
\[
 A_{x,y}(t,v)=
 \frac{\cosh(xt+c)-\cosh(xv+c)}{x\sinh(xt+c)},
 \qquad 0\le v<t\le1.
\]
Let \(B=x\coth c=y+1/a\). Dividing numerator and denominator by \(\sinh c\) and Taylor expanding, uniformly for \(x\le1\), gives
\[
 A_{x,y}(t,v)=
 \frac{(t-v)+B(t^2-v^2)/2}{1+Bt}+O(x^2).                      \tag{12.5}
\]
The implied absolute constant is independent of \(B\ge0\). Indeed numerator remainders are bounded by a constant times
\(x^2[(t-v)+B(t^2-v^2)]\), and the denominator is
\((1+Bt)[1+O(x^2)]\). Their ratios are uniformly bounded on the triangle. The derivative of the displayed leading fraction with respect to \(B\) is
\(-(t-v)^2/[2(1+Bt)^2]\), with magnitude at most \(1/2\). Replacing \(B=y+1/a\) by \(1/a\) changes the kernel by at most \(y/2\) and gives (12.2).

Thus the Hilbert–Schmidt, and hence operator, norm difference is \(O(x^2+y)\), uniformly for all \(a>0\). Since \(0<y<x\to0\) and \(\|\mathcal B_a\|\ge\|\mathcal B_0\|>0\), this is also relative convergence. Theorem 11.1 reduces (12.3) to the following norm calculation.

*Proof of the characteristic equation.* For \(f\in L^2(0,1)\), set \(z_0=J^2f\) and \(M(t)=\int_0^t z_0(v)dv\). Directly from (12.2),
\[
 \mathcal B_af=z_0-M(t)/(t+a),
\]
and integration by parts gives
\[
 \|\mathcal B_af\|^2
 =\int_0^1z_0^2dt
   -\frac{(\int_0^1z_0dt)^2}{1+a}.                            \tag{12.6}
\]
The zero endpoint for \(a=0\) is interpreted by its limit; \(z_0(0)=z_0'(0)=0\) makes that limit zero. For \(a=0\) the norm is the same as that of \(P_{\mathbf1^\perp}J^2\); for \(a\to\infty\) it is the norm of \(J^2\).

Compactness provides a maximizer. Write \(\rho=\|\mathcal B_a\|^{-2}=\beta^4\). The Euler equation in \(z_0\) is
\[
 z_0''''=\rho\left(z_0-\frac{\int z_0}{1+a}\right),
 \quad z_0(0)=z_0'(0)=0,\quad z_0''(1)=z_0'''(1)=0.
\]
With \(h=z_0-(\int z_0)/(1+a)\), it becomes
\[
 h''''=\beta^4h,\quad h'(0)=0,\quad
 h'''(0)=a\beta^4h(0),\quad h''(1)=h'''(1)=0.                 \tag{12.7}
\]
The integral relation \(\int h=-ah(0)\) follows by integrating the equation; it is not a missing condition. Write
\[
 h=A\cosh(\beta t)+B_1\sinh(\beta t)
      +C\cos(\beta t)-B_1\sin(\beta t).
\]
The initial third-derivative condition gives \(B_1=(a\beta/2)(A+C)\). Expanding the determinant of the two terminal equations gives (12.4) for positive eigenvalues. At \(a=0\) this yields \(\tan\beta=-\tanh\beta\); at infinity the usual double-integration problem gives \(1+\cosh\beta\cos\beta=0\).

Formula (12.6) and a positive maximizing input put the norm strictly between its endpoint values for finite positive \(a\). Endpoint maximizers have a nonzero unprojected output integral, so the inequalities are strict. The first root is therefore between \(\beta_\infty\) and \(\beta_0\). On this interval
\(F(\beta)=\cosh\beta\sin\beta+\sinh\beta\cos\beta\)
is positive and strictly decreasing, while
\(D(\beta)=-\beta(1+\cosh\beta\cos\beta)\)
is positive and strictly increasing. The ratio \(a=F/D\) decreases continuously from infinity to zero, proving uniqueness and monotonicity of this root. \(\square\)

If \(a\to\infty\), the leading coefficient in (12.3) is \(8\beta_\infty^4\). This includes fixed \(\lambda,\eta>0\) and \(T\to0\). If instead \(a\to0\) while \(\kappa T\to0\), it is \(8\beta_0^4\). For example, fixed \(\lambda\) permits \(T^2\ll\eta\ll T/\lambda\). In that range the initially unknown offset is a leading statistical nuisance even though the source's new increments are small on the detector scale. Comparing with the calibrated protocol under the same parameters gives
\[
 \frac{\mathcal E_{\varepsilon,\mathrm{start}}}
      {\mathcal E_{\varepsilon,\mathrm{cal}}}
 \longrightarrow
 \left(\frac{\beta_0}{\beta_\infty}\right)^4
 =2.5306847021\ldots.                                        \tag{12.8}
\]
The decimal is an ordinary numerical evaluation, not an interval-certified constant. The condition \(\kappa T\to0\) alone does not justify substituting \(\beta_\infty\) for a startup experiment.

# 13. Uniform fast-hidden cost and the value of initialization

Retain \(M\) and \(q_*\) from Proposition 5.1 and \(k_w\) from Proposition 10.1. Put
\[
 X_* =sT/q_*,\qquad
 F_w=\frac{8\eta z^2(\kappa^2+k_w^2)}{q_*^2}.
\]
For any \(B>2+\pi\) define
\[
 a_B(X_*)=\min\left\{1-\frac{2+\pi}{B},\frac{X_*e^{-B}}4\right\}>0.
                                                                    \tag{13.1}
\]

**Theorem 13.1 (uniform fast bracket and asymptotic law).** For either observation protocol and every feasible parameter set,
\[
 F_w\le\mathcal E_{\varepsilon,w}
             \le F_w/a_B(X_*)^2.                              \tag{13.2}
\]
Consequently \(X_*\to\infty\) implies
\[
 \mathcal E_{\varepsilon,w}/F_w\longrightarrow1,               \tag{13.3}
\]
uniformly over simultaneous sensor and startup scalings. In particular, under the two conditions (7.1),
\[
 \boxed{\quad
 \frac{s^4\mathcal E_{\varepsilon,w}}
      {G^2\eta(\kappa^2+k_w^2)}
 \longrightarrow\frac{2}{25}z^2.\quad}                       \tag{13.4}
\]

*Proof.* Take the admissible model \(\sigma=s,\mu=M\) in the simple-pair lower bound. Since
\(\|L_wK_M\|\le\|L_w\|/M=N_1/M\)
and \(r/M=q_*\), Proposition 9.2 gives the lower bound \(F_w\).

For the upper bound choose the positive unit input \(v\) in (10.1), set \(g=L_wv\), and apply \(u=\sqrt E\,v\). The exact adjoint singular relation gives
\[
 \frac{\langle g,L_wK_\mu v\rangle}{N_1^2}
 =\langle v,K_\mu v\rangle.                                  \tag{13.5}
\]
This identity does not assume commutation of a time-dependent filter with \(K_\mu\).

If \(\mu T\ge B\), integration by parts and (10.2) yield
\[
\begin{split}
 \mu\langle v,K_\mu v\rangle
 &=1-v(0)\langle v,e^{-\mu t}\rangle
       -\langle v,K_\mu v'\rangle\\
 &\ge1-\frac{2+\pi}{\mu T}
 \ge1-\frac{2+\pi}{B}.
\end{split}                                                   \tag{13.6}
\]
For the initial term use \(|v(0)|\|v\|_\infty/\mu\le2/(\mu T)\), and for the other term use \(\|K_\mu\|\le1/\mu\). Multiplying by \(q\ge q_*\) gives a response at least \(q_*[1-(2+\pi)/B]\).

If \(\mu T<B\), positivity gives
\[
 \langle v,K_\mu v\rangle
 \ge \frac{e^{-B}}2\left(\int_0^T v\right)^2
 \ge\frac{e^{-B}T}{4}.                                      \tag{13.7}
\]
The last inequality follows from
\(1=\int v^2\le\|v\|_\infty\int v\)
and (10.2). Multiplying by \(r\ge s\) gives at least \(q_*X_*e^{-B}/4\). Thus every alternative satisfies
\(r\langle v,K_\mu v\rangle\ge q_*a_B(X_*)\).

The measured statistic \(Z_g=\int g\,dI^0/N_1\) is standard normal under the null and has mean at most
\(-\sqrt E\,q_*N_1a_B(X_*)/\sqrt{2\eta}\)
under every alternative. A midpoint threshold proves the upper bound in (13.2). Taking \(B=\tfrac12\log X_*\) for sufficiently large \(X_*\) makes the first term in (13.1) tend to one and the second tend to infinity; their minimum tends to one. This proves (13.3). Finally (7.4) gives \(q_*\sim10s^2/G\) and \(X_*\sim GT/(10s)\to\infty\) under (7.1), proving (13.4). \(\square\)

The sensor multiplier in (13.4) is exactly
\[
 \eta(\kappa^2+k_w^2)=1+\eta\lambda^2+\eta k_w^2,
\]
and it lies strictly between
\(1+\eta\lambda^2+\eta\pi^2/(4T^2)\)
and \(1+\eta\lambda^2+\eta\pi^2/T^2\).
At fixed \(\lambda,G,T,\eta\), decreasing \(s\) therefore preserves the \(s^{-4}\) exponent with a computable finite coefficient. This does not imply that the coefficient remains fixed in a joint sensor limit. At fixed \(\lambda,T\), \(\eta\to0\) makes the multiplier tend to one, recovering the ideal fast coefficient.

**Corollary 13.2 (sharp fourfold startup penalty).** Let \(k_{\mathrm{start}}\) and \(k_{\mathrm{cal}}\) be the two roots at the same \(\lambda,\eta,T\). Then
\[
 1\le
 R=\frac{\kappa^2+k_{\mathrm{start}}^2}
         {\kappa^2+k_{\mathrm{cal}}^2}<4.                     \tag{13.8}
\]
Along any sequence with \(X_*\to\infty\),
\(\mathcal E_{\varepsilon,\mathrm{start}}/
  \mathcal E_{\varepsilon,\mathrm{cal}}=R[1+o(1)]\).
The bound four is sharp over feasible joint sequences.

*Proof.* The startup value \(w_0=\lambda+1/(2\eta\lambda)\) is at least \(\kappa\), so monotonicity of the Robin root gives \(k_{\mathrm{start}}\ge k_{\mathrm{cal}}\). Both roots lie between \(\pi/(2T)\) and \(\pi/T\), which proves (13.8). The ratio statement follows from the uniformity of (13.3). For sharpness take
\[
 T=G=1,\quad \lambda=t^3,\quad \eta=t^{-1},\quad s=t,
 \qquad t\downarrow0.
\]
The class is feasible for small \(t\), (7.1) holds, and \(X_*\to\infty\). Also \(\kappa T\to0\) while \(w_{0,\mathrm{start}}T\to\infty\). Hence \(k_{\mathrm{cal}}T\to\pi/2\), \(k_{\mathrm{start}}T\to\pi\), and the ratio tends to four. \(\square\)

The comparison concerns stimulus cost conditional on two different information contracts. It provides a reason to price an initial calibration measurement in an experiment proposal; it does not assert that its total apparatus cost is negligible. A limit \(\kappa T\to\infty\) brings \(R\) to one, so the benefit is strongest when startup uncertainty remains unresolved over the short detector window.

# 14. Experimental interpretation, verification, and remaining range

## 14.1 What an experimenter computes

At known \(\lambda,G,s,T,\eta\), first check strict feasibility \(G>s(2\lambda+s)\). Choose the actual startup protocol, without granting an unmeasured \(X_0\). Compute \(M\) and \(q_*\) from (5.4)–(5.5). The four positive quantities \(H=GT/s\), \(X_*=sT/q_*\), \(\kappa T\), and \(w_0T\) then identify which certified bracket is informative.

For small \(H\), use the positive maximizing input of (10.6) or (10.8), its output \(g=L_wJv\), and the explicit test in Theorem 11.1. The budget uncertainty from the hidden nuisance class is at most the relative factor \(e^{2H}\). For large \(X_*\), solve one scalar Robin equation, use the sine profile (10.1), and apply the test in Theorem 13.1; (13.2) is a finite bound, and (13.4) supplies its sharp asymptotic coefficient. At intermediate parameters both bounds remain valid, but their minimum need not be the exact composite optimum.

The scientific distinction is between a passive record that is exactly nonidentifying and an active experiment whose cost is finite only after resource restrictions. Under noisy readout, the cost also depends on whether the experiment has learned its initial offset. The noise changes the build-up order of the measured controlled response, yielding the \(T^{-4}\) cost, while the hidden resource optimization preserves the quartic threshold law. An additional initial reading changes sharp constants without changing the hidden thermodynamic class.

## 14.2 Reproducible numerical diagnostics

The accompanying scripts separately reproduce the retained baseline identities and the new sensor coefficients. The new checks compare explicit positive-kernel norms with scalar characteristic roots, test the startup continuum by a rank-one covariance subtraction, and compare innovation information against discretized raw-observation covariance. Representative parameter sequences check the two startup constants and the fast factor-four limit. Figure and result files record the exact finite computations and mesh sizes.

These are finite floating-point or symbolic diagnostics. They do not turn an asymptotic relation into a finite equality, replace the analytical proofs, certify the printed root digits, validate physical hardware, or constitute Lean verification. The proofs of positivity, boundary feasibility, whole-class upper bounds, and feedback lower bounds are required even if every sampled parameter passes a numerical test.

The executed author diagnostics contain 67 checks, with no failures. At the finest sampled mesh, the largest relative raw-observation/innovation discrepancy is approximately \(1.05\times10^{-6}\). The positive-kernel and variational or root comparisons agree within approximately \(6.3\times10^{-6}\); these discrepancies are not rigorous error bounds. The examples below evaluate the proved formulas, rather than numerically optimizing over all feedback policies.

![Startup coefficient relative to the calibrated short-window endpoint. The solid curve evaluates the first-root formula; circles use an independent 384-point positive-kernel calculation. Both endpoint spectral constants are classical; the curve's role as a whole-class experimental cost follows from Theorem 12.1.](figures/startup_constant.png){width=95%}

![Left: the ratio of the two fast-law coefficients on the feasible joint sequence in Corollary 13.2. Right: the finite uniform signal factor in (13.1), optimized over its cutoff. A coefficient ratio at a finite point is not an exact numerical evaluation of the finite composite minimax budget.](figures/fast_initialization.png){width=100%}

![Evaluations of the proved lower and upper formulas in two regimes without an initial-state reading. Left fixes lambda, G and T at one and eta at 0.2. Right fixes lambda and G at one, s at 0.1 and eta at 0.2. The bands are floating-point evaluations of analytic bounds, not interval-certified numerical enclosures.](figures/resource_scaling.png){width=100%}

## 14.3 Limits of the result

The intermediate \(H=O(1)\) finite composite optimum is not solved exactly. The sensor noise is known, additive, white, and independent of the circuit. Unknown gain, colored detector noise, sensor memory, saturation, finite-bit quantization, discretely sampled control, uncertain passive law and nonlinear or higher-dimensional hidden dynamics are different experiments. Enlarging the alternative class can preserve a lower bound, but never automatically preserves a constructive upper bound.

The input budget is a calibrated quadratic stimulus resource. Resetting, stationary preparation, information acquisition, hardware bandwidth and power supply are not included in it. The path entropy production of the modeled even variables is not the whole thermodynamic heat of an apparatus with omitted active elements. Consequently these results supply a precise benchmark for a stated experiment and a quantitative comparison of its readout protocols; they are not a universal biological or engineering energy law.


# References

[1] D. Lucente, A. Baldassarri, A. Puglisi, A. Vulpiani, and M. Viale.
*Inference of time irreversibility from incomplete information: Linear systems and its pitfalls.*
Physical Review Research **4**, 043103 (2022).
DOI: [10.1103/PhysRevResearch.4.043103](https://doi.org/10.1103/PhysRevResearch.4.043103).
Inspected full preprint: [arXiv:2205.08961v1](https://arxiv.org/pdf/2205.08961v1).
The preprint title differs slightly from the journal title.

[2] J. Rodgers.
*Minimum Dissipation from Scalar Gaussian Spectra and Finite-Lag Bounds for Incomplete Observations.*
Author-posted preprint, September 2026, version 1.0.
[Full author-posted text](https://www.academia.edu/173608272/Minimum_Dissipation_from_Scalar_Gaussian_Spectra_and_Finite_Lag_Bounds_for_Incomplete_Observations).
Section 3 is the directly comparable completion chart. Journal acceptance is not asserted.

[3] L. Ralsin.
*The geometry of thermodynamic equilibrium: Exact limits of experimental certification in linear Langevin systems.*
Author-posted preprint, dated 26 November 2026.
[Full author-posted text](https://www.academia.edu/182073577/The_geometry_of_thermodynamic_equilibrium_Exact_limits_of_experimental_certification_in_linear_Langevin_systems).
Journal acceptance is not asserted.

[4] S.-W. Wang, K. Kawaguchi, S.-i. Sasa, and L.-H. Tang.
*Entropy Production of Nanosystems with Time Scale Separation.*
Physical Review Letters **117**, 070601 (2016).
DOI: [10.1103/PhysRevLett.117.070601](https://doi.org/10.1103/PhysRevLett.117.070601).
[Inspected published full text](https://www.shouwenwang-lab.com/pdfs/entropy_production.pdf).

[5] L. A. Shepp, J. K. Wolf, A. D. Wyner, and J. Ziv.
*Binary Communication Over the Gaussian Channel Using Feedback With a Peak Energy Constraint.*
IEEE Transactions on Information Theory **15**(4), 476-478 (1969).
DOI: [10.1109/TIT.1969.1054334](https://doi.org/10.1109/TIT.1969.1054334).
[Inspected three-page published text](https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Binary-communication.pdf).

[6] Y. Bi and V. D. Calhoun.
*Cross-Spectral Witness for Hidden Nonequilibrium Beyond the Scalar Ceiling.*
[arXiv:2604.03775v3](https://arxiv.org/pdf/2604.03775v3), April 2026.
DOI: [10.48550/arXiv.2604.03775](https://doi.org/10.48550/arXiv.2604.03775).
The complete v3 was retrieved; this manuscript compares its stated measurement geometry and weak-coupling regime, without independently auditing all of its proofs.

[7] G. Nicoletti, I. Di Terlizzi, and D. M. Busiello.
*Balancing Information and Dissipation with Partially Observed Fluctuating Signals.*
Physical Review Letters **137**, 127101 (2026).
DOI: [10.1103/8gx2-rbns](https://doi.org/10.1103/8gx2-rbns).
The [official published full text](https://journals.aps.org/prl/pdf/10.1103/8gx2-rbns), main text and relevant End Matter, were inspected for the observation model and information/dissipation conclusions. This source supports the stated comparison of observation contracts; no complete independent reproof of its results is asserted.

[8] R. E. Kalman and R. S. Bucy.
*New Results in Linear Filtering and Prediction Theory.*
Journal of Basic Engineering **83**(1), 95-108 (1961).
DOI: [10.1115/1.3658902](https://doi.org/10.1115/1.3658902).
[Primary-paper copy](https://people.duke.edu/~hpgavin/SystemID/References/KalmanBucy-ASME-JBE-1961.pdf).
Used for the classical continuous filtering framework; the covariance and mean equations needed here are displayed and checked directly.

[9] C. Godreche and J.-M. Luck.
*Characterising the nonequilibrium stationary states of Ornstein-Uhlenbeck processes.*
Journal of Physics A: Mathematical and Theoretical **52**, 035002 (2019).
DOI: [10.1088/1751-8121/aaf190](https://doi.org/10.1088/1751-8121/aaf190).
[Author preprint](https://arxiv.org/abs/1807.00694).
Used for standard OU thermodynamic conventions; the two-dimensional formulas are derived in Section 2.

[10] T. R. Gingrich, O. A. Igoshin, A. B. Kolomeisky, and D. E. Makarov.
*Thermodynamic inference from noisy single-molecule time series.*
Journal of Chemical Physics **165**, 124124 (2026).
DOI: [10.1063/5.0354355](https://doi.org/10.1063/5.0354355).
[Author accepted manuscript](https://gingrich.chem.northwestern.edu/papers/JCP26-AR-03331.pdf).
The measurement model, Sections II.A–C, and the Gaussian localization-error example in Section III.B were inspected. This is prior work on noisy entropy inference, not a claim that its full analysis has been independently reproduced.

[11] J. H. Fritz, B. Ertel, and U. Seifert.
*Entropy estimation for partially accessible Markov networks based on imperfect observations: Role of finite resolution and finite statistics.*
Physical Review E **111**, 044106 (2025).
DOI: [10.1103/PhysRevE.111.044106](https://doi.org/10.1103/PhysRevE.111.044106).
[Author preprint record](https://arxiv.org/abs/2412.04102).
Publication metadata and abstract were inspected; the full text was not available for a theorem-level overlap audit.

[12] S. Cheong and I. R. Manchester.
*Input design for discrimination between classes of LTI models.*
Automatica **53**, 103–110 (2015).
DOI: [10.1016/j.automatica.2014.12.005](https://doi.org/10.1016/j.automatica.2014.12.005).
Publisher abstract, introduction and problem description were inspected; the complete published article was not accessible in this review.

[13] P. Bania.
*Bayesian Input Design for Linear Dynamical Model Discrimination.*
Entropy **21**(4), 351 (2019).
DOI: [10.3390/e21040351](https://doi.org/10.3390/e21040351).
[Publisher full text](https://www.mdpi.com/1099-4300/21/4/351).
Sections 2–3 and 6 were inspected for the covariance-weighted response and eigenvector input-design framework.

[14] A. Goldenshluger, A. Juditsky, and A. Nemirovski.
*Hypothesis testing by convex optimization.*
Electronic Journal of Statistics **9**, 1645–1712 (2015).
DOI: [10.1214/15-EJS1054](https://doi.org/10.1214/15-EJS1054).
[Author paper](https://www2.isye.gatech.edu/~nemirovs/HypothesesTesting_paper.pdf).
The Gaussian composite-testing setting was inspected; no complete audit of all its proofs is claimed.

[15] T. Ransford and N. Walsh.
*Norms of polynomials of the Volterra operator.*
Journal of Mathematical Analysis and Applications **517**(2), 126626 (2023).
DOI: [10.1016/j.jmaa.2022.126626](https://doi.org/10.1016/j.jmaa.2022.126626).
[Author preprint](https://arxiv.org/pdf/2206.09947).
Corollary 3.2 states the classical double-integration norm and its characteristic root; the introduction records earlier Volterra norm and boundary-value methods.

[16] L. Beghin, Ya. Nikitin, and E. Orsingher.
*Exact small ball constants for some Gaussian processes under the L2-norm.*
Journal of Mathematical Sciences **128**, 2493–2502 (2005), from the 2003 POMI article.
DOI: [10.1007/s10958-005-0197-9](https://doi.org/10.1007/s10958-005-0197-9).
[Original full text](https://www.mathnet.ru/php/getFT.phtml?jrnid=znsl&option_lang=rus&paperid=1148&what=fullt).
Section 4, equation (5), and Section 5, equation (17), provide the integrated-bridge and integrated-Wiener spectral roots. These are cited as classical spectral antecedents, not as prior proofs of the finite-a observation contract or the composite testing theorem here.

[17] Y. Hasegawa.
*Statistical decision theory in thermodynamics.*
[arXiv:2610.26617](https://arxiv.org/abs/2610.26617), preprint (2026).
The official indexed abstract was inspected; full HTML/PDF access was unavailable. It establishes relevant prior use of decision-theoretic and minimax lower bounds in thermodynamics. No journal acceptance or theorem-level exclusion of overlap is asserted.

[18] Q. Yu and P. E. Harunari.
*Dissipation at limited resolutions: Power law and detection of hidden dissipative scales.*
Journal of Statistical Mechanics: Theory and Experiment **2024**, 103201 (2024).
DOI: [10.1088/1742-5468/ad8152](https://doi.org/10.1088/1742-5468/ad8152).
[Author full text](https://arxiv.org/html/2407.13707v2).
The coarse-grained transition/waiting-time measurement contract and stated resolution scaling were inspected. These passive-resolution conclusions do not by themselves provide the active-input budget analyzed here.

