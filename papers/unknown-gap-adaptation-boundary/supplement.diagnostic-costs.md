# Exact diagnostic costs of unknown-gap adaptation

## An operational equivalence for controlled observations, singular thresholds, and finite-budget design

29 November 2026.

### Abstract

Consider an anytime bandit with one Gaussian arm whose mean is either zero or an unknown negative gap, together with finitely many known diagnostic arms. At the baseline, diagnostic observations incur positive regret; at every alternative, all diagnostic arms are optimal. We characterize the exact smallest iterated-logarithm adaptation coefficient under any positive baseline-regret budget. It equals twice the Gaussian variance times the smallest false-stopping probability of a controlled diagnostic experiment with the same expected cost budget. The characterization allows arbitrary measurable randomization, adaptive diagnostic choices, singular distributions, and infinite relative entropy. Its proof separates an elementary sharp Gaussian stopping lower bound from an initial diagnostic experiment followed, only after an exceptionally rare false screen, by a strong repair procedure. Consequences include the exact budget at which the adaptation coefficient becomes zero, a complete large-budget relative-entropy rate, an all-budget lattice formula with a nonconstant periodic prefactor, and a rational two-mode example where adaptive diagnostic choice has an exactly quantified advantage over every initially committed single-mode rule and their random mixtures. A likelihood-state Bellman formulation is included under mutual absolute continuity and is explicitly identified as classical stopping machinery. Earlier support and exponential-budget results follow with their original constants intact. The equivalence is an identity of infima; no general optimizer for the bandit problem is claimed.

### Reading guide

The central question is how much a learner must pay for not knowing how close an arm is to optimal. The budget measures the learner's expected loss at one fixed baseline. The answer concerns the leading iterated-logarithm coefficient as an unknown positive gap shrinks, after the learner has committed to one policy.

A diagnostic observation is costly at the baseline and free of regret at every alternative. Imagine a separate experiment that takes only such observations and decides whether to stop. Its false-stopping probability is the chance of stopping under the alternative. T1 says that the best possible probability at a given expected baseline cost determines the bandit's best adaptation coefficient exactly. This is an equality of optimized values; it need not supply a single bandit policy attaining that value.

The converse reads an arbitrary bandit through two different observation clocks. The construction in the other direction first uses an almost optimal diagnostic experiment, then reserves a tiny baseline probability for a more reliable repair. This separation removes the geometric penalty of repeating the initial diagnostic. Sections 6–9 show why retaining the whole diagnostic frontier matters: support singularities create an exact budget threshold, lattice evidence produces a periodic prefactor, and adaptive choice improves an explicitly certified finite-budget optimum.

| Symbol | Meaning |
|---|---|
| \(\delta\), \(\sigma^2\) | Unknown positive gap and known critical-arm variance |
| \(P_i,Q_i,g_i\) | Baseline law, alternative law, and positive baseline regret cost of diagnostic mode \(i\) |
| \(C\), \(\Pi_C\) | Baseline-regret budget and eligible anytime policies |
| \(L_\delta\) | \(\log\log(\delta^{-2})\), used only near zero |
| \(\mathcal A(C)\) | Best normalized small-gap regret coefficient |
| \(T,c(T),q(T)\) | Diagnostic stopping time, expected baseline cost, and alternative stopping probability |
| \(\mathcal D(C)\) | Smallest diagnostic false-stopping probability at cost at most \(C\) |
| \(s_i,\rho,\kappa\) | Singular mass, best singular mass per cost, and best relative entropy per cost |

The formal definitions follow in Section 2. Sections 3–5 prove T1; Sections 6–9 give its structural consequences. Section 10 records a classical evaluation formulation with stronger absolute-continuity assumptions. Section 11 preserves earlier quantitative bounds and explicit constructions.

## 1. Problem, background, and contributions

Knowing the optimal mean of a bandit does not reveal which arm achieves it. A particularly small structured family already separates two costs: collecting observations that identify a fixed baseline, and detecting an arbitrarily small change in a different arm. Lattimore and Munos [2, Appendix A] gave an anytime bounded-regret construction for this setting and asked whether its iterated logarithm could be removed. The finite-horizon lower assertion that preceded their question was false; it is neither an assumption nor a target of the present paper.

Earlier research on the present family established a positive iterated-logarithm obstruction, a directional absolute-continuity criterion, and exponential upper and lower bounds as the permitted baseline regret grows. Those results left the finite-budget coefficient unspecified. Their upper construction repeatedly restarted the same diagnostic test, introducing a geometric factor. Their lower proof retained only the relative entropy of a finite history, which discards information about the entire shape of the diagnostic experiment.

We preserve those earlier results and replace the coarse comparison by an exact operational identity. The new quantity is a conventional controlled stopping frontier: minimize the probability of stopping in one environment subject to a finite expected observation cost and almost-sure stopping in the other. The main result proves that this quantity is exactly the unknown-gap bandit coefficient, after a factor of twice the Gaussian variance. In particular, finite-budget properties that cannot be read from a KL-per-cost number remain visible in the bandit problem.

Farrell-type iterated-logarithm bounds, likelihood-ratio stopping, random-walk overshoot calculations, and dynamic programming are established methods. We do not claim them as new. We give a self-contained Gaussian stopping lemma because the exact randomization and one-sided hypotheses matter here. The proposed contribution is the operational bridge, its extension to adaptive diagnostic choices, and the precise finite-budget consequences proved below. The relation to active sequential testing [4] and modern overshoot corrections [5] is discussed in Section 12; neither a new Bellman principle nor a generally optimal likelihood threshold is asserted.

## 2. Statistical experiments and the exact frontier

Fix a finite nonempty set of diagnostic modes \(i=1,\ldots,K\). Their known reward laws \(P_i,Q_i\) are Borel probability measures on the real line with finite first absolute moments and means

\[
\int y\,P_i(dy)=-g_i<0,\qquad \int y\,Q_i(dy)=0.
\tag{1}
\]

Let \(\sigma^2>0\) be known. Arm 0 is the critical arm. The baseline and alternatives are

\[
\nu_0=(N(0,\sigma^2),P_1,\ldots,P_K),\qquad
\nu_\delta=(N(-\delta,\sigma^2),Q_1,\ldots,Q_K),
\quad0<\delta\le1.
\tag{2}
\]

Every observation is fresh conditional on its selected arm. Equivalently, each arm has an independent pre-generated reward stream. A policy takes one action at every calendar round, using the past and independent randomization. One fixed policy is used for every horizon and gap; it may know all the laws and the budget, but not the true environment or \(\delta\).

Let \(N_i(\infty)\) be the total number of pulls of arm \(i\). Expected pseudo-regret, defined as the expectation of the sum of nonnegative mean gaps, satisfies by monotone convergence

\[
R_\infty(\nu_0)=E_0\sum_{i=1}^K g_iN_i(\infty),\qquad
R_\infty(\nu_\delta)=\delta E_\delta N_0(\infty).
\tag{3}
\]

Write \(L_\delta=\log\log(\delta^{-2})\), using this expression only sufficiently near zero. For \(C\ge0\), let \(\Pi_C\) consist of policies satisfying \(R_\infty(\nu_0)\le C\) and \(R_\infty(\nu_\delta)<\infty\) for every positive gap. Define

\[
\mathcal A(C)=\inf_{\pi\in\Pi_C}
\limsup_{\delta\downarrow0}
\frac{\delta R_\infty^\pi(\nu_\delta)}{L_\delta},
\tag{4}
\]

with the infimum of the empty set equal to \(+\infty\). The policy is fixed before the gap limit. This is not a pointwise lower bound at every small gap and not a joint finite-horizon, budget, and gap limit.

A **controlled diagnostic experiment** uses only the modes \(1,\ldots,K\). At diagnostic time \(n\), it either stops or selects the next mode using its diagnostic history and an independent initial seed. Its stopping time \(T\) takes values in \(\mathbb N_0\cup\{\infty\}\); stopping at time zero is allowed. The selection and stopping kernels are the same under the baseline diagnostic environment \(P\) and alternative diagnostic environment \(Q\). Its baseline cost and false-stopping probability are

\[
c(T)=E_P\sum_{n=1}^{T}g_{I_n},\qquad
q(T)=\Pr_Q(T<\infty).
\tag{5}
\]

Because \(g_{\min}=\min_i g_i>0\), finite cost implies \(E_PT<\infty\), and hence \(P\)-almost-sure termination. No termination requirement is imposed under \(Q\). Define

\[
\mathcal D(C)=\inf\{q(T):c(T)\le C\}.
\tag{6}
\]

**Theorem T1 (exact operational equivalence).** Under (1)–(2), for every \(C>0\),

\[
\boxed{\mathcal A(C)=2\sigma^2\mathcal D(C).}
\tag{7}
\]

The class \(\Pi_C\) is nonempty for every positive \(C\). At zero budget,

\[
\Pi_0=\varnothing,\quad \mathcal A(0)=+\infty,\quad
\lim_{C\downarrow0}\mathcal A(C)=2\sigma^2.
\tag{8}
\]

Both sides of (7) are infima over the full indicated classes. In particular, an optimal diagnostic rule need not induce a bandit policy attaining the exact coefficient. The proof establishes arbitrarily close feasible policies.

## 3. Two Gaussian stopping lemmas

We first work with variance one. The filtration may contain an arbitrary independent initial seed with the same law for every mean. This covers all simulation and randomization used later.

**Lemma L1 (sharp survival-probability lower bound).** Let \(\tau\) be a stopping time for i.i.d. \(N(-\delta,1)\) observations and the common independent seed, with values in \(\mathbb N_0\cup\{\infty\}\). If \(p=\Pr_0(\tau=\infty)\), then

\[
\limsup_{\delta\downarrow0}
\frac{\delta^2E_\delta\tau}{L_\delta}\ge2p.
\tag{9}
\]

**Proof.** The assertion is immediate if \(p=0\). Otherwise suppose the limsup is less than \(2p\), and choose \(a<2p\) that bounds the normalized expectations for all sufficiently small gaps. Choose \(b,q\) with \(a/p< b<2\) and \(b/2< q<1\). Put

\[
u_\delta=\lfloor\delta^{-2}L_\delta^{-2}\rfloor,
\qquad v_\delta=\lceil b\delta^{-2}L_\delta\rceil.
\tag{10}
\]

The KL divergence between the first \(u_\delta\) observations at mean \(-\delta\) and zero is \(u_\delta\delta^2/2=o(1)\); the seed adds none. Total variation therefore gives \(\Pr_\delta(\tau>u_\delta)\ge p-o(1)\). Markov's inequality gives \(\Pr_\delta(\tau>v_\delta)\le a/b+o(1)\). Hence the probability of \(u_\delta<\tau\le v_\delta\) is bounded below by some fixed \(e>0\).

Under mean \(-\delta\), write \(W_n=\sum_{j\le n}(X_j+\delta)\). The likelihood ratio \(Z_n=d\Pr_\delta/d\Pr_0\) through time \(n\) satisfies

\[
\log Z_n=\tfrac12n\delta^2-\delta W_n.
\tag{11}
\]

For a standard Gaussian random walk, the exponential-martingale maximal inequality gives
\(\Pr(\max_{j\le n}|W_j|\ge x)\le2e^{-x^2/(2n)}\).
Applied with \(n=v_\delta\) and \(x\) a fixed positive multiple of \(L_\delta/\delta\), it tends to zero. Thus, except on an event of probability \(o(1)\), all \(n\le v_\delta\) satisfy \(\log Z_n\le qL_\delta\). The event
\(F_\delta=\{u_\delta<\tau\le v_\delta,\log Z_\tau\le qL_\delta\}\)
therefore has probability at least \(e/2\) under the alternative. Summing the finite-time change-of-measure identity over the possible values of \(\tau\) gives

\[
\Pr_0(u_\delta<\tau\le v_\delta)
\ge(e/2)e^{-qL_\delta}.
\tag{12}
\]

Choose \(r\) with \(1< r<1/q\), and set \(\delta_k=e^{-k^r}\). The intervals \((u_{\delta_k},v_{\delta_k}]\) are eventually disjoint: the ratio of consecutive \(\delta_k^{-2}\) grows faster than any power of \(\log k\). But (12) bounds their null probabilities below by a positive multiple of \(k^{-rq}\), whose sum diverges. A single stopping time cannot belong to disjoint intervals with a divergent sum of probabilities. This contradiction proves (9). The argument treats the seed directly and never integrates a seedwise limsup. ∎

This is a self-contained version of the sharp Gaussian mechanism underlying the classical Farrell theory [1]. It imposes no two-decision sign-testing hypothesis and does not require termination at positive means.

**Lemma L2 (screens arbitrarily close to the sharp coefficient).** For every \(a>2\) and \(\beta\in(0,1)\), there is a negative-mean screen \(\sigma_\beta\) such that

\[
\Pr_0(\sigma_\beta<\infty)\le\beta,\qquad
E_\delta\sigma_\beta<\infty\quad(\delta>0),\qquad
\limsup_{\delta\downarrow0}\frac{\delta^2E_\delta\sigma_\beta}{L_\delta}\le a.
\tag{13}
\]

**Proof.** Choose \(0< r<1< s\) with \(2s/r< a\). For all integers \(k\ge k_0\), where \(k_0\) is sufficiently large that the following times increase strictly, set \(n_k=\lceil e^{k^r}\rceil\), and let \(Z=\sum_{k\ge k_0}k^{-s}\). At \(n_k\), reject if

\[
\sum_{j\le n_k}X_j\le-\sqrt{2n_k\log(Zk^s/\beta)}.
\tag{14}
\]

The null crossing probability at that time is at most \(\beta k^{-s}/Z\), so the union bound proves the error guarantee. Also \(n_{k+1}/n_k\to1\), while

\[
\log(Zk^s/\beta)=(s/r)\log\log n_k+O_\beta(1).
\tag{15}
\]

Fix \(b>2s/r\). The first grid time \(n_*\) exceeding \(b\delta^{-2}L_\delta\) is asymptotic to that target. Beyond it, the boundary magnitude divided by sample size is at most \((1-\eta)\delta\) for some \(\eta>0\), once \(\delta\) is small. To see this uniformly on the tail, bound (15) above by \((s/r+\varepsilon)\log\log n\) for a sufficiently small fixed \(\varepsilon>0\), and use that \((\log\log n)/n\) decreases eventually. Gaussian tails then give \(\Pr_\delta(\sigma_\beta>n_k)\le e^{-c\delta^2n_k}\) for \(n_k\ge n_*\), with \(c=\eta^2/2>0\).

The tail-sum formula bounds the expectation by \(n_*\) plus

\[
\sum_{n_k\ge n_*}(n_{k+1}-n_k)e^{-c\delta^2n_k}
\le\int_{n_*}^{\infty}e^{-c\delta^2t/2}\,dt
=o(\delta^{-2}L_\delta),
\tag{16}
\]

where we used \(n_{k+1}\le2n_k\) on the tail. Thus the normalized limsup is at most \(b\), and letting \(b\downarrow2s/r\) proves the last claim. For each fixed positive gap, the boundary divided by sample size tends to zero and the same summable tail argument proves finite expectation. ∎

After dividing observations by \(\sigma\), Lemmas L1–L2 apply with gap \(\delta/\sigma\). Since \(L_{\delta/\sigma}/L_\delta\to1\), their coefficients become \(2\sigma^2p\) and any \(a>2\sigma^2\), respectively.

## 4. Diagnostic feasibility and continuity

**Lemma L3 (arbitrarily reliable finite-cost diagnostics).** For every pair \(P_i\ne Q_i\), there exist randomized or deterministic diagnostic stopping rules using only mode \(i\), with finite baseline expected cost and arbitrarily small probability of stopping under \(Q_i\).

**Proof.** Choose a Borel event \(B\) with \(p=P_i(B)>q=Q_i(B)\). Such an event exists because the probability measures differ. If \(q=0\), stop at the first occurrence of \(B\); the baseline mean number of samples is \(1/p\), and the alternative stopping probability is zero. If \(p=1>q>0\), stop after \(m\) observations only if all belong to \(B\); after a failure continue forever. The baseline cost is \(mg_i\) and the alternative stopping probability is \(q^m\).

In the remaining case \(0< q< p<1\), use the Bernoulli log-likelihood increments favoring \(p\) over \(q\). Their baseline mean \(d\) is positive and their upper bound \(B_0\) is finite. Let \(H_h\) be the first time their sum reaches \(h>0\). The finite-sum martingale identity and bounded overshoot give
\(dE_P(H_h\wedge n)=E_PS_{H_h\wedge n}\le h+B_0\).
Monotone convergence proves \(E_PH_h\le(h+B_0)/d\). Under \(Q\), the likelihood product is a nonnegative mean-one martingale, so its crossing probability is at most \(e^{-h}\). Increasing \(h\) completes the proof. ∎

**Lemma L4 (geometry of the diagnostic frontier).** The function \(\mathcal D\) is nonincreasing, convex, and finite between zero and one. It is continuous on \((0,\infty)\), and

\[
\max\{0,1-C/g_{\min}\}\le\mathcal D(C)\le1.
\tag{17}
\]

**Proof.** A larger budget enlarges the admissible set. Stopping immediately has cost zero and false-stopping probability one. Mixing two experiments by an independent initial coin mixes both quantities, proving convexity by approximation if their infima are not attained. A finite convex function is continuous at every interior point of its domain. Finally, for any admissible experiment,
\(\Pr_P(T\ge1)\le E_PT\le C/g_{\min}\).
The event \(T=0\) depends only on the common seed, so
\(q(T)\ge\Pr_Q(T=0)=\Pr_P(T=0)\ge1-C/g_{\min}\).
Taking the infimum proves (17). ∎

## 5. Proof of the operational equivalence

### 5.1. Lower bound through the diagnostic clock

Fix \(\pi\in\Pi_C\), and introduce the auxiliary boundary environment
\(\bar\nu=(N(0,\sigma^2),Q_1,\ldots,Q_K)\).
Pre-generate the entire zero-mean arm-0 stream and all private policy randomization at diagnostic time zero. Their joint law is an independent seed relative to the diagnostic observations and is identical under the baseline and boundary environments.

Viewed in the clock of diagnostic pulls, the policy is a controlled stopping experiment. After \(n\) diagnostic observations, whether another diagnostic pull ever occurs is determined by those observations and the pre-generated seed. Its complement is a countable intersection of finite-calendar events, and the event of another pull is a countable union. If another pull occurs, its mode is measurable in the same information. No unused diagnostic reward is inspected. Thus the total diagnostic count
\(T=\sum_{i=1}^K N_i(\infty)\)
is a stopping time for this enlarged diagnostic filtration. Its cost is exactly the baseline regret in (3). Consequently,

\[
p:=\Pr_{\bar\nu}(T<\infty)\ge\mathcal D(C).
\tag{18}
\]

This enlargement is used only at the baseline and boundary. We do not pretend that the entire arm-0 stream has the same law at a nonzero gap.

For each fixed integer \(M\), use an actual Gaussian input stream for arm 0 and simulate all alternative diagnostic streams \(Q_i\) from an independent seed. Let \(\tau_M\) be the number of Gaussian inputs consumed before the \(M\)-th diagnostic choice, and infinity if it never occurs. To determine \(\{\tau_M\le n\}\), simulate until that choice or the request for input \(n+1\), whichever occurs first. This takes at most \(n+M\) actions. Thus \(\tau_M\) is a valid Gaussian sample-clock stopping time.

At zero mean its nontermination probability is
\(p_M=\Pr_{\bar\nu}(T< M)\uparrow p\).
At every alternative, finite \(E_\delta N_0(\infty)\) makes arm 0 used only finitely often almost surely. Since the policy acts forever, it takes infinitely many diagnostic actions. Hence \(\tau_M<\infty\) almost surely and \(E_\delta\tau_M\le E_\delta N_0(\infty)\). Lemma L1 gives a lower bound \(2\sigma^2p_M\) on the policy's coefficient. Taking the supremum over fixed \(M\), and then the infimum over policies, proves
\(\mathcal A(C)\ge2\sigma^2\mathcal D(C)\).

### 5.2. Upper bound with a rare strong repair

Fix \(0< b< C\), and take a diagnostic experiment \(T\) with cost at most \(b\) and false-stopping probability \(q\) arbitrarily close to \(\mathcal D(b)\). By Lemma L3 choose, on any one diagnostic mode, a repair rule \(H\) with finite baseline cost \(M_H\) and false-stopping probability \(q_H<1\), as small as desired. Choose \(a>2\sigma^2\). Lemma L2 supplies Gaussian screens with coefficient at most \(a\), with any fixed desired error level.

Run \(T\) first, using diagnostic arms. If it never stops, continue this diagnostic experiment forever. After it stops, run a fresh arm-0 screen of error at most \(\beta_0\). A nonrejecting screen keeps arm 0 forever. Only after a rejection enter repair cycles: run a fresh \(H\); if it crosses, run a fresh arm-0 screen of error at most \(1/2\); restart the repair cycle after that screen rejects. Each component uses fresh streams and seeds. The rules sample before testing their positive-time boundaries, so even if \(T=0\), no infinite sequence of zero-action operations occurs.

Let \(b_0\le\beta_0\) and \(b_1\le1/2\) be the actual baseline rejection probabilities of the first and repair screens. Independence of successive components gives

\[
R_\infty(\nu_0)
=c(T)+b_0\frac{M_H}{1-b_1}
\le b+2\beta_0M_H.
\tag{19}
\]

Choose \(\beta_0>0\) so small that this is at most \(C\). Under every alternative the screens terminate with finite means. An infinite diagnostic phase incurs no alternative regret, because all diagnostic arms are optimal. Exact accounting gives

\[
E_\delta N_0(\infty)
=q\left(E_\delta\sigma_{\beta_0}
+\frac{q_H}{1-q_H}E_\delta\sigma_{1/2}\right)<\infty.
\tag{20}
\]

The resulting feasible policy has adaptation coefficient at most \(aq/(1-q_H)\). Every parameter is fixed before the gap tends to zero. Using the outer infimum over policies, we may let \(a\downarrow2\sigma^2\), \(q_H\downarrow0\), and \(q\downarrow\mathcal D(b)\). Finally let \(b\uparrow C\) and use Lemma L4. This proves the reverse inequality in (7). Taking \(T=0\) in the same construction establishes nonemptiness of \(\Pi_C\) for every \(C>0\).

### 5.3. The exceptional endpoint

At baseline budget zero, no diagnostic arm can ever be selected with positive probability. For a fixed calendar time, the event of the first diagnostic choice by that time depends only on a finite arm-0 Gaussian prefix and the seed. Finite Gaussian laws at zero and negative means are mutually absolutely continuous. That event therefore also has probability zero at every alternative. Taking a countable union over time shows that arm 0 is pulled forever under each alternative, giving infinite regret. Thus \(\Pi_0=\varnothing\). The limit in (8) follows from (7) and (17). This completes Theorem T1.

## 6. The exact singular-witness budget

Let \(S_i\) be a Borel support for the part of \(P_i\) singular to \(Q_i\), chosen so that \(Q_i(S_i)=0\) and \(P_i\) restricted to \(S_i^c\) is absolutely continuous with respect to \(Q_i\). Write

\[
s_i=P_i(S_i),\qquad \rho=\max_i\frac{s_i}{g_i},
\qquad C_{\mathrm{sing}}=1/\rho,
\tag{21}
\]

with \(1/0=+\infty\). The singular mass, rather than a particular smaller witness event, determines the threshold.

**Theorem T2 (sharp zero-coefficient threshold).** For every finite \(C\ge0\),

\[
\mathcal D(C)=0
\quad\Longleftrightarrow\quad
\rho>0\text{ and }C\ge C_{\mathrm{sing}}.
\tag{22}
\]

At \(C_{\mathrm{sing}}<\infty\), a bandit policy actually has zero regret at every alternative and baseline regret exactly \(C_{\mathrm{sing}}\). Below that budget, every policy has adaptation coefficient bounded below by the strictly positive number \(2\sigma^2\mathcal D(C)\). If all \(P_i\ll Q_i\), this positivity holds at every finite positive budget, including when some relative entropies are infinite.

**Proof.** If \(s_i>0\), pull mode \(i\) until an observation enters \(S_i\). The baseline expected cost is \(g_i/s_i\), and the experiment never stops under \(Q\). Choosing a mode maximizing \(s_i/g_i\) proves sufficiency. In the bandit, use arm 0 forever after the witness. Under every alternative the witness never occurs, so only optimal diagnostic arms are used.

For necessity, we prove a uniform positive lower bound over all experiments of cost at most \(C< C_{\mathrm{sing}}\). This uniformity is essential: positivity for each particular experiment would not establish positivity of the infimum. Let \(S\) be the first observed singular witness. Predictability of the mode choices and a union bound yield

\[
\Pr_P(S\le T)
\le E_P\sum_{n=1}^{T}s_{I_n}
\le\rho C.
\tag{23}
\]

Every admissible \(T\) is finite \(P\)-almost surely, so \(\Pr_P(T< S)\ge1-\rho C\). Also \(\Pr_P(T>n)\le C/[g_{\min}(n+1)]\). Choose one integer \(n\) so that

\[
\eta=1-\rho C-\frac{C}{g_{\min}(n+1)}>0.
\tag{24}
\]

Then every admissible experiment has \(\Pr_P(T\le n,T< S)\ge\eta\).

Let \(f_i=d(P_i|_{S_i^c})/dQ_i\). On nonsingular observations these densities are finite almost surely under the corresponding restricted baseline laws. Because there are finitely many modes, choose \(M\ge1\) such that

\[
n\max_i P_i(S_i^c\cap\{f_i>M\})\le\eta/2.
\tag{25}
\]

For any adaptive experiment, the probability that one of its first at most \(n\) nonsingular observations violates this bound is at most \(\eta/2\). On the remaining part of \(\{T\le n,T< S\}\), the stopped-path density of the restricted baseline law relative to the alternative law is the product of at most \(n\) factors \(f_i\), and is at most \(M^n\). Stopping and action probabilities cancel because the kernels and seed are common. Consequently

\[
q(T)\ge\Pr_Q(T\le n)\ge\frac{\eta}{2M^n}>0.
\tag{26}
\]

All constants depend only on the laws and budget, not the experiment. This excludes an infimum of zero below the claimed threshold. When \(\rho=0\), the same argument works for every finite \(C\). The bandit conclusions follow from T1 and the explicit witness policy. ∎

## 7. Large budgets and arbitrary relative entropy

The finite-budget frontier depends on the full experiment, but its exponential rate has a simpler description. This section assumes **every** \(P_i\ll Q_i\). A singular companion mode would instead invoke T2, even if another mode had infinite KL.

Define

\[
d_i=\operatorname{KL}(P_i,Q_i)\in(0,\infty],\qquad
\kappa=\max_i d_i/g_i.
\tag{27}
\]

Distinct means ensure distinct laws, so every finite \(d_i\) is positive.

**Theorem T3 (complete entropy rate).** If all \(d_i\) are finite, then

\[
\mathcal D(C)\ge e^{-\kappa C},\qquad
\lim_{C\to\infty}-\frac{\log\mathcal D(C)}C=\kappa.
\tag{28}
\]

If at least one \(d_i=\infty\), while all \(P_i\ll Q_i\), then \(\mathcal D(C)>0\) for every finite \(C\), and the limit in (28) is \(+\infty\). The corresponding limits for \(-C^{-1}\log\mathcal A(C)\) are identical. These rate conclusions require no bound on the original likelihood increments or their mean overshoots.

**Proof.** For a feasible diagnostic rule, stop its recorded history at \(T\wedge n\) and pad all subsequent positions by an identical dummy symbol. The finite-history chain rule gives, when \(\kappa<\infty\),

\[
\operatorname{KL}(P^{(n)},Q^{(n)})
=E_P\sum_{j=1}^{T\wedge n}d_{I_j}
\le\kappa C.
\tag{29}
\]

The stopping flag is included in this history. Applying data processing to \(\{T\le n\}\), then taking \(n\to\infty\), yields
\(\operatorname{kl}(1,q(T))=\log(1/q(T))\le\kappa C\).
Only stopped finite histories were compared; there is no assertion of equivalence between infinite product measures. Infimizing proves the lower bound.

For the matching rate, fix a mode and coarsen its observations by a finite Borel partition. Write \(d^{(m)}\) for the resulting discrete KL. Finite partitions can be chosen with \(d^{(m)}\uparrow d_i\), including an infinite limit. Here is the standard approximation argument. If \(f=dP_i/dQ_i\), take increasing finite partitions generating the Borel sigma-field, and let \(f_m=E_{Q_i}(f\mid\mathcal F_m)\). Then \(f_m\to f\) almost surely; conditional Jensen bounds \(E f_m\log f_m\) above by \(E f\log f\), and Fatou applied after adding \(1/e\) gives the reverse limiting inequality. Refinement makes these integrals nondecreasing. Thus their limit is the full relative entropy.

For a partition with \(d^{(m)}>0\), the baseline log-likelihood increment has a finite upper bound \(B_m\). Its first crossing of level \(h\) has mean at most \((h+B_m)/d^{(m)}\), by the bounded-overshoot calculation in L3. Its alternative crossing probability is at most \(e^{-h}\). Taking \(h=d^{(m)}C/g_i-B_m>0\) gives

\[
\mathcal D(C)\le e^{B_m}e^{-d^{(m)}C/g_i}
\quad\text{for sufficiently large }C.
\tag{30}
\]

First let \(C\to\infty\) for this fixed partition, then refine it and maximize over modes. For finite \(\kappa\), this matches (29). For infinite \(\kappa\), it makes the lower limiting decay rate arbitrarily large. Finite-budget positivity in that case is supplied by T2, not by a finite-KL inequality. Finally T1 changes the logarithm only by the constant \(\log(2\sigma^2)\). ∎

## 8. A complete lattice frontier and its periodic prefactor

The entropy rate in T3 does not imply a single asymptotic prefactor. We now solve a diagnostic frontier at every budget.

Fix \(p\in(1/2,1)\), \(d=2p-1\), and \(r=(1-p)/p\). A diagnostic score \(\xi\in\{-1,+1\}\) has \(P(\xi=+1)=p\) and \(Q(\xi=+1)=1-p\). It can be realized by actual rewards \(Y\in\{-p,1-p\}\), with the lower reward corresponding to \(\xi=+1\). The baseline mean reward is \(-d\), and the alternative mean is zero. Thus its per-sample cost in the bandit model is \(g=d\).

Define the piecewise linear function on the real line

\[
\phi(x)=r^{\lfloor x\rfloor}
\bigl[1-(1-r)(x-\lfloor x\rfloor)\bigr].
\tag{31}
\]

**Theorem T4 (all-budget lattice solution).** For this single diagnostic mode,

\[
\mathcal D(C)=\phi(C)\quad(C\ge0),\qquad
\mathcal A(C)=2\sigma^2\phi(C)\quad(C>0).
\tag{32}
\]

The diagnostic infimum is attained by a mixture of two adjacent hitting levels. The ratio \(\mathcal A(C)/(2\sigma^2e^{-\kappa C})\), where \(\kappa=\log(1/r)\), is a nonconstant one-periodic function of \(C\). No attainment of the bandit infimum is inferred.

**Proof.** Put \(W_n=\sum_{j\le n}\xi_j\). For any finite-cost stopping time, bounded increments and \(E_PT<\infty\) give Wald's identity \(E_PW_T=dE_PT=c(T)\). Summing the finite-time likelihood identities on \(\{T=n\}\), including \(n=0\), gives

\[
q(T)=E_P r^{W_T}.
\tag{33}
\]

The function \(\phi\) is convex and decreasing: its slope on each integer interval is \(r^m(r-1)\), and these slopes increase with \(m\). Since \(W_T\) is integer-valued, Jensen gives

\[
q(T)=E_P\phi(W_T)\ge\phi(E_PW_T)\ge\phi(C).
\tag{34}
\]

For integer \(k\ge1\), let \(H_k\) be the first hit of \(k\), and set \(H_0=0\). Skip-free upward steps imply \(W_{H_k\wedge n}\le k\). Hence \(dE_P(H_k\wedge n)\le k\), proving finite \(E_PH_k\). Bounded increments then justify \(E_PW_{H_k}=dE_PH_k\); since \(W_{H_k}=k\), we obtain \(E_PH_k=k/d\). Equation (33) yields \(q(H_k)=r^k\). Mix \(H_m\) and \(H_{m+1}\), where \(m=\lfloor C\rfloor\), with probabilities \(1-\{C\}\) and \(\{C\}\). Its cost is \(C\) and its false-stopping probability is exactly \(\phi(C)\). This proves (32).

The ratio in the last claim equals
\(r^{-\{C\}}[1-(1-r)\{C\}]\).
It is periodic and equals one at integers. Strict convexity of \(r^x\) makes its chord strictly larger at every interior fractional part, so the ratio is nonconstant. ∎

## 9. An exact advantage from adaptive diagnostic choice

We next distinguish the full controlled frontier from the best experiment that chooses a single mode at time zero and thereafter uses only that mode. The latter class includes all randomized stopping rules and arbitrary initial random mixtures of the modes. It does not include every deterministic time-varying schedule; we make no comparison with that larger class.

Consider two modes whose integer evidence increments satisfy \(Q/P=2^{-\xi}\):

| Mode | Score and reward | Baseline probability | Alternative probability | Baseline cost |
|---|---|---:|---:|---:|
| A | \(\xi=2,\ Y=-2\) | \(4/7\) | \(1/7\) | \(g_A=1\) |
| A | \(\xi=-1,\ Y=1/3\) | \(3/7\) | \(6/7\) | |
| B | \(\xi=1,\ Y=-1\) | \(2/3\) | \(1/3\) | \(g_B=1/2\) |
| B | \(\xi=-1,\ Y=1/2\) | \(1/3\) | \(2/3\) | |

Both alternative means are zero and their baseline means are the negatives of the displayed costs. Mode A has KL per cost \((5/7)\log2\), strictly exceeding mode B's \((2/3)\log2\).

**Theorem T5 (exact rational controlled separation).** At \(C_0=23/16\), the full controlled and initially committed frontiers satisfy

\[
\mathcal D_{\mathrm{ctrl}}(C_0)=\frac12,
\qquad \mathcal D_{\mathrm{fixed}}(C_0)=\frac{25}{48}.
\tag{35}
\]

The corresponding bandit coefficient infima are \(\sigma^2\) and \(25\sigma^2/24\). The improvement is therefore exactly \(\sigma^2/24\) for this comparison class and budget. In particular, choosing the largest KL-per-cost mode does not solve the finite-budget problem.

### 9.1. A matching adaptive experiment

Start at evidence \(W=0\). At zero use B; stop if it moves to one. If it moves to minus one, use A until reaching \(\{0,1\}\). Stop at one, and repeat the procedure at zero. Terminal evidence is exactly one.

We justify the needed excursion calculation without optional stopping of an unbounded exponential martingale. For the A walk started at \(-k\), let \(H\) be its first entrance into \(\{0,1\}\). Its baseline drift is \(5/7\), and \(W_{H\wedge n}\le1\), so the finite-time mean identity gives \(E_P(H\wedge n)\le(7/5)(k+1)\). Thus \(E_PH<\infty\).

Set \(u=-2/3\), and define \(a_k=(2/5)(1-u^k)\) for \(k\ge0\), with \(a_{-1}=1\). These bounded numbers satisfy \(a_0=0\) and

\[
a_k=\frac47a_{k-2}+\frac37a_{k+1}\qquad(k\ge1).
\tag{36}
\]

The bounded harmonic process stopped at \(H\wedge n\) therefore converges by dominated convergence to the indicator of exiting at one. Hence the exit probability is \(a_k\). Bounded increments and finite \(E_PH\) now give \(E_PH=(7/5)(k+a_k)\). In particular, from minus one, the probability of exit at one is \(2/3\) and the mean number of A samples is \(7/3\).

Each visit to zero incurs a B cost \(1/2\). With probability \(1/3\) it enters the A excursion; with probability \((1/3)(1/3)=1/9\) it returns to zero. Summing the resulting geometric series gives finite total expected cost \(c\), where

\[
c=\frac12+\frac13\left(\frac73+\frac c3\right)
=\frac{23}{16}.
\tag{37}
\]

Since every action has likelihood factor \(2^{-\xi}\), the stopped-path identity yields \(q=E_P2^{-W_T}=1/2\). This proves the controlled upper bound in (35).

### 9.2. A global certificate for all controlled rules

Define a nonnegative potential by \(v(w)=2^{-w}\) for integers \(w\ge1\), and

\[
v(-k)=\frac{1169}{1200}+\frac7{15}k
+\frac1{200}\left(-\frac23\right)^k,
\qquad k\ge0.
\tag{38}
\]

Then \(v(0)=47/48\) and \(v(w)\le2^{-w}\). For \(k\ge1\), the latter follows from \(v(-k)\le47/48+7k/15\le1+k\le2^k\); the case \(k=0\) is explicit. Direct substitution gives the Bellman inequalities

\[
v(w)\le\frac{g_i}{3}+E_{P_i}v(w+\xi_i),
\qquad i\in\{A,B\}.
\tag{39}
\]

For completeness, their slacks are as follows. At \(w=-k\le-1\), A has zero slack and B has \((1-u^k)/90>0\). At zero, B has zero slack and A has \(19/168\). At one, the respective A and B slacks are \(109/336\) and \(23/144\). At every \(w\ge2\), they equal the positive costs \(1/3\) and \(1/6\). Thus (39) is verified on all integer states, not by a finite truncation.

For any admissible controlled stopping rule, apply (39) successively through \(T\wedge n\). It gives

\[
E_Pv(W_{T\wedge n})+\frac13E_P\sum_{j=1}^{T\wedge n}g_{I_j}
\ge v(0)=47/48.
\tag{40}
\]

The potential grows at most linearly on negative states and is bounded on nonnegative states. Since \(|W_{T\wedge n}|\le2T\) and finite cost implies finite \(E_PT\), dominated convergence applies. Using \(v(W_T)\le2^{-W_T}\) and the stopped likelihood identity gives

\[
q(T)+c(T)/3\ge47/48.
\tag{41}
\]

At \(c(T)\le23/16\), this yields \(q(T)\ge1/2\), establishing the exact controlled optimum.

### 9.3. Certificate and attainment for initial commitment

For mode B alone, put \(v_B(w)=2^{-w}\) for \(w\ge0\) and \(v_B(-k)=1+k/2\) for \(k\ge1\). For mode A alone, put \(v_A(w)=2^{-w}\) for \(w\ge0\) and

\[
v_A(-k)=1+\frac7{15}k-\frac1{75}(1-u^k),\qquad k\ge1.
\tag{42}
\]

Both potentials are nonnegative, bounded by \(2^{-w}\), and equal one at zero. For B, its action inequality \(v_B\le g_B/3+E_Pv_B\) is an equality at \(w\le0\). For A it is an equality at negative states; at zero its right side is \(23/21>1\). At positive states the likelihood-martingale identity leaves the positive cost term. The polynomial and geometric parts in (42) satisfy the same recurrence as (36), verifying the negative-state equality. Their pointwise upper bounds follow from linear growth, for example \(v_A(-k)\le1+7k/15+1/75\le1+k\le2^k\).

The same integrable telescoping argument therefore proves \(q+c/3\ge1\) for every rule restricted to either mode. Initial random mixtures preserve the inequality. At \(C_0\), this gives \(q\ge25/48\).

For equality, use B's first hit of evidence one with probability \(23/24\), and stop immediately with probability \(1/24\). The hitting rule has baseline cost \(3/2\) and false-stopping probability \(1/2\), by the skip-free calculation in T4. The mixture has cost \(23/16\) and false-stopping probability \(25/48\).

Finally, the lower clock reduction in T1 remains valid for an initially committed bandit policy, producing an initially committed diagnostic experiment. For its matching upper bound, use a prefix mixture of immediate stopping and B's hit of one at a budget \(b< C_0\), and use **B alone** for the repair rule in Section 5.2. The prefix's false-stopping probability is \(1-b/3\). Letting \(b\uparrow C_0\) gives coefficient infimum \(25\sigma^2/24\) without leaving the restricted class. The unrestricted identity gives \(\sigma^2\). This proves T5.

## 10. Classical likelihood-state dynamic programming and duality

For this section only, assume \(P_i\) and \(Q_i\) are mutually absolutely continuous for every mode. Put \(\ell_i=dQ_i/dP_i\) and let the initial likelihood state satisfy \(z\ge0\). A controlled diagnostic path has likelihood state \(Z_0=z\), \(Z_{n+1}=Z_n\ell_{I_{n+1}}(Y_{n+1})\). For a finite-cost experiment, the stopped likelihood identity gives \(E_PZ_T=zq(T)\).

**Theorem T6 (likelihood-state evaluation).** For \(\lambda>0\), start the recursion at zero terminal value:

\[
V_{\lambda,0}(z)=0,\qquad
V_{\lambda,n+1}(z)=
\min\left\{z,\min_i\left[\lambda g_i+
E_{P_i}V_{\lambda,n}(z\ell_i(Y))\right]\right\}.
\tag{43}
\]

Its increasing limit is the least nonnegative Bellman solution and equals

\[
V_\lambda(z)=\inf_T\{zq(T)+\lambda c(T):c(T)<\infty\}.
\tag{44}
\]

A stationary likelihood-state rule attains this Lagrangian value. Furthermore, for every \(C>0\),

\[
\mathcal D(C)=\sup_{\lambda\ge0}
\{V_\lambda(1)-\lambda C\},
\qquad V_0(1):=0.
\tag{45}
\]

This is a specialization of classical controlled optimal stopping, included to make the operational object evaluable. It is not a new dynamic-programming principle or a guarantee of an efficient finite numerical algorithm.

**Proof.** Induction gives \(0\le V_{\lambda,n}\le z\) and monotonicity in \(n\). Each function is measurable; one may also verify concavity and monotonicity in \(z\) by induction. The limit is finite, and monotone convergence together with the finite mode set allows passage through every expectation and minimum in (43). Starting from zero also shows by induction that the limit lies below every nonnegative Bellman solution.

The finite-horizon interpretation is a relaxation: one may stop and pay the current likelihood, or continue for at most \(n\) observations and pay zero if that horizon is reached without stopping. Thus, for every finite-cost admissible experiment, \(V_{\lambda,n}(z)\) is at most its cost up to \(T\wedge n\) plus its likelihood payment on \(\{T\le n\}\), and therefore at most its full nonnegative objective. This proves the lower bound of the value in (44) against every admissible experiment.

Choose a measurable minimizer of the limiting Bellman equation, taking the smallest index to resolve ties and stopping when the stopping term is chosen. There are finitely many actions. Along this policy the Bellman identity, stopped after \(n\) steps, gives

\[
V_\lambda(z)=E_P\left[
\lambda\sum_{j=1}^{T\wedge n}g_{I_j}
+\mathbf1_{\{T\le n\}}Z_T
+\mathbf1_{\{T>n\}}V_\lambda(Z_n)\right].
\tag{46}
\]

All terms are nonnegative. Hence the expected accumulated cost is bounded by \(V_\lambda(z)/\lambda\), and \(g_{\min}>0\) forces \(E_PT<\infty\). Fatou's lemma and monotone convergence in (46) imply that this policy's full likelihood-plus-cost objective is at most \(V_\lambda(z)\). The preceding lower bound proves equality and attainment. Formula (44), as an infimum of affine functions of \(z\), also confirms concavity and monotonicity.

For duality, first observe that
\(V_\lambda(1)=\inf_{c\ge0}(\mathcal D(c)+\lambda c)\).
One direction follows by applying the definition of \(\mathcal D\) to each experiment; the other follows by approximate minimizers at each budget and \(\lambda\ge0\). The finite convex nonincreasing function \(\mathcal D\) has a supporting slope at every \(C>0\). Writing that slope as \(-\lambda\), \(\lambda\ge0\), proves equality in the usual weak-duality bound and gives (45). At \(\lambda=0\), Lemma L3 implies \(\inf_Tq(T)=0\), justifying the stated convention. ∎

The zero terminal value in (43) is essential. Requiring forced stopping at every finite horizon makes the expected terminal likelihood equal to its initial value, so the resulting recursion retains a different boundary condition and does not approximate the power-one problem. The least-solution qualification is also essential: the function \(z\) itself is a larger Bellman fixed point. No part of T1–T5 requires the mutual absolute-continuity assumption of this section.

## 11. Preservation of the earlier support and budget results

We record explicitly how the original conclusions survive, including their displayed conservative constants and usable screening construction. In this section \(K=1\), \(\sigma^2=1\), and the diagnostic laws are denoted by \(G_0,G_1\), with means \(-g<0\) and zero. Write \(D=\operatorname{KL}(G_0,G_1)\) and \(\kappa=D/g\) when finite.

**Lemma L5 (bounded likelihood overshoot).** Suppose \(G_0\ll G_1\), \(0< D<\infty\), and \(Z=\log(dG_0/dG_1)(Y)\le B\) \(G_0\)-almost surely, where \(B<\infty\). For \(h>0\), let \(H_h\) be the first crossing of \(h\) by successive log-likelihood sums. Then

\[
E_{G_0}H_h\le\frac{h+B}{D},
\qquad\Pr_{G_1}(H_h<\infty)\le e^{-h}.
\tag{47}
\]

**Proof.** The log-likelihood is integrable under \(G_0\): its negative part has finite expectation because \(-x\log x\le1/e\) on \((0,1)\), and finiteness of KL then controls its positive part. For every deterministic \(n\), independence and predictability give
\(E S_{H_h\wedge n}=D E(H_h\wedge n)\).
Before crossing the sum is below \(h\), and a crossing overshoots by at most \(B\), so it is always at most \(h+B\). Monotone convergence proves the first assertion and almost-sure baseline termination. Under \(G_1\), the likelihood product is a nonnegative mean-one martingale; if a likelihood factor vanishes, its product remains zero. The maximal inequality proves the second assertion. No unbounded optional-stopping identity is assumed before establishing finite mean. ∎

**Lemma L6 (Gaussian mean excess).** If \(Z\sim N(1/2,1)\), then for all \(x\ge0\),

\[
E[(Z-x)_+]\le3\Pr(Z\ge x).
\tag{48}
\]

Consequently, for the Gaussian diagnostic pair \(G_0=N(-1,1)\), \(G_1=N(0,1)\), the likelihood crossing time satisfies

\[
E_{G_0}H_h\le2h+6.
\tag{49}
\]

**Proof.** Comparing normal densities at \(s+t\) and \(s\), then integrating over \(s\ge x\ge0\), gives
\(\Pr(Z\ge x+t)/\Pr(Z\ge x)\le e^{t/2-t^2/2}\).
Integrating over \(t\ge0\) bounds the ratio of the mean excess to the tail probability by
\(\int_0^\infty e^{t/2-t^2/2}dt\le e^{1/8}\sqrt{2\pi}<3\).
For a purely elementary final comparison, use \(e^{1/8}\le8/7\), \(\pi<22/7\), and \(2816/343<9\).

In the Gaussian pair the diagnostic increment is \(-Y-1/2\), distributed under the baseline as \(N(1/2,1)\). Conditional on no previous crossing, the remaining positive distance is \(x=h-S_{n-1}\). Apply (48) to this distance and sum over possible crossing times through \(N\). The expected overshoot on a crossing by \(N\) is at most three. Therefore
\(E S_{H_h\wedge N}\le h+3\).
The finite-time identity has mean increment \(1/2\), so
\((1/2)E(H_h\wedge N)\le h+3\).
Monotone convergence proves (49), including the needed almost-sure termination. ∎

**Lemma L7 (the original dyadic screen).** For \(\beta\in(0,1)\) and indices \(k\in\mathbb N_0\), the test rejecting at the first \(n_k=2^k\) with

\[
S_{n_k}\le-\sqrt{2n_k\log\!\left(
\frac{\pi^2(k+1)^2}{6\beta}\right)}
\tag{50}
\]

has null error at most \(\beta\), finite mean stopping time at every negative mean, and

\[
\limsup_{\delta\downarrow0}
\frac{\delta^2E_\delta\sigma_\beta}{L_\delta}\le64.
\tag{51}
\]

**Proof.** The one-time Chernoff bounds sum to \(\beta\). Let \(n_*\) be the first dyadic time at least \(32L_\delta/\delta^2\). Then \(n_*<64L_\delta/\delta^2\), and the logarithm in (50) there is \(2L_\delta+O_\beta(1)\). Its sample-mean boundary is therefore at most \(\delta/2\) for small gaps, and remains so at subsequent dyadic times. Hence the tail probability is bounded by \(e^{-\delta^2n_k/8}\). The dyadic tail-sum identity bounds the expectation by \(n_*\) plus \(8/[(e-2)\delta^2]\): after putting \(x_k=\delta^2n_k/8\), the terms \(x_ke^{-x_k}\) have ratio at most \(2/e\) once \(x_k\ge1\). The extra term is negligible on the scale of (51). For a fixed positive gap the same tail argument applies after a finite initial segment. ∎

**Theorem T7 (earlier conclusions, with their original constants).** The following statements all follow in the present framework.

1. If \(G_0\ll G_1\), every fixed anytime policy with finite total regret at the baseline and every alternative obeys
\[
\limsup_{\delta\downarrow0}
\frac{\delta R_\infty(\nu_\delta)}{L_\delta}>0.
\tag{52}
\]
If absolute continuity fails, a baseline-only witness gives finite baseline regret and zero regret at every alternative. Thus a uniform \(O(1/\delta)\) alternative bound with finite baseline regret exists exactly in the latter case.

2. If \(G_0\ll G_1\) and \(0< D<\infty\), then for every \(C\ge0\), with \(c_*=1/[2(2\log4+1)]\),
\[
\mathcal A(C)\ge
\frac{1}{2\lceil2(\log4)e^{\kappa C}\rceil}
\ge c_*e^{-\kappa C}.
\tag{53}
\]

3. Under L5, put \(C_* =\max\{2,\,1+(B+\log2)/\kappa\}\). For every \(C\ge C_*\),
\[
c_*e^{-\kappa C}\le\mathcal A(C)
\le128e^{B+\kappa}e^{-\kappa C}.
\tag{54}
\]
This includes finite-alphabet pairs with \(G_0\ll G_1\); common full support is unnecessary.

4. For \(G_0=N(-1,1)\) and \(G_1=N(0,1)\), for every \(C\ge9\),
\[
c_*e^{-C/2}\le\mathcal A(C)
\le128e^{7/2}e^{-C/2},
\qquad
\lim_{C\to\infty}-\frac{\log\mathcal A(C)}C=\frac12.
\tag{55}
\]

**Proof.** For (1), choose any finite positive budget containing the policy's baseline regret. T2 gives a positive diagnostic frontier and T1 gives a uniform positive coefficient. Conversely, if \(G_1(A)=0< G_0(A)=p_A\), pull the diagnostic until its first observation in \(A\), then keep arm 0. The baseline regret is \(g/p_A\), and every alternative regret is zero. This retains the original directional support result and explicit construction; T2 additionally identifies the best singular-witness budget.

For (2), T1 and T3 give the stronger bound \(\mathcal A(C)\ge2e^{-\kappa C}\) for \(C>0\), while \(\mathcal A(0)=+\infty\). This implies the first bound in (53). The second follows from
\(\lceil2(\log4)e^{\kappa C}\rceil\le(2\log4+1)e^{\kappa C}\).

For (3), use L5 with \(h=\kappa C-B>0\). The diagnostic cost is at most \(C\), so T1 gives
\(\mathcal A(C)\le2e^B e^{-\kappa C}\), which is stronger than the retained upper bound (54). The displayed \(C_*\) certainly makes \(h\) positive. The lower bound is (53).

For (4), L6 with \(h=C/2-3>0\) gives diagnostic cost at most \(C\). Thus T1 gives \(\mathcal A(C)\le2e^3e^{-C/2}\) for \(C>6\), implying (55) on its original range. The lower bound and exponent follow from (53) and T3, since \(D=1/2\) and \(g=1\). None of these conservative upper constants is claimed to be the optimal prefactor. ∎

The original regenerative policy also remains a correct feasible construction. A diagnostic crossing with baseline mean \(E_0H\) and alternative crossing probability \(q<1\), followed by a fresh screen with baseline rejection probability \(b<1\), has baseline regret \(gE_0H/(1-b)\) and alternative regret \(\delta qE_\delta\sigma/(1-q)\). L5–L7 justify its earlier bounded-increment and Gaussian estimates. The exact bridge uses a different repair design to avoid treating this geometric factor as optimal.

## 12. Relation to prior work and remaining boundaries

The source question is the known-optimal-value family in Lattimore and Munos [2]. Its quantifiers are retained: one anytime policy, unknown gap, and total expected pseudo-regret. Our results do not revive the earlier erroneous logarithmic-in-horizon claim in Bubeck, Perchet, and Rigollet [6, Theorem 8]; the counterexample and later discussion in [2,7] concern a different assertion. The original positive-limsup result is now a consequence of T1–T2, while its explicit constants and support construction are retained in T7.

Farrell [1] established the classical sharp iterated-logarithm phenomenon in sequential testing. Agrawal, Ram, and Ramdas [3] develop broader power-one stopping bounds and were the testing input to the earlier coarse reduction. L1 proves the Gaussian specialization needed here without claiming a new general testing theorem. Active choice of experiments and their Bayes dynamic programming are classical, including the active sequential testing framework of Naghshvar and Javidi [4]. Accordingly, T6 is presented as an evaluation formulation for the operational frontier, not as a new Bellman method. Fischer and Ramdas [5] explicitly study losses from overshoot and improvements to approximate SPRTs; the fact that overshoot can matter is not a new claim of this paper. T4–T5 instead identify its exact consequence for the bandit coefficient in the stated finite-budget examples.

The main mathematical distinction is that T1 equates an entire unknown-gap bandit optimization to a controlled diagnostic frontier, with exact factor \(2\sigma^2\), for every positive budget. The theorem covers arbitrary Borel diagnostic laws with finite first moments, including singular and infinite-KL regimes. Its proof neither assumes the diagnostic frontier is given by a single likelihood threshold nor reduces finite-budget behavior to KL per cost. T5 supplies an exact rational example where initial commitment is strictly suboptimal, although one mode has strictly better asymptotic KL per cost. No claim is made that its numerical advantage is the largest possible or that all nonadaptive time-varying schedules are inferior.

Several limits remain explicit. We have not solved the Gaussian diagnostic frontier at every budget, proved attainment of the bandit infimum, or established a joint horizon-gap-budget asymptotic law. The sparse difficult-gap lower bound cannot be promoted to a pointwise bound for all small gaps. The finite mode set and strictly positive costs ensure a positive minimum cost; infinitely many modes with costs tending to zero are outside the theorem. Arbitrary measurable policies are permitted, but the results do not give a representation or efficient implementation for arbitrary real distributions. The dynamic program is proved under mutual absolute continuity only, while the operational equivalence and singular classification do not require it.

All proofs are analytical. Finite rational checks of the displayed potentials, recurrences, and comparison examples can detect algebraic mistakes but do not replace the all-state inequalities, Gaussian arguments, or measure-theoretic proofs. No Lean verification or numerical simulation is used as a substitute for those arguments. A bounded literature comparison accompanies this research; it should not be read as an exhaustive global-priority claim.

## References

1. R. H. Farrell. *Asymptotic Behavior of Expected Sample Size in Certain One Sided Tests.* Annals of Mathematical Statistics 35(1):36–72, 1964. DOI: [10.1214/aoms/1177703731](https://doi.org/10.1214/aoms/1177703731).
2. Tor Lattimore and Rémi Munos. *Bounded Regret for Finite-Armed Structured Bandits.* Advances in Neural Information Processing Systems 27:550–558, 2014. Complete manuscript: [arXiv:1411.2919](https://arxiv.org/abs/1411.2919), Appendix A, Theorem 13 and Remark 14.
3. Shubhada Agrawal, Ashwin Ram, and Aaditya Ramdas. *On Stopping Times of Power-one Sequential Tests: Tight Lower and Upper Bounds.* [arXiv:2504.19952v2](https://arxiv.org/abs/2504.19952v2). The original coarse proof used its power-one lower bounds; the exact Gaussian lemma is proved here.
4. Mohammad Naghshvar and Tara Javidi. *Active Sequential Hypothesis Testing.* Annals of Statistics 41(6):2703–2738, 2013. DOI: [10.1214/13-AOS1144](https://doi.org/10.1214/13-AOS1144).
5. Lasse Fischer and Aaditya Ramdas. *Improving Wald's (Approximate) Sequential Probability Ratio Test by Avoiding Overshoot.* IEEE Transactions on Information Theory 72(4):2457–2471, 2026. DOI: [10.1109/TIT.2026.3658855](https://doi.org/10.1109/TIT.2026.3658855).
6. Sébastien Bubeck, Vianney Perchet, and Philippe Rigollet. *Bounded Regret in Stochastic Multi-Armed Bandits.* Proceedings of the 26th Annual Conference on Learning Theory, PMLR 30:122–134, 2013. [Official paper](https://proceedings.mlr.press/v30/Bubeck13.pdf). Theorem 8 is not used.
7. Aurélien Garivier, Pierre Ménard, and Gilles Stoltz. *Explore First, Exploit Next: The True Shape of Regret in Bandit Problems.* Mathematics of Operations Research 44(2):377–399, 2019. DOI: [10.1287/moor.2017.0928](https://doi.org/10.1287/moor.2017.0928), especially Appendix B.2 of the complete preprint.
