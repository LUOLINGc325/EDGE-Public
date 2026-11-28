# Exact information costs and resource boundaries in hidden-scale restart

Research outputs from a collaborative multi-model research system.

Research manuscript, 28 November 2026. Written mathematical proofs and reproducibility diagnostics are supplied; no external peer review or proof-assistant certificate is asserted.

## Abstract

A search repeatedly runs independent attempts while a hidden difficulty parameter remains fixed. Each reached-history cutoff kernel obeys a moment budget, and a fee is charged only after failure. We determine when ignorance of the scale permits a multiplicative guarantee for actual completion time. For compactly supported known shapes, such a guarantee uniform in scale, budget and positive fee exists exactly when resource-coordinate survival is bounded by a constant times its lower convex envelope. Failure of that condition already forces divergence as the fee grows at one fixed budget. A power upper endpoint has a sharp transition: exponents at least one permit a uniform constant, while exponents below one have an explicit matching fee-growth exponent. Smoothness alone is insufficient: one fixed compactly supported C-infinity density, flat to every order at its endpoint, has an unbounded competition ratio at fixed budget and fixed positive time resolution. A first-attempt reduction isolates the information cost behind these statements. Positive-tail convexity also gives a uniform unshifted guarantee for Brownian first passage at every positive budget exponent. Separately, a two-way risk comparison removes the historywise resource constraint for attempt families with a common positive lower support bound. In the associated paid stochastic bidding problem we determine the exact minimax factor for every specified success probability, against all randomized and nonmonotone policies. A Bayes uncrossing theorem and a scalar survival potential match a random geometric policy; the same factor is optimal over all unknown proper runtime laws for a prescribed quantile benchmark. The structural complete class extends to heterogeneous action probabilities and nondecreasing fees. For shapes whose support may reach zero, one scale- and prior-independent policy attains the full budget-floor crossover, with an exact informed joint leading constant. A common quantile and local density envelope give a shape-independent guarantee whose inverse-quantile loss is necessary even with scale revealed. Earlier feasibility, saturation and deterministic bidding results remain with their complete proofs.

## Reader's guide and notation

The paper separates three questions that use different comparators. Actual elapsed time is the physical objective: a successful attempt stops when it finishes, and only a failed attempt incurs the restart fee. The augmented objective adds one analytical fee to this physical total. A paid-cutoff experiment instead charges the whole selected cutoff, including on success. A multiplicative guarantee for one objective does not automatically transfer to another.

| Notation | Meaning and scope |
| --- | --- |
| \(X_h=hZ\), \(F\), \(Q=1-F\) | A fresh attempt at fixed hidden scale \(h\), with shape distribution \(F\) and survival \(Q\) |
| \(\beta,B\) | The exponent and bound in the moment constraint imposed at every reached history |
| \(c\) | The fee paid after a failed attempt; successful completion has no following fee |
| \(M_h^c\), \(G_h^c=M_h^c+c\) | Actual and augmented mean costs in the main physical model |
| \(V_h^{B,c}\) | The optimum actual cost for a controller informed of \(h\), under the same constraint |
| \(\mathcal R_F(B,c)\) | Best worst-scale ratio of actual cost to that informed optimum |
| \(\eta\), \(\Delta=B-\eta^\beta\) | A prescribed positive cutoff floor and its available moment slack, where a floor is imposed |
| \(p\), \(\Gamma_p\) | The specified detection probability and exact competitive factor in the paid bidding problem |
| \(q_\beta\), \(r_\beta\) | Shape survival in moment-resource coordinates and its convexified attainable failure probability |

Readers interested in the physical information question can begin with Part VII, using Appendix A for the augmented recovery theorem and foundational shape assumptions. The argument first reduces an arbitrary adaptive strategy to its common first-attempt kernel. It then compares that kernel's failure probability with the best failure probability available to an informed controller under the same budget. Part VIII gives the smooth fixed-shape obstruction. The first-attempt reduction is a comparison theorem with a recovery assumption; it is not a general solution of partially observed control.

The endpoint exponent makes the classification concrete. Within UC5's stated compact-support class, a terminal atom gives square-root growth in the failure fee, a survival exponent of one half gives cube-root growth, and an exponent of at least one permits a constant uniform in the fee. These are matching asymptotic orders, not optimal numerical constants. The separate infinitely smooth construction has only the lower growth rate asserted in US1; endpoint smoothness by itself does not determine its exact rate.

For exact paid competition, read Part II together with the resource comparison in Part I. Part III states the broader structural complete class and explains when the paid-bid assumptions are essential. Part IV supplies a separate lower certificate and the two-type solution. Parts V and VI concern the budget-floor boundary and the extra cost of not knowing the shape. Their local density and quantile assumptions are explicit and do not follow merely from properness of a distribution.

All lower bounds retain the full policy class specified in their statements. Finite diagnostic examples help check formulas and implementation, while the proofs handle arbitrary histories, distributions and limiting regimes. Appendix B uses augmentation \(M+\eta+c\) and a deterministic finite-list model. Its scope is separate from the general-law universal-restart comparison.

## 1. Model, accounting, and organization

A hidden parameter is selected once and retained throughout a search. Given that parameter, each attempt duration is an independent fresh draw. The controller observes its sampled cutoffs and failures, and it may retain arbitrary private memory. It does not observe an unrealized duration or a within-attempt path. Every reached-history cutoff kernel satisfies

\[
\mathbb E[\tau^\beta\mid\mathcal H]\le B.
\]

A failed attempt costs its cutoff plus a fee \(c\ge0\), while a successful attempt costs its actual duration and has no subsequent fee. Denote the mean physical cost by \(M\); throughout the new results the augmented objective is \(G=M+c\). Thus the same analytical fee is charged on every reached attempt, including the final one. This convention preserves minimizers while changing multiplicative comparisons. Noncompletion has infinite cost, even if an infinite sequence of failures consumes finite active time.

The main scale family is \(X_h=hZ\), with an almost surely finite positive shape \(Z\), a fixed hidden \(h\), distribution function \(F\), and \(a_h(t)=\mathbb E\min\{hZ,t\}\). Particular theorem families have different explicit assumptions; they must not be conflated.

| Result family | Required model | Cost and conclusion |
| --- | --- | --- |
| R1–R2: resource removal | Arbitrary conditional attempt family \(X_\theta\ge s>0\), \(c>0\), \(0< B\le s^\beta\) | Exact lower-risk comparison with charge \(a_\theta(t)+(c/B)t^\beta\); for \(\beta\ge1\), uniform transfer to pure moment charges |
| Stochastic bidding | Paid bid \(b\), success probability \(p\mathbf1_{b\ge x}\), arbitrary randomized failure-only controls | Exact cost of unknown threshold and sharp proper-distribution lower constructions |
| S3–S9: budget boundary | \(\beta\ge1\), prescribed \(\eta>0\), \(0<\Delta=B-\eta^\beta\le\eta^\beta\), smooth proper shape with \(u^{1-\beta}f(u)\to0\) | One unknown-scale policy matches \((\eta+c)/(F(\eta/h)+\Delta h^{-\beta})\); exact informed joint asymptotics |
| S10 and U1: unknown shape | Common \(F(1)\ge p>0\), \(f(u)\le L\beta u^{\beta-1}\) locally | The same guarantee with explicit constants uniform over that shape class; its minimax loss is of order 1/p for fixed local bound |
| General nested detection | A finite ordered action family, nested success sets, arbitrary known action probabilities, nondecreasing positive costs | Bayes lower-closure complete class of nondecreasing action sequences, with scope counterexamples |
| UC1–UC6: actual-cost classification | Foundational known-shape hypotheses; a finite upper endpoint for the shape criterion | Necessary and sufficient uniform unshifted competition criterion, and sharp power-endpoint fee growth |
| US1–US2: smooth actual-cost obstruction | One fixed C-infinity compact shape, beta at least one, fixed budget and optional floor one | Unshifted competition diverges for all sufficiently large fees; an explicit quantitative lower certificate |
| Foundational classification | The separate hypotheses D1–D4 in Appendix A | Exact IID/history feasibility, saturated resource rates, actual-cost obstruction, and floor feasibility boundary |

In a paid experiment, the analytical charge may depend on the hidden parameter, but it is never supplied to the controller as feedback. In particular the resource-removal theorem does not reveal the hidden parameter through a cost observation. Bayesian risks may be extended expectations. An informed comparator knows the hidden parameter and obeys the same physical constraints.

The proof modules below are self-contained together with Appendix A. R1–R2 connect physical control to paid resource. The stochastic bidding results identify the relevant exact competition problem and construct hard proper laws. R3–R5 transfer the conclusions back with stated errors and floors. The S results instead allow runtime support down to zero, including Brownian first passage. The U result characterizes the unavoidable cost of unknown shape under the same physical budget, while the general nested-action result isolates the structural assumptions behind monotone Bayes reduction. The UC results then resolve the unshifted actual-cost question through a static first-kernel reduction and a compact-support shape classification. The US construction proves that smoothness and endpoint flatness alone do not guarantee a bounded ratio. Appendix A reproduces the complete foundational manuscript, and Appendix B retains the deterministic finite-list result. Appendix B uses the historical augmentation \(M+\eta+c\); its formulas remain unchanged and are not silently identified with \(G\).

## 2. Exact competition under distinct information and cost conventions

### Actual elapsed time: a necessary and sufficient shape criterion

Let \(\mathcal R_F(B,c)=\inf_\Pi\sup_{h\ge1}M_h^c(\Pi)/V_h^{B,c}\), where the informed comparator obeys the same conditional moment budget. Under the foundational known-shape hypotheses, suppose the essential upper endpoint is \(z_*>1\). Define

\[
q_\beta(y)=\Pr(Z>y^{1/\beta}),\qquad
r_\beta(m)=\inf_{Y\ge0,\,EY\le m}E q_\beta(Y),
\qquad
D_\beta(F)=\sup_{0< m< z_*^\beta}\frac{q_\beta(m)}{r_\beta(m)}.
\]

The infimum is the ordinary lower convex envelope in moment-resource coordinates; allowing zero resource only takes the closure of positive-cutoff kernels. We prove

\[
\sup_{B,c>0}\mathcal R_F(B,c)<\infty
\quad\Longleftrightarrow\quad D_\beta(F)<\infty
\quad\Longleftrightarrow\quad
\liminf_{c\to\infty}\mathcal R_F(z_*^\beta,c)<\infty.
\]

If D is infinite, the last competitive ratio tends to infinity, not just along a subsequence. The necessity argument forces the first cutoff of any bounded-ratio high-fee strategy to concentrate at the common endpoint, and compares its unavoidable first failure with the convexified informed failure rate. The sufficient policy takes first cutoff \(\min\{B^{1/\beta},c\}\), then uses the existing augmented-cost recovery strategy after failure. A general companion theorem reduces uniform dynamic competition, up to explicit constants, to the feasibility of one common first-attempt kernel.

This criterion gives a sharp endpoint law. If, for a fixed exponent \(\alpha\ge0\),

\[
Q(z_*(1-u))\asymp u^\alpha\qquad(u\downarrow0),
\]

then \(\alpha\ge1\) gives a uniform constant over h, B and c. For \(0\le\alpha<1\),

\[
\mathcal R_F(z_*^\beta,c)
=\Theta\!\left(c^{(1-\alpha)/(2-\alpha)}\right).
\]

The endpoint \(\alpha=0\) denotes a terminal atom and yields the exact square-root growth order. The same high-fee order holds with a prescribed cutoff floor strictly below \(z_*\). These statements concern actual elapsed time and the full informed oracle.

Finite power endpoint laws do not exhaust smooth shapes. For each fixed \(\beta\ge1\), US1 constructs one fixed compactly supported C-infinity law with no terminal atom and all density derivatives zero at its endpoint, for which \(\mathcal R_F(2^\beta,c)\to\infty\). Both the law and budget remain fixed as c varies, and cutoffs may be required to stay at least one. A countable compact set of scales tending to one already forces the obstruction. This separates smoothness from the survival-convexification condition; no necessity claim for that condition is made for unbounded-support laws.

A positive result also covers unbounded support. If resource-coordinate survival is convex on a tail that starts while survival is still positive, the ratio D is finite. For Brownian first passage, \(F(u)=\operatorname{erfc}(u^{-1/2})\), the relevant second derivative has the sign of \(\beta+1/2-1/u\). Thus every \(\beta>0\) admits a constant for the actual unshifted objective, uniform in h, B and positive c. This conclusion uses an explicit first cutoff and recovery policy; it is not inferred merely by deleting an additive fee from an augmented comparison.

### Fully paid cutoffs: the specified-quantile frontier

For a paid bid b, threshold x, and success probability p, let C_p(x;Pi) denote the mean total charge. The informed value is x/p. Write q=1-p, and let a_p be the unique solution

\[
\log a_p=1-q a_p,\qquad 1< a_p<1/q
\]

when 0< p<1, with a_1=e. The main exact frontier is

\[
\inf_\Pi\sup_{x\ge1}\frac{p C_p(x;\Pi)}x
=\Gamma_p:=\frac{p^2a_p}{(\log a_p)^2}.
\]

For every finite L>1 and epsilon in (1/L,1), every policy satisfies the quantitative lower bound

\[
\sup_{1\le x\le L}\frac{p C_p(x;\Pi)}x
\ge(1-\varepsilon)\Gamma_p
\frac{\log(\varepsilon L)}{\log L}.
\]

The first step is a Bayes complete class: against any finite threshold prior, arbitrary schedules can be approximated in Bayes cost by nondecreasing schedules. This is proved by exchanging adjacent inversions or deleting/replacing the dominated lower action; it is not an assumption that information can only move in one direction. Against the density x^{-2} on [1,L], the surviving mass W_n then obeys a scalar recurrence after setting Y_n=W_n+1/L. Its logarithmic decrease is controlled sharply by the same scalar function that appears in the geometric upper bound. This closes the unrestricted lower bound.

There is also a direct distribution-universal interpretation. If an almost surely finite runtime T>=1 has unknown distribution F and p-quantile Q_F(p), let D_F(Pi) be the mean sum of selected cutoffs through success. A policy knowing only p satisfies the exact minimax identity

\[
\inf_{\Pi\text{ knowing only }p}
\sup_{F:\,Q_F(p)<\infty}
\frac{pD_F(\Pi)}{Q_F(p)}=\Gamma_p.
\]

For p=1 the class is restricted to finite upper quantile. The lower proof needs only proper two-point laws and persists, up to arbitrarily small error, for smooth compactly supported laws. This resolves the best constant for one specified quantile level; it does not identify an optimal policy simultaneously for an unknown best quantile level.

The original physical model has a separate cost and constraint. R1 gives an exact risk comparison with charge a_theta(t)+(c/B)t^beta, and R2 gives a relative error 1+(B/c)s^{1-beta} when comparing that experiment with pure t^beta charges. Thus the sharp paid constants have a rigorous physical interpretation in the stated resource-dominated limit. They are not declared exact physical constants at arbitrary fixed nonzero B/c.

### What information changes the attainable performance

The specified-quantile result and informed-oracle competition answer different questions. A known probability level p gives the paid benchmark Q_F(p)/p, which admits the exact bounded factor Gamma_p. A controller competing with an informed oracle over an unknown shape class must also locate any much rarer but more efficient early component. For the class F(1)>=p and f(u)<=L*beta*u^(beta-1) locally, the latter loss is of order 1/p for fixed beta,L.

More precisely, with floor one, every beta>=1, every fixed slack 0< delta<=1, every c>=0 and 0< p< min{1/2,L/8}, the robust ratio even with the scale revealed obeys

\[
R_{\rm reveal}\ge
\frac{1+c}{(1+\delta)^{1/\beta}+c}
\left(\frac Lp-1\right).
\]

Together with the same policy upper bound from S10 this gives

\[
R_{\rm reveal},\ R_{\rm hidden}
=\Theta_{\beta,L}(1/p),
\]

uniformly over the stated slack and fee range. Thus the extra difficulty of unknown shape persists after scale uncertainty is removed. The lower bound uses actual elapsed durations, the failure fee convention, and the conditional moment constraint at every history; it is not inferred by replacing them with paid bids. Every difficult law can be smooth, proper and compactly supported. The sufficient density and quantile envelope therefore has a sharp probability dependence, even though a sharp joint constant in L,p is not claimed.

## 3. Relation to the closest work

Fixed hidden runtime distributions, Bayesian updates after failure, and optimal restart dynamic programming were already studied by Ruan, Horvitz, and Kautz (CP 2002, DOI [10.1007/3-540-46135-3_38](https://doi.org/10.1007/3-540-46135-3_38)). The risk-family transfer in R1 has a different purpose: it removes a resource constraint valid at every history and preserves all nonnegative Bayes objectives and fixed-denominator worst-case ratios simultaneously. A generic posterior recursion alone does not give that transfer.

Classical randomized online bidding has the sharp constant \(e\), as established by Chrobak, Kenyon, Noga, and Young (Algorithmica 2008, DOI [10.1007/s00453-007-9005-x](https://doi.org/10.1007/s00453-007-9005-x)). That constant and the deterministic two-scale bound \(4/3\) are inherited facts. The stochastic model permits repeated failure after a sufficient bid, so a failure cannot eliminate all smaller thresholds.

Scaman's [2023 author manuscript](https://arxiv.org/pdf/2304.11017), Theorem 2, gives a geometric restart schedule with paid-cutoff cost bounded by four times a specified quantile divided by its probability level. We credit this fixed-quantile upper-bound principle. The new lower bounds address all randomized nonmonotone policies and proper attempt laws; they are not obtained by merely optimizing a geometric family. Paid cutoff cost is the sum of the selected cutoffs through success, and differs from actual elapsed time on the successful attempt. The transfer theorems state precisely when a paid constant describes the original constrained physical model.

Probability of detection and stochastic contracts also occur in Angelopoulos's IJCAI 2015 work. The half-line model of Bonato, Georgiou, MacRury, and Prałat allows physical backtracking and charges travel distance, and its nonmonotone strategies can improve on monotone ones. Its constants cannot be transferred to a model that pays each bid afresh. This distinction makes the full policy quantifiers in the present lower bounds essential.

Recent imperfect-detection search games provide a close comparison for the exact finite-type analysis. Angelopoulos, Lidbetter, and Panagiotou, *Search Games with Predictions* (Operations Research 2026, DOI [10.1287/opre.2024.1498](https://doi.org/10.1287/opre.2024.1498)), obtain frontiers involving adjacent search-round mixtures and supporting priors; their actions search disjoint boxes. We do not claim those proof devices as new. Our two-threshold actions have nested success sets, and the specific complete-class proof and normalized frontier must be assessed in that model. Likewise, Angelopoulos and Simon's [NeurIPS 2025 paper](https://proceedings.nips.cc/paper_files/paper/2025/hash/618f396e2df006be25412505a793879a-Abstract-Conference.html) concerns stochastic predictions and randomized online bidding, with deterministic threshold completion, rather than independent false negatives after a sufficient bid.

For stochastic physical search, Evans and Ray (Physical Review Letters 2025, DOI [10.1103/2wpq-gl2j](https://doi.org/10.1103/2wpq-gl2j)) derive target distributions conjugate to restart laws and show advantages of stochastic resetting under broad target uncertainty. The S results concern a different control constraint and resolve the quantitative singularity as its budget approaches a prescribed cutoff floor. Square-root allocation, renewal ratios, geometric scheduling, regular variation, and Bayesian dual certificates are established tools. The claimed contributions lie in the complete statements, policy classes, matching lower bounds, and explicit transfers proved here.

The hidden efficient-scale mechanism in the unknown-shape lower bound has a direct predecessor in Luby, Sinclair, and Zuckerman's [1993 author paper](https://www.cs.utexas.edu/~diz/pubs/speedup.pdf), Theorem 7: its hard distributions put success mass proportional to an unknown useful cutoff. We credit that mechanism. The U result instead proves the matching inverse-p law within a common smooth, proper, local-density envelope and a prescribed per-history physical moment budget; its common-hazard and hidden-opportunity estimates retain that budget under arbitrary adaptive randomization. For the general nested-action theorem, paid survival costs, success-cost density ordering and imperfect-detection indices likewise have classical predecessors, including Black's discrete sequential search and Clarkson, Glazebrook, and Lin's multi-mode search (Operations Research 2020, DOI [10.1287/opre.2019.1870](https://doi.org/10.1287/opre.2019.1870)). Their disjoint-location actions do not by themselves establish the nested complete class here.

The failure-only fee convention and the ordinary renewal numerator are established. Van Moorsel and Wolter, *Optimal restart times for moments of completion time* (IEE Proceedings—Software 2004, DOI [10.1049/ip-sen:20041090](https://doi.org/10.1049/ip-sen:20041090)), analyze known-distribution restart optimization with actual successful completion time and restart overhead between attempts. Wolter's [2007 author monograph](https://page.mi.fu-berlin.de/katinkaw/publications/habil.pdf), Equation (4.9), and Wu's [2006 thesis](https://cs.uwaterloo.ca/~vanbeek/Publications/wu.pdf), Section 4.3.2, give the corresponding fixed-cutoff expectation. These sources are not credited to the present work. A bound for each fixed fee with a fee-dependent constant does not resolve the uniform-in-fee comparison studied by UC4–UC6.

Distributional classification under restart also predates this work. Vidmar, *On laws exhibiting universal ordering under stochastic restart* (Communications in Statistics—Theory and Methods 2022, DOI [10.1080/03610926.2020.1759640](https://doi.org/10.1080/03610926.2020.1759640)), characterizes improvement, deterioration and invariance under IID restart, including mean criteria using mean residual life. Its comparator is the original process without restart, with no failure fee or present conditional clock budget. The UC classification instead compares unknown-scale controllers with a scale-informed optimum under the identical constraint. Lorenz's continuous-time nonuniversality result (Theory of Computing Systems 2021, DOI [10.1007/s00224-021-10041-0](https://doi.org/10.1007/s00224-021-10041-0)) concerns unknown whole distributions and potentially vanishing optimal restart times. US1 keeps a single known compact shape, positive lower duration, fixed budget and a fixed positive cutoff floor while varying the failure fee. Smoothness alone is not claimed to be a newly discovered difficulty independent of these distinctions.

One-moment optimization over laws, convex minorants and extremal measures are classical. The convex-optimization framework of Bertsimas and Popescu (SIAM Journal on Optimization 2005, DOI [10.1137/S1052623401399903](https://doi.org/10.1137/S1052623401399903)) supplies relevant general context, but the dynamic-to-static competition comparison and endpoint necessity argument require the separate proofs given here. Eule and Metzger's fixed-mean Gamma-clock study is already cited in Appendix A. Schönenberger and Beyer's *Optimal Restart Strategies for Parameter-dependent Optimization Algorithms* (FOGA 2025, DOI [10.1145/3729878.3746697](https://doi.org/10.1145/3729878.3746697)), in its [institution-hosted published version](https://opus.fhv.at/frontdoor/deliver/index/docId/7193/file/FOGA_FinalVersion.pdf), treats a deterministic parameter threshold and optimizes the specified geometric family. It supplies an additional certain-threshold comparison, rather than a conditional moment-budget or all-policy stochastic lower theorem. These literature statements use the sections and versions inspected; they do not assert a complete audit of the cited works.

The literature comparison is bounded by the sources and versions actually inspected. It is not a global-priority certificate. In particular the new fixed-quantile result, where proved below, is not a solution of every multi-quantile universal-restart optimality question.

---

---

# Part I. Removing the historywise resource constraint

## R0. Model and the paid experiment

Let a hidden parameter theta be fixed throughout a search. Conditional on theta,
fresh attempt durations X_theta are independent and have a common known positive
lower support bound s: X_theta >= s almost surely. They need not be bounded above,
have densities, or form a scale family. Each attempt uses a positive finite cutoff
tau chosen from a kernel measurable with respect to previous failed cutoffs and
controller state. The kernel obeys E(tau^beta | full reached history) <= B, with
beta>0, 0< B<=s^beta. A failed attempt incurs a fee c>0, and no fee follows success.
Write M_theta for mean physical cost, G_theta=M_theta+c, and

    p_theta(t)=P(X_theta<=t),
    a_theta(t)=E min(X_theta,t).

Noncompletion has infinite cost. Internal randomization remains subject to the
budget even after conditioning on the controller's current state; a target cutoff
is not a license to violate the budget condition.

In a paid experiment, each reached trial chooses a cutoff t>=s, succeeds with
probability p_theta(t), independently of all earlier duration draws, and has the
deterministic conditional expected charge

    ell_theta(t)=a_theta(t)+(c/B)t^beta.                         (R.1)

The quantity ell_theta(t) is an analytical expected charge, not an observed
theta-dependent signal. The controller observes only its cutoffs, private state,
and failures before completion; the paid experiment grants no extra feedback.
Only failures continue the experiment. A randomized paid schedule can therefore
be represented by a probability law on its entire all-failure sequence
(t_1,t_2,...), independent of theta. Its mean charge is

    C_theta=E sum_{n>=1} ell_theta(t_n)
                           product_{j< n}(1-p_theta(t_j)).      (R.2)

The representation permits arbitrary nonmonotone cutoffs, private memory and
correlations between chosen cutoffs. It asserts no optimality of monotone
schedules. Since ell_theta(t)>=c, noncompletion contributes infinite charge.

## R1. Exact equivalence of lower risk closures

**Theorem R1.** Under R0, every physical admissible policy has a paid policy whose
mean charge is no greater than G_theta simultaneously for every theta. Conversely,
for every paid policy and every epsilon>0 there is a physical policy with
G_theta <= (1+epsilon) C_theta simultaneously for every theta. The physical
simulation has a fixed strictly positive minimum cutoff. Consequently the
infima of any nonnegative Bayesian mean and of any worst-case ratio with fixed
positive denominators are identical in the two models. This statement is about
infima and lower closures, and does not assert attainment by a physical policy.

**Proof, lower direction.** A cutoff below s always fails. Starting at a reached
informative epoch, let U count the sub-s trials before the next cutoff T>=s.
Retain every internal state and sampled cutoff of the original policy. Until T,
all outcomes are certain failures under every theta; conditional on the epoch's
full entrance state, the joint law of (U,T,new virtual state) is independent of
theta. If a next informative cutoff never arrives with positive probability,
the original policy has infinite cost at that entrance state; the lower bound
holds by the usual infinite-cost convention. On the finite-cost part, summing
the historywise budget over trials of the epoch, by Tonelli, gives

    E T^beta <= E sum_{k=1}^{U+1} tau_k^beta
              <= B E(U+1).                                   (R.3)

The second inequality applies the budget before each fresh cutoff and includes
the indicator that that trial is reached. It does not condition on the realized
future T. Thus c E U >= (c/B)E T^beta-c.
The U uninformative trials cost at least c each, and the informative trial's
augmented charge is a_theta(T)+c. Its epoch charge is therefore at least the
expectation of (R.1). The augmentation by c is exactly the sum of one fee on
every reached trial, including the successful one; it is not a fee counted twice.

Sample the original epoch's virtual randomness in a paid policy, take T as its
next cutoff, and retain the resulting virtual state after an informative
failure. The informative success probability and all future virtual cutoff
laws agree under every theta. Apply (R.3) conditionally at each epoch entrance
and multiply by its theta-dependent reach probability. Tonelli proves the
componentwise lower bound. Equivalently, finite-epoch truncations prove it before
passing monotonically to the limit. Histories invisible to one theta require
no exceptional posterior division.

**Proof, upper direction.** Choose 0< eta< s with eta^beta< B. Before a paid trial t,
fix its target and simulate independent physical attempts with the kernel

    tau=t with probability q_eta(t)=(B-eta^beta)/(t^beta-eta^beta),
    tau=eta otherwise.                                        (R.4)

Since t>=s and B<=s^beta, 0< q_eta(t)<=1. Every full reached history, including
the known target t, obeys E tau^beta=B. The floor trials certainly fail and
return to the same target; an informative failure advances the paid schedule.
The expected augmented charge at this epoch is exactly

    ell_theta^eta(t)=a_theta(t)-eta
             +(eta+c)(t^beta-eta^beta)/(B-eta^beta).             (R.5)

Indeed the mean floor count is 1/q_eta(t)-1, each floor trial costs eta+c,
and the informative augmented cost is a_theta(t)+c. The laws of the informative
outcomes are exactly those in the paid experiment. Moreover

    ell_theta^eta(t)
       <= a_theta(t)+(eta+c)t^beta/(B-eta^beta)
       <= K_eta ell_theta(t),
    K_eta=(1+eta/c)/(1-eta^beta/B) -> 1 as eta down to zero.     (R.6)

This bound is uniform in theta,t and in the paid policy. Choose eta so that
K_eta<=1+epsilon and sum over informative reach probabilities. The floor is
fixed and positive, so there is no finite-time accumulation of failures. Each
geometric epoch is finite almost surely; if there are infinitely many informative
trials their augmented charges diverge on noncompletion. All stated infimum
equalities follow by applying both directions and then letting epsilon decrease.
No optimization is exchanged with a merely pointwise approximation. QED.

### R1a. Informed oracle

For a fixed theta the optimal augmented physical value is exactly

    V_theta^c+c=inf_{t>=s} [a_theta(t)+(c/B)t^beta]/p_theta(t).  (R.7)

Zero success probability means an infinite ratio. The lower bound follows by
multiplying every per-trial charge/success inequality by the reach probability
and summing. Repeating a fixed paid cutoff achieves its ratio, and R1 supplies
arbitrarily close legal physical kernels. Thus (R.7) is valid over all physical
history-dependent controls and not only IID choices. This formula does not
state that a pure physical cutoff t>=s obeys the original moment budget.

## R2. Uniform small-budget experiment comparison

Let D_theta be the mean cost in the same paid experiment with per-trial charge
t^beta, and let d_theta be its informed optimum. For beta>=1, t>=s implies

    (c/B)t^beta <= ell_theta(t)
        <= [(c/B)+s^(1-beta)]t^beta.                           (R.8)

The upper bound uses a_theta(t)<=t<=s^(1-beta)t^beta. It is uniform in all
hidden parameters, including unbounded hidden scale. Write

    epsilon_B=(B/c)s^(1-beta),
    R_B=inf_physical sup_theta G_theta/(V_theta^c+c),
    R_0=inf_paid sup_theta D_theta/d_theta.

**Theorem R2.** Whenever the denominators are positive and finite,

    R_0/(1+epsilon_B) <= R_B <= (1+epsilon_B) R_0.              (R.9)

To prove it, R1 identifies R_B with the paid ell experiment. Equation (R.8)
compares every policy's risk and also every pointwise oracle by the same factors.
Divide, take the supremum and then the infimum. This proves minimax convergence
uniformly over arbitrary families of laws with the common support bound s as
B/c tends to zero. The parameter B must still satisfy B<=s^beta. The condition
beta>=1 is needed for the displayed parameter-uniform error; R1 itself only
requires beta>0.

## R3. Sharp universal competition for a known shape and unknown scale

Take X_h=hZ, h>=1, with a known almost surely finite shape Z>=s>0. Let beta>=1.
In the t^beta-paid experiment put

    rho_F=inf_{u>0} u^beta/F(u),
    d_h=h^beta rho_F.                                         (R.10)

The expression is positive and finite: support bounds it below by s^beta,
and any positive quantile gives a finite upper bound. The pointwise oracle is
(R.10), by reached-trial summation and repetition of a fixed cutoff.

For any 0< p<1 and cutoff u with F(u)>=p, a randomized geometric schedule in
the charge variable y=t^beta has expected cost at most

    [2p/(-log(1-p/2))] (hu)^beta/p <= 4(hu)^beta/p.             (R.11)

It is independent of h and competes with a threshold experiment which succeeds
with probability p above y=(hu)^beta and never succeeds below. The threshold
experiment is harder because every actual attempt has at least that success
probability; couple independent uniforms trial by trial. Choose u at an
arbitrarily near-optimal ratio in (R.10), and then p arbitrarily close to F(u)
from below. The pure paid minimax factor is at most 4 for every proper known
shape. The geometric fixed-quantile upper principle is credited to the existing
universal-restart literature; the arbitrary-policy lower below is a separate
claim and proof obligation.

Together with the hazard-volume lower bound proved in the stochastic-minimax
module, which includes arbitrary randomized nonmonotone schedules and is realized
by proper two-point shapes, this yields

    sup_F R_0(F)=4,                                           (R.12)

and the uniform physical consequence

    4/(1+epsilon_B) <= sup_F R_B(F) <= 4(1+epsilon_B).           (R.13)

Here the infimum policy knows F but not h, and the supremum ranges over proper
shapes supported on [s,infinity). Thus the least universal constant is 4 in the
small-budget experiment, although each shape is fully known. The shape supremum
is outside the policy infimum. This does not claim a single shape-independent
constant-competitive strategy and does not contradict logarithmic lower bounds
when the entire shape is unknown. Atoms are sufficient for the lower construction;
an atom-free strengthening requires the separate argument below.
For any prescribed common bound s, scale the hard resource multiplier Y to
Z=s Y^(1/beta). Both every paid cost and its informed denominator acquire the
same factor s^beta, so the lower ratio and the finite-window argument are
unchanged. Thus (R.13) holds for every fixed s>0, not only for s=1.

## R4. Atom-free lower transfer by an explicit law comparison

The sharp class constant in (R.12) persists for continuous smooth compactly
supported shape densities bounded away from zero in time; no point mass is
needed. This is a class supremum and does not say that each smooth shape has
factor 4.

**Theorem R4.** Fix a two-point shape with Z_0^beta in {1,K}, with probabilities
p and 1-p, and hidden x=h^beta in [1,L]. Suppose K>=L/p. For every r>1 there is a
smooth compactly supported density for Z_r on positive times, with a coupling

    Z_0 <= Z_r <= r^(1/beta) Z_0 almost surely,                (R.14)

whose pure paid minimax factor over the same hidden scales is at least the
noisy-threshold minimax factor divided by r.

**Proof.** Replace each atom at z by a smooth probability bump supported strictly
inside [z,r^(1/beta)z]. Use the same mixture label and a fresh bump draw. The
result is a smooth density on a compact union of intervals and gives (R.14).
For any randomized all-failure cutoff sequence, the success probability at each
trial for Z_r is no larger than for Z_0. Its survival-product cost under Z_r is
therefore no smaller at every h. Hence the infimum over policies of any fixed
normalized worst-case cost cannot decrease when Z_0 is replaced by Z_r.

The informed oracle for Z_0 is x/p, because costs below K cannot exploit the
remote atom and any cost at least K is no smaller than L/p>=x/p. For Z_r,
repeating cutoff t=r^(1/beta)h has success probability at least p and charge
r x, so its informed optimum is at most r x/p. For each policy, divide its
Z_r cost by this upper bound, compare its cost with its Z_0 cost, and take the
supremum and infimum. This gives the claimed lower factor. No total-variation
continuity of infinite-horizon risks is invoked. Taking r down to 1 and then
the noisy-threshold parameters giving the lower factor 4 proves smooth-class
sharpness. The physical transfer follows from R2 with the same common lower
support bound. QED.

## R5. Exact floor version

For reference, impose a prescribed cutoff floor eta< s and a slack budget
E(tau^beta-eta^beta | history)<=Delta, with 0< Delta<=s^beta-eta^beta.
The case Delta=0 is excluded from this reduction. The same epoch proof gives
an exact, attained geometric simulation of the paid charge

    ell_theta^floor(t)=a_theta(t)-eta
                     +(eta+c)(t^beta-eta^beta)/Delta,          (R.15)

for t>=s, with success p_theta(t). The forward direction erases all sub-s
cutoffs by rounding down to eta, preserving virtual history; the resource
argument uses tau^beta-eta^beta. The reverse kernel uses informative probability
Delta/(t^beta-eta^beta). Thus no eta-limit is needed in this version. Each
effective cutoff may be randomized and selected nonmonotonically. This theorem
strictly extends the deterministic-prefix bidding reduction to stochastic laws.
For beta>=1 its multiplicative comparison with charge t^beta-eta^beta is
uniformly controlled by

    0 <= a_theta(t)-eta <= t-eta
       <= (t^beta-eta^beta)/(beta eta^(beta-1)),                (R.16)

so the relative correction is at most
Delta/[beta(eta+c)eta^(beta-1)]. If c=0, eta>0 still gives a positive per-trial
cost and the same theorem. These lower-support results do not cover Brownian
first-passage times, whose support reaches zero; the smooth-shape slack theorem
in the separate module handles that case without pretending fillers never hit.

## Attribution and exact scope

Ruan--Horvitz--Kautz (CP 2002) already use fixed hidden runtime distributions,
failure likelihoods and Bayesian optimal restart. Classical search games already
use infinite failure sequences and imperfect detection. Neither framework alone
removes a reached-history moment constraint. The claimed increment here is the
componentwise two-way resource removal with a uniform multiplicative lifting
error, the uniform minimax consequence, and the independent all-schedule sharp
lower bound. The geometric factor-4 upper is not claimed as a new principle.
All statements concern written proofs, not a proof-assistant certificate.

---

# Part II. The exact fixed-probability stochastic bidding frontier

## 1. Statement

Let `p in (0,1]` be known and `q=1-p`. An unknown threshold `x>=1` remains fixed throughout the search. A positive bid `b` is charged in full. It succeeds with probability `p` if `b>=x`, and otherwise surely fails. Eligible attempts have independent success coins. Only failures, previous bids and private controller state are available before completion. Policies may be arbitrary randomized, correlated, history dependent and nonmonotone. Noncompletion is assigned infinite cost. Let `C_p(x;Pi)` be the expected sum of paid bids. The informed optimum is `x/p`.

Define

\[
\mathcal R_p=\inf_\Pi\sup_{x\ge1}\frac{pC_p(x;\Pi)}x.
\]

### Theorem F1 (complete fixed-p minimax frontier)

For every `0< p<1`, there is a unique

\[
1< a_p<\frac1{1-p}
\quad\text{such that}\quad
\log a_p=1-(1-p)a_p.                              \tag{F1.1}
\]

The exact value is

\[
\boxed{\displaystyle
\mathcal R_p
=\frac{p^2a_p}{[1-(1-p)a_p]\log a_p}
=\frac{p^2a_p}{(\log a_p)^2}.}                    \tag{F1.2}
\]

Equivalently, `a_p=W(e(1-p))/(1-p)`, where `W` is the nonnegative Lambert function. At `p=1`, take `a_1=e`; the same formula gives `R_1=e`. The value strictly decreases with `p`, and

\[
\lim_{p\downarrow0}\mathcal R_p=4,
\qquad \mathcal R_1=e.                            \tag{F1.3}
\]

An optimal policy draws one `U` uniformly in `[0,1)` and bids

\[
a_p^{j+U},\qquad j=0,1,2,\ldots.                  \tag{F1.4}
\]

The optimality statement is against **all** allowed randomized policies, not only geometric or monotone policies. The new proof establishing that distinction is in Sections 3–5 below.

### Theorem F2 (finite-window all-policy certificate)

For every `L>1`, `0< epsilon<1` with `epsilon L>1`, and every allowed policy,

\[
\sup_{1\le x\le L}\frac{pC_p(x;\Pi)}x
\ge (1-\epsilon)\mathcal R_p
       \frac{\log(\epsilon L)}{\log L}.           \tag{F2.1}
\]

The right side is explicit and converges to `R_p` by first taking `L` large and then `epsilon` small. This finite-window certificate also transfers to the proper two-point and smooth bounded-away-from-zero scale families described in the earlier note, so the fixed-p difficulty is not a consequence of infinite attempt durations.

## 2. Upper bound and the scalar variational constant

For a geometric ratio `a>1` with `qa<1`, the randomized logarithmic-phase schedule in the earlier note has

\[
\sup_{x\ge1}\frac{pC_p(x)}x
\le H_p(a):=\frac{p^2a}{(1-qa)\log a}.             \tag{F2.2}
\]

For completeness, if `b_k` is the first bid at least `x`, the prethreshold cost is at most `b_k/(a-1)`, and the expected cost from the first eligible bid onwards is `b_k/(1-qa)`. The uniform logarithmic phase gives `E b_k/x=(a-1)/log a`; adding the two terms gives (F2.2). The omitted initial term is nonnegative, so no lower-threshold boundary is being ignored in the wrong direction.

For `q>0`, `H_p` tends to infinity at both endpoints of `(1,1/q)`. Its logarithmic derivative has the sign of

\[
\log a-1+qa.
\]

This expression is strictly increasing, negative at `a=1`, and positive at `a=1/q`. Hence there is one minimizer `a_p`, characterized by (F1.1). At `q=0`, minimize `a/log a`, whose unique minimizer is `e`.

It is useful to write the same variational constant without a geometric schedule. For `z>1`, put

\[
d_p(z)=-\log\left(q+\frac pz\right).
\]

The substitution `a=z/(qz+p)` is a bijection from `(1,infinity)` to `(1,1/q)` when `q>0`, and to `(1,infinity)` when `q=0`. It gives

\[
\inf_{z>1}\frac{pz}{d_p(z)}
=\min_{a>1,\ qa<1} H_p(a)=:\Gamma_p.              \tag{F2.3}
\]

Here `Gamma_p` is the explicit candidate in (F1.2). In particular, for every `z>=1`,

\[
z\ge\frac{\Gamma_p}{p}d_p(z),                    \tag{F2.4}
\]

where the `z=1` case is interpreted as `d_p(1)=0`. The rest of the proof shows that `Gamma_p` lower-bounds every policy. Defining it by (F2.3) is not assuming geometric optimality.

## 3. A finite Bayes uncrossing lemma

Fix a finite threshold window `[1,L]` and any finite nonnegative measure `w` on that window. A deterministic all-failure schedule of interest here consists of a finite list of bids in `[1,L]`, followed by bid `L` forever. Such a schedule has finite expected cost for every threshold, since its terminal stage succeeds with probability `p` on each attempt. Let

\[
S_w(t)=w([1,t]),\qquad W=w([1,L]).
\]

Any fixed suffix of such a schedule has a finite expected remaining cost `V(x)` which is nondecreasing in `x`: in the survival-product formula every factor `1-p 1{b>=x}` is nondecreasing in `x`, and all charges are nonnegative. This monotonicity is a property of the **cost as a function of the hidden threshold**, not an assumption on the sequence of future bids.

### Lemma F3 (weighted-prefix dominance)

If `1<=a< b<=L` and

\[
\frac{S_w(b)}b\ge\frac{S_w(a)}a,
\]

then every nonnegative nondecreasing integrable `V` satisfies

\[
\frac1b\int_{[1,b]}V(x)w(dx)
\ge\frac1a\int_{[1,a]}V(x)w(dx).                 \tag{F3.1}
\]

If `S_w(a)=0`, this is immediate. Otherwise the average of `V` on `[1,a]` is no greater than every value of `V` on `(a,b]`. Adding that interval cannot decrease the prefix average. The ratio of the two prefix masses is at least `b/a`, proving (F3.1). This also handles atoms and zero masses without posterior division.

### Lemma F4 (deleting or replacing a dominated action)

Suppose the same density domination holds and a given fixed suffix has cost `V(x)`. The change in Bayes cost caused by placing one action `t` before that suffix is

\[
D_t=tW-p\int_{[1,t]}V(x)w(dx).                    \tag{F4.1}
\]

If `D_a>=0`, deleting action `a` does not increase cost. If `D_a<0`, (F3.1) gives

\[
D_b\le\frac ba D_a< D_a,
\]

so replacing action `a` by action `b`, while leaving the suffix unchanged, decreases cost. Thus a density-dominated lower action can either be deleted or replaced by the higher action without increasing the cost against the current survival measure.

### Lemma F5 (an arbitrary finite prefix can be made nondecreasing)

Every finite-prefix, terminal-`L` schedule has a nondecreasing finite-prefix, terminal-`L` schedule whose Bayes cost is no greater for the same measure `w`.

**Proof.** Find any adjacent inversion `b,a`, with `a< b`, and let `v` be the unnormalized survival measure immediately before that pair. Failure operators commute because their per-threshold survival factors multiply. Thus swapping the pair leaves the distribution reaching the unchanged suffix exactly the same. The difference between the pair costs is

\[
J(b,a)-J(a,b)=p\{b S_v(a)-a S_v(b)\}.             \tag{F5.1}
\]

If `S_v(a)/a>S_v(b)/b`, swapping the pair strictly decreases cost. If instead `S_v(b)/b>=S_v(a)/a`, consider the survival measure `v'` after bid `b` fails. Both prefix masses `S_v(a)` and `S_v(b)` have been multiplied by the same `q`. Therefore the latter density domination is preserved in `v'`. For `p=1`, both masses become zero, which also satisfies the domination. Apply Lemma F4 to the next action `a` and its fixed suffix: delete it if nonbeneficial, or replace it by `b` if beneficial. The preceding bid and every earlier action are unchanged.

These modifications terminate. To see this without an informal bubble-sort assertion, rank the distinct bid values appearing in the original finite prefix together with `L`. No modification introduces a new value. Use the lexicographic nonnegative-integer measure

1. the number of finite-prefix actions;
2. `N_original * rank_max` minus the sum of their ranks;
3. the number of inversions in the finite prefix.

Deletion decreases the first component. Replacement of `a` by the larger `b` leaves the first component fixed and decreases the second. Swapping an adjacent inversion leaves the first two components fixed and decreases the third. All three components remain nonnegative. Hence finitely many changes eliminate all inversions. Each change weakly decreases the original Bayes objective, as computed using the actual survival measure at that step. The infinite terminal repetition of `L` stays fixed and remains after the finite prefix. QED.

The argument does not assert that the immediate maximum-success-density action is Bayes optimal. For an explicit counterexample, take `p=1/2`, thresholds `1,2,3`, and prior masses `36/100,35/100,29/100`. The initial prefix densities are `0.36,0.355,1/3`, so the greedy density rule first bids one. After its failure, bid three has strictly maximal density and stays maximal after every later failure. This policy's Bayes cost is `1+(82/100)(3/p)=5.92`. Bidding two once and then repeating three has the smaller Bayes cost `2+(129/200)(3/p)=5.87`. Thus the uncrossing proof does not rely on, or imply, greedy optimality.

## 4. From arbitrary randomized policies to monotone Bayes schedules

### Lemma F6 (Bayes complete class in lower closure)

For every finite prior measure on `[1,L]`, the infimum of its expected paid cost over all allowed randomized policies equals the infimum over nondecreasing deterministic finite-prefix schedules followed by perpetual bid `L`.

**Proof.** Bids below one never succeed; delete them while retaining any private virtual state used to generate subsequent bids. Bids above `L` have exactly the same success probabilities as bid `L` and can be rounded to `L`, again preserving virtual history. These operations do not increase any type's expected cost.

Pre-sampling private randomness represents the resulting policy as a distribution over deterministic all-failure sequences in `[1,L]`. A Bayes average cannot be smaller than the infimum over those deterministic sequences. More concretely, if the randomized Bayes cost is finite, for every positive error there is one seed whose deterministic Bayes cost is within that error of the randomized cost.

Take any such deterministic sequence of finite Bayes cost, and let `w_n` be its unnormalized surviving prior after `n` trials. Each bid costs at least one, so the sum of total survival masses is finite and `w_n([1,L])->0`. Truncate after `n` trials and then repeat `L`. The extra terminal cost is exactly

\[
\frac Lp w_n([1,L])\longrightarrow0.              \tag{F6.1}
\]

Removing the original continuation can only lower cost. Thus finite-prefix, terminal-`L` schedules approximate the arbitrary deterministic schedule from above in Bayes cost, to arbitrarily small error. Apply Lemma F5 to each such finite prefix. The reverse inequality of infima is automatic because the resulting schedules are allowed policies. Infinite-cost policies cannot lower either infimum. QED.

This is a Bayes lower-closure complete class. It does not claim that one monotone deterministic schedule dominates every original policy simultaneously at every threshold. It is precisely sufficient for a Bayes lower bound on a minimax problem.

## 5. Exact lower bound with a finite-window prior

Use the finite, unnormalized prior with density `x^(-2)` on `[1,L]`. Let a nondecreasing schedule `b_0,b_1,...` in `[1,L]` have a finite prefix and then repeat `L` forever. Let `W_n` be its total surviving prior mass immediately before trial `n`. Because all earlier bids are at most `b_n`, the prior above `b_n` has experienced no eligible trials and has survival factor exactly one. Therefore

\[
\begin{aligned}
W_{n+1}
&=qW_n+p\int_{b_n}^L\frac{dx}{x^2}\\
&=qW_n+p\left(\frac1{b_n}-\frac1L\right).         \tag{F7.1}
\end{aligned}
\]

Set

\[
Y_n=W_n+\frac1L,
\qquad Y_0=1,
\qquad z_n=b_nY_n.
\]

Equation (F7.1) becomes the scalar recurrence

\[
Y_{n+1}=qY_n+\frac p{b_n}.                        \tag{F7.2}
\]

Moreover `Y_n>=1/b_n`. Indeed, the surviving mass above `b_n` equals `1/b_n-1/L`, and all other surviving mass is nonnegative. Thus `z_n>=1`, `Y_n` is nonincreasing, and

\[
\log\frac{Y_n}{Y_{n+1}}
=-\log\left(q+\frac p{z_n}\right)=d_p(z_n).        \tag{F7.3}
\]

The Bayes cost charged in trial `n` is exactly

\[
b_nW_n=z_n\left(1-\frac1{LY_n}\right).            \tag{F7.4}
\]

Fix `0< epsilon<1` with `epsilon L>1`. Because the schedule eventually repeats `L`, its survival mass tends to zero and `Y_n` tends to `1/L`. Hence there is a finite first index `N` with `Y_N<=1/(epsilon L)`. It is positive because `Y_0=1>1/(epsilon L)`. For `n< N`, (F7.4) is at least `(1-epsilon)z_n`. Applying (F2.4) and telescoping (F7.3) gives

\[
\begin{aligned}
\int_1^L C_p(x)\frac{dx}{x^2}
&\ge\sum_{n< N}b_nW_n\\
&\ge(1-\epsilon)\frac{\Gamma_p}{p}
       \sum_{n< N}\log\frac{Y_n}{Y_{n+1}}\\
&=(1-\epsilon)\frac{\Gamma_p}{p}\log\frac1{Y_N}\\
&\ge(1-\epsilon)\frac{\Gamma_p}{p}
       \log(\epsilon L).                         \tag{F7.5}
\end{aligned}
\]

Lemma F6 shows that the same lower bound holds for every randomized policy, regardless of order or correlations. If a policy has worst normalized cost `R` on the window, its left side is at most `(R/p) log L`. This proves Theorem F2 with `Gamma_p` in place of `R_p`. Letting `L` tend to infinity and then `epsilon` decrease to zero proves `R_p>=Gamma_p`. The geometric upper bound gave `R_p<=Gamma_p`, completing Theorem F1. The proof also applies directly to `p=1`, with `q=0`, `d_1(z)=log z` and `Gamma_1=e`; no division by `q` is needed in the lower argument.

## 6. Strict monotonicity and endpoints

At the unique minimizing `a=a_p`, write `u=log a=1-qa`. Differentiating the objective with respect to `p` while holding `a` fixed gives

\[
\frac{\partial}{\partial p}\log H_p(a)
=\frac2p-\frac a{1-qa}
=\frac{2u-pa}{pu}
=\frac{u+1-e^u}{pu}<0.                            \tag{F8.1}
\]

The minimizer is an interior smooth function for `0< p<1`, so this is the derivative of the optimized logarithmic value. The last strict inequality follows from `e^u>1+u` for `u>0`. Hence `R_p` strictly decreases with `p`.

As `p` tends to one, the equation `log a+(1-p)a=1` gives `a->e`, and the value tends to `e`. As `p` decreases to zero, that equation forces `a->1`; writing `a=1+v` and expanding, or dividing the exact equation by `v`, gives `v/p->1/2` and `log a/p->1/2`. Substitution in (F1.2) gives the limit four.

## 7. Proper and smooth scale-family realization at fixed p

Fix `p`, choose a sufficiently large finite `L`, and choose `K>=L/p`. Let the required resource on a fresh attempt be `xY`, where `Y` takes values `1,K` with probabilities `p,q`. In the paid resource model, bids at least `K` can be replaced by repeated `L` with expected cost `L/p`, a coordinatewise improvement. Bids in `(L,K)` can be rounded to `L`. Therefore this proper finite two-point scale family has exactly the noisy-threshold minimax value on `[1,L]`, and Theorem F2 applies unchanged.

For smooth densities replace each atom by a smooth bump inside its upward multiplicative interval `[1,1+delta]` or `[K,K(1+delta)]`. The survival-product cost for any policy increases, while the oracle is at most `(1+delta)x/p`. Thus the smooth-family minimax factor is at least

\[
\frac{1-\epsilon}{1+\delta}\Gamma_p
       \frac{\log(\epsilon L)}{\log L}.           \tag{F9.1}
\]

For every fixed `p`, these are proper compactly supported smooth known shapes with lower bounds approaching the exact `Gamma_p`. This is a lower-bound realization, not a claim of an exact two-action representation for each smoothed law. Actual elapsed-time costs and per-history moment constraints are transferred using the separately proved resource-removal theorem; paid costs are not silently equated with physical durations.

## 8. Exact universal fixed-quantile corollary

Let `F` be any proper probability law of an attempt duration `T>=1`. Each restart draws a fresh independent attempt. A policy chooses a positive cutoff, pays that cutoff in full even on the final successful attempt, and observes only completion or failure. Write `D_F(Pi)` for the expected total paid cutoff cost, with infinite cost on noncompletion. For known `p in (0,1]`, define

\[
Q_F(p)=\inf\{t\ge1:F(t)\ge p\}.
\]

Let `F_p` be the class of all such laws with `Q_F(p)< infinity`. At `p=1`, this is the class with a finite essential upper endpoint. The policy knows `p` and the common lower bound one, but does not know `F`, its quantile, or its shape.

### Corollary F10 (all-distribution paid quantile minimax)

For every `p in (0,1]`,

\[
\boxed{\displaystyle
\inf_{\Pi\text{ knowing only }p}\ 
\sup_{F\in\mathcal F_p}
\frac{pD_F(\Pi)}{Q_F(p)}
=\Gamma_p
=\frac{p^2a_p}{(\log a_p)^2}.}                   \tag{F10.1}
\]

The same equality holds if the supremum is restricted to proper laws with compactly supported `C^infinity` densities on `[1,infinity)`. The random logarithmic-phase geometric policy (F1.4) attains the upper bound in both statements.

**Upper bound.** Put `x=Q_F(p)`. Right continuity of `F` gives `F(x)>=p`. At every bid at least `x`, the success probability is at least `p`; below `x`, any positive success probability can only shorten the schedule. The survival-product expression for the geometric policy is therefore bounded above by the corresponding noisy-threshold cost `C_p(x)`. Equation (F2.2), optimized at `a_p`, proves the claimed universal upper bound. No knowledge of `F` or `x` is used by the policy.

**Lower bound using proper laws.** Fix a finite window `[1,L]` and choose `K>=L/p`. The laws

\[
F_x=p\delta_x+(1-p)\delta_{Kx},\qquad 1\le x\le L,
                                                            \tag{F10.2}
\]

are proper and have `Q_{F_x}(p)=x`. Section 7 identifies their finite-window paid minimax problem with noisy threshold bidding. In particular, for every policy, even if it is additionally told the common shape parameter `K` and the window `[1,L]`,

\[
\sup_{1\le x\le L}\frac{pD_{F_x}(\Pi)}x
\ge(1-\epsilon)\Gamma_p
       \frac{\log(\epsilon L)}{\log L}.           \tag{F10.3}
\]

First let `L` tend to infinity and then let `epsilon` decrease to zero. Since all these laws belong to `F_p`, this establishes the reverse inequality in (F10.1). The lower bound is stronger than required in its information restriction: it persists when the policy knows the hard family's shape.

**Smooth class.** For `delta>0`, use smooth probability bumps supported in `[1,1+delta]` and `[K,K(1+delta)]`, with respective masses `p,q`, and scale by `x`. Choose `K>1+delta` in addition to the preceding constraint. Each smoothed law is stochastically no smaller than (F10.2), so every fixed policy has no smaller paid survival-product cost. Its `p`-quantile is at most `(1+delta)x`. Consequently its normalized cost obeys the lower bound in (F10.3), divided by `1+delta`. Taking `L` large, `epsilon` small and then `delta` small proves the exact lower bound `Gamma_p` within the smooth compact-support class. When `p=1`, retain only the first bump; the argument and its finite-quantile condition remain valid.

The benchmark here is the specified quantile charge `Q_F(p)/p`. It need not equal the full-informed restart oracle `inf_t t/F(t)`. The theorem concerns **fully paid cutoff resource**, not actual elapsed execution time `E sum min(T_i,tau_i)`. Its transfer to physical elapsed-time-plus-fee objectives under the reached-history moment budget uses the separate resource-removal comparison, and in that setting sharpness is claimed only in the comparison's stated budget-dominated regime. Thus (F10.1) gives an exact universal quantile statement, rather than silently changing the original objective.

## 9. Attribution and limitations

The upper policy uses the established randomized geometric and quantile-scheduling mechanism, with attribution given in the introduction. The deterministic-threshold case `p=1`, including its randomized constant `e`, is historical. The fixed-p all-policy lower bound follows from the finite Bayes uncrossing complete class, its exact scalar survival recurrence, and the finite-window logarithmic certificate matching the geometric upper curve. The literature comparison is limited to the sources and versions inspected.

The exact Gamma_p formula in this part uses a common detection probability and full paid-bid cost. Part III proves that the Bayes complete class itself extends to known action-dependent probabilities that are constant within each covered set and positive nondecreasing type-independent charges. It need not hold for type-dependent detection probabilities within one covered set, nonnested success sets, movement/backtracking costs, observed failure costs leaking the hidden type, or general stochastic durations before the resource comparison. Those are not claimed by this theorem. It gives an exact infinite-window minimax value and a finite-window lower bound, not a closed formula for every finite arbitrary threshold universe.

---

# Part III. General nested detection with heterogeneous success probabilities

## 1. What changes, and what does not

The Bayes complete-class argument does **not** require one common success probability or cost equal to the threshold. It extends to arbitrary known action-dependent success probabilities and positive nondecreasing action costs, provided the eligible hidden-type sets are nested and each action has the same success probability for every type it covers. The exact scalar `Gamma_p` frontier remains a result for common `p` and the specified paid-bid cost. The wider complete class does not establish a new exact frontier for every success-rate/cost function.

The theorem below gives a verified sufficient range and counterexamples to removing its main structural conditions. It is not a necessary-and-sufficient classification of every individual control instance.

## 2. Finite-action statement

Let the hidden parameter `theta` range over a measurable space `Theta`. The available actions are ordered `1,...,m`, with measurable eligibility sets

\[
\varnothing=A_0\subseteq A_1\subseteq A_2\subseteq\cdots\subseteq A_m=\Theta.
\]

Action `i` costs the known amount `c_i`, where

\[
0< c_1\le c_2\le\cdots\le c_m<\infty.               \tag{G.1}
\]

On a reached trial, action `i` succeeds with conditional probability

\[
p_i\mathbf 1_{\{\theta\in A_i\}},                 \tag{G.2}
\]

where `p_i in [0,1]` are known constants and `p_m>0`. Conditional on the hidden type and selected actions, fresh success coins are independent. Equivalently, it is enough to require (G.2) conditional on the entire reached history. The probabilities need not be ordered in `i`. Zero-probability nonterminal actions are allowed; such actions are never useful but do not damage the proof.

The charge is paid on every trial, including the successful trial. Before completion the policy observes only the selected actions, failures and its own private state. It may randomize, correlate its choices across time, and use arbitrary memory. Noncompletion has infinite cost. For a finite nonnegative prior measure `w` on `Theta`, let `J_w(Pi)` be its integrated expected cost.

### Theorem G1 (finite nested Bayes complete class)

Under these assumptions,

\[
\inf_{\Pi\ \mathrm{arbitrary}}J_w(\Pi)
=\inf_{\substack{i_1\le\cdots\le i_N\le m\\N<\infty}}
 J_w(i_1,\ldots,i_N,m,m,\ldots).                 \tag{G.3}
\]

The right side contains deterministic nondecreasing schedules only. Equality is an equality of infima; a finite prefix followed specifically by action `m` need not attain it when an earlier action already covers the prior support more cheaply.

There is nevertheless an optimal deterministic nondecreasing infinite schedule in the finite-action model. Every such schedule is eventually constant. Its final repeated action may be smaller than `m` if it covers the entire prior support. If `w(Theta\A_{m-1})>0`, an optimal nondecreasing schedule must eventually repeat `m`, and the right side of (G.3) is attained.

This is a Bayes complete class for each fixed prior. It does not claim that one deterministic monotone schedule simultaneously dominates every original policy at every hidden type.

## 3. Why all fixed suffix costs are ordered by hidden type

Define the eligibility rank

\[
r(\theta)=\min\{i:\theta\in A_i\}.
\]

The experiment depends on the hidden parameter only through this rank. A fixed deterministic suffix ending in perpetual action `m` has finite expected remaining cost `V(r)`. Indeed its finite prefix costs at most the sum of its action charges, and its terminal stage costs at most `c_m/p_m`.

For any selected action `i`, the one-step failure factor is

\[
f_i(r)=1-p_i\mathbf 1_{\{r\le i\}}.
\]

This is nondecreasing in `r`, even when the values `p_i` are not ordered across actions. The suffix cost is a sum of nonnegative charges times products of these factors. Therefore `V(r)` is nonnegative and nondecreasing in `r`, regardless of the order of actions in the suffix.

For any current finite survival measure `v`, write

\[
S_i=v(A_i),\quad W=v(\Theta),\quad
B_i=\int_{A_i}V(r(\theta))\,v(d\theta),\quad
d_i=\frac{p_iS_i}{c_i}.                          \tag{G.4}
\]

Here `d_i` is used only for a local comparison. Maximizing it greedily is not asserted to be globally optimal.

### Lemma G2 (weighted nested-prefix domination)

For `a< b`, if `d_b>=d_a`, then

\[
\frac{p_bB_b}{c_b}\ge\frac{p_aB_a}{c_a}.           \tag{G.5}
\]

**Proof.** If `S_a=0` or `p_a=0`, the right side is zero. Otherwise, on adding `A_b\A_a`, every newly added rank is larger than every rank already in `A_a`. The average of nonnegative nondecreasing `V` over `A_b` is therefore at least its average over `A_a`. Multiplying this average inequality by the nonnegative density inequality `p_b S_b/c_b>=p_a S_a/c_a` gives (G.5). If the density inequality forces a zero mass or zero probability, the corresponding probability-weighted integrals vanish and the same conclusion holds. QED.

### Lemma G3 (deletion or replacement)

Placing one action `i` before the unchanged suffix changes its Bayes cost by

\[
D_i=c_iW-p_iB_i.                                 \tag{G.6}
\]

Suppose `a< b` and `d_b>=d_a`. If `D_a>=0`, delete action `a`. If `D_a<0`, replace it by action `b`. The latter change does not increase the cost because (G.5) gives

\[
\frac{D_b}{c_b}\le\frac{D_a}{c_a},\qquad
D_b\le\frac{c_b}{c_a}D_a\le D_a.                 \tag{G.7}
\]

The final inequality uses `c_b>=c_a` and the negative sign of `D_a`. Equal costs can give equality; strict cost improvement is unnecessary for the termination argument.

## 4. Uncrossing an arbitrary finite prefix

Consider any finite action prefix followed by perpetual action `m`. Let `b,a`, where `a< b`, be an adjacent inversion, and let `v` be the survival measure just before it. The failure operators commute pointwise, so the unchanged suffix has exactly the same reach distribution after either ordering. The pair-cost difference is

\[
J_v(b,a)-J_v(a,b)
=c_b p_aS_a-c_a p_bS_b
=c_ac_b(d_a-d_b).                               \tag{G.8}
\]

If `d_a>d_b`, swap the pair, strictly reducing the Bayes cost. Otherwise the high action has density at least as large. After action `b` fails, all mass in both `A_a` and `A_b` is multiplied by the same number `1-p_b`, because `A_a` is a subset of `A_b`. Thus

\[
S'_a=(1-p_b)S_a,\quad S'_b=(1-p_b)S_b,
\qquad d'_b\ge d'_a.                             \tag{G.9}
\]

When `p_b=1`, both prefix masses vanish; the inequality is still valid. Apply Lemma G3 to action `a` under this updated survival measure and its fixed suffix. Delete `a` if it is nonbeneficial, and otherwise replace it by `b`. Every earlier action, the preceding `b`, and the suffix after the changed action remain fixed.

For a prefix whose original length is `N_0`, use the lexicographic integer potential

\[
\left(N,\ N_0m-\sum_{j=1}^{N}i_j,
\ \#\{(j,k):j< k,\ i_j>i_k\}\right).              \tag{G.10}
\]

All entries are nonnegative. Deletion decreases the first component; replacement of `a` by `b>a` leaves the first unchanged and decreases the second; swapping an adjacent inversion preserves the first two and decreases the third. The lexicographic order on these nonnegative integer triples is well founded. Therefore finitely many operations eliminate all inversions. No operation introduces an action outside the existing alphabet, and the terminal repeated `m` remains fixed.

This proves that every finite-prefix terminal-`m` schedule has a nondecreasing finite-prefix terminal-`m` schedule with no larger Bayes cost. The proof used the same success probability across the types covered by **one** action; it did not require equality of success probabilities **between** actions.

## 5. Arbitrary randomized strategies and attainment

A policy's private randomization can be sampled in advance. Since only failure continues the experiment, a fixed random seed determines one all-failure action sequence. Thus a randomized Bayes cost is an average of deterministic Bayes costs, and deterministic seeds approximate that average from below or arbitrarily closely from above as needed for an infimum.

Let a deterministic sequence have finite Bayes cost. With `W_N` the total prior mass surviving its first `N` trials,

\[
J_w\ge c_1\sum_{N\ge0}W_N,
\]

so `W_N` tends to zero. Truncating after `N` trials and then repeating `m` adds at most

\[
\frac{c_m}{p_m}W_N\longrightarrow0               \tag{G.11}
\]

to its already incurred prefix cost. Removing the former continuation only lowers cost. The uncrossing construction then converts this approximation into a nondecreasing schedule. Applying this to any finite-cost policy to arbitrary accuracy proves (G.3). Infinite-cost policies cannot lower the infimum, and the all-`m` policy supplies a finite upper bound for every finite prior.

For the attainment assertion, take a sequence of nondecreasing deterministic schedules whose costs decrease to the common infimum. By a diagonal subsequence in the finite action alphabet, their action sequences converge coordinatewise to a nondecreasing infinite sequence. Every finite partial survival-product cost is eventually unchanged along that subsequence. Nonnegative partial costs and Fatou's inequality therefore give total Bayes cost of the limit no greater than the limiting optimum. Because `c_1>0`, noncompletion costs infinitely many positive charges, so the survival-product expression already implements the noncompletion convention. The limit schedule is admissible and optimal. A nondecreasing sequence in a finite alphabet is eventually constant. If its terminal action failed to cover a positive amount of prior mass, that mass would never complete, contrary to finite optimal cost. The final assertion when `w(Theta\A_{m-1})>0` follows. QED.

## 6. A continuous-action version with explicit domain conditions

Let the unknown threshold lie in `[1,L]`, and let the allowed action domain be exactly `[1,L]`. Action `b` covers thresholds `x<=b`, has known measurable success probability `p(b) in [0,1]` on every covered threshold, and costs a positive finite nondecreasing measurable function `c(b)`. Assume `p(L)>0`.

For every finite prior on `[1,L]`, the infimum Bayes cost over all policies equals the infimum over deterministic nondecreasing finite prefixes followed by perpetual action `L`.

The proof is identical. In the finite-prefix uncrossing, rank only the finitely many action values originally present, together with `L`, and use that finite rank sum in (G.10). The positive bound `c(b)>=c(1)>0` justifies (G.11), with terminal bound `c(L)/p(L)`. No lower bound on `p(b)` away from the terminal action is required. No attainment assertion is made for the continuous-action version without further regularity.

The explicit action domain matters. When `p(b)` varies, an action `b>L` cannot in general be rounded down to `L` while preserving its success probability. The original fixed-`p` proof used such clipping legitimately. This extension does not silently reuse it. Likewise, choosing a compact hidden-threshold window alone does not automatically impose a compact action domain.

## 7. Exact boundary counterexamples

### 7.1 Dropping nondecreasing charges can make nonmonotone strategies strictly better

Use thresholds `1,2,3`, prior masses `(4/5,1/10,1/10)`, and the nested actions covering the corresponding prefixes. Give the actions success probabilities and costs

\[
(p_1,p_2,p_3)=(1,1/2,1),\qquad
(c_1,c_2,c_3)=(19/10,1,3).                       \tag{G.12}
\]

The success probability of each action is constant across all types it covers. The only failed structural assumption is monotonicity of the costs.

The nonmonotone sequence `2,1,3` completes almost surely. Its cost is

\[
1+\left(\frac{11}{20}\right)\frac{19}{10}
  +\left(\frac3{20}\right)3
=\frac{499}{200}=2.495.                          \tag{G.13}
\]

Every finite-cost deterministic nondecreasing schedule has one of two forms, after deleting redundant repetitions of actions with success probability one. It either omits action one and uses `n` copies of action two before action three, or uses action one once, then `n` copies of action two, then action three. In the first case its Bayes cost is

\[
J_0(n)=\frac{21}{10}+\frac n{10}
                  +\frac9{10}\,2^{-n}.
\]

Since `J_0(n+1)-J_0(n)=1/10-(9/20)2^{-n}`, its unique minimum is at `n=3`, with value `201/80=2.5125`. In the second case its cost is

\[
J_1(n)=\frac{12}{5}+\frac n{10}
                  +\frac1{10}\,2^{-n}.
\]

Its increments `1/10-(1/20)2^{-n}` are strictly positive, so its minimum is `J_1(0)=5/2`. Nondecreasing sequences that never reach action three have positive noncompletion probability at threshold three and infinite cost. Randomization cannot improve the minimum of these deterministic Bayes costs. Thus

\[
\inf_{\Pi\ \mathrm{nondecreasing}}J_w(\Pi)=\frac52
>\frac{499}{200}
\ge\inf_{\Pi\ \mathrm{arbitrary}}J_w(\Pi).        \tag{G.14}
\]

Even the effective ratios `c_i/p_i=(19/10,2,3)` are strictly increasing. Hence monotonicity of `c_i/p_i` cannot replace the nondecreasing-charge assumption in this generalization.

### 7.2 Type-dependent success within one covered set can also break the class

Use thresholds one and two with prior masses `(1/5,4/5)`. The lower action costs one, succeeds surely at threshold one, and fails surely at threshold two. The higher action costs two, but its success probabilities are `1/10` at threshold one and one at threshold two. Costs are nondecreasing and the positive-success sets are nested. What fails is the constant success probability across the types covered by the higher action.

The nonmonotone policy higher-then-lower costs

\[
2+\frac15\frac9{10}=\frac{109}{50}=2.18,
\]

and completes almost surely. A nondecreasing policy either starts with the lower action and has minimum cost `1+(4/5)2=13/5=2.6`, or uses only the higher action and has cost `(1/5)20+(4/5)2=28/5=5.6`. Repeating the lower action after its first failure is strictly wasteful. Thus every randomized nondecreasing policy has Bayes cost at least `13/5`, strictly larger than `109/50`.

Here a higher-action failure changes relative weights *within* the covered prefix. This is exactly the step for which (G.9) no longer holds.

The complete-class charges are known and independent of the hidden type. Consequently this theorem cannot be applied directly to a type-dependent analytical charge ell_theta(t) without a separate comparison. The explicit Gamma_p formula requires the additional common-probability and linear paid-bid assumptions of Part II.


---

# Part IV. Finite-window lower certificates, proper hard laws, and the two-type frontier

This part supplies a separate hazard-volume certificate and an exact two-type solution. The full fixed-p question, left open by the weaker certificate alone, is resolved by Part II.

## 1. Paid noisy-threshold model

An unknown threshold is a real number `x >= 1`. A bid `b > 0` costs exactly `b`, whether the trial succeeds or fails. A bid below `x` fails surely; a bid at least `x` succeeds with known probability `p in (0,1]`, independently on each attempt. Only failure and the chosen bid are observed before completion. A policy may use arbitrary fresh or pre-sampled randomness and may choose nonmonotone bids. Noncompletion is assigned infinite total cost. Write `C_p(x;Pi)` for expected total cost.

The informed value is exactly `x/p`. Indeed, the success probability of every bid divided by its cost is at most `p/x`; summing the disjoint success events over all reached histories proves the lower bound, and repeating `x` attains it.

Define

\[
\mathcal R_p=\inf_\Pi\sup_{x\ge1}\frac{p C_p(x;\Pi)}x.
\]

The action cost here is a **paid bid**, not the distance traveled by a physical searcher. Results about backtracking or travel distance on a half-line are not interchangeable with this model. In particular, the proof below never assumes that an arbitrary competing policy is monotone.

## 2. A sharp uniform factor four

### Theorem N1 (finite-window lower bound and a uniform sharp factor)

For `0< p<1`, put `q=1-p` and

\[
\alpha_p=\frac{-\log(1-p)}p,
\qquad
I(L)=4\log L-7+\frac{8+2\log L}{L}-\frac1{L^2}
\quad(L>1).
\]

Every randomized, possibly nonmonotone policy satisfies

\[
\sup_{1\le x\le L}\frac{p C_p(x;\Pi)}x
\ \ge\ \frac{I(L)}{\alpha_p\log L}.                 \tag{N1.1}
\]

There is one explicit randomized geometric policy, depending on `p` but not on `x`, such that

\[
\sup_{x\ge1}\frac{p C_p(x;\Pi)}x
\le \frac{2p}{-\log(1-p/2)}\le4.                   \tag{N1.2}
\]

Consequently

\[
\sup_{0< p\le1}\mathcal R_p=4,
\qquad
\lim_{p\downarrow0}\mathcal R_p=4.                  \tag{N1.3}
\]

The last equality is about the rare-success limit of the minimax value; the note does **not** claim that the displayed geometric strategy is exactly minimax at every fixed `p`.

#### Proof of the all-policy lower bound

Pre-sample all controller randomization. Until success, every observation is failure, so each realization of the random seed specifies a deterministic all-failure sequence `b_0,b_1,...`. Such pre-sampling is valid for standard Borel kernels and changes neither any conditional decision nor its joint law. It suffices to obtain the integral bound for each such sequence and then use Tonelli. Sequences leading to positive probability of noncompletion have infinite cost for that threshold and satisfy the bound trivially.

Parametrize the all-failure sequence by **normalized paid time**: trial `j` occupies an interval of length `p b_j`. Before that trial define

\[
A_x(t)=(-\log q)\sum_{k< j}{\bf1}_{\{b_k\ge x\}}.
\]

This remains constant throughout the paid-time interval for trial `j`. The probability of still being alive at the start of that trial, for threshold `x`, is exactly `exp(-A_x(t))`. Hence

\[
p C_p(x)=\int_0^\infty e^{-A_x(t)}\,dt.             \tag{N1.4}
\]

If the all-failure sequence has finite total paid length, append arbitrary positive bids; when noncompletion already has positive probability the original cost is infinite by convention. For policies of finite cost on the whole window, the representation above can therefore be used without a missing terminal contribution.

For each `t` and every `L>1`,

\[
\begin{aligned}
\int_1^L A_x(t)\,dx
&=(-\log q)\sum_{k< j}(\min\{b_k,L\}-1)_+\\
&\le(-\log q)\sum_{k< j}b_k\le\alpha_p t.           \tag{N1.5}
\end{aligned}
\]

This is the hazard-volume inequality. It uses only cumulative paid cost, and is indifferent to the order, repetition, or monotonicity of the bids.

We next solve a deterministic convex allocation problem. For `1<=z<=L` set

\[
s(z)=2(z-1-\log z),\qquad
a_z(x)=2\log(z/x)_+.
\]

Then `integral_1^L a_z(x) dx=s(z)`. For every nonnegative measurable `a` with `integral a<=s(z)`,

\[
\int_1^L\frac{e^{-a(x)}}{x^2}\,dx
\ge J_L(z):=\frac2z-\frac1{z^2}-\frac1L.            \tag{N1.6}
\]

Here is a direct certificate, avoiding any unverified infinite-dimensional KKT invocation. The strictly convex function `u -> e^{-u}/x^2 + u/z^2` on `u>=0` is minimized at `u=2 log(z/x)` when `x< z` and at zero when `x>=z`. Integrate this pointwise inequality and use `integral a<=integral a_z`; the linear resource term has the correct sign. Integrating `e^{-a_z}/x^2` explicitly gives `J_L(z)`.

Apply (N1.6) with `a(x)=A_x(t)` and `s(z)=alpha_p t`. The map `s` is continuous increasing from zero to `s(L)` (strictly after `z=1`). Tonelli and (N1.4) yield

\[
\begin{aligned}
\int_1^L\frac{p C_p(x)}{x^2}\,dx
&\ge\frac1{\alpha_p}\int_1^L
  \left(\frac2z-\frac1{z^2}-\frac1L\right)
  2\left(1-\frac1z\right)\,dz\\
&=\frac{I(L)}{\alpha_p}.                            \tag{N1.7}
\end{aligned}
\]

If the maximum competitive ratio on the window is `R`, the left side is at most `R log L`. This proves (N1.1), also after averaging over private seeds.

#### Proof of the upper bound

Fix `a>1` with `a q<1`, choose `U` uniformly in `[0,1)`, and bid

\[
b_j=a^{j+U},\qquad j=0,1,2,\ldots.
\]

Let `b_k` be the first bid at least `x`. The total prethreshold cost is at most `b_k/(a-1)`. After reaching that bid, failures are independent with probability `q`, so the expected eligible cost is `b_k/(1-aq)`. For every `x>=1`, the logarithmic overshoot of `b_k/x` is uniform in `[0,1)`, giving `E b_k/x=(a-1)/log a`. Thus

\[
\frac{p E C_p(x)}x
\le\frac{p^2 a}{(1-aq)\log a}.                     \tag{N1.8}
\]

Choose `a=1/(1-p/2)`. The right side becomes `2p/[-log(1-p/2)]`, which is at most four because `-log(1-u)>=u`. The condition `aq<1` holds for all `p>0`. For a finite threshold window one can cap every bid at `L`; this preserves success probabilities and decreases costs, so the same bound holds.

Letting `L` tend to infinity in (N1.1) gives `R_p>=4/alpha_p`. Since `alpha_p->1` as `p->0`, the upper and lower bounds give (N1.3). At `p=1`, the model becomes ordinary randomized online bidding; the historical exact constant `e` is a separate previously known statement, not a new conclusion of the hazard lower bound. QED.

### Corollary N2 (proper finite attempt distributions realize the lower bound)

Fix `p in (0,1)`, a threshold window `[1,L]`, and a number `K>=L/p`. At each new attempt let the random required **bid resource** equal `x` with probability `p` and `Kx` with probability `q`. This is a proper, finite, genuinely stochastic two-point scale family. The bid still costs `b` whether successful or not. Its minimax value over `[1,L]` is exactly the noisy-threshold game's value.

To prove this, any bid in `(L,K)` can be rounded to `L`, preserving its success probability `p` for every possible threshold and decreasing cost. Upon a selected bid `b>=K`, replace the entire continuation by repeated bids `L`. Those repeated bids succeed with probability `p` on every attempt for every `x in [1,L]`, with mean cost `L/p<=K<=b`. The replacement is a coordinatewise improvement even before counting any cost after the original selected bid. Bids at most `L` see only the first atom and coincide exactly with the noisy-threshold game. The same modifications apply at every live history with arbitrary private randomization. Thus neither defective attempt laws nor an infinite duration are required for the sharp uniform lower bound. QED.

The resource model maps to actual duration `hZ` with paid resource `b=t^beta`, hidden resource `x=h^beta`, and `Z` taking the proper finite values `1` and `K^(1/beta)`. Physical elapsed time and reached-history moment budgets require the separate compression/lifting theorem proved in Part I; Corollary N2 alone does not assert that actual elapsed-time costs equal paid bids.

### Corollary N2b (smooth, compactly supported shapes retain the lower bound)

Fix the parameters of N2 and `epsilon>0` small enough that the intervals below are disjoint. Let the independent resource multiplier `Y` have probability `p` in `[1,1+epsilon]` and probability `q` in `[K,K(1+epsilon)]`, with arbitrary distributions inside those intervals. In particular, each component can have a nonnegative `C^infinity` bump density of total mass one, so the mixture has a compactly supported smooth density and no atoms. A bid `b` succeeds if `xY<=b`.

For every `x,b`, the smooth success probability is at most the hard two-point success probability from N2, because `Y` is at least the corresponding lower endpoint within each component. Fixing any all-failure bid sequence, every survival product in the smooth model is therefore at least the corresponding survival product in the hard model. Thus the smooth expected paid cost is at least the hard cost for the same arbitrary randomized policy. This comparison covers all bids, including bids inside the two transition intervals.

The informed smooth value, denoted `O_sm(x)`, is at most `(1+epsilon)x/p`, obtained by repeating bid `(1+epsilon)x`; this bid has success probability at least `p`. Consequently every policy satisfies

\[
\sup_{1\le x\le L}\frac{C_{\rm sm}(x;\Pi)}{O_{\rm sm}(x)}
\ge\frac{I(L)}{(1+\epsilon)\alpha_p\log L}.          \tag{N2b.1}
\]

In particular, values arbitrarily close to four from below are forced by proper compactly supported smooth known shapes, by first taking a sufficiently large finite `L`, then small positive `p` and `epsilon`, with `K>=L/p`. The proof does not claim that the displayed smooth game is exactly equivalent to its hard counterpart, only the stated all-policy lower comparison. A deterministic scale rescaling puts the first duration bump below one and the second above one if the inherited convention `0< F(1)<1` is desired. For example set `Z=Y^(1/beta)/2` and let `H>=2`, so `H Z=(H/2)Y^(1/beta)` and the hidden resource is `x=(H/2)^beta`. QED.

## 3. Exact two-threshold stochastic minimax problem

Let the two possible thresholds be `a< b`, and put `r=b/a>1`. Bids smaller than `a` are useless and can be deleted, bids in `[a,b)` can be rounded to `a`, and larger bids can be rounded to `b`. Thus there are two useful actions. A low action costs `a` and has success probabilities `(p,0)`; a high action costs `b` and has success probabilities `(p,p)`. A high failure carries no information about which threshold is present. No monotonicity assumption is imposed on competing strategies.

For `q=1-p in (0,1)`, let `phi_q` be the linear interpolation of `q^k` on the nonnegative integers:

\[
\phi_q(k+u)=q^k(1-pu),\qquad k\ge0,\quad 0\le u\le1.
\]

### Theorem N3 (exact value, complete class, explicit least favorable prior)

There is a unique `m>0` satisfying

\[
(r-1)\phi_q(m)=\frac{pm}{r}.                       \tag{N3.1}
\]

The exact minimax competitive ratio is

\[
\mathcal R_{p,2}(r)=1+\frac{pm}{r}.                 \tag{N3.2}
\]

Write `m=k+u`, where `k=floor(m)` and `u in [0,1)`. An optimal policy chooses `K=k` with probability `1-u` and `K=k+1` with probability `u`, makes exactly `K` low attempts unless already successful, and then makes high attempts until completion. The policy is minimax even among all nonmonotone randomized history-dependent policies.

The normalized prior weight on the lower threshold can be chosen as

\[
\lambda_k=\frac1{1+r(r-1)q^k}.                      \tag{N3.3}
\]

This provides an explicit lower-bound certificate, not only a policy within a restricted family.

#### Bayes complete-class proof

For nonnegative unnormalized weights `(w_1,w_2)`, define

\[
V(w_1,w_2)=\inf_{k\in\{0,1,\ldots\}}
\left\{\frac{w_1[a+(b-a)q^k]}p
       +w_2\left(ka+\frac bp\right)\right\}.        \tag{N3.4}
\]

When both weights are positive the infimum is a minimum at a finite integer; when `w_2=0`, its limiting value is attained by repeating low actions forever. Formula (N3.4) is exactly the Bayes cost of `k` low actions followed by high actions. It is positively homogeneous, nonnegative, and at most `b(w_1+w_2)/p`.

Splitting `k=0` from `k>=1` gives the identity

\[
V(w)=\min\left\{\frac b p(w_1+w_2),
 a(w_1+w_2)+V(qw_1,w_2)\right\}.                   \tag{N3.5}
\]

Consequently the low action obeys

\[
a(w_1+w_2)+V(qw_1,w_2)\ge V(w),
\]

and the high action obeys, using homogeneity,

\[
b(w_1+w_2)+V(qw_1,qw_2)
=b(w_1+w_2)+qV(w)\ge V(w).                         \tag{N3.6}
\]

At every reached randomized history, apply the appropriate inequality to the unnormalized surviving type weights and average over its fresh action randomness. Summing to a finite number of attempts telescopes the potentials. For a finite-cost strategy, the residual total survival weight tends to zero, because every action has cost at least `a>0`; the residual `V` tends to zero by the displayed upper bound. Therefore every history-dependent strategy has Bayes cost at least `V(w)`. Infinite-cost strategies cannot improve it. The threshold policies attain (N3.4), proving the complete-class assertion for all Bayes objectives without assuming monotonicity.

#### Minimax certificate and formula

For a deterministic integer `K=k`, the two normalized costs are

\[
1+(r-1)q^k,\qquad 1+\frac{pk}{r}.                  \tag{N3.7}
\]

The first is strictly decreasing in `k`, and the second is strictly increasing. Their lower convex frontier is obtained by mixing adjacent integers, since `q^k` is strictly convex as a sequence. Equivalently, the interpolation `phi_q` is strictly decreasing and convex. Its intersection in (N3.1) exists and is unique, and the adjacent mixture described above makes the two expected costs equal to (N3.2).

For an explicit unrestricted lower bound, weight the normalized small-type cost by `lambda_k` and the normalized large-type cost by `1-lambda_k`. Among the thresholds (N3.7), the increment in this weighted cost from `j` to `j+1` is

\[
p\left\{\frac{1-\lambda_k}{r}
        -\lambda_k(r-1)q^j\right\}.                \tag{N3.8}
\]

It is negative for `j< k`, zero at `j=k`, and positive for `j>k`. Hence `k` and `k+1` are Bayes minimizers. The Bayes complete-class result applies after choosing actual unnormalized weights `w_1=lambda_k p/a`, `w_2=(1-lambda_k)p/b`. The adjacent mixture equalizes the two component costs, so its weighted value equals its maximum and is a lower bound on the maximum for every competing strategy. This establishes the exact minimax claim. QED.

For `p=1`, only `K=0,1` matter. The formula reduces continuously to

\[
\mathcal R_{1,2}(r)=1+\frac{r-1}{1+r(r-1)},
\qquad \sup_{r>1}\mathcal R_{1,2}(r)=\frac43
\quad\text{at }r=2.                               \tag{N3.9}
\]

This is the deterministic benchmark proved in Appendix B; it is not a separate stochastic contribution.

### Corollary N4 (a sharp rare-success two-type constant)

For every fixed `r>1`,

\[
\lim_{p\downarrow0}\mathcal R_{p,2}(r)
=1+\frac{W(r(r-1))}{r},                            \tag{N4.1}
\]

where `W` is the nonnegative Lambert function, defined by `W(z)e^{W(z)}=z`. The convergence is locally uniform in `r`, and the supremum also converges:

\[
\lim_{p\downarrow0}\sup_{r>1}\mathcal R_{p,2}(r)
=1+2W\left(\frac{e^{-1/2}}2\right).               \tag{N4.2}
\]

The value is approximately `1.477670062...`, with unique limiting worst cost ratio

\[
r_*=1+\frac1{2W(e^{-1/2}/2)}\approx3.09349.
\]

Proof: write `x=pm` and `z=r(r-1)`. The interpolation obeys `q^m<=phi_q(m)<=q^{-1}q^m`, so (N3.1) gives

\[
\frac{W(\alpha_p z)}{\alpha_p}
\le x\le
\frac{W(\alpha_p z/q)}{\alpha_p}.                 \tag{N4.3}
\]

The lower bound uses convexity of the exponential; the upper bound follows by placing `m` between its two neighboring integers. Since `alpha_p->1` and `q->1`, the sandwich proves (N4.1) locally uniformly. For `p<=1/2`, the same bound implies `x/r->0` uniformly as `r->infinity`, and `x/r->0` uniformly as `r->1`; for example `alpha_p<=2 log2`, `q>=1/2`, and `W(z)<=log(1+z)` give a common tail bound. Thus maximizing over a fixed compact interval incurs arbitrarily small error and proves convergence of suprema.

For the limiting function set `y=W(r(r-1))`. Its derivative has the sign of `r-y(r-1)`. Because `W(r(r-1))` strictly increases and `r/(r-1)` strictly decreases, there is exactly one maximizer. Put `delta=1/(r-1)` at that maximizer. The equations become `y=1+delta` and `delta^2 exp(1+delta)=1`, whence `delta=2W(e^{-1/2}/2)`. The excess ratio `y/r` equals `delta`. QED.

### Finite-p exact piecewise formula

For reproducibility, if the solution has `m in [k,k+1]`, then

\[
pm=\frac{(1+pk)q^k r(r-1)}{1+q^k r(r-1)},
\quad
\mathcal R_{p,2}(r)-1
=\frac{(1+pk)q^k(r-1)}{1+q^k r(r-1)}.              \tag{N5.1}
\]

The segment condition is

\[
\frac{pk}{q^k}\le r(r-1)
\le\frac{p(k+1)}{q^{k+1}}.                         \tag{N5.2}
\]

At segment endpoints either adjacent expression gives the same value. This yields an exact elementary procedure without numerical dynamic programming.

## 4. Boundaries and remaining work

1. The four lower bound is unrestricted over random and nonmonotone controls in the paid noisy-threshold model. It is not based on restricting controls to geometric schedules.
2. Corollary N2 gives exact equivalence for a proper two-point law; N2b gives an unrestricted lower-bound transfer to smooth compactly supported laws. The smooth game is not claimed to have an exact two-action reduction.
3. The model permits failures above the threshold. They are not treated as posterior elimination, which is exactly the obstruction in the prior deterministic bidding reduction.
4. The exact two-threshold answer is stronger than a generic infinite Bellman representation: it gives a finite adjacent-threshold mixture, a closed interpolation equation, and an explicit unrestricted least-favorable-prior certificate.
5. The four and two-type constants need a primary-literature comparison against stochastic search, restart, and noisy-bidding work. This note supplies proofs, not a claim that no earlier result exists. Classical water-filling/convex allocation and randomized geometric bidding are tools to attribute, not new inventions.
6. Part I states precisely whether physical elapsed time, failure-only fees, cutoff floors, and moment budgets are matched exactly or only in a limit. Those features are not collapsed into the paid action model in these statements.

---

# Part V. Quantitative budget-boundary and unknown-shape laws

## 1. Scope and the question closed

We retain the original model: a hidden scale is fixed throughout a search, successive attempt durations are independent copies of `h Z`, a failed attempt of cutoff `tau` costs `tau+c`, the successful attempt costs its actual duration, and every reached history obeys the conditional cutoff-moment budget. We prescribe a floor `eta>0` and write

\[
B=\eta^\beta+\Delta,\quad \delta=\Delta/\eta^\beta,\quad
x=h/\eta,\quad d=\eta+c.
\]

The new results concern `beta>=1`, `0< delta<=1`, `x>=1`, and a smooth known shape. No assumption on the long-time decay of the shape is needed except `Z< infinity` almost surely. The restriction `h>=eta` is explicit. For the original `H>=1` with a fixed `eta>1`, the omitted compact interval `1<=h< eta` has uniformly finite cost whenever `F(1/eta)>0`; it does not change any tail or diverging-prior conclusions below.

Let `F` be continuously differentiable on `(0,infinity)`, with nonnegative locally bounded derivative `f`, `F(0)=0`, `F(infinity)=1`, and

\[
u^{1-\beta}f(u)\longrightarrow0\qquad(u\downarrow0). \tag{A}
\]

Finite short-time exponent `kappa>beta` with `f(u)=O(u^{kappa-1})` satisfies (A). The Brownian shape `F(u)=erfc(u^{-1/2})` satisfies it for every finite `beta`. An atom at the cutoff or a merely Borel shape is not covered by this smooth theorem; the earlier atomic obstruction is preserved.

We use the original augmented objective

\[
G_h^c(\Pi)=M_h^c(\Pi)+c.
\]

The informed value is `O_h(delta)=inf_Pi G_h^c(Pi)`, where the policy knows `h`. All policies in this infimum obey exactly the same reached-history budget and floor. The unshifted value differs by `c`. The factor `d=eta+c` below is a natural attempt-cost scale; it is **not** a redefinition of the augmented objective.

The earlier manuscript established feasibility for every fixed positive slack, with constants allowed to diverge as the slack tends to zero. The results here identify that divergence, its exact informed leading constant, a single scale- and prior-independent policy attaining the crossover up to a fixed factor, and the resulting boundary phase diagrams for heavy and exponential priors.

## 2. A sharp local success envelope

Put

\[
p(x)=F(1/x),\qquad
m_\beta=\max_{u>0}\frac{F(u)}{u^\beta},\qquad
\ell_\beta(r)=\sup_{u>r}\frac{F(u)-F(r)}{u^\beta-r^\beta}.
\]

### Lemma S1. Secant efficiency

Under (A), `0< m_beta< infinity`, the maximum is attained at a positive finite point, `sup_{0< r<=1} ell_beta(r)< infinity`, and

\[
\ell_\beta(r)\longrightarrow m_\beta\quad(r\downarrow0). \tag{S1}
\]

**Proof.** Integrating (A) gives `F(u)=o(u^beta)` at zero. At infinity `F(u)/u^beta<=u^{-beta}` tends to zero. Continuity and properness give a finite positive attained maximum. For `r< u<=2`, the secant ratio is bounded by

\[
\sup_{0< v\le2}\frac{f(v)}{\beta v^{\beta-1}}<\infty
\]

by the Cauchy mean-value theorem. For `r<=1` and `u>=2`, it is at most `1/(2^beta-1)`. This proves uniform boundedness. Given `epsilon>0`, all ratios with `r< u<=epsilon` tend uniformly to zero as `epsilon` tends to zero, again by the derivative ratio. For `u>=epsilon` and `r` tending to zero, the secant ratio converges uniformly to `F(u)/u^beta`: the denominator is bounded below by `epsilon^beta-r^beta`, and the numerator corrections are `F(r)` and `r^beta`. Splitting these two regions proves the upper limit in (S1). Evaluating the ratio at an actual maximizer of `F(u)/u^beta` proves the lower limit. QED.

### Lemma S2. Conditional success bound

At every reached history of every admissible policy,

\[
\Pr(hZ\le\tau\mid\mathcal H,h)
\le \min\{1,\ p(x)+\delta x^{-\beta}\ell_\beta(1/x)\}. \tag{S2}
\]

**Proof.** For every cutoff `tau>=eta`, put `u=tau/h`, `r=eta/h`. The definition of `ell` gives

\[
F(\tau/h)-F(\eta/h)
\le \ell_\beta(\eta/h)h^{-\beta}(\tau^\beta-\eta^\beta).
\]

Conditioning and applying the same historywise budget gives (S2). The cap at one is exact and can be kept throughout. QED.

Let `a_h(t)=E min(hZ,t)` and `a_*=E min(Z,1)>0`. For `x>=1`, `a_h(eta)>=eta a_*`. The reached-history identity from the original manuscript yields

\[
G_h^c(\Pi)=\mathbb E_h\sum_{k=1}^{N}(a_h(K_k)+c),
\]

where `a_h(K_k)` denotes the cutoff-averaged truncated time at that reached history. Equivalently, one can prove the identity by summing the actual per-attempt truncated active time and putting the artificial fee on the final attempt. All sums are nonnegative. If completion fails with positive probability, the original convention gives infinite cost and every lower bound below is automatic.

The expected attempt count is at least the reciprocal of the right side of (S2), since the probabilities of success at the reached attempts sum to one. Consequently every admissible policy satisfies

\[
G_h^c(\Pi)\ge
\frac{a_h(\eta)+c}
 {\min\{1,p(x)+\delta x^{-\beta}\ell_\beta(1/x)\}}
\ge \frac{a_*d}{p(x)+C_\beta\delta x^{-\beta}}, \tag{S3}
\]

with a finite `C_beta` depending only on `F,beta`. There is no restriction to IID or finite-memory controllers in this lower bound.

## 3. One unknown-scale policy attains the whole crossover

### Theorem S3. Uniform smooth-shape crossover

There are positive finite constants `k,K`, depending only on `F,beta`, and a single policy `Pi_delta` that does not know `h` or its prior, such that for every `eta>0`, `c>=0`, `h>=eta`, and `0< Delta<=eta^beta`,

\[
k\frac{\eta+c}{F(\eta/h)+\Delta h^{-\beta}}
\le O_h(\delta)
\le G_h^c(\Pi_\delta)
\le K\frac{\eta+c}{F(\eta/h)+\Delta h^{-\beta}}. \tag{S4}
\]

The denominator is allowed to exceed one, but never exceeds two in this parameter range. Replacing it by its minimum with one changes the comparison by at most a factor two. No hidden small-`h` asymptotic is used.

**Construction.** In phase `j=0,1,...`, let

\[
T_j=\eta2^j,\qquad q_j=\frac{\delta}{2\,2^{\beta j}}.
\]

At each reached attempt in phase `j`, jointly sample a short label with cutoff `eta` with probability `1-q_j`, or a long label with cutoff `T_j` with probability `q_j`. A short failure repeats phase `j`; a long failure advances to `j+1`; success stops. The label is retained after sampling and is not conditioned on before enforcing the kernel budget. This distinction also makes phase zero, where both labels have the same physical cutoff, well-defined.

At each reached history,

\[
E(\tau^\beta-\eta^\beta\mid\mathcal H)
=q_j(T_j^\beta-\eta^\beta)\le\Delta/2.
\]

**Polynomial upper bound.** Fix `x=h/eta>=1`. A phase exits with probability

\[
s_j=q_j+(1-q_j)p(x)
\]

per trial. Its probability of exiting through a long failure is `q_j Q(2^j/x)/s_j<=Q(2^j/x)`. Thus its reach probability `R_j` is bounded by

\[
r_j=\prod_{i< j}Q(2^i/x).
\]

For every `p>0`, there is a constant `A_p(F)< infinity` such that

\[
\sum_{j\ge0}r_j2^{pj}\le A_p x^p\qquad(x\ge1). \tag{S5}
\]

To prove this, choose `U` with `Q(U)<=2^{-(p+1)}` and split the sum at the first `j_0` with `2^{j_0}>=Ux`. Before `j_0` the geometric sum is `O(x^p)`; after it the survival factors decay at least as `2^{-(p+1)(j-j_0)}`, yielding another `O(x^p)` sum. This also proves almost-sure eventual success, because the reached-phase probabilities tend to zero and each phase has an almost surely finite number of attempts.

The expected augmented running charge of a reached phase is at most

\[
\frac{(1-q_j)(a_h(\eta)+c)+q_j(a_h(T_j)+c)}{s_j}
\le T_j+\frac d{q_j}.
\]

Applying (S5) with `p=1,beta` gives

\[
G_h^c(\Pi_\delta)
\le \eta A_1x+\frac{2dA_\beta}{\delta}x^\beta
\le (A_1+2A_\beta)\frac{d x^\beta}{\delta}. \tag{S6}
\]

Here `beta>=1`, `x>=1`, `delta<=1`, and `eta<=d` were used explicitly.

**Floor-success upper bound, including active duration.** This second bound holds for *every* admissible policy when `p(x)>0`, not just the constructed one. Every cutoff is at least `eta`, so every attempt succeeds conditionally with probability at least `p(x)` and `E N<=1/p(x)`. Jensen's inequality and `beta>=1` give

\[
E(\tau\mid\mathcal H)\le B^{1/\beta}
=\eta(1+\delta)^{1/\beta}\le2\eta.
\]

The expected active time plus artificial fee at every reached attempt is therefore at most `2eta+c<=2d`. Reached-history summation yields

\[
G_h^c(\Pi)\le2d/p(x). \tag{S7}
\]

This step does not neglect the active time of rare long attempts. For `p(x)=0`, (S7) is interpreted as an infinite upper bound, while (S6) still applies to the constructed policy. Taking the smaller of (S6) and (S7), and using `min{A/a,B/b}<=(A+B)/(a+b)`, gives the final upper bound in (S4). The lower bound is (S3), with the uniform secant bound from S1. QED.

### Corollary S4. All priors and no extra adaptation logarithm

For every Borel prior on `H>=eta`, define

\[
\Psi_\delta=E\frac1{F(\eta/H)+\Delta H^{-\beta}}.
\]

The infimum Bayesian augmented cost over all failure-history policies, and the integrated informed value, both lie between `kd Psi_delta` and `Kd Psi_delta`. The upper bound uses the *same prior-independent policy* for every prior. Extended expectations are allowed. Thus the near-boundary adaptation loss is bounded by a fixed factor uniformly in the slack and the prior, rather than acquiring an additional logarithmic factor.

There is no hidden measurability assumption on the pointwise informed value. By the original informed single-kernel ratio identity, it is an infimum of renewal ratios. A feasible kernel can first be truncated and rounded down on a finite cutoff grid, with the floor retained; this preserves the moment inequality and approximates its success probability and expected truncated duration by continuity and integrability (`beta>=1`). For a strict budget one can additionally mix an arbitrarily small floor mass and approximate the remaining weights rationally. Thus the same infimum is obtained over a countable family of finite kernels with rational offsets from the floor and rational masses. Each ratio is Borel in `h`, and so is the value. Approximate Borel selections can be obtained by selecting the first such kernel within a prescribed error. These elementary observations justify the integrated informed benchmark without assuming an attained optimizer.

If additionally `F(u)=O(u^kappa)` for some `kappa>beta`, finite cost for any fixed `delta>0` is equivalent to `E H^beta< infinity`, while at `delta=0` it is equivalent to `E[1/F(eta/H)]< infinity`. The original feasibility result is recovered, with its formerly unquantified slack dependence now controlled.

## 4. Exact informed constant in every joint crossover regime

### Theorem S5. Exact joint informed asymptotic

Under (A), along **every** sequence `x=h/eta -> infinity`, `delta -> 0`, with arbitrary nonnegative fees (even varying along the sequence),

\[
\frac{O_h(\delta)}{\eta+c}
\left[F(1/x)+m_\beta\delta x^{-\beta}\right]
\longrightarrow1. \tag{S8}
\]

The quantities `eta` and `c` may vary: the proof depends only on `x,delta` after dividing by `eta+c`. This is a uniform joint statement, so no order between the hidden-scale limit and the budget-slack limit is imposed. It does not assert that the scale-unknown policy attains the exact constant one.

**Proof.** The lower bound (S3) with the unrelaxed numerator gives

\[
O_h(\delta)\ge
\frac{a_h(\eta)+c}{p(x)+\delta x^{-\beta}\ell_\beta(1/x)}.
\]

Since `a_h(eta)/eta=E min(xZ,1)->1`, its numerator divided by `d` tends to one uniformly in `c>=0`. The efficiency tends to `m_beta` by S1. Since both denominator terms are nonnegative, replacing the efficiency by `m_beta+o(1)` produces a relative `1+o(1)` error regardless of the relative sizes of the two terms.

For the upper bound choose an actual maximizer `u_*` of `F(u)/u^beta`. For large `x`, the legal IID kernel supported on `eta` and `h u_*`, with long-clock probability

\[
q=\frac{\delta}{x^\beta u_*^\beta-1},
\]

uses exactly the budget. Its success probability is

\[
p(x)+\delta x^{-\beta}
 \frac{F(u_*)-p(x)}{u_*^\beta-x^{-\beta}}
=p(x)+\delta x^{-\beta}(m_\beta+o(1)).
\]

Its numerator in the IID renewal ratio is at least `a_h(eta)+c` and at most

\[
E\tau+c\le\eta(1+\delta)^{1/\beta}+c
\le d+\eta\delta/\beta.
\]

It is therefore `d(1+o(1))`. The exact renewal ratio proves the matching upper bound. This also provides explicit approximate oracle kernels, so no existence or measurable-selection assumption on an abstract optimizer is used. QED.

For every fixed `x` with `p(x)>0`, the exact limit as `delta` decreases to zero is instead

\[
O_h(0)=\frac{a_h(\eta)+c}{p(x)}, \tag{S9}
\]

as required by the deterministic-floor kernel. The lower secant bound and that legal kernel prove convergence. Monotonicity of the admissible sets then proves monotone convergence of the integrated informed value for every prior, with infinity allowed. If the expected right side of (S9) is finite, the optimum *uninformed Bayesian* cost has that same limit, by squeezing it between the informed value and the deterministic-floor policy.

## 5. Finite short-time exponents: sharp power and logarithmic boundary laws

Assume in addition

\[
F(u)\sim a u^\kappa\quad(u\downarrow0),\qquad
1\le\beta<\kappa<\infty,\quad a>0,
\]

and retain (A). Set `s=kappa-beta` and

\[
x_\delta=\left(\frac a{m_\beta\delta}\right)^{1/s}.
\]

For the statements in this section `eta,c` are fixed, `X=H/eta>=1`, and `I_delta=E O_{eta X}(delta)` is the integrated informed augmented value. The optimum uninformed Bayesian cost has the same orders by S3-S4, but an identical leading constant is **not** claimed in the divergent cases.

### Corollary S6. Exact Pareto priors

If `Pr(X>x)=x^{-alpha}` for `x>=1`, the following complete alternatives hold.

1. `alpha<=beta`: every admissible policy has infinite prior mean for every `delta>0`.
2. `beta< alpha< kappa`:

\[
I_\delta\sim
\frac{d\alpha\pi}
 {a s\sin(\pi(\kappa-\alpha)/s)}
x_\delta^{\kappa-\alpha}. \tag{S10}
\]

3. `alpha=kappa`:

\[
I_\delta\sim \frac{d\kappa}{a(\kappa-\beta)}\log(1/\delta). \tag{S11}
\]

4. `alpha>kappa`: `I_delta` and the optimum uninformed Bayesian value converge to the finite exact floor-policy value in (S9), integrated over the prior.

**Proof of the divergent asymptotics.** S5 is uniform on all sufficiently large `x` and sufficiently small `delta`. The compact-scale contribution stays bounded because `F(1/x)>0` on compact intervals (this follows from the assumed positive short-time asymptotic and monotonicity). Thus whenever the comparison integral diverges it is legitimate to integrate (S8), after splitting at a large fixed `x`, and obtain

\[
I_\delta\sim d\alpha\int_1^\infty
\frac{x^{\kappa-\alpha-1}}{a+m_\beta\delta x^s}\,dx.
\]

For `beta< alpha< kappa`, substitute `x=x_delta t` and use

\[
\int_0^\infty\frac{t^{\kappa-\alpha-1}}{1+t^s}\,dt
=\frac\pi{s\sin(\pi(\kappa-\alpha)/s)}.
\]

The integral is finite exactly because both strict inequalities on `alpha` hold. This gives (S10). For `alpha=kappa`, direct substitution or splitting at `x_delta` gives `(alpha/a)log x_delta+O(1)`, giving (S11). The other alternatives follow from S4 and the monotone-convergence observation after S9. QED.

### Corollary S7. Regularly varying prior tails, including both endpoints

More generally let

\[
\Pr(X>x)\sim x^{-\alpha}L(x)
\]

with positive slowly varying `L`. For `beta< alpha< kappa`, the right side of (S10) is multiplied by `L(x_delta)`. At `alpha=kappa`, when `integral_1^infinity L(t)dt/t` diverges,

\[
I_\delta\sim\frac{d\kappa}{a}
\int_1^{x_\delta}\frac{L(t)}t\,dt. \tag{S12}
\]

If that integral is finite, the floor-policy expectation is finite and there is convergence to it instead. At `alpha=beta`, finite positive-slack cost holds if and only if `integral_1^infinity L(t)dt/t< infinity`; in that finite case,

\[
I_\delta\sim\frac{d\beta}{m_\beta\delta}
\int_{x_\delta}^\infty\frac{L(t)}t\,dt. \tag{S13}
\]

For `alpha< beta` the positive-slack cost is infinite; for `alpha>kappa` the floor-policy expectation is finite. These statements require no density for the prior.

**Justification.** For interior indices, the rescaled measures `Pr(X/x_delta in dt)/Pr(X>x_delta)` converge vaguely to `alpha t^{-alpha-1}dt`. Potter bounds dominate the test function `t^kappa/(1+t^s)` at zero and infinity because `beta< alpha< kappa`, yielding the displayed integral and constant. This argument can equivalently be written by Stieltjes integration by parts and elementary upper/lower power envelopes for `L`.

At `alpha=kappa`, put `t=x_delta`, `s=kappa-beta>0`, and

\[
A(t)=\int_1^t\frac{L(u)}u\,du,
\qquad
J_t=E\left[\frac{X^\kappa}{a[1+(X/t)^s]}\right].
\]

The needed comparison is first with the actual truncated moment:

\[
J_t=\frac1aE[X^\kappa;X\le t]+O(L(t)).            \tag{S7a}
\]

Indeed, on `X<=t` the difference from `X^kappa/a` is nonnegative in the direction of the latter and at most `X^{kappa+s}/(a t^s)`. The truncated-moment bound

\[
E[X^{\kappa+s};X\le t]=O(t^sL(t))
\]

therefore controls this difference by O(L(t)). On `X>t`, the comparison integrand is at most `t^s X^beta/a`, and

\[
E[X^\beta;X>t]=O(t^{-s}L(t)),
\]

so this upper portion is also O(L(t)). Both moment bounds follow from the tail-integral identity and Potter bounds, since s>0. They do not require a density for X.

Write `U(u)=Pr(X>u)` and `L_0(u)=u^kappa U(u)`, so `L_0(u)~L(u)`. The exact identity for X>=1 is

\[
E[X^\kappa;X\le t]
=1+\kappa\int_1^t\frac{L_0(u)}u\,du-L_0(t).     \tag{S7b}
\]

If A(t) tends to infinity, splitting the integral at a sufficiently large fixed point and using `L_0/L -> 1` gives

\[
\int_1^t\frac{L_0(u)}u\,du\sim A(t).
\]

Also `L(t)=o(A(t))`: for any fixed r>1, slow variation gives `integral_{t/r}^t L(u)du/u ~ L(t)log r`; comparison with A(t), followed by arbitrary enlargement of r, proves the claim. Thus (S7a)-(S7b) imply

\[
J_t\sim\frac\kappa a A(t).                      \tag{S7c}
\]

Theorem S5 and `F(1/x)~a x^{-kappa}` give `I_delta~d J_{x_delta}` whenever this comparison expectation diverges. More explicitly, on a sufficiently large fixed-scale tail their relative error is uniformly small for sufficiently small delta, while the complementary compact-scale contributions stay bounded. This proves (S12). No absolute O(L(t)) remainder is asserted after substituting L for L_0.

If `integral_1^infinity L(u)du/u` is finite instead, (S7b) and the untruncated tail-integral identity give `E X^kappa< infinity`. The exact floor value in (S9) is asymptotic to `(d/a)x^kappa` as x tends to infinity and is bounded on each compact scale interval. Its prior expectation is therefore finite. The pointwise zero-slack convergence and monotonicity established after (S9) yield convergence of the integrated informed value to this expectation. The optimum uninformed Bayesian value has the same limit by its lower bound from the informed value and its upper bound from the admissible deterministic-floor policy. The logarithmic-integral criterion concerns the upper tail; changing L on a fixed compact interval does not affect it.

At `alpha=beta` with an integrable logarithmic tail, the portion above `x_delta` is `(m_beta delta)^{-1}E[X^beta;X>x_delta]`, asymptotic to the right side of (S13) without `d`. The lower portion is `O(delta^{-1}L(x_delta))`. The latter is negligible because `L(x)/integral_x^infinity L(t)dt/t ->0` for an integrable positive slowly varying `L`. Bounds with transition points `(1±epsilon)x_delta`, followed by `epsilon` tending to zero, justify replacing the smooth denominator by these truncations. This proves the endpoint formulas and their conditions. These regular-variation tools are classical, not claimed as new.

## 6. Brownian attempts: exact logarithmic threshold and prior phases

For `F(u)=erfc(u^{-1/2})`,

\[
p(x)=\operatorname{erfc}(\sqrt x)
\sim a x^{-1/2}e^{-x},\qquad a=\pi^{-1/2}.
\]

The constant `m_beta` has the exact one-dimensional characterization

\[
m_\beta=z_\beta^{2\beta}\operatorname{erfc}(z_\beta),\qquad
\beta\operatorname{erfc}(z_\beta)
=\frac{z_\beta e^{-z_\beta^2}}{\sqrt\pi}. \tag{S14}
\]

There is exactly one positive solution. Indeed write

\[
A(z)=e^{z^2}\int_z^\infty e^{-t^2}dt
=\int_0^\infty e^{-2zs-s^2}ds.
\]

Then `z e^{-z^2}/(sqrt(pi)erfc(z))=z/(2A(z))` increases strictly from zero to infinity because `A` is positive and strictly decreasing, and `A(z)<=1/(2z)`. Differentiating `z^{2beta}erfc(z)` proves (S14) and uniqueness of the maximum.

Let `x_delta` be the larger root, for sufficiently small `delta`, of

\[
a e^{-x_\delta}x_\delta^{\beta-1/2}=m_\beta\delta.
\]

Then

\[
x_\delta=\log(1/\delta)
+(\beta-\tfrac12)\log\log(1/\delta)
+\log(a/m_\beta)+o(1). \tag{S15}
\]

This is the crossover location, including its logarithmic correction and shape constant. It is not merely a rough statement that the scale is logarithmic.

### Corollary S8. Brownian regularly varying priors

If `Pr(X>x)~x^{-alpha}L(x)` with `alpha>beta`, then

\[
I_\delta\sim
\frac{d\alpha}{m_\beta(\alpha-\beta)\delta}
x_\delta^{\beta-\alpha}L(x_\delta). \tag{S16}
\]

In particular an exact Pareto prior has the sharp informed blow-up constant `d alpha/[m_beta(alpha-beta)]` in front of `delta^{-1}(log(1/delta))^{beta-alpha}`. The same power and logarithmic rate holds for the unknown-scale optimum. Every `delta>0` is feasible when `alpha>beta`, whereas the zero-slack cost is infinite.

At `alpha=beta`, positive-slack feasibility again holds exactly when `integral_1^infinity L(t)dt/t< infinity`, and in that case (S13), now with the logarithmic `x_delta` from (S15), holds. At `alpha< beta`, or at `alpha=beta` with the logarithmic integral divergent, all positive-slack means are infinite.

**Proof.** The exact oracle comparison is

\[
I_\delta\sim d\,E\left[
\frac1{a X^{-1/2}e^{-X}+m_\beta\delta X^{-\beta}}
\right].
\]

For every fixed `epsilon>0`, below `(1-epsilon)x_delta` the integral is exponentially negligible relative to the target expression; above `(1+epsilon)x_delta` the denominator is uniformly asymptotic to `m_beta delta X^{-beta}`. The intervening interval contributes a fraction tending to zero as `epsilon` decreases to zero, by regular variation. Therefore

\[
I_\delta\sim\frac d{m_\beta\delta}E[X^\beta;X>x_\delta].
\]

The standard tail-integral identity gives `E[X^beta;X>x]~alpha x^{beta-alpha}L(x)/(alpha-beta)` for `alpha>beta`, and gives `beta integral_x^infinity L(t)dt/t` at the integrable endpoint `alpha=beta`. This proves the formulas. QED.

### Corollary S9. Brownian exponential priors and the critical exponential moment

Suppose the prior has a density with

\[
g(x)\sim C e^{-\gamma x}x^{-\alpha}L(x),\qquad C>0,\quad\gamma>0,
\]

where `L` is positive and slowly varying. For `0< gamma<1`,

\[
I_\delta\sim
\frac{d C\pi a^{-\gamma}}{\sin(\pi\gamma)}
(m_\beta\delta)^{\gamma-1}
x_\delta^{\beta(1-\gamma)+\gamma/2-\alpha}L(x_\delta). \tag{S17}
\]

For `gamma=1`:

* if `alpha<3/2`,

\[
I_\delta\sim\frac{dC}{a(3/2-\alpha)}
x_\delta^{3/2-\alpha}L(x_\delta); \tag{S18}
\]

* if `alpha=3/2` and `integral_1^infinity L(t)dt/t` diverges,

\[
I_\delta\sim\frac{dC}{a}\int_1^{x_\delta}\frac{L(t)}t\,dt; \tag{S19}
\]

* if `alpha>3/2`, or `alpha=3/2` with that logarithmic integral finite, the zero-slack mean is finite and both optimal values converge to the integrated exact floor-policy value.

For `gamma>1`, the zero-slack mean is finite and the same convergence holds. In the elementary choice `L=1`, the doubly critical case `gamma=1, alpha=3/2` grows as `(dC/a)log log(1/delta)`. Thus the exact Brownian exponential-moment boundary is resolved quantitatively, including its double-logarithmic threshold.

**Proof.** For `0< gamma<1`, set `x=x_delta+y` in the integral of the exact oracle comparison. For bounded `y`, the denominator divided by `m_beta delta x_delta^{-beta}` tends to `1+e^{-y}`. The density divided by `C e^{-gamma x_delta}x_delta^{-alpha}L(x_delta)` tends to `e^{-gamma y}`. Exponential envelopes control both tails in `y`; Potter bounds control the slowly varying factor. Hence the remaining integral is

\[
\int_{-\infty}^{\infty}\frac{e^{-\gamma y}}{1+e^{-y}}dy
=\frac\pi{\sin(\pi\gamma)}.
\]

Substituting `e^{-x_delta}=(m_beta delta/a)x_delta^{-(beta-1/2)}` gives (S17). At `gamma=1`, the part below the crossover contributes `(C/a)integral^{x_delta} x^{1/2-alpha}L(x)dx`; the transition and upper-tail parts are lower order in the divergent cases. The elementary integral or its slowly varying analogue gives (S18)-(S19). The finite cases are exactly integrability of `sqrt(X)e^X`, and then S9 and monotone convergence apply. QED.

## 7. A fully explicit genuinely stochastic oracle at finite slack

The asymptotic crossover can be complemented by a simple finite-parameter result. Take the shape

\[
F(u)=\min\{u^\kappa,1\},\qquad\kappa\ge1,
\]

which is nondegenerate and atom-free. Let `beta=1`, `B=eta+Delta`, and `h>eta`. If `B< h`, the informed optimum is attained by the IID two-point kernel

\[
\tau=\begin{cases}h&\text{with probability }q=\Delta/(h-\eta),\\
\eta&\text{otherwise},\end{cases}
\]

and its exact value is

\[
O_h(\delta)=
\frac{(1-q)\left(\eta-\eta^{\kappa+1}/((\kappa+1)h^\kappa)\right)
+q\,\kappa h/(\kappa+1)+c}
 {(1-q)(\eta/h)^\kappa+q}. \tag{S20}
\]

If `B>=h`, deterministic cutoff `h` is optimal and the unshifted mean is `kappa h/(kappa+1)`.

**Proof.** Cutoffs above `h` can be rounded down to `h`. For cutoffs in `[eta,h]`, success probability `F(t/h)` is convex in `t`, while

\[
a_h(t)=t-\frac{t^{\kappa+1}}{(\kappa+1)h^\kappa}
\]

is concave. Replacing any `t` by the mean-preserving endpoint mixture on `{eta,h}` weakly increases success probability and weakly decreases expected active time. This replacement can be made at every reached history while retaining all private history information. For a single kernel, its renewal ratio is therefore no smaller than that of an endpoint mixture of the same or lower mean. Among endpoint mixtures, the ratio is fractional linear in `q`, and it decreases because the pure-`h` ratio is smaller than the pure-`eta` ratio. Indeed for a deterministic cutoff `t<=h`,

\[
\frac{a_h(t)+c}{F(t/h)}
=h^\kappa t^{1-\kappa}-\frac t{\kappa+1}
+c h^\kappa t^{-\kappa}
\]

is strictly decreasing. Thus the endpoint mixture uses the largest allowed `q`, giving (S20), or `q=1` if `B>=h`. Finally, the original reached-history oracle-ratio identity shows that arbitrary informed history dependence cannot improve on the best single-kernel ratio. QED.

The shape in this finite-parameter proposition is only piecewise smooth at one; that is harmless in its direct proof. For `kappa>beta=1`, it also satisfies the local assumptions used in the crossover analysis, and `m_1=1`. This result is an exact stochastic oracle, not by itself an exact unknown-scale minimax factor.

## 8. Uniform recovery without knowing the attempt shape

The previous policy can be strengthened so that its comparison constants no longer depend on the full shape. This is a restricted unknown-shape result with explicitly common quantile and local regularity bounds, not a statement about arbitrary unknown runtime distributions.

Fix `beta>=1`, `p in (0,1)`, and `L>0`. Let `C(beta,p,L)` be the class of all proper positive attempt laws whose CDF is continuously differentiable on `(0,infinity)` and satisfies

\[
F(1)\ge p,\qquad
0\le f(u)\le L\beta u^{\beta-1}\quad(0< u\le2). \tag{S21}
\]

The long tail above two is otherwise unrestricted. No common finite mean, variance, tail-decay rate, or global upper density bound is imposed. Condition (A) is not required for this theorem. When it also holds, the preceding exact informed asymptotics remain available for each individual law.

### Theorem S10. Shape-uniform crossover competition

For this entire class there are positive finite constants `k(beta,L)` and `K(beta,p)`, and one policy knowing only `beta,p,eta,delta`, such that simultaneously for every `F in C(beta,p,L)`, `c>=0`, `x=h/eta>=1`, and `0< delta<=1`,

\[
k\frac{\eta+c}{F(1/x)+\delta x^{-\beta}}
\le O_h(\delta)
\le G_h^c(\Pi)\le
K\frac{\eta+c}{F(1/x)+\delta x^{-\beta}}. \tag{S22}
\]

The policy does not know the shape `F`, hidden scale, prior, or failure fee. Its cost is within `K/k` of the informed optimum uniformly over all those choices. The lower-bound constant depends on the stated local regularity bound; it is not silently universal over shapes with unbounded sharp local features.

**Proof.** Let

\[
R=\left\lceil\frac{(\beta+1)\log2}{-\log(1-p)}\right\rceil\ge1.
\]

Use the same cutoff `T_j=eta 2^j` and long-label probability `q_j=delta/(2 2^{beta j})`, but advance from scale `j` only after `R` long failures there. Short failures remain at the same scale and long-failure count. A success stops. Every reached-history kernel still uses at most half the slack.

The probability of passing a complete scale `j` is at most `Q(2^j/x)^R`; extra floor successes can only reduce it. Put `j_0=ceil(log_2 x)`. Once `j>=j_0`, every long attempt succeeds with probability at least `F(1)>=p`, so each complete-scale passage has probability at most

\[
q_*=(1-p)^R\le2^{-(\beta+1)}.
\]

For either exponent `a=1` or `a=beta`, the reached-scale sum is therefore bounded explicitly by

\[
\sum_j r_j2^{aj}\le A_a x^a,\qquad
A_a=2^a\left(\frac1{2^a-1}+2\right).
\]

The expected charge of a reached complete scale is at most `R(T_j+d/q_j)`: there are at most `R` successive long-label waiting subphases, each with the preceding phase bound. Consequently (S6) holds with the uniform constant `R(A_1+2A_beta)`. The floor-success bound (S7) was already independent of `F`. Taking the smaller bound gives (S22), for example with

\[
K=R(A_1+2A_\beta)+2.
\]

For the lower bound, (S21) gives `F(u)<=L u^beta` on `(0,2]` and the uniform secant bound

\[
\ell_\beta(r)\le C=\max\{L,(2^\beta-1)^{-1}\},\qquad0< r\le1.
\]

Take `v=min{1,(2L)^{-1/beta}}`. Then `F(v)<=1/2`, so

\[
E\min(Z,1)\ge v\Pr(Z>v)\ge v/2.
\]

The all-history lower-bound argument (S3) gives (S22) with

\[
k=\frac{v}{2\max\{1,C\}}.
\]

All constants and the policy's actual input information are now explicit. QED.

The uniform shape class includes smooth Brownian and finite-short-time-exponent families after fixing suitable common `p,L`; it also admits arbitrary proper changes to their far tails. The theorem does not claim that every fixed shape meets one universal prescribed pair `p,L`, nor that exact informed constants are attained by the unknown-shape policy.

## 9. Boundary and attribution cautions

* The exact leading constants in S5-S9 belong to the informed benchmark. The unknown-scale result is a uniform fixed-factor recovery of the entire crossover. Do not claim equality of informed and uninformed leading constants without an additional proof.
* `beta>=1` controls expected active time under the moment bound. It is essential to the displayed floor-success upper bound; no extension to `beta<1` is asserted here.
* The smooth condition (A), the low-slack range `delta<=1`, and `x>=1` are part of the theorem. Earlier Borel/atomic results and larger-budget regimes are retained separately, not silently replaced.
* The original positive-slack geometric simulation and reached-history ratio are inherited tools. The new statements are the uniform two-mechanism crossover, its exact efficiency constant in a simultaneous limit, and the resulting explicit prior-sensitive blow-up phase diagrams. Classical regular variation, elementary moment duality, and fractional-linear optimization are not claimed as inventions.
* The unknown-shape result is exactly the common-envelope class in S21, with constants depending on `beta,p,L`. No guarantee uniform over unrestricted unknown shape distributions or optimal unknown-scale leading constant is asserted.

---

# Part VI. Sharp minimax dependence on unknown shape

## 1. Statement and scope

Retain the original physical restart model, including failure-only observations, a charge c>=0 after failures, actual duration on the successful attempt, and the kernelwise conditional moment constraint. Fix beta>=1. Normalize the prescribed cutoff floor to eta=1 and fix any slack 0< delta<=1:

\[
\tau\ge1,\qquad
E[\tau^\beta\mid\mathcal H]\le1+\delta
\quad\text{at every reached history}.                 \tag{U1}
\]

The objective is the original augmented cost G=M+c. Let O_{h,F}(delta,c) be the informed optimum, with both h and the shape F known, under exactly the same constraint.

For p in (0,1) and L>0, write C(beta,p,L) for the class in S10:

\[
F(1)\ge p,\qquad
0\le f(u)\le L\beta u^{\beta-1}\quad(0< u\le2).       \tag{U2}
\]

Only the shape is unknown in the lower bound below: the controller is even allowed to know h, as well as beta,p,L,delta,c and the entire candidate family used in the proof. The attempts conditional on that one unknown shape remain IID. Knowing a candidate family is not knowing its realized member.

Let R_reveal(beta,p,L;delta,c) be the infimum, over such controllers allowed to use h, of their worst ratio G/O over h>=1 and over the subclass of C(beta,p,L) having a C-infinity density of compact support bounded away from zero and satisfying F(1)=p exactly. Let R_hidden denote the corresponding value when h is also unknown. Defining the infimum over policies with h as an input, rather than fixing one policy for one h, makes these quantifiers explicit.

### Theorem U1. Sharp order in the common quantile

For every beta>=1, c>=0, 0< delta<=1 and

\[
0< p<\min\{1/2,L/8\},
\]

one has

\[
\boxed{\displaystyle
R_{\rm reveal}(\beta,p,L;\delta,c)
\ge
\frac{1+c}{(1+\delta)^{1/\beta}+c}
\left(\frac Lp-1\right).}                         \tag{U3}
\]

In particular, with beta and L fixed, Theorem S10 and (U3) give

\[
R_{\rm reveal},\ R_{\rm hidden}
=\Theta_{\beta,L}(p^{-1})\qquad(p\downarrow0),       \tag{U4}
\]

uniformly for 0< delta<=1 and c>=0. The lower prefactor in (U3) is between 1/2 and 1. The upper bound follows from S10 for the larger class C(beta,p,L), so it also applies to the smooth compact subclass used here.

This closes a necessity question left by S10: its O(1/p) loss cannot be replaced by O(log(1/p)) or O(1) on that full class. The obstruction persists at any fixed positive slack, including delta=1; a limit delta down to zero is not needed. It also persists when the scale is revealed, so it is an unknown-shape obstruction rather than merely a cost of estimating h.

Two associated class boundaries follow. Without any common positive quantile bound, a fixed local regularity bound L does not permit a uniform competitive constant over all such smooth proper laws. Conversely, fixing F(1)=p but dropping the common local regularity bound also destroys any uniform constant, by letting L tend to infinity in (U3). These are statements about the indicated broad classes, not claims that every individually specified distribution class logically needs these two particular assumptions. The dependence on L in the sufficient bound of S10 is not matched here; (U4) is sharp in p for fixed L, not a joint Theta(L/p) theorem.

## 2. A survival lemma that retains the conditional budget

We first isolate the point needed to handle many rounds, correlations and arbitrary history dependence. Write the excess resource of a cutoff as

\[
b=\tau^\beta-1\ge0.
\]

Consider a family indexed by z with a probability measure nu(dz). At the fixed revealed h, suppose its success probability at cutoff resource w=1+b has a decomposition bound

\[
F_z(w^{1/\beta}/h)
\le\min\{1,C(w)+A_z(w)\},                         \tag{U5}
\]

where 0<=C<=1, A_z>=0, and

\[
C(1+b)\le\lambda b,
\qquad
\int A_z(1+b)\,\nu(dz)\le\zeta b.                \tag{U6}
\]

The envelopes depend on known family parameters but not on the unknown member for C. Assume s=lambda delta<1.

### Lemma U2. Common hazard versus hidden early opportunities

Every policy satisfying (U1) obeys, for each integer n>=0,

\[
\int \Pr_z(N>n)\,\nu(dz)
\ge(1-s)^n-n\zeta\delta.                         \tag{U7}
\]

Consequently, for every integer m>=0,

\[
\int E_z N\,\nu(dz)
\ge
\frac{1-(1-s)^{m+1}}s
-\frac{\zeta\delta}{2}m(m+1).                   \tag{U8}
\]

**Proof.** We may give the controller a legal cutoff kernel at every formal failure history: whenever a version of a kernel would violate (U1), replace it there by the point mass at one. Admissibility implies that this changes the process only on null histories for each allowed actual instance. This measurable replacement permits the following artificial processes without assuming that an impossible history automatically inherits a budget.

Generate the controller's all-failure branch recursively, using the specified fresh internal randomness and reporting a failure after each selected cutoff. This branch is independent of z. It is not obtained by conditioning on the entire private random seed, which would in general destroy a conditional moment constraint. Its cutoffs b_j retain

\[
E[b_j\mid\text{past controller history}]\le\delta
\]

and in particular E b_j<=delta. Take independent uniforms U_j, independent of all controller randomness and of z.

On this branch define a common success event by U_j<=C(1+b_j). Also define an extra event by

\[
C(1+b_j)< U_j
\le\min\{1,C(1+b_j)+A_z(1+b_j)\}.
\]

Their union is an artificial success event with conditional probability min{1,C+A_z}, which dominates the actual success probability by (U5). The usual inverse-CDF coupling therefore makes actual survival through n attempts at least the event that neither a common nor an extra success occurs in those n attempts. This coupling uses only cutoffs and failure histories; no unrealized duration is observed.

For the process stopped at the first common success, condition on its reached history before drawing its next cutoff. Its next common-success probability is at most lambda E[b_j|history]<=lambda delta=s. The common process uses the same globally legal kernels. Past common failures may change the distribution of earlier private states but do not alter this next-kernel bound. Induction gives

\[
\Pr(\text{no common success in the first }n)
\ge(1-s)^n.                                     \tag{U9}
\]

For the extra events use an unconditional union bound on the all-failure branch. Given b_j and z, the extra interval has length at most A_z(1+b_j). Independence of that branch from z, (U6), Tonelli, and E b_j<=delta give

\[
\int\Pr_z(\text{some extra event in the first }n)\nu(dz)
\le\sum_{j=1}^n E\!\int A_z(1+b_j)\nu(dz)
\le n\zeta\delta.                              \tag{U10}
\]

Subtracting (U10) from (U9) proves (U7). Its right side need not remain positive at large n; that causes no problem because we sum it only up to a finite m. The identity E N=sum_{n>=0}Pr(N>n), followed by summation to m, gives (U8). Infinite values obey the same nonnegative-expectation argument. QED.

The two controls in this lemma are deliberately different. The common success term uses a conditional hazard bound at every surviving history. The rare hidden opportunities use an unconditional prior average on the forced-failure branch. Replacing the first control by an unconditional one would not justify the geometric survival factor.

## 3. Construction of the smooth shape family

Fix a smoothing constant sigma in (1,2) and rho>=1. Choose a nonnegative C-infinity density phi supported in [0,1], integrating to one, with sup phi<=sigma. Such a density is obtained by convolving a normalized uniform density on a slightly shorter interval with a sufficiently small smooth compactly supported mollifier. The endpoints and all derivatives can be taken to vanish.

For a large parameter T set

\[
A=2,\quad R=\frac{pT}{2},\quad
H=\rho L T,\quad h=H^{1/\beta},\quad
a=1-\frac{\sigma p}{L}.                         \tag{U11}
\]

Take T large enough that R>A, h>=1 and aH>1. Since p< L/8 and sigma<2, a>3/4. Index the shapes by z in [A,R] and put p_z=z/T, so 0< p_z<=p/2.

It is simpler to prescribe the density of Y=Z^beta. Each translated and rescaled bump below uses phi:

1. An early bump of mass p_z on

\[
\left[\frac zH,\frac{(1+\sigma\rho)z}{H}\right].
\]

2. A middle bump of mass p-p_z on [a,1].

3. A far bump of mass 1-p on [K,K+1], where K is fixed with

\[
K>2^\beta,\qquad K\ge a/p.                      \tag{U12}
\]

The early bump has width sigma p_z/L and hence density at most L. The middle bump has width sigma p/L and hence density at most L as well. Their supports are disjoint: the largest possible early endpoint is

\[
\frac{(1+\sigma\rho)R}{H}
=\left(\sigma+\frac1\rho\right)\frac p{2L}
<\frac{3p}{2L}<\frac3{16}< a.                    \tag{U13}
\]

The far bump lies beyond 2^beta. Thus the resource density g_z(y) is bounded by L on 0< y<=2^beta. Transforming back gives

\[
f_z(u)=\beta u^{\beta-1}g_z(u^\beta)
\le L\beta u^{\beta-1}\quad(0< u\le2).
\]

Every shape is proper, has a C-infinity density of compact support bounded away from zero, and satisfies F_z(1)=p exactly. Its density vanishes on a neighborhood of zero, so it also meets condition (A) of the crossover note for every fixed member. The lower endpoint of that neighborhood need not be uniform over the family, which is precisely the allowed unknown-shape issue.

At the fixed physical scale h, the early attempt durations have beta-th resource in [z,(1+sigma rho)z]. In particular every actual attempt duration is at least A^(1/beta)>1. This will allow the direct physical-cost lower bound G>=(1+c)E N, without replacing elapsed cost by paid bid cost.

## 4. The two success envelopes

Let A_z(w) be the actual early-bump contribution to Pr((hZ)^beta<=w). Then

\[
A_z(w)\le\frac zT\,\boldsymbol 1_{\{w\ge z\}}.   \tag{U14}
\]

The other two bumps are bounded by the common envelope

\[
C(w)=\begin{cases}
0,&w< aH,\\
p,&aH\le w< KH,\\
1,&w\ge KH.
\end{cases}                                    \tag{U15}
\]

The middle mass is at most p, and the far bump cannot begin before KH, so (U5) holds. The last envelope deliberately dominates any early mass already counted at those larger cutoffs as well; overcounting success only weakens the lower bound and is harmless.

Set

\[
\lambda_T=\frac p{aH-1}.
\]

For w>=aH but below KH, C(w)=p<=lambda_T(w-1). For w>=KH the same bound follows from

\[
p(KH-1)\ge aH-1,
\]

because pK>=a and p<=1. Below aH it is immediate. Thus C(1+b)<=lambda_T b at every cutoff, including arbitrarily large cutoffs and the far-bump region.

Put the logarithmic prior

\[
\nu_T(dz)=\frac{dz}{z\ell_T},\qquad
\ell_T=\log(R/A)
\]

on the unknown shape member. This prior can be disclosed to the controller. Formula (U14) gives, for every b>=0,

\[
\begin{aligned}
\int A_z(1+b)\nu_T(dz)
&\le\frac{(\min\{1+b,R\}-A)_+}{T\ell_T}\\
&\le\frac b{T\ell_T}.
\end{aligned}                                  \tag{U16}
\]

Therefore Lemma U2 applies with

\[
\zeta_T=\frac1{T\ell_T},\qquad
s_T=\lambda_T\delta,
\]

and, as T tends to infinity with the other construction parameters fixed,

\[
s_T\longrightarrow0,
\qquad
\frac{\zeta_T}{\lambda_T}
=\frac{a\rho LT-1}{pT\ell_T}\longrightarrow0.    \tag{U17}
\]

## 5. Long-run control and the physical cost lower bound

Fix any k>0 and take m_T=floor(k/s_T). Multiplying (U8) by s_T, using (U17), and letting T tend to infinity gives uniformly over all admissible controllers, including controllers chosen separately for each T,

\[
\liminf_{T\to\infty}
s_T\int E_zN\,\nu_T(dz)
\ge1-e^{-k}.                                   \tag{U18}
\]

Indeed the geometric term tends to 1-e^{-k}, while the subtracted term is at most

\[
\frac12\frac{\zeta_T}{\lambda_T}
\bigl(k^2+ks_T\bigr),
\]

which tends to zero. Now let k increase to infinity. This proves

\[
\liminf_{T\to\infty}
s_T\int E_zN\,\nu_T(dz)\ge1.                   \tag{U19}
\]

All successful actual durations and all cutoffs are at least one. On a completing path the augmented cost equals the sum of the actual truncated attempt durations plus cN, so it is at least (1+c)N. On noncompleting paths the cost is infinite by the original convention. Thus, writing d=1+c,

\[
\int G_{h,F_z}(\Pi)\nu_T(dz)
\ge d\int E_zN\nu_T(dz).                        \tag{U20}
\]

This is where the successful-attempt cost convention is used. There is no substitution of a bid charge for a physical duration in this proof.

## 6. A common informed upper bound

For a controller informed of z, use an IID two-point cutoff kernel at one and

\[
t_z=[(1+\sigma\rho)z]^{1/\beta},
\qquad
q_z=\frac{\delta}{(1+\sigma\rho)z-1}
\]

as the probability of the long cutoff. The denominator is greater than one, so q_z lies in (0,1). The kernel uses exactly the allowed excess beta-moment delta. The floor cutoff never succeeds. The long cutoff includes the entire early bump and none of the middle bump by (U13), so its success probability is exactly p_z. The single-round success probability is q_z p_z.

Let a_{h,F_z}(t)=E min(hZ,t). The renewal identity for the original augmented objective gives

\[
G=\frac{E\,a_{h,F_z}(\tau)+c}{q_zp_z}.
\]

Since beta>=1, the numerator is at most

\[
E\tau+c\le(1+\delta)^{1/\beta}+c=:D_\delta.
\]

It follows for every z in the family that

\[
O_{h,F_z}(\delta,c)
\le D_\delta\frac{(1+\sigma\rho)z-1}{\delta(z/T)}
\le D_\delta\frac{(1+\sigma\rho)T}{\delta}
=:\overline V_T.                               \tag{U21}
\]

Using an upper bound on the informed optimum is the correct direction for a competitive lower bound. Other informed policies can only improve the benchmark and strengthen the conclusion.

## 7. Completion of the minimax lower bound

For every unknown-shape controller at this common known h,

\[
\sup_{z\in[A,R]}
\frac{G_{h,F_z}(\Pi)}{O_{h,F_z}(\delta,c)}
\ge\frac1{\overline V_T}
\int G_{h,F_z}(\Pi)\nu_T(dz).
\]

Combining (U19)-(U21) yields, uniformly in the choice of controller,

\[
\liminf_{T\to\infty}\sup_z\frac{G_{h,F_z}(\Pi)}{O_{h,F_z}}
\ge\frac d{D_\delta}
\frac{a\rho L}{p(1+\sigma\rho)}.                 \tag{U22}
\]

The worst-case problem includes every T and rho used in this construction. First let rho tend to infinity, with the T-limit already taken, and then let sigma decrease to one. Since a=1-sigma p/L, the last factor tends to

\[
\frac Lp-1.
\]

This proves (U3). These nested limits only select increasingly difficult finite, smooth, compactly supported instances; no individual attempt law is defective or has infinite support in the construction.

For fixed beta and L, S10 uses R=ceil((beta+1)log2/[-log(1-p)]) long repetitions per scale. Its stated constants therefore give R_hidden<=C_{beta,L}/p for small p, uniformly in delta and c. Since knowing h can only improve the minimax value, R_reveal<=R_hidden. Formula (U3) supplies the matching lower order and proves (U4). QED.

## 8. What has and has not been established

The new lower bound uses the same physical cost, fixed floor, per-history moment budget, independent attempts, and failure-only information as the sufficient theorem. It covers arbitrary randomized and correlated controllers; the proof preserves the conditional budget instead of fixing a random seed and treating the sampled schedule as individually admissible. The hard shapes are smooth and proper with a fixed common quantile, and the scale may be revealed.

The exact result is sharp dependence on p, with the finite-slack bound (U3). It does not identify the exact numerical robust minimax constant, the sharp simultaneous dependence on L, or a necessary-and-sufficient condition for every possible custom family of shapes. Those remain outside the proved claim. The result strengthens the structural scope of S10. Its relation to the inspected literature is discussed in the introduction.

---

# Part VII. Unshifted physical competition and the compact-support shape classification

## 1. Model and the comparison being classified

Use the original hidden-scale model: `h >= 1` is fixed during the search, each attempt has an independent fresh duration `hZ`, a failure costs its cutoff plus `c > 0`, a success costs its actual duration and has no fee, and every reached-history cutoff kernel satisfies `E tau^beta <= B`. All cutoffs are finite and strictly positive; arbitrary history dependence and private randomization are allowed. The shape F is known, while h and its prior are unknown. Write

\[
a_h(t)=E\min\{hZ,t\},\quad Q_h(t)=\Pr(hZ>t),\quad
V_h^{B,c}=\inf_{\Pi\text{ informed of }h}M_h^c(\Pi).
\]

The cost in this part is the **unshifted physical mean** M. Its comparator is the informed optimum under the same conditional moment budget. It is neither a quantile benchmark nor a sum of fully paid cutoffs.

The shape assumptions of the foundational Theorem T3 are sufficient throughout: F satisfies its short-time hypotheses with exponent `kappa >= 1`, including the super-polynomial alternative, and Z is positive and almost surely finite. In particular there are a constant `K >= 1` and policies `Psi_{B,c}`, independent of h and its prior, such that

\[
M_h^c(\Psi_{B,c})+c\le K(V_h^{B,c}+c)
\qquad(h\ge1,\ B,c>0).                         \tag{UC1.1}
\]

The results below use (UC1.1), the original duration lower bound `V_h^{B,c} >= k_0 h > 0`, and the stated endpoint hypotheses. They do not posit an unproved unshifted guarantee in (UC1.1).

Let `M_B` be the set of probability laws on positive finite cutoffs with beta moment at most B. For `mu in M_B`, define

\[
A_h(\mu)=\int a_h(t)\,d\mu(t),\quad
q_h(\mu)=\int Q_h(t)\,d\mu(t),\quad
n_h^c(\mu)=A_h(\mu)+cq_h(\mu).
\]

Thus n is precisely the expected cost of the first attempt, including its failure fee. Define the dynamic and static minimax quantities

\[
\mathcal R(B,c)=\inf_\Pi\sup_{h\ge1}
\frac{M_h^c(\Pi)}{V_h^{B,c}},\qquad
\mathcal L(B,c)=\inf_{\mu\in\mathcal M_B}\sup_{h\ge1}
\frac{n_h^c(\mu)}{V_h^{B,c}}.                    \tag{UC1.2}
\]

All infima permit approximating sequences. No optimizer is assumed to exist.

## 2. Exact informed value and reduction to one attempt

### Lemma UC1. The informed history-dependent optimum is a one-kernel ratio

For every fixed h, B and c,

\[
V_h^{B,c}=\inf_{\mu\in\mathcal M_B}
\frac{n_h^c(\mu)}{1-q_h(\mu)},                  \tag{UC2.1}
\]

where a zero success probability gives value infinity.

**Proof.** Denote the right side by v. Repeating any one kernel independently gives its displayed renewal ratio, so the informed optimum is at most v. Conversely every allowed kernel satisfies

\[
n_h^c(\mu)\ge v[1-q_h(\mu)].
\]

Apply this inequality at each reached history of any informed policy, multiply by that history's reach probability, and sum. The left side is its mean physical cost by Tonelli. For a policy completing almost surely, the right side is v times the sum of the probabilities of first success at all possible attempts, hence v. A policy not completing almost surely has infinite cost by the original convention. The same conclusion holds if some intermediate costs are infinite. Under the stated shape hypotheses a positive-success finite-cost two-point kernel exists for every h and B, and the duration lower bound makes v positive. Thus these manipulations require no subtraction of infinite quantities. QED.

The ratio formula is a renewal/one-step verification principle. That principle itself is classical; its use below retains the historywise moment constraint.

### Theorem UC2. A static first-attempt criterion for the dynamic problem

Under (UC1.1), for every B and c,

\[
\boxed{\max\{1,\mathcal L(B,c)\}
\le\mathcal R(B,c)
\le K[1+\mathcal L(B,c)].}                     \tag{UC2.2}
\]

Consequently a shape admits an unshifted competitive constant uniform in h, B and c if and only if the static first-attempt quantities `L(B,c)` are uniformly bounded.

**Proof.** The first kernel of every unknown-scale policy belongs to `M_B` and is the same for every h. Its total cost is at least its first-attempt cost, so `R >= L`. Every policy costs at least the informed infimum, so `R >= 1`.

For the converse, choose any admissible first kernel mu, then on failure discard its past state and run `Psi_{B,c}` with fresh randomness. Both the first kernel and every continuation kernel satisfy the same budget. Conditional on h the new attempt laws are fresh, so the expected cost is exactly

\[
A_h(\mu)+q_h(\mu)[c+M_h^c(\Psi_{B,c})].
\]

Using (UC1.1), `q_h <= 1`, and `K >= 1`, this is at most

\[
A_h+Kq_h(V_h+c)
\le KV_h+K(A_h+cq_h)
=K[V_h+n_h^c(\mu)].                            \tag{UC2.3}
\]

Take the supremum over h and then the infimum over mu. If L is finite, approximating kernels and a limit give the claimed upper bound; if it is infinite the upper statement is vacuous. This proves the equivalence without assuming a measurable family of informed optimizers. QED.

The theorem isolates the information obstruction in a single common cutoff kernel. Later adaptation still matters to achieve the recovery guarantee, but cannot remove a bad first failure.

## 3. A shape functional that gives a uniform unshifted guarantee

Define the survival function in resource coordinates by

\[
q_\beta(y)=\Pr(Z>y^{1/\beta}),\qquad y\ge0,
\]

and its optimal one-moment survival by

\[
r_\beta(m)=\inf\{E q_\beta(Y):Y\ge0,\ EY\le m\},
\qquad m\ge0.                                  \tag{UC3.1}
\]

The zero resource value here is a convenient closure convention. For m positive the same infimum is obtained with Y strictly positive: if a candidate law has mass at zero, replace that mass by a sufficiently small positive value and slightly thin its positive part toward that same small value, leaving its positive support locations unchanged. The increase in moment can be offset by the thinning, and both changes in expected survival tend to zero. If the candidate is concentrated at zero, a sufficiently small deterministic positive resource gives the limit directly.

The function r is the greatest convex minorant of q on the nonnegative half-line. Indeed mixtures show that r is convex; it is nonincreasing and lies below q by deterministic choices. Conversely every convex minorant of q that is bounded above is nonincreasing on this half-line, and Jensen's inequality makes it a lower bound for every expectation in (UC3.1). Nonnegativity and boundedness of q allow restriction to minorants between zero and one. This is ordinary one-moment convexification, not a new convex-analysis principle.

Let

\[
D_\beta(F)=\sup_{m>0:r_\beta(m)>0}
\frac{q_\beta(m)}{r_\beta(m)},                   \tag{UC3.2}
\]

with D infinite if `r(m)=0 < q(m)` at some m. Points where both are zero are immaterial.

### Theorem UC3. Uniform bound from the survival convexification ratio

If `D_beta(F) < infinity`, then

\[
\boxed{\mathcal R(B,c)\le
1+K\bigl[1+\max\{1,D_\beta(F)\}\bigr]}
\quad\text{for every }B,c>0.                    \tag{UC3.3}
\]

One explicit policy takes the deterministic first cutoff

\[
t=\min\{B^{1/\beta},c\},                       \tag{UC3.4}
\]

and on failure uses `Psi_{B,c}`. It does not know h or its prior.

**Proof.** First observe that, for every deterministic t with `t <= c` and every cutoff u,

\[
a_h(t)\le a_h(u)+cQ_h(u).                       \tag{UC3.5}
\]

For `u >= t` this follows from monotonicity of a. For `u < t`, integrate the nonincreasing survival function to get

\[
a_h(t)-a_h(u)=\int_u^t Q_h(v)\,dv
\le(t-u)Q_h(u)\le cQ_h(u).
\]

Average (UC3.5) over any admissible kernel and use UC1: division by its success probability can only increase its nonnegative numerator. Hence

\[
a_h(t)\le V_h^{B,c}.                            \tag{UC3.6}
\]

If `t=c`, then `a_h(c) >= cQ_h(c)`, so `cQ_h(t) <= V_h`. If instead `t=b=B^{1/beta} < c`, put `m=B/h^beta`. Every admissible kernel, after the change `Y=(tau/h)^beta`, has expected resource at most m. Thus its failure probability is at least r(m), and UC1 gives

\[
V_h^{B,c}\ge \frac{cr_\beta(m)}{1-r_\beta(m)}
\ge cr_\beta(m).                               \tag{UC3.7}
\]

If r equals one the value is infinite and the comparison is automatic; under the present shape hypotheses and positive m it is in fact less than one. When r is zero the finite-D hypothesis forces q(m) to be zero. In all cases with finite value,

\[
cQ_h(b)=cq_\beta(m)\le D_\beta(F)V_h^{B,c}.
\]

Finally the policy in (UC3.4) costs

\[
a_h(t)+Q_h(t)[M_h(\Psi)+c]
\le V_h+KQ_h(t)V_h+KcQ_h(t),
\]

which is bounded by (UC3.3). The first cutoff is legal because its beta moment is at most B. QED.

In particular `D=1` whenever `q_beta` is convex. For example, a Weibull survival `Q(u)=exp(-u^kappa)` has convex resource survival whenever `beta >= kappa`; its derivative calculation is elementary. More general finite D can hold without global convexity.

## 4. Compact-support necessity: an exact shape classification

Assume now that Z has finite essential upper endpoint `z_* > 1`, meaning

\[
\Pr(Z\le z_*)=1,\qquad Q(t)>0\quad(0\le t< z_*).
\]

No continuity or density is required. Set `y_*=z_*^beta` and `B_*=y_*`. On `0 < m < y_*` the function r is strictly positive. To see this, take `u=(m+y_*)/2`; Markov's inequality gives, for any `EY <= m`,

\[
E q_\beta(Y)\ge q_\beta(u)\Pr(Y\le u)
\ge q_\beta(u)(1-m/u)>0.                       \tag{UC4.1}
\]

Moreover `r(m) <= 1-m/y_*` for `m <= y_*`, by mixing resources zero and y_*. Thus `r(m)` tends to zero as m approaches y_* from below. For `m >= y_*`, both r(m) and q(m) are zero.

### Theorem UC4. Compact-support classification and a fixed-budget diagnostic

Under the standing shape assumptions, the following are equivalent:

1. `D_beta(F) < infinity`.
2. There is an unshifted competitive constant uniform in every `h >= 1`, `B > 0` and `c > 0`.
3. At the single fixed budget `B_*=z_*^beta`, the quantities `R(B_*,c)` have a bounded subsequence as c tends to infinity.

In addition,

\[
\liminf_{c\to\infty}\mathcal R(B_*,c)
\ge \sup_{0< m< y_*}
\frac{q_\beta(m)[1-r_\beta(m)]}{r_\beta(m)}.
                                                        \tag{UC4.2}
\]

In particular, if D is infinite then

\[
\boxed{\mathcal R(z_*^\beta,c)\longrightarrow\infty.}
                                                        \tag{UC4.3}
\]

This failure holds for one fixed known shape and one fixed budget. It is stronger than choosing a new hard shape as the fee changes.

**Proof: the informed large-fee limit.** For any fixed h, truncate any cutoff above `hz_*` to `hz_*`. Success and actual duration do not change, and resource decreases. Thus every candidate in UC1 may have `0 < tau <= hz_*`, whence `A_h <= hz_*`. With `m=B_*/h^beta`, (UC3.7) gives the lower bound, while kernels approaching the minimal failure r give

\[
\frac{cr}{1-r}\le V_h^{B_*,c}
\le\frac{hz_*+cr}{1-r}.                        \tag{UC4.4}
\]

The upper bound follows by taking the infimum limit over kernels with failure tending down to r; no minimizing kernel or zero cutoff is required. For `h > 1`, (UC4.1) and a positive-success feasible kernel give `0 < r < 1`. Consequently

\[
\lim_{c\to\infty}\frac{V_h^{B_*,c}}c
=\frac{r_\beta(B_*/h^\beta)}
       {1-r_\beta(B_*/h^\beta)}.               \tag{UC4.5}
\]

At `h=1`, the deterministic cutoff z_* is feasible and always succeeds, so `V_1^{B_*,c} <= EZ` for every c.

**Proof: any bounded-ratio sequence forces its first cutoff to z_*.** Suppose `c_j -> infinity` and policies Pi_j have worst-case ratios bounded by C. Let tau_j denote their first cutoff. At `h=1`,

\[
c_j E Q(\tau_j)\le M_1^{c_j}(\Pi_j)
\le C E Z.
\]

Thus `E Q(tau_j) -> 0`. For every fixed epsilon in `(0,z_*)`, the strictly positive number `Q(z_*-epsilon)` implies

\[
\Pr(\tau_j\le z_*-\epsilon)\longrightarrow0.
\]

The bounded random deficits `(z_*^beta-tau_j^beta)_+` therefore converge to zero in probability and in expectation. The moment budget gives

\[
E(\tau_j^\beta-z_*^\beta)_+
\le E(z_*^\beta-\tau_j^\beta)_+\longrightarrow0.
\]

Markov's inequality controls every fixed positive overshoot, so `tau_j -> z_*` in probability.

The survival Q is nonincreasing and right-continuous, hence lower semicontinuous, including at atoms under the hit-at-cutoff convention. For each fixed `h > 1`, convergence in probability and the nonnegative lower-semicontinuity inequality give

\[
\liminf_j E Q(\tau_j/h)\ge Q(z_*/h).
\]

For completeness, one may pass from any subsequence realizing the lower expectation limit to a further almost-sure convergent subsequence and apply Fatou. The first failure alone costs at least `c_j E Q(tau_j/h)`. Dividing by (UC4.5) yields

\[
C\ge\frac{Q(z_*/h)[1-r_\beta(B_*/h^\beta)]}
              {r_\beta(B_*/h^\beta)}.
                                                        \tag{UC4.6}
\]

If the liminf of the minimax ratios is finite, choose a sequence realizing that liminf and policies within `1/j` of the minimax infima. The preceding argument applies and proves (UC4.2) after taking the supremum over fixed h. If that liminf is infinite, (UC4.2) is immediate. The map `m=B_*/h^beta` ranges over the entire interval `(0,y_*)` as h ranges over `(1,infinity)`.

If r(m) is at least one half, then `q(m)/r(m) <= 2`. Otherwise (UC4.6) bounds this ratio by `2C`. Thus a bounded-ratio subsequence forces `D <= 2 max{1,C}`. This proves `3 implies 1`. Theorem UC3 proves `1 implies 2`, and `2 implies 3` is immediate. It also follows that D infinite precludes every bounded subsequence as c grows, proving (UC4.3). QED.

The criterion concerns the full survival curve after the moment-coordinate change. Density smoothness alone is not substituted for this condition. A separate smooth example can therefore be tested directly against UC4.

## 5. Regular upper endpoints: complete threshold and sharp high-fee exponent

Assume that the finite upper endpoint has a power survival law: for some fixed `alpha >= 0`, `epsilon_0 > 0`, and positive a and A,

\[
a\epsilon^\alpha
\le Q(z_*(1-\epsilon))
\le A\epsilon^\alpha
\qquad(0<\epsilon\le\epsilon_0).              \tag{UC5.1}
\]

When `alpha=0`, this means a positive terminal atom; it is not the convention `0^0=1` at the endpoint. At the endpoint itself Q is zero. By decreasing a and increasing A, the same comparison holds for every `0 < epsilon < 1`: away from zero, monotonicity, positivity below the essential endpoint, and `Q <= 1` provide the needed bounds.

### Theorem UC5. Endpoint regularity exactly determines the unshifted transition

For the class (UC5.1), with the other standing assumptions:

* If `alpha >= 1`, the shape admits a competitive constant uniform in h, B and c.
* If `0 <= alpha < 1`, then at the fixed budget `B_*=z_*^beta`,

\[
\boxed{\mathcal R(B_*,c)
=\Theta\left(c^{(1-\alpha)/(2-\alpha)}\right)
\qquad(c\to\infty).}                          \tag{UC5.2}
\]

All constants may depend on the fixed shape, beta and alpha, but not on c or h. In particular the original terminal-atom obstruction has the sharp order `sqrt(c)`, and the rate decreases continuously to the bounded regime at alpha one.

**Proof for alpha at least one.** After the change to moment coordinates, (UC5.1) and the elementary comparability of `1-v^{1/beta}` with `1-v` on `[0,1]` give positive constants a_1,A_1 with

\[
a_1(1-y/y_*)_+^\alpha
\le q_\beta(y)
\le A_1(1-y/y_*)_+^\alpha.                      \tag{UC5.3}
\]

The function `g(y)=(1-y/y_*)_+^alpha` is convex and nonincreasing when alpha is at least one. Jensen gives `r_beta(m) >= a_1 g(m)`, while `q_beta(m) <= A_1 g(m)`. Thus `D <= A_1/a_1`, and UC3 proves the assertion. No differentiability of F is needed.

**A global endpoint lower bound for alpha below one.** Write `Y=(tau/z_*)^beta` for the first cutoff at budget B_*. The resource version of (UC5.1) implies

\[
Q(\tau)\ge a_1(1-Y)_+^\alpha
\ge a_1(1-Y)_+,                               \tag{UC5.4}
\]

with the first expression at alpha zero interpreted as the indicator of `Y < 1`. Let `e=E Q(tau)`. Then

\[
E(Y-1)_+\le E(1-Y)_+\le e/a_1.                 \tag{UC5.5}
\]

Fix small positive epsilon and let `h=1+epsilon`. On a fixed interval `0 < epsilon <= epsilon_1`, the mean value theorem bounds

\[
(1+\epsilon/2)^\beta-1\ge k_1\epsilon
\]

for a constant k_1 positive for every beta positive. If `e >= a_1 k_1 epsilon/2`, then the first failure at `h=1` gives

\[
\frac{M_1^c}{V_1^{B_*,c}}
\ge\frac{ce}{EZ}\ge k_2c\epsilon.             \tag{UC5.6}
\]

Otherwise (UC5.5) and Markov show

\[
\Pr(\tau\ge z_*(1+\epsilon/2))\le1/2.
\]

On the complementary event,

\[
\frac\tau h\le z_*\left(1-
\frac{\epsilon}{2(1+\epsilon)}\right),
\]

so (UC5.1) gives first-failure probability at scale h at least `k_3 epsilon^alpha`, including alpha zero. It remains to give an informed upper bound. Fix any `eta in (0,z_*)`. The informed kernel mixes eta with `hz_*`, assigning the lower cutoff probability

\[
\rho_h=
\frac{(hz_*)^\beta-z_*^\beta}
     {(hz_*)^\beta-\eta^\beta}
\le k_4\epsilon.                              \tag{UC5.7}
\]

Its budget equals B_*. Ignoring possible successes at eta, the first long attempt succeeds, and its mean physical cost is at most

\[
hEZ+(\eta+c)\frac{\rho_h}{1-\rho_h}
\le k_5(1+c\epsilon).                         \tag{UC5.8}
\]

Consequently every policy, even with arbitrary later history use, satisfies

\[
\sup_{h\ge1}\frac{M_h^c}{V_h^{B_*,c}}
\ge k_6\min\left\{c\epsilon,
\frac{c\epsilon^\alpha}{1+c\epsilon}\right\}.
                                                        \tag{UC5.9}
\]

Take `epsilon=c^{-1/(2-alpha)}`. For large c, `c epsilon` tends to infinity and both displayed terms have order `c^{(1-alpha)/(2-alpha)}`. This proves the lower half of (UC5.2).

**Matching policy for alpha below one.** Set `delta=c^{-1/(2-alpha)}` for sufficiently large c. The first cutoff is `t_delta=z_*(1+delta)` with probability `1-rho_delta`, otherwise the same fixed eta, where

\[
\rho_\delta=
\frac{t_\delta^\beta-z_*^\beta}
     {t_\delta^\beta-\eta^\beta}=O(\delta).
                                                        \tag{UC5.10}
\]

After a failure run `Psi_{B_*,c}`. The policy is legal at every history and knows neither h nor its prior. Its first-attempt duration is at most `t_delta <= 2z_*`, hence at most a fixed multiple of `V_h >= k_0h`. Let q_h denote its first-failure probability. Put `x=h-1`. If `x <= delta`, the long cutoff always succeeds, so `q_h <= rho_delta`. If `delta < x <= 1`, the global endpoint upper bound gives

\[
q_h\le C\left[\delta+(x-\delta)^\alpha\right],
                                                        \tag{UC5.11}
\]

where at alpha zero the last term is one on the strictly positive range being considered. For `x >= 1`, simply use `q_h <= 1`.

On the other hand, (UC5.4) applied at scale h, Jensen for the positive-part function, and UC1 imply

\[
V_h^{B_*,c}\ge ca_1(1-h^{-\beta}).
\]

Combining this with `V_h >= k_0h` gives a constant k_7 positive such that

\[
V_h^{B_*,c}\ge k_7[1+c\min\{h-1,1\}].         \tag{UC5.12}
\]

For `x <= delta`, equations (UC5.10) and (UC5.12) give `c q_h/V_h <= C c delta`. For `delta < x <= 1`,

\[
\frac{c q_h}{V_h}
\le C\left[c\delta+
\frac{(x-\delta)^\alpha}{x}\right]
\le C\left[c\delta+\delta^{\alpha-1}\right].    \tag{UC5.13}
\]

The last inequality uses `x >= delta` and `alpha < 1`; it also holds for alpha zero. For `x >= 1`, this ratio is bounded by a fixed constant. Finally the recovery calculation gives

\[
\frac{M_h^c}{V_h}
\le C+K+K\frac{c q_h}{V_h}
\le C'\left[1+c\delta+\delta^{\alpha-1}\right].
\]

The two delta-dependent terms have the same order in (UC5.2). This proves the upper bound uniformly over all `h >= 1`. QED.

### Fixed positive cutoff floors do not alter the high-fee exponent

For every prescribed `eta in (0,z_*)`, the same high-fee order (UC5.2) holds when both policy classes are required to use cutoffs at least eta. The lower proof already uses an eta-respecting informed comparator. For the upper proof it suffices to replace the augmented recovery policy by a floor-respecting one satisfying (UC1.1) up to a constant depending on eta at the fixed budget B_* and all sufficiently large c.

Here is an explicit justification under the standing short-time assumptions. If `beta <= kappa`, use targets `T_j=z_* 2^j`, and in phase j choose T_j with probability

\[
q_j=\frac{B_*-\eta^\beta}{T_j^\beta-\eta^\beta},
\]

otherwise eta. A short failure repeats the phase; a long failure advances it. Ignore short successes only for domination. The expected count in a reached phase is `1/q_j <= C T_j^beta`, and its expected active duration is at most `T_j+eta/q_j`. Since `Z <= z_*` almost surely, the long attempt in the first phase `J >= 0` satisfying `2^J >= h` succeeds with certainty. Therefore no later phase can be reached. Bound each earlier phase's reach probability by one. The finite geometric sums give `sum_{j=0}^J T_j^beta = O(h^beta)` and `sum_{j=0}^J T_j = O(h)`, because `2^J < 2h` for all h at least one. Summing the phase bounds yields total count `O(h^beta)` and active duration `O(h+h^beta)`. Thus for `c >= 1` the augmented cost is `O(h+c h^beta)`, bounded by a constant multiple of `V_h+c` by T3 at fixed B_*.

If `beta > kappa`, use the constant cutoff eta. The short-time lower success bound and positivity on compact scales give `F(eta/h) >= k h^{-kappa}` for all h at least one. Its augmented cost is at most `C(eta+c)h^kappa`. For `c >= max{1,z_*}`, T3's saturated high-fee branch bounds `V_h+c` below by a positive multiple of `c h^kappa`. Thus this policy also provides the needed recovery estimate. These policies respect the floor, while their comparison is even with the unrestricted informed V; replacing that comparator by the larger floor-constrained value only weakens the claimed upper bound. This completes the floor version.

## 6. A nonzero convex terminal tail is sufficient

### Corollary UC6. Positive-tail convexity and decreasing tail densities

Suppose there is a finite `x_0 >= 0` such that `q_beta(x_0) > 0` and q_beta is convex on `[x_0,infinity)`. Then `D_beta(F) < infinity`, and UC3 gives an unshifted competitive constant uniform in h, B and c.

In particular, when `beta >= 1`, it suffices that for some `u_0 > 0` with `Q(u_0) > 0`, the entire tail on `[u_0,infinity)` is absolutely continuous with a nonincreasing density f there. The assumption excludes any terminal atom in that tail.

For compact support, the positivity at x_0, or at u_0 in the density formulation, is essential. Convexity of the identically zero survival beyond the support says nothing and does not satisfy this corollary.

**Proof.** Choose `x_1 > x_0` with `q_beta(x_1) > 0`, possible by right continuity. Write `q_1=q_beta(x_1)`, and choose a finite subgradient d of the finite convex function at x_1. Since q is nonincreasing, d is nonpositive. Define

\[
g_0(y)=
\begin{cases}
q_1+d(y-x_1),&0\le y\le x_1,\\
q_\beta(y),&y\ge x_1.
\end{cases}                                    \tag{UC6.1}
\]

The supporting-line inequality and the subgradient inequalities at the join show that g_0 is convex and nonincreasing on the entire nonnegative half-line. On `[0,x_1]` it is at least q_1 and has a finite maximum g_0(0). On `[x_0,x_1]` it is at most q_beta. Set

\[
\lambda=\min\left\{1,
\frac{q_\beta(x_0)}{g_0(0)}\right\}>0,
\qquad g=\lambda g_0.
\]

For `0 <= y <= x_0`, monotonicity gives `q_beta(y) >= q_beta(x_0) >= g(y)`. For `y >= x_0`, the supporting-line construction and `lambda <= 1` give the same inequality. Thus g is a nonnegative convex minorant of q. Jensen or the definition of r gives `r_beta >= g`. On `[0,x_1]`, the ratio q/g is at most `1/(lambda q_1)`; on `[x_1,infinity)` wherever q is positive, it equals `1/lambda`. Points where q is zero are ignored as in (UC3.2). Hence D is finite.

For the density claim, put `y=u^beta`. Almost everywhere on the asserted tail,

\[
q_\beta'(y)=-\frac1\beta f(u)u^{1-\beta}.
\]

Both f and `u^{1-beta}` are nonnegative and nonincreasing when beta is at least one. Their product is nonincreasing, so q_beta has a nondecreasing derivative there and is convex. Absolute continuity excludes an unaccounted survival jump. Positivity holds at `x_0=u_0^beta`. This proves the corollary. QED.

This condition identifies a broad positive class while explaining why ordinary smoothness alone is insufficient. A smooth density with infinitely many separated terminal bumps need not have a nonincreasing nonzero tail. Conversely, the corollary does not require the entire density or survival to have a prescribed shape near zero.

### Brownian first-passage application

For the original Brownian shape `F(u)=erfc(u^{-1/2})`, its density is

\[
f(u)=\pi^{-1/2}u^{-3/2}e^{-1/u}.
\]

For every beta positive, direct differentiation at `y=u^beta` gives

\[
q_\beta''(y)=
\frac{(\beta-1)f(u)-uf'(u)}{\beta^2u^{2\beta-1}}
=\frac{(\beta+1/2-1/u)f(u)}{\beta^2u^{2\beta-1}}.
                                                        \tag{UC6.2}
\]

It is nonnegative for `u >= 1/(beta+1/2)`. Brownian survival is strictly positive at every finite u. Hence the positive-tail convexity hypothesis holds for every beta positive, including beta below one, and `D_beta(F)` is finite. UC3 therefore supplies one unknown-scale policy for every B,c whose **unshifted physical cost** is within a constant depending only on beta of the informed value, uniformly over all `h >= 1`, `B > 0`, and `c > 0`.

The policy is explicitly the first cutoff `min(B^{1/beta},c)`, followed after failure by the foundational augmented-comparison policy. This is a direct application of the proved criterion, not an assumption that adding or removing the fee preserves competitive ratios. No optimal numerical constant is claimed. Thus the general negative result and the smooth compact counterexample do not preclude a full unshifted guarantee for this canonical physical first-passage law.

## 7. What is and is not classified

UC2 gives a general exact boundedness criterion in terms of one common first-attempt kernel. UC4 turns it into a necessary and sufficient **shape** condition for compactly supported laws. UC5 evaluates that condition and gives a matching high-fee rate for all finite power upper-endpoint exponents. The arguments cover every beta positive compatible with the foundational hypotheses; they are not restricted to the old atomic example's `beta > kappa > 1` range.

The criterion is not claimed necessary for all unbounded-support shapes: the compact proof uses the scale at which one feasible cutoff has certain first-attempt success. Nor does a bounded density by itself establish finite D; the shape of the full resource-survival curve matters. No exact optimal numerical competitive constant is asserted by UC2-UC5. The displayed power exponent in (UC5.2), the compact-support equivalence, and the fixed-budget divergence statement are exact at their stated levels.

Renewal verification, one-moment convexification, Jensen/Markov inequalities, and geometric continuation are established techniques. The mathematical increment here is their combination into the unshifted dynamic/static equivalence, the compact-support necessary-and-sufficient survival criterion, and the sharp endpoint-dependent high-fee law for the original physical cost and conditional budget. This is not an application of the paid quantile constant to a different denominator.

---

# Part VIII. A fixed smooth shape with unbounded high-fee competition

## 1. Exact conclusion and model

Keep the original failure-only restart model. A fixed hidden h>=1 multiplies IID copies of a known shape Z. A failed attempt with cutoff tau costs tau+c; a successful attempt costs its actual duration hZ and has no failure fee. At every reached history, before fresh cutoff randomness is sampled,

\[
E[\tau^\beta\mid\mathcal H]\le B.
\]

All policies may be randomized, correlated through their controller states, and depend on every observed failure and previous cutoff. They cannot observe an unrealized failed duration or the unknown h. Noncompletion has infinite cost.

Write V_h^c for the infimum of the **unshifted** actual mean M_h^c over controllers informed of h and obeying the same constraint. Set

\[
\mathcal R_F(c)
=\inf_{\Pi_c}\sup_{h\ge1}\frac{M_h^c(\Pi_c)}{V_h^c}.
\tag{US1.1}
\]

The policy in this infimum may know F,beta,B,c and the full construction below. There are two versions of (US1.1): unrestricted positive cutoffs, and cutoffs additionally constrained by the fixed floor tau>=1. In the floor version, the informed comparator obeys that floor too.

### Theorem US1. Smooth fixed-shape failure of unshifted uniform competition

For every fixed beta>=1 there is one fixed shape F, independent of c, with all the following properties:

* Z has a C-infinity density on the real line with compact support contained in [1/2,2], and 1/2< Z<2 almost surely.
* Its essential upper endpoint is exactly 2, with no atom there. The density and every derivative vanish at 2.
* F(1)=1/2. It satisfies the original super-polynomial short-time condition and the original polynomial upper-tail bound.

For this one shape and the **fixed budget B=2^beta**, both versions of (US1.1) satisfy

\[
\lim_{c\to\infty}\mathcal R_F(c)=+\infty.
\tag{US1.2}
\]

In fact the construction below gives

\[
\liminf_{c\to\infty}
\frac{\log\mathcal R_F(c)}{\sqrt{\log c}}\ge\frac14.
\tag{US1.3}
\]

For example, it implies R_F(c)>=exp((1/8)sqrt(log c)) for all sufficiently large c. This is a lower bound, not an assertion of the exact growth rate. The same conclusions hold if the supremum in (US1.1) is restricted to the countable compact scale set {1,h_2,h_3,...} constructed below, with h_n decreasing to one.

The shape may depend on the fixed exponent beta. It never depends on c, the policy, or the chosen hidden scale. Neither budget variation nor a shape-changing smoothing limit is used.

The benchmark is finite and positive at every h>=1. On any completing path the final successful duration alone is greater than h/2, so V_h^c>=h/2. Finiteness follows by an IID mixture of cutoffs one and 2h, putting probability `(2^beta-1)/((2h)^beta-1)` on the long cutoff; it obeys the budget, has a positive success probability, and has finite one-round cost. Thus the obstruction does not use a vanishing optimal runtime or an undefined competitive ratio.

## 2. A single C-infinity law, including the endpoint verification

It is convenient to construct the resource coordinate

\[
Y=(Z/2)^\beta.
\]

For n>=1 define

\[
A_n=2^{n+2},\qquad
a_n=e^{-A_n},\qquad
w_n=a_n/2.
\tag{US1.4}
\]

Then a_1=e^-8<1/64 and a_n=a_{n-1}^2 for n>=2. Fix a nonnegative C-infinity bump phi supported in (0,1) with integral one. Set

\[
S=\sum_{j\ge1}e^{-A_j^2},\qquad
C=\frac1{2S},\qquad
p_n=C e^{-A_n^2},\qquad
T_n=\sum_{j\ge n}p_j.
\tag{US1.5}
\]

Thus all p_n are positive and their sum is 1/2. Choose a normalized nonnegative C-infinity density psi_beta compactly supported in (4^-beta,2^-beta). Give Y the density

\[
g(y)=\frac12\psi_\beta(y)
+\sum_{n\ge1}\frac{p_n}{w_n}
\phi\!\left(\frac{y-(1-a_n)}{w_n}\right).
\tag{US1.6}
\]

The nth upper bump lies strictly inside

\[
[1-a_n,\,1-a_n/2].
\tag{US1.7}
\]

These intervals are disjoint, ordered increasingly, and accumulate only at one. The base bump lies below 2^-beta<=1/2, whereas every upper bump lies above 1-a_1>1/2. Consequently g integrates to one and its mass below 2^-beta is exactly 1/2.

For every derivative order k>=0,

\[
\left\|
\frac{d^k}{dy^k}
\left[\frac{p_n}{w_n}\phi\!\left(\frac{y-(1-a_n)}{w_n}\right)\right]
\right\|_\infty
\le C\,2^{k+1}\|\phi^{(k)}\|_\infty
e^{-A_n^2+(k+1)A_n}.
\tag{US1.8}
\]

The series of these bounds converges for every k. Uniform convergence of the derivative series therefore proves that g, extended by zero outside the displayed supports, is C-infinity on the real line. Every summand and each derivative is zero at y=1, so g^(k)(1)=0 for all k. This verifies smoothness at the accumulation point rather than merely smoothness inside each bump.

Define Z=2Y^(1/beta). Its density for z>0 is

\[
f(z)=\frac\beta2(z/2)^{\beta-1}g((z/2)^\beta).
\]

It is identically zero near zero. The change of variables is smooth near the entire positive support and near z=2, so extending f by zero to z<=0 makes it C-infinity on the real line. All its derivatives vanish at z=2. The random variable satisfies 1/2< Z<2 almost surely, F(1)=1/2, and Pr(Z>z)>0 for every z<2 because the upper bumps approach 2. Hence 2 is the essential upper endpoint even though there is no terminal atom.

The original short-time condition holds with kappa=infinity: F(u)=0 for u<=1/2, and F(u)<=2^m u^m on 0< u<=1 for every m>=1. Since Q(u)=0 for u>=2, a polynomial upper-tail bound also holds, for example Q(u)<=2/u for u>=1. Thus this shape lies inside the original attempt-law assumptions. These verifications are independent of c.

## 3. The nearby scales and an explicit informed comparator

For n>=2 put

\[
r_n=\frac{1+4a_n}{1-a_n},\qquad
h_n=r_n^{1/\beta},\qquad
\ell_n=1-a_{n-1}/4.
\tag{US1.9}
\]

Then h_n>1 and h_n decreases to one. Also

\[
r_n-1=\frac{5a_n}{1-a_n}\le6a_n.
\tag{US1.10}
\]

The normalized short resource ell_n/r_n is in the gap between bumps n-1 and n. Indeed, using a_n=a_{n-1}^2 and a_{n-1}<1/64<1/24,

\[
r_n(1-a_{n-1}/2)
\le1-a_{n-1}/2+6a_n
\le1-a_{n-1}/4=\ell_n,
\]

while

\[
\ell_n<1<1+4a_n=r_n(1-a_n).
\]

Therefore

\[
1-a_{n-1}/2\le\ell_n/r_n<1-a_n,
\quad
\Pr(Y>\ell_n/r_n)=T_n.
\tag{US1.11}
\]

At h=1 the deterministic cutoff 2 completes on the first attempt and has beta-moment exactly 2^beta. Thus, in both policy classes,

\[
V_1^c\le E Z<2.
\tag{US1.12}
\]

At h=h_n use an IID cutoff kernel whose **physical** resource (tau/2)^beta is ell_n with probability theta_n and r_n with probability 1-theta_n, where

\[
\theta_n=\frac{r_n-1}{r_n-\ell_n}
\le24\frac{a_n}{a_{n-1}}.
\tag{US1.13}
\]

The mean resource is exactly one, so this kernel obeys the same fixed conditional moment budget at every history. The short cutoff is 2 ell_n^(1/beta)>1 because beta>=1 and ell_n>1/2. The long cutoff is 2h_n>=2. The comparator is therefore valid even with the prescribed floor one.

The long cutoff succeeds surely. By (US1.11), the short cutoff fails with probability T_n. The one-round failure probability is theta_n T_n and the success probability is 1-theta_n T_n. Since T_n<=1/2 and 0< theta_n<1, the latter is greater than 1/2.

The cutoff-moment constraint and beta>=1 give E tau<=2. Hence the expected **actual truncated duration** in a round is at most two. The renewal identity for the unshifted objective gives

\[
V_{h_n}^c
\le\frac{2+c\theta_nT_n}{1-\theta_nT_n}
\le4+48cT_n\frac{a_n}{a_{n-1}}.
\tag{US1.14}
\]

No fee is charged after success in this calculation. The numerator contains c times the failure probability, rather than c itself. This improvement over the coarser augmented-cost bound is essential.

## 4. First-round lower bounds for arbitrary policies

### Lemma US2. A finite-fee two-scale certificate

For every c>0, n>=2, and admissible failure-only policy Pi_c independent of h,

\[
\max_{h\in\{1,h_n\}}
\frac{M_h^c(\Pi_c)}{V_h^c}
\ge
\min\!\left\{
\frac{c a_nT_n}{2},\
\frac{cT_n}{8+96cT_n a_n/a_{n-1}}
\right\}.
\tag{US2.1}
\]

This holds in both policy classes specified in Section 1.

**Proof.** Let tau be the first cutoff and W=(tau/2)^beta. The distribution of W is the same under h=1 and h=h_n, and E W<=1. Set

\[
q_1=\Pr(Z>\tau)=E\Pr(Y>W\mid W),
\]

the first-attempt failure probability at h=1. If W<1-a_n, all the upper bumps from n onwards fail, so

\[
q_1\ge T_n\Pr(W<1-a_n).
\tag{US2.2}
\]

The negative resource deviation satisfies

\[
E(1-W)_+
\le a_n+\Pr(W<1-a_n)
\le a_n+q_1/T_n.
\]

Because E W<=1, the positive resource deviation is at most the negative one. Markov's inequality therefore gives

\[
\Pr(W\ge1+4a_n)
\le\frac{E(W-1)_+}{4a_n}
\le\frac14+\frac{q_1}{4a_nT_n}.
\tag{US2.3}
\]

If q_1>a_nT_n, the fee on the first failure alone gives M_1^c>=c q_1. Together with V_1^c<2, this yields the first term of (US2.1).

If q_1<=a_nT_n, (US2.3) shows that W<1+4a_n with probability at least one half. Under h=h_n, every duration in the nth or a later upper bump has physical resource at least

\[
h_n^\beta(1-a_n)=r_n(1-a_n)=1+4a_n.
\]

Thus the first attempt fails on those bumps whenever W<1+4a_n. Independence of the fresh attempt and cutoff implies a first-failure probability at least T_n/2. Consequently

\[
M_{h_n}^c(\Pi_c)\ge cT_n/2.
\tag{US2.4}
\]

Dividing by (US1.14) yields the second term in (US2.1). All lower bounds charge only an actual first failure. Arbitrary future adaptation, private randomization and correlations cannot undo that incurred cost. Infinite-cost or noncompleting policies satisfy the lower bound automatically. QED.

## 5. Completion of the all-fee limit

The bound (US2.1) is independent of the policy. It therefore holds after taking its infimum and, since the full scale supremum includes both displayed scales, it lower-bounds R_F(c). For every fixed n, its right side tends as c increases to infinity to

\[
\frac{a_{n-1}}{96a_n}.
\tag{US1.15}
\]

Here the first term tends to infinity and the second tends to (US1.15). Since a_n=a_{n-1}^2, these limiting lower bounds tend to infinity with n.

More explicitly, given any target K>0, first choose one fixed n with a_{n-1}/(96a_n)>2K. The continuous increasing right side of (US2.1) then exceeds K for every sufficiently large c. Hence R_F(c)>=K for all such c. This proves the full limit (US1.2), not merely divergence along a subsequence. It does not assume that R_F(c) itself is monotone.

The proof remains valid after restricting the scale set to {1,h_2,h_3,...}. The informed cutoff rules used above all satisfy the floor one, while the first-round lower bound used no floor restriction. Thus both the unrestricted and floor-constrained minimax versions are covered without comparing an unconstrained policy to a more constrained oracle in the wrong direction.

## 6. Quantitative growth for the same fixed law

Define the increasing fee sequence

\[
c_n=\frac{a_{n-1}}{a_n^2T_n},\qquad n\ge2.
\tag{US1.16}
\]

At c=c_n the first term of (US2.1) is a_{n-1}/(2a_n), and the second is

\[
\frac{a_{n-1}/a_n}{96+8a_n}
\ge\frac1{104}\frac{a_{n-1}}{a_n}.
\]

Both terms in (US2.1) are increasing functions of c. Therefore, for all c>=c_n,

\[
\mathcal R_F(c)\ge\frac1{104}\frac{a_{n-1}}{a_n}
=\frac1{104}e^{A_n/2}.
\tag{US1.17}
\]

From A_{n+j}=2^j A_n and (US1.5),

\[
C e^{-A_n^2}\le T_n
\le\frac{C e^{-A_n^2}}{1-e^{-3A_n^2}},
\]

and hence

\[
\log c_n=A_n^2+\frac32A_n-\log C+o(1).
\tag{US1.18}
\]

For a general sufficiently large c choose n with c_n<=c< c_{n+1}. Then

\[
\sqrt{\log c}\le(2+o(1))A_n,
\qquad
\log\mathcal R_F(c)\ge A_n/2-\log104.
\]

This gives (US1.3). All constants and the entire bump sequence were fixed before the fee was chosen. The selection of n only locates a hard pair of scales inside one fixed instance family.

## 7. Why the elementary smoothing route is insufficient, and what this proves

The original T4 proof used a terminal atom of fixed mass. Replacing that atom once by a fixed-width smooth bump does not preserve its displayed first-failure estimate at scales h-1 tending to zero: the probability above a cutoff approaching the compact endpoint tends to zero, and a constant terminal-atom mass can no longer be used. That direct transfer is invalid. This observation alone does not establish a positive comparison theorem for every smooth endpoint.

The construction here resolves the remaining issue negatively for the unrestricted C-infinity class. Endpoint flatness still permits infinitely many increasingly separated tail bumps. At scale h_n the informed controller spends a fraction O(a_n/a_{n-1}) of attempts at a cutoff in the preceding gap, and those short attempts themselves fail only on tail mass T_n. Its failure fee is therefore proportional to cT_n a_n/a_{n-1}. An unknown-scale first cutoff either incurs an appreciable fee at h=1 or leaves a constant fraction of T_n exposed at h_n. This is the quantitative distinction used in (US2.1).

The shape has a density with zero regions between bumps; no claim is made here for every unimodal shape, for eventual concavity of a transformed survival function, or for a class imposing a common bound on the gap geometry. Part VII gives its own explicit positive classes and compact-support criterion. The example does show that ordinary C-infinity regularity, compact support, a density flat to every order at the endpoint, fixed positive time resolution, fixed budget, and a positive lower bound on possible successful durations do not by themselves restore an unshifted uniform constant.

Both the shape and the budget remain fixed throughout this result. No additional conclusion about a varying-budget regime is asserted. The original augmented comparison is unaffected: adding c to both costs removes exactly the exceptional significance of nearly certain first-attempt completion that the present lower bound exploits.

## 8. Verification and remaining boundaries

The proof is analytic. It explicitly verifies the single-law construction, endpoint smoothness, normalization, original law assumptions, legal oracle kernels, the exact failure-only fee convention, and the lower-bound quantifiers over all policies. Numerical experiments are not used as evidence for the infinite-fee conclusion.

The quantitative smooth-law statement is a lower bound, not an exact minimax growth rate. No global novelty conclusion is inferred from the construction alone.


---

# Appendix A. Full foundational classification and proofs

This appendix preserves the foundational manuscript verbatim. Its statements about limits of scope refer to this appendix; the new parts above address some of those limits under their own explicit hypotheses. In particular no claim of a sharp constant or a uniform slack limit is being retroactively inserted into the old theorems.

# Memory, restart costs, and moment budgets in hidden-scale search

## Exact feasibility and sharp resource laws for renewal and history-dependent protocols

**Research manuscript, 26 November 2026.** This is a mathematical research draft, not an externally peer-reviewed publication. No proof-assistant verification accompanies this version.

### Abstract

A hidden time scale is sampled once and remains fixed while independent attempts are restarted. Every reached history obeys the same prescribed positive moment budget for its restart clock. We first classify exactly which arbitrary Borel priors admit finite mean completion cost. For IID clocks, a weighted square-root sum of dyadic prior masses governs the regime between the first clock moment and the short-time success exponent. History-dependent clocks remove this obstruction, but any positive failure fee imposes an ordinary moment condition. We then prove matching optimal mean-cost bounds with constants uniform in the hidden scale, budget and positive fee. One explicit policy, knowing neither the scale nor its prior, attains the bounds against every controller informed of the scale and subject to the same budget. When the budget moment exceeds the finite short-time exponent, the optimal rate exhibits a fractional budget-fee balance and a capped geometric schedule attains it. This comparison uses the actual mean plus one fee. A two-scale lower bound proves that a uniform multiplicative comparison for the unshifted mean is impossible in general, even with a positive minimum cutoff. Finally, imposing a prescribed minimum cutoff creates an exact budget boundary: at equality the only clock is deterministic, whereas any positive budget slack restores the ordinary-moment feasibility class. For Brownian search this is a transition from an exponential-moment condition at the boundary to a power-moment condition above it. All constructions, including a positive minimum cutoff for the positive-fee performance bound, and all endpoint arguments are explicit.

## 1. Question, contribution, and relation to previous work

Restarting can reduce the mean duration of a random search, but one protocol must often serve targets whose distance or difficulty is unknown. The target is sampled once per search, not resampled after each failed attempt. Optimizing a restart law for the marginal mixture of attempt durations generally describes a different problem. We ask both which target priors permit finite mean cost under a common moment budget, and what cost is unavoidable at each hidden scale as the budget and failure fee vary.

Evans and Ray [1] study fixed-target uncertainty and derive target distributions conjugate to given IID restart laws, including conditions under which random clocks outperform sharp restart. Kuśmierz and Toyoizumi [2] already develop nonrenewal scale-free resetting and discuss finite mean search for random Brownian targets of finite variance. General restart identities and protocol-independent bounds are established subjects [3,4]. Neither the renewal ratio nor the usefulness of memory is claimed as new here.

Universal schedules and schedules for ensembles of algorithmic instances are studied in [5,6]. Luby, Sinclair and Zuckerman [6] compare schedules without runtime-distribution knowledge against an informed optimum and prove a logarithmic worst-case penalty. Scaman [11] gives geometric schedules with constant-factor guarantees for a fixed success quantile, then combines schedules to improve distribution-universal bounds. Thus a geometric schedule, zero-fee linear performance in a known-shape scale family, and the idea of comparison with an informed controller are not new. Their model of unknown entire runtime distributions differs from the known shape and unknown fixed scale studied here; the inspected models do not impose our historywise cutoff-moment constraint and positive fee on failures only. Our uniform comparison concerns that constrained class, and does not contradict a lower bound over all unknown runtime distributions.

Square-root allocation is classical in random search [8]. A fixed mean return-time constraint [9] and restart costs [10] also have precedents. Lorenz [12] shows why unrestricted continuous runtime classes need not admit the usual universal guarantees, including an obstruction associated with vanishing optimal runtimes. Our short-time exponent at least one and lower hidden-scale bound exclude that particular mechanism. The information-cost counterexample below instead uses a fixed admissible shape, positive fees and the conditional moment budget, and persists with cutoffs bounded below by one.

The net mathematical statements are as follows. T1-T2 give an exact feasibility classification over arbitrary priors and all admissible clocks, with a strict renewal-memory separation under identical budgets. T3 gives matching bounds uniform in the scale, budget and fee, including the fractional balance when the clock-moment order exceeds the short-time exponent. **A single policy independent of the hidden scale and its prior attains the optimal augmented-cost order against every scale-informed policy obeying the same conditional moment budget.** T4 proves the limitation of a purely multiplicative comparison for actual cost. T5 identifies the exact feasibility boundary when a positive minimum cutoff is prescribed. These are statements about specified mathematical policy classes, not a global novelty certificate or a claim of optimal numerical constants.

The proofs combine a dyadic success-resource inequality, reached-history summation, moment interpolation and survival-weighted geometric schedules. The terminal survival probability in the capped schedule is essential for parameter-uniformity. The positive-fee construction has a fixed positive minimum cutoff, while a separate theorem describes what changes when that minimum is prescribed in advance. Observed-path control, hard upper cutoff caps and full-search cumulative resource constraints remain outside the model.

## 2. Model and precise resource convention

### Definition D1. Hidden-scale attempt law

Let $H\ge1$ have an arbitrary Borel probability law $\pi$. It is sampled once and is not revealed to the controller. Conditional on $H=h$, the potential duration of each fresh attempt is $hZ_i$, where the $Z_i$ are independent copies of a strictly positive, almost surely finite random variable $Z$, independent of $H$ and of all fresh controller randomization. Write

$$F(u)=\Pr(Z\le u),\qquad Q(u)=1-F(u).$$

Assume $0\mathrel{<}F(1)\mathrel{<}1$ and, for some $K,\delta>0$,

$$Q(u)\le K u^{-\delta}\qquad(u\ge1). \tag{2.1}$$

The short-time behavior is one of the following:

* **Super-polynomial case, $\kappa=\infty$:** for every real $m\ge1$ there is a finite $C_m$ such that $F(u)\le C_m u^m$ for $0\mathrel{<}u\le1$.
* **Polynomial case, $1\le\kappa\mathrel{<}\infty$:** there are $c_*,C_*>0$ such that $c_*u^\kappa\le F(u)\le C_*u^\kappa$ for $0\mathrel{<}u\le1$.

This is an exact scale family. A density for $Z$ or for $H$ is not required. Constants may depend on the attempt law and on the displayed fixed parameters. The lower bound $H\ge1$ fixes a time unit and avoids a second, small-scale integrability problem.

### Definition D2. Policies, costs, and completion

At each reached attempt the controller chooses a finite, strictly positive random cutoff $\tau$. A hit at or before that cutoff terminates the search; otherwise the attempt lasts $\tau$, a fixed nonnegative overhead $c$ is charged, and the search restarts with a fresh $Z_i$. The overhead may be interpreted as elapsed restart time. It does not alter $H$ or the next attempt law. No overhead is charged after the successful attempt.

A **failure-only policy** is a measurable family of cutoff kernels indexed by the past chosen clocks, failure outcomes, and controller state. Each new cutoff is sampled with fresh randomness independent of $H$ and of the new attempt, conditional on that history. The policy does not inspect the within-attempt path, learn the unrealized duration of a failed attempt, or resample $H$.

Let $N$ be the number of reached attempts through the first success. On successful paths the total time is the sum of actual attempt durations plus $c(N-1)$. A path with no success has total time $+\infty$, including a finite-time accumulation of infinitely many failed attempts. We write $M_h^c$ for its conditional mean and $J^c=\int M_h^c\,d\pi(h)$.

### Definition D3. The same budget for both policy classes

Fix $\beta>0$ and $B>0$. Each cutoff kernel $\mu_{\mathcal H}$, at every allowed reached history $\mathcal H$ before the new cutoff is drawn, must satisfy

$$\int_0^\infty t^\beta\,\mu_{\mathcal H}(dt)\le B. \tag{2.2}$$

The bound is imposed on each kernel, not only on a prior average over histories. Since the kernel uses only observed history and fresh independent randomness, (2.2) remains valid conditional on $H=h$ and that history. An IID policy uses the same law $\mu$ every time, so its condition is exactly $\mathbb E_\mu\tau^\beta\le B$. There is no hard upper bound on an individual sampled cutoff and no separate budget on the number of resets.

### Definition D4. Prior quantities

For $n=0,1,\ldots$, set

$$w_n=\pi([2^n,2^{n+1})),\qquad
S_\beta(\pi)=\sum_{n\ge0}2^{\beta n/2}\sqrt{w_n}. \tag{2.3}$$

Empty bins contribute zero. In expressions involving $\min\{\beta,\kappa\}$, the convention for $\kappa=\infty$ is $\min\{\beta,\infty\}=\beta$.

## 3. Main classification

### Theorem T1. IID feasibility, with or without restart cost

For every fixed finite $c\ge0$, $\beta>0$, and $B>0$, an IID clock satisfying (2.2) and $J^c\mathrel{<}\infty$ exists if and only if the applicable condition below holds:

| Clock moment regime | Necessary and sufficient condition |
|---|---|
| $0\mathrel{<}\beta\mathrel{<}1$ | $\mathbb E H\mathrel{<}\infty$ |
| $1\le\beta\mathrel{<}\kappa$ | $S_\beta(\pi)\mathrel{<}\infty$ |
| $1\le\kappa\le\beta\mathrel{<}\infty$ | $\mathbb E H^\kappa\mathrel{<}\infty$ |

The middle row includes every finite $\beta\ge1$ when $\kappa=\infty$. If $\kappa=1$, that row is empty. The criterion concerns existence for every prescribed positive $B$, not a uniform bound as $B$ tends to zero.

### Theorem T2. Failure-only feasibility under the same conditional budget

Under precisely the policy and budget conventions of Definitions D2-D3:

* If $c=0$, a policy with $J^0\mathrel{<}\infty$ exists if and only if $\mathbb E H\mathrel{<}\infty$, for every $\beta,B>0$.
* If $c>0$, such a policy with $J^c\mathrel{<}\infty$ exists if and only if

$$\mathbb E H^r\mathrel{<}\infty,\qquad r=\max\{1,\min\{\beta,\kappa\}\}. \tag{3.1}$$

The sufficient policies can be chosen without knowing $\pi$ or $h$. The zero-cost policy can, for any $\varepsilon>0$, satisfy

$$M_h^0\le6Lh+2\varepsilon,\qquad Q(L)\le1/4,\quad L\ge1. \tag{3.2}$$

In the positive-cost regime $\beta\mathrel{<}\kappa$, the same construction has both $M_h^0=O(h)$ and $\mathbb E[N\mid h]=O(h^\beta)$; hence $M_h^c=O(h+h^\beta)$. When $\kappa\le\beta$, a fixed short cutoff instead gives $M_h^c=O(h^\kappa)$.

### Corollary C1. Strict renewal-memory separation with positive cost

Fix $1\le\beta\mathrel{<}\kappa$, any $B>0$, and any finite $c\ge0$. Let $H=2^n$ have probabilities

$$w_n=Z_\beta^{-1}\frac{2^{-\beta n}}{(n+1)^2},\qquad
Z_\beta=\sum_{n\ge0}\frac{2^{-\beta n}}{(n+1)^2}. \tag{3.3}$$

Then $\mathbb E H^\beta\mathrel{<}\infty$ but $S_\beta=\infty$. No budget-respecting IID clock has finite $J^c$, whereas a failure-only policy obeying the same conditional budget does. In particular, at $\beta=1$ the gap persists for every positive fixed restart overhead.

## 4. Universal duration and attempt-count lower bounds

### Lemma L1. Truncated duration and the renewal identity

Define, for $h\ge1$ and $t>0$,

$$a_h(t)=\mathbb E\min(hZ,t)=\int_0^t Q(s/h)\,ds,
\qquad p_h(t)=F(t/h). \tag{4.1}$$

For an IID clock let $A_h=\mathbb E_\mu a_h(\tau)$ and $P_h=\mathbb E_\mu p_h(\tau)$. If $P_h>0$, then

$$M_h^c=\frac{A_h+c(1-P_h)}{P_h}. \tag{4.2}$$

If $P_h=0$, the value is $+\infty$. All equalities allow infinite nonnegative expectations. Indeed, each reached attempt has expected duration $A_h$ and expected failure cost $c(1-P_h)$. The probability of reaching attempt $j+1$ is $(1-P_h)^j$. Tonelli and the geometric sum give (4.2). The identity for $a_h$ is the layer-cake formula, including laws with atoms and the stipulated hit-at-cutoff convention.

### Lemma L2. Every admissible policy pays a linear time cost

There is a finite $C_0\ge1$ with $F(u)\le C_0u$ for $0\mathrel{<}u\le1$: use $m=1$ in the super-polynomial case or $u^\kappa\le u$ in the polynomial case. Therefore

$$a_h(t)\ge Q(1)\min(t,h)
\ge c_0h\,p_h(t),\qquad c_0=Q(1)/C_0>0. \tag{4.3}$$

For $t\le h$ use the small-time bound on $F$; for $t\ge h$ use $p_h(t)\le1$. Conditional on a reached history and $H=h$, averaging over the fresh cutoff preserves (4.3). If the policy does not succeed almost surely, its mean is infinite by definition. Otherwise its disjoint success events have total probability one. Summing (4.3) over reached attempts by Tonelli gives

$$M_h^c\ge M_h^0\ge c_0h. \tag{4.4}$$

Consequently every finite-$J^c$ policy requires $\mathbb E H\mathrel{<}\infty$. This argument does not assume a geometric attempt count for a history-dependent policy.

### Lemma L3. Conditional budgets force an attempt-count moment

Put $a=\min\{\beta,\kappa\}$. There is a finite $D_a>0$ such that $F(u)\le D_a u^a$ for all $u>0$. For $a\mathrel{<}1$, the linear bound implies this on $(0,1]$; for $1\le a\mathrel{<}\kappa$ use the applicable power bound; at finite $a=\kappa$ use Definition D1. For $u>1$, enlarge the constant and use $F(u)\le1$.

At any reached history, the conditional power-mean inequality and (2.2) give

$$\Pr(\text{success next}\mid h,\mathcal H)
\le D_a h^{-a}\,\mathbb E[\tau^a\mid h,\mathcal H]
\le D_a B^{a/\beta}h^{-a}. \tag{4.5}$$

When success is almost sure, summing its disjoint events yields

$$\mathbb E[N\mid h]\ge
\frac{h^a}{D_aB^{a/\beta}}. \tag{4.6}$$

For $c>0$, it follows that

$$M_h^c+c\ge c\,\mathbb E[N\mid h]
\ge\frac{c h^a}{D_aB^{a/\beta}}. \tag{4.7}$$

Thus finite $J^c$ forces both $\mathbb E H$ and $\mathbb E H^a$ finite, equivalently (3.1), since $H\ge1$. The subtractive term $-c$ is retained: there is no restart after the successful attempt.

## 5. Proof of the IID classification

### Lemma L4. A Pareto clock below the first-moment threshold

Suppose $0\mathrel{<}\beta\mathrel{<}1$. Choose

$$\max\{\beta,1-\delta,0\}\mathrel{<}\alpha\mathrel{<}1$$

and the clock with survival $\Pr(\tau>t)=1$ for $0\le t\mathrel{<}1$ and $t^{-\alpha}$ for $t\ge1$. Its $\beta$ moment is $\alpha/(\alpha-\beta)\mathrel{<}\infty$, although its first moment is infinite. For every $h\ge1$,

$$P_h\ge F(1)h^{-\alpha}$$

and, by independent truncation,

$$\begin{aligned}
A_h&=\int_0^\infty Q(t/h)\Pr(\tau>t)\,dt\\
&\le1+\int_1^h t^{-\alpha}\,dt
+Kh^\delta\int_h^\infty t^{-\alpha-\delta}\,dt\\
&\le C_\alpha h^{1-\alpha},\qquad
C_\alpha=1+\frac1{1-\alpha}+\frac K{\alpha+\delta-1}.
\end{aligned} \tag{5.1}$$

Equation (4.2) now gives $M_h^c\le(C_\alpha h+ch^\alpha)/F(1)\le(C_\alpha+c)h/F(1)$. Together with L2, this proves the first row of T1 for finite moment, before adjusting its budget.

### Lemma L5. The dyadic resource inequality

Let $1\le\beta\mathrel{<}\kappa$ and choose a real $m>\beta$ with $F(u)\le C_m u^m$ on $(0,1]$. At finite $\kappa$, take $m=\kappa$. Splitting at $2^n\le t$ and summing the two geometric series gives, for every $t>0$,

$$\sum_{n\ge0}2^{\beta n}F(t/2^n)\le K_\beta t^\beta,
\qquad
K_\beta=\frac1{1-2^{-\beta}}
+\frac{C_m}{1-2^{-(m-\beta)}}. \tag{5.2}$$

For the first part, the largest dyadic term is at most $t^\beta$. For the second, start at the first $2^n>t$ and use $t^m2^{-(m-\beta)n}\le t^\beta$ for its leading term. If $t\mathrel{<}1$, the first part is empty and the same bound holds. Tonelli therefore implies

$$\sum_{n\ge0}2^{\beta n}P_{2^n}
\le K_\beta\mathbb E_\mu\tau^\beta. \tag{5.3}$$

### Lemma L6. Necessity of the square-root sum

A finite $\beta$ moment with $\beta\ge1$ implies $\mathbb E\tau\mathrel{<}\infty$. Moreover $0\mathrel{<}A_1\mathrel{<}\infty$ and $A_h\ge A_1$, because $Z,\tau>0$ and $Q(s/h)$ increases with $h$. On bin $n$, $P_h\le P_{2^n}$. Thus

$$J^c\ge J^0\ge A_1\sum_{n:w_n>0}\frac{w_n}{P_{2^n}}. \tag{5.4}$$

A zero denominator on a positive-mass bin already forces divergence. Otherwise, for every finite set $I$ of positive-mass bins, Cauchy-Schwarz and (5.3) give

$$\left(\sum_{n\in I}2^{\beta n/2}\sqrt{w_n}\right)^2
\le \frac{J^c}{A_1}\,K_\beta\mathbb E_\mu\tau^\beta. \tag{5.5}$$

Taking increasing finite sets proves $S_\beta\mathrel{<}\infty$. The clock-dependent $A_1$ is not replaced by a uniform positive constant across clocks.

### Lemma L7. Sufficiency of the square-root sum

Suppose $\beta\ge1$ and $S_\beta\mathrel{<}\infty$. Define

$$U_\beta=\sum_{n:w_n>0}2^{-\beta n/2}\sqrt{w_n},\qquad
q_n=U_\beta^{-1}2^{-\beta n/2}\sqrt{w_n}.$$

Cauchy-Schwarz with $\sum2^{-\beta n}\mathrel{<}\infty$ shows $0\mathrel{<}U_\beta\mathrel{<}\infty$. Put mass $q_n$ at cutoff $2^{n+1}$. Then

$$\mathbb E\tau^\beta=2^\beta S_\beta/U_\beta\mathrel{<}\infty. \tag{5.6}$$

For $h$ in bin $n$, $P_h\ge F(1)q_n$, while $A_h\le\mathbb E\tau\mathrel{<}\infty$. Consequently

$$J^c\le\frac{\mathbb E\tau+c}{F(1)}
\sum_n\frac{w_n}{q_n}
=\frac{\mathbb E\tau+c}{F(1)}U_\beta S_\beta\mathrel{<}\infty. \tag{5.7}$$

This construction may use the prior. That dependence is permitted for the IID existence question.

### Lemma L8. Saturation at the short-time exponent

Let $\kappa\mathrel{<}\infty$ and $\beta\ge\kappa$. Globally $F(u)\le C'u^\kappa$ for $C'=\max\{C_*,1\}$. A finite $\beta$ clock moment implies a finite $\kappa$ moment, so

$$P_h\le C'h^{-\kappa}\mathbb E\tau^\kappa,
\qquad M_h^c\ge\frac{A_1h^\kappa}{C'\mathbb E\tau^\kappa}. \tag{5.8}$$

This proves necessity of $\mathbb E H^\kappa\mathrel{<}\infty$. Conversely, the deterministic cutoff $1$ gives $P_h\ge c_*h^{-\kappa}$ and $A_h\le1$, whence $M_h^c\le(1+c)h^\kappa/c_*$. Notice that (5.2) is deliberately not used at $\beta=\kappa$.

### Lemma L9. Every positive budget is attainable

Each sufficient IID law above has finite $\beta$ moment and finite $J^c$. Choose $t_0>0$ with $t_0^\beta\mathrel{<}B/2$ and $0\mathrel{<}\eta\mathrel{<}1$ with $\eta\mathbb E\tau^\beta\le B/2$. Mix that law with mass $1-\eta$ at $t_0$. Its moment is at most $B$. Writing $C_h=A_h+c(1-P_h)$, the mixed numerator is at most $\eta C_h+(1-\eta)(t_0+c)$ and its success probability is at least $\eta P_h$. Since $C_h\ge A_h\ge A_1>0$ and $A_1$ is finite for all the constructed laws,

$$\widetilde M_h^c\le
\left(1+\frac{(1-\eta)(t_0+c)}{\eta A_1}\right)M_h^c. \tag{5.9}$$

Integrability is preserved. No zero cutoff, infinite cutoff, or unproved rescaling of a tail law is used. Lemmas L2 and L4-L9 prove T1.

## 6. Budget-respecting policies with memory

### Lemma L10. A deterministic geometric schedule

Take $T_j=2^j$, $j\ge0$, and choose $L\ge1$ with $Q(L)\le1/4$. For fixed $h\ge1$, let $k$ be the first index with $2^k\ge Lh$. The pre-$k$ cutoff sum is less than $2^k$. After reaching phase $k$, each subsequent failure probability is at most $1/4$, so expected duration from that point is at most

$$\sum_{m\ge0}2^{k+m}4^{-m}=2\cdot2^k.$$

Since $2^k\mathrel{<}2Lh$, its zero-cost conditional mean is at most $6Lh$. Survival tends to zero, so the schedule succeeds after finitely many attempts almost surely. This schedule by itself does not satisfy a uniform moment budget; it will be simulated by L12.

### Lemma L11. Weighted phase visits

Let

$$r_j(h)=\prod_{i=0}^{j-1}Q(2^i/h),\qquad r_0(h)=1,$$

the probability of reaching phase $j$ in the geometric schedule. For each $p>0$, choose $L_p\ge1$ such that $Q(L_p)\le2^{-(p+1)}$. Such $L_p$ exists by (2.1). Then

$$\sum_{j\ge0}r_j(h)2^{pj}\le A_p h^p,
\quad A_p=(2L_p)^p\left(\frac1{2^p-1}+2\right). \tag{6.1}$$

Indeed, split at the first $k$ with $2^k\ge L_ph$. Before $k$, discard $r_j\le1$ and sum $2^{pj}$ to obtain at most $2^{pk}/(2^p-1)$. For $j=k+m$, use $r_{k+m}\le Q(L_p)^m$, so the remaining sum is at most $2\cdot2^{pk}$. Finally $2^k\mathrel{<}2L_ph$. Also $\sum r_j\le\sum r_j2^{pj}$ because every $2^{pj}\ge1$.

### Lemma L12. Rare-long-clock simulation under a conditional budget

Fix $\varepsilon>0$. In phase $j$ let

$$q_j=\min\left\{\frac12,\frac{B}{2T_j^\beta}\right\},
\qquad
d_j=\min\left\{(B/2)^{1/\beta},\;q_j\varepsilon2^{-j}\right\}. \tag{6.2}$$

On every attempt in phase $j$, independently choose the long cutoff $T_j$ with probability $q_j$, otherwise the short cutoff $d_j$. A short-cutoff failure leaves the phase unchanged; a long-cutoff failure advances to $j+1$. Any success stops the procedure. Both lengths and both probabilities are valid, even if the two numerical lengths happen to coincide; the controller retains the coin label as part of its state.

Every reached cutoff kernel obeys

$$q_jT_j^\beta+(1-q_j)d_j^\beta\le B/2+B/2=B. \tag{6.3}$$

This bound remains true conditional on $h$ and the full past. To bound performance, couple the policy to an auxiliary procedure that ignores every success on a short attempt and waits the full $d_j$ during that attempt. It retains actual successes on long attempts. The actual completion time and attempt count are no greater than those of the auxiliary procedure.

Within phase $j$, the number of short attempts before the first long-clock draw has mean $(1-q_j)/q_j$. Thus its expected artificial delay is at most $d_j/q_j\le\varepsilon2^{-j}$. Summing over all phases, even without their reach probabilities, bounds this delay by $2\varepsilon$. The long attempts use independent fresh $Z_i$; after deleting the artificial delays, they are exactly the geometric schedule of L10. This proves (3.2).

Each geometric waiting count is finite almost surely. The long schedule reaches success after a finite number of phases almost surely. Hence the auxiliary and actual procedures terminate after finitely many attempts almost surely. No positive-probability Zeno path is being assigned a finite successful completion time.

### Lemma L13. The same simulation has a controlled attempt count

The phase-reach probabilities of the auxiliary procedure are $r_j(h)$ from L11. Its expected count in phase $j$, conditional on reaching it, is $1/q_j$. Therefore Tonelli and (6.1) give

$$\begin{aligned}
\mathbb E[N\mid h]
&\le\sum_{j\ge0}\frac{r_j(h)}{q_j}\\
&\le2\sum_{j\ge0}r_j(h)+\frac2B\sum_{j\ge0}r_j(h)2^{\beta j}\\
&\le2(1+B^{-1})A_\beta h^\beta.
\end{aligned} \tag{6.4}$$

The first inequality is a domination argument, not an assertion that the actual policy has a geometric overall attempt count. The same policy thus satisfies

$$M_h^c\le6Lh+2\varepsilon+
2c(1+B^{-1})A_\beta h^\beta. \tag{6.5}$$

### Completion of T2

For $c=0$, L2 supplies necessity and L12 supplies sufficiency whenever $\mathbb E H\mathrel{<}\infty$.

For $c>0$ and $\beta\mathrel{<}\kappa$, (6.5) is integrable exactly under the sufficient moment $\mathbb E H^{\max\{1,\beta\}}\mathrel{<}\infty$; L2-L3 supply the corresponding necessity. For finite $\kappa\le\beta$, take instead

$$t_* = \min\{1,(B/2)^{1/\beta}\}>0.$$

The constant clock $t_*$ obeys the budget, and $F(t_*/h)\ge c_*t_*^\kappa h^{-\kappa}$. Its mean satisfies

$$M_h^c\le\frac{t_*+c}{c_*t_*^\kappa}h^\kappa. \tag{6.6}$$

This proves sufficiency of $\mathbb E H^\kappa\mathrel{<}\infty$ and completes (3.1). The cases $\beta=1$, $\kappa=1$, and $\beta=\kappa$ are included in these stated branches without taking an unjustified limit.

### Corollary C2. Arbitrary deterministic schedules can be simulated at zero cost

Replace $T_j=2^j$ in L12 by any deterministic sequence of positive finite cutoffs, and replace $\varepsilon2^{-j}$ by any positive summable sequence $e_j$. The same construction satisfies (2.2) and has zero-cost mean at most the original schedule's mean plus $\sum_j e_j$, for each $h$. Whenever the original schedule succeeds almost surely, the new policy does so after finitely many attempts almost surely. This corollary controls time at $c=0$; a positive-cost claim also needs an attempt-count bound such as L13.

## 7. Tail form, critical examples, and Brownian search

### Lemma L14. A tail-integral form of the IID criterion

Let $W_n=\pi([2^n,\infty))$ and $b=2^{\beta/2}>1$. Then

$$S_\beta\le\sum_{n\ge0}b^n\sqrt{W_n}
\le\frac b{b-1}S_\beta. \tag{7.1}$$

The first inequality follows from $w_n\le W_n$. For the second, use $\sqrt{\sum_{k\ge n}w_k}\le\sum_{k\ge n}\sqrt{w_k}$, Tonelli, and $\sum_{n=0}^k b^n\le b^{k+1}/(b-1)$. For

$$I_\beta=\int_1^\infty h^{\beta/2-1}\sqrt{\Pr(H>h)}\,dh,$$

on each dyadic interval the tail is between $W_{n+1}$ and $W_n$, apart from endpoints of Lebesgue measure zero. Since

$$\int_{2^n}^{2^{n+1}}h^{\beta/2-1}\,dh
=\frac{2(b-1)}\beta b^n,$$

we have

$$\frac{2(b-1)}{\beta b}\left(\sum_{n\ge0}b^n\sqrt{W_n}-1\right)
\le I_\beta
\le\frac{2(b-1)}\beta\sum_{n\ge0}b^n\sqrt{W_n}. \tag{7.2}$$

Thus $S_\beta\mathrel{<}\infty$ if and only if $I_\beta\mathrel{<}\infty$. This proves the criterion is a tail property, not an artifact of dyadic notation. Repeating the same estimates with any base greater than one gives an equivalent finiteness criterion. The additive constant in the lower bound matters when $H=1$ almost surely.

### Lemma L15. The separation examples and the logarithmic boundary

For (3.3), $0\mathrel{<}Z_\beta\mathrel{<}\infty$,

$$\mathbb E H^\beta=Z_\beta^{-1}\sum_{n\ge0}(n+1)^{-2}\mathrel{<}\infty,
\qquad
S_\beta=Z_\beta^{-1/2}\sum_{n\ge0}(n+1)^{-1}=\infty.$$

T1-T2 now prove C1. This argument rules out every admissible IID law; it does not merely compare a few parametric clocks.

More generally, fix a comparison order $b_0>0$. Suppose the scale density on $h\ge e$ is a positive constant times $h^{-1-b_0}(\log h)^{-\gamma}$, with any fixed real $\gamma$, and any probability mass on the remaining compact interval. Its dyadic masses are comparable to $2^{-b_0n}n^{-\gamma}$ for $n\ge2$, with finite positive comparison constants. Consequently $\mathbb E H^{b_0}\mathrel{<}\infty$ if and only if $\gamma>1$, whereas $S_{b_0}\mathrel{<}\infty$ if and only if $\gamma>2$. When $1\le b_0\mathrel{<}\kappa$ and the budget order is $\beta=b_0$, the interval $1\mathrel{<}\gamma\le2$ is a continuous-prior separation, including positive restart cost.

### Lemma L16. The polynomial endpoint is genuinely different

For every $\kappa\ge1$ and $\delta>0$, the function

$$F(u)=\begin{cases}
u^\kappa/2,&0\mathrel{<}u\le1,\\
1-1/(2u^\delta),&u\ge1
\end{cases} \tag{7.3}$$

is a continuous CDF of a strictly positive, finite random variable satisfying Definition D1. It is nondecreasing on both intervals, agrees at $1$, and has limits $0$ and $1$ at the two ends. For (3.3) with $\beta=\kappa$, $\mathbb E H^\kappa\mathrel{<}\infty$ while $S_\kappa=\infty$. Nevertheless the small deterministic cutoff from (6.6) is feasible, including with positive cost. The endpoint cannot be obtained by erroneously substituting $m=\beta$ in (5.2).

### Proposition P1. Brownian first-passage specialization

For one-dimensional Brownian motion with diffusivity $D>0$, variance $2Dt$, and an absorbing target at fixed distance $R>0$, the standard reflection-principle identity is

$$\Pr(T_R\le t)=\operatorname{erfc}\left(\frac R{\sqrt{4Dt}}\right). \tag{7.4}$$

This classical physical identification is used, not claimed as a new theorem; see the Brownian setup in [1,2]. Set $H=R^2/(4D)\ge1$ in fixed units. Its scale law is $F(u)=\operatorname{erfc}(u^{-1/2})$. It satisfies $Q(u)\le2/(\sqrt{\pi u})$ and $F(u)\le e^{-1/u}$. For the latter inequality, the difference $e^{-x^2}-\operatorname{erfc}(x)$ is zero at $x=0$, first increases and then decreases to zero, since its derivative is $2e^{-x^2}(1/\sqrt\pi-x)$. Finally $u^{-m}e^{-1/u}$ is bounded on $(0,1]$ for every fixed $m\ge1$. Hence the super-polynomial assumptions hold.

Choose (3.3) at $\beta=1$ and put $R=\sqrt{4DH}$. Then $\mathbb E R^2=4D\mathbb E H\mathrel{<}\infty$. For any $B>0$ and any fixed $c\ge0$, every IID clock with $\mathbb E\tau\le B$ has infinite prior-averaged total search time, but the policy in L12 has finite mean time and finite mean number of attempts while obeying $\mathbb E[\tau\mid\mathcal H]\le B$ at every reached history. This is a separation from finite-mean IID clocks, not from all IID clocks: L4 also provides a suitable infinite-mean IID clock when the budget order is below one.

### Corollary C3. A discontinuity at zero restart cost

If $r=\max\{1,\min\{\beta,\kappa\}\}>1$, put $s=(1+r)/2$ and let $\Pr(H=2^n)=(1-2^{-s})2^{-sn}$. This is a probability distribution, $\mathbb E H\mathrel{<}\infty$, and $\mathbb E H^r=\infty$, by the respective geometric series. For this fixed prior and any $B>0$, a conditional-budget failure-only policy has finite mean at $c=0$, but no such policy has finite mean at any $c>0$, however small. This concerns existence of an integrable policy; it is not a claim about convergence of optimal numerical costs.

## 8. Sharp resource laws and a scale-informed comparator

We now quantify the best attainable mean instead of only its integrability. Fix $c>0$, write $b=B^{1/\beta}$, and use the augmented mean

$$G_h(\Pi)=M_h^c(\Pi)+c.$$

This adds one fixed cost to every policy and changes no minimizer. On every successful path it equals the sum of active durations plus $cN$. On a never-successful path that reached-attempt sum is infinite because $c>0$, consistently with D2. An informed, or oracle, policy may know $h$ but obeys the identical historywise budget. Let $V_h^c$ be its infimum of the original mean $M_h^c$, without asserting an attained optimum.

### Theorem T3. Parameter-uniform optimal resource law

Define

$$R_{\beta,\kappa}(h;B,c)=
\begin{cases}
h+c+\dfrac cB h^\beta,&\beta\le\kappa,\\[1ex]
h+c+h^\kappa\max\!\left\{(c/B)^\theta,
c/B^{\kappa/\beta}\right\},&1\le\kappa\mathrel{<}\beta,
\end{cases}
\quad \theta=\frac{\kappa-1}{\beta-1}. \tag{8.1}$$

The first branch includes every finite $\beta>0$ when $\kappa=\infty$. There are constants $0\mathrel{<}a\le A\mathrel{<}\infty$, depending only on the fixed shape law and exponents, such that for every $B,c>0$ there is one failure-only policy $\Pi_*$, independent of $h$ and of the prior, with

$$aR_{\beta,\kappa}(h;B,c)
\le V_h^c+c
\le G_h(\Pi_*)
\le AR_{\beta,\kappa}(h;B,c)
\qquad(h\ge1). \tag{8.2}$$

The constants are independent of $h,B,c,\pi$. All cutoffs of the sufficient policy are at least

$$d=\min\{(B/2)^{1/\beta},c\}>0.$$ 

Thus an infinite sequence of failures cannot accumulate in finite active time, even on exceptional paths. Integrating the same explicit rate gives matching bounds for arbitrary Borel priors and even for measurable oracle policies informed of $H$.

For finite $\beta>\kappa$, the two terms in the maximum exchange dominance at $c=b$. When $c\le b$, the balancing cutoff scale is

$$t_*=(B/c)^{1/(\beta-1)},\qquad
h^\kappa(c/B)^\theta=h^\kappa t_*^{1-\kappa}. \tag{8.3}$$

The fractional power describes a joint scale-and-resource regime. The bounds do not assert that $V_h^c-V_h^0$ is asymptotic to $c^\theta$ at fixed $h,B$ as $c$ decreases to zero; in that limit the linear term in (8.1) dominates.

### Lemma L17. Reached-history summation and the oracle ratio

For a single admissible kernel $\mu$, write $A_h(\mu)=\int a_h(t)d\mu(t)$ and $P_h(\mu)=\int F(t/h)d\mu(t)$. If a finite number $L_h\ge0$ satisfies $A_h(\mu)+c\ge L_hP_h(\mu)$ for every such kernel, then every informed or uninformed history-dependent policy satisfies $G_h\ge L_h$. Indeed, a positive probability of noncompletion gives infinite cost. Otherwise sum the local inequality over reached histories by Tonelli; their success probabilities sum to one. No geometric overall attempt count is assumed.

Consequently,

$$V_h^c+c=
\inf_{\mu:\,\int t^\beta d\mu\le B}
\frac{A_h(\mu)+c}{P_h(\mu)}, \tag{8.4}$$

with zero-denominator ratio defined as infinity. For the lower direction, apply the preceding summation to every finite number below the ratio infimum. For the upper direction repeat any fixed kernel with positive success probability and use L1. Kernels with zero success cannot improve the infimum. The constructions below show finiteness, without needing an optimizer or a measurable choice of pointwise optimizers.

### Lemma L18. The mixed duration-and-budget lower bound

L2 gives $G_h\ge c_0h$, and $G_h\ge c$ because the first attempt is always reached. If $\beta\le\kappa$, L3 gives

$$G_h\ge D_\beta^{-1}(c/B)h^\beta. \tag{8.5}$$

Combining these three lower bounds proves the lower half of (8.2) in the first branch, including $\beta=\kappa$.

Suppose now $1\le\kappa\mathrel{<}\beta$. Put $q_1=Q(1)>0$ and $D_\kappa=\max\{C_*,1\}$. For one admissible kernel set $x=\min(\tau,h)$, $A_h=A_h(\mu)$ and $P_h=P_h(\mu)$. Then

$$A_h\ge q_1\mathbb E x,
\qquad P_h\le D_\kappa h^{-\kappa}\mathbb E x^\kappa.$$

Since $\beta>1$, $0\mathrel{<}A_h\le\mathbb E\tau\le b\mathrel{<}\infty$. With $\theta=(\kappa-1)/(\beta-1)$, Hölder interpolation yields

$$\mathbb E x^\kappa
\le(\mathbb E x)^{1-\theta}(\mathbb E x^\beta)^\theta
\le(A_h/q_1)^{1-\theta}B^\theta. \tag{8.6}$$

At $\kappa=1$ this is simply the first-moment bound, with $\theta=0$. For all positive $A_h,c$, the elementary inequality $A_h+c\ge A_h^{1-\theta}c^\theta$ follows by separating $A_h\ge c$ from $A_h\le c$. Hence

$$A_h+c\ge
\frac{q_1^{1-\theta}}{D_\kappa}
h^\kappa(c/B)^\theta P_h.$$

Apply L17. A second application of L3, using $\mathbb E\tau^\kappa\le B^{\kappa/\beta}$, gives

$$G_h\ge\frac{q_1^{1-\theta}}{D_\kappa}
h^\kappa(c/B)^\theta,
\qquad G_h\ge D_\kappa^{-1}c h^\kappa/B^{\kappa/\beta}. \tag{8.7}$$

Together with $c_0h$ and $c$, these imply the lower half of (8.2). For example, one third of the smallest displayed positive coefficient is an admissible constant $a$. Every inequality is local in the kernel and therefore remains valid for a controller told the true scale.

### Lemma L19. Weighted visits with an arbitrary initial scale

Let $T_j=T_02^j$ for any $T_0>0$, and $r_j(h)=\prod_{i\mathrel{<}j}Q(T_i/h)$. For each fixed $p>0$ there are constants $C_p,C_{\mathrm v}$, depending only on $F,p$, with

$$\sum_{j\ge0}r_j(h)T_j^p\le C_p(h^p+T_0^p),
\qquad
\sum_{j\ge0}r_j(h)\le C_{\mathrm v}
\bigl(1+\log_+(h/T_0)\bigr), \tag{8.8}$$

where $\log_+x=\max\{0,\log x\}$. To prove the first bound, choose $L_p\ge1$ with $Q(L_p)\le2^{-(p+1)}$ and split at the first $k$ with $T_k\ge L_ph$. Before $k$ sum the powers without the reach probabilities. Afterwards $r_{k+m}\le2^{-(p+1)m}$, giving

$$\sum_jr_jT_j^p\le
T_k^p\left((2^p-1)^{-1}+2\right),
\quad T_k\le\max\{T_0,2L_ph\}.$$

For the second bound choose $Q(L_1)\le1/4$: the two sums contribute at most $k$ and $4/3$, while

$$k\le1+\frac{\log L_1+\log_+(h/T_0)}{\log2}.$$

The resulting constants are uniform in $h,T_0$. The same post-crossing survival bound proves success after a finite long-attempt index almost surely. The term $T_0^p$ must be retained when the initial cutoff exceeds the hidden scale.

### Lemma L20. Simulation with a fixed positive minimum cutoff

For long cutoffs $T_j\ge d$, use the fixed short cutoff $d=\min\{(B/2)^{1/\beta},c\}$ and probabilities

$$q_j=\min\{1/2,B/(2T_j^\beta)\}.$$

As in L12, short failure stays in the current phase and long failure advances; at a terminal cap, long failure repeats that phase. Internal labels distinguish the two transitions even when cutoff lengths coincide. Every history satisfies

$$q_jT_j^\beta+(1-q_j)d^\beta\le B.$$

An auxiliary procedure ignores short successes and spends the full short duration $d$. Its expected augmented cost through the next long attempt, conditional on reaching that phase, is

$$K_h(T_j)=a_h(T_j)+c+(d+c)\frac{1-q_j}{q_j}
\le T_j+\frac{2c}{q_j}. \tag{8.9}$$

The actual procedure stops no later in this coupling. Each label wait is geometric with finite mean, and the selected long attempt still has an independent fresh $hZ$ law. If the long sequence succeeds after finitely many long attempts almost surely, the whole procedure succeeds after finitely many attempts almost surely. Every actual cutoff is at least the same $d>0$. These statements apply to uncapped doubling and to a finite geometric prefix followed by a repeated cap with positive success probability.

### Lemma L21. Uniform upper bound when $\beta\le\kappa$

Use L20 with $T_0=\min\{b,c\}$ and uncapped doubling. Then $d\le T_0$, and $1/q_j\le2+2T_j^\beta/B$. Lemma L19 gives

$$\begin{aligned}
G_h(\Pi_*)&\le\sum_j r_j
\left(T_j+4c+\frac{4c}{B}T_j^\beta\right)\\
&\le C_1(h+T_0)+4cC_{\mathrm v}
\bigl(1+\log_+(h/T_0)\bigr)
+\frac{4c}{B}C_\beta(h^\beta+T_0^\beta).
\end{aligned} \tag{8.10}$$

Here $T_0\le c$ and $T_0^\beta\le B$. If $c\le b$, then $T_0=c$ and $c\log_+(h/c)\le h$. If $c>b$, use $T_0=b$ and $\log x\le x^\beta/\beta$ for $x\ge1$, giving $c\log_+(h/b)\le c h^\beta/(\beta B)$. Thus

$$G_h(\Pi_*)\le A_1\left(h+c+(c/B)h^\beta\right). \tag{8.11}$$

The proof covers $0\mathrel{<}\beta\mathrel{<}1$, $\beta=1$, and finite $\beta=\kappa$ directly. It does not assume a finite first moment for every admissible cutoff law. The constructed policy has finite mean for each fixed $h,B,c$; its expected count is finite because $c\mathbb E N\le G_h$.

### Lemma L22. The saturated regime and the capped schedule

Let $1\le\kappa\mathrel{<}\beta$. For $\lambda=c/b$ the two coefficients in (8.1) are $b^{1-\kappa}\lambda^\theta$ and $b^{1-\kappa}\lambda$. Their order changes at $c=b$, also when $\kappa=1$ and $\theta=0$.

If $c\ge b$, use deterministic cutoff $b$. With $m_0=\min\{F(1),c_*\}>0$, its success probability is at least $m_0\min\{1,(b/h)^\kappa\}$. Since $a_h(b)\le b\le c$, L1 gives

$$G_h\le\frac{2c}{m_0}\max\{1,(h/b)^\kappa\}
\le\frac2{m_0}\left(c+c h^\kappa/b^\kappa\right). \tag{8.12}$$

This is bounded by a constant multiple of (8.1) in this branch, and its cutoff is at least $d$.

If $c\mathrel{<}b$, set $t_*=(B/c)^{1/(\beta-1)}\ge b\ge c$. Let $J$ be the first index with $T=c2^J\ge t_*$, so $t_*\le T\mathrel{<}2t_*$. Use L20 with long cutoffs $c,2c,\ldots,T$, then repeat $T$. For each prefix cutoff,

$$\frac cB T_j^\beta
=T_j(T_j/t_*)^{\beta-1}\le2^{\beta-1}T_j,
\qquad c\le T_j.$$

Therefore (8.9) is at most $K_\beta T_j$, for instance with $K_\beta=5+2^{\beta+1}$. Writing $r_j=\prod_{i\mathrel{<}j}Q(c2^i/h)$, the expected sum of the long cutoffs through success is

$$S_{\mathrm{cap}}(h)=\sum_{j\mathrel{<}J}r_jc2^j+
\frac{r_JT}{F(T/h)}. \tag{8.13}$$

The last term is the renewal sum for the repeated cap; the polynomial lower bound ensures $F(T/h)>0$.

If $h\ge T$, the prefix is at most $T\le h$, and

$$\frac{r_JT}{F(T/h)}
\le c_*^{-1}h^\kappa T^{1-\kappa}
\le c_*^{-1}h^\kappa t_*^{1-\kappa}.$$

If $h\le T$, retain the survival probability $r_J$. The uncapped visit bound L19 with $T_0=c$ and $p=1$ bounds both the prefix and $r_JT$ by $C_1(h+c)$. Also $F(T/h)\ge F(1)$. Hence

$$S_{\mathrm{cap}}(h)\le C_1(1+F(1)^{-1})(h+c).$$

Discarding $r_J$ in this second case would incorrectly introduce an uncontrolled term of order $T$. The two cases instead yield

$$G_h(\Pi_*)\le A_2
\bigl(h+c+h^\kappa t_*^{1-\kappa}\bigr)
=A_2\bigl(h+c+h^\kappa(c/B)^\theta\bigr). \tag{8.14}$$

Together with (8.12), this proves the second upper branch, including $\kappa=1$. Select the deterministic branch at $c=b$ to fix a single rule. Lemmas L17-L22 prove T3.

### Corollary C4. Bayesian bounds and the scope of the comparison

For every Borel prior on $[1,\infty)$ and every measurable competitor, including one informed of $H$,

$$J_*^c+c\le A\mathbb E R_{\beta,\kappa}(H;B,c),
\qquad J_{\mathrm{comp}}^c+c\ge
a\mathbb E R_{\beta,\kappa}(H;B,c). \tag{8.15}$$

These follow by nonnegative integration of the pointwise inequalities. They compare explicit measurable functions and each admissible policy; no measurable selection of oracle minimizers is assumed. The same inequalities hold after taking the infimum over either competitor class. When the rate integral is infinite, every competitor has infinite mean. When it is finite, the single prior-independent policy is feasible and competitive within factor $A/a$ for the augmented objective. For fixed positive $B,c$, its integrability condition reduces exactly to the positive-cost part of T2.

Only $Q(u)\to0$, not the quantitative tail assumption (2.1), was used in L19-L22. Hence T3 and C4 remain true if (2.1) is dropped while retaining almost-sure finiteness of $Z$ and the short-time assumptions. This relaxation is confined to these results; the Pareto-clock proof of the first branch of T1 still uses (2.1).

## 9. A necessary limit on comparison with an informed controller

The shift in Theorem T3 is not merely a proof convention. Let $V_h^c=\inf_\Pi M_h^c(\Pi)$, with the infimum over controllers informed of $h$ and subject to the same conditional moment budget. The theorem implies $M_h^c(\Pi_*)\le K V_h^c+(K-1)c$ for a constant $K$ independent of $h,B,c$. The additive term cannot in general be discarded while retaining an all-parameter constant factor.

### Theorem T4. No uniform multiplicative comparison for the original cost

Fix $1\mathrel{<}\kappa\mathrel{<}\beta\mathrel{<}\infty$ and $B=2^\beta$. Consider the single fixed shape law

$$F(u)=\begin{cases}
u^\kappa/2,&0\mathrel{<}u\le1,\\
1/2,&1\mathrel{<}u\mathrel{<}2,\\
1,&u\ge2.
\end{cases} \tag{9.1}$$

There is $a_{\beta,\kappa}>0$ such that for every $c\ge4$ and every failure-only policy $\Pi_c$ that does not know $h$,

$$\max_{h\in\{1,\,1+2/\sqrt c\}}
\frac{M_h^c(\Pi_c)}{V_h^c}\ge a_{\beta,\kappa}\sqrt c. \tag{9.2}$$

The policy may know $F,\beta,B,c$ and use arbitrary failure history. The same assertion holds if both the unknown-scale policy and the informed comparator are additionally required to use only cutoffs at least $1$. Thus a fixed positive time resolution does not remove this obstruction. This is a pointwise comparison for one policy facing either scale; a separately chosen single-point prior would reveal $h$ and is not the claim.

**Proof.** The law is half the density $\kappa u^{\kappa-1}$ on $(0,1)$ and half an atom at $2$. It satisfies D1 with $c_*=C_*=1/2$ and $Q(u)\le u^{-1}$ for $u\ge1$. Write

$$m=\mathbb E Z=1+\frac{\kappa}{2(\kappa+1)}\mathrel{<}2.$$

At $h=1$, cutoff $2$ succeeds on the first attempt, respects the budget exactly, and gives $V_1^c\le m$. For $h>1$ an informed controller may mix cutoff $1$ with cutoff $2h$, using long-clock probability

$$q=\frac{2^\beta-1}{(2h)^\beta-1}.$$

Its moment is exactly $B$, and all cutoffs are at least $1$. Ignoring possible short-clock successes, the first long attempt necessarily succeeds. The expected number of preceding short attempts is $(1-q)/q=(h^\beta-1)/(1-2^{-\beta})$, so even the comparator constrained to cutoffs at least $1$ obeys

$$V_{h,\tau\ge1}^c\le hm+(1+c)\frac{h^\beta-1}{1-2^{-\beta}}. \tag{9.3}$$

Now let $\tau$ be the unknown-scale policy's first cutoff, and set $r=\Pr(\tau\mathrel{<}2)$ and $Y=(\tau/2)^\beta$. Before the first attempt the two possible scales give the same cutoff distribution. Since $\mathbb E Y\le1$,

$$\mathbb E(Y-1)_+\le\mathbb E(1-Y)_+\le r.$$

At $h=1$ the atom at $Z=2$ forces first-attempt failure whenever $\tau\mathrel{<}2$. Hence

$$M_1^c(\Pi_c)\ge cr/2. \tag{9.4}$$

For $h>1$, Markov's inequality gives

$$\Pr(\tau\ge2h)\le\frac{r}{h^\beta-1}.$$

The same atom forces failure when $\tau\mathrel{<}2h$, whence

$$M_h^c(\Pi_c)\ge\frac c2
\left(1-\frac{r}{h^\beta-1}\right). \tag{9.5}$$

Put $h_c=1+2/\sqrt c\le2$. If $r\ge c^{-1/2}$, (9.4) and $V_1^c\le m$ give ratio at least $\sqrt c/(2m)$. Otherwise, convexity yields $h_c^\beta-1\ge2\beta/\sqrt c$, so (9.5) gives $M_{h_c}^c(\Pi_c)\ge c/4$. By the mean value theorem, $h_c^\beta-1\le\beta2^\beta/\sqrt c$. Since $1+c\le5c/4$ and $2m\le m\sqrt c$ for $c\ge4$, (9.3) implies

$$V_{h_c,\tau\ge1}^c\le K_{\beta,\kappa}\sqrt c,
\qquad K_{\beta,\kappa}=m+
\frac{5\beta2^\beta}{4(1-2^{-\beta})}.$$

The claimed lower bound follows with $a_{\beta,\kappa}=\min\{(2m)^{-1},(4K_{\beta,\kappa})^{-1}\}$. An unrestricted informed comparator can only be better, so the same bound holds with $V_h^c$. All lower bounds use only the first failure and therefore survive arbitrary later adaptation. $\square$

The example has an atom and exploits the absence of a fee after a first-attempt success. It does not claim the same lower bound for every atom-free subclass or prove that an additive term of exactly order $c$ is the smallest possible for every alternative comparison. It proves the stated impossibility of a uniform purely multiplicative guarantee. When $0\mathrel{<}c\le1\le h$, L2 gives $c\le V_h^c/c_0$, and T3 instead implies $M_h^c(\Pi_*)\le[K+(K-1)/c_0]V_h^c$.

## 10. A prescribed positive minimum cutoff

The previous constructive minimum $d$ was chosen using $B,c$. We now impose a separate, fixed resource constraint: every kernel is supported on $[\eta,\infty)$ for a prescribed $\eta>0$. The budget (2.2) is unchanged, and $c\ge0$ may now be zero.

### Theorem T5. The exact budget boundary with a cutoff floor

Fix finite $\eta,B,\beta>0$ and finite $c\ge0$. Under D1-D3, with the additional cutoff floor, the following alternatives hold.

| Budget regime | Exact feasibility statement |
|---|---|
| $B\mathrel{<}\eta^\beta$ | No admissible cutoff kernel exists. |
| $B=\eta^\beta$ | Every kernel is the deterministic cutoff $\eta$. Finite prior mean is equivalent to $\mathbb E[1/F(\eta/H)]\mathrel{<}\infty$. |
| $B>\eta^\beta$ | A failure-only policy has finite prior mean if and only if $\mathbb E H^r\mathrel{<}\infty$, with $r=\max\{1,\min(\beta,\kappa)\}$. |

Use $1/0=\infty$. The sufficient policies need neither $h$ nor its prior and can use the same cutoff rule for every fixed finite $c\ge0$. With finite $\kappa$, the equality-budget condition is equivalent to $\mathbb E H^\kappa\mathrel{<}\infty$.

**Proof: pathwise cost and necessity.** Each of the $N-1$ failures consumes at least $\eta$ units of active time. Therefore, for every policy that completes almost surely,

$$M_h^c+(\eta+c)\ge(\eta+c)\mathbb E[N\mid h]. \tag{10.1}$$

On noncompletion the mean is infinite; the lower conclusion remains valid. L3 with $a=\min(\beta,\kappa)$ gives

$$M_h^c+(\eta+c)\ge
\frac{\eta+c}{D_aB^{a/\beta}}h^a.$$

Together with L2 this proves the required ordinary moment necessity even when $c=0$. The additive term in (10.1) is retained because the successful attempt can finish before $\eta$. For the same cutoff selection rule, the pathwise comparison is also

$$\mathcal T^0\le\mathcal T^c
\le(1+c/\eta)\mathcal T^0, \tag{10.2}$$

where $\mathcal T^c$ denotes realized total cost. Thus fixed finite fees do not change this rule's integrability in the presence of the prescribed floor. Infinitely many failures consume infinite active time on every path.

**Proof: infeasible and equality budgets.** Since $\tau^\beta\ge\eta^\beta$, the first row is immediate. At equality the nonnegative random variable $\tau^\beta-\eta^\beta$ has zero mean at every history, so every kernel is concentrated at $\eta$. L1 yields

$$M_h^c=\frac{a_h(\eta)+c[1-F(\eta/h)]}{F(\eta/h)}.$$

Set $m_\eta=\mathbb E\min(Z,\eta)>0$. As $h\ge1$,

$$\frac{m_\eta}{F(\eta/h)}\le M_h^c
\le\frac{\eta+c}{F(\eta/h)}. \tag{10.3}$$

This proves the middle row, including scales with zero success probability. In the finite-$\kappa$ case, a global power upper bound and the short-time lower bound give

$$\frac{h^\kappa}{D_\kappa\eta^\kappa}
\le\frac1{F(\eta/h)}
\le\frac{h^\kappa}{c_*\min\{\eta,1\}^\kappa}. \tag{10.4}$$

For the right inequality apply the lower bound at $\min\{\eta,1\}/h\le1$, then use monotonicity of $F$. This also covers $\eta>1$.

**Proof: positive budget slack.** Let $\Delta=B-\eta^\beta>0$. First suppose $\beta\mathrel{<}\kappa$, including $\kappa=\infty$. Put

$$T_0=\max\{\eta,1\},\quad T_j=T_02^j,
\quad q_j=\min\{1/2,\Delta/(2T_j^\beta)\}.$$

In phase $j$ choose the labeled cutoff $\eta$ with probability $1-q_j$ and $T_j$ with probability $q_j$. Short failure stays and long failure advances. The label is sampled jointly with the cutoff using fresh randomness, and is retained for the state update; it is not conditioned on before imposing the kernel budget. Thus

$$\mathbb E[\tau^\beta\mid\mathcal H]
=\eta^\beta+q_j(T_j^\beta-\eta^\beta)
\le\eta^\beta+\Delta/2\mathrel{<}B. \tag{10.5}$$

All cutoffs are finite and at least $\eta$; equal cutoff lengths still retain distinct labels.

For a fixed $h$, write $p_\eta=F(\eta/h)$, $Q_j=Q(T_j/h)$ and

$$s_j=q_j+(1-q_j)p_\eta>0.$$

A phase ends after a geometric number of attempts with parameter $s_j$. Its probability of ending in a long failure is $q_jQ_j/s_j\le Q_j$. Hence its actual reach probability $R_j$ satisfies $R_j\le r_j=\prod_{i\mathrel{<}j}Q(T_i/h)$. Lemma L19 implies $r_j\to0$, and every phase has finite waiting almost surely, so the policy succeeds after finitely many attempts almost surely.

The conditional expected cost of a reached phase, including the fee on its final long failure, is

$$e_j=
\frac{(1-q_j)[a_h(\eta)+cQ(\eta/h)]
+q_j[a_h(T_j)+cQ_j]}{s_j}
\le T_j+\frac{\eta+c}{q_j}. \tag{10.6}$$

The finite within-phase geometric mean justifies the identity before any summation over phases. Since $1/q_j\le2+2T_j^\beta/\Delta$ and $T_j\ge T_0\ge1$, Tonelli and L19 give

$$\begin{aligned}
M_h^c&=\sum_j R_je_j\\
&\le C_1(h+T_0)
+2(\eta+c)(1+\Delta^{-1})C_\beta(h^\beta+T_0^\beta)\\
&\le C_{F,\beta,B,\eta,c}(h+h^\beta).
\end{aligned} \tag{10.7}$$

The last constant is finite for each fixed positive slack; here $h\ge1$ and $T_0$ is fixed. This proves sufficiency for $\beta\mathrel{<}\kappa$, including both sides of $\beta=1$. At finite $\kappa\le\beta$, use deterministic cutoff $\eta$: (10.3)-(10.4) give $M_h^c\le C h^\kappa$. This includes $\beta=\kappa$. All three rows are proved. $\square$

### Proposition P2. Brownian exponential-to-power integrability boundary

For the Brownian scale law in P1 and a prescribed $\eta>0$, finite prior mean at $B=\eta^\beta$ is equivalent to

$$\mathbb E\left[\sqrt H\,e^{H/\eta}\right]\mathrel{<}\infty. \tag{10.8}$$

For every $B>\eta^\beta$ it is instead equivalent to $\mathbb E H^{\max\{1,\beta\}}\mathrel{<}\infty$, for any fixed finite $c\ge0$.

To prove the equality-budget statement without an unproved tail approximation, let $I(x)=\int_x^\infty e^{-t^2}dt$ for $x>0$. Integration by parts gives

$$I(x)=\frac{e^{-x^2}}{2x}
-\frac12\int_x^\infty t^{-2}e^{-t^2}dt.$$

The last integral lies between zero and $I(x)/x^2$. Therefore

$$\sqrt\pi\,x e^{x^2}\le
\frac1{\operatorname{erfc}(x)}
\le\sqrt\pi\left(x+\frac1{2x}\right)e^{x^2}. \tag{10.9}$$

Substitute $x=\sqrt{h/\eta}$ and use $h\ge1$. The reciprocal success probability lies between $(\sqrt\pi/\sqrt\eta)\sqrt h e^{h/\eta}$ and the same expression times $1+\eta/2$. Apply T5. Its strict-slack statement gives the power moment. For example, a sufficiently high power-tail prior has the required power moment and fails (10.8), so the change of feasible prior class is strict. No claim of a uniform bound as $B\downarrow\eta^\beta$ is made.

## 11. Interpretation and limitations

For IID clocks, the moment budget limits success resources that can be allocated simultaneously to separated target scales. The weighted square-root condition is the exact compatibility requirement for finite average completion time. Phase memory allows a policy to allocate new resources after earlier phases fail. A positive fee restores a moment obstruction through the attempt count, and T3 identifies the associated cost uniformly in the budget and fee. In the saturated regime, interpolation between the first and budget moments explains the fractional exponent; the capped construction attains it.

The augmented objective includes one fee even for first-attempt success. It differs from physical time by exactly the known constant $c$, so its minimizers agree with those of physical time, while its multiplicative comparisons differ. T4 demonstrates a real limitation of transferring an all-parameter augmented comparison to an unshifted one. Its two-scale obstruction is compatible with a single fixed positive minimum cutoff and does not rely on an infinite sequence of short attempts.

At zero fee, the unrestricted model permits arbitrarily short failed attempts and hence the almost cost-free simulation in L12. T5 makes the role of this freedom precise: prescribing a positive minimum cutoff restores an attempt-count barrier even when resets themselves are free. The discontinuity between exact budget equality and any positive slack is an integrability statement. Its sufficient constants may diverge as the slack tends to zero, so it is not a uniform near-boundary performance guarantee.

The full classification assumes $\kappa\ge1$, $H\ge1$, independent fresh attempts conditional on the fixed scale, and the historywise kernel budget. The IID result additionally uses the stated polynomial upper bound on the long-time survival; T3 has the weaker tail requirement described after C4. Neither a density for the prior nor a density for the shape is required. The Brownian application uses the standard one-dimensional first-passage law. Hard upper cutoff caps, observed-path control, resampled targets, random scale-dependent fees, full-search resource budgets, and sharp optimal constants remain outside the proved scope.

Finite reproducibility checks evaluate specified examples of inequalities and constructions. They do not prove the infinite-prior results or certify all constants numerically. The literature comparison is limited to the sources and versions actually inspected; a verified difference from those models is not a global priority certificate. No external peer review or proof-assistant certificate is claimed.

## References

1. M. R. Evans and S. Ray. *Stochastic Resetting Prevails Over Sharp Restart for Broad Target Distributions*. Physical Review Letters **134**, 247102 (2025). DOI: [10.1103/2wpq-gl2j](https://doi.org/10.1103/2wpq-gl2j). Author version: [arXiv:2410.01941v2](https://arxiv.org/html/2410.01941v2). The author version, including the relevant supplementary sections, and publisher metadata were inspected.
2. Ł. Kuśmierz and T. Toyoizumi. *Robust random search with scale-free stochastic resetting*. Physical Review E **100**, 032110 (2019). DOI: [10.1103/PhysRevE.100.032110](https://doi.org/10.1103/PhysRevE.100.032110). [Author-hosted published PDF](https://toyoizumilab.riken.jp/taro/papers/kusmierz19pre.pdf), including Sections III.C and III.D.2, was inspected.
3. A. Pal and S. Reuveni. *First Passage under Restart*. Physical Review Letters **118**, 030603 (2017). DOI: [10.1103/PhysRevLett.118.030603](https://doi.org/10.1103/PhysRevLett.118.030603). General restart background; the model-specific identity used here is proved in L1.
4. D. Starkov and S. Belan. *Universal performance bounds of restart*. Physical Review E **107**, L062101 (2023). DOI: [10.1103/PhysRevE.107.L062101](https://doi.org/10.1103/PhysRevE.107.L062101). Publisher metadata and the author v4 model and equations (1)-(5) were inspected; no audit of all supplements is claimed. [Author full text](https://arxiv.org/pdf/2209.06611).
5. M. Streeter, D. Golovin, and S. F. Smith. *Restart Schedules for Ensembles of Problem Instances*. AAAI (2007). [Author-hosted full paper](https://www.cs.cmu.edu/~dgolovin/papers/aaai07b.pdf) was inspected. Its finite-ensemble optimization and learning questions differ from the arbitrary-prior, conditional-moment feasibility question here.
6. M. Luby, A. Sinclair, and D. Zuckerman. *Optimal Speedup of Las Vegas Algorithms*. Information Processing Letters **47**, 173-180 (1993). [Original author full text](https://www.cs.utexas.edu/~diz/pubs/speedup.pdf), Sections 2-3 on the informed optimum, random strategies and universal upper and lower bounds, was inspected.
7. G. García-Valladares, A. Prados, A. Manacorda, and C. A. Plata. *How target distributions shape optimal stochastic resetting*. Physical Review E **113**, 024107 (2026). DOI: [10.1103/9m8d-yjhw](https://doi.org/10.1103/9m8d-yjhw). Publisher metadata and the author v2 introduction, Section II and conclusions were inspected. Its finite-domain, spatially dependent resetting model differs from the present fixed-scale conditional-budget model. [Author version](https://arxiv.org/pdf/2505.16626).
8. J. Snider. *Optimal random search for a single hidden target*. Physical Review E **83**, 011105 (2011). DOI: [10.1103/PhysRevE.83.011105](https://doi.org/10.1103/PhysRevE.83.011105). [Author version, arXiv:1007.3774v2](https://arxiv.org/abs/1007.3774v2); its discrete square-root sampling allocation is a prior principle, not the present first-passage feasibility classification.
9. S. Eule and J. J. Metzger. *Non-equilibrium steady states of stochastic processes with intermittent resetting*. New Journal of Physics **18**, 033006 (2016). DOI: [10.1088/1367-2630/18/3/033006](https://doi.org/10.1088/1367-2630/18/3/033006). [Institution-hosted full text](https://edoc.mdc-berlin.de/id/eprint/19462/1/19462oa.pdf), especially Section 4 on constrained search, was inspected.
10. J. C. Sunil, R. A. Blythe, M. R. Evans, and S. N. Majumdar. *The cost of stochastic resetting*. Journal of Physics A: Mathematical and Theoretical **56**, 395001 (2023). DOI: [10.1088/1751-8121/acf3bb](https://doi.org/10.1088/1751-8121/acf3bb). [Author full text, arXiv:2304.09348](https://arxiv.org/pdf/2304.09348), Sections 1-2, was inspected. Its cost accounting provides background; the arbitrary-prior, conditional-moment feasibility classification is not inferred from its fixed-target Poisson model.

11. K. Scaman. *Black-box Acceleration of Las Vegas Algorithms and Algorithmic Reverse Jensen's Inequalities*. [arXiv:2304.11017v2](https://arxiv.org/pdf/2304.11017) (2023). The setup, Theorem 2 and its proof, and the main combination results in Section 4 were inspected; no publication venue is asserted from this preprint.
12. J.-H. Lorenz. *Restart Strategies in a Continuous Setting*. Theory of Computing Systems **65**, 1143-1164 (2021). DOI: [10.1007/s00224-021-10041-0](https://doi.org/10.1007/s00224-021-10041-0). The [publisher full text](https://link.springer.com/article/10.1007/s00224-021-10041-0), including Theorems 3-4 and the continuous-time model, was inspected.


---

# Appendix B. Exact deterministic finite-list bidding representation

This appendix gives the deterministic finite-list representation with augmented objective \(M+\eta+c\). Its constant \(e\) is inherited from the classical bidding theorem. The representation uses deterministic durations; the logarithmic-overhead theorem for general duration distributions belongs to the separately cited universal-restart literature.



# Exact bidding representation for moment-constrained restart with deterministic hidden scale

Each independent attempt has duration equal to the same unknown deterministic value \(h_i\) from a revealed finite list \(\eta< h_1<\cdots< h_M\). A cutoff \(\tau\ge\eta>0\) succeeds when \(\tau\ge h_i\); a failure costs its active time plus \(c\ge0\). At every live history, \(\mathbb E(\tau^\beta-\eta^\beta\mid\mathcal H)\le\Delta\), where \(\beta\ge1\) and \(0<\Delta\le h_1^\beta-\eta^\beta\). Augment the expected physical cost by \(d=\eta+c\), as in the distribution-free restart comparison. Put
\[
 q_j=\Delta/(h_j^\beta-\eta^\beta),\quad
 C_j=h_j+d(1/q_j-1),\quad w_j=C_j+c .
\]
The informed augmented optimal cost is \(C_i+d=w_i+\eta\).

**Theorem.** The unknown-index minimax competitive ratio relative to the informed augmented costs equals the optimum over distributions on strictly increasing lists of indices ending at \(M\). For true index \(i\), a list ending its used prefix at the first \(j\ge i\) has augmented cost
\[
 \sum_{\ell\text{ in used prefix}}w_\ell + h_i-h_j+\eta .
 \tag{1}
\]
Consequently its optimum has a linear program with \(O(M^2)\) variables and \(O(M)\) constraints. The uniform randomized factor over all finite lists and allowed parameters is exactly \(e\). The factor for two possible durations is at most \(4/3\), sharply, with an exact formula below.

## Equivalence of policies and random bids

A cutoff below the smallest remaining duration is an uninformative failure and can be rounded down to \(\eta\). A cutoff between \(h_j\) and \(h_{j+1}\), where \(h_j\) is still possible, can be rounded down to \(h_j\). A cutoff above \(h_M\) can be rounded down to \(h_M\). Each rounding preserves which types complete, reduces the moment resource, and weakly reduces physical cost. A policy using its exact previous cutoff can keep a private copy of the original cutoff, so rounding does not restrict subsequent transitions. The virtual original history has the same completion and failure outcomes. Conditional budget validity at each original live history therefore implies budget validity after rounding with that history recorded. If a policy has infinite cost for some type there is nothing to prove for a finite worst-case factor.

At any epoch after the previous informative failure, until the next informative bid all failed cutoffs equal \(\eta\). Write \(U\) for their number and \(J\) for the next informative bid's index. Conditional on the history at entry to this epoch, the distribution of \((U,J)\) is the same under all durations still possible. In a live trial with bid probabilities \(p_j\) the budget says \(\sum_j p_j/q_j\le1\). Summing this inequality over the live trials of an epoch gives
\[
 \mathbb E(U+1\mid\mathcal H_{\rm entry})
 \ \ge\  \mathbb E(1/q_J\mid\mathcal H_{\rm entry}).
 \tag{2}
\]
Here the resource of every floor trial is zero, and the entire realized epoch resource is \(1/q_J\) in units of \(\Delta\). The proof works with unbounded epoch length by summing nonnegative quantities. For an informed type it shows that the expected number of floor trials is at least \(1/q_i-1\); repeating the kernel selecting \(h_i\) with probability \(q_i\) and \(\eta\) otherwise attains \(C_i\).

Under the type \(M\), the sequence of informative bids increases strictly until \(M\) completes, giving a random finite list. For any \(i\) its law up to the first bid at least \(i\) agrees with the original policy's prefix under \(i\). The prior unsuccessful informative bid costs \(h_\ell+c\), and (2) lower bounds the expected auxiliary floor costs over each reached epoch. Summing with the reach indicators for type \(i\), which are fixed at epoch entry, shows that the original type-\(i\) augmented cost is at least the expectation of (1) for the random list. Conversely sample any such random list before starting, hold its next bid fixed as an internal target, and choose that target with probability \(q_j\) per trial and \(\eta\) otherwise. Conditional on the entire internal target and past, this kernel satisfies the moment bound. It incurs exactly \(d(1/q_j-1)\) expected floor costs at that bid. The final bid succeeds in time \(h_i\) and costs no fee. Thus its augmented cost equals the expectation of (1) for all types. This proves simultaneous equality of the minimax problems.

Represent a random list as a unit path flow \(f_{a,j}\) on the acyclic graph \(0,\ldots,M\), with arcs \(a< j\), source 0 and sink \(M\). The event that a path's arc \(a\to j\) is used for type \(i\) is determined by \(a< i\). Its floor charge is \(d(1/q_j-1)\), and its extra failure charge is \(h_j+c\) when \(j< i\). Thus for each \(i\) add a linear constraint
\[
 h_i+d+\sum_{a< i,\ j>a} f_{a,j}\{d(1/q_j-1)+\mathbf 1_{\{j< i\}}(h_j+c)\}
 \ \le\ R(C_i+d).
\]
Together with flow conservation, nonnegativity and minimizing \(R\), these are the announced linear program. A finite optimal path mixture follows by decomposing the flow.

## Sharp factors

The positive weights \(w_j\) increase strictly. Ordinary online bidding on the finite universe \(\{w_j\}\) with threshold \(w_i\) has a randomized \(e\)-competitive policy. In (1) the terminal correction is at most \(\eta\), since the final bid has \(h_j\ge h_i\). Thus (1) is at most \(e w_i+\eta\le e(C_i+d)\) in expectation.

For every fixed finite duration list, as \(\Delta\downarrow0\), the ratio in (1) divided by \(C_i+d\) converges, uniformly over all lists and indices, to
\[
 \frac{\sum_{\ell\text{ in used prefix}}(h_\ell^\beta-\eta^\beta)}
      {h_i^\beta-\eta^\beta}.
\]
There are finitely many lists, and the terminal correction vanishes relative to the scale \(d/\Delta\). Thus their minimax values converge as well. Any finite positive bidding universe can be realized as the values \(h_i^\beta-\eta^\beta\). The known lower bound approaching \(e\) already for finite integer bidding universes then proves the sharpness of the uniform factor.

For two durations, write \(r\) for the probability that the list first bids on \(h_1\). The exact excess ratios over one are respectively \(a(1-r)\) and \(br\), with
\[
 a=\frac{d(1/q_2-1/q_1)}{C_1+d},\qquad
 b=\frac{C_1+c}{C_2+d}.
\]
The optimal choice \(r=a/(a+b)\) gives ratio \(1+ab/(a+b)\). If \(t=(C_1+d)/(C_2+d)\), then \(a\le t^{-1}-1\), \(b\le t\), and the increasing function \(ab/(a+b)\) is at most \(t(1-t)/(1-t+t^2)\le1/3\). Choose two fixed durations with \(h_2^\beta-\eta^\beta=2(h_1^\beta-\eta^\beta)\) and let \(\Delta\downarrow0\); then \(a\to1,b\to1/2\). This gives sharpness of \(4/3\).

## Relation to prior work

Universal restart for general duration distributions has a logarithmic overhead in its classical comparison. This appendix retains its stated deterministic-duration hypotheses. This appendix does not establish a logarithmic overhead uniformly over arbitrary runtime laws. Online bidding already has sharp constant \(e\) for an explicit sequence of bids, with no physical timing or conditional moment constraint. The new reduction identifies exactly which conditional-budget restart costs the bidding strategy simulates and includes the distinct final-attempt charge for each hidden scale. When the shape is nondeterministic a failed bid does not eliminate all smaller possible scales, so the finite-state bidding representation no longer follows. [Luby, Sinclair and Zuckerman](https://doi.org/10.1016/0020-0190(93)90029-9) [Chrobak, Kenyon, Noga and Young](https://doi.org/10.1007/s00453-007-9005-x)
