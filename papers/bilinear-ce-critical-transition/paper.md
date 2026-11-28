# Essential Onset and Exact Matrix Thresholds in Control-Dependent Gaussian Sensing

## Abstract

We study the value of observations when the same action controls a stable linear Gaussian plant and its observation channel. In the scalar bilinear model, let \(q_*\) denote the exact boundary between bounded and linear improvement over open-loop control, and let \(v(q)\) be the optimal expected average improvement. We prove matching bounds
\[
\exp\{-C/\sqrt{q-q_*}\}\le v(q)\le C'\exp\{-c/\sqrt{q-q_*}\}
\qquad(q\downarrow q_*),
\]
for every fixed nondegenerate plant and positive definite quadratic cost. The converse applies to all causal randomized policies and to the actual saturating Gaussian filter. Its fractional-power storage function has an annulus of negative drift whose radii are exponentially separated. The construction uses a bounded-gain finite Riccati recursion, whose double critical fixed point is crossed in order \((q-q_*)^{-1/2}\) stages, and transfers that gain to repeated physical experiments. For a covariance-preserving multivariate sensing class, we also give an exact semidefinite criterion: feasibility is equivalent to a uniformly bounded finite-horizon advantage, while infeasibility constructs a profitable experiment and hence a positive average advantage. This includes the critical boundary, arbitrary plant-input matrices, explicit coupled two-dimensional certificates, and sensors with inactive regions under a global envelope. A covariance-completion argument establishes the average-cost limit for a broader stable Gaussian class without a uniform information lower bound. The foundational scalar phase theorem, certainty-equivalent phases, nonlinear-sensor counterexamples and finite-experiment lifting results are retained with their proofs. Generalized Riccati and semidefinite methods, the scalar threshold expression, and analogous essential singularities in probability have prior sources. Our onset result determines the logarithmic scale, not the leading exponential constant or an optimal stationary controller.

## 0. Principal new results and reading map

The physical model, timing, cost and scalar notation are specified in Section 1. The quantity \(J_n(\mu)\) denotes the infimum over all finite-cost causal randomized policies, with zero terminal cost. Deterministic open-loop cost is \(nQ\bar V+P_n\mu^2\); its bounded mean contribution disappears after division by \(n\).

**Theorem Main 1 (matching essential onset).** Fix \(0\lt |a|\lt 1\), positive process noise, positive definite state-action cost and nonzero stabilizing gain \(k\). Vary only the scalar observation strength \(c^2/Z\). The limit
\[
v(q)=\lim_{n\to\infty}\frac{J_n(\mathrm{OL})-J_n(\mu)}n
=Q\bar V-\lim_{n\to\infty}\frac{J_n(\mu)}n
\]
exists and is independent of each fixed \(\mu\). It vanishes for \(q\le q_*\). There are model-dependent constants \(e_0,c,C,C'>0\) such that
\[
\exp(-C/\sqrt e)\le v(q_*+e)\le C'\exp(-c/\sqrt e),
\qquad 0\lt e\le e_0.
\tag{Main1}
\]
In particular, \(\log(1/v(q_*+e))=\Theta(e^{-1/2})\), and \(v(q_*+e)=o(e^p)\) for every fixed \(p>0\). No differentiability of \(v\), exact exponential constant or uniformity over varying plant families is asserted. Appendices G and H prove the two sides separately; Appendix F establishes existence of the limit.

**Theorem Main 2 (an exact physical matrix phase).** Let \(A=aO\), where \(O\) is orthogonal and \(0\lt |a|\lt 1\), with process noise covariance \(wI\), arbitrary input matrix \(B\), positive definite joint state-action cost, and an observable pair \((A,K)\), where \(K\) is the stabilizing full-information gain. Suppose
\[
C_\tau(u)^\top Z^{-1}C_\tau(u)=\tau(u^\top D_0u)I,
\qquad D_0\succ0.
\]
Define \(\bar v=w/(1-a^2)\), \(\Gamma-A^\top\Gamma A=K^\top NK\), \(\gamma=\operatorname{tr}\Gamma\) and \(M_\tau=\tau a^2\bar v^2D_0\). For \(\tau>0\), the optimal finite-horizon improvement is uniformly bounded if and only if some \(X\succeq0\) satisfies
\[
\begin{pmatrix}
A^\top XA-X-K^\top NK&A^\top XB+K^\top N\\
B^\top XA+NK&B^\top XB-N+(\gamma+\operatorname{tr}X)M_\tau
\end{pmatrix}\preceq0.
\tag{Main2}
\]
If the criterion fails, a finite deterministic probe followed by linear mean-feedback actions yields positive physical reward, and the true finite-horizon advantage is \(\Theta(n)\). The feasible sensing strengths form a closed interval \([0,\tau_c]\), with \(0\lt \tau_c\lt \infty\). Appendix I proves all assertions, including singular dynamic-programming denominators and the equality case. It also supplies a one-variable exact threshold formula, explicit rational certificates with \(B\ne0\), and a global-envelope extension. This is a specified covariance-preserving class; arbitrary matrix sensing need not have its crucial global domination property.

**Contribution statement.** We close the scalar information-value onset gap by proving matching inverse-square-root exponential bounds for the optimal long-run gain over all causal policies in the genuine bilinear Gaussian model. A fractional-power global storage estimate and a bounded-gain Riccati bottleneck construction supply the two directions. For covariance-preserving multivariate sensing, we further replace the assumed existence of a profitable experiment by a necessary-and-sufficient semidefinite criterion and an explicit finite-experiment construction, including the critical equality. The new conclusions concern nonlinear physical filtering, rather than only its homogeneous local approximation.

The foundations and their original scopes remain in Sections 1–11 and Appendices A–E. Appendix F contains the mean-independent average-cost limit and earlier quantitative bounds. Appendices G–I contain the stronger onset and matrix results. The earlier nonlinear-sensor nonuniformity examples remain valid: (Main1) fixes the physical bilinear response and does not apply uniformly to all sensors sharing its local slope. The literature discussion in Appendix J separates the new physical results from established stochastic-LQ and probability methods.


## Foundational scalar and finite-experiment results

When the same action moves a hidden state and changes its observation channel, information acquisition and control cannot generally be separated. For a stable scalar Gaussian system with bilinear observations, we identify the exact boundary between bounded and linear optimal improvement over open-loop control, with the infimum taken over all causal policies. If \(a\) is the uncontrolled multiplier, \(k\) the limiting certainty-equivalent gain, \(d=a+bk\), and \(q=a^2c^2k^2\bar V^2/Z\), the boundary is

\[
q_\star=\frac{(1-a^2)(1-d^2)^2}{4(1-ad)^2}.
\]

Equality belongs to the bounded regime. A global quadratic certificate and a fixed Riccati suffix prove the converse; the certificate's null direction yields a profitable probe-and-amplify experiment above the boundary. A second argument converts one positive finite experiment into linear advantage by accounting for mean energy and covariance deficit. It requires no positive information bound away from the zero-mean belief. This extends the exact scalar boundary to actual nonlinear Gaussian sensing channels that fade or become completely inactive, and gives a sufficient finite-experiment criterion in any dimension under an explicit information-Gramian condition. An action-dependent rotating two-dimensional sensor satisfies a fully specified lower bound \((n-1)/3000\), while certainty-equivalent control acquires no information from zero initial mean. Cubic sensing counterexamples show why the scalar global envelope is essential to a universal local-slope threshold; a family of shrinking sensing windows shows that a fixed supercritical slope does not ensure a uniform positive long-run rate. The complete certainty-equivalent phase law and near-critical reflection results are also proved. The threshold formula, quadratic-certificate methods and finite-block constructions have antecedents; the results establish their sharp nonlinear attainability, finite-horizon endpoint control, and extension to sensing with inactive regions.

## 1. Model and main conclusions

At times \(t=0,\ldots,n-1\), consider

\[
x_{t+1}=a x_t+b u_t+w_t,\qquad y_t=c u_t x_t+z_t. \tag{A1}
\]

The action \(u_t\) is selected before observing \(y_t\). The noises \(w_t\sim N(0,W)\) and \(z_t\sim N(0,Z)\) are mutually independent over time and independent of the initial state. Assume

\[
|a|<1,\quad W,Z>0,\quad x_0\sim N(\mu,\bar V),\quad
\bar V=\frac{W}{1-a^2},\quad \mu\in\mathbb R. \tag{A2}
\]

The horizon has no terminal cost. For any causal policy of finite cost, define

\[
J_n(\pi)=\mathbb E_\pi\sum_{t=0}^{n-1}
\{Qx_t^2+Ru_t^2+2Sx_tu_t\},\qquad
R>0,\quad Q-S^2/R>0. \tag{A3}
\]

The policy may use the entire available history and independent randomization. Randomization is included in the controller's information before choosing the action. Infinite-cost policies cannot improve the infimum and may be omitted. Denote by \(J_n(\mathrm{OL})\) the minimum over deterministic open-loop action sequences and set

\[
I_n(\mu)=J_n(\mathrm{OL})-\inf_\pi J_n(\pi). \tag{A4}
\]

No assertion about attainment of this infimum is needed.

Let \(P\) be the positive stabilizing solution of

\[
P=Q+a^2P-\frac{(abP+S)^2}{R+b^2P},\quad
N=R+b^2P,\quad k=-\frac{abP+S}{N},\quad d=a+bk. \tag{A5}
\]

Under (A2)--(A3), \(N>0\), \(P>0\) and \(|d|<1\). Use the notation

\[
A=1-a^2,\quad B=1-d^2,\quad C=1-ad,\quad
\beta=d-a=bk,\quad H=1+d^2-2ad=A+\beta^2,
\]
\[
D=AB+2\beta^2=C^2+\beta^2,\quad
\eta=\frac{a^2c^2\bar V^2}{Z},\quad q=k^2\eta,\quad
\Gamma=\frac{Nk^2}{A}. \tag{A6}
\]

Here \(A,B,C,H,D\) are strictly positive. The letters \(A,B,C\) in this part are auxiliary scalars; Appendix C uses the original lower-case plant coefficients and its own equation numbering.

### Theorem A1. Sharp all-policy information boundary

Under (A1)--(A3), for every fixed initial mean \(\mu\), the optimal advantage satisfies

\[
I_n(\mu)=
\begin{cases}
O(1),&q\le q_\star,\\
\Theta(n),&q>q_\star,
\end{cases}
\qquad
q_\star=\frac{AB^2}{4C^2}. \tag{A7}
\]

All constants may depend on the fixed model and \(\mu\), but not on \(n\). The first statement is a bound uniform over the horizon and over all causal policies. The second is witnessed by explicit deterministic, history-adapted policies using one fixed probe size, one fixed block length and a fixed neighborhood of the zero-mean, maximal-variance belief. The theorem includes \(\mu=0\), \(b=0\), \(d=0\) and the critical equality. If \(a=0\) or \(c=0\), then \(I_n(\mu)=0\) for every \(n\). If \(k=0\), the uniform bound applies without asserting exact equality at each finite horizon.

The same boundary holds for the moment-state class of Appendix A and its stronger extension in Appendix D, including non-Gaussian innovations with only a finite second moment. Appendix D also realizes the extension in actual Gaussian observation channels \(y_t=g(u_t)x_t+z_t\), under a global envelope and a local slope condition stated in Theorem A7 below. Such sensors may vanish on whole action regions. The abstract non-Gaussian moment-state systems are separately defined controlled processes; no claim is made that each is a Bayesian filter of a non-Gaussian hidden plant.

The theorem classifies the order of the optimal advantage. It neither identifies an exact optimal policy nor computes its asymptotic average-cost constant. A positive lower rate is obtained separately for each fixed \(q>q_\star\); no uniform positive rate is asserted as \(q\downarrow q_\star\).

### Corollary A2. Exact separation from certainty-equivalent control

Let \(\Delta_n=J_n(\mathrm{OL})-J_n(\mathrm{CE})\), where CE uses the true finite-horizon Riccati gains. For \(k\ne0\), define

\[
\Lambda(d,q)=\mathbb E\log|d+\sqrt q\,G|,
\qquad G\sim N(0,1).
\]

Appendix C proves a unique root \(q_c(d)\), with

\[
1-d^2< q_c(d)\le 2e^{\gamma_E}-d^2,
\]

and, for \(\mu\ne0\), the complete CE orders \(O(1)\), \(\Theta(\sqrt n)\), and \(\Theta(n)\) according as \(q< q_c(d)\), \(q=q_c(d)\), or \(q>q_c(d)\). For \(\mu=0\), CE has zero advantage for every horizon and every observation strength.

The earlier constructive sufficient threshold of [MZ26] is

\[
q_2=\frac{AB}{2C}.
\]

Since \(2C-B=H>0\) and \(2C-A=B+\beta^2>0\),

\[
q_\star< q_2< B< q_c(d). \tag{A8}
\]

Consequently, throughout \(q_\star< q< q_c(d)\), the optimal advantage is linear while the CE advantage is bounded for nonzero \(\mu\). At \(q=q_c(d)\), the respective orders are linear and square-root. The excess cost \(J_n(\mathrm{CE})-\inf_\pi J_n(\pi)\) is therefore \(\Theta(n)\) throughout \(q_\star< q\le q_c(d)\). For \(\mu=0\), the same linear separation holds for every \(q>q_\star\). When both optimal and CE advantages are linear, these orders alone do not determine the gap between them.

## 2. Relation to previous results

The bilinear observation model, action-before-observation timing and conditional Gaussian filtering already appear in Sattar et al. [SCJ25, Section 2 and Lemma 1]. We adopt the stable scalar formulation, zero-terminal-cost comparison, finite-horizon advantage decomposition and probe-block construction developed in [MZ26]; its Section 3.2 explicitly credits [SCJ25] for the filter. [MZ26] proves a sufficient all-policy bounded regime below

\[
q_1=\frac{Ak^2}{Q}\left(R-\frac{S^2}{Q}\right)
\]

and a constructive linear regime above \(q_2\). Its Appendix G.4 already displays \(AB^2/(4C^2)\) as an upper bound on \(q_1\). Thus the scalar expression in (A7) is not new. What was not established in those results is that this expression is the exact boundary for all policies, including equality, or that a controller can realize linear improvement immediately above it.

The quadratic certificate belongs to the established indefinite stochastic LQ and Riccati/LMI tradition. Ait Rami, Chen, Moore and Zhou [ARCMZ01] relate well-posedness, generalized Riccati equations and optimal feedback for continuous-time stochastic LQ problems. The discrete-time state-and-control-dependent-noise setting of [ARCZ02] is also methodologically relevant. Those methods motivate the local calculation; failure of a quadratic certificate alone would not prove a profitable policy for the nonlinear belief process.

Wu and Arapostathis [WA08] study controlled observations, observation costs and long-run optimal policies in Markovian and LQG models. Their LQG formulation selects the plant control and the sensor query separately. In (A1), the same scalar action controls the plant and the observation strength. Their separation and sensor-query conclusions therefore do not directly supply (A7). Conversely, (A7) is not a general solution of their controlled-observation problem.

Recent Bellman-side analysis by Wang, Ju and Hjalmarsson [WJH26] concerns a static unknown parameter and a single generic Bellman recursion. It gives information-value and certainty-equivalence criteria in that setting, rather than the non-discounted all-policy growth boundary for the replenished dynamic uncertainty in (A1). We use none of its conclusions as proof premises. The comparison is limited to the original texts and portions identified in the references; no universal claim of priority over inaccessible literature is intended.

Finite experiments and long-run policy construction have additional precedents. Yu and Bertsekas [YB08] build near-optimal finite-state controllers for finite-state bounded-cost POMDPs by repeating finite-horizon decision rules that work uniformly over initial beliefs. Chakravorty and Mahajan [CM17] compute discounted and average-cost remote-estimation trade-offs through reset-based renewal relationships. Thus finite-block repetition and avoiding an explicit invariant-density calculation are not themselves new. Here the mean state is unbounded, costs are quadratic, the same action controls the plant and the sensing matrix, and a block begins only in a specified belief neighborhood. The new estimate charges all remaining time to mean energy, covariance deficit, or information already rewarded by CE; it does not assume an exact reset or a uniform information lower bound outside that neighborhood.

Soleymani, Baras, Hirche and Johansson [SBHJ23] establish finite-horizon global optimality for an event-triggered LQG architecture with separate transmission decisions and plant controls. Their fixed observation matrices and the separation of the error process from plant control do not automatically extend to a sensing matrix \(C(u)\) chosen by that same plant input. Demirci, Kara and Yüksel [DKY24] provide average-cost optimality and approximation results under compactness, boundedness and filter-contraction hypotheses; those specific hypotheses do not directly cover the unbounded mean/action space and quadratic cost here. These comparisons identify different assumptions and conclusions, rather than limitations of all POMDP or controlled-observation theory.

### Contributions and their limits

The paper proves a sharp all-policy scalar information boundary, including critical equality and genuine zero-terminal-cost endpoints; constructs profitable non-CE amplification immediately above that boundary; and gives a finite-experiment lifting principle for continuous control-dependent Gaussian sensing in any dimension under stable dynamics and a positive information Gramian. The lifting principle uses two aggregate Lyapunov balances, allowing sensing to vanish on entire action regions. It yields an exact local-slope threshold for globally dominated nonlinear scalar sensors, explicit finite-amplitude counterexamples when that domination is removed, and a coupled rotating two-dimensional sensor with a certified linear gain. A shrinking-window family shows that identical supercritical local parameters can have arbitrarily small optimal average-improvement rates. The complete CE phase classification, its unique logarithmic critical curve, and near-critical reflection and expectation limits are retained with full proofs. These foundational results classify growth orders and supply explicit witnesses. Appendices F–I below add an average-cost limit, matching scalar onset bounds and an exact threshold for a specified multivariate class. The general optimal average-cost equation, unrestricted matrix sensing and exact critical cost prefactors remain outside the conclusions.

The exact square factorization converts the local indefinite-LQ calculation into a global inequality for the nonlinear information gain. A fixed finite Riccati suffix resolves the potentially unfavorable endpoint without assuming uniform moments under arbitrary policies. The null direction supplies the amplification gain. Appendices A and B give the original moment extension and an exact rational block certificate; Appendix D removes the former information-nondegeneracy condition, and Appendix E gives the vector lifting proof and example. Appendix C contains the separate CE results in full.

## 3. Exact identities and finite-horizon coefficients

Let \(\mathcal H_t\) be the information available just before choosing \(u_t\), including any independent policy randomization, and set

\[
m_t=\mathbb E[x_t\mid\mathcal H_t],\quad
V_t=\operatorname{Var}(x_t\mid\mathcal H_t),\quad
\delta_t=\bar V-V_t.
\]

Conditional Gaussianity holds by induction even for nonlinear history-dependent policies: conditionally on the past, the chosen action is known and the current observation is linear in the Gaussian state. Gaussian conditioning and the next state transition give

\[
F(V,u)=\frac{a^2c^2V^2u^2}{Z+c^2Vu^2},\qquad
V_{t+1}=a^2V_t+W-F(V_t,u_t),
\]
\[
\mathbb E[m_{t+1}^2\mid\mathcal H_t]
=(am_t+bu_t)^2+F(V_t,u_t),\qquad
\delta_{t+1}=a^2\delta_t+F(V_t,u_t). \tag{A9}
\]

One may realize the mean recursion with independent standard normal innovations as

\[
m_{t+1}=am_t+bu_t+
\frac{acV_tu_t}{\sqrt{Z+c^2V_tu_t^2}}G_{t+1}. \tag{A10}
\]

For all admissible states and actions,

\[
W\le V_t\le\bar V,\qquad
0\le F(V,u)\le \min\{\eta u^2,a^2V\}. \tag{A11}
\]

In particular, (A11) is a global bound, not a small-action approximation.

Define coefficients by remaining horizon:

\[
P_0=0,\quad N_j=R+b^2P_{j-1},\quad
k_j=-\frac{abP_{j-1}+S}{N_j},\quad
P_j=Q+a^2P_{j-1}-N_jk_j^2\quad(j\ge1).
\tag{A12}
\]

At stage \(t\) of an \(n\)-stage problem write
\(N_{t,n}=N_{n-t}\), \(k_{t,n}=k_{n-t}\),
\(B_{t,n}=N_{t,n}k_{t,n}^2\), and

\[
\Gamma_{n,n}=0,\qquad
\Gamma_{t,n}=B_{t,n}+a^2\Gamma_{t+1,n}. \tag{A13}
\]

The Riccati map is increasing on \([0,\infty)\), because its derivative is the square of the associated closed-loop multiplier. Positive definiteness gives \(0< P_j\uparrow P\). The fixed-point identity
\(P(1-d^2)=Q+2Sk+Rk^2>0\) proves \(|d|<1\). The map is a contraction in a neighborhood of its limit, so convergence is geometric after finitely many steps, hence geometric with a larger constant from the start. The smooth gain formulas imply the same for \(N_j,k_j\). The convolution in (A13) then gives geometric convergence to \(\Gamma\), uniformly as the number of remaining stages grows. This also proves all fixed terminal-layer estimates used below. Appendix C, Proposition 4, supplies a fuller version of these estimates.

### Lemma A3. Exact reward and suffix identities

For every finite-cost policy,

\[
J_n(\mathrm{OL})=nQ\bar V+P_n\mu^2, \tag{A14}
\]
\[
J_n(\mathrm{OL})-J_n(\pi)
=\sum_{t=0}^{n-1}\mathbb E
\{B_{t,n}\delta_t-N_{t,n}(u_t-k_{t,n}m_t)^2\}
\]
\[
=\sum_{t=0}^{n-1}\mathbb E
\{\Gamma_{t+1,n}F(V_t,u_t)-N_{t,n}(u_t-k_{t,n}m_t)^2\}.
\tag{A15}
\]

For any \(L\)-stage suffix starting from a random belief \((m_h,V_h)\), every causal continuation satisfies

\[
J_{h:h+L}(\pi)\ge
P_L\mathbb E(m_h^2+V_h)+W\sum_{j=0}^{L-1}P_j. \tag{A16}
\]

**Proof.** For deterministic actions the state variance stays equal to \(\bar V\); minimizing the mean cost gives (A14). Completing squares with (A12) gives the full-observation quadratic value plus
\(\sum N_{t,n}\mathbb E[(u_t-k_{t,n}m_t)^2+k_{t,n}^2V_t]\).
Subtract its deterministic-open-loop version to obtain the first equality in (A15). Summation of
\(\delta_{t+1}=a^2\delta_t+F_t\), weighted by (A13), gives the second, with no boundary contribution because \(\delta_0=0\) and \(\Gamma_{n,n}=0\). The same completion on a suffix, discarding its nonnegative squares and its nonnegative \(N_{t,n}k_{t,n}^2V_t\) terms, proves (A16). Equivalently, a fully observed controller supplies a lower bound. The direct square-completion proof requires only
\(\mathbb E(m_{t+1}^2+V_{t+1}\mid\mathcal H_t)=(am_t+bu_t)^2+a^2V_t+W\),
so (A16) also holds in the abstract moment-state model of Appendix A. \(\square\)

With stationary coefficients set

\[
r(m,V,u)=\Gamma F(V,u)-N(u-km)^2,\qquad
\Psi(m,V)=Pm^2-(P+\Gamma)(\bar V-V).
\]

The Riccati identity implies \(P+\Gamma=Q/A\). Substitution in (A9) gives the exact conditional stage-cost relation

\[
Q\bar V-\mathbb E[Qx_t^2+Ru_t^2+2Sx_tu_t\mid\mathcal H_t]
=r(m_t,V_t,u_t)+\mathbb E[\Psi_{t+1}-\Psi_t\mid\mathcal H_t].
\tag{A17}
\]

## 4. The all-policy converse, including the critical boundary

Assume first \(k\ne0\). Define

\[
p_\star=\frac{Nk^2B}{D},\qquad
\ell_\star=\frac{2kC}{H},\qquad
\eta_\star=\frac{q_\star}{k^2},\qquad
\kappa=\frac{Nk^2+A p_\star}{\ell_\star^2}. \tag{A18}
\]

Both \(p_\star\) and \(\kappa\) are strictly positive. Expanding the two squares and using \(bk=\beta\) gives the pointwise identity

\[
\begin{split}
r+p_\star\mathbb E[m_{t+1}^2-m_t^2\mid\mathcal H_t]
={}&-\kappa(u_t-\ell_\star m_t)^2\\
&-(\Gamma+p_\star)(\eta_\star u_t^2-F(V_t,u_t)).
\end{split} \tag{A19}
\]

For completeness, the quadratic form from a general storage \(p m^2\), after replacing \(F\) by \(\eta u^2\), has coefficients

\[
-(Nk^2+Ap)m^2+2(Nk+pab)mu+
\{pb^2-N+(\Gamma+p)\eta\}u^2. \tag{A20}
\]

In the coordinate \(z=km\), put \(s=p/(Nk^2)\). The determinant of the normalized negative form is

\[
\mathcal D_q(s)=-\frac qA+(B-2q)s-(\beta^2+Aq)s^2.
\tag{A21}
\]

Its discriminant is \(B^2-4qC^2/A\); at \(q=q_\star\) its double root is \(s=B/D\). The null direction is \(u=\ell_\star m\). This verifies (A19) and identifies the precise endpoint of these nonnegative quadratic-storage certificates. We use an independent constructive argument for attainability above that endpoint.

When \(q\le q_\star\), (A11) makes the right-hand side of (A19) nonpositive. Combining it with (A17) yields

\[
Q\bar V-\mathbb E[c_t\mid\mathcal H_t]
\le\mathbb E[\Phi_{t+1}-\Phi_t\mid\mathcal H_t],\qquad
\Phi=(P-p_\star)m^2-(P+\Gamma)\delta. \tag{A22}
\]

The coefficient \(P-p_\star\) can have either sign. In particular, discarding the terminal mean square in (A22) would be invalid for some models. Nor can a uniform terminal-moment bound be assumed for arbitrary policies.

Choose one integer \(L\ge1\) such that \(P_L>P-p_\star\); this is possible since \(P_L\uparrow P\) and \(p_\star>0\). For \(n\ge L\), apply (A22) to the prefix of length \(h=n-L\):

\[
J_{0:h}(\pi)\ge hQ\bar V
-(P-p_\star)\mathbb E m_h^2
+(P-p_\star)\mu^2+(P+\Gamma)\mathbb E\delta_h.
\tag{A23}
\]

Add (A16). The coefficient of \(\mathbb E m_h^2\) becomes \(P_L-(P-p_\star)>0\). The remaining suffix terms \(P_L\mathbb E V_h\), \(W\sum P_j\), and the deficit term are nonnegative. Therefore

\[
J_n(\pi)\ge nQ\bar V-LQ\bar V+(P-p_\star)\mu^2.
\tag{A24}
\]

Together with (A14), this proves the explicit uniform bound

\[
0\le I_n(\mu)\le LQ\bar V+\max\{P,p_\star\}\mu^2. \tag{A25}
\]

For \(n< L\), the same bound follows from nonnegative cost and (A14). The argument is valid for every finite-cost causal randomized policy; taking the infimum does not require a minimizing policy. It uses no strict slack in (A19), and therefore proves the critical equality case.

If \(k=0\), the complete-information lower bound in Lemma A3 gives

\[
I_n(\mu)\le\bar V\sum_{t=0}^{n-1}N_{t,n}k_{t,n}^2.
\]

The right side is uniformly bounded because the gains converge geometrically to zero. If \(a=0\) or \(c=0\), then \(F\equiv0\) and \(\delta_t=0\); (A15) gives nonpositive improvement for every policy, while an optimal open-loop policy is admissible. Thus \(I_n=0\) exactly. Finally, \(b=0\) requires no division by \(b\): it gives \(d=a\), \(q_\star=A/4\), \(\ell_\star=2k\), \(p_\star=\Gamma\), and \(\kappa=N/2\).

## 5. Constructive improvement above the boundary

Assume \(q>q_\star\). In particular \(a,c,k\ne0\). Set

\[
L_\star=\ell_\star/k=2C/H,\qquad D_\star=a+b\ell_\star.
\]

Elementary identities give

\[
L_\star-1=B/H,\qquad
D_\star=\frac{2d-a(1+d^2)}H,\qquad
1-D_\star^2=\frac{AB^2}{H^2}>0,
\]
\[
q_\star L_\star^2=1-D_\star^2,\qquad
\frac{q_\star}A L_\star^2=(L_\star-1)^2. \tag{A26}
\]

Thus

\[
\rho=D_\star^2+\eta\ell_\star^2
=1+(q-q_\star)L_\star^2>1,
\]
\[
\zeta=\Gamma\eta\ell_\star^2-N(\ell_\star-k)^2
=\frac{Nk^2}{A}(q-q_\star)L_\star^2>0. \tag{A27}
\]

### Lemma A4. A finite profitable probe-and-amplify block

At the initial belief \((m,V)=(0,\bar V)\), choose \(u_0=\varepsilon>0\), followed by \(u_j=\ell_\star m_j\) for \(1\le j< L\). For its stationary-coefficient reward

\[
R_L(\varepsilon)=\mathbb E\sum_{j=0}^{L-1}
\{\Gamma F(V_j,u_j)-N(u_j-km_j)^2\},
\]

every fixed \(L\ge2\) satisfies

\[
\begin{aligned}
\lim_{\varepsilon\downarrow0}\frac{R_L(\varepsilon)}{\varepsilon^2}
&=\Gamma\eta-N+\zeta(b^2+\eta)\sum_{j=0}^{L-2}\rho^j\\
&=\Gamma(b^2+\eta)\rho^{L-1}-(N+\Gamma b^2).
\end{aligned} \tag{A28}
\]

Hence a fixed finite \(L\), then a fixed positive \(\varepsilon\), can be chosen with \(R_L(\varepsilon)>0\).

**Proof.** Couple all amplitudes to one finite sequence of Gaussian innovations. Put \(s=ac\bar V/\sqrt Z\), so \(s^2=\eta\). Inductively \(V_j\to\bar V\), \(m_j\to0\), and \(m_j/\varepsilon\to X_j\) almost surely, where

\[
X_1=b+sG_1,\qquad
X_{j+1}=(D_\star+s\ell_\star G_{j+1})X_j.
\]

Independence gives \(\mathbb E X_j^2=(b^2+\eta)\rho^{j-1}\). Moreover,

\[
\frac{|m_1|}{\varepsilon}\le |b|+\sqrt\eta|G_1|,\qquad
\frac{|m_{j+1}|}{\varepsilon}
\le(|D_\star|+\sqrt\eta|\ell_\star||G_{j+1}|)
\frac{|m_j|}{\varepsilon}.
\]

For fixed \(L\) the resulting finite product has an integrable square, and (A11) bounds \(F/\varepsilon^2\) by \(\eta(u/\varepsilon)^2\). Dominated convergence proves the first expression in (A28); (A26) gives the second. Since \(\rho>1\), the expression tends to positive infinity as \(L\to\infty\). Choose \(L\) before taking the small-amplitude limit. No limit with simultaneously growing block length is required. \(\square\)

### Lemma A5. Repetition in the exact finite-horizon problem

For any \(\alpha\in[0,1]\), the advantage in (A15) is also the sum of

\[
r_{t,\alpha}(m,V,u)=-N_{t,n}(u-k_{t,n}m)^2
+\alpha\Gamma_{t+1,n}F(V,u)
+(1-\alpha)B_{t,n}(\bar V-V). \tag{A29}
\]

Fix a profitable block from Lemma A4. Its expected sum of (A29) is continuous in the initial belief, the finite vector of cost coefficients, and \(\alpha\). Indeed the recursion (A10) is jointly continuous, and on compact parameter sets its fixed-length product bound yields an integrable square dominating every cost term. Consequently there are constants \(\alpha\in(0,1)\), \(r_0>0\), \(g>0\) and a terminal exclusion \(K\) for which the expected mixed reward of the block is at least \(g\), whenever

\[
m^2\le r_0,\qquad 0\le\delta\le r_0, \tag{A30}
\]

and all its stages have at least \(K\) stages remaining. Increase \(K\) so that throughout this region
\(N_{t,n}\ge N/2\), \(|k_{t,n}|\ge|k|/2\), and \(\Gamma_{t+1,n}\ge\Gamma/2\).

At an idle stage satisfying (A30), start a complete length-\(L\) block if it fits outside the terminal exclusion. At every other idle stage use the true finite-horizon CE action. Within an active block use the probe and subsequent \(\ell_\star\)-feedback of Lemma A4. This is a deterministic admissible policy. Since the available controls are a fixed probe or a bounded gain times the mean, (A9)--(A11) ensure finite moments and cost on each finite horizon.

Let \(Y\) be the union of complete disjoint block intervals and let \(M\) be their number, so \(|Y|=LM\). Each conditional expected block reward is at least \(g\), including at its random starting time, by independence of future innovations. Thus the expected reward on \(Y\) is at least \(g\mathbb E M\).

For definiteness take the bulk index set
\(I=\{0,\ldots,n-K-L-1\}\), empty when necessary. At a stage in \(I\setminus Y\), the policy uses CE and must be outside (A30), because otherwise it would start a block. Its negative square in (A29) is zero. If \(\delta>r_0\), its reward is at least \((1-\alpha)Nk^2r_0/8\). If \(m^2>r_0\), monotonicity of \(F\) in \(V\) and \(u^2\) gives

\[
F(V,k_{t,n}m)\ge
f_0:=\frac{a^2c^2W^2(k^2r_0/4)}{Z+c^2W(k^2r_0/4)}>0,
\]

so its reward is at least \(\alpha\Gamma f_0/2\). Let \(c_1>0\) be the smaller of the two bounds. Stages outside \(I\cup Y\) use CE and have nonnegative reward. Therefore

\[
\begin{aligned}
J_n(\mathrm{OL})-J_n(\pi_n)
&\ge \frac gL\mathbb E|Y|+c_1\mathbb E|I\setminus Y|\\
&\ge\min\{g/L,c_1\}\max\{n-K-L,0\}.
\end{aligned} \tag{A31}
\]

This is a linear lower bound. All costs are nonnegative and (A14) is \(O(n)\), giving the matching upper order for the optimal advantage. It completes Theorem A1. In particular the argument does not require nonzero initial mean, a stationary distribution, ergodicity, a positive logarithmic exponent, or a uniform moment bound for arbitrary policies. \(\square\)

### Why switching is essential to this construction

The gain \(\ell_\star\) by itself is not the profitable long-run controller. For every \(q\), the exact nonlinear reward under the constant feedback \(u=\ell_\star m\) satisfies

\[
r(m,V,\ell_\star m)=\Gamma\mathbb E[m_{t+1}^2-m_t^2\mid\mathcal H_t]. \tag{A32}
\]

This follows from (A26) and does not replace \(F\) by its quadratic approximation. Since \(|D_\star|<1\) and \(F\le a^2\bar V\), this policy has uniformly bounded second moments. Its cumulative auxiliary reward is therefore bounded by telescoping. The same is true of its original-cost advantage by (A17). The construction gains from switching between a finite probe-and-amplify block and CE stages that use the acquired information; local mean-square amplification alone does not establish long-run profitability.

## 6. Noise and saturation universality

Appendix A gives a complete theorem for the observed process

\[
m_{t+1}=am_t+bu_t+\sqrt{F(V_t,u_t)}\,\xi_{t+1},\qquad
V_{t+1}=a^2V_t+W-F(V_t,u_t), \tag{A33}
\]

with cost \(Q(m_t^2+V_t)+Ru_t^2+2Sm_tu_t\). The innovations are i.i.d., mean zero and variance one; symmetry and Gaussian tails are not assumed. The information function is continuous on \([W,\bar V]\times\mathbb R\), obeys (A11), has the joint small-action limit
\(F(V,u)/u^2\to\eta\) as \((V,u)\to(\bar V,0)\), \(u\ne0\), and has a uniform lower bound \(F(V,u)\ge c_0\min\{u^2,1\}\) for some \(c_0>0\). For \(k\ne0\), these hypotheses give precisely (A7) with \(q=k^2\eta\); the zero-gain case is again bounded.

The converse only uses conditional first and second moments and the global information upper bound. The constructive side uses the local limit, fixed-block dominated convergence and the positive lower bound outside a neighborhood. For nonsymmetric innovations the normalized recursion is
\(X_{j+1}=D_\star X_j+\sqrt\eta|\ell_\star X_j|\xi_{j+1}\); the absolute value cannot be dropped. Nevertheless its conditional second moment is \(\rho X_j^2\), so (A28) is unchanged. No fourth-moment hypothesis is needed for this existence theorem.

For \(a\ne0\), examples are

\[
F(V,u)=a^2V\,\phi\!\left(\frac{\eta V u^2}{a^2\bar V^2}\right),
\quad
\phi(z)=\frac z{1+z},\quad 1-e^{-z},\quad\min\{z,1\}. \tag{A34}
\]

Each satisfies the specified conditions. The rational choice reproduces (A9) when \(\eta=a^2c^2\bar V^2/Z\). The other choices demonstrate invariance of the boundary to a genuine change in the nonlinear moment-state dynamics, not a mere reparameterization of observation variance. Their interpretation remains that of the explicitly defined moment-state model.

The positive lower-information condition is sufficient for the proof in Appendix A, but is not needed for the exact threshold itself. Lemma N1 replaces it with an aggregate occupation estimate. Appendix D, Theorem N2 therefore keeps only continuity, the global upper bounds and the joint local slope, while allowing information-free action regions. Theorem A7 below states the resulting physical Gaussian-sensor class. Corollary A6 also continues to apply to that class, because its proof uses only the upper bounds.

## 7. An exact finite-amplitude certificate in the previously uncovered interval

Take

\[
a=\tfrac12,\quad b=c=R=1,\quad W=\tfrac34,\quad Z=\tfrac14,
\quad Q=\tfrac7{20},\quad S=\tfrac12.
\tag{A35}
\]

The cost is positive definite because \(QR-S^2=1/10>0\). Its exact coefficients are

\[
\bar V=1,\quad P=\tfrac1{10},\quad N=\tfrac{11}{10},\quad
k=-\tfrac12,\quad d=0,\quad\Gamma=\tfrac{11}{30},\quad\eta=1.
\]

In particular

\[
q_\star=\tfrac3{16}< q=\tfrac14< q_2=\tfrac38<1-d^2=1,
\quad\ell_\star=-1,\quad\rho=\tfrac54. \tag{A36}
\]

For a block of length \(L=5\), probe \(\varepsilon=1/200\), and mixed-reward weight \(\alpha=99/100\), Appendix B proves by rational inequalities that, from \((0,\bar V)\) with stationary coefficients,

\[
R_5(1/200)\ge
\frac{40499473157}{6291456000000000}>0,
\]
\[
R_{5,99/100}(1/200)\ge
\frac{33272490757}{6291456000000000}>0. \tag{A37}
\]

The small-probe coefficient is \(1243/3840\), with a proved fourth-order error bounded by \((10413806843/3932160)\varepsilon^4\). By contrast the supremum, over all finite lengths, of the small-probe coefficient for one probe followed only by stationary CE is \(-22/45\). This comparison concerns that specific earlier block family, not every possible CE perturbation.

All numbers in (A35)--(A37) follow from exact rational arithmetic and explicit moment inequalities, not a Monte Carlo sign test. The certificate proves positivity for a fixed block at its stated initial condition and coefficients; continuity and Lemma A5, rather than an unstated numerical margin, extend it to a feasible long-horizon controller. It does not estimate the best asymptotic reward rate. Appendix C additionally contains numerical illustrations for its CE results; those illustrations are distinct from this exact certificate.

## 8. Quantitative onset of optimal average improvement

### Corollary A6. A continuous, explicitly bounded onset

Hold the plant, cost and initial mean fixed, with \(k\ne0\), while changing observation strength. Define

\[
v(q)=\limsup_{n\to\infty}\frac{I_n(q)}n,\qquad
\lambda=R-S^2/Q>0,\qquad
C_\star=\frac{\Gamma+p_\star}{k^2},\qquad
e=(q-q_\star)_+.
\tag{A38}
\]

For the Gaussian model, and for every moment-state instance satisfying the global upper bounds of Appendix A,

\[
0\le v(q)\le
\frac{C_\star e}{\lambda+C_\star e}\,Q(\bar V-W).
\tag{A39}
\]

In particular \(v(q)=0\) below and at the boundary, and \(v(q)\to0\) as \(q\downarrow q_\star\). Under the constructive hypotheses of Theorem A1 or Appendix A, \(v(q)>0\) for every fixed \(q>q_\star\). Thus this corollary proves continuity of the optimal average improvement at the threshold. It does not itself establish a matching critical rate or an average-cost limit for the full moment-state class. For the physical Gaussian models, Appendix F establishes the average-cost limit; for the fixed bilinear scalar family, Appendices G–H identify the matching logarithmic onset scale.

**Proof.** The exact identity (A19) and \(F\le(q/k^2)u^2\) give
\(r+p_\star\mathbb E\Delta m^2\le C_\star e\,u^2\).
Choose the same fixed \(L\) as in Section 4. Combining a prefix with its Riccati suffix yields, for \(n\ge L\),

\[
\begin{gathered}
J_n(\pi)\ge nQ\bar V-K-C_\star e\,U,\\
K=LQ\bar V+|P-p_\star|\mu^2,\qquad
U=\sum_{t=0}^{n-L-1}\mathbb E u_t^2.
\end{gathered} \tag{A40}
\]

The conditional stage cost satisfies

\[
Q\left(m+\frac SQ u\right)^2+\lambda u^2+QV
\ge\lambda u^2+QW.
\]

Therefore \(U\le[J_n(\pi)-nQW]/\lambda\). Substitution in (A40), followed by taking the infimum over all finite-cost policies and using (A14), gives

\[
I_n(q)\le
n\frac{C_\star e}{\lambda+C_\star e}Q(\bar V-W)
+P\mu^2+\frac{K\lambda}{\lambda+C_\star e}.
\tag{A41}
\]

Divide by \(n\) and take the limsup. The constants in (A41) are uniform in a family that changes only \(Z\), or only the information function under the same fixed plant and cost coefficients. When \(k=0\), the separate Riccati-tail bound already gives \(v\equiv0\), without defining \(C_\star\). \(\square\)

## 9. Exact scalar thresholds with inactive nonlinear sensing

### Theorem A7. A physical nonlinear-sensor class with the same exact boundary

Replace the observation equation in (A1) by

\[
y_t=g(u_t)x_t+z_t,
\qquad g:\mathbb R\longrightarrow\mathbb R\text{ continuous},
\tag{A42}
\]

while keeping (A2)--(A3) and the action-before-observation timing. Suppose

\[
\lim_{u\to0,\,u\ne0}\frac{g(u)}u=c,
\qquad |g(u)|\le |cu|\quad\text{for every }u.
\tag{A43}
\]

Then Theorem A1 holds with the same \(q=a^2c^2k^2\bar V^2/Z\) and \(q_\star\), including the critical equality and all the stated scalar degeneracies. In particular, for every fixed \(U>0\), it applies to both

\[
g(u)=cu e^{-u^2/U^2},\qquad
g(u)=cu(1-u^2/U^2)_+.
\tag{A44}
\]

The second channel is completely inactive for \(|u|\ge U\). The exact Gaussian filter has information increment

\[
F(V,u)=\frac{a^2V^2g(u)^2}{Z+Vg(u)^2}
\le\min\{\eta u^2,a^2V\},\qquad
F(V,u)/u^2\to\eta
\tag{A45}
\]

jointly as \((V,u)\to(\bar V,0)\). The proof is in Appendix D, Theorem N2 and Section D.4. The small-probe experiment is unchanged, but repetition now uses Lemma N1: stable CE mean dynamics and stable covariance-deficit dynamics prevent arbitrarily much uncharged time outside the trigger neighborhood. Information need not be positive at every such state.

The global envelope in (A43) is a real restriction. Section D.5 gives two continuous physical Gaussian channels, \(g(u)=1000u^3\) and \(g(u)=u+1000u^3\), with local parameters respectively \(0\) and \(1/16\), both below \(q_\star=3/16\), but with the explicit bound

\[
I_n(0)\ge\frac{2637}{21651200}(n-1).
\tag{A46}
\]

These are counterexamples to a universal threshold based solely on the local slope when global domination is discarded. They do not state that domination is necessary in each individual model.

There is also a quantitative limitation within the dominated class. For the second channel in (A44), hold all coefficients and a supercritical \(q\) fixed and let its sensing window \(U\) shrink. Proposition N3 proves

\[
I_n(U)=\Theta(n)\quad\text{for every fixed }U>0,
\qquad
0<\limsup_{n\to\infty}\frac{I_n(U)}n
\le\frac{4\Gamma\eta U^2}{27}\longrightarrow0.
\tag{A47}
\]

Thus the threshold determines whether a positive asymptotic rate exists, while the full response curve can determine how small that rate is. The conclusion is a limsup statement and does not presume existence of an average-cost limit.

## 10. Finite experiments in vector Gaussian systems

### Theorem A8. A sufficient criterion for linear value in any dimension

Consider a finite-dimensional physical Gaussian model

\[
x_{t+1}=Ax_t+Bu_t+w_t,\qquad y_t=C(u_t)x_t+z_t,
\tag{A48}
\]

with Schur-stable \(A\), positive definite process and observation noise covariances, stationary open-loop initial covariance \(\bar\Sigma\), positive definite joint state-control quadratic stage cost, and zero terminal cost. The matrix-valued sensing function \(C\) is continuous. The same action is selected before the current observation and is used in both equations. Let \(N,K\) be the stabilizing LQ coefficients and suppose the information Gramian

\[
\Gamma=\sum_{j\ge0}(A^\top)^jK^\top NK A^j
\quad\text{is positive definite}.
\tag{A49}
\]

If one fixed finite sequence of continuous belief-feedback controls of at most linear growth has strictly positive expected stationary auxiliary reward
\(\sum_j[\operatorname{Tr}(\Gamma F_j)-(u_j-Km_j)^\top N(u_j-Km_j)]\)
from \((0,\bar\Sigma)\), then for every fixed initial mean there are adapted policies with advantage at least \(cn-C_\mu\), where \(c>0\). Here \(F_j\) is the exact Gaussian information-gain matrix defined in Appendix E. Consequently the optimal advantage is \(\Theta(n)\).

The proof, all assumptions on the experiment, and explicit constants appear in Theorem E1. It uses the exact finite-horizon Riccati gains outside the experiment blocks. A Lyapunov function for the CE mean charges mean excursions to injected information and block endpoints; a second Lyapunov function charges covariance-deficit excursions to accumulated information. These two estimates cover every eligible stage. There is no positive sensing lower bound, exact-reset assumption, or stationarity assertion for the hybrid policy. Positive definiteness in (A49), equivalently observability of \((A,K)\), is an explicit hypothesis; it is not implied by positive stage cost alone.

The criterion is constructive once a profitable experiment is supplied. It is not a necessary-and-sufficient matrix threshold or an algorithm for finding every profitable experiment. Its content is that one local finite certificate suffices despite unbounded means, action-dependent observation directions, inactive sensing regions and the true zero-terminal-cost horizon.

### A rotating two-dimensional example

Section E.7 gives explicit isotropic plant and cost matrices, a compactly supported scalar sensing window \(g\), and
\(C(u)=\operatorname{diag}(g(u_1),g(u_2))\mathsf R(u_1+2u_2)\), where \(\mathsf R\) is a planar rotation. A one-stage probe \((1/10,0)\), used only near the zero-mean maximal-covariance belief, has a rigorously positive finite-horizon reward. The resulting bounds are

\[
\frac{n-1}{3000}\le I_n(0)\le\frac{7(n-1)}{40}
\qquad(n\ge1).
\tag{A50}
\]

CE from zero initial mean uses zero input and obtains exactly zero advantage because \(C(0)=0\). This example has sensing directions that rotate with the action; three distinct rank-one sensing directions already prevent reduction by a fixed invertible state-coordinate transformation to two independent scalar observation channels. The proof of the explicit rate is by matrix inequalities and rational arithmetic, without a simulated sign estimate.

## 11. Scope

The sharp formula classifies stable scalar systems with unconstrained actions, stationary open-loop initial variance and positive definite cost. Its physical extension in Theorem A7 remains Gaussian conditional on the observation history, although the sensing amplitude is nonlinear in the action. The abstract innovation class in Appendices A and D is not a claim about every Bayesian non-Gaussian sensor. The vector statement in Theorem A8 is a sufficient lifting theorem with a profitable-experiment premise and positive information Gramian. Appendix I removes the experiment premise for a precisely delimited covariance-preserving class; it does not assert that the unrestricted matrix problem has the same criterion. Unstable open-loop dynamics, action constraints and arbitrary initial covariances are outside the statements proved here.

The optimal-policy critical equality is bounded, whereas the CE logarithmic boundary has square-root growth. The reflection and near-critical path results in Appendix C do not compute the exact optimal average-cost function or the exact CE critical cost prefactor. A positive supercritical rate is established separately for each fixed model. Corollary A6 gives a vanishing upper bound as the information parameter approaches its threshold; Proposition N3 shows a different vanishing-rate mechanism even at a fixed supercritical parameter. Neither of those two foundational results supplies a matching onset estimate or an average-cost limit; Appendices F–H now establish those additional conclusions for the fixed bilinear family.

The construction can require a long fixed block and a small probe near the scalar boundary; it is an existence result, not a complexity guarantee. The formula for \(q_\star\), indefinite-LQ certificates, finite-block continuity, and repetition methods all have prior sources. The additional mean and covariance accounting removes an explicit obstruction to the earlier repetition proof and supports the inactive-sensor and vector conclusions. The literature comparisons are restricted to the original sources and theorem portions inspected; absence of an equivalent theorem in that reading is not a universal priority certificate.

## References for the main results

- **[SCJ25]** Yahya Sattar, Sunmook Choi, Yassir Jedra, Maryam Fazel and Sarah Dean. *Sub-optimality of the Separation Principle for Quadratic Control from Bilinear Observations*. arXiv:2504.11555v2 (2025). [https://arxiv.org/pdf/2504.11555](https://arxiv.org/pdf/2504.11555). Equation (2.1), Definition 1, Section 2.2 and Lemma 1 give the model, action timing and Gaussian filter; the inspected source is the author preprint.
- **[MZ26]** Leo Maynard-Zhang, Sunmook Choi, Yahya Sattar, Yassir Jedra, Sarah Dean and Maryam Fazel. *Performance Gaps Between Open-Loop, Certainty-Equivalent, and Optimal Control Under Action-Dependent Observations*. arXiv:2610.33412v1, 24 October 2026. [https://arxiv.org/pdf/2610.33412](https://arxiv.org/pdf/2610.33412). Sections 4.2--4.5 and Appendices D, G.3--G.5 establish the specific earlier bounds and probe construction compared here. The available PDF is a preprint, not evidence of formal journal acceptance.
- **[ARCMZ01]** Mustapha Ait Rami, Xi Chen, John B. Moore and Xun Yu Zhou. *Solvability and asymptotic behavior of generalized Riccati equations arising in indefinite stochastic LQ controls*. IEEE Transactions on Automatic Control 46(3), 428--440 (2001). DOI: [https://doi.org/10.1109/9.911419](https://doi.org/10.1109/9.911419). The readable theorem text of Theorems 2.1 and 2.3 and Section IV of the author-posted original article support the methodological comparison; some extracted formulas were incomplete, and no unread formula is a proof premise here.
- **[ARCZ02]** Mustapha Ait Rami, Xi Chen and Xun Yu Zhou. *Discrete-time indefinite LQ control with state and control dependent noises*. Journal of Global Optimization 23, 245--265 (2002). DOI: [https://doi.org/10.1023/A:1016578629272](https://doi.org/10.1023/A:1016578629272). Publication metadata and the authors' institutional abstract were inspected; the detailed discrete-time theorem comparison is limited by unreadable text extraction from the available PDF.
- **[WA08]** Wei Wu and Ari Arapostathis. *Optimal Sensor Querying: General Markovian and LQG Models With Controlled Observations*. IEEE Transactions on Automatic Control 53(6), 1392--1405 (2008). DOI: [https://doi.org/10.1109/TAC.2008.925817](https://doi.org/10.1109/TAC.2008.925817). Author-hosted original article: [https://users.ece.utexas.edu/~ari/Papers/AA08-TAC1.pdf](https://users.ece.utexas.edu/~ari/Papers/AA08-TAC1.pdf). Sections II--IV, including Theorems 3.4 and 3.8 and Proposition 4.1, support the controlled-observation comparison.
- **[WJH26]** Ying Wang, Yue Ju and Hakan Hjalmarsson. *Dual Effect and Certainty Equivalence Revisited for a Linear-Gaussian Dual Control Problem*. arXiv:2610.30034v1 (2026). [https://arxiv.org/abs/2610.30034](https://arxiv.org/abs/2610.30034). The original manuscript, including Section II-E and Theorems 1--3, was inspected through a PDF mirror. Its static-parameter, single-recursion scope is the basis of the comparison.

- **[SBHJ23]** Touraj Soleymani, John S. Baras, Sandra Hirche and Karl H. Johansson. *Value of Information in Feedback Control: Global Optimality*. IEEE Transactions on Automatic Control 68(6), 3641--3647 (2023). DOI: [https://doi.org/10.1109/TAC.2022.3194125](https://doi.org/10.1109/TAC.2022.3194125). The author-hosted accepted article's model, separation argument and global-optimality theorem were inspected.
- **[YB08]** Huizhen Yu and Dimitri P. Bertsekas. *On Near Optimality of the Set of Finite-State Controllers for Average Cost POMDP*. Mathematics of Operations Research 33(1), 1--11 (2008). DOI: [https://doi.org/10.1287/moor.1070.0279](https://doi.org/10.1287/moor.1070.0279). Author-hosted original: [https://web.mit.edu/dimitrib/www/fsc_final_j.pdf](https://web.mit.edu/dimitrib/www/fsc_final_j.pdf). The finite-state, bounded-cost assumptions and the proof's uniform finite-horizon policy repetition support the method comparison.
- **[CM17]** Jhelum Chakravorty and Aditya Mahajan. *Fundamental Limits of Remote Estimation of Autoregressive Markov Processes Under Communication Constraints*. IEEE Transactions on Automatic Control 62(3), 1109--1124 (2017). DOI: [https://doi.org/10.1109/TAC.2016.2580589](https://doi.org/10.1109/TAC.2016.2580589). The author-hosted original/preprint and journal masthead were inspected; the estimation-error reset and renewal relationships are the relevant prior method.
- **[DKY24]** Yunus Emre Demirci, Ali Devran Kara and Serdar Yüksel. *Average Cost Optimality of Partially Observed MDPs: Contraction of Nonlinear Filters and Existence of Optimal Solutions and Approximations*. SIAM Journal on Control and Optimization 62(6), 2859--2883 (2024). DOI: [https://doi.org/10.1137/24M1643736](https://doi.org/10.1137/24M1643736). The inspected author preprint is arXiv:2312.14111v3; Assumption 1 and Theorem 1.1 provide the specific compactness, bounded-cost and contraction comparison. The final publication metadata was separately verified.

## Appendix A. Exact threshold for observed moment-state systems

This appendix defines an alternative controlled process precisely and proves both sides of its value threshold. Symbols and equation labels (M1) onward are local to this appendix.

### A.1. A precise controlled-system class

Fix \(|a|<1\), \(W>0\), \(\bar V=W/(1-a^2)\), and a continuous function

\[
F:[W,\bar V]\times\mathbb R\longrightarrow[0,\infty).
\]

The fully observed controlled state is \((m_t,V_t)\), initially \((\mu,\bar V)\), with transitions

\[
m_{t+1}=a m_t+b u_t+\sqrt{F(V_t,u_t)}\,\xi_{t+1},
\qquad
V_{t+1}=a^2 V_t+W-F(V_t,u_t).
\tag{M1}
\]

The innovations are independent and identically distributed, independent of the initial state and past controls, with

\[
\mathbb E\xi=0,\qquad \mathbb E\xi^2=1.
\tag{M2}
\]

Finite fourth moment is allowed but is unnecessary for the threshold theorem. We assume an information slope \(\chi>0\), and a uniform nondegeneracy constant \(c_F>0\), such that

\[
0\le F(V,u)\le\min\{\chi u^2,a^2V\},
\tag{M3}
\]

\[
\frac{F(V,u)}{u^2}\longrightarrow\chi
\quad\text{as }(V,u)\to(\bar V,0),\ u\ne0,
\tag{M4}
\]

\[
F(V,u)\ge c_F\min\{u^2,1\}
\quad\text{for every }V\in[W,\bar V],\ u\in\mathbb R.
\tag{M5}
\]

The limit in (M4) is joint, and therefore provides the uniformity in \(V\) required by the small-probe argument. From (M3), \(V_{t+1}\in[W,\bar V]\) whenever \(V_t\) is in this interval. In particular, the model is well-defined for every finite-cost adapted policy. Hypotheses (M3)–(M5) with \(\chi,c_F>0\) imply \(a\ne0\).

The stage cost is

\[
g(m,V,u)=Q(m^2+V)+Ru^2+2Smu,
\qquad R>0,\quad Q-S^2/R>0.
\tag{M6}
\]

Let \(J_n(\pi)\) be its expected sum over \(n\) stages, with zero terminal cost. An open-loop policy chooses all its controls without observing future innovations. Let \(J_n^{\mathrm{OL}}\) be the minimum open-loop cost, and \(J_n^\star\) the infimum over all adapted finite-cost policies. No latent state \(x_t\) or observation likelihood is included in the definition of this model class.

#### Exact compatibility with the original problem

The original scalar Gaussian belief dynamics are one member of this class in law. Their function is

\[
F(V,u)=\frac{a^2c^2V^2u^2}{Z+c^2Vu^2},
\qquad \chi=\frac{a^2c^2\bar V^2}{Z},
\]

and Gaussian symmetry permits replacement of the signed innovation coefficient by the nonnegative square root in (M1). This sign replacement is **not** valid for arbitrary asymmetric innovation laws; the proof below does not make it.

### A.2. Cost identities do not require Gaussianity or a hidden plant

Let \(P_0=0\) and, for \(j\ge1\),

\[
N_j=R+b^2P_{j-1},\qquad
k_j=-\frac{S+abP_{j-1}}{N_j},\qquad
P_j=Q+a^2P_{j-1}-N_jk_j^2.
\tag{M7}
\]

These are the ordinary scalar deterministic finite-horizon LQ coefficients. The sequence \(P_j\) increases to a finite positive limit \(P\): monotonicity follows by adding a nonnegative-cost stage, and the zero-control bound gives \(P_j\le Q/(1-a^2)\). Set

\[
N=R+b^2P,\qquad k=-\frac{S+abP}{N},\qquad d=a+bk.
\tag{M8}
\]

The limiting Riccati identity implies

\[
(1-d^2)P=Q+2Sk+Rk^2>0,
\]

so \(|d|<1\). Local contraction follows because the derivative of the Riccati map at \(P\) is \(d^2<1\), giving geometric convergence after a finite transient.

Only (M2) is needed to obtain

\[
\mathbb E[m_{t+1}^2+V_{t+1}\mid H_t]
=(am_t+bu_t)^2+a^2V_t+W.
\tag{M9}
\]

The information term cancels exactly. For deterministic controls, \(e_t=\mathbb Em_t\) satisfies \(e_{t+1}=ae_t+bu_t\), and (M9) gives

\[
\mathbb E(m_t^2+V_t)=e_t^2+\bar V.
\]

Consequently,

\[
J_n^{\mathrm{OL}}=nQ\bar V+P_n\mu^2.
\tag{M10}
\]

For an arbitrary policy, completing squares using (M9) gives the same finite-horizon advantage identity as in the Gaussian source. If \(N_t,k_t\) denote the coefficients with \(n-t\) stages remaining, \(B_t=N_tk_t^2\), \(\Gamma_n=0\), and \(\Gamma_t=B_t+a^2\Gamma_{t+1}\), then

\[
\begin{aligned}
J_n^{\mathrm{OL}}-J_n(\pi)
&=\sum_{t=0}^{n-1}\mathbb E\left[B_t\delta_t-N_t(u_t-k_tm_t)^2\right]\\
&=\sum_{t=0}^{n-1}\mathbb E\left[\Gamma_{t+1}F(V_t,u_t)-N_t(u_t-k_tm_t)^2\right].
\end{aligned} \tag{M11}
\]

where \(\delta_t=\bar V-V_t\) and \(\delta_{t+1}=a^2\delta_t+F(V_t,u_t)\). Every convex combination of these two reward representations is therefore exact. This identity is inherited from the source's calculation; its validity for (M1) follows from (M9), rather than from Gaussian filtering.

### A.3. Threshold theorem

Set

\[
A=1-a^2,\quad B=1-d^2,\quad C=1-ad,\quad
H=1+d^2-2ad,\quad \Gamma=\frac{Nk^2}{A},
\]

\[
q=\chi k^2,\qquad q_\star=\frac{AB^2}{4C^2}.
\tag{M12}
\]

**Theorem M1.** For every fixed instance satisfying (M1)–(M6), and every fixed \(\mu\),

\[
q\le q_\star\quad\Longrightarrow\quad
0\le J_n^{\mathrm{OL}}-J_n^\star=O(1),
\tag{M13}
\]

where the bound is uniform in the horizon and in all adapted policies. Conversely,

\[
q>q_\star\quad\Longrightarrow\quad
J_n^{\mathrm{OL}}-J_n^\star=\Theta(n).
\tag{M14}
\]

The latter conclusion is attained in order by an explicit history-adapted controller alternating finite probe/amplification blocks and CE actions. No density, symmetry, Gaussianity, irreducibility, invariant law, or finite fourth moment is assumed for the innovations.

#### A.3.1 All-policy converse when \(k\ne0\)

Write \(\beta=d-a=bk\), and define

\[
x=\frac{AB}{C^2+\beta^2}
=\frac{B}{B+2\beta^2/A}>0,
\qquad p=\Gamma x>0,
\qquad L_\star=\frac{2C}{H}.
\tag{M15}
\]

With stationary information reward \(r=\Gamma F-N(u-km)^2\), the conditional moment identity and (M3) give the exact quadratic upper bound

\[
r+p\,\mathbb E[m'^2-m^2\mid m,V,u]
\le -N(1+x)\left(km-\frac{u}{L_\star}\right)^2
+\frac{N(1+x)}{A}(q-q_\star)u^2.
\tag{M16}
\]

To verify it, replace \(F\) by \(\chi u^2\) in the left side; its coefficient is \(\Gamma+p>0\). Expand the resulting quadratic in \((km,u)\), and use \(AB=C^2-\beta^2\) and \(H=2C-B\). Thus for \(q\le q_\star\), \(r+p\mathbb E\Delta m^2\le0\), for every state and action.

The stationary Riccati identity and \(\delta'=a^2\delta+F\) also give

\[
g-Q\bar V
=-r-P\mathbb E\Delta m^2+(P+\Gamma)\mathbb E\Delta\delta.
\tag{M17}
\]

Summing the resulting lower bound over a prefix of length \(h\), starting from \((\mu,\bar V)\), yields

\[
\mathbb E\sum_{t=0}^{h-1}g_t
\ge hQ\bar V+(p-P)(\mathbb Em_h^2-\mu^2)
+(P+\Gamma)\mathbb E\delta_h.
\tag{M18}
\]

One must not discard the terminal mean term when \(p< P\). Instead, leave a fixed number \(K\) of stages, selected so that \(P_K\ge P-p\), which is possible because \(p>0\) and \(P_K\uparrow P\). The finite-horizon square completion from (M9) implies, for every continuation policy,

\[
\mathbb E\sum_{t=h}^{h+K-1}g_t
\ge P_K\mathbb E(m_h^2+V_h)
+W\sum_{j=0}^{K-1}P_j.
\tag{M19}
\]

For clarity, the exact one-step remainder behind (M19) is

\[
N_j(u-k_jm)^2+N_jk_j^2V\ge0;
\]

no latent full-state control problem is invoked. Combining (M18)–(M19) at \(h=n-K\), both the \(m_h^2\) and \(\delta_h\) coefficients are nonnegative: they are \(p-P+P_K\) and \(P+\Gamma-P_K\). Therefore

\[
J_n^{\mathrm{OL}}-J_n(\pi)
\le C_K+(P_n+p-P)\mu^2
\le C_K+p\mu^2,\qquad n\ge K,
\tag{M20}
\]

where the finite nonnegative constant is

\[
C_K=KQ\bar V-P_K\bar V-W\sum_{j=0}^{K-1}P_j
=\bar V\sum_{j=1}^K N_jk_j^2.
\tag{M21}
\]

The finitely many horizons shorter than \(K\) are bounded using \(0\le J_n(\pi)\) and (M10). This proves the uniform all-policy statement (M13).

#### A.3.2 The degenerate stationary gain \(k=0\)

Here \(q=0< q_\star\), \(\Gamma=0\), and \(r=-Nu^2\). Choose any

\[
0< p<\frac{N}{\chi+b^2/A}.
\tag{M22}
\]

Completing a scalar square and using (M3),

\[
r+p\mathbb E\Delta m^2
\le -pA\left(m-\frac{ab}{A}u\right)^2
+\left[p\left(\chi+\frac{b^2}{A}\right)-N\right]u^2\le0.
\]

Equations (M17)–(M21) apply with this \(p>0\) and \(\Gamma=0\). Thus the horizon-uniform conclusion also includes \(k=0\). There is no division by a vanishing gain.

#### A.3.3 Constructive supercritical side

For \(q>q_\star\), necessarily \(k\ne0\). Use

\[
\ell_\star=kL_\star,\qquad
D_\star=a+b\ell_\star,
\]

\[
1-D_\star^2=\frac{AB^2}{H^2}>0,
\qquad
\rho=D_\star^2+\chi\ell_\star^2
=1+(q-q_\star)L_\star^2>1.
\tag{M23}
\]

Start a block at \((0,\bar V)\), take \(u_0=\varepsilon>0\), then \(u_j=\ell_\star m_j\) for \(1\le j< L\). Coupling with the same finite sequence of innovations, (M4) gives

\[
\frac{m_1}{\varepsilon}\to X_1=b+\sqrt\chi\,\xi_1,
\]

\[
\frac{m_{j+1}}{\varepsilon}\to
X_{j+1}=D_\star X_j+\sqrt\chi\,|\ell_\star X_j|\,\xi_{j+1}.
\tag{M24}
\]

The absolute value is essential for non-symmetric innovation laws. Nevertheless, conditional centering and unit variance imply exactly

\[
\mathbb EX_j^2=(b^2+\chi)\rho^{j-1}.
\tag{M25}
\]

The pathwise majorant is

\[
\frac{|m_1|}{\varepsilon}\le |b|+\sqrt\chi|\xi_1|,
\qquad
\frac{|m_{j+1}|}{\varepsilon}
\le (|D_\star|+\sqrt\chi|\ell_\star||\xi_{j+1}|)
\frac{|m_j|}{\varepsilon}.
\tag{M26}
\]

For fixed finite \(L\), the squared majorant is integrable by independence and \(\mathbb E\xi^2<\infty\). This proves convergence of all second-moment reward expectations without a fourth-moment assumption.

There is an additional exact identity, valid for arbitrary \(F\) under (M1):

\[
N(\ell_\star-k)^2=\Gamma(1-D_\star^2),
\qquad
r(m,V,\ell_\star m)=\Gamma\,\mathbb E[m'^2-m^2\mid m,V].
\tag{M27}
\]

The expected reward of the complete block therefore telescopes to

\[
R_L(\varepsilon)=\Gamma\mathbb E m_L^2-(N+\Gamma b^2)\varepsilon^2,
\tag{M28}
\]

and (M25) gives the exact quadratic coefficient

\[
\lim_{\varepsilon\downarrow0}\frac{R_L(\varepsilon)}{\varepsilon^2}
=\Gamma(b^2+\chi)\rho^{L-1}-(N+\Gamma b^2).
\tag{M29}
\]

Because \(\rho>1\), first fix a finite \(L\) making this coefficient positive, then fix sufficiently small \(\varepsilon>0\). Joint continuity of the finite-block expectation in its initial state, finite-horizon coefficients, and mixing parameter follows by (M26) on compact initial-state sets; \(\sqrt F\) is continuous even when \(F\) itself is not differentiable. Thus the strictly positive expected block reward survives in a fixed neighborhood

\[
\mathcal M=\{m^2\le r_0,\ 0\le\bar V-V\le r_0\},
\]

for a convexly mixed reward of the two exact decompositions (M11), with mixing parameter \(\alpha\in(0,1)\), uniformly outside a fixed terminal layer.

Use the near-zero-triggered controller and disjoint-block count of Lemma A5: start a whole block when the state is in \(\mathcal M\) and enough stages remain; otherwise use finite-horizon CE. For CE stages outside \(\mathcal M\), either the variance deficit exceeds \(r_0\), or (M5) gives the uniform lower bound

\[
F(V,k_tm)\ge c_F\min\{k^2r_0/4,1\}>0
\]

once \(|k_t|\ge |k|/2\). Thus every block has a fixed positive conditional expected reward, and every uncovered interior stage has a fixed positive reward. Counting disjoint blocks yields

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)\ge c n-C,
\qquad c>0,
\tag{M30}
\]

with constants independent of \(n\). Positive definiteness makes every cost nonnegative, so (M10) supplies the matching \(O(n)\) upper bound. This proves (M14).

#### Why permanent use of the optimized gain is insufficient

Equation (M27) is also a warning about controller interpretation. Under permanent \(u=\ell_\star m\), (M3) and \(|D_\star|<1\) give a uniform second-moment bound. The total stationary information reward then telescopes to \(\Gamma(\mathbb Em_n^2-\mu^2)=O(1)\), even for \(q>q_\star\). Equation (M17) shows the actual open-loop advantage is also \(O(1)\). A single finite probing prelude does not change that conclusion. The amplification feedback creates a finite-block opportunity; switching to CE outside the small-state region converts that opportunity into positive average value. The theorem does not identify a closed-form optimal controller or optimal linear-rate constant.

### A.4. Explicit non-rational and non-Gaussian members

Let \(0<|a|<1\), \(\chi>0\), and take a continuous function \(\phi:[0,\infty)\to[0,1]\) satisfying

\[
\phi(z)\le\min\{z,1\},\qquad
\frac{\phi(z)}z\to1\ (z\downarrow0),\qquad
\phi(z)\ge c_\phi\min\{z,1\},\quad c_\phi>0.
\tag{M31}
\]

Then

\[
F(V,u)=a^2V\,\phi\!\left(\frac{\chi V u^2}{a^2\bar V^2}\right)
\tag{M32}
\]

satisfies all the hypotheses, with the explicit uniform constant

\[
c_F=a^2Wc_\phi\min\left\{\frac{\chi W}{a^2\bar V^2},1\right\}>0.
\tag{M33}
\]

For (M33), use \(\min\{tx,1\}\ge\min\{t,1\}\min\{x,1\}\) for \(t,x\ge0\). The upper bound and slope follow from

\[
F(V,u)\le\chi(V/\bar V)^2u^2\le\chi u^2,
\qquad
F(V,u)/u^2=\chi(V/\bar V)^2\phi(z)/z.
\]

Concrete choices are:

| Saturation | \(\phi(z)\) | Valid \(c_\phi\) |
|---|---|---|
| Rational | \(z/(1+z)\) | \(1/2\) |
| Exponential | \(1-e^{-z}\) | \(1-e^{-1}\) |
| Hard cap | \(\min\{z,1\}\) | \(1\) |

The last two functions are not the Gaussian rational variance update. Each can be paired with Gaussian, Rademacher, or asymmetric centered unit-variance innovations. For example, \(\xi=\sqrt2\) with probability \(1/3\), and \(\xi=-1/\sqrt2\) with probability \(2/3\), has the required first two moments and illustrates why the absolute value in (M24) must be retained. These are explicitly defined observed-state stochastic control problems. Establishing a latent-observation representation for them is a separate problem and is not part of this claim.

### A.5. Attribution and limitations

The Gaussian source already supplies its exact advantage decomposition, finite-block probing and near-zero triggering mechanism, and mixed-reward block count. Its Appendix G.4 already contains the scalar expression \(q_\star\) as an upper bound on a different sufficient threshold. The result combines the optimized-gain construction, the matching all-policy certificate and finite-tail closure, and their transfer to the precisely stated class (M1)–(M6). No novelty claim is made for a general assertion that higher moments or Gaussianity are often dispensable; the substantive claim is the same sharp all-policy boundary across this specified nonlinear class.

The proof assumes global domination by the same local slope, and uniform nondegenerate information gain away from zero controls. If either hypothesis is removed, the quadratic converse or block-counting lower bound can fail; the theorem does not cover arbitrary saturating dynamics or arbitrary action-dependent Bayesian observation models.

## Appendix B. An exact finite-amplitude rational certificate

Equation labels (R1) onward are local to this appendix. The gain and model definitions agree with the main text.

### B.1. Exact block identity

Use the main-text notation, writing \(h=\eta\) for the information slope in this appendix:

\[
\bar V=\frac{W}{1-a^2},\quad
h=\frac{a^2c^2\bar V^2}{Z},\quad
\Gamma=\frac{Nk^2}{1-a^2},\quad
F(V,u)=\frac{a^2c^2V^2u^2}{Z+c^2Vu^2}.
\]

The optimized feedback is \(\ell_\star=kL_\star\), with \(L_\star=2(1-ad)/(1+d^2-2ad)\), and \(D_\star=a+b\ell_\star\). The gain identities imply

\[
N(\ell_\star-k)^2=\Gamma(1-D_\star^2).
\tag{R1}
\]

Consequently, at every state, not merely in a local approximation,

\[
\Gamma F(V,\ell_\star m)-N(\ell_\star-k)^2m^2
=\Gamma\,\mathbb E[m'^2-m^2\mid m,V].
\tag{R2}
\]

Start at \((m_0,V_0)=(0,\bar V)\), choose \(u_0=\varepsilon>0\), and then \(u_j=\ell_\star m_j\) for \(1\le j< L\). Write \(v_j=\mathbb Em_j^2\). Since \(v_1=b^2\varepsilon^2+F(\bar V,\varepsilon)\), the expected stationary-coefficient information reward of all \(L\) stages is exactly

\[
\begin{aligned}
R_L(\varepsilon)
&=\Gamma F(\bar V,\varepsilon)-N\varepsilon^2+\Gamma(v_L-v_1)\\
&=\Gamma v_L-(N+\Gamma b^2)\varepsilon^2.
\end{aligned} \tag{R3}
\]

Thus a lower bound on the terminal second moment is sufficient to certify positive total net reward, including the probe cost and all feedback deviations.

### B.2. Uniform fourth-order control of the rational nonlinearity

Let \(\delta=\bar V-V\ge0\), and define

\[
e(V,u)=hu^2-F(V,u),\qquad c_s=\frac{c^2\bar V}{Z}.
\]

For every \(V\in[W,\bar V]\) and \(u\in\mathbb R\),

\[
0\le e(V,u)
\le \frac{2h}{\bar V}\delta u^2+h c_su^4.
\tag{R4}
\]

Indeed, for \(u\ne0\), put \(r=V/\bar V\) and \(z=c^2Vu^2/Z\). Then

\[
\frac{e(V,u)}{hu^2}=1-\frac{r^2}{1+z}
\le (1-r^2)+z
\le \frac{2\delta}{\bar V}+c_su^2.
\]

At \(u=0\) the same inequality is immediate. This is a global bound, not a Taylor expansion restricted to a deterministic small-state event.

Set

\[
\rho=D_\star^2+h\ell_\star^2,
\quad
\tau_4=b^4+6b^2h+3h^2,
\quad
\kappa_4=D_\star^4+6D_\star^2h\ell_\star^2+3h^2\ell_\star^4.
\tag{R5}
\]

Conditional Gaussian fourth moments and \(F(V,u)\le hu^2\) imply

\[
\mathbb E m_1^4\le\tau_4\varepsilon^4,
\qquad
\mathbb E m_{j+1}^4\le\kappa_4\mathbb E m_j^4\quad(j\ge1).
\tag{R6}
\]

Define deterministic coefficients

\[
U_0=1,\qquad
U_j=\ell_\star^4\tau_4\kappa_4^{j-1}\quad(j\ge1).
\tag{R7}
\]

Then \(\mathbb E u_j^4\le U_j\varepsilon^4\). The exact deficit recurrence and the upper bound on \(F\) give, pathwise,

\[
\delta_j\le h\sum_{i=0}^{j-1}a^{2(j-1-i)}u_i^2.
\]

Use \(u_i^2u_j^2\le(u_i^4+u_j^4)/2\) and (R4) to obtain

\[
0\le\mathbb E e(V_j,u_j)\le E_j\varepsilon^4,
\]

\[
E_j=\frac{h^2}{\bar V}\sum_{i=0}^{j-1}a^{2(j-1-i)}(U_i+U_j)
+hc_sU_j.
\tag{R8}
\]

The sum is empty for \(j=0\). Every coefficient is finite for every fixed finite block, and all bounds integrate over the full Gaussian sample space.

Let \(\epsilon_j=\mathbb E e(V_j,u_j)\). The second moments obey the exact scalar recurrences

\[
v_1=(b^2+h)\varepsilon^2-\epsilon_0,
\qquad
v_{j+1}=\rho v_j-\epsilon_j\quad(j\ge1).
\tag{R9}
\]

Define \(W_1=E_0\), and \(W_{j+1}=\rho W_j+E_j\) for \(j\ge1\). Induction in (R9) gives

\[
v_j\ge(b^2+h)\rho^{j-1}\varepsilon^2-W_j\varepsilon^4.
\tag{R10}
\]

Combining this with the exact block identity (R3) proves the nonasymptotic certificate

\[
\begin{gathered}
\boxed{R_L(\varepsilon)\ge C_L\varepsilon^2-K_L\varepsilon^4},\\
C_L=\Gamma(b^2+h)\rho^{L-1}-(N+\Gamma b^2),\qquad
K_L=\Gamma W_L.
\end{gathered} \tag{R11}
\]

When \(q>q_\star\), \(\rho>1\), so a finite \(L\) makes \(C_L>0\). Every positive \(\varepsilon\) satisfying \(\varepsilon^2< C_L/K_L\) then produces strictly positive expected reward. The stronger condition \(\varepsilon^2\le C_L/(2K_L)\) guarantees reward at least \(C_L\varepsilon^2/2\).

The equivalent expression implemented in the checker is

\[
K_L=\zeta\sum_{j=1}^{L-1}W_j+\Gamma\sum_{j=0}^{L-1}E_j,
\qquad \zeta=\Gamma(\rho-1),
\]

which equals \(\Gamma W_L\) by telescoping the defining recurrence. This equality is also checked exactly.

### B.3. A completely specified rational instance

Choose

\[
a=\tfrac12,\quad b=c=1,\quad W=\tfrac34,\quad Z=\tfrac14,
\quad Q=\tfrac7{20},\quad R=1,\quad S=\tfrac12.
\tag{R12}
\]

The cost is strictly positive definite because \(Q-S^2/R=1/10>0\). The stabilizing Riccati coefficients and information parameters are

\[
\bar V=1,\quad P=\tfrac1{10},\quad N=\tfrac{11}{10},\quad
k=-\tfrac12,\quad d=0,\quad
\Gamma=\tfrac{11}{30},\quad h=1,
\]

\[
q_\star=\tfrac3{16}< q=\tfrac14< q_2=\tfrac38.
\tag{R13}
\]

Here \(q_2\) is the source's sufficient threshold for one probe followed by CE. Thus this is strictly inside the region newly covered by the optimized feedback result.

The new block gain and moment factors are

\[
\ell_\star=-1,\quad D_\star=-\tfrac12,\quad
\rho=\tfrac54,\quad\zeta=\tfrac{11}{120},\quad
\tau_4=10,\quad\kappa_4=\tfrac{73}{16}.
\tag{R14}
\]

Take exactly five stages, \(L=5\). The rational constants from (R7)–(R8) are:

| Stage \(j\) | \(U_j\) | \(E_j\) |
|---:|---:|---:|
| 0 | \(1\) | \(4\) |
| 1 | \(10\) | \(51\) |
| 2 | \(365/8\) | \(7993/32\) |
| 3 | \(26645/128\) | \(2363513/2048\) |
| 4 | \(1945085/2048\) | \(692137473/131072\) |

They give

\[
W_5=\frac{946709713}{131072},\qquad
C_5=\frac{1243}{3840},\qquad
K_5=\frac{10413806843}{3932160}.
\tag{R15}
\]

Choose the explicit finite probe amplitude

\[
\varepsilon=\frac1{200}.
\tag{R16}
\]

It satisfies \(\varepsilon^2< C_5/(2K_5)\). In particular, the complete five-stage block has the rigorous expected reward lower bound

\[
R_5(1/200)
\ge \frac{40499473157}{6291456000000000}
>6.43\times10^{-6}>0.
\tag{R17}
\]

The displayed decimal is only a human-readable scale; the strictly positive rational number is the certificate.

### B.4. An explicit positive mixed reward

The repeated-block proof uses a convex combination of the variance-deficit and information-gain reward identities. At stationary coefficients this mixed reward is

\[
r_\alpha=\alpha\Gamma F+(1-\alpha)Nk^2\delta-N(u-km)^2,
\qquad 0<\alpha<1.
\tag{R18}
\]

Since the new variance term is nonnegative, the mixed block reward is at least \(R_L-(1-\alpha)\mathbb E\sum_j\Gamma F_j\). From (R9), \(v_j\le(b^2+h)\rho^{j-1}\varepsilon^2\), and consequently

\[
\mathbb E\sum_{j=0}^{L-1}\Gamma F_j
\le\Gamma h\left[1+\ell_\star^2(b^2+h)\sum_{j=0}^{L-2}\rho^j\right]\varepsilon^2.
\tag{R19}
\]

For (R12)–(R16), the bracketed coefficient including \(\Gamma h\) is exactly \(4411/960\). Choose

\[
\alpha=\frac{99}{100}.
\]

Then the mixed five-stage block, still including every probe and feedback cost, has the explicit bound

\[
\mathbb E\sum_{j=0}^4 r_{\alpha,j}
\ge \frac{33272490757}{6291456000000000}
>5.28\times10^{-6}>0.
\tag{R20}
\]

This strictly positive margin is at \((m,V)=(0,1)\) and stationary coefficients. The continuity argument in the threshold theorem transfers it to a fixed initial-state neighborhood and a sufficiently long but fixed distance from the true zero-terminal-cost horizon. No claim is made that (R20) alone specifies the full policy's best long-run rate or its exact trigger radius.

### B.5. Direct comparison with the source's CE-after-probe block

In the same instance, use the same small initial probe but follow it with CE gain \(k=-1/2\). Its local second-moment multiplier is \(d^2+q=1/4\). The supremum over all finite block lengths of its small-probe quadratic reward coefficient is

\[
\Gamma h-N+
\frac{\Gamma h k^2(b^2+h)}{1-(d^2+q)}
=-\frac{22}{45}<0.
\tag{R21}
\]

Thus every fixed-length CE-after-probe block has a negative second-order coefficient here, whereas the five-stage optimized-gain block has the explicit positive finite-amplitude reward (R17). This comparison concerns the local probe calculation of that particular CE-after-probe construction. It does not claim that every possible finite-amplitude CE hybrid must fail, nor does it exchange the small-amplitude limit with a growing block length.

### B.6. Reproducibility and proof scope

All displayed arithmetic is rational. Equations (R1)--(R11) prove the error bound on the full Gaussian sample space; equations (R12)--(R21) specify its finite specialization. They can be reproduced using exact fractions. No Monte Carlo estimate establishes positivity, and no empirical threshold search is used. The Gaussian fourth-moment formula is used only for this explicit finite-amplitude error certificate. The general threshold theorem requires only centered unit-variance independent innovations and the stated bounds on the information function.

## Appendix C. Information phases and near-critical limits of certainty-equivalent control under bilinear observations

This appendix studies the original certainty-equivalent policy. Its numbered mathematical results and equations retain the labels 1–19 and (1)–(83); references to these labels within this appendix are local. The main text separately studies the growth threshold for the advantage of optimal causal policies, without identifying an exact optimal policy.

### Appendix C overview

We study the scalar linear–quadratic Gaussian control problem with action-dependent bilinear observations analyzed in [MZ26], whose underlying observation model and filtering framework already appear in [SCJ25]. The policy is the original certainty-equivalent controller with the Riccati gains for each finite horizon and zero terminal cost. Its expected cumulative advantage over optimal open-loop control has an exact three-phase classification. If the initial conditional mean is nonzero, the sign of the boundary logarithmic multiplier determines whether the advantage remains bounded, grows as the square root of the horizon, or grows linearly. The zero-logarithmic boundary is a unique scalar curve. The proof retains the coupled conditional mean and variance, includes a vanishing deterministic closed-loop multiplier, and handles the actual horizon-dependent gains. The negative phase uses a classical Gaussian moment geometry with a self-contained elementary proof. The critical argument uses a bounded variance corrector and a finite-array martingale occupation lemma. A zero limiting feedback gain is distinguished from zero finite-horizon information. We further prove an all-prefix regulator approximation with logarithmic error in L2 and a joint reflected-Brownian limit when observation strength approaches criticality at the inverse-square-root horizon scale. The cumulative conditional log-drift deficit has an explicit expectation limit; the control cost has a two-sided comparison with that function. Numerical experiments illustrate these statements but do not establish them.

### C.1. Problem, attribution and main result

The scalar formulation, policy definitions, Riccati equations and exact performance identities in this appendix follow [MZ26]. The underlying bilinear observation model, action timing and conditional Gaussian filter were already given in [SCJ25, Section 2 and Lemma 1], as acknowledged in [MZ26, Section 3.2]. Their Appendix F already uses logarithmic drift and expected occupation. Gaussian absolute-moment and logarithmic noncentral chi-square formulas are classical [W14, P15]. The Gaussian single-minimum property below can also be recovered from Kummer zero counts [DLMF, §13.9]; we provide its elementary proof because the uniform moment bound is needed explicitly. None of these ingredients is claimed as a new general theory.

The contribution studied here is the complete expected-cost classification, including the critical order, for the original finite-horizon CE problem. This fills the interval between the sufficient bounded and linear regions in [MZ26]. General stochastic-persistence results [HNC21] and critical extinction results [NS20] explain why a boundary growth rate is relevant, but do not directly supply this finite-horizon expected cumulative-cost theorem. Internal-state drift corrections are established tools, including the finite-state setting of [LW17]; semimartingale methods for non-Markov and nonhomogeneous systems are developed in [MPW17]. The variance state cannot be discarded when applying a one-dimensional recurrence theorem such as those surveyed in [DKW23]. Section C.6 proves the specific occupation estimate used here. The absence of a one-dimensional Markov assumption is a feature of that statement, not a claim to have invented semimartingale methods or correctors.

### C.1.1 Model and timing

For integer times, let

\[
x_{t+1}=a x_t+b u_t+w_t,\qquad y_t=c u_t x_t+z_t.                 \tag{1}
\]

Assume \(|a|<1\), independent centered Gaussian noises of variances \(W>0\) and \(Z>0\), and an independent initial state

\[
x_0\sim N(\mu,\bar V),\qquad \bar V=\frac{W}{1-a^2}.
\]

At time \(t\), the action is chosen from the history \(H_t\) of past actions and observations, before \(y_t\) is observed. The expected cost for horizon \(T\ge0\) is

\[
J_T(u)=\mathbb E\sum_{t=0}^{T}(Qx_t^2+Ru_t^2+2Su_tx_t),
\qquad R>0,\quad Q-S^2/R>0,                                    \tag{2}
\]

with zero terminal cost at \(T+1\). All parameters and the real number \(\mu\) are fixed as \(T\) varies. Constants in asymptotic notation may depend on these fixed data. Open-loop control means the optimal deterministic action sequence; allowing independent randomization cannot improve a positive quadratic objective.

For each horizon, define

\[
P_{T+1}=0,\quad N_t=R+b^2P_{t+1},\quad
k_t=-\frac{abP_{t+1}+S}{N_t},\quad
P_t=Q+a^2P_{t+1}-N_tk_t^2.                                    \tag{3}
\]

We suppress the second index \(T\) on these deterministic quantities. The CE policy is \(u_t=k_tm_t\), where \(m_t=\mathbb E[x_t\mid H_t]\). Write \(V_t=\operatorname{Var}(x_t\mid H_t)\). The control Riccati coefficient \(P_t\) and filter variance \(V_t\) are different objects.

Let \(P\) be the positive Riccati limit established in Section C.2, and set

\[
N=R+b^2P,\qquad k=-\frac{abP+S}{N},\qquad d=a+bk,\qquad
q=\frac{a^2c^2k^2\bar V^2}{Z}.                                 \tag{4}
\]

In particular \(|d|<1\). For a standard Gaussian \(G\), define

\[
\Lambda(d,q)=\mathbb E\log|d+\sqrt q\,G|\quad(q>0),
\qquad \Lambda(d,0)=\log|d|,                                  \tag{5}
\]

using \(\log0=-\infty\). Finally let

\[
\Delta_T=J_T(\mathrm{OL})-J_T(\mathrm{CE}).                     \tag{6}
\]

### Theorem 1. Complete finite-horizon phase law

Under (1)–(4), \(\Delta_T\ge0\). If \(\mu=0\), then \(\Delta_T=0\) for every \(T\). If \(\mu\ne0\), the following classification holds for the actual horizon-dependent gains in (3):

\[
\begin{array}{c|c}
\Lambda(d,q)<0 & \sup_{T\ge0}\Delta_T<\infty\\
\Lambda(d,q)=0 & \Delta_T=\Theta(\sqrt T)\\
\Lambda(d,q)>0 & \Delta_T=\Theta(T).
\end{array}                                                     \tag{7}
\]

Thus, for \(\mu\ne0\), bounded cumulative advantage is equivalent to a strictly negative exponent, and linear cumulative advantage is equivalent to a strictly positive exponent. The middle case necessarily has \(q>0\). The statement includes \(d=0\); it does not require the deterministic closed-loop multiplier to be nonzero.

### Theorem 2. The unique critical curve

For every \(|d|<1\), there is exactly one \(q_c(d)>0\) with \(\Lambda(d,q_c(d))=0\). The exponent is negative below this value and positive above it. Moreover,

\[
1-d^2< q_c(d)\le 2e^{\gamma_E}-d^2,\qquad
q_c(0)=2e^{\gamma_E},                                         \tag{8}
\]

where the upper inequality is strict when \(d\ne0\). The critical zero is simple as a function of \(\sqrt q\), with strictly positive derivative. Here \(\gamma_E\) is Euler's constant.

The sufficient thresholds in [MZ26] are the two outer quantities in (8), with an additional nonzero-multiplier condition for its linear-region theorem. Equations (7)–(8) classify the intervening region and its boundary. Theorem 1 proves growth orders, without identifying a limiting critical cost prefactor. Section C.9 separately establishes a path limit and an exact asymptotic expectation for the conditional logarithmic deficit. The results of this appendix concern the specified CE policy. The main text separately determines the growth threshold for optimal advantage over all causal policies; it does not identify an exact optimal policy.

### C.2. Exact filtering, cost identities and Riccati control

### Proposition 3. The belief recursion and exact advantage

Under CE, independent standard Gaussian innovations may be chosen so that

\[
\begin{split}
m_{t+1}&=m_t(d_t+s_tG_{t+1}),\\
d_t&=a+bk_t,\\
s_t^2&=\frac{a^2c^2k_t^2V_t^2}{Z+c^2k_t^2V_tm_t^2},\\
V_{t+1}&=a^2V_t+W-F_t,\\
F_t=F(V_t,k_tm_t)&=\frac{a^2c^2V_t^2k_t^2m_t^2}{Z+c^2V_tk_t^2m_t^2}.
\end{split}                                                     \tag{9}
\]

The nonnegative square root is used for \(s_t\); the sign of a Gaussian coefficient is absorbed into its innovation. One has

\[
W\le V_t\le\bar V,\qquad 0\le F_t\le a^2\bar V.                \tag{10}
\]

Set \(B_t=N_tk_t^2\), \(\Gamma_{T+1}=0\), and \(\Gamma_t=B_t+a^2\Gamma_{t+1}\). With \(\delta_t=\bar V-V_t\),

\[
\delta_{t+1}=a^2\delta_t+F_t,\qquad\delta_0=0,
\qquad
\Delta_T=\sum_{t=0}^{T}B_t\mathbb E\delta_t
        =\sum_{t=0}^{T}\Gamma_{t+1}\mathbb EF_t.                 \tag{11}
\]

**Proof.** Conditional on \(H_t\), the coefficient \(cu_t\) is known and the observation is linear Gaussian. The posterior variance of \(x_t\) is \(V_t Z/(Z+c^2u_t^2V_t)\). Prediction through (1) gives the variance in (9); the normalized innovation gives its mean update. Starting from \(V_0=\bar V\), the map sends \([W,\bar V]\) into itself, proving (10).

Completion of squares with (3) gives, for every admissible policy with finite cost,

\[
J_T(u)=P_0\mathbb Ex_0^2+\sum_{t=0}^{T}P_{t+1}W
       +\sum_{t=0}^{T}N_t\mathbb E(u_t-k_tx_t)^2.               \tag{12}
\]

For CE the last term is \(\sum B_t\mathbb EV_t\). For a deterministic control sequence the unconditional variance of \(x_t\) is always \(\bar V\). Its mean is an ordinary deterministic LQ system, whose optimum uses the same gains (3). Its last term in (12) is therefore \(\sum B_t\bar V\). Subtraction proves the first expression for \(\Delta_T\). The recursion for \(\delta_t\) follows from (9), and summation against \(\Gamma_{t+1}\) proves the second expression. Both boundary terms vanish because \(\delta_0=0\) and \(\Gamma_{T+1}=0\). These identities are also proved in [MZ26]. \(\square\)

### Proposition 4. Uniform Riccati estimates

There are \(C<\infty\) and \(0<\rho<1\), depending only on the fixed model, such that

\[
|k_t-k|+|d_t-d|+|N_t-N|+|B_t-Nk^2|
\le C\rho^{T-t}.                                               \tag{13}
\]

All \(B_t,\Gamma_t\) are uniformly bounded. If \(k\ne0\), then \(B_t\) is bounded below by a positive constant outside a fixed terminal layer. Also

\[
\sup_{T\ge0}\sup_{0\le t\le T+1}\mathbb Em_t^2<\infty.        \tag{14}
\]

If \(d=0\) and \(q>0\), then \(b\ne0\) and

\[
k_t=k=-a/b,\qquad d_t=0                                       \tag{15}
\]

for every time and horizon.

**Proof.** Put \(D=aR-bS\), \(Q_0=Q-S^2/R>0\), and

\[
f(p)=Q+a^2p-\frac{(abp+S)^2}{R+b^2p}
     =Q_0+\frac{D^2p}{R(R+b^2p)}.                              \tag{16}
\]

For \(p_0=0,p_{j+1}=f(p_j)\), monotonicity and \(f(p)\le Q+a^2p\) give an increasing sequence bounded by \(Q/(1-a^2)\). It converges to \(P>0\). Its stationary square-completion identity is

\[
P(1-d^2)=Q+2Sk+Rk^2=Q_0+R(k+S/R)^2>0.                         \tag{17}
\]

Hence \(|d|<1\). The exact difference identity

\[
P-p_{j+1}=\frac{D^2}{(R+b^2P)(R+b^2p_j)}(P-p_j)               \tag{18}
\]

has a multiplier converging to \(d^2<1\). This proves geometric convergence, with a constant covering the finite initial segment. When \(D=0\), \(p_j=Q_0\) for every \(j\ge1\), so the same conclusion holds. Since \(P_{t+1}=p_{T-t}\), and the gain functions have denominators bounded below by \(R\), (13) follows. Boundedness and the lower bound for \(B_t\) follow immediately, and \(\Gamma_t\le\sup B_t/(1-a^2)\).

Choose a fixed terminal length \(L\) so that \(|d_t|\le\bar d<1\) for \(t\le T-L\). Equation (9) gives

\[
\mathbb E(m_{t+1}^2\mid H_t)=d_t^2m_t^2+F_t
\le d_t^2m_t^2+a^2\bar V.                                    \tag{19}
\]

Geometric iteration controls the bulk, and finitely many remaining updates with uniformly bounded \(d_t\) control the terminal layer. This includes the endpoint \(T+1\) in (14).

Finally \(d=D/(R+b^2P)\) and \(d_t=D/(R+b^2P_{t+1})\). If \(d=0,q>0\), then \(a\ne0\), so \(D=0\) forces \(b\ne0\) and \(S=aR/b\). Substitution in (3) proves (15). \(\square\)

### Proposition 5. Bounded-reward comparison on a bulk interval

Suppose \(q>0\), and choose a fixed terminal length \(L\). For horizons \(T\ge L\), suppose that for \(0\le t< n:=T-L+1\), the actual gains lie in a compact interval separated from zero and \(B_t\ge B_*>0\). The finitely many horizons \(T< L\) are covered separately by uniform boundedness. Define

\[
r_t=\delta_t+\min(m_t^2,1),\qquad
\mathcal R_n=\sum_{t< n}\mathbb Er_t.
\]

There are positive \(c,C\), independent of \(T\), such that

\[
c\mathcal R_n-C\le\Delta_T\le C\mathcal R_n+C.                 \tag{20}
\]

**Proof.** On the stated compact parameter set, direct inspection of (9) gives
\(c_F\min(m_t^2,1)\le F_t\le C_F\min(m_t^2,1)\), with \(c_F>0\). Write \(D_n=\sum_{t< n}\mathbb E\delta_t\). Summing (11) exactly gives

\[
\sum_{t< n}\mathbb EF_t=(1-a^2)D_n+\mathbb E\delta_n.            \tag{21}
\]

Consequently
\(D_n\le\mathcal R_n\le[1+(1-a^2)/c_F]D_n+\bar V/c_F\).
The first expression in (11), its nonnegative summands, the lower bound \(B_*\), and the uniformly bounded terminal contribution prove (20). Thus the one-step delay between observation and reduced prediction variance has been retained. \(\square\)

### C.3. Gaussian moment geometry and the critical curve

For \(0<\alpha<1\), let

\[
w_\alpha(x)=\mathbb E|G+x|^\alpha,\qquad
w_0(x)=\mathbb E\log|G+x|.
\]

Here the subscript zero denotes the logarithmic function, not the power function evaluated at exponent zero.

### Lemma 6. Gaussian smoothing and one curvature change

These even functions are smooth, and

\[
w_\alpha''+xw_\alpha'=\alpha w_\alpha,\qquad
w_0''+xw_0'=1,\qquad
w_0'(x)=e^{-x^2/2}\int_0^x e^{u^2/2}\,du.                     \tag{22}
\]

For either function, its first derivative is positive on \((0,\infty)\) and tends to zero at infinity. Its second derivative has exactly one positive zero, crossing from positive to negative.

**Proof.** Differentiate the Gaussian convolution kernel. On a compact set of shifts, its derivatives have a polynomial Gaussian envelope away from the origin; \(|x|^\alpha\) and \(|\log|x||\) are locally integrable at zero. Dominated differentiation is therefore valid to every finite order. Integration by parts on the two half-lines uses
\((x\phi(x-t))'=[1-x(x-t)]\phi(x-t)\). The vanishing boundary terms are respectively \(x|x|^\alpha\) and \(x\log|x|\). This proves the differential equations in (22). Evenness and solution of the first-order equation for \(w_0'\) give its displayed integral.

For the power function, another justified integration by parts gives

\[
w_\alpha'(t)=\alpha\int_0^\infty x^{\alpha-1}
             [\phi(x-t)-\phi(x+t)]\,dx>0\quad(t>0).            \tag{23}
\]

To prove convergence to zero, bound its absolute value by
\(\alpha\int_{\mathbb R}|x|^{\alpha-1}\phi(x-t)dx\).
On \(|x|\le t/2\) this is at most \(2(t/2)^\alpha\phi(t/2)\); outside it is at most \(\alpha(t/2)^{\alpha-1}\). Both vanish. For the logarithmic function, the integral in (22) gives
\(0< w_0'(t)\le 2/t\) for \(t>0\), since \(t^2-u^2\ge t(t-u)\) on \([0,t]\).

At zero the two second derivatives are positive. Differentiating their equations yields

\[
w_\alpha'''=(\alpha-1)w_\alpha'-xw_\alpha'',\qquad
w_0'''=-w_0'-xw_0''.                                         \tag{24}
\]

Thus every positive zero of either second derivative is a strict positive-to-negative crossing. There can be at most one. There must be one, because an everywhere positive second derivative would make the positive first derivative increase, contradicting its limit zero. This proves the claim. \(\square\)

### Lemma 7. Endpoint maximum for fractional moments

For every \(d\in\mathbb R\), \(s_*\ge0\), and \(0<\alpha<1\),

\[
\sup_{0\le s\le s_*}\mathbb E|d+sG|^\alpha
=\max\{|d|^\alpha,\mathbb E|d+s_*G|^\alpha\}.                 \tag{25}
\]

For \(d\ne0\), the function of \(s>0\) has exactly one strict minimum. For \(d=0\), it is increasing.

**Proof.** By symmetry take \(d\ge0\). At \(s>0\), write the moment as \(s^\alpha w_\alpha(d/s)\). Its derivative is
\(s^{\alpha-1}w_\alpha''(d/s)\) by (22). Lemma 6 gives the asserted minimum and hence the endpoint maximum. Continuity at zero follows from
\(\big||x|^\alpha-|y|^\alpha\big|\le|x-y|^\alpha\).
For \(d=0\), the expression is \(s^\alpha\mathbb E|G|^\alpha\). \(\square\)

### Proof of Theorem 2

Write \(\ell(d,s)=\mathbb E\log|d+sG|\) for \(s>0\). Then

\[
\ell(d,s)=\log s+w_0(|d|/s),\qquad
\partial_s\ell(d,s)=s^{-1}w_0''(|d|/s).                        \tag{26}
\]

For \(d\ne0\), Lemma 6 gives exactly one minimum. Its left limit is \(\log|d|<0\). To justify that limit despite the logarithmic singularity, put \(t=|d|/s\) and split \(\mathbb E\log|1+G/t|\) into \(|G|\le t/2\), the region \(|t+G|\le1\), and the remainder. The first contribution is bounded by \(2\mathbb E|G|/t\). For the second, the density is at most \(\phi(t-1)\) and the integral of \(|\log|x||+\log t\) on \([-1,1]\) is \(2+2\log t\). On the remainder a bound \(2\log t+|G|/t\) has a vanishing Gaussian-tail expectation. Thus the left limit is valid. The right limit in (26) is positive infinity. There is exactly one zero, on the increasing branch, and its derivative is positive.

For \(d=0\), the standard normal moment formula
\(\mathbb E|G|^\alpha=2^{\alpha/2}\Gamma((1+\alpha)/2)/\sqrt\pi\)
gives \(w_0(0)=-(\gamma_E+\log2)/2\), so \(q_c(0)=2e^{\gamma_E}\).

Strict Jensen applied to the nonconstant squared Gaussian yields
\(\Lambda(d,q)<\tfrac12\log(d^2+q)\) for \(q>0\). At \(q=1-d^2\), this proves the strict lower bound in (8).

For completeness, the classical noncentral chi-square Poisson mixture [P15], also used in [MZ26], gives

\[
2\Lambda(d,q)=\log(2q)+\mathbb E\psi(J+1/2),\qquad
J\sim\operatorname{Pois}(\lambda),\quad\lambda=d^2/(2q),       \tag{27}
\]

where \(\psi\) is the logarithmic derivative of the gamma function. The mixture follows by expanding the noncentral Gaussian density into the standard chi-square mixture, and the central logarithmic moment is obtained by differentiating its gamma integral. The Poisson series and its derivative converge absolutely on compact \(\lambda\)-intervals, since \(\psi(j+1/2)=O(1+\log(j+1))\). Differentiating the series and using the gamma recurrence gives

\[
\frac{d}{d\lambda}\mathbb E\psi(J+1/2)
=\mathbb E\frac1{J+1/2}\ge\frac1{\lambda+1/2},                 \tag{28}
\]

strictly for \(\lambda>0\). Integrating from zero, using \(\psi(1/2)=-\gamma_E-2\log2\), gives
\(\Lambda(d,q)\ge\tfrac12\log[(d^2+q)/(2e^{\gamma_E})]\), strictly if \(d\ne0\). Evaluate this at the upper endpoint in (8), and use uniqueness of the zero. \(\square\)

### C.4. The negative phase: summable expected information

### Proposition 8. Uniform summability below the boundary

If \(\Lambda(d,q)<0\), then

\[
\sup_T\sum_{t=0}^{T}\mathbb EF_t<\infty,\qquad
\sup_T\sum_{t=0}^{T}\mathbb E\delta_t<\infty.                  \tag{29}
\]

In particular, \(\sup_T\Delta_T<\infty\).

**Proof.** First choose \(0<\alpha<1\) such that

\[
\max\{|d|^\alpha,\mathbb E|d+\sqrt qG|^\alpha\}<1.             \tag{30}
\]

For \(q>0\), this follows by differentiating the moment at exponent zero: its derivative is \(\Lambda(d,q)<0\). A bounded Gaussian density makes \(|\log|X||\) integrable near zero; on \(|X|>1\), \(|X|^{\alpha_0}\log|X|\) dominates the difference quotient. This justifies the differentiation. The deterministic cases \(q=0\), including \(d=0\), satisfy (30) directly.

The power moment is continuous jointly in its mean and nonnegative scale, since its change is bounded by
\(|d-d'|^\alpha+|s-s'|^\alpha\mathbb E|G|^\alpha\).
By (13), choose fixed \(L\) and \(\rho_*<1\) such that the two endpoint moments with
\(d_t\) and \(s_*^{(t)}=|ack_t|\bar V/\sqrt Z\)
are at most \(\rho_*\) when \(t\le T-L\). Every actual \(s_t\) is between zero and \(s_*^{(t)}\). Lemma 7 therefore gives, without replacing the variance state,

\[
\mathbb E[|m_{t+1}|^\alpha\mid H_t]\le\rho_*|m_t|^\alpha
\quad(t\le T-L).                                              \tag{31}
\]

Uniformly in all gains, (9) implies
\(F_t\le C\min(m_t^2,1)\le C|m_t|^\alpha\).
Geometric summation of (31) bounds the expected sum of \(F_t\) on the bulk. The remaining at most \(L\) terms are bounded by (10). This proves the first part of (29). The exact recursion (11), or a finite geometric sum, gives
\(\sum_{t=0}^{T}\delta_t\le(1-a^2)^{-1}\sum_{t=0}^{T}F_t\).
Bounded \(B_t\) and (11) conclude the proof. The argument also applies if a degenerate trajectory reaches \(m_t=0\). \(\square\)

### C.5. The positive phase: linear occupation away from the boundary

### Proposition 9. Positive exponent implies linear advantage

If \(\mu\ne0\) and \(\Lambda(d,q)>0\), then \(\Delta_T=\Theta(T)\), including \(d=0\).

**Proof.** The hypotheses imply \(q>0\), hence \(ack\ne0\). Fix a compact interval of gains \(K\) containing \(k\), separated from zero. Define the bounded-above potential

\[
L(m)=\log\frac{m^2}{1+m^2}\le0\quad(m\ne0).                   \tag{32}
\]

For gain \(\theta\in K\), let \(m'=m(d_\theta+s_\theta G)\) be the transition (9). There is a uniform bound

\[
\mathbb E|L(m')-L(m)|\le C.                                  \tag{33}
\]

To verify it, if \(|m|\le1\), the multiplier variance is bounded above and bounded away from zero, while its mean is bounded. Use
\(L(mM)-L(m)=\log M^2+\log(1+m^2)-\log(1+m^2M^2)\).
The logarithmic singularity is controlled by the bounded multiplier density and \(\int_{-1}^{1}|\log x^2|dx=4\); the other terms are bounded by second moments. If \(|m|\ge1\), the next mean is Gaussian with variance bounded above and bounded away from zero, although its mean need not be bounded. Its density has a uniform upper bound. Since

\[
\int_{\mathbb R}|L(x)|dx=2\pi,                               \tag{34}
\]

\(\mathbb E|L(m')|\) is uniformly bounded and \(|L(m)|\le\log2\). Identity (34) follows from Tonelli applied to \(\log(1+x^{-2})=\int_0^1(x^2+u)^{-1}du\).

The conditional drift of \(L\) tends to \(2\Lambda(d,q)>0\) as \((m,V,\theta)\to(0,\bar V,k)\). Indeed the multiplier logarithmic moment is continuous on compact sets with positive variance, and the remaining logarithms in the displayed increment are \(O(m^2)\). Thus there are \(\varepsilon,\eta>0\) and a smaller \(K\) such that the drift is at least \(\varepsilon\) on
\(0< m^2\le\eta,\ \delta\le\eta\), and at least \(-C\) everywhere.

Choose a fixed terminal length so the actual bulk gains belong to \(K\), and write its length as \(n\). Nondegenerate innovations and \(\mu\ne0\) ensure \(m_t\ne0\) almost surely for \(t\le n\). Integrability in (33) permits telescoping. If \(O_n\) is the expected number of bulk times with either \(m_t^2>\eta\) or \(\delta_t>\eta\), then

\[
0-L(\mu)\ge\mathbb EL(m_n)-L(\mu)
\ge\varepsilon n-(\varepsilon+C)O_n.                          \tag{35}
\]

Hence \(O_n\ge c n-C\). At each such time the bounded reward \(r_t\) in Proposition 5 is bounded below by a positive constant. Equation (20) gives \(\Delta_T\ge cT-C\); (10)–(11) give the linear upper bound. This proof uses the finite-horizon path directly. The bounded potential avoids the failure of a global raw logarithmic-multiplier lower bound when \(d=0\). \(\square\)

### C.6. A finite-array critical occupation lemma

The next lemma is independent of Gaussianity, of the Riccati recursion, and of any one-dimensional Markov assumption. It is the analytic estimate used for the critical case.

### Lemma 10. Square-root cumulative reward with a bounded corrector

For each integer \(n\), let \((X_t,V_t)_{0\le t\le n}\) be adapted to a filtration \((\mathcal F_t)\), with fixed \(X_0\), and let \(R_t=e^{X_t}>0\). Let \(\ell_t\) be \(\mathcal F_t\)-measurable and \(\zeta_{t+1}\) be \(\mathcal F_{t+1}\)-measurable. Suppose

\[
X_{t+1}-X_t=\ell_t+\zeta_{t+1},\qquad
\mathbb E[\zeta_{t+1}\mid\mathcal F_t]=0.                      \tag{36}
\]

All constants below are uniform in the array length. Assume:

1. \(\mathbb ER_t^2\le C\) for **every \(0\le t\le n\), including the endpoint**, and \(\mathbb E[|\zeta_{t+1}|^4\mid\mathcal F_t]\le C\) for \(t< n\).
2. There are **deterministic** \(e_t\ge0\) with \(\sum_{t< n}e_t\le C\), such that \(h_t=e_t-\ell_t\ge0\).
3. A bounded function \(H\) satisfies, when \(R_t\le1\),
   \[
   |\ell_t+H(V_{t+1})-H(V_t)|\le CR_t^2+\epsilon_t,             \tag{37}
   \]
   for **deterministic** \(\epsilon_t\ge0\) with \(\sum_{t< n}\epsilon_t\le C\).
4. Pointwise \(h_t\le C[1+\log(1+R_t^2)]\).
5. A bounded nonnegative adapted reward satisfies
   \(r_t\le Ch_t+\epsilon_t\) and
   \(\mathbb Eh_t\le C\mathbb Er_t+\epsilon_t\).
6. For some \(v,\eta>0\),
   \(\mathbb E[\zeta_{t+1}^2\mid\mathcal F_t]\ge v\) whenever \(r_t\le\eta\).

Then there are \(0< c< C<\infty\) and \(n_0\) such that

\[
c\sqrt n\le\sum_{t< n}\mathbb Er_t\le C\sqrt n\quad(n\ge n_0).
                                                                    \tag{38}
\]

**Proof of the upper bound.** Define
\(A_j=\sum_{t< j}h_t\), \(E_j=\sum_{t< j}e_t\), and
\(M_j=\sum_{t< j}\zeta_{t+1}\). Thus

\[
X_j=X_0+M_j-A_j+E_j.                                          \tag{39}
\]

Put \(D_j=A_j-E_j-H(V_j)+H(V_0)\). The difference \(|A_j-D_j|\) is bounded, and
\(D_{j+1}-D_j=-\ell_j-H(V_{j+1})+H(V_j)\).

Let \(\tau\) be the last index less than \(n\) with \(R_\tau\ge n^{-1/2}\). This is a pathwise last index; no optional-stopping argument is used. If it does not exist, (37) bounds the total change of \(D_j\) by \(C\), so \(A_n\le C\). Otherwise, (39) at \(\tau\) gives
\(A_\tau\le |X_0|+\max_{j\le n}M_j+\tfrac12\log n+C\).
The next increment is bounded by assumption 4. At every remaining index, \(R_t< n^{-1/2}\); summing (37) and using bounded \(H\) then bounds the rest by \(C\). Consequently

\[
A_n\le\max_{j\le n}M_j+C(1+\log n)
       +C\max_{j< n}\log(1+R_j^2).                             \tag{40}
\]

The conditional fourth-moment bound implies \(\mathbb EM_n^2\le Cn\). Doob's second-moment maximal inequality gives \(\mathbb E\max|M_j|\le C\sqrt n\). Jensen and assumption 1 give
\(\mathbb E\max_{j< n}\log(1+R_j^2)\le\log(1+\sum_{j< n}\mathbb ER_j^2)\le\log(1+Cn)\).
Thus \(\mathbb EA_n\le C\sqrt n\). Assumption 5 proves the reward upper bound.

**Proof of the lower bound.** Write \(S_n=\sum_{t< n}\mathbb Er_t\). If \(S_n>\eta n/2\), the required lower bound is immediate. Otherwise Markov's inequality and assumption 6 imply

\[
\mathbb EM_n^2\ge v\sum_{t< n}\Pr(r_t\le\eta)\ge vn/2.        \tag{41}
\]

Also \(\mathbb EM_n^4\le Cn^2\). To justify this for dependent increments, expand \((M_t+\zeta_{t+1})^4\) conditionally. The term with the first power of \(\zeta\) vanishes; the remaining increment in expectation is bounded by
\(C\mathbb EM_t^2+C\mathbb E|M_t|+C\).
Sum this bound and use \(\mathbb EM_t^2\le Ct\).

Moment interpolation now yields

\[
\mathbb E|M_n|\ge
\frac{(\mathbb EM_n^2)^{3/2}}{(\mathbb EM_n^4)^{1/2}}
\ge c\sqrt n.                                                  \tag{42}
\]

Since \(\mathbb EM_n=0\), \(\mathbb E(M_n)^+=\mathbb E|M_n|/2\). Equation (39), \(A_n\ge0\), and \(E_n\ge0\) give
\(A_n\ge(M_n)^+-X_n^+-|X_0|\).
The endpoint second-moment bound controls \(\mathbb EX_n^+\), so
\(\mathbb EA_n\ge c\sqrt n-C\).
The other inequality in assumption 5 proves \(S_n\ge c\sqrt n-C\), and increasing \(n_0\) proves (38). \(\square\)

### C.7. Verification of the critical hypotheses on the coupled filter

Throughout this section, assume \(\mu\ne0\) and \(\Lambda(d,q)=0\). Then \(q>0\), and \(a,c,k\) are all nonzero. We apply Lemma 10 to \(X_t=\log|m_t|\), retaining the actual variance state. For any gain \(\theta\), the notation used below is

\[
s(\theta,m,V)=\frac{|ac\theta|V}{\sqrt{Z+c^2\theta^2Vm^2}}.
\]

### Lemma 11. Uniform centered Gaussian logarithmic moments

For each fixed finite \(p\ge1\), a constant \(C_p\) satisfies

\[
\mathbb E\left|\log|d+sG|-\mathbb E\log|d+sG|\right|^p\le C_p
                                                                    \tag{43}
\]

for all real \(d\) and \(s\ge0\) with \((d,s)\ne(0,0)\). The variance is continuous in nondegenerate Gaussian parameters and is strictly positive when \(s>0\).

**Proof.** If \(s=0\), the centered variable is zero. Otherwise subtracting the logarithmic mean eliminates scale, so normalize to
\(Y=(G+r)/\sqrt{1+r^2}\), \(r=d/s\). Uniformly in \(r\),

\[
\Pr(|Y|< u)\le Cu\quad(0< u\le1/2),\qquad
\Pr(|Y|>u)\le u^{-2}\quad(u\ge1).                             \tag{44}
\]

The latter follows from \(\mathbb EY^2=1\). For bounded \(|r|\), the density of \(Y\) is uniformly bounded. For \(|r|\ge2\), the interval
\(|G+r|< u\sqrt{1+r^2}\) has length \(2u\sqrt{1+r^2}\) and lies at distance at least a fixed positive multiple of \(|r|\) from the Gaussian mean. Its probability is at most \(Cu\sqrt{1+r^2}e^{-c r^2}\le C'u\). Tail integration of (44) gives bounded moments of \(|\log|Y||\) of every fixed order. Centering preserves that bound. On compact nondegenerate parameter sets, the same uniform integrability and convergence in probability give continuity of the variance. A nondegenerate Gaussian has a nonconstant absolute value, so the logarithmic variance is positive. \(\square\)

### Lemma 12. The variance corrector

Let \(f_0(V)=a^2V+W\), and set

\[
\ell_0(V)=\ell(d,|ack|V/\sqrt Z),\qquad
H(V)=\sum_{j=0}^{\infty}\ell_0(f_0^j(V)),\quad W\le V\le\bar V.
                                                                    \tag{45}
\]

This series defines a bounded Lipschitz function, with

\[
H(f_0(V))-H(V)=-\ell_0(V).                                    \tag{46}
\]

For a stationary-gain transition \(V'=f_0(V)-F(V,km)\),

\[
|\ell(d,s(k,m,V))+H(V')-H(V)|\le Cm^2\quad(|m|\le1).          \tag{47}
\]

**Proof.** Here \(f_0^j(V)=\bar V-a^{2j}(\bar V-V)\), and \(\ell_0(\bar V)=0\). The function \(\ell_0\) is continuously differentiable on the stated compact interval, whose Gaussian scales are positive. Its series and differentiated series converge uniformly by the geometric factor \(a^{2j}\), proving boundedness, Lipschitz regularity, and (46). For \(|m|\le1\), both \(F(V,km)\) and the change of the scale from \(s(k,0,V)\) to \(s(k,m,V)\) are \(O(m^2)\), uniformly in \(V\). Bounded derivatives of \(\ell\) on the resulting compact positive-scale set, Lipschitz \(H\), and (46) prove (47). This corrects the drift due to a variance that has not yet returned to \(\bar V\). \(\square\)

### Lemma 13. Critical drift and bounded reward

Define on the stationary parameter values

\[
h(m,V)=-\ell(d,s(k,m,V)),\qquad
r(m,V)=(\bar V-V)+\min(m^2,1).                                \tag{48}
\]

Then \(h\ge0\). If \(d\ne0\),

\[
cr(m,V)\le h(m,V)\le Cr(m,V).                                 \tag{49}
\]

If \(d=0\),

\[
h(m,V)=\log(\bar V/V)+\tfrac12\log(1+c^2k^2Vm^2/Z),           \tag{50}
\]

so \(h\ge cr\), \(h\le C[1+\log(1+m^2)]\), and, along the actual process,

\[
\mathbb Eh(m_t,V_t)\le C\mathbb Er(m_t,V_t)+\epsilon_t,        \tag{51}
\]

where \(\epsilon_t=0\) for \(t\ge1\) and \(\epsilon_0\) is one finite deterministic constant. The statement allows constants to depend on the fixed initial mean.

**Proof.** Theorem 2 and its one-minimum proof show that \(\ell(d,s)<0\) for \(0\le s<\sqrt q\), with equality only at the upper endpoint. The actual scale is at most \(\sqrt q\), with equality only at \((m,V)=(0,\bar V)\). Near that point,
\(\sqrt q-s(k,m,V)\) is bounded above and below by positive multiples of \((\bar V-V)+m^2\). The simple positive derivative at the critical zero proves (49) locally. If \(d\ne0\), away from that point continuity gives the comparison on compact sets, and as \(|m|\to\infty\), uniformly in \(V\), \(h(m,V)\to-\log|d|\in(0,\infty)\). This proves the global comparison.

When \(d=0\), the explicit logarithmic moment yields (50). The lower bound and logarithmic upper bound follow on \(W\le V\le\bar V\). By (15), the original gains are exactly stationary in this case. For \(t\ge1\), conditionally on \(H_{t-1}\), the next mean \(m_t\) is centered Gaussian with variance \(F_{t-1}\le a^2\bar V\). For each fixed \(M<\infty\),

\[
\mathbb E\log(1+\sigma^2G^2)
\le C_M\mathbb E\min(\sigma^2G^2,1)\quad(0\le\sigma^2\le M).  \tag{52}
\]

For positive \(\sigma\), the ratio is continuous; after dividing numerator and denominator by \(\sigma^2\), dominated convergence gives limit one at zero. It is thus bounded on the compact interval. The coefficient inside the logarithm in (50) is uniformly bounded, and \(\log(\bar V/V)\le C(\bar V-V)\). Conditional use of (52) proves (51) for \(t\ge1\). One finite initial error covers the deterministic \(m_0\). This is an expectation comparison; a global pointwise upper comparison of \(h\) with bounded \(r\) is not asserted when \(d=0\). \(\square\)

### Lemma 14. Uniform sensitivity for the actual finite-horizon gains

Suppose \(d\ne0\). On a sufficiently small compact gain interval \(K\) around the nonzero \(k\), with \(|a+b\theta|\) also bounded away from zero, uniformly in \(m\in\mathbb R\) and \(V\in[W,\bar V]\),

\[
|\ell(a+b\theta,s(\theta,m,V))-\ell(d,s(k,m,V))|
\le C|\theta-k|.                                              \tag{53}
\]

For the same \(H\) as (45), the actual transition obeys

\[
|\ell(a+b\theta,s(\theta,m,V))+H(V')-H(V)|
\le Cm^2+C|\theta-k|\quad(|m|\le1).                           \tag{54}
\]

**Proof.** Equation (22) gives \(0\le z w_0'(z)\le2\) on the real line, using evenness and the bound \(w_0'(z)\le2/z\) for \(z>0\). Therefore, with \(z=d/s\),

\[
\partial_d\ell(d,s)=\frac{z w_0'(z)}d,\qquad
s\partial_s\ell(d,s)=1-z w_0'(z).                            \tag{55}
\]

These have bounds \(2/|d|\) and 1, respectively, for all positive scales. Direct differentiation gives

\[
\partial_\theta\log s(\theta,m,V)
=\frac{Z}{\theta(Z+c^2\theta^2Vm^2)},                         \tag{56}
\]

with absolute value at most \(1/|\theta|\). The chain rule and the two separations from zero give a bound independent of \(m,V\), proving (53) by integration in \(\theta\). Also direct differentiation of \(F\), writing \(x=c^2\theta^2Vm^2/Z\), gives
\(|\partial_\theta F|=2a^2Vx/[|\theta|(1+x)^2]\le a^2\bar V/(2|\theta|)\).
Lipschitz \(H\), (47), and (53) prove (54). The case \(d=0\) requires no such derivative estimate, because (15) eliminates gain perturbations exactly. \(\square\)

### Proposition 15. Critical square-root growth for the original horizon

If \(\mu\ne0\) and \(\Lambda(d,q)=0\), then \(\Delta_T=\Theta(\sqrt T)\).

**Proof.** Choose a fixed terminal length so that every bulk gain is separated from zero, satisfies \(|d_t|\le\bar d<1\), and, when \(d\ne0\), satisfies the conditions of Lemma 14. Let \(n\) be the bulk length. The Gaussian innovations are nondegenerate, so \(m_t\ne0\) almost surely through its endpoint. Put

\[
X_t=\log|m_t|,\quad R_t=|m_t|,\quad
\ell_t=\ell(d_t,s_t),\quad
\zeta_{t+1}=\log|d_t+s_tG_{t+1}|-\ell_t.                      \tag{57}
\]

We verify all six hypotheses of Lemma 10.

First, (14) includes the endpoint and Lemma 11 gives uniform conditional fourth moments. Second, if \(d\ne0\), let \(e_t=C|k_t-k|\), where the constant is large enough for (53), and set \(h_t=e_t-\ell_t\). If \(h_t^0=h(m_t,V_t)\), then

\[
h_t^0\le h_t\le h_t^0+2e_t.                                  \tag{58}
\]

By (13), \(\sum e_t\) is bounded independently of the horizon. If \(d=0\), use \(e_t=0\) and (15). Third, Lemma 14 or (47) gives (37) with deterministic \(\epsilon_t=C|k_t-k|\), enlarged at \(t=0\) if needed. Its sum is bounded. Fourth and fifth, Lemma 13 and (58) give the pointwise logarithmic bound, the lower reward comparison and its upper comparison in expectation.

Finally, when \(r_t=\delta_t+\min(m_t^2,1)\) is small, \((m_t,V_t)\) is close to \((0,\bar V)\). Choose the fixed gain neighborhood small enough that the actual multiplier scales there remain in a compact positive interval around \(\sqrt q\). The continuous positive logarithmic variance from Lemma 11 has a uniform positive lower bound on that compact set. This is hypothesis 6. No independent-increment assumption is imposed on the centered innovations after their state-dependent normalization.

Lemma 10 gives \(\mathcal R_n=\Theta(\sqrt n)\). Proposition 5 transfers it to the exact cost \(\Delta_T\), with only bounded endpoint and terminal-layer terms. Since \(n=T-O(1)\), the result follows. \(\square\)

### C.8. Degenerate cases, completion and a counterexample

If \(\mu=0\), (9) gives \(m_t=0\), hence \(u_t=0\), \(V_t=\bar V\), and \(\Delta_T=0\) for every horizon. If \(a=0\) or \(c=0\), then every \(F_t=0\) and the same exact zero advantage follows. These cases use the actual gains.

If the limiting gain \(k=0\), then \(q=0\) and \(d=a\), so the negative-phase theorem applies. The conclusion is bounded advantage, not identically zero advantage. For example,

\[
a=b=\tfrac12,\quad Q=R=W=Z=c=\mu=1,\quad S=-\tfrac13.         \tag{59}
\]

Here \(Q-S^2/R=8/9>0\), \(P=4/3\), \(k=0\), and \(\bar V=4/3\). At \(T=1\), direct rational substitution in (3) gives

\[
P_1=8/9,\quad k_0=1/11,\quad k_1=1/3,\quad
\Gamma_1=1/9,\quad F_0=4/1101,
\qquad \Delta_1=4/9909>0.                                    \tag{60}
\]

The last observation has weight \(\Gamma_2=0\), consistently with the zero terminal cost.

The informative cancellation case \(d=0,q>0\) is different: (15) makes every actual gain equal to \(-a/b\), and all three phases of Theorem 1 remain possible. There is no missing small nonzero deterministic-multiplier perturbation in this branch.

Propositions 8, 9 and 15 prove all three alternatives of Theorem 1. For nonzero initial mean, the alternatives exhaust all parameter values by Theorem 2 and the convention at \(q=0\). The positive lower bounds in the critical and positive phases rule out bounded advantage there; the bounded and square-root upper bounds rule out linear advantage in the other phases. This proves both necessity statements in Theorem 1.

### C.9. Quantitative reflection and the near-critical window

This section strengthens the growth-order result to a path and expectation limit. Reflection principles, Brownian maxima and related critical limits are classical. In particular, iid affine recursions already have critical occupation limits involving Brownian maxima [BBE97], logarithmic half-normal limits [HW11], and functional maximum/perpetuity limits with logarithmic approximation errors [IPS16]. General perturbed reflection principles are available in [KW07]. The result here is the quantitative verification for the coupled CE filter and its actual finite-horizon gain array. No iid affine representation of this CE filter is assumed, and no new general Brownian reflection principle is claimed.

### Lemma 16. An all-prefix regulator estimate

For each \(n\ge2\), let \(X_j,V_j\), \(0\le j\le n\), be adapted, with fixed real \(X_0\), and put \(R_j=e^{X_j}>0\). Suppose the predictable drift \(\ell_j\) and adapted martingale differences \(\zeta_{j+1}\) satisfy (36),
\(\mathbb ER_j^2\le C\) including \(j=n\), and
\(\mathbb E[|\zeta_{j+1}|^4\mid\mathcal F_j]\le C\).
Let \(\lambda_n\) be deterministic. Assume deterministic nonnegative errors \(e_j,\epsilon_j\), with total sum bounded by \(C\), satisfy

\[
h_j=\lambda_n+e_j-\ell_j\ge0,\qquad
h_j\le C[1+\log(1+R_j^2)].                                  \tag{61}
\]

Suppose a uniformly bounded measurable corrector \(H_n\) satisfies

\[
|\ell_j-\lambda_n+H_n(V_{j+1})-H_n(V_j)|
\le CR_j^2+\epsilon_j\quad(R_j\le1).                         \tag{62}
\]

All constants are uniform in \(n,j\). Define

\[
A_j=\sum_{i< j}h_i,\quad E_j=\sum_{i< j}e_i,\quad
M_j=\sum_{i< j}\zeta_{i+1},\quad
Y_j=M_j+\lambda_n j,\quad S_j=\max_{0\le i\le j}Y_i.
\]

Then, with \(K_n=\max_{j\le n}\log(1+R_j^2)\),

\[
\max_{j\le n}|A_j-S_j|\le C(1+\log n+K_n),\qquad
\left\|\max_{j\le n}|A_j-S_j|\right\|_{L^2}\le C\log(n+1).
                                                                    \tag{63}
\]

This compares the nonlinear cumulative loss with the running maximum of its own martingale-plus-drift input. It is not a strong coupling with Brownian motion.

**Proof.** The exact decomposition is
\(X_j=X_0+Y_j-A_j+E_j\).
Set \(C_j=A_j-E_j-H_n(V_j)+H_n(V_0)\). Its increment is
\(\lambda_n-\ell_j-H_n(V_{j+1})+H_n(V_j)\), and \(|A_j-C_j|\le C\).

For every prefix \(j\), use the same threshold \(n^{-1/2}\). If no \(i< j\) has \(R_i\ge n^{-1/2}\), (62) bounds \(|C_j|\) by \(Cj/n+\sum\epsilon_i\le C\), so \(A_j\le C\). Otherwise let \(\tau< j\) be the last such index. The decomposition at \(\tau\) yields
\(A_\tau\le |X_0|+S_j+C+\tfrac12\log n\).
The next increment is at most \(C(1+K_n)\). Every later index lies below the threshold, and (62) bounds the remaining change in \(C_j\) by a constant. Hence
\(A_j\le S_j+C(1+\log n+K_n)\), simultaneously for all prefixes. As before, the last index is used pathwise, without optional stopping.

For the reverse bound, monotonicity of \(A_j\) and \(E_i\ge0\) imply, for \(i\le j\),
\(A_j\ge A_i=X_0+Y_i+E_i-X_i\ge Y_i-|X_0|-X_i^+\).
Taking the maximum gives \(A_j\ge S_j-|X_0|-K_n/2\). This proves the first inequality in (63). The union bound and the second-moment hypothesis give
\(\Pr(K_n>u)\le\min\{1,C(n+1)e^{-u}\}\) for \(u\ge\log2\).
Integrating \(2u\) times this bound proves \(\mathbb EK_n^2\le C\log^2(n+1)\), and hence the second inequality. \(\square\)

### Lemma 17. Reflection limit and convergence of expectations

In addition to Lemma 16, assume \(\sqrt n\lambda_n\to\theta\in\mathbb R\) and, for some \(\sigma>0\),

\[
\sup_{0\le t\le1}\left|
\frac1n\sum_{j<\lfloor nt\rfloor}
\mathbb E[\zeta_{j+1}^2\mid\mathcal F_j]-\sigma^2t
\right|\longrightarrow0                                     \tag{64}
\]

in probability. Let \(B\) be standard Brownian motion,
\(Y_\theta(t)=\sigma B_t+\theta t\), and
\(S_\theta(t)=\sup_{0\le s\le t}Y_\theta(s)\). Then, in
\(D([0,1],\mathbb R^3)\) with its Skorokhod \(J_1\) topology,

\[
\left(\frac{M_{\lfloor nt\rfloor}}{\sqrt n},
       \frac{A_{\lfloor nt\rfloor}}{\sqrt n},
       \frac{X_{\lfloor nt\rfloor}}{\sqrt n}\right)
\Rightarrow
\left(\sigma B_t,S_\theta(t),Y_\theta(t)-S_\theta(t)\right).
                                                                    \tag{65}
\]

All limit paths are continuous. Also

\[
\frac{\mathbb EA_n}{\sqrt n}\to g_\sigma(\theta),\qquad
\frac{\mathbb EX_n}{\sqrt n}\to\theta-g_\sigma(\theta),
\qquad g_\sigma(\theta)=\mathbb ES_\theta(1).                 \tag{66}
\]

**Proof.** The predictable bracket jumps of the scaled martingale are at most \(C/n\), and

\[
\mathbb E\max_{j< n}|\zeta_{j+1}/\sqrt n|^2
\le\frac1n\left(\sum_{j< n}\mathbb E|\zeta_{j+1}|^4\right)^{1/2}
\le Cn^{-1/2}\to0.                                           \tag{67}
\]

These and (64) are the expected-jump and predictable-bracket conditions of the standard martingale functional central limit theorem [Whitt07, Theorem 2.1(ii)], restricted to \([0,1]\). Thus \(M_{\lfloor nt\rfloor}/\sqrt n\Rightarrow\sigma B_t\). The running-supremum map is continuous at continuous paths under \(J_1\) convergence. Add the deterministic drift, apply that map, and use (63), which is negligible at scale \(\sqrt n\). The exact decomposition of \(X_j\), with bounded \(E_j\) and fixed \(X_0\), proves the joint limit.

For expectations, Doob's inequality gives \(\mathbb E\max|M_j|^2\le Cn\). Since \(\sqrt n\lambda_n\) is bounded, \(S_n/\sqrt n\) is bounded in \(L^2\). Equation (63) gives the same for \(A_n/\sqrt n\), hence uniform integrability and its expectation limit. Finally
\(\mathbb EX_n=X_0+\lambda_n n-\mathbb EA_n+E_n\)
proves the second limit. Weak convergence alone is not used to infer convergence of expectations. \(\square\)

The classical Brownian maximum formula [Privault26, Proposition 10.4] gives, for \(z=\theta/\sigma\),

\[
g_\sigma(\theta)=\sigma\phi(z)+\theta\Phi(z)
 +\frac{\sigma^2}{2\theta}[2\Phi(z)-1]\quad(\theta\ne0),
\qquad g_\sigma(0)=\sigma\sqrt{2/\pi}.                        \tag{68}
\]

Here \(\phi,\Phi\) are the standard Gaussian density and distribution function. To check the formula explicitly, reflection and Gaussian exponential tilting give

\[
\Pr(S_\theta(1)>x)=\Phi((\theta-x)/\sigma)
 +e^{2\theta x/\sigma^2}\Phi((-\theta-x)/\sigma),\quad x\ge0.
                                                                    \tag{69}
\]

The integral of the first term is \(\sigma\phi(z)+\theta\Phi(z)\). Integration by parts and completion of the Gaussian square give the integral of the second term as
\(\sigma^2[\Phi(z)-\Phi(-z)]/(2\theta)\).
The boundary at infinity vanishes for either sign of \(\theta\). Taking the continuous limit at zero proves (68).

### Theorem 18. The actual CE array in a near-critical observation window

Fix the plant, cost and nonzero initial mean as in Theorem 1, with \(ack\ne0\). Put \(q_*=q_c(d)\). For every integer \(n\), use horizon \(T=n-1\) and observation variance \(Z_n>0\), changing no other coefficient. Suppose

\[
q_n=\frac{a^2c^2k^2\bar V^2}{Z_n}\to q_*,\qquad
\lambda_n=\Lambda(d,q_n),\qquad \sqrt n\lambda_n\to\theta\in\mathbb R.
                                                                    \tag{70}
\]

Use the original Riccati gains for each horizon, and let \(m_{n,j},V_{n,j}\) be its actual belief process through \(j=n\). With the actual multiplier scale from (9), define

\[
\ell_{n,j}=\ell(d_{j,n-1},s_{n,j}),\qquad
D_n(j)=\sum_{i< j}(\lambda_n-\ell_{n,i}),\qquad
\sigma^2=\operatorname{Var}\log|d+\sqrt{q_*}G|>0.              \tag{71}
\]

The process \(D_n\) is the cumulative conditional log-drift deficit. It is not the control-cost advantage and need not be increasing in the terminal layer. Then

\[
\left(\frac{D_n(\lfloor nt\rfloor)}{\sqrt n},
       \frac{\log|m_{n,\lfloor nt\rfloor}|}{\sqrt n}\right)
\Rightarrow
\left(S_\theta(t),\sigma B_t+\theta t-S_\theta(t)\right)       \tag{72}
\]

in \(D([0,1],\mathbb R^2)\), \(J_1\), with the full endpoint included. Moreover,

\[
\frac{\mathbb ED_n(n)}{\sqrt n}\to g_\sigma(\theta),\qquad
\frac{\mathbb E\log|m_{n,n}|}{\sqrt n}\to\theta-g_\sigma(\theta).
                                                                    \tag{73}
\]

There are positive constants \(c,C\), from a fixed neighborhood of the base model and independent of the finite limiting \(\theta\), such that

\[
c g_\sigma(\theta)\le\liminf_n\frac{\Delta_{n-1}}{\sqrt n}
\le\limsup_n\frac{\Delta_{n-1}}{\sqrt n}\le Cg_\sigma(\theta).
                                                                    \tag{74}
\]

The cost in (74) is evaluated with observation variance \(Z_n\). No exact cost prefactor or cost limit is asserted. Convergence rates are not claimed uniform in unbounded \(\theta\).

**Proof, step 1: uniform drift geometry.** All sufficiently large \(n\) have \(q_n\) in a fixed compact neighborhood \(J\) of \(q_*\), so \(Z_n\) is bounded above and bounded away from zero. The Riccati gains do not depend on \(Z_n\); all of Proposition 4, including endpoint second moments, holds uniformly. If \(d\ne0\), every actual \(|d_{j,n-1}|\ge|d|>0\), since the Riccati iterates increase to \(P\). A zero actual gain then produces a nonzero deterministic multiplier. If \(d=0\), every gain is exactly \(k\ne0\). Thus all means are almost surely nonzero through \(j=n\).

Define stationary-parameter comparison functions evaluated at the actual states:

\[
\bar\ell_n(m,V)=\ell\!\left(d,
 \frac{|ack|V}{\sqrt{Z_n+c^2k^2Vm^2}}\right),\qquad
\bar h_n(m,V)=\lambda_n-\bar\ell_n(m,V),\qquad
r(m,V)=(\bar V-V)+\min(m^2,1).                                \tag{75}
\]

For \(d\ne0\), choose \(J\) small enough that \(\lambda(q)>\log|d|\) and \(\partial_s\ell(d,\sqrt q)>c_0>0\) throughout it. For \(0\le x<1\), the ratio

\[
\frac{\ell(d,\sqrt q)-\ell(d,x\sqrt q)}{1-x}                 \tag{76}
\]

extends continuously to \(x=1\) with value \(\sqrt q\,\partial_s\ell(d,\sqrt q)\). The single-minimum property and \(\lambda(q)>\log|d|\) make this ratio strictly positive on the compact set \(J\times[0,1]\). It has positive lower and finite upper bounds. The actual comparison scale divided by \(\sqrt q\) is
\((V/\bar V)(1+c^2k^2Vm^2/Z_n)^{-1/2}\).
Its deficit from one is uniformly comparable to \(r(m,V)\). Consequently \(c r\le\bar h_n\le Cr\) when \(d\ne0\), for either sign of \(\lambda_n\) in this neighborhood.

For \(d=0\), subtracting the boundary logarithmic mean gives exactly (50) with \(Z_n\) in place of \(Z\). Thus \(\bar h_n\ge cr\), it has a uniform logarithmic upper bound, and the centered Gaussian transition plus (52) gives
\(\mathbb E\bar h_n(m_{n,j},V_{n,j})\le C\mathbb Er_{n,j}+C\mathbf1_{\{j=0\}}\).
All constants are uniform over \(J\).

**Step 2: uniform corrector and all terminal times.** Let \(f_0(V)=a^2V+W\) and define

\[
g_n(V)=\ell(d,\sqrt{q_n}V/\bar V)-\lambda_n,\qquad
H_n(V)=\sum_{i=0}^{\infty}g_n(f_0^i(V)).                       \tag{77}
\]

Since \(g_n(\bar V)=0\) and its first derivatives are uniformly bounded on a common compact positive-scale set, the series and its derivative converge uniformly. Therefore \(\|H_n\|_\infty+\operatorname{Lip}(H_n)\le C\), and
\(H_n(f_0(V))-H_n(V)=-g_n(V)\).
The proof of (47) yields a stationary-parameter residual \(O(m^2)\), uniformly in \(n\), after subtracting \(\lambda_n\).

On a bulk gain neighborhood separated from zero and, if necessary, from a zero deterministic multiplier, (53)–(56) are uniform over \(Z_n\). Hence the actual logarithmic drift and corrector errors there are at most \(C|k_{j,n-1}-k|\). On the remaining fixed number \(L\) of terminal times when \(d\ne0\), all actual deterministic multipliers lie in a compact set separated from zero; their scales lie in a compact nonnegative interval. Continuity of \(\ell(d',s)\), including \(s=0,d'\ne0\), makes the actual and comparison logarithmic means uniformly bounded over all states. Their difference and the bounded-corrector residual are therefore bounded by a constant. This handles a terminal gain equal to zero without differentiating at that gain. If \(d=0\), (15) eliminates gain perturbations at every time.

Choose deterministic errors \(e_{n,j},\epsilon_{n,j}\ge0\), proportional to \(|k_{j,n-1}-k|\) on the bulk and constant on the at most \(L\) exceptional terminal times. Include the one initial error for the centered branch. Their total sums are uniformly bounded. Enlarging them gives

\[
\bar h_n\le h_{n,j}:=\lambda_n+e_{n,j}-\ell_{n,j}
\le\bar h_n+2e_{n,j},\quad
r_{n,j}\le Ch_{n,j},\quad
\mathbb Eh_{n,j}\le C\mathbb Er_{n,j}+\epsilon_{n,j}.          \tag{78}
\]

The corrected drift satisfies (62), and (61) holds. All conditional fourth moments follow from Lemma 11, including a zero centered innovation when a terminal gain is zero. Put \(A_{n,j}=\sum_{i< j}h_{n,i}\). Then
\(D_n(j)=A_{n,j}-\sum_{i< j}e_{n,i}\), so their uniform difference is deterministic \(O(1)\).

**Step 3: occupation and the bracket without circular reasoning.** Apply only the non-limit estimate (63) and Doob's inequality. The second-moment bound gives \(\mathbb E K_n=O(\log n)\), and
\(\mathbb E\max_{j\le n}(M_j+\lambda_n j)\le C\sqrt n+n\lambda_n^+\).
From (78),

\[
\sum_{j< n}\mathbb Er_{n,j}
\le C(1+\sqrt n+n\lambda_n^+)=O(\sqrt n).                    \tag{79}
\]

This is established before using the functional limit. Let
\(v_{n,j}=\operatorname{Var}(\log|d_{j,n-1}+s_{n,j}G|\mid H_j)\).
It is uniformly bounded by Lemma 11. On the event \(r_{n,j}\le\eta\), with \(|k_{j,n-1}-k|\le\eta\) and \(|q_n-q_*|\le\eta\), its difference from \(\sigma^2\) is at most a continuity modulus \(\omega(\eta)\to0\), on a compact positive-scale set. The complement is controlled by Markov's inequality, (79), and \(\sum_j|k_{j,n-1}-k|\le C\). Thus

\[
\frac1n\sum_{j< n}\mathbb E|v_{n,j}-\sigma^2|
\le\omega(\eta)+\frac{C}{\eta n}
 \left(\sum_{j< n}\mathbb Er_{n,j}+\sum_{j< n}|k_{j,n-1}-k|\right)
\longrightarrow\omega(\eta).                                \tag{80}
\]

Taking \(n\to\infty\) and then \(\eta\downarrow0\) proves (64), even in \(L^1\) uniformly over time, since the time-grid error is \(O(1/n)\). A positive conditional-variance lower bound is not claimed at every terminal time: it can fail when the gain is zero. The averaged bracket is the relevant condition. For \(d=0\), the centered increment is exactly \(\log|G|-\mathbb E\log|G|\), so the bracket is already deterministic up to its time grid.

Lemma 17 applies to the full array and its full endpoint. The bounded difference between \(D_n\) and \(A_n\) gives (72)–(73).

**Step 4: the control cost.** On the bulk, (21) and the positive lower bound on \(B_t\) compare the expected sum of \(r_{n,j}\) with \(\Delta_{n-1}\), up to a uniform additive constant. The terminal reward is bounded, with only \(L\) terms. Equation (78) also compares this sum with \(\mathbb EA_{n,n}\), up to a constant. Since \(A_{n,n}-D_n(n)=O(1)\),

\[
c\mathbb ED_n(n)-C\le\Delta_{n-1}
\le C\mathbb ED_n(n)+C.                                     \tag{81}
\]

Divide by \(\sqrt n\) and use (73) to prove (74). The last observation has no future cost benefit, but its expected contribution to the drift deficit is uniformly bounded. The exact original timing is preserved. \(\square\)

### Corollary 19. Critical logarithmic amplitude

At the fixed critical observation variance, \(\theta=0\), and Theorem 18 gives

\[
\frac{\log|m_{n,n}|}{\sqrt n}\Rightarrow-\sigma|G|,
\qquad
\frac{\mathbb E\log|m_{n,n}|}{\sqrt n}
\longrightarrow-\sigma\sqrt{2/\pi}.                          \tag{82}
\]

In particular the terminal means of the actual horizon array tend to zero in probability, while their cumulative expected cost advantage is of order \(\sqrt n\). No almost-sure convergence statement is implied. If \(d=0\),

\[
\sigma^2=\pi^2/8,\qquad \sigma\sqrt{2/\pi}=\sqrt\pi/2.        \tag{83}
\]

**Proof.** Brownian time reversal and the reflection principle imply that
\(B_1-\sup_{s\le1}B_s\) has law \(-|G|\). This proves the distributional claim; the expectation follows from (73). Its limiting law has no atom at zero. For any fixed \(\varepsilon>0\), the moving threshold \(\log\varepsilon/\sqrt n\to0\) therefore gives \(\Pr(|m_{n,n}|>\varepsilon)\to0\). If \(d=0\), differentiating the logarithm of the centered Gaussian moment formula twice at zero yields
\(\operatorname{Var}\log|G|=\psi_1(1/2)/4\).
The classical series \(\psi_1(1/2)=\sum_{j\ge0}(j+1/2)^{-2}=\pi^2/2\) proves (83). \(\square\)

The simple critical zero additionally identifies the physical width of this observation window:
\(\sqrt n(q_n-q_*)\to\theta/\partial_q\Lambda(d,q_*)\).
This follows directly from differentiability and the nonzero derivative in Theorem 2. The exact crossover function in (68) concerns the conditional logarithmic deficit. Equation (74) is the only crossover claim made here for control cost.


### C.10. Reproducible numerical illustrations

The numerical experiments use the original finite-horizon Riccati gains and simulate the exact belief recursion (9). The implementation computes both representations in (11) on the same path, using logarithmic mean magnitudes to avoid underflow in the negative phase. It does not replace the gains by their stationary limit. Each reported experiment uses 8,192 independent paths and a recorded random seed; the horizons are 128, 512, 2,048 and 8,192. Monte Carlo standard errors describe sampling uncertainty, not proof confidence.

For \(d=0.4\), numerical evaluation of (27) gives
\(q_c(d)\approx3.3996270137\), between the previous sufficient boundaries \(0.84\) and approximately \(3.4021448360\). For the model family used in the experiment, the critical estimates of \(\Delta_T/\sqrt T\) at the four horizons are approximately 0.0912, 0.0892, 0.0885 and 0.0860. For \(d=0\), the corresponding values are approximately 0.4669, 0.4469, 0.4439 and 0.4392. These values illustrate an order statement; they are not estimates backed by a proved limiting prefactor.

The largest observed pathwise discrepancy between the two exact decomposition accumulators is \(6.37\times10^{-12}\) across the 24 experiments. This is a numerical consistency check of the identity implementation, not a comparison with independently simulated plant costs. Seven scalar root evaluations have a maximum floating-point logarithmic residual of \(4.45\times10^{-16}\). The example (60) is also recomputed with exact rational arithmetic. Source hashes, package versions, seeds, machine-readable tables and figure-generation commands appear in the reproduction record.

The near-critical experiment uses the exactly cancelling branch d=0, five window parameters theta in {-2,-1,0,1,2}, three transition counts 512, 2,048 and 8,192, and 4,096 paths per configuration. It simulates the full original horizon and records both the logarithmic decomposition and its all-prefix regulator error. At theta=0 and n=8,192, the scaled mean drift deficit is approximately 0.8984, while its proved limit is sqrt(pi)/2, approximately 0.8862. The largest observed logarithmic-accounting discrepancy is 1.70 times 10^(-10). These are finite-sample diagnostics, and the simulated control cost is not identified with the drift deficit.


### C.11. Scope and limitations

The CE theorems in this appendix assume a scalar known system, Gaussian noises, a stable uncontrolled coefficient, stationary prior variance, positive definite stage cost and zero terminal cost. They compare two specified policy classes. These CE results do not establish analogous claims for arbitrary dimensions, unknown systems, different terminal costs, a general POMDP, or a zero-mean initialization with external exploratory actions. The all-policy growth threshold studied in the main text is a separate result. The constants are not asserted uniform as parameters approach degeneracy. The numerical root finder is not interval arithmetic.

The bounded-corrector lemma states sufficient analytic hypotheses and proves its conclusion; it does not assert that every persistence model satisfies them. For the present control problem every hypothesis is checked in Section C.7. The critical cost result is a matching growth order. Section C.9 fixes the plant and cost and varies only the observation-noise variance in a local critical window. Its functional limit and precise expectation concern the logarithmic mean and its conditional drift deficit. The corresponding control-cost statement is the comparison (74), not an exact prefactor. No uniform convergence for unbounded window parameters is claimed.

Literature comparisons are restricted to the sources actually inspected. The relevant parts of the [DKW23] preprint were inspected; the entire 2025 published edition and the full text of [MPW17] were not obtained. For [MPW17], the publisher's original preface and contents establish the methodological antecedent, but do not permit an exhaustive comparison of its individual lemmas. Neither unavailable text is used as an unverified proof premise. Standard Gaussian identities, the source model and source logarithmic method are attributed explicitly.

## References for Appendix C

- **[SCJ25]** Yahya Sattar, Sunmook Choi, Yassir Jedra, Maryam Fazel and Sarah Dean. *Sub-optimality of the Separation Principle for Quadratic Control from Bilinear Observations*. arXiv:2504.11555v2 (2025). [https://arxiv.org/pdf/2504.11555](https://arxiv.org/pdf/2504.11555). Equation (2.1), Definition 1, Section 2.2 and Lemma 1 give the model, action timing and Gaussian filter; the inspected source is the author preprint.
- **[MZ26]** Leo Maynard-Zhang, Sunmook Choi, Yahya Sattar, Yassir Jedra, Sarah Dean and Maryam Fazel. *Performance Gaps Between Open-Loop, Certainty-Equivalent, and Optimal Control Under Action-Dependent Observations*. arXiv:2610.33412v1, 24 October 2026. [https://arxiv.org/abs/2610.33412](https://arxiv.org/abs/2610.33412). Reference for the scalar formulation, CE and open-loop comparison, exact decompositions and prior sufficient regions; Appendix F contains the existing logarithmic argument. The earlier model and filtering source is [SCJ25].
- **[W14]** Andreas Winkelbauer. *Moments and Absolute Moments of the Normal Distribution*. arXiv:1209.4340v2, 2014. [https://arxiv.org/abs/1209.4340](https://arxiv.org/abs/1209.4340). Classical Gaussian power moments and their special-function representation.
- **[P15]** Steven E. Pav. *Moments of the log non-central chi-square distribution*. arXiv:1503.06266v1, 2015. [https://arxiv.org/abs/1503.06266](https://arxiv.org/abs/1503.06266). Logarithmic moments and the Poisson-mixture calculation, also cited by [MZ26].
- **[DLMF]** NIST Digital Library of Mathematical Functions, §13.9, Zeros of Kummer Functions. [https://dlmf.nist.gov/13.9](https://dlmf.nist.gov/13.9). Classical zero counts imply the one-minimum geometry used here; Lemmas 6–7 give an elementary proof.
- **[HNC21]** Alexandru Hening, Dang H. Nguyen and Peter Chesson. *A general theory of coexistence and extinction for stochastic ecological communities*. Journal of Mathematical Biology 82, 56 (2021). [https://doi.org/10.1007/s00285-021-01606-1](https://doi.org/10.1007/s00285-021-01606-1). General stochastic-persistence and extinction theory, used for comparison rather than as a substitute for the critical proof.
- **[NS20]** Dang H. Nguyen and Edouard Strickler. *A method to deal with the critical case in stochastic population dynamics*. SIAM Journal on Applied Mathematics 80 (2020). [https://doi.org/10.1137/20M131134X](https://doi.org/10.1137/20M131134X). Critical boundary behavior is an existing subject; the finite-horizon expected cost and its growth order require the separate verification above.
- **[LW17]** Chak Hei Lo and Andrew R. Wade. *Non-homogeneous random walks on a half strip with generalized Lamperti drifts*. Markov Processes and Related Fields 23 (2017), 125–146; arXiv:1512.04242v2. [https://arxiv.org/abs/1512.04242](https://arxiv.org/abs/1512.04242). A finite internal-state drift correction and recurrence/return-time theory; the present continuous variance and horizon arrays are not asserted to be a direct special case.
- **[MPW17]** Mikhail Menshikov, Serguei Popov and Andrew Wade. *Non-homogeneous Random Walks: Lyapunov Function Methods for Near-Critical Stochastic Systems*. Cambridge University Press, 2017. [https://doi.org/10.1017/9781139208468](https://doi.org/10.1017/9781139208468). Methodological comparison based on the inspected publisher preface and contents; full-text access limitation disclosed above.
- **[DKW23]** Denis Denisov, Dmitry Korshunov and Vitali Wachtel. *At the Edge of Criticality: Markov Chains with Asymptotically Zero Drift*. arXiv:1612.01592v2, 2023. [https://arxiv.org/abs/1612.01592](https://arxiv.org/abs/1612.01592). Relevant one-dimensional time-homogeneous recurrence and return-time theory; a direct application to the scalar projection of (9) is not assumed.

- **[BBE97]** Martine Babillot, Philippe Bougerol and Laure Elie. *The random difference equation X_n=A_n X_{n-1}+B_n in the critical case*. Annals of Probability 25(1) (1997), 478–493. [https://doi.org/10.1214/aop/1024404297](https://doi.org/10.1214/aop/1024404297). Theorem 4.1 and Corollary 4.2(iii) provide critical cumulative-reward and Brownian-maximum limits for an iid affine recursion. Relevant original-paper pages were inspected through an OCR mirror when the publisher access was blocked.
- **[HW11]** Pawel Hitczenko and Jacek Wesolowski. *Renorming divergent perpetuities*. Bernoulli 17(3) (2011), 880–894. [https://doi.org/10.3150/10-BEJ297](https://doi.org/10.3150/10-BEJ297); [https://arxiv.org/abs/1107.2753](https://arxiv.org/abs/1107.2753). Theorem 3(i) is an antecedent for a logarithmic half-normal limit in a positive iid affine model.
- **[IPS16]** Alexander Iksanov, Andrey Pilipenko and Igor Samoilenko. *Functional limit theorems for the maxima of perturbed random walks and divergent perpetuities in the M1-topology*. arXiv:1610.06312v1 (2016). [https://arxiv.org/abs/1610.06312](https://arxiv.org/abs/1610.06312). Comparisons refer to Theorem 1.9 and Remark 1.5 of this inspected preprint; logarithmic maximum approximations and array extensions already have antecedents here.
- **[KW07]** Weining Kang and Ruth J. Williams. *An invariance principle for semimartingale reflecting Brownian motions in domains with piecewise smooth boundaries*. Annals of Applied Probability 17(2) (2007), 741–779. [https://doi.org/10.1214/105051606000000899](https://doi.org/10.1214/105051606000000899); [https://mathweb.ucsd.edu/~williams/invariance/kangwilliamsfinal.pdf](https://mathweb.ucsd.edu/~williams/invariance/kangwilliamsfinal.pdf). Assumption 4.1 and Theorem 4.3 are a general perturbed-reflection antecedent.
- **[Whitt07]** Ward Whitt. *Proofs of the martingale FCLT*. Probability Surveys 4 (2007), 268–302. [https://doi.org/10.1214/07-PS122](https://doi.org/10.1214/07-PS122); [https://arxiv.org/abs/0712.1929](https://arxiv.org/abs/0712.1929). Theorem 2.1(ii) is the standard martingale limit theorem used in Lemma 17, with its jump and bracket conditions explicitly verified.
- **[Privault26]** Nicolas Privault. *Maximum of Brownian motion*, Chapter 10 of *Introduction to Stochastic Finance with Market Examples*, author-hosted version of 2 May 2026. [https://personal.ntu.edu.sg/nprivault/MA5182/maximum-brownian-motion.pdf](https://personal.ntu.edu.sg/nprivault/MA5182/maximum-brownian-motion.pdf). Proposition 10.4 supplies the classical maximum distribution; its expectation is integrated explicitly in (68)–(69).


## Appendix D. Exact value thresholds with inactive nonlinear sensors

This appendix strengthens Theorem M1 by replacing its uniform information nondegeneracy assumption (M5) with aggregate moment balances. Lemma N1 proves a scalar finite-experiment lifting principle with explicit constants; Appendix E develops a multidimensional extension. The resulting threshold extends Theorem A1 to continuous nonlinear sensing amplitudes that may vanish on entire action regions. Equations (N1)–(N64) and the numbered results in this appendix are local to Appendix D.

### D.1 Model and finite-horizon identities

Let \(|a|<1\), \(W>0\), \(\bar V=W/(1-a^2)\), and consider the observed state

\[
m_{t+1}=am_t+bu_t+\sqrt{F(V_t,u_t)}\,\xi_{t+1},\qquad
V_{t+1}=a^2V_t+W-F(V_t,u_t),
\tag{N1}
\]

initially \((m_0,V_0)=(\mu,\bar V)\). The innovations are iid, independent of the past, with mean zero and variance one. They need not be symmetric or Gaussian. Throughout the profitable-block argument, assume only that \(F\) is continuous and

\[
0\le F(V,u)\le a^2V,
\qquad (V,u)\in[W,\bar V]\times\mathbb R.
\tag{N2}
\]

In particular,

\[
W\le V_t\le\bar V,\quad
0\le F_t\le F_{\max}:=a^2\bar V,\quad
\delta_{t+1}=a^2\delta_t+F_t,
\quad \delta_t:=\bar V-V_t\ge0.
\tag{N3}
\]

The expected stage cost is

\[
g(m,V,u)=Q(m^2+V)+Ru^2+2Smu,
\quad R>0,\quad Q-S^2/R>0.
\tag{N4}
\]

For \(n\) stages and zero terminal cost, let \(J_n^{\mathrm{OL}}\) be the optimal deterministic open-loop cost, and \(J_n^\star\) the infimum over all adapted finite-cost policies. Randomized open-loop controls cannot improve this deterministic minimum, since their conditional deterministic-input costs are averaged. Write

\[
P_0=0,\quad N_j=R+b^2P_{j-1},\quad
k_j=-\frac{S+abP_{j-1}}{N_j},\quad
P_j=Q+a^2P_{j-1}-N_jk_j^2.
\tag{N5}
\]

For actual time \(t\), abbreviate \(N_t^{(n)}=N_{n-t}\), \(k_t^{(n)}=k_{n-t}\), and \(B_t^{(n)}=N_t^{(n)}(k_t^{(n)})^2\). Define

\[
\Gamma_n^{(n)}=0,\qquad
\Gamma_t^{(n)}=B_t^{(n)}+a^2\Gamma_{t+1}^{(n)}.
\tag{N6}
\]

The superscript \((n)\) is suppressed below. Let \(P,N,k,d=a+bk\) be the stationary Riccati limits, so \(|d|<1\), and let

\[
A=1-a^2,\qquad \Gamma=\frac{Nk^2}{A}.
\tag{N7}
\]

The information term cancels in the total second moment:

\[
\mathbb E[m_{t+1}^2+V_{t+1}\mid\mathcal H_t]
=(am_t+bu_t)^2+a^2V_t+W.
\tag{N8}
\]

Consequently the square completion in Lemma A3 and Appendix A yields

\[
J_n^{\mathrm{OL}}=nQ\bar V+P_n\mu^2,
\tag{N9}
\]

\[
J_n^{\mathrm{OL}}-J_n(\pi)
=\mathbb E\sum_{t=0}^{n-1}r_t,
\qquad
r_t:=\Gamma_{t+1}F_t-N_t(u_t-k_tm_t)^2.
\tag{N10}
\]

Equation (N10) is an exact whole-horizon identity. On every CE stage, meaning \(u_t=k_tm_t\), its reward is nonnegative, including the final stage where \(\Gamma_n=0\). No mixed reward and no terminal cost will be introduced.

### D.2 A profitable finite experiment implies linear advantage

**Lemma N1 (scalar profitable-block lifting).** Suppose \(k\ne0\), so \(\Gamma>0\). Assume there is a fixed finite experiment of length \(L\), using admissible controls, whose expected stationary reward

\[
\mathbb E\sum_{j=0}^{L-1}
\left[\Gamma F(V_j,u_j)-N(u_j-km_j)^2\right]
\tag{N11}
\]

is strictly positive from \((m_0,V_0)=(0,\bar V)\). Assume also the following local robustness, which is verified below for the probe followed by fixed linear feedback used here: the finite-experiment reward is continuous in its initial state and in the finite vector of Riccati coefficients, and the experiment's state and action second moments are uniformly bounded when its initial state belongs to a sufficiently small fixed neighborhood of \((0,\bar V)\). In particular its conditional endpoint second moment is uniformly bounded. The within-block rule is fixed and can be restarted using fresh future innovations.

Then there exist finite-horizon adapted policies \(\pi_n\) and constants \(c>0,C<\infty\), independent of \(n\), such that

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)\ge cn-C.
\tag{N12}
\]

Thus \(J_n^{\mathrm{OL}}-J_n^\star=\Theta(n)\). Neither a positive lower bound on \(F\) away from \(u=0\), nor a global bound \(F\le\eta u^2\), is required for this lifting lemma.

#### D.2.1 A uniform block and a terminal exclusion

Continuity, strict positivity, and convergence of the Riccati coefficients give fixed numbers \(r>0\), \(g_0>0\), and a fixed integer \(K\ge1\) such that every complete block begun in

\[
\mathcal M_r=\{m^2\le r,\ 0\le\delta\le r\}
\tag{N13}
\]

has conditional expected reward at least \(g_0\), provided all its stages precede the last \(K\) stages. Its conditional endpoint second moment is at most a fixed \(C_B<\infty\). Enlarge \(K\) if necessary so that throughout this bulk region

\[
\Gamma_{t+1}\ge\Gamma/2,\qquad
|a+bk_t|\le\bar d<1,
\qquad b_0:=1-\bar d^2>0.
\tag{N14}
\]

For a horizon \(n\), put \(H=n-K\). If \(H< L\), use CE throughout. Otherwise, whenever no block is active, \(t\le H-L\), and the state belongs to \(\mathcal M_r\), start and finish one whole length-\(L\) block. At all other stages use the true finite-horizon CE control. Every started block ends by time \(H\). In particular, there is no unfinished block to discard at the cutoff.

Let \(M\) be the number of starts, let \(Y\) be the union of the complete block stage intervals, and let

\[
\mathcal C=\{0,\ldots,H-1\}\setminus Y
\tag{N15}
\]

be the CE stages in the bulk. The indicator \(1_{\{t\in\mathcal C\}}\) is \(\mathcal H_t\)-measurable: whether a block is active, and whether one is started now, are known before choosing \(u_t\) and seeing \(\xi_{t+1}\).

#### D.2.2 Summing conditional bounds at random starts

No unbounded stopping theorem is needed. Write \(A_t\) for the event that a block starts at deterministic time \(t\); this is \(\mathcal H_t\)-measurable. The iid future innovations and the prescribed within-block rule imply

\[
\mathbb E\left[
1_{A_t}\sum_{j=t}^{t+L-1}r_j
\right]\ge g_0\mathbb P(A_t),
\qquad
\mathbb E[1_{A_t}m_{t+L}^2]\le C_B\mathbb P(A_t).
\tag{N16}
\]

Summing these finitely many deterministic-time identities gives

\[
\mathbb E\sum_{t\in Y}r_t\ge g_0\mathbb EM,
\qquad
\mathbb E\sum_{\text{blocks}}m_{\mathrm{end}}^2\le C_B\mathbb EM.
\tag{N17}
\]

All summands are integrable: the local moment condition covers every block, and CE has a uniformly bounded finite-horizon gain. The cap (N2) then propagates finite second moments through every finite CE segment. For the concrete controller used below, all actions are a fixed probe, a fixed linear feedback, or CE, so the same conclusion also follows directly by induction. This justifies all finite sum and expectation interchanges in the proof.

#### D.2.3 CE energy balance on the random set

On a CE stage in the bulk,

\[
\mathbb E[m_{t+1}^2-m_t^2\mid\mathcal H_t]
=( (a+bk_t)^2-1)m_t^2+F_t
\le-b_0m_t^2+F_t.
\tag{N18}
\]

Multiply by the predictable indicator of \(\mathcal C\), take expectations, and sum. Pathwise telescoping over the complete blocks gives the exact identity

\[
-\sum_{t\in\mathcal C}(m_{t+1}^2-m_t^2)
=\mu^2-m_H^2+
\sum_{\text{blocks}}(m_{\mathrm{end}}^2-m_{\mathrm{start}}^2).
\tag{N19}
\]

Discarding the nonpositive terms on the right and using (N17) yields

\[
b_0\mathbb E\sum_{t\in\mathcal C}m_t^2
\le\mu^2+C_B\mathbb EM+
\mathbb E\sum_{t\in\mathcal C}F_t.
\tag{N20}
\]

This is the key replacement for a pointwise positive information bound: a prolonged CE episode with large mean must spend initial/block-injected mean energy or acquire information.

#### D.2.4 Variance-deficit balance and coverage

Since \(\delta_0=0\), summing (N3) over the entire bulk gives, pathwise,

\[
A\sum_{t=0}^{H-1}\delta_t
=\sum_{t=0}^{H-1}F_t-\delta_H
\le\sum_{t\in\mathcal C}F_t+L F_{\max}M.
\tag{N21}
\]

Thus time spent with a large deficit is also controlled by accumulated information, including the information created in the experiments.

Let \(I=\{0,\ldots,H-L\}\), so \(|I|=H-L+1\). Every stage in \(I\setminus Y\) uses CE and is outside \(\mathcal M_r\), since otherwise a block would start there. Therefore \(m_t^2+\delta_t>r\) at such a stage, and

\[
|I|\le LM+\frac1r\sum_{t\in\mathcal C}(m_t^2+\delta_t).
\tag{N22}
\]

Taking expectations and applying (N20)–(N21) gives

\[
|I|\le C_M\mathbb EM+C_F\mathbb E\sum_{t\in\mathcal C}F_t
+\frac{\mu^2}{b_0r},
\tag{N23}
\]

with the explicit positive constants

\[
C_M=L+\frac{C_B}{b_0r}+\frac{L F_{\max}}{Ar},
\qquad
C_F=\frac1{b_0r}+\frac1{Ar}.
\tag{N24}
\]

Only bounded information injection and the stable mean/deficit drifts were used. In particular, (N23) still holds if \(F\) is identically zero on large or disconnected regions of the state-action space.

#### D.2.5 Completing the reward bound

Every nonblock stage, including every terminal-stage exclusion, uses CE and has nonnegative reward in (N10). Equations (N14), (N17), and (N23) therefore give

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)
\ge g_0\mathbb EM+\frac\Gamma2
\mathbb E\sum_{t\in\mathcal C}F_t
\ge c\left(|I|-\frac{\mu^2}{b_0r}\right),
\tag{N25}
\]

where

\[
c=\min\left\{\frac{g_0}{C_M},\frac{\Gamma}{2C_F}\right\}>0.
\tag{N26}
\]

For the finitely many short horizons, CE throughout has nonnegative advantage. Increasing the constant in (N12) therefore proves it for every \(n\). Positive definiteness gives \(J_n^\star\ge0\), while (N9) is \(O(n)\), proving the asserted \(\Theta(n)\) optimal advantage. In fact completing the stage cost as

\[
g=Q(m+S u/Q)^2+(R-S^2/Q)u^2+QV\ge QW
\tag{N27}
\]

gives the sharper generic upper bound \(J_n^{\mathrm{OL}}-J_n^\star\le nQ(\bar V-W)+P\mu^2\). This finishes Lemma N1.

### D.3 The exact local-slope threshold without uniform information nondegeneracy

In addition to (N1)–(N4), assume, for some finite \(\eta\ge0\),

\[
F(V,u)\le\eta u^2,
\qquad
\frac{F(V,u)}{u^2}\longrightarrow\eta
\quad\text{as }(V,u)\to(\bar V,0),\ u\ne0.
\tag{N28}
\]

The limit is joint in both arguments. There is **no** lower bound on \(F\) outside this limiting neighborhood. Put

\[
B=1-d^2,\quad E=1-ad,\quad D=1+d^2-2ad,
\qquad q=\eta k^2,\qquad
q_\star=\frac{(1-a^2)(1-d^2)^2}{4(1-ad)^2}.
\tag{N29}
\]

All of \(A,B,E,D\) are positive.

**Theorem N2 (threshold with inactive sensing regions).** Under (N1)–(N4) and (N28), for every fixed initial mean \(\mu\),

\[
q\le q_\star\ \Longrightarrow\
0\le J_n^{\mathrm{OL}}-J_n^\star=O(1),
\qquad
q>q_\star\ \Longrightarrow\
J_n^{\mathrm{OL}}-J_n^\star=\Theta(n).
\tag{N30}
\]

#### D.3.1 The all-policy upper bound

The converse in Theorem A1 and Theorem M1 uses only the global upper inequality in (N28), the two conditional moment identities, and nonnegative stage cost. For \(k\ne0\), define

\[
p=\frac{Nk^2 B}{AB+2(d-a)^2}>0,
\qquad \ell_\star=\frac{2kE}{D},\qquad
\eta_\star=q_\star/k^2,
\qquad \kappa=\frac{Nk^2+Ap}{\ell_\star^2}>0.
\tag{N31}
\]

With \(r=\Gamma F-N(u-km)^2\), the exact quadratic identity used in the proof of Theorem A1 is

\[
r+p\mathbb E[m'^2-m^2\mid\mathcal H]
=-\kappa(u-\ell_\star m)^2
-(\Gamma+p)(\eta_\star u^2-F).
\tag{N32}
\]

For \(q\le q_\star\), its right side is nonpositive for every state and action. The relative stage-cost identity is

\[
g-Q\bar V
=-r-P\mathbb E\Delta m^2+(P+\Gamma)\Delta\delta.
\tag{N33}
\]

To handle the possibly adverse mean endpoint, reserve a fixed tail of \(K_0\) stages with \(P_{K_0}>P-p\). The finite-horizon square completion gives, for every adapted continuation,

\[
J_{\mathrm{tail}}\ge
P_{K_0}\mathbb E(m_h^2+V_h)+W\sum_{j=0}^{K_0-1}P_j,
\quad h=n-K_0.
\tag{N34}
\]

Combining (N32)–(N34) leaves nonnegative coefficients of both \(\mathbb Em_h^2\) and \(\mathbb E\delta_h\), yielding a horizon-uniform bound on the advantage for all finite-cost policies. This proof does not suppose uniform terminal moments under arbitrary policies, existence of an optimal policy, or an invariant distribution.

#### D.3.2 The profitable block and asymmetric innovations

When \(q>q_\star\), one has \(k\ne0\) and \(\eta>0\). Use the fixed experiment of Lemma A4, with the moment-state interpretation in Theorem M1: \(u_0=\varepsilon>0\), followed by \(u_j=\ell_\star m_j\) for \(1\le j< L\). Write

\[
D_\star=a+b\ell_\star,\qquad
\rho=D_\star^2+\eta\ell_\star^2
=1+(q-q_\star)(\ell_\star/k)^2>1.
\tag{N35}
\]

The identities \(|D_\star|<1\) and

\[
N(\ell_\star-k)^2=\Gamma(1-D_\star^2)
\tag{N36}
\]

are algebraic and do not depend on the sensing function. For a block started at \((0,\bar V)\), the joint slope assumption and the same innovations give

\[
m_1/\varepsilon\to X_1=b+\sqrt\eta\,\xi_1,
\quad
m_{j+1}/\varepsilon\to
X_{j+1}=D_\star X_j+\sqrt\eta\,|\ell_\star X_j|\,\xi_{j+1}.
\tag{N37}
\]

The absolute value must be retained for asymmetric innovations. Conditional centering and unit variance nevertheless imply

\[
\mathbb EX_j^2=(b^2+\eta)\rho^{j-1}.
\tag{N38}
\]

For each fixed finite \(L\), the global inequality in (N28) provides the squared integrable product majorant

\[
|m_1|/\varepsilon\le |b|+\sqrt\eta|\xi_1|,
\qquad
|m_{j+1}|/\varepsilon\le
(|D_\star|+\sqrt\eta|\ell_\star||\xi_{j+1}|)
|m_j|/\varepsilon.
\tag{N39}
\]

Independence and finite second moments suffice. Thus the pathwise limits also yield limits of the expected squared means and reward. Identity (N36) gives the exact finite-block telescope

\[
R_L(\varepsilon)
=\Gamma\mathbb Em_L^2-(N+\Gamma b^2)\varepsilon^2,
\tag{N40}
\]

and hence

\[
\lim_{\varepsilon\downarrow0}
\frac{R_L(\varepsilon)}{\varepsilon^2}
=\Gamma(b^2+\eta)\rho^{L-1}-(N+\Gamma b^2).
\tag{N41}
\]

First select a fixed finite \(L\) making the last expression positive, then a fixed sufficiently small \(\varepsilon>0\). This produces a strictly profitable experiment; no limit interchanging \(L\to\infty\) and \(\varepsilon\to0\) is involved.

For completeness, the local robustness required by Lemma N1 also follows without (M5). The cap in (N2), continuity of \(F\), and continuity of its nonnegative square root imply pathwise continuity of each fixed finite experiment in its initial state. On compact initial-state sets, each \(|m_j|\) is dominated by a constant plus a finite weighted sum of \(|\xi_i|\). Its square is integrable. The reward is a bounded information term minus a quadratic control deviation, so dominated convergence proves continuity in the initial state and finite coefficient vector. Furthermore, for starts in (N13),

\[
\mathbb E[m_1^2\mid\mathcal H_0]
\le M_1:=(|a|\sqrt r+|b\varepsilon|)^2+F_{\max},
\]

\[
\mathbb E[m_L^2\mid\mathcal H_0]
\le D_\star^{2(L-1)}M_1+
F_{\max}\sum_{j=0}^{L-2}D_\star^{2j}
\le M_1+\frac{F_{\max}}{1-D_\star^2}=:C_B.
\tag{N42}
\]

For \(L=1\), use the first inequality alone. Lemma N1 proves the supercritical side of (N30), with no (M5).

#### D.3.3 Degenerate cases

If \(a=0\), the cap forces \(F\equiv0\); if \(\eta=0\), global domination does the same. In either case \(\delta_t=0\) from the specified initial condition, so the alternative square-completion identity

\[
J_n^{\mathrm{OL}}-J_n(\pi)
=\mathbb E\sum_t[B_t\delta_t-N_t(u_t-k_tm_t)^2]
\tag{N43}
\]

shows that the optimal advantage is exactly zero.

If \(k=0\), one must not divide by \(k\) in (N31). A direct finite-horizon lower bound obtained from (N8) is

\[
J_n(\pi)\ge P_n(\mu^2+\bar V)+W\sum_{j=0}^{n-1}P_j.
\]

Consequently,

\[
0\le J_n^{\mathrm{OL}}-J_n^\star
\le\bar V\sum_{j=1}^{n}N_jk_j^2=O(1),
\tag{N44}
\]

because the finite-horizon gains converge geometrically to zero. This argument needs only (N2), not (N28), and therefore also covers the physical sensor counterexamples whenever the cost parameters instead give \(k=0\).

The case \(b=0\) is included without division by \(b\). Then \(d=a\), \(q_\star=(1-a^2)/4\), and \(\ell_\star=2k\). The cases \(d=0\) and \(\mu=0\) need no modification. No density, irreducibility, symmetry, finite fourth moment, or return-time expectation is assumed in the generic class.

### D.4 Exact Gaussian filters with fading or inactive sensors

Consider the physical partially observed system

\[
x_{t+1}=ax_t+bu_t+w_t,\qquad
y_t=g(u_t)x_t+z_t,
\tag{N45}
\]

where \(w_t\sim N(0,W)\), \(z_t\sim N(0,Z)\), \(Z>0\), and the initial state is \(N(\mu,\bar V)\). All primitive noises are mutually independent, and the action is chosen from the past before \(y_t\) is observed. The function \(g\) is continuous. Its dependence on the known chosen action can be nonlinear; the observation remains linear in the unknown state.

Inductively, conditional on the preobservation history, \(x_t\) is Gaussian with mean \(m_t\) and variance \(V_t\). The known coefficient \(g(u_t)\) gives the exact Gaussian update

\[
m_{t+1}=am_t+bu_t+
\frac{aV_tg(u_t)}{\sqrt{Z+V_tg(u_t)^2}}\,G_{t+1},
\]

\[
V_{t+1}=a^2V_t+W-
\frac{a^2V_t^2g(u_t)^2}{Z+V_tg(u_t)^2},
\qquad
F(V,u)=\frac{a^2V^2g(u)^2}{Z+Vg(u)^2}.
\tag{N46}
\]

Here the normalized observation innovations are iid standard Gaussian relative to the observation history: their conditional distribution is standard Gaussian at every step. Multiplying each by the past-measurable sign of \(ag(u_t)\), taking sign one when the coefficient is zero, gives (N1) with a nonnegative square-root coefficient. This sign replacement uses Gaussian symmetry and is not made for the generic asymmetric innovation class.

Assume

\[
\frac{g(u)}u\to c\quad(u\to0,\ u\ne0),
\qquad |g(u)|\le |c u|\quad(u\in\mathbb R).
\tag{N47}
\]

Then \(g(0)=0\), (N2) holds, and

\[
F(V,u)\le\frac{a^2c^2\bar V^2}{Z}u^2,
\qquad
\frac{F(V,u)}{u^2}\to
\eta:=\frac{a^2c^2\bar V^2}{Z}
\quad\text{jointly as }(V,u)\to(\bar V,0).
\tag{N48}
\]

Thus the exact all-policy boundary is again (N29)–(N30), with

\[
q=\frac{a^2c^2k^2\bar V^2}{Z}.
\tag{N49}
\]

This is a genuine family of Gaussian Bayesian filtering problems, not merely an abstract moment-state realization. For every \(U>0\), it includes

\[
g(u)=cu\exp(-u^2/U^2),
\qquad
g(u)=cu(1-u^2/U^2)_+.
\tag{N50}
\]

The first sensor fades to zero at large action magnitudes; the second is exactly inactive for \(|u|\ge U\). Both violate the former global positive lower-information assumption (M5). More generally, (N47) permits continuous attenuation with additional zero sets. No monotonicity of \(F\) in \(|u|\), or positivity away from zero, enters Lemma N1.

If \(c=0\) under (N47), its envelope forces \(g\equiv0\), so the exact-zero branch above applies. If \(a=0\), information about \(x_t\) arriving after the choice of \(u_t\) does not enter the next state's conditional mean, and (N46) again has \(F=0\). The stationary-gain case \(k=0\) is covered by (N44), for arbitrary continuous \(g\), regardless of (N47).

### D.5 Explicit physical counterexamples without global domination

Removing (M5) is valid. Removing the global envelope in (N28) or (N47) while retaining a threshold based only on the local slope is not valid in general. The following examples also quantify linear improvement, without simulation.

Take

\[
a=\tfrac12,\quad b=0,\quad W=\tfrac34,\quad Z=1,
\quad Q=R=1,\quad S=\tfrac12,\quad \mu=0.
\tag{N51}
\]

The stage cost is positive definite. Direct substitution gives

\[
\bar V=1,\quad P=1,\quad N=1,\quad k=-\tfrac12,
\quad d=\tfrac12,\quad\Gamma=\tfrac13,
\quad q_\star=\tfrac3{16}.
\tag{N52}
\]

#### D.5.1 A zero-local-slope sensor

Let \(g(u)=1000u^3\). It is continuous and has local slope \(c=0\), so the local parameter is \(q=0\). Nevertheless, at \((m,V)=(0,1)\), a one-stage probe \(u=1/10\) has \(g(u)=1\),

\[
F(1,1/10)=\frac18,\qquad
\Gamma F-N(u-km)^2
=\frac1{24}-\frac1{100}=\frac{19}{600}>0.
\tag{N53}
\]

The profitable-block lemma already proves \(\Theta(n)\) advantage. The following rational certificate makes this conclusion entirely explicit.

For these parameters, every horizon has \(N_t=1\), \(k_t=-1/2\), and

\[
\Gamma_{t+1}=\frac13(1-4^{-(n-t-1)})\ge\frac14
\quad\text{for }t\le n-2.
\tag{N54}
\]

Use a one-stage block, probing \(1/10\) whenever \(t\le n-2\), \(m_t^2\le1/100\), and \(\delta_t\le1/100\); use CE otherwise. On that neighborhood, \(V\ge99/100\), and at the probe

\[
F(V,1/10)=\frac{V^2}{4(1+V)}\ge\frac{9801}{79600},
\quad
(1/10+m/2)^2\le\frac9{400}.
\]

Hence the actual finite-horizon one-stage reward is at least

\[
g_0=\frac14\frac{9801}{79600}-\frac9{400}
=\frac{2637}{318400}>0.
\tag{N55}
\]

Here \(L=K=1\), \(r=1/100\), \(A=b_0=3/4\), \(F_{\max}=1/4\), and a valid conditional block endpoint bound is

\[
C_B=\tfrac14r+F_{\max}=\frac{101}{400}.
\]

Therefore (N24) gives \(C_M=68\), \(C_F=800/3\). Using the sharper bulk information-reward floor \(1/4\) from (N54), rather than \(\Gamma/2\), equations (N23)–(N25) yield

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)
\ge\min\left\{\frac{g_0}{68},\frac{1/4}{800/3}\right\}(n-1)
=\frac{2637}{21651200}(n-1).
\tag{N56}
\]

Since \(J_n^{\mathrm{OL}}=n\) and (N27) gives \(J_n^\star\ge3n/4\), we have for every \(n\ge1\)

\[
\frac{2637}{21651200}(n-1)
\le J_n^{\mathrm{OL}}-J_n^\star\le\frac n4.
\tag{N57}
\]

Thus zero local sensing slope does not imply bounded optimal advantage in the absence of global domination.

#### D.5.2 The failure also occurs at a positive subcritical local slope

To avoid relying on a zero-slope degeneracy, retain (N51) and take

\[
g(u)=u+1000u^3.
\tag{N58}
\]

Now \(c=1\), \(\eta=1/4\), and the local parameter is

\[
q=\eta k^2=\frac1{16}<\frac3{16}=q_\star.
\]

At the same probe, \(g(1/10)=11/10\), and

\[
F(1,1/10)=\frac{121}{884},\qquad
\Gamma F-\frac1{100}=\frac{1181}{33150}>0.
\tag{N59}
\]

For fixed positive \(V\), (N46) is increasing in \(g(u)^2\), so the neighborhood reward bound (N55) remains valid at this probe. The same endpoint and information-cap bounds also remain valid. Therefore the very same policy and explicit two-sided estimate (N57) apply. This is a continuous physical Gaussian sensor with strictly positive subcritical local slope and nevertheless linear optimal advantage.

These examples establish that global domination cannot simply be deleted from the claimed universal local-threshold theorem. They do not assert that the envelope is a logically necessary condition for the threshold to hold in every individual model.

### D.6 A fixed local threshold does not give a uniform positive rate

Fix the plant, costs, observation noise variance, and a nonzero local sensing slope \(c\) for which \(q>q_\star\). For every \(U>0\), consider the continuous sensor

\[
g_U(u)=cu(1-u^2/U^2)_+.
\tag{N60}
\]

Let \(I_n(U)=J_n^{\mathrm{OL}}-J_n^\star(U)\) and \(v_U=\limsup_{n\to\infty}I_n(U)/n\). The local slope \(c\), and hence \(\eta=a^2c^2\bar V^2/Z\), \(q=\eta k^2\), and \(q_\star\), are independent of \(U\).

**Proposition N3 (vanishing rates at fixed supercritical slope).** For every fixed \(U>0\), \(I_n(U)=\Theta(n)\), but

\[
I_n(U)\le\frac{4\eta U^2}{27}\sum_{t=0}^{n-1}\Gamma_{t+1}^{(n)},
\qquad
0< v_U\le\frac{4\Gamma\eta U^2}{27}.
\tag{N61}
\]

In particular, \(v_U\to0\) as \(U\downarrow0\), despite the common strictly supercritical local parameter.

**Proof.** For \(x=u^2/U^2\in[0,1]\),

\[
\frac4{27}-x(1-x)^2
=(x-\tfrac13)^2(\tfrac43-x)\ge0.
\tag{N62}
\]

Outside that interval \(g_U(u)=0\). Equality in the upper bound is attained at \(|u|=U/\sqrt3\), so \(|g_U(u)|^2\le4c^2U^2/27\) for every action. The exact Gaussian filtering formula (N46) consequently gives

\[
F_U(V,u)\le\frac{a^2\bar V^2}{Z}|g_U(u)|^2
\le\frac{4\eta U^2}{27}.
\tag{N63}
\]

Dropping the nonpositive control-deviation term in (N10) proves the finite-horizon bound in (N61), uniformly over all adapted policies. No existence of an optimal policy is required to take the supremum of the advantage.

For the asymptotic statement, write \(\gamma_0=0\), \(\gamma_j=N_jk_j^2+a^2\gamma_{j-1}\), so \(\Gamma_{t+1}^{(n)}=\gamma_{n-t-1}\). Since \(N_jk_j^2\to Nk^2\) and \(a^2<1\), this stable scalar recursion gives \(\gamma_j\to\Gamma=Nk^2/(1-a^2)\). Cesàro averaging yields

\[
\frac1n\sum_{t=0}^{n-1}\Gamma_{t+1}^{(n)}
=\frac1n\sum_{j=0}^{n-1}\gamma_j\longrightarrow\Gamma.
\tag{N64}
\]

Dividing the finite-horizon bound by \(n\) proves the upper rate bound. Theorem N2 applies to each fixed \(U>0\), giving a positive linear lower bound and hence \(v_U>0\). Together the bounds imply \(v_U\to0\). Thus the threshold is uniform over the stated sensing class, while a strictly positive lower rate cannot be chosen uniformly over its response shapes. \(\square\)

### D.7 Scope and relation to previous results

The argument proves an implication from a robust finite profitable experiment to positive linear value, using mean and variance-deficit occupation balances. In the scalar class (N1)–(N4), (N28), it removes global information nondegeneracy and thereby covers exact Gaussian sensors that fade or vanish at large actions. The converse still rests on global domination by the same boundary slope. The explicit superlinear-sensor examples show why that remaining restriction has mathematical content.

The result does not identify the exact optimal policy, the optimal linear-rate constant, existence of an average-cost limit, an invariant distribution, or a matching onset exponent. The near-critical upper bound in Corollary A6 continues to apply under (N28), since its proof uses no lower bound on information gain. The constants and proof in this appendix are scalar; Appendix E treats a multidimensional finite-experiment lifting principle. No arbitrary non-Gaussian physical observation law is identified with the abstract moment-state model.

The bilinear Gaussian belief equations already appear in [SCJ25, Section 2 and Lemma 1]. The exact advantage decomposition and finite-probe construction with near-zero triggering used here follow [MZ26, Appendices D and G]. Its Appendix G.4 contains the scalar expression \(q_\star\) in a different sufficient-threshold comparison. The sharp matching certificate and optimized finite feedback block are proved in Theorem A1 and Lemma A4. The present extension is the aggregate occupation proof without pointwise information positivity, its nonlinear physical sensing class, and the explicit failure examples for an unqualified local-slope criterion.

The rational parameters, probe rewards, neighborhood bounds, terminal exclusion, and explicit rate in Section D.5 admit exact arithmetic verification, as does the polynomial identity (N62). Such finite algebraic verification checks the numerical certificate; the probabilistic lifting statement follows from the proof of Lemma N1.


## Appendix E. Profitable finite experiments in vector Gaussian control

This appendix gives a sufficient lifting theorem for an arbitrary-dimensional physical Gaussian system with continuous action-dependent observation matrices. A strictly profitable finite experiment, together with a positive definite information-value Gramian, yields an improvement proportional to the horizon. The argument does not require a pointwise lower bound on information gain away from zero and allows open regions of completely uninformative controls. It does not supply a general procedure for finding the profitable experiment or a necessary-and-sufficient matrix threshold. All matrix symbols and equation labels (E1) onward are local to this appendix.

### E.1. Physical model and the precise claim

Let the state, control, and observation dimensions be \(d,p,r\). Consider the actual Gaussian system

\[
x_{t+1}=Ax_t+Bu_t+w_t,\qquad y_t=C(u_t)x_t+z_t,
\tag{E1}
\]

where \(A\in\mathbb R^{d\times d}\) is Schur stable, \(B\in\mathbb R^{d\times p}\), and

\[
C:\mathbb R^p\longrightarrow\mathbb R^{r\times d}
\]

is any continuous matrix-valued function. The independent noises satisfy \(w_t\sim N(0,W)\), \(z_t\sim N(0,Z)\), with \(W\succ0\), \(Z\succ0\), and are independent over time and of the initial state. Set

\[
\bar\Sigma=A\bar\Sigma A^\top+W,\qquad
x_0\sim N(\mu,\bar\Sigma).
\tag{E2}
\]

The action is selected before observing the current \(y_t\). Write \(\mathcal H_t\) for its pre-action information. A causal controller knows the prior belief \((m_t,\Sigma_t)\) given the previous observations and controls; independent private randomization, if used, is included in its information before the action. The expected stage cost is induced by

\[
\ell(x,u)=x^\top Qx+2x^\top Su+u^\top Ru,
\qquad
\begin{pmatrix}Q&S\\S^\top&R\end{pmatrix}\succ0.
\tag{E3}
\]

There is zero terminal cost. Write \(J_n(\pi)\) for the cost of \(n\) stages, \(J_n^{\mathrm{OL}}\) for the optimal deterministic open-loop cost, and

\[
I_n(\mu)=J_n^{\mathrm{OL}}-\inf_\pi J_n(\pi).
\tag{E4}
\]

Infinite-cost policies do not affect the infimum. No assertion about attainment of the infimum is required.

Let \(P,N,K,D\) be the limiting full-state LQ coefficients,

\[
N=R+B^\top PB,\qquad
K=-N^{-1}(B^\top PA+S^\top),\qquad D=A+BK,
\]

\[
P=Q+A^\top PA-K^\top NK.
\tag{E5}
\]

Under the stated assumptions, these coefficients exist and \(D\) is Schur stable; a proof from the finite Riccati sequence is given below. Define

\[
H=K^\top NK,\qquad
\Gamma=A^\top\Gamma A+H
=\sum_{j\ge0}(A^\top)^j H A^j.
\tag{E6}
\]

The theorem assumes

\[
\boxed{\Gamma\succ0.}
\tag{E7}
\]

This is a substantive assumption, not an automatic consequence of positive definite stage cost. It is equivalent to observability of \((A,K)\): the equality

\[
v^\top\Gamma v=\sum_{j\ge0}\|N^{1/2}KA^jv\|^2
\]

shows the equivalence directly. The usual finite observability test follows from the Cayley–Hamilton theorem.

For a belief and action, define the information gain matrix

\[
F(\Sigma,u)=
A\Sigma C(u)^\top\bigl(Z+C(u)\Sigma C(u)^\top\bigr)^{-1}
C(u)\Sigma A^\top.
\tag{E8}
\]

Its stationary-coefficient net reward is

\[
\mathcal R(m,\Sigma,u)
=\operatorname{Tr}(\Gamma F(\Sigma,u))
-(u-Km)^\top N(u-Km).
\tag{E9}
\]

#### Definition: a profitable finite experiment

Fix an integer \(L\ge1\) and continuous feedback maps

\[
\psi_j:\mathbb R^d\times\mathcal S\longrightarrow\mathbb R^p,
\qquad j=0,\ldots,L-1,
\quad
\mathcal S=\{\Sigma:W\preceq\Sigma\preceq\bar\Sigma\}.
\]

Assume at most linear growth, uniformly on the covariance domain:

\[
\|\psi_j(m,\Sigma)\|\le c_\psi(1+\|m\|)
\quad\text{for every }j,m,\Sigma.
\tag{E10}
\]

Run \(u_j=\psi_j(m_j,\Sigma_j)\) for these \(L\) stages from exactly \((m_0,\Sigma_0)=(0,\bar\Sigma)\), with the true physical observation model (E1). It is a profitable experiment if

\[
\varepsilon_{\mathrm{exp}}
:=\mathbb E_{(0,\bar\Sigma)}
\sum_{j=0}^{L-1}\mathcal R(m_j,\Sigma_j,u_j)>0.
\tag{E11}
\]

The controls and block length are fixed; neither depends on the eventual global horizon.

#### Theorem E1. Profitable-experiment lifting

Under (E1)–(E7), suppose a profitable experiment satisfying (E10)–(E11) exists. Then, for every fixed initial mean \(\mu\), there are deterministic, history-adapted policies \(\pi_n\) and constants \(c>0,C_\mu<\infty\), independent of \(n\), such that

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)\ge cn-C_\mu.
\tag{E12}
\]

Consequently \(I_n(\mu)=\Theta(n)\). The policy executes the fixed experiment whenever the belief is sufficiently close to \((0,\bar\Sigma)\) and a complete block fits before a fixed terminal layer; at all other stages it uses the true finite-horizon CE action.

There is no assumption that \(F\) is positive away from zero, monotone in the action, or lower bounded by a multiple of the control magnitude. In particular, entire open sets of actions may produce no observation. No recurrence, invariant measure, density lower bound, or independence between different experiment blocks is assumed.

### E.2. Exact Gaussian belief dynamics and bounded covariance

Condition on the controller's pre-action information. The conditional state is Gaussian by induction: the chosen action is known under that conditioning, so the current observation is linear with the known matrix \(C(u)\). Put

\[
S_y=Z+C(u)\Sigma C(u)^\top\succ0.
\]

Gaussian conditioning followed by prediction gives

\[
m'=Am+Bu+A\Sigma C(u)^\top S_y^{-1}(y-C(u)m),
\]

\[
\Sigma'=A\Sigma A^\top+W-F(\Sigma,u).
\tag{E13}
\]

Equivalently, in law and with independent standard Gaussian innovations \(\xi\in\mathbb R^r\),

\[
m'=Am+Bu+G(\Sigma,u)\xi,
\qquad
G(\Sigma,u)=A\Sigma C(u)^\top S_y^{-1/2},
\quad GG^\top=F.
\tag{E14}
\]

The normalized innovation has the same standard Gaussian conditional law at every history, which proves its independence from the past; iteration yields independent innovations. Formula (E14) is only a convenient representation for proving continuity and moments. The implemented controller needs only its actual filtered belief and no extra randomness.

The posterior covariance before prediction is

\[
\Sigma-\Sigma C(u)^\top S_y^{-1}C(u)\Sigma
=\bigl(\Sigma^{-1}+C(u)^\top Z^{-1}C(u)\bigr)^{-1}\succ0.
\]

It follows that

\[
0\preceq F(\Sigma,u)\preceq A\Sigma A^\top,
\qquad
W\preceq\Sigma_t\preceq\bar\Sigma,
\tag{E15}
\]

and, writing \(E_t=\bar\Sigma-\Sigma_t\succeq0\),

\[
E_{t+1}=AE_tA^\top+F_t,\qquad E_0=0.
\tag{E16}
\]

In particular,

\[
\operatorname{Tr}F_t\le f_{\max}:=\operatorname{Tr}(A\bar\Sigma A^\top)<\infty.
\tag{E17}
\]

Both \(F\) and \(G\) are continuous, because \(C\) is continuous and \(S_y\) remains positive definite. No growth condition on \(C(u)\) is needed: (E17) gives a uniform bound on the norm of \(G\). Raw observations may have large unconditional moments when \(C\) grows rapidly; the proof uses the normalized innovations and the bounded conditional covariance gain, not such raw observation moments.

### E.3. Riccati coefficients and the exact finite-horizon reward

For a horizon of \(n\) stages, set \(P_n=0\) and, backward for \(t=n-1,\ldots,0\),

\[
N_t=R+B^\top P_{t+1}B,\qquad
K_t=-N_t^{-1}(B^\top P_{t+1}A+S^\top),
\]

\[
H_t=K_t^\top N_tK_t,\qquad
P_t=Q+A^\top P_{t+1}A-H_t.
\tag{E18}
\]

As the number of stages remaining tends to infinity, these coefficients converge to (E5). One direct proof defines the finite-horizon deterministic full-state LQ value matrices by increasing remaining horizon. They are monotone in the positive semidefinite order, because all stage costs are nonnegative, and are bounded above by the zero-control Gramian \(\sum_{j\ge0}(A^\top)^jQA^j\). They therefore converge to a solution \(P\succ0\) of (E5), with positivity already following from \(Q-SR^{-1}S^\top\succ0\). The Riccati identity gives

\[
P-D^\top PD
=\begin{pmatrix}I\\K\end{pmatrix}^{\!\top}
\begin{pmatrix}Q&S\\S^\top&R\end{pmatrix}
\begin{pmatrix}I\\K\end{pmatrix}\succ0,
\tag{E19}
\]

so \(D\) is Schur stable. Continuity of the formulas yields convergence and uniform boundedness of \(N_t,K_t,H_t\).

For deterministic controls, the unconditional state covariance remains \(\bar\Sigma\). Thus the optimal open-loop cost is

\[
J_n^{\mathrm{OL}}=n\operatorname{Tr}(Q\bar\Sigma)+\mu^\top P_0\mu.
\tag{E20}
\]

Randomized open-loop controls independent of the plant cannot lower this deterministic minimum: condition on their random seed and apply the same deterministic quadratic optimization.

The conditional cost is

\[
g(m,\Sigma,u)=m^\top Qm+\operatorname{Tr}(Q\Sigma)
+2m^\top Su+u^\top Ru.
\]

The information terms cancel in the total next-state second moment:

\[
\mathbb E[m'^\top Tm'+\operatorname{Tr}(T\Sigma')\mid m,\Sigma,u]
=(Am+Bu)^\top T(Am+Bu)
+\operatorname{Tr}\bigl(T(A\Sigma A^\top+W)\bigr)
\tag{E21}
\]

for every symmetric \(T\). Completing squares with \(T=P_{t+1}\) gives the exact one-stage identity

\[
\begin{aligned}
&g_t+\mathbb E[m_{t+1}^\top P_{t+1}m_{t+1}
+\operatorname{Tr}(P_{t+1}\Sigma_{t+1})\mid\mathcal H_t]
-m_t^\top P_tm_t-\operatorname{Tr}(P_t\Sigma_t)\\
&\hspace{1cm}=(u_t-K_tm_t)^\top N_t(u_t-K_tm_t)
+\operatorname{Tr}(H_t\Sigma_t)+\operatorname{Tr}(P_{t+1}W).
\end{aligned}
\tag{E22}
\]

Summing, and using (E2) and (E20), yields

\[
J_n^{\mathrm{OL}}-J_n(\pi)
=\sum_{t=0}^{n-1}\mathbb E\left[
\operatorname{Tr}(H_tE_t)-(u_t-K_tm_t)^\top N_t(u_t-K_tm_t)
\right].
\tag{E23}
\]

Define \(\Gamma_n=0\) and

\[
\Gamma_t=H_t+A^\top\Gamma_{t+1}A.
\tag{E24}
\]

Equation (E16), together with \(E_0=0\) and \(\Gamma_n=0\), telescopes (E23) into

\[
\boxed{
J_n^{\mathrm{OL}}-J_n(\pi)
=\mathbb E\sum_{t=0}^{n-1}r_t,
\qquad
r_t=\operatorname{Tr}(\Gamma_{t+1}F_t)
-(u_t-K_tm_t)^\top N_t(u_t-K_tm_t).
}
\tag{E25}
\]

This formula includes the last stage correctly: its information coefficient is \(\Gamma_n=0\). No terminal cost or stationary-gain approximation has been added.

Because \(A\) is Schur stable and the \(H_t\) are uniformly bounded, the finite series

\[
\Gamma_{t+1}=\sum_{j=0}^{n-t-2}(A^\top)^jH_{t+1+j}A^j
\]

converges to \(\Gamma\) as the remaining horizon tends to infinity. This follows by dominated convergence using \(\sum_j\|A^j\|^2<\infty\); a quantitative convergence rate is unnecessary here.

### E.4. A fixed neighborhood with uniformly profitable blocks

Let \(X\succ0\) and \(Y\succ0\) solve

\[
X-D^\top XD=I,\qquad Y-A^\top YA=I.
\tag{E26}
\]

They exist by Schur stability. All norms below are Euclidean vector norms or spectral matrix norms.

The expected reward and the endpoint second moment of a fixed experiment are continuous in its initial belief, and the reward is continuous in the finite vector of coefficient triples \((N_t,K_t,\Gamma_{t+1})\) used to evaluate it. To justify this assertion fully, couple the experiments with the same finite Gaussian sequence in (E14). The state recursion and each \(\psi_j\) are continuous. From (E10), (E17), and \(\|G\|\le\sqrt{f_{\max}}\),

\[
\|m_{j+1}\|\le
(\|A\|+\|B\|c_\psi)\|m_j\|+\|B\|c_\psi
+\sqrt{f_{\max}}\,\|\xi_{j+1}\|.
\tag{E27}
\]

Iteration over the fixed finite length supplies a square-integrable majorant, uniform on compact initial-mean sets and all valid initial covariances. The covariance state lies in the compact set \(\mathcal S\). Rewards are bounded by a fixed multiple of \(1+\|m_j\|^2\) on compact coefficient sets. Dominated convergence therefore gives continuity of the expected reward and a uniform endpoint moment bound. This also proves finite cost for every finite horizon of the eventual hybrid policy, since it alternates such controls with uniformly bounded CE gains.

Starting from the strictly positive value (E11), choose constants

\[
r>0,\qquad g>0,\qquad C_X<\infty,
\tag{E28}
\]

and a fixed terminal exclusion length \(K_0\ge1\), such that every full block beginning in

\[
\mathcal M_r=\{(m,\Sigma):\|m\|^2\le r,
\operatorname{Tr}(\bar\Sigma-\Sigma)\le r\}
\tag{E29}
\]

and lying wholly before the last \(K_0\) stages satisfies, conditionally on its starting history,

\[
\mathbb E\left[\sum_{j=0}^{L-1}r_{t+j}\mid\mathcal H_t\right]\ge g,
\qquad
\mathbb E[m_{t+L}^\top Xm_{t+L}\mid\mathcal H_t]\le C_X.
\tag{E30}
\]

The same \(K_0\) may be increased so that throughout this bulk region

\[
D_t^\top XD_t-X\preceq-\tfrac12 I,
\qquad D_t=A+BK_t,
\qquad \Gamma_{t+1}\succeq\gamma I
\tag{E31}
\]

for some fixed \(\gamma>0\), using convergence to \(D\) and (E7). All constants are independent of the total horizon. Condition (E31) is exactly where positive definiteness of \(\Gamma\) enters the proof.

If useful, let \(B_F\) be any uniform conditional upper bound on the total information trace in a block starting in \(\mathcal M_r\):

\[
\mathbb E\left[\sum_{j=0}^{L-1}\operatorname{Tr}F_{t+j}\mid\mathcal H_t\right]\le B_F.
\tag{E32}
\]

The universal choice \(B_F=L f_{\max}\) always works; particular experiments may have a smaller bound.

### E.5. The policy and two energy accounts

Fix a horizon \(n\ge K_0\) and let \(h=n-K_0\). All experiment blocks must finish by time \(h\); the stages \(t=h,\ldots,n-1\) use CE. At any stage \(t< h\) when no block is active, start the experiment if the current belief lies in \(\mathcal M_r\) and \(t+L\le h\). Otherwise use \(u_t=K_tm_t\). During a block, use its prescribed sequence \(\psi_0,\ldots,\psi_{L-1}\).

Let \(M\) be the random number of blocks, \(\mathcal Y\subset\{0,\ldots,h-1\}\) their disjoint union of stages, and \(\mathcal C=\{0,\ldots,h-1\}\setminus\mathcal Y\) the CE stages in the bulk. Every block is complete and \(|\mathcal Y|=LM\). The decision that a stage is in \(\mathcal C\), or is a block start, is measurable before that stage's innovation. Define the aggregate CE information

\[
S_F=\mathbb E\sum_{t\in\mathcal C}\operatorname{Tr}F_t.
\tag{E33}
\]

Every sum in the next two estimates is restricted to this same deterministic bulk interval. Thus no information acquired in the terminal layer is mistakenly charged against a nonexistent lower bound on \(\Gamma_{t+1}\).

#### Lemma E2. CE mean-energy bound with block endpoint charges

On a CE stage, (E14) and (E31) give

\[
\mathbb E[m_{t+1}^\top Xm_{t+1}-m_t^\top Xm_t\mid\mathcal H_t]
\le-\tfrac12\|m_t\|^2+\|X\|\operatorname{Tr}F_t.
\tag{E34}
\]

The following telescoping identity holds pathwise, despite the random block locations:

\[
\begin{aligned}
\sum_{t\in\mathcal C}
\bigl(m_t^\top Xm_t-m_{t+1}^\top Xm_{t+1}\bigr)
={}&\mu^\top X\mu-m_h^\top Xm_h\\
&+\sum_{\text{blocks }[\tau,\tau+L)}
\bigl(m_{\tau+L}^\top Xm_{\tau+L}-m_\tau^\top Xm_\tau\bigr).
\end{aligned}
\tag{E35}
\]

Drop the two types of nonpositive terms on the right, multiply (E34) by each predictable CE indicator, and sum expectations. Bound the block endpoint terms using (E30). This gives

\[
\boxed{
\mathbb E\sum_{t\in\mathcal C}\|m_t\|^2
\le2\mu^\top X\mu+2C_X\mathbb EM+2\|X\|S_F.
}
\tag{E36}
\]

There is no optional-stopping assumption hidden in the endpoint step. For each deterministic possible start time \(t\), multiply the conditional bound in (E30) by the indicator that a block starts at \(t\), take expectations, and sum over the finitely many possible times. This proves the bound \(C_X\mathbb EM\) without independence among blocks.

#### Lemma E3. Deficit-energy bound

Equations (E16) and (E26) give, pathwise,

\[
\operatorname{Tr}(YE_{t+1})-\operatorname{Tr}(YE_t)
=-\operatorname{Tr}E_t+\operatorname{Tr}(YF_t).
\]

Since \(E_0=0\), \(E_h\succeq0\), and \(Y\succ0\),

\[
\sum_{t=0}^{h-1}\operatorname{Tr}E_t
\le\|Y\|\sum_{t=0}^{h-1}\operatorname{Tr}F_t.
\]

Split into CE and experiment stages and use (E32), again by summing deterministic start indicators. Therefore

\[
\boxed{
\mathbb E\sum_{t=0}^{h-1}\operatorname{Tr}E_t
\le\|Y\|\bigl(S_F+B_F\mathbb EM\bigr).
}
\tag{E37}
\]

Neither lemma uses any positive pointwise lower bound on \(F\).

### E.6. Occupation count and proof of Theorem E1

The set of eligible block-start stages is

\[
\mathcal I=\{0,\ldots,h-L\},
\qquad |\mathcal I|=(h-L+1)_+.
\tag{E38}
\]

If \(t\in\mathcal I\setminus\mathcal Y\), then the state cannot belong to \(\mathcal M_r\), because otherwise the policy would start a block at that stage. Thus

\[
1\le\frac{\|m_t\|^2+\operatorname{Tr}E_t}{r}
\quad\text{on }\{t\in\mathcal I\setminus\mathcal Y\}.
\]

Counting covered stages by \(|\mathcal Y|=LM\), taking expectations, and applying (E36)–(E37), yields

\[
(h-L+1)_+
\le A_M\mathbb EM+A_F S_F+\frac{2\mu^\top X\mu}{r},
\tag{E39}
\]

where the explicit finite coefficients are

\[
A_M=L+\frac{2C_X+\|Y\|B_F}{r},
\qquad
A_F=\frac{2\|X\|+\|Y\|}{r}.
\tag{E40}
\]

Both are strictly positive. This is the replacement for the earlier pointwise nondegeneracy argument: the time spent outside the trigger set is controlled by the aggregate information and the number of profitable experiment blocks.

By (E30), the total expected reward of experiment stages is at least \(g\mathbb EM\). On a CE stage in the bulk, (E25) and (E31) give reward at least \(\gamma\operatorname{Tr}F_t\). Every terminal CE stage has a nonnegative reward because \(\Gamma_{t+1}\succeq0\). Consequently,

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)
\ge g\mathbb EM+\gamma S_F\ge0.
\tag{E41}
\]

Set \(c=\min\{g/A_M,\gamma/A_F\}>0\). Combining (E39)–(E41),

\[
J_n^{\mathrm{OL}}-J_n(\pi_n)
\ge c\left[(n-K_0-L+1)_+-\frac{2\mu^\top X\mu}{r}\right]_+.
\tag{E42}
\]

For the finitely many horizons \(n< K_0\), take CE; the exact reward identity shows its advantage is nonnegative. Equation (E42) implies (E12) after absorbing a fixed constant. Finally, (E20), boundedness of the finite Riccati matrices, and nonnegativity of all policy costs give \(I_n(\mu)=O(n)\). The lower bound transfers to the infimum over all policies, completing \(\Theta(n)\). \(\square\)

### E.7. An action-coupled two-dimensional sensing example with explicit bounds

Take state, control, and observation dimensions all equal to two, and set

\[
A=\tfrac12I_2,\quad B=I_2,\quad
W=\tfrac34I_2,\quad Z=\tfrac14I_2,\quad
Q=\tfrac7{20}I_2,\quad R=I_2,\quad S=\tfrac12I_2.
\tag{E43}
\]

The stage-cost block is positive definite because \(Q-SR^{-1}S^\top=I_2/10\). Here

\[
\bar\Sigma=I_2,\quad P=\tfrac1{10}I_2,\quad N=\tfrac{11}{10}I_2,
\quad K=-\tfrac12I_2,\quad D=0,\quad\Gamma=\tfrac{11}{30}I_2\succ0.
\tag{E44}
\]

Define a compactly supported sensing window and an action-dependent rotation by

\[
g(v)=\bigl(1-400(v-\tfrac1{10})^2\bigr)_+,
\qquad
\mathsf R(\theta)=
\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},
\]

\[
C(u)=\operatorname{diag}\bigl(g(u_1),g(u_2)\bigr)
\mathsf R(u_1+2u_2).
\tag{E45}
\]

This is a continuous physical Gaussian observation matrix. Sensing is absent whenever both control components lie outside \((1/20,3/20)\), including an entire neighborhood of zero and unbounded open regions of large controls. The information need not increase with control magnitude.

The action-dependent rotation introduces actual sensing coupling that no fixed state coordinate change can remove throughout the action family. To verify this precisely, restrict to \(u_2=0\) and \(u_1\in(1/20,3/20)\). The information matrices \(C(u)^\top Z^{-1}C(u)\) have rank one and their nonzero covector directions rotate continuously with \(u_1\). A fixed invertible state coordinate change preserves distinct one-dimensional covector subspaces. It cannot send three distinct such directions into the only two coordinate axes, as would be required to make every rank-one information matrix diagonal. Thus the example is not merely a fixed rotation of independent scalar sensors. No claim is made that a single example characterizes every possible matrix coupling.

#### E.7.1. One profitable probe

Use the single-stage experiment

\[
L=1,\qquad u^\circ=(1/10,0)^\top.
\tag{E46}
\]

It is constant, hence continuous and of at most linear growth. At this action, \(C(u^\circ)\) has one nonzero row \(v^\top\), where \(v\) is a unit vector; its other row is zero. Starting from \((m,\Sigma)=(0,I_2)\),

\[
F(I_2,u^\circ)=\tfrac15vv^\top,\qquad
\operatorname{Tr}F=\tfrac15.
\]

Its stationary-coefficient reward is the strictly positive rational number

\[
\operatorname{Tr}(\Gamma F)-(u^\circ)^\top Nu^\circ
=\frac{11}{30}\frac15-\frac{11}{10}\frac1{100}
=\frac{187}{3000}>0.
\tag{E47}
\]

This experiment is established directly; no matrix threshold conjecture or small-action information slope is used. Indeed, the observation matrix vanishes on a neighborhood of zero action.

#### E.7.2. Uniform constants for the actual zero-terminal-cost horizon

For this model, every finite-horizon CE gain is exactly \(K_t=-I_2/2\), including the last stage. The finite value matrix is \(I_2/10\) whenever at least one stage remains, because its Riccati map sends every scalar matrix \(pI_2\) to \(I_2/10\). Therefore

\[
I_2\preceq N_t\preceq\tfrac{11}{10}I_2,
\qquad D_t=0,
\qquad \Gamma_{t+1}\succeq\tfrac14I_2\quad(t\le n-2).
\tag{E48}
\]

The last bound follows from the first nonzero term \(H_{t+1}=N_{t+1}/4\) in its finite Lyapunov sum. Hence one terminal CE stage suffices: \(K_0=1\), with \(\gamma=1/4\).

Use the explicit trigger radius

\[
r=\frac1{100},\qquad
\|m\|^2\le r,\quad \operatorname{Tr}(I_2-\Sigma)\le r.
\tag{E49}
\]

At a probe, write \(s=v^\top\Sigma v\). The exact rank-one update gives

\[
\operatorname{Tr}F(\Sigma,u^\circ)
=\frac{(1/4)v^\top\Sigma^2v}{1/4+s}.
\tag{E50}
\]

Since \(0\preceq I_2-\Sigma\) has trace at most \(1/100\), one has \((99/100)I_2\preceq\Sigma\preceq I_2\). Thus

\[
\operatorname{Tr}F(\Sigma,u^\circ)
\ge\frac15\left(\frac{99}{100}\right)^2
=\frac{9801}{50000}.
\tag{E51}
\]

For an upper bound valid at every allowable covariance, use \(\Sigma^2\preceq\Sigma\), giving

\[
\operatorname{Tr}F(\Sigma,u^\circ)
\le\frac{(1/4)s}{1/4+s}\le\frac15.
\tag{E52}
\]

Equations (E48)–(E51) and \(\|m\|\le1/10\) show that this single-stage experiment has actual finite-horizon reward, at every eligible trigger,

\[
r_t\ge
\frac14\frac{9801}{50000}
-\frac{11}{10}\left(\frac1{10}+\frac12\frac1{10}\right)^2
=\frac{4851}{200000}
=:g>0.
\tag{E53}
\]

This is a pointwise bound on the conditional reward at the probe action; it does not impose a lower bound on the sensor at other actions.

Here \(X=I_2\), \(Y=4I_2/3\). The endpoint energy and block information constants may be taken as

\[
\mathbb E\|m'\|^2
=\|\tfrac12m+u^\circ\|^2+\operatorname{Tr}F
\le\left(\frac3{20}\right)^2+\frac15
=\frac{89}{400}=:C_X,
\qquad B_F=\frac15.
\tag{E54}
\]

The general occupation bound therefore has the explicit coefficients

\[
A_M=1+\frac{2(89/400)+(4/3)(1/5)}{1/100}
=\frac{433}{6},
\qquad
A_F=\frac{2+4/3}{1/100}=\frac{1000}{3}.
\tag{E55}
\]

Both reward coefficients dominate these occupation costs at rate \(1/3000\), since

\[
g-\frac{A_M}{3000}=\frac{359}{1800000}>0,
\qquad
\gamma-\frac{A_F}{3000}=\frac5{36}>0.
\tag{E56}
\]

The experiment has length one, so every bulk stage \(t\le n-2\) is an eligible start; no additional final block-length stage is lost. For every \(n\ge1\), the resulting deterministic policy satisfies

\[
I_n(\mu)\ge
\frac{\bigl[n-1-200\|\mu\|^2\bigr]_+}{3000}.
\tag{E57}
\]

For \(\mu=0\), the upper bound can also be explicit. Optimal open-loop cost is \(7n/10\). The first expected stage cost of any policy is at least \(7/10\), while every later stage has expected cost at least

\[
\operatorname{Tr}(QW)=\frac{21}{40},
\]

because the mean/action quadratic form is nonnegative and \(\Sigma_t\succeq W\). Hence

\[
\boxed{
\frac{n-1}{3000}\le I_n(0)\le\frac7{40}(n-1),\qquad n\ge1.
}
\tag{E58}
\]

These are rigorous bounds, not an exact optimal average-cost constant.

Finally, CE alone remains at \((m_t,u_t,\Sigma_t)=(0,0,I_2)\) from \(\mu=0\), because \(C(0)=0\). Its improvement over open loop is therefore exactly zero at every horizon. The explicit experiment policy gives positive linear improvement in a two-dimensional physical Gaussian model with open sensing blind regions and action-dependent sensor orientation.

### E.8. Scope and relation to the scalar construction

- **Positive experiment is an assumption of the theorem.** Apart from the explicit example above, the lifting theorem does not prove that a candidate experiment exists or that any matrix algebraic condition is sufficient to find one. It is not a necessary-and-sufficient criterion for arbitrary vector sensing models.
- **\(\Gamma\succ0\) is not automatic.** It provides a common positive price for \(\operatorname{Tr}F\), which is needed to pay for the two energy accounts. If \(\Gamma\) is singular, this proof does not establish the result. Positive definiteness is not claimed to be necessary for linear improvement in every system; for example, one may append an independent irrelevant component to a profitable subsystem and obtain a singular \(\Gamma\) without losing that subsystem's advantage.
- **No information means no profitable experiment.** If \(F\equiv0\), every reward in (E9) is nonpositive, so the premise fails. This covers \(A=0\), \(C\equiv0\), and other cases in which the sensed component has no predictive covariance gain. A conclusion is not inferred in these vacuous cases.
- **Degenerate sensing and actuation are permitted where the stated hypotheses hold.** The proof never divides by \(A,B,K\), or by \(F\). Singular \(A\), rank-deficient observation matrices, or \(B=0\) do not themselves invalidate it. In all such cases (E7) and the positive-experiment premise must still be checked.
- **True finite-horizon and physical semantics are retained.** The covariance update is the actual Gaussian Bayesian filter for (E1), all controls precede the current observation, the initial covariance is exactly (E2), and the last stage has zero information coefficient in (E25). The policy does not reset the belief or treat distinct blocks as independent.
- **Relationship to the scalar construction.** The scalar probing argument in [MZ26] uses finite experiments, CE between experiments, exact advantage identities, and near-zero triggering. The vector mean/deficit occupation account (E36)–(E40) replaces a pointwise information lower bound with two aggregate energy estimates. The Gaussian matrix identities and random block sums are proved explicitly above.

For the scalar antecedent, see [MZ26, Proposition 5 and Appendix G]. The accompanying exact-arithmetic script verifies the concrete example's matrix identities, rotation-independent covariance trace, finite Riccati coefficients, and rational reward and occupation constants. The positive bounds do not rely on a Monte Carlo estimate.

- Verification script: `code/verify_vector_example.py`.
- Exact arithmetic output: `results/vector_example.json`.



## Appendix F. Average-cost limits and earlier quantitative bounds

This appendix retains the complete covariance-completion argument and its quantitative scalar consequences. Its weaker onset bounds are strengthened in Appendices G–H.

### F.1. The average-cost limit

Consider
\[
x_{t+1}=A x_t+B u_t+w_t,\qquad y_t=C(u_t)x_t+z_t .
\tag{F1}
\]
All dimensions are finite, $\operatorname{spr}(A) \lt  1$, and $C$ is a Borel map to finite real matrices of a fixed size. The independent Gaussian noises have positive definite fixed covariances $W,Z$. The action is chosen before $y_t$ using the observations through time $t-1$ and independent randomization. The stage cost $c(x,u)$ is a positive definite quadratic form of the pair $(x,u)$. Write $\bar V$ for the stationary covariance of the uncontrolled plant and assume $x_0\sim N(\mu,\bar V)$. Let $J_n(\mu)$ be the infimal expected total cost over $n$ stages, with zero terminal cost.

**Theorem F1.** The limit $J_\infty=\lim_{n\to\infty}J_n(\mu)/n$ exists and is independent of every fixed $\mu$. For each fixed $\mu$ there is a constant $K$ such that
\[
J_n(\mu)\ge nJ_\infty-K\sqrt n.
\tag{F2}
\]
There are policies which repeat a fixed-length finite experiment and achieve limiting upper expected average cost arbitrarily close to $J_\infty$.

### Covariance completion and exact reproduction

The pre-action Gaussian belief is $(m_t,V_t)$, because after conditioning on history and random seeds the current $C(u_t)$ is known. Standard Gaussian conditioning and prediction give $0\preceq V_t\preceq\bar V$ by induction: conditioning reduces covariance, and $A\bar V A^\top+W=\bar V$. At a block start with belief $(m,V)$, draw $G\sim N(0,\bar V-V)$ independently given the belief. The controller can do this with an independent standard Gaussian and the measurable positive square root. To imitate a designated reference policy with prior $N(\nu,\bar V)$, define the virtual state
\[
x'_t=x_t+A^t(G+\nu-m).
\tag{F3}
\]
Then $x'_0$ has the reference Gaussian law conditionally on the past, and $x'_t$ obeys (F1) with the same chosen controls and process noise. After observing $y_t$, the controller feeds the reference policy
\[
y'_t=y_t+C(u_t)A^t(G+\nu-m).
\]
This gives precisely the reference experiment's conditional joint law of states, actions and observations. The reference policy uses independent block randomization and observes only the virtual data. The shift uses a known matrix even when $C$ is discontinuous or vanishes.

Suppose the actual starting second moment is bounded by $M$, and the expected reference block cost is at most $K_0 n$. Stability gives $\|A^t\|\le K_1 r^t$ for fixed $r \lt  1$. Since $\mathbb E\|m\|^2\le M$ and $\mathbb E\|G\|^2\le\operatorname{tr}\bar V$, the expected sum over all times of squared state shifts is at most $K_2(M+1+\|\nu\|^2)$. For a fixed positive definite quadratic form, the change in the expected sum of costs is bounded by
\[
K_3\sqrt{M+1+\|\nu\|^2}\sqrt n+K_3(M+1+\|\nu\|^2)
\tag{F4}
\]
by expanding the form and applying Cauchy–Schwarz to the sum of cross terms. This bound does not require independence between the shifts and the virtual process.

### Trimming and repeating the experiment

Use a length-$n$ reference policy whose cost is at most $J_n(\nu)+1$, which is $O(n)$ by zero control. Among its final $\lceil\sqrt n\rceil$ pre-action times choose a deterministic $h$ with $\mathbb E\|x'_h\|^2\le K_4\sqrt n$, using positivity of the stage cost. Retain only the first $h$ controls; their total reference cost is at most $J_n(\nu)+1$. The virtual experiment gives an actual terminal second moment at most
\[
2K_4\sqrt n+K_5r^{2h}(M+1+\|\nu\|^2).
\]
Now take $R_n=O(\log(n+1))$ consecutive zero controls. Choose a fixed bound $M$ larger than $2\operatorname{tr}\bar V$ and the initial second moment. By stability, the constant in $R_n$ can be chosen so that the next-block second moment is at most $M$. Indeed after these zero controls the second moment is at most the displayed bound multiplied by $K_1^2r^{2R_n}$, plus $\operatorname{tr}\bar V$. The expected cost of the reset segment is $O(\sqrt n+R_n)$ by summing the geometric decay of the initial second moment and the stationary noise bound.

For each such fixed $n$, repeating the composed block uses $h+R_n=n+O(\sqrt n)$ stages per block and expected cost at most $J_n(\nu)+O(\sqrt n)$. A final incomplete block may be replaced by zero controls. Its expected cost is uniformly bounded for that fixed $n$, since the last complete reset has a bounded second moment. Therefore, for every fixed pair $\mu,\nu$,
\[
\limsup_{T\to\infty}J_T(\mu)/T
\le J_n(\nu)/n+O(n^{-1/2}).
\]
Taking a subsequence attaining the lower limit at $\nu=\mu$ proves existence and (F2). Applying the inequality to both pairs of distinct means proves independence of the mean. The repeated block policies give the approximation assertion.

### F.2. Earlier scalar quantitative bounds

Now $A=a$, $B=b$, and $C(u)=c u$ are scalar with $0 \lt  |a| \lt  1$. Hold the plant, cost and process noise fixed and vary only $c^2/Z$. Write the cost as $Qx^2+Ru^2+2Sxu$, with $Q,R>0$ and $QR>S^2$. Set $\bar V=W/(1-a^2)$. The stationary complete-information Riccati quantities are
\[
P=Q+a^2P-(abP+S)^2/(R+b^2P),\quad
N=R+b^2P,\quad k=-(abP+S)/N,\quad d=a+bk .
\]
Assume $k\ne0$. For $A_0=1-a^2$, $B_0=1-d^2$, $C_0=1-ad$, and $q=k^2 a^2 c^2\bar V^2/Z$, define
\[
q_*=\frac{A_0B_0^2}{4C_0^2},\quad
\Gamma=\frac{Nk^2}{A_0},\quad
p_*=\frac{Nk^2B_0}{A_0B_0+2(d-a)^2}.
\]
The asymptotic average improvement over open loop is $v(q)=Q\bar V-J_\infty$. In fact deterministic open-loop actions preserve variance $\bar V$ and their optimal mean cost with zero terminal cost is $P_n\mu^2=O(1)$.

**Theorem F2.** For $q\le q_*$, $v(q)=0$. For $q>q_*$,
\[
v(q)\le(\Gamma+p_*)a^2\bar V\,(1-\sqrt{q_*/q})^2.
\tag{F5}
\]
There exist fixed $e_0,C_1>0$ such that for $0 \lt  e=q-q_*\le e_0$,
\[
v(q)\ge e^{-C_1/e}.
\tag{F6}
\]
In particular a bound proportional to $q-q_*$ is not the limiting order of the optimal gain. These earlier bounds leave a gap; Appendices G and H close its logarithmic scale while retaining both inequalities here.

### Quadratic storage and exact saturation

With $\delta=\bar V-V$ and $\eta=q/k^2$, the variance reduction in the mean transition is
\[
F(V,u)=\frac{a^2c^2V^2u^2}{Z+c^2 V u^2},
\quad \delta'=a^2\delta+F,\quad
m'=am+bu+\sigma(V,u)G,\quad \sigma^2=F .
\]
Here $W\le V\le\bar V$, $G\sim N(0,1)$ independent of the past, and the sign of $\sigma$ may be chosen to be the sign of $u$. The stationary reward is $r(m,V,u)=\Gamma F-N(u-km)^2$. Completing the state-cost square and using $P+\Gamma=Q/A_0$ gives
\[
Q\bar V-\mathbb E[c(x,u)\mid m,V,u]
=r+\mathbb E[\Psi(m',V')-\Psi(m,V)],\qquad
\Psi=Pm^2-(P+\Gamma)\delta .
\tag{F7}
\]
For $H_0=A_0+(d-a)^2$, set $\ell_*=2k C_0/H_0$ and $\kappa=(Nk^2+A_0p_*)/\ell_*^2$. Direct expansion gives
\[
r+p_*\,\mathbb E[(m')^2-m^2]
=-\kappa(u-\ell_*m)^2+(\Gamma+p_*)(F-\eta_*u^2),\quad
\eta_*=q_*/k^2 .
\tag{F8}
\]
For verification, the coefficient of $m^2$ is $-Nk^2-A_0p_*$, the mixed coefficient is $2(Nk+p_*ab)$, and the $u^2$ coefficient after replacing $F$ by $\eta_*u^2$ is $p_*b^2-N+(\Gamma+p_*)\eta_*=-\kappa$. This is the critical quadratic identity from the scalar threshold analysis.

Since $F$ is increasing in $V$,
\[
F-\eta_*u^2\le \frac{\eta u^2}{1+(\eta/(a^2\bar V))u^2}-\eta_*u^2.
\]
For $q\le q_*$ its supremum is zero. Otherwise, putting $x=(\eta/(a^2\bar V))u^2$, the derivative in $x$ vanishes at $x=\sqrt{\eta/\eta_*}-1$. The maximum is $a^2\bar V(1-\sqrt{\eta_*/\eta})^2$. Let $D_q$ denote this maximum times $\Gamma+p_*$. Combining (F7)–(F8) bounds each stage improvement by $D_q$ plus the drift of $(P-p_*)m^2-(P+\Gamma)\delta$.

This bound can be summed uniformly over finite-cost controllers. Choose a fixed terminal length $K$ with the fully observed Riccati coefficient $P_K>P-p_*$, using $P_K\uparrow P$. Apply the drift bound up to time $n-K$. The remaining stages have cost at least $P_K\mathbb E x_{n-K}^2$ by the complete-information square completion. Hence the terminal mean term from the drift has nonnegative net coefficient in the lower bound on total cost. Initial terms and the $K$ stationary baseline stages contribute a fixed constant. The result is $J_n(\mu)\ge nQ\bar V-nD_q-O(1)$. Theorem F1 proves (F5) and the zero claim.

### Uniform finite experiments above the threshold

For $e=q-q_*>0$, choose a first deterministic probe of amplitude $h$ and then apply $u=\ell_*m$ for $L-1$ stages. Couple the mean to a quadratic linearization obtained by replacing $\sigma(V,u)$ with $\sqrt\eta u$ and starting at $m=0$, with the same Gaussian innovations. The identities
\[
(a+b\ell_*)^2+\eta_*\ell_*^2=1,\qquad
N(\ell_*-k)^2=\Gamma\eta_*\ell_*^2
\]
follow by substitution. The linearized second-moment multiplier is $\rho_e=1+\ell_*^2e/k^2$. Its first mean second moment is $(b^2+\eta)h^2$. Summing the probe reward and subsequent geometric sequence gives the linearized stationary total reward
\[
h^2\{\Gamma(b^2+\eta)\rho_e^{L-1}-(N+\Gamma b^2)\}.
\tag{F9}
\]
Choose $L=\lceil C_2/e\rceil+2$, with $C_2$ large enough that the brace is at least four for all sufficiently small $e$.

The error in (F9) can be controlled with constants uniform for $0 \lt  e\le e_0$. For every $V\in[W,\bar V]$ and real $u$,
\[
|\sigma(V,u)-\sqrt\eta u|\le K(\delta |u|+|u|^3),\qquad
|F(V,u)-\eta u^2|\le K(\delta u^2+u^4).
\tag{F10}
\]
These inequalities follow from the explicit saturating denominator and bounded $c^2/Z$ on the parameter interval. For $0 \lt  h\le1$, start the block with $|m_0|\le h^3$ and $\delta_0\le h^3$. Using $|\sigma|\le\sqrt\eta |u|$ and independent Gaussian innovations, Minkowski's inequality bounds every eighth-moment norm of the actual or linearized means and actions by $K_0^L h$, with $K_0>1$ uniform. The recursion for $\delta$ likewise bounds its fourth-moment norm by $K_0^L h^2$ after increasing $K_0$. Subtract the two mean recursions. By (F10) and Hölder, the nonlinear forcing has second-moment norm at most $K_0^L h^3$. The initial difference is also at most $h^3$, so a geometric iteration and a larger uniform base bound all mean errors in second-moment norm by $K_0^L h^3$. Comparing the quadratic rewards, and using $\|\delta u^2\|_1\le\|\delta\|_2\|u\|_4^2$, now bounds the difference between the expected actual sum of $r$ and (F9) by $K_0^L h^4$. Choose $h=\exp(-C_3 L)$ with $C_3$ large, making that error at most $h^2$.

For use on a finite horizon, let $N_{t,n},k_{t,n}$ be the usual zero-terminal-cost Riccati coefficients, $B_{t,n}=N_{t,n}k_{t,n}^2$ and $\Gamma_{t,n}=B_{t,n}+a^2\Gamma_{t+1,n}$ with $\Gamma_{n,n}=0$. These coefficients converge geometrically to their stationary values with the number of remaining stages. To check this, the scalar Riccati map is increasing from $P_0=0$, has derivative the squared closed-loop multiplier, and converges monotonically to the positive stable fixed point. The closed-loop squared multiplier is strictly below one near the fixed point. Smooth dependence of $N,k$ and the stable geometric sum for $\Gamma$ then give the same geometric error for those coefficients.

For any $0 \lt  \theta \lt  1$, finite-horizon square completion expresses the improvement over exact open loop as the sum of expected terms
\[
r_{t,\theta}=-N_{t,n}(u-k_{t,n}m)^2
+\theta\Gamma_{t+1,n}F+(1-\theta)B_{t,n}\delta .
\tag{F11}
\]
Indeed subtracting the optimal deterministic mean cost leaves the negative conditional-mean square plus $B_{t,n}\delta$, and summing $\delta'=a^2\delta+F$ replaces the latter by $\Gamma_{t+1,n}F$ because $\delta_0=0$ and $\Gamma_{n,n}=0$. The same conditional moment bounds on a block give $\mathbb E\sum(m^2+u^2+F+\delta)\le K_0^L h^2$ after adjusting the base. Consequently, choose $1-\theta=\exp(-C_4L)$ and a terminal exclusion of $K=\lceil C_5L\rceil$ stages. Each complete block outside this exclusion, started in $|m|\le h^3,\delta\le h^3$, has expected total (F11) at least $h^2$.

Run such a block whenever inactive and the start conditions hold and a full block fits before the terminal exclusion. At all other inactive stages choose the finite-horizon certainty-equivalent action $k_{t,n}m$. Its reward (F11) is nonnegative. At an inactive stage outside the terminal exclusion and with room for a block, it must violate one of the two start conditions. If $\delta>h^3$, reward there is at least $(1-\theta)C h^3$. If $|m|>h^3$, it is at least $C h^6$, since $V\ge W$, $|k_{t,n}|\ge |k|/2$, and $F$ is increasing in $V$ and $u^2$, uniformly in the stated range of $e$. Sum conditional expected rewards over disjoint block starts and over the remaining inactive stages. Deleting the final $K+L$ stages, the improvement per stage is at least the minimum of $h^2/L$, $(1-\theta)C h^3$, and $C h^6$. This is at least $\exp(-C_1/e)$ after increasing $C_1$. Theorem F1 permits taking the long-horizon limit, which proves (F6).

### F.3. Relation to previous results

In the scalar model the Gaussian filter, the stationary reward decomposition, the critical quadratic identity and the use of short finite experiments are established ingredients. The quantitative proof above uses the exact saturating denominator rather than dropping it at the critical square, and controls block lengths growing as the inverse distance to the threshold. Maynard-Zhang et al. study bounded and linear orders and constructive information thresholds for this action-dependent model. Sattar et al. give the bilinear Gaussian filter and certainty-equivalent limitations. [Maynard-Zhang et al., arXiv:2610.33412v1](https://arxiv.org/abs/2610.33412v1) [Sattar et al., arXiv:2504.11555v2](https://arxiv.org/abs/2504.11555v2)

The average-cost result concerns the limit of finite-horizon optima and policies obtained by repetition. It does not prove existence of a stationary optimizing policy or an average-cost optimality equation. Wu and Arapostathis treat controlled observation average-cost models and an LQG setting with separate sensor and plant decisions. Demirci, Kara and Yüksel prove average-cost optimality under contraction and regularity hypotheses for general partially observed models. The Gaussian covariance completion in (F3) dispenses with a uniform information or belief contraction assumption for this more structured linear plant, and permits unbounded state, action and cost. [Wu and Arapostathis, IEEE Transactions on Automatic Control, DOI 10.1109/TAC.2008.925817](https://doi.org/10.1109/TAC.2008.925817) [Demirci, Kara and Yüksel, SIAM Journal on Control and Optimization, DOI 10.1137/24M1643736](https://doi.org/10.1137/24M1643736)



## Appendix G. A bounded-gain construction at the inverse-square-root scale

### G.1. Constructive lower onset

Fix the scalar plant and positive definite quadratic stage cost of Section 1:

\[
x_{t+1}=a x_t+b u_t+w_t,\quad y_t=c u_t x_t+z_t,
\qquad 0\lt |a|\lt 1,
\]

with independent Gaussian noises of variances \(W,Z>0\), stage cost \(Qx^2+2Sxu+Ru^2\), \(Q,R>0\), \(QR>S^2\), and nonzero stationary full-information gain \(k\). Vary only \(c^2/Z\). Use the notation of Section 1

\[
\bar V=\frac{W}{1-a^2},\quad N=R+b^2P,\quad d=a+bk,
\quad A_0=1-a^2,\quad B_0=1-d^2,\quad C_0=1-ad,
\]
\[
\Gamma=\frac{Nk^2}{A_0},\quad
q_*=\frac{A_0B_0^2}{4C_0^2},\quad
\eta_*=\frac{q_*}{k^2},\quad \eta=\frac{a^2c^2\bar V^2}{Z},\quad
\epsilon=\eta-\eta_*.
\]

Then there are constants \(\epsilon_0,C>0\), depending only on the fixed plant, cost and noise scale, such that for every \(0\lt \epsilon\le\epsilon_0\),

\[
v(q_*+k^2\epsilon)\ge \exp(-C/\sqrt\epsilon).
\tag{L1}
\]

Here \(v\) is the optimal limiting expected average improvement, whose existence is established in Theorem F1. More strongly, for each \(\epsilon\) and every finite horizon there is an explicit horizon-adapted causal policy giving

\[
nQ\bar V-J_n(\mu)\ge \lambda_\epsilon n-O_\epsilon(1+\mu^2),
\qquad \lambda_\epsilon\ge\exp(-C/\sqrt\epsilon).
\tag{L2}
\]

The dependence on the fixed nonzero \(k\) converts (L1) to the same claimed form in \(q-q_*\).

### G.2. Linearized finite experiments and the double fixed point

Consider the homogeneous Gaussian experiment

\[
M_{t+1}=aM_t+bU_t+\sqrt\eta\,U_tG_t,
\qquad G_t\stackrel{\mathrm{iid}}\sim N(0,1),
\tag{L3}
\]

with reward

\[
\widetilde r(M,U)=\Gamma\eta U^2-N(U-kM)^2.
\tag{L4}
\]

This is a calculation for the local comparison experiment; it is not substituted for the real observation model. If a fixed \(j\)-stage linear-feedback policy has total expected reward \(pM^2\), prepending the feedback \(U=gM\) gives coefficient

\[
\mathcal R_\eta(p,g)=
-Nk^2+2Nkg+(\Gamma\eta-N)g^2
+p\bigl((a+bg)^2+\eta g^2\bigr).
\tag{L5}
\]

Set

\[
D_\eta(p)=N-\Gamma\eta-(b^2+\eta)p.
\]

Whenever \(D_\eta(p)>0\), the maximizing gain and coefficient are

\[
g_\eta(p)=\frac{Nk+abp}{D_\eta(p)},\qquad
T_\eta(p)=a^2p-Nk^2+\frac{(Nk+abp)^2}{D_\eta(p)}.
\tag{L6}
\]

Let

\[
p_* =\frac{Nk^2B_0}{A_0B_0+2(d-a)^2},\qquad
K_*=b^2+A_0\eta_*>0.
\]

An exact expansion, using \(d=a+bk\) and \(A_0\Gamma=Nk^2\), gives

\[
\boxed{
T_\eta(p)-p=
\frac{K_*(p-p_*)^2+A_0\epsilon(p+\Gamma)^2}
{D_\eta(p)}.}
\tag{L7}
\]

For completeness, multiplying \(T_\eta(p)-p\) by \(D_\eta(p)\) gives

\[
(-A_0p-Nk^2)\{N-\Gamma\eta-(b^2+\eta)p\}+(Nk+abp)^2.
\]

Its derivative in \(\eta\) is
\((A_0p+Nk^2)(p+\Gamma)=A_0(p+\Gamma)^2\). At \(\eta_*\), the remaining quadratic is exactly \(K_*(p-p_*)^2\). Thus (L7) is an identity, including all constants.

The critical pole is

\[
p_{\rm pole}^*=\frac{N-\Gamma\eta_*}{b^2+\eta_*}>p_*.
\]

To verify the strict inequality without assuming regularity at the pole, put \(H_0=1+d^2-2ad>0\). Direct substitution gives

\[
D_{\eta_*}(p_*)=
\frac{NH_0^2}{2\{A_0B_0+2(d-a)^2\}}>0.
\tag{L8}
\]

Moreover, \(N-\Gamma\eta_*>0\), since \(B_0\lt 2C_0\). The numerator of (L7) at the pole is strictly positive, so \(T_{\eta_*}(p)\to+\infty\) as \(p\uparrow p_{\rm pole}^*\).

Choose fixed constants \(p_B\in(p_*,p_{\rm pole}^*)\) and \(\rho>0\) with

\[
T_{\eta_*}(p_B)>p_{\rm pole}^*+2\rho.
\]

After reducing \(\epsilon_0\), continuity ensures, for all \(0\le\epsilon\le\epsilon_0\),

\[
\min_{0\le p\le p_B}D_\eta(p)\ge d_B>0,
\qquad
T_\eta(p_B)\ge p_{\rm pole}(\eta)+\rho,
\tag{L9}
\]

where \(p_{\rm pole}(\eta)=(N-\Gamma\eta)/(b^2+\eta)\). In particular all gains \(g_\eta(p)\) used for \(0\le p\le p_B\) are bounded by a constant independent of \(\epsilon\).

### G.3. Escape in order \(\epsilon^{-1/2}\) with no singular gain

Start at \(p_0=0\) and apply \(p_{j+1}=T_\eta(p_j)\) while \(p_j\lt p_B\). Let \(J\) be the first index with \(p_J\ge p_B\). By (L7), these coefficients strictly increase. Since \(D_\eta(p)\le N\) for \(p\ge0\), there is a fixed \(c_0>0\) such that

\[
p_{j+1}-p_j\ge c_0\{(p_j-p_*)^2+\epsilon\}
\quad(p_j\lt p_B).
\tag{L10}
\]

Here one may take \(c_0=N^{-1}\min\{K_*,A_0\Gamma^2\}\).

Write \(r=\sqrt\epsilon\). The interval \(|p-p_*|\le r\) contains at most \(2/(c_0r)+1\) iterates. On either side, a dyadic shell with \(2^jr\le|p-p_*|\lt 2^{j+1}r\) has length at most \(2^jr\) and every increment beginning in it is at least \(c_04^jr^2\). It therefore contains at most \(1/(c_02^jr)+1\) iterates. Only \(O(1+|\log r|)\) shells meet the fixed interval \([0,p_B]\). Summing the geometric terms, and using \(1+|\log r|=O(r^{-1})\), yields

\[
J\le C_J/\sqrt\epsilon.
\tag{L11}
\]

This argument also proves finite escape. No uncontrolled evaluation near the pole occurs: every input to \(T_\eta\) before stopping lies below \(p_B\), uniformly away from the pole.

Append one more feedback step with gain \(g_B=g_\eta(p_B)\), even if the coefficient \(p_J\) overshot \(p_B\). Its coefficient is

\[
p_{J+1}=\mathcal R_\eta(p_J,g_B)
\ge\mathcal R_\eta(p_B,g_B)=T_\eta(p_B)
\ge p_{\rm pole}(\eta)+\rho.
\tag{L12}
\]

The first inequality uses the nonnegative multiplier \((a+bg_B)^2+\eta g_B^2\) of \(p\). It does not optimize at \(p_J\) and does not divide by its denominator. All feedback gains are uniformly bounded. The last pre-escape coefficient and its image are also uniformly bounded by continuity on the compact region in (L9).

The recursion specifies a deterministic feedback sequence in reverse order: each gain prepends a stage to the previously built policy. Prepend a deterministic probe \(U_0=z\) at \(M_0=0\), and then execute that sequence. The experiment length \(L=J+2\) obeys \(L\le C_L/\sqrt\epsilon\) after changing the constant. Its total linearized expected reward is

\[
z^2\{\Gamma\eta-N+(b^2+\eta)p_{J+1}\}
\ge \rho(b^2+\eta)z^2
\ge \rho\eta_*z^2.
\tag{L13}
\]

This is a constructive strictly profitable finite experiment. The key distinction from constant critical feedback is the \((p-p_*)^2\) term in (L7): the coefficient traverses a narrow bottleneck of width \(\sqrt\epsilon\), rather than growing at a constant order-\(\epsilon\) rate for a fixed order-one distance.

### G.4. Uniform transfer to the real nonlinear filter

The actual pre-action belief is \((m,V)\), with \(W\le V\le\bar V\), and \(\delta=\bar V-V\). It obeys

\[
m'=am+bu+\sigma(V,u)G,\qquad
\delta'=a^2\delta+F(V,u),\quad \sigma^2=F,
\]

\[
F(V,u)=\frac{a^2c^2V^2u^2}{Z+c^2Vu^2}.
\tag{L14}
\]

Choose the innovation sign so that \(\sigma\) has the sign of \(u\). Uniformly for \(\eta\in[\eta_*,\eta_*+\epsilon_0]\),

\[
|\sigma(V,u)-\sqrt\eta u|\le C(\delta|u|+|u|^3),
\quad
|F(V,u)-\eta u^2|\le C(\delta u^2+u^4),
\tag{L15}
\]

and \(|\sigma(V,u)|\le\sqrt\eta|u|\). These follow from the explicit denominator and \(1-(1+x)^{-1/2}\le x/2\), for \(x\ge0\).

Use the probe and uniformly bounded feedback sequence of Sections G.2–G.3, starting from any actual belief satisfying

\[
|m_0|\le z^3,\quad 0\le\delta_0\le z^3,\quad0\lt z\le1.
\tag{L16}
\]

Couple it to (L3) started at zero using the same innovations. There is a constant \(K>1\), independent of \(\epsilon,L,z\), such that the total reward discrepancy is at most

\[
\left|\mathbb E\sum_{t=0}^{L-1}r(m_t,V_t,u_t)
-\mathbb E\sum_{t=0}^{L-1}\widetilde r(M_t,U_t)\right|
\le K^Lz^4,
\tag{L17}
\]

where \(r=\Gamma F-N(u-km)^2\).

Here are the requisite uniform estimates. Bounded gains, \(|\sigma|\le\sqrt\eta|u|\), and the finite Gaussian eighth moment give \(\|m_t\|_8+\|M_t\|_8+\|u_t\|_8+\|U_t\|_8\le K^Lz\), after adjusting \(K\). The deficit recursion then gives \(\|\delta_t\|_4\le K^Lz^2\), including the initial \(z^3\) term. Subtracting the mean recursions and using (L15), independence of the next innovation and Hölder gives \(\|m_t-M_t\|_2\le K^Lz^3\). Indeed the nonlinear forcing has second moment norm at most \(C(\|\delta_t\|_4\|u_t\|_4+\|u_t\|_6^3)\). The quadratic rewards differ by at most \(K^Lz^4\) after summing; the first probe's cross term with \(m_0\) is also of order \(z^4\). Finite sums and powers of the preliminary bases are absorbed into one fixed \(K\). These are moment comparisons for each finite experiment, not pathwise small-state assertions.

Choose once and for all a sufficiently large \(D>0\) and set

\[
z=\exp(-DL).
\tag{L18}
\]

Then \(K^Lz^4\le(\rho\eta_*/2)z^2\) for every \(L\ge2\). Thus each real experiment begun in (L16) has conditional expected total reward at least

\[
c_Pz^2,\qquad c_P=\rho\eta_*/2>0.
\tag{L19}
\]

### G.5. Sustained gain with a direct occupation account

For a fixed horizon \(n\), whenever inactive, inside (L16), and with at least \(L\) stages remaining, run the complete experiment. At all other inactive stages use \(u=km\). Call those stages idle. No two experiments overlap. On idle stages, \(r=\Gamma F\ge0\).

Uniformly in the parameter interval, if \(|m|>z^3\), the CE action satisfies

\[
F(V,km)\ge c_Mz^6,
\tag{L20}
\]

where an explicit admissible constant is

\[
c_M=\frac{\eta_*k^2(W/\bar V)^2}
{1+\eta_*Wk^2/(a^2\bar V^2)}>0.
\]

This follows by monotonicity in \(V,\eta,u^2\), followed by \(z^6\le1\). Also \(F\le F_{\max}=a^2\bar V\) for every action.

Let \(B_n\) count completed experiment starts, and let \(F_I\) be the sum of \(F\) on idle stages. Every idle stage before the final \(L\) stages must violate at least one condition in (L16). The deficit recursion yields the pathwise accounting identity

\[
A_0\sum_{t\lt n}\delta_t=\delta_0-\delta_n+\sum_{t\lt n}F_t
\le\delta_0+F_I+L F_{\max} B_n.
\tag{L21}
\]

Consequently,

\[
n-L\le
\underbrace{L\left(1+\frac{F_{\max}}{A_0z^3}\right)}_{A_z}B_n
+\underbrace{\left(\frac1{c_Mz^6}+\frac1{A_0z^3}\right)}_{B_z}F_I
+\frac{\delta_0}{A_0z^3}.
\tag{L22}
\]

The estimate deliberately counts some stages twice, which is harmless for this upper bound on covered time. Each start indicator is measurable before its experiment. Summing the conditional bound (L19) over deterministic possible starts therefore gives, with no independence or stopping-time renewal assumption,

\[
\mathbb E\sum_{t\lt n}r_t\ge c_Pz^2\mathbb E B_n+\Gamma\mathbb E F_I
\ge \lambda_z\left(n-L-\frac{\delta_0}{A_0z^3}\right),
\tag{L23}
\]

where

\[
\lambda_z=\min\left\{\frac{c_Pz^2}{A_z},\frac{\Gamma}{B_z}\right\}
\ge c_L\frac{z^6}{L}
\tag{L24}
\]

for a fixed \(c_L>0\). The last bound uses \(0\lt z\le1\), \(L\ge1\): the first term is at least a constant times \(z^5/L\), and the second at least a constant times \(z^6\).

Finally the exact stationary square-completion identity in Section 3 is

\[
Q\bar V-\mathbb E[c(x_t,u_t)\mid m_t,V_t,u_t]
=r_t+\mathbb E[\Psi(m_{t+1},V_{t+1})-\Psi(m_t,V_t)],
\]

\[
\Psi(m,V)=Pm^2-(P+\Gamma)(\bar V-V).
\]

Since \(\Psi\ge-(P+\Gamma)\bar V\), the terminal contribution has a uniform lower bound; no final covariance reset or finite-horizon Riccati replacement is necessary for this constructive inequality. Summing proves (L2) with \(\lambda_\epsilon=\lambda_z\). All finite-horizon second moments exist because each block has a finite uniformly bounded gain sequence and the idle gain is finite. From (L11), (L18), (L24) and \(\log L\le L\),

\[
\lambda_\epsilon\ge c_L L^{-1}\exp(-6DL)
\ge\exp(-C/\sqrt\epsilon)
\]

after increasing \(C\) and reducing \(\epsilon_0\). This completes the lower-bound proof.

### G.6. Scope

The result is restricted to the fixed genuine scalar bilinear sensor family, with only its information strength tending to the exact threshold. Constants are not uniform over arbitrary plant families, disappearing process noise, vanishing gain, or sensors with the same local slope but different nonlinear responses. It proves the logarithmic onset scale once paired with the separately derived matching upper bound. It does not give the limiting exponential constant, an optimal stationary controller, or a full multidimensional threshold.

The new Riccati bottleneck is materially stronger than running the single critical feedback gain: the latter gives a profitable length of order \(\epsilon^{-1}\), whereas the bounded-gain sequence here has order \(\epsilon^{-1/2}\). The nonlinear transfer and occupation accounting then retain that improvement at the real infinite-horizon information-value level.


## Appendix H. A global fractional-storage converse

All constants below depend only on the fixed nondegenerate scalar plant, cost and process noise, and a compact observation-strength interval.

### H.1. Exact setting and statement

Let
\[
x_{t+1}=a x_t+b u_t+w_t,\qquad y_t=c u_t x_t+z_t,
\]
with \(0\lt |a|\lt 1\), independent centered Gaussian noises of variances \(W,Z>0\), initial law \(N(\mu,\bar V)\), \(\bar V=W/(1-a^2)\), and cost \(Qx^2+2Sxu+Ru^2\), where \(Q,R>0\) and \(QR>S^2\). Actions are chosen before the current observation. Let \(P,N,k,d\) be the stabilizing scalar LQ coefficients as in Section 1, and assume \(k\ne0\). Set
\[
A_0=1-a^2,\quad B_0=1-d^2,\quad C_0=1-ad,
\quad q_*={A_0 B_0^2\over4C_0^2},\quad
\eta_*={q_*\over k^2},\quad \Gamma={Nk^2\over A_0},
\]
\[
p_*={Nk^2 B_0\over A_0B_0+2(d-a)^2},\qquad
\ell_*={2kC_0\over A_0+(d-a)^2},\qquad
\kappa={Nk^2+A_0p_*\over\ell_*^2}.
\]
These constants are positive except that \(\ell_*\) may have either nonzero sign. The information coefficient is \(\eta=a^2c^2\bar V^2/Z\), and write \(\varepsilon=\eta-\eta_*>0\). Equivalently \(q-q_*=k^2\varepsilon\).

**Proposition U.** There are \(\varepsilon_0,c_1,C_1,C_2>0\) such that, for every \(0\lt \varepsilon\le\varepsilon_0\), every horizon \(n\), every fixed initial mean \(\mu\), and every causal randomized finite-cost policy,
\[
J_n(\mu;\pi)\ge nQ\bar V-nC_1\exp(-c_1/\sqrt\varepsilon)-C_2(1+\mu^2).
\tag{U1}
\]
Consequently, the optimal average improvement, whose existence is supplied by the covariance-completion result, satisfies
\[
0\le v(q)\le C_1\exp\{-c_1|k|/\sqrt{q-q_*}\}.
\tag{U2}
\]
In particular every fixed positive algebraic power of \(q-q_*\) is asymptotically larger than this improvement. This statement concerns the true physical saturating filter and all policies, not just a fixed linear feedback.

### H.2. Exact critical identity and a strict moment defect

Write \((m,V)\) for the pre-action belief, \(\delta=\bar V-V\), and
\[
F(V,u)={a^2c^2V^2u^2\over Z+c^2Vu^2},\quad
m'=am+bu+\sqrt{F(V,u)}G,\quad
\delta'=a^2\delta+F(V,u),
\]
where \(G\) is a standard normal independent of the current history. Throughout the physical state space,
\[
0\le F(V,u)\le\eta u^2,\qquad F(V,u)\le F_{\max}:=a^2\bar V.
\tag{U3}
\]
The stationary auxiliary reward is \(r=\Gamma F-N(u-km)^2\). The critical-square identity (A19) is
\[
r+p_*\mathbb E[(m')^2-m^2]
=-\kappa(u-\ell_*m)^2+(\Gamma+p_*)[F-\eta_*u^2].
\tag{U4}
\]
The critical random multiplier
\[
M_*=a+b\ell_*+\sqrt{\eta_*}\ell_*G
\]
has \(\mathbb E M_*^2=1\). It is a nondegenerate Gaussian. Therefore
\[
\beta:=\mathbb E[M_*^2\log|M_*|]
={1\over2}\mathbb E[Y\log Y]>0,\qquad Y=M_*^2,
\tag{U5}
\]
by strict convexity of \(y\log y\), \(\mathbb EY=1\), and nonconstancy of \(Y\). Gaussian moments give finite logarithmic moments in (U5).

For \(s=2-\alpha\), with \(0\lt \alpha\le\alpha_0\lt 1/2\), define
\[
f_s(t,\eta)=\mathbb E|a+bt+\sqrt\eta\,tG|^s.
\]
There are constants \(C,L_0\) such that whenever \(\alpha=L\sqrt\varepsilon\), \(L\ge L_0\) is fixed, and \(\varepsilon\) is sufficiently small,
\[
f_s(\ell_*,\eta_*+\varepsilon)-1\le-{\beta\over2}\alpha,
\tag{U6}
\]
\[
f_s(t,\eta)-f_s(\ell_*,\eta)
\le C\bigl(|t-\ell_*|+(t-\ell_*)^2\bigr),\qquad t\in\mathbb R.
\tag{U7}
\]
To verify (U6), differentiate the power at \(s=2\): its first derivative is \(\beta\), and its second derivative is uniformly bounded in a neighborhood of the nondegenerate critical Gaussian. The integrals near zero are finite uniformly for \(s\ge3/2\); Gaussian tails control the remainder. Dependence on \(\eta\) is locally Lipschitz, by differentiating the affine Gaussian representation and using \(\eta\ge\eta_*/2\). Thus the left side is \(-\beta\alpha+O(\alpha^2+\varepsilon)\). For fixed \(L\), taking \(\varepsilon\) sufficiently small gives (U6). For (U7),
\[
|\partial_t f_s(t,\eta)|
\le s\,\mathbb E\{|b+\sqrt\eta G|\,|a+t(b+\sqrt\eta G)|^{s-1}\}
\le C(1+|t|),
\]
uniformly on the stated parameter range. Integration between \(t\) and \(\ell_*\) proves the claim.

Convexity of \(|x|^s\), together with the Gaussian convolution representation for two ordered variances, implies
\[
\mathbb E|m'|^s\le |m|^s f_s(u/m,\eta),\qquad m\ne0.
\tag{U8}
\]
This uses only the first bound in (U3); it does not replace the actual nonlinear filter by an equality.

### H.3. The intermediate-scale annulus

Choose a positive coefficient \(c\), to be specified, and let
\[
H(m)=p_*m^2+c|m|^{2-\alpha},\qquad
\mathcal R=r+\mathbb E[H(m')-H(m)].
\]
Put \(K=\Gamma+p_*\). For \(m\ne0\), let \(t=u/m\), \(z=t-\ell_*\), and \(y=c|m|^{-\alpha}\). By (U4), (U6)–(U8),
\[
{\mathcal R\over m^2}
\le-\kappa z^2+K\varepsilon(z+\ell_*)^2
+y[-\beta\alpha/2+C|z|+Cz^2].
\]
There are fixed positive constants \(C_4,C_5,y_0\) and a sufficiently small \(\varepsilon_0\) such that, for \(y\le y_0\),
\[
{\mathcal R\over m^2}
\le C_4\varepsilon-{\beta\over2}\alpha y+C_5y^2.
\tag{U9}
\]
Indeed \((z+\ell_*)^2\le2z^2+2\ell_*^2\); absorb the \(z^2\) terms into half of \(-\kappa z^2\), then maximize \(-\kappa z^2/2+Cy|z|\). The resulting positive term is a constant times \(y^2\).

Fix
\[
A={8C_4\over\beta},\qquad
0\lt B\le{\beta\over4C_5},\qquad
y_-={A\varepsilon\over\alpha},\quad y_+=B\alpha.
\]
Choose \(L\) large enough that \(R:=BL^2/A>1\), and keep \(\alpha=L\sqrt\varepsilon\). Then \(y_+/y_-=R\). For \(y_-\le y\le y_+\), the right side of (U9) is at most
\[
C_4\varepsilon-{\beta\over4}\alpha y\le-C_4\varepsilon\le0.
\tag{U10}
\]
Both \(y_\pm\) tend to zero, so the restriction \(y\le y_0\) holds for sufficiently small \(\varepsilon\).

Let \(M\ge1\) be a fixed sufficiently large number, selected in the next section. Define
\[
c=y_-M^\alpha,\qquad
\rho=M R^{-1/\alpha}
=M\exp\{-\log R/(L\sqrt\varepsilon)\}.
\tag{U11}
\]
After reducing \(\varepsilon_0\), we also have \(\rho\lt 1\). Then \(y_-\le c|m|^{-\alpha}\le y_+\) whenever \(\rho\le|m|\le M\). Consequently \(\mathcal R\le0\) throughout this annulus, for every real control and every physical covariance.

### H.4. Small means and large means

#### H.4.1 Small means

From (U4), using \(F\le\eta u^2\), the elementary inequality \((u-\ell_*m)^2\ge u^2/2-\ell_*^2m^2\), and uniform Gaussian moments, there are constants \(c_0,C_0>0\) such that
\[
\mathcal R\le-c_0u^2+C_0m^2+cC_0(|m|^s+|u|^s).
\tag{U12}
\]
Here we used \(F\le\eta u^2\) also to bound \(\mathbb E|m'|^s\le C_0(|m|^s+|u|^s)\), and discarded the nonpositive term \(-c|m|^s\). The constants are uniform for \(3/2\le s\lt 2\).

For \(|m|\le\rho\), \(c|m|^s\le c\rho^s=y_+\rho^2\). If \(|u|\le\rho\), the same bound holds for \(c|u|^s\). If \(|u|\ge\rho\), then \(c|u|^s\le y_+u^2\); since \(y_+\to0\), this term is absorbed by \(-c_0u^2\). Thus, uniformly including \(m=0\),
\[
\mathcal R\le C_6\rho^2\qquad(|m|\le\rho).
\tag{U13}
\]

#### H.4.2 Large means

The quadratic form \(\kappa(u-\ell_*m)^2+K\eta_*u^2\) is positive definite in \((m,u)\), because \(\ell_*\ne0\). Let \(\lambda>0\) be its minimum eigenvalue. The second bound in (U3) and (U4) give
\[
r+p_*\mathbb E[(m')^2-m^2]
\le-\lambda(m^2+u^2)+KF_{\max}.
\]
Uniform Gaussian moments and \(s\le2\) give
\[
\mathbb E|m'|^s\le C_7(1+m^2+u^2).
\]
The coefficient \(c=y_-M^\alpha\) tends to zero for every fixed \(M\). First choose a fixed \(M\ge1\) with
\(\lambda M^2/2\ge KF_{\max}+1\), then reduce \(\varepsilon_0\) so that \(cC_7\le\min(1,\lambda/2)\). It follows that
\[
\mathcal R\le0\qquad(|m|\ge M).
\tag{U14}
\]
The order of choices matters: all constants including \(M,L,R\) are fixed before the small observation excess is selected.

Combining (U10), (U13) and (U14) proves the global one-step inequality
\[
r+\mathbb E[H(m')-H(m)]\le C_6M^2\exp\{-2\log R/(L\sqrt\varepsilon)\}=:D_\varepsilon.
\tag{U15}
\]

### H.5. True zero-terminal-cost horizons

The exact physical cost identity is
\[
Q\bar V-\mathbb E[c(x,u)\mid m,V,u]
=r+\mathbb E[\Psi(m',V')-\Psi(m,V)],
\quad \Psi=Pm^2-(P+\Gamma)(\bar V-V).
\]
Consequently the one-step improvement is at most \(D_\varepsilon\) plus the drift of
\[
\Phi=\Psi-H=(P-p_*)m^2-c|m|^s-(P+\Gamma)(\bar V-V).
\]
Choose a fixed integer \(K_0\) for which the complete-information finite-horizon Riccati coefficient satisfies \(P_{K_0}>P-p_*\). Such an integer exists because \(P_j\uparrow P\) and \(p_*>0\), and does not depend on observation strength. Sum the drift inequality up to time \(n-K_0\). The remaining \(K_0\) stages have conditional cost at least \(P_{K_0}x_{n-K_0}^2\) plus a nonnegative process-noise constant. The terminal mean-square coefficient is therefore positive; the terminal terms \(+c|m|^s\) and \(+(P+\Gamma)\delta\) also have the favorable sign. The initial potential is bounded in absolute value by a fixed constant times \(1+\mu^2\), uniformly in \(\varepsilon\). This proves (U1) for \(n\ge K_0\); nonnegative stage costs absorb the finitely many smaller horizons into the same constant. Finite cost supplies every second moment used here, and \(s\lt 2\) supplies the fractional moments. No terminal moment bound or optimizing-policy existence is assumed.

### H.6. Scientific scope

The strict Gaussian moment defect in (U5), the saddle-shaped gain penalty in (U9), and physical saturation are all necessary ingredients of this proof. The negative annulus has exponentially separated radii because its admissible effective storage coefficients are both proportional to \(\sqrt\varepsilon\). This is the new estimate: it improves a quadratic upper onset to an inverse-square-root exponential upper onset. Appendix G supplies the required matching lower bound through profitable experiments of length \(O(\varepsilon^{-1/2})\), improving the fixed critical gain construction of length \(O(\varepsilon^{-1})\).


## Appendix I. Exact matrix phase in covariance-preserving sensing

### I.1. Precisely delimited model

Let the state dimension be \(d\) and the action dimension \(p\). Fix \(0\lt |a|\lt 1\), an orthogonal \(d\)-by-\(d\) matrix \(O\), \(w\gt 0\), and \(A=aO\). Let \(B\) be arbitrary. The plant is

\[
x_{t+1}=Ax_t+Bu_t+w_t,\qquad w_t\sim N(0,wI_d).
\]

The observation is \(y_t=C_\tau(u_t)x_t+z_t\), with positive definite observation-noise covariance \(Z\) and continuous \(C_\tau\) satisfying

\[
C_\tau(u)^\top Z^{-1}C_\tau(u)
=\tau(u^\top D_0u)I_d,\qquad D_0\succ0,\quad \tau\ge0. \tag{I1}
\]

This includes a physically bilinear sensor: factor \(D_0=L^\top L\) and stack the \(d\)-by-\(d\) blocks \(\sqrt\tau(Lu)_jI_d\), with \(Z=I\). Thus (I1) is not a fictitious belief recursion. The observation has \(pd\) scalar coordinates in that realization.

The positive definite stage-cost block is \(\begin{pmatrix}Q&S\\S^\top&R\end{pmatrix}\), with \(Q\) of size \(d\) and \(R\) of size \(p\). Controls are chosen before the current observation; the terminal cost is zero. Set \(\bar v=w/(1-a^2)\), and take \(x_0\sim N(\mu,\bar vI_d)\). Let the deterministic full-state Riccati solution give \(P,N,K,D_c=A+BK\) as in Appendix E. Let

\[
H=K^\top NK,\qquad
\Gamma=A^\top\Gamma A+H,\qquad \gamma=\operatorname{tr}\Gamma.
\]

Assume \((A,K)\) is observable, equivalently \(\Gamma\) is positive definite. This assumption was already explicit in the vector lifting theorem in Appendix E. No profitable-experiment assumption is made here.

Because conditioning in (I1) preserves scalar covariance, the prior covariance has the form \(\Sigma_t=v_tI_d\) for every history. It obeys

\[
v'=a^2v+w-f_\tau(v,u),\qquad
f_\tau(v,u)=\frac{a^2v^2\tau u^\top D_0u}{1+v\tau u^\top D_0u},
\quad w\le v\le\bar v. \tag{I2}
\]

The predictive mean innovation is isotropic with covariance \(f_\tau(v,u)I_d\). In particular, with

\[
M_\tau=\tau a^2\bar v^2D_0,
\]

we have the **global domination** \(0\le f_\tau(v,u)\le u^\top M_\tau u\). This is the crucial special structure. It generally fails as a matrix inequality for unrestricted bilinear sensors with nonscalar posterior covariance.

### I.2. The exact semidefinite criterion

For a symmetric \(d\)-by-\(d\) matrix \(X\), define the symmetric \((d+p)\)-by-\((d+p)\) block matrix

\[
\mathcal L_\tau(X)=
\begin{pmatrix}
A^\top XA-X-K^\top NK & A^\top XB+K^\top N\\
B^\top XA+NK & B^\top XB-N+(\gamma+\operatorname{tr}X)M_\tau
\end{pmatrix}. \tag{I3}
\]

**Matrix phase theorem.** For \(\tau\gt 0\), the following alternatives are exhaustive.

1. If some \(X\succeq0\) satisfies \(\mathcal L_\tau(X)\preceq0\), then the optimal finite-horizon improvement over deterministic open loop is bounded uniformly in the horizon, for each fixed initial mean \(\mu\). The optimal average improvement is zero.
2. If no such \(X\) exists, there is a finite physical experiment consisting of a nonzero deterministic probe and finitely many linear mean-feedback actions with positive stationary net reward. Consequently the original zero-terminal-cost problem has improvement \(\Theta(n)\), for every fixed \(\mu\), by the finite-experiment lifting theorem in Appendix E. Its optimal average improvement is strictly positive by the already-proved average-cost limit.

The conclusion is not merely a sufficient certificate: feasibility and infeasibility give both sides, including the feasible boundary. The Riccati/SDP calculation belongs to established indefinite stochastic LQ machinery. The new step is its exact equivalence with the global, saturating, partially observed physical model (I1)–(I2).

#### I.2.1 Global converse and actual finite-horizon endpoint

Put \(r=\gamma f_\tau(v,u)-(u-Km)^\top N(u-Km)\). The exact mean transition has conditional mean \(Am+Bu\) and covariance \(f_\tau(v,u)I_d\). Therefore

\[
r+\mathbb E[m'^\top Xm'-m^\top Xm\mid m,v,u]
=\binom m u^\top\mathcal L_\tau(X)\binom m u
+(\gamma+\operatorname{tr}X)(f_\tau(v,u)-u^\top M_\tau u)
\le0. \tag{I4}
\]

The coefficient \(\gamma+\operatorname{tr}X\) is positive. This gives a global inequality for every causal finite-cost policy, not only a linear or small-action policy.

Any feasible \(X\) is in fact positive definite. Set \(u=Km\) in (I3). Then

\[
X\succeq D_c^\top XD_c+
(\gamma+\operatorname{tr}X)K^\top M_\tau K
\succeq D_c^\top XD_c+\gamma K^\top M_\tau K.
\]

Iteration gives

\[
X\succeq\gamma\sum_{j\ge0}(D_c^\top)^jK^\top M_\tau KD_c^j.
\]

The pair \((D_c,K)\) is observable exactly when \((A,K)\) is: their unobservable subspaces agree because \(D_c=A+BK\). Since \(M_\tau\succ0\), that Gramian is positive definite.

Let \(E=\bar vI-\Sigma\) and \(T=P+\Gamma\). The stationary cost identity, by direct expansion of the Riccati and Lyapunov equations, is

\[
g_0-g(m,\Sigma,u)
=r+\mathbb E[\Psi(m',\Sigma')-\Psi(m,\Sigma)],
\quad g_0=\operatorname{tr}(Q\bar vI),
\quad \Psi=m^\top Pm-\operatorname{tr}(TE). \tag{I5}
\]

Combining (I4)–(I5) bounds the improvement by the drift of

\[
\Phi(m,\Sigma)=m^\top(P-X)m-\operatorname{tr}(TE).
\]

Choose one fixed terminal length \(h\) for which the fully observed zero-terminal Riccati matrix \(P_h\) satisfies \(P_h\succ P-X\); this exists since \(P_h\) increases to \(P\) and \(X\succ0\). Sum the drift bound only to time \(n-h\), and bound the remaining \(h\)-stage partially observed cost from below by the fully observed cost \(m^\top P_hm\) (discarding nonnegative covariance/noise contributions). The terminal mean coefficient is then \(P_h-(P-X)\succ0\), so it can be discarded in the lower bound on cost. All covariance-deficit terms are bounded because \(0\preceq E\preceq\bar vI\). The initial mean and the \(h\) omitted baseline stages contribute a finite constant. Thus

\[
J_n\ge ng_0-C_\mu,
\qquad J_n^{OL}=ng_0+\mu^\top P_n\mu,
\qquad 0\le I_n(\mu)\le C'_\mu.
\]

At \(\tau=0\), there is no information and the deterministic open-loop policy is optimal, so \(I_n=0\) directly.

#### I.2.2 Necessity: finite-horizon local dynamic programming

Consider the homogeneous local experiment

\[
z'=Az+Bu+\sqrt{u^\top M_\tau u}\,G,
\quad G\sim N(0,I_d),
\quad r_0(z,u)=\gamma u^\top M_\tau u-(u-Kz)^\top N(u-Kz). \tag{I6}
\]

The square-root convention is harmless: only conditional moments enter the quadratic dynamic program. Every fixed finite sequence of linear feedbacks has all finite moments.

We prove the contrapositive: if no finite experiment from \(z_0=0\) has positive expected total reward, then (I3) is feasible. Start \(X_0=0\), and define

\[
R_j=N-B^\top X_jB-(\gamma+\operatorname{tr}X_j)M_\tau,
\quad T_j=B^\top X_jA+NK. \tag{I7}
\]

Whenever \(R_j\succeq0\) and \(\operatorname{range}(T_j)\subseteq\operatorname{range}(R_j)\), the quadratic value recursion is

\[
X_{j+1}=A^\top X_jA-H+T_j^\top R_j^\dagger T_j, \tag{I8}
\]

attained by \(u=R_j^\dagger T_jz\). Here \(\dagger\) denotes the Moore-Penrose inverse.

Neither failure mode can occur under the no-positive-experiment supposition:

- If \(R_j\) has a negative direction \(h\), choose the first deterministic action \(h\) at \(z=0\) and then the \(j\)-stage optimal feedbacks already constructed. Its expected reward is \(-h^\top R_jh\gt0\).
- If \(R_j\succeq0\) but its range condition fails, choose \(v\in\ker R_j\) with \(v^\top T_j\ne0\). First use any deterministic nonzero probe \(h\). Its next-state covariance is \((h^\top M_\tau h)I_d\), strictly positive. At that next stage apply \(u=Lv(v^\top T_jz)\), followed by the \(j\) optimal feedbacks. The action-dependent part of its conditional reward is \(2L(v^\top T_jz)^2\): the quadratic \(R_j\) cost vanishes. The expected coefficient is strictly positive because the probe gives full-rank covariance. Taking finite \(L\) sufficiently large dominates the finite fixed probe and state terms. This again is a positive finite experiment, with a deterministic probe and linear feedback throughout.

Thus the recursion continues for every \(j\) and gives the finite-horizon optimum. Each \(X_j\) is positive semidefinite, because the local CE choice \(u=Kz\) yields nonnegative reward \(\gamma u^\top M_\tau u\) at each stage. Moreover \(X_{j+1}\succeq X_j\), because one can append one CE stage with nonnegative reward to every \(j\)-stage policy.

From \(R_j\succeq0\) and \(X_j\succeq0\),

\[
(\gamma+\operatorname{tr}X_j)M_\tau\preceq N,
\]

so \(\operatorname{tr}X_j\) is uniformly bounded. The increasing positive semidefinite sequence therefore has a finite matrix limit \(X\succeq0\). The generalized Schur complement identity (I8) gives

\[
\begin{pmatrix}
A^\top X_jA-H-X_{j+1}&T_j^\top\\
T_j&-R_j
\end{pmatrix}\preceq0.
\]

Taking the limit proves \(\mathcal L_\tau(X)\preceq0\), including singular limiting denominators. This avoids assuming strict feasibility or a differentiable algebraic Riccati solution at the phase boundary.

It follows contrapositively that if (I3) is infeasible, the finite recursion encounters one of the two explicit failure modes in finite time. Both yield a positive local experiment made solely from a deterministic probe and finitely many linear maps. Thus this is also a semidecision procedure producing a witness above the threshold. It need not have a parameter-uniform runtime near the boundary.

#### I.2.3 Local-to-physical realization

Take the finite positive local experiment just constructed and multiply the first deterministic probe by \(h\). Keep each subsequent linear mean-feedback map unchanged. Start the physical filter at \((0,\bar vI)\). Couple local and physical recursions with the same finite sequence of standard Gaussian \(G\)'s.

For fixed finite length, induction gives \(m_t/h\to z_t\) in \(L^2\) and \(v_t\to\bar v\) in probability as \(h\to0\). One may strengthen the induction to every fixed finite \(L^r\): since \(\sqrt{f_\tau(v,u)}\le\sqrt{u^\top M_\tau u}\), every scaled physical mean and action is dominated in \(L^r\) by a fixed finite recursively constructed polynomial in the Gaussian absolute values. Also \(\bar v-v_{t+1}=a^2(\bar v-v_t)+f_\tau(v_t,u_t)\), so its \(L^r\) norm is \(O(h^2)\) at every fixed time. The exact rational denominator in (I2) then gives

\[
h^{-2}f_\tau(v_t,u_t)\longrightarrow u_{0,t}^\top M_\tau u_{0,t}
\quad\text{in }L^1.
\]

The scaled total stationary physical reward converges to the strictly positive local reward. For sufficiently small but positive \(h\), it is positive. Linear feedback maps and the constant probe meet the continuity/growth assumptions of the vector lifting theorem in Appendix E, and \(\Gamma\succ0\) is already assumed. That theorem produces the actual horizon policies with linear improvement.

### I.3. A single critical sensing strength, including equality

The feasible sensing strengths form \([0,\tau_c]\), with \(0\lt\tau_c\lt\infty\).

- Monotonicity: if \(X\) is feasible at \(\tau\gt0\), the same \(X\) is feasible at every smaller nonnegative \(\tau\) because \(\gamma+\operatorname{tr}X\gt0\) and only the positive semidefinite bottom-right sensing term decreases.
- A finite upper bound follows from the lower-right principal block and \(X\succeq0\): \(\gamma M_\tau\preceq N\). Thus
  \[
  \tau_c\le\left[\gamma a^2\bar v^2\lambda_{\max}\!\left(N^{-1/2}D_0N^{-1/2}\right)\right]^{-1}.
  \]
- Small positive strengths are feasible. Let \(D_c=A+BK\). Choose \(Y\succ0\) solving \(Y-D_c^\top YD_c=I+\gamma K^\top(a^2\bar v^2D_0)K\). Set \(X=c\tau Y\) with a fixed \(c\gt1\). In coordinates \(u=Km+e\), the \(m\)-\(m\) block of the storage inequality is a strictly negative matrix of order \(\tau\), the \(m\)-\(e\) cross term is \(O(\tau)\), and the \(e\)-\(e\) block is \(-N+O(\tau)\). The Schur complement is therefore negative definite for all sufficiently small \(\tau\). This is a finite-dimensional estimate, with fixed matrices and no asymptotic controllability assumption.
- Closedness at positive strengths follows from the trace bound in Section I.2.2, which also applies to feasible \(X\) through the lower-right block. A sequence \(\tau_j\) increasing to a positive finite endpoint has a bounded feasible \(X_j\) subsequence; its limit is feasible.

Hence \(\tau\le\tau_c\) gives bounded improvement and \(\tau\gt\tau_c\) gives linear improvement. The equality case is included; it is not assigned by numerical extrapolation.

### Globally dominated nonlinear sensors and blind regions

The same exact criterion applies if (I1) is replaced by

\[
C_\tau(u)^\top Z^{-1}C_\tau(u)=h_\tau(u)I_d,
\quad 0\le h_\tau(u)\le\tau u^\top D_0u,
\quad h_\tau(u)=\tau u^\top D_0u+o(\|u\|^2)\quad(u\to0),
\]

with continuous \(C_\tau\). The posterior covariance remains scalar, the global bound \(f\le u^\top M_\tau u\) still holds, and the finite scaled experiment has exactly the same local limit. The preceding proof therefore applies without any other change. Such \(h_\tau\) may vanish on open regions away from the origin. The statement gives the positivity boundary, not a uniform positive rate across all sensing responses with the same local quadratic form.

### Quantitative upper bound above the matrix threshold

Fix any critical feasible storage \(X_c\) and write \(t_c=\gamma+\operatorname{tr}X_c\). In the exact quadratic sensing model (I1), the optimal average improvement \(v(\tau)\) satisfies

\[
0\lt v(\tau)\le t_c a^2\bar v\left(1-\sqrt{\tau_c/\tau}\right)^2,
\qquad \tau\gt\tau_c.
\]

Indeed, use the critical storage inequality but the actual sensing strength \(\tau\). The remainder is at most \(t_c[f_\tau(v,u)-u^\top M_{\tau_c}u]\). Monotonicity in \(v\) reduces to \(v=\bar v\). Put \(x=\bar v\tau u^\top D_0u\). Maximizing \(a^2\bar v[x/(1+x)-(\tau_c/\tau)x]\) over \(x\ge0\) gives the displayed coefficient. The same fixed Riccati tail absorbs the terminal mean. Thus the general matrix-class onset has an explicit quadratic upper bound, although this section does not claim its sharpness. The upper bound also holds for the globally dominated nonlinear sensors just described.

### I.4. Closed one-variable formula when the plant action does not enter the state drift

This is an explicitly solvable genuinely multivariate subfamily, not needed for the SDP theorem. Suppose \(B=0\), \(K\) has full row rank, and retain observability of \((A,K)\). Put

\[
\widetilde D=N^{-1/2}D_0N^{-1/2},\qquad
G=N^{1/2}KK^\top N^{1/2}\succ0.
\]

Let \(\lambda_j\) be the eigenvalues of \(\widetilde D\), and let \(h_j\gt0\) be the diagonal entries of \(G\) in an orthonormal eigenbasis. The expression below is basis independent within repeated eigenspaces. Define

\[
S(z)=\sum_{j=1}^p\frac{h_j}{1-z\lambda_j},
\qquad 0\le z\lt\lambda_{\max}^{-1}.
\]

Then

\[
\boxed{\quad
\tau_c=\frac{1-a^2}{a^2\bar v^2}
\max_{0\lt z\lt1/\lambda_{\max}}\frac{z}{S(z)}.
\quad} \tag{I9}
\]

The maximizing \(z\) is unique and solves \(S(z)-zS'(z)=0\).

**Proof.** For a feasible \(X\), set \(t=\gamma+\operatorname{tr}X\). Its lower-right block is \(-(N-tM_\tau)\). This matrix must be strictly negative: if \(N-tM_\tau\) had a kernel vector \(v\), block negative semidefiniteness would require \(v^\top NK=0\), impossible because \(NK\) has full row rank. Taking the Schur complement yields

\[
X-A^\top XA\succeq K^\top N(N-tM_\tau)^{-1}NK-H.
\]

The right side is positive semidefinite. Taking traces and using \(\operatorname{tr}(A^\top XA)=a^2\operatorname{tr}X\) gives

\[
(1-a^2)t\ge S(\tau a^2\bar v^2t). \tag{I10}
\]

Conversely, any \(t\) satisfying (I10) with \(N-tM_\tau\succ0\) yields a feasible \(X\): solve the stable Lyapunov equation with the displayed right side. It gives \(X\succeq0\) and \(t_{\mathrm{actual}}=\gamma+\operatorname{tr}X\le t\). Replacing \(t\) by the smaller actual value only decreases the sensing term and therefore preserves the LMI inequality. Put \(z=t\tau a^2\bar v^2\) to obtain (I9). The function \(z/S(z)\) is positive inside its domain and tends to zero at both endpoints. The derivative has the sign of \(S-zS'\); that numerator has derivative \(-zS''\lt0\), starts positive, and tends to minus infinity because every \(h_j\) is positive. Thus the maximizer is unique.

### Exact two-state example

Take

\[
A=\frac12\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
B=0,\quad W=\frac34I_2,\quad R=I_2,\quad
S=-\operatorname{diag}(1,2),\quad Q=\operatorname{diag}(2,5),
\quad D_0=\operatorname{diag}(1,4).
\]

The stage-cost block is positive definite since \(Q-SS^\top=I_2\). Here \(\bar v=1\), \(P=(4/3)I_2\), \(N=I_2\), \(K=\operatorname{diag}(1,2)\), and \(\Gamma=\operatorname{diag}(32/15,68/15)\), with \(\gamma=20/3\). The physical sensor can be chosen

\[
C_\tau(u)=\sqrt\tau\begin{pmatrix}u_1 I_2\\2u_2 I_2\end{pmatrix},\qquad Z=I_4.
\]

The exact threshold is

\[
\tau_c=\frac{3z_*(1-z_*)(1-4z_*)}{5-8z_*},
\quad 64z_*^3-100z_*^2+50z_*-5=0,
\quad 0\lt z_*\lt1/4.
\]

There is exactly one root in that interval by the preceding derivative argument. Its approximate values are \(z_*=0.131822025818846\) and \(\tau_c=0.04113588761124224\). These decimals are illustrations; the algebraic description is exact. The rotation \(A\) and anisotropic \(H,D_0\) are not simultaneously diagonalizable over the reals, while the sensor action supplies information jointly to both state coordinates. The result does not assert that arbitrary multidimensional sensing reduces to this covariance-preserving subfamily.

### Fully actuated rotating example

The criterion also applies with a genuine nonzero plant control matrix. With the quarter-turn \(O\) above, take

\[
A=O/2,\quad B=I_2/4,\quad W=3I_2/4,
\quad P=N=I_2,\quad K=-I_2/4,
\quad R=15I_2/16,\quad S=I_2/4-O^\top/8,\quad Q=13I_2/16,
\quad D_0=\operatorname{diag}(1,2).
\]

These specifications are consistent: \(N=R+B^\top PB\), \(K=-(B^\top PA+S^\top)\), and the Riccati equation holds. The stage-cost Schur complement \(Q-SR^{-1}S^\top\) is exactly \(35I_2/48\). Here \(\Gamma=I_2/12\), \(\gamma=1/6\), and \((A,K)\) is observable.

At \(\tau=1\), the storage \(X=I_2/12\) gives a strictly feasible LMI. The leading principal minors of \(-\mathcal L_\tau(X)\), in the stated state/action coordinate order, are

\[
1/8,\qquad1/64,\qquad473/73728,\qquad178321/84934656.
\]

At \(\tau=16\), the local immediate reward matrix \(\gamma M_\tau-N\) is \(\operatorname{diag}(-1/3,1/3)\), so one local probe already gives a positive reward. More concretely, the actual physical one-step experiment \(u=(0,1/20)\), from mean zero and covariance \(I_2\), has

\[
f=\frac{8h^2}{1+32h^2},\qquad
\gamma f-h^2=\frac{19}{32400}\gt0,\qquad h=1/20.
\]

The positive physical reward requires no limiting small-amplitude argument. The theorem therefore certifies bounded advantage at \(\tau=1\) and linear advantage at \(\tau=16\) for this rotating, fully actuated plant. Its intervening exact threshold is the SDP threshold; no uncomputed numerical value is asserted.

All displayed Riccati identities, strict principal-minor checks, the algebraic threshold root bracket, and the local experiment's independent forward/backward second-moment equality are implemented in `code/verify_matrix.py`. Its actual run passed 42 exact assertions and wrote `code/MATRIX_CHECKS.json`, also archived as `results/matrix_checks.json`. These finite checks supplement the proof; they do not establish the general theorem by testing.

### I.5. Scope, inherited machinery, and remaining checks

This proof removes the existence-of-profitable-experiment assumption for a stated multivariate physical bilinear class, and gives a computable exact phase with the boundary included. It retains the observable information-value Gramian assumption. It does not solve the unrestricted matrix problem, does not imply a stationary optimal policy, and does not compute the positive average gain above the threshold.

The stochastic LQ dynamic program, generalized Schur complement, and SDP form must be attributed to their existing literature. Novelty can only be credited, after primary-source comparison, to the exact nonlinear physical bridge, boundary treatment, and concrete class not already covered there. The direct source comparison is given in Appendix J.

## Appendix J. Positioning of the onset and matrix results

The closest model-level predecessors are [SCJ25] and [MZ26], cited in Section 2. The Gaussian filter, observation timing, scalar information parameter, sufficient performance regimes and repeated probing construction are established ingredients. [MZ26, Appendix G.4] also contains the expression later proved to be the exact scalar boundary; Appendix H.2 cautions against automatically extending its scalar thresholds to the multivariate example. The new scalar assertion is the matched essential onset of the optimal average improvement, with a global all-policy converse and a physical achievable lower bound. Its proof changes both sides of the previous quantitative gap. The result does not assert a new formula for the threshold itself.

The local calculations in Appendices G and I belong to stochastic LQ theory with control-dependent noise. [ARCMZ01] supplies the continuous-time generalized Riccati and LMI background, and [ARCZ02] is a directly relevant discrete-time predecessor. Infinite-horizon discrete LMI and semidefinite formulations also occur in [ZZ12] and [ZLL15]. We therefore do not identify the LMI format, the Moore-Penrose recursion or a local quadratic certificate as an independent invention. Appendix I proves that a particular local criterion is exactly equivalent to the original nonlinear, saturating, partially observed physical problem; its failure constructs a finite experiment, and its feasible boundary controls every causal policy in the genuine zero-terminal-cost objective. The scalar-covariance and observability restrictions are part of that theorem.

Controlled-observation average-cost theory already includes [WA08]. Its LQG specialization has separate plant and sensor decisions, and its conclusions include stationary-policy results under its own assumptions. The covariance-completion proof in Appendix F concerns the limit of finite-horizon infima and policies formed by repeating finite experiments, for a stable plant with unbounded states, actions and quadratic costs. It does not prove a stationary optimality equation or an optimizing stationary controller. The comparisons in Section 2 to [DKY24] and [YB08] remain distinct in hypotheses and conclusions.

Inverse-square-root exponential behavior is not new as a mathematical scaling form. For killed branching random walks, [GHS11, Theorem 1.2] gives an explicit leading logarithmic survival constant. [BG11, Theorems 1–2] and [BBS11, Theorem 2] provide related near-critical survival results. These models have branching and killing mechanisms absent from the present controlled Gaussian filter; none of those theorems is invoked to prove (Main1). Finite-horizon exploratory control has also been described through symmetry breaking [TK10]. Our claim concerns the optimal long-run information-value scale in the stated dynamic observation model. We make no universality, thermodynamic or topological-transition claim, and do not identify the limiting constant in the exponent.

The source comparison is bounded. The original model papers and the identified primary theorem passages were inspected; some older stochastic-LQ PDFs had incomplete equation extraction, and [ZLL15] was available at abstract level. Thus no exclusion of every possible prior equivalent result is claimed. All new mathematical arguments above are supplied directly and do not depend on a theorem whose inaccessible hypotheses are being assumed. The papers cited as analogies are not used to transfer a probability result to control.

### Additional references

- **[ZZ12]** Shaowei Zhou and Weihai Zhang. *Discrete-Time Indefinite Stochastic LQ Control via SDP and LMI Methods*. Journal of Applied Mathematics (2012), article 638762. DOI: [10.1155/2012/638762](https://doi.org/10.1155/2012/638762). Selected original publisher theorem and proof prose were inspected; displayed-equation extraction was incomplete.
- **[ZLL15]** Weihai Zhang, Yan Li and Xikui Liu. *Infinite horizon indefinite stochastic linear quadratic control for discrete-time systems*. Control Theory and Technology 13, 230–237 (2015). DOI: [10.1007/s11768-015-4147-x](https://doi.org/10.1007/s11768-015-4147-x). Publisher abstract and bibliographic record inspected; the detailed proof was not obtained.
- **[GHS11]** Nina Gantert, Yueyun Hu and Zhan Shi. *Asymptotics for the survival probability in a killed branching random walk*. Annales de l'Institut Henri Poincaré, Probabilités et Statistiques 47(1), 111–129 (2011). DOI: [10.1214/10-AIHP362](https://doi.org/10.1214/10-AIHP362). [Original article](https://www.numdam.org/item/10.1214/10-AIHP362.pdf), Theorem 1.2 and its stated hypotheses.
- **[BG11]** Jean Bérard and Jean-Baptiste Gouéré. *Survival probability of the branching random walk killed below a linear boundary*. Electronic Journal of Probability 16, paper 14, 396–418 (2011). [Original article](https://emis.de/ft/42852), Theorems 1–2. A different proof and error refinement for a stated branching model; used only for the scaling comparison.
- **[BBS11]** Julien Berestycki, Nathanaël Berestycki and Jason Schweinsberg. *Survival of Near-Critical Branching Brownian Motion*. Journal of Statistical Physics 143, 833–854 (2011). DOI: [10.1007/s10955-011-0224-9](https://doi.org/10.1007/s10955-011-0224-9). [Author-hosted original](https://www.stats.ox.ac.uk/~berestyc/Articles/final.pdf), Theorems 1–2.
- **[TK10]** S. R. H. M. Tonk and H. J. Kappen. *Optimal exploration as a symmetry breaking phenomenon*. Author-laboratory technical report TR1001 (2010). [Original report](https://www.snn.ru.nl/v2/serve.php?doc=paper_Stijn_Bert.pdf). The inspected five-page report studies a finite-horizon binary-parameter problem; no formal journal publication is asserted here.
