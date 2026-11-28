# Clock-tail universality and optimal control of branching restart

## Abstract

Global restart with branching replaces a failed cohort by an exponentially larger fresh cohort. We determine how the tail of the common reset clock changes its high-frequency completion law, and solve a constrained control problem over nonstationary restart schedules. If the baseline first-passage distribution satisfies $-\log G(t)\sim c t^{-\beta}$, a regularly varying clock tail of index $-\rho$ produces a Weibull generation law on a multiplicative scale. For finite-mean power-tail clocks, elapsed time has exponent $[\rho(\beta-1)-\beta]/(\beta+\rho)$. Thus, for $\beta>1$, changing a finite-mean clock can reverse the slowdown caused by exponential resetting. For infinite-mean clocks we obtain a coupled Poisson first-success and elapsed-time limit, its Laplace transform, and its sharp positive-moment threshold; index one has a distinct truncated-mean normalization. Weibull clock tails and finite endpoints yield different fluctuation classes, including a competition between generation fluctuations and Gaussian clock noise.

For policies that allow every failed cohort to run for at least $h$, we prove the optimal mean and fixed-quantile law $C_\beta(ch/\log b)^{1/(\beta+1)}$, identify the full logarithmic reliability frontier, and show that every asymptotically mean-optimal policy spends fractions $1/(\beta+1)$ and $\beta/(\beta+1)$ on proliferation and the successful final search. No iid timer family attains this constant. A convex cumulative hazard permits an exact finite-horizon optimizer; a generation cap gives an explicit latency–population frontier. Brownian first passage and random acceleration illustrate the conclusions. Complete proofs also retain the regularly varying baseline's lattice/Gaussian laws, marked resource limits, exponential-clock essential-singularity and moment laws, and the exclusion of all-rate distributional invariance. The stronger single Volterra nonexistence question remains open.

## Introduction and principal conclusions

Restart changes the age distribution of an ongoing search. Branching changes how many independent searches are available. When the two mechanisms are linked, a long reset interval can both delay proliferation and allow an unusually large cohort enough time to complete. The effect of a reset-clock tail therefore cannot be inferred from the mean reset interval alone. A related control question asks how much time an optimal procedure should spend creating cohorts before giving one of them a substantial search interval.

We use the global common-clock model of Pal, Eliazar and Reuveni [P19]. Generation $j$ contains $b^j$ fresh independent copies, where the integer $b\ge2$ is fixed. The first completion ends the process; a reset cancels all unfinished copies and launches the next generation. Different cohorts use independent completion arrays. The arbitrary-clock cycle representation and mean identity are prior results. Our contributions concern the clock-dependent high-frequency laws and uniform optimization over a precisely specified class of schedules.

Let $X\in[0,\infty]$ be a baseline completion time, $G$ its distribution function, and $M_j$ the minimum in generation $j$. For iid positive finite clock variables $E_j$, the actual reset deadline is $E_j/\lambda$. Completion has priority at an exact tie. With $K=\min\{j:\lambda M_j\le E_j\}$, the completion time is

$$
\lambda T=\sum_{j< K}E_j+\lambda M_K,
\qquad A=\frac{b^{K+1}-1}{b-1}.
$$
The positive parameter $\lambda$ is an inverse scale. It is a Poisson rate only when the $E_j$ are unit exponentials. An atom at infinity in the baseline is allowed except where a theorem expressly requires a proper distribution or a tail-integrability condition. The equation and theorem prefixes O, H, L, P, R, E and Q distinguish the parts below; assumptions are restated in each part. Within Part R the baseline random variable is denoted by $T$, following its separate local notation.

### Clock-tail transitions

Write $A_0=c/\log b$. Under the logarithmic short-time condition $-\log G(t)\sim c/t^\beta$, heavy clocks with $\Pr(E>x)\sim D x^{-\rho}$ have scales

$$
n_\lambda=A_0^{\rho/(\beta+\rho)}D^{-\beta/(\beta+\rho)}
\lambda^{\beta\rho/(\beta+\rho)},\qquad
q_\lambda=(DA_0)^{1/(\beta+\rho)}\lambda^{\beta/(\beta+\rho)}.
$$
For every $\rho>0$, $K/n_\lambda$ converges to a Weibull variable $W$ with survival $\exp[-x^{1+\rho/\beta}/(1+\rho/\beta)]$. Its completing mark, divided by $q_\lambda$, converges to $W^{-1/\beta}$. The elapsed-time scale depends on whether the clock has a finite mean:

| Clock regime | Elapsed-time normalization and limit | Required baseline information |
| --- | --- | --- |
| Regularly varying tail, $\rho>1$ | $\lambda T/(\mu n_\lambda)\Rightarrow W$, with mean convergence | Logarithmic short-time equivalent |
| Tail index one | $\lambda T/[n_\lambda\mu(q_\lambda)]\Rightarrow W$, where $\mu(q)=\mathbb E(E\wedge q)$ | Logarithmic short-time equivalent |
| Regularly varying tail, $0<\rho<1$ | $\lambda T/q_\lambda\Rightarrow V$, a coupled Poisson stopped-clock law | Logarithmic short-time equivalent |
| Weibull tail $e^{-s^\gamma}$ | Centered reverse-Gumbel count and time fluctuations | $G(t)\sim A t^\nu e^{-c/t^\beta}$ |
| Finite endpoint with exponent $r>0$ | Weibull count window; Gaussian, mixed, or generation-dominated time noise according as $r<1,r=1,r>1$ | $G(t)\sim A t^\nu e^{-c/t^\beta}$ |

The infinite-mean limit is not an independent stable clock evaluated at a stopping time. The first success removes clock marks above a moving boundary, while the failed clock marks below it accumulate. Theorem H3 constructs this dependence explicitly. The limit has a finite positive moment of order $p$ exactly when $p<\beta+\rho$; this does not imply convergence of finite-rate moments. In particular, an allowed atom at infinity can make every finite-rate moment of order $p\ge\rho$ infinite.

For $\beta>1$, the finite-mean power-tail boundary is $\rho_c=\beta/(\beta-1)$. A clock with $1<\rho<\rho_c$ drives the completion time and its mean to zero, whereas one with $\rho>\rho_c$ produces divergence. The equality case has a nondegenerate order-one limit for exact power tails. General slowly varying factors are handled by the implicit scales in Part H and may change behavior at the power-law boundary. All clocks in this finite-mean comparison can be normalized to the same mean before scaling. In the random-acceleration example, $\beta=3$: exponential clocks give order $\lambda^2/(\log\lambda)^3$, while finite-mean power tails with $1<\rho<3/2$ give completion tending to zero for the same baseline process.

### Constrained optimization and its meaning

Optimizing the iid clock under a fixed mean alone is degenerate in an unlimited-population model: for every proper baseline law, the infimum mean completion time is its essential infimum, approached by bounded two-point clocks (Theorem O1). We therefore separately study the class $\Pi_h$ in which every unsuccessful generation must run for at least $h>0$. A successful cohort may finish sooner. This is a minimum running-time constraint, and is not equivalent to prescribing mean clock $h$.

Put

$$
s_h=(ch/\log b)^{1/(\beta+1)},\quad n_h=s_h/h,\quad
a_\beta=\beta^{1/(\beta+1)},\quad
v_\beta=\beta^{-\beta/(\beta+1)},\quad C_\beta=a_\beta+v_\beta.
$$
Over all completion-only, history-dependent schedules in $\Pi_h$, the optimal mean and every fixed completion quantile are asymptotic to $C_\beta s_h$. Theorems O4–O7 give the logarithmic reliability function, the optimal schedules' necessary time allocation, and the frontier when the maximal generation is $\eta n_h$. The mean theorem without a generation cap permits baseline mass at infinity, because its construction uses repeated bounded finishing windows. A finite cap requires an additional far-tail assumption for a finite mean; the quantile frontier does not.

There is also a strict separation from iid deadlines:

$$
\liminf_{h\downarrow0}\inf_{\substack{R_h\ge h\ \mathrm{a.s.}\\\text{iid deadlines}}}
\frac{\mathbb E T_h^{R_h}}{s_h}>C_\beta.
$$
The timer law may vary arbitrarily with $h$. Theorem O8 proves this strict gap by combining optimal-policy rigidity with independent deadline draws. It does not give a numerical gap constant or solve the best iid constrained timer. When the cumulative hazard is convex, Theorem O3 additionally identifies the exact finite-horizon optimum: short proliferation intervals followed by a final search interval. The asymptotic results do not assume that convexity.

### Relation to prior work and retained scope

[P19] introduced the present branching restart model, obtained its arbitrary-reset mean iteration, and studied low-rate improvement and a fixed-batch extreme-value limit. Pal and Reuveni [PR17] obtained optimality of a deterministic iid cutoff in the no-branching model. Our all-policy dwell-constrained frontier and strict iid gap have a different feasible set and population mechanism. Linn and Lawley [LL23] prove frequent-reset distribution and moment laws for fixed-size attempts; those results do not include the growing-cohort Poisson boundary in Part H. Nonexponential and heavy-tailed reset clocks themselves are established topics [NG16]. Deadline completion probabilities and quantile objectives also precede this work [L16, B20]. Continuous-time universal restart strategies are studied in [L21]. We claim the stated branching-specific laws and constrained theorems, not those general subjects.

Eliazar's *Branching Search* [E17] is a close deterministic-period predecessor. Its metadata, accessible description, and Vidmar's account were checked, but its complete text was not available. Accordingly we make no general priority claim for deterministic branching search, deterministic-clock phase phenomena, or generic branching formulas. The novelty comparison is bounded by the inspected sources. The primary sources and their precise accessible scopes are recorded in the accompanying source register.

Parts R, E and Q retain the complete earlier mathematical scope. Part R treats the regularly varying baseline: an integer phase law for generations, an independent Gaussian clock fluctuation, periodic mean corrections, resource moments, and a marked effort limit. It also excludes every nontrivial all-rate invariant law under Vidmar's original assumptions [V20], without asserting nonexistence for the stronger single Volterra equation. Parts E and Q prove the essential-singularity exponential-clock window, resource moment growth, and all finite polynomial fluctuation moments. These are included with their proofs so that the clock and control results do not replace or weaken the earlier conclusions.

# Part O. Optimal control with a minimum running time

## O1. Model and the role of the constraint

Fix an integer b >= 2. In generation j >= 0, launch b^j fresh independent copies of a nonnegative extended-valued completion time X, with distribution function G and survival S = 1-G. Write M_j for the minimum in that cohort. The arrays defining distinct generations are independent. A reset cancels the current cohort and starts the next. The process stops at the first actual completion.

A policy may use the generation index, elapsed time, the information that no task has yet completed, and an auxiliary random seed independent of all completion arrays. It does not observe the future completion times of fresh attempts. Before completion, an age-dependent randomized restart rule is included: conditional on its seed, its all-failure trajectory is a deterministic sequence of reset times.

For the minimum-dwell class Pi_h, every unsuccessful generation is allowed to run for at least h > 0. The final, successful generation can complete before h. If Gamma_j is the start time of cohort j on a path that reaches it, then

$$
\Gamma_j\ge jh.
\tag{O1}
$$
Let T_pi be the total completion time, K_pi the successful generation, and A_pi = (b^{K_pi+1}-1)/(b-1) the number of launched copies. An atom of X at infinity is allowed unless explicitly excluded below.

The sharp asymptotic lower bounds use only (O1) and independence of the potential cohort arrays, so they remain valid for a larger controller class that receives extra within-cohort progress information, provided that fresh arrays keep their stated distribution and cohort j cannot be launched before jh. The exact finite-horizon optimizer in Section O3 uses the stated completion-only observation class.

The same lower-bound mechanism applies when a restart has an unavoidable latency h and rapid succession of restarts can attain start times jh. That is a separate physical interpretation. The construction stated below is directly admissible for minimum running times, without requiring zero-duration attempts.

### Why an average clock constraint alone is insufficient

The original model has no population cap and no per-branch cost. Requiring only that iid reset intervals have a fixed mean does not repair this degeneracy.

**Theorem O1 (exact fixed-mean degeneracy).** Suppose X < infinity almost surely, and put a = ess inf X < infinity. For every mu > 0 and b >= 2,

$$
\inf_{\substack{R>0\ {\rm a.s.}\\ \mathbb ER=\mu}}
\mathbb E T_b^R=a,
\tag{O2}
$$
where one iid deadline law R is used independently in every generation. No moment assumption on X is needed. The infimum can be approached by bounded two-point deadline laws, each of which is strictly positive and nonexplosive. If a=0 and X>0 almost surely, the infimum is not attained.

*Proof.* Every completed copy has age at least a, so total elapsed time is at least a. For epsilon in (0,1), let

$$
d_\epsilon=\mu\epsilon^2,\qquad
L_\epsilon=\frac{\mu-(1-\epsilon)d_\epsilon}{\epsilon},
$$
and take R=d_epsilon with probability 1-epsilon and R=L_epsilon with probability epsilon. For small epsilon, both support points are positive, L_epsilon >= d_epsilon, and the mean is exactly mu. In particular there can be only finitely many resets in a bounded time interval.

Set

$$
P_j=\Pr(K\ge j),\quad
q_j=\mathbb E S(R)^{b^j},\quad
D_j=\mathbb E\min(M_j,R).
$$
Independence and Tonelli give the standard cycle identity

$$
P_j=\prod_{i< j}q_i,\qquad
\mathbb ET=\sum_{j\ge0}P_jD_j.
\tag{O3}
$$
This identity is background, not a new claim. Here

$$
D_j\le d_\epsilon+
\epsilon\int_0^{L_\epsilon}S(t)^{b^j}\,dt,
\qquad
q_j\le1-\epsilon G(L_\epsilon).
$$
Consequently the total contribution of the first summand is bounded by
d_epsilon/[epsilon G(L_epsilon)], which tends to zero.

Fix r>a with Q=S(r)<1, and take epsilon small enough that L_epsilon>=r. For j>=J,

$$
q_j\le1-\epsilon(1-Q^{b^J}),\qquad
\epsilon\sum_{j\ge J}P_j\le\frac1{1-Q^{b^J}},
$$
and

$$
\int_0^{L_\epsilon}S(t)^{b^j}\,dt
\le r+L_\epsilon Q^{b^j}.
$$
The resulting tail contribution is at most

$$
\frac{r}{1-Q^{b^J}}
+\epsilon L_\epsilon\sum_{j\ge J}Q^{b^j}.
\tag{O4}
$$
For each of the finitely many j< J, properness implies S(t)^{b^j}->0 as t->infinity. Thus Cesaro averaging and epsilon L_epsilon->mu show

$$
\epsilon\int_0^{L_\epsilon}S(t)^{b^j}\,dt\longrightarrow0.
$$
For every epsilon the expected completion time is finite, since q_j is bounded above by a constant below one and all deadlines are bounded by L_epsilon. Taking limsup in (O3), then J->infinity in (O4), gives limsup E T <= r. Finally let r decrease to a.

When a=0 and X>0 almost surely, every finite successful generation has positive age. Positive iid deadlines prevent finite-time accumulation, and a nonfinishing process has infinite completion time. Therefore T cannot be identically zero under an admissible fixed law. This proves nonattainment. QED.

**Scope warning.** Properness is material. The proof uses Cesaro convergence of S(t) to zero. It does not claim (O2) for a baseline with a positive atom at infinity. By contrast, all unconstrained-generation minimum-dwell results below permit that atom.

This theorem rules out an interpretation of a mean reset interval as a complete resource budget in the exponentially growing population model. The physically constrained results below optimize a nondegenerate problem.

## O2. Universal finite-time reliability bounds

Assume G(0)=0 and define cumulative hazard

$$
H(t)=-\log S(t).
$$
For t where 0< G(t)<1, let

$$
U_h(t)=\sup_{\pi\in\Pi_h}\Pr(T_\pi\le t),\qquad
J_h(t)=\lfloor t/h\rfloor.
$$
For the following bounds, permit all policies satisfying (O1), even if they receive additional progress observations.

**Theorem O2 (cohort envelope).**

$$
\max_{0\le j\le J_h(t)}
b^j H(t-jh)
\ \le\
-\log(1-U_h(t))
\ \le\
\sum_{0\le j\le J_h(t)}
b^j H(t-jh).
\tag{O5}
$$
A term with t-jh=0 is zero. Formula (O5) is also valid with extended nonnegative values.

*Proof of the upper bound.* Pre-generate the independent potential cohort minima M_j. A completion by t in generation j requires

$$
j\le J_h(t),\qquad M_j\le t-\Gamma_j\le t-jh.
$$
Hence the event that M_j>t-jh for every j<=J_h(t) prevents completion by t under every admissible policy. Its probability is

$$
\prod_{j=0}^{J_h(t)}S(t-jh)^{b^j}
=\exp\!\left[-\sum_{j=0}^{J_h(t)}b^jH(t-jh)\right].
$$
This proves the right-hand inequality without conditioning on a data-dependent reset count.

*Proof of the lower bound.* For any j<=J_h(t), use deadline h for the first j generations and then run generation j without another reset before t. Earlier completions count as success. The exact failure probability at t for this deterministic policy is

$$
S(h)^{1+b+\cdots+b^{j-1}}S(t-jh)^{b^j}
\le S(t-jh)^{b^j}.
$$
Maximize over j. QED.

The lower and upper hazard envelopes differ by a factor of at most J_h(t)+1. This will be negligible on the logarithmic scale of the optimization problem. They do not assert an exact finite-horizon optimum without additional assumptions.

## O3. Exact horizon optimization under convex cumulative hazard

The next result characterizes the entire deadline schedule, not just a favorable iid timer.

**Theorem O3 (exact two-phase horizon optimizer).** Assume G(0)=0. If H is finite and convex on [0,t], then in the completion-only observation class,

$$
U_h(t)=1-\exp[-V_h(t)],
\tag{O6}
$$
where

$$
V_h(t)=
\max_{0\le k\le\lfloor t/h\rfloor}
\left\{
\frac{b^k-1}{b-1}H(h)
+b^kH(t-kh)
\right\}.
\tag{O7}
$$
For k=0 the first term is zero, so H(h) need not be evaluated when h>t. An optimizing policy runs generations 0,...,k-1 for h each, and then devotes the remaining horizon t-kh to generation k. It is permitted that t-kh< h.

If H is strictly convex, every deterministic optimal all-failure schedule has this form, apart from deleting a zero-length terminal segment. Randomization can only mix maximizing schedules and cannot improve (O6).

*Proof.* Condition on the policy's independent random seed. On the trajectory with no completion up to t, the observation history contains only the absence of completion, so the seed determines the reset schedule. Suppose that trajectory has K resets, full-generation durations r_0,...,r_{K-1}>=h, and terminal duration r_K>=0, with total t. There are finitely many segments by the dwell restriction. Independence of fresh cohorts gives conditional failure probability

$$
\exp\!\left[-\sum_{j=0}^{K}b^jH(r_j)\right].
\tag{O8}
$$
For fixed K, put u_j=r_j-h for j< K and u_K=r_K. The feasible set is the compact simplex

$$
u_j\ge0,\qquad \sum_{j=0}^{K}u_j=t-Kh.
$$
The exponent in (O8) is a convex function on this simplex. Its maximum is attained at a vertex. Under strict convexity, a nonvertex cannot be a maximizer, since it is a proper convex combination of distinct vertices.

If all excess time is assigned to the terminal coordinate K, we obtain exactly the k=K schedule in (O7), including terminal durations smaller than h.

If it is assigned to a coordinate i< K, the terminal duration is zero. A reset at the horizon gives no chance to complete because G(0)=0, so remove that zero terminal segment. There remain K full or terminal intervals, at levels 0,...,K-1, one of length t-(K-1)h and all others of length h. Moving the long interval from index i to K-1 changes the exponent by

$$
(b^{K-1}-b^i)
\bigl[H(t-(K-1)h)-H(h)\bigr]\ge0.
$$
The reordered schedule is the k=K-1 schedule in (O7). This argument also covers the zero-excess case. For strict convexity and positive excess, monotonicity is strict for positive time and the exchange is strict unless the long interval was already last.

Thus every conditional-on-seed schedule has exponent at most (O7). Averaging its failure probability cannot beat exp[-V_h(t)]. A deterministic maximizing k attains that bound. QED.

**Brownian example.** For Brownian motion of diffusivity D initially at distance L from an absorbing point,

$$
G(t)=\operatorname{erfc}\sqrt{c/t},\qquad c=L^2/(4D).
$$
Its density is
f(t)=sqrt(c/pi) t^{-3/2} exp(-c/t).
Since f'(t)=f(t)[c/t^2-3/(2t)]>0 when 0< t<2c/3, its cumulative hazard satisfies

$$
H''(t)=\frac{f'(t)}{S(t)}+\frac{f(t)^2}{S(t)^2}>0
$$
throughout that interval. Therefore (O6)-(O7) give the exact global horizon optimizer for every h>0 and every 0< t<2c/3. The later asymptotic optimization takes place inside this interval.

The convexity hypothesis is explicit. A short-time logarithmic asymptotic alone does not imply convexity for an arbitrary distribution, and Theorems O4–O6 below do not require it.

## O4. A complete logarithmic reliability frontier

Assume only the short-time condition

$$
-\log G(t)\sim c\,t^{-\beta}\qquad(t\downarrow0),
\qquad c>0,\quad\beta>0.
\tag{O9}
$$
This is weaker than G(t)~A t^nu exp(-c/t^beta), and permits atoms away from zero and at infinity. Define

$$
\ell=\log b,\quad
s_h=(ch/\ell)^{1/(\beta+1)},\quad
n_h=s_h/h,
\tag{O10}
$$
and the constants

$$
a_\beta=\beta^{1/(\beta+1)},\quad
v_\beta=\beta^{-\beta/(\beta+1)},\quad
C_\beta=a_\beta+v_\beta
=(\beta+1)\beta^{-\beta/(\beta+1)}.
\tag{O11}
$$
Notice a_beta=beta v_beta and c/s_h^beta=ell n_h.

**Theorem O4 (optimal reliability exponent).** For every fixed u>0,

$$
\lim_{h\downarrow0}
\frac{\log[-\log(1-U_h(u s_h))]}{\ell n_h}
=F_\beta(u),
\tag{O12}
$$
where

$$
F_\beta(u)=
\begin{cases}
-u^{-\beta},&0< u\le a_\beta,\\
u-C_\beta,&u\ge a_\beta.
\end{cases}
\tag{O13}
$$
In particular, below u=C_beta the largest achievable completion probability tends to zero, while above u=C_beta it tends to one. The theorem does not specify the critical-window value at exactly u=C_beta.

*Proof.* Because G(t)->0, H(t)~G(t), so -log H(t)~c t^-beta. Let

$$
B_h(u)=\max_{0\le j\le\lfloor un_h\rfloor}
b^jH(s_hu-jh).
$$
Theorem O2 yields

$$
B_h(u)\le-\log(1-U_h(us_h))
\le(\lfloor un_h\rfloor+1)B_h(u).
\tag{O14}
$$
The extra logarithm of the factor in (O14), divided by ell n_h, tends to zero.

For any fixed epsilon>0 and all sufficiently small h, simultaneously for 0< r<=u s_h,

$$
-(1+\epsilon)c r^{-\beta}
\le\log H(r)
\le-(1-\epsilon)c r^{-\beta}.
$$
Thus the rescaled logarithm of the jth term is sandwiched by

$$
v-(1+\epsilon)(u-v)^{-\beta}
\quad\hbox{and}\quad
v-(1-\epsilon)(u-v)^{-\beta},
\qquad v=j/n_h.
\tag{O15}
$$
The functions tend uniformly to minus infinity as v approaches u. On a compact subset bounded away from u, the lattice mesh 1/n_h tends to zero, so maxima converge to the corresponding continuous maxima. Sending epsilon to zero gives

$$
\frac{\log B_h(u)}{\ell n_h}
\longrightarrow
\max_{0\le v< u}\{v-(u-v)^{-\beta}\}.
\tag{O16}
$$
Differentiate the function in braces. Its derivative is
1-beta(u-v)^(-beta-1), and its second derivative is strictly negative. If u<=a_beta, the maximum is at v=0. Otherwise it is at v=u-a_beta. The two values are exactly (O13). QED.

A consequence of (O12) is a two-sided exponential description of rare early completion and a double-exponential description of the failure probability achievable beyond the threshold. More precisely, the common quantity -log(1-U_h(us_h)) is exp[ell n_h F_beta(u)+o(n_h)]. This statement includes both sides of the threshold and avoids switching approximations for probabilities near zero and one.

The original exponential-deadline model has no hard minimum h: exponential clocks can be shorter than their mean. Its high-rate formulas are a different admissible family. A fair same-constraint benchmark is the fixed periodic deadline h, whose usual balance under (O9) is at generation order h^-beta and elapsed-time order h^(1-beta). The policy optimized here has elapsed time of order h^(1/(beta+1)); it changes the control regime, not just a correction term.

## O5. Sharp expected-time and quantile optimization

Let

$$
V_h=\inf_{\pi\in\Pi_h}\mathbb ET_\pi,
$$
and, for p in (0,1), let q_p(pi)=inf{t:Pr(T_pi<=t)>=p}.

**Theorem O5 (sharp all-policy optimum).** Under (O9),

$$
\frac{V_h}{s_h}\longrightarrow C_\beta,\qquad
\frac{\inf_{\pi\in\Pi_h}q_p(\pi)}{s_h}
\longrightarrow C_\beta
\quad\hbox{for every fixed }p\in(0,1).
\tag{O17}
$$
There is one explicit family of deterministic policies whose completion time divided by s_h converges to C_beta in probability and in L1. These policies have finite mean even when Pr(X=infinity)>0.

*Lower bound.* For every u< C_beta, Theorem O4 gives U_h(us_h)->0. Consequently, uniformly over all policies,

$$
\mathbb ET_\pi\ge
us_h\,\Pr(T_\pi>us_h)
\ge us_h(1-U_h(us_h)).
$$
Take liminf and then u increase to C_beta. The same uniform probability bound proves the lower bound for every fixed quantile.

*Constructive upper bound.* Set k_h=floor(v_beta n_h), so k_h->infinity. Let Q_G(y)=inf{t>=0:G(t)>=y}, and define

$$
y_h=\exp[-\ell k_h+\sqrt{k_h}],\qquad
r_h=Q_G(y_h).
\tag{O18}
$$
For small enough h, y_h is in (0,G(t_0)) for any fixed small t_0>0. Right continuity ensures G(r_h)>=y_h. The inverse form of (O9), obtained by bracketing its defining quantile between (1+-epsilon)(c/|\log y_h|)^(1/beta), gives

$$
r_h\sim(c/(\ell k_h))^{1/\beta}
\sim a_\beta s_h.
\tag{O19}
$$
In particular r_h>=h eventually. Use deadline h in every generation below k_h and deadline r_h thereafter. A possible early completion only reduces time. From generation k_h onward, each generation fails with probability at most

$$
q_h=S(r_h)^{b^{k_h}}
\le \exp[-b^{k_h}G(r_h)]
\le \exp[-\exp(\sqrt{k_h})],
\tag{O20}
$$
and later failure probabilities are no larger. Hence the expected remaining elapsed time after reaching generation k_h is at most r_h/(1-q_h). Thus

$$
\mathbb ET_\pi
\le k_hh+\frac{r_h}{1-q_h}
=C_\beta s_h(1+o(1)).
\tag{O21}
$$
This proves finite expectation without ever permitting a permanent final run. It also gives the mean upper bound. Since the probability of surviving the first r_h finishing window is at most q_h, the constructed completion time exceeds k_hh+r_h only with probability tending to zero. The universal earlier-completion bound then gives convergence in probability to C_beta; the matching first moments give convergence in L1 as in the next proof. Every fixed quantile follows. QED.

For the original sharper assumption G(t)~A t^nu exp(-c/t^beta), an alternative explicit finishing deadline is
r_h=a_beta s_h(1+delta_h), with
delta_h=(log n_h)^2/n_h, for sufficiently large n_h. Its positive exponent correction dominates the polynomial prefactor and rounding. Formula (O18) is more general and avoids choosing a rate for the o(1) in (O9).

**Brownian specialization.** For beta=1 and c=L^2/(4D),

$$
V_h\sim 2\sqrt{ch/\log b}
=L\sqrt{\frac{h}{D\log b}}.
\tag{O22}
$$
An optimal policy uses about sqrt[c/(h log b)] minimum-duration generations and then a finishing window of length about sqrt[ch/log b]. Half the optimal elapsed time is spent creating the large final cohort, and half is the age of its successful member. This is a genuine scheduling statement for this constrained model, not a claim that a fixed iid deterministic restart timer is optimal.

## O6. Rigidity of every asymptotically mean-optimal policy

The rate and constant do not exhaust the result. The successful generation and the division of elapsed time are forced.

**Theorem O6 (optimizer rigidity).** Let pi_h be any admissible family with

$$
\mathbb E T_{\pi_h}/s_h\longrightarrow C_\beta.
\tag{O23}
$$
Put K_h=K_pi_h, Gamma_h=Gamma_{K_h}, and Y_h=M_{K_h}, the age at which the final cohort completes. Then

$$
\left(
\frac{T_{\pi_h}}{s_h},
\frac{K_h}{n_h},
\frac{\Gamma_h}{s_h},
\frac{Y_h}{s_h},
\frac{\log_b A_{\pi_h}}{n_h}
\right)
\longrightarrow
(C_\beta,v_\beta,v_\beta,a_\beta,v_\beta)
\tag{O24}
$$
both in probability and coordinatewise in L1. In particular,

$$
\frac{\mathbb E(\Gamma_h-hK_h)}{s_h}\longrightarrow0.
\tag{O25}
$$
Thus every asymptotically optimal control has negligible cumulative excess dwell before its successful cohort, on the optimal time scale. Its proliferation and final-search time fractions tend to 1/(beta+1) and beta/(beta+1).

*Proof: elapsed time.* Write Z_h=T_pi_h/s_h. Uniformly over policies, Pr(Z_h< C_beta-epsilon)->0. Since E Z_h->C_beta,

$$
\mathbb E|Z_h-C_\beta|
=\mathbb EZ_h-C_\beta+
2\mathbb E(C_\beta-Z_h)_+
\longrightarrow0,
$$
where the last nonnegative expectation is bounded by
epsilon+C_beta Pr(Z_h< C_beta-epsilon), then epsilon is sent to zero. Therefore Z_h converges in L1 and its family is uniformly integrable.

*Proof: generation number.* At u=C_beta, the function

$$
f_u(v)=v-(u-v)^{-\beta}
$$
has a unique maximum zero at v=v_beta. For any delta>0, its maximum restricted to |v-v_beta|>=delta is strictly negative. This is a compactness statement because f_u(v)->-infinity as v increases to u. For sufficiently small epsilon>0 it remains strictly negative at u=C_beta+epsilon on the similarly restricted interval.

On the event T_pi_h<=(C_beta+epsilon)s_h with |K_h/n_h-v_beta|>=delta, one of the potential cohorts in that restricted set must complete by the horizon. A union bound gives probability at most

$$
\sum_{\substack{j\le(C_\beta+\epsilon)n_h\\
|j/n_h-v_\beta|\ge\delta}}
b^jG(s_h(C_\beta+\epsilon)-jh).
\tag{O26}
$$
The uniform bounds used in (O15) make (O26) at most a polynomial factor times exp(-kappa n_h), for some kappa>0. The complementary event with later T has vanishing probability because Z_h->C_beta. Hence K_h/n_h->v_beta in probability. Moreover K_h/n_h<=Z_h by (O1), so uniform integrability gives L1 convergence.

*Proof: successful age.* Since Gamma_h>=hK_h,

$$
0\le Y_h/s_h\le Z_h-K_h/n_h,
$$
giving the needed upper bound a_beta+o_P(1). For any fixed delta in (0,a_beta), choose eta>0 so small that

$$
v_\beta+\eta<(a_\beta-\delta)^{-\beta}.
$$
The event Y_h<=(a_beta-delta)s_h and K_h<=(v_beta+eta)n_h is contained in

$$
\bigcup_{j\le(v_\beta+\eta)n_h}
\{M_j\le(a_\beta-\delta)s_h\}.
$$
Its probability is bounded by a constant multiple of

$$
b^{\lfloor(v_\beta+\eta)n_h\rfloor}
G((a_\beta-\delta)s_h),
$$
which tends to zero exponentially by (O9). The complementary count event is negligible by the preceding step. Thus Y_h/s_h->a_beta in probability. Since Y_h/s_h<=Z_h, this is also L1 convergence.

Finally Gamma_h=T_pi_h-Y_h, so its normalized limit is C_beta-a_beta=v_beta in L1. Subtract the already controlled nonnegative hK_h to obtain (O25). The quantity log_b A_pi_h differs from K_h by a bounded deterministic amount, which proves the resource-log claim. QED.

Equation (O24) concerns the logarithm of the number of copies. It does not assert convergence of E A or other exponential moments; rare late generations can dominate those quantities, as in the resource-moment analysis in Part E.

## O7. Joint deadline and launch-budget frontier

A hard generation cap gives a nontrivial latency-parallelism tradeoff rather than only an unconstrained optimum.

For an integer J>=0, let Pi_{h,J} contain the minimum-dwell policies with at most J resets. After reaching generation J, the process may continue running, but it may not launch another cohort. The corresponding maximum total number of launched copies is (b^{J+1}-1)/(b-1). Write U_{h,J}(t) for optimal completion probability by t.

Theorem O2 remains valid with both maximum and sum restricted to j<=min(J,floor(t/h)). Theorem O3 remains valid with the same restriction on k. No change to either proof is needed.

**Theorem O7 (budget-dependent reliability and time frontier).** Suppose J_h/n_h->eta in (0,infinity). Then for every u>0,

$$
\frac{\log[-\log(1-U_{h,J_h}(u s_h))]}{\ell n_h}
\longrightarrow
F_{\beta,\eta}(u)
=
\max_{0\le v\le\eta,\ v< u}
\{v-(u-v)^{-\beta}\}.
\tag{O27}
$$
The explicit form is

$$
F_{\beta,\eta}(u)=
\begin{cases}
-u^{-\beta},&u\le a_\beta,\\
u-C_\beta,&a_\beta\le u\le a_\beta+\eta,\\
\eta-(u-\eta)^{-\beta},&u\ge a_\beta+\eta.
\end{cases}
\tag{O28}
$$
For every fixed p in (0,1),

$$
\frac{\inf_{\pi\in\Pi_{h,J_h}}q_p(\pi)}{s_h}
\longrightarrow D_\beta(\eta)
=
\begin{cases}
\eta+\eta^{-1/\beta},&0<\eta\le v_\beta,\\
C_\beta,&\eta\ge v_\beta.
\end{cases}
\tag{O29}
$$
The quantile statement permits a defective baseline.

If, in addition, there exists an integer N_0>=1 for which

$$
\int_0^\infty S(t)^{N_0}\,dt<\infty,
\tag{O30}
$$
then the same limit D_beta(eta) holds for the infimum of E T/s_h in this capped class.

*Proof.* Restrict the envelope in (O14) to the allowed generations and repeat the lattice maximum argument. The maximizing v in (O27) is min{eta,(u-a_beta)_+}, which gives (O28). Its zero is exactly (O29). The lower quantile and mean bounds follow as before.

For a matching quantile, choose k_h/n_h->min{eta,v_beta}, respecting k_h<=J_h. Run h for its first k_h generations and then do not reset. The minimum of b^{k_h} fresh attempts concentrates at

$$
\left(\frac{c}{k_h\ell}\right)^{1/\beta}.
\tag{O31}
$$
Here, only within this extreme-value estimate, M_N denotes the minimum of N fresh copies, rather than the minimum in generation N. This follows from the elementary bounds
Pr(M_N<=r)<=NG(r) and
Pr(M_N>r)<=(1-G(r))^N<=exp[-NG(r)].
Applied at r=(1+-epsilon)(c/log N)^(1/beta), they tend to zero on their respective sides. Early completions can only help. Hence the constructed total time attains the threshold in (O29) for each fixed quantile.

For the expectation, (O30) makes the same extreme-value convergence valid in first moment. Indeed, set a_N=(c/log N)^(1/beta), and fix t_0>0. For large N,

$$
\begin{aligned}
\mathbb EM_N
&\le(1+\epsilon)a_N
+t_0 S((1+\epsilon)a_N)^N
+\int_{t_0}^\infty S(t)^N\,dt\\
&\le(1+\epsilon)a_N
+t_0\exp[-NG((1+\epsilon)a_N)]\\
&\qquad
+S(t_0)^{N-N_0}\int_{t_0}^\infty S(t)^{N_0}\,dt .
\end{aligned}
$$
The last two terms are o(a_N); the first concentration bound supplies the lower bound. Thus E M_N~a_N, and the deterministic construction has expectation at most k_h h+E M_{b^{k_h}}, with the desired asymptotic. QED.

**Why (O30) cannot be omitted for capped means.** If Pr(X=infinity)>0, there is positive probability that every one of the finitely many potentially launched copies is infinite. Thus every capped policy has infinite mean even though its fixed quantiles satisfy (O29). This is why Theorem O5 used indefinitely many bounded finishing windows, and why the mean and quantile claims are separated here.

In the Brownian case, (O30) holds for every integer N_0>2 because S(t) has order t^-1/2. The finite parallelism frontier is D_1(eta)=eta+1/eta up to eta=1, after which the minimum stays at 2.

## O8. Nonstationary control is strictly better than every iid timer family

The two-phase control above is not an iid clock, and this distinction is necessary.

**Theorem O8 (strict iid asymptotic gap).** Under (O9), let

$$
V_h^{\rm iid}
=\inf\{\mathbb ET_b^R:
R\ge h\ {\rm a.s.},\
R\hbox{ is used iid and independently of all cohorts}\}.
$$
The clock law may depend arbitrarily on h; no mean constraint is imposed. Then

$$
\liminf_{h\downarrow0}\frac{V_h^{\rm iid}}{s_h}>C_\beta.
\tag{O32}
$$
This is a strict qualitative gap. The theorem does not identify its magnitude or an optimal iid law.

*Proof.* The universal lower bound gives liminf >= C_beta. If equality held, choose a sequence h tending to zero and iid deadline laws R_h whose normalized expected completion times tend to C_beta. All conclusions of Theorem O6 would hold along this sequence.

Let p_h=Pr(R_h>=(a_beta/2)s_h), and set
N_h^-=floor((v_beta/2)n_h). With probability tending to one the successful generation K_h exceeds N_h^-. Therefore every deadline among the first N_h^- generations is actually used in a failed generation. If any one of these deadlines is at least (a_beta/2)s_h, it contributes at least (a_beta/2)s_h-h to the cumulative excess dwell Gamma_h-hK_h. Equation (O25) implies that this event has probability tending to zero. More explicitly,

$$
\Pr\!\left(\max_{j< N_h^-}R_{h,j}\ge(a_\beta/2)s_h\right)
\le
\Pr(K_h< N_h^-)
+\Pr\!\left(\Gamma_h-hK_h\ge(a_\beta/2)s_h-h\right)
\longrightarrow0.
$$
The left side is 1-(1-p_h)^{N_h^-}, so n_h p_h->0.

On the other hand, Theorem O6 gives Y_h/s_h->a_beta and K_h/n_h->v_beta. Since R_{h,K_h}>=Y_h, with probability tending to one there must be a deadline of length at least (a_beta/2)s_h among the first ceil(2v_beta n_h)+1 draws. Its probability is at most (ceil(2v_beta n_h)+1)p_h, which tends to zero. This contradiction proves (O32). QED.

A particularly simple same-constraint benchmark is the deterministic iid timer R=h. Its failure product is exact:

$$
\Pr(K\ge k)=S(h)^{(b^k-1)/(b-1)}.
\tag{O33}
$$
Let q_h=H(h) and a_h=log_b(1/q_h). The two tails of K-a_h are bounded uniformly by a geometric left tail and a double-exponential right tail: for integer x>=1, the union bound below a_h-x gives probability at most a constant times b^-x; the exact survival formula above a_h+x is at most exp(-c_b b^x). Thus E K=a_h+O(1). Since hK<=T<=h(K+1), condition (O9) yields

$$
\mathbb ET_b^{\,h}\sim\frac{c}{\log b}\,h^{1-\beta}.
\tag{O34}
$$
The optimized nonstationary mean in (O17) is smaller by a factor diverging as a constant times h^{-beta^2/(beta+1)}. For beta=1, a fixed minimum-length timer has a nonzero limiting mean, whereas the optimal nonstationary mean tends to zero as the square root of h.

# Part H. Heavy reset clocks

## H1. Model, hypotheses and scales

Fix an integer `b >= 2`. In generation `j >= 0`, launch `b^j` fresh independent tasks with completion CDF `G`, and let `M_j` be their minimum. Let `E_j` be iid, finite, strictly positive reset-clock variables, independent of all task copies. The actual deadline is `E_j / lambda`. Set

$$
Y_{j,\lambda}=\lambda M_j,\qquad
K_\lambda=\min\{j\ge0:Y_{j,\lambda}\le E_j\},\qquad
\lambda T_\lambda=\sum_{j< K_\lambda}E_j+Y_{K_\lambda,\lambda}.
\tag{H1}
$$
The only baseline small-time hypothesis needed below is

$$
\log G(t)\sim-c t^{-\beta},\qquad t\downarrow0,
\qquad c,\beta>0.
\tag{H2}
$$
Thus the previously studied `G(t) ~ A_0 t^nu exp(-c/t^beta)` is included, without requiring its prefactor. Write `A = c / log b`. Assume that the clock tail

$$
\overline F(x)=\Pr(E_0>x)
$$
is regularly varying at infinity with index `-rho`, for some `rho > 0`. Choose deterministic positive scales `q_lambda,n_lambda` satisfying

$$
q_\lambda=\lambda(A/n_\lambda)^{1/\beta},\qquad
n_\lambda\overline F(q_\lambda)\longrightarrow1.
\tag{H3}
$$
Such scales exist and are asymptotically unique: take an asymptotic inverse of the increasing regularly varying function `x^beta / overline F(x)` at `A lambda^beta`, then define `n_lambda=A lambda^beta/q_lambda^beta`. Both scales tend to infinity and `q_lambda/lambda -> 0`.

For the explicit power tail `overline F(x) ~ D x^{-rho}`, `D > 0`, these scales are

$$
q_\lambda=(DA)^{1/(\beta+\rho)}\lambda^{\beta/(\beta+\rho)},\qquad
n_\lambda=A^{\rho/(\beta+\rho)}D^{-\beta/(\beta+\rho)}
\lambda^{\beta\rho/(\beta+\rho)}.
\tag{H4}
$$
Throughout put

$$
\kappa=1+\rho/\beta,\qquad h(t)=t^{-1/\beta}\quad(t>0).
\tag{H5}
$$
Let `W` have the Weibull survival function

$$
\Pr(W>x)=\exp(-x^\kappa/\kappa),\qquad x\ge0.
\tag{H6}
$$
This is a macroscopic generation window: no centering is needed, and the standard deviation is of the same order as the mean. It is distinct from the narrow, centered reverse-Gumbel window under exponential clocks.

## H2. Generation count and completion mark: all positive clock-tail indices

**Theorem H1.** Under (H1)--(H3),

$$
\left(\frac{K_\lambda}{n_\lambda},
\frac{Y_{K_\lambda,\lambda}}{q_\lambda},
\frac{E_{K_\lambda}}{Y_{K_\lambda,\lambda}}\right)
\ \Rightarrow\ (W,h(W),P_\rho),
\tag{H7}
$$
where `P_rho` is independent of `W` and has survival
`Pr(P_rho > r)=r^{-rho}` for `r >= 1`.
Every fixed positive moment of `K_lambda/n_lambda` converges to the corresponding moment of `W`:

$$
\mathbb E W^r=\kappa^{r/\kappa}\Gamma(1+r/\kappa),\qquad r>0.
\tag{H8}
$$
The ratio in (H7) is well-defined because (H2) gives no baseline atom at zero and the successful mark is finite.

### Proof of H1

For `j/n_lambda -> t > 0` and fixed `x > 0`, (H2)--(H3) imply

$$
\frac1{n_\lambda}\log\{b^jG(q_\lambda x/\lambda)\}
\longrightarrow (\log b)(t-x^{-\beta}).
\tag{H9}
$$
Consequently `Y_{j,lambda}/q_lambda -> h(t)` in probability. The lower deviation is exponentially small in `n_lambda`, by
`Pr(Y_j <= q x) <= b^j G(q x/lambda)`, and the upper deviation is doubly exponentially small, by
`Pr(Y_j > q x) <= exp(-b^j G(q x/lambda))`.
These estimates hold uniformly for `j/n_lambda` in any compact subinterval of `(0,infinity)` and for a fixed relative error around `h(j/n_lambda)`; this follows directly from the uniform form of (H2) when its argument ranges between two fixed positive multiples of `q_lambda/lambda`.

Let `p_{j,lambda}=Pr(Y_{j,lambda} <= E_j)`. Sandwich the mark between
`q_lambda(h(t)-eta)` and `q_lambda(h(t)+eta)`, using the preceding exponentially small error for the lower deviation, and use regular variation of the clock tail. Since `n_lambda overline F(q_lambda) -> 1`,

$$
n_\lambda p_{\lfloor n_\lambda t\rfloor,\lambda}
\longrightarrow h(t)^{-\rho}=t^{\rho/\beta},
\tag{H10}
$$
uniformly on compact positive `t` intervals. The distinction between `Pr(E>x)` and `Pr(E>=x)` does not affect the limit, because regularly varying tails have asymptotically negligible relative jumps.

Independence of generations gives

$$
\Pr(K_\lambda\ge k)=\prod_{j< k}(1-p_{j,\lambda}).
\tag{H11}
$$
The probabilities `p_{j,lambda}` are nondecreasing in `j`. Thus the initial block `j <= epsilon n_lambda` contributes at most
`epsilon n_lambda p_{ceil(epsilon n_lambda),lambda}`, whose limsup is at most `epsilon^kappa`; on positive compact intervals use (H10) and Riemann sums. For fixed `x > 0`,

$$
\sum_{j< n_\lambda x}p_{j,\lambda}\longrightarrow
\int_0^x t^{\rho/\beta}\,dt=x^\kappa/\kappa,
\qquad
\max_{j\le n_\lambda x}p_{j,\lambda}\longrightarrow0.
\tag{H12}
$$
Taking logarithms in (H11) proves (H6). In addition (H10) at `t=1` gives `p_{ceil n_lambda,lambda} >= c_0/n_lambda` for all sufficiently large `lambda`. For `x >= 2`, monotonicity and (H11) yield

$$
\Pr(K_\lambda/n_\lambda>x)\le C_0e^{-c_0x/2}.
\tag{H13}
$$
This bound proves uniform integrability of every positive power, giving (H8).

For completeness, the mark and ratio limits can be obtained by the point-process construction used in Section H4, which applies for every `rho > 0` on regions bounded away from clock mark zero. The upper-boundary region has locally finite intensity even near generation time zero, because its time intensity is `t^{rho/beta}`. The first success time is therefore well-defined and strictly positive. The uniform minimum concentration from (H9) gives the successful task mark `h(W)`.

For a reset-clock point above the success boundary, transform its mark from `y` to `r=y/h(t)`. Its intensity factors as

$$
t^{\rho/\beta}\,dt\;\rho r^{-\rho-1}\,dr,
\qquad r>1.
\tag{H14}
$$
Thus the first success time and its ratio mark are independent, and the ratio has the stated Pareto law. This proves (H7). The same construction shows that the ratio mark is independent of the limiting failed-clock point process as well. QED.

## H3. Finite-mean clocks and a sharp acceleration/slowdown boundary

**Theorem H2.** If `rho > 1`, let `mu=E E_0`, which is finite and positive. Then

$$
\left(\frac{K_\lambda}{n_\lambda},
\frac{\lambda T_\lambda}{\mu n_\lambda},
\frac{Y_{K_\lambda,\lambda}}{q_\lambda}\right)
\Rightarrow (W,W,h(W)).
\tag{H15}
$$
For every `0 < p < rho`, the `p`-th moment of the elapsed-time coordinate converges. In particular,

$$
\mathbb E T_\lambda\sim
\frac{\mu n_\lambda}{\lambda}
\kappa^{1/\kappa}\Gamma(1+1/\kappa).
\tag{H16}
$$
**Proof.** Write `S_k=sum_{j< k}(E_j-mu)`. The strong law implies, for each fixed `L`,

$$
\max_{k\le Ln_\lambda}|S_k|/n_\lambda\to0
\quad\hbox{in probability}.
\tag{H17}
$$
Also `max_{j<=Ln_lambda}E_j/n_lambda -> 0` in probability, since a nonnegative finite-mean variable satisfies `x Pr(E>x)->0`. On `{K_lambda<=Ln_lambda}`, the difference between `lambda T_lambda` and `mu K_lambda` is bounded by the two maxima in (H17) and this clock maximum. Let `L -> infinity` using tightness from H1. This proves (H15) without ever treating the stopping generation as independent of the clocks.

For moment convergence choose any `r` with `max(1,p)< r< rho`. The event `{K_lambda>=j}` depends only on generations strictly before `j`, so it is independent of `E_j`. Positivity, Minkowski's inequality, and (H13) imply

$$
\begin{aligned}
\|\lambda T_\lambda\|_r
&\le\left\|\sum_{j\ge0} E_j\mathbf1_{\{K_\lambda\ge j\}}\right\|_r\\
&\le \|E_0\|_r\sum_{j\ge0}\Pr(K_\lambda\ge j)^{1/r}
\le C_r n_\lambda.
\end{aligned}
\tag{H18}
$$
Apply Minkowski first to finite sums and then monotone convergence. This supplies uniform integrability for the desired `p`-th power. Formula (H16) follows from (H8). QED.

### Explicit phase diagram for a power-tail clock

Suppose `overline F(x)~D x^{-rho}` and `rho>1`. The typical and mean elapsed-time scale is

$$
\frac{\mu n_\lambda}{\lambda}
=\mu A^{\rho/(\beta+\rho)}D^{-\beta/(\beta+\rho)}
\lambda^{\{\rho(\beta-1)-\beta\}/(\beta+\rho)}.
\tag{H19}
$$
If `beta <= 1`, the scale tends to zero for every finite `rho>1`. If `beta>1`, put

$$
\rho_c=\frac{\beta}{\beta-1}>1.
\tag{H20}
$$
Then, as `lambda -> infinity`:

| Clock tail index | Elapsed-time behavior |
|---|---|
| `1 < rho < rho_c` | `T_lambda -> 0` in probability and in mean |
| `rho = rho_c` | `T_lambda` converges to a nondegenerate scaled `W` law |
| `rho > rho_c` | `T_lambda -> infinity` in probability and its mean diverges |

At equality the limiting scale in (H19) is
`mu A^{1/beta} D^{-(beta-1)/beta}`. Thus a fixed, finite-mean reset law can reverse the high-rate slowdown of the exponential-clock regime for every `beta>1`; this is not an effect of comparing infinite-mean clocks with finite-mean clocks. If desired, all clocks can be rescaled in advance to have the same mean, which only changes `D` and the scale constant, not the phase boundary.

For regularly varying tails with a nonconstant slowly varying factor, (H3), (H15) and (H16) remain valid. At the power-law phase boundary, the slowly varying factor can make the time scale vanish, diverge, oscillate or remain finite; a universal finite nonzero limit at equality is not asserted without the explicit power-tail asymptotic.

## H4. Infinite-mean clocks: the limiting clock remains coupled to success

Assume `0 < rho < 1`. Let `N` be a Poisson random measure on `(0,infinity)^2` with intensity

$$
dt\,\rho y^{-\rho-1}\,dy.
\tag{H21}
$$
Split it at the deterministic curve `y=h(t)` into two independent restrictions:

* `N_S`: points with `y >= h(t)`, which cause success;
* `N_F`: points with `0< y< h(t)`, which are failed clocks.

Let `W` be the time of the first `N_S` point and set

$$
S_F(t)=\int_{(0,t)\times(0,\infty)}y\,N_F(ds,dy),\qquad
V=S_F(W-)+h(W).
\tag{H22}
$$
These variables are well-defined. In a bounded time interval there are finitely many points with `y>epsilon`; the expected sum of points with `y<=epsilon` is bounded by
`t rho epsilon^{1-rho}/(1-rho)`. Thus `S_F(t)< infinity` almost surely. The success intensity is `t^{rho/beta}`, so `W` has (H6). Although `W` and the whole process `S_F` are independent, `S_F(W)` and `W` are not independent. In particular this is not an independent stable subordinator evaluated at an independent killing time: the failed-clock measure is truncated by the same time-dependent success boundary.

**Theorem H3.** Under (H1)--(H3), with `0< rho<1`,

$$
\left(\frac{K_\lambda}{n_\lambda},
\frac{\lambda T_\lambda}{q_\lambda},
\frac{Y_{K_\lambda,\lambda}}{q_\lambda},
\frac{E_{K_\lambda}}{Y_{K_\lambda,\lambda}}\right)
\Rightarrow (W,V,h(W),P_\rho),
\tag{H23}
$$
where `P_rho` is independent of `(W,V)`. For `r,s>=0`, the joint Laplace transform of the first two coordinates is

$$
\begin{aligned}
\mathbb E e^{-rW-sV}
=\int_0^\infty t^{\rho/\beta}
\exp\Bigg\{&-\frac{t^\kappa}{\kappa}-rt-s t^{-1/\beta}\\
&-\int_0^\infty(1-e^{-sy})\,
\rho\min(t,y^{-\beta})y^{-\rho-1}\,dy\Bigg\}\,dt.
\end{aligned}
\tag{H24}
$$
### Proof of H3

Consider the clock point measure

$$
N_\lambda=\sum_{j\ge0}\delta_{(j/n_\lambda,E_j/q_\lambda)}.
\tag{H25}
$$
It converges to (H21) on bounded time intervals and marks bounded away from zero. One may verify this directly: for a nonnegative continuous test function `f` with compact support in such a region, independence gives a product for `E exp(-integral f dN_lambda)`. Regular variation gives vague convergence
`n_lambda Law(E_0/q_lambda) -> rho y^{-rho-1}dy`; its Riemann sum produces the desired intensity integral. Each factor differs from one by `O(1/n_lambda)`, so the total quadratic error in taking logarithms vanishes. This proves the Poisson Laplace functional.

On `epsilon <= j/n_lambda <= L`, (H9) and a union bound show that all task minima lie within a fixed arbitrarily small relative error of the boundary, with probability tending to one. The limiting Poisson measure assigns zero mass to the boundary; the intensity of a shrinking strip around it tends to zero on the compact interval. Therefore the first successful point, its clock ratio and the sum of failed clock points with marks above a fixed `delta>0` converge to the corresponding functionals of `N`.

The compact-support point-process argument also requires removal of an upper clock-mark cutoff. For every fixed L,R>0, the union bound and regular variation give

$$
\limsup_{\lambda\to\infty}\Pr\left(\max_{j\le Ln_\lambda}E_j>Rq_\lambda\right)\le L R^{-\rho}.
\tag{H25a}
$$
The limiting Poisson measure obeys the same bound. Sending R to infinity controls the first-success overshoot and all large marks on the bounded time interval. We then justify the remaining three truncation removals:

1. The probability of success before generation `epsilon n_lambda` tends to `Pr(W< epsilon)`, which tends to zero as `epsilon -> 0` by (H6). The untruncated sum of the first `epsilon n_lambda` clocks is negligible on the `q_lambda` scale as `epsilon -> 0`: split at `eta q_lambda`; a union bound for large clocks gives a limsup at most `C epsilon eta^{-rho}`, and Markov's inequality for the smaller clocks gives a limsup at most `C epsilon eta^{1-rho}/a` for a target total `a q_lambda`. Both vanish with `epsilon` for fixed `eta,a>0`.
2. On a fixed interval of at most `L n_lambda` generations, the expected sum of clocks at most `delta q_lambda`, divided by `q_lambda`, tends to
`L rho delta^{1-rho}/(1-rho)`. Here the coefficient is from integration by parts: `E[E 1_{E<=x}] ~ rho x overline F(x)/(1-rho)`. This tends to zero as `delta -> 0`. The corresponding Poisson small-mark sum obeys the same bound.
3. `Pr(K_lambda>L n_lambda)` tends to `Pr(W>L)` and can be made arbitrarily small by taking `L` large.

The successful task mark tends to `h(W)` by the uniform minimum estimate; its replacement of the last full clock is kept in (H22). The ratio-mark independence follows from (H14) and independence of the two Poisson restrictions. This proves (H23).

Conditional on `W=t`, the Laplace exponent of `S_F(t)` is

$$
\int_0^t\int_0^{u^{-1/\beta}}
(1-e^{-sy})\rho y^{-\rho-1}\,dy\,du
=\int_0^\infty (1-e^{-sy})\rho\min(t,y^{-\beta})y^{-\rho-1}\,dy.
\tag{H26}
$$
Multiply by `exp(-s h(t)-rt)` and integrate against the density
`t^{rho/beta}exp(-t^kappa/kappa)` of `W` to obtain (H24). QED.

### An explicit exponential-mixture representation

Put `alpha=beta+rho`. Let `U` be unit exponential and independently let `L_t` be a driftless subordinator with Lévy density

$$
\nu(dv)=\rho\min(1,v^{-\beta})v^{-\rho-1}\,dv,
\qquad v>0.
\tag{H27}
$$
The conditional Lévy measure in (H26), after scaling its mark by `t^{1/beta}`, is `t^kappa nu`. Since `W^kappa/kappa` is unit exponential, the joint law can equivalently be represented as

$$
W=(\kappa U)^{1/\kappa},\qquad
V\ \stackrel d=\ (\kappa U)^{-1/\alpha}\{1+L_{\kappa U}\}.
\tag{H28}
$$
This is a statement about the joint distribution with `W`, not a claimed pathwise scaling identity for the original `S_F` process. It gives a direct way to compute or sample the limiting elapsed time.

## H5. Sharp moment boundary of the coupled limit, and a non-uniform-integrability obstruction

**Proposition H4.** In Theorem H3, for every positive moment order p>0,

$$
\mathbb E V^p<\infty\quad\Longleftrightarrow\quad 0< p<\beta+\rho.
\tag{H29}
$$
If `beta+rho>1`, its mean is explicit:

$$
\mathbb E V
=\frac{1}{1-\rho}\,
\kappa^{-1/(\beta+\rho)}
\Gamma\left(1-\frac{1}{\beta+\rho}\right).
\tag{H30}
$$
If `beta+rho<=1`, its mean is infinite.

**Proof.** Since `V>=W^{-1/beta}`, the density of `W` at zero gives infinite `p`-th moment whenever `p>=beta+rho`.

For the converse split `S_F(W)` into marks at most one and marks larger than one. Conditional on `W=t`, the first part is stochastically dominated by a subordinator run for time `t`, with Lévy measure
`rho y^{-rho-1} 1_{0< y<=1}dy`. Its positive exponential moments are `exp(c_theta t)`. Since `W` has Weibull tail with `kappa>1`, mixing over `W` preserves every such exponential moment. The large-mark part is bounded above by the sum of all failed Poisson marks larger than one over every time `t>0`. Its Lévy measure is

$$
\rho y^{-\beta-\rho-1}\mathbf1_{\{y>1\}}\,dy,
\tag{H31}
$$
because such a failure mark may only occur at times `t< y^{-beta}`. This is a finite-rate compound Poisson sum having finite `p`-th moment for every `p< beta+rho`. Combining the two bounds with the moment criterion for `W^{-1/beta}` proves (H29).

For the mean, Tonelli and the independence of the failure and success restrictions give

$$
\begin{aligned}
\mathbb E h(W)
&=\int_0^\infty t^{(\rho-1)/\beta}e^{-t^\kappa/\kappa}\,dt,\\
\mathbb E S_F(W)
&=\frac{\rho}{1-\rho}\int_0^\infty
t^{(\rho-1)/\beta}e^{-t^\kappa/\kappa}\,dt.
\end{aligned}
\tag{H32}
$$
The integral is finite exactly when `beta+rho>1`. Substitution `v=t^kappa/kappa` evaluates it as
`kappa^{-1/(beta+rho)} Gamma(1-1/(beta+rho))`, proving (H30). QED.

**Essential limitation.** The moment statement (H29) concerns the limiting variable; it is not a claim that all these moments converge from the finite-rate model. The original baseline class permits `Pr(X=infinity)>0`. On that event the first generation fails and contributes the whole clock `E_0/lambda`, independently of the event. For the explicit tail `overline F(x)~D x^{-rho}`,

$$
\mathbb E T_\lambda^p=\infty\qquad(p\ge\rho)
\tag{H33}
$$
for every fixed `lambda`, even though the limit in (H23) has finite `p`-th moment for all `p< beta+rho`. In particular when `rho<1< beta+rho`, the rescaled variables can all have infinite means while the limiting law has the finite mean (H30). This failure of uniform integrability comes from rare early generations.

For example, a baseline with survival at infinity of size `a in (0,1)` and CDF
`G(t)=(1-a) exp(-c/t^beta)` for `t>0` meets (H2) and realizes the obstruction exactly.

## H6. The index-one boundary

Assume now `rho=1` and define the truncated mean

$$
\mu(q)=\mathbb E(E_0\wedge q)=\int_0^q\overline F(x)\,dx.
\tag{H34}
$$
It may converge to a finite mean or diverge. Regular variation of index `-1` implies

$$
\frac{q\overline F(q)}{\mu(q)}\longrightarrow0.
\tag{H35}
$$
**Theorem H5.** With scales (H3) and `rho=1`,

$$
\left(\frac{K_\lambda}{n_\lambda},
\frac{\lambda T_\lambda}{n_\lambda\mu(q_\lambda)},
\frac{Y_{K_\lambda,\lambda}}{q_\lambda}\right)
\Rightarrow (W,W,h(W)),\qquad \kappa=1+1/\beta.
\tag{H36}
$$
For the explicit tail `overline F(x)~D/x`,

$$
q_\lambda=(DA)^{1/(\beta+1)}\lambda^{\beta/(\beta+1)},
\quad n_\lambda=q_\lambda/D,\quad
n_\lambda\mu(q_\lambda)\sim q_\lambda\log q_\lambda.
\tag{H37}
$$
Thus the clock-sum scale at index one is a truncated-mean scale, separating the finite-mean generation-dominated law from the coupled Poisson law for `rho<1`.

**Proof.** First, (H35) can be proved without differentiability. For every fixed `B>1`, uniform regular variation on `[1/B,1]` gives
`integral_{q/B}^q overline F(x)dx ~ q overline F(q) log B`. The full mean integral is no smaller; take first `q -> infinity`, then `B -> infinity`.

Set `X_j=E_j wedge q_lambda`. Its mean is `mu(q_lambda)`, and

$$
\mathbb E X_j^2=2\int_0^{q_\lambda}x\overline F(x)\,dx
\sim 2q_\lambda^2\overline F(q_\lambda).
\tag{H38}
$$
Kolmogorov's maximal inequality for the triangular independent centered variables gives, for fixed `L`,

$$
\max_{k\le Ln_\lambda}
\frac{|\sum_{j< k}(X_j-\mu(q_\lambda))|}
{n_\lambda\mu(q_\lambda)}\to0
\quad\hbox{in probability},
\tag{H39}
$$
because its variance ratio is bounded by a constant times
`[q_lambda overline F(q_lambda)/mu(q_lambda)]^2`.

Among `L n_lambda` clocks, the number exceeding `q_lambda` is tight and the maximum divided by `q_lambda` is tight, by the rare-event tail bounds. Hence the sum of their excesses is `O_P(q_lambda)`. By (H35) this is negligible relative to `n_lambda mu(q_lambda)`. The successful mark is bounded by the same tight clock maximum. Substitute `K_lambda` only after applying these deterministic-index maximum bounds, and use tightness of `K_lambda/n_lambda`. This proves (H36). Formula (H37) follows by integration. No convergence of first moments is asserted in the infinite-mean case. QED.

# Part L. Weibull-tail and bounded reset clocks

## L1. Model and assumption

Let b>=2 be fixed. The baseline completion CDF satisfies

$$
G(t)\sim A t^\nu\exp(-c/t^\beta),\quad t\downarrow0,
\qquad A,c,\beta>0,\quad \nu\in\mathbb R. \tag{L1}
$$
Atoms away from zero and an atom at infinity are allowed. Independent generation j contains b^j fresh copies, with minimum M_j, and deadline E_j/\lambda. The E_j are iid, independent of every completion time. Set U_j=\lambda M_j, K=inf{j:U_j<=E_j}, and

$$
\lambda T=\sum_{j< K}E_j+U_K,\qquad q_\lambda=\frac{c\lambda^\beta}{\log b}.
$$
For every clock law, independence of generations gives

$$
p_j=\Pr(U_j\le E_j)=\mathbb E[1-(1-G(E_j/\lambda))^{b^j}],\qquad
\Pr(K\ge k)=\prod_{j< k}(1-p_j). \tag{L2}
$$
The formula is not claimed as new. Put V_\lambda(s)=q_\lambda s^{-\beta}. From (L1), uniformly on any moving interval whose endpoints have comparable positive size and tend to zero after division by \lambda,

$$
-\log_bG(s/\lambda)=V_\lambda(s)+O(|\log(s/\lambda)|)+o(1). \tag{L3}
$$
Thus the minimum changes from being unlikely to likely to precede s at generation V_\lambda(s), with an uncertainty of O(log \lambda) on the regimes below. Quantified bounds use

$$
1-(1-g)^N\le \min(1,Ng),\qquad (1-g)^N\le e^{-Ng}. \tag{L4}
$$
## L2. Weibull-tail clocks

Assume \Pr(E>s)=\exp(-s^\gamma), s>=0, with fixed \gamma>0. Its finite mean is \mu=\Gamma(1+1/\gamma). Define u>0, m and w by

$$
e^{u^\gamma}u^{\beta+\gamma}=\frac{\beta q_\lambda}{\gamma},\qquad
m=q_\lambda u^{-\beta},\qquad
w=e^{u^\gamma}=\frac{\beta m}{\gamma u^\gamma},\qquad
a=\frac1{\gamma u^{\gamma-1}}. \tag{L5}
$$
**Theorem L1.** As \lambda tends to infinity,

$$
\left(\frac{K-m}{w},\frac{\lambda T-\mu m}{\mu w},
\frac{U_K-u}{a}\right)\Rightarrow(Z,Z,-Z),
\qquad\Pr(Z>x)=\exp(-e^x). \tag{L6}
$$
In particular

$$
T\sim_{\Pr}\frac{\mu c}{(\log b)\beta^{\beta/\gamma}}
\frac{\lambda^{\beta-1}}{(\log\lambda)^{\beta/\gamma}}. \tag{L7}
$$
The implicit center (L5), not merely its leading approximation, is required for (L6). The exponential-clock theorem is \gamma=1.

### Proof

Let J=floor(m+wx), for fixed x. An elementary geometric-threshold bound, proved by summing Ng below Ng=1 and e^{-Ng} above it, gives a constant C_b such that, for 0< g<=1,

$$
\left|\sum_{j=0}^J[1-(1-g)^{b^j}]-(J+\log_b g)_+\right|\le C_b. \tag{L8}
$$
For every fixed z, Taylor expansion in s=u+az, (L3), and log\lambda=o(w) give

$$
\frac{V_\lambda(u+az)-m}{w}\to-z,
\quad w\Pr(E\in u+a\,dz)/dz\to e^{-z}. \tag{L9}
$$
We justify the integrated expansion. Fix L>|x|+2. For s< u-aL, monotonicity of G and the geometric sum bound the hazard contribution by C_b b^J G((u-aL)/\lambda)=o(1). For s>Du, choose D>1 with D^\gamma>2. This contribution is at most (J+1)e^{-(Du)^\gamma}=o(1). On u-aL<=s<=Du, the generation threshold changes by at most O(log\lambda) beyond V_\lambda. For s>=u, its decrease is at most \beta m(s-u)/u=w(s-u)/a. For z=(s-u)/a in [0,(D-1)u/a], the Weibull density times wa is bounded by C_D e^{-c_D z}. This follows from the mean value theorem for s^\gamma on [u,Du]; the polynomial density factor is uniformly bounded there. On [-L,0], it is uniformly bounded. Equation (L8) therefore supplies an integrable dominating function C(1+|x|+z_+)e^{-c_D z} on the positive part. Dominated convergence and (L9) yield

$$
\sum_{j\le J}p_j\longrightarrow\int_{-L}^\infty e^{-z}(x+z)_+\,dz=e^x.
$$
Also p_J=o(1), by splitting at u-aL and using \Pr(E>u-aL)=O(1/w). Since p_j increases with j, (L2) proves the generation limit.

Uniformly for bounded x, (L3)-(L4) show that, conditional on success in generation j=m+wx+O(1), the mark U_j lies between u-a(x+epsilon) and u-a(x-epsilon), with probability tending to one. The lower error probability is bounded by exp(-c_epsilon w)/p_j, and the upper one by exp(-exp(c_epsilon w))/p_j. The same threshold comparison gives p_j~e^x/w. Conditioning on K=j only adds independent earlier failures. Tightness of the generation limit proves the third component of (L6).

Finally, m/w tends to infinity, sqrt(m)/w tends to zero, and u/w tends to zero. A variance maximal inequality for centered sums of E_j, used before substituting the dependent K, gives

$$
\max_{j\le2m}\left|\sum_{v< j}(E_v-\mu)\right|/w\to0
$$
in probability. Since K/m tends to one and U_K=O_Pr(u), the second component follows. Taking logarithms in (L5) gives u^\gamma~\beta\log\lambda and proves (L7).

## L3. A finite endpoint creates a clock-noise phase transition

Assume 0<=E<=L a.s., L>0, and

$$
\Pr(E>L-y)\sim D y^r\quad(y\downarrow0),\qquad D,r>0. \tag{L10}
$$
Set \mu=\mathbb EE, \sigma^2=Var(E)>0 and

$$
m=q_\lambda L^{-\beta},\qquad
w=\left[\frac1D\left(\frac{\beta m}{L}\right)^r\right]^{1/(r+1)},
\qquad d=\frac{Lw}{\beta m}. \tag{L11}
$$
**Theorem L2.** Let W_r have survival exp(-x^{r+1}/(r+1)) for x>=0, and let N be a standard normal independent of W_r. Then

$$
\left(\frac{K-m}{w},\frac{\lambda T-\mu K}{\sigma\sqrt m},
\frac{L-U_K}{d}\right)\Rightarrow(W_r,N,W_r). \tag{L12}
$$
Consequently the leading law is T~_Pr \mu q_\lambda/(\lambda L^\beta), and the elapsed-time fluctuations undergo the following three alternatives:

* If 0< r<1, ((K-m)/w,(\lambda T-\mu m)/(\sigma\sqrt m)) converges to the independent pair (W_r,N).
* If r=1, (\lambda T-\mu m)/\sqrt m converges to \sigma N+\mu\sqrt{\beta/(LD)}W_1.
* If r>1, (\lambda T-\mu m)/(\mu w) converges to W_r.

These are statements about common clocks. Giving each copy its own clock changes the model.

### Proof of the generation limit

We have w->infinity, w/m->0, and log\lambda=o(w). For j=floor(m+wx), x>0, the solution to V_\lambda(s)=j is

$$
s=L-dx+o(d), \tag{L13}
$$
uniformly on bounded positive x-intervals. Fix epsilon>0. By (L3)-(L4), below L-d(x+epsilon) the probability that M_j precedes the clock is at most exp(-c_epsilon w); above L-d(x-epsilon), the probability that M_j exceeds it is at most exp(-exp(c_epsilon w)). The endpoints remain positive. Using (L10), then epsilon down to zero, proves uniformly on compact subsets of x>0 that

$$
wp_{\lfloor m+wx\rfloor}\to x^r,
\qquad Dd^r=1/w. \tag{L14}
$$
For x<0, (L4) yields p_j<=b^jG(L/\lambda). Summing this bound over all j<=m-epsilon w gives o(1). To control the missing interval |j-m|<=epsilon w, use the upper threshold comparison at s=L-2epsilon d. It gives p_j<=C epsilon^r/w+exp(-c epsilon w), uniformly in that interval, for large \lambda. Its total contribution is O(epsilon^{r+1})+o(1). The same estimate bounds the maximum p_j on j<=m+Aw by O_A(1/w). Riemann sums in (L14), followed by epsilon down to zero, now give

$$
\sum_{j\le m+wx}p_j\to x^{r+1}/(r+1),\quad x>=0.
$$
The product formula proves the first component of (L12). The conditional mark argument from (L13), first restricted to epsilon< (K-m)/w < A and then removing this restriction, proves (L-U_K)/d-(K-m)/w->0 in probability.

### Proof of Gaussian independence

Choose a deterministic sequence ell->infinity so slowly that ell*w=o(m). Let k_-=floor(m-ell*w). The geometric bound above gives Pr(K< k_-)->0. The minimum-clock pairs after k_- are independent of the entire clock prefix up to k_-. For a fixed A, the event K<=m+Aw has limiting probability tending to one as A grows. On the intersection, the difference between the centered clock sum stopped at K and the sum stopped at k_- is bounded by the maximum of a centered independent partial sum over O(ell*w) terms. Its L2 norm divided by sqrt(m) tends to zero. This bound is unconditional, so does not incorrectly condition a martingale on its stopping event.

The bounded iid prefix obeys the ordinary CLT, with k_-/m->1. Replace K by the first successful generation among j>=k_-; this replacement fails with probability at most Pr(K< k_-). It is independent of the prefix, which proves asymptotic independence. The terminal mark U_K<=L contributes o(1) after division by sqrt(m). Thus the second component in (L12) is an independent N. Since w/sqrt(m) tends respectively to zero, sqrt(\beta/(LD)), or infinity as r<1, r=1, or r>1, the three elapsed-time cases follow.

## L4. Boundary of the endpoint theorem

Condition r>0 is substantive. A deterministic clock E=L gives p_j=1-S(L/\lambda)^{b^j}, whence exactly

$$
\Pr(K\ge k)=S(L/\lambda)^{(b^k-1)/(b-1)}. \tag{L15}
$$
This has a bounded, lattice-phase generation window about -log_bG(L/\lambda). It cannot be obtained by inserting r=0 in the continuous-window proof. Nor can (L12) be extended to an endpoint atom by assigning r=0 and retaining the Gaussian normalization: deterministic clocks have zero variance. The contrast is a mathematical boundary example, not an additional new claim about deterministic branching search.

# Part P. Physical first-passage examples

## P1. Leading exponential-clock scale under a logarithmic short-time law

The narrow Gumbel window uses a precise baseline equivalent. The leading time scale requires less.

**Proposition P1.** Assume only -log G(t)~c/t^beta, c,beta>0, and take independent unit exponential clocks E_j before scaling by lambda. Write A=c/log b and

$$
m_0=\frac{A\lambda^\beta}{(\beta\log\lambda)^\beta}.
\tag{P1}
$$
Then K/m_0 and lambda T/m_0 converge to one in probability and in every fixed positive moment.

**Proof.** Fix epsilon in (0,1). Let k_-=floor((1-epsilon)m_0). Choose a constant d>1 satisfying d<(1-epsilon)^(-1/beta), and set v=d beta log lambda. For sufficiently small fixed eta>0, (1-eta)d^(-beta)>1-epsilon. The bound G(v/lambda)<=exp[-(1-eta)c(lambda/v)^beta] gives

$$
\sum_{j< k_-}p_j
\le C_b b^{k_-}G(v/\lambda)+k_-e^{-v}\to0.
\tag{P2}
$$
Indeed, split each success integral at v; the first term decays exponentially in m_0 and the second is O(lambda^{-beta(d-1)}/(log lambda)^beta). Thus K>=k_- with probability tending to one.

For the other side let k_1=floor((1+epsilon/2)m_0) and k_+=ceil((1+epsilon)m_0). Choose d<1 with (1+epsilon/2)^(-1/beta)< d. For sufficiently small eta>0, (1+eta)d^(-beta)<1+epsilon/2. Then b^{k_1}G(d beta log lambda/lambda) tends to infinity exponentially in m_0. Hence

$$
p_{k_1}\ge e^{-d\beta\log\lambda}
\Pr(U_{k_1}\le d\beta\log\lambda)
=\lambda^{-d\beta}(1-o(1)).
\tag{P3}
$$
The failure product between k_1 and k_+ is at most exp[-(k_+-k_1)p_{k_1}], which tends to zero. This proves K/m_0->1. The same lower bound at a fixed count multiplier strictly between one and two gives m_0 p_{ceil(2m_0)}->infinity. Monotonicity therefore bounds Pr(K/m_0>x), x>=3, by C exp(-x) for all sufficiently large lambda. The normalized count has uniformly integrable powers of every fixed order.

For time, use deterministic-index maximal inequalities for centered exponential sums up to Lm_0 and a union bound for the maximum clock there, then let L grow using count tightness. This gives (lambda T-K)/m_0->0 in probability. For any fixed r>1, the reached-generation event {K>=j} is independent of E_j; Minkowski gives

$$
\|\lambda T\|_r\le\|E_0\|_r\sum_{j\ge0}\Pr(K\ge j)^{1/r}=O_r(m_0).
\tag{P4}
$$
Choose r larger than the desired moment order. Uniform integrability and convergence in probability give the claimed moment convergence. No thin-window centering is claimed under this weaker hypothesis. QED.

## P2. Brownian first passage

For a Brownian searcher with diffusivity D starting distance L from its target,

$$
G(t)=\operatorname{erfc}\left(\frac{L}{\sqrt{4Dt}}\right),\qquad
\beta=1,\quad c=\frac{L^2}{4D}.
\tag{P5}
$$
This classical baseline is not a new result. The exponential-clock mean is asymptotic to c/[(log b)log lambda]. The hard-dwell optimum is L sqrt[h/(D log b)], with equal limiting proliferation and final-search times. These two assertions describe different feasible policy classes; an exponential mean bound is not a hard minimum dwell. Within the hard-dwell class the periodic-h deadline has time of order one, whereas the optimized nonstationary schedule has time of order sqrt(h).

## P3. A physical beta>1 example: random acceleration

Let B be standard Brownian motion and define

$$
X_t=\sqrt{2D}\int_0^t B_s\,ds,\qquad
\tau_L=\inf\{t:X_t\ge L\},\quad L,D>0.
\tag{P6}
$$
At every reset both position and velocity are reset to zero. Fresh copies have independent driving Brownian motions. This is the random-acceleration first-passage model, whose short-time exponent is known; Meerson, Physical Review E 107, 064122 (2023), Section III.B, gives the same n=0 exponent. Resetting position alone is a different model.

For clarity, the needed logarithmic law follows directly from a Gaussian-supremum argument. Brownian scaling gives

$$
G(t)=\Pr\left(\sup_{0\le u\le1}X_u\ge L/t^{3/2}\right).
$$
The process X on [0,1] is centered Gaussian, continuous and separable, with sup_u Var(X_u)=2D/3. Its supremum has finite expectation, since sup|X_u|<=sqrt(2D)sup|B_u|. The Gaussian-supremum concentration consequence of Borell's inequality bounds its upper tail at level z by exp[-(z-m)^2/(2(2D/3))] for z>=m, where m is the expected supremum. The event X_1>=z gives the matching normal-tail logarithmic lower bound. Consequently

$$
-\log G(t)\sim\frac{3L^2}{4D t^3}.
\tag{P7}
$$
The concentration theorem is a cited classical input. Its hypotheses hold because the paths are continuous on a compact interval, the maximal variance is finite, and the supremum has finite mean.

Thus beta=3 and c=3L^2/(4D). Proposition P1 gives exponential-clock completion time of order lambda^2/(log lambda)^3, which diverges. In contrast, the fixed finite-mean power-tail clock of the heavy-clock theorem gives a time scale proportional to

$$
\lambda^{(2\rho-3)/(3+\rho)}. \tag{P8}
$$
It tends to zero for 1< rho<3/2, is of constant order with a nondegenerate limit at rho=3/2, and diverges for rho>3/2. All those clocks may be normalized in advance to the same finite mean; the boundary is unchanged. This is a reversal for the same baseline process and the same exponentially growing common-clock model.

The hard-dwell optimum is

$$
\inf_\pi\mathbb ET_h^\pi\sim
4\,3^{-3/4}\left(\frac{3L^2 h}{4D\log b}\right)^{1/4}.
\tag{P9}
$$
Every asymptotically mean-optimal admissible policy spends fractions 1/4 and 3/4 of its time on proliferation and the final successful search. The coefficient c is a known baseline property; the timer-tail transition and constrained scheduling consequences are the additional conclusions.

# Part R. Regularly varying baselines, resources, and non-invariance

## R1. Problem, scope, and relation to prior work

Restart and parallel replication are two different ways to alter a random completion time. Here replication occurs only when the common restart clock rings: generation $j\in\mathbb N_0$ contains exactly $b^j$ fresh independent copies, and all copies in that generation share one reset deadline. We stop as soon as any copy completes. This is the global restart-and-branching model of Pal, Eliazar and Reuveni [P19] and Vidmar [V20]. The model, its independent-cycle representation, and its exact mean series are prior results, not contributions of this appendix.

The claims of this appendix concern a fixed branching factor and a reset rate tending to infinity. [P19] derives general mean formulas and low-rate improvement criteria; its extreme-value argument concerns one fixed batch whose size grows. Linn and Lawley [LL23] establish full frequent-restart distribution and moment limits without branching. Their geometric-attempt mechanism produces an exponential limit, whereas exponential growth across generations produces the integer window and Gaussian clock limit proved here. The comparison is between these specific mathematical statements, not a claim that high-frequency resetting itself is new.

Vidmar's table in §1.2 leaves the invariance cell for exponential restart with branching open. Remark 3.5 obtains a necessary Volterra identity and suggests the stronger conjecture that this identity has no nontrivial survival-function solution. We prove absence of full-rate invariance, retaining all of the original distributional assumptions. We explicitly leave the stronger Volterra question open.

The earlier deterministic-deadline model [E17] is also relevant. Its full text was not obtained in this research run. Available publication information and [V20]'s discussion identify its deterministic clock, exact runtime formulas, and invariance questions. We therefore do not claim priority for deterministic-clock phase effects or for generic branching-search formulas. The novelty statement is restricted to the stochastic common-clock results and the sources actually inspected. Recent branching triggered by a first-passage event [KH26] uses a different population model; no conclusion about its growth dynamics follows here.

### R1.1. Original distribution class

Let $T$ be a Borel random variable in $[0,\infty]$, with

$$
\mathbb P(T>0)>0,\qquad \inf\operatorname{supp}(T)=0. \tag{R1.1}
$$

Write $G(t)=\mathbb P(T\le t)$ and $S(t)=1-G(t)=\mathbb P(T>t)$ for finite $t\ge0$. In particular, $G(t)>0$ for every $t>0$. The law may have atoms, including an atom at infinity. No moment of $T$ is assumed finite. The non-invariance theorem uses exactly this class.

The high-rate theorems impose the additional assumption

$$
\lim_{x\downarrow0}\frac{G(ux)}{G(x)}=u^\alpha
\quad\text{for every }u>0,\qquad \alpha>0. \tag{R1.2}
$$

This is regular variation at zero. It implies $G(0)=0$. Atoms away from zero and at infinity remain allowed. Condition (R1.2) does not include the usual positive-distance Brownian first-passage left tail with an essential exponential singularity. That regime is treated in Parts O–Q outside this regularly varying appendix.

### R1.2. Independent-cycle realization

Take independent $E_j\sim\operatorname{Exp}(1)$, $j\ge0$, and independent arrays $T_{j,i}\stackrel d=T$, all independent of the clocks. Set

$$
M_j=\min_{1\le i\le b^j}T_{j,i},\qquad U_{\lambda,j}=\lambda M_j,
\qquad K_\lambda=\min\{j\ge0:U_{\lambda,j}\le E_j\}. \tag{R1.3}
$$

Thus $K_\lambda$ counts failed generations, or equivalently completed resets, and does not count the successful generation. Ties with a positive finite clock have probability zero. The completion time and total active-copy time are

$$
\lambda T_\lambda=\sum_{j< K_\lambda}E_j+U_{\lambda,K_\lambda},\qquad
\lambda C_\lambda=\sum_{j< K_\lambda}b^jE_j+b^{K_\lambda}U_{\lambda,K_\lambda}. \tag{R1.4}
$$

Total launched copies, including copies from failed generations, equal

$$
A_\lambda=\sum_{j=0}^{K_\lambda}b^j=\frac{b^{K_\lambda+1}-1}{b-1}. \tag{R1.5}
$$

This resource accounting prevents a time improvement from being misinterpreted as a cost-free speedup.

## R2. Statements of the main results

All asymptotic statements below take $\lambda\to\infty$, with the baseline law and integer $b\ge2$ fixed. A phase subsequence always means rates $\lambda_n\to\infty$ whose fractional phases converge.

For sufficiently large $\lambda$, define

$$
r_\lambda=G(1/\lambda),\quad a_\lambda=\log_b(1/r_\lambda),\quad
m_\lambda=\lfloor a_\lambda\rfloor,\quad\theta_\lambda=a_\lambda-m_\lambda. \tag{R2.1}
$$

Then $a_\lambda\to\infty$. Define

$$
Q_\alpha(s)=\int_0^\infty e^{-u-su^\alpha}\,du,\qquad s>0,
$$

$$
H_\theta(k)=\prod_{j=-\infty}^{k-1}Q_\alpha(b^{j-\theta}),\qquad
\mathbb P(J_\theta\ge k)=H_\theta(k),\quad k\in\mathbb Z. \tag{R2.2}
$$

The products and probability law in (R2.2) are justified below, rather than assumed.

**Theorem R2.1 (generation window and phase tracking).** Under (R1.2), $J_\theta$ is a proper integer-valued random variable for every real $\theta$. For every fixed $p\ge0$,

$$
\sum_{k\in\mathbb Z}(1+|k|^p)
\left|\mathbb P(K_\lambda-m_\lambda=k)-\mathbb P(J_{\theta_\lambda}=k)\right|
\longrightarrow0. \tag{R2.3}
$$

For $p=0$, the weight is understood as the constant 2, including at zero. In particular, along any sequence with $\theta_\lambda\to\theta\in[0,1]$,

$$
K_\lambda-m_\lambda\ \Rightarrow\ J_\theta. \tag{R2.4}
$$

There exist constants $B,c>0$, independent of large $\lambda$, $0\le\theta\le1$, and integers $k\ge1$, such that the left tails are bounded by $Bb^{-k}$, and the right tails by $Be^{-ck^2}$, for both centered counts in (R2.3).

**Theorem R2.2 (joint time and generation limit).** Under the same assumptions and along the same phase subsequence,

$$
\left(\frac{\lambda T_\lambda-a_\lambda}{\sqrt{a_\lambda}},
K_\lambda-m_\lambda\right)\ \Rightarrow\ (Z,J_\theta), \tag{R2.5}
$$

where $Z\sim N(0,1)$ is independent of $J_\theta$. Consequently the first coordinate converges to $N(0,1)$ along the full sequence. Moreover,

$$
\frac{\lambda T_\lambda}{a_\lambda}\to1\text{ in every finite positive }L^p,
\qquad \frac{\lambda^2\operatorname{Var}(T_\lambda)}{a_\lambda}\to1. \tag{R2.6}
$$

For every fixed real $p>0$, the $p$-th absolute moment of the standardized time converges to that of the standard normal; the same holds for every nonnegative integer signed moment. Although $a_\lambda\sim\alpha\log\lambda/\log b$, replacing it by this first-order equivalent may invalidate (R2.5). Any alternative center differing from $a_\lambda$ by $o(\sqrt{a_\lambda})$ is admissible.

Define the absolutely convergent sums

$$
\mu(\theta)=\sum_{k=1}^\infty H_\theta(k)
-\sum_{k=1}^\infty[1-H_\theta(1-k)],\qquad
\psi(\theta)=\mu(\theta)-\theta. \tag{R2.7}
$$

**Theorem R2.3 (mean correction and resource scales).** The function $\psi$ is continuous, bounded, and 1-periodic. Under (R1.2),

$$
\lambda\mathbb E T_\lambda=\mathbb E K_\lambda
=a_\lambda+\psi(\theta_\lambda)+o(1). \tag{R2.8}
$$

For every $p>0$, along a phase subsequence,

$$
\mathbb E[(r_\lambda b^{K_\lambda})^p]
\longrightarrow\mathbb E[b^{p(J_\theta-\theta)}]<\infty. \tag{R2.9}
$$

Writing $z(\theta)=\mathbb E[b^{J_\theta-\theta}]$, which is positive, continuous and 1-periodic, we also have full-sequence phase-tracking formulas

$$
r_\lambda\mathbb E A_\lambda=\frac b{b-1}z(\theta_\lambda)+o(1),\qquad
\lambda r_\lambda\mathbb E C_\lambda=\frac1{b-1}z(\theta_\lambda)+o(1). \tag{R2.10}
$$

We do not assert that every mean-correction function is nonconstant. Phase dependence of the complete population law is a separate, stronger observable: its positive support lies on $b^{\mathbb Z-\theta}$, and distinct phases modulo one have disjoint supports.

**Theorem R2.4 (no full-rate invariant law).** Under (R1.1), there is some $\lambda>0$ for which $\operatorname{Law}(T_\lambda)\ne\operatorname{Law}(T)$. This statement requires neither (R1.2) nor any density or finite moment. It resolves the exponential-branching invariance cell of [V20, §1.2], not the stronger claim that the Volterra identity in [V20, Remark 3.5] alone has no nontrivial solution.

Section R7 gives a marked joint limit that includes the full scaled active-copy-time distribution and makes the independence in (R2.5) more explicit.

## R3. Exact cycle identities and integrability

Set

$$
q_{\lambda,j}=\mathbb P(E_j< U_{\lambda,j})
=\int_0^\infty e^{-u}S(u/\lambda)^{b^j}\,du. \tag{R3.1}
$$

Independence between generations gives

$$
\mathbb P(K_\lambda\ge k)=\prod_{j=0}^{k-1}q_{\lambda,j},\qquad k\ge0. \tag{R3.2}
$$

For every fixed $\lambda>0$, $q_{\lambda,0}<1$, because $G(u/\lambda)>0$ for $u>0$. Also $q_{\lambda,j}$ decreases to zero by dominated convergence. In particular $K_\lambda<\infty$ almost surely, and it has finite exponential moments of every positive order: given any $\rho\in(0,1)$, all sufficiently late factors in (R3.2) are at most $\rho$.

The event $\{K_\lambda\ge j\}$ depends only on generations before $j$ and is independent of $(E_j,U_{\lambda,j})$. By Tonelli and the exponential survival function,

$$
\mathbb E\min(E_j,U_{\lambda,j})
=\int_0^\infty e^{-u}\mathbb P(U_{\lambda,j}>u)\,du=q_{\lambda,j}.
$$

Summing the time used by each reached generation yields the exact identities

$$
\lambda\mathbb ET_\lambda
=\sum_{j\ge0}\mathbb P(K_\lambda\ge j+1)=\mathbb EK_\lambda, \tag{R3.3}
$$

$$
\lambda\mathbb EC_\lambda
=\sum_{j\ge0}b^j\mathbb P(K_\lambda\ge j+1)
=\frac{\mathbb E b^{K_\lambda}-1}{b-1}. \tag{R3.4}
$$

This proof avoids applying optional stopping before integrability has been checked. The series are finite by the preceding tail argument. Formula (R3.3), including its mean-product form, is already contained in [P19] and [V20, Remark 3.4]. Formula (R3.4) is the same reached-cycle calculation with the explicitly defined effort cost. These identities are tools for the asymptotic claims.

All finite moments of $\lambda T_\lambda$ and $\lambda C_\lambda$ also exist at fixed rate. For $p\ge1$, use

$$
\lambda C_\lambda\le\sum_{j\ge0}b^jE_j1_{\{K_\lambda\ge j\}}
$$

and Minkowski's inequality. Independence of $E_j$ from reaching generation $j$ bounds the $L^p$ norm by

$$
\Gamma(p+1)^{1/p}\sum_{j\ge0}b^j\mathbb P(K_\lambda\ge j)^{1/p}<\infty.
$$

Choose the eventual geometric bound with $\rho< b^{-p}$. The analogous time bound drops $b^j$. Smaller positive moments follow from larger ones.

## R4. Regular variation and the integer transition window

### Lemma R4.1 (uniform power bounds)

Fix $0<\varepsilon<\alpha$. There are constants $c,C,x_0>0$ such that, for $0< x< x_0$,

$$
\frac{G(ux)}{G(x)}\le C\max(u^{\alpha-\varepsilon},u^{\alpha+\varepsilon})
\quad(u>0), \tag{R4.1}
$$

and

$$
\frac{G(ux)}{G(x)}\ge c u^{\alpha+\varepsilon}\quad(0< u\le1). \tag{R4.2}
$$

Also $G(x)\ge c x^{\alpha+\varepsilon}$ for sufficiently small $x$, and

$$
\frac{\log G(x)}{\log x}\to\alpha. \tag{R4.3}
$$

**Proof.** Fix a dilation $d>1$. By (R1.2), for all sufficiently small $y$, the ratio $G(dy)/G(y)$ lies between $d^{\alpha-\varepsilon}$ and $d^{\alpha+\varepsilon}$, after initially using a smaller error exponent if necessary. Iterate these inequalities on the geometric grid. Monotonicity of $G$ fills the gaps between successive grid points at a fixed multiplicative cost. This gives (R4.1) when both arguments are small, (R4.2), and a lower power bound by comparison with one fixed positive argument. If $ux\ge x_0$, use $G(ux)\le1$ and the lower power bound on $G(x)$, obtaining $G(ux)/G(x)\le C'x^{-\alpha-\varepsilon}\le C''u^{\alpha+\varepsilon}$. Constants can be enlarged to cover the remaining compact transition interval. Repeating the geometric comparison with arbitrary smaller positive error proves (R4.3). This proves the needed form of the usual power-envelope estimate directly. ∎

### Lemma R4.2 (window factors and two tail bounds)

For every fixed integer $j$, if $\theta_\lambda\to\theta$, then

$$
q_{\lambda,m_\lambda+j}\to Q_\alpha(b^{j-\theta}). \tag{R4.4}
$$

There are constants, uniform in large $\lambda$, such that for every available index $m_\lambda+j\ge0$,

$$
1-q_{\lambda,m_\lambda+j}\le Cb^j, \tag{R4.5}
$$

and, for $j\ge0$,

$$
q_{\lambda,m_\lambda+j}\le Cb^{-j/(\alpha+\varepsilon)}. \tag{R4.6}
$$

**Proof.** Since $b^{m_\lambda+j}r_\lambda=b^{j-\theta_\lambda}$, regular variation and $r_\lambda\to0$ give, for each $u>0$,

$$
S(u/\lambda)^{b^{m_\lambda+j}}
\to\exp(-b^{j-\theta}u^\alpha).
$$

Dominated convergence in (R3.1) proves (R4.4). The elementary inequality $1-(1-v)^n\le nv$, together with (R4.1), gives

$$
1-q_{\lambda,m+j}\le b^{j-\theta_\lambda}
\int_0^\infty e^{-u}\frac{G(u/\lambda)}{r_\lambda}\,du\le Cb^j.
$$

For (R4.6), on $0< u\le1$, use (R4.2) and $1-v\le e^{-v}$. On $u\ge1$, monotonicity gives $G(u/\lambda)\ge r_\lambda$. Hence

$$
q_{\lambda,m+j}\le\int_0^1e^{-c b^{j-1}u^{\alpha+\varepsilon}}\,du
+e^{-b^{j-1}}\le Cb^{-j/(\alpha+\varepsilon)}.
$$

The gamma-integral substitution in the first term proves the last inequality, with a constant independent of $j$. ∎

For $X_\lambda=K_\lambda-m_\lambda$, a union bound over early successes and (R4.5) imply

$$
\mathbb P(X_\lambda\le-k)\le Cb^{-k},\qquad k\ge1. \tag{R4.7}
$$

If the indicated generation is negative, the event is empty. For the right tail, retain just the factors in (R3.2) with offsets $0,\ldots,k-1$, and use (R4.6). Their logarithm is at most $k\log C-(\log b)k(k-1)/(2(\alpha+\varepsilon))$. Adjusting constants for small $k$ gives

$$
\mathbb P(X_\lambda\ge k)\le Ce^{-ck^2}. \tag{R4.8}
$$

The same bounds hold uniformly for the proposed limits $J_\theta$. Indeed $1-Q_\alpha(s)\le\Gamma(\alpha+1)s$, and $Q_\alpha(s)\le\Gamma(1+1/\alpha)s^{-1/\alpha}$. Thus the negative-index products converge to positive numbers, $H_\theta(k)\to1$ as $k\to-\infty$, and $H_\theta(k)\to0$ as $k\to\infty$. Differences $H_\theta(k)-H_\theta(k+1)>0$ define a probability mass function with the stated bounds.

For fixed $k$, split the exact tail product at offset (-L). The product before (-L) differs from 1 by at most $Cb^{-L}$, uniformly in large $\lambda$. The remaining finite product converges by (R4.4). Letting $L\to\infty$ proves (R2.4). Point probabilities converge by differencing tails. The uniformly summable bounds (R4.7)–(R4.8) then give convergence in every polynomially weighted total-variation norm. They also give convergence with a weight $b^{pk}$, for any fixed $p>0$, since this weight decreases in the left tail and is dominated by (R4.8) in the right tail.

Finally, these statements track the moving phase, not just fixed subsequences. If a phase-tracking limit failed, select a sequence witnessing failure and then a convergent subsequence of its phases in the compact interval ([0,1]). The product law depends continuously on phase, by finite-window continuity and the same uniform tails. The just-proved subsequential result contradicts the failure. This proves Theorem R2.1 and the weighted extension used in (R2.9).

## R5. Elapsed time: dependence, Gaussian fluctuations, and joint independence

Let $B_n=\sum_{j=0}^{n-1}E_j$, with $B_0=0$. The cycle construction gives

$$
B_{K_\lambda}\le\lambda T_\lambda\le B_{K_\lambda+1}. \tag{R5.1}
$$

No independence between $K_\lambda$ and the clocks is asserted. Instead we compare with the deterministic index $m=m_\lambda$.

### Lemma R5.1 (bounded terminal replacement)

For every fixed real $p\ge1$,

$$
\sup_{\lambda\text{ sufficiently large}}\mathbb E|\lambda T_\lambda-B_{m_\lambda}|^p<\infty. \tag{R5.2}
$$

**Proof.** From (R5.1), the absolute difference is at most

$$
\sum_{j=0}^{m-1}E_j1_{\{K_\lambda\le j\}}
+\sum_{j=m}^{\infty}E_j1_{\{K_\lambda\ge j\}}. \tag{R5.3}
$$

For the first sum, Hölder bounds each $L^p$ norm by

$$
\Gamma(2p+1)^{1/(2p)}\mathbb P(K_\lambda\le j)^{1/(2p)}.
$$

The sum of these bounds is uniformly finite by (R4.7). For the second sum, reaching generation $j$ is independent of $E_j$, so its term norm is $\Gamma(p+1)^{1/p}\mathbb P(K_\lambda\ge j)^{1/p}$; their sum is uniformly finite by (R4.8), including the offset-zero term. Minkowski proves (R5.2). ∎

Since $B_m$ is a sum of $m$ independent unit exponentials, the classical central limit theorem and (R5.2) give the full-sequence normal limit in (R2.5). Also $m-a_\lambda$ is bounded and $m/a_\lambda\to1$.

For completeness, moment convergence needs more than weak convergence. For each integer $r\ge1$, expansion of the $2r$-th moment of $\sum_{j< m}(E_j-1)$ has no nonzero term containing an index exactly once. It therefore contains at most $r$ distinct indices, and is $O(m^r)$, because every exponential moment appearing in a fixed-order expansion is finite. Higher even moments give uniform integrability of any prescribed fixed absolute or signed power of the normalized sum. The CLT then yields normal moment convergence. Lemma R5.1 transfers it to elapsed time. It also gives the $L^p$ law of large numbers and the variance limit (R2.6).

To prove joint independence, fix an integer $L>0$, and run a new first-success rule using only the generations with offsets $-L,-L+1,\ldots$, ignoring all earlier successes. Denote its centered index by $J_{\lambda,L}$. It is independent of $B_{m-L}$. It differs from $K_\lambda-m$ only if a success occurs before generation (m-L), whose probability is at most $Cb^{-L}$. For fixed $L$, finite products and the right-tail bound show that $J_{\lambda,L}$ converges to the corresponding truncated product law. Also

$$
\frac{B_m-B_{m-L}}{\sqrt m}\to0
$$

in every fixed positive $L^p$. Thus the Gaussian bulk-clock fluctuation and the truncated count have an independent joint limit. Let $L\to\infty$; the truncated count approaches $J_\theta$, and the discrepancy probability vanishes. Bounded test functions, followed by the usual tightness approximation, give (R2.5). This proves Theorem R2.2 without treating the stopping index as independent of the clocks.

## R6. Periodic means and the price in parallel resources

The expectation identity for an integrable integer-valued variable is

$$
\mathbb EJ=\sum_{k\ge1}\mathbb P(J\ge k)-\sum_{k\ge1}\mathbb P(J\le-k).
$$

For (R2.2), $\mathbb P(J_\theta\le-k)=1-H_\theta(1-k)$, proving (R2.7). Bounds (R4.7)–(R4.8) justify the series uniformly on compact phase intervals and show continuity of $\mu$. Reindexing the product gives

$$
H_{\theta+1}(k)=H_\theta(k-1),\qquad
J_{\theta+1}\stackrel d=J_\theta+1. \tag{R6.1}
$$

Therefore $\psi(\theta+1)=\psi(\theta)$, including the endpoint identification $\mu(1)=\mu(0)+1$. Weighted phase tracking gives

$$
\mathbb EK_\lambda=m_\lambda+\mu(\theta_\lambda)+o(1),
$$

and (R3.3) proves (R2.8). This is an additive $o(1)/\lambda$ remainder for mean time, not merely a relative first-order approximation.

The weighted extension after Theorem R2.1 gives (R2.9) and its full-sequence phase-tracking version. Equation (R6.1) shows that the law of $b^{J_\theta-\theta}$ and its mean $z(\theta)$ are 1-periodic. Uniform exponential right-tail control proves continuity of the moments. Substituting (R1.5) and (R3.4), and using $r_\lambda\to0$, proves (R2.10).

Thus elapsed time concentrates at scale $\log(1/r_\lambda)/\lambda$, while the launched-copy and active-copy-time scales are respectively $1/r_\lambda$ and $1/(\lambda r_\lambda)$ in the precise distributional and expectation senses above and in Theorem R7.1. These resource statements are not deterministic pathwise bounds. These are mathematical consequences within an unconstrained replication model. They do not claim optimality among policies with a fixed resource budget.

## R7. A marked joint limit for the terminal search and effort

The integer law can be coupled to the actual terminal-cycle mechanism. For every $j\in\mathbb Z$, take mutually independent $E_j^\circ\sim\operatorname{Exp}(1)$ and $V_j^\theta$ with

$$
\mathbb P(V_j^\theta>u)=\exp(-b^{j-\theta}u^\alpha),\quad u\ge0.
$$

Let

$$
J_\theta=\inf\{j\in\mathbb Z:V_j^\theta\le E_j^\circ\},\qquad
W_\theta=\sum_{j< J_\theta}b^{j-\theta}E_j^\circ
+b^{J_\theta-\theta}V_{J_\theta}^\theta. \tag{R7.1}
$$

The probability of a success at a negative index is summable, by the left-tail estimate. The probability of no success at all is zero, by the right-tail product. Thus the infimum in (R7.1) is a finite integer almost surely and has exactly law (R2.2). The negative-index effort series converges almost surely because its expectation is finite; there are only finitely many remaining terms before the terminal index.

**Theorem R7.1 (marked limit and all positive effort moments).** Along any phase subsequence as in Theorem R2.1,

$$
\left(\frac{\lambda T_\lambda-a_\lambda}{\sqrt{a_\lambda}},
K_\lambda-m_\lambda,
r_\lambda b^{K_\lambda},
\lambda r_\lambda C_\lambda\right)
\Rightarrow
\left(Z,J_\theta,b^{J_\theta-\theta},W_\theta\right), \tag{R7.2}
$$

where $Z$ is independent of the entire terminal triple. For every $p>0$, the $p$-th moment of the last coordinate converges to $\mathbb E W_\theta^p<\infty$. In particular,

$$
\mathbb EW_\theta=\frac{z(\theta)}{b-1}. \tag{R7.3}
$$

**Proof.** For any fixed finite set of offsets $j$, regular variation and generation independence give

$$
(E_{m+j},U_{\lambda,m+j})_j\Rightarrow(E_j^\circ,V_j^\theta)_j.
$$

Here $U_{\lambda,m+j}$ is a random element of the compactified space $[0,\infty]$: it can equal infinity at finite rate when the baseline law is defective. Its limiting law is finite and continuous. Equivalently, one may apply the bounded coordinate change $x\mapsto x/(1+x)$, with infinity mapped to 1. Include the deterministic phase $\theta_\lambda\to\theta$ in this convergence.

Write $X_\lambda=K_\lambda-m_\lambda$, $D_\lambda=\lambda r_\lambda C_\lambda$, and $Y_\lambda=(X_\lambda,r_\lambda b^{K_\lambda},D_\lambda)$. Fix an integer $L\ge1$ and use only offsets $-L,\ldots,L$. Let $I_{\lambda,L}$ be the first successful offset in this window, ignoring all earlier generations. If a success occurs, define

$$
Y_{\lambda,L}=\left(I_{\lambda,L},b^{I_{\lambda,L}-\theta_\lambda},
\sum_{j=-L}^{I_{\lambda,L}-1}b^{j-\theta_\lambda}E_{m+j}
+b^{I_{\lambda,L}-\theta_\lambda}U_{\lambda,m+I_{\lambda,L}}\right). \tag{R7.4}
$$

If there is no success in the window, set $Y_{\lambda,L}=(0,0,0)$. Define $Y_{\theta,L}$ by the identical rule on the limiting marks. Every limiting mark is finite, and ties $E_j^\circ=V_j^\theta$ have probability zero. At each such configuration the success pattern is locally constant, including the no-success branch, and all finite sums on the chosen branch are continuous. The continuous mapping theorem therefore gives $Y_{\lambda,L}\Rightarrow Y_{\theta,L}$.

On the event $-L\le X_\lambda\le L$, the first two coordinates of $Y_\lambda$ and $Y_{\lambda,L}$ coincide. Their effort coordinates differ only by the early sum, whose expectation satisfies

$$
\mathbb E\sum_{0\le j< m-L}r_\lambda b^jE_j
\le\frac{b^{-L}}{b-1}. \tag{R7.5}
$$

The complementary event has probability at most $C(b^{-L}+e^{-cL^2})$ by (R4.7)–(R4.8). Consequently, for the bounded-Lipschitz distance, defined using real test functions bounded by 1 with Lipschitz constant at most 1,

$$
d_{\mathrm{BL}}(\operatorname{Law}(Y_\lambda),\operatorname{Law}(Y_{\lambda,L}))
\le C'(b^{-L}+e^{-cL^2}). \tag{R7.6}
$$

The same estimate holds between $Y_\theta=(J_\theta,b^{J_\theta-\theta},W_\theta)$ and $Y_{\theta,L}$, since the expected omitted negative-index effort is at most $b^{-L}/(b-1)$. First let $\lambda\to\infty$, then $L\to\infty$. This proves convergence of the terminal triple, including its early-clock contribution.

For independence of the normal coordinate, define the actual independent bulk variable

$$
\xi_{\lambda,L}=\frac{B_{m_\lambda-L}-(m_\lambda-L)}{\sqrt{a_\lambda}}.
$$

For fixed $L$ and large rates it is independent of the entire window vector $Y_{\lambda,L}$, and converges to $Z$ by the classical CLT. With $\Delta_\lambda=\lambda T_\lambda-B_{m_\lambda}$, direct subtraction yields

$$
\frac{\lambda T_\lambda-a_\lambda}{\sqrt{a_\lambda}}-\xi_{\lambda,L}
=\frac{\Delta_\lambda+\sum_{j=m-L}^{m-1}(E_j-1)+m-a_\lambda}
{\sqrt{a_\lambda}}\to0 \tag{R7.7}
$$

in every fixed positive $L^p$, by Lemma R5.1 and the fixed number of extra clocks. Thus the fixed-window joint limit is a product law. Applying (R7.6) to bounded-Lipschitz tests on the four coordinates, then sending $L\to\infty$, proves (R7.2) with $Z$ independent of the complete terminal triple.

To justify moment convergence, for $p\ge1$ Minkowski and reached-cycle independence give

$$
\|\lambda r_\lambda C_\lambda\|_p
\le\Gamma(p+1)^{1/p}
\sum_{k=-m_\lambda}^\infty
b^{k-\theta_\lambda}\mathbb P(K_\lambda-m_\lambda\ge k)^{1/p}.
$$

Negative offsets form a bounded geometric sum; positive offsets are bounded using (R4.8). This is uniform for every fixed $p$. Apply the bound with a larger exponent to obtain uniform integrability of the desired moment, and combine it with convergence in distribution. The limit moment is finite by Fatou or by the same two-sided construction. Equation (R7.3) follows from (R3.4) and (R2.9). ∎

## R8. Excluding full-rate invariance without tail regularity

Here only (R1.1) is assumed. For $t>0$, condition on the number of Poisson resets before $t$ and on their ordered epochs. Independence of the copies yields

$$
S_\lambda(t)=e^{-\lambda t}\sum_{n=0}^\infty\lambda^n C_n(t),\quad
C_n(t)=(S*S^b*\cdots*S^{b^n})(t). \tag{R8.1}
$$

For $n=0$, $C_0=S$; convolution for $n\ge1$ integrates over the simplex of interval lengths summing to $t$. Each factor is between zero and one, so $0\le C_n(t)\le t^n/n!$. Formula (R8.1), already present in [V20, equation (3.2)], is therefore differentiable at $\lambda=0$ by absolute uniform convergence on bounded rate intervals.

Suppose $S_\lambda(t)=S(t)$ for every positive $\lambda$ and every $t>0$. Differentiating at zero gives the necessary condition

$$
\int_0^t S(u)^bS(t-u)\,du=tS(t). \tag{R8.2}
$$

Right continuity at zero and division by $t$ show $S(0)^{b+1}=S(0)$. Since (R1.1) gives $S(0)>0$, we obtain $S(0)=1$. This also handles a possible atom at zero instead of silently excluding it.

### Lemma R8.1 (the necessary identity forces a polynomial lower bound)

If (R8.2) holds and $G(t)>0$ for all $t>0$, there are constants $c,t_0>0$ such that

$$
G(t)\ge ct^b,\qquad0< t\le t_0. \tag{R8.3}
$$

**Proof.** For $x,y\in[0,1]$,

$$
1-(1-x)^b(1-y)\le bx+y.
$$

Writing $A(t)=\int_0^tG(u)\,du$, (R8.2) and this inequality imply

$$
tG(t)\le(b+1)A(t). \tag{R8.4}
$$

On any compact interval away from zero, $A$ is absolutely continuous and positive, and

$$
\frac{d}{dt}\frac{A(t)}{t^{b+1}}
=\frac{tG(t)-(b+1)A(t)}{t^{b+2}}\le0
$$

almost everywhere. Hence for $0< t\le t_0$,

$$
A(t)\ge A(t_0)(t/t_0)^{b+1}.
$$

Monotonicity gives $G(t)\ge A(t)/t$, proving (R8.3) with $c=A(t_0)/t_0^{b+1}>0$. This argument uses absolute continuity of an integral, not an unassumed density of $T$. ∎

### Lemma R8.2 (a polynomial small-time bound forces high-rate collapse)

Suppose $G(t)\ge ct^p$ on $0< t\le t_0$, for some $c,p,t_0>0$. Then

$$
\mathbb ET_\lambda\le\frac{p\log_b\lambda+O(1)}{\lambda}\to0. \tag{R8.5}
$$

**Proof.** For large $\lambda$, set $n_\lambda=\lceil p\log_b\lambda\rceil$. On $E\ge1$, monotonicity and the lower bound give

$$
S(E/\lambda)^{b^{n_\lambda}}
\le\exp[-b^{n_\lambda}G(1/\lambda)]\le e^{-c}.
$$

Consequently

$$
q_{\lambda,n_\lambda}\le1-e^{-1}(1-e^{-c})=:\rho<1.
$$

Later $q$'s are no larger. The tail sum for $K_\lambda$ gives

$$
\mathbb EK_\lambda\le n_\lambda+\rho/(1-\rho).
$$

Use the already justified exact identity (R3.3). ∎

Combining the two lemmas shows that full-rate invariance would imply $T_\lambda\to0$ in probability. Since every $T_\lambda$ would have the same law as $T$, this forces $T=0$ almost surely, contradicting (R1.1). Theorem R2.4 follows.

The proof has not derived a contradiction from (R8.2) alone. It uses the equality of the entire family of completion-time laws in its last step. A hypothetical nontrivial survival function satisfying (R8.2) would instead be shown to have a restarted law that collapses at high rate. The distinction between the all-rate invariance problem and the single Volterra identity is essential.

## R9. Examples, reproducibility, and boundaries

### R9.1. Exponential completion times

If $T\sim\operatorname{Exp}(1)$, then $S(t)=e^{-t}$, $\alpha=1$,

$$
q_{\lambda,j}=\frac{\lambda}{\lambda+b^j},\qquad Q_1(s)=\frac1{1+s}.
$$

These provide exact scalar checks on indexing, infinite products, and the mean identity. For finite $\lambda$, the theorem uses $a_\lambda=\log_b(1/(1-e^{-1/\lambda}))$, not an unlabelled replacement by $\log_b\lambda$. The latter replacement has a vanishing error here but need not do so for general (R1.2).

There is also an exact resource check. For this exponential baseline and every rate $\lambda>0$,

$$
C_\lambda\stackrel d=\operatorname{Exp}(1),\qquad
\mathbb E b^{K_\lambda}=1+(b-1)\lambda. \tag{R9.1}
$$

To see the first identity, condition on the entire clock sequence. In effort units, the completion thresholds $b^jM_j$ are independent unit exponentials, while the restart deadlines are $d_j=b^jE_j/\lambda$. Almost surely $\sum_jd_j=\infty$, for example because the independent events $E_j\ge1$ occur infinitely often. At a prescribed effort level $c$, survival through all completed effort deadlines and the remaining part of the current interval has probability $\exp(-c)$, by multiplication of exponential survivals. Removing the conditioning proves the claim. The second identity follows from (R3.4). Since $\lambda r_\lambda\to1$, Theorem R7.1 then implies $W_\theta\stackrel d=\operatorname{Exp}(1)$ and $z(\theta)=b-1$ for every phase (each phase is attained by a diverging sequence of rates). Thus a phase-dependent population distribution need not induce a nonconstant effort law or resource mean. This example is a consistency check, not a separate novelty claim.

### R9.2. Multistage and defective laws

For an Erlang completion time with $d\ge1$ unit-rate exponential stages,

$$
G(t)=\frac1{(d-1)!}\int_0^t u^{d-1}e^{-u}\,du\sim\frac{t^d}{d!}.
$$

Thus $a_\lambda=d\log_b\lambda+\log_b(d!)+o(1)$. This represents multistage waiting times, without extrapolating to arbitrary diffusion. A defective law with $G(t)=ct^\alpha$ for $0\le t<1$, followed by further finite atoms and possibly positive mass at infinity, is equally admissible when the total mass is at most one. The infinite-time component does not invalidate the theorems, because reset generations keep introducing fresh copies and $G(t)>0$ for each positive $t$.

### R9.3. Why the exact center matters

For $0< t<1$, take

$$
G(t)=t^\alpha\exp[-(\log(1/t))^{3/4}],
$$

and set $G(0)=0$ and $G(t)=1$ for $t\ge1$. This is a continuous nondecreasing CDF and is regularly varying with index $\alpha$: for fixed $u>0$, the difference between the two (3/4)-powers at logarithms separated by $\log u$ tends to zero. But

$$
a_\lambda=\frac{\alpha\log\lambda+(\log\lambda)^{3/4}}{\log b}.
$$

Centering the Gaussian limit at $\alpha\log\lambda/\log b$ would introduce a positive normalized shift asymptotic to $(\log\lambda)^{1/4}/\sqrt{\alpha\log b}$, which diverges. This is an explicit counterexample to that tempting simplification, not an extra assumption in our result.

# Part E. Essential-singularity exponential clocks and resource moments

## E1. Setup and results

Fix an integer $b\ge2$. In generation $j\ge0$, take the minimum $M_j$ of $b^j$ new independent completion times of CDF $G$. All clocks $E_j$ are independent unit exponentials, and are independent of the completion times in all generations. Generation $j$ completes when $\lambda M_j\le E_j$. Let $K$ denote the first completing generation, $T$ elapsed time up to completion, $A=(b^{K+1}-1)/(b-1)$ the number of launched copies, and $C$ total time worked by all copies up to cancellation or completion. These are the same global common-clock model and resource definitions as in Part R.

Assume, for $c,\beta,A_0>0$ and $\nu\in\mathbb R$, that
$$
G(t)\sim A_0t^\nu e^{-c/t^\beta}\qquad(t\downarrow0).
\tag{E1}
$$
Arbitrary atoms away from zero and an atom at infinity are allowed. Let $u=u_\lambda>0$ be the unique solution
$$
e^u u^{\beta+1}=\frac{c\beta\lambda^\beta}{\log b},
\qquad
m=\frac{c\lambda^\beta}{(\log b)u^\beta},
\qquad
w=e^u=\frac{\beta m}{u}.
\tag{E2}
$$
Then
$$
\left(\frac{K-m}{w},\frac{\lambda T-m}{w},
       \lambda M_K-u,\frac{\log_b A-m}{w},
       \frac{\log_b(\lambda C)-m}{w}\right)
\ \Rightarrow\ (Z,Z,-Z,Z,Z),
\quad \mathbb P(Z>x)=e^{-e^x}.
\tag{E3}
$$
The unused portion $E_K-\lambda M_K$ of the final clock is an independent unit exponential, for every $\lambda$.

For $v>0$ define $a(v)=(c/(v\log b))^{1/\beta}$ and
$$
I(v)=\int_0^v-\log(1-e^{-a(z)})\,dz,\qquad I(0)=0.
$$
For each $r>0$, both positive resource moments have the same logarithmic asymptotic:
$$
\lim_{\lambda\to\infty}\lambda^{-\beta}\log\mathbb E A^r
=\lim_{\lambda\to\infty}\lambda^{-\beta}\log\mathbb E(\lambda C)^r
=\Lambda(r):=\max_{v\ge0}\{r(\log b)v-I(v)\}.
\tag{E4}
$$
The maximizing $v$ is $c/[(\log b)\{-\log(1-b^{-r})\}^{\beta}]$, and $\Lambda(r)>0$. Typical resource logarithms in (E3) have order $\lambda^\beta/(\log\lambda)^\beta$.

## E2. The completing generation

Let $p_j=\mathbb P(\lambda M_j\le E_j)$. The independent-cycle model gives
$$
p_j=\int_0^\infty e^{-s}\{1-[1-G(s/\lambda)]^{b^j}\}\,ds,\qquad
\mathbb P(K\ge k)=\prod_{0\le j< k}(1-p_j).
\tag{E5}
$$
For $g\in(0,1]$ put $j_*(g)=-\log_b g$. Uniformly over $J\ge0$ and $g$,
$$
\left|\sum_{j=0}^J\{1-(1-g)^{b^j}\}-(J-j_*(g))_+\right|\le L_b.
\tag{E6}
$$
For terms below the threshold use $1-(1-g)^{b^j}\le b^jg$ and sum a geometric series. Above the threshold the errors from one are at most $\exp(-b^jg)$, which have a summable uniform bound after shifting the index by the threshold. Rounding the threshold counts incurs a bounded error.

For fixed $x$, let $J=\lfloor m+wx\rfloor$. For fixed $L>|x|+2$ the part of $\sum_{j=0}^Jp_j$ integrated over $0\le s< u-L$ is bounded by
$$
\frac{b}{b-1}\, b^J G((u-L)/\lambda)=o(1).
\tag{E7}
$$
Indeed $\log_b[1/G((u-L)/\lambda)]=m+wL+o(w)$, by (E1)–(E2). The part over $s>2u$ is bounded by $(J+1)e^{-2u}=o(1)$. In the remaining interval, uniformly on it,
$$
-\log_b G(s/\lambda)=\frac{c\lambda^\beta}{(\log b)s^\beta}+O(\log\lambda).
$$
The error is $o(w)$. For fixed $z$ the difference between the principal term evaluated at $u+z$ and $m$, divided by $w$, tends to $-z$. For $z\ge0$ the decrease of that principal term is at most $wz$, since its derivative magnitude decreases with $s$. By (E6), after writing $s=u+z$, the integrands are bounded by an integrable constant multiple of $e^{-z}(1+|x|+\max(z,0))$ on $z\ge-L$, and converge pointwise. The bounds establish
$$
\sum_{j=0}^Jp_j\longrightarrow\int_{-L}^{\infty}e^{-z}(x+z)_+\,dz=e^x.
\tag{E8}
$$
The largest $p_j$ over this range is $p_J=o(1)$, by splitting its integral at $u-L$ and using the bound in (E7) on the lower part, and $e^{-(u-L)}$ on the upper part. Thus the logarithm of the product in (E5) differs from minus the sum in (E8) by $o(1)$, giving the first limit in (E3).

Here the success probability in a single generation with $j=m+wx+O(1)$ satisfies $p_j\sim e^{-u+x}$, uniformly for bounded $x$. To check this, for each fixed $\epsilon>0$ split the clock integral at $s=u-x\pm\epsilon$. At its lower endpoint $b^jG(s/\lambda)\le e^{-\kappa w}$ and at its upper endpoint $b^jG(s/\lambda)\ge e^{\kappa w}$, for some $\kappa>0$, using (E1)–(E2) uniformly on bounded $x$. The contributions sandwich $p_j/e^{-u+x}$ between $e^{-\epsilon}(1-o(1))$ and $e^\epsilon+o(1)$. Given success at $j$, the probability of $\lambda M_j< u-x-\epsilon$ is at most $e^{-\kappa w}/p_j$. The probability of $\lambda M_j>u-x+\epsilon$ given success is at most $e^{-u+x-\epsilon}\exp(-e^{\kappa w})/p_j$. These both vanish. Conditional on $K=j$ the successful generation has the same mark law as conditional on success at that generation, by independence of earlier failures. Tightness of $(K-m)/w$ now proves the third component of (E3). Independence of the unused clock from all completion and past variables on the successful branch follows from exponential memorylessness, and summing over $K$ preserves this independence.

## E3. Elapsed time and typical work

We have
$$
\lambda T=\sum_{j< K}E_j+\lambda M_K,\qquad
\lambda C=\sum_{j< K}b^j E_j+b^K\lambda M_K .
$$
With probability tending to one, $1\le K\le 2m$. The variance maximal inequality for sums of $E_j-1$ bounds the probability of a centered fluctuation larger than $\epsilon w$ up to $\lceil2m\rceil$ by $O(m/w^2)=o(1)$. The successful mark is $O_{\mathbb P}(u)$ by the previous argument, so $(\lambda T-K)/w\to0$ in probability. This calculation uses the maximal inequality before substituting the dependent random index $K$.

The deterministic copy formula gives $\log_b A=K+O(1)$. For effort, the upper bound $\lambda C\le A\max_{j\le K}E_j$ uses $\lambda M_K\le E_K$. Up to $\lceil2m\rceil$ the maximum clock is $O_{\mathbb P}(\log m)$ by a union bound. The completing mark lower bound $\lambda M_K=u+O_{\mathbb P}(1)$ gives $\lambda C\ge b^K\lambda M_K$ with a logarithmic correction $o_{\mathbb P}(w)$. This proves all of (E3).

## E4. The late-generation rate and positive moments

At $j=\lfloor v\lambda^\beta\rfloor$ with fixed $v>0$, $\lambda M_j$ tends in probability to $a(v)$. For fixed $s>0$, (E1) gives $\log[b^jG(s/\lambda)]/\lambda^\beta\to v\log b-c/s^\beta$, with strict signs on either side of $a(v)$. Hence $p_j=\mathbb E e^{-\lambda M_j}\to e^{-a(v)}$. At $v=0$, $p_0\to0$. Monotonicity in $j$ and continuity of the limiting function, extended by zero at $v=0$, give uniform convergence over compact $v$ intervals. The limiting failure probabilities are bounded below on such intervals. Taking logarithms in (E5), and using a Riemann sum, proves
$$
\lambda^{-\beta}\log\mathbb P(K\ge\lfloor v\lambda^\beta\rfloor)\longrightarrow -I(v)
\tag{E9}
$$
uniformly for $v$ in compact intervals.

Let $d=r\log b>0$. For each fixed $\lambda$, $p_j\uparrow1$ by (E1) and dominated convergence, so all moments of $e^{dK}$ are finite. Summation by parts gives
$$
\mathbb E e^{dK}=1+(e^d-1)\sum_{j\ge0} e^{dj}\mathbb P(K\ge j+1).
$$
On a compact $v$ interval, (E9) and the maximum-term bound give its rate $\max_v(dv-I(v))$. Choose large fixed $V$ so that $e^d(1-e^{-a(V)})<1$. Monotonicity of $p_j$ then bounds the series after $\lceil V\lambda^\beta\rceil$ by a geometrically decaying sequence with a uniform ratio less than one. Its first term has exponent $dV-I(V)$ by (E9). This proves the global variational formula. Since $I'$ is strictly increasing from zero to infinity, the saddle is unique and is found by solving $1-e^{-a(v)}=b^{-r}$. The copy count differs from $b^K$ by bounded factors.

For any $\gamma>0$, the random variable $Q_\gamma=\sup_{j\ge0} b^{-\gamma j}E_j$ has all positive moments. For example, a positive power of the supremum is bounded by the corresponding sum. Also $\lambda C\le \mathrm{const}_{b,\gamma}\,Q_\gamma b^{(1+\gamma)K}$. Hölder with conjugate exponent $p>1$ on the exponential factor yields a moment upper rate at most $\Lambda(r(1+\gamma)p)/p$. Send $\gamma\downarrow0$ and $p\downarrow1$, using continuity of $\Lambda$ in $r>0$ from its explicit saddle. For the lower bound fix $j=\lfloor v\lambda^\beta\rfloor$ with $v>0$ and require $K\ge j$ and $a(v)/2\le E_j<\lambda M_j$. This adds at probability tending to $e^{-a(v)/2}-e^{-a(v)}>0$ a failed generation with effort at least $b^j a(v)/2$. The mark event is independent of $K\ge j$. Use (E9) and maximize over $v$ to obtain the matching lower bound for work in (E4).

## E5. Interpretation and source scope

The typical elapsed time satisfies
$$
T\sim_{\mathbb P}\frac{c}{(\log b)\beta^\beta}
\frac{\lambda^{\beta-1}}{(\log\lambda)^\beta}.
$$
It tends to zero for $\beta\le1$ and tends to infinity for $\beta>1$. For Brownian motion of diffusivity $D$ starting distance $L>0$ from an absorbing point, $G(t)=\operatorname{erfc}(L/\sqrt{4Dt})$ gives $\beta=1$, $c=L^2/(4D)$, $\nu=1/2$, and $A_0=1/\sqrt{\pi c}$. Its leading high-rate prediction is $T\sim_{\mathbb P} c/((\log b)\log\lambda)$. For fluctuations one must use the center (E2), since dropping the $\log\log\lambda$ correction in $u$ moves that center by more than $w$. The $A_0,\nu$ terms change the generation threshold by at most $O(\log\lambda)$ in the window, and do not change either scale here.

Pal–Eliazar–Reuveni give the common-clock branching model and exact mean series, with a fixed-batch extreme-value argument and a low-rate comparison. Linn–Lawley analyze the same short-time singularity, including the Brownian constant, for frequent restart without exponentially growing populations. Their independent equal-size attempts give an exponential time limit and a different scale. Part R for a regularly varying baseline at zero obtains an integer-phase generation window with larger Gaussian clock fluctuations in time. The present result addresses the essential-singularity regime of that same branching model, moving to a diverging count window and giving distinct typical and moment resource scales. [Pal, Eliazar and Reuveni, Physical Review Letters, DOI 10.1103/PhysRevLett.122.020602](https://arxiv.org/abs/1807.09363v3) [Linn and Lawley, Physical Review E, DOI 10.1103/PhysRevE.108.024114](https://www.math.utah.edu/~lawley/23-5.pdf) [Vidmar, DOI 10.1080/03610926.2020.1759640](https://arxiv.org/abs/1904.10495v3)

# Part Q. All finite polynomial moments in the exponential-clock window

Consider independent generation deadlines $E_j/\lambda$, $E_j\sim{\rm Exp}(1)$, and $b^j$ fresh independent attempts in generation $j$, where $b\ge2$ is fixed. Let $M_j$ be their minimum, $K=\min\{j:\lambda M_j\le E_j\}$, and $T=\lambda^{-1}(\sum_{j< K}E_j+\lambda M_K)$. Suppose the completion distribution satisfies $G(t)\sim C t^\nu e^{-c/t^\beta}$ as $t\downarrow0$, with $C,c,\beta>0$. Set
$$
e^u u^{\beta+1}=\frac{c\beta\lambda^\beta}{\log b},\qquad
m=\frac{c\lambda^\beta}{(\log b)u^\beta},\qquad w=e^u=\beta m/u.
$$
The variables $(K-m)/w$ and $(\lambda T-m)/w$ jointly converge to $(Z,Z)$, where $\Pr(Z>x)=e^{-e^x}$. We prove convergence of every finite absolute moment and every mixed polynomial moment. In particular,
$$
\mathbb E K=m-\gamma_E w+o(w),\quad
\lambda\mathbb ET=m-\gamma_E w+o(w),\quad
\operatorname{Var}(K)\sim\lambda^2\operatorname{Var}(T)\sim \frac{\pi^2}6 w^2 .
\tag{Q1}
$$
The limits quantify elapsed time. Positive moments of the number of copies have a different scale.

## Generation tails

Write $p_j=\Pr(\lambda M_j\le E_j)$. Independence gives $\Pr(K\ge k)=\prod_{j< k}(1-p_j)$ and $p_j=\int_0^\infty e^{-s}(1-[1-G(s/\lambda)]^{b^j})\,ds$. For $0< g\le1$ and $x_*=-\log_b g$, uniformly in every integer $J\ge0$,
$$
\left|\sum_{j=0}^{J}\bigl[1-(1-g)^{b^j}\bigr]-(J-x_*)_+\right|\le C_b .
\tag{Q2}
$$
Below $x_*$ use $b^jg$ and a geometric sum. Above $x_*$ bound the summable deficits by $\exp(-b^jg)$. Rounding costs a constant. On $[u-L,D u]$, for any fixed $L,D>1$,
$$
-\log_b G(s/\lambda)=V(s)+O(\log\lambda),\qquad
V(s)=\frac{c\lambda^\beta}{(\log b)s^\beta}.
$$
One has $V(u)=m$, $V'(u)=-w$, and $|V'(s)|\le w$ for $s\ge u$. Also $w/\log\lambda\to\infty$.

For fixed real $x$, take $J=\lfloor m+wx\rfloor$. The part of the summed hazard integral below $u-L$, for $L>|x|+2$, is at most $C_b b^J G((u-L)/\lambda)=o(1)$ by the geometric sum. Its part beyond $2u$ is at most $(J+1)e^{-2u}=o(1)$. On the remaining interval (Q2) with $s=u+z$ yields pointwise limiting integrand $e^{-z}(x+z)_+$. For $z\ge0$ it is dominated by $C e^{-z}(1+|x|+z)$, by the derivative bound, and it is bounded on the fixed negative part. The summed hazard therefore tends to $e^x$. Splitting the single integral at $u-L$ gives $p_J=o(1)$, so the failure product yields the stated Gumbel limit for $K$. Also $p_{\lceil m\rceil}\ge c_0/w$ for large $\lambda$, since on $[u+1,u+2]$ its success integrand tends uniformly to one before the factor $e^{-s}$. Monotonicity in $j$ now yields
$$
\Pr(K\ge m+wx)\le C e^{-c_0x/2},\qquad x\ge1.
$$
For the left tail take $J=\lfloor m-wx\rfloor$, $1\le x\le u/\beta$. If $J<0$ the event is empty. Below $u+x/2$, the summed hazard is at most $C_b b^{J}G((u+x/2)/\lambda)$. Since $V(u+x/2)\ge m-wx/2$, the upper bound is $C_b e^{-c_1wx}$ for large $\lambda$, uniformly in $x$. From this clock to $D u$, for $D=3+2/\beta$, use (Q2) and $V(u)-V(u+z)\le wz$. The integral is at most $C\int_{x/2}^{\infty}(1+z)e^{-z}\,dz$. Above $D u$ it is at most $(m+1)e^{-D u}\le C e^{-x}$ throughout the stated range. The union bound gives
$$
\Pr(K\le m-wx)\le C(1+x)e^{-c_2x},\qquad x\ge1
$$
after adjusting constants. Thus the normalized generation fluctuation has all moments uniformly integrable.

## Controls for the random clock index

Let $S_j=\sum_{v< j}(E_v-1)$. For every $p>0$, the $L^{2p}$ norm of $\max_{j\le M}|S_j|$ is $O_p(\sqrt M)$. This follows for even powers at least two by expanding the centered independent sum and applying Doob's inequality, and for other powers by monotonicity of norms. The same norm of $\max_{j\le M}E_j$ is $O_p(1+\log M)$ by its union tail bound. In the event $K\le\lceil2m\rceil$ apply these maximal bounds directly. For successive dyadic bands $2^r m< K\le2^{r+1}m$, apply Cauchy–Schwarz to the appropriate maximal moment and the band probability. The right-tail bound gives a factor at most $C\exp(-c\,2^r m/w)$ on each band. Because $m/w\to\infty$, summation shows $\|S_K\|_p=O_p(\sqrt m)$ and $\|E_K\|_p=O_p(1+\log m)$. This step does not condition on $K$ as if it were independent of clocks. As $\lambda M_K\le E_K$ and both $\sqrt m/w$ and $\log m/w$ vanish, the difference $(\lambda T-K)/w$ tends to zero in every $L^p$.

Since $Z\stackrel d=\log E$ for a unit exponential $E$, its mean is $-\gamma_E$ and its variance is $\pi^2/6$ by differentiating $\Gamma(1+s)$. These facts and uniform integrability prove (Q1). For the Brownian hitting law $G(t)=\operatorname{erfc}(L/\sqrt{4Dt})$, one has $\beta=1,c=L^2/(4D)$, so (Q1) gives the time correction $-\gamma_E e^u/\lambda$ with the implicit center above.

The global branching model and exact finite-rate mean formulas are due to Pal, Eliazar and Reuveni. The Gumbel distributional window in this model can be proved by the fixed-window hazard calculation above. The new uniform left-tail estimate and random-index moments extend it to expectation and variance at the fluctuation scale. Linn and Lawley obtain distribution and moment limits for frequent resetting of fixed-size attempts, whose exponential time limit is a different regime. [Pal–Eliazar–Reuveni, Physical Review Letters, DOI 10.1103/PhysRevLett.122.020602](https://arxiv.org/abs/1807.09363v3) [Linn–Lawley, Physical Review E, DOI 10.1103/PhysRevE.108.024114](https://www.math.utah.edu/~lawley/23-5.pdf)

# Computational diagnostics and limitations

The accompanying deterministic program exhaustively compares the exact convex-hazard formula in Theorem O3 with dynamic optimization over all admissible integer-grid duration partitions. It checks 648 parameter combinations, using integer arithmetic for polynomial hazards, and separately compares 30 numerical evaluations of the uncapped reliability saddle formula in Theorem O4 with dense-grid maximization. Exact equality in the integer cases tests a finite discretization of the schedule argument; the proof supplies the continuum and arbitrary-hazard statement.

The simulation program samples the generation minimum directly, without materializing exponentially many copies. The source gives fixed seeds. Parameters and outputs for eight finite-rate experiments with 12,000 paths each are recorded in the results JSON; the reproduction manifest records package versions, seed assignments, exact file hashes, and the same-environment rerun comparison. There are no censored trajectories in the recorded run. Finite-rate discrepancies remain visible, particularly when the nominal asymptotic generation scale is small or an endpoint window is narrow. These are floating-point diagnostics, not error-certified approximations or evidence of uniform convergence rates. They do not replace the infinite-dimensional arguments, establish a sharp finite-rate iid optimum, or certify an asymptotic result from a finite grid.

The present theorems do not cover independent local clocks, random reproduction, rate-dependent branching factors, general cost models, or arbitrary observation of a cohort's internal progress in the exact-horizon theorem. The asymptotic lower bound only uses the earliest possible cohort launch times and therefore has the broader applicability stated in Part O. The stronger Volterra nonexistence conjecture remains unresolved. Formal proof-assistant verification and external peer review are not supplied here.

# References

- **[P19]** A. Pal, I. Eliazar and S. Reuveni, *First Passage under Restart with Branching*, Physical Review Letters **122**, 020602 (2019). DOI: [10.1103/PhysRevLett.122.020602](https://doi.org/10.1103/PhysRevLett.122.020602). [Author manuscript and supplement](https://arxiv.org/abs/1807.09363v3).
- **[PR17]** A. Pal and S. Reuveni, *First Passage under Restart*, Physical Review Letters **118**, 030603 (2017). DOI: [10.1103/PhysRevLett.118.030603](https://doi.org/10.1103/PhysRevLett.118.030603). [Author manuscript](https://arxiv.org/abs/1607.06048).
- **[LL23]** S. Linn and S. D. Lawley, *First passage times under frequent stochastic resetting*, Physical Review E **108**, 024114 (2023). DOI: [10.1103/PhysRevE.108.024114](https://doi.org/10.1103/PhysRevE.108.024114). [Author manuscript](https://arxiv.org/abs/2302.05409v2).
- **[V20]** M. Vidmar, *On laws exhibiting universal ordering under stochastic restart*, Communications in Statistics—Theory and Methods **51**(5), 1290–1305 (2022; online 2020). DOI: [10.1080/03610926.2020.1759640](https://doi.org/10.1080/03610926.2020.1759640). [Author manuscript](https://arxiv.org/abs/1904.10495v3).
- **[E17]** I. Eliazar, *Branching Search*, EPL **120**, 60008 (volume year 2017; online 2018). DOI: [10.1209/0295-5075/120/60008](https://doi.org/10.1209/0295-5075/120/60008). Complete text unavailable; used only within the stated access limit.
- **[NG16]** A. Nagar and S. Gupta, *Diffusion with stochastic resetting at power-law times*, Physical Review E **93**, 060102(R) (2016). DOI: [10.1103/PhysRevE.93.060102](https://doi.org/10.1103/PhysRevE.93.060102).
- **[L16]** J.-H. Lorenz, *Completion Probabilities and Parallel Restart Strategies under an Imposed Deadline*, PLOS ONE **11**(10), e0164605 (2016). DOI: [10.1371/journal.pone.0164605](https://doi.org/10.1371/journal.pone.0164605).
- **[B20]** S. Belan, *Median and mode in first passage under restart*, Physical Review Research **2**, 013243 (2020). DOI: [10.1103/PhysRevResearch.2.013243](https://doi.org/10.1103/PhysRevResearch.2.013243).
- **[L21]** J.-H. Lorenz, *Restart Strategies in a Continuous Setting*, Theory of Computing Systems **65**, 1143–1164 (2021). DOI: [10.1007/s00224-021-10041-0](https://doi.org/10.1007/s00224-021-10041-0).
- **[M23]** B. Meerson, *Geometrical optics of first-passage functionals of random acceleration*, Physical Review E **107**, 064122 (2023). DOI: [10.1103/PhysRevE.107.064122](https://doi.org/10.1103/PhysRevE.107.064122). [Author manuscript](https://arxiv.org/abs/2302.04029v3).
- **[Bo75]** C. Borell, *The Brunn-Minkowski inequality in Gauss space*, Inventiones Mathematicae **30**, 207–216 (1975). DOI: [10.1007/BF01425510](https://doi.org/10.1007/BF01425510).
- **[S20]** P. Singh, *Random acceleration process under stochastic resetting*, Journal of Physics A: Mathematical and Theoretical **53**, 405005 (2020). DOI: [10.1088/1751-8121/abaf2d](https://doi.org/10.1088/1751-8121/abaf2d). [Author manuscript](https://arxiv.org/abs/2007.05576).
- **[KH26]** A. Kumar and J. Holehouse, *Branching under First-Passage Resetting* (2026). [arXiv:2605.16693](https://arxiv.org/abs/2605.16693). Used only to distinguish its first-passage-triggered population mechanism.
