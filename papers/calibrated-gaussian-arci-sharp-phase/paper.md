# Finite-sample resolution and calibration resources for adaptive robust confidence intervals

## Reader's guide

An observed distribution can have several explanations as a clean distribution plus arbitrary contamination. If the clean scale is uncertain, these explanations can have different means even when the observed population is known exactly. An honest confidence interval must account for these alternative explanations. The first part asks how quickly finite data can approach the resulting positive identification floor. The second asks what an additional, imperfect scale-reference experiment can do to remove the obstruction.

Throughout, **honesty** means a coverage guarantee for every allowed represented parameter and every contaminating probability law. The **length risk** is a worst-case upper quantile: a stated length bound may fail with probability at most the fixed confidence error. It is not expected length. The contamination ceiling is known; the actual contamination is not an input to either procedure.

### Two experiments, two conclusions

| Experiment | Main conclusion | What the formula describes |
| --- | --- | --- |
| A fixed nondegenerate scale interval | \(r_n(\varepsilon)-D_0\asymp \varepsilon^{2/3}+n^{-2/5}\), after normalizing the largest scale | Extra length above a positive, exactly specified population floor |
| An independent reference sample with known center and shared scale | \(r_{n,m,\eta}(\varepsilon)\asymp L^{-(p-1)/p}+(\eta+m^{-1/2})^{(p-1)/p}\) | Total length and the resources needed to recover known-scale order |

In the second row \(L=\min\{\log n,\log(1/\varepsilon)\}\), with \(\log(1/0)=\infty\), and \(\eta\) is the allowed reference contamination. Each assertion has the fixed-parameter and limiting conditions stated in its theorem. Neither assertion gives all exact minimax leading constants.

For Gaussian data, completely clean main observations in the first experiment still give \(r_n(0)=D_0+\Theta(n^{-2/5})\). With a separate reference experiment whose contamination allowance is zero, the second experiment instead has length of order \((\log n)^{-1/2}+m^{-1/4}\) at zero actual main contamination. The experiment has changed: the reference sample supplies information about scale. The two conclusions therefore address different sources of uncertainty.

### Proof guide

The population boundary in Part I is determined by pointwise density domination. Just beyond an extremal boundary, the violation has height of order \(t\) and width of order \(t^{1/2}\). Its mass is of order \(t^{3/2}\), while its squared Hellinger cost is of order \(t^{5/2}\). These are different quantities: the first governs the contamination budget, the second governs finite-sample distinguishability.

The upper bound requires more than these local calculations. A pilot sample locates the mean, a coarse confidence band excludes distant candidates, and a grid of local interval tests excludes the remaining candidates. The proof checks that this single procedure remains honest for the full contamination class while the lengths of its intervals adapt to the actual contamination without a logarithmic loss.

Part II constructs a confidence interval for scale from the reference sample, then projects simultaneous main-sample tail constraints onto the mean coordinate. Separate indistinguishability arguments establish the unavoidable costs of reference contamination, finite reference size, and main-sample adaptation.

The two parts are self-contained and redeclare their notation. In Part I, \(a\) is the lower scale endpoint and \(m\) can denote a candidate mean. In Part II, \(a=(p-1)/p\) is an exponent and \(m\) is the reference sample size. Constants denoted by \(C\) may differ between inequalities but depend only on the fixed quantities specified in the corresponding theorem.

## Part I. Resolution above a fixed identification floor

## Abstract

We study honest location confidence intervals when the actual Huber contamination proportion is unknown and the clean scale belongs to a fixed nondegenerate interval. For every fixed exponential-power shape \(p\gt 1\), we identify the exact clean-population length \(D_0\), and prove that the minimax upper-quantile length exceeds \(D_0\) by order \(\varepsilon^{2/3}+n^{-2/5}\), uniformly for small actual contamination \(\varepsilon\). A single finite-sample honest procedure attains this rate without knowing \(\varepsilon\) and without a logarithmic loss. Its construction combines a preliminary median, a coarse distribution-function band, and binomial tests on dyadic interval grids localized near the two extremal density contacts. The lower bound follows from an exact local Hellinger cost of order \(t^{5/2}\) for moving a candidate mean beyond the population boundary. We also give the corresponding general contact-order calculation. The powers \(2/3\) and \(2/5\) are the same for all fixed shapes in this family, although the identification floor and constants depend on the shape. These are matching-order results; an exact finite-sample minimax leading coefficient is not claimed.

## 1. Experiment, loss, and main result

Fix \(p\gt 1\), \(0\lt a\lt b\lt \infty\), \(e\in(0,1/2)\), and \(\alpha\in(0,1/4)\). Put \(c=1-e\) and
\[
 f_p(x)=Z_p^{-1}\exp(-|x|^p/p),\qquad
 Z_p=2p^{1/p-1}\Gamma(1/p),\qquad
 f_{\mu,\sigma}(x)=\sigma^{-1}f_p((x-\mu)/\sigma).
 \tag{R1}
\]
The observations are independent with common law
\[
 P=(1-\varepsilon)P_{\mu,\sigma}+\varepsilon Q,\qquad
 0\leq\varepsilon\leq e,\quad \mu\in\mathbb R,\quad \sigma\in[a,b],
 \tag{R2}
\]
where \(Q\) is an arbitrary Borel probability measure. In particular, \(Q\) may have atoms. The shape, scale interval, and contamination ceiling are known; the actual contamination is not.

A possibly randomized interval \(C_n\) is honest if
\[
 \inf_{\varepsilon\in[0,e],\,\mu,\,\sigma\in[a,b],\,Q}
 P^n\{\mu\in C_n\}\geq1-\alpha.
 \tag{R3}
\]
For an actual contamination \(\varepsilon\), define
\[
 r_n(\varepsilon)=\inf_{C_n\ {\rm honest}}\inf\left\{r\geq0:
 \sup_{\mu,\,\sigma\in[a,b],\,Q}P^n\{|C_n|\gt r\}\leq\alpha\right\}.
 \tag{R4}
\]
Thus the loss is an upper quantile of length, rather than expected length. An empty interval may be replaced by a fixed singleton. Independent randomization is included in the probabilities in (R3) and (R4).

Let \(q=p/(p-1)\). There is a unique \(u_{\rm int}\in(c,1)\) solving
\[
 1-u^q=p u^q\log(u/c).
 \tag{R5}
\]
Set
\[
 u_*=\max\{a/b,u_{\rm int}\},\quad
 R=\{p(1-u_*^q)^{p-1}\log(u_*/c)\}^{1/p},\quad
 D_0=2bR,\quad x_*=\frac{R}{1-u_*^q}.
 \tag{R6}
\]
All these quantities are fixed, and \(R\gt 0\), \(x_*\gt R\).

**Theorem R1 (uniform finite-sample resolution).** There are positive constants \(C_1,C_2,\varepsilon_0\), and an integer \(n_0\), depending only on \(p,a/b,e,\alpha\), such that
\[
 D_0+C_1b\{\varepsilon^{2/3}+n^{-2/5}\}
 \ \leq\ r_n(\varepsilon)\
 \leq D_0+C_2b\{\varepsilon^{2/3}+n^{-2/5}\}
 \tag{R7}
\]
for every \(n\geq n_0\) and \(0\leq\varepsilon\leq\varepsilon_0\).
The upper bound is attained by one sequence of intervals satisfying (R3) at every sample size and for every contamination through \(e\). The construction does not depend on \(\varepsilon\).

The deterministic quantity \(D_0\) is the largest diameter of the set of represented clean means when the observed population itself is a clean member of (R1). Theorem R1 in particular proves \(\lim_n r_n(0)=D_0\). It identifies the rate of approach to a positive identification floor, not a vanishing total interval length. The contamination and sampling terms balance at \(\varepsilon\asymp n^{-3/5}\). Constants in (R7) need not remain bounded as \(a/b\) tends to one, \(p\) tends to one, \(e\) tends to zero, or \(\alpha\) tends to zero. The known-scale case \(a=b\) is excluded.

## 2. Position relative to earlier inference theory

Luo and Gao [LG] study adaptive robust confidence intervals, prove their known-scale logarithmic rates and shape dependence, and establish a nonvanishing obstruction under unknown Gaussian scale. Their Gaussian domination calculation is a direct predecessor of the identification geometry used here. Their generalized-Gaussian known-scale rates are not new results of this paper.

Quadratic contact, fractional testing exponents, and multiscale variance-weighted tests also occur in inference for conditional moment inequalities; see Armstrong [A] and Armstrong and Chan [AC]. In particular, substituting a one-dimensional covariate and quadratic contact into the rate in [AC] gives a logarithmically modified \(2/5\) power. We make no priority claim for the number \(2/5\), for local testing at a contact, for test inversion, or for multiscale methods in isolation.

The result proved here is the matching minimax excess length in the experiment (R2)-(R4), uniformly over arbitrary contaminants and unknown actual contamination, together with a construction that avoids a logarithmic loss by localizing the scan at the extremal contacts. We verify both sides for every fixed \(p\gt 1\), including boundary-constrained optimal scales. The local Hellinger coefficient and the population excess-mass coefficient are distinguished explicitly. These statements are not obtained by identifying an exponent alone.

## 3. Exact population geometry

**Lemma R2 (density domination).** For \(0\lt u\lt 1\) and \(r\in\mathbb R\),
\[
 \sup_x\log\frac{f_{r,u}(x)}{f_p(x)}
 =-\log u+\frac{|r|^p}{p(1-u^q)^{p-1}}.
 \tag{R8}
\]
Consequently \(c f_{r,u}\leq f_p\) pointwise if and only if \(u\geq c\) and
\[
 |r|\leq r_0(u):=\{p(1-u^q)^{p-1}\log(u/c)\}^{1/p}.
 \tag{R9}
\]
For \(u=1\), domination forces \(r=0\); for \(u\gt 1\), domination is impossible.

**Proof.** By reflection take \(r\gt 0\). Apart from \(-\log u\), the log ratio is
\[
 \frac{|x|^p-u^{-p}|x-r|^p}{p}.
\]
It increases strictly on \((-\infty,r]\). On \((r,\infty)\) its derivative vanishes once, at \(x=r/(1-u^q)\), and changes from positive to negative. Its value there is the right side of (R8), and the ratio tends to zero in both tails. The case \(r=0\) is immediate. This proves (R8)-(R9). Equal-scale nonzero shifts make the log ratio unbounded in one tail because \(p\gt 1\); a wider candidate makes it unbounded in both tails. \(\square\)

The derivative of \(r_0(u)^p\) on \(c\lt u\lt 1\) has the sign of
\[
 g(u)=1-u^q-pu^q\log(u/c).
 \tag{R10}
\]
This function decreases strictly from a positive value to a negative value. Its unique zero is (R5). The maximizer on \([\max(a/b,c),1]\) is therefore \(u_*\). The second derivative of \(r_0\) at \(u_{\rm int}\) is strictly negative. At a strict constrained optimum \(u_*=a/b\gt u_{\rm int}\), the right derivative is strictly negative.

Suppose the observed population is \(P_{\mu_0,\sigma_0}\). It has an alternative cap-\(e\) representation with mean \(m\) and scale \(s\) precisely when \(c f_{m,s}\leq f_{\mu_0,\sigma_0}\). The resulting possible mean shifts have maximum radius
\[
 \sigma_0\max_{a/\sigma_0\leq u\leq1}r_0(u),
 \tag{R11}
\]
where ratios with negative logarithm are omitted and the zero shift at \(u=1\) is always available. This radius is at most \(bR\). If \(\sigma_0\lt b\), its ratio domain is a subset of the domain for \(b\), so its radius is at most \(\sigma_0R\lt bR\). At \(\sigma_0=b\), the unique extremal candidate scale is \(bu_*\), and both endpoints \(\mu_0\pm bR\) are possible. A single clean law supports both contamination representations. This proves the asserted formula for \(D_0\), including uniqueness of the normalized extremal parameters.

## 4. Information cost of crossing a density contact

Use squared Hellinger distance
\[
 H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2.
\]
This convention ranges from zero to two. The following elementary construction will be useful.

**Lemma R3 (dominating probability and contact cost).** Let \(f\gt 0\) be a probability density and let \(g\) be a subdensity of mass \(c\lt 1\). Put \(J=\int(g-f)_+\), \(e=1-c\). Then
\[
 \widetilde f=g+\frac{e}{e+J}(f-g)_+
 \tag{R12}
\]
is a probability density dominating \(g\). If \(B=\{g\gt f\}\), then
\[
 \int_B(\sqrt g-\sqrt f)^2
 \leq \inf_{\substack{Q\geq g\,dx\\Q(\mathbb R)=1}}H^2(f\,dx,Q)
 \leq H^2(f,\widetilde f)
 \leq \int_B(\sqrt g-\sqrt f)^2+\frac{J^2}{e^2}.
 \tag{R13}
\]

**Proof.** Since \(\int(f-g)_+=e+J\), (R12) has mass one. It equals \(g\) on \(B\). Elsewhere, with \(t=J/(e+J)\), it lies between \((1-t)f\) and \(f\). Thus its squared Hellinger cost there is at most \(t^2\int f\leq J^2/e^2\), using \(1-\sqrt{1-t}\leq t\). Every dominating measure has density at least \(g\) on \(B\), giving the left bound; a singular component cannot reduce that bound. \(\square\)

The exact minimizing density is \(\max\{g,t f\}\), with \(t\in(0,1]\) chosen so that it integrates to one. Existence and uniqueness follow from continuity and monotonicity of the mass as a function of \(t\). To verify optimality, maximize the concave affinity \(\int\sqrt{f q}\). Its derivative at the proposed optimizer is the constant \(1/(2\sqrt t)\) on its free region and is at most that constant on the constrained region, where feasible perturbations are nonnegative. The affinity cannot increase because total mass is fixed. Strict concavity gives uniqueness. A singular mass has zero affinity and the same mass comparison applies. We use only (R12)-(R13) below; the clipping identity itself is not presented as a new principle of robust testing.

Take \(b=1\), \(f=f_p\), and
\[
 g_t=c f_{R+t,u_*},\qquad t\downarrow0.
\]
Set
\[
 A_*=x_*^{p-1},\qquad
 B_*=\frac{p-1}{2}x_*^{p-2}(u_*^{-q}-1)\gt 0.
 \tag{R14}
\]
At the unique contact point \(x_*\),
\[
 \log(g_t(x)/f_p(x))
 =A_*t-B_*(x-x_*)^2+o(t+(x-x_*)^2).
 \tag{R15}
\]
The expansion is uniform locally. The positive region is confined to a constant times \(\sqrt t\) of \(x_*\). Indeed, the log ratio has the unique maximum described in Lemma R2, its maximum is \(A_*t+O(t^2)\), its maximizer moves by \(O(t)\), and its curvature is bounded above by a negative constant in a fixed neighborhood. Outside that neighborhood it remains strictly negative, including both tails. These statements hold uniformly for small \(t\). Although \(f_p\) can fail to be twice differentiable at zero when \(p\lt 2\), both \(x_*\) and \(x_*-R\) are strictly positive, so that issue is absent from (R15).

Changing variables \(x=x_*+\sqrt{A_*t/B_*}\,y\), with dominated convergence on the bounded positive region, gives
\[
 \int(g_t-f_p)_+=K_p t^{3/2}(1+o(1)),\qquad
 K_p=\frac43 f_p(x_*)A_*^{3/2}B_*^{-1/2},
 \tag{R16}
\]
and
\[
 \inf_{Q\geq g_t\,dx}H^2(P_{0,1},Q)
 =I_p t^{5/2}(1+o(1)),\qquad
 I_p=\frac4{15}f_p(x_*)A_*^{5/2}B_*^{-1/2}.
 \tag{R17}
\]
The probability constraint on \(Q\) is understood. The integrals supplying the constants are \(\int_{-1}^1(1-y^2)dy=4/3\) and \(\frac14\int_{-1}^1(1-y^2)^2dy=4/15\). The correction in (R13) is \(O(t^3)=o(t^{5/2})\), proving that (R17) concerns the full nearest dominating law, not merely the violation region.

## 5. The two minimax lower bounds

### 5.1 Sampling inflation

The pure law \(P_{0,b}\) belongs to every actual-\(\varepsilon\) class in (R4), by taking \(Q=P_{0,b}\). Apply (R12) to the positive candidate in (R17), and reflect it for the negative candidate. After scaling by \(b\), these are allowed cap-\(e\) laws with means \(\pm b(R+t)\), clean scale \(bu_*\), and squared Hellinger distances \(I_p t^{5/2}(1+o(1))\) from \(P_{0,b}\).

For affinity \(\rho=1-H^2/2\), product affinity is \(\rho^n\), and
\[
 {\rm TV}(P^n,Q^n)\leq \sqrt{1-\rho^{2n}}.
 \tag{R18}
\]
With \(t=\kappa n^{-2/5}\) and \(\kappa\gt 0\) sufficiently small, both total variations are bounded, for all large \(n\), by a constant strictly less than \((1-3\alpha)/2\). Honesty under each alternative transfers its respective coverage assertion to \(P_{0,b}^n\). Under this target law the probability that the interval contains both means is greater than \(\alpha\). Consequently
\[
 r_n(\varepsilon)\geq D_0+2b\kappa n^{-2/5},
 \tag{R19}
\]
uniformly for every actual \(\varepsilon\). Adding the same randomization kernel does not increase total variation, so randomized intervals obey the same bound.

### 5.2 Actual-contamination inflation

Let \(g_t^+=c f_{R+t,u_*}\) and \(g_t^-\) be its reflection. The positive regions of \(g_t^\pm-(1-\varepsilon)f_p\) lie near the distinct points \(\pm x_*\) when \(t,\varepsilon\) are small. The same local maximum and curvature bounds give
\[
 \int[g_t^\pm-(1-\varepsilon)f_p]_+
 \leq C(t+\varepsilon)^{3/2}.
 \tag{R20}
\]
One can also obtain (R20) by adding \(-\log(1-\varepsilon)=O(\varepsilon)\) to the log ratio. The global negative gap away from the contacts ensures there are no additional violation regions.

Choose \(t=\kappa_0\varepsilon^{2/3}\), with \(\kappa_0\gt 0\) small, and then restrict \(\varepsilon\) to a sufficiently small fixed interval. The sum of the two bounds in (R20) is at most \(\varepsilon\). Therefore
\[
 w=\max\{(1-\varepsilon)f_p,g_t^+,g_t^-\}
 \quad\hbox{satisfies}\quad\int w\leq1.
\]
Adding the remaining nonnegative mass gives one probability law \(P\) that has an actual-\(\varepsilon\) representation with mean zero and scale one, and two cap-\(e\) representations with means \(\pm(R+t)\). The construction is valid after scaling by \(b\). Under this single common law, honesty puts both candidate means in the interval with probability at least \(1-2\alpha\gt \alpha\). Hence
\[
 r_n(\varepsilon)\geq D_0+2b\kappa_0\varepsilon^{2/3}
 \tag{R21}
\]
for every \(n\), including the trivial interpretation at \(\varepsilon=0\). The maximum of (R19) and (R21) is at least half their sum. This proves the lower half of Theorem R1. If an event forces length at least \(d\) with probability greater than \(\alpha\), every \(r\lt d\) fails (R4); no assumption that the infimum is attained is used.

## 6. Geometry needed for a localized upper procedure

We continue with \(b=1\); all data and intervals will be rescaled at the end. Write \(a\) for the normalized scale lower bound in this section.

**Lemma R4 (uniform localization and mass witnesses).** There is a fixed neighborhood \(\mathcal N\) of \((\sigma_0,s,m)=(1,u_*,R)\), constants \(H_0,c_0,C_0\gt 0\), and a fixed contact location \(x_*\), with the following properties. The actual clean density is \(f_{0,\sigma_0}\), \(\sigma_0\in[a,1]\), and a positive candidate has \(\Delta=m-R\geq0\).

First, outside \(\mathcal N\), after restricting \(m\) to any sufficiently large fixed compact interval, the positive mass \(\int(c f_{m,s}-f_{0,\sigma_0})_+\) is bounded below by a positive constant whenever \(m\geq R\). Candidate means beyond that compact interval have a fixed interval witness with a uniformly positive mass gap.

Second, inside \(\mathcal N\), put \(u=s/\sigma_0\), \(r=m/\sigma_0\), and
\[
 H=\log(c/u)+\frac{r^p}{p(1-u^q)^{p-1}}.
\]
For sufficiently small \(\mathcal N\),
\[
 H\geq c_0\{\Delta+(1-\sigma_0)+(u-u_*)^2\},
 \tag{R22}
\]
and there is an interval of length at least \(c_0\sqrt H\), all of whose points are within \(C_0\sqrt H\) of \(x_*\), on which
\[
 c f_{m,s}(x)-f_{0,\sigma_0}(x)\geq c_0H.
 \tag{R23}
\]
The neighborhood can be chosen with \(0\leq H\leq H_0\). Reflection gives the corresponding statements for negative candidates.

**Proof.** The clean domination characterization in Section 3 shows that a zero positive mass at \(m\geq R\) occurs only at \((1,u_*,R)\). The positive mass is continuous in the parameters in \(L^1\), so compactness proves the first assertion for bounded \(m\). For large \(m\), an interval of fixed width around the candidate captures almost all its mass and arbitrarily little actual mass, uniformly over the compact scale range.

For the second assertion, \(u\lt 1\), \(u\gt c\), and all normalized parameters stay in compact neighborhoods of their extremal values. The identity
\[
 r-r_0(u)=\frac{\Delta+(1-\sigma_0)R}{\sigma_0}
             +R-r_0(u)
 \tag{R24}
\]
and the strict maximum properties following (R10) imply (R22). If \(u_*\) is interior or equals \(u_{\rm int}\), use the strictly negative second derivative. If \(u_*=a\gt u_{\rm int}\), legality gives \(u=s/\sigma_0\geq a/\sigma_0\geq a=u_*\); the negative right derivative gives a stronger linear lower bound. To pass from (R24) to (R22), factor \(r^p-r_0(u)^p\) locally, whose factor divided by \(r-r_0(u)\) is positive and bounded away from zero.

The log ratio has its maximum at \(x_t=m/(1-u^q)\). Smoothness near the contact gives
\[
 |x_t-x_*|\leq C(\Delta+|u-u_*|)\leq C'\sqrt H.
\]
Its second derivative is uniformly bounded in a fixed neighborhood, its first derivative is zero at \(x_t\), and its maximum equals \(H\). Thus it is at least \(H/2\) on a sufficiently short interval of radius proportional to \(\sqrt H\) about \(x_t\). On this compact interval the actual density is uniformly bounded below. Since \(e^{H/2}-1\geq H/2\), (R23) follows. \(\square\)

Every pair of weighted densities from (R1) has at most two crossings. For distinct means, the derivative of the log-density ratio has at most one zero: between the means its sign is fixed, and outside that segment the equation for a zero reduces, after taking the \(1/(p-1)\) power, to a linear equation with at most one feasible solution. For equal means the assertion follows directly from \(|x-\mu|^p\). Consequently a positive-density-gap set is a union of at most two intervals. This fact allows the coarse confidence constraints below to exclude all the alternatives in the first part of Lemma R4.

## 7. A single honest interval with no logarithmic loss

### 7.1 Binomial bounds

For \(N\) observations and an interval \(I\) fixed independently of those observations, write \(v=P(I)\), \(Y=\widehat P_N(I)\). Bernstein's inequality gives, with failure probability at most \(2e^{-t}\),
\[
 |Y-v|\leq \sqrt{2vt/N}+\frac{2t}{3N}.
 \tag{R25}
\]
Define the data-based upper bound
\[
 U(Y,t)=\min\{1,Y+2\sqrt{Yt/N}+4t/N\}.
 \tag{R26}
\]
On the same event,
\[
 v\leq U(Y,t)\leq v+6\sqrt{vt/N}+10t/N.
 \tag{R27}
\]
For the first inequality, solving \(v-Y\leq\sqrt{2vt/N}+2t/(3N)\) bounds \(v\) by
\(Y+5t/(3N)+\sqrt{2Yt/N+7t^2/(3N^2)}\), which is below the untruncated expression in (R26). For the second, use the upper inequality in (R25), then bound \(Y\leq2v+2t/N\); the displayed constants are conservative. Truncation at one preserves both conclusions. These elementary bounds do not require continuity of \(P\).

### 7.2 The construction

Split the observations into a pilot sample of size \(\lfloor n/2\rfloor\) and a testing sample of size \(N=n-\lfloor n/2\rfloor\). Let \(M\) be a pilot sample median. Set \(h_0=N^{-1/5}\), \(h_j=2^jh_0\). Choose fixed constants \(h_{\max}\gt 0\) and an integer \(L_0\) large enough for Lemma R4, and let \(J\) be the least nonnegative integer with \(h_J\geq h_{\max}\). The fine test intervals are
\[
 I_{\xi,j,\ell}=
 [M+\xi x_*+\ell h_j,\ M+\xi x_*+(\ell+1)h_j),
 \quad \xi\in\{-1,1\},\quad
 0\leq j\leq J,\quad -L_0\leq\ell\leq L_0.
 \tag{R28}
\]
There are \(N_I=2(2L_0+1)\) intervals at each level. Use
\[
 t_j=\log\frac{100N_I(j+1)^2}{\alpha},\qquad
 d_N=\sqrt{\frac{\log(8/\alpha)}{2N}}.
 \tag{R29}
\]
For every candidate \((m,s)\in\mathbb R\times[a,1]\), require both:

1. For every bounded closed interval \(I\) with rational endpoints,
   \[
   cP_{m,s}(I)\leq\widehat P_N(I)+2d_N.
   \tag{R30}
   \]
2. For every fine interval in (R28),
   \[
   cP_{m,s}(I_{\xi,j,\ell})
      \leq U(\widehat P_N(I_{\xi,j,\ell}),t_j).
   \tag{R31}
   \]

Output the closed hull of all accepted candidate means, with a singleton fallback if none are accepted. For the finitely many small sample sizes at which \(2d_N\geq c/2\) or \(h_0\gt h_{\max}\), output \(\mathbb R\) instead. The constants in the construction depend only on the fixed model, never on the actual contamination.

There are \(O(\log n)\) fine intervals, with a constant number at each scale. The coarse condition is a mathematical confidence-set definition. No polynomial running-time or exact finite real-arithmetic implementation of its entire continuum optimization is asserted here.

### 7.3 Measurability and honesty

The sharp Dvoretzky-Kiefer-Wolfowitz inequality [M] gives
\(\sup_x|\widehat F_N(x)-F(x)|\leq d_N\) with probability at least \(1-\alpha/4\). This bounds empirical versus population mass on every interval by \(2d_N\), including arbitrary distributions with atoms, by using left limits where necessary. Conditional on the pilot sample, apply (R25) and a union bound to all fine intervals. Their total failure probability is at most
\[
 \sum_{j=0}^{J}2N_Ie^{-t_j}
 \leq \frac{\alpha}{50}\sum_{j\geq0}(j+1)^{-2}
 \lt \alpha/4.
 \tag{R32}
\]
On these two events, every true represented pair passes (R30)-(R31), because \(P\geq cP_{\mu,\sigma}\) under (R2). Thus coverage is at least \(1-\alpha/2\), and in particular (R3) holds. No accuracy property of the pilot median is needed for coverage.

For fixed data all constraints are closed in the candidate parameters. At the nontrivial sample sizes, (R30) bounds accepted means in a data-dependent compact interval: a Gaussian or exponential-power location sufficiently beyond all testing observations places a fixed mass exceeding \(2d_N/c\) in an interval containing no observations. Rational interval approximations preserve this strict inequality. The scale domain is compact. The resulting closed feasible sections and Borel graph give measurable maxima and minima; alternatively one can use compact boxes and the standard measurable maximum theorem. The strict and closed interval conventions in the two sets of constraints do not interact, since the probability bounds apply separately. Tied observations and point-mass contaminants cause no omission.

### 7.4 Pilot accuracy

There are constants \(\varepsilon_1,C_M\gt 0\) such that, uniformly in (R2) with \(\varepsilon\leq\varepsilon_1\),
\[
 |M-\mu|\leq C_M(\varepsilon+n^{-1/2})
 \tag{R33}
\]
with probability at least \(1-\alpha/4\), for all large \(n\). To see this, the clean CDF has a derivative bounded below near its median, uniformly for \(s\in[a,1]\). The contaminated CDF at \(\mu+t\) is at least \((1-\varepsilon)F_{\mu,s}(\mu+t)\), and its left limit at \(\mu-t\) is at most \((1-\varepsilon)F_{\mu,s}(\mu-t)+\varepsilon\). Taking \(t=C_M(\varepsilon+n^{-1/2})\), with \(C_M\) sufficiently large, puts these probabilities respectively above and below \(1/2\) by a fixed multiple of \(n^{-1/2}\). The two binomial tail bounds for the median then give (R33). The argument uses inequalities rather than continuity of the contaminated CDF.

### 7.5 Uniform length bound

Intersect the DKW, fine-binomial, and pilot-accuracy events. Their total failure probability is less than \(3\alpha/4\). Translate the actual mean to zero. Let
\[
 s_n=\varepsilon^{2/3}+N^{-2/5}.
 \tag{R34}
\]
We show that, for a sufficiently large fixed \(K\), no accepted candidate has \(m\geq R+Ks_n\). The negative case follows by reflection.

First use the coarse constraints. On the DKW event, any accepted candidate satisfies
\[
 cP_{m,s}(I)-P_{0,\sigma_0}(I)
 \leq \varepsilon+4d_N
 \tag{R35}
\]
for every interval, after increasing or decreasing rational approximations as needed. The clean candidate law is continuous, so these approximations do not affect its mass, and the corresponding observed interval is treated with the appropriate left or right limit. The positive-gap set is a union of at most two intervals. Thus the first part of Lemma R4 excludes all parameters outside \(\mathcal N\) for sufficiently small fixed \(\varepsilon_0\) and all \(n\geq n_0\).

Inside \(\mathcal N\), Lemma R4 gives \(H\geq c_0Ks_n\). Its positive core has width proportional to \(\sqrt H\), height at least \(c_0H\), and center within a constant times \(\sqrt H\) of \(x_*\). By (R33), the pilot displacement is also at most a constant times \(\sqrt H\): use \(\varepsilon\leq s_n^{3/2}\), \(n^{-1/2}=o(N^{-1/5})\), and make \(n_0\) large. Choose a dyadic level with
\[
 c_3\sqrt H\leq h_j\leq c_4\sqrt H,
 \tag{R36}
\]
where \(c_3,c_4\gt 0\) are fixed and sufficiently small. Such a level exists once \(K\) makes the required width at least \(h_0\); the choice of \(h_{\max}\) covers the fixed local upper bound \(H_0\). Taking \(L_0\) sufficiently large, one grid interval at that level lies entirely inside the core.

For this fine interval \(I\), (R23) gives
\[
 cP_{m,s}(I)-P(I)
 \geq c_5H^{3/2}-\varepsilon
 \geq c_6H^{3/2},
 \qquad
 P(I)\leq C h_j+\varepsilon\leq C' h_j .
 \tag{R37}
\]
The second inequality in the first line follows by increasing \(K\), since \(H\geq c_0K\varepsilon^{2/3}\). The clean density is uniformly bounded above; for the last inequality use \(\varepsilon=O(H^{3/2})=O(h_j^3)\) and the fixed small scale range.

By (R27), acceptance would imply that the first quantity in (R37) is at most
\[
 C_6\sqrt{h_jt_j/N}+C_7t_j/N.
 \tag{R38}
\]
This is smaller than \(c_6H^{3/2}\), uniformly over the chosen scales, when \(K\) is sufficiently large. Here is the uniform comparison, which removes a possible logarithmic loss. Since \(h_j=2^jN^{-1/5}\),
\[
 \frac{h_j^3}{\sqrt{h_jt_j/N}}
   =\frac{2^{5j/2}}{\sqrt{t_j}},\qquad
 \frac{h_j^3}{t_j/N}
   =\frac{2^{3j}N^{2/5}}{t_j}.
 \tag{R39}
\]
The first ratio tends to infinity with \(j\), and the second does so uniformly in \(N\geq1\). Moreover (R36) and \(H\geq c_0K N^{-2/5}\) force \(2^j\geq c_8\sqrt K\). Thus all the selected levels are above a fixed \(j_K\) tending to infinity with \(K\). Since \(t_j\) grows only as a constant plus \(2\log(j+1)\), both ratios uniformly exceed any required fixed constants for large \(K\). This proves the contradiction with (R31).

All accepted means therefore lie in \([-R-Ks_n,R+Ks_n]\) on an event of probability at least \(1-\alpha\), uniformly over every actual contaminant. Scaling back by \(b\), and noting \(N\asymp n\), proves the upper bound in (R7).

## 8. A general local contact calculation

The source of the two distinct powers can be isolated without claiming a universal confidence-interval theorem for arbitrary models.

**Proposition R5 (contact of order \(k\)).** Let \(f\) be a probability density that is positive and continuous at \(x_0\), and let subdensities \(g_t\) have fixed mass \(c\lt 1\), with \(g_0\leq f\). Suppose \(A,B,k\gt 0\),
\[
 \log(g_t(x)/f(x))
   =At-B|x-x_0|^k+o(t+|x-x_0|^k)
 \tag{R40}
\]
uniformly locally, and every positive-log-ratio point lies in
\(|x-x_0|\leq C t^{1/k}\) for all small \(t\gt 0\).
Then
\[
 \int(g_t-f)_+
 \sim f(x_0)A^{1+1/k}B^{-1/k}
       \frac{2k}{k+1}\,t^{1+1/k},
 \tag{R41}
\]
and
\[
 \inf_{Q\geq g_t\,dx}H^2(f\,dx,Q)
 \sim f(x_0)A^{2+1/k}B^{-1/k}
       \frac{k^2}{(k+1)(2k+1)}\,t^{2+1/k}.
 \tag{R42}
\]
The infimum is over probability measures. The localization hypothesis is essential; a local Taylor expansion alone would not exclude another violation region.

**Proof.** Rescale \(x-x_0=(At/B)^{1/k}y\). The positive region is uniformly bounded in the new coordinates, its log ratio divided by \(t\) converges uniformly to \(A(1-|y|^k)\), and its limiting boundary has Lebesgue measure zero. Dominated convergence gives (R41). For the squared-root integrand use \((e^{z/2}-1)^2=z^2/4+o(z^2)\). The integral of \((1-|y|^k)^2/4\) on \([-1,1]\) is \(k^2/((k+1)(2k+1))\). Lemma R3 supplies the matching upper bound because \(J_t^2=O(t^{2+2/k})=o(t^{2+1/k})\). \(\square\)

With suitable opposed alternatives and a target displacement proportional to \(t\), these costs yield lower-bound scales \(\varepsilon^{k/(k+1)}\) and \(n^{-k/(2k+1)}\). A matching upper procedure must still be proved in each statistical model. Sections 3-7 provide that missing verification for the entire family (R1), where every relevant extremal contact is quadratic. For multiple isolated contacts, the corresponding local constants add when they have the same order; if their orders differ, the smallest resulting power of \(t\) dominates.

## 9. Scope, preservation, and reproducibility

The theorem concerns iid samples, a known fixed shape, a fixed positive contamination ceiling, a fixed nondegenerate scale interval, and a fixed error probability. It does not identify the exact coefficient multiplying \(n^{-2/5}\) in minimax interval length. Formula (R17) is an exact local information coefficient, which is a different assertion.

Earlier Gaussian results on shrinking deterministic scale windows, exact known-scale population frontiers, and local endpoint or scale-transition optimizers remain valid within their stated ranges. The present fixed-window theorem adds a finite-sample resolution question; it does not replace those results or claim that the global unequal-scale population optimizer has been solved at every nonzero contamination level. Those full earlier arguments are retained separately with exact source versions. No empirical finite grid is used as a proof of a universal theorem.

Numerical checks accompany the local mass and Hellinger constants for several shapes and both interior and constrained optimal scales. They are floating-point diagnostics. The universal conclusions rest on the proofs above.

## References for Part I

[LG] Y. Luo and C. Gao. Adaptive Robust Confidence Intervals. The Annals of Statistics 54(3), 1128-1152, 2026. DOI: https://doi.org/10.1214/25-AOS2574. Mathematical comparisons use the accessible author version https://arxiv.org/html/2410.22647v2 (3 June 2025), especially Sections 3, 5, 6.5 and Appendix E.6. The final journal text was not available for full comparison.

[A] T. B. Armstrong. Weighted KS statistics for inference on conditional moment inequalities. Journal of Econometrics 181(2), 92-116, 2014. Accessible author manuscript: https://tbarmstr.github.io/files/2013/12/ks_sd_weight.pdf. The weighting and contact-rate principles are prior work.

[AC] T. B. Armstrong and H. P. Chan. Multiscale adaptive inference on conditional moment inequalities. Accessible author manuscript https://arxiv.org/html/1212.5729v3; version 3, 8 December 2015. Theorem 4.1 and Appendix E treat multiscale detection rates, including \((\log n/n)^{2/5}\) in the one-dimensional quadratic-contact specialization.

[M] P. Massart. The tight constant in the Dvoretzky-Kiefer-Wolfowitz inequality. The Annals of Probability 18(3), 1269-1283, 1990. DOI: https://doi.org/10.1214/aop/1176990746. We use its classical distribution-free form \(\Pr(\sup_x|\widehat F_N(x)-F(x)|\gt d)\leq2e^{-2Nd^2}\).


## Part II. An imperfect independent scale reference

## Abstract

We study honest confidence intervals for a location parameter when a contaminated main sample is accompanied by an independent reference sample that shares the unknown scale and has a known center. Both samples may contain arbitrary Huber contamination. The main contamination proportion is unknown below a fixed ceiling; the reference contamination proportion is unknown below a specified, possibly vanishing ceiling. For every fixed exponential-power shape \(p\gt 1\), we prove matching minimax length bounds throughout all joint sequences of main sample size, reference sample size, and vanishing contamination levels. If \(L\) is the smaller of the logarithms of the main sample size and the reciprocal actual main contamination, the optimal length has order \(L^{-(p-1)/p}+(\eta+m^{-1/2})^{(p-1)/p}\), where \(m\) is the reference sample size and \(\eta\) its contamination ceiling. The lower bound holds even when the reference observations are actually clean. A single finite-sample honest interval attains the upper bound without knowing either actual contamination proportion. Its construction combines a reference quantile interval with a two-dimensional polygon obtained from simultaneous relative empirical tail bounds. Recovery of the known-scale adaptive order requires and is guaranteed by a reference sample size of order at least \(L^2\) and a reference contamination ceiling of order at most \(L^{-1}\). These resource thresholds are independent of the exponential-power shape.

## 1. The joint experiment

Fix a shape \(p\gt 1\), a main contamination ceiling \(e\in(0,1/2)\), and a confidence error \(\alpha\in(0,1/4)\). Set

\[
c=1-e,\qquad k=-\log c,\qquad a=\frac{p-1}{p}.
\tag{C1}
\]

All logarithms are natural. Let

\[
f_p(x)=Z_p^{-1}\exp(-|x|^p/p),\qquad
Z_p=2p^{1/p-1}\Gamma(1/p),
\]
\[
f_{\mu,\sigma}(x)=\sigma^{-1}f_p((x-\mu)/\sigma),
\tag{C2}
\]

and write \(F_p\) for the distribution function of \(f_p\). The parameter of interest is \(\mu\in\mathbb R\). The unknown scale satisfies \(\sigma\in[1,2]\). A different fixed compact scale interval with distinct positive endpoints leads to the same orders, with constants depending on that interval.

The two samples are independent. Within each sample, the observations are independent and identically distributed:

\[
X_1,\ldots,X_n\sim P_{\varepsilon,\mu,\sigma,Q}
  =(1-\varepsilon)F_{\mu,\sigma}+\varepsilon Q,
\]
\[
Y_1,\ldots,Y_m\sim H_{\zeta,\sigma,R}
  =(1-\zeta)F_{0,\sigma}+\zeta R.
\tag{C3}
\]

Here \(0\le\varepsilon\le e\), \(0\le\zeta\le\eta\lt 1/2\), and \(Q,R\) are arbitrary Borel probability measures. In particular, contaminants may have atoms. The reference contamination ceiling \(\eta\) is specified by the experiment and may vary with \(n,m\). The reference center is known to be zero. Reference observations therefore provide information about scale without directly revealing the target location.

Let \(\mathcal H_{n,m,\eta}\) be the class of measurable interval procedures \(C=C(X^n,Y^m,U)\), where \(U\) is optional independent randomization with the same law in every experiment, such that

\[
\inf_{\substack{0\le\varepsilon\le e,\;0\le\zeta\le\eta,\;
\mu\in\mathbb R,\;\sigma\in[1,2],\;Q,R}}
\Pr_{\varepsilon,\mu,\sigma,Q;\zeta,R}\{\mu\in C\}
\ge1-\alpha.
\tag{C4}
\]

Empty or unbounded intervals are allowed, with their usual extended nonnegative lengths. For a prescribed actual main contamination proportion \(\varepsilon\), define

\[
\begin{split}
r^0_{n,m,\eta}(\varepsilon)
=\inf_{C\in\mathcal H_{n,m,\eta}}\inf\bigl\{r\ge0:
\sup_{\mu,\sigma,Q}
\Pr_{\varepsilon,\mu,\sigma,Q;0}\{|C|\gt r\}\le\alpha\bigr\},
\end{split}
\tag{C5}
\]

where the reference sample in (C5) is exactly \(F_{0,\sigma}^{\otimes m}\). Also define

\[
\begin{split}
r^{\rm all}_{n,m,\eta}(\varepsilon)
=\inf_{C\in\mathcal H_{n,m,\eta}}\inf\bigl\{r\ge0:
\sup_{\mu,\sigma,Q,\;0\le\zeta\le\eta,\;R}
\Pr_{\varepsilon,\mu,\sigma,Q;\zeta,R}\{|C|\gt r\}\le\alpha\bigr\}.
\end{split}
\tag{C6}
\]

The scale supremum in both definitions is over \([1,2]\). These are upper-quantile length criteria, not expected lengths. The coverage requirement in (C4) is the same for both risks. In particular, evaluating length under a clean reference sample does not exempt a procedure from honesty under contaminated reference samples.

### Theorem 1. Joint calibration resource law

Consider any sequence of experiments with

\[
n\longrightarrow\infty,\qquad m\longrightarrow\infty,
\qquad\varepsilon\longrightarrow0,\qquad\eta\longrightarrow0.
\tag{C7}
\]

Set \(\log(1/0)=\infty\), and put

\[
L=\min\{\log n,\log(1/\varepsilon)\},\qquad
\Delta=\eta+m^{-1/2},\qquad
\rho=L^{-a}+\Delta^a.
\tag{C8}
\]

There are constants \(0\lt A_1\le A_2\lt \infty\), depending only on \(p,e,\alpha\), such that eventually along every sequence (C7),

\[
A_1\rho\ \le\ r^0_{n,m,\eta}(\varepsilon)
\ \le\ r^{\rm all}_{n,m,\eta}(\varepsilon)
\ \le\ A_2\rho.
\tag{C9}
\]

The constants are independent of the sequences; the index from which the inequalities hold may depend on them. One procedure, defined below for every \(n,m,\eta\), satisfies finite-sample honesty and attains the upper bound for all such sequences. It does not use the actual \(\varepsilon\), its rate of decay, or the actual \(\zeta\).

The theorem determines the order of the minimax length. It does not identify a sharp multiplicative constant at fixed confidence.

### Relation to known-scale adaptive inference

Luo and Gao [1] establish the known-scale adaptation cost for Gaussian and more general location families, including generalized Gaussian densities. They also show an obstruction when Gaussian scale is unknown. The known-scale term \(L^{-a}\) in (C9) belongs to that earlier theory. The present experiment adds an imperfect reference sample and determines its necessary and sufficient sample size and contamination tolerance. Sections 2–7 give a self-contained proof of the joint result, including a direct verification of the known-scale lower order used here.

## 2. Elementary probability bounds

We first record the concentration facts used in the construction.

### Lemma 2. Binomial bounds

Let \(B_1,\ldots,B_N\) be independent Bernoulli variables with success probability \(r\), and let \(\overline B=N^{-1}\sum_i B_i\). For every \(t\gt 0\),

\[
\Pr\{\overline B-r\ge t\}\le e^{-2Nt^2},\qquad
\Pr\{\overline B-r\le-t\}\le e^{-2Nt^2}.
\tag{C10}
\]

For every \(\lambda\gt 0\),

\[
\Pr\{\overline B\lt r-\sqrt{2r\lambda/N}\}\le e^{-\lambda}.
\tag{C11}
\]

**Proof.** For one Bernoulli variable, let \(K(v)=\log\mathbb E e^{vB_1}\). Under exponential tilting its second derivative is the variance of a Bernoulli variable, and is therefore at most \(1/4\). Since \(K(0)=0\) and \(K'(0)=r\), integration gives \(K(v)-vr\le v^2/8\) for every real \(v\). Exponential Markov and the choices \(v=4t\) or \(v=-4t\) give (C10).

For (C11), the assertion is automatic if the displayed lower threshold is nonpositive, or if \(r=0\). Otherwise write \(d=\sqrt{2\lambda/(Nr)}\in(0,1)\). For \(v\gt 0\),

\[
\mathbb E e^{-v\sum B_i}
=(1-r+re^{-v})^N\le\exp\{Nr(e^{-v}-1)\}.
\]

Exponential Markov with \(v=-\log(1-d)\) gives a bound

\[
\exp\{-Nr[d+(1-d)\log(1-d)]\}\le e^{-Nrd^2/2}.
\]

The last inequality follows because the derivative of \(d+(1-d)\log(1-d)-d^2/2\) is \(-\log(1-d)-d\ge0\), and its value at zero is zero. This proves (C11). \(\square\)

### Lemma 3. A simultaneous relative half-line band

For \(\beta\in(0,1)\), define

\[
\lambda_n=\log\frac{2(n+1)}\beta,\qquad
U_n(y)=\min\left\{1,
\left(\sqrt{y+1/n}+\sqrt{2\lambda_n/n}\right)^2\right\}.
\tag{C12}
\]

For independent observations from any Borel probability measure \(P\) on \(\mathbb R\), set

\[
L_n(x)=\frac1n\sum_{i=1}^n\mathbf 1\{X_i\lt x\},\qquad
R_n(x)=\frac1n\sum_{i=1}^n\mathbf 1\{X_i\gt x\}.
\]

Then with probability at least \(1-\beta\), simultaneously for every \(x\in\mathbb R\),

\[
P(( -\infty,x))\le U_n(L_n(x)),\qquad
P((x,\infty))\le U_n(R_n(x)).
\tag{C13}
\]

**Proof.** Let \(F\) be the distribution function of \(P\). Realize \(X_i=F^{-1}(V_i)\), where \(V_i\) are independent uniform variables and \(F^{-1}\) is the generalized quantile. For each grid value \(r=j/n\), \(j=0,\ldots,n\), form the empirical frequencies of the two events \(V_i\le r\) and \(V_i\gt 1-r\). Each frequency has a binomial distribution with success probability \(r\). By (C11) and a union bound over the \(2(n+1)\) events, with probability at least \(1-\beta\), every such empirical frequency \(Y_r\) satisfies

\[
Y_r\ge r-\sqrt{2r\lambda_n/n}.
\tag{C14}
\]

Fix any \(x\), and let \(v=P(X\lt x)=F(x-)\). If \(v=0\), the first bound in (C13) is immediate. Otherwise choose a grid point \(r\) with \(0\le r\lt v\le r+1/n\). The strict inequality ensures \(\{V_i\le r\}\subseteq\{X_i\lt x\}\), even when \(P\) has atoms. Thus its empirical frequency is at most \(y=L_n(x)\). On (C14),

\[
r-y\le\sqrt{2r\lambda_n/n}
\quad\Longrightarrow\quad
r\le(\sqrt y+\sqrt{2\lambda_n/n})^2.
\]

For the implication, if \(\sqrt r\gt \sqrt y+\sqrt{2\lambda_n/n}\), direct expansion contradicts the preceding inequality. It follows that

\[
v\le(\sqrt y+\sqrt{2\lambda_n/n})^2+1/n
\le(\sqrt{y+1/n}+\sqrt{2\lambda_n/n})^2.
\]

For the right tail use \(v=P(X\gt x)=1-F(x)\), the same grid choice, and \(\{V_i\gt 1-r\}\subseteq\{X_i\gt x\}\). This proves the second bound. Both are implied by the single finite grid event (C14), so there is no uncountable union. Capping at one preserves the inequalities. \(\square\)

## 3. An honest scale interval from the reference sample

Write \(G(t)=\Pr_{f_p}\{|Z|\le t\}\) for \(t\ge0\). On \((0,\infty)\), \(G\) is strictly increasing and has a continuous positive derivative. In the remainder of the construction set

\[
\beta=\alpha/2,\qquad
t_m=\sqrt{\frac{\log(2/\beta)}{2m}},\qquad
q_- =\frac{1/2-\eta-t_m}{1-\eta},\qquad
q_+ =\frac{1/2+t_m}{1-\eta}.
\tag{C15}
\]

If \(0\lt q_-\lt q_+\lt 1\) fails, define \(S(Y)=[1,2]\). Otherwise let \(W\) be the \(\lceil m/2\rceil\)-th order statistic of \(|Y_1|,\ldots,|Y_m|\), and define

\[
S(Y)=\left[\frac{W}{G^{-1}(q_+)},
            \frac{W}{G^{-1}(q_-)}\right]\cap[1,2].
\tag{C16}
\]

This is allowed to be empty.

### Lemma 4. Uniform reference coverage and relative width

For every reference distribution in (C3),

\[
\Pr\{\sigma\in S(Y)\}\ge1-\beta.
\tag{C17}
\]

Under the limits \(m\to\infty\), \(\eta\to0\), there is an event \(E_{\rm cal}\) with probability at least \(1-\beta\), uniformly over \(\sigma,\zeta,R\), on which \(S(Y)\ne\varnothing\), \(\sigma\in S(Y)\), and

\[
\min S(Y)\ge\sigma(1-C\Delta),\qquad
\max S(Y)\le\sigma(1+C\Delta),
\tag{C18}
\]

where \(\Delta=\eta+m^{-1/2}\) and \(C\) depends only on \(p,\alpha\).

**Proof.** When the quantile probabilities in (C15) are invalid, (C17) holds by definition. Otherwise put

\[
v_-=\sigma G^{-1}(q_-),\qquad
v_+=\sigma G^{-1}(q_+).
\]

Let \(H\) be the distribution function of \(|Y|\). Because the clean distribution is continuous, the reference contamination bound implies both

\[
H(v_-)\le(1-\eta)G(v_-/\sigma)+\eta=1/2-t_m,
\]
\[
H(v_+)\ge(1-\eta)G(v_+/\sigma)=1/2+t_m.
\tag{C19}
\]

Indeed the upper mixture bound is maximized over \(\zeta\le\eta\) at \(\eta\), and the lower bound follows from \(1-\zeta\ge1-\eta\).

If \(W\lt v_-\), at least \(\lceil m/2\rceil\) observations satisfy \(|Y_i|\lt v_-\). Their success probability is at most \(H(v_-)\le1/2-t_m\). By (C10) this event has probability at most \(e^{-2mt_m^2}\). If \(W\gt v_+\), at most \(\lceil m/2\rceil-1\lt m/2\) observations satisfy \(|Y_i|\le v_+\). Their success probability is at least \(1/2+t_m\), so the same bound applies. Hence

\[
\Pr\{v_-\le W\le v_+\}\ge1-2e^{-2mt_m^2}=1-\beta.
\tag{C20}
\]

The use of strict and nonstrict comparisons in these two events permits arbitrary atoms in \(R\). On the event in (C20), (C16) contains \(\sigma\), proving (C17).

For the width, eventually \(q_-,q_+\) belong to a fixed compact subinterval of \((0,1)\) around \(1/2\), and \(q_+-q_-=O(\Delta)\). The inverse function \(G^{-1}\) has a bounded derivative and a positive lower bound there. If \(b_-=G^{-1}(q_-)\) and \(b_+=G^{-1}(q_+)\), this gives

\[
\frac{b_-}{b_+}\ge1-C\Delta,\qquad
\frac{b_+}{b_-}\le1+C\Delta.
\]

On (C20), \(\sigma b_-\le W\le\sigma b_+\). Substitution into (C16), followed by intersection with \([1,2]\), proves (C18). \(\square\)

## 4. A single interval without contamination tuning

Use \(U_n\) from (C12) with \(\beta=\alpha/2\). For the observed reference interval \(S(Y)\), define

\[
\begin{split}
\mathcal A(X,Y)=\{(u,s):\;&s\in S(Y),\quad
cF_p((x-u)/s)\le U_n(L_n(x)),\\
&c[1-F_p((x-u)/s)]\le U_n(R_n(x))
\quad\text{for every }x\in\mathbb R\}.
\end{split}
\tag{C21}
\]

The interval procedure is as follows. If \(S(Y)\) is empty, output the singleton containing the sample median of \(X\). If \(S(Y)\) is nonempty and \(U_n(0)\ge c\), output \(\mathbb R\). Otherwise output the projection of \(\mathcal A(X,Y)\) onto the \(u\)-axis when that set is nonempty, and the same singleton fallback when it is empty.

### Proposition 5. Finite construction and honesty

The procedure is measurable, belongs to \(\mathcal H_{n,m,\eta}\), and is specified by at most \(2n+2\) linear inequalities in two real variables whenever its nontrivial polygon branch is used.

**Proof.** Write \(X_{(1)}\le\cdots\le X_{(n)}\), with ties retained, and set

\[
\ell_i=U_n((i-1)/n)/c,\qquad
r_i=U_n((n-i)/n)/c.
\]

The set in (C21) is exactly the intersection of \(s\in S(Y)\) with

\[
\begin{array}{ll}
u+sF_p^{-1}(\ell_i)\ge X_{(i)},&\ell_i\lt 1,\\
u-sF_p^{-1}(r_i)\le X_{(i)},&r_i\lt 1.
\end{array}
\tag{C22}
\]

Ratios at least one impose no constraint, and all retained ratios are strictly positive. For distinct data values, a strict empirical left count stays constant between observations, while the corresponding model probability increases in the threshold; its strongest bound is at the next data value. The analogous right bound is strongest at the preceding value. For a tied block \(X_{(j)}=\cdots=X_{(k)}\), the strongest left inequality is \(i=j\), and the strongest right inequality is \(i=k\). The other inequalities are redundant by monotonicity of \(U_n\) and \(F_p^{-1}\). Symmetry of \(f_p\) gives the displayed right-quantile form. This proves (C22).

When \(U_n(0)\lt c\), the extreme-data inequalities bound \(u\) uniformly over the compact scale strip. Thus the feasible polygon is empty or compact, and its projection is a compact interval. Its endpoints can be calculated by enumerating intersections of nonparallel boundary lines and retaining the feasible vertices. This also handles lower-dimensional compact polygons. All coefficients of the main inequalities are deterministic, while their right sides and the two scale endpoints are measurable functions of the observations. The finite enumeration, feasibility tests, and fallback rules are measurable. The description is in real arithmetic; no exact rational bit-complexity assertion for arbitrary real observations is needed.

For honesty, let \(E_{\rm band}\) be the event in Lemma 3. Under the main model, \(c\le1-\varepsilon\), so the true main law dominates \(cF_{\mu,\sigma}\) on every measurable set. On \(E_{\rm band}\), the two inequalities in (C21) therefore hold at \((u,s)=(\mu,\sigma)\). By Lemma 4, the reference interval contains \(\sigma\) with probability at least \(1-\beta\). On the intersection of these two events, the true location belongs to the output interval, including the small-sample branch. A union bound gives coverage at least \(1-2\beta=1-\alpha\). \(\square\)

The construction uses the declared design quantities \(p,e,\alpha,n,m,\eta\), but neither actual contamination proportion.

## 5. The uniform length upper bound

We prove the upper inequality of Theorem 1. The events used for coverage and for length are different. Coverage used the reference event and the simultaneous main band. For length we use the reference event and a concentration event at two fixed true thresholds. We do **not** also intersect with the simultaneous band event.

### Lemma 6. Exponential-power tails and inverse tails

Let \(S_p(z)=1-F_p(z)\). As \(z\to\infty\),

\[
S_p(z)\sim Z_p^{-1}z^{1-p}e^{-z^p/p},\qquad
\frac{f_p(z)}{S_p(z)}\sim z^{p-1}.
\tag{C23}
\]

If \(z\to\infty\), \(w/S_p(z)\to1\), and \(z'\) is defined by \(S_p(z')=w/c\), then

\[
z'/z\longrightarrow1,\qquad
z^{p-1}(z-z')\longrightarrow k.
\tag{C24}
\]

**Proof.** The ratio of the derivatives of \(S_p(z)\) and \(Z_p^{-1}z^{1-p}e^{-z^p/p}\) tends to one; both functions tend to zero. L'Hopital's rule proves the first statement of (C23), and division gives the second. Taking logarithms yields

\[
\log S_p(z)=-z^p/p-(p-1)\log z-\log Z_p+o(1).
\]

The ratio condition \(S_p(z')/S_p(z)\to1/c\) first implies \(z'/z\to1\). Apply the mean value theorem to \(\log S_p\) between \(z'\) and \(z\), and use its derivative \(-f_p/S_p\) and (C23). The difference of the two log tails tends to \(k\), proving (C24). \(\square\)

For the analysis of an arbitrary sequence in Theorem 1, choose

\[
z=\min\{(pL/4)^{1/p},\Delta^{-1/p}\},\qquad
\pi=S_p(z).
\tag{C25}
\]

This threshold is a proof device and is not used by the interval procedure. Since \(L\to\infty\) and \(\Delta\to0\), we have \(z\to\infty\). Also \(z^p/p\le L/4\). Formula (C23) therefore implies

\[
\varepsilon/\pi\longrightarrow0,\qquad
\lambda_n/(n\pi)\longrightarrow0.
\tag{C26}
\]

For clarity, \(\log\pi\ge-L/4-O(\log L)\). When \(\varepsilon\gt 0\), this bounds \(\varepsilon/\pi\) by \(\exp\{-\log(1/\varepsilon)+L/4+O(\log L)\}\to0\); when \(\varepsilon=0\), the assertion is immediate. Similarly \(\log(n\pi)\ge(3/4)\log n-O(\log\log n)\), which proves the second assertion.

Fix any actual \(\mu,\sigma,Q\). At the two deterministic thresholds

\[
x_-=\mu-\sigma z,\qquad x_+=\mu+\sigma z,
\]

the corresponding main tail probabilities are at most \(v=\pi+\varepsilon\). A Bernoulli average has variance at most \(v/n\). With

\[
d_n=\sqrt{\frac{2v}{n\beta}},
\]

Chebyshev's inequality and a union bound give an event \(E_{\rm tail}\), of probability at least \(1-\beta\), on which

\[
L_n(x_-)\le v+d_n,\qquad R_n(x_+)\le v+d_n.
\tag{C27}
\]

This estimate is uniform in \(\mu,\sigma,Q\), including contaminants with mass at the thresholds. Define the deterministic number

\[
w_n=\left(\sqrt{v+d_n+1/n}+\sqrt{2\lambda_n/n}\right)^2.
\tag{C28}
\]

The conditions (C26) imply \(w_n/\pi\to1\). In particular \(w_n\lt c/2\) eventually. Let \(z'\gt 0\) be defined by \(S_p(z')=w_n/c\). On \(E_{\rm tail}\), every accepted pair \((u,s)\) in (C21) satisfies

\[
\mu-\sigma z+s z'\le u\le\mu+\sigma z-s z'.
\tag{C29}
\]

These are consequences of the defining inequalities of the polygon, independent of whether \(E_{\rm band}\) occurs.

On \(E_{\rm cal}\cap E_{\rm tail}\), Lemma 4 and (C29) give, for all sufficiently large indices,

\[
|C|\le2\sigma\{z-(1-C\Delta)z'\}
\le C'\{\Delta z+z^{1-p}\}.
\tag{C30}
\]

The last step uses (C24) and \(1\le\sigma\le2\). If the polygon is empty, its fallback has length zero and obeys the same bound. The whole-line branch is absent eventually because \(U_n(0)\to0\lt c\).

If the first term realizes the minimum in (C25), then \(\Delta L\le4/p\), and both terms on the right of (C30) are \(O(L^{-a})\). If the second term realizes it, they are both \(O(\Delta^a)\). Hence

\[
|C|\le A_2\{L^{-a}+\Delta^a\}
\tag{C31}
\]

on an event of probability at least \(1-2\beta=1-\alpha\). This event consists only of the reference event, with failure at most \(\alpha/2\), and the two-threshold main event, whose combined failure is at most \(\alpha/2\). All bounds are uniform over both contamination distributions and every actual reference contamination \(\zeta\le\eta\). This proves the upper inequality in (C9).

## 6. Exact location-scale overlap

The lower bounds use the following explicit domination geometry.

### Lemma 7. Density domination for every \(p\gt 1\)

For \(0\lt s\lt 1\) and \(h\in\mathbb R\),

\[
\sup_x\log\frac{f_{h,s}(x)}{f_{0,1}(x)}
=-\log s+\frac{|h|^p}{p(1-s^{p/(p-1)})^{p-1}}.
\tag{C32}
\]

Consequently \(cf_{h,s}\le f_{0,1}\) everywhere if and only if \(s\ge c\) and

\[
|h|\le R_p(s):=
\left\{p(1-s^{p/(p-1)})^{p-1}\log(s/c)\right\}^{1/p}.
\tag{C33}
\]

At \(s=c\), the only permissible shift is zero. As \(\delta\downarrow0\),

\[
R_p(1-\delta)\sim B_p\delta^a,\qquad
B_p=\left\{p\left(\frac p{p-1}\right)^{p-1}k\right\}^{1/p}\gt 0.
\tag{C34}
\]

**Proof.** By reflection it suffices to consider \(h\gt 0\). Apart from \(-\log s\), the log likelihood ratio equals

\[
\frac1p\{|x|^p-s^{-p}|x-h|^p\}.
\]

It is strictly increasing on \(( -\infty,h]\). On \((h,\infty)\), its unique critical point solves \(x-h=s^{p/(p-1)}x\), and is therefore \(x=h/(1-s^{p/(p-1)})\). The expression tends to minus infinity in both tails, so this is its global maximum. Substitution proves (C32). The case \(h=0\) is immediate. Rearranging \(\log c+\sup\log(f_{h,s}/f_{0,1})\le0\) gives (C33), including \(s\ge c\). Finally,

\[
1-(1-\delta)^{p/(p-1)}=\frac p{p-1}\delta+O(\delta^2),
\qquad
\log((1-\delta)/c)=k+O(\delta),
\]

which proves (C34). \(\square\)

Whenever (C33) holds, the density \(f_{0,1}\) has two simultaneous contamination representations with means \(h\) and \(-h\), common scale \(s\), and contamination proportion \(e\). Their contaminant densities are

\[
\frac{f_{0,1}-cf_{h,s}}e,
\qquad
\frac{f_{0,1}-cf_{-h,s}}e.
\tag{C35}
\]

Nonnegativity follows from domination, and each density integrates to one.

We also record the exact affinity between two centered reference scale laws.

### Lemma 8. Reference scale affinity

For \(s\gt 0\),

\[
\int\sqrt{f_{0,1}(x)f_{0,s}(x)}\,dx
=\left(\frac{2s^{p/2}}{1+s^p}\right)^{1/p}
=\left[\cosh\left(\frac p2\log s\right)\right]^{-1/p}.
\tag{C36}
\]

If this affinity is denoted by \(A_p(s)\), then

\[
\operatorname{TV}(F_{0,1}^{\otimes m},F_{0,s}^{\otimes m})
\le\sqrt{1-A_p(s)^{2m}}.
\tag{C37}
\]

In particular, for \(s=1-d/\sqrt m\) with fixed \(d\gt 0\),

\[
\limsup_{m\to\infty}\operatorname{TV}(F_{0,1}^{\otimes m},F_{0,s}^{\otimes m})
\le\sqrt{1-e^{-pd^2/4}}.
\tag{C38}
\]

**Proof.** Integrating the square root of the two densities in (C2), and changing variables in the exponential-power integral, gives

\[
s^{-1/2}\left(\frac{1+s^{-p}}2\right)^{-1/p},
\]

which is (C36). For densities \(g,h\) of unit mass with affinity \(A\), Cauchy–Schwarz gives

\[
\operatorname{TV}(g,h)
=\frac12\int|\sqrt g-\sqrt h|(\sqrt g+\sqrt h)
\le\sqrt{1-A^2}.
\]

Affinities multiply under independent products, yielding (C37). Finally \(\log\cosh t=t^2/2+O(t^4)\) and \(\log(1-d/\sqrt m)=-d/\sqrt m+O(m^{-1})\). Thus \(A_p(s)^{2m}\to e^{-pd^2/4}\). \(\square\)

## 7. Three unavoidable lower bounds

All constructions can be placed at baseline scale \(\sigma_0=3/2\). We describe them in standardized coordinates and multiply means and scales by \(\sigma_0\). Small downward scale perturbations then remain within \([1,2]\). The target reference sample is always exactly clean.

For the strict quantile criterion, an event \(|C|\ge d\) of probability strictly greater than \(\alpha\) rules out every length threshold \(r\lt d\). It therefore proves a lower bound \(r^0_{n,m,\eta}(\varepsilon)\ge d\), regardless of whether the infimum in (C5) is attained.

### 7.1. The reference contamination ceiling

Suppose \(\eta\gt 0\) is sufficiently small, and set \(s=1-\eta\), \(h=R_p(s)\). Centered densities obey

\[
(1-\eta)f_{0,s}\le f_{0,1}
\tag{C39}
\]

because \(f_{0,s}/f_{0,1}\) is maximized at zero with value \(1/s\). Thus the clean reference law \(F_{0,1}\) is also a reference-contaminated law with clean scale \(s\), contamination proportion \(\eta\), and contaminant density

\[
\frac{f_{0,1}-(1-\eta)f_{0,s}}\eta.
\]

At the same time, Lemma 7 gives the two main representations (C35), with clean component means \(\pm h\) and the same scale \(s\). Consequently the two alternative full experiments have exactly the same observed joint law as the baseline with clean main and reference populations. The baseline clean main law is allowed at every prescribed actual \(\varepsilon\), by taking its main contaminant equal to its clean component.

Honesty at the two alternatives forces simultaneous inclusion of \(\sigma_0h\) and \(-\sigma_0h\) with probability at least \(1-2\alpha\gt \alpha\) under that common joint law. Therefore

\[
r^0_{n,m,\eta}(\varepsilon)
\ge2\sigma_0R_p(1-\eta)
\ge A_\eta\eta^a
\tag{C40}
\]

eventually, by (C34). If \(\eta=0\), this particular lower term is zero. This is an exact identification argument and is unaffected by the sizes of either sample.

### 7.2. The finite reference sample

Fix a small \(d\gt 0\), put \(s=1-d/\sqrt m\), and take \(h=R_p(s)\). Use the same clean observed main law as in (C35). Under both alternatives the reference sample is now clean at scale \(s\), so the two alternative full joint laws coincide with each other. The baseline reference law has scale one. Their main factors are identical, so the total variation between their observed joint laws equals that between the reference factors.

Choose \(d\) small enough that the bound on the right of (C38) is strictly less than \(1-3\alpha\). For all sufficiently large \(m\), the total variation is bounded by a fixed \(\tau\lt 1-3\alpha\). Under the common alternative law, honesty implies simultaneous inclusion of the two alternative means with probability at least \(1-2\alpha\). Transfer this one intersection event to the baseline law. Its probability is at least \(1-2\alpha-\tau\gt \alpha\). Hence

\[
r^0_{n,m,\eta}(\varepsilon)
\ge2\sigma_0R_p(1-d/\sqrt m)
\ge A_m m^{-a/2}.
\tag{C41}
\]

The alternatives use zero reference contamination and are therefore allowed for every \(\eta\ge0\). Adding the same randomization kernel cannot increase total variation, so the argument covers randomized procedures.

### 7.3. The main-sample adaptation term

Keep all reference and component scales equal; the reference sample then carries no information distinguishing the main alternatives. We give a direct lower argument for the order \(L^{-a}\).

Choose a fixed \(T\gt 0\) with \(\gamma=T^p/p\gt 1\), and a fixed \(H\gt 0\) small enough that \(HT^{p-1}\lt k/4\). Let

\[
h=HL^{-a},\qquad f_+=f_{h,1},\qquad f_-=f_{-h,1},\qquad f_0=f_{0,1}.
\]

The mean value theorem for \(|x|^p\) gives

\[
\log\frac{cf_\pm(x)}{f_0(x)}
\le-k+h(|x|+h)^{p-1}
\le-k/2
\quad\text{when }|x|\le TL^{1/p}
\tag{C42}
\]

for all sufficiently large \(L\). The tail formula (C23), applied after shifting by \(h=o(L^{1/p})\), gives

\[
\int_{|x|\gt TL^{1/p}}(f_++f_-)(x)\,dx
=\exp\{-\gamma L+o(L)\}.
\tag{C43}
\]

First suppose \(L=\log(1/\varepsilon)\le\log n\), which entails \(\varepsilon\gt 0\). Put

\[
w=\max\{(1-\varepsilon)f_0,cf_+,cf_-\},\qquad
D=\int\{w-(1-\varepsilon)f_0\}.
\]

Since \(\varepsilon\to0\), (C42) makes the central excess zero eventually. By (C43), \(D\le\exp\{-\gamma L+o(L)\}=o(\varepsilon)\). Therefore

\[
p_*=w+(\varepsilon-D)f_0
\tag{C44}
\]

is a probability density. It simultaneously dominates \((1-\varepsilon)f_0\) and \(cf_+,cf_-\). Subtracting these components and dividing by their respective contamination proportions provides one actual \(\varepsilon\) representation and the two cap-\(e\) alternative representations. All three reference laws are the same clean scale-one law. Honesty therefore forces length at least \(2\sigma_0h\) with probability at least \(1-2\alpha\) at an admissible actual experiment.

Next suppose \(L=\log n\lt \log(1/\varepsilon)\), allowing \(\varepsilon=0\). Use target main law \(f_0\), represented at the prescribed actual \(\varepsilon\) by choosing contaminant \(f_0\). For each sign define

\[
D_\pm=\int(cf_\pm-f_0)_+,
\qquad
\widetilde f_\pm=cf_\pm+
\frac{e}{e+D_\pm}(f_0-cf_\pm)_+.
\tag{C45}
\]

The positive-part integral in the last expression is \(e+D_\pm\). Thus \(\widetilde f_\pm\) is a cap-\(e\) contamination of \(f_\pm\) and has total mass one. On \(\{cf_\pm\gt f_0\}\), its positive difference from \(f_0\) has integral \(D_\pm\); on the complementary set its negative difference has the same integral. Consequently

\[
\operatorname{TV}(\widetilde F_\pm,F_0)=D_\pm.
\tag{C46}
\]

Equations (C42)–(C43) imply \(D_\pm\le n^{-\gamma+o(1)}\). The product total variation is at most \(nD_\pm=o(1)\): this follows, for example, by expanding the difference of the product densities into \(n\) hybrid terms and using the triangle inequality. The reference factors coincide. Transfer each of the two honesty statements to the target joint law and intersect. The probability of length at least \(2\sigma_0h\) is at least \(1-2\alpha-o(1)\gt \alpha\). This proves, in both cases,

\[
r^0_{n,m,\eta}(\varepsilon)\ge A_L L^{-a}.
\tag{C47}
\]

### Completion of Theorem 1

The three lower bounds (C40), (C41), and (C47) apply to every honest procedure. Since \(0\lt a\lt 1\),

\[
\max\{L^{-a},\eta^a,m^{-a/2}\}
\asymp L^{-a}+(\eta+m^{-1/2})^a,
\]

with comparison constants depending only on \(a\). They prove the first inequality of (C9). The middle inequality follows immediately from the definitions, and the upper inequality was proved in Section 5. \(\square\)

## 8. Calibration budgets and scope

### Corollary 9. Necessary and sufficient resources for known-scale order

Along sequences (C7), the joint minimax length is \(O(L^{-a})\) if and only if

\[
m=\Omega(L^2),\qquad \eta=O(L^{-1}).
\tag{C48}
\]

This equivalence holds for either risk (C5) or (C6).

**Proof.** Divide (C9) by \(L^{-a}\). The ratio is bounded if and only if \(L(\eta+m^{-1/2})\) is bounded, which is equivalent to the two conditions in (C48). \(\square\)

The length exponent in Theorem 1 depends on shape, while the threshold in (C48) does not. In the Gaussian case \(p=2\),

\[
r^0\asymp r^{\rm all}
\asymp L^{-1/2}+\sqrt{\eta+m^{-1/2}}.
\tag{C49}
\]

A clean reference experiment with \(\eta=0\) contributes the nonregular term \(m^{-1/4}\). With a positive reference contamination allowance, even a clean observed reference population can be explained by a narrower scale and a contaminant. Formula (C40) shows why increasing reference sample size does not remove that component of the error.

For a desired vanishing length \(w\), the rate theorem equivalently requires \(L\) of order at least \(w^{-1/a}\), reference sample size of order at least \(w^{-2/a}\), and reference contamination allowance of order at most \(w^{1/a}\). Sufficient versions hold with appropriate constants. At zero actual main contamination, the main sample requirement is exponential in \(w^{-1/a}\), whereas the reference requirement is polynomial. These statements concern scale references with known center; a clean sample directly observing the unknown target mean would define a different experiment.

The restriction \(p\gt 1\) is substantive. For \(0\lt p\le1\), subadditivity gives

\[
|x|^p-|x-h|^p\le|h|^p,
\]

with equality at \(x=h\). Thus even at a known scale,

\[
cf_{h,1}\le f_{0,1}\quad\Longleftrightarrow\quad
|h|\le(pk)^{1/p}.
\tag{C50}
\]

The two endpoint means have the same observed clean main law and the same reference law. Honesty therefore imposes a positive constant length even with arbitrarily many perfect scale references. This boundary is consistent with the known shape dependence of adaptive robust location inference [1].

Theorem 1 concerns fixed shape, fixed confidence, a fixed main contamination ceiling, and independent location and scale-reference experiments. It does not provide sharp constants at fixed confidence, adaptation to unknown shape, results for unknown reference centers, growing dimension, or sequential stopping. The upper construction and lower bounds establish precisely the joint resource orders in (C9).

## Reference

[1] Yuetian Luo and Chao Gao. *Adaptive robust confidence intervals*. The Annals of Statistics **54**(3), 1128–1152 (2026). DOI: [10.1214/25-AOS2574](https://doi.org/10.1214/25-AOS2574). Mathematical comparisons use the accessible [author version, arXiv:2410.22647v2](https://arxiv.org/html/2410.22647v2), especially Section 5 and Appendix D.7.2 for generalized Gaussian location families, and Section 6.5 for unknown scale.
