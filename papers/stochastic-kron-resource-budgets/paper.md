# Stochastic Kron reduction across complete resource budgets

## Abstract

Small hidden capacitances can leave a finite resonant contribution to a retained voltage covariance even when static Kron reduction projects the external current sources correctly. We develop a complete-budget design theory for this contribution. For a finite passive second-order system with hidden mass and conductance proportional to \(\delta^2\), critically split hidden stiffness, positive-definite external noise and observable resonance clusters, we prove convergence of the global optimum over any fixed compact set of positive-semidefinite hidden damping matrices containing at least one envelope-stable design. Every approximately optimal design approaches the minimizer set of a finite collection of complex Lyapunov objectives. Singular damping remains admissible when detuning makes the relevant envelopes stable; only envelope-unstable limits are excluded by diverging cost.

For real symmetric damping with a trace budget, an exact covariance loss identity yields a quantitative noncommutation penalty and a sharp weak-detuning expansion of the globally optimal value. For a distinct, ordinary resistor topology with one edge and two grounding shunts, the true component-sum budget has an exact global allocation phase diagram, including a singular but stable edge-only optimum. A fixed positive design using fractions \(37/40,3/80,3/80\) has at most six percent envelope loss against every stable allocation for every detuning. An exact rational certificate also establishes a unique global optimizer of a complete four-node circuit at the nonzero parameter \(\delta=1/10\), over its entire physical budget triangle.

A separate connected-star family allows the retained and all hidden shunts to share the same full physical budget. In an explicitly ordered weak-coupling, small-capacitance and high-stiffness limit, a scalar equation characterizes all globally optimal allocations. It gives discrete activation of heterogeneous channels, exactly \(2^n\) coexisting limiting optima at the homogeneous transition, and arbitrarily large true-performance separation between suitable static near-minimizers and optimal designs. The weak-coupling step has a convergence theorem rather than an explicit finite-coupling error rate. These results supplement, and retain, the complete earlier covariance, finite-error, critical-cluster and scalar-allocation proofs.

## Reading map

The document is cumulative. Parts I-IV reproduce the earlier complete manuscript, including its original references and the exact scope of its two different conductance scalings. The new material is organized as follows.

| Part | Principal question | Result and essential boundary |
| --- | --- | --- |
| V | Can optimization commute with the singular circuit limit over all admissible boundary allocations? | Yes under positive noise, fixed finite dimensions, cluster observability, and a fixed compact PSD design set with one stable envelope design. |
| VI | How do detuning and an actual resistor budget change optimal covariance? | Quantitative loss and weak-detuning laws; a complete two-mode physical-budget phase diagram; a uniform 6% fixed policy. |
| VII | Can a finite original circuit be certified globally without a sampling argument? | A rational Lyapunov identity and complete Bernstein certificate on the whole budget triangle at specified positive parameters. |
| VIII | What happens when retained and hidden shunts compete over the full total resource? | An exact activation law and global gap certificates for a connected-star family in the stated order of limits. |
| IX | What is classical, what is the proposed increment, and what remains unresolved? | Primary-source comparison, model distinctions, and explicit limitations. |

Within each added part, theorem and equation numbers are local unless prefixed by U, F or S. In Part VI the symbol H denotes envelope detuning; in Part V it denotes the retained stiffness. The matching detuning in Part V is T_lambda. These are local symbols, not additional physical assumptions.

## Three budgets that must be kept distinct

1. **Critical hidden budget, Part V.** A normalized allocation is \(B(w)=\sum_e w_e a_ea_e^T\), with \(w_e\ge0\) and \(\sum_e c_e w_e=g\). Actual hidden component conductances are \(\delta^2w_e\), so the actual hidden weighted budget is \(\delta^2g\). Retained damping is fixed. The result covers the whole specified polytope, including zero components; it does not classify all scales under a fixed order-one total conductance.
2. **Envelope trace versus component sum, Part VI.** The general positive observation-weight theory uses \(\operatorname{tr}B=g\). The ordinary resistor example instead uses \(e+s_1+s_2=g\), for which \(\operatorname{tr}B=g+e\), and its difference observation has rank one. The example therefore has a separate direct proof and is not obtained by silently substituting into a positive-definite-weight theorem.
3. **Shared full star budget, Part VIII.** Here the actual positive shunts obey \(d+\sum_i z_i=G/\sqrt H\), and both retained and hidden allocations vary over this entire simplex. The weak-coupling limit is taken first with all other parameters fixed. The later small-capacitance and high-stiffness bounds are explicit, but do not supply a uniform simultaneous-limit or finite-coupling guarantee.

## From the envelope policy to an original-circuit decision

In the four-node realization of Part V, let M=D=H=A=C0=I2, G=I2/2, Q=I2, C1=diag(omega/2,-omega/2), and observe \(2(\dot x_1-\dot x_2)\). For each fixed nonzero omega and a fixed hidden normalized budget g, the full optimal variance tends to \(1+J_{\mathrm{opt}}(\omega)\). The fixed positive resistor policy of Part VI has limiting variance \(1+J_{\mathrm{blind}}(\omega)\). Consequently

\[
\lim_{\delta\downarrow0}
\frac{J_\delta(B_{\mathrm{blind}})}{\min_{B\in K}J_\delta(B)}
=\frac{1+J_{\mathrm{blind}}(\omega)}{1+J_{\mathrm{opt}}(\omega)}
\le\frac{53}{50}.
\]

This is a theorem at every fixed nonzero detuning. It is not a finite-delta bound uniform as detuning also tends to zero. The separate exact certificate in Part VII concerns one explicitly specified finite circuit and the full continuous allocation domain in that circuit.

## Provenance of the mathematical tools

Schur complements, stable Lyapunov covariance equations, undamped-mode tests, singular-frequency analysis, Fatou's lemma, compact variational convergence, trace-inverse variational formulas, separable fractional programming and Bernstein positivity are established tools. The proposed contributions are the precise circuit-level optimization statement and the quantitative allocation laws under their stated constraints. Earlier global damping optimization, covariance design and stochastic network optimization are compared in Part IX. No claim of worldwide priority, an experiment, external peer review or machine-checked formalization is made.


## Preserved complete baseline: Parts I-IV

The following earlier manuscript is included, including its original local titles and numbering. Its abstract and limitations describe that earlier contribution and its stated parameter regimes. The additional results begin at Part V.

## Finite-parameter stochastic Kron approximation and shared-resource conductance design

Complete research manuscript, 29 November 2026.

### Abstract for Parts I–IV

For a prescribed physical split between retained and hidden circuit nodes, we
give two finite-parameter extensions of stochastic Kron reduction. When hidden
mass and damping are both proportional to $\varepsilon$, an exact change of
variables separates a slow Kron system and a hidden oscillator up to a small
feedback. The resulting common-input mean-square error is bounded by an
explicit multiple of $\varepsilon$, with no division by differences between
hidden natural frequencies. The guarantee is preserved under every common
scalar contractive filter, including arbitrary Ornstein–Uhlenbeck input and
first-order sensor bandwidths. A single complex Lyapunov equation additionally
gives a positive-semidefinite white covariance approximation with an explicit
error. In a different, shared-resource family, hidden mass is $\delta^2A$ and
hidden conductance is $\delta B$. An exact block covariance operator yields
$J_\delta(B)=J_0+\delta f(B)+O(\delta^2)$ with a computable remainder on compact
positive-definite design sets. For isotropic hidden mass, stiffness and
forcing, the correction is a matrix-fractional convex objective; simultaneous
diagonal hidden data give a separable shunt-conductance law. The same remainder
certifies the design loss in the original circuit. The unrestricted global
network allocation problem is not claimed to be solved. We retain the prior
complete proofs for exact two-node covariance, critical resonance clusters,
finite-budget reversal, and the scalar global allocation classification.

### Reading map and contribution boundaries

Part I preserves the complete prior mathematical manuscript. Part II proves
the finite-parameter approximation at fixed hidden mass/damping ratio.
Part III proves the different square-root conductance design result. These
parts have different scaling assumptions; a diverging damping parameter may
not be substituted into a fixed-parameter limit. Part IV locates the new
claims against the strongest primary sources obtained for this continuation.

All claims are written mathematical results, with the computational evidence
separately identified. There is no Lean verification or external peer-review
claim.


Classical ingredients include Schur complements, covariance and observability
Gramians, Lyapunov perturbation, rotating-wave and averaging ideas, matrix
inverse convexity, and uniform-error design inequalities. The candidate
increment concerns their precise use in the same physical partition, across
hidden spectral collisions or under the specified shared resource scaling.
Broad claims of first model-reduction error bounds or first explicit damping
optimization are excluded.


## Part I. Prior complete results

### Noise defects of static Kron reduction and singular conductance allocation in passive circuits

Research manuscript, 29 November 2026

### Abstract

Static elimination of a circuit node can preserve the low-frequency response while losing a finite part of the voltage covariance. We study passive linear networks whose eliminated capacitances and shunt conductances are both multiplied by a small parameter. For colored external current noise and first-order voltage measurements, we derive the limiting covariance as the correctly forced Kron covariance plus an explicit positive-semidefinite resonance term. The formula treats repeated hidden eigenvalues as whole blocks and extends to eigenvalue splittings on the critical square-root scale, with a complex Lyapunov equation accounting for noncommuting detuning, damping, and noise. We also solve a separate, exact resource problem: distributing a fixed total physical conductance between two grounded nodes to minimize the retained voltage variance. A finite-parameter certificate shows that the complete circuit and the correctly forced static model select opposite ends of the same allocation interval. Over the full allocation interval, the exact objective has a complete small-capacitance global classification: square-root, cube-root, fourth-root, or nonzero limiting allocations, including a coexistence surface on which positive capacitance selects the interior branch. All network and allocation statements retain their distinct assumptions. The models remain dynamically stable; the conclusions concern stochastic performance and resource choice.

### 1. Problem, established tools, and scope

Kron reduction is a Schur-complement elimination. When used dynamically, its validity depends on the variables, inputs, and observables being approximated. Pagnier, Delabays, and Tyloo [1] explicitly retain the forcing contributed by eliminated power-network nodes. Our comparison always includes that projected forcing. We investigate an additional question: whether this corrected static model approximates derivative covariance uniformly when the forcing and measurement bandwidths grow with the hidden resonant frequencies.

The tools used here have substantial precedents. Sustained high-frequency singular perturbations [3], the interplay of wide-band forcing with small parasitic elements [4,5], nonclassically damped modal covariance [6], and exact or numerical stochastic damping optimization [7–11,14] are established subjects. Neither noncommuting limits nor the need to retain cross-modal correlations is claimed as a new principle. The results presented below are the precise covariance formulas and structural conditions for the stated network family, and the global singular optimum of the stated conductance-budget problem.

The allocation problem differs from standard tuned-absorber optimization. The stiffnesses are fixed, noise enters the hidden node, the output is the retained velocity, and the decision variable distributes a fixed sum of two grounding conductances. For example, Cheung and Wong [7] optimize auxiliary tuning and damping for a grounded-absorber topology with different forcing and fixed-parameter assumptions. Poolla, Bolognani, and Dörfler [2] analyze network-reduced stochastic performance and inertia allocation; our results do not invalidate any theorem within their given model. They identify circumstances in which using a static reduced model as the design objective changes a different, explicitly defined allocation decision.

Our concrete realization is electrical. Coordinates are node fluxes, their derivatives are node voltages, inputs are external currents, diagonal mass coefficients are capacitances, and diagonal damping coefficients are shunt conductances. The stiffness matrix is a grounded inductive graph Laplacian. The matrix theorems also allow general positive-definite coefficients, but we do not claim that every such matrix is a simple circuit without coordinate transformation.

All noise intensities are specified independently of the design unless stated otherwise. An equilibrium resistor-noise optimization, where forcing changes with conductance, is a different problem. A linearized swing equation has the same mathematical form, but an unscaled noise family can leave its small-angle range as hidden inertia vanishes. Accordingly, the rigorous physical examples below are passive RLC circuits; power-grid use requires a separate small-signal and bandwidth check.

#### Notation

All vector spaces are finite dimensional. For a real symmetric matrix, $A\succ0$ and $A\succeq0$ mean positive definite and positive semidefinite. The symbol $X^*$ denotes conjugate transpose, while $\operatorname{Re}X$ is the entrywise real part. Matrix norms are operator norms. Spectra are two-sided spectra in angular frequency, so a transfer $\mathcal H$ driven by white noise of covariance intensity $Q$ has output covariance

$$
\frac{1}{2\pi}\int_{\mathbb R}
\mathcal H(\omega)Q\mathcal H(\omega)^*\,d\omega.
$$

The letter $t$ is reserved for a small capacitance in the resource problem; $u$ or $s$ is used as a time-integration variable when needed. The sensor time constant is $\theta$, and the forcing correlation time is $\tau$.

### 2. An exact two-node covariance

Let

$$
m,d,a,b,c,h>0,\qquad k\ne0,\qquad hc>k^2,\qquad
\varepsilon>0,\qquad q\ge0.
$$

Consider

$$
\begin{aligned}
m\ddot x+d\dot x+hx-ky&=0,\\
\varepsilon a\ddot y+\varepsilon b\dot y+cy-kx&=\eta_\tau.
\end{aligned}
\tag{2.1}
$$

For $\tau>0$, the external current is the stationary Ornstein–Uhlenbeck process

$$
d\eta_\tau=-\tau^{-1}\eta_\tau\,du
+\tau^{-1}\sqrt q\,dW_u.
\tag{2.2}
$$

Its spectrum is $q/(1+\tau^2\omega^2)$ and its instantaneous variance is $q/(2\tau)$. At $\tau=0$, the notation means $\eta_0\,du=\sqrt q\,dW_u$. Thus $q$ fixes integrated noise intensity, not instantaneous variance. If the latter is fixed at $\sigma^2$, substitute $q=2\sigma^2\tau$.

For a circuit with ordinary positive inductances, take $k>0$, $h\ge k$, $c\ge k$, with $hc>k^2$. The coupling inverse inductance is $k$ and the two grounding inverse inductances are $h-k$ and $c-k$. The capacitances are $m,\varepsilon a$, and the shunt conductances are $d,\varepsilon b$. The observable $v=\dot x$ is voltage. In the example $h=c=2$, $k=1$, every inverse inductance is positive.

#### Theorem 2.1. Exact colored and white covariance

Define

$$
\alpha=ad+bm,\qquad P_\tau=m+d\tau+h\tau^2,
$$

$$
\mathcal D_\varepsilon
=bd(mc-\varepsilon ah)^2+\varepsilon k^2\alpha^2
+\varepsilon bd\alpha(cd+\varepsilon bh),
\tag{2.3}
$$

$$
\mathcal E_{\varepsilon,\tau}
=P_\tau(\varepsilon a+\varepsilon b\tau+c\tau^2)-k^2\tau^4,
\tag{2.4}
$$

$$
\mathcal N_{\varepsilon,\tau}
=\varepsilon am\alpha+\varepsilon\alpha^2\tau
+\bigl[bcm^2+\varepsilon d(a^2h+ab d+b^2m)\bigr]\tau^2.
\tag{2.5}
$$

The unique stationary voltage variance of (2.1) is

$$
V_\varepsilon(\tau)
=\frac{qk^2\mathcal N_{\varepsilon,\tau}}
{2\mathcal D_\varepsilon\mathcal E_{\varepsilon,\tau}},
\qquad \tau>0.
\tag{2.6}
$$

Its continuous white-noise endpoint is

$$
V_\varepsilon(0)=\frac{qk^2\alpha}{2\mathcal D_\varepsilon}.
\tag{2.7}
$$

##### Proof

The mass, damping, and stiffness matrices are positive definite. If $s$ is a quadratic-pencil eigenvalue with nonzero complex eigenvector $w$, multiplication by $w^*$ gives

$$
\alpha_0s^2+\beta_0s+\gamma_0=0,
\qquad \alpha_0,\beta_0,\gamma_0>0.
$$

Both roots of this scalar polynomial have negative real part. The linear state system is therefore asymptotically stable, including its OU augmentation, so the stationary covariance exists uniquely.

Write $w=\dot y$, and introduce

$$
X=\mathbb E x^2,\quad V=\mathbb E v^2,\quad
Y=\mathbb E y^2,\quad W=\mathbb E w^2,\quad
Z=\mathbb E xy,\quad T=\mathbb E vy,\quad J=\mathbb E vw.
$$

Stationarity gives $\mathbb E xv=\mathbb E yw=0$ and $\mathbb E xw=-T$. Let
$r=(r_x,r_v,r_y,r_w)^T=\mathbb E[(x,v,y,w)^T\eta_\tau]$.
The four stationary OU cross-moment equations give

$$
r=\frac q{2\mathcal E_{\varepsilon,\tau}}
\begin{pmatrix}
k\tau^3\\k\tau^2\\\tau P_\tau\\P_\tau
\end{pmatrix}.
\tag{2.8}
$$

The seven remaining covariance balances are

$$
\begin{aligned}
mV-hX+kZ&=0, & dV-kT&=0,\\
mJ-hZ-dT+kY&=0, &
\varepsilon aJ+kX-cZ+\varepsilon bT+r_x&=0,\\
\varepsilon bW+kT-r_w&=0, &
\varepsilon aW+kZ-cY+r_y&=0,\\
\varepsilon\alpha J-(\varepsilon ah-mc)T-mr_v&=0.
\end{aligned}
\tag{2.9}
$$

Eliminating $X,Y,W,Z,T,J$ yields

$$
V=\frac{k}{\mathcal D_\varepsilon}
\left[
\varepsilon ak\alpha r_w+
\varepsilon b\alpha(-hr_x+kr_y)+
bm(cm-\varepsilon ah)r_v
\right].
\tag{2.10}
$$

Substitution of (2.8) and expansion give (2.6). The denominator $\mathcal D_\varepsilon$ is positive by (2.3), while (2.4) has positive coefficients and leading coefficient $hc-k^2>0$. At $\tau=0$, $\mathcal N/\mathcal E=\alpha$; equivalently, direct Itô covariance balance gives (2.7). This proves the formulas. $\square$

#### 2.2. Correctly projected Kron forcing

Static elimination gives $y=(kx+\eta_\tau)/c$, hence

$$
m\ddot x_K+d\dot x_K+(h-k^2/c)x_K=(k/c)\eta_\tau.
\tag{2.11}
$$

The projected noise is retained. Its exact stationary voltage variance is

$$
V_K(\tau)=
\frac{qk^2}{2c^2d\,[m+d\tau+(h-k^2/c)\tau^2]}.
\tag{2.12}
$$

For every fixed $\tau>0$, (2.6) tends to (2.12) as $\varepsilon\downarrow0$. In contrast,

$$
\lim_{\varepsilon\downarrow0}V_\varepsilon(0)
=\underbrace{\frac{qk^2}{2dmc^2}}_{V_K(0)}
+\underbrace{\frac{qa k^2}{2bm^2c^2}}_{\text{fast resonance contribution}}.
\tag{2.13}
$$

For $q>0$, this extra term is strictly positive. Thus the two iterated limits, correlation time to zero and hidden capacitance to zero, differ. This does not contradict a fixed-correlation-time reduction.

If $\tau_\varepsilon\to0$ and
$\tau_\varepsilon/\sqrt\varepsilon\to r\in[0,\infty]$, direct substitution in (2.6) gives

$$
\lim V_\varepsilon(\tau_\varepsilon)
=V_K(0)+
\frac{qa k^2}{2bm^2c^2(1+r^2c/a)}.
\tag{2.14}
$$

An infinite $r$ makes the second term zero. The scale is set by the hidden resonant frequency $\sqrt{c/(\varepsilon a)}$.

#### 2.3. Two scalar filters, including the diagonal case

Let a first-order voltage sensor have time constant $\theta\ge0$. Its power multiplier is $(1+\theta^2\omega^2)^{-1}$. Denote the resulting variance by $V_\varepsilon(\tau,\theta)$. Partial fractions give the exact identity

$$
V_\varepsilon(\tau,\theta)=
\frac{\tau^2V_\varepsilon(\tau)-\theta^2V_\varepsilon(\theta)}
{\tau^2-\theta^2},\qquad \tau\ne\theta.
\tag{2.15}
$$

For $\tau=\theta>0$, continuity gives

$$
V_\varepsilon(\tau,\tau)
=V_\varepsilon(\tau)+\frac\tau2V_\varepsilon'(\tau).
\tag{2.16}
$$

At $(\tau,\theta)=(0,0)$ use (2.7). If both times tend to zero and their ratios to $\sqrt\varepsilon$ tend to $r,s\in[0,\infty]$, then

$$
\lim V_\varepsilon(\tau_\varepsilon,\theta_\varepsilon)
=V_K(0)+
\frac{qa k^2}
{2bm^2c^2(1+r^2c/a)(1+s^2c/a)}.
\tag{2.17}
$$

The matrix proof below includes equal and infinite ratios, so no subtraction of nearly equal asymptotic expressions is needed to justify those cases.

#### 2.4. A rational example

Take $m=d=a=b=k=q=1$ and $h=c=2$. Then

$$
V_\varepsilon(\tau)=
\frac{2\varepsilon\tau^2+2\varepsilon\tau+\varepsilon+\tau^2}
{4(1+2\varepsilon^2)
(2\varepsilon\tau^3+3\varepsilon\tau^2+2\varepsilon\tau+
\varepsilon+3\tau^4+2\tau^3+2\tau^2)}.
\tag{2.18}
$$

In particular,

$$
V_\varepsilon(0)=\frac1{4(1+2\varepsilon^2)},\qquad
V_K(0)=\frac18,
$$

$$
\lim V_\varepsilon(r\sqrt\varepsilon)
=\frac{1+r^2}{4(1+2r^2)}
=\frac18+\frac1{8(1+2r^2)}.
\tag{2.19}
$$

At $\varepsilon=1/10$, the complete white variance is $25/102$ and its ratio to the static prediction is $100/51$. Both systems are stable. A variance threshold separating these values is a performance-specification discrepancy, not a stability theorem.

### 3. General finite networks and critical resonance clusters

Fix positive-definite real symmetric matrices $M,D$ of size $n$, and $A,B$ of size $p$. Let $H=H^T$, $C_0\succ0$, $C_1=C_1^T$, and $G\in\mathbb R^{n\times p}$ satisfy

$$
L_0=\begin{pmatrix}H&-G\\-G^T&C_0\end{pmatrix}\succ0.
\tag{3.1}
$$

Let $Q\succeq0$ and $O$ be a fixed real output matrix. Write $\delta=\sqrt\varepsilon$ and assume

$$
C_\varepsilon=C_0+\delta C_1+o(\delta)
\tag{3.2}
$$

in operator norm, with every $C_\varepsilon$ symmetric. The system is

$$
\begin{aligned}
M\ddot x+D\dot x+Hx-Gy&=0,\\
\varepsilon A\ddot y+\varepsilon B\dot y-G^Tx+C_\varepsilon y
&=\eta_{\tau_\varepsilon},\\
\theta_\varepsilon\dot z_\varepsilon+z_\varepsilon&=O\dot x.
\end{aligned}
\tag{3.3}
$$

The forcing spectrum is $Q/(1+\tau_\varepsilon^2\omega^2)$. A zero time constant means direct white forcing or direct observation. Assume

$$
\tau_\varepsilon,\theta_\varepsilon\to0,\qquad
\frac{\tau_\varepsilon}{\delta}\to r,\qquad
\frac{\theta_\varepsilon}{\delta}\to s,
\qquad r,s\in[0,\infty].
\tag{3.4}
$$

For sufficiently small $\varepsilon$, the full stiffness remains positive definite and the dynamics are stable by the quadratic-pencil argument of Theorem 2.1.

Set

$$
\widetilde C_0=A^{-1/2}C_0A^{-1/2},\quad
\widetilde C_1=A^{-1/2}C_1A^{-1/2},\quad
\widetilde B=A^{-1/2}BA^{-1/2},\quad
\widetilde Q=A^{-1/2}QA^{-1/2}.
$$

For each distinct eigenvalue $\lambda>0$ of $\widetilde C_0$, choose an orthonormal matrix $E_\lambda$ spanning its entire eigenspace, and define

$$
\begin{aligned}
B_\lambda&=E_\lambda^T\widetilde BE_\lambda,
&Q_\lambda&=E_\lambda^T\widetilde QE_\lambda,\\
T_\lambda&=\lambda^{-1/2}E_\lambda^T\widetilde C_1E_\lambda,
&R_\lambda&=OM^{-1}GA^{-1/2}E_\lambda,\\
Z_\lambda&=B_\lambda-iT_\lambda.
\end{aligned}
\tag{3.5}
$$

The Hermitian part of $Z_\lambda$ is positive definite. Therefore

$$
Z_\lambda X_\lambda+X_\lambda Z_\lambda^*=Q_\lambda
\tag{3.6}
$$

has the unique Hermitian positive-semidefinite solution

$$
X_\lambda=\int_0^\infty
e^{-Z_\lambda u}Q_\lambda e^{-Z_\lambda^*u}\,du.
\tag{3.7}
$$

Let $S_0=H-GC_0^{-1}G^T\succ0$. Define $\Sigma_K$ as the stationary covariance of $O\dot x_K$ in

$$
M\ddot x_K+D\dot x_K+S_0x_K=GC_0^{-1}\eta_0.
\tag{3.8}
$$

#### Theorem 3.1. Covariance of critical clusters

Under (3.1)–(3.4),

$$
\boxed{
\operatorname{Cov}(z_\varepsilon)\longrightarrow
\Sigma_K+\Sigma_{\rm fast}(r,s),\qquad
\Sigma_{\rm fast}(r,s)=
\sum_\lambda
\frac{\lambda^{-2}R_\lambda\operatorname{Re}(X_\lambda)R_\lambda^T}
{(1+r^2\lambda)(1+s^2\lambda)}.}
\tag{3.9}
$$

An infinite ratio makes the corresponding weight zero. Every summand is real symmetric positive semidefinite, and the result is independent of the basis chosen in each eigenspace.

#### Corollary 3.2. Fixed-spectrum networks

If $C_\varepsilon=C_0$ for every $\varepsilon$, then $T_\lambda=0$, $X_\lambda$ is real, and

$$
B_\lambda X_\lambda+X_\lambda B_\lambda=Q_\lambda,
\qquad
\Sigma_{\rm fast}(r,s)=
\sum_\lambda
\frac{\lambda^{-2}R_\lambda X_\lambda R_\lambda^T}
{(1+r^2\lambda)(1+s^2\lambda)}.
\tag{3.10}
$$

No simple-spectrum or simultaneous-diagonalization assumption is needed. A repeated eigenvalue must be treated as one block; arbitrary scalar splitting of that block generally discards correlations. The fixed-spectrum result alone is not uniform for families whose distinct eigenvalues merge. Theorem 3.1 treats the specified critical splitting (3.2).

#### 3.1. Proof: frequency representation and compact frequencies

Put

$$
F_\omega=H-\omega^2M+i\omega D
$$

and

$$
\begin{aligned}
N_\varepsilon(\omega)
={}&\widetilde C_0+\delta\widetilde C_1+o(\delta)
-\delta^2\omega^2I+i\delta^2\omega\widetilde B\\
&-A^{-1/2}G^TF_\omega^{-1}GA^{-1/2}.
\end{aligned}
\tag{3.11}
$$

The unfiltered voltage transfer from hidden current to output is

$$
\mathcal H_\varepsilon(\omega)=
i\omega OF_\omega^{-1}GA^{-1/2}
N_\varepsilon(\omega)^{-1}A^{-1/2}.
\tag{3.12}
$$

Thus

$$
\operatorname{Cov}(z_\varepsilon)=
\frac1{2\pi}\int_{\mathbb R}
\frac{\mathcal H_\varepsilon(\omega)Q
\mathcal H_\varepsilon(\omega)^*}
{(1+\tau_\varepsilon^2\omega^2)(1+\theta_\varepsilon^2\omega^2)}
\,d\omega.
\tag{3.13}
$$

Both $F_\omega$ and the complete dynamic pencil are nonsingular on the real frequency axis. On compact frequency intervals, block inversion gives uniform convergence

$$
\mathcal H_\varepsilon(\omega)\longrightarrow
\mathcal H_K(\omega)
=i\omega O(S_0-\omega^2M+i\omega D)^{-1}GC_0^{-1}.
\tag{3.14}
$$

The filter factors tend uniformly to one there. This supplies the compact-frequency portion of $\Sigma_K$.

#### 3.2. Bounds needed near moving resonances

For sufficiently large $|\omega|$,

$$
\|F_\omega^{-1}\|\le C|\omega|^{-2},\qquad
F_\omega^{-1}=-\omega^{-2}M^{-1}+O(|\omega|^{-3}).
\tag{3.15}
$$

These follow by a Neumann expansion. For $\omega>0$,

$$
\operatorname{Im}F_\omega^{-1}
=-\omega F_\omega^{-*}DF_\omega^{-1}\preceq0,
$$

so

$$
\operatorname{Im}N_\varepsilon(\omega)
\succeq\delta^2\omega\widetilde B.
\tag{3.16}
$$

Fix a distinct $\lambda$ and a small closed interval $I_\lambda$ around $\sqrt\lambda$, disjoint from zero and the other square-root eigenvalues. Let $\Omega=\delta\omega$. On $I_\lambda$, separate $E_\lambda$ from its orthogonal complement. The latter block of $N_\varepsilon$ is uniformly invertible. Its Schur elimination gives the effective block

$$
(\lambda-\Omega^2)I
+\delta E_\lambda^T\widetilde C_1E_\lambda
+i\delta\Omega B_\lambda+o(\delta)+O(\delta^2).
\tag{3.17}
$$

The error is uniform on $I_\lambda$. When $|\lambda-\Omega^2|\ge K\delta$, choose $K$ above the bounded perturbation constants. The fixed complementary spectral gap and a Neumann expansion around $\widetilde C_0-\Omega^2I$ give an inverse bound $C/|\lambda-\Omega^2|$. When $|\lambda-\Omega^2|<K\delta$, the exact inequality (3.16), together with $\Omega$ bounded away from zero, gives $\operatorname{Im}N_\varepsilon\succeq c\delta I$. For every complex vector $v$, $|v^*N_\varepsilon v|\ge c\delta\|v\|^2$, hence $\|N_\varepsilon^{-1}\|\le C/\delta$. This argument does not require the detuning and damping matrices to commute. Combining the two ranges gives

$$
\|N_\varepsilon(\omega)^{-1}\|
\le\frac C{|\lambda-\Omega^2|+\delta},\qquad
\|\mathcal H_\varepsilon(\omega)\|
\le\frac{C\delta}{|\lambda-\Omega^2|+\delta}.
\tag{3.18}
$$

Writing $\nu=\omega-\sqrt\lambda/\delta$ yields the uniform bound

$$
\left\|\mathcal H_\varepsilon
\left(\frac{\sqrt\lambda}{\delta}+\nu\right)\right\|
\le\frac C{1+|\nu|}.
\tag{3.19}
$$

The covariance density is consequently dominated by $C/(1+\nu^2)$. Extending it by zero outside the expanding peak interval gives an integrable majorant on the whole $\nu$ axis.

#### 3.3. The limiting peak integral

For each fixed $\nu$, (3.17) divided by $\delta\sqrt\lambda$ tends to
$T_\lambda-2\nu I+iB_\lambda$. Equations (3.12) and (3.15) give

$$
\mathcal H_\varepsilon
\left(\frac{\sqrt\lambda}{\delta}+\nu\right)
\longrightarrow
-\frac i\lambda R_\lambda
(T_\lambda-2\nu I+iB_\lambda)^{-1}
E_\lambda^TA^{-1/2}.
\tag{3.20}
$$

The filter power factors tend to $(1+r^2\lambda)^{-1}$ and $(1+s^2\lambda)^{-1}$, including zero for an infinite ratio. Since

$$
T_\lambda-2\nu I+iB_\lambda
=i(Z_\lambda+2i\nu I),
$$

Parseval applied to $e^{-Z_\lambda u}\mathbf 1_{u\ge0}$ gives

$$
\frac1{2\pi}\int_{\mathbb R}
(Z_\lambda+ivI)^{-1}Q_\lambda
(Z_\lambda^*-ivI)^{-1}\,dv=X_\lambda.
\tag{3.21}
$$

The change $v=2\nu$ shows that the positive-frequency peak contributes
$R_\lambda X_\lambda R_\lambda^T/(2\lambda^2)$, multiplied by the two bandwidth weights. The negative-frequency contribution is its complex conjugate, because the original system is real. Their sum is precisely the summand in (3.9). This also fixes the factor of two.

#### 3.4. All remaining frequencies

Choose constants
$0<\alpha<\sqrt{\lambda_{\min}(\widetilde C_0)}/2$ and
$A_0>2\sqrt{\lambda_{\max}(\widetilde C_0)}$, and then a sufficiently large fixed $R$.

On $R\le|\omega|\le\alpha/\delta$, the real part of $N_\varepsilon$ is uniformly positive: the stiffness exceeds the $\delta^2\omega^2I$ term, and the slow Schur correction is $O(\omega^{-2})$. Hence
$\|\mathcal H_\varepsilon\|\le C/|\omega|$, and this interval contributes at most $C/R$ to covariance.

On $\alpha\le|\Omega|\le A_0$ outside the fixed resonance intervals, $\widetilde C_0-\Omega^2I$ is uniformly invertible. Equations (3.11)–(3.12) give $\|\mathcal H_\varepsilon\|\le C\delta$. Its frequency-domain length is $O(\delta^{-1})$, so the contribution is $O(\delta)$.

On $|\Omega|\ge A_0$, the negative real part of $N_\varepsilon$ has magnitude at least $c\Omega^2$. Thus

$$
\|N_\varepsilon^{-1}\|\le C\Omega^{-2},\qquad
\|\mathcal H_\varepsilon\|\le C\delta|\Omega|^{-3}.
$$

Integration using $d\omega=d\Omega/\delta$ gives an $O(\delta)$ far-tail contribution. The uniformly bounded $O(\delta)$ stiffness perturbation is absorbed in each estimate. Scalar filtering never increases these bounds.

For fixed $R$, apply compact-frequency convergence and dominated convergence on every peak. Then let $R\to\infty$. This proves (3.9), with no omitted frequency mass. For a real vector $a$, $a^T\operatorname{Re}X_\lambda a=a^*X_\lambda a\ge0$. Orthogonal changes of the basis $E_\lambda$ conjugate all block matrices consistently, proving positivity and basis independence. $\square$

### 4. Consequences and a cancellation example

#### 4.1. Exact zero-defect criterion

For finite $r,s$, all weights in (3.9) are positive. The correction vanishes if and only if, for every $\lambda$,

$$
R_\lambda Z_\lambda^jQ_\lambda^{1/2}=0,
\qquad j=0,\ldots,\dim(E_\lambda)-1.
\tag{4.1}
$$

These are complex matrix equalities. Indeed, the Gramian formula (3.7) implies that a zero output quadratic form is equivalent to
$Q_\lambda^{1/2}e^{-Z_\lambda^*u}R_\lambda^Ta=0$ for every real $a$ and every $u\ge0$. Nonnegativity first gives zero almost everywhere, continuity gives zero everywhere, and differentiation at zero gives all powers. Cayley–Hamilton reduces them to the finite list in (4.1). Conversely, that list and the matrix exponential series give a zero Gramian output. In the fixed-spectrum case, (4.1) is equivalently
$Q_\lambda^{1/2}B_\lambda^jR_\lambda^T=0$.

If $Q\succ0$, each $X_\lambda\succ0$. The condition reduces to $OM^{-1}G=0$. With full retained-voltage observation, every nonzero coupling therefore leaves a nonzero defect whenever both bandwidth ratios are finite.

#### 4.2. Mean-square error under the same driving source

Construct (3.3) and the white static model (3.8) from the same Brownian driving vector, inserting the OU and sensor filters only in the full transfer. Then

$$
\mathbb E\bigl[(z_\varepsilon-O\dot x_K)
(z_\varepsilon-O\dot x_K)^T\bigr]
\longrightarrow\Sigma_{\rm fast}(r,s).
\tag{4.2}
$$

On compact frequencies the transfer difference tends uniformly to zero. On a moving resonance, the static transfer is $O(\delta)$ while (3.19) dominates the full transfer. The static transfer has $O(\delta)$ squared-integral mass above $\alpha/\delta$; the full transfer has uniformly bounded squared-integral mass. Cauchy–Schwarz therefore makes the high-frequency cross term vanish. The remaining intervals are bounded by the estimates of Section 3.4. This proves (4.2), which compares the two outputs under one common source rather than only their marginal variances.

For retained position, the peak transfer gains an additional factor $1/\omega$ and its covariance mass is $O(\varepsilon)$. The same partition shows that position mean-square error tends to zero. Accurate retained position therefore does not certify accurate retained voltage covariance.

A fixed positive sensor time also removes the moving-peak contribution. The limiting baseline must then be the correspondingly filtered Kron covariance. Similarly, a fixed positive input correlation time requires its colored static baseline. One must not use the white, unfiltered $\Sigma_K$ outside assumption (3.4).

These are stationary covariance and common-input mean-square statements. They do not establish convergence of the unfiltered voltage process in path space or at every nonzero lag; correlations of fast modes can continue to oscillate.

#### 4.3. Critical detuning of a statically cancelled source

Take one retained and two hidden nodes, with

$$
M=D=1,\quad H=3,\quad G=(1,1),\quad A=B=I_2,
$$

$$
C_0=2I_2,\qquad C_1=\begin{pmatrix}\kappa&0\\0&-\kappa\end{pmatrix},
\qquad Q=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\tag{4.3}
$$

The source is one balanced external current, injected at one hidden node and withdrawn at the other; the two hidden noises are correlated. For $\sqrt\varepsilon|\kappa|<1$, the retained-hidden inverse inductances are both 1, retained grounding inverse inductance is 1, and hidden grounding inverse inductances are $1\pm\sqrt\varepsilon\kappa$. Every element is positive, and the hidden capacitances and conductances are $\varepsilon$.

For the exact $C_\varepsilon=2I_2+\sqrt\varepsilon C_1$, the static input amplitude is

$$
GC_\varepsilon^{-1}(1,-1)^T
=-\frac{2\sqrt\varepsilon\kappa}{4-\varepsilon\kappa^2}.
$$

Therefore its unfiltered white voltage variance is exactly

$$
V_K(\varepsilon)=
\frac{2\varepsilon\kappa^2}{(4-\varepsilon\kappa^2)^2}.
\tag{4.4}
$$

OU and sensor filtering only reduce this value. Yet Theorem 3.1 gives

$$
\lim V_{\rm full}(\varepsilon)=
\frac{\kappa^2}{4(2+\kappa^2)(1+2r^2)(1+2s^2)}.
\tag{4.5}
$$

To verify (4.5) explicitly, the unique block has $\lambda=2$, $B_\lambda=I$, $T_\lambda=\operatorname{diag}(\kappa,-\kappa)/\sqrt2$, and $R_\lambda=(1,1)$. Equation (3.6) gives diagonal entries $1/2$ and

$$
(X_\lambda)_{12}=-\frac1{2-i\sqrt2\kappa}.
$$

Thus $R_\lambda X_\lambda R_\lambda^T=\kappa^2/(2+\kappa^2)$, proving the formula. At $\kappa=0$, exact symmetry cancels the entire transfer. For fixed nonzero $\kappa$, the static variance is $O(\varepsilon)$ while the full limit is positive for finite $r,s$.

The general fact that DC cancellation need not be dynamic cancellation is classical. The content of this example is the quantified critical splitting and its admissible passive realization. A common positive noise rescaling $q_\varepsilon$ multiplies both variances; for example, $q_\varepsilon=\varepsilon q_0$ controls the hidden-position scale while preserving the relative discrepancy, although the absolute difference then vanishes.

#### 4.4. Two orders of the mismatch limit

The same example gives two distinct iterated limits under white forcing and direct voltage observation. Write $C=\operatorname{diag}(2+\Delta,2-\Delta)$, with $|\Delta|<1$, independently of $\varepsilon$. Direct elimination of the two hidden coordinates gives the Laplace-domain transfer

$$
\mathcal H_{\varepsilon,\Delta}(s)=
\frac{-2\Delta s}
{(s^2+s+3)[Z_0(s)^2-\Delta^2]-2Z_0(s)},
\qquad Z_0(s)=\varepsilon s^2+\varepsilon s+2.
\tag{4.6}
$$

At $\Delta=0$, this transfer vanishes identically for every $\varepsilon>0$. For fixed nonzero $\Delta$, Corollary 3.2 applies to two distinct one-dimensional hidden eigenspaces. Each has unit damping and unit marginal noise intensity, so

$$
\lim_{\varepsilon\downarrow0}V_{\rm full}(\varepsilon,\Delta)
=\frac{2\Delta^2}{(4-\Delta^2)^2}
+\frac1{2(2+\Delta)^2}+\frac1{2(2-\Delta)^2}.
\tag{4.7}
$$

The first term is the correctly projected static covariance. The last two are the separated resonance contributions. Consequently,

$$
\lim_{\Delta\to0}\lim_{\varepsilon\downarrow0}
V_{\rm full}(\varepsilon,\Delta)=\frac14,
\qquad
\lim_{\varepsilon\downarrow0}\lim_{\Delta\to0}
V_{\rm full}(\varepsilon,\Delta)=0.
\tag{4.8}
$$

For the second equality, stability at each fixed $\varepsilon$ makes stationary covariance continuous in $\Delta$, and (4.6) gives its value at zero. The critical path $\Delta=\kappa\sqrt\varepsilon$ instead gives $\kappa^2/[4(2+\kappa^2)]$ by (4.5) with $r=s=0$. Its limits as $\kappa\to0$ and $|\kappa|\to\infty$ match the two iterated values. This matching does not assert convergence uniform in unbounded $\kappa$. With filters present, their bandwidth paths must be specified separately; (4.8) is a white, unfiltered statement.

### 5. A finite-parameter reversal under the same conductance budget

The next result concerns actual component allocation rather than an arbitrarily selected performance threshold. Take

$$
m=a=k=g=1,\quad h=c=2,\quad
d_\varepsilon(b)=1-\varepsilon b,\quad
1\le b\le2,\quad 0<\varepsilon\le\frac1{10},\quad q>0.
\tag{5.1}
$$

The retained and hidden shunt conductances are $1-\varepsilon b$ and $\varepsilon b$; their physical sum is exactly 1. The external white current intensity is the same for every design. All conductances are positive, and the inductive stiffness eigenvalues are 1 and 3.

#### Theorem 5.1. Opposite optimal endpoints and a loss bound

On the entire parameter box (5.1), the complete voltage variance is strictly decreasing in $b$, whereas the correctly forced static Kron variance is strictly increasing. Hence the complete and static objectives select $b=2$ and $b=1$, respectively. Moreover,

$$
V_{\rm full}(1)-V_{\rm full}(2)>\frac q{20},
\tag{5.2}
$$

and the relative loss from selecting the static optimum tends to $1/3$ as $\varepsilon\downarrow0$.

##### Proof

Define

$$
\alpha=1+(1-\varepsilon)b,
$$

$$
D=4b(1-\varepsilon b)(1-\varepsilon)^2
+\varepsilon\alpha^2+2\varepsilon b(1-\varepsilon b)\alpha.
$$

Theorem 2.1 gives $V=q\alpha/(2D)$. The sign of its derivative is the sign of the exact polynomial

$$
\begin{aligned}
P(b,\varepsilon)
={}&(4b^3-3b^2)\varepsilon^4
+(-8b^3-b^2+6b)\varepsilon^3\\
&+(4b^3+3b^2-4b-3)\varepsilon^2
+(b^2+2b+5)\varepsilon-4,
\end{aligned}
\tag{5.3}
$$

because $P=\alpha_bD-\alpha D_b$. For $1\le b\le2$, the fourth-, second-, and first-order coefficients are at most $20,33,13$; the third-order coefficient is negative. In particular,

$$
P\le-4+\frac{13}{10}+\frac{33}{100}+\frac{20}{10000}
=-\frac{296}{125}<0.
\tag{5.4}
$$

For the second coefficient one can use
$4b^3+3b^2-4b-3=(b-1)(4b^2+7b+3)$.
Thus the full objective is strictly decreasing. In contrast,

$$
V_K(b)=\frac q{8(1-\varepsilon b)},\qquad
V_K'(b)=\frac{q\varepsilon}{8(1-\varepsilon b)^2}>0.
\tag{5.5}
$$

For the loss certificate, put

$$
A_\varepsilon=4-4\varepsilon+2\varepsilon^2-\varepsilon^3,
\qquad
B_\varepsilon=8-11\varepsilon-4\varepsilon^2+4\varepsilon^3.
$$

Both are positive on the box; for example $A_\varepsilon\ge4-4/10-1/1000>0$ and $B_\varepsilon\ge8-11/10-4/100>0$. Direct rational simplification gives

$$
\frac{V(1)-V(2)}q-\frac1{20}
=\frac{Q_0(\varepsilon)}{20A_\varepsilon B_\varepsilon},
$$

$$
Q_0(\varepsilon)=4\varepsilon^6-12\varepsilon^5-47\varepsilon^4
+188\varepsilon^3-154\varepsilon^2-24\varepsilon+8.
\tag{5.6}
$$

Discarding its positive terms and bounding the negative terms gives

$$
Q_0\ge8-\frac{24}{10}-\frac{154}{100}
-\frac{47}{10000}-\frac{12}{100000}
=\frac{202759}{50000}>0.
$$

This proves (5.2). Finally, $V(1)\to q/4$ and $V(2)\to3q/16$, so
$(V(1)-V(2))/V(2)\to1/3$. $\square$

Any positive common rescaling $q_\varepsilon$, independent of $b$, preserves the opposite rankings and relative loss. Absolute losses scale with $q_\varepsilon$ and vanish if it vanishes.

At finite bandwidth ratios, (2.17) and continuity in $d_\varepsilon\to g$ give the limiting full objective

$$
\frac{qk^2}{2mc^2g}
+\frac{qa k^2}
{2m^2c^2b(1+r^2c/a)(1+s^2c/a)},
\tag{5.7}
$$

which is strictly decreasing in $b$. The scalar static variance decreases with retained damping for any common nonzero nonnegative input spectrum: at frequency $\omega$ its denominator contains
$(h-k^2/c-m\omega^2)^2+d^2\omega^2$.
This explains the competing design gradients. The explicit finite box $\varepsilon\le1/10$ in Theorem 5.1, however, has only been certified for white forcing and unfiltered output; (5.7) does not extend that numerical threshold to colored or filtered objectives.

### 6. Optimizing over the complete conductance interval

The fixed-$b$ family does not exhaust the design problem. We now allow the hidden conductance to use any fraction of a fixed physical budget. This section is proved directly from the complete two-node covariance; it does not substitute a diverging damping matrix into Theorem 3.1.

Fix

$$
m,g,q,k>0,\qquad h>k,\qquad c>k.
\tag{6.1}
$$

The hidden capacitance is $t>0$ and the hidden conductance is $z\in(0,g)$:

$$
\begin{aligned}
m\ddot x+(g-z)\dot x+hx-ky&=0,\\
t\ddot y+z\dot y+cy-kx&=\sqrt q\,\xi.
\end{aligned}
\tag{6.2}
$$

The external white intensity $q$ is independent of allocation. The grounding inverse inductances $h-k,c-k$ are positive. Define

$$
U_t(z)=tg+(m-t)z=t(g-z)+mz
$$

and the reciprocal performance function

$$
F_t(z)=k^2U_t(z)
+z(g-z)[c(g-z)+hz]
+\frac{(mc-th)^2z(g-z)}{U_t(z)}.
\tag{6.3}
$$

#### Proposition 6.1. Exact objective

The stationary retained-voltage variance is

$$
V_t(z)=\frac{qk^2}{2F_t(z)}.
\tag{6.4}
$$

Every term in (6.3) is nonnegative and the first is positive. Minimizing variance is therefore exactly maximizing $F_t$. Its continuous endpoint values are

$$
F_t(0)=k^2tg,\qquad F_t(g)=k^2mg.
\tag{6.5}
$$

##### Direct proof

Put $d=g-z$, $v=\dot x$, $w=\dot y$, $V=\mathbb E v^2$, $W=\mathbb E w^2$, $T=\mathbb E vy$, $J=\mathbb E vw$, $Z=\mathbb E xy$, $X=\mathbb E x^2$, and $Y=\mathbb E y^2$. Stationarity and Itô balance give

$$
kT=dV,\qquad zW+kT=\frac q{2t},\qquad
U_tJ=(th-mc)T,
\tag{6.6}
$$

$$
\begin{aligned}
mV&=hX-kZ,&tW&=cY-kZ,\\
mJ&=hZ+dT-kY,&tJ&=-kX+cZ-zT.
\end{aligned}
\tag{6.7}
$$

Multiply the last pair by $c,h$, eliminate $X,Y,Z$, and subtract. The result is

$$
(mc-th)J=(cd+hz)T-ktW+kmV.
$$

Substitution of (6.6) yields

$$
k^2tW=
\left[\frac{(mc-th)^2d}{U_t}+d(cd+hz)+k^2m\right]V.
$$

Using $zW+dV=q/(2t)$ now gives $qk^2/2=F_tV$, proving (6.4). No approximation is involved. The endpoint formulas are continuous extensions used below for compactness; the small-$t$ optima will lie strictly inside the positive-conductance interval. $\square$

#### 6.1. The outer cubic and the exact boundary penalty

Introduce

$$
C_* =mgc^2,\qquad
L=m(c^2-k^2)-cg^2,\qquad
A_*=g(h-2c),\qquad B_*=h-c,\qquad C_\dagger=c^2g^2.
\tag{6.8}
$$

For fixed $z>0$, the limit is the cubic

$$
F_0(z)=C_*-Lz+A_*z^2-B_*z^3.
\tag{6.9}
$$

Its continuous extension has $F_0(0)=C_*$, whereas the finite-$t$ endpoint (6.5) tends to zero. Optimizing the outer cubic and then setting the finite circuit's conductance to zero would therefore miss a singular boundary layer.

The following identity will control it:

$$
\begin{aligned}
F_t(z)=F_0(z)
&+t(g-z)(k^2-2ch+th^2/m)\\
&-\frac{t(mc-th)^2(g-z)^2}{mU_t(z)}.
\end{aligned}
\tag{6.10}
$$

To verify it, use $mz/U_t=1-t(g-z)/U_t$ in the last term of (6.3) and expand. On any compact subinterval of $(0,g]$, it gives convergence with every fixed number of derivatives and

$$
F_t(z)=F_0(z)+tF_1(z)+O(t^2),
\tag{6.11}
$$

$$
F_1(z)=(g-z)(k^2-2ch)-\frac{c^2(g-z)^2}{z},\qquad
F_1'(z)=\frac{c^2g^2}{z^2}+2ch-c^2-k^2.
\tag{6.12}
$$

The $O(t^2)$ bound is uniform with the first two derivatives on each such compact interval.

### 7. Complete global allocation classification

#### Theorem 7.1. Global optimum for small hidden capacitance

Under (6.1), there is a parameter-dependent $t_0>0$ such that for $0<t<t_0$, $F_t$ has a unique global maximizer $z_t$ on $[0,g]$, and $z_t\in(0,g)$. This is also the unique minimizer of voltage variance in the original open design interval. Its complete asymptotic classification is as follows.

**If $h<2c$:**

- For $L>0$,
  $$z_t=\frac{cg}{\sqrt L}\,t^{1/2}+O(t).$$
- For $L=0$,
  $$z_t=\left[\frac{c^2g}{2(2c-h)}\right]^{1/3}t^{1/3}
  +O(t^{2/3}).$$
- For $L<0$, $z_t$ tends to the unique root $z_0\in(0,g)$ of
  $$-L+2A_*z_0-3B_*z_0^2=0.$$

**If $h=2c$:**

- For $L>0$, the same square-root law holds.
- For $L=0$,
  $$z_t=\left(\frac{cg^2}{3}\right)^{1/4}t^{1/4}+O(t^{1/2}).$$
- For $L<0$, the interior limit is $z_0=\sqrt{-L/(3c)}$.

**If $h>2c$:** define

$$
L_c=\frac{A_*^2}{4B_*},\qquad z_p=\frac{A_*}{2B_*}.
\tag{7.1}
$$

- For $L>L_c$, the same square-root boundary law holds.
- For $L<L_c$, the limit is the interior maximum
  $$z_0=\frac{A_*+\sqrt{A_*^2-3B_*L}}{3B_*},$$
  and $F_0(z_0)>C_*$.
- For $L=L_c$, the outer cubic has equal maxima at $0$ and $z_p$, but the positive-$t$ optimum satisfies $z_t\to z_p$.

For the interior case with $h<2c$ and $B_*\ne0$, the same quadratic-root expression for $z_0$ applies. If $h=c$, it is $z_0=-L/(2cg)$. In every interior case, including coexistence,

$$
z_t=z_0-t\frac{F_1'(z_0)}{F_0''(z_0)}+O(t^2),
\tag{7.2}
$$

$$
\max_z F_t(z)=F_0(z_0)+tF_1(z_0)+O(t^2).
\tag{7.3}
$$

Here $F_0''(z_0)<0$. If $B_*\ne0$, its value is
$-2\sqrt{A_*^2-3B_*L}$; if $h=c$, it is $-2cg$. At coexistence it is $-A_*$.

All asymptotic constants depend on fixed parameters. These estimates do not assert uniformity when the parameters themselves approach a phase boundary with $t$.

#### 7.1. Optimal values in the boundary regimes

The three boundary laws share one form. Define $p,b_p$ by

| Boundary regime | $p$ | $b_p$ |
|---|---:|---:|
| $h\le2c,L>0$, or $h>2c,L>L_c$ | 1 | $L$ |
| $h<2c,L=0$ | 2 | $g(2c-h)$ |
| $h=2c,L=0$ | 3 | $c$ |

Set

$$
a_p=\left(\frac{C_\dagger}{pb_p}\right)^{1/(p+1)},
\qquad d_p=(p+1)b_pa_p^p.
\tag{7.4}
$$

There are finite constants $K,t_0>0$ such that for $0<t<t_0$,

$$
|z_t-a_pt^{1/(p+1)}|\le Kt^{2/(p+1)},
\tag{7.5}
$$

$$
\left|\max F_t-C_*+d_pt^{p/(p+1)}\right|\le Kt.
\tag{7.6}
$$

Consequently,

$$
\min V_t=\frac{qk^2}{2C_*}
\left[1+\frac{d_p}{C_*}t^{p/(p+1)}+O(t)\right].
\tag{7.7}
$$

The exponents $1/2,1/3,1/4$ describe allocated conductance. The corresponding reciprocal-objective losses have exponents $1/2,2/3,3/4$.

#### 7.2. Proof: the outer problem is solved globally

The endpoints satisfy

$$
F_0(g)=mgk^2<C_*,\qquad
F_0'(g)=-m(c^2-k^2)-hg^2<0.
\tag{7.8}
$$

Suppose first that $h\le2c$, so $A_*\le0$. If $B_*\ge0$, the derivative
$F_0'(z)=-L+2A_*z-3B_*z^2$ decreases on $(0,g)$. If $B_*<0$, it is convex, has negative initial slope, and is negative at $g$ by (7.8). For $L\ge0$, these facts make it negative throughout $(0,g)$: in the convex case compare its graph with the chord between its nonpositive endpoint values. Hence zero is the unique outer maximum, with leading loss $Lz$, $-A_*z^2$, or $cz^3$ in the respective boundary cases.

If $L<0$, the derivative starts positive and ends negative. A decreasing derivative crosses once. In the convex-quadratic case, its downward crossing is also unique before $g$, because its upward crossing, if present, must occur after a point where the value remains negative. The corresponding root is therefore the unique interior maximum. Solving the quadratic gives the expressions in the theorem.

For $h>2c$, both $A_*,B_*>0$, and

$$
F_0(z)-C_*=z[-L+A_*z-B_*z^2].
\tag{7.9}
$$

The bracket is a concave quadratic, maximized at $z_p\in(0,g/2)$, with value $L_c-L$. If $L>L_c$, it is negative everywhere. If $L=L_c$,

$$
F_0(z)-C_*=-B_*z(z-z_p)^2,
\tag{7.10}
$$

so only zero and $z_p$ maximize the cubic. If $L<L_c$, the maximum is strictly above $C_*$ and is the larger stationary root. This root lies below $g$ by (7.8). These observations establish all outer alternatives, not merely local critical points.

#### 7.3. Compactness across the discontinuous endpoint

Identity (6.10) gives uniform convergence on $[\eta,g]$ for every $\eta>0$. It also gives, for every sequence $t_j\to0,z_j\to0$,

$$
\limsup_j F_{t_j}(z_j)\le C_*:
$$

the last term is nonpositive, the middle term is $O(t_j)$, and $F_0(z_j)\to C_*$. Values tending to $C_*$ are attained by $z=\sqrt t$, while every fixed positive $z$ attains its outer value. Thus

$$
\max_{[0,g]}F_t\longrightarrow\max_{[0,g]}F_0.
\tag{7.11}
$$

If the outer maximum is a unique interior point, every optimizer tends to it, since a sequence tending to zero cannot reach a limiting value above $C_*$. If zero is the unique outer maximum, every optimizer tends to zero. At coexistence, only zero or $z_p$ can be a subsequential limit. The endpoint values (6.5), (7.8), and the positive limiting maximum in (7.11) imply that all sufficiently small-$t$ optimizers lie in $(0,g)$.

#### 7.4. Boundary scales and uniqueness

Assume the unique outer maximum is zero and

$$
C_*-F_0(z)=b_pz^p+O(z^{p+1}).
$$

We already know $z_t\to0$. Also $z_t/t\to\infty$. Otherwise, along a subsequence $z_t\le Rt$, the negative last term of (6.10) stays bounded away from zero while the other terms tend to $C_*$. This contradicts (7.11).

For sufficiently small $z$ and $t/z$, (6.10) yields constants $c_1,c_2,C>0$ with

$$
C_*-F_t(z)\ge c_1z^p+c_2t/z-Ct.
\tag{7.12}
$$

For example, use $C_*-F_0(z)\ge(b_p/2)z^p$, $g-z\ge g/2$, $|mc-th|\ge mc/2$, and $U_t(z)\le2mz$. A trial allocation $z=a_pt^{1/(p+1)}$ has loss at most a constant times $t^{p/(p+1)}$. Comparing the optimal loss with (7.12) shows that
$u_t=z_t/t^{1/(p+1)}$ stays in a fixed compact subset of $(0,\infty)$. This step makes the local balance a global statement.

Put $w=t^{1/(p+1)}$, $z=wu$, and define

$$
H_p(w,u)=\frac{C_*-F_{w^{p+1}}(wu)}{w^p}.
$$

On positive compact $u$ intervals, (6.10) and
$U_t(wu)=w[mu+w^pg-w^{p+1}u]$ show that $H_p$ extends smoothly to $w=0$ and converges in $C^2$ with an $O(w)$ remainder to

$$
\phi_p(u)=b_pu^p+\frac{C_\dagger}{u}.
\tag{7.13}
$$

This function has a unique minimum $a_p$, determined by
$pb_pa_p^{p+1}=C_\dagger$, with $\phi_p''(a_p)>0$. Compactness and uniform convergence give $u_t\to a_p$. The implicit-function theorem applied to $\partial_uH_p=0$ gives one local critical point with $u_t=a_p+O(w)$ and positive second derivative. Every global minimizer of the rescaled loss has already entered this neighborhood; hence the finite-$t$ global optimizer is unique. Rescaling proves (7.5), and evaluation proves (7.6). Since the square of $t^{p/(p+1)}$ is $O(t)$ for $p\ge1$, expansion of the reciprocal yields (7.7).

#### 7.5. Selection at coexistence

At $h>2c,L=L_c$, the outer loss near zero is $L_cz+O(z^2)$ with $L_c>0$. In a fixed small neighborhood of zero, (6.10) gives constants $a,b,C>0$ such that

$$
C_*-F_t(z)\ge az+\frac{bt}{z+t}-Ct.
\tag{7.14}
$$

For $z\ge\sqrt t$, the first term is at least $a\sqrt t$. For $z\le\sqrt t$, the second is at least $(b/2)\sqrt t$ for small $t$. Thus the entire boundary neighborhood has value at most $C_*-c_0\sqrt t+Ct$ for some $c_0>0$. But $F_t(z_p)=C_*+O(t)$ by (6.11), which is strictly larger for sufficiently small $t$. No global optimizer can approach zero. Every optimizer therefore tends to $z_p$, where $F_0''(z_p)=-A_*<0$.

#### 7.6. Interior uniqueness and expansions

At each strict interior maximum $z_0$, (6.11) holds in $C^2$ and $F_0''(z_0)<0$. The implicit-function theorem gives a unique nearby stationary point and

$$
z_t-z_0=-tF_1'(z_0)/F_0''(z_0)+O(t^2).
$$

All global optimizers have already been localized to this neighborhood, where $F_t''<0$. This stationary point is therefore the unique global maximum. Evaluating (6.11) there proves (7.3). The coexistence argument places its selected branch in the same situation. This completes Theorem 7.1. $\square$

### 8. Exact finite-capacitance characterization when $h=c$

When the two diagonal stiffness entries agree, the reciprocal objective has the exact form

$$
\begin{aligned}
F_t(z)={}&mgc^2+k^2tg
+[-L+(c^2-k^2)t]z-cgz^2\\
&-\frac{c^2mtg^2}{tg+(m-t)z}.
\end{aligned}
\tag{8.1}
$$

Consequently,

$$
F_t''(z)=-2cg
-\frac{2c^2mtg^2(m-t)^2}{[tg+(m-t)z]^3}<0
\tag{8.2}
$$

for every $t>0$, including $t=m$. This is strict concavity of the function being **maximized**. It is not an assertion that a strictly concave variance is minimized in the interior.

Define the endpoint derivatives

$$
D_0(t)=-L+(c^2-k^2)t+\frac{c^2m(m-t)}t,
$$

$$
D_g(t)=-L+(c^2-k^2)t-2cg^2+\frac{c^2t(m-t)}m.
\tag{8.3}
$$

Strict concavity gives a complete finite-$t$ characterization on $[0,g]$: the unique maximizer is zero if $D_0(t)\le0$, it is $g$ if $D_g(t)\ge0$, and otherwise it is the unique interior solution of

$$
-L+(c^2-k^2)t-2cgz
+\frac{c^2mtg^2(m-t)}{[tg+(m-t)z]^2}=0.
\tag{8.4}
$$

The endpoint alternatives cannot both occur because the derivative is strictly decreasing. For sufficiently small $t$, $D_0>0$ and $D_g<0$, recovering the interior optimum of Theorem 7.1. If a larger $t$ gives an endpoint optimum and the admissible interval is strictly open, the variance infimum is not attained; that case is not called an interior optimizer. At $t=m$, (8.1) reduces to

$$
F_m(z)=k^2mg+cgz(g-z),
$$

whose unique maximum is exactly $z=g/2$.

### 9. Interpretation, reproducibility, and remaining limits

The covariance theorem and the allocation theorem answer related but different questions. The first keeps the hidden capacitance and conductance proportional to $\varepsilon$, producing fast oscillations with order-one decay. The second chooses hidden conductance over the complete physical budget. In its boundary regimes, $z_t$ tends to zero more slowly than hidden capacitance; with $t=\varepsilon a$, the ratio $z_t/\varepsilon$ diverges. In its interior regimes, a positive hidden conductance remains, and a first-order hidden dissipative dynamic can survive when capacitance vanishes. The exact scalar objective, not an extrapolation of the fixed-$B$ matrix theorem, proves these design laws.

The three fractional allocation exponents are determined by the first nonzero boundary derivative of the outer objective, balanced against the exact $t/z$ penalty. The coexistence regime demonstrates why one must compare global branches: the outer objective can have equal maxima at zero and an interior point, yet the complete small-capacitance circuit selects the interior point. The transition is a transition of an optimization problem, not a thermodynamic phase transition or loss of dynamic stability.

The accompanying calculations provide supplementary checks. The scalar covariance formulas can be substituted into all stationary Lyapunov equations symbolically. The finite-budget derivative and regret bounds are rational polynomial certificates. For general networks, one can compare the block formulas with the covariance of the full augmented OU-and-sensor state model. The allocation objective has a rational derivative whose numerator is a finite-degree polynomial, allowing all feasible stationary points and both endpoints to be evaluated. Numerical agreement supports implementation checks; the global asymptotic proof is the analytical argument of Section 7, not a numerical optimizer.

Several limits remain explicit. No uniform estimate is claimed across parameter families approaching allocation phase boundaries with $t$. The network theorem gives a limit for fixed finite dimensions and specified critical clusters, not a dimension-independent finite-$\varepsilon$ error bound. The allocation phase diagram is for two grounded nodes, fixed stiffness, external white forcing at the hidden node, and unfiltered retained voltage. Its extension to general networks, arbitrary colored allocation objectives, uncertain components, or equilibrium noise budgets is not proved here. The finite white-noise reversal certificate cannot be transferred unchanged to a finite-bandwidth device.

If instantaneous OU variance is fixed, the intensity is $q_\varepsilon=2\sigma^2\tau_\varepsilon$. The absolute residue then scales with that quantity. If hidden resistor noise scales with its conductance, the noise family changes again. Neither case permits interpreting the fixed-$q$ residue as a universal equilibrium anomaly. For a linearized power-network application, sufficiently small excitation or an explicit scaling such as $q_\varepsilon=\varepsilon q_0$ is needed to control the hidden small-angle regime; covariances normalized by the common intensity still retain the stated relative comparisons.

The literature search did not identify the same complete conductance-budget classification in the sources inspected. This is a bounded source-comparison statement. Several directly relevant classical full texts were not obtained, so global priority or complete exclusion of equivalent earlier results is not asserted.

### References and source-access record

[1] L. Pagnier, R. Delabays, and M. Tyloo. *Nontrivial Kron Reduction for Power Grid Dynamics Modeling*. 2025 IEEE Kiel PowerTech, pp. 1–6. [DOI: 10.1109/PowerTech59965.2025.11180705](https://doi.org/10.1109/PowerTech59965.2025.11180705). The [arXiv v1](https://arxiv.org/abs/2409.09519) and the [author-hosted published PDF](https://delabays.xyz/docs/articles/Pagnier25.pdf) were inspected. Their forcing normalization and fixed-correlation-time reduction were distinguished from the joint limits here.

[2] B. K. Poolla, S. Bolognani, and F. Dörfler. *Optimal Placement of Virtual Inertia in Power Grids*. IEEE Transactions on Automatic Control 62(12), 6209–6220 (2017). [DOI: 10.1109/TAC.2017.2703302](https://doi.org/10.1109/TAC.2017.2703302). Publication metadata were verified against the [ETH record](https://old.control.ee.ethz.ch/publications/2017/5362.html); the technical comparison used the [author arXiv v5](https://arxiv.org/pdf/1510.01497), not a claim of byte-identical access to the 2017 typeset version.

[3] J. H. Chow, J. J. Allemong, and P. V. Kokotović. *Singular perturbation analysis of systems with sustained high frequency oscillations*. Automatica 14(3), 271–279 (1978). [DOI: 10.1016/0005-1098(78)90091-2](https://doi.org/10.1016/0005-1098(78)90091-2). Publisher metadata and abstract were available; full theorem-level comparison was not possible.

[4] M. El-Ansary and H. Khalil. *On the Interplay of Singular Perturbations and Wide-Band Stochastic Fluctuations*. SIAM Journal on Control and Optimization 24(1), 83–94 (1986). [DOI: 10.1137/0324004](https://doi.org/10.1137/0324004). Publisher abstract and metadata were inspected; the full text was not obtained.

[5] G. Blankenship and S. Sachs. *Singularly Perturbed Linear Stochastic Ordinary Differential Equations*. SIAM Journal on Mathematical Analysis 10(2), 306–320 (1979). [DOI: 10.1137/0510030](https://doi.org/10.1137/0510030). Publisher abstract and metadata were inspected; the full text was not obtained.

[6] T. Igusa, A. Der Kiureghian, and J. L. Sackman. *Modal decomposition method for stationary response of non-classically damped systems*. Earthquake Engineering & Structural Dynamics 12(1), 121–136 (1984). [DOI: 10.1002/eqe.4290120109](https://doi.org/10.1002/eqe.4290120109). Related primary technical material: T. Igusa and A. Der Kiureghian, *Dynamic Analysis of Multiply Tuned and Arbitrarily Supported Secondary Systems*, UCB/EERC-83/07 (1983), [NIST copy](https://nehrpsearch.nist.gov/static/files/NSF/PB84118272.pdf). The report's relevant spectral-moment and near-frequency sections were inspected, not all 241 pages.

[7] Y. L. Cheung and W. O. Wong. *H2 optimization of a non-traditional dynamic vibration absorber for vibration control of structures under random force excitation*. Journal of Sound and Vibration 330(6), 1039–1044 (2011). [DOI: 10.1016/j.jsv.2010.10.031](https://doi.org/10.1016/j.jsv.2010.10.031). The published model and core optimization equations were inspected in an author-hosted copy; all of its algebra was not independently rederived.

[8] T. Asami, O. Nishihara, and A. M. Baz. *Analytical Solutions to H-infinity and H2 Optimization of Dynamic Vibration Absorbers Attached to Damped Linear Systems*. Journal of Vibration and Acoustics 124(2), 284–295 (2002). [DOI: 10.1115/1.1456458](https://doi.org/10.1115/1.1456458). Metadata and related original society abstract were inspected; the complete 2002 text was not obtained.

[9] Ö. F. Tigli. *Optimum vibration absorber (tuned mass damper) design for linear damped systems subjected to random loads*. Journal of Sound and Vibration 331(13), 3035–3049 (2012). [DOI: 10.1016/j.jsv.2012.02.017](https://doi.org/10.1016/j.jsv.2012.02.017). The publisher's accessible material was inspected; the complete PDF was not obtained.

[10] I. Takewaki. *Displacement–acceleration control via stiffness–damping collaboration*. Earthquake Engineering & Structural Dynamics 28(12), 1567–1585 (1999). [DOI: 10.1002/(SICI)1096-9845(199912)28:12\<1567::AID-EQE882\>3.0.CO;2-1](https://doi.org/10.1002/(SICI)1096-9845(199912)28:12%3C1567::AID-EQE882%3E3.0.CO;2-1). Publisher abstract and metadata were inspected; the full text was not obtained.

[11] T. Jouini and Z. Sun. *Performance analysis and optimization of power systems with spatially correlated noise*. IEEE Control Systems Letters 5(1), 361–366 (2021; online 2020). [DOI: 10.1109/LCSYS.2020.3002219](https://doi.org/10.1109/LCSYS.2020.3002219). The [author institutional manuscript](https://lup.lub.lu.se/search/files/97544949/SDEs_for_a_mixed_power_generation.pdf), including its allocation formulation, was inspected.

[12] S. Y. Caliskan and P. Tabuada. *Towards Kron reduction of generalized electrical networks*. Automatica 50(10), 2586–2590 (2014). [DOI: 10.1016/j.automatica.2014.08.017](https://doi.org/10.1016/j.automatica.2014.08.017). Publisher abstract and model description were inspected. Dynamic RLC reduction itself is not claimed as a new subject here.

[13] P. V. Kokotović, H. K. Khalil, and J. O'Reilly. *Singular Perturbation Methods in Control: Analysis and Design*. SIAM. [DOI: 10.1137/1.9781611971118](https://doi.org/10.1137/1.9781611971118). Relevant stochastic-control chapter descriptions were inspected; the complete chapter was not obtained.


[14] T. Ikegame, K. Takagi, and T. Inoue. *Exact Solutions to $H_\infty$ and $H_2$ Optimizations of Passive Resonant Shunt Circuit for Electromagnetic or Piezoelectric Shunt Damper*. Journal of Vibration and Acoustics 141(3), 031015 (2019). [DOI: 10.1115/1.4042819](https://doi.org/10.1115/1.4042819). Metadata were verified against the authors' [Toyohashi institutional record](https://www.tut.ac.jp/english/university/faculty/me/post_76.html) and [Nagoya publication record](https://profs.provost.nagoya-u.ac.jp/html/100001883_ronbn_4_ja.html). The full text was not obtained. This is a precedent for exact passive-circuit optimization, not evidence that its model or results coincide with the conductance-budget classification proved here.


## Part II. Gap-free finite-parameter approximation

### 1. Model and exact coordinates

Let all spaces be finite dimensional. Assume real symmetric

\[
M,D\succ0,\qquad A,B,C\succ0,\qquad
\begin{pmatrix}H&-G\\-G^T&C\end{pmatrix}\succ0,
\qquad Q\succeq0.
\]

For a fixed \(\delta>0\), consider the white-input circuit

\[
\begin{split}
M\ddot x+D\dot x+Hx-Gy&=0,\\
\delta^2 A\ddot y+\delta^2 B\dot y-G^Tx+Cy
 &=Q^{1/2}\xi.
\end{split} \tag{G1}
\]

Thus \(\delta=\sqrt\varepsilon\), and this is the **original fixed hidden
mass/damping ratio** regime. It is different from a design family in which
actual hidden damping scales as \(\delta B\). Matrix entries may depend on
\(\delta\), provided the conditions and the constants stated below hold at
the parameter being certified. Coefficients are constant in physical time.

Define

\[
W=(A^{-1/2}CA^{-1/2})^{1/2},\quad
B_h=A^{-1/2}BA^{-1/2},\quad J=A^{-1/2}G^T,
\]
\[
N=A^{-1/2}Q^{1/2},\quad Q_h=NN^T,
\quad S=H-J^TW^{-2}J,
\quad L=M^{-1}J^TW^{-2}.
\tag{G2}
\]

Here \(S=H-GC^{-1}G^T\succ0\). Set

\[
r=\delta W\bigl(A^{1/2}y-W^{-2}Jx\bigr),\quad
p=\delta^2A^{1/2}\dot y,\quad
w=\dot x+Lp,\quad s=\binom{x}{w}.
\tag{G3}
\]

These are invertible linear state coordinates for every \(\delta>0\).
Introduce

\[
A_s=\begin{pmatrix}0&I\\-M^{-1}S&-M^{-1}D\end{pmatrix},\qquad
E=\binom{-L}{M^{-1}DL-LB_h},\qquad
G_s=\binom0{LN},
\tag{G4}
\]
\[
F_\delta=\begin{pmatrix}0&W/\delta\\-W/\delta&-B_h\end{pmatrix},
\qquad E_f=(0\ \ E),\qquad G_f=\binom0N.
\tag{G5}
\]

Direct differentiation, with the same Brownian motion in all equations,
gives the exact transformed system

\[
ds=(A_ss+Ep)\,dt+G_s\,d\mathcal W,
\tag{G6}
\]
\[
dr=\left(\frac{Wp}{\delta}
+\delta[-W^{-1}Jw+W^{-1}JLp]\right)dt,
\qquad
dp=\left(-\frac{Wr}{\delta}-B_hp\right)dt+N\,d\mathcal W.
\tag{G7}
\]

The observable is

\[
v=\dot x=w-Lp. \tag{G8}
\]

For clarity, the identities behind (G6) are

\[
\dot v=-M^{-1}Dv-M^{-1}Sx+\delta^{-1}M^{-1}J^TW^{-1}r,
\]
\[
\delta^{-1}M^{-1}J^TW^{-1}r
+L\dot p=-LB_hp+LN\xi.
\]

The \(\delta^{-1}\) force cancels in \(\dot w\). This cancellation is the
reason that the remaining feedback in the transformed equations is small.
No eigenbasis of \(W\) has been chosen.

In grouped coordinates \(X=(s,r,p)\), write

\[
A_c=\begin{pmatrix}A_s&E_f\\0&F_\delta\end{pmatrix},\qquad
\mathcal G=\begin{pmatrix}G_s\\G_f\end{pmatrix},
\]

and define the real matrix \(\mathcal R\) by

\[
\mathcal R(x,w,r,p)
 =(0,0,-W^{-1}Jw+W^{-1}JLp,0).
\tag{G9}
\]

Then the full transformed drift is exactly \(A_c+\delta\mathcal R\).

### 2. All constants needed for a finite certificate

All norms below are operator norms. They are not Frobenius norms, and no
dimension factor is suppressed in a constant. Put

\[
w_0=\lambda_{\min}(W),\quad b_0=\lambda_{\min}(B_h),\quad
b_1=\|B_h\|,\quad q=\|Q_h\|,
\]
\[
\ell=\|L\|,\quad e=\|E\|,\quad a=\|A_s\|,
\quad \rho=\|\mathcal R\|.
\tag{G10}
\]

One may use the computable overestimate
\(\rho\le\|W^{-1}J\|\sqrt{1+\ell^2}\).

Choose any real symmetric \(P_s\succ0\) for which

\[
A_s^TP_s+P_sA_s\preceq-I. \tag{G11}
\]

Such a matrix exists because the positive mass, damping, and Schur stiffness
make \(A_s\) Hurwitz. Define

\[
K_s=\sqrt{\frac{\lambda_{\max}(P_s)}{\lambda_{\min}(P_s)}},\qquad
\beta_s=\frac1{2\lambda_{\max}(P_s)},\qquad
t_s=\frac{K_s^2}{2\beta_s},
\tag{G12}
\]
\[
\alpha=\tfrac12\min\{\beta_s,b_0/6\},\qquad
K=K_s+\sqrt3+\frac{\sqrt3K_se}{\alpha}.
\tag{G13}
\]

The two small-parameter conditions for the common-input theorem are

\[
\boxed{\quad \delta b_1\le w_0,\qquad
\delta K\rho\le\alpha/2.\quad} \tag{G14}
\]

If \(\rho=0\), the second condition is automatic. Finally put

\[
\boxed{
\mathfrak D=
\frac{(1+\ell^2)K^2\rho}{\alpha^{3/2}}
+\frac{3e}{w_0\sqrt{b_0}}
 \left(1+\frac{aK_s}{\beta_s}\right),
\qquad
\mathfrak E=\ell\left(\sqrt{t_s}+\frac3{\sqrt{b_0}}\right).
} \tag{G15}
\]

These constants are conservative; no optimality claim is made for them.
They can be evaluated from the given matrices and a slow Lyapunov
certificate. A floating-point Lyapunov solve without certified inequalities
is a numerical diagnostic, not an exact certificate. Verified eigenvalue
and norm bounds, or an exact rational matrix satisfying (G11) with interval
bounds for the square root, can be substituted consistently.

Uniformity for a family requires common positive lower bounds on \(w_0,b_0\),
common upper bounds on the displayed norms, and common slow Lyapunov
constants. The theorem does **not** assert that arbitrary large networks
have a dimension-independent slow stability margin. It asserts that, under
such operator bounds, its estimate introduces no separate factor depending
on the number of vertices and no inverse internal spectral gap.

### 3. Decoupled physical approximation and a common-input theorem

Let \((r_0,p_0)\) be the stationary isolated oscillator

\[
dr_0=\delta^{-1}Wp_0\,dt,
\qquad dp_0=(-\delta^{-1}Wr_0-B_hp_0)dt+N\,d\mathcal W.
\tag{G16}
\]

Let \(s_K=(x_K,w_K)\) be the stationary Kron model

\[
ds_K=A_ss_K\,dt+G_s\,d\mathcal W.
\tag{G17}
\]

Both models use the **same** Brownian motion. Define

\[
\boxed{v_{\rm app}=w_K-Lp_0.} \tag{G18}
\]

Thus the prediction is computed from an uncoupled slow circuit and hidden
oscillator. Their finite-parameter output cross-covariance is retained.
This is a decoupling result, not a claim of lower total real state order.

#### Theorem G1. Finite-parameter approximation, uniform in internal gaps

Under the model assumptions and (G14), the full and approximate outputs can
be constructed in their stationary regimes from the same two-sided Brownian
motion, and

\[
\boxed{
\operatorname{Cov}(v-v_{\rm app})
\preceq \delta^2q\mathfrak D^2I.
} \tag{G19}
\]

For any fixed real output matrix \(O\), multiply the right side in operator
norm by \(\|O\|^2\); the stronger matrix form is
\(\operatorname{Cov}(O(v-v_{\rm app}))\preceq
\delta^2q\mathfrak D^2 OO^T\).

Moreover, let \(\phi\) be any common stable scalar frequency filter with
\(|\phi(i\omega)|\le1\) for all real \(\omega\). Then (G19) also holds for
the filtered difference \(\phi*(v-v_{\rm app})\). In particular it holds
after simultaneously using external OU current and a first-order sensor,
with

\[
\phi(i\omega)=
\frac1{(1+i\tau\omega)(1+i\theta\omega)},
\qquad \tau,\theta\ge0, \tag{G20}
\]

for arbitrary \(\tau,\theta\), including values depending on \(\delta\).
The filtered approximation applies the same scalar filters to both terms
of (G18), with the same source. It does not replace their exact finite-
parameter cross-covariance by zero.

#### Proof of Theorem G1

**Step 1: a uniform fast semigroup bound.** Set

\[
P_f=\begin{pmatrix}
I&(b_0\delta/2)W^{-1}\\
(b_0\delta/2)W^{-1}&I
\end{pmatrix}.
\]

The first condition of (G14) gives
\(\tfrac12I\preceq P_f\preceq\tfrac32I\). Direct multiplication gives

\[
F_\delta^TP_f+P_fF_\delta
=\begin{pmatrix}
-b_0I&-(b_0\delta/2)W^{-1}B_h\\
-(b_0\delta/2)B_hW^{-1}&b_0I-2B_h
\end{pmatrix}
\preceq-\frac{b_0}{2}I.
\tag{G21}
\]

Indeed the diagonal is at most \(-b_0I\), and the norm of the off-diagonal
block matrix is at most \(b_0\delta b_1/(2w_0)\le b_0/2\).
The energy inequality therefore implies

\[
\|e^{F_\delta t}\|\le\sqrt3e^{-b_0t/6},\qquad t\ge0.
\tag{G22}
\]

Likewise (G11) gives
\(\|e^{A_st}\|\le K_se^{-\beta_st}\).

**Step 2: the cascade and its small feedback.** The upper-right block of
\(e^{A_ct}\) is
\(\int_0^t e^{A_s(t-u)}E_fe^{F_\delta u}du\). Since
\(\beta_s,b_0/6\ge2\alpha\), its norm is at most
\(\sqrt3K_se\,t e^{-2\alpha t}\le
\sqrt3K_se\,\alpha^{-1}e^{-\alpha t}\). Consequently

\[
\|e^{A_ct}\|\le Ke^{-\alpha t}. \tag{G23}
\]

Variation of constants and the scalar Gronwall inequality imply

\[
\|e^{(A_c+\delta\mathcal R)t}\|
\le K e^{-(\alpha-\delta K\rho)t}
\le K e^{-\alpha t/2}. \tag{G24}
\]

Write \(X_c\) for the stationary cascade state and \(X\) for the full
transformed state, both driven by \(\mathcal Gd\mathcal W\). The noise bound
is

\[
\|\mathcal G\mathcal G^T\|
\le(1+\ell^2)q.
\tag{G25}
\]

Equation (G24) gives

\[
\|\operatorname{Cov}X\|
\le \frac{K^2(1+\ell^2)q}{\alpha}. \tag{G26}
\]

For a centered stationary vector process define its covariance radius by
\(\|Y\|_{\mathsf C}=\|\operatorname{Cov}Y\|^{1/2}\). Minkowski's
inequality for each scalar projection gives

\[
\left\|\int_0^\infty T(u)Y(t-u)du\right\|_{\mathsf C}
\le \int_0^\infty\|T(u)\|du\;\|Y\|_{\mathsf C}.
\tag{G27}
\]

The stationary error satisfies

\[
X-X_c=\delta\int_0^\infty e^{A_cu}\mathcal R X(t-u)du.
\]

Using (G23), (G26), and the output matrix
\(\mathcal H=(0\ I\ 0\ {-L})\), whose norm is at most
\(\sqrt{1+\ell^2}\), yields

\[
\|v-v_c\|_{\mathsf C}
\le\delta\sqrt q\,
\frac{(1+\ell^2)K^2\rho}{\alpha^{3/2}}.
\tag{G28}
\]

Here \(v_c=w_c-Lp_0\) is the cascade output.

**Step 3: remove the cascade forcing without discarding a resonance.** The
cascade and Kron slow states differ by

\[
s_c-s_K=\int_0^\infty e^{A_su}E p_0(t-u)du.
\]

The first equation of (G16) gives
\(p_0=\delta W^{-1}\dot r_0\). Integration by parts in mean square gives

\[
s_c-s_K=\delta EW^{-1}r_0(t)
+\delta\int_0^\infty A_se^{A_su}EW^{-1}r_0(t-u)du.
\tag{G29}
\]

The boundary at infinity vanishes by exponential slow stability and
stationarity. The fast covariance from (G22) satisfies

\[
\|\operatorname{Cov}(r_0,p_0)\|
\le\frac{3q}{2(b_0/6)}=\frac{9q}{b_0}. \tag{G30}
\]

Applying (G27) to (G29) proves

\[
\|v_c-v_{\rm app}\|_{\mathsf C}
\le\delta\sqrt q\,
\frac{3e}{w_0\sqrt{b_0}}
\left(1+\frac{aK_s}{\beta_s}\right).
\tag{G31}
\]

Adding (G28) and (G31) proves (G19).

**Step 4: filters.** The error is the output of a stable linear system with
white input. Its spectral covariance density is positive semidefinite at
each frequency. Multiplication by the scalar \(|\phi(i\omega)|^2\le1\)
can only decrease its integrated covariance in Loewner order. The filters
in (G20) commute with every transfer because they are scalar. Thus colored
input followed by scalar measurement filtering is precisely the common
filtering asserted in the theorem. This proves the all-bandwidth claim.
\(\square\)

### 3A. A sharper certificate after a second exact coordinate change

The following algebraic change removes the large cascade constant
without changing the approximation (G18).

It also avoids a mean-square integration-by-parts step.

Put

\[
T=EW^{-1},\qquad R_s=(0\ {-W^{-1}J}),\qquad
R_p=W^{-1}JL,\qquad \widehat s=s-\delta Tr.
\tag{G51}
\]

In \(\widehat X=(\widehat s,r,p)\) coordinates, the exact full drift is

\[
A_b+\Delta_\delta,\qquad A_b=\operatorname{diag}(A_s,F_\delta),
\tag{G52}
\]
\[
\Delta_\delta=
\begin{pmatrix}
-\delta^2TR_s&\delta A_sT-\delta^3TR_sT&-\delta^2TR_p\\
\delta R_s&\delta^2R_sT&\delta R_p\\
0&0&0
\end{pmatrix}.
\tag{G53}
\]

The noise matrix remains exactly \(\mathcal G\), because \(r\) has no
direct stochastic differential. With \(H_s=(0\ I)\), the exact output is

\[
v=(H_s\ 0\ {-L})\widehat X+\delta H_sTr.
\tag{G54}
\]

Define

\[
K_b=\max\{K_s,\sqrt3\},\qquad
\beta_b=\min\{\beta_s,b_0/6\},\qquad
t_w=\|H_sT\|.
\tag{G55}
\]

One can use the exact computed norm
\(c_\delta=\|\Delta_\delta\|/\delta\), or the explicit upper bound

\[
c_\delta\le\gamma_\delta
=\|D_1\|+\delta\|D_2\|+\delta^2\|D_3\|,
\tag{G56}
\]

where

\[
D_1=\begin{pmatrix}0&A_sT&0\\R_s&0&R_p\\0&0&0\end{pmatrix},\quad
D_2=\begin{pmatrix}-TR_s&0&-TR_p\\0&R_sT&0\\0&0&0\end{pmatrix},\quad
D_3=\begin{pmatrix}0&-TR_sT&0\\0&0&0\\0&0&0\end{pmatrix}.
\]

Assume instead of the second condition in (G14) that

\[
\delta b_1\le w_0,\qquad K_b\delta\gamma_\delta\le\beta_b/2.
\tag{G57}
\]

Then Theorem G1 holds with the generally sharper explicit constant

\[
\boxed{
\mathfrak D_{\rm sharp}(\delta)
=\frac{(1+\ell^2)K_b^2\gamma_\delta}{\beta_b^{3/2}}
+\frac{\sqrt{1+\ell^2}K_bt_w}{\sqrt{\beta_b}}.
} \tag{G58}
\]

The actual \(c_\delta\) may replace \(\gamma_\delta\) in (G57)–(G58).
For a uniform interval \(0<\delta\le\delta_0\), with fixed coefficients, use the monotone bound
\(\gamma_{\delta_0}\). For varying coefficients use \(\sup\|D_1\|+\delta_0\sup\|D_2\|+\delta_0^2\sup\|D_3\|\), with each supremum over that interval and uniform bounds for the other constants. Require the smallness conditions with these bounds. Every covariance and design inequality below also
holds with this replacement. The sum-frequency and cross-covariance
conditions (G40) are still required for the extra white simplification G2.

**Proof.** Subtract \(\delta T\,dr\) from (G6). The terms \(Ep\) and
\(TWp\) cancel exactly, and substituting \(s=\widehat s+\delta Tr\) gives
(G53). By (G22) and the slow certificate,
\(\|e^{A_bt}\|\le K_be^{-\beta_bt}\).
Variation of constants gives
\(\|e^{(A_b+\Delta_\delta)t}\|\le K_be^{-\beta_bt/2}\)
under (G57), and hence

\[
\|\operatorname{Cov}\widehat X\|
\le\frac{K_b^2(1+\ell^2)q}{\beta_b}.
\tag{G59}
\]

Let \(X_b=(s_K,r_0,p_0)\) be the decoupled state with the same noise.
Its common-input difference is

\[
\widehat X-X_b=\int_0^\infty e^{A_bu}\Delta_\delta
\widehat X(t-u)du.
\]

Using (G27), (G59), and (G54), and using
\(\|(H_s\ 0\ {-L})\|\le\sqrt{1+\ell^2}\), yields

\[
\|v-v_{\rm app}\|_{\mathsf C}
\le\delta\sqrt q\left[
\frac{(1+\ell^2)K_b^2\gamma_\delta}{\beta_b^{3/2}}
+\frac{\sqrt{1+\ell^2}K_bt_w}{\sqrt{\beta_b}}\right].
\]

Squaring gives (G19) with (G58). The filtering proof is unchanged.
\(\square\)

### 4. Finite covariance and design certificates

The Kron covariance bound from (G12) and the fast bound (G30), together with
Minkowski's inequality, give

\[
\|\operatorname{Cov}v_{\rm app}\|^{1/2}
\le\sqrt q\,\mathfrak E. \tag{G32}
\]

The same is true after any of the contractive scalar filters. Writing
\(v=v_{\rm app}+e_v\), using (G19), and bounding both cross-covariances by
Cauchy–Schwarz gives the explicit covariance estimate

\[
\boxed{
\|\Sigma_{\rm full}-\Sigma_{\rm app}\|
\le q\bigl(2\mathfrak E\mathfrak D\delta
+\mathfrak D^2\delta^2\bigr).
} \tag{G33}
\]

For a nonnegative output weight \(U\), the trace-risk error is bounded by
the right side multiplied by \(\operatorname{tr}U\). Equivalently,
the certificate can be applied after replacing the output by
\(U^{1/2}v\). For every \(\eta>0\), a PSD upper certificate is

\[
\Sigma_{\rm full}\preceq
(1+\eta)\Sigma_{\rm app}
+(1+\eta^{-1})\delta^2q\mathfrak D^2I.
\tag{G34}
\]

For \(0<\eta<1\), the corresponding lower certificate is

\[
\Sigma_{\rm full}\succeq
(1-\eta)\Sigma_{\rm app}
-(\eta^{-1}-1)\delta^2q\mathfrak D^2I.
\tag{G35}
\]

These follow from the scalar Young inequalities in every output direction.

Suppose a compact design class satisfies the hypotheses with common
certified constants, and let \(B_\delta\) be a common trace-risk error from
(G33). If an approximate design has objective at most \(\zeta\) above the
infimum of the approximate objective, then its full-model regret is at most

\[
2B_\delta+\zeta. \tag{G36}
\]

No optimizer-existence assumption is needed for this infimum statement.
For a finite set of candidate designs, an approximate objective separation
greater than the sum of their two individual error bounds certifies the
ordering in the complete circuit. Equations (G34)–(G35) likewise certify
voltage-noise constraints. These generic decision inequalities are not
themselves claimed as novel; their input is the new gap-free network
approximation and its finite-parameter error.

### 5. One complex Lyapunov equation for the white covariance

The decoupled model is valid at every permitted finite parameter and for
every permitted filter. White covariance admits a simpler PSD
approximation with no cluster enumeration.

Let \(X_\delta\) be the unique Hermitian PSD solution of

\[
\boxed{
\left(B_h+\frac{2iW}{\delta}\right)X_\delta
+X_\delta\left(B_h-\frac{2iW}{\delta}\right)=Q_h.
} \tag{G37}
\]

The real part of the drift is \(B_h\succ0\), so the integral solution
exists and is unique. Define

\[
\Sigma_{\rm rwa}=\Sigma_K+L\operatorname{Re}(X_\delta)L^T.
\tag{G38}
\]

Here \(\Sigma_K=\operatorname{Cov}w_K\), with the exact current \(C\) used
in its Schur complement. The label `rwa` describes the positive/negative
frequency decoupling used in the proof; it is not a literature-priority
claim. Formula (G38) is PSD.

For its explicit error define

\[
h_\delta=\frac{\delta}{2w_0-\delta b_1},\qquad
\eta_\delta=\frac{b_1^2}{b_0}h_\delta,
\]
\[
f_\delta=
\frac{h_\delta q(1+b_1/b_0)^2}{2(1-\eta_\delta)}.
\tag{G39}
\]

In addition to (G14), require

\[
\delta(a+b_1)<w_0,\qquad \eta_\delta<1.
\tag{G40}
\]

The denominator \(2w_0-\delta b_1\) is already positive under (G14).

#### Theorem G2. Gap-free white covariance certificate

Under these assumptions,

\[
\boxed{
\|\Sigma_{\rm full}-\Sigma_{\rm rwa}\|
\le q(2\mathfrak E\mathfrak D\delta+\mathfrak D^2\delta^2)
+\frac{2\delta\ell^2q}{w_0-\delta(a+b_1)}
+\ell^2 f_\delta.
} \tag{G41}
\]

For fixed common operator bounds this is \(O(\delta)\), with every
constant and denominator displayed. No minimum difference between two
eigenvalues of \(W\) is assumed or appears. The theorem therefore permits
exact multiplicities, crossings, multiple simultaneous collisions, and
arbitrary parameter-dependent relative separations.

#### Proof of Theorem G2

**Step 1: control the counter-rotating covariance.** For the isolated
oscillator put \(a_0=r_0+ip_0\), \(Z=B_h/2+iW/\delta\), and
\(H_b=B_h/2\). Then

\[
da_0=(-Za_0+H_b\overline{a_0})dt+iN\,d\mathcal W.
\tag{G42}
\]

Let \(C_a=\mathbb E[a_0a_0^*]\) and
\(T_a=\mathbb E[a_0a_0^T]\). Itô balance gives the exact pair

\[
ZC_a+C_aZ^*=Q_h+H_b\overline{T_a}+T_aH_b,
\tag{G43}
\]
\[
ZT_a+T_aZ^T=H_b\overline{C_a}+C_aH_b-Q_h.
\tag{G44}
\]

The solution \(C_0=2X_\delta\) of
\(ZC_0+C_0Z^*=Q_h\) satisfies
\(\|C_0\|\le q/b_0\), because
\(\|e^{-Zt}\|\le e^{-b_0t/2}\). Similarly,

\[
\|C_a-C_0\|\le\frac{b_1}{b_0}\|T_a\|.
\tag{G45}
\]

For the sum-frequency operator, define
\(\mathcal S_W(T)=WT+TW\). Its inverse has the exact integral formula

\[
\mathcal S_W^{-1}(Y)=\int_0^\infty e^{-Wu}Ye^{-Wu}du,
\qquad \|\mathcal S_W^{-1}\|\le\frac1{2w_0}.
\tag{G46}
\]

This is an operator-norm estimate on matrices, valid in every dimension.
Equation (G44)'s left operator is
\(i\mathcal S_W/\delta+\mathcal S_{B_h}/2\).
A Neumann expansion around the first term gives inverse norm at most
\(h_\delta\), since \(\|\mathcal S_{B_h}/2\|\le b_1\).
Consequently

\[
\|T_a\|\le h_\delta(b_1\|C_a\|+q).
\]

Combining this with (G45) and \(\|C_0\|\le q/b_0\) gives

\[
\|T_a\|\le
\frac{h_\delta q(1+b_1/b_0)}{1-\eta_\delta}.
\tag{G47}
\]

Finally
\(\operatorname{Cov}p_0=\tfrac12\operatorname{Re}(C_a-T_a)\), and so

\[
\|\operatorname{Cov}p_0-\operatorname{Re}X_\delta\|
\le \tfrac12(1+b_1/b_0)\|T_a\|
\le f_\delta.
\tag{G48}
\]

This argument uses the positive **sum** of any two frequencies through
\(\mathcal S_W\); it never divides by their difference. That distinction
is essential at spectral collisions.

**Step 2: the slow-fast common-source cross-covariance.** Let
\(Y=\operatorname{Cov}(s_K,(r_0,p_0))\). Stationarity gives

\[
A_sY+YF_\delta^T+G_sG_f^T=0.
\tag{G49}
\]

Write \(F_\delta=\mathcal J_W/\delta+D_f\), where

\[
\mathcal J_W=\begin{pmatrix}0&W\\-W&0\end{pmatrix},\qquad
D_f=\begin{pmatrix}0&0\\0&-B_h\end{pmatrix}.
\]

Right multiplication by \((\mathcal J_W^T)^{-1}\), whose norm is
\(1/w_0\), turns (G49) into a contraction equation whenever
\(\delta(a+b_1)<w_0\). As
\(\|G_sG_f^T\|\le\ell q\), it follows that

\[
\|Y\|\le\frac{\delta\ell q}{w_0-\delta(a+b_1)}.
\tag{G50}
\]

The output cross-covariance in (G18) therefore has norm at most
\(2\delta\ell^2q/[w_0-\delta(a+b_1)]\).
Combining this estimate and (G48) with the full-to-decoupled covariance
bound (G33) proves (G41). \(\square\)

### 6. Relation to the original fixed and critical cluster limits

For a fixed hidden spectrum, the large commutator in (G37) suppresses
cross terms between distinct eigenspaces. On a repeated eigenspace it
leaves the whole equation \(B_\lambda X+XB_\lambda=Q_\lambda\), not a
diagonalized scalar substitute. Moreover \(L\) restricted to that
eigenspace is \(\lambda^{-1}M^{-1}GA^{-1/2}E_\lambda\), matching the
old fixed-spectrum correction.

For a critical path
\(C_\delta=C_0+\delta C_1+o(\delta)\), differentiation of the positive
square root gives
\(W_0W_1+W_1W_0=A^{-1/2}C_1A^{-1/2}\). Inside the eigenspace of
\(W_0\) with eigenvalue \(\sqrt\lambda\), this implies
\(2W_1=\lambda^{-1/2}E_\lambda^TA^{-1/2}C_1A^{-1/2}E_\lambda\).
Thus the block of (G37) gives the complex conjugate of the old critical
Lyapunov equation; the real output covariance is the same. These
observations explain consistency. They are not needed in the proofs of
Theorems G1–G2, which apply directly at each finite \(\delta\).

Theorem G1 also covers covariance accuracy after arbitrary scalar
contractive filters without needing a prescribed limit of \(\tau/\delta\)
or \(\theta/\delta\). It should not be conflated with unfiltered process
path convergence: the approximate oscillator deliberately preserves the
fast oscillations.

### 7. Scope and honest remaining limits

- The small-parameter range is explicit but the displayed constants are
  conservative. A theorem with a tiny sufficient range still does not
  certify an untested practical parameter range.
- The matrix constants require positive damping and slow stability
  margins. They can blow up near loss of these margins; there is no claim
  of uniformity over all connected graphs without quantitative bounds.
- The arbitrary-bandwidth guarantee is for common scalar contractive
  filters. Independently filtered input coordinates or matrix-valued
  measurements require a separate argument.
- Theorem G2's simple covariance formula is a white-input, unfiltered
  formula. For finite colored/sensor parameters, use the actual filtered
  decoupled transfer of Theorem G1, including common-source cross terms.
- The approximation decouples the systems. It is not automatically a
  reduction in total state order or a proof that a particular optimization
  becomes convex.
- The design implications are finite certified errors and regrets under
  uniform assumptions. A general globally optimal conductance law is a
  separate result, not established by this note.
- Positive-definite matrices give a mechanical passive system. Ordinary
  grounded RLC graphs form the stated physical subclass. No new claim is
  made that every positive-definite matrix is a positive-edge graph.



## Part III. General-network resource design with a certified remainder

The scale in this part differs from Part II. Hidden capacitance is of order
$\delta^2$, whereas its physical conductance is of order $\delta$. This
is the scale on which the original square-root allocation law resides.
None of the conclusions below is obtained by substituting an unbounded
damping matrix into the fixed-ratio theorem.

### R1. Exact transformed model

Let $M,D_0,A,C$ be real symmetric positive definite matrices of sizes
$n,n,p,p$, respectively, and let
\[
\begin{pmatrix}H&-G\\-G^T&C\end{pmatrix}\succ0.
\]
Let $Q\succeq0$ be independent of design. Write $\mathcal D$ for a specified
linear map from symmetric $p\times p$ matrices to symmetric $n\times n$
matrices. The design $B$ is positive definite and satisfies
$D_0-\delta\mathcal D(B)\succ0$. Consider
\[
\begin{aligned}
M\ddot x+(D_0-\delta\mathcal D(B))\dot x+Hx-Gy&=0,\\
\delta^2A\ddot y+\delta B\dot y+Cy-G^Tx&=Q^{1/2}\xi.
\end{aligned} \tag{R1}
\]
The objective is $J_\delta(B)=\operatorname{tr}\operatorname{Cov}(O\dot x)$.
All inputs in this part are external white current sources. A colored or
conductance-dependent equilibrium noise problem requires a different
expansion.

For ordinary shunt budgets, take $B=\operatorname{diag}(b_i)$ and
$\mathcal D(B)=\sum_i b_iD_i$, where $D_i$ are nonnegative diagonal
matrices with $\operatorname{tr}D_i=1$. Then
\[
\operatorname{tr}(D_0-\delta\mathcal D(B))+\delta\sum_i b_i
=\operatorname{tr}D_0.
\]
Thus the same total physical shunt conductance is used at every design.
An arbitrary SPD matrix $B$ instead describes a generalized passive
multiport. It is not automatically a realizable resistor graph. Linear
graph, sparsity and resource restrictions can be imposed on the feasible
set when appropriate.

Set $S=H-GC^{-1}G^T$ and define
\[
A_0=\begin{pmatrix}0&I\\-M^{-1}S&-M^{-1}D_0\end{pmatrix},\qquad
A_1(B)=\begin{pmatrix}0&0\\0&M^{-1}\mathcal D(B)\end{pmatrix},
\]
\[
F(B)=\begin{pmatrix}0&I\\-A^{-1}C&-A^{-1}B\end{pmatrix},\qquad
J=\begin{pmatrix}0&0\\M^{-1}G&0\end{pmatrix},
\]
\[
E=\begin{pmatrix}0&-C^{-1}G^T\\0&0\end{pmatrix},\qquad
N=\binom0{A^{-1}Q^{1/2}},\qquad W=\operatorname{diag}(0,O^TO).
\tag{R2}
\]
The symbols $J,W$ are local to this part. With
$X=(x,\dot x)^T$ and $Y=(y-C^{-1}G^Tx,\delta\dot y)^T$, direct
differentiation gives the exact stochastic system
\[
dX=[(A_0+\delta A_1)X+JY]du,\qquad
dY=[\delta^{-1}FY+EX]du+\delta^{-1}N\,d\mathcal W_u. \tag{R3}
\]
The positive mass, damping and stiffness make the original quadratic
pencil Hurwitz. The same argument makes $A_0$ and $F$ Hurwitz. No
simultaneous diagonalization is needed here.

### R2. A finite-parameter covariance expansion

Write $P=\operatorname{Cov}X$, $R=\operatorname{Cov}(X,Y)$ and
$\widehat Z=\delta\operatorname{Cov}Y$. On
\[
\mathcal V=\operatorname{Sym}(2n)\oplus
\mathbb R^{2n\times2p}\oplus\operatorname{Sym}(2p)
\]
use the square root of the sum of squared Frobenius norms. Define
\[
\begin{aligned}
\mathcal L_0(P,R,\widehat Z)
&=(A_0P+PA_0^T+JR^T+RJ^T,\;RF^T+J\widehat Z,\;
F\widehat Z+\widehat ZF^T),\\
\mathcal L_1(P,R,\widehat Z)
&=(A_1P+PA_1^T,\;A_0R+PE^T,\;0),\\
\mathcal L_2(P,R,\widehat Z)
&=(0,\;A_1R,\;ER+R^TE^T).
\end{aligned} \tag{R4}
\]
Stationarity of (R3) is exactly
\[
(\mathcal L_0+\delta\mathcal L_1+\delta^2\mathcal L_2)u_\delta
=(0,0,-NN^T),\qquad u_\delta=(P,R,\widehat Z). \tag{R5}
\]
The operator $\mathcal L_0$ is invertible. To solve its equations, solve
the final fast Lyapunov equation, multiply the middle equation by
$F^{-T}$, and then solve the first slow Lyapunov equation. Invertibility
therefore does not depend on differences between hidden frequencies.

Define
\[
u_0=\mathcal L_0^{-1}(0,0,-NN^T),\quad
u_1=-\mathcal L_0^{-1}\mathcal L_1u_0,\quad
\kappa_j=\|\mathcal L_0^{-1}\mathcal L_j\|,
\]
\[
e_\delta=\delta\kappa_1+\delta^2\kappa_2,\qquad
C_\delta=\left[\kappa_2+
\frac{(\kappa_1+\delta\kappa_2)^2}{1-e_\delta}\right]\|u_0\|.
\tag{R6}
\]

#### Theorem R1. Explicit error and the correctly forced baseline

If $e_\delta<1$, then
\[
\boxed{\|u_\delta-u_0-\delta u_1\|\le C_\delta\delta^2.} \tag{R7}
\]
Let $P_0,P_1$ be the first components of $u_0,u_1$. The matrix $P_0$ is
independent of $B$ and is the correctly forced Kron covariance. Moreover,
\[
\boxed{|J_\delta(B)-J_0-\delta f(B)|
\le\|W\|_F C_\delta(B)\delta^2,}\qquad
J_0=\operatorname{tr}(WP_0),\quad f(B)=\operatorname{tr}(WP_1).
\tag{R8}
\]
Certified upper bounds may replace the induced norms in (R6).
Floating-point singular values alone are diagnostics, not certified bounds.

##### Proof

Put $T=\delta\mathcal L_0^{-1}\mathcal L_1+
\delta^2\mathcal L_0^{-1}\mathcal L_2$. Since $\|T\|\le e_\delta<1$,
\[
u_\delta=(I+T)^{-1}u_0,\qquad
(I+T)^{-1}=I-T+T^2(I+T)^{-1}.
\]
Subtract $u_0+\delta u_1$ and use
$\|(I+T)^{-1}\|\le(1-e_\delta)^{-1}$ to obtain (R7).
The actual stationary covariance exists by passivity, so the unique
solution of (R5) is that covariance; the approximation is not assumed PSD.

For the baseline, let $Z_{-1}$ solve
\[
FZ_{-1}+Z_{-1}F^T+NN^T=0,
\qquad R_0=-JZ_{-1}F^{-T}.
\tag{R9}
\]
Multiplying the Lyapunov identity on both sides by $F^{-1},F^{-T}$ gives
\[
F^{-1}NN^TF^{-T}=-F^{-1}Z_{-1}-Z_{-1}F^{-T}.
\]
Substitution in the first equation of (R5) at order zero yields
\[
A_0P_0+P_0A_0^T+KQK^T=0,\qquad
K=\binom0{M^{-1}GC^{-1}}.
\tag{R10}
\]
This is exactly the forced Kron model. The next coefficient is
\[
R_1=-(A_0R_0+P_0E^T)F^{-T},
\]
\[
A_0P_1+P_1A_0^T+A_1P_0+P_0A_1^T+JR_1^T+R_1J^T=0.
\tag{R11}
\]
Finally the Frobenius trace inequality proves (R8). $\square$

The same argument works in any fixed norm on $\mathcal V$, with its
induced operator norm. Replace $\|W\|_F$ by the dual norm of
$u\mapsto\operatorname{tr}(WP)$. For rational data, the maximum absolute
coordinate norm, using upper-triangular coordinates for symmetric blocks,
gives exact rational row-sum bounds. This is used in the finite example
below. Matrix dimension enters these computable norms; this theorem does
not claim an unconditional dimension-independent bound.

### R3. A matrix-convex first-order objective

Assume now $A=aI$, $C=cI$, $Q=qI$ with $a,c,q>0$. Retained matrices
$M,D_0,H,G,O$ remain unrestricted within the stated hypotheses; the full
system need not have modal damping. In particular, $B$ need not commute
with $G^TG$, output Gramians or the resource debit.

Let
\[
K_0=\binom0{M^{-1}G},\qquad T_0=\binom0G,\qquad
V=\frac{q}{2c^3}A_0K_0-\frac1{c^2}P_0T_0,
\]
and let $Y_0\succeq0$ solve
\[
A_0^TY_0+Y_0A_0=-W. \tag{R12}
\]
Define the symmetric matrix $\mathcal A$ by its linear pairing with
every symmetric $B$:
\[
\begin{aligned}
\operatorname{tr}(\mathcal A B)
={}&\operatorname{tr}[Y_0(A_1(B)P_0+P_0A_1(B)^T)]\\
&+\operatorname{tr}[(V^TY_0K_0+K_0^TY_0V)B],
\end{aligned}
\]
and put
\[
\mathcal B=\frac{qa}{2c^2}K_0^TWK_0\succeq0. \tag{R13}
\]

#### Theorem R2. Matrix design law

The coefficient in (R8) is exactly
\[
\boxed{f(B)=\operatorname{tr}(\mathcal A B)
+\operatorname{tr}(\mathcal B B^{-1}).} \tag{R14}
\]
It is convex on the positive-definite cone, including after convex linear
realizability and budget constraints. If $\mathcal B\succ0$, it is
strictly convex. This does not assert convexity of the exact finite-
$\delta$ covariance objective.

If both $\mathcal A,\mathcal B\succ0$ and the feasible set is the full
SPD cone, the unique minimizer is
\[
B_* =\mathcal A^{-1/2}
(\mathcal A^{1/2}\mathcal B\mathcal A^{1/2})^{1/2}
\mathcal A^{-1/2}, \tag{R15}
\]
with minimum
$2\operatorname{tr}[(\mathcal A^{1/2}\mathcal B\mathcal A^{1/2})^{1/2}]$.
An additional graph constraint may exclude this matrix, in which case
one must solve the constrained convex problem. If $\mathcal B$ is
singular, neither a unique interior minimizer nor (R15) is asserted.

##### Proof

Direct substitution in (R9) gives
\[
Z_{-1}=\operatorname{diag}\left(\frac q{2c}B^{-1},
\frac q{2a}B^{-1}\right),\qquad
R_{0,r}=\frac q{2c^2}K_0,\quad
R_{0,u}=-\frac q{2c}K_0B^{-1}.
\]
Using the explicit inverse
\[
F^{-1}=\begin{pmatrix}-B/c&-aI/c\\I&0\end{pmatrix}
\]
in (R11) gives
\[
R_{1,r}=VB-\frac{qa}{2c^2}A_0K_0B^{-1}.
\tag{R16}
\]
Take the trace of (R11) against $Y_0$. The inverse term becomes
\[
\begin{aligned}
&-\frac{qa}{2c^2}\operatorname{tr}
\{Y_0[A_0K_0B^{-1}K_0^T+K_0B^{-1}K_0^TA_0^T]\}\\
&\hspace{12mm}=\frac{qa}{2c^2}
\operatorname{tr}(WK_0B^{-1}K_0^T),
\end{aligned}
\]
by (R12). The other terms are the definition of $\mathcal A$.
This proves (R14).

The convexity and square-root minimizer are classical matrix optimization
facts. For completeness, in a nonzero symmetric direction $T$ the second
derivative of the inverse term is
\[
2\operatorname{tr}(\mathcal B B^{-1}T B^{-1}T B^{-1}),
\]
which is nonnegative, and positive when $\mathcal B\succ0$: conjugation
by $B^{-1/2}$ reduces it to the trace of a positive definite weight times
a nonzero squared symmetric matrix. The gradient equation is
$B\mathcal A B=\mathcal B$, whose unique SPD solution is (R15).
Positive-definite $\mathcal A,\mathcal B$ also give coercivity at the
boundary and at infinity. This proves existence and uniqueness. $\square$

### R4. Arbitrarily many physical shunts and distinct hidden frequencies

Suppose instead
\[
A=\operatorname{diag}(a_i),\quad C=\operatorname{diag}(c_i),\quad
Q=\operatorname{diag}(q_i),\quad B=\operatorname{diag}(b_i),
\]
where $a_i,c_i,b_i>0$, $q_i\ge0$, and
$\mathcal D(B)=\sum_i b_iD_i$. The retained network is still arbitrary.
Let $g_i$ be column $i$ of $G$ and set
\[
h_i=\binom0{M^{-1}g_i},\quad e_i=\binom0{-g_i/c_i},\quad
K_i=\begin{pmatrix}0&0\\0&M^{-1}D_i\end{pmatrix},
\]
\[
\ell_i=\frac{q_i}{2c_i^3}A_0h_i+\frac1{c_i}P_0e_i,
\]
\[
\alpha_i=\operatorname{tr}
\{Y_0[K_iP_0+P_0K_i^T+h_i\ell_i^T+\ell_i h_i^T]\},\qquad
\beta_i=\frac{q_i a_i}{2c_i^2}\|OM^{-1}g_i\|^2.
\tag{R17}
\]

#### Theorem R3. Separable physical design law

The same exact coefficient is
\[
\boxed{f(b)=\sum_i\left(\alpha_i b_i+\frac{\beta_i}{b_i}\right).}
\tag{R18}
\]
No separation condition on the frequencies $\sqrt{c_i/a_i}$ is required.
If every $\alpha_i,\beta_i>0$, the unconstrained positive minimizer is
$b_i^*=\sqrt{\beta_i/\alpha_i}$. A compact box or linear budget remains
a convex design problem even when some $\alpha_i\le0$. Zero $\beta_i$
or a nonpositive $\alpha_i$ does not justify the unconstrained interior
formula.

##### Proof

The fast position and velocity covariances in (R9) have diagonal entries
$q_i/(2b_ic_i)$ and $q_i/(2a_ib_i)$. Therefore
\[
R_{0,r,i}=\frac{q_i}{2c_i^2}h_i,\qquad
R_{0,u,i}=-\frac{q_i}{2b_ic_i}h_i,
\]
and (R11) gives
\[
R_{1,r,i}=b_i\ell_i-
\frac{q_i a_i}{2c_i^2b_i}A_0h_i.
\]
The identity $2h_i^TY_0A_0h_i=-h_i^TWh_i$ supplies the inverse term
in (R17); all other terms are linear in $b_i$. Thus (R18) follows.
The scalar convexity and square-root formula follow by differentiation.
$\square$

For one retained node with unit voltage output $O=1$, $D_i=1$, $M=m$
and $D_0=g$, (R17) reduces to
\[
J_0=\frac{\sum_j q_j k_j^2/c_j^2}{2mg},\quad
\alpha_i=\frac{J_0}{g}\left(1-\frac{k_i^2}{c_i^2}\right)
-\frac{q_i k_i^2}{2m^2c_i^3},\quad
\beta_i=\frac{q_i a_i k_i^2}{2m^2c_i^2}.
\tag{R19}
\]
With one hidden node this recovers the previously proved positive-slope
square-root allocation. The new formula (R18), however, permits arbitrary
retained-network size and any number of hidden shunts. It does not remove
the original cube-root, fourth-root, coexistence or nonzero-allocation
branches, whose scales lie outside a fixed compact $b$-domain.

### R5. Guarantees for the original objective

Let $\mathcal K$ be a fixed compact subset of SPD designs. Assume
$D_0-\delta\mathcal D(B)\succ0$ and uniform certified bounds
$e_\delta(B)\le e_*<1$ and $\|W\|_FC_\delta(B)\le C_*$ for
$B\in\mathcal K$, $0<\delta\le\delta_0$. Such finite bounds exist
on compact positive-definite families by continuity after choosing a
sufficiently small $\delta_0$; they are not guaranteed for an arbitrary
prescribed $\delta_0$. Computing useful bounds is a separate certification
problem.

#### Corollary R4. Finite design loss and ordering

If $\widehat B$ minimizes $f$ on $\mathcal K$, then
\[
0\le J_\delta(\widehat B)-\min_{B\in\mathcal K}J_\delta(B)
\le2C_*\delta^2. \tag{R20}
\]
For an approximate surrogate solution with error $\eta$, the upper bound
is $\delta\eta+2C_*\delta^2$. If $f$ is $\mu$-strongly convex on a
convex $\mathcal K$, every exact optimizer $B_\delta$ satisfies
\[
\|B_\delta-\widehat B\|_F\le\sqrt{4C_*\delta/\mu}. \tag{R21}
\]
For prescribed $B_1,B_2$, the inequality
\[
f(B_2)-f(B_1)>
\delta\|W\|_F[C_\delta(B_1)+C_\delta(B_2)] \tag{R22}
\]
certifies $J_\delta(B_1)<J_\delta(B_2)$.

To prove (R20), apply (R8) to the surrogate and exact optimizers and
cancel the common baseline and the favorable first-order difference.
The approximate variant is identical. Strong convexity and the
constrained first-order inequality give
$f(B_\delta)-f(\widehat B)\ge(\mu/2)\|B_\delta-\widehat B\|_F^2$;
the two value bounds give an upper bound $2C_*\delta$, proving (R21).
Equation (R22) follows by applying the two individual error estimates.
These are standard consequences of a uniform approximation, not separate
claims of a new optimization principle.

The admissible physical class here is $\delta B$, $B\in\mathcal K$.
The corollary does not certify a global optimum over all order-one hidden
conductances or a uniform guarantee when $\mathcal K$ approaches the
singular SPD boundary. A parameter-wide global assertion of that kind
would conflict with the original interior-allocation examples.

### R6. Exact rational certificate and scientific checks

Take $m=a=q=k=1$, $h=c=2$, retained conductance $1-\delta b$,
hidden conductance $\delta b$, and $1\le b\le3$. The total physical
conductance is exactly one. The formulas give
\[
J_0=\frac18,\qquad f(b)=\frac b{32}+\frac1{8b},\qquad
f(b)-f(2)=\frac{(b-2)^2}{32b}.
\tag{R23}
\]
Using maximum absolute covariance coordinates, exact rational
row-sum estimates on the full interval give
\[
\kappa_1\le\frac{29}{4},\qquad
\kappa_2\le\frac92,\qquad\|u_0\|\le\frac12.
\]
At $\delta_0=1/10000$, the upper bounds are
\[
e_{\delta_0}\le\frac{145009}{200000000},\qquad
C_{\delta_0}\delta_0^2\le
\frac{4565261}{15988399280000}.
\tag{R24}
\]
All these bounds also apply conservatively for
$0<\delta\le\delta_0$. Thus $b=2$ has a certified regret at most
$4565261/7994199640000$ throughout this range, with the sharper
$2C_{\delta_0}\delta^2$ bound at each individual parameter. The same
certificate proves $b=2$ strictly better than $b=1$. These conservative
thresholds are mathematical certificates, not a claimed optimal practical
operating range.

The accompanying script verifies (R23) and the interval bounds with
exact rational arithmetic. Separate floating-point diagnostics evaluate
24 networks with diagonal hidden data and 12 noncommuting matrix
designs, comparing the first correction with the full stationary
Lyapunov covariance. The diagnostics distinguish numerical agreement
from exact certification; they do not infer the universal theorem from
finitely many networks.

### R7. Relation to established methods

Lyapunov perturbation, inverse-matrix convexity, the matrix-square-root
minimizer and the uniform-error-to-regret argument are established tools.
More specifically, Truhar, Tomljanović and Puvača [S10] already combine
a near-modal Lyapunov approximation, residual estimates and linear-plus-
inverse damping objectives. Nakić [S11] treats a class of global
unstructured damping optima; Truhar and Veselić [S12] give low-rank
Lyapunov error estimates for damping optimization. General
input-output reduction for damping design appears in [S13], and fixed-
conductance convex allocation with inverse traces in [S14].

The precise candidate increment here is the derivation from the same
physical retained/hidden partition, with mass $\delta^2$, actual hidden
conductance $\delta$, retained-budget debit and specified external
noise, without assuming near-modal damping of the full network. The
certificate binds the surrogate to the original objective. It is not a
claim that the broad optimization pattern is new, that all matrix
optima are graph-realizable, or that a fixed compact design window
settles the unrestricted global network problem. The cost of certifying
the covariance operators can be large; no computational speedup is
claimed without a corresponding complexity or numerical comparison.


## Part IV. Primary-source comparison and references

The strongest directly related optimization comparison is [S10], which already combines a near-modal Lyapunov approximation, residual control, linear/inverse damping terms and a square-root optimizer. The present theorems are not presented as the origin of that method pattern. Their stated differences are the physical retained/hidden partition, the distinct small-capacitance design scale, the resource debit, and the precise finite-parameter guarantees. [S2]–[S4] already provide broad stochastic reduction and averaging results. [S6] treats a related control problem; its model-internal inertia-allocation conclusions are not contradicted here.

The classical 1978/1979/1986 singular-perturbation sources remain abstract/metadata-level comparisons. No original passage was found directly announcing the full joint continuation problem as an open conjecture. Neither negative search results nor a structural difference is treated as a global-priority certificate.

**[S1]** Laurent Pagnier; Robin Delabays; Melvyn Tyloo. *Nontrivial Kron Reduction for Power Grid Dynamics Modeling*. 2025 IEEE Kiel PowerTech, 1–6 (2025). [DOI 10.1109/PowerTech59965.2025.11180705](https://doi.org/10.1109/PowerTech59965.2025.11180705). Access: full primary HTML; Sections III–V and conclusion inspected.

**[S2]** Martin Redmann; Melina A. Freitag. *Balanced model order reduction for linear random dynamical systems driven by Lévy noise*. Journal of Computational Dynamics, 5, 1 & 2, 33–59 (2018). [DOI 10.3934/jcd.2018002](https://doi.org/10.3934/jcd.2018002). Access: 32-page WIAS preprint retrieved; Section 2, Lemmas 2.7/2.9, Theorems 2.10/2.11 and application scope inspected.

**[S3]** Carsten Hartmann. *Balanced model reduction of partially observed Langevin equations: an averaging principle*. Mathematical and Computer Modelling of Dynamical Systems, 17, 5, 463–490 (2011). [DOI 10.1080/13873954.2011.576517](https://doi.org/10.1080/13873954.2011.576517). Access: 28-page author manuscript retrieved; Sections 4.1–4.4, Theorem 4.1, Section 5 error discussion inspected.

**[S4]** Guan Huang; Sergei Kuksin. *Averaging and mixing for stochastic perturbations of linear conservative systems*. Russian Mathematical Surveys, 78, 4, 585–633 (2023). [DOI 10.4213/rm10081](https://doi.org/10.4213/rm10081). Access: 39-page author manuscript retrieved; Sections 1–4, statements/discussion of Theorems 5.5 and 7.4 inspected.

**[S5]** Tim Heib et al.. *Bounding the rotating wave approximation for coupled harmonic oscillators*. Journal of Physics A: Mathematical and Theoretical, 58 (2025). [DOI 10.1088/1751-8121/adcd16](https://doi.org/10.1088/1751-8121/adcd16). Access: Institutional final 56-page PDF retrieved; abstract/introduction/model scope inspected, not all proofs.

**[S6]** Bala Kameshwar Poolla; Saverio Bolognani; Florian Dörfler. *Optimal Placement of Virtual Inertia in Power Grids*. IEEE Transactions on Automatic Control, 62, 12, 6209–6220 (2017). [DOI 10.1109/TAC.2017.2703302](https://doi.org/10.1109/TAC.2017.2703302). Access: 11-page author manuscript retrieved; model, design statements and conclusion inspected.

**[S7]** Joe H. Chow; John J. Allemong; Petar V. Kokotović. *Singular perturbation analysis of systems with sustained high frequency oscillations*. Automatica, 14, 3, 271–279 (1978). [DOI 10.1016/0005-1098(78)90091-2](https://doi.org/10.1016/0005-1098(78)90091-2). Access: Publisher abstract and metadata only; formal PDF attempt failed.

**[S8]** Mohamed El-Ansary; Hassan Khalil. *On the Interplay of Singular Perturbations and Wide-Band Stochastic Fluctuations*. SIAM Journal on Control and Optimization, 24, 1, 83–94 (1986). [DOI 10.1137/0324004](https://doi.org/10.1137/0324004). Access: Publisher abstract and metadata only; formal PDF unavailable.

**[S9]** G. Blankenship; S. Sachs. *Singularly Perturbed Linear Stochastic Ordinary Differential Equations*. SIAM Journal on Mathematical Analysis, 10, 2, 306–320 (1979). [DOI 10.1137/0510030](https://doi.org/10.1137/0510030). Access: Publisher abstract and metadata only; formal PDF unavailable.

**[S10]** Ninoslav Truhar; Zoran Tomljanović; Matea Puvača. *An Efficient Approximation for Optimal Damping in Mechanical Systems*. International Journal of Numerical Analysis and Modeling, 14, 2, 201–217 (2017). [DOI 10.4208/ijnam.v14.n2.p201](https://doi.org/10.4208/ijnam.v14.n2.p201). Access: 17-page primary PDF retrieved; Sections 3–5, Theorem 4.1, Corollary 4.1, equations 44–47 and conclusion inspected.

**[S11]** Ivica Nakić. *Minimization of the trace of the solution of Lyapunov equation connected with damped vibrational systems*. Mathematical Communications, 18, 1, 219–229 (2013). [Primary source](https://hrcak.srce.hr/en/101454). Access: 11-page primary PDF retrieved; Section 2 Theorem 2, equation 26 and Example 2 inspected.

**[S12]** Ninoslav Truhar; Krešimir Veselić. *An Efficient Method for Estimating the Optimal Dampers' Viscosity for Linear Vibrating Systems Using Lyapunov Equation*. SIAM Journal on Matrix Analysis and Applications, 31, 1, 18–39 (2009). [DOI 10.1137/070683052](https://doi.org/10.1137/070683052). Access: 22-page author-hosted journal PDF retrieved; abstract, model, Section 4 error discussion and example applying equation 4.18 inspected; full ADI proof not rederived.

**[S13]** Zoran Tomljanović; Christopher Beattie; Serkan Gugercin. *Damping optimization of parameter dependent mechanical systems by rational interpolation*. Advances in Computational Mathematics, 44, 1797–1820 (2018). [DOI 10.1007/s10444-018-9605-9](https://doi.org/10.1007/s10444-018-9605-9). Access: 25-page author manuscript retrieved; model, H2 objective, reduction-method scope and numerical comparisons inspected.

**[S14]** Arpita Ghosh; Stephen Boyd; Amin Saberi. *Minimizing Effective Resistance of a Graph*. SIAM Review, 50, 1, 37–66 (2008). [DOI 10.1137/050645452](https://doi.org/10.1137/050645452). Access: 30-page author-hosted journal PDF retrieved; model and Sections 2–4, particularly Section 4.3 inverse-trace dual and suboptimality certificate, inspected.


## Part V. Complete-budget optimization through resonance clusters

### 1. The design question and its relation to the retained baseline

The earlier cumulative manuscript proves covariance convergence for each fixed positive-definite hidden damping matrix and a different first-order design expansion on compact uniformly positive-definite sets. Pointwise covariance convergence does not justify minimizing over a complete resistor budget: minimizing sequences can approach singular damping, and singular damping can either destroy stability of a resonant envelope or remain stable through detuning. The purpose of the following theorem is to distinguish these two boundary behaviors and justify optimization on the whole budget polytope.

The argument uses classical modal stability, resonance asymptotics, Fatou's lemma, and compact variational convergence. Those tools are not claimed as inventions. The statement proved here is the uniform treatment of a prescribed physical elimination, correlated white forcing, moving resonance clusters, and the complete physical allocation set, including its hypocoercively stable semidefinite boundary.

### 2. Model and assumptions

Let the retained dimension be n and the hidden dimension be p. Fix real symmetric positive-definite matrices M,D,A,C0, a real symmetric C1, a coupling G in R^(n by p), and H such that

\[
L_0=\begin{pmatrix}H&-G\\-G^T&C_0\end{pmatrix}\succ0.
\]

Let Q be positive definite, and let O be a real output matrix. For delta>0 define C_delta=C0+delta C1 and consider the physical circuit

\[
M\ddot x+D\dot x+Hx-Gy=0,\qquad
\delta^2 A\ddot y+\delta^2 B\dot y+C_\delta y-G^Tx=Q^{1/2}\xi,
\tag{U1}
\]

with output z=O dot x. The noise is external white current with a covariance intensity independent of the design. No equilibrium fluctuation-dissipation assertion is made.

The feasible set K is an arbitrary nonempty compact subset of the real positive-semidefinite p by p matrices. An important ordinary-circuit example is

\[
K=\left\{B(w)=\sum_{e=1}^{m}w_e a_ea_e^T:
w_e\ge0,\quad \sum_e c_e w_e=g\right\},
\tag{U2}
\]

where a_e=e_i for a shunt and a_e=e_i-e_j for an edge resistor, c_e>0 are actual specified component costs, and g>0. At each delta the physical conductance of component e is delta^2 w_e. Thus every feasible design uses exactly delta^2 g of the same physical weighted budget. The retained conductance D is fixed. The unweighted actual sum corresponds to c_e=1; it is not in general tr B.

Put

\[
\widetilde C_0=A^{-1/2}C_0A^{-1/2},\quad
\widetilde C_1=A^{-1/2}C_1A^{-1/2},\quad
\widetilde B=A^{-1/2}BA^{-1/2},\quad
\widetilde Q=A^{-1/2}QA^{-1/2}.
\]

For each distinct eigenvalue lambda>0 of C0tilde, let E_lambda have orthonormal columns spanning its complete eigenspace, of dimension d_lambda. Set

\[
B_\lambda(B)=E_\lambda^T\widetilde B E_\lambda,\quad
Q_\lambda=E_\lambda^T\widetilde Q E_\lambda\succ0,
\quad T_\lambda=\lambda^{-1/2}E_\lambda^T\widetilde C_1E_\lambda,
\quad R_\lambda=OM^{-1}GA^{-1/2}E_\lambda.
\tag{U3}
\]

Assume each real pair (R_lambda,T_lambda) is observable: no nonzero eigenvector of T_lambda belongs to ker R_lambda. Equivalently the stacked matrix with blocks R_lambda T_lambda^j, 0<=j<d_lambda, has full column rank. This assumption is substantive; it excludes undetected resonant modes and is not implied by positive noise intensity.

Define Z_lambda(B)=B_lambda(B)-i T_lambda. Call a design envelope-stable when every eigenvalue of every Z_lambda has strictly positive real part. Assume K contains at least one envelope-stable design. Positive-definite B is sufficient, but is not required.

For an envelope-stable B, define X_lambda(B) by

\[
Z_\lambda X_\lambda+X_\lambda Z_\lambda^*=Q_\lambda,
\qquad X_\lambda=\int_0^\infty e^{-Z_\lambda t}Q_\lambda e^{-Z_\lambda^*t}\,dt,
\tag{U4}
\]

and the scalar envelope objective

\[
\Phi(B)=\sum_\lambda\lambda^{-2}
\operatorname{tr}\bigl(R_\lambda\operatorname{Re}X_\lambda(B)R_\lambda^T\bigr).
\tag{U5}
\]

Set Phi(B)=+infinity for every other B in K. Let J_delta(B)=tr Cov(z) in (U1). Let J_K be the corresponding scalar stationary covariance in the correctly forced static limit

\[
M\ddot x_K+D\dot x_K+(H-GC_0^{-1}G^T)x_K=GC_0^{-1}Q^{1/2}\xi.
\tag{U6}
\]

### 3. Preliminary stability and coercivity

#### Lemma U1. Boundary stability of a resonant envelope

For real symmetric B0>=0 and T, the spectrum of Z=B0-iT lies in the closed right half-plane. It lies in the open right half-plane exactly when no eigenvector of T lies in ker B0.

Proof. If Zv=mu v, take real parts of v*Zv=mu||v||^2. If Re mu=0, then v*B0v=0 and therefore B0v=0; the eigenvalue equation reduces to -iTv=mu v. Conversely any such vector gives an imaginary eigenvalue. This also proves that a purely imaginary eigenvector spans a reducing subspace for both B0 and T, since both are Hermitian. This is a classical undamped-mode test, used here at the cluster level. QED.

#### Lemma U2. Uniform full-circuit stability on K

There is delta0>0 such that (U1) is asymptotically stable for every B in K and every 0<delta<delta0. Consequently J_delta is finite and continuous on K and attains its minimum.

Proof. First C_delta and the full stiffness remain positive definite for small delta. Positive mass, positive-semidefinite damping, and positive stiffness imply that a quadratic-pencil root can have nonnegative real part only if it is a nonzero purely imaginary root with an undamped eigenvector. The retained damping D>0 then forces the retained part x to vanish. For such an eigenvector y, one must have

\[
Gy=0,\quad By=0,\quad C_\delta y=\delta^2\omega^2Ay.
\tag{U7}
\]

It is enough to show that (G A^-1/2,C0tilde+delta C1tilde) has no unobserved eigenvector for all sufficiently small positive delta. Suppose otherwise. Normalize corresponding vectors v_j and take delta_j down to zero. Pass to a convergent subsequence with v_j->v in a C0tilde eigenspace E_lambda. The eigenvalues theta_j satisfy theta_j=lambda+O(delta_j) by the min-max principle. Projection onto the complementary eigenspaces gives (I-E_lambda E_lambda^T)v_j=O(delta_j). Project the eigenvalue equation onto E_lambda, divide by delta_j, and pass to another subsequence. The nonzero vector u=E_lambda^T v is then an eigenvector of E_lambda^T C1tilde E_lambda, hence of T_lambda. But G A^-1/2 v=0 implies R_lambda u=0, contradicting observability. This contradiction does not depend on B. Stability is therefore uniform in the stated sense of the same delta0, although a uniform decay rate as delta->0 is not asserted. For fixed delta, continuity of the stable Lyapunov solution and compactness of K prove existence of a minimizer. QED.

#### Lemma U3. Envelope cost diverges at its unstable boundary

Phi is continuous on the envelope-stable part of K. If B_j->B in K and B is not envelope-stable, then Phi(B_j)->+infinity, with infinity allowed among the terms. In particular Phi is lower semicontinuous and has a nonempty compact minimizer set contained in the stable part of K.

Proof. Continuity on a stable neighborhood follows from invertibility of the Lyapunov operator. For divergence, choose a cluster and a unit eigenvector u of T_lambda with B_lambda(B)u=0. By observability R_lambda u is nonzero. For Q_lambda>=q0 I, the integrand in its output Gramian satisfies

\[
\operatorname{tr}(R e^{-Zt}Q e^{-Z^*t}R^T)
\ge q_0\|R e^{-Zt}\|_F^2
\ge q_0\|Ru\|^2.
\]

The last expression is independent of t because e^-Zt u is a unit phase times u. On each finite time interval the integrand is continuous in B. Fatou's lemma, followed by increasing the interval, yields divergence of the stable costs. The lower semicontinuity and minimizer statement follow from compactness and existence of one finite-cost design. QED.

### 4. Covariance convergence including moving boundary designs

#### Lemma U4. Locally uniform convergence at every stable boundary design

If B_delta->B and B is envelope-stable, then

\[
J_\delta(B_\delta)\longrightarrow J_K+\Phi(B).
\tag{U8}
\]

In fact this convergence is uniform on any compact subset of the envelope-stable part of K. Positive definiteness of B is not assumed.

Proof. We give the replacement for the positive-damping argument in the earlier critical-cluster proof. The frequency transfer of the complete model is

\[
H_\delta(\omega)=i\omega O F_\omega^{-1}G A^{-1/2}N_\delta(\omega)^{-1}A^{-1/2},
\]

\[
F_\omega=H-\omega^2M+i\omega D,
\quad N_\delta=\widetilde C_0+\delta\widetilde C_1-\delta^2\omega^2I
+i\delta^2\omega\widetilde B
-A^{-1/2}G^TF_\omega^{-1}GA^{-1/2}.
\tag{U9}
\]

On every fixed compact frequency interval, block inversion converges uniformly to the correctly projected transfer from (U6). The limiting pencil is invertible there, and B ranges over a compact set.

Near a positive resonance put omega=sqrt(lambda)/delta+nu. Eliminate the fixed complementary C0tilde eigenspaces. On any bounded nu interval the scaled resonant block converges uniformly to

\[
\sqrt\lambda\bigl(T_\lambda-2\nu I+iB_\lambda(B)\bigr).
\tag{U10}
\]

For an envelope-stable B this matrix is invertible for every real nu, by Lemma U1. On a bounded interval its minimum singular value is bounded away from zero, uniformly for B in a compact stable design set. For large |nu| within a fixed neighborhood of sqrt(lambda) in Omega=delta omega, the real scalar term

\[
\frac{\lambda-\Omega^2}{\delta}=-\nu(2\sqrt\lambda+\delta\nu)
\]

dominates the bounded detuning, damping and complementary Schur terms. Choose the fixed neighborhood small enough that |2sqrt(lambda)+delta nu|>=sqrt(lambda), and then choose a fixed large nu cutoff. A Neumann estimate supplies the bound C/(1+|nu|) for the output transfer throughout the expanding peak interval. This proof uses stability of the complex cluster pencil on bounded nu and domination on large nu, not a lower eigenvalue bound for B.

The limiting positive-peak transfer is

\[
-\frac{i}{\lambda}R_\lambda
(T_\lambda-2\nu I+iB_\lambda)^{-1}E_\lambda^TA^{-1/2}.
\tag{U11}
\]

Its squared norm has an integrable common majorant C/(1+nu^2). Dominated convergence and Parseval give one half of the lambda summand in (U5). The negative-frequency peak is its conjugate and gives the other half.

For completeness, no covariance mass is lost between these windows. Choose a fixed large R, a small alpha below every positive resonance, and a large A0 above all of them. On R<=|omega|<=alpha/delta, real stiffness dominates in N_delta and F_omega^-1=O(omega^-2), yielding ||H_delta||<=C/|omega| and an integrated bound C/R. On alpha<=|Omega|<=A0 outside the peak windows, the fixed real spectral gaps give ||H_delta||<=C delta and squared-integral mass O(delta). On |Omega|>=A0, the negative mass term dominates, giving ||H_delta||<=C delta |Omega|^-3 and another O(delta) mass bound. All constants are uniform in a compact stable design set because K bounds B, and all coercivity on bounded resonance windows was supplied by (U10). Taking delta->0 and then R->infinity proves (U8) and its local uniformity. QED.

#### Lemma U5. Full-circuit cost diverges along envelope-unstable designs

If B_delta->B and B is not envelope-stable, then J_delta(B_delta)->+infinity.

Proof. Select a cluster and a unit vector u as in Lemma U3, with T_lambda u=t u. At all real nu except the finite set of imaginary-pole frequencies, the rescaled transfer still converges pointwise to (U11), since its limiting matrix is invertible there. On the reducing subspace spanned by u,

\[
(T_\lambda-2\nu I+iB_\lambda)^{-1}u=(t-2\nu)^{-1}u.
\]

Since Q_lambda>=q0 I and R_lambda u is nonzero, the trace of the limiting positive-peak covariance density is at least a positive constant times |t-2nu|^-2. Its integral over any interval containing t/2 is infinite. The original covariance integrands are nonnegative. Fatou's lemma on the translated finite nu interval therefore forces J_delta to diverge. No bound or limit interchange at the singular frequency itself is used. QED.

### 5. Complete-budget optimization theorem

#### Theorem U. Optimization across all semidefinite boundary allocations

Under the assumptions in Section 2,

\[
\boxed{\lim_{\delta\downarrow0}\min_{B\in K}J_\delta(B)
=J_K+\min_{B\in K}\Phi(B).}
\tag{U12}
\]

If eta_delta->0 and B_delta is any eta_delta-near-minimizer of J_delta on K, then its distance to argmin_K Phi tends to zero. In particular every limit point is an envelope-stable global minimizer. If that minimizer is unique, every such design converges to it. Conversely any fixed minimizer Bstar of Phi, even if singular, is asymptotically optimal for the complete physical circuit:

\[
J_\delta(B_\star)-\min_{B\in K}J_\delta(B)\longrightarrow0.
\tag{U13}
\]

Near-optimal designs uniformly avoid the envelope-unstable subset of K for all sufficiently small delta. This does not require them to avoid the singular-matrix boundary: a singular B can have a stable B_lambda-iT_lambda and can be the unique optimum.

Proof. Evaluate J_delta at one stable design. Lemma U4 gives a finite uniform upper bound for small delta. By compactness, any sequence of near-minimizers has a subsequence converging to B. Lemma U5 excludes envelope instability of B. Lemma U4 then identifies the cost limit as J_K+Phi(B). Evaluating at a minimizer of Phi gives the matching limsup. Therefore Phi(B)=min Phi and (U12) follows. The distance-to-argmin assertion follows by contradiction and another compact subsequence. Uniform avoidance of the unstable set follows similarly from compactness of K and Lemma U5. Evaluating at any fixed limiting minimizer proves (U13). These steps also give the sequential Gamma-liminf and recovery properties for J_delta-J_K and the extended-valued Phi; the explicit conclusions above do not require that terminology. QED.

#### Exact scope

The theorem uses fixed finite dimensions and a fixed compact physical budget polytope. It allows zero individual shunts, edge-only damping, arbitrary eigenvalue multiplicities of C0, arbitrary correlated Q>0, and multiple critical clusters with a common physical design. It does not provide a dimension-uniform rate, a bound uniform as observability is lost, or an error rate for optimizers. It does not optimize the split between retained and hidden total conductance, and does not cover a conductance-dependent noise law. A low-rank noise covariance requires a different excitation condition and is not silently included.

The result addresses an asymptotic global optimization over the entire specified budget. It does not assert that finite-delta minimizers equal their limits, or that a phase threshold in the envelope is unchanged at finite delta.

### 6. A simple ordinary four-node realization

Take n=p=2, M=D=H=I2, G=(1/2)I2, A=C0=I2, Q=I2, and

\[
C_1=T=\operatorname{diag}(\omega/2,-\omega/2),\qquad
O=2(1,-1),\qquad \omega\ne0.
\tag{U14}
\]

Each retained node is linked by inverse inductance 1/2 to its matching hidden node, and has inverse grounding inductance 1/2. The hidden grounding inverse inductances are 1/2+delta omega/2 and 1/2-delta omega/2; both are positive when delta|omega|<1. There is a hidden resistor edge of conductance delta^2 e and hidden shunts delta^2 s1,delta^2 s2, with

\[
B=\begin{pmatrix}s_1+e&-e\\-e&s_2+e\end{pmatrix},
\quad s_1,s_2,e\ge0,\quad s_1+s_2+e=g>0.
\tag{U15}
\]

The whole-component conductance budget is 2+delta^2 g. All elements are ordinary positive passive components when their allocation is positive; zero allocation means that component is omitted. Every minimizing limiting design with nonzero omega has e>0, so the ungrounded network is connected through the edge resistor. The output is a calibrated voltage difference. Here R=(1,-1), T has two distinct eigenvalues and both eigenvectors are visible; J_K=1. Theorem U therefore gives

\[
\min J_\delta\longrightarrow1+\min_{s_1+s_2+e=g} (1,-1)X(1,-1)^T,
\tag{U16}
\]

where (B-iT)X+X(B+iT)=I. This is the complete original physical allocation simplex, not a compact set bounded away from zero shunts. The separately derived exact envelope calculation determines its phase diagram.

The correctly projected static model at any fixed delta is independent of B and hence indifferent among all hidden conductance allocations. It is not a uniquely defined policy. In particular, the feasible allocation (s1,s2,e)=(0,g,0) is static-optimal but envelope-unstable and has J_delta->infinity, while the true optimal value has the finite limit (U16). Thus no uniform approximation ratio can be guaranteed for an arbitrary optimizer of that static criterion. This is a quantified limitation of an indifferent objective; it is not a statement that every tie-breaking rule must fail.



## Part VI. Detuning costs and physical resistor allocation

### 1. Setup and an accretive stability criterion

Let `B,H` be real symmetric `d by d` matrices, with `B` positive semidefinite,
and put

\[
 Z=B-iH.
\]

We call this pair admissible if every eigenvalue of `Z` has strictly positive
real part. For `Q` positive definite, the covariance is then the unique
Hermitian positive-definite solution

\[
 ZX+XZ^*=Q,
 \qquad X=\int_0^\infty e^{-Zu}Qe^{-Z^*u}\,du.                 \tag{1}
\]

**Lemma 1 (stability including the resistor boundary).** The pair is
admissible if and only if `ker B` contains no nonzero eigenvector of `H`.

**Proof.** If `Zv=lambda v`, then
`Re(lambda) ||v||^2 = v^* B v >= 0`. Equality forces `Bv=0`; the
eigen-equation becomes `Hv=i lambda v`, so `v` is an eigenvector of `H`.
Conversely any such vector gives a purely imaginary eigenvalue of `Z`.
This proves the equivalence. Positivity of the integral in (1) follows from
`Q>0`; convergence and uniqueness are the ordinary stable Lyapunov theorem.
For real `H,B`, a complex vector in an eigenspace of real symmetric `H`
can be replaced by a nonzero real or imaginary part in the same joint kernel.
Thus the criterion is equivalent over real and complex vectors. QED.

### 2. Exact loss identity and a quantitative noncommuting-detuning penalty

In this section `Q,W` are real symmetric positive definite and
`tr B = g > 0`. Define

\[
 A=(W^{1/2}QW^{1/2})^{1/2},\quad s=\operatorname{tr}A,
 \quad X_*={s\over 2g}W^{-1/2}AW^{-1/2},
 \quad J_*={s^2\over2g}.                                    \tag{2}
\]

For a solution of (1), let `J=tr(WX)`. These quantities are real.
The zero-detuning optimum (2) is a trace-variational expression in the classical Alberti/Uhlmann framework; see Part IX. Here we derive a quantitative gap for fixed real detuning and real damping, uniform to semidefinite damping boundaries.

**Theorem 2 (exact identity and explicit gap).** For every admissible
real `B>=0` of trace `g`,

\[
 J-J_* = \operatorname{tr}\{W(X-X_*)X^{-1}(X-X_*)\}\ge0.       \tag{3}
\]

Put `w= lambda_min(W)` and `h= lambda_max(H)-lambda_min(H)`, and define

\[
 D={w^2\|[H,X_*]\|_F^2\over h^2+g^2}.
\]

Then

\[
 J(J-J_*)\ge D,
 \qquad
 J\ge {J_*+\sqrt{J_*^2+4D}\over2}.                          \tag{4}
\]

In particular, noncommutation of `H` and `X_*` enforces a strictly positive
extra cost over the zero-detuning optimum; no lower bound on `lambda_min(B)`
is assumed. Equality `J=J_*` is possible if and only if `[H,X_*]=0`.
When it is possible the unique damping matrix is the positive-definite
solution of `B X_*+X_* B=Q`.

**Proof.** Multiplying (1) by `X^{-1}` and taking a cyclic trace gives

\[
 \operatorname{tr}(QX^{-1})=2\operatorname{tr}B=2g.           \tag{5}
\]

The commutator has zero trace after this multiplication. From (2),
`X_* W X_*=(s/(2g))^2 Q` and `tr(WX_*)=J_*`. Expanding
`(X-X_*)X^{-1}(X-X_*)` gives (3), using (5). The right side is
`||X^{-1/2}(X-X_*)W^{1/2}||_F^2`, so it vanishes precisely when
`X=X_*`.

Write `X=U+iV`, where `U` is real symmetric and `V` is real skew symmetric.
The imaginary part of (1) is

\[
 BV+VB=[H,U].                                               \tag{6}
\]

Diagonalize `B` by a real orthogonal matrix. Every nonzero entry of `V`
is off diagonal, and its coefficient in `BV+VB` is `b_j+b_k<=g`.
Consequently

\[
 \|BV+VB\|_F\le g\|V\|_F.                                \tag{7}
\]

Similarly, in an eigenbasis of `H`,
`||[H,R]||_F<=h||R||_F` for every real symmetric `R`. Apply this to
`R=U-X_*`, and use (6), (7), and the scalar Cauchy--Schwarz inequality:

\[
 \|[H,X_*]\|_F
 \le h\|U-X_*\|_F+g\|V\|_F
 \le \sqrt{h^2+g^2}\|X-X_*\|_F.                            \tag{8}
\]

Since `J>=w tr X>=w lambda_max(X)`, equation (3) implies

\[
 J-J_*\ge {w\over\lambda_{\max}(X)}\|X-X_*\|_F^2
 \ge {w^2\over J}\|X-X_*\|_F^2.
\]

Together with (8), this proves (4). If `[H,X_*]=0`, the Sylvester solution

\[
 B_* =\int_0^\infty e^{-tX_*}Qe^{-tX_*}\,dt
\]

is real positive definite, has trace `g` by (5), and solves (1) with
`X=X_*`. Conversely equality forces `X=X_*` real, so (6) forces the
commutator to vanish. Uniqueness of this Sylvester solution establishes
the remaining assertion. QED.

The bound (4) is an explicit generally non-sharp lower bound. No claim
that its constant is optimal is made. The trace identity and weighted
inverse-matrix inequality use classical tools and require literature
comparison before any novelty statement.

#### 2.1. The sharp coefficient for weak detuning in any dimension

Fix a real symmetric `T` and set `H=epsilon T`. Optimize over all
admissible real `B>=0` with `tr B=g`, not a compact subset separated
from singular damping. Denote the minimum by `m(epsilon)`. Let `B_*`
be the positive-definite damping attaining (2) at zero detuning, and
let the real skew-symmetric matrix `V_*` solve

\[
 B_*V_*+V_*B_*=[T,X_*].                                    \tag{4a}
\]

**Theorem 2a (sharp small-detuning law).** The minimum exists for every
real `epsilon`. Every choice of minimizing damping `B_epsilon` satisfies
`B_epsilon -> B_*` as `epsilon -> 0`, and

\[
 \boxed{m(\epsilon)=J_*+\epsilon^2 C_T+o(\epsilon^2),
 \qquad C_T=-\operatorname{tr}(W V_*X_*^{-1}V_*)\ge0.}       \tag{4b}
\]

The coefficient is zero exactly when `[T,X_*]=0`; in that case the
stronger identity `m(epsilon)=J_*` holds for all `epsilon`. Keeping the
single damping design `B_*` already achieves the same quadratic
coefficient, so reoptimizing damping cannot improve its leading
weak-detuning cost. These statements do not assert global convexity or
global uniqueness for general nonzero detuning.

**Proof.** Give nonadmissible budget matrices objective `+infinity`.
This extended objective is lower semicontinuous on the compact set of
positive-semidefinite matrices of trace `g`. To verify the only nontrivial
point, suppose `B_j -> B` with bounded objectives and unstable limit
`Z=B-i epsilon T`. Since `W>0`, the associated covariances `X_j` are
bounded, and a subsequence converges to a Hermitian positive-semidefinite
`X`. Passing to the Lyapunov equation gives `ZX+XZ^*=Q`. Lemma 1 supplies
a nonzero common vector `v` with `Bv=0` and `(epsilon T)v=lambda v`
(at `epsilon=0`, any nonzero vector in `ker B` works); sandwiching
that identity between `v^*,v` gives `v^*Qv=0`, contrary to `Q>0`.
Every positive-definite budget matrix is admissible, so finite minima exist.

At the fixed positive-definite `B_*`, the Lyapunov solution is real analytic
in `epsilon` near zero. Differentiating its equation gives
`X'(0)=iV_*`, with (4a). The exact loss identity (3) therefore gives

\[
 J(B_*,\epsilon)=J_*+\epsilon^2 C_T+O(|\epsilon|^3).
\]

This upper bound and (3) imply bounded optimal covariances and
`||X_epsilon-X_*||_F=O(|epsilon|)`. Passing along any subsequence in
the compact budget set, its limiting real damping satisfies
`BX_*+X_*B=Q`. The unique solution is `B_*`, hence the whole family
converges to `B_*`. Write `X_epsilon=U_epsilon+iV_epsilon`.
The imaginary equation reads

\[
 B_\epsilon V_\epsilon+V_\epsilon B_\epsilon
   =\epsilon[T,U_\epsilon].
\]

Invertibility and continuous dependence of the skew-symmetric Sylvester
operator near `B_*>0` show
`V_epsilon/epsilon -> V_*`. The matrices
`R_epsilon=(U_epsilon-X_*)/epsilon` stay bounded. Along a convergent
subsequence with limit `R`, divide the exact identity (3) by `epsilon^2`.
The limiting inverse is `X_*^{-1}`; the real/imaginary cross term has
zero trace against real symmetric `W`, because
`R X_*^{-1}V_*+V_*X_*^{-1}R` is real skew symmetric. Thus every such
subsequence has limiting loss

\[
 \operatorname{tr}(W R X_*^{-1}R)
 -\operatorname{tr}(W V_*X_*^{-1}V_*)\ge C_T.
\]

The fixed-design upper bound proves (4b). Since `W,X_*>0`, `C_T=0`
if and only if `V_*=0`, equivalently `[T,X_*]=0`; Theorem 2 then
gives the all-epsilon equality. QED.

### 3. Complete two-mode trace-budget solution under isotropic injection

Let `d=2`, `Q=I`, `H=diag(omega/2,-omega/2)`, and `tr B=b>0`.
Write the real positive-definite observation weight as

\[
 W=\begin{pmatrix}w_0+w_z&w_x\\w_x&w_0-w_z\end{pmatrix},
 \qquad w_0>\sqrt{w_x^2+w_z^2}.
\]

Every positive-definite real damping of trace `b` can be written

\[
 B={b\over2}\begin{pmatrix}1+s&r\\r&1-s\end{pmatrix},
 \qquad r^2+s^2<1.
\]

Set

\[
 \kappa={b^2\over b^2+\omega^2},\quad
 d_0=\sqrt{w_0^2-w_z^2-\kappa w_x^2},\quad D_0=w_0+d_0.
\]

**Theorem 3 (exact detuning cost).** Over the full positive-definite
real trace-budget class the unique minimizer is

\[
 r_*={w_x\over D_0},\quad s_*={w_z\over D_0},
 \qquad \min J={D_0\over b}.                               \tag{9}
\]

The same minimizer remains unique if all admissible semidefinite boundary
matrices are included. The exact extra cost over zero detuning is

\[
 {1\over b}\left[
 \sqrt{\det W+(1-\kappa)w_x^2}-\sqrt{\det W}\right].        \tag{10}
\]

For `Q=qI` all objective values multiply by `q`, while the optimizer
does not change.

**Proof.** Use the Hermitian coordinate matrix

\[
 X=\begin{pmatrix}x+z&u-iv\\u+iv&x-z\end{pmatrix}.
\]

Substitution into (1) gives

\[
 bx+br u+bs z=1,\quad bu+brx-\omega v=0,
 \quad bv+\omega u=0,\quad bz+bsx=0.
\]

Hence

\[
 x={1\over b(1-\kappa r^2-s^2)},\quad u=-\kappa rx,
 \quad z=-sx,\quad v={\omega\over b}\kappa rx,
\]

and

\[
 J={2\over b}{w_0-\kappa w_x r-w_zs\over1-\kappa r^2-s^2}.
                                                                    \tag{11}
\]

Let `p=(sqrt(kappa) w_x,w_z)` and `v_0=(sqrt(kappa) r,s)`.
Direct completion of the square yields

\[
 {w_0-p\cdot v_0\over1-\|v_0\|^2}-{D_0\over2}
 ={D_0\over2}\,{\|v_0-p/D_0\|^2\over1-\|v_0\|^2}.        \tag{12}
\]

The proposed optimizer has
`r_*^2+s_*^2=(w_x^2+w_z^2)/D_0^2<1`, so it is physically admissible
within this trace-budget class. Formula (12) proves (9) and uniqueness.
At any stable semidefinite boundary the denominator in (11) remains
positive, and the same identity excludes equality there. Formula (10)
is an immediate exact subtraction. QED.

This is a trace-damping budget, not yet the sum of ordinary resistor
conductances. The next theorem uses that actual resistor sum instead.

### 4. Ordinary resistor graph: the complete physical-budget phase diagram

Consider two hidden coordinates joined by a resistor of conductance `e`,
with grounding shunts `s_1,s_2`. Define

\[
 B=\begin{pmatrix}s_1+e&-e\\-e&s_2+e\end{pmatrix},
 \qquad e,s_1,s_2\ge0,\qquad e+s_1+s_2=g>0.                \tag{13}
\]

Here `g` is the sum of physical resistor conductances; it differs from
`tr B=g+e`. Let `Q=I`, `H=diag(omega/2,-omega/2)`, and observe the
difference of the two coordinates, so

\[
 W=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad
 J=\operatorname{tr}(WX).
\]

Assume first `omega!=0`. Designs are restricted only by (13) and the
stability criterion of Lemma 1. Boundary resistors of value zero are
allowed; strict-positivity variants are stated below.

**Theorem 4 (exact global physical-budget optimum).** At each fixed
edge conductance `e`, the unique best stable split is

\[
 s_1=s_2={g-e\over2}.
\]

Its performance is exactly

\[
 J(e)=
 {2\big[(g+e)(g-e)+\omega^2\big]
  \over(g+e)\big[(g-e)(g+3e)+\omega^2\big]}.                \tag{14}
\]

Put `a=(omega/g)^2`. If `0<a<4`, the unique global optimum uses

\[
 e_*=g\sqrt{1+{4a\over3}-{\sqrt{a(13a+12)}\over3}},
 \qquad s_1^*=s_2^*={g-e_*\over2}.                         \tag{15}
\]

If `a>=4`, the unique global optimum is `e_*=g`, `s_1^*=s_2^*=0`,
and its value is `1/g`. This boundary design is stable for every nonzero
`omega` despite singular `B`. With all three resistors required strictly
positive, (15) remains the attained unique optimum for `0<a<4`;
for `a>=4` the value `1/g` is the unattained infimum.

As `omega/g -> 0` through nonzero values,

\[
 g-e_*={|\omega|\over\sqrt3}-{\omega^2\over2g}
       +O(|\omega|^3/g^2),
\]

\[
 \min J={1\over2g}+{\sqrt3|\omega|\over4g^2}
                 +{\omega^2\over8g^3}
                 +O(|\omega|^3/g^4).                       \tag{16}
\]

At exact `omega=0`, stationary full-covariance designs must have
positive-definite `B`. The infimum is `1/(2g)` and is not attained;
it is approached with equal shunts tending to zero and `e` tending to `g`.
The full covariance at `e=g,omega=0` does not exist for `Q=I` and must
not be used as an attained stationary optimizer.

**Proof.** For fixed `e`, in the coordinates of Theorem 3 use
`b=g+e`, `r=-2e/b`, and `s=(s_1-s_2)/b`. Formula (11) remains
valid for the semidefinite observation weight by direct substitution.
Its numerator for this weight is `1+kappa r>0` for nonzero `omega`;
its denominator decreases strictly with `s^2`. Thus `s=0` uniquely
minimizes it, including when the competing split lies on a stable
boundary. Simplifying the value gives (14).

With `x=e/g` and `a=(omega/g)^2`, write

\[
 {gJ(e)\over2}=f_a(x)
 ={1-x^2+a\over(1+x)(1+2x-3x^2+a)},\qquad0\le x\le1.
\]

The denominator is positive for `a>0`. Differentiation gives

\[
 f_a'(x)={P_a(x)\over(1+x)^2(1+2x-3x^2+a)^2},
\]

\[
 P_a(x)=-3x^4+(8a+6)x^2-(a+1)(a+3).                       \tag{17}
\]

Now `P_a(0)<0`, `P_a(1)=a(4-a)`, and
`P_a'(x)=4x(4a+3-3x^2)>0` for `0<x<=1` and `a>0`.
If `a>=4`, the derivative is strictly negative on `[0,1)`, so the
unique minimum is at 1. If `0<a<4`, exactly one derivative zero lies
in `(0,1)`; solving the quadratic in `x^2` gives (15), with decrease
before and increase after it. The other quadratic root is outside the
interval. The stability of the boundary design at `e=g` follows from
Lemma 1: the common vector `(1,1)` spanning `ker B` is not an eigenvector
of the nonconstant diagonal `H`.

For (16), set `r_0=|omega|/g` in (15). Expansion of positive square roots
gives

\[
 e_*/g=1-r_0/\sqrt3+r_0^2/2-\sqrt3 r_0^3/72+O(r_0^4).
\]

Substitution into the exact rational formula yields (16); these are
ordinary analytic expansions in the nonnegative parameter `r_0` near
zero. Finally, at exact zero detuning and `e<g`, equal splitting gives
`J(e)=2/(g+3e)`, strictly decreasing to `1/(2g)`. At `e=g`, `B` has
a zero eigenvalue and `H=0`, so no stationary positive-definite covariance
exists. These observations prove all endpoint assertions. QED.

#### Interpretation and scope

The optimal grounding budget is not monotone in the detuning magnitude:
it vanishes at both the resonance limit and the finite threshold `|omega|=2g`.
For small nonzero detuning, using only the connecting resistor has variance
`1/g`, asymptotically twice the optimum. This is a precise performance ratio
in the two-mode covariance model, not an experimental efficiency claim.

The pair of hidden modes can be placed in an ordinary connected passive
circuit using two retained nodes, each inductively coupled to one hidden
node, and the hidden resistor edge. Positive grounding inductances maintain
the physical stiffness inequalities. Part V proves the full-circuit singular-limit and optimizer-interchange theorem under its precise assumptions. Together with that theorem, Theorem 4's piecewise allocation law determines the limiting original-circuit optimizer for each fixed nonzero detuning. It does not assert equality with the optimum at a prescribed finite capacitance.

### 6. A fixed positive-resistor policy with at most six percent loss

### Statement

Let `g>0` be the actual total conductance of one connecting resistor and
two grounding shunts. The pair has fixed detuning
`H=diag(omega/2,-omega/2)` and the observed objective is the stationary
variance of the difference. For each real `omega`, let `J_opt(omega)`
be the infimum over all stable physical designs with total budget `g`.
At zero detuning this is an infimum, as specified by Theorem 4.

**Theorem (uniform blind design).** The single design

\[
 e={37g\over40},\qquad s_1=s_2={3g\over80}                 \tag{1}
\]

has positive-definite damping, requires no knowledge of `omega`, and obeys

\[
 \boxed{J_{\rm blind}(\omega)\le {53\over50}J_{\rm opt}(\omega)
 \quad\text{for every real }\omega.}                     \tag{2}
\]

The budget is exactly `e+s_1+s_2=g`. No additional damping resource is
hidden in the trace convention. The result is a guaranteed feasible
policy, not a claim that (1) is the exact minimax blind policy. Floating
exploration suggests the minimax ratio is slightly below `53/50`; that
numerical suggestion is not used in the theorem.

### Reduction to exact polynomial inequalities

At fixed edge fraction `y=e/g`, unequal shunts never improve the objective,
by Theorem 4. With `a=(omega/g)^2`, the equal-shunt performance is

\[
 J_y(a)={2\over g}f_a(y),\qquad
 f_a(y)={a+1-y^2\over(1+y)[a+(1-y)(1+3y)]}.               \tag{3}
\]

For `a>0` this expression is well defined for every `0<=y<=1`.
Set `x=37/40`, `K=53/50`, `p=1-x^2` and
`q=(1-x)(1+3x)`. Since all denominators are positive, the desired
comparison `f_a(x)<=K f_a(y)` is exactly

\[
 F(a,y)=K(1+x)(a+q)(a+1-y^2)
 -(1+y)(a+p)[a+(1-y)(1+3y)]\ge0.                         \tag{4}
\]

Write `F=A a^2+B a+C`. Exact expansion gives

\[
 A(y)={2081-2000y\over2000},
\]

\[
 B(y)={9600000y^3-3329600y^2-10062000y+4716293\over3200000},
\]

\[
 C(y)={693(y-1)(y+1)(2000y-2001)\over3200000}.            \tag{5}
\]

Thus `A>0` and `C>=0` on `[0,1]`. The following exact certificate
establishes that whenever `B` might be negative, its discriminant is
strictly negative. Put `D=4AC-B^2`, which is the rational polynomial

\[
\begin{aligned}
D(y)={}&-9y^6+{6243\over1000}y^5
 +{64204439\over4000000}y^4-{9480369\over800000}y^3\\
&-{22051511783\over3200000000}y^2
 +{14675426883\over2560000000}y
 -{3774887610649\over10240000000000}.
\end{aligned}                                                       \tag{6}
\]

### A finite rational certificate over the complete domain

For a polynomial `P` of degree at most `n`, define its Bernstein
coefficients on an interval `[l,r]` by expanding
`P(l+(r-l)t)=sum_{j=0}^n c_j t^j` and setting

\[
 b_k=\sum_{j=0}^k c_j{\binom{k}{j}\over\binom{n}{j}},
 \qquad 0\le k\le n.                                    \tag{7}
\]

Then `P(l+(r-l)t)=sum b_k binom(n,k)t^k(1-t)^(n-k)`.
These basis functions are nonnegative and sum to one on `[0,1]`, so
a common lower bound on the coefficients is a lower bound on `P`.

Direct rational substitution in (5)--(7) gives the following certificate.
The supplied script verifies every coefficient using exact rational
arithmetic and records the complete coefficient lists; no roots or grid
values are used to certify positivity.

| Polynomial | Interval | Degree | Lower bound on every Bernstein coefficient |
|---|---:|---:|---:|
| `B` | `[0,1/2]` | 3 | `1/100` |
| `B` | `[10/11,1]` | 3 | `1/200` |
| `D` | `[1/2,31/44]` | 6 | `1/25` |
| `D` | `[31/44,71/88]` | 6 | `1/5000` |
| `D` | `[71/88,577/704]` | 6 | `1/200000` |
| `D` | `[577/704,293/352]` | 6 | `1/20000` |
| `D` | `[293/352,151/176]` | 6 | `1/2000` |
| `D` | `[151/176,10/11]` | 6 | `1/400` |

On the two outer intervals, all coefficients `A,B,C` of `F` are
nonnegative, so `F>=0` for `a>=0`. On the middle interval, `A>0` and
`D>0`, so

\[
 F(a,y)=A\left(a+{B\over2A}\right)^2+{D\over4A}>0.
\]

These intervals cover every `y in [0,1]` and the argument covers every
`a>=0` without truncating its range. Equation (4) is therefore proved for
all positive `a`. Taking the infimum over all `y` proves (2) for nonzero
detuning.

At `a=0`, the full stationary designs have `y<1`, and (3) simplifies
to `J_y(0)=2/[g(1+3y)]`. Their infimum is `1/(2g)`. For (1), the
ratio is exactly

\[
 {J_x(0)\over J_{\rm opt}(0)}={160\over151}<{53\over50}.
\]

This proves (2) also at exact resonance. Both eigenvalues of the fixed
damping (1) are positive (`3g/80` and `151g/80`), so its stationarity
does not rely on detuning. QED.

### Physical and inferential boundary

The guarantee compares the same two-node resistor topology and the same
total physical conductance, with arbitrary stable allocations in that
topology. It is not a guarantee over different numbers of modes or general
resistor graphs. The forcing is isotropic external noise of fixed strength;
fluctuation-dissipation noise would be a different objective.

By the original-circuit optimizer interchange in Part V, this theorem gives an asymptotic guarantee at each fixed nonzero detuning in the stated four-node realization. It does not itself establish a joint finite-capacitance bound
uniform as detuning also tends to zero, or any uniform order of the
corresponding remainder.

`verify_blind_design.py` and `BLIND_DESIGN_CERTIFICATE.json` contain the
complete exact positivity certificate. The Bernstein method is classical;
the candidate new content is the stated resource policy and its particular
all-detuning, all-competing-allocation guarantee.



## Part VII. An exact finite-parameter global circuit certificate

### The original physical circuit

Use the coordinate order `(x1,x2,v1,v2,y1,y2,w1,w2)`. The retained mass and shunts are both I₂. The hidden mass is δ²I₂, where δ=1/10. The two hidden stiffnesses are 23/20 and 17/20. The retained-to-hidden inverse inductances are 1/2, and the other inductors are grounding inductors. Thus

\[
M=\operatorname{diag}(I_2,\delta^2I_2),\quad
K=\begin{pmatrix}I_2&-I_2/2\\-I_2/2&C\end{pmatrix},\quad
C=\operatorname{diag}(23/20,17/20).
\]

The retained grounding inverse inductances are 1/2. The hidden grounding inverse inductances are 13/20 and 7/20. All those elements are strictly positive.

Let s,t≥0, s+t≤1 and e=1−s−t. The hidden resistor design is

\[
B(s,t)=\begin{pmatrix}s+e&-e\\-e&t+e\end{pmatrix}
=\operatorname{diag}(s,t)+e\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
\]

The two grounding conductances are δ²s and δ²t, and the conductance of the single edge resistor is δ²e. Hence their **physical** sum is exactly δ²=1/100 over the entire design triangle. Counting an edge resistor only once is essential: the resource is s+t+e, not tr B=s+t+2e. The retained shunts remain fixed at one each, so total physical conductance in the circuit is 201/100 for every design.

Independent white current intensities of one drive the hidden nodes. The output is 2(v1−v2). Let J(s,t) be its stationary variance.

### Theorem: the all-edge design is the unique finite-parameter global optimum

Over the entire closed physical budget triangle,

\[
\boxed{J(s,t)\ge J(0,0)=
\frac{928400441225000}{441929640493539}
\approx2.1007878996036093.}
\]

Equality holds if and only if s=t=0, e=1. There is also an explicit whole-domain margin:

\[
\boxed{J(s,t)-J(0,0)\ge c_*(s+t),\qquad
c_*=
\frac{5682811840825887294161805625}
{390603614293497250871001489042}
\approx0.014548794821329676.}
\]

The boundary optimum uses no hidden grounding resistor. It is not strictly positive definite as a hidden damping matrix; the original coupled circuit nevertheless remains asymptotically stable. If the design class insists on two strictly positive hidden shunts, the displayed value is the unattained infimum, approached as s,t↓0.

### 1. Stability and covariance meaning on every boundary face

K is positive definite because its Schur complement is

\[
C-I_2/4=\operatorname{diag}(9/10,3/5)\succ0.
\]

M is positive definite. Total damping is diag(I₂,δ²B), positive semidefinite throughout the triangle. A quadratic-pencil eigenvector with a root on the imaginary axis would have zero dissipated energy. Its retained coordinates would therefore vanish because the retained damping is I₂. The retained block of the stiffness equation then forces the hidden coordinates to vanish, since the coupling I₂/2 is invertible. This contradicts a nonzero eigenvector. The positive stiffness also excludes a zero root. The standard scalar quadratic identity obtained by multiplying by the conjugate eigenvector excludes roots of positive real part.

Thus the full eight-state drift is Hurwitz at every point of the closed triangle, including the rank-one edge-only design and the vertices with only one hidden shunt. Each point has a unique stationary covariance. This argument uses the retained dissipation and invertible coupling; it does not infer stability from B being positive definite.

### 2. Direct verification of the complete physical covariance

`finite_budget_covariance.json` contains an exact rational symmetric 8×8 matrix P(s,t). The verification script builds M, total damping, K and the original noise covariance independently in conventional `(position,velocity)` order, then permutes them to the saved order. It verifies symbolically all 36 upper-triangular identities

\[
A(s,t)P(s,t)+P(s,t)A(s,t)^T+Q=0,
\]

where Q has only Q₇₇=Q₈₈=δ⁻⁴=10000 in one-based indices. By symmetry this verifies all 64 entries. It also verifies that the saved objective is exactly OPOᵀ with O=(0,0,2,−2,0,0,0,0). By uniqueness of the stable Lyapunov solution, this rational matrix is the actual covariance, rather than merely an algebraic candidate.

Write the saved reduced rational objective as J=N/D, and write J(0,0)=a/b in lowest terms. The saved numerator has total degree ten and the denominator has degree twelve. The script checks the saved gap expression against N−(a/b)D exactly.

### 3. A global triangular Bernstein sign proof

Use the degree-twelve basis

\[
\mathcal B_{ij}(s,t)=
\binom{12}{i}\binom{12-i}{j}s^it^j(1-s-t)^{12-i-j},
\quad i,j\ge0,\ i+j\le12.
\]

All 91 basis polynomials are nonnegative on the budget triangle and sum to one. Define two integer polynomials

\[
D_+=-D,\qquad P_+=aD-bN.
\]

The exact coefficient table in `FINITE_BUDGET_CERTIFICATE.json` has:

* **D₊:** all 91 Bernstein coefficients are strictly positive;
* **P₊:** the coefficient at (i,j)=(0,0) is zero, and every other one of the 90 coefficients is strictly positive.

The table is computed from ordinary monomial coefficients c_uv by

\[
b_{ij}=\sum_{u\le i,\,v\le j}
 c_{uv}\frac{\binom{i}{u}\binom{j}{v}}
 {\binom{12}{u+v}\binom{u+v}{u}}.
\]

The script does more than inspect their signs: it reconstructs both polynomials from the complete Bernstein tables and verifies coefficient-by-coefficient exact equality with −D and aD−bN. No subdivision, root isolation, numerical positivity tolerance, or unverified rational reconstruction is used.

The positive denominator coefficients prove D₊>0 on the closed triangle. Let u=s+t. For u>0 the total weight of the 90 nonorigin Bernstein basis functions is 1−(1−u)¹²>0, so P₊>0. Hence

\[
J-a/b=\frac{P_+}{bD_+}\ge0,
\]

with equality exactly at the all-edge design.

Let p_min be the smallest positive coefficient of P₊, and d_max the largest coefficient of D₊. They occur at (0,1) and (0,0), respectively. Then

\[
P_+\ge p_{\min}[1-(1-u)^{12}]\ge p_{\min}u,
\qquad D_+\le d_{\max}.
\]

This gives the stated margin c_*=p_min/(b d_max). The exact coefficients and ratio are retained in the JSON certificate.

### 4. Reproduction and finite diagnostics

Run

```sh
python3 code/verify_finite_budget.py
```

The script requires SymPy, NumPy and SciPy. It verifies physical Lyapunov balances, the objective, polynomial signs, reconstructed Bernstein identities and gap constant before saving the certificate.

Separate diagnostics compare the rational objective with a new numerical original-coordinate Lyapunov solve at 47 boundary and interior points. The maximum observed relative objective disagreement is about 1.16×10⁻¹¹ and the maximum normalized numerical equation residual is about 6.99×10⁻¹². A 5,151-point triangular grid places its minimum at (0,0). These numerical facts are diagnostics only; the theorem follows from the rational identities and the full Bernstein tables.

For a concrete reference design, equal hidden shunts with no edge resistor have

\[
J(1/2,1/2)=\frac{182920000}{57430287}
\approx3.185078981060986,
\]

whereas the certified all-edge optimum is about 2.1007879. This comparison does not assert that equal hidden shunts minimize the edge-forbidden subproblem.

### Scope

The certificate proves the original four-node finite-parameter theorem at δ=1/10, ω=3 and g=1 over the **entire** continuous resource simplex. It is not just a pairwise comparison or a check of the limiting complex Lyapunov model. It does not prove a uniform theorem for an interval of δ or detuning, nor certify an experimental device. It uses external white current forcing independent of design. Its mathematical content is the stated rational covariance identity and the complete finite positivity certificate.



## Part VIII. Complete-budget activation in connected passive stars

### 1. Physical family and exact optimization question

Fix an integer n≥1, independent white-current intensities q_i>0, and G>0. Let H>0, g=G/sqrt(H), hidden capacitance t>0, and coupling κ>0. The retained capacitance and hidden grounding stiffness normalization are 1. Consider

\[
\ddot x+d\dot x+Hx-\kappa\sum_{i=1}^n y_i=0,\qquad
 t\ddot y_i+z_i\dot y_i+y_i-\kappa x=\sqrt{q_i}\,\xi_i,
\tag{S1}
\]

where the ξ_i are independent unit white noises. The full **physical** shunt budget is

\[
d>0,\quad z_i>0,\qquad d+\sum_i z_i=g.
\tag{S2}
\]

For 0<κ<min(1,H/n), this is an ordinary connected star of strictly positive inductors: each retained-to-leaf inverse inductance is κ, retained grounding inverse inductance is H−nκ, and each hidden grounding inverse inductance is 1−κ. Its symmetric stiffness matrix is positive definite, and all capacitances and shunts are positive. Thus every interior design has a unique stationary covariance. The observable is the retained voltage v=dot x. Write

\[
V_{\kappa,t,H}(d,z)=\operatorname{Var}(v),\qquad
I_{\kappa,t,H}=\inf_{(d,z)\text{ satisfying (S2)}}V_{\kappa,t,H}(d,z).
\]

Neither noise intensity nor total physical conductance changes across designs. The hidden design variables range over the entire positive budget simplex. This is not a fixed compact δB window.

The correctly forced static Kron model has stiffness H−nκ², input intensity κ²Q, where Q=Σq_i, and retained damping d. Its voltage variance is exactly

\[
V_K(d,z)=\frac{\kappa^2Q}{2d},\qquad
\inf V_K=\frac{\kappa^2Q}{2g}.
\tag{S3}
\]

The static infimum occurs at the boundary z=0. Statements about it below use positive approximating designs, not an assertion that an interior static optimizer exists.

### 2. Exact weak-coupling reduction over the full budget

For fixed n,t,H,G and positive q_i, define

\[
F_{t,H}(d,z)=zd\left[d+Hz+\frac{(1-tH)^2}{td+z}\right],
\qquad
L_{t,H}(d,z_1,\ldots,z_n)=\sum_i\frac{q_i}{2F_{t,H}(d,z_i)}.
\tag{S4}
\]

**Theorem S1.** The minimum of L over (S2) is attained in its interior, and

\[
\lim_{\kappa\downarrow0}\frac{I_{\kappa,t,H}}{\kappa^2}
=\min_{(S2)}L_{t,H}.
\tag{S5}
\]

Every sequence of physical designs with bounded V/κ² as κ→0 stays away from every budget face, with t,H,G held fixed. Here asymptotic optimality means \(V-I_{\kappa,t,H}=o(\kappa^2)\). Any accumulation point of asymptotically optimal designs minimizes L.

#### Proof

Put p_0(ω)=H−ω²+i dω and p_i(ω)=1−tω²+i z_iω. For an interior design, the transfer from ξ_i to v is

\[
T_i(\omega)=\frac{i\omega\kappa\sqrt{q_i}}
 {p_i(\omega)\left[p_0(\omega)-\kappa^2\sum_jp_j(\omega)^{-1}\right]}.
\tag{S6}
\]

On an interior compact set of designs, stable Lyapunov equations depend continuously on κ and their limiting uncoupled systems remain stable. The zero-order output covariance vanishes. Equivalently, expand the transfer at first order in κ. Therefore

\[
\kappa^{-2}V_{\kappa,t,H}\longrightarrow
\frac1{2\pi}\int_\mathbb R
\sum_i\frac{q_i\omega^2}{|p_0(\omega)|^2|p_i(\omega)|^2}\,d\omega.
\tag{S7}
\]

The single-leaf term equals q_i/(2F_{t,H}(d,z_i)). One can verify this by the elementary two-oscillator covariance balances in Proposition 6.1 of the preserved manuscript, dividing by its coupling squared and sending that coupling to zero. This use does not assert anything about a many-leaf symmetric optimizer: it evaluates each independent first-order transfer separately. The same identity can also be checked directly by residues or a four-state Lyapunov solve.

It remains to exclude boundary escapes in minimizing sequences; this is necessary and cannot be supplied by interior pointwise convergence alone. Let κ_j↓0 and (d_j,z_j) converge in the closed budget simplex to (d_*,z_*). For almost every fixed ω, (S6) divided by κ_j converges to its uncoupled expression. Fatou's lemma gives the lower bound by the integral in (S7), with the limiting boundary design.

If d_*=0, at least one z_i*>0 because the budget is positive. For that i, p_i is nonzero at ω=sqrt(H), while p_0 has a real root. Its summand has a nonintegrable second-order pole. If d_*>0 but some z_i*=0, p_i has a real root at ω=1/sqrt(t), while p_0 has nonzero imaginary part there, again giving a nonintegrable second-order pole. Possible coincidence of other roots cannot remove either positive summand. Hence the Fatou lower bound is +∞ on every boundary face.

Thus every sequence of bounded normalized cost stays in an interior compact set after subselection. The rational expression (S4) also diverges at every budget face, so its minimum exists in the interior. The compact lower bound and evaluation at any fixed minimizer prove (S5). The same argument proves the minimizer statement. ∎

The order matters: t is positive and fixed while κ→0 in Theorem S1. This is not a statement uniform in simultaneous κ,t→0.

### 3. A uniform small-capacitance certificate after weak coupling

For z≥0 and d>0, define

\[
F_{0,H}(d,z)=d(1+dz+Hz^2),\qquad
L_{0,H}=\sum_i\frac{q_i}{2F_{0,H}(d,z_i)}.
\tag{S8}
\]

Here zero hidden shunts are allowed only in the limiting objective. Its minimum m_0 is attained on the closed hidden simplex with d>0, since the objective diverges as d↓0.

**Theorem S2.** Assume tH≤2, and put

\[
\eta=\sqrt{(n+1)t},\qquad \epsilon_t=\eta+2tH.
\]

If η<1 and ε_t<1, then the weak-coupling minima m_t=min L_{t,H} and m_0=min L_{0,H} obey

\[
\boxed{m_0\le m_t\le
\frac{m_0}{(1-\eta)^3(1-\eta-2tH)}.}
\tag{S9}
\]

This bound ranges over the full physical budget simplex. It does not involve a lower bound on the optimal hidden shunts.

#### Proof

Direct algebra yields

\[
F_{0,H}(d,z)-F_{t,H}(d,z)
=d\frac{td+tH(2-tH)z}{td+z}\ge0.
\tag{S10}
\]

This gives the lower bound for all positive d,z.

Let (d,z) be a minimizer of L_0 and mix it with the uniform interior design:

\[
d'=(1-\eta)d+\eta g/(n+1),\qquad
z_i'=(1-\eta)z_i+\eta g/(n+1).
\]

The physical budget is unchanged. Because d'≥(1−η)d and z_i'≥(1−η)z_i,

\[
F_{0,H}(d',z_i')\ge(1-\eta)^3F_{0,H}(d,z_i).
\tag{S11}
\]

Also z_i'≥ηg/(n+1), d'≤g, so (S10) is bounded above by

\[
d'\left(t\frac{g}{z_i'}+2tH\right)
\le d'\left(\frac{t(n+1)}\eta+2tH\right)=d'\epsilon_t.
\]

Since F_0(d',z_i')≥d', it follows that F_t≥(1−ε_t)F_0 at this interior recovery design. Summing inverse denominators and using (S11) proves (S9). ∎

The constants are explicit. For growing n the condition n t→0 is material; no dimension-uniform statement without such control is asserted.

### 4. High-stiffness full-budget problem and a second uniform bound

Set r_i=sqrt(H)z_i and D=sqrt(H)d, so D+Σr_i=G. Then

\[
\frac{2L_{0,H}}{\sqrt H}
=\Phi_H(D,r):=\frac1D\sum_i\frac{q_i}{1+Dr_i/H+r_i^2}.
\tag{S12}
\]

The limiting full-budget objective is

\[
\Phi(D,r)=\frac1D\sum_i\frac{q_i}{1+r_i^2},\quad
D>0,\quad r_i\ge0,\quad D+\sum_i r_i=G.
\tag{S13}
\]

Write λ_G=min Φ. Since Dr_i≤G²/4,

\[
\frac{\Phi}{1+G^2/(4H)}\le\Phi_H\le\Phi.
\]

Consequently

\[
\boxed{\frac{\lambda_G}{1+G^2/(4H)}
\le\frac{2m_0}{\sqrt H}\le\lambda_G.}
\tag{S14}
\]

Combining Theorems S1–S2 and (S14) gives, under the stated conditions,

\[
\boxed{
\frac{\lambda_G}{1+G^2/(4H)}
\le\lim_{\kappa\downarrow0}\frac{2 I_{\kappa,t,H}}{\kappa^2\sqrt H}
\le\frac{\lambda_G}{(1-\sqrt{(n+1)t})^3
 (1-\sqrt{(n+1)t}-2tH)}.}
\tag{S15}
\]

In particular, for fixed n,q,G, H→∞ and tH→0 after the weak-coupling limit, the normalized full physical optimum tends to λ_G. The displayed bounds quantify the H and t reductions; the finite-κ approximation has only the proved convergence statement, not an explicit usable error bound in this note.

### 5. Exact scalar characterization and channel activation

For λ>0 define

\[
a_i(\lambda)=\min_{r\ge0}\left(\frac{q_i}{1+r^2}+\lambda r\right),
\quad A(\lambda)=\sum_i a_i(\lambda).
\tag{S16}
\]

**Theorem S3.** There is a unique positive λ solving

\[
\boxed{A(\lambda)=\lambda G,}
\tag{S17}
\]

and it equals λ_G. For each i:

* if λ>q_i/2, the unique optimal coordinate is r_i=0;
* if λ=q_i/2, the exact coordinate choices are r_i∈{0,1};
* if λ<q_i/2, the unique choice is the root r_i>1 of
  \[
  \lambda=\frac{2q_i r_i}{(1+r_i^2)^2}.
  \tag{S18}
  \]

Every combination of choices at threshold is a global optimum after setting D=G−Σr_i. These are all global optima. In particular, the all-inactive design is globally optimal if and only if

\[
G\le \frac{2\sum_iq_i}{\max_iq_i};
\tag{S19}
\]

at equality, only the maximal-intensity channels may additionally take r_i=1. For G below that threshold the optimum is uniquely r=0. For unequal intensities, channels activate in decreasing order of q_i as G grows; the threshold for channel i is precisely G_i=A(q_i/2)/(q_i/2), with simultaneous transitions when intensities coincide.

#### Proof

For one coordinate,

\[
\frac q{1+r^2}+\lambda r-q
=r\left(\lambda-\frac{q r}{1+r^2}\right).
\]

Since r/(1+r²)≤1/2 with equality only at r=1, this proves the first two cases. If λ<q/2, the value at r=1 is below q. The derivative is λ−2qr/(1+r²)². The latter rational term increases to r=1/sqrt(3) and then decreases to zero. There are two positive stationary points; the larger is the unique positive local minimum, lies beyond 1, and has value below the endpoint q. Coercivity as r→∞ proves the third case. On that branch,

\[
a_i(\lambda)=q_i\frac{1+3r_i^2}{(1+r_i^2)^2}.
\tag{S20}
\]

The function A(λ)/λ is continuous and strictly decreasing from +∞ to 0. For strict decrease, use a finite minimizer at λ_1<λ_2:

\[
\frac{a_i(\lambda_1)}{\lambda_1}
=\frac{q_i}{\lambda_1(1+r^2)}+r
>\frac{q_i}{\lambda_2(1+r^2)}+r
\ge\frac{a_i(\lambda_2)}{\lambda_2}.
\]

The endpoint at +∞ follows from a_i=q_i. The endpoint at zero follows either from (S18) or by noting that both a bounded and an unbounded minimizing r force q/[λ(1+r²)]+r to infinity. Thus (S17) has exactly one positive root.

Choose one minimizer r_i in each (S16) at that root. Equation (S17) becomes

\[
\lambda\left(G-\sum_i r_i\right)
=\sum_i\frac{q_i}{1+r_i^2}>0.
\]

Hence D is positive and the choices are feasible, with Φ=λ. For every other feasible r,

\[
\sum_i\frac{q_i}{1+r_i^2}-\lambda D
=\sum_i\left[\frac{q_i}{1+r_i^2}+\lambda r_i\right]-\lambda G\ge0.
\]

Equality is equivalent to coordinatewise equality in (S16). This proves both global optimality and completeness. Formula (S19) follows by inserting λ=Q/G into the inactive inequalities. ∎

#### Exact nonnegative optimality certificate

For an active coordinate with a=r_i*>1, q=q_i and λ=2qa/(1+a²)², its scalar deficit has the exact factorization

\[
\frac q{1+r^2}+\lambda r-a_i(\lambda)
=\frac{q(r-a)^2(2ar+a^2-1)}{(1+a^2)^2(1+r^2)}\ge0.
\tag{S20a}
\]

For an inactive coordinate λ≥q_i/2 the exact expression is

\[
r\left(\lambda-\frac{q_i r}{1+r^2}\right)\ge0.
\tag{S20b}
\]

At λ=q_i/2 this reduces to q_i r(r−1)²/[2(1+r²)]. Summing these deficits and dividing by D gives the exact global gap Φ−λ. Thus the result comes with an algebraic certificate over the entire feasible simplex, including inactive faces, and not only a stationary-point calculation.

The scalar ratio method is classical separable fractional programming; it is not claimed as a new general optimization tool. The target-specific content is the circuit-derived limiting objective, its exact activation law, and its rigorous connection to the complete physical budget.

### 6. Homogeneous noise, exponentially many coexistence designs, and loss

If q_i=q>0, the preceding theorem gives a closed form.

**Corollary S4.**

* For 0<G<2n, λ_G=nq/G and the unique optimum is r_i=0.
* For G=2n, λ_G=q/2 and the complete optimum set is r∈{0,1}^n, D=2n−Σr_i. Thus there are exactly 2^n distinct full-budget optima in the limiting problem, including every possible number of active hidden shunts.
* For G>2n, every r_i is equal to
  \[
  r_* = \frac{G+\sqrt{G^2-3n^2}}{3n}>1,
  \]
  D_*=G−nr_*, and
  \[
  \lambda_G=\frac{nq}{(G-nr_*)(1+r_*^2)}.
  \tag{S21}
  \]

At the coexistence point G=2n, the entire gap is particularly simple:

\[
\boxed{\Phi(D,r)-q/2
=\frac q{2D}\sum_i\frac{r_i(r_i-1)^2}{1+r_i^2}.}
\tag{S21a}
\]

Let dist(r,{0,1}^n) be Euclidean distance. Since 0≤r_i<G and G≥2,

\[
\frac{r(r-1)^2}{1+r^2}\ge
\frac G{1+G^2}\min\{r^2,(r-1)^2\},
\]

and D≤G yields the quantitative certificate

\[
\boxed{\operatorname{dist}(r,\{0,1\}^n)^2
\le\frac{2(1+G^2)}q\,[\Phi(D,r)-q/2].}
\tag{S21b}
\]

For 0≤r≤1/2, the elementary ratio on the left after division by r² is at least 2/5; for r≥1/2, division by (r−1)² gives r/(1+r²)≥G/(1+G²). The same lower constant works because G≥2. Endpoint r=0 or 1 follows by continuity. This proves the certificate without choosing which of the 2^n coexisting designs is nearest.

The classification includes all boundary and asymmetric optima. It is not a symmetry ansatz. For G>2n the stationary equation 3nr²−2Gr+n=0 selects the larger root; Theorem S3 excludes all other designs. The active coordinate jumps from 0 to 1 at the transition, while the value remains continuous.

For general positive q_i put S=Σq_i^(1/3). From (S18), as G→∞,

\[
\lambda_G\sim\frac{27S^3}{4G^3},\quad
D_*\sim G/3,\quad
r_i\sim \frac{2Gq_i^{1/3}}{3S}.
\tag{S22}
\]

The correctly forced static objective has normalized infimum Q/G. Its ratio to the genuine limiting optimum is

\[
\frac{Q/G}{\lambda_G}\sim\frac{4QG^2}{27S^3}\longrightarrow\infty.
\tag{S23}
\]

For homogeneous noise this is 4G²/(27n²). This does not assert finite-coupling constants independent of all parameters. What (S15) and continuity do establish is that any prescribed finite separation and accuracy can be realized by ordinary finite positive star circuits, taking H large, t sufficiently small, then κ sufficiently small, and taking positive shunts approximating the relevant limiting design. The physical total budget is the same for the two designs in each circuit. The dimensions and source intensities can be held fixed while increasing G and then choosing H still larger.

To compare actual designs rather than the static infimum at a forbidden zero shunt, take an interior approximation to r=0. Its full normalized shadow cost tends to Q/G, while its static objective tends to the static infimum. Apply the recovery and weak-coupling convergence steps to this fixed interior approximation and to the full optimum. Thus there exist arbitrarily accurate static near-minimizers whose true cost has the ratio in (S23). A statement about every finite-t static near-minimizer would require specifying its tolerance relative to t and κ; that stronger statement is not asserted.

### 7. A failed shortcut: fixed-total leaf symmetrization is false

The general symmetry argument one might try for a star is invalid even with only two identical noisy leaves. An exact rational certificate is provided in `check_symmetrization.py` and `symmetrization_counterexample.json`.

Take m=60, t=1/64, total budget g=10, retained stiffness h=30, hidden stiffness c=10, equal coupling k=1/10, and q_1=q_2=1. Both designs have retained shunt d=6/5 and identical hidden total 44/5. Compare

\[
(z_1,z_2)=(1/10,87/10),\qquad
(\bar z,\bar z)=(22/5,22/5).
\]

The ordinary inductive graph is strictly positive. The full six-state stationary Lyapunov equation, solved with rational arithmetic, gives

\[
V_{\rm asymmetric}\approx1.1949797939458563\times10^{-6},\qquad
V_{\rm symmetric}\approx1.25725368729805\times10^{-6},
\]

with the **exact positive** difference

\[
V_{\rm symmetric}-V_{\rm asymmetric}
=\frac{3163197561193860817358859570022400}
{50794922092058787728648094102952821410791}>0.
\tag{S24}
\]

The JSON includes both exact covariance matrices, and the script verifies every rational Lyapunov balance. This is only a counterexample to equalizing the leaves at fixed hidden total. It is not a counterexample to a global full-budget symmetry statement. Theorem S3 does not use that false shortcut.

### 8. Scope of the results

1. The full-circuit theorem uses weak coupling first. The explicit small-t and large-H certificates apply after that limit, not uniformly to an arbitrary prescribed κ.
2. The 2^n coexistence set is an exact statement for the limiting optimization. It does not show all those designs remain exact finite-parameter optima. Higher-order selection is open.
3. No global star formula for arbitrary positive masses, stiffnesses, coupling or noise correlation is proved here.
4. The mismatch is a design-performance issue for external white current forcing and direct voltage measurement. Equilibrium resistor noise, finite sensor bandwidth and experimental switching phenomena are different models.
5. The original scalar coexistence/singular-allocation results and the earlier full-network compact-scale law remain prior results.
6. All proofs are written mathematics; the computational certificates are separate exact-arithmetic checks and not kernel certification.



## Part IX. Interpretation, primary-source comparison and remaining questions

### 1. Relation to earlier damping and covariance optimization

Cox, Nakic, Rittmann and Veselic [N1] already formulated global damping selection through a Lyapunov trace objective. Their author manuscript proves the undamped-mode stability test, a modal critical-damping optimum, and existence through divergence at a stability boundary. These are antecedents of tools used here. Theorem U does not claim a new abstract compactness principle. It concerns a different question: whether the optimum of a physical retained/hidden circuit with a singular parameter and prescribed output converges over its complete fixed allocation set, including stable singular boundary matrices. Its cluster-observability assumption is what makes an unobservable-output boundary counterexample inapplicable. The physical budget still scales as delta squared; the theorem does not compare arbitrary conductance scales under one fixed order-one budget.

Nakic [N2] extends global Lyapunov-trace damping design with selected modal weights. The particular weights in those theorems and the absence of the present fixed component budget matter. Li and Tisseur [N4] study physically constrained damping optimization with derivative and numerical methods. Their work includes stable PSD damping, so boundary feasibility itself is not a new observation. Convergence of an optimization algorithm to a stationary point is also distinct from a certificate of a global minimizer or from the singular-family optimum interchange proved here. No claim about what an unavailable or unread part of those sources contains is needed for these distinctions.

The trace-square-root expression underlying Part VI belongs to the classical Alberti/Uhlmann variational theory [N3]. Its value alone is not counted as a new result. The added mathematical statements are the exact loss decomposition under the covariance trace identity, the real-damping obstruction created by fixed noncommuting detuning, the quantitative lower bound, and the sharp second-order optimized cost. The explicit general lower bound is not claimed sharp. In contrast the weak-detuning coefficient is the actual second-order optimum over the entire stable PSD trace budget, and keeping the zero-detuning optimum achieves that coefficient.

### 2. Relation to reduced design and stochastic network resources

Benner, Tomljanovic and Truhar [N5] use dimension reduction to accelerate damping design. Truhar, Tomljanovic and Puvaca [N6] derive useful near-modal approximations, Lyapunov residual control and structured explicit damping formulas. The retained Parts II-III already compare against this background. Neither a square-root optimizer nor using an approximate objective for design is presented here as original. The new full-budget argument removes the preselected positive-definite interior window for the stated critical family, and explicitly separates unstable envelope boundaries from stable singular ones.

Poolla, Bolognani and Dorfler [N7] give a network H2 formulation of constrained inertia placement, global results for selected problem classes and numerical methods for more general cases. Ronellenfitsch, Dunkel and Wilczek [N8] optimize stochastic network couplings under resource constraints. These studies establish that constrained noise-response design is already a substantial research direction. Their design variables and objectives differ from the present hidden conductances and prescribed physical elimination. A difference of model is not, by itself, evidence of a stronger contribution; the concrete additional ability proved here is the limiting global allocation statement, the full physical-budget phase diagram, and the exact certificates described in the preceding parts.

Pagnier, Delabays and Tyloo [N9] explicitly discuss accurate structure-preserving reduction and include the transfer of fast-node noise. Their construction must not be replaced by an unforced static straw model. The retained manuscript and the present comparison both project the hidden current sources correctly. Their broad future-work statement motivates further analysis; it is not represented as an explicit published conjecture asking for every optimization theorem in this manuscript.

### 3. What the physical examples establish

Closed-form design of coupled oscillators has a long history. Gattulli, Potenza and Spencer [N10] report closed-form stochastic response and design criteria for two coupled oscillators. Only the original abstracts of that 2018 work were available for this comparison, so no claim is made that all its hidden formulas have been excluded. The accessible 2025 follow-up by Potenza, Gattulli and Vasta [N11] uses a common-base excitation and varies a connecting viscous-elastic device. Its inspected model differs from the present independent current sources, differential output, and fixed sum of one edge plus two shunts. The source-availability limitation remains explicit.

In Part VI the exact physical phase diagram is useful even though its topology is small. It distinguishes a positive-shunt optimum, an attained stable rank-one optimum, and the unattained covariance infimum at exact resonance. The fixed 37/40 policy gives a non-asymptotic, all-detuning statement inside that envelope model. Part V transfers its consequence to each fixed nonzero detuning in the original circuit, with an asymptotic limit; it does not add a joint finite-parameter guarantee.

Part VII supplies a different kind of evidence. It is an exact global statement about a specified finite original circuit, with original-coordinate Lyapunov balances and a sign certificate on every point of a continuous allocation triangle. The positive coefficients prove all-domain optimality; the additional numerical solves only check implementations. A proof at delta=1/10 does not establish robustness over an interval of circuit parameters. Its reference equal-shunt configuration is a feasible comparison, not a proven optimum of an edge-forbidden design class.

Part VIII addresses a larger connected topology and lets retained and hidden shunts compete for the same actual resource. The scalar ratio method is established fractional programming [N12]. The circuit-derived objective and its activation structure are the specific results. In particular, the 2^n coexistence is a statement about the limiting objective and does not say finite circuits retain exponentially many exact optima. The ratio involving the static optimum is also accompanied by a construction of positive static near-minimizers whose true cost exhibits the separation. An arbitrary finite-tolerance tie-breaking policy is not covered.

### 4. Remaining mathematical and physical limitations

The general critical-budget theorem has no explicit rate uniform near loss of cluster observability. It does not solve fixed order-one retained/hidden total-budget optimization over all conductance scales. The star theorem solves its full resource domain only through the stated order of limits; an explicit finite-coupling error remains unavailable. The finite original-circuit polynomial certificate is specific to its rational parameter instance. The 6% policy is a rigorously feasible ratio and is not asserted to be the exact minimax ratio.

All newly stated resource results use externally imposed white forcing independent of conductance. Thermal fluctuation-dissipation laws and design-dependent colored spectra change the optimization problem. Ordinary graph realization must be checked for a proposed stiffness family even when an abstract positive-definite matrix theorem applies. No nonlinear robustness, experimental validation, complexity reduction or dimension-independent accuracy is inferred from the linear covariance results.

### Additional references

**[N1]** S. J. Cox, I. Nakic, A. Rittmann and K. Veselic. *Lyapunov optimization of a damped system*. Systems & Control Letters 53 (2004), 187-194. [DOI](https://doi.org/10.1016/j.sysconle.2004.04.004). Comparison uses the [author preprint](https://www.fernuni-hagen.de/MATHPHYS/veselic/downloads/cox.ps.gz), dated 19 May 2003; full preprint inspected, not asserted byte-identical to the typeset article.

**[N2]** I. Nakic. *Minimization of the trace of the solution of Lyapunov equation connected with damped vibrational systems*. Mathematical Communications 18 (2013), 219-229. [Official full text](https://hrcak.srce.hr/en/file/149543). Models, Theorems 1-2 and major proof portions inspected.

**[N3]** P. M. Alberti. *A note on the transition probability over C*-algebras*. Letters in Mathematical Physics 7 (1983), 25-32. [DOI](https://doi.org/10.1007/BF00398708); abstract available. The precise finite-matrix variational comparison uses A. Uhlmann, *Transition Probability (Fidelity) and its Relatives*, [arXiv:1106.0979v2](https://arxiv.org/pdf/1106.0979), pp. 5-6, equations (28)-(29), and its attribution to Alberti.

**[N4]** L. Li and F. Tisseur. *Fast Algorithms for Optimal Damping in Mechanical Systems*. [arXiv:2601.05404v1](https://arxiv.org/html/2601.05404v1), 2026. Model, Sections 2.1-2.3, derivative and algorithm sections inspected. Preprint status only.

**[N5]** P. Benner, Z. Tomljanovic and N. Truhar. *Damping Optimization for Linear Vibrating Systems Using Dimension Reduction*. Springer Proceedings in Physics 139 (2011), 297-305. [DOI](https://doi.org/10.1007/978-94-007-2069-5_41). [Author paper](https://cscproxy.mpi-magdeburg.mpg.de/mpcsc/benner/pub/Proc_Prague_redBTT_final.pdf) inspected. A similarly titled ZAMM paper is a separate source and was not substituted for this one.

**[N6]** N. Truhar, Z. Tomljanovic and M. Puvaca. *An Efficient Approximation for Optimal Damping in Mechanical Systems*. IJNAM 14 (2017), 201-217. [DOI](https://doi.org/10.4208/ijnam.v14.n2.p201). [Publisher full text](https://www.math.ualberta.ca/ijnam/Volume-14-2017/No-2-17/2017-02-03.pdf): problem, Theorem 4.1, Corollary 4.1 and structured design portions inspected.

**[N7]** B. K. Poolla, S. Bolognani and F. Dorfler. *Optimal Placement of Virtual Inertia in Power Grids*. IEEE Transactions on Automatic Control 62(12) (2017), 6209-6220. [DOI](https://doi.org/10.1109/TAC.2017.2703302). Formal metadata checked against the [author institution](https://old.control.ee.ethz.ch/publications/2017/5362.html); technical comparison uses the [author v5](https://arxiv.org/pdf/1510.01497).

**[N8]** H. Ronellenfitsch, J. Dunkel and M. Wilczek. *Optimal Noise-Canceling Networks*. Physical Review Letters 121 (2018), 208301. [DOI](https://doi.org/10.1103/PhysRevLett.121.208301). [Author full text](https://math.mit.edu/~dunkel/Papers/2018RoDuWi_PRL.pdf), main model and method inspected; not all supplementary calculations rederived.

**[N9]** L. Pagnier, R. Delabays and M. Tyloo. *Nontrivial Kron Reduction for Power Grid Dynamics Modeling*. [arXiv:2409.09519v1](https://arxiv.org/html/2409.09519v1). Related formal publication: 2025 IEEE Kiel PowerTech, 1-6, [DOI](https://doi.org/10.1109/PowerTech59965.2025.11180705). Version and original wording preserved in the source register; Sections III.B, V and VI of the author version inspected for projection and accuracy scope. The author version is not asserted byte-identical to the conference article.

**[N10]** V. Gattulli, F. Potenza and B. F. Spencer. *Design criteria for dissipative devices in coupled oscillators under seismic excitation*. Structural Control and Health Monitoring 25 (2018), e2167. [DOI](https://doi.org/10.1002/stc.2167). Publisher and [author institution abstract](https://experts.illinois.edu/en/publications/design-criteria-for-dissipative-devices-in-coupled-oscillators-un/) inspected; full-text comparison unavailable.

**[N11]** F. Potenza, V. Gattulli and M. Vasta. *Optimization of a viscous-elastic damper coupling two simple oscillators based on nonlinear stochastic response*. Nonlinear Dynamics 113 (2025), 30427-30442. [DOI and open article](https://doi.org/10.1007/s11071-025-10863-4). Introduction, model equations (1)-(4), Section 4 and conclusions inspected.

**[N12]** W. Dinkelbach. *On Nonlinear Fractional Programming*. Management Science (1967). [DOI and publisher abstract](https://doi.org/10.1287/mnsc.13.7.492). The abstract identifies the classical relationship between fractional and parametric optimization. It is cited for provenance of the method class; no full-text technical comparison is claimed. Part VIII proves its required scalar characterization directly.
