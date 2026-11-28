# Finite-load freshness in processor sharing: exact tails and sharp service-design limits

**Research manuscript — 28 November 2026**

## Abstract

We study the stationary age of the freshest delivered timestamp in a lossless egalitarian processor-sharing queue with finitely many independent Poisson classes and arbitrary strictly positive class-dependent service requirements of finite mean. Obsolete jobs remain until completion. A scalar linear Volterra equation determines the complete marginal age transform at every stable load, including the stationary residual-work initialization and a physical idle-renewal correction. We then determine the exact logarithmic tail exponent for every such service family: a positive exponential moment exists precisely until a finite-service-clock denominator first reaches zero, or until the monitored arrival rate is reached. A geometric initial-population tilting argument proves the actual tail limit, beyond identifying a moment-generating-function singularity. For common exponential service this yields an explicit arrival-gap/congestion phase boundary; in the single-source case the transition occurs at load approximately 0.676741, and the exponent scales as the square root of spare capacity near saturation.

The same model admits a sharp service-design theory at fixed arrival rates, service means, and stable load. Stationary freshness approaches the exponential generation-only lower limit in every finite Wasserstein distance if and only if the monitored service requirement tends to zero in probability. All subcritical exponential moments converge as well. The precise cost of an age excess budget is a diverging higher service moment with an explicit leading constant. For several interacting monitored streams, the entire age vector approaches independent exponentials and the weighted higher-moment design problem has a closed asymptotic allocation constant. Every construction uses strictly positive two-point service laws and retains every job. Mean delay is unchanged, while every strictly higher delay moment has a matching power-law cost. Complete earlier transform, service-ordering, source-allocation, boundary, and quadrature proofs are retained.

## Plain-language overview

An update can finish quickly even when earlier work remains in the system. That makes the freshness of the newest completed information different from the delay of a typical job. This paper answers how rare very stale information is, and what service-distribution cost is required to approach the freshest limit allowed by the arrival process.

The tail calculation identifies two regimes. At lower congestion, long gaps between generated updates set the decay rate. At higher congestion, a rare large stationary population can make the decay slower. The proof includes those old jobs explicitly; an empty-system departure formula cannot detect this second mechanism by itself.

For design, most jobs can be made very short while a small fraction become very long, keeping every class mean and the total load fixed. Every job is still retained and eventually completes. Along precisely the service families that concentrate at zero in probability, age approaches the generation-only limit, and several streams approach independent exponential ages simultaneously. The paper quantifies the necessary higher-service-moment cost with an exact constant. Mean delay stays fixed, while higher delay moments diverge at a determined power. The exact leading constant of that higher-delay cost remains open.

## 1. The research question and its observable

A processor-sharing server splits unit processing capacity equally among all unfinished jobs. It can complete a later update before an earlier one, while the earlier update continues consuming capacity. The monitor records the largest arrival timestamp among its completed updates. Its **age** is the time elapsed since that timestamp. This observable differs from the sojourn time of a typical job, the time since the last completion, and the first departure from an initially empty queue.

Let class j have Poisson rate \(\lambda_j\), independent service requirement \(V_j>0\), and finite mean \(m_j\). All exogenous streams and service marks are independent. The aggregate load is \(\rho=\sum_j\lambda_jm_j<1\). The buffer is infinite, no work is discarded or cancelled, and a fixed nonempty monitored class set has rate \(\alpha>0\). These assumptions permit deterministic requirements, atoms, and infinite higher service moments. They do not permit non-Poisson input, critical load, anticipation of service sizes by a scheduler, or replacement of obsolete jobs.

Stationarity converts the age event into a forward event: age exceeds t exactly in distribution when no monitored job arriving after zero has completed by t. Initial jobs are old, with the classical equilibrium-residual product law. This conversion makes scalar service-clock branching methods applicable, but the initial old population remains essential. It is the source of a tail regime absent from the empty-start calculation.

## 2. Main results and how they fit together

### 2.1. Complete transforms and the exact tail rate

Chapter H extends the common-service formula to arbitrary heterogeneous classes. At any Laplace parameter \(q\ge0\), two scalar linear Volterra equations give the ordinary-root transform and its population sensitivity. Their stationary geometric average, together with an explicit idle-renewal term, determines the marginal age transform. The result includes the mean at \(q=0\). It preserves the earlier common-service and exponential formulas as exact special cases.

For the sharp tail statement, write \(G_j\) for the class service CDF and define
\[
w(s)=\sum_j\lambda_j\overline G_j(s),\qquad
W(s)=\int_0^s w(u)\,du,\qquad H(s)=W(s)/\rho.
\]
Here H is the aggregate equilibrium residual CDF. For \(0\le\theta\le\alpha\), let
\[
k_\theta(s)=\alpha-\theta+
\sum_{j\notin M}\lambda_j\overline G_j(s),\qquad
r_\theta=1-W+k_\theta*r_\theta,
\]
where this convolution is with respect to Lebesgue measure. Define
\[
a_{H,\theta}(s)=
\frac{\overline H(s)+\int_{(0,s]}r_\theta(s-u)\,dH(u)}{r_\theta(s)},
\qquad
D_\theta(s)=r_\theta(s)[1-\rho a_{H,\theta}(s)].
\]
Chapter T proves that there exists \(\gamma\in(0,\alpha]\) such that
\[
\lim_{t\to\infty}-\frac1t\log\Pr(A>t)=\gamma,
\qquad
\mathbb E e^{\theta A}<\infty\ \Longleftrightarrow\ 0\le\theta<\gamma
\quad(\theta\ge0),
\]
and
\[
\gamma=\sup\{\theta\in[0,\alpha):D_\theta(s)>0
\text{ for every finite }s\}.
\]
In particular, the moment at the endpoint diverges. If \(D_\alpha\ge0\) everywhere, \(\gamma=\alpha\); otherwise the first zero occurs at an interior parameter and a finite clock. No service density, nonlattice condition, second service moment, or exponential service moment is required. The proof of the logarithmic limit uses an exponentially tilted geometric sum of independent initial families. A transform singularity alone would not justify that conclusion.

For common exponential service of rate \(\mu\), write \(\lambda=\alpha+\beta<\mu\). When \(\beta>0\), congestion reduces the tail exponent below \(\alpha\) precisely when
\[
(\mu-\lambda)^2
<\alpha\lambda\left(\frac\alpha\lambda\right)^{\mu/\beta}.
\]
Theorem T4 gives a unique scalar equation for the exponent inside that regime. In the single-source case, the transition load is the unique solution
\[
(1-\rho_c)^2=\rho_c^2 e^{-1/\rho_c},
\qquad \rho_c\simeq0.6767410571,
\]
and the near-saturation asymptotic is
\[
\gamma\sim\mu\sqrt{2(1-\rho)}.
\]
The low-load regime is governed by gaps in generated updates; the high-load regime is governed by rare stationary congestion. These are asymptotics at fixed system parameters as time tends to infinity. They are distinct from taking a heavy-traffic limit of a rescaled age distribution.

### 2.2. Exact freshness limits and their service cost

Fix one monitored rate \(\alpha\), its service mean m, and the total stable load. Let \(\delta=\mathbb EA-1/\alpha\). A coupling with the first sufficiently short monitored arrival gives the finite-parameter bounds
\[
\frac{1-\mathbb E e^{-\alpha V}}\alpha
\le\delta\le
\frac{1-G(d)}{\alpha G(d)}+
\frac{\mathbb E[V\mathbf1_{V\le d}]}{(1-\rho)G(d)},
\qquad G(d)>0.
\]
This is a comparison for the stationary queue including every old job. An auxiliary queue restores the short arrivals missing before the first selected one; its selected-job sojourn is independent of that arrival time.

Consequently, for fixed means and rates,
\[
V_n\to0\text{ in probability}
\quad\Longleftrightarrow\quad
\mathbb EA_n\to1/\alpha
\quad\Longleftrightarrow\quad
A_n\to\operatorname{Exp}(\alpha)\text{ in every finite }W_p.
\]
Weak convergence to that exponential law alone is also equivalent. Every positive age moment converges, and for each \(\theta<\alpha\), its moment-generating function converges to \(\alpha/(\alpha-\theta)\). Its exact tail exponent therefore approaches \(\alpha\). The bounds are uniform over heterogeneous background laws with load uniformly below one.

For every real \(r>1\), Chapter V identifies the exact cost of an age-excess budget:
\[
\lim_{\varepsilon\downarrow0}\varepsilon^{r-1}
\inf_{\substack{V>0,\ \mathbb EV=m\\
\mathbb EA-1/\alpha\le\varepsilon}}\mathbb EV^r
=\frac{m^r}{\alpha^{r-1}}.
\]
The lower bound holds for every admissible law. The upper bound is attained asymptotically by explicit strictly positive two-point laws, each of exactly the prescribed mean, with a certified finite-budget age bound. The leading constant has no congestion multiplier when the load is fixed below one; the short atom must become correspondingly smaller when congestion is high.

### 2.3. Simultaneous design for interacting streams

For k monitored streams, let \(\delta_i=\mathbb EA_i-1/\alpha_i\), with service means \(m_i\). On the actual stationary queue, \(A_i\ge B_i\), where the \(B_i\) are independent exponential backward arrival times. If and only if every monitored service requirement tends to zero in probability, the full age vector converges in every finite Wasserstein distance to this independent vector. The shared queue's dependence disappears in this limit.

For positive weights \(c_i,w_i\) and \(r>1\), the sharp joint design frontier is
\[
\lim_{\varepsilon\downarrow0}\varepsilon^{r-1}
\inf_{\sum_i c_i\delta_i\le\varepsilon}
\sum_i w_i\mathbb EV_i^r
=\left[\sum_i w_i^{1/r}m_i
\left(\frac{c_i}{\alpha_i}\right)^{(r-1)/r}\right]^r,
\]
where every \(V_i>0\) has its fixed mean and all rates are fixed. The proof does not assume that the age excesses are independent design variables. Its simultaneous two-point construction verifies feasibility in the common queue directly.

For a typical class-i delay \(D_i\), the exact mean remains \(m_i/(1-\rho)\). Higher delay moments satisfy
\[
\frac{\mathbb EV_i^r}{(1-\rho)^r}
\le\mathbb ED_i^r\le K_r(\rho)\mathbb EV_i^r,
\qquad K_r(\rho)=\mathbb E(1+\operatorname{Geom}_0(\rho))^r.
\]
This follows from a stationary immortal-tag service clock and convex domination of its time-average population. Thus the higher-delay optimum has the same budget exponent as the service optimum, with explicit bounding constants. At order two, the constants differ by the factor \(1+\rho<2\). We do not identify the exact higher-delay leading constant.

## 3. Relation to existing work and limits of the claims

The stationary marked-residual product law, the processor-sharing branching time change, and conditional mean-delay insensitivity are classical tools [Z, Gr, NQ]. They are restated or derived where needed; none is presented as a new queueing representation. Kella, Zwart and Boxma [KZB] already determine the empty-system first-departure transform and the single-source empty-start tail exponent. Our stationary tail criterion includes a geometric collection of equilibrium-residual roots and monitored/background marking. This additional initial-state mechanism can strictly reduce the exponent.

Gandarias, Doncel and Assaad [1] study finite-buffer processor-sharing age and provide infinite-buffer exponential numerical results. The unrefereed October 2026 manuscript [EP,3] establishes general-service near-saturation limits, the forward first-fresh-completion representation, and qualitative exponential-tail mechanisms. These are treated as prior results regardless of publication status. The exact stationary finite-load exponent, its phase boundary, and the sharp fixed-mean design frontier above are the additions analyzed here.

Inoue and Mandjes [2] characterize age with a tagged renewal stream, Poisson background, and general service under first-come, first-served scheduling. Their exact distribution and stochastic bounds provide a technically comparable study of multi-stream freshness. Here the inputs are Poisson but processor sharing permits overtaking; Chapter H also permits different class laws. Neither scheduling model is a parameter specialization of the other.

Talak and Modiano [TM] already investigate service-distribution design at fixed mean, age-delay tradeoffs, and service families that place most mass near zero. We do not claim that the qualitative benefit of such variability is new. The results here concern a specified lossless processor-sharing queue, give a necessary and sufficient distributional condition at every stable load, and determine exact higher-service-moment constants for one or several interacting streams. They distinguish mean delay from higher delay moments through a direct processor-sharing proof. The inspected accepted manuscript permits preemption and residual-service resumption; no claim about an error in a different scheduling model or an uninspected final version is required for any argument here.

The transform and tail criterion are analytic characterizations for represented service laws. They are not a black-box certified algorithm for an arbitrary unrepresented CDF. Exact tail prefactors, unrestricted convex-order monotonicity of age, the finite-design joint age transform, and the exact higher-delay-moment constant remain outside the results. Non-Poisson input, finite buffers, cancellation, and load optimization also remain outside the model.

## 4. Reading guide and notation

| Component | Content and proof role |
|---|---|
| Part I, G | Complete common-service transform, zero-parameter boundary, finite-mean tail bounds, all moments, and independent-label allocation |
| Part II | Explicit exponential transform, boundary cases, light-load expansion, allocation, and conservative quadrature certificate |
| Chapter S | Heterogeneous stochastic service-order comparison and stationary population envelope |
| Chapter H | Heterogeneous scalar transform, residual mixture, and idle-renewal closure |
| Chapter V | Selective short-job comparison, ideal freshness iff criterion, service-moment price, and delay bounds |
| Chapter J | Joint independent limit and sharp weighted multistream frontier |
| Chapter T | Positive-parameter root construction, exact logarithmic tail criterion, and exponential phase transition |

| Symbol | Meaning |
|---|---|
| \(A\), \(A_i\) | Stationary freshest-completed-timestamp age |
| \(D(x)\), \(D_i\) | Sojourn time of a tagged size-x job or a typical class-i job |
| \(\alpha,\beta,\lambda\) | Monitored, background, and total arrival rates |
| \(\rho\) | Total mean work arriving per unit time, strictly less than one |
| \(G_j,H\) | Class service CDF and aggregate equilibrium residual CDF |
| \(s\) | Service clock; physical time increases by the current population times ds |
| \(q\ge0,\theta\ge0\) | Laplace parameter and positive exponential-moment parameter, respectively |
| \(\gamma\) | Exact stationary age logarithmic tail-decay rate |
| \(\delta_i,\varepsilon\) | Marginal mean-age excess and allowed weighted excess budget |

Section and equation labels from the earlier complete proofs are retained within their chapters. Common-service restrictions and unproved extensions stated in Parts I–II concern those local theorems; Chapters H, V, J and T explicitly extend the scope stated above. The symbol \(D_\theta(s)\) in Chapter T is a scalar denominator, distinct from a tagged-job delay D. Stieltjes and Lebesgue convolutions are defined locally; their distinction matters for atoms. All algorithms' analytic certificates are distinguished from floating-point diagnostic checks.

**Additional reference [TM].** R. Talak and E. Modiano, *Age-Delay Tradeoffs in Queueing Systems*, IEEE Transactions on Information Theory (2021), DOI [10.1109/TIT.2020.3046412](https://doi.org/10.1109/TIT.2020.3046412). Inspected [accepted author manuscript](https://www.mit.edu/~modiano/papers/CV_J_117.pdf); journal/DOI metadata from the [MIT institutional record](https://dspace.mit.edu/entities/publication/8f2a9cd9-8444-4ad3-a7c0-f593e8d77d75). The final IEEE text and any correction were not obtained. References [Z, KZB, Gr, NQ, EP] are specified in G.10; [1]–[4] are specified after Appendix Q.

---

# Part I. General service laws

## G.1. Model, prior results, and statement of the transform

The server has unit processing capacity and uses egalitarian processor sharing. Every unfinished job receives rate \(1/n\) when \(n\) jobs are present. Arrivals are independent Poisson streams, service requirements are independent of arrivals and stream labels, the buffer is infinite, and obsolete jobs remain until completion. The monitor stores the greatest generation timestamp among its completed jobs. Generation and arrival times coincide. A monitored stream, or a fixed union of streams, has rate \(\alpha\); the other streams have total rate \(\beta\).

The common service requirement \(V\) has distribution \(G\) on \((0,\infty)\). Throughout this part,

\[
\alpha>0,\qquad \beta\geq0,\qquad
\lambda=\alpha+\beta,\qquad
0< m=\mathbb EV<\infty,\qquad \rho=\lambda m<1.
\tag{G.1}
\]

No density, second moment, or positive exponential moment of \(V\) is assumed. Positive atoms, deterministic requirements, mixed laws, and heavy tails are allowed. A mass at zero is excluded from the stated model; no limiting claim at zero monitored rate or critical load is made. The service law is common to all streams. Heterogeneous service laws and joint age transforms are outside the theorem.

Write \(\bar G(s)=1-G(s)\), with \(G\) right-continuous, and \(\widehat G(p)=\mathbb E e^{-pV}\). The equilibrium remaining-work distribution is

\[
H(s)=\frac1m\int_0^s\bar G(u)\,du,
\qquad
\widehat H(p)=\frac{1-\widehat G(p)}{mp},\quad p>0.
\tag{G.2}
\]

For a distribution \(K\) on \((0,\infty)\), use the Stieltjes convolution

\[
(K*f)(s)=\int_{(0,s]}f(s-u)\,dK(u).
\tag{G.3}
\]

The stationary product law of remaining workloads is classical: \(N_0\) is geometric with probabilities \((1-\rho)\rho^n\), and, conditional on \(N_0=n\), the unordered remaining workloads are \(n\) independent copies of \(H\) [Z, Section 2, Theorem 1]. Future input is independent of this state. In particular, the initial work law is \(H\), not \(G\). Its mean can be infinite. The service-clock branching construction used below is also classical [Gr; NQ]; the contribution being evaluated is the resulting tagged, stationary finite-load transform and its closure, not the time change itself.

Fix \(q\geq0\), and put \(c=\lambda+q\). Let \(r=r_q\) and \(v=v_q\) be the unique continuous solutions of

\[
\begin{aligned}
r(s)&=1-\lambda\int_0^s\bar G(u)\,du
       +\int_0^s[c-\beta G(s-u)]r(u)\,du,\\
v(s)&=\int_0^s\bar G(u)\,du
       +\int_0^s[c-\beta G(s-u)]v(u)\,du.
\end{aligned}
\tag{G.4}
\]

They are locally absolutely continuous. Equivalently, almost everywhere,

\[
\begin{aligned}
r'(s)&=cr(s)-\lambda\bar G(s)-\beta(G*r)(s),&r(0)&=1,\\
v'(s)&=cv(s)+\bar G(s)-\beta(G*v)(s),&v(0)&=0.
\end{aligned}
\tag{G.5}
\]

The almost-everywhere qualification matters when \(G\) has atoms. All uses of these equations below retain that qualification. Define

\[
a_H(s)=\frac{\bar H(s)+(H*r)(s)}{r(s)},
\qquad
w_H(s)=\frac{\bar H(s)-\lambda(H*v)(s)+\lambda a_H(s)v(s)}{r(s)}.
\tag{G.6}
\]

Let \(\xi=\xi_q\) be the unique positive solution and let \(e=e_q\) be the associated transform value:

\[
\xi=q+\alpha+\beta\{1-\widehat G(\xi)\},
\qquad e=\widehat G(\xi).
\tag{G.7}
\]

### Theorem G.1. Stationary marginal age transform for general service

Under (G.1), the stationary freshest-timestamp age \(A\) is finite almost surely and has a positive exponential moment. For every \(q\geq0\),

\[
\boxed{
R_A(q):=\mathbb E\int_0^A e^{-qt}\,dt
=(1-\rho)\rho\int_0^\infty
       \frac{w_H(s)}{[1-\rho a_H(s)]^2}\,ds
 +\frac{1-\rho}{1-\rho\widehat H(\xi)}\,
       \frac1{q+\alpha e}.}
\tag{G.8}
\]

The integral is nonnegative and finite, including at \(q=0\). Moreover,

\[
\Phi_A(q):=\mathbb E e^{-qA}=1-qR_A(q),\quad q\geq0,
\qquad \Phi_A(0)=1.
\tag{G.9}
\]

Thus (G.8) at zero gives the mean directly; positive \(q\) values determine the complete marginal distribution. The empty-state term has the equivalent form

\[
\frac{1-\rho}{1-\rho\widehat H(\xi)}\,
       \frac1{q+\alpha e}
=\frac{(1-\rho)\xi}{(q+\alpha e)^2}.
\tag{G.10}
\]

The scalar equations and one operational-time integral are an exact characterization for every service law in (G.1). Effective evaluation requires a supplied effective representation of that law; it is not implicit that an arbitrary probability distribution is a finite numerical input. Section G.8 separates those issues.

The empty-start, single-source formula recovered below was already proved by Kella, Zwart and Boxma [KZB, Section 6, Theorem 3, equation (12)]. Their first-departure exponential-moment result also precedes the present work. The age-tail argument in Section G.6 adapts the population-envelope and early-short-job argument of [EP, Section 3.5, equations (G19)–(G23)]. The broader finite-mean, finite-load, tagged setting and its explicit constants are the extension considered here; the mechanism and the qualitative possibility of light age tails with heavy service tails are not claimed as new.

## G.2. Stationary initialization and the forward stopping problem

For completeness, [Z] is applied by rescaling each work requirement by \(m\), so its mean is one and the total work-processing rate becomes \(1/m\). The balance relation in that theorem reads \(\pi_{n+1}/m=\lambda\pi_n\), which gives \(\pi_n=(1-\rho)\rho^n\). Its conditional residual-product measure becomes (G.2) in the original units. The theorem does not require a service density or second moment. A corresponding integration-by-parts check uses

\[
-\int_0^\infty f'(x)\frac{\bar G(x)}m\,dx
=\frac{f(0)}m-\frac1m\int_{(0,\infty)}f(x)\,dG(x)
\tag{G.11}
\]

for smooth compactly supported test functions. The identity is valid for atomic laws as well. Combined with the usual boundary relation when a residual workload reaches zero, it cancels the arrival and service terms level by level. We use the established stationary-process theorem [Z], rather than asserting that this formal calculation alone proves existence.

Translate the stationary queue by a fixed time \(t\). Jobs already present at the new time zero are ordinary, regardless of their original labels. Post-zero monitored arrivals are red; all other arrivals are ordinary. Let \(T\) be the first red completion time in physical time. A stale completion is irrelevant to this stopping rule. Stationarity gives the event identity in distribution

\[
\Pr(A>t)=\Pr(T>t),\qquad t\geq0.
\tag{G.12}
\]

Indeed, age exceeding \(t\) means that no monitored job generated in the last \(t\) time units has completed by the observation time. Translating that interval gives exactly the absence of a red completion by physical time \(t\). Poisson generation times have no atom at a prescribed endpoint, so endpoint conventions do not change the identity. This is a stationary time translation, not a time-reversal assumption. The same forward representation is used in [EP]. Finiteness, including the required first moment, will be proved directly in Section G.6.

## G.3. Operational time and a linear scalar equation

### G.3.1. A genuine branching construction

During a nonempty excursion, let \(s\) denote service received by each continuously present job, so that

\[
dt=N(s)\,ds.
\tag{G.13}
\]

Every individual lives for its remaining work requirement in this clock. While alive, it independently gives birth to ordinary individuals at rate \(\beta\) and red individuals at rate \(\alpha\). Every new individual has an independent lifetime with law \(G\). This is the familiar processor-sharing branching representation [Gr; NQ]. To check the physical model, the total birth intensity in operational time is \(\lambda N\); after (G.13) it is the constant physical-time intensity \(\lambda\). The type probabilities are \(\beta/\lambda\) and \(\alpha/\lambda\), and each individual's work decreases at physical rate \(1/N\). Superposition and the memoryless property of the independent Poisson birth clocks identify the original marked Poisson arrivals, independently of the supplied initial residual state.

The mean offspring number of a fresh root is \(\lambda m=\rho<1\). Its underlying, unstopped genealogy is therefore finite almost surely. A root with an arbitrary finite lifetime almost surely has finitely many children, each of which starts such a subcritical tree. Consequently, finitely many initial roots with law \(H\) also have a finite underlying genealogy, even when \(\mathbb EH=\infty\). The full operational extinction time and the corresponding physical busy period are finite almost surely. For a fresh root, expected total work, hence expected physical busy time, equals

\[
\mathbb E B_G=m\sum_{j=0}^\infty\rho^j=\frac{m}{1-\rho}.
\tag{G.14}
\]

No claim of finite mean for a busy period initiated by an \(H\)-root is used. Red death stops the killed process; extinction of the underlying branching process is a different event. Empty physical-time intervals are not represented by (G.13) and will be restored separately.

### G.3.2. Root-lifetime conditioning

Let \(a(s;x,y)\) and \(b(s;x,y)\) be the following discounted generating functions, starting with one ordinary or red root of law \(G\). The weight is \(\exp[-q\int_0^sN(u)du]\), the terminal ordinary/red population is marked by \(x^{N_o(s)}y^{N_r(s)}\), the weight is zero after the first red death, and after extinction it is frozen with empty population. Initially \(a(0;x,y)=x\), \(b(0;x,y)=y\), for \(0\leq x,y\leq1\). Put

\[
z(s)=\beta a(s;x,y)+\alpha b(s;x,y),\quad
z_0=\beta x+\alpha y,\quad
g(s)=\exp\!\left(\int_0^s[z(u)-c]du\right),\quad r(s;z_0)=g(s)^{-1}.
\tag{G.15}
\]

If the root lives beyond \(s\), its births over \([0,s]\) give the factor \(g(s)\). If an ordinary root dies at time \(u\leq s\), the births before its death give \(g(s)/g(s-u)\). A red root that has died contributes zero. Conditioning on its lifetime therefore yields

\[
a(s;x,y)=\frac{x\bar G(s)+(G*r)(s)}{r(s;z_0)},
\qquad
b(s;x,y)=\frac{y\bar G(s)}{r(s;z_0)}.
\tag{G.16}
\]

This also justifies the convention at a service atom: death at the operational endpoint has already occurred. Multiplication by \(r\) and differentiation of (G.15) give

\[
r'=cr-z_0\bar G-\beta(G*r),\qquad r(0;z_0)=1,
\tag{G.17}
\]

almost everywhere. Integrating and using Stieltjes–Lebesgue Fubini gives (G.4), with \(\lambda\) in its first forcing term replaced by \(z_0\). Thus no branching or transform formula has been assumed as an axiom of the scalar equation.

Here is also a direct analytic well-posedness argument. Set

\[
J(s)=\int_0^s\bar G(u)du,\qquad
K_q(s)=c-\beta G(s)=q+\alpha+\beta\bar G(s).
\tag{G.18}
\]

For \(0\leq z_0\leq\lambda\), the forcing \(1-z_0J\) is at least \(1-\rho>0\), and \(0<\alpha+q\leq K_q\leq c\). The Lebesgue-convolution Picard series for \(r=1-z_0J+K_q*r\) converges uniformly on every compact interval. Its \(n\)th convolution term has supremum at most \((cS)^n/n!\) on \([0,S]\). Uniqueness follows from the same series or Gronwall's inequality. The analogous series for \(v=J+K_q*v\) also converges. The integrated equations imply local absolute continuity and (G.5). In addition,

\[
r(s;z_0)\geq(1-\rho)e^{(\alpha+q)s}>0,
\qquad
v(s)\geq0.
\tag{G.19}
\]

The probabilistic representation supplies the stronger useful bound \(r(s;\lambda)\geq e^{qs}\), because \(0\leq a,b\leq1\) implies \(z\leq\lambda\). The dependence of \(r\) on \(z_0\) is affine, and

\[
v(s)=-\partial_{z_0}r(s;z_0).
\tag{G.20}
\]

The derivative is independent of \(z_0\), and obeys the second equation in (G.4).

### G.3.3. A different initial remaining-work law

For one ordinary root of law \(K\), with all descendants still having law \(G\), the same conditioning gives

\[
a_K(s;x,y)=\frac{x\bar K(s)+(K*r)(s)}{r(s;z_0)}.
\tag{G.21}
\]

At \(x=y=1\), the common-marker derivative is

\[
w_K(s):=(\partial_x+\partial_y)a_K(s;1,1)
=\frac{\bar K(s)-\lambda(K*v)(s)+\lambda a_K(s)v(s)}{r(s)}.
\tag{G.22}
\]

Although the right side contains a subtraction, it is nonnegative: its probability representation is the discounted expected population before killing, with zero population after extinction. The derivative is legitimate on every finite interval. The alive population is dominated by a Yule pure-birth process of rate \(\lambda\) per individual, whose finite-time population moments are finite. One-sided marker differentiation at one is therefore dominated, and agrees with differentiation of (G.21); the positive denominator also gives a local analytic extension of the latter finite-time expression. In particular,

\[
0\leq a_K(s)\leq1,\qquad w_K(s)\geq0,
\qquad 1-\rho a_H(s)\geq1-\rho>0.
\tag{G.23}
\]

## G.4. Exact closure of empty-state excursions

### G.4.1. Discounted ordinary extinction

For a fresh ordinary root, let \(e\) be the expectation of \(e^{-qB_G}\) on the event that the full busy family becomes extinct without any red death. The full family is finite almost surely, so this event is exactly the event of no red births anywhere in it. Conditioning on the root requirement and its ordinary children gives

\[
e=\widehat G\bigl(q+\alpha+\beta(1-e)\bigr).
\tag{G.24}
\]

The right side is a contraction on \([0,1]\), with Lipschitz constant at most \(\beta m<1\). Alternatively, define \(D(p)=p-c+\beta\widehat G(p)\). Then \(D(0)=-(\alpha+q)<0\), and

\[
D'(p)=1-\beta\mathbb E[V e^{-pV}]\geq1-\beta m>0.
\tag{G.25}
\]

This proves the unique solution (G.7), with \(\alpha+q\leq\xi\leq c\) and \(0< e<1\). The endpoints coincide when \(\beta=0\). For an ordinary initial root of law \(K\), the analogous extinction weight is

\[
e_K=\widehat K(\xi).
\tag{G.26}
\]

Bounded convergence applied to the finite underlying family gives \(a(s;1,1)\to e\) and \(b(s;1,1)\to0\). Hence \(z(s)\to\beta e\), and the almost-everywhere logarithmic derivative \(r'/r=c-z\) tends to \(\xi\).

### G.4.2. A ratio identity without a renewal asymptotic assumption

Let \(w_G=(\partial_x+\partial_y)a\) and \(w_R=(\partial_x+\partial_y)b\), evaluated at one. Starting a fresh busy excursion with the random type of the first arrival gives the discounted-population function

\[
w_{\mathrm{mix}}(s)=\frac{\beta w_G(s)+\alpha w_R(s)}\lambda
=\left(\frac{v(s)}{r(s)}\right)'\quad\hbox{a.e.}
\tag{G.27}
\]

To see the equality, (G.17) implies \(z=c-r'/r\), while the common-marker direction changes \(z_0\) by \(\lambda\). Differentiate using (G.20). Thus \(v/r\) increases from zero to

\[
U_{\mathrm{mix}}=\int_0^\infty w_{\mathrm{mix}}(s)ds,
\qquad
U_{\mathrm{mix}}\leq\frac1q\ (q>0),\qquad
U_{\mathrm{mix}}\leq\frac m{1-\rho}\ (q\geq0).
\tag{G.28}
\]

These are physical-time occupation bounds: the killed excursion is no longer than the full unmarked busy period. The second follows from (G.14), and is the reason the following argument also works at \(q=0\).

Put \(B(p)=(1-\widehat G(p))/p\). For every \(p>\xi\), the convergence of \(r'/r\) implies an exponential upper bound on \(r\) with any growth rate strictly between \(\xi\) and \(p\). The bound \(v\leq U_{\mathrm{mix}}r\) gives the same integrability for \(v\). Laplace-transforming (G.5) is therefore justified and yields

\[
\widehat r(p)=\frac{1-\lambda B(p)}{D(p)},
\qquad
\widehat v(p)=\frac{B(p)}{D(p)},
\qquad p>\xi.
\tag{G.29}
\]

Here hats on \(r,v\) denote ordinary time Laplace integrals, whereas hats on \(G,H\) denote distribution transforms. No integrability at or below \(\xi\) is assumed. As \(p\downarrow\xi\), \(D(p)\downarrow0\) and the numerator of \(\widehat r\) tends to

\[
1-\lambda B(\xi)=\frac{q+\alpha e}{\xi}>0.
\tag{G.30}
\]

Consequently \(\widehat r(p)\to\infty\). The ratio \(\widehat v(p)/\widehat r(p)\) is the average of \(v(s)/r(s)\) under the probability density proportional to \(e^{-ps}r(s)\). Its mass on any fixed compact interval tends to zero. Since \(v/r\) is bounded and tends to \(U_{\mathrm{mix}}\), splitting this average at a sufficiently large fixed time proves convergence to \(U_{\mathrm{mix}}\). Combining this elementary weighted-average argument with (G.29) gives

\[
\boxed{U_{\mathrm{mix}}=\frac{1-e}{q+\alpha e}.}
\tag{G.31}
\]

This derivation does not require a pole expansion, a renewal-density theorem, a nonlattice service law, or a finite second service moment.

### G.4.3. Restoring every idle interval

Let \(T_0\) be the first monitored completion starting from an empty physical queue, and let \(R_0(q)=\mathbb E\int_0^{T_0}e^{-qt}dt\). Its mean is finite before the following renewal equation is solved. Indeed, unmarked cycles consist of an exponential idle interval and a full busy period with mean (G.14). The first-arrival label in each cycle is monitored with probability \(\alpha/\lambda\), independently of the unmarked cycle. By the end of the first such cycle a monitored completion has occurred. Therefore

\[
\mathbb E T_0\leq
\frac{\lambda}{\alpha}\left(\frac1\lambda+\frac m{1-\rho}\right)
=\frac1{\alpha(1-\rho)}<\infty.
\tag{G.32}
\]

An idle interval contributes \(1/c\) to expected discounted occupation and discounts the first arrival by \(\lambda/c\). Its following busy excursion contributes \(U_{\mathrm{mix}}\). An unsuccessful excursion must start ordinary, and its discounted return-to-empty weight is \(\beta e/\lambda\). The strong Markov property at that return gives

\[
R_0(q)=\frac1c+\frac\lambda c U_{\mathrm{mix}}
                 +\frac{\beta e}{c}R_0(q).
\tag{G.33}
\]

Substitution of (G.31) and \(\xi=c-\beta e\) simplifies this to

\[
\boxed{R_0(q)=\frac1{q+\alpha e},\qquad
F_0(q):=\mathbb E e^{-qT_0}=\frac{\alpha e}{q+\alpha e}.}
\tag{G.34}
\]

All equations here hold also at zero. They account for any number of background-only busy cycles; omitting them would solve a different physical-time problem.

When \(\beta=0\), (G.34) is exactly

\[
F_0(q)=\frac{\alpha\widehat G(\alpha+q)}
                  {q+\alpha\widehat G(\alpha+q)}.
\tag{G.35}
\]

This is the pre-existing first-departure transform [KZB, Theorem 3, equation (12)] for an empty symmetric queue, including processor sharing. We claim no novelty for (G.35). The tagged closure (G.34) and the stationary old-work mixture still have to be established; the empty single-source result alone does not identify stationary age.

There is a further classical composition behind the form of (G.34). If \(B_\beta\) is a busy period generated by one \(G\)-job with only rate-\(\beta\) input, its transform \(h(u)\) satisfies \(h(u)=\widehat G(u+\beta[1-h(u)])\). Hence \(h(q+\alpha)=e\), and (G.34) has the same algebraic form as the Kella–Zwart–Boxma single-source formula with the effective requirement \(B_\beta\). Our independent argument above proves the identity for the stated processor-sharing process. It does not assert an unproved pathwise clustering equivalence between processor sharing and a last-come-first-served queue. This known-form composition is not counted as an independent major novelty; the stationary equilibrium-residual occupation term remains essential.

## G.5. Geometric averaging proves the stationary transform

Conditional on \(N_0=n\), the initial \(H\)-root families are independent in operational time. Their discounted generating function is \(a_H(s;x,y)^n\). Common-marker differentiation gives \(n a_H(s)^{n-1}w_H(s)\), the discounted expected total population before the first red death, with extinction assigned zero population. By (G.13) its integral is the discounted physical occupation before that first busy segment is absorbed by success or emptiness. The discounted probability of emptiness without success is \(\widehat H(\xi)^n\), after which the empty-state value is \(R_0(q)\). The formula includes \(n=0\), with zero initial-busy contribution and immediate value \(R_0\).

All occupation terms are nonnegative, so Tonelli's theorem allows integration and geometric summation, initially even as extended integrals:

\[
\begin{aligned}
\sum_{n\geq1}(1-\rho)\rho^n n a_H^{n-1}w_H
 &=\frac{(1-\rho)\rho w_H}{(1-\rho a_H)^2},\\
\sum_{n\geq0}(1-\rho)\rho^n\widehat H(\xi)^n
 &=\frac{1-\rho}{1-\rho\widehat H(\xi)}.
\end{aligned}
\tag{G.36}
\]

Using (G.12) and (G.34) proves (G.8). Section G.6 proves the required finiteness without assuming a finite mean for \(H\). The pathwise identity \(e^{-qA}=1-q\int_0^Ae^{-qt}dt\) proves (G.9), with its stated convention at zero. Finally,

\[
1-\rho\widehat H(\xi)
=1-\frac{\lambda(1-e)}\xi
=\frac{q+\alpha e}{\xi},
\tag{G.37}
\]

which gives (G.10). This completes the transform argument apart from the finiteness established next.

## G.6. Explicit exponential tails with only a finite service mean

### Theorem G.2. A distribution-uniform finite-load tail bound

Choose

\[
m< d<\frac1\lambda,\qquad
0<\eta<1-\lambda d,\qquad
a_*:=\frac{1-\eta}{d}>\lambda,
\qquad
0<\theta<\min\{-\log\rho,\log(a_*/\lambda)\}.
\tag{G.38}
\]

Define the positive constants

\[
C_\theta=\frac{1-\rho}{1-\rho e^\theta},\qquad
c_1=\theta a_*-\lambda(e^\theta-1),\qquad
c_{2,*}=\alpha(1-m/d)\eta.
\tag{G.39}
\]

Then, for every \(t\geq0\),

\[
\Pr(A>t)\leq C_\theta e^{-c_1t}+e^{-c_{2,*}t}.
\tag{G.40}
\]

One may replace \(c_{2,*}\) by the sharper \(c_2=\alpha G(d)\eta\). The constants in (G.39) depend only on the two arrival rates and the service mean, after choosing \(d,\eta,\theta\) from those parameters. In particular, (G.40) is uniform over all strictly positive service laws with that mean and those fixed rates.

**Proof.** This adapts the population-envelope and early-short-job argument of [EP, Section 3.5]; the choices below avoid any near-zero regular-variation condition. Let \(M_t\) be the total number of arrivals during \((0,t]\). At every physical time \(u\leq t\), the number in the queue is at most \(N_0+M_t\). Suppose a monitored job with requirement at most \(d\) arrives by \(\eta t\), and \(N_0+M_t\leq a_*t\). If that job has not completed by \(t\), it has remained present for at least \((1-\eta)t\), receiving service rate at least \(1/(N_0+M_t)\) throughout that interval. It therefore receives at least

\[
\frac{(1-\eta)t}{N_0+M_t}\geq\frac{1-\eta}{a_*}=d
\tag{G.41}
\]

units of work, which forces completion by \(t\). This reasoning includes equality and uses the queue convention that a job departs when its required work is exhausted. Thus \(\{T>t\}\) is contained in the union of a large-population event and the event of no such early short monitored arrival. Independence of those two events is unnecessary.

Since \(N_0\) is geometric and independent of the future Poisson input,

\[
\Pr(N_0+M_t>a_*t)
\leq\mathbb E e^{\theta N_0}\,
      e^{\lambda t(e^\theta-1)-\theta a_*t}
=C_\theta e^{-c_1t}.
\tag{G.42}
\]

The derivative of \(\theta a_*-\lambda(e^\theta-1)\) is positive on \((0,\log(a_*/\lambda))\), proving \(c_1>0\). Poisson thinning gives probability \(e^{-\alpha G(d)\eta t}\) of no early short monitored job. Markov's inequality gives \(G(d)\geq1-m/d>0\). The union bound and (G.12) prove (G.40), including \(t=0\) by its trivial upper bound. Neither \(\mathbb EH\) nor any service-tail moment beyond \(m\) entered the proof. \(\square\)

A canonical admissible choice is

\[
d=\frac{m+1/\lambda}{2},\quad
\eta=\frac{1-\rho}{4},\quad
a_*=\frac{\lambda(3+\rho)}{2(1+\rho)},\quad
\theta=\frac12\min\{-\log\rho,\log(a_*/\lambda)\},\quad
c_{2,*}=\frac{\alpha(1-\rho)^2}{4(1+\rho)}.
\tag{G.43}
\]

The rate deteriorates at critical load or zero monitored rate; no uniformity in either of those limits is asserted. The estimate allows a positive lower service endpoint, including deterministic service. Prior work [EP] already establishes light age tails despite potentially infinite service variance under its own near-saturation and lower-tail assumptions. The difference here is the stated all-stable-load finite-mean tagged scope and the explicit uniform constants, not a claim that this qualitative phenomenon was previously unknown. Empty-start first departures also have a much earlier exponential-moment result [KZB, Section 7, Corollary 1 and Remark 6], under a different initial condition.

An especially simple mean-only bound avoids any search for \(\theta\). Keep \(d,\eta,a_*\) from (G.43), put \(\varepsilon=1-\rho\), and instead choose \(\theta=\varepsilon/[4(1+\rho)]\). Then \(a_*/\lambda=1+2\theta\), \(0<\theta<1/4\), and the inequalities in (G.38) hold. Since \(e^\theta-1-\theta\leq\theta^2/[2(1-\theta)]\leq2\theta^2/3\), we have \(c_1\geq\lambda\theta^2\geq\alpha\theta^2\). Also \(C_\theta\leq\varepsilon(1-\theta)/(\varepsilon-\theta)\leq4/3\) and \(c_{2,*}\geq\alpha\theta^2\). Thus, with the explicit, nonoptimal rate

\[
c_*:=\frac{\alpha(1-\rho)^2}{16(1+\rho)^2}>0,
\qquad \Pr(A>t)\leq\frac73 e^{-c_*t},
\tag{G.43a}
\]

we obtain the convenient consequences

\[
\mathbb E e^{c_*A/2}\leq\frac{10}3,
\qquad
\mathbb EA^p\leq\frac73\Gamma(p+1)c_*^{-p},\quad p>0.
\tag{G.43b}
\]

No sharpness or optimal decay-rate claim is made for \(c_*\).

### Corollary G.3. All real moments and a positive exponential moment

For any \(0<\gamma<\min(c_1,c_{2,*})\),

\[
\mathbb E e^{\gamma A}
\leq C_\gamma:=(1+
\frac{\gamma C_\theta}{c_1-\gamma}
+\frac{\gamma}{c_{2,*}-\gamma})<\infty.
\tag{G.44}
\]

For every real \(p>0\),

\[
\mathbb EA^p\leq
\Gamma(p+1)\left(\frac{C_\theta}{c_1^p}+
                         \frac1{c_{2,*}^p}\right)<\infty.
\tag{G.45}
\]

Both statements follow by integrating the survival bound, using Tonelli. They justify the \(q=0\) step in Theorem G.1. They also imply \(\mathbb EA^k=(-1)^k\Phi_A^{(k)}(0)\) for positive integers \(k\), either as right derivatives or through the probability transform's local negative-\(q\) extension. No extension of the Volterra formula to negative \(q\) is asserted or needed.

### Corollary G.4. A certified infinite-interval truncation bound

Let \(I_q(S)\) be the first integral contribution in (G.8), including its prefactor, restricted to \([0,S]\). Then for every \(q\geq0\),

\[
0\leq I_q(\infty)-I_q(S)
\leq\frac{C_\theta e^{-(q+c_1)S}}{q+c_1}
       +\frac{e^{-(q+c_{2,*})S}}{q+c_{2,*}}.
\tag{G.46}
\]

For \(q>0\) there is also the simpler bound \(e^{-qS}/q\). To prove (G.46), on each path the initial-busy contribution after operational time \(S\) starts at physical time at least \(S\), because \(N\geq1\) while busy. That busy segment ends no later than the full first-red-completion time \(T\). Its omitted discounted occupation is therefore bounded by \(\int_S^T e^{-qt}dt\), interpreted as zero if \(T\leq S\). Take expectations and integrate (G.40). This proves the bound for the full stationary integral and remains valid at zero despite a possibly infinite mean equilibrium residual requirement. It controls only the omitted tail; errors in finite-interval integration or arithmetic require their own bounds.

Using (G.43a) gives the all-parameter mean-only alternative

\[
0\leq I_q(\infty)-I_q(S)
\leq\frac{7e^{-(q+c_*)S}}{3(q+c_*)},\qquad q\geq0.
\tag{G.46a}
\]

## G.7. Analytical specializations and independent checks

### G.7.1. Recovery of the exponential formulas

Let \(G(s)=1-e^{-\mu s}\). Then \(H=G\), \(m=1/\mu\), and differentiating the root-lifetime formulas (G.16) gives the autonomous system

\[
\begin{aligned}
a'&=\beta a^2+\alpha ab-(\lambda+\mu+q)a+\mu,\\
b'&=\beta ab+\alpha b^2-(\lambda+\mu+q)b.
\end{aligned}
\tag{G.47}
\]

It has the same initial markers and is exactly the Riccati-based system evaluated in the exponential specialization of this manuscript. Local uniqueness, followed by the bounded probability solution, identifies the functions globally. At marker one, \(a_H\) equals that specialization's \(a_q\), and \(w_H\) equals its \(w_q\). If \(r_+\) denotes the larger root used in that specialization, direct substitution gives

\[
\xi=r_+-\mu,\qquad e=\frac\mu{r_+},\qquad
q+\alpha e=\frac{\alpha\mu+q r_+}{r_+},\qquad
(r_+-\lambda)(r_+-\mu)=\alpha\mu+q r_+.
\tag{G.48}
\]

These identities turn the idle term of (G.8) into the old idle term. The probability identity (G.9) then recovers the same age transform. Thus recovery is analytic, not inferred from numerical agreement. The new reciprocal \(r(s)\) is not the old root \(r_+\) or \(r_-\); if \(g_q\) is the old exponential function, then \(r(s)=e^{-\mu s}/g_q(s)\).

### G.7.2. A genuine atomic example

For \(G=\delta_d\), with \(\lambda d<1\), the stationary old-work law is uniform on \((0,d)\), and the scalar equations reduce almost everywhere to

\[
\begin{aligned}
r'(s)&=cr(s)-\lambda\mathbf1_{\{s< d\}}
                 -\beta\mathbf1_{\{s\geq d\}}r(s-d),\\
v'(s)&=cv(s)+\mathbf1_{\{s< d\}}
                 -\beta\mathbf1_{\{s\geq d\}}v(s-d).
\end{aligned}
\tag{G.49}
\]

Initial values are \(r(0)=1,v(0)=0\), and the equations are solved successively on intervals of length \(d\). The value assigned to a derivative at \(s=d\) does not change any integral. Equation (G.7) becomes \(\xi=q+\alpha+\beta(1-e^{-d\xi})\). For \(\beta=0\), the already-known empty-start transform (G.35) becomes \(\alpha e^{-(\alpha+q)d}/[q+\alpha e^{-(\alpha+q)d}]\). This example illustrates why a global smooth-density assumption or the exponential case's global second-derivative quadrature bound cannot be silently imposed on general \(G\).

### G.7.3. Independent physical-time Erlang checks

The accompanying `results/physical_erlang2_certificates.json` contains enclosures obtained from a physical-time chain, independently of (G.4)–(G.8). Its state counts ordinary and red jobs in the two exponential phases of an Erlang-2 requirement. Each phase has per-job rate \(2/n\) under processor sharing. An ordinary phase-two completion removes a job; a red phase-two completion kills successfully. The initial remaining requirement is the equal mixture of Erlang-1 and Erlang-2, conditional on geometric stationary population. Overflow values zero and one bound the finite-cap solutions. Exact rational residuals divided by \(q>0\), plus the exact geometric initial tail, certify the numerical linear solves; displayed endpoints are rounded outward. The independently reviewed implementation is `code/verify_physical_erlang2.py`.

All rows below use mean-one Erlang-2 requirements. The displayed formula values come from `code/evaluate_general_service.py`, an ordinary floating-point ODE embedding of the convolutions. They are consistency diagnostics, not certified evaluations of the Volterra integral.

| \(\alpha\) | \(\beta\) | \(q\) | certified lower | certified upper | formula diagnostic |
|---|---|---|---|---|---|
| 0.1 | 0.15 | 0.4 | 0.13010044090574444 | 0.13010044326727044 | 0.13010044111311592 |
| 0.3 | 0 | 0.7 | 0.1522832789421794 | 0.15228328130990132 | 0.152283279036465 |
| 0.2 | 0.3 | 0.4 | 0.1945084883132609 | 0.19451201264117818 | 0.19450868206597383 |

Every diagnostic value lies in its independent interval. Deliberately replacing \(H\) by \(G\) in the first row gives `0.1291443826417873`, which the independent interval rejects. This negative control tests a substantive initialization error that exponential service would conceal.

At \((\alpha,\beta,q)=(0.2,0.3,0.4)\), the old physical-time exponential checker gives the disjoint mean-one exponential interval `[0.2090868628426827, 0.20908686284268713]`. Together with the third row this certifies service-law dependence at identical mean and load. General service-law sensitivity is already present in [EP]; this is an independently certified finite-load instance, not a first observation of that phenomenon and not a proof of a variability ordering. Three checks do not replace the all-parameter proof above. Reproduction details and limitations are recorded in `SECONDARY_REPRODUCTION.md`.

## G.8. Effective evaluation and moment computation: precise limits

Theorems G.1–G.4 quantify over real parameters and probability laws. They are analytical results even when those objects are not computably represented. An effective algorithm must receive a name or finite description of the primitive service law and parameters. A name may supply certified rational approximations to primitives with specified errors; it must not contain an oracle for the target age transform or moments.

The Picard representation in Section G.3 gives a useful finite-window error bound. If the series for \(r\), with \(z_0=\lambda\), is truncated after convolution order \(N\), then on \([0,S]\) its uniform error is at most

\[
e^{cS}\frac{(cS)^{N+1}}{(N+1)!}.
\tag{G.50}
\]

For \(v\), multiply this bound by \(m\), since \(0\leq J\leq m\). The bound follows by summing the factorial majorant, using \((N+1+j)!\geq(N+1)!j!\). If a represented law allows certified evaluation of the finite convolutions and remaining Stieltjes integrals, (G.50) controls the Volterra truncation. A supplied uniform residual of size \(\varepsilon\) in the integrated equation also gives a solution error at most \(\varepsilon e^{cS}\) by Gronwall. These statements do not claim that pointwise CDF access alone supplies every needed certified integral, particularly in the presence of unspecified atoms.

A concrete effective subclass is a finite phase-type law with rational transient generator \(Q\) and rational initial row vector \(\pi\), with absorption almost sure and \(\pi\mathbf1=1\). Let \(t=-Q\mathbf1\), \(m=\pi(-Q)^{-1}\mathbf1\), and \(\pi_H=\pi(-Q)^{-1}/m\). It has \(\bar G(s)=\pi e^{Qs}\mathbf1\) and \(\bar H(s)=\pi_H e^{Qs}\mathbf1\). Introduce vector functions \(u,y_r,y_v\). Equations (G.4) are exactly embedded in the finite linear constant-coefficient system

\[
\begin{aligned}
u'&=Qu,&u(0)&=\mathbf1,\\
y_r'&=Qy_r+t r,&y_r(0)&=0,\\
y_v'&=Qy_v+t v,&y_v(0)&=0,\\
r'&=cr-\lambda\pi u-\beta\pi y_r,&r(0)&=1,\\
v'&=cv+\pi u-\beta\pi y_v,&v(0)&=0.
\end{aligned}
\tag{G.51}
\]

Indeed, \(y_r(s)=\int_0^se^{Qx}t r(s-x)dx\) and similarly for \(y_v\). Thus \((H*r)=\pi_Hy_r\), \((H*v)=\pi_Hy_v\), and (G.6) follows from this same finite system. The root (G.7) uses the rational function \(\widehat G(p)=\pi(pI-Q)^{-1}t\). Its derivative lower bound (G.25) and a bracket in \([\alpha+q,c]\) allow certified root refinement. For exact rational parameters strict stability and \(\beta=0\) can be checked exactly, and a zero value of \(\beta\) gives \(\xi=c\) directly. For primitive real names, no equality decision is required. First certify \(0<\ell\leq1-\beta m\), enclose the initial bracket by rational endpoints, and evaluate \(D(b)\) at its midpoint \(b\) by a rational interval \([L,U]\). A certified sign permits bisection. If \(0\in[L,U]\), the root lies within \(b\pm\max(|L|,|U|)/\ell\); intersect this interval with the current bracket. Refining \([L,U]\) to width at most \(\ell\) times one eighth of the current bracket width ensures contraction whenever the sign remains undecided. Stop by bracket width, without waiting to decide whether \(\beta=0\) or \(D(b)=0\). Certified primitive real names and the stated strict assumptions allow precision refinement until the other required positive margins are witnessed.

This yields a constructive route to arbitrary accuracy for this subclass. Write (G.51) as \(Y'=MY\). Its matrix-exponential Taylor series has an explicit norm remainder bounded by \(e^{\|M\|S}(\|M\|S)^{n+1}/(n+1)!\) times \(\|Y(0)\|\). Derivatives of order \(j\) have norm at most \(\|M\|^j e^{\|M\|S}\|Y(0)\|\). The deterministic lower bounds \(r\geq1\) and \(1-\rho a_H\geq1-\rho\) therefore yield finite explicit derivative and arithmetic-error bounds for the rational integrand on any fixed interval. Validated quadrature, root refinement and (G.46) can be refined until a requested positive error is met. This is an existence and error-control argument for an effective procedure; a general phase-type interval implementation is not claimed to have been delivered. The current Erlang ODE diagnostics are not such an implementation. The exponential specialization retains its separately implemented full quadrature certificate.

For integer moments, the same finite-difference argument as in the exponential specialization avoids differentiating the general improper integral. For \(k\geq1\) and \(h>0\),

\[
D_k(h):=h^{-k}\sum_{j=0}^k(-1)^j\binom{k}{j}\Phi_A(jh)
=\mathbb E\left[\left(\frac{1-e^{-hA}}h\right)^k\right],
\tag{G.52}
\]

and

\[
0\leq\mathbb EA^k-D_k(h)
\leq\frac{kh}{2}\mathbb EA^{k+1}
\leq\frac{kh(k+1)!C_\gamma}{2\gamma^{k+1}}.
\tag{G.53}
\]

The first inequality uses \(0\leq x-(1-e^{-hx})/h\leq hx^2/2\) and \(x^k-y^k\leq kx^{k-1}(x-y)\) for \(0\leq y\leq x\). The final inequality follows from (G.44). Approximating every transform value with absolute error at most \(\varepsilon_\Phi\) adds at most \(2^k\varepsilon_\Phi/h^k\). First choose \(h\) using (G.53), then transform accuracy, to obtain a certified integer-moment approximation wherever a certified transform evaluator is available. The existence of all real moments for arbitrary \(G\) does not by itself furnish such an evaluator.

## G.9. Independent labels and allocation extend to the general service law

Fix the unmarked input rate \(\lambda\) and service law \(G\). Independently label each input monitored with probability \(p\in(0,1]\), so \(\alpha=p\lambda\). Let \(K_t\) be the number of jobs generated during \((-t,0]\) that have completed by time zero in the unmarked stationary queue. It is finite almost surely and its law does not depend on \(p\). The common label-independent service law and the absence of cancellation make labels independent of this unmarked trajectory. Therefore

\[
\Pr(A_p>t)=\mathbb E(1-p)^{K_t},\qquad
M_r(p):=\mathbb EA_p^r
=r\int_0^\infty t^{r-1}\mathbb E(1-p)^{K_t}dt,
\quad r>0.
\tag{G.54}
\]

For every integer \(k\geq1\), every \(p\in(0,1)\), and also at \(p=1\) with left derivatives,

\[
(-1)^k M_r^{(k)}(p)
=r\int_0^\infty t^{r-1}
\mathbb E[(K_t)_k(1-p)^{K_t-k}]dt>0.
\tag{G.55}
\]

Terms with \(K_t< k\) are zero and \(0^0=1\). To justify differentiation, work on \([p_0,1]\), with \(0< p_0<1\). For a constant depending on \(p_0,k\), the integrand's count factor is bounded by that constant times \((1-p_0/2)^{K_t}\): polynomial growth is absorbed by the ratio between the two geometric factors. Equation (G.45), applied at monitored fraction \(p_0/2\), makes the dominating tail integral finite. Dominated differentiation and continuity then prove the identity, including the one-sided endpoint.

For strictness, it suffices that \(\Pr(K_t=k)>0\) on a nonempty interval of times. Choose finite \(D\) with \(G(D)>0\), start the interval empty (probability \(1-\rho>0\)), require exactly \(k\) arrivals in separated short windows, no others, and all their requirements at most \(D\). Separating the windows by more than \(D\) makes each job finish before the next arrives; a sufficiently long final observation interval contains exactly these \(k\) completed jobs. The event has positive probability for an interval of sufficiently large \(t\). This argument is needed for deterministic or positive-minimum service: the stronger assertion \(\Pr(K_t\geq k)>0\) for every arbitrarily small \(t\) would be false.

In particular every positive real age moment is strictly decreasing and strictly convex in monitored input fraction. For finitely many independently marked positive-rate sources at fixed total \(\lambda\), any positive weighted sum of fixed positive real moment costs has a unique minimizing allocation in the open probability simplex. Existence follows because each cost diverges at its zero-rate boundary: the age is at least the time since the latest monitored generation, an exponential variable of rate \(p\lambda\), giving

\[
M_r(p)\geq\frac{\Gamma(r+1)}{(p\lambda)^r}\longrightarrow\infty
\quad\hbox{as }p\downarrow0.
\tag{G.56}
\]

Continuity and boundary divergence give an interior minimizer, and strict convexity gives uniqueness. At that minimizer the weighted marginal derivatives are equal, with the simplex constraint enforced by one multiplier. This is an extension of the original independent-label consequence, not a separate principal novelty claim. A fixed union of streams is handled by its aggregate rate in Theorem G.1; allocating overlapping monitored groups is a different constrained problem and is not covered by the simple independent-source simplex statement. No independence or joint transform of different ages is asserted.

## G.10. References specific to the general-service chapter

- **[Z]** S. Zachary, “A Note on Insensitivity in Stochastic Networks,” *Journal of Applied Probability* **44**(1), 238–248 (2007). DOI: [10.1239/jap/1175267175](https://doi.org/10.1239/jap/1175267175). The stationary residual-product theorem is Section 2, Theorem 1. [Publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/42938DEFFEAB46B4480941B5CED4B19E/S0021900200002837a.pdf/a-note-on-insensitivity-in-stochastic-networks.pdf).
- **[KZB]** O. Kella, B. Zwart, and O. Boxma, “Some Time-Dependent Properties of Symmetric M/G/1 Queues,” *Journal of Applied Probability* **42**(1), 223–234 (2005). DOI: [10.1239/jap/1110381382](https://doi.org/10.1239/jap/1110381382). Section 6, Theorem 3, equation (12), gives the empty first-departure transform; Section 7 gives its distribution and positive exponential moments, without a service-moment condition. [Publisher full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9A0CBF7C3D20098ABBF14B8AA3F03E88/S0021900200000176a.pdf/div-class-title-some-time-dependent-properties-of-symmetric-m-g-1-queues-div.pdf).
- **[Gr]** S. Grishechkin, “On a Relationship between Processor-Sharing Queues and Crump–Mode–Jagers Branching Processes,” *Advances in Applied Probability* **24**(3), 653–698 (1992). DOI: [10.2307/1427484](https://doi.org/10.2307/1427484). This is an antecedent of the processor-sharing branching representation; the present derivation states the needed special case directly. The publisher abstract and metadata were inspected, but the full 1992 article was not obtained in this review. Its citation is an ancestry acknowledgment, not a claim of a complete formula-level collision audit of that article.
- **[Lu]** Y. Lu, “Stationary Performance Analysis of Grishechkin Processor-Sharing Queues: An Integral Equation Approach,” arXiv:2103.09309v1 (2021). [Full text](https://arxiv.org/pdf/2103.09309). The literature review inspected Sections 1–4: the targets are stationary additive metrics, chiefly system size, with bounded-service and batch-arrival assumptions. Its branching and integral-equation methodology is relevant prior work; those stated targets differ from the freshest-timestamp first-completion functional considered here. This distinction does not assert that the general methodology is new.
- **[NQ]** R. Núñez Queija, “Sojourn Times in Non-Homogeneous QBD Processes with Processor Sharing,” CWI report PNA-R9901 (1999), subsequently *Stochastic Models* **17**(1), 61–92 (2001). DOI: [10.1081/STM-100001400](https://doi.org/10.1081/STM-100001400). Section 4 and Remark 4.4 discuss the per-individual representation and its earlier ancestry. [CWI full text](https://ir.cwi.nl/pub/4569/04569D.pdf).
- **[EP]** Anonymous EvidencePress, “Small service requirements determine information freshness near saturation,” version `1.0.0-candidate`, 20 October 2026, unrefereed AI-assisted manuscript. DOI: [10.5281/zenodo.23501620](https://doi.org/10.5281/zenodo.23501620). Inspected [fixed full text](https://github.com/ipitchford/processor-sharing-freshness/blob/10b74a2b6e201d986710d3abdb34eaa8535341ba/paper.md), full-file SHA256 `3885167c448a266e0b139e6af38166246ef48fc35fe869c270eed94c4ea67e9c`. Its Section 3.5, equations (G19)–(G23), supplies the population-envelope, early-short-job and Chernoff tail mechanism adapted in Section G.6. Its service-law sensitivity and forward first-completion representation are also prior to this chapter. Its unrefereed status does not remove these results from the novelty comparison.

# Part II. Explicit exponential-service formulas and numerical certificates

This part specializes the model to a common exponential service law. Its numbered formulas and proofs also establish the original finite-load exponential target in full. The symbols used here, including the spectral roots r-plus and r-minus, are local to this specialization and should not be confused with the reciprocal function r in Part I.

## 2. Model and notation

There are finitely many independent Poisson arrival streams. A job's arrival time is also its generation timestamp. Every job has an independent exponential service requirement with rate \(\mu>0\), independently of its stream label and all arrivals. Total processing capacity is one unit of work per unit time. With \(n>0\) jobs present, every job receives service at rate \(1/n\); equivalently, its instantaneous completion rate is \(\mu/n\).

The buffer is infinite and there is no cancellation, loss, or replacement. In particular, obsolete jobs continue consuming service until they complete. A monitor retains the greatest generation timestamp of the completed jobs belonging to its monitored stream. We can also monitor a fixed union of streams. Write

\[
\alpha>0,\qquad \beta\geq0,\qquad
\lambda=\alpha+\beta<\mu,\qquad \rho=\lambda/\mu,
\tag{2.1}
\]

where \(\alpha\) is the monitored arrival rate and \(\beta\) is the total background arrival rate. If \(a_j,d_j\) are the generation and completion times of monitored jobs, the age is

\[
A(t)=t-\sup\{a_j:d_j\leq t\}.
\tag{2.2}
\]

The queue is in its stationary regime. We write \(A\) for a stationary observation of (2.2). A stale completion does not overwrite a fresher timestamp. This convention is consistent with the fake-update transition in the finite-buffer SHS tables of [1] and is explicit in [3].

The unmarked population is an M/M/1 birth--death chain, so

\[
\Pr(N=m)=(1-\rho)\rho^m,\qquad m=0,1,\ldots.
\tag{2.3}
\]

The results below apply to every choice of monitored group through its aggregate rate \(\alpha\). They do not assert a joint transform of different monitors. Common, label-independent exponential service is essential to the elementary scalar formulas.

## 3. Explicit transforms and computable tails

For \(q\geq0\), define

\[
c=\lambda+\mu+q,\qquad
\delta=\sqrt{c^2-4\beta\mu},\qquad
r_\pm=\frac{c\pm\delta}{2},
\tag{3.1}
\]
\[
u=r_+-\lambda,\qquad v=\lambda-r_-.
\tag{3.2}
\]

The polynomial \(z^2-cz+\beta\mu\) is negative at both \(z=\lambda\) and \(z=\mu\), since its values are \(-\alpha\mu-q\lambda\) and \(-\mu(\alpha+q)\), respectively. Hence

\[
0\leq r_-<\min(\lambda,\mu),\qquad
r_+>\max(\lambda,\mu),\qquad u,v>0.
\tag{3.3}
\]

For \(s\geq0\), put

\[
P(s)=e^{-r_+s},\qquad W(s)=e^{-\delta s},\qquad
D(s)=u+vW(s),
\tag{3.4}
\]
\[
f_r(s)=
\begin{cases}(1-e^{-rs})/r,&r>0,\\s,&r=0.\end{cases}
\tag{3.5}
\]

Define

\[
a_q(s)=\frac{\delta P(s)+\mu\{u f_{r_+}(s)+vW(s)f_{r_-}(s)\}}{D(s)},
\tag{3.6}
\]
\[
h_q(s)=\frac{\alpha\delta\{P(s)(1-W(s))+
\mu W(s)[f_{r_-}(s)-f_{r_+}(s)]\}}{D(s)^2},
\tag{3.7}
\]
\[
g_q(s)=\frac{\delta P(s)}{D(s)},\qquad
w_q(s)=g_q(s)+\frac{\lambda}{\alpha}h_q(s).
\tag{3.8}
\]

All these functions are explicit. The convention (3.5) handles \(\beta=0\), for which \(r_-=0\). No small-background limit needs to be taken numerically.

### Theorem 3.1. Finite-load transform and occupation formula

Under (2.1), for every \(q\geq0\),

\[
\boxed{
\Phi_A(q):=\mathbb E e^{-qA}
=\mu(1-\rho)\rho\int_0^\infty
\frac{h_q(s)}{[1-\rho a_q(s)]^2}\,ds
+\frac{(1-\rho)r_+}{r_+-\lambda}
\frac{\alpha\mu}{\alpha\mu+q r_+}.}
\tag{3.9}
\]

The discounted-occupation transform is

\[
\boxed{
R_A(q):=\mathbb E\int_0^A e^{-qt}\,dt
=(1-\rho)\rho\int_0^\infty
\frac{w_q(s)}{[1-\rho a_q(s)]^2}\,ds
+\frac{(1-\rho)r_+}{r_+-\lambda}
\frac{r_+}{\alpha\mu+q r_+}.}
\tag{3.10}
\]

In particular, (3.10) at \(q=0\) is a direct formula for \(\mathbb E A\). For \(q>0\), the two expressions satisfy

\[
\Phi_A(q)=1-qR_A(q).
\tag{3.11}
\]

The integrals are nonnegative and finite. They are one-dimensional integrals, rather than limits of a finite-state SHS truncation.

### Proposition 3.2. Explicit operational-time truncation bounds

Let \(\kappa=\mu+q-\lambda>0\). For every \(S\geq0\), the omitted integral contribution in (3.9) is at most

\[
\frac{\alpha}{(1-\rho)\kappa}e^{-\kappa S},
\tag{3.12}
\]

and the omitted integral contribution in (3.10) is at most

\[
\frac{\rho}{(1-\rho)\kappa}e^{-\kappa S}.
\tag{3.13}
\]

These are truncation bounds. A numerical value additionally requires a finite-interval quadrature error bound or another validated integration procedure. The proposition alone does not certify floating-point quadrature. Appendix Q supplies an explicit finite-interval bound and the resulting total-error procedure.

## 4. Proof of Theorem 3.1

### 4.1. A forward stopping representation

For a fixed \(t\geq0\), \(\{A(0)>t\}\) means that no monitored job generated in \((-t,0]\) has completed by zero. Translate the stationary system by \(t\). At the translated time zero, all jobs already present are older than the relevant freshness threshold, regardless of their stream labels. Subsequent monitored arrivals are called red; all initial jobs and all background arrivals are ordinary.

Let \(T\) be the first red completion time. The initial ordinary population has law (2.3). Because services are exponential, the future ordinary/red population has transitions

\[
(m,n)\to(m+1,n)\text{ at rate }\beta,\qquad
(m,n)\to(m,n+1)\text{ at rate }\alpha,
\tag{4.1}
\]
\[
(m,n)\to(m-1,n)\text{ at rate }\mu\frac{m}{m+n},
\quad\text{and killing at rate }\mu\frac{n}{m+n},
\tag{4.2}
\]

with both service rates zero at the empty state. Stationarity gives

\[
\Pr(A>t)=\Pr(T>t)\quad(t\geq0).
\tag{4.3}
\]

The single-source version of (4.3) and its old/fresh killed chain are already explicit in [3, Sections 3.2 and 6.1]. Here the ordinary arrivals in (4.1) retain the background traffic. No reversibility of labeled queue histories is assumed.

### 4.2. The busy-interval service clock

On a busy interval, introduce an operational clock by

\[
ds=\frac{dt}{N(t)},\qquad dt=N(s)\,ds.
\tag{4.4}
\]

In this clock, each individual dies at rate \(\mu\), generates ordinary children at rate \(\beta\), and generates red children at rate \(\alpha\). All individuals act independently. The process is stopped at its first red death. The superposition of births has operational intensity \(\lambda N\), and (4.4) converts it to the required physical intensity \(\lambda\). Likewise, each individual's physical death intensity is \(\mu/N\). Thus this branching construction gives precisely (4.1)--(4.2) up to success or emptying.

The underlying linear birth--death branching process is nonexplosive and subcritical because \(\lambda<\mu\). The clock change is applied only while the population is nonzero; an empty interval must subsequently be treated in physical time.

Physical discounting obeys

\[
e^{-qt}=\exp\left(-q\int_0^s N(w)\,dw\right).
\tag{4.5}
\]

In particular, replacing the integrand in (4.5) by one would give the wrong transform.

### 4.3. Generating functions and scalar closure

Let \(a(s;x,y)\) and \(b(s;x,y)\) be the discounted survival generating functions at operational time \(s\), starting with one ordinary or one red individual. The variable \(x\) marks the live ordinary count and \(y\) the live red count. A red death gives zero, whereas ordinary-family extinction gives one. For \(0\leq x,y\leq1\), the branching construction and a first-event decomposition yield

\[
a'=\beta a^2+\alpha ab-ca+\mu,\qquad
b'=\beta ab+\alpha b^2-cb,
\tag{4.6}
\]
\[
a(0;x,y)=x,\qquad b(0;x,y)=y.
\tag{4.7}
\]

The factor \(-q\) in \(-c\) comes from the occupation discount in (4.5). These equations can equivalently be constructed by placing independent rate-\(q\) marks on each live individual's operational lifetime and assigning zero weight if any such mark occurs. Derivatives at \((1,1)\) are obtained as increasing limits of nonnegative count-weighted generating functions.

Set \(z=\beta a+\alpha b\). Multiplying and adding (4.6) cancels the two-type structure:

\[
z'=z^2-cz+\beta\mu,\qquad z(0)=z_0:=\beta x+\alpha y.
\tag{4.8}
\]

For \(x,y\) near one, the explicit solution is

\[
z(s)=r_-+
\frac{\delta(z_0-r_-)e^{-\delta s}}
{r_+-z_0+(z_0-r_-)e^{-\delta s}}.
\tag{4.9}
\]

If

\[
g(s;z_0)=\exp\left(\int_0^s[z(w)-c]\,dw\right)
=\frac{\delta e^{-r_+s}}
{r_+-z_0+(z_0-r_-)e^{-\delta s}},
\tag{4.10}
\]

then variation of constants gives

\[
b(s;x,y)=y g(s;z_0),\qquad
a(s;x,y)=g(s;z_0)\left[x+\mu\int_0^s\frac{dw}{g(w;z_0)}\right].
\tag{4.11}
\]

Substitution of \(x=y=1\) in (4.11) gives (3.6). Differentiating with respect to \(y\), using \(\partial_yz_0=\alpha\), gives

\[
\left.a_y(s;x,y)\right|_{x=y=1}=h_q(s),
\tag{4.12}
\]

where (3.7) follows after collecting the numerator. One can check the derivative without differentiating the integral in (4.11): its explicit numerator is

\[
\delta xP+\mu\{(r_+-z_0)f_{r_+}+(z_0-r_-)Wf_{r_-}\},
\]

and its denominator is \(r_+-z_0+(z_0-r_-)W\). The quotient rule yields (3.7). Since \(r\mapsto f_r(s)\) is decreasing, every term in its numerator is nonnegative.

Dependence on \(x\) additionally enters through the explicit \(x\) in (4.11). Therefore

\[
\left.(a_x+a_y)\right|_{x=y=1}
=g_q+\frac{\lambda}{\alpha}h_q=w_q.
\tag{4.13}
\]

The probabilistic interpretation ensures \(0\leq a_q\leq1\), and hence

\[
1-\rho a_q(s)\geq1-\rho>0.
\tag{4.14}
\]

There is also an exact identity that connects the completion and occupation integrands:

\[
a_q'(s)=-q w_q(s)-\mu h_q(s).
\tag{4.14a}
\]

Indeed, the discounted surviving mass loses instantaneous weight at operational rate \(qN(s)\) and is killed at rate \(\mu R(s)\). Taking expectations gives (4.14a). An equivalent algebraic justification uses the semigroup of (4.6): its vector field at \((1,1)\) is \((-q,-\mu-q)\), so differentiating the flow with respect to its initial coordinates gives \(a_q'=-q a_x-(\mu+q)a_y\). In particular, at \(q=0\), \(-a_0'=\mu h_0\).

### 4.4. Success and extinction in one busy excursion

Operational red-death intensity equals \(\mu\) times the current red population. Thus the discounted transforms of a red completion before emptying, starting with one ordinary or one red job, are

\[
S_O(q)=\mu\int_0^\infty a_y(s;1,1)\,ds,\qquad
S_R(q)=\mu\int_0^\infty b_y(s;1,1)\,ds.
\tag{4.15}
\]

This is an occupation-intensity identity: differentiation marks the red count, and integrating its completion intensity counts the first killing event, with its physical discount.

Starting with a red job, extinction before a red completion is impossible. Starting with an ordinary job, the discounted extinction transform is

\[
e(q)=\lim_{s\to\infty}a_q(s)=\frac{\mu}{r_+}.
\tag{4.16}
\]

To see why this limit is the required event, the full underlying branching population becomes extinct almost surely. On paths with a red death the survival functional is zero from that point onward. On paths with no red death, the population becomes empty and the accumulated discount remains fixed. Bounded convergence applies. The limit in (3.6) gives (4.16), including \(\beta=0\).

### 4.5. The empty-queue renewal identity

Let \(F_0(q)\) denote the transform of the first red completion starting empty. The next arrival waits an independent \(\operatorname{Exp}(\lambda)\) physical time. It is red with probability \(\alpha/\lambda\). If it is ordinary, its busy excursion either succeeds or empties and restarts the problem. Consequently,

\[
F_0(q)=
\frac{\alpha S_R(q)+\beta\{S_O(q)+e(q)F_0(q)\}}{\lambda+q}.
\tag{4.17}
\]

This expression includes arbitrarily many background-only excursions and every intervening idle interval.

Differentiating (4.9) with respect to \(y\) at \((1,1)\) gives

\[
z_y(s)=\frac{\alpha\delta^2e^{-\delta s}}{D(s)^2},\qquad
\int_0^\infty z_y(s)\,ds=\frac{\alpha}{r_+-\lambda}.
\tag{4.18}
\]

The integral follows by the substitution \(W=e^{-\delta s}\), since \(u+v=\delta\). As \(z_y=\beta a_y+\alpha b_y\), equations (4.15)--(4.18) imply

\[
\alpha S_R(q)+\beta S_O(q)=\frac{\mu\alpha}{r_+-\lambda}.
\]

Now \(\beta e(q)=r_-\), while

\[
(r_+-\lambda)(r_+-\mu)=\alpha\mu+qr_+.
\tag{4.19}
\]

Solving (4.17) therefore gives

\[
\boxed{F_0(q)=\frac{\alpha\mu}{\alpha\mu+qr_+}.}
\tag{4.20}
\]

The corresponding occupation transform is

\[
R_0(q)=\frac{r_+}{\alpha\mu+qr_+},\qquad q\geq0.
\tag{4.21}
\]

For \(q>0\), this is \((1-F_0(q))/q\). Its value at zero follows by monotone convergence or the moment lemma below. When \(\beta=0\), (4.20) reduces to

\[
F_0(q)=\frac{\alpha\mu}{(\alpha+q)(\mu+q)},
\tag{4.22}
\]

the transform of an idle \(\operatorname{Exp}(\alpha)\) time plus an independent \(\operatorname{Exp}(\mu)\) first completion. This boundary check detects omission of idle time.

### 4.6. Geometric averaging

With \(m\) initial ordinary jobs, the survival generating function is \(a^m\). Its red-completion transform before emptying is

\[
\mu\int_0^\infty m a_q(s)^{m-1}h_q(s)\,ds,
\]

and its discounted extinction transform is \(e(q)^m\). Average these expressions using (2.3). Nonnegative summation and integration may be interchanged, giving

\[
\Phi_A(q)=\mu(1-\rho)\rho\int_0^\infty
\frac{h_q(s)}{(1-\rho a_q(s))^2}\,ds
+\frac{1-\rho}{1-\rho e(q)}F_0(q).
\tag{4.23}
\]

Since

\[
\frac{1-\rho}{1-\rho e(q)}
=\frac{(1-\rho)r_+}{r_+-\lambda},
\tag{4.24}
\]

this proves (3.9).

For occupation time before success or emptying, the physical clock contributes the total live count \(N(s)\). Its generating derivative is (4.13). The same averaging gives the first integral in (3.10), and the discounted extinction term multiplies \(R_0(q)\), proving that formula.

For an analytic normalization check, differentiate \(G(s)=(1-\rho)/(1-\rho a_q(s))\). Equation (4.14a) gives

\[
-G'(s)=(1-\rho)\rho
\frac{q w_q(s)+\mu h_q(s)}{(1-\rho a_q(s))^2}.
\]

Here \(G(0)=1\), while \(G(\infty)\) equals the extinction factor (4.24). Integrating, then using \(F_0(q)+qR_0(q)=1\), proves (3.11) directly from the formulas, including normalization at \(q=0\). It agrees with the pointwise probabilistic identity \(e^{-qT}=1-q\int_0^Te^{-qt}dt\). \(\square\)

## 5. Proof of the truncation bounds

At \((x,y)=(1,1)\), (4.8) starts at \(z(0)=\lambda\) and decreases to \(r_-\). Thus \(z(s)\leq\lambda\). Put \(j(s)=z_y(s)\). Differentiating (4.8) gives

\[
j'=(2z-c)j,\qquad j(0)=\alpha,
\]

and hence

\[
0\leq j(s)\leq\alpha e^{-(\mu+q-\lambda)s}
=\alpha e^{-\kappa s}.
\tag{5.1}
\]

Differentiating the first equation of (4.6), written \(a'=(z-c)a+\mu\), gives

\[
h'=(z-c)h+a_qj,\qquad h(0)=0.
\]

Because \(a_q\leq1\) and \(z-c\leq-(\mu+q)\), variation of constants and (5.1) yield

\[
0\leq h_q(s)
\leq\frac{\alpha}{\lambda}
\{e^{-\kappa s}-e^{-(\mu+q)s}\}.
\tag{5.2}
\]

Likewise, (4.10) gives \(0\leq g_q(s)\leq e^{-(\mu+q)s}\). Consequently,

\[
0\leq w_q(s)\leq e^{-\kappa s}.
\tag{5.3}
\]

Use (4.14), (5.2), and \(\mu\rho=\lambda\) in the first integral of (3.9). Its integrand is at most \(\alpha e^{-\kappa s}/(1-\rho)\). The first integrand in (3.10) is at most \(\rho e^{-\kappa s}/(1-\rho)\) by (5.3). Integrating from \(S\) to infinity proves (3.12)--(3.13). \(\square\)

## 6. Exponential moments without a transform-differentiation assumption

### Lemma 6.1. A finite positive exponential moment

For every fixed parameter triple satisfying (2.1), there exists \(\theta>0\) such that \(\mathbb E e^{\theta A}<\infty\).

**Proof.** Consider an ordinary unmarked M/M/1 busy period \(B\), starting with one job. The first population transition waits an \(\operatorname{Exp}(\lambda+\mu)\) time. A departure ends the busy period, while an arrival leaves two jobs; by the skip-free birth--death structure, the time to empty from two jobs is a sum of two independent one-job busy periods. The moment-generating-function equation is therefore

\[
\lambda b^2-(\lambda+\mu-\theta)b+\mu=0.
\tag{6.1}
\]

For \(0\leq\theta<(\sqrt\mu-\sqrt\lambda)^2\), the root continuous from one is

\[
b(\theta)=\frac{\lambda+\mu-\theta-
\sqrt{(\lambda+\mu-\theta)^2-4\lambda\mu}}{2\lambda}.
\tag{6.2}
\]

For completeness, finiteness need not be assumed in deriving this root. Iterating the first-transition decomposition over a finite-depth descendant tree gives increasing nonnegative approximations to \(\mathbb E e^{\theta B}\). The finite root in (6.2) is an upper bound for every iteration. Monotone convergence gives a finite limit satisfying (6.1), and continuity at \(\theta=0\), or minimality of the fixed-point construction, selects (6.2). The unmarked birth--death chain becomes empty almost surely since \(\lambda<\mu\).

A full cycle from an empty state consists of an idle \(\operatorname{Exp}(\lambda)\) time and this busy period. Its exponential moment is

\[
m(\theta)=\frac{\lambda}{\lambda-\theta}b(\theta)
\tag{6.3}
\]

for sufficiently small \(\theta\geq0\). A cycle whose first arrival is monitored certainly completes a monitored job by its end. Its first label is a Bernoulli variable of success probability \(p=\alpha/\lambda\), independent of its unmarked duration. Thus the time from empty to the end of the first cycle with a monitored first arrival is an upper bound for the first monitored completion time, and its exponential moment is

\[
\frac{p\,m(\theta)}{1-(1-p)m(\theta)}
\tag{6.4}
\]

whenever the denominator is positive. It is positive at zero and remains so for sufficiently small \(\theta>0\).

The initial stationary population in (2.3) can first be allowed to clear completely. Its clearance time is a sum of \(N_0\) independent one-job busy periods, so its exponential moment is

\[
\frac{1-\rho}{1-\rho b(\theta)}
\tag{6.5}
\]

for sufficiently small \(\theta\), again by continuity from zero. Waiting for this clearance and then for the successful cycle bounds \(T\) from above, even when its actual red completion occurs earlier. Multiplying (6.4) and (6.5) provides a finite upper bound for \(\mathbb E e^{\theta T}\). Equation (4.3) proves the assertion for \(A\). \(\square\)

Every positive real moment is consequently finite. For each integer \(k\geq0\), differentiation under expectation is legitimate near zero and

\[
\mathbb E A^k=(-1)^k\Phi_A^{(k)}(0).
\tag{6.6}
\]

The direct formula (3.10) is preferable for computing the first moment, since it avoids subtraction of two nearly equal numbers or numerical differentiation of \(\Phi_A\).

### Proposition 6.2. Certified computation of every integer moment

Fix an integer \(k\geq1\). Choose \(\theta>0\) satisfying

\[
\theta<\min\{\lambda,(\sqrt\mu-\sqrt\lambda)^2\},\qquad
\rho b(\theta)<1,\qquad (1-p)m(\theta)<1,
\quad p=\alpha/\lambda,
\tag{6.7}
\]

where \(b\) and \(m\) are given by (6.2)--(6.3). Such a choice exists by their continuity at zero. The proof of Lemma 6.1 gives the explicit bound

\[
\mathbb E e^{\theta A}\leq C_\theta:=
\frac{1-\rho}{1-\rho b(\theta)}
\frac{p\,m(\theta)}{1-(1-p)m(\theta)}.
\tag{6.8}
\]

For \(h>0\), define a finite difference using only nonnegative transform arguments:

\[
D_k(h)=h^{-k}\sum_{j=0}^k(-1)^j\binom{k}{j}\Phi_A(jh)
=\mathbb E\left[\left(\frac{1-e^{-hA}}h\right)^k\right].
\tag{6.9}
\]

Then

\[
0\leq\mathbb E A^k-D_k(h)
\leq\frac{kh}{2}\mathbb E A^{k+1}
\leq\frac{kh(k+1)!C_\theta}{2\theta^{k+1}}.
\tag{6.10}
\]

If every transform value in (6.9) is evaluated with absolute error at most \(\eta\), the resulting finite-difference error is at most

\[
\frac{2^k\eta}{h^k}.
\tag{6.11}
\]

**Proof.** For \(x\geq0\),
\(0\leq x-(1-e^{-hx})/h\leq hx^2/2\). The lower inequality follows from \(1-e^{-y}\leq y\), and the upper one from \(e^{-y}\leq1-y+y^2/2\) for \(y\geq0\). If \(b=(1-e^{-hx})/h\), then \(0\leq b\leq x\), and

\[
0\leq x^k-b^k
=(x-b)\sum_{i=0}^{k-1}x^{k-1-i}b^i
\leq\frac{kh}{2}x^{k+1}.
\]

Taking expectations proves the first bound in (6.10). The nonnegative exponential series gives \(x^{k+1}\leq(k+1)!e^{\theta x}/\theta^{k+1}\); applying (6.8) proves the second. The binomial expansion proves (6.9), and the sum of the absolute coefficients is \(h^{-k}\sum_j\binom{k}{j}=2^k/h^k\), proving (6.11). \(\square\)

This proposition and Appendix Q give a finite algorithm with an explicit total error. For a requested enclosure width \(\varepsilon>0\), first fix a valid \(\theta\) and a certified upper bound for \(C_\theta\). Choose \(h\) so that the rightmost bound in (6.10) is at most \(\varepsilon/3\), and choose \(\eta\) so that \(2^k\eta/h^k\leq\varepsilon/3\). Evaluate the finitely many \(\Phi_A(jh)\) with the certified procedure of Appendix Q. If \(\widetilde D\) is the computed finite difference, \(E\) is its propagated absolute-error bound, and \(B\) the bias bound (6.10), then

\[
\mathbb E A^k\in[\widetilde D-E,\,\widetilde D+E+B],
\qquad 2E+B\leq\varepsilon.
\]

The required \(\theta\) can be selected by decreasing a positive trial value until the strict inequalities (6.7) are certified; continuity ensures eventual success. Increasing interval precision controls cancellation in (6.9). No differentiation of the integral in (3.9) is needed, and no complexity bound uniform in \(k\) or near the stability boundary is claimed.

## 7. Single-source mean and light-load behavior

Suppose \(\beta=0\), so \(\rho=\alpha/\mu\). Define

\[
H_\rho(v)=1+\rho v(1-\rho-\rho^2)+\rho^2v\log v,
\quad 0< v\leq1,\qquad H_\rho(0)=1.
\tag{7.1}
\]

### Corollary 7.1. Exact mean and expansion

For \(0<\rho<1\),

\[
\boxed{
\mu\mathbb E A=(1-\rho^2)\left[
\frac1\rho+(1+\rho)^2\int_0^1H_\rho(v)^{-2}\,dv\right].}
\tag{7.2}
\]

As \(\rho\downarrow0\),

\[
\mu\mathbb E A=\rho^{-1}+1+\frac12\rho^2+
\frac13\rho^3+O(\rho^4).
\tag{7.3}
\]

**Proof.** First take \(\mu=1\), write \(c=1+\rho\), and set \(v=e^{-cs}\) in (3.10) at \(q=0\). Equations (3.6)--(3.8) become

\[
a=\frac{1+\rho v(2+\rho-\log v)}{c(1+\rho v)},
\qquad 1-\rho a=\frac{H_\rho(v)}{c(1+\rho v)},
\tag{7.4}
\]
\[
w=\frac{v[1+\rho+\rho^2+\rho v-\rho\log v]}{(1+\rho v)^2}.
\tag{7.5}
\]

The busy-excursion occupation contribution is

\[
B=(1-\rho)\rho c\int_0^1
\frac{1+\rho+\rho^2+\rho v-\rho\log v}{H_\rho(v)^2}\,dv.
\tag{7.6}
\]

Here \(H_\rho>0\) follows directly from (7.4) and (4.14). Compute

\[
H_\rho'=\rho(1-\rho^2)+\rho^2\log v,\qquad
\left(\frac v{H_\rho}\right)'=
\frac{1-\rho^2v}{H_\rho^2}.
\tag{7.7}
\]

If \(J=1+\rho+\rho^2+\rho v-\rho\log v\), the identity

\[
J=\frac{c^2}{\rho}-\frac{1-\rho^2v}{\rho}
-\frac{H_\rho'}{\rho}
\]

gives, by integration on \([\varepsilon,1]\) and then \(\varepsilon\downarrow0\),

\[
\int_0^1\frac{J}{H_\rho^2}\,dv
=\frac{c^2}{\rho}\int_0^1H_\rho^{-2}\,dv-\frac1\rho.
\tag{7.8}
\]

The endpoint term is \(\rho^{-1}[(1-v)/H_\rho(v)]_0^1=-1/\rho\); the logarithmic derivative is integrable. Thus

\[
B=(1-\rho)c^3\int_0^1H_\rho^{-2}\,dv-(1-\rho)c.
\]

The extinction probability from the geometric initial population is \((1-\rho)c=1-\rho^2\). The additional mean from empty is \(1/\rho+1\) by (4.22). Adding it gives (7.2) at \(\mu=1\). Rescaling time restores the factor \(\mu\).

For (7.3), write

\[
H_\rho(v)=1+\rho v+\rho^2v(\log v-1)-\rho^3v.
\]

The functions \(v\) and \(v\log v\), extended continuously at zero, are bounded on \([0,1]\). The Taylor expansion of \((1+x)^{-2}\) therefore has a uniform \(O(\rho^4)\) remainder after third order. Integrating its coefficients, using
\(\int_0^1v^j\,dv=(j+1)^{-1}\) and
\(\int_0^1v^j\log v\,dv=-(j+1)^{-2}\), yields

\[
\int_0^1H_\rho(v)^{-2}\,dv
=1-\rho+\frac52\rho^2-\frac83\rho^3+O(\rho^4).
\tag{7.9}
\]

Substitution into (7.2) gives (7.3). \(\square\)

The known heavy-traffic coefficient \(\pi/(2\sqrt2)\) from [3] provides a separate consistency check for (7.2). We do not count re-deriving that coefficient or the already-established global comparison bounds as an incremental contribution of this paper.

## 8. Label geometry and optimal allocation at fixed total load

Fix \(0<\lambda<\mu\). Generate one stationary unmarked queue of rate \(\lambda\), then independently mark each arrival as monitored with probability \(p\in(0,1]\). Since service requirements and processor sharing are label-independent, this produces exactly the previous model with \(\alpha=p\lambda\) and \(\beta=(1-p)\lambda\).

Let \(K_t\) be the number of jobs that arrive after time zero and complete by physical time \(t\) in this unmarked queue, starting with its stationary old population. Its trajectory is independent of the arrival labels. Write \(A_p\) for the stationary monitored age.

### Theorem 8.1. Alternating derivatives and strict convexity

For every \(t\geq0\),

\[
\Pr(A_p>t)=\mathbb E(1-p)^{K_t}.
\tag{8.1}
\]

For every real \(r>0\), the function \(M_r(p)=\mathbb E A_p^r\) is smooth on \((0,1)\). Every derivative alternates strictly in sign:

\[
(-1)^k M_r^{(k)}(p)>0,
\qquad k=0,1,2,\ldots,\quad 0< p<1.
\tag{8.2}
\]

In particular, every positive age moment is strictly decreasing and strictly convex in the monitored fraction. Here “alternating derivatives” refers to the physical parameter interval \((0,1)\); no extension of this function to all positive real \(p\) is asserted.

**Proof.** Conditional on the unmarked queue history, the \(K_t\) completed fresh jobs have independent monitored labels with success probability \(p\). No fresh monitored completion occurs by \(t\) precisely when all these labels are background. Combine this conditional probability with (4.3) to obtain (8.1).

For \(r>0\), the tail integral is

\[
M_r(p)=r\int_0^\infty t^{r-1}\mathbb E(1-p)^{K_t}\,dt.
\tag{8.3}
\]

It is finite by Lemma 6.1. Let \((n)_k=n(n-1)\cdots(n-k+1)\) for \(n\geq k\), and zero otherwise. On a compact subinterval with \(p\geq p_0>0\), there exists \(C_{k,p_0}<\infty\) such that

\[
(n)_k(1-p)^{n-k}
\leq C_{k,p_0}(1-p_0/2)^n,
\quad n\geq k.
\tag{8.4}
\]

Indeed, a fixed polynomial in \(n\) times
\([(1-p_0)/(1-p_0/2)]^n\) is bounded. At \(p=1\), values with \(n=k\) are interpreted by continuity; the same domination applies. Integrating the right side of (8.4) with weight \(rt^{r-1}\) is a constant multiple of the finite moment at monitored fraction \(p_0/2\). Dominated convergence therefore gives

\[
(-1)^kM_r^{(k)}(p)
=r\int_0^\infty t^{r-1}
\mathbb E[(K_t)_k(1-p)^{K_t-k}\mathbf1_{\{K_t\geq k\}}]\,dt.
\tag{8.5}
\]

For any fixed \(k\) and any \(t>0\), the event of an initially empty queue followed by at least \(k\) arrivals and completions before \(t\) has positive probability. Thus the integrand in (8.5) is strictly positive for \(k\geq1\) and \(0< p<1\). Positivity for \(k=0\) follows from \(A_p>0\) almost surely. This proves (8.2). \(\square\)

### Corollary 8.2. Unique weighted allocation

Fix \(m\geq2\) positive weights \(w_1,\ldots,w_m\) and total arrival rate \(\lambda<\mu\). Among positive source rates with \(\sum_i\alpha_i=\lambda\), the weighted mean-age objective

\[
\sum_{i=1}^m w_i\,M_1(\alpha_i/\lambda)
\tag{8.6}
\]

has a unique minimizer. Writing \(p_i=\alpha_i/\lambda\), it is characterized by

\[
w_iM_1'(p_i)+\nu=0\quad(1\leq i\leq m),
\qquad\sum_i p_i=1.
\tag{8.7}
\]

For equal weights, the unique optimizer is \(p_i=1/m\). The same conclusions hold if a fixed positive real moment \(M_r\) replaces \(M_1\).

**Proof.** A freshest delivered timestamp cannot be more recent than the most recent generated timestamp of that source. The latter has stationary backward recurrence time \(\operatorname{Exp}(p\lambda)\). Hence

\[
M_r(p)\geq\frac{\Gamma(r+1)}{(p\lambda)^r},
\tag{8.8}
\]

so the objective diverges at every boundary face of the simplex. A minimizing sequence remains in a compact subset of the interior, where the objective is continuous; existence follows. Strict convexity from Theorem 8.1 gives uniqueness, and the differentiable interior constraint gives (8.7). Equal weights make the objective permutation-invariant, so its unique optimizer is the equal split. \(\square\)

Theorem 3.1 and Proposition 3.2 supply an exact and tail-controlled evaluation of the mean appearing in (8.6). This is an evaluation route for the optimization problem; neither this corollary nor the preceding labeling argument asserts independence among different sources' ages.

## 9. Verification boundaries and possible extensions

The proofs cover all finite stable rates \(0<\alpha\leq\lambda<\mu\), all transform parameters \(q\geq0\), the single-source boundary \(\beta=0\), every finite number of independent Poisson streams with the common service law, and all positive real moments. There is no asymptotic-load assumption in the transform or allocation theorems.

Independent checks should focus on the physical discount under the service clock, the derivative (3.7), the empty-queue renewal (4.17), and the geometric stationary mixture. The identity (3.11) offers a check between two distinct occupation interpretations. The single-source empty-state reduction (4.22) and the mean formula (7.2) provide further boundary checks. Numerical agreement is supplementary and is not a premise of the analytic proof.

Class-dependent service requirements, non-Poisson input, cancellation of obsolete jobs, finite buffers, and simultaneous joint age transforms require separate analysis. They are not consequences of replacing parameters in (3.9). The statements in this part are the exponential specialization. Part I, Section G.9, proves the corresponding independent-label conclusions for every common service law satisfying (G.1), using the general-service moment bound.

## Appendix Q. A complete, conservative quadrature certificate

The integral tail bounds in the main text do not, by themselves, bound the rounding and discretization errors on a finite interval. The following explicit bound completes that calculation. All parameters in this appendix satisfy (2.1), and \(q\geq0\).

Write \(z=\beta a+\alpha b\), \(j=\left.\partial_y z\right|_{x=y=1}\), and \(w=\left.(a_x+a_y)\right|_{x=y=1}\), as in the main text. Put \(c=\lambda+\mu+q\) and \(\kappa=\mu+q-\lambda\). The Riccati solution decreases from \(\lambda\) to \(r_-\), so

\[
0\leq z\leq\lambda,\qquad
|z'|\leq Z_1:=\alpha\mu+q\lambda.
\]

The generating-function identity \(a'=-qw-\mu h\) implies \(a'\leq0\). Combining this with \(a'=\mu+(z-c)a\) and \(0\leq a\leq1\) gives

\[
|a'|\leq A_1:=\lambda+q,\qquad
|a''|\leq A_2:=cA_1+Z_1.
\]

Both reward functions \(r=h\) and \(r=w\) satisfy

\[
r'=(z-c)r+aJ,\qquad J'=(2z-c)J.
\]

For \(h\), \(J(0)=\alpha\); for \(w\), \(J(0)=\lambda\). In both cases, \(0\leq J\leq J_0\) and \(|J'|\leq cJ_0\). Choose

\[
(R_0,J_0,C)=
\begin{cases}
(\alpha/\lambda,\,\alpha,\,\mu(1-\rho)\rho),
&\text{for the integral in (3.9)},\\
(1,\,\lambda,\,(1-\rho)\rho),
&\text{for the integral in (3.10)}.
\end{cases}
\]

The bounds (5.2)--(5.3) give \(0\leq r\leq R_0\). Define

\[
R_1=cR_0+J_0,\qquad
R_2=cR_1+Z_1R_0+A_1J_0+cJ_0,\qquad d_0=1-\rho.
\]

The preceding differential equations give \(|r'|\leq R_1\) and \(|r''|\leq R_2\). For
\(f(s)=Cr(s)/(1-\rho a(s))^2\), differentiating twice and using \(1-\rho a\geq d_0\) proves the global bound

\[
|f''(s)|\leq B_2:=C\left\{
\frac{R_2}{d_0^2}
+\frac{4\rho R_1A_1+2\rho R_0A_2}{d_0^3}
+\frac{6\rho^2R_0A_1^2}{d_0^4}
\right\},\qquad s\geq0.
\tag{Q1}
\]

No derivative of a numerically fitted curve is used in \(B_2\). With \(S>0\) and an integer \(N\geq1\), let \(m_j=(j+\tfrac12)S/N\) for \(j=0,\ldots,N-1\). Taylor's theorem around each midpoint, followed by integration of the second-order remainder, gives

\[
\left|\int_0^S f(s)\,ds-\frac SN\sum_{j=0}^{N-1}f(m_j)\right|
\leq\frac{B_2S^3}{24N^2}.
\tag{Q2}
\]

For completeness, on one panel of width \(\Delta\), the error is at most

\[
\frac{B_2}{2}\int_{-\Delta/2}^{\Delta/2}x^2\,dx
=\frac{B_2\Delta^3}{24};
\]

summing the \(N\) panels proves (Q2). Add the nonnegative analytic tail from Proposition 3.2 and the explicit idle term. Evaluate every midpoint, \(B_2\), the tail, and the idle term with outward interval arithmetic. The resulting enclosure contains the exact transform or the exact occupation resolvent, including the mean at \(q=0\). The accompanying implementation uses mpmath interval arithmetic and directed decimal endpoint rounding. Its environment is recorded separately; this is a computer-arithmetic certificate, not a Lean-kernel certificate.

The bound is deliberately conservative and is not a complexity-optimal quadrature result. For any fixed allowed parameter tuple and requested absolute accuracy \(\varepsilon>0\), first choose \(S\) so that the exponential tail is at most \(\varepsilon/3\). Then choose \(N\) with

\[
\frac{B_2S^3}{24N^2}\leq\frac{\varepsilon}{3},
\]

and increase interval working precision until the finite-evaluation width is at most \(\varepsilon/3\). Thus finite-load evaluation has an explicit total-error procedure. No bound uniform as \(\rho\uparrow1\) or \(\alpha\downarrow0\) is asserted.

## References and source access

**[1]** B. Gandarias, J. Doncel, and M. Assaad, “On the age of information of processor sharing systems,” *Journal of Communications and Networks*, vol. 25, no. 5, pp. 643--656, 2023. DOI: [10.23919/JCN.2023.000042](https://doi.org/10.23919/JCN.2023.000042). Inspected author manuscript: [AoI_PS.pdf](https://josudoncel.github.io/publicat/AoI_PS.pdf); [arXiv:2309.02083](https://arxiv.org/abs/2309.02083). The model, Conjecture 1, and SHS transition tables were directly inspected. The statement concerning equation (20) refers to this inspected manuscript; it does not assert that every version of record or correction has the same wording.

**[2]** Y. Inoue and M. Mandjes, “Characterizing the Age of Information With Multiple Coexisting Data Streams,” *IEEE Transactions on Information Theory*, vol. 71, no. 6, pp. 4732--4753, 2025. DOI: [10.1109/TIT.2025.3544266](https://doi.org/10.1109/TIT.2025.3544266). Inspected final published article: [institutional PDF](https://pure.uva.nl/ws/files/313764358/Characterizing_the_Age_of_Information_With_Multiple_Coexisting_Data_Streams.pdf). Publication metadata, the model, the transform statement, and the service-discipline boundary were directly inspected.

**[3]** Anonymous, “Small service requirements determine information freshness near saturation,” version 1.0.0-candidate, 20 October 2026. DOI: [10.5281/zenodo.23501620](https://doi.org/10.5281/zenodo.23501620). [Primary manuscript at fixed commit 10b74a2b](https://github.com/ipitchford/processor-sharing-freshness/blob/10b74a2b6e201d986710d3abdb34eaa8535341ba/paper.md); [release and evidence scope](https://evidencepress.org/releases/processor-sharing-freshness/). The complete 626-line primary manuscript was inspected; the model, proof methods, and Sections 3.2, 5, and 6.1 received specific comparison. Its recorded SHA-256 is `3885167c448a266e0b139e6af38166246ef48fc35fe869c270eed94c4ea67e9c`. This is an unrefereed AI-assisted research candidate; its relevant results are nevertheless treated as prior work for the scope of our novelty claim.

**[4]** R. Núñez Queija, “Sojourn Times in Non-Homogeneous QBD Processes with Processor Sharing,” CWI Report PNA-R9901, 1999; subsequently published in *Stochastic Models*, vol. 17, no. 1, pp. 61–92, 2001. DOI: [10.1081/STM-100001400](https://doi.org/10.1081/STM-100001400). Inspected primary report: [CWI PDF](https://ir.cwi.nl/pub/4569/04569D.pdf), especially Section 4 and Remark 4.4. This provides a method antecedent for random time change and independent branching individuals; its tagged-customer sojourn reward is different from the first-fresh-completion killing event here. The published-version access limitation is recorded in the source audit.

The accompanying source and novelty audits record additional inspected near neighbors and method antecedents. A bounded literature search cannot establish universal priority, and this manuscript does not make such a claim.

---

# S. Stochastic service ordering for processor-sharing information age

In an egalitarian processor-sharing server, replacing every class's requirement by a stochastically larger one increases the stationary age of any monitored union of classes in stochastic order. The stationary size-biased residual distribution of an individual job need not itself preserve that order. The proof instead couples the entire stationary residual multiset as a mixed Poisson process. A stationary population envelope gives an exponential tail even when monitored and unmonitored classes have different service requirements.

## S.1. Model and result

Class $j$ has independent Poisson arrival rate $\lambda_j>0$ and independent service law $G_j$ on $(0,\infty)$ of finite mean $m_j$. There are finitely many classes, a unit-capacity egalitarian processor-sharing server, infinite buffer, and total load $\rho=\sum_j\lambda_jm_j<1$. The monitor keeps the freshest arrival timestamp among the completed jobs in a fixed nonempty set of classes. Let $A$ be its stationary age.

**Theorem S.1.** Suppose $G_j\le_{\rm st}G'_j$ for each $j$ and the larger system also has load below one. Under the same arrival rates, $A\le_{\rm st} A'$. If at least one pair of service laws differs, the order is strict on an interval of positive length. Thus the finite positive moments of age increase strictly and its Laplace transform decreases strictly at every positive argument. Both systems have a positive exponential age moment.

## S.2. Coupling of stationary residuals and future jobs

The multiclass stationary processor-sharing product form gives class counts $n=(n_j)$ of probability
\[
(1-\rho)\,|n|!\prod_j\frac{(\lambda_jm_j)^{n_j}}{n_j!},
\]
and independent remaining works conditional on those counts, with density $\bar G_j(x)/m_j$ within class $j$. For clarity, the class-capacity allocation is $n_j/|n|$. The displayed count probabilities satisfy the partial balance
\[
\pi(n)\lambda_j
=\pi(n+e_j)\frac{n_j+1}{(|n|+1)m_j},
\]
which is precisely the condition of the stationary residual-product theorem.

Equivalently, given a common $E\sim{\rm Exp}(1)$, the residual processes of all classes are independent Poisson point processes on $(0,\infty)$ with respective intensities
\[
 \frac{E\lambda_j\bar G_j(x)}{1-\rho}\,dx .
\tag{S1}
\]
To see this, integrate independent Poisson counts with means $E\lambda_jm_j/(1-\rho)$ against the unit exponential, and condition on counts for the residual locations. In a monotone comparison, both the tails $\bar G_j$ and the factor $1/(1-\rho)$ increase. A common $E$ and simultaneous thinning of the larger Poisson processes therefore pair each smaller-system initial job with an identical residual in the larger system. The latter may have extra residuals. Couple future arrival times and classes identically and use quantile coupling of their service amounts.

At any coupled time when a shared job persists in the smaller system, it also persists in the larger one and has received no more service there. Otherwise consider the first departure breaking this property. Up to that departure the larger system retains every job still present in the smaller system, so the per-job rate of a shared job is no higher. Its required service is at least as large from the start. This contradicts an earlier larger-system departure. The proof extends over each finite time by the finite number of arrivals and initial jobs. In particular the first completion of a monitored job arriving after zero is no earlier in the larger system. In stationarity the law of this first-completion time equals the age law: translate the event that no monitored job generated in $(-t,0]$ has finished by $0$ to $(0,t]$.

For strictness, if a service law grows strictly in stochastic order then its mean increases strictly. Thus normalized intensities in (S1) strictly increase on some interval bounded away from zero. With positive probability the smaller initial queue is empty and the larger has an extra residual greater than some $s_0>0$. Conditional on $E$ this follows by independent Poisson chances for the common and additional points. Choose one monitored class and consider one arrival within a small interval near zero and no other arrivals up to a fixed comparison time. Conditional on its size exceeding some $v_0>0$, it shares with the extra job for at least $h=\min(s_0/4,v_0/2)>0$ if it arrives before $s_0/4$. The share causes a delay of at least $h/2$ for that arrival. Restrict its smaller-system service size to an interval of width less than $h/8$ with positive probability, and reduce the arrival interval to width $h/8$. There is then a deterministic interval of comparison times at which the smaller system has completed the arrival and the larger one has not. Intersect the event with no other arrivals up to the largest such time. Its probability is positive and the pointwise order proved above holds elsewhere. Integration proves strictness of exponential and positive-power expectations.

## S.3. A stationary population bound for heterogeneous classes

Write $\lambda=\sum_j\lambda_j$ and let $\alpha_d=\sum_{j\ {\rm monitored}}\lambda_jG_j(d)>0$ for a finite $d>0$. At fixed time the total stationary population $N$ is geometric with parameter $\rho$. For $0<\theta<-\log\rho$, $C_\theta=\mathbb E e^{\theta N}=(1-\rho)/(1-\rho e^\theta)$. On each unit interval the population is at most its initial population plus the number of arrivals in that interval. Future Poisson input is independent of the initial state of the interval. Consequently for $t\ge1$,
\[
\Pr\!\left\{\sup_{0\le s\le t}N_s>t/(2d)\right\}
\le(\lfloor t\rfloor+1) C_\theta
   \exp\{\lambda(e^\theta-1)-\theta t/(2d)\}.
\]
If the population stays below that threshold and a monitored job of work at most $d$ arrives by $t/2$, it receives work at rate at least $2d/t$ until it completes. It therefore completes by $t$. Independent Poisson thinning bounds absence of any such early arrival by $e^{-\alpha_d t/2}$. It follows that
\[
\Pr(A>t)\le (\lfloor t\rfloor+1) C_\theta e^{\lambda(e^\theta-1)}
            e^{-\theta t/(2d)}+e^{-\alpha_dt/2}.
\tag{S2}
\]
The argument also gives existence of the stationary age as an almost surely finite random variable. For instance, the stationary probability of no tagged completion originating in the previous $t$ time units tends to zero by (S2). The exponential moment statement then follows by integrating. Choosing $\theta=-\frac12\log\rho$ makes the first displayed decay rate proportional to $1-\rho$ near critical load at fixed $d$. No second service moment is required.

## S.4. Prior work

The stationary marked residual product form is due to the general insensitivity theory of Zachary. The probability of a future first monitored completion under stationary initialization is the same event used for the general-service age transform. The present use of the mixed Poisson residual profile is a service-order comparison, rather than a new stationary law or transform. The earlier finite-load tail proof bounded population by the initial count plus all arrivals up to $t$, which requires a short-job cutoff tied to the aggregate stable work scale. Equation (S2) uses stationary populations at many deterministic times, allowing the short-job cutoff to be set by any tagged class. [Zachary, Journal of Applied Probability, DOI 10.1239/jap/1175267175](https://doi.org/10.1239/jap/1175267175) [Kella–Zwart–Boxma, Journal of Applied Probability, DOI 10.1239/jap/1110381382](https://doi.org/10.1239/jap/1110381382)

---

# H. A scalar stationary transform for heterogeneous service classes

The common-service restriction can be removed without replacing the scalar Volterra equation by an infinite-dimensional system. This chapter is a direct extension of the preceding branching method; its algebraic reduction is not claimed as a new general branching theory.

## H.1. Model and statement

There are finitely many independent Poisson classes, with rates \(\lambda_j>0\), positive service requirements of laws \(G_j\), and finite means \(m_j\). Requirements are independent across jobs and of arrivals conditional on their class. A unit-capacity egalitarian processor-sharing server retains every job until completion. Fix a nonempty monitored set \(M\). Put
\[
\alpha=\sum_{j\in M}\lambda_j>0,\quad
\beta=\sum_{j\notin M}\lambda_j\ge0,\quad
\lambda=\alpha+\beta,\quad \rho=\sum_j\lambda_jm_j<1.
\tag{H1}
\]
Let \(G_1=\alpha^{-1}\sum_{j\in M}\lambda_jG_j\) be the arrival mixture of monitored service laws. When \(\beta>0\), let \(G_0=\beta^{-1}\sum_{j\notin M}\lambda_jG_j\); when \(\beta=0\), choose any positive finite-mean law for the unused symbol \(G_0\). Its terms are multiplied by zero. Define
\[
B(s)=\beta\bar G_0(s)+\alpha\bar G_1(s),\quad
J(s)=\int_0^s B(u)\,du,\quad H(s)=J(s)/\rho.
\tag{H2}
\]
Thus \(J(\infty)=\rho\) and \(H\) is the actual equilibrium mixture of residual requirements, rather than the arrival mixture of requirements. In particular, \(H\) has density \(B/\rho\), including when the original laws have atoms.

For distribution convolution write \((K*f)(s)=\int_{(0,s]} f(s-u)\,dK(u)\). Lebesgue convolutions below are displayed as integrals. For \(q\ge0\), set \(c=\lambda+q\), and let \(r,v\) solve
\[
\begin{aligned}
r(s)&=1-J(s)+\int_0^s[c-\beta G_0(s-u)]r(u)\,du,\\
v(s)&=J(s)+\int_0^s[c-\beta G_0(s-u)]v(u)\,du.
\end{aligned}\tag{H3}
\]
Define
\[
a_H(s)=\frac{\bar H(s)+(H*r)(s)}{r(s)},\qquad
w_H(s)=\frac{\bar H(s)-(H*v)(s)+a_H(s)v(s)}{r(s)}.
\tag{H4}
\]
Let \(\xi>0\) be the unique solution
\[
\xi=q+\alpha+\beta\{1-\widehat G_0(\xi)\},\qquad
e_i=\widehat G_i(\xi)\quad(i=0,1).
\tag{H5}
\]

**Theorem H.1 (heterogeneous stationary age).** Under (H1), the stationary age \(A_M\) of the freshest completed monitored timestamp is finite and has a positive exponential moment. For all \(q\ge0\),
\[
\boxed{\quad
R_M(q):=\mathbb E\int_0^{A_M}e^{-qt}\,dt
=(1-\rho)\rho\int_0^\infty
\frac{w_H(s)}{[1-\rho a_H(s)]^2}\,ds
+\frac{(1-\rho)\xi}{(q+\alpha e_1)^2}.
\quad}\tag{H6}
\]
The integral is finite and nonnegative. The Laplace--Stieltjes transform is \(1-qR_M(q)\), with value one at \(q=0\); the mean is \(R_M(0)\). If \(T_0\) denotes the first monitored completion starting empty, then
\[
\mathbb E\int_0^{T_0}e^{-qt}\,dt=\frac1{q+\alpha e_1},\qquad
\mathbb E e^{-qT_0}=\frac{\alpha e_1}{q+\alpha e_1}.
\tag{H7}
\]
These are marginal results for any fixed monitored union. A union is aggregated through its arrival mixture \(G_1\), not through an average service rate. No joint law of distinct ages is asserted by (H6).

## H.2. Stationarity and well-posedness

The classical multiclass residual-product stationary law (Zachary, 2007) gives
\[
\Pr\{N_j=n_j\text{ for all }j\}
=(1-\rho)|n|!\prod_j\frac{(\lambda_jm_j)^{n_j}}{n_j!}.
\tag{H8}
\]
Conditional on class counts the residuals of class \(j\) are independent with density \(\bar G_j/m_j\). Summing (H8) over counts of a fixed total shows that \(N\) is geometric, \(\Pr(N=n)=(1-\rho)\rho^n\). Conditional on \(N=n\), the class labels are independent with probabilities \(\lambda_jm_j/\rho\). Consequently, after discarding old labels, the \(n\) residuals are independent copies of (H2). The cited residual-product theorem is used for existence and stationarity; an invariant-density calculation alone would not suffice.

At time zero call all existing jobs ordinary. Only later monitored arrivals are red. The first red completion \(T\), initialized by this stationary residual state, satisfies
\[
\Pr(A_M>t)=\Pr(T>t).
\tag{H9}
\]
Indeed, the event on the left means that no monitored job generated in \((-t,0]\) has completed by zero. Time translation gives the event on the right. This is not an assertion of time reversibility.

The kernel in (H3) is \(q+\alpha+\beta\bar G_0\), between \(q+\alpha\) and \(c\), while \(1-J(s)\ge1-\rho>0\). The iterated Volterra series converges uniformly on compact intervals because its nth convolution is bounded by \((cS)^n/n!\). It proves uniqueness, local absolute continuity, \(v\ge0\), and
\[
r(s)\ge(1-\rho)e^{(q+\alpha)s}>0.
\tag{H10}
\]
Equivalently, almost everywhere,
\[
r'=cr-B-\beta(G_0*r),\qquad
v'=cv+B-\beta(G_0*v),\qquad r(0)=1,\quad v(0)=0.
\tag{H11}
\]
No density of \(G_0\) or \(G_1\) is needed. The function \(p-c+\beta\widehat G_0(p)\) has derivative at least \(1-\beta m_0>0\), is negative at zero and positive for large \(p\). This proves (H5), with \(q+\alpha\le\xi\le q+\lambda\).

## H.3. Branching and terminal marks

During a busy period use the service clock \(dt=N(s)ds\). Each individual generates ordinary children at rate \(\beta\), with lifetimes \(G_0\), and red children at rate \(\alpha\), with lifetimes \(G_1\). Superposition and the clock change recover the prescribed class arrivals and egalitarian rates. The underlying fresh-type mixture has mean work \(\rho/\lambda\); its mean offspring number is \(\rho<1\). Its genealogy is finite almost surely. An initial residual root has a finite lifetime almost surely even if its mean is infinite; it generates finitely many fresh subcritical families. Thus the same almost-sure finiteness holds for every finite initial residual population.

Let a common variable \(z\in[0,1]\) mark every live individual at a service-clock horizon. Use discounted weight \(e^{-q\int_0^s N(u)du}\); set it to zero after a red death and freeze its accumulated discount after extinction. Let \(a_0(s;z),b_1(s;z)\) be the expectations for an ordinary \(G_0\) root and a red \(G_1\) root. If
\[r_z(s)=\exp\left(\int_0^s[c-\beta a_0(u;z)-\alpha b_1(u;z)]du\right),
\]
conditioning on root lifetime and its independent births yields
\[
a_0(s;z)=\frac{z\bar G_0(s)+(G_0*r_z)(s)}{r_z(s)},\qquad
b_1(s;z)=\frac{z\bar G_1(s)}{r_z(s)}.
\tag{H12}
\]
Hence \(r_z'=cr_z-zB-\beta(G_0*r_z)\), \(r_z(0)=1\). The unique solution is \(r_z=r+(1-z)v\), where (H3) fixes \(r,v\). An ordinary root with another law \(K\) has expectation
\[
a_K(s;z)=\frac{z\bar K(s)+(K*r_z)(s)}{r_z(s)}.
\tag{H13}
\]
Differentiating at one gives (H4) for \(K=H\). The derivative is the expected discounted live population. A finite-time Yule population dominates the alive population, so differentiation at the endpoint is justified. In particular \(0\le a_H\le1\), \(w_H\ge0\), and \(1-\rho a_H\ge1-\rho\). This also proves that the subtraction in (H4) does not encode a signed occupation reward.

## H.4. Empty-state closure

An ordinary \(G_0\) family has no red death before extinction precisely when it has no red births at all: the full genealogy is finite. Its discounted extinction transform is the unique fixed point
\[
e_0=\widehat G_0\big(q+\alpha+\beta(1-e_0)\big).
\]
For an ordinary root of law \(K\) the corresponding value is \(\widehat K(\xi)\). In particular \(a_0(s;1)\to e_0\) and \(b_1(s;1)\to0\). It follows that \(r'/r\to\xi\).

Put \(L(p)=\int_0^\infty e^{-ps}B(s)ds\). For \(p>\xi\), Laplace transformation of (H11), justified by the preceding growth limit, gives
\[
\widehat r(p)=\frac{1-L(p)}{p-c+\beta\widehat G_0(p)},\qquad
\widehat v(p)=\frac{L(p)}{p-c+\beta\widehat G_0(p)}.
\tag{H14}
\]
For the justification concerning \(v\), common-marker differentiation of \(\beta a_0+\alpha b_1=c-r_z'/r_z\) gives
\[
(v/r)'=\beta w_0+\alpha w_1\ge0.
\tag{H15}
\]
The right-hand integral is \(\lambda\) times the physical killed occupation of a fresh mixed-type busy period. It is bounded by its unmarked mean, \(\rho/(1-\rho)\). Thus \(v/r\) is bounded and increasing, which supplies the same exponential bound for \(v\) as for \(r\).

Direct calculation gives
\[
L(\xi)=\frac{\beta(1-e_0)+\alpha(1-e_1)}\xi,\qquad
1-L(\xi)=\frac{q+\alpha e_1}\xi>0.
\tag{H16}
\]
As \(p\downarrow\xi\), \(\widehat r(p)\to\infty\), whereas the integral of \(e^{-ps}r(s)\) on any fixed compact interval stays bounded. The ratio \(\widehat v/\widehat r\) is the weighted average of the bounded function \(v/r\); its weights therefore escape every compact interval. Splitting the integral at a large fixed time proves
\[
\lim_{s\to\infty}\frac{v(s)}{r(s)}
=\frac{L(\xi)}{1-L(\xi)}
=\frac{\beta(1-e_0)+\alpha(1-e_1)}{q+\alpha e_1}.
\tag{H17}
\]
Consequently a busy period started by a type drawn according to arrival proportions has killed occupation \(U_{\rm mix}=\lambda^{-1}\lim v/r\).

Before solving its renewal equation, the mean time from empty to the first monitored completion is finite: wait until the end of the first unmarked cycle whose first arrival is monitored. The expected duration of an unsuccessful or successful cycle is finite; the first label has success probability \(\alpha/\lambda\), and conditional cycle means are finite since both arrival mixtures have finite mean. A direct geometric-series sum of those conditional means proves finiteness without assuming independence of type and duration. Empty idle periods have mean \(1/\lambda\). At discount \(q\), an idle interval contributes \(1/c\), the subsequent first arrival discounts by \(\lambda/c\), and an unsuccessful busy excursion has return weight \(\beta e_0/c\). Therefore
\[
R_0=\frac1c+\frac\lambda cU_{\rm mix}+\frac{\beta e_0}cR_0.
\tag{H18}
\]
Equations (H5), (H17) reduce this exactly to (H7), including \(q=0\). All unsuccessful excursions and physical idle periods have been counted.

## H.5. Stationary averaging and finiteness

With \(n\) initial residual roots, the killed survival expectation is \(a_H^n\), its population derivative is \(na_H^{n-1}w_H\), and its extinction weight is \(\widehat H(\xi)^n\). Geometric averaging and Tonelli give the first integral of (H6) and the empty correction
\[
\frac{1-\rho}{1-\rho\widehat H(\xi)}R_0(q).
\]
Since \(\rho\widehat H(\xi)=L(\xi)\), (H16) gives the displayed correction in (H6).

To justify finiteness without moments of residual work, choose any \(d>0\) with \(p_d=G_1(d)>0\) and any \(0<\eta<-\log\rho\). At every deterministic integer time the stationary population is geometric, with exponential moment \(C_\eta=(1-\rho)/(1-\rho e^\eta)\). Between that time and the next integer it increases by at most an independent Poisson count of mean \(\lambda\). Therefore for \(t\ge1\),
\[
\Pr\{\sup_{0\le u\le t}N(u)>t/(2d)\}
\le(\lfloor t\rfloor+1)C_\eta e^{\lambda(e^\eta-1)}e^{-\eta t/(2d)}.
\tag{H19}
\]
If this population bound holds and a monitored job of work at most \(d\) arrives before \(t/2\), it receives at least \(d\) units of service before \(t\) if it has not completed earlier. The probability that no such job arrives is \(e^{-\alpha p_dt/2}\). By (H9),
\[
\Pr(A_M>t)\le(\lfloor t\rfloor+1)C_\eta e^{\lambda(e^\eta-1)}e^{-\eta t/(2d)}
+e^{-\alpha p_dt/2}.
\tag{H20}
\]
This proves a positive exponential moment and all positive real moments. The argument and (H20) are retained from the previous heterogeneous service-order continuation, rather than counted a second time as new. Taking \(d=2m_1\), where \(m_1=\int x\,dG_1(x)\), gives \(p_d\ge1/2\); hence the bound is uniform over service laws at fixed class means and rates. Integrating the tail proves all finiteness used in (H6) at zero. Finally \(e^{-qT}=1-q\int_0^T e^{-qt}dt\) proves the transform identity. This completes Theorem H.1.

## H.6. Exact reduction and scope

When \(G_0=G_1=G\), (H3) has \(J=\lambda\int\bar G\), and its \(v\) equals \(\lambda\) times the mark-sensitivity variable of (G.4). Equations (H4)--(H7) then reduce exactly to (G.6)--(G.10). Setting \(\beta=0\) gives the classical Kella--Zwart--Boxma empty-system formula, explicitly attributed to that work. The extension adds arbitrary class-dependent service laws and arbitrary monitored unions to the stationary representation; it does not add non-Poisson input, discriminatory weights, cancellation, finite buffers or joint-age dependence.

---

# V. Selective short jobs, ideal freshness, and the exact service-moment price

All statements in this chapter use the explicit assumptions below. No blanket convex-order monotonicity of stationary age is asserted.

## V.1. Model and classical stationary input

A finite number of independent Poisson classes share a unit-capacity egalitarian processor-sharing server. Buffers are infinite, no job is discarded, and obsolete jobs remain until completion. The monitored class has arrival rate `alpha > 0`, service requirement `V > 0`, and fixed finite mean `m`. Background classes have rates `beta_j >= 0` and independent positive requirements `B_j` of finite means. The service law in each class is independent of every arrival process and other requirements. Let

\[
\rho=\alpha m+\sum_j\beta_j\mathbb E B_j<1.
\]

A fixed monitored union of classes may be regarded as a single class with its Poisson-mixture requirement law. The results concern its freshest-completed timestamp age `A`, not the age of a typical completed job. Background laws can be different from the monitored law and can have infinite second moments.

The classical PS stationary marked-residual law gives

\[
\Pr(N=n)=(1-\rho)\rho^n,\qquad n\ge0.
\tag{V.1}
\]

For a typical arriving job of requirement `x` let `D(x)` denote its sojourn time. The same stationary law, with the original requirement retained as a mark, gives

\[
\mathbb E[D\mid V=x]=\frac{x}{1-\rho}
\quad\text{for the service-law-almost every }x>0.
\tag{V.2}
\]

Here is the marked Little-law deduction, to specify precisely what is used. For any measurable set `C` of monitored sizes, the stationary expected number of monitored jobs with original size in `C` is

\[
\frac{\alpha}{1-\rho}\int_C x\,dG(x).
\]

Indeed, the original-size/remaining-size stationary intensity is
`alpha/(1-rho) 1_{0< r< x} dr dG(x)`, obtained by retaining size as a class mark in the established residual-product law. Integrating out `r` gives the display. Applying stationary Little's law separately to the arrivals whose sizes belong to `C` gives

\[
\alpha\int_C\mathbb E[D\mid V=x]\,dG(x)
=\frac{\alpha}{1-\rho}\int_Cx\,dG(x),
\]

and hence (V.2). The conditional formula also holds when an independent test job with a specified size is inserted into a stationary system, by the same class-mark argument, or by conditioning on a vanishing-rate test class. Only the version integrated against a conditional portion of `G` is needed below. This is a classical insensitivity consequence, not claimed as new.

Throughout a family of monitored laws, `alpha`, `m`, all background laws/rates, and therefore `rho` remain fixed.

## V.2. The stationary immortal-job clock and uniform sojourn bounds

**Lemma V.1 (conditional convex domination).** Let `N` have the geometric law (V.1), and put `K_r(rho)=E(1+N)^r`. For an independent tagged requirement `x>0` inserted into the stationary queue,

\[
\frac{D(x)}x\ \le_{\rm cx}\ 1+N,
\qquad
\mathbb ED(x)=\frac{x}{1-\rho}.
\tag{V.3}
\]

The convex-order statement means comparison of every convex function for which its positive expectation is defined; both variables have the same finite mean. In particular,

\[
\mathbb E[D(x)^r]\le K_r(\rho)x^r\quad(r\ge1),
\qquad
\mathbb E[D(x)^r]\le(1-\rho)^{-r}x^r\quad(0< r<1),
\tag{V.4}
\]

and

\[
\mathbb E\exp\!\left\{\theta\frac{D(x)}x\right\}
\le\frac{e^\theta(1-\rho)}{1-\rho e^\theta},
\qquad 0<\theta<-\log\rho.
\tag{V.5}
\]

No higher moment of a service requirement is needed. For convenient common notation below set `C_{r,rho}=K_r(rho)` for `r>=1`, and `C_{r,rho}=(1-rho)^{-r}` for `0< r<1`.

*Proof.* Make the tagged job immortal, without changing how it shares capacity. Use its attained service as clock. If the clock is `u`, and there are `n_j` other jobs of class `j`, each other job's remaining work decreases at rate one, while class-`j` births occur at rate `lambda_j(|n|+1)`. This follows because the physical time increment is `dt=(|n|+1)du`. The lifetime/remaining-work law of each ordinary class is its original service law. The process is nonexplosive: its total birth rate is linear in the population and is dominated on every finite clock interval by a pure-birth process with linear immigration; deaths only decrease population.

The marked residual-product candidate has class-count distribution

\[
\pi(n)=(1-\rho)|n|!\prod_j\frac{(\lambda_jm_j)^{n_j}}{n_j!}
\]

and independent class-equilibrium residuals given the counts. Its local balance is

\[
\pi(n)\lambda_j(|n|+1)
=\pi(n+e_j)\frac{n_j+1}{m_j}.
\tag{V.4a}
\]

This is exactly the partial-balance condition of Zachary's general state-dependent residual-product theorem [Z, Section 3, Theorem 2], with no internal class routing and with per-class total work rate `n_j`. After scaling each class's workload to mean one, the class total rate is `n_j/m_j`, as in (V.4a). The finite stationary jump-rate condition holds because `sum_j lambda_j E(N+1)=sum_j lambda_j/(1-rho)< infinity`. Consequently the entire residual process is stationary in the immortal-job clock. Its initial state is exactly the ordinary stationary queue seen at the tagged Poisson arrival; no change of stationary law under a time change is being assumed. Instead (V.4a) verifies stationarity for the *new* process directly.

The tagged job finishes when its operational clock reaches `x`, so, on this stationary construction,

\[
D(x)=\int_0^x(1+N_u)\,du.
\tag{V.4b}
\]

Tonelli gives its mean `x/(1-rho)`, including finiteness and almost-sure completion. Jensen's inequality along the interval `[0,x]` gives, for a convex function `f`,

\[
f\left(\frac{D(x)}x\right)
\le\frac1x\int_0^x f(1+N_u)\,du.
\]

For general convex functions first subtract an affine minorant so the integrands are nonnegative, then apply Tonelli. Stationarity proves the convex-order statement and the bounds for `r>=1` and exponential functions. Concave Jensen using the exact mean proves the bound for `0< r<1`. QED.

**Independent physical-time check.** The weaker but sufficient bound

\[
\Pr\{D(x)>xt\}\le2\exp\left\{-\frac{(1-\rho)^2}4t\right\}
\tag{V.8a}
\]

also has a direct proof that avoids the immortal-clock theorem. While the tagged job persists up to physical time `s`, the server is never idle. An old job receives at most `x` service and a later job of size `b` at most `min(b,x)`. Hence

\[
\{D(x)>s\}\subseteq
\left\{s\le x(N_0+1)+\sum_{i:0< T_i\le s}\min(B_i,x)\right\}.
\]

Since `exp(theta min(b,x)/x)-1<=(exp(theta)-1)min(b,x)/x`, the independent compound-Poisson moment generating function and PASTA give

\[
\Pr\{D(x)>s\}
\le\frac{e^\theta(1-\rho)}{1-\rho e^\theta}
\exp\left\{-\frac{s}{x}[\theta-\rho(e^\theta-1)]\right\}.
\]

Taking `theta=(1-rho)/2`, using `e^theta<=1/(1-theta)`, bounds the prefactor by two and the bracket below by `(1-rho)^2/4`. This proves (V.8a). It is retained as a distinct cross-check of the uniform conditional-moment conclusion, not counted as an independent new research contribution.

## V.3. A distributional short-job comparison

Write `G(d)=Pr(V<=d)`. Let `D_d` have the stationary PS sojourn-time law of a monitored job conditional on `V<=d`; take it independent of `E_d~Exp(alpha G(d))`.

**Theorem V.2 (selective-service bounds).** For every `d>0` with `g=G(d)>0`,

\[
\operatorname{Exp}(\alpha)\ \le_{\rm st}\ A
\ \le_{\rm st}\ E_d+D_d.
\tag{V.7}
\]

Writing `delta(G)=E A-1/alpha`, the following two-sided finite-parameter bound holds:

\[
\boxed{
\frac{1-\mathbb E e^{-\alpha V}}\alpha
\le\delta(G)
\le\frac{1-g}{\alpha g}
 +\frac{\mathbb E[V\mathbf1_{\{V\le d\}}]}{(1-\rho)g}.}
\tag{V.8}
\]

All quantities in (V.8) are finite. In addition, for each `p>=1`,

\[
W_p\big(\mathcal L(A),\operatorname{Exp}(\alpha)\big)
\le\Gamma(p+1)^{1/p}\frac{1-g}{\alpha g}
+C_{p,\rho}^{1/p}d.
\tag{V.9}
\]

*Proof of the upper comparison.* Use the stationary forward representation: `A` has the law of the first completion time `T` of a monitored job arriving after zero, with the original stationary jobs all treated as old. Split monitored arrivals into good jobs of size at most `d`, of rate `alpha g`, and the other jobs. Let `U` be the first good arrival. Then `U~Exp(alpha g)` and, conditional on `U=u`, the real pre-`u` queue has no good arrivals.

Construct an auxiliary queue with exactly the same initial stationary state, the same bad monitored and background arrivals, and an *independent* good-arrival Poisson process before `U`. At `U` insert the real good job into both queues, and after `U` use common arrivals and common requirements. Conditional on `U=u`, the auxiliary pre-insertion state is a genuine stationary PS state: its initial state is stationary and its arrivals up to `u` contain the full, independent class mixture. This state has the same distribution for every `u`; future arrivals are fresh independent Poisson processes. The marked test job has the law `V|V<=d`, independently of these objects. Its auxiliary sojourn therefore has law `D_d`, independent of `U`.

Adding jobs to an egalitarian PS queue cannot accelerate a shared job. To check this precisely, up to a first hypothetical order violation, the larger queue contains every shared job still in the smaller queue; each common job receives no larger instantaneous service rate there. It cannot consequently finish earlier in the larger queue. With finitely many initial jobs and finitely many arrivals on each finite interval this first-violation argument is rigorous; exhaustion extends it to all finite times. Thus the selected good job finishes in the real queue no later than `U+D_d`. Since `T` is the first *any* monitored completion, `T<=U+D_d` under this construction. This proves the upper stochastic bound. The lower stochastic bound follows because no job generated after the observation time can already have completed: age is at least the backward time since the most recent monitored arrival, which is `Exp(alpha)`.

By (V.2), `E D_d=E[V 1_{V<=d}]/((1-rho)g)`. Taking expectations proves the upper half of (V.8) and finiteness. This also supplies an alternative proof of existence of all age moments for arbitrary heterogeneous finite-mean classes, because `D_d` satisfies (V.5) or (V.8a) with scale at most `d`.

*Proof of the quantitative lower bound.* Relax the unit server to a separate unit-speed server for each monitored arrival. Every real completion is no earlier than the corresponding independent-service completion, so the resulting stationary infinite-server freshness `A_infty` is stochastically no larger than `A`. A Poisson avoidance calculation gives

\[
\Pr(A_\infty>t)
=\exp\left\{-\alpha\int_0^tG(u)\,du\right\}
=e^{-\alpha t}\exp\left\{\alpha\int_0^t\bar G(u)\,du\right\}.
\tag{V.10}
\]

Subtracting the generation-only survival `e^{-alpha t}`, using `e^z-1>=z`, and applying Tonelli yields

\[
\begin{aligned}
\mathbb E A-\frac1\alpha
&\ge\alpha\int_0^\infty e^{-\alpha t}\int_0^t\bar G(u)\,du\,dt\\
&=\int_0^\infty e^{-\alpha u}\bar G(u)\,du
=\frac{1-\mathbb E e^{-\alpha V}}\alpha.
\end{aligned}
\]

The identity also holds for laws with atoms.

*Proof of the Wasserstein estimate.* The lower and upper stochastic bounds in (V.7) imply, under common quantiles, that the `p`-th transport cost from `Exp(alpha)` to `A` is no larger than that from `Exp(alpha)` to `E_d+D_d`. Couple `E_d=E/g` with `E~Exp(alpha)` and take `D_d` independently. Minkowski's inequality and (V.4), using `V<=d` under the conditional law, give (V.9). The coupling need not be an optimal transport coupling to provide this upper bound. QED.

## V.4. Exact endpoint characterization and a delay-moment transition

**Theorem V.3 (necessary and sufficient condition for ideal freshness).** For any sequence of positive monitored service laws `V_n`, all of mean `m`, with the other parameters fixed as in V.1, the following are equivalent:

1. `V_n -> 0` in probability.
2. `A_n` converges in distribution to `Exp(alpha)`.
3. `E A_n -> 1/alpha`.
4. For every finite `p>=1`, `W_p(L(A_n),Exp(alpha))->0`.

Under these conditions every positive real age moment converges to the corresponding exponential moment:

\[
\mathbb E A_n^r\longrightarrow\frac{\Gamma(r+1)}{\alpha^r},
\qquad r>0.
\tag{V.11}
\]

For a typical monitored job's delay `D_n`, by contrast,

\[
D_n\longrightarrow0\quad\text{in probability},
\qquad
\mathbb E D_n=\frac{m}{1-\rho}\quad\text{for every }n,
\tag{V.12}
\]

and

\[
\mathbb E D_n^r\longrightarrow
\begin{cases}
0,&0< r<1,\\
+\infty,&r>1.
\end{cases}
\tag{V.13}
\]

The `r>1` statement permits an already infinite moment. Therefore the typical delay tends to zero while its fixed positive mean is carried by increasingly rare long jobs. There is no assertion of uniform integrability of delays.

*Proof.* From convergence in probability of `V_n` choose `d_n downarrow0` such that `Pr(V_n>d_n)->0`. Formula (V.9) gives (4), hence (2) and (3), and convergence of all positive age moments by taking a Wasserstein order above the desired moment.

Conversely, (3) and the left side of (V.8) imply `E e^{-alpha V_n}->1`, and hence `V_n->0` in probability. If (2) holds but (1) fails, some subsequence and positive `epsilon,eta` satisfy `Pr(V_n>epsilon)>=eta`. For any fixed `t>=epsilon`, (V.10) then yields

\[
\Pr(A_n>t)\ge e^{-\alpha t+\alpha\eta\epsilon},
\]

contradicting convergence to the continuous exponential law. Thus (2) alone implies (1).

For delays, (V.8a) implies for every `a,b>0`

\[
\Pr(D_n>a)\le\Pr(V_n>b)+2e^{-(1-\rho)^2a/(4b)}.
\]

Let `n` increase and then `b` decrease to get delay convergence in probability. The mean identity is (V.2). For `0< r<1`, fixed first means and convergence in probability give `E V_n^r->0`: for a fixed `K`, the bounded small-size contribution vanishes, while `E[V_n^r 1_{V_n>K}]<=m K^{r-1}`. Formula (V.4) transfers this to delays. For `r>1`, the result follows either from the sharp lower bound in Theorem V.4 below or from failure of uniform integrability: any bounded subsequence of `r`-th delay moments would make their first moments uniformly integrable and force their constant mean to converge to zero. QED.

**Corollary V.3a.** Over positive monitored service laws of mean `m`, at any fixed stable load,

\[
\inf_G\mathbb E A=\frac1\alpha,
\]

and this infimum is not attained. It can be approached simultaneously in every positive age moment while preserving the same monitored mean delay `m/(1-rho)` and keeping every individual service law bounded with two positive atoms.

The last property follows from the explicit family in V.5. Nonattainment follows from the strictly positive lower bound in (V.8), since `V>0` almost surely and `alpha>0`.

### Exponential moments and the full arrival-rate boundary

**Corollary V.3b (moment-generating functions and decay-rate boundary).** Under the equivalent conditions of Theorem V.3, for every `0< theta< alpha`,

\[
\mathbb E e^{\theta A_n}\longrightarrow\frac{\alpha}{\alpha-\theta}.
\tag{V.20}
\]

For every service law and every `theta>=alpha`, `E e^{theta A}=infinity`. Moreover, let

\[
\gamma_-(G)=\liminf_{t\to\infty}-\frac1t\log\Pr(A>t),\qquad
\gamma_+(G)=\limsup_{t\to\infty}-\frac1t\log\Pr(A>t).
\]

Both outer decay rates converge to `alpha` along any such sequence:

\[
\gamma_-(G_n)\longrightarrow\alpha,
\qquad\gamma_+(G_n)\longrightarrow\alpha.
\tag{V.21}
\]

The exponential-moment abscissa `sup{theta>=0:E exp(theta A_n)< infinity}` also converges to `alpha`. These conclusions do not assume that `gamma_-(G)=gamma_+(G)` for each individual law. If an exact tail rate has been independently proved to exist for that law, it obeys the same limit.

*Proof.* The independent sum in Theorem V.2 and the conditional geometric exponential bound (V.5) imply, whenever `g=G(d)>0`, `0< theta< alpha g`, and `theta d< -log rho`,

\[
\frac{\alpha}{\alpha-\theta}
\le\mathbb E e^{\theta A}
\le\frac{\alpha g}{\alpha g-\theta}
\frac{e^{\theta d}(1-\rho)}{1-\rho e^{\theta d}}.
\tag{V.22}
\]

For the upper bound, condition on `V<=d` and use monotonicity of the right side of (V.5) in its exponential argument. Choose `d_n downarrow0` with `g_n=G_n(d_n)->1`. Every fixed `theta< alpha` satisfies both conditions eventually, and both outer expressions in (V.22) tend to `alpha/(alpha-theta)`. This proves (V.20). The generation-only stochastic lower bound proves divergence at `theta>=alpha`.

For fixed `n`, a finite `theta`-moment implies `gamma_-(G_n)>=theta` by Markov's inequality, while `Pr(A_n>t)>=exp(-alpha t)` gives `gamma_+(G_n)<=alpha`. For every fixed `theta< alpha` the former bound applies to all sufficiently large `n`, so both decay rates converge to `alpha`. The same bounds apply to the moment abscissa. No interchange of the `n` and `t` limits is used. QED.

**Uniformity in heterogeneous backgrounds.** The arguments for (V.7)–(V.22) use background requirements only through the stationary geometric population and the total load. Thus all freshness convergence, positive-moment convergence, and the exact service-moment price below remain valid even when the finite background class families vary with `n` or the accuracy budget, provided their total rate is finite for each instance, their means are finite, and the resulting loads are uniformly bounded by a fixed `rho_bar<1`. Use `rho_bar` in upper constants and in the two-point construction. The exact delay mean remains `m/(1-rho_n)` in each instance; it is constant only when `rho_n` is fixed, and uniformly bounded under this relaxed condition.

## V.5. Exact asymptotic price of service moments

For `r>1` define

\[
\mathcal M_r(\delta)
=\inf\left\{\mathbb E V^r:\ V>0,\ \mathbb EV=m,\
\mathbb EA\le\alpha^{-1}+\delta\right\},
\tag{V.14}
\]

with the background fixed. Infinite moments are allowed in the optimization domain, with value `+infty`.

**Theorem V.4 (sharp service-moment price).** For every `r>1`,

\[
\boxed{\lim_{\delta\downarrow0}\delta^{r-1}\mathcal M_r(\delta)
=\frac{m^r}{\alpha^{r-1}}.}
\tag{V.15}
\]

The leading constant is independent of the background laws and of the total load, provided the fixed total load is strictly below one. The construction attaining it remains in the strictly positive, two-point service class.

For every feasible law and every `d>0` one also has the finite-accuracy lower bound

\[
\mathbb EV^r\ge
\frac{(1-e^{-\alpha d})^{r-1}}{(\alpha\delta)^{r-1}}
\left[m-\frac{\alpha d\delta}{1-e^{-\alpha d}}\right]_+^r.
\tag{V.16}
\]

*Proof of the lower bound.* By (V.8), `E(1-e^{-alpha V})<=alpha delta`. The function `x/(1-e^{-alpha x})` is increasing on `(0,infty)` because `e^{alpha x}>1+alpha x`. Therefore

\[
\mathbb E[V\mathbf1_{\{V\le d\}}]
\le\frac{d}{1-e^{-\alpha d}}\alpha\delta,
\qquad
\Pr(V>d)\le\frac{\alpha\delta}{1-e^{-\alpha d}}.
\]

Hölder's inequality on `{V>d}` gives

\[
\left[m-\frac{\alpha d\delta}{1-e^{-\alpha d}}\right]_+
\le (\mathbb EV^r)^{1/r}
\left(\frac{\alpha\delta}{1-e^{-\alpha d}}\right)^{(r-1)/r},
\]

which is (V.16). Hold `d` fixed while letting `delta` decrease, then let `d` increase to infinity. This gives the lower limit in (V.15).

*Explicit upper construction.* For sufficiently small `delta>0`, let

\[
a_\delta=\frac{(1-\rho)\delta^2}{m+\delta},\qquad
\varepsilon_\delta=\delta-\frac{a_\delta}{1-\rho}
=\frac{m\delta}{m+\delta},\qquad
p_\delta=\frac{\alpha\varepsilon_\delta}{1+\alpha\varepsilon_\delta}.
\]

Choose `delta` small enough that `0< a_delta< m`, and set

\[
V_\delta=\begin{cases}
a_\delta,&\text{with probability }1-p_\delta,\\
b_\delta:=\dfrac{m-(1-p_\delta)a_\delta}{p_\delta},
&\text{with probability }p_\delta.
\end{cases}
\tag{V.17}
\]

Both atoms are positive, `b_delta>m>a_delta`, and `E V_delta=m`. Use `d=a_delta` in (V.8) to obtain

\[
\mathbb EA_\delta-\frac1\alpha
\le \frac{p_\delta}{\alpha(1-p_\delta)}
+\frac{a_\delta}{1-\rho}
=\varepsilon_\delta+\frac{a_\delta}{1-\rho}=\delta.
\]

Furthermore `p_delta~alpha delta`, `a_delta=o(delta)`, and `b_delta~m/p_delta`. Hence

\[
\delta^{r-1}\mathbb E V_\delta^r
=\delta^{r-1}\big[(1-p_\delta)a_\delta^r+p_\delta b_\delta^r\big]
\longrightarrow\frac{m^r}{\alpha^{r-1}}.
\]

This proves the matching upper limit. In this same family the actual age gap is asymptotic to the budget `delta`: the lower half of (V.8) is asymptotic to `p_delta/alpha~delta`. QED.

## V.6. What remains of the delay tradeoff

For `r>1` define the corresponding monitored-delay moment optimum

\[
\mathcal D_r(\delta)
=\inf\left\{\mathbb E D^r:\ V>0,\ \mathbb EV=m,\
\mathbb EA\le\alpha^{-1}+\delta\right\}.
\]

**Corollary V.5 (matching delay-moment orders).** For every `r>1`,

\[
\frac{m^r}{(1-\rho)^r\alpha^{r-1}}
\le\liminf_{\delta\downarrow0}\delta^{r-1}\mathcal D_r(\delta)
\le\limsup_{\delta\downarrow0}\delta^{r-1}\mathcal D_r(\delta)
\le C_{r,\rho}\frac{m^r}{\alpha^{r-1}}.
\tag{V.18}
\]

In particular, the minimum possible delay `r`-th moment has the exact power order `delta^{1-r}`. Its leading constant is not claimed to have been determined. For `r=2`, `K_2(rho)=(1+rho)/(1-rho)^2`. Subtracting the constant squared mean shows that the minimum monitored-delay variance `V_D(delta)` satisfies

\[
\frac{m^2}{\alpha(1-\rho)^2}
\le\liminf_{\delta\downarrow0}\delta V_D(\delta)
\le\limsup_{\delta\downarrow0}\delta V_D(\delta)
\le\frac{(1+\rho)m^2}{\alpha(1-\rho)^2}.
\tag{V.19}
\]

Thus the surviving variance price is pinned within a multiplicative factor `1+rho<2`, without determining its exact leading coefficient.

*Proof.* Conditional Jensen and (V.2) give

\[
\mathbb E D^r\ge\frac{\mathbb EV^r}{(1-\rho)^r}.
\]

Theorem V.4 proves the lower bound. Apply (V.4) to the two-point laws (V.17) to prove the upper bound. For variance, `E D=m/(1-rho)` does not depend on `G`. QED.

This comparison does not interpret large delays as packet loss: every packet remains and eventually completes in the strictly stable queue. Nor does it send the load to zero, change the generation rate, or give the scheduler advance knowledge of individual service requirements. All improvements come from changing the iid monitored requirement law with its mean fixed.

## V.7. Scope and relation to existing work

The stationary PS product law, its mean-sojourn insensitivity, and the infinite-server Poisson avoidance law are inherited tools. Near-zero service mass as a route to small age appears in Talak–Modiano's work. The contribution of this chapter is the distributional selective-service comparison at *fixed stable PS load*, the exact iff characterization in every finite Wasserstein order with heterogeneous background, and the sharp finite-mean service-moment tradeoff constant (V.15), together with the delay moment transition and matching higher-delay-cost orders.

Relevant primary sources actually retrieved during this derivation:

- R. Talak and E. Modiano, *Age-Delay Tradeoffs in Queueing Systems*, IEEE Transactions on Information Theory, DOI https://doi.org/10.1109/TIT.2020.3046412. Author PDF: https://www.mit.edu/~modiano/papers/CV_J_117.pdf. The inspected accepted manuscript explicitly permits preemption and residual-work resumption. The final IEEE text and any correction were not obtained, so no claim about their mathematical validity is made. The processor-sharing delay statements above have their own direct proof; no assertion from a different scheduling model is transferred to this one.
- S. Zachary, *A Note on Insensitivity in Stochastic Networks*, Journal of Applied Probability 44(1), 238–248 (2007), DOI https://doi.org/10.1239/jap/1175267175; the publisher full text was retrieved directly for this note; Section 2 Theorem 1 allows state-dependent arrival/total-service rates, and Section 3 Theorem 2 supplies the multiclass partial-balance result used in V.2.
- A. R. Ward and W. Whitt, *Predicting Response Times in Processor-Sharing Queues*, author PDF https://www.columbia.edu/~ww2040/response.pdf. Its discussion of convex-order effects separates increased stationary excess requirements from opposing effects on conditional response times. This supports treating an unrestricted convex-order AoI claim as unproved.

The results in this chapter are written mathematical statements; no proof-assistant verification is asserted.

---

# J. Simultaneous ideal freshness and a sharp multistream moment budget

This chapter uses the short-job comparison and service-moment theorem of Chapter V. Its contribution is a joint limiting experiment and a sharp resource allocation statement for several interacting monitored streams. It does not identify the finite-design joint stationary age law.

## J.1. Common queue and coordinatewise lower bound

There are k monitored Poisson classes with fixed positive rates \(\alpha_i\) and fixed positive service means \(m_i\), and any finite number of additional fixed-rate background classes with finite positive means. All jobs use the same unit-capacity egalitarian processor-sharing queue. The buffer is infinite, there is no dropping or cancellation, and obsolete work is retained. The total load \(\rho<1\) is fixed. For monitored class i we may choose any strictly positive service law \(G_i\) of mean \(m_i\). Background laws may also vary while their rates and means remain fixed; the bounds used here depend only on the fixed rates and means.

At stationary time zero, let \(A_i\) be the age of the freshest completed class-i timestamp, and let \(B_i\) be the time since the most recent class-i arrival. On the actual stationary probability space,
\[
A_i\ge B_i\quad(1\le i\le k),\qquad
(B_1,\ldots,B_k)\sim\bigotimes_{i=1}^k\operatorname{Exp}(\alpha_i).
\tag{J1}
\]
The second assertion follows from independence of the exogenous Poisson streams, regardless of their common queue. Define the marginal excesses
\[
\delta_i(G_1,\ldots,G_k)=\mathbb E A_i-\alpha_i^{-1}>0.
\tag{J2}
\]
They generally depend on every class law, not just on \(G_i\).

**Theorem J.1 (joint ideal-age limit).** For any sequence of admissible service laws with those fixed means, the following are equivalent:

1. Every monitored requirement \(V_{i,n}\) converges to zero in probability.
2. Every \(\delta_{i,n}\) tends to zero.
3. The stationary age vector converges to the independent vector in (J1) in every Wasserstein distance \(W_p\), \(1\le p<\infty\).

Moreover, under these equivalent conditions, the natural queue coupling satisfies
\[
\mathbb E\|A_n-B_n\|_p^p\longrightarrow0
\quad\text{for every real }p>0,
\tag{J3}
\]
and every continuous coordinatewise increasing cost of polynomial growth converges to its expectation under the independent exponential vector. This lower value is an infimum among all admissible designs. The strictly positive laws do not attain it whenever the cost is the positive weighted sum of ages.

*Proof.* Chapter V proves the equivalence of the first two statements for each monitored class, with uniform constants in the other class laws at fixed total load. With the coupling (J1), Markov's inequality gives
\[
\Pr(A_{i,n}-B_{i,n}>\varepsilon)\le\delta_{i,n}/\varepsilon.
\]
Thus the vector difference converges to zero in probability. Apply the stationary population tail bound (H20) to each class, with \(d_i=2m_i\) and \(\eta=-\tfrac12\log\rho\). All its constants are independent of n. It gives uniform moments of every positive order for every \(A_{i,n}\). For each fixed p, use any larger moment order to obtain uniform integrability of \((A_{i,n}-B_{i,n})^p\), and hence (J3). Summing over finitely many coordinates proves \(W_p\) convergence. Conversely \(W_1\) convergence implies convergence of each coordinate mean, so implies the second statement. The cost convergence follows from continuity, convergence in law, and the uniform higher moments. Its lower bound follows directly from (J1). Strict nonattainment for positive weighted sums follows from the strictly positive marginal lower excess bound of Chapter V. \(\square\)

Even though the queue creates dependent ages at every fixed design, all those dependencies disappear in this limiting vector. This is a distributional conclusion, not only a statement about separately optimal means.

## J.2. The exact weighted cost constant

Fix \(r>1\), positive age-budget coefficients \(c_i\), and positive service-cost weights \(w_i\). Let
\[
\mathcal C_r(\varepsilon)
=\inf\left\{\sum_{i=1}^k w_i\mathbb E V_i^r:
 \sum_{i=1}^k c_i\delta_i\le\varepsilon,\quad
 \mathbb E V_i=m_i,\quad V_i>0\right\}.
\tag{J4}
\]
The arrival rates, background class means/rates, and the load are fixed as above. No artificial independence of the \(\delta_i\)'s is assumed.

**Theorem J.2 (sharp simultaneous moment frontier).** Every sufficiently small positive age budget is feasible, and
\[
\boxed{\displaystyle
\lim_{\varepsilon\downarrow0}\varepsilon^{r-1}\mathcal C_r(\varepsilon)
=
\left[
\sum_{i=1}^k w_i^{1/r}m_i
\left(\frac{c_i}{\alpha_i}\right)^{(r-1)/r}
\right]^r.}
\tag{J5}
\]
There are strictly positive two-point laws in every monitored class achieving this constant simultaneously. Hence the shared server causes no extra leading service-moment cost beyond the allocation constant in (J5). Its fixed congestion factor still affects finite-accuracy constructions and delay moments.

*Proof of the lower bound.* The universal single-class excess estimate gives
\[
\alpha_i\delta_i\ge
\mathbb E(1-e^{-\alpha_i V_i}).
\tag{J6}
\]
For a fixed \(R>0\), the function \(x/(1-e^{-\alpha_i x})\) is increasing on the positive half-line. Therefore
\[
\Pr(V_i>R)\le\frac{\alpha_i\delta_i}{1-e^{-\alpha_iR}},
\quad
\mathbb E[V_i{\bf1}_{V_i\le R}]
\le\frac{R\alpha_i\delta_i}{1-e^{-\alpha_iR}}.
\tag{J7}
\]
Hölder's inequality applied on \(\{V_i>R\}\) yields
\[
\mathbb E V_i^r
\ge
\frac{\left[m_i-
 R\alpha_i\delta_i/(1-e^{-\alpha_iR})\right]_+^r
 (1-e^{-\alpha_iR})^{r-1}}
 {(\alpha_i\delta_i)^{r-1}}.
\tag{J8}
\]
Under the budget, \(\delta_i\le\varepsilon/c_i\). Thus at each fixed R the numerator loss in (J8) is uniformly \(o(1)\) relative to \(m_i^r\), over all feasible laws. Put \(a_i=w_i m_i^r/\alpha_i^{r-1}\). A second application of Hölder gives, for any positive \(\delta_i\),
\[
\sum_i a_i\delta_i^{1-r}
\ge
\frac{\left(\sum_i a_i^{1/r}c_i^{(r-1)/r}\right)^r}
     {\left(\sum_i c_i\delta_i\right)^{r-1}}.
\tag{J9}
\]
One can check (J9) by writing
\(a_i^{1/r}c_i^{(r-1)/r}
=(a_i\delta_i^{1-r})^{1/r}(c_i\delta_i)^{(r-1)/r}\).
First let \(\varepsilon\downarrow0\) in (J8)--(J9), and then \(R\uparrow\infty\). Since there are finitely many classes, these uniform estimates prove the lower limit in (J5).

*Proof of attainment.* Set
\[
S=\sum_i a_i^{1/r}c_i^{(r-1)/r},\qquad
z_i=\frac{(a_i/c_i)^{1/r}}{S},\qquad
d_i=\varepsilon z_i.
\tag{J10}
\]
Then \(\sum_i c_i d_i=\varepsilon\), and equality holds in (J9) at \(\delta_i=d_i\). Choose \(\eta_i=\varepsilon^2 z_i\) for \(0<\varepsilon<1\), and define
\[
u_i=(1-\rho)\eta_i,\qquad
p_i=\frac{\alpha_i(d_i-\eta_i)}{1+\alpha_i(d_i-\eta_i)},\qquad
b_i=\frac{m_i-(1-p_i)u_i}{p_i}.
\tag{J11}
\]
For all sufficiently small \(\varepsilon>0\), \(b_i>u_i>0\) and \(0< p_i<1\). Take \(V_i=u_i\) with probability \(1-p_i\) and \(V_i=b_i\) with probability \(p_i\). The mean is exactly \(m_i\), so the joint queue has the prescribed fixed load. Apply the short-job upper excess estimate at threshold \(u_i\):
\[
\delta_i\le
\frac{p_i}{\alpha_i(1-p_i)}+\frac{u_i}{1-\rho}
=(d_i-\eta_i)+\eta_i=d_i.
\tag{J12}
\]
This bound remains valid when all other class laws are chosen by (J11); it never assumed their shapes to be fixed. Hence the combined design is feasible. Since \(p_i\sim\alpha_i\varepsilon z_i\) and \(u_i=o(\varepsilon)\),
\[
\mathbb E V_i^r
=(1-p_i)u_i^r+
 \frac{[m_i-(1-p_i)u_i]^r}{p_i^{r-1}}
\sim m_i^r(\alpha_i\varepsilon z_i)^{1-r}.
\tag{J13}
\]
Multiplying by weights and using (J10) proves the matching upper limit in (J5). \(\square\)

## J.3. Actual delay and the moment-order boundary

Let \(D_i\) be the stationary sojourn time of a typical class-i arrival. The classical conditional PS mean gives, for every admissible design,
\[
\sum_i w_i\mathbb E D_i
=\frac{\sum_i w_i m_i}{1-\rho}.
\tag{J14}
\]
Thus simultaneous approach to every ideal marginal and their independent joint limit has no diverging cost in mean sojourn time.

For \(r>1\), Chapter V proves
\[
\frac{\mathbb E V_i^r}{(1-\rho)^r}
\le\mathbb E D_i^r
\le K_r(\rho)\mathbb E V_i^r,\qquad
K_r(\rho)=\mathbb E(1+\operatorname{Geom}_0(\rho))^r<\infty.
\tag{J15}
\]
The lower inequality is conditional Jensen; the upper inequality comes from the stationary immortal-tag service clock. If \(\mathcal D_r(\varepsilon)\) denotes the infimum in (J4) with \(V_i^r\) replaced by \(D_i^r\), (J5) and (J15) imply
\[
\frac{S^r}{(1-\rho)^r}
\le\liminf_{\varepsilon\downarrow0}\varepsilon^{r-1}\mathcal D_r(\varepsilon)
\le\limsup_{\varepsilon\downarrow0}\varepsilon^{r-1}\mathcal D_r(\varepsilon)
\le K_r(\rho)S^r.
\tag{J16}
\]
These are matching powers with explicit constants, not an assertion of an exact delay-moment leading constant. At \(r=1\) the delay cost is exactly (J14), and the service cost is exactly \(\sum_iw_im_i\). This distinguishes the order-one boundary from every strictly higher moment.

For \(r=2\), \(K_2(\rho)=(1+\rho)/(1-\rho)^2\). Subtracting the fixed squared class means of delay does not affect the scaled limits in (J16), so the same interval gives the optimal weighted sum of delay variances. The two bounding constants differ by the factor \(1+\rho<2\).

---

# T. Exact logarithmic age tails and a stationary-congestion transition

## T.1. Model and notation

There are finitely many independent Poisson arrival classes, of rates
\(\lambda_j>0\), with class-specific independent work requirements
\(G_j\) on \((0,\infty)\). Write

\[
m_j=\mathbb E V_j\in(0,\infty),\qquad
\lambda=\sum_j\lambda_j,\qquad
\rho=\sum_j\lambda_jm_j<1.
\]

The server uses egalitarian processor sharing with total capacity one,
infinite buffer, no cancellations, and no loss. Old jobs are retained until
completion. A nonempty set \(M\) of classes is monitored, its complement
is \(B\), and

\[
\alpha=\sum_{j\in M}\lambda_j>0,\qquad
\rho_B=\sum_{j\in B}\lambda_jm_j<1.
\]

The monitor stores the latest generation timestamp among its completed jobs.
Let \(A\) be its stationary age. The already-established stationary residual
product form says that the total initial population is geometric,
\(\Pr(N_0=n)=(1-\rho)\rho^n\). Conditional on that population, the
unlabelled remaining works are independent with distribution \(H\), where

\[
w(s)=\sum_j\lambda_j\overline G_j(s),\qquad
W(s)=\int_0^s w(u)\,du,\qquad
H(s)=W(s)/\rho.                                      \tag{T1}
\]

Thus \(H\) is continuous even when the work distributions have atoms.
Future arrivals are independent of the state. All initial jobs are ordinary
for the forward stopping problem; a post-zero monitored arrival is red.
Stationary time translation gives
\(\Pr(A>t)=\Pr(T>t)\), where \(T\) is the first red completion time.
This is the existing forward representation, not a time-reversal assertion.

We write \(K*f\) for Lebesgue convolution when \(K\) is a kernel and for
Stieltjes convolution when \(K\) is a distribution. Those uses are explicitly
identified below.

## T.2. Positive operational-time transforms up to the arrival-rate boundary

For \(0\leq\theta\leq\alpha\), define the nonnegative Lebesgue kernel

\[
k_\theta(s)=\alpha-\theta+
                  \sum_{j\in B}\lambda_j\overline G_j(s).
\]

Let \(r_\theta\) be the unique continuous solution

\[
r_\theta(s)=1-W(s)+(k_\theta*r_\theta)(s).             \tag{T2}
\]

Local existence and uniqueness follow from the Volterra Picard series: on
\([0,S]\), the \(n\)-th convolution is bounded by
\((\lambda S)^n/n!\). Define also

\[
R_\theta=1+k_\theta*R_\theta,\qquad
u_\theta=W+k_\theta*u_\theta.
\]

Every Picard term is nonnegative, \(R_\theta\) is nondecreasing, and

\[
(1-\rho)R_\theta\leq r_\theta\leq R_\theta,
\qquad 0\leq u_\theta\leq\rho R_\theta.               \tag{T3}
\]

In particular, the linear denominator \(r_\theta\) never vanishes in
this entire parameter range.

For an ordinary root with any remaining-work law \(K\) on \((0,\infty)\),
define

\[
a_{K,\theta}(s)=
 \frac{\overline K(s)+(K*r_\theta)(s)}{r_\theta(s)}.     \tag{T4}
\]

Here and below \(K*r_\theta\) is Stieltjes convolution. In the service clock,
each individual gives birth to a class-\(j\) individual at rate
\(\lambda_j\); physical elapsed busy time is the accumulated total
population. Let \(Y_s\) be that accumulated population up to service-clock
time \(s\), freezing the family after extinction. Let \(C_s\) be the
event of no red death by service-clock time \(s\), and let \(N_s\) be
the terminal family population. Then

\[
a_{K,\theta}(s)=\mathbb E_K[e^{\theta Y_s};C_s].        \tag{T5}
\]

This positive-parameter identity must be justified, rather than inferred
by formal substitution into a nonnegative-Laplace formula. Here is such a
justification. Give every live terminal individual the common marker \(z\),
with \(1\leq z<1/\rho\). Root-lifetime conditioning gives the candidate
linear denominator

\[
r_{\theta,z}=1-zW+k_\theta*r_{\theta,z}
             =r_\theta-(z-1)u_\theta.
\]

It is strictly positive because
\(r_{\theta,z}\geq(1-z\rho)R_\theta\).
An ordinary class-\(j\) root has candidate transform
\([z\overline G_j+G_j*r_{\theta,z}]/r_{\theta,z}\), and
a red root has \(z\overline G_j/r_{\theta,z}\). Substitution gives the
root-lifetime branching integral equations with Feynman--Kac weight
\(e^{\theta Y_s}\). These candidates are nonnegative and locally bounded.
Iterate those equations from zero, equivalently retaining only histories
with no birth beyond a finite genealogical depth before the horizon. Every
finite-depth transform is bounded by the candidate. The process is dominated
by a Yule process and has only finitely many births on each finite
service-clock interval, so the retained histories increase to all histories.
Monotone convergence makes the actual transform finite. Root conditioning
and local uniqueness of the bounded integral-equation solution then identify
it with the candidate. This proves (T5), and also the marked version needed
for differentiation.

Taking the derivative in \(z\) at one gives the nonnegative population
reward

\[
\begin{split}
b_{K,\theta}(s)
 &:=\mathbb E_K[e^{\theta Y_s}N_s;C_s]\\
 &=\frac{\overline K(s)-(K*u_\theta)(s)
                   +a_{K,\theta}(s)u_\theta(s)}{r_\theta(s)}.
                                                               \tag{T6}
\end{split}
\]

Differentiation is justified by a finite marker value greater than one.
Using \(R_\theta(s)\geq1\), its monotonicity, and (T3), we obtain the
distribution-free family bounds

\[
0\leq a_{K,\theta}(s)\leq\frac1{1-\rho},\qquad
0\leq b_{K,\theta}(s)\leq\frac1{(1-\rho)^2}.           \tag{T7}
\]

Indeed, the numerator in (T4) is at most
\(\overline K(s)R_\theta(s)+K(s)R_\theta(s)=R_\theta(s)\).
For (T6), discard its negative convolution term and use
\(u_\theta/r_\theta\leq\rho/(1-\rho)\).

On a history with \(N_s>0\), the family has never been empty before \(s\),
and hence \(Y_s\geq s\). Comparing with \(\theta=\alpha\) in (T7)
therefore proves, for \(\theta<\alpha\),

\[
b_{K,\theta}(s)\leq
 \frac{e^{-(\alpha-\theta)s}}{(1-\rho)^2}.              \tag{T8}
\]

The same bound with prefactor \((1-\rho)^{-1}\) holds for the contribution
to \(a_{K,\theta}\) of families still alive at \(s\).

## T.3. Ordinary extinction and the large-clock limit

A family goes extinct without a red death precisely when it has no red
birth: a red individual could disappear only by causing such a death.
Condition on the background-only family. Its physical busy time is
\(B_K^{(B)}\), and its probability of seeing no monitored birth is
\(e^{-\alpha B_K^{(B)}}\). Background load is below one, so this busy
time is finite almost surely even if \(K\) has infinite mean. Thus, for
\(0\leq\theta<\alpha\), its weighted ordinary-extinction transform is

\[
e_{K,\theta}:=
 \mathbb E[e^{\theta B_K};\text{ordinary extinction}]
 =\mathbb E[e^{-(\alpha-\theta)B_K^{(B)}}]
 =\widehat K(\xi_\theta)<1,                            \tag{T9}
\]

where the positive root is uniquely determined by

\[
\xi_\theta=\alpha-\theta+
       \sum_{j\in B}\lambda_j(1-\widehat G_j(\xi_\theta)).
                                                               \tag{T10}
\]

The left side minus the background sum is strictly increasing, with
derivative at least \(1-\rho_B>0\), and rises from zero to infinity.
The busy-period equation follows directly by conditioning on the root's
work and its background descendants. Its bounded Laplace solution is
\(e^{-\xi_\theta x}\) for a deterministic initial work \(x\).

The ordinary-extinction part of (T5) increases to (T9), while its live part
vanishes by (T8). In fact the extinction remainder also has bound
\(e^{-(\alpha-\theta)s}\): on eventual extinction after service-clock
time \(s\), total work is at least \(s\), and the corresponding weighted
extinction expectation at \(\theta=\alpha\) is exactly one. Consequently

\[
\left|a_{K,\theta}(s)-e_{K,\theta}\right|
 \leq\left(1+\frac1{1-\rho}\right)e^{-(\alpha-\theta)s}.
                                                               \tag{T11}
\]

At the endpoint \(\theta=\alpha\), the kernel in (T2) has integral
\(\rho_B<1\). Its defective renewal series is uniformly summable, so

\[
r_\alpha(s)\longrightarrow\frac{1-\rho}{1-\rho_B},
\qquad a_{K,\alpha}(s)\longrightarrow1.                \tag{T12}
\]

For the first limit, apply dominated convergence to each convolution of
the bounded forcing \(1-W(s)\to1-\rho\), then sum the geometric
majorant \(\rho_B^n\). The second follows from (T4), the properness of
\(K\), and the bounded positive limit of \(r_\alpha\).

## T.4. The empty-start boundary has no smaller exponent

Let \(T_0\) denote the physical first-red-completion time from an empty
system. For every \(0\leq\theta<\alpha\),

\[
\mathbb E e^{\theta T_0}<\infty.                       \tag{T13}
\]

To prove this without analytic continuation, consider one busy attempt
after an initial arrival. For an ordinary or red root, the counterpart of
(T8) bounds its weighted population occupation. Hence the physical time
to first red death or extinction has finite \(\theta\)-exponential
moment. The initial idle wait has transform \(\lambda/(\lambda-\theta)\).
The discounted/weighted failure factor of a full attempt is

\[
q_\theta=
 \frac{\sum_{j\in B}\lambda_j\widehat G_j(\xi_\theta)}
      {\lambda-\theta}
 =1-\frac{\xi_\theta}{\lambda-\theta}<1.               \tag{T14}
\]

Its weighted success factor is finite by the busy-attempt bound. Summing
the independent regenerative attempts is a convergent geometric series.
This proves (T13). No monitored arrival by \(t\) has probability
\(e^{-\alpha t}\), so the empty-start logarithmic exponent is \(\alpha\).
For a common law and a single monitored stream, this boundary fact is
already a special case of Kella--Zwart--Boxma (2005), and is not claimed
as a new single-source result.

## T.5. Exact stationary exponential-moment criterion

From now on set \(a_\theta=a_{H,\theta}\),
\(b_\theta=b_{H,\theta}\), and define

\[
D_\theta(s)=r_\theta(s)
  -\rho\{\overline H(s)+(H*r_\theta)(s)\}
 =r_\theta(s)(1-\rho a_\theta(s)).                    \tag{T15}
\]

### Theorem T1. A finite-clock criterion for all positive exponential moments

For \(0<\theta<\alpha\), the following are equivalent:

1. \(\mathbb E e^{\theta A}<\infty\).
2. \(D_\theta(s)>0\) for every finite \(s\geq0\).

If (2) holds, then \(\inf_s(1-\rho a_\theta(s))>0\).

**Proof.** Suppose first that all those denominators are positive. By (T11),
\(a_\theta(s)\to\widehat H(\xi_\theta)<1\). Continuity on every
compact interval gives a strictly positive global denominator margin.
Conditional on \(N_0=n\), the initial families are independent. Their
weighted population occupation before first red death or extinction is
\(n a_\theta^{n-1}b_\theta\). Nonnegative geometric averaging gives

\[
(1-\rho)\rho\int_0^\infty
 \frac{b_\theta(s)}{(1-\rho a_\theta(s))^2}\,ds<\infty,
                                                               \tag{T16}
\]

where finiteness uses (T8). If the initial families die out ordinarily,
their weighted extinction factor averages to
\((1-\rho)/(1-\rho e_{H,\theta})\). Multiply it by the finite empty-start
weighted occupation from (T13). These two pieces give
\(\mathbb E\int_0^T e^{\theta t}dt<\infty\), hence the claimed moment.

Conversely, fix a finite \(s>0\). For each initial family let \((Y_s,C_s)\)
be as above. If all families avoid red death through service-clock time
\(s\), their total work \(\sum_{i=1}^{N_0}Y_s^{(i)}\) has been processed
before any red completion; if they have all become extinct, physical idle
and later renewals can only postpone that completion. Therefore

\[
\mathbb E e^{\theta T}\geq
(1-\rho)\sum_{n=0}^{\infty}
       \{\rho a_\theta(s)\}^n.                        \tag{T17}
\]

The right side is infinite when \(D_\theta(s)\leq0\).
At \(s=0\) the denominator equals \(1-\rho>0\), so no endpoint case is
omitted. This proves the equivalence. \(\square\)

The denominator has a useful equation independent of any density assumption:

\[
D_\theta(0)=1-\rho,\qquad
D_\theta'(s)=-\theta r_\theta(s)+
             \sum_{j\in M}\lambda_j(G_j*r_\theta)(s)
\quad\text{for almost every }s.                       \tag{T18}
\]

To check it, differentiate (T2) almost everywhere and use
\((w*r)'=\lambda r-\sum_j\lambda_j(G_j*r)\).
Service atoms can give derivative jumps. A tangency condition is not
imposed at such a corner.

## T.6. The criterion is the actual logarithmic tail rate

### Theorem T2. Exact rate for arbitrary finite-mean heterogeneous services

There is a number \(\gamma\in(0,\alpha]\) such that

\[
\boxed{\displaystyle
\lim_{t\to\infty}-\frac1t\log\Pr(A>t)=\gamma,\qquad
\mathbb E e^{\theta A}<\infty\ \Longleftrightarrow\ \theta<\gamma
\quad(\theta\geq0).}                                  \tag{T19}
\]

It is computed from the same scalar equations by

\[
\gamma=\sup\{\theta\in[0,\alpha):
                     D_\theta(s)>0\ \text{for all }s\geq0\}.
                                                               \tag{T20}
\]

More explicitly, there are exactly two regimes:

* If \(D_\alpha(s)\geq0\) for every \(s\), then \(\gamma=\alpha\).
* If \(D_\alpha(s)<0\) for some \(s\), then \(\gamma<\alpha\) and
  some finite \(s_*>0\) satisfies
  \(D_\gamma(s_*)=0\), while all \(D_\gamma(s)\geq0\).

The endpoint moment \(\mathbb E e^{\gamma A}\) is always infinite.
No service density, nonlattice condition, service exponential moment, or
second service moment is required.

**Proof.** At fixed \(s>0\), \(a_\theta(s)\) is continuous and strictly
increasing in \(\theta\): (T5) has \(Y_s>0\) on a no-red-death event
of positive probability. Continuity jointly in \((\theta,s)\) follows
from the locally uniform Volterra series and the continuity of \(H\).
Moreover \(a_0(s)\leq1\), and \(a_\theta(s)\leq a_\alpha(s)\).
By (T12), \(a_\alpha(s)\to1<1/\rho\). Thus every possible crossing
of level \(1/\rho\) is contained in a single finite service-clock
interval. Compact continuity gives a positive interval of \(\theta\)
with no crossing. It also shows that a first crossing before \(\alpha\)
is attained at a finite \(s_*>0\), and that its parameter is unique.
This proves the alternatives and \(\gamma>0\). Theorem T1 gives all
subcritical moments. At a finite first crossing, (T17) gives divergence.
If \(\gamma=\alpha\), the bound
\(\Pr(A>t)\geq e^{-\alpha t}\) gives endpoint divergence instead.
Monotonicity of exponential moments handles every larger parameter.

For each \(\theta<\gamma\), Chernoff's inequality gives
\(\liminf -t^{-1}\log\Pr(A>t)\geq\theta\); let \(\theta\uparrow\gamma\).
If \(\gamma=\alpha\), the no-monitored-arrival event already supplies
the matching lower bound. If \(\gamma<\alpha\), use the finite first
crossing \(s_*\). Let

\[
\mu(dx)=\rho\Pr_H(Y_{s_*}\in dx,C_{s_*}),\qquad
\nu(dx)=e^{\gamma x}\mu(dx).
\]

The measure \(\nu\) is a probability measure because
\(\rho a_\gamma(s_*)=1\). It has a finite strictly positive mean
\(m_\nu\): a larger parameter strictly below \(\alpha\) supplies a
finite exponential moment by (T7). For any fixed \(\varepsilon>0\), take
\(n(t)=\lceil(1+\varepsilon/2)t/m_\nu\rceil\).
The ordinary weak law of large numbers yields

\[
\nu^{*n(t)}((t,(1+\varepsilon)t])\longrightarrow1.
\]

The same pathwise event as in (T17) therefore gives

\[
\Pr(A>t)\geq
(1-\rho)e^{-\gamma(1+\varepsilon)t}
       \nu^{*n(t)}((t,(1+\varepsilon)t]).               \tag{T21}
\]

Taking logarithms and then \(\varepsilon\downarrow0\) proves the matching
\(\limsup\). This argument avoids any assertion that an MGF abscissa
alone implies an exact logarithmic tail, and does not require nonlattice
renewal asymptotics. \(\square\)

### Corollary T3. A universal low-load region

If \(\rho\leq1/2\), then \(\gamma=\alpha\) for every collection of
service laws covered by the theorem. For \(\rho<1/2\), this follows
immediately from (T7). At equality, for \(\theta<\alpha\) the kernel
has strictly positive constant part, and the forcing \(1-W\) is strictly
greater than \(1-\rho\) near zero. Its Picard representation makes
\(r_\theta(s)>(1-\rho)R_\theta(s)\) at every finite \(s\), including
\(s=0\). The bound on \(a_\theta\) is consequently strict, which
excludes every crossing before \(\alpha\).

This universal region is sufficient, not asserted to be a sharp uniform
threshold over service laws.

## T.7. Full phase boundary for common exponential service

Suppose every class has work law \(\operatorname{Exp}(\mu)\). Set
\(\beta=\lambda-\alpha\), so \(0<\alpha\leq\lambda<\mu\).

### Theorem T4. Exact arrival-gap versus congestion phase transition

For \(\beta>0\),

\[
\boxed{\quad\gamma<\alpha\quad\Longleftrightarrow\quad
(\mu-\lambda)^2<\alpha\lambda
                      (\alpha/\lambda)^{\mu/\beta}.\quad}       \tag{T22}
\]

When the displayed strict inequality fails, \(\gamma=\alpha\).
When it holds, \(\gamma\) is the unique value in
\((\mu-\lambda,\alpha)\) satisfying

\[
(\lambda-v)^2
\left(\frac{\lambda-v}{u-\lambda}\right)^{2v/(u-v)}
=\lambda\alpha,
\quad
u,v=\frac{\lambda+\mu-\gamma
 \mathbin{\pm}\sqrt{(\lambda+\mu-\gamma)^2-4\beta\mu}}2.
                                                               \tag{T23}
\]

The convention in (T23) is that \(u\) uses plus and \(v\) uses minus.

**Proof.** For \(0\leq\theta\leq\alpha\), put
\(c=\lambda+\mu-\theta\), \(\Delta=\sqrt{c^2-4\beta\mu}\),
\(u=(c+\Delta)/2\), \(v=(c-\Delta)/2\). Directly solving (T2) gives

\[
r_\theta(s)=\frac{u-\lambda}{\Delta}e^{(u-\mu)s}
             +\frac{\lambda-v}{\Delta}e^{(v-\mu)s},
\]

and (T15), using \(H=G\), gives

\[
e^{\mu s}D_\theta(s)=
 \frac{(u-\lambda)^2}{\Delta u}e^{us}
-\frac{(\lambda-v)^2}{\Delta v}e^{vs}
+\frac{\lambda\alpha}{\beta\mu}.                    \tag{T24}
\]

For \(\theta\leq\mu-\lambda\), the right side is increasing and
strictly positive. For \(\theta>\mu-\lambda\), its unique minimum is at

\[
s_\theta=\frac2\Delta
                  \log\frac{\lambda-v}{u-\lambda}>0.
\]

The minimum equals

\[
\frac{\lambda\alpha-(\lambda-v)^2
 ((\lambda-v)/(u-\lambda))^{2v/\Delta}}{\beta\mu}.
                                                               \tag{T25}
\]

Hence a first zero satisfies (T23), and uniqueness follows from Theorem T2.
To decide whether it occurs before \(\alpha\), use \(u=\mu,v=\beta\)
at that endpoint. Equivalently, the unique minimum of \(D_\alpha\)
occurs at \(s=\beta^{-1}\log(\lambda/\alpha)\), with value

\[
\min_sD_\alpha(s)=
 \frac{(\mu-\lambda)^2-\alpha\lambda
                  (\alpha/\lambda)^{\mu/\beta}}
      {\mu(\mu-\beta)}.                               \tag{T26}
\]

Theorem T2 now gives (T22). \(\square\)

### Corollary T5. Single-source formula and heavy-load rate

For \(\beta=0\), set \(\rho=\lambda/\mu\). There is a unique
\(\rho_c\in(0,1)\) satisfying

\[
(1-\rho_c)^2=\rho_c^2e^{-1/\rho_c},
\qquad \rho_c\simeq0.6767410571129351.                 \tag{T27}
\]

The rate is \(\gamma=\lambda\) for \(\rho\leq\rho_c\) and is
strictly smaller for \(\rho>\rho_c\). Let \(x_\rho\in(0,1)\) be the
unique positive solution of

\[
\rho=\frac{2(1+x_\rho+\log x_\rho)}{(1+x_\rho)^2}.
\]

Then, for every stable single-source load,

\[
\gamma=\min\{\lambda,\mu-\lambda x_\rho\},
\qquad
\gamma\sim\mu\sqrt{2(1-\rho)}\quad(\rho\uparrow1).   \tag{T28}
\]

**Proof.** For \(d=\mu-\theta\) and \(c=\lambda+d\), the limit of
(T24) is the nonsingular formula

\[
e^{\mu s}D_\theta(s)=1-\rho+
       \frac{d^2}{c^2}(e^{cs}-1)-\frac{\lambda^2}{c}s.
                                                               \tag{T29}
\]

Its minimum is at zero when \(d\geq\lambda\); otherwise it is at
\(2c^{-1}\log(\lambda/d)\). Writing \(x=d/\lambda\), the latter
minimum vanishes exactly when
\(2(1+x+\log x)-\rho(1+x)^2=0\).
The right side defining \(\rho\) in (T28) has derivative
\(2(1/x-x-2\log x)/(1+x)^3>0\) on \((0,1)\), rises from
\(-\infty\) to one, and hence has exactly one positive solution for
each \(\rho\in(0,1)\). The value at \(\theta=\alpha=\lambda\)
reduces to (T27), also the \(\beta\downarrow0\) limit of (T26).
The logarithm of the ratio of the two sides of (T27) is strictly decreasing
from positive infinity to negative infinity, proving uniqueness.
Finally, if \(x=1-h\), expansion of its defining expression gives
\(\rho=1-h^2/2+O(h^3)\). Thus
\(\mu-\lambda x\sim\mu h\sim\mu\sqrt{2(1-\rho)}\).
This is an asymptotic of the fixed-load exact far-tail exponent; no exchange
of a heavy-traffic limit with a large-time limit has been used. \(\square\)

Illustrative numerical root calculations, not proof premises: for
\(\mu=1\), single-source rates \(\lambda=0.7,0.8,0.9,0.99\) give
\(\gamma\simeq0.6568651104,0.5554874855,0.4099082319,0.1379420569\).
For \((\alpha,\beta,\mu)=(0.5,0.4,1)\), (T23) gives
\(\gamma\simeq0.2964277632\), whereas
\((\alpha,\beta,\mu)=(0.1,0.8,1)\) is in the arrival-gap phase and
has \(\gamma=0.1\).

## T.8. Scope, attribution, and unresolved stronger questions

The scalar service-clock construction and residual product law are inherited
methods. Kella, Zwart and Boxma, *Journal of Applied Probability* 42 (2005),
223--234, DOI 10.1239/jap/1110381382, Section 8 Proposition 1, already prove
the empty single-source asymptotic
\(\Pr(D_1>t)\sim(1-\rho)^{-1}e^{-\lambda t}\).
Their original publisher full text was inspected at:

https://www.cambridge.org/core/services/aop-cambridge-core/content/view/9A0CBF7C3D20098ABBF14B8AA3F03E88/S0021900200000176a.pdf/some-time-dependent-properties-of-symmetric-mg1-queues.pdf

The common-service analysis in Part I and the EvidencePress October 2026
near-saturation manuscript already give qualitative light age tails despite
heavy service tails. The additional result here is the exact
stationary logarithmic exponent under general heterogeneous finite-mean
services, its finite-service-clock criterion, and the fully determined
exponential-service phase boundary. The proof isolates the stationary
geometric initial-population mechanism which an empty-start transform does
not include. A fixed-clock exponential-tilting lower bound is essential for
the actual tail limit.

No universal asymptotic prefactor multiplying \(e^{-\gamma t}\) is proved.
No claim that an arbitrary service CDF constitutes an effective numerical
input is made. Computing the criterion requires represented primitives;
the phase-type or explicit exponential subclasses are effective. These are written mathematical results, without proof-assistant verification.
The bounded literature comparison does not establish universal historical priority.

## Accompanying computation paths

The `code/` and `results/` paths cited in Parts I–II refer to the retained baseline computational package. The added service-design, tail and heterogeneous checks are documented together in `results/REPRODUCTION.md` of the accompanying continuation package. Their finite-parameter certificates and numerical diagnostics are distinguished from the universal mathematical proofs.
