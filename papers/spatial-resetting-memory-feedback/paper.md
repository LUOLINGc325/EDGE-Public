# Memory and feedback in spatial resetting with a hidden target

For readers in statistical physics, stochastic processes and search theory.

## 摘要

A target is drawn once. A Brownian searcher may relocate after each unsuccessful excursion at a time cost $\tau$. We optimize both where to start and when to leave. For any prior and any number $K$ of persistent controller states, a two-term bound gives the optimal mean time, up to universal factors, directly from ranked spatial masses. Some priors give infinite mean for every finite controller and finite mean with a counter. In the small-cost limit we give an exact variational constant for every fixed $K$. It factors into a spatial allocation problem common to three observation models and a clock-dependent multiplier. The reduction allows a failed path to choose the next state and requires no bound on the intended excursion duration. On a uniform interval every fixed finite memory has the same leading cost. A controller needs order one state per diffusion length to beat that cost by a fixed amount within an explicit range. Below this threshold, even a diverging number of states has a computable limit. A related state scale applies to renewed self-similar motion. The separation persists for smooth strictly log-concave targets.

## 精确命题

Let $D>0$ and $\tau>0$. For a fixed hidden $X$ of known law on the line, minimize the expected time to first contact over repeated Brownian excursions of variance rate $2D$, with an inactive time $\tau$ per failure. Initial positions can be randomized, the clock can react to the entire path, and a controller can keep $K$ states across excursions. We ask which laws allow finite mean, the dependence on $K$ at fixed cost, and the sharp leading cost as $\tau$ decreases to zero. Theorems 1–5 give the answers under the respective assumptions below. In particular, for $D=1$ and a uniform target on $[0,1]$, the infimum divided by $\sqrt{\tau}$ tends to $\sqrt{2/3}$ for each fixed $K$, whereas unrestricted memory gives a limsup at most $1/\sqrt{2}$.

## 正文

### 1. From random reset locations to remembered exploration

Why remember an unsuccessful trajectory if the controller can choose its entire spatial reset distribution? A failed excursion rules out a random interval. Carrying its endpoint forward requires spatial precision. Keeping a few modes of operation is a different resource. We quantify the distinction with the same relocation cost and target prior across the clock and memory classes.

For a Poisson clock of rate $r$ and iid starts $\mu$, let $\alpha=\sqrt{r/D}$ and $u(x)=\int e^{-\alpha|x-z|}\mu(dz)$. Laplace transformation of the Brownian hitting time gives conditional mean $(1/u(x)-1)(1/r+\tau)$. Starting first at zero changes this to $(1-e^{-\alpha|x|})(1/r+\tau)/u(x)$. Indeed the mean active length of an attempt with success probability $p$ is $(1-p)/r$, by exponential survival. These formulas link both initial conventions to the same optimization over Laplace mixtures. The fixed-rate classification of optimal Laplace mixtures is a separate problem. The results below are self-contained and neither reprove nor count that classification. For $K=1$ in P, (3) gives the sharp small-cost asymptotic for joint optimization over the rate and every spatial measure with either initial convention. Even when the first rate must agree with later rates, the lower bound allows a freer first clock and the recovery can take the common mean $\tau$.

Evans and Majumdar [1, Eqs. 46–56] give the zero-overhead formulas and square-root stationary-density prescription subject to realizability. Snider [2] gives the square-root principle for local independent guesses. In the long-chain model of Coppey et al. [3], equality of mean active and inactive times already arises for exponential attempts. Refractory periods and the associated mean time calculation occur in [4]. The sharp-restart inequality of Pal and Reuveni [5] compares independent restarts of a given task. Pointwise optimization at known $x$ cannot be commuted with averaging over one unknown $X$. Evans and Ray [6, Eqs. 2, 16–17] vary the waiting law for a fixed reset site, constructing conjugate targets by stationarity and testing minima in restricted families. Keidar et al. [7] allow adaptive restart with correlated search and reset times. García-Valladares et al. [8] study a spatial rate on a bounded domain with return to one point. Our parameter is persistent memory under freely designed destinations. We also change the information used within a cycle. A gain from changing both the feasible destinations and the time cost would give no contradiction to [6].

Two mathematical inputs deserve separate credit. The optimal expected span of a stopped Brownian path and the stopping rule attaining it are due to Dubins, Gilat and Meilijson [9]. The decreasing-mass order and the independently randomized square-root guess are classical endpoints of guessing theory [10,11]. Indeed iid guesses with probabilities $r_i$ cost $\sum_i p_i/r_i\ge(\sum_i\sqrt{p_i})^2$ by Cauchy, with equality at normalized square-root weights when summable. The intermediate finite-state bound below permits each action to scan a continuum, with its cost censored by success. Its upper construction also works for discrete guesses. The sharp limit requires controlling how a hit is correlated with the proposed memory transition.

Returning to a remembered frontier has a direct precedent. Majumdar, Sabhapandit and Schehr [12] treat a lattice walk with probabilistic resetting to its running maximum and discuss returns to explored boundaries. Also, exponential detection as a function of accumulated effort is classical search theory [13]. Here we derive a finite-state allocation problem of that form from optimally stopped Brownian excursions. The memory comparison is against the optimum for every fixed state budget, and we account for the spatial resolution and the time lost on relocation.

### 2. Experiments and notation

Within each active excursion the particle starts at $Z$ and follows $Z+\sqrt{2D}W_t$ for a new standard Brownian motion $W$. A finite hit at time zero or on the stopping boundary counts. There is no sensing during dead time or relocation. A state specifies a joint randomized experiment on a path run without a target. It selects $Z$ before the new Brownian increments, a nonanticipating stopping time $T\in[0,\infty]$, and a proposed next state $J$ using information up to $T$. On $T=\infty$ assign an arbitrary proposal for analysis. For a target at $x$ let $H_x$ be the first hitting time in that path. If $H_x\le T$ with $H_x$ finite the experiment ends at $H_x$. On $H_x=T=\infty$ there is no completion. On $T < H_x$ pay $T+\tau$ and follow $J$. Fresh randomization is independent of the target and the past. This representation includes rules using the absence of a hit up to the current time. All kernels are measurable.

The target and all fresh randomness are independent. A $K$-state controller uses a fixed kernel per state and an initial distribution. It receives no additional cycle counter, absolute clock, previous position or retained random seed. Within-cycle observations and computation are unrestricted. Unrestricted memory can use all earlier paths. Write $V_K$ and $V_{\mathrm{hist}}$ for the infima of mean physical time, with noncompletion assigned infinite time. We use $V+\tau$ to charge exactly one overhead per started attempt. The first position is chosen by the controller unless explicitly fixed.

The feedback class F is as above. In class O the duration is sampled before motion, jointly with the start. Class P uses an exponential duration independent of the starting point and the Brownian increments, with a state-specific rate. In all three classes the state update may use the entire failed path. The number of states counts persistent information only. An arbitrary prior and the design of a kernel are freely available to the controller.

### 3. Results

**Theorem 1 (all costs and priors).** Divide the line into half-open cells of length $\sqrt{D\tau}$. Sort their positive masses in decreasing order $p_1,p_2,\ldots$ and append zeros for finite lists. Put

$$
R=\sum_i i p_i,\qquad B=\sum_i\sqrt{p_i}.
$$

Uniformly over the law, $K\ge1$, $D$ and $\tau$, in each of F, O and P,

$$
V_K+\tau\asymp\tau(R+B^2/K),\qquad
V_{\mathrm{hist}}+\tau\asymp\tau R. \tag{1}
$$

The constants are absolute. Infinite sums give exact impossibility criteria. In particular, changing a finite state budget can change the rate without changing finiteness. No regularity or moment of the target is required. The grid here and below is anchored at zero.

**Theorem 2 (sharp allocation limit).** Suppose $X$ has density $q$ and $\sum_{k\in\mathbb Z}\sqrt{\int_k^{k+1}q} < \infty$. For nonnegative integrable rates $b_i(x)$ with $\int b_i\le1$, any finite conservative generator $Q$ on $K$ states, and any initial law for its chain $Y$, define

$$
F_K(q)=\inf_{b,Q,Y_0}\int q(x)\int_0^\infty
 {\mathbb E}\exp\left(-\int_0^t b_{Y_v}(x)\,dv\right)dt\,dx . \tag{2}
$$

The infimum ranges over initial laws as well as the listed functions and matrices. With $c_{\mathrm{P}}=1,\ c_{\mathrm{O}}=\sqrt{\pi}/2,\ c_{\mathrm{F}}=\sqrt{2/3}$,

$$
\frac{V_K}{\sqrt{\tau/D}}=c_{\mathrm{class}} F_K(q)+o(1) \tag{3}
$$

for each fixed $K$. The lower bound with additive $o(1)$ still holds for $K^9\sqrt{\tau}\to0$ at fixed $D$. The same statements hold with a compulsory first excursion from zero followed by the $K$ states; the first proposal may use its observed path. Here $F_1=(\int\sqrt q)^2$. For each fixed $K$, the optimal feedback time is asymptotically $2\sqrt{2/(3\pi)}$ times the infimum over all open-loop clocks jointly selected with the start.

**Theorem 3 (strict memory separation).** For a uniform target on $[0,1]$, $F_K=1$ for every finite $K$. In class F a grid of $O((D\tau)^{-1/2})$ states suffices to beat the fixed-$K$ constant. In fact for any fixed $0 < e < \sqrt2$ a controller with at most $1+\lceil1/(e\sqrt{D\tau})\rceil$ states has

$$
\limsup_{\tau\downarrow0}\frac{\mathbb E[\text{time}]}{\sqrt{\tau/D}}
 \le\frac1{\sqrt2-e}. \tag{4}
$$

The unrounded rule has limsup at most $1/\sqrt2$. More generally, for every even nonincreasing-on-the-positive-axis density in Theorem 2 with finite first moment, all fixed-$K$ feedback constants are at least $4\sqrt{2/3}\,\mathbb E|X|$. A history controller achieves at most $2\sqrt2\,\mathbb E|X|$ on this scale. This includes the centered Gaussian and all even strictly log-concave superlinearly confined densities. No assertion of a sharp unrestricted-memory constant is needed.

### 4. Proof of Theorem 1

Rescale to $D=\tau=1$. For a state let $h(x)=\Pr(H_x\le T)$ and $a(x)=\mathbb E(T\wedge H_x)$. The expected span of any stopped Brownian trajectory of finite mean duration $m$ is at most $\sqrt{6m}$ by [9], valid also after conditioning on the start and initial randomization and using Jensen. The number of unit cells touched by a continuous path is at most two plus its span.

**A single-state bound.** Take finitely many points separated by at least one. Among those with $a(x)\le t$ take the outermost $l,r$ if there are any. Set $U=(T\wedge H_l)\vee(T\wedge H_r)$. This stopping time has mean at most $2t$. Every selected point hit by $T$ has been hit by $U$: either $U=T$ or both extremes have been reached. Consequently

$$
\sum_{a(x)\le t}h(x)\le1+\sqrt{12t},\qquad
\sum_x\frac{h(x)}{1+a(x)}
 \le \int_0^\infty\frac{1+\sqrt{12t}}{(1+t)^2}dt
 =1+\pi\sqrt{12}/2. \tag{5}
$$

Infinite denominators contribute zero. Take approximate suprema within each of finitely many even cells and then odd cells. The sum over all cells of the within-cell suprema of this ratio is bounded by twice the last constant. This step controls clocks with even infinite intended mean.

Given a fixed $x$ with finite mean time, let $n_i(x)$ be expected numbers of visits. Success occurs once. By conditional expectation and summation the two sums $\sum n_i h_i$ and $\sum n_i(1+a_i)$ equal one and the conditional mean plus one, respectively, ignoring unvisited states. The reciprocal of that mean plus one is at most $\sum_i h_i/(1+a_i)$. This also holds at infinite mean. Using the cell suprema of the right side as $d_j$ yields the lower bound $\sum p_j/d_j\ge B^2/\sum d_j$ by finite truncation. Thus $B^2/K$ is necessary.

**A history bound.** Simulate the controller on perpetual failure through time $t$. There are at most $1+\lfloor t\rfloor$ starts. Sum conditional span estimates for the durations cut at the horizon, using Cauchy and total active time at most $t$. The expected number of cells touched is at most $2(1+t)+\sqrt{6t(1+t)}\le5(1+t)$. Until a hit the simulation and actual controller coincide. Writing $L(v)$ for the linearly interpolated cumulative mass of the first $v$ ranked cells, concavity gives success probability by $t$ at most $L(5(1+t))$. Integrating the complementary tail and using $\int_0^\infty(1-L(v))dv=R-1/2$ proves the rank bound after adding one and using $V+1\ge1$.

**Constructing the controller.** An attempt at a selected cell starts at its center and uses an exponential time of mean one. Every point there is found with probability at least $d=\exp(-1/2)$. The charged mean per started attempt is at most two. It suffices to bound the expected number of attempts. Group ranks $[2^j,2^{j+1})$ into nonempty packets $j$, truncating at the support end. The packet weight $a_j$ in this paragraph is the sum of square roots of its masses. Thus $\sum a_j=B$ and $\sum a_j^2\le R$ by Cauchy.

If $B < \infty$, put consecutive packets in blocks by the bins of width $B/K$ containing their cumulative weight **before** each packet, skipping empty bins. There are at most $K$ blocks. If $A_l$ denotes block weight, all but its last packet sum to at most $B/K$, with the same bound on the whole block if it has no last packet. Hence

$$
\sum_l A_l^2\le2 B^2/K+2R. \tag{6}
$$

Use a persistent state per block starting with the first. At state $m$, with probability one half select a uniform cell among ranks through its endpoint $N_m$. For an infinite last block use the other branch always. In that branch select a block $l\le m$ with weights $2^{-(m-l)}$ normalized to sum one, then a cell $i$ in it with probability $\sqrt{p_i}/A_l$. After failure independently advance one state with probability $d/(8N_m)$ unless already last. For an already included target the uniform branch alone gives success probability at least $d/(2N_m)$ when advancing is possible. Thus the probability of advancing before success is at most $1/4$.

For a target in block $l$, the expected number of attempts before its inclusion is at most $\sum_{m < l}8N_m/d=O(i)$ since earlier endpoints are distinct dyadic ends. Conditional on reaching $m\ge l$, attempts there have mean count at most $4\cdot2^{m-l} A_l/(d\sqrt{p_i})$. Multiplying by $4^{-(m-l)}$ and summing gives $O(A_l/\sqrt{p_i})$. Averaging and using (6) proves the upper bound. For unrestricted memory use one packet per block, even if $B$ is infinite. Each packet is finite, and the same argument uses $\sum a_j^2\le R$. This completes (1).

For example, put masses proportional to $i^{-2}(\log(i+1))^{-3/2}$ in consecutive cells. The rank mean is finite and $B$ is infinite by the integral test. For masses proportional to $i^{-2}$ up to $N$, the time in (1), in overhead units, is of order $\log N+(\log N)^2/K$ for $N\ge2$. These examples also work with densities uniform inside each cell.

The discrete problem of guessing one fixed symbol with unit cost obeys the same two bounds for arbitrary countable priors and stationary finite-state randomized guessers. Indeed the row sum in (5) is then at most one by summing guessing probabilities, at most $n$ symbols can be tested in $n$ guesses, and the construction has $d=1$. This is a reduction in both bounds, without assigning the guesser an uncounted step index.

### 5. Proof of Theorem 2: uniform reduction over clocks

Write $\delta=\sqrt{\tau}$ and $\lambda=\sqrt D/c_{\mathrm{class}}$. Budget $\lambda$ instead of one in (2) divides the infimum by $\lambda$, by scaling all rates including $Q$. We work in time units $\delta$. The unit-cell assumption gives $S=\int\sqrt q < \infty$. Cauchy and the choice $b=\sqrt q/S$ prove the stated $F_1$ and give $F_K\le S^2$. Two issues in the lower bound are atypical long attempts and correlations between hits and updates.

**Truncation.** For a single state use $s=\delta^{8/9}$, $U=T\wedge s$, $m=\mathbb EU$, $a_0=\tau+m$, $r_0=\delta/a_0$. The last quantity is a normalization. With span $L_U$ and early-hit probability $h^s(x)=\Pr(H_x\le U)$, on any compact interval $I$ we have

$$
\int_I h\le\mathbb E L_U+|I|m/s,\qquad
a(x)+\tau\ge a_0-d(x),\quad d(x)=\mathbb E(U-H_x)_+ .
$$

Indeed late hits require $T>s$. By Tonelli and Cauchy,

$$
\int d\le\mathbb E[U L_U]\le C_D\sqrt{s}\,m .
\tag{7}
$$

Here $\mathbb E L_U^2\le32Dm$ by the stopped $L^2$ maximal inequality, and $\mathbb E U^2\le sm$. Thus the relative cost error is small off a short set even for $\mathbb ET=\infty$.

In F, $\mathbb E L_U\le\sqrt{6Dm}$. In O, conditioning on the planned duration gives $4\sqrt{D/\pi}\,\mathbb E\sqrt U\le4\sqrt{Dm/\pi}$ by reflection. Both constants are attained at mean duration $\tau$ without truncation. In O take $T=\tau$. In F stop the first time both distances to the running minimum and maximum are at least $\sqrt{2D\tau/3}$, as in [9]. In P with intended mean $l$, the full expected span is $2\sqrt{Dl}$ by the exponential hitting transform. If $l\le\sqrt{s\tau}$ then $m=l(1-e^{-s/l})=(1-o(1))l$ uniformly. Otherwise $m\ge(1-o(1))\sqrt{s\tau}$ by monotonicity, so $r_0\mathbb E L_U=O(\delta/\sqrt m)=o(1)$. Mean $\tau$ attains the full-span P constant. Since $\delta\sqrt m/(\tau+m)\le1/2$, uniformly in the state and policy,

$$
\int_I r_0 h\le\lambda+o(1),\qquad
\int_I h^s\le C_D\sqrt s . \tag{8}
$$

**Separating state updates from absorption.** Restore indices and write $P_{ij}=\Pr_i(J=j)$, $H_{ij}(x)=\Pr_i(J=j,H_x\le T)$, $h=H\mathbf1$, $A=\operatorname{diag}(r_i)$ with $r_i=\delta/(\tau+m_i)$. Put $Q=A(P-I_K)$ and $b_i=r_i h_i$. Here $I_K$ denotes the identity. For fixed $\rho>0$ compare

$$
v=(\rho I_K-Q+AH)^{-1}\mathbf1,\qquad
w=(\rho I_K-Q+\operatorname{diag} b)^{-1}\mathbf1. \tag{9}
$$

Both inverses are nonnegative with row sums at most $1/\rho$, by integrating killed-chain semigroups. The first equation reads $v_i=(1/r_i+\sum_j(P-H)_{ij}v_j)/(1+\rho/r_i)$. Where $d_i(x)\le\epsilon(\tau+m_i)$ for every state, the true expected charged time divided by $\delta$ from each state is at least $(1-\epsilon)v_i$. This follows by summing the visit costs without discount, also for infinite time. By (7) the excluded length is at most $C_D K\sqrt s/\epsilon$.

For any initial row $\pi$ let $\eta=\pi(\rho I_K-Q+AH)^{-1}$. Then $\eta\mathbf1\le1/\rho$, $\eta b\le1$ and $\eta Q=\rho\eta+\eta AH-\pi$. Since $Qw=(\rho+b)w-\mathbf1$ componentwise,

$$
\sum_{ij}\eta_i r_i P_{ij}(w_j-w_i)^2
=\eta Q(w^2)-2\eta(w Qw)\le 4/\rho^2 . \tag{10}
$$

Products of vectors and squares here are entrywise. Use $\eta AH\mathbf1\le1$, $0\le w_i\le1/\rho$ and $Qw\ge-\mathbf1$. Subtracting the systems bounds $|\pi(v-w)|$ by $\sum_{ij}\eta_i r_i H_{ij}|w_i-w_j|$.

Split $H$ into hits through $U$ and later hits. The latter contribute at most $\delta/(s\rho^2)$ pointwise. Call edges with $P_{ij} < \gamma$ rare. In each row the probability of proposing any rare edge is at most $K\gamma$. The integral over $I$ of that row's early-hit probability on rare edges is bounded by $\mathbb E[L_U\mathbf1_{\mathrm{rare}}]\le C_D\sqrt{m_i K\gamma}$. Multiplying by $r_i$ and summing gives integrated error at most $C_{D,\rho} K^{3/2}\sqrt\gamma$. On remaining edges, outside a set of length at most $C_D K\sqrt s/(\epsilon\gamma)$ by (8), each early-hit entry is at most $\epsilon P_{ij}$. Cauchy, (10) and $\eta b\le1$ bound this contribution by $2\sqrt{\epsilon}/\rho$. The bounds hold simultaneously for all initial rows.

Take $\gamma=\delta^{1/3}$. If $K^9\delta\to0$, both $K^{3/2}\sqrt\gamma$ and $K\sqrt s/\gamma$ vanish. Keep $\epsilon$ fixed and then let it decrease. Since $v,w$ are bounded, convergence of errors in measure on $I$ suffices for integration against any fixed density there, even unbounded. Thus the normalized mean charged time is at least $\int_I q\,\pi w-o(1)$ uniformly over controllers at fixed $\rho,I$. This argument includes arbitrarily fast proposed switching.

**Removing the discount.** Write $u_I=\int_{I^c}\sqrt q$. Use rates $b_i+\rho$ on $I$, replace all rates off $I$ by $\sqrt q$, and retain $Q$. The undiscounted objective is $\int_I q\,\pi w+u_I$ by first-step conditioning, since off $I$ the killing rate is state independent. The new budget per row is at most $\lambda+o(1)+\rho|I|+u_I$ by (8). Scaling bounds this objective below by $F_K/(\lambda+o(1)+\rho|I|+u_I)$ with a nonnegative error in the budget. Let $\rho$ decrease at fixed $I$, then exhaust the line. The bound $F_K\le S^2$ justifies this order even for varying $K$.

For a compulsory initial excursion consider only policies with mean time $O(\delta)$, sufficient by the construction below. For its own $m$, (7) gives $\int q d=o(m+\tau)$ uniformly by truncating $q$ at a large constant and using $d\le m$ on the remainder. Thus $m=O(\delta)$ and its average success probability vanishes by (8) for early hits and $m/s=o(1)$, first on compact sets. Use as initial row the distribution of its proposal on the target-free path. Removing proposals censored by success costs at most the average success probability divided by $\rho$ in the discounted bound. Drop its nonnegative active cost.

**Recovery for fixed $K$.** Take a chain and rates with row budgets $\lambda$ near the infimum. Fill unused budget and mix a fraction $\xi\in(0,1)$ of every intensity with $\lambda\sqrt q/S$, scaling $Q$ by $1-\xi$. This increases the objective by at most a factor $1/(1-\xi)$ by time scaling and monotonicity. Call the resulting full-budget rates $b_i$ and generator $Q$. Use start density $b_i/\lambda$ and the attaining clock above independently of the start, with the allowed feedback in F.

The function of starting displacement giving hit probability has integral $2\delta\lambda$ by the expected span. It is a fixed symmetric nonincreasing kernel in absolute displacement rescaled in space by $\delta$. Thus the hit probabilities $h_i$ for these launches satisfy $h_i/(2\delta)\to b_i$ almost everywhere by the approximate identity theorem at Lebesgue points. To protect rough tails, replace a fraction $\zeta\in(0,1)$ of each launch law by the same discrete distribution. On the grid of width $l=\sqrt{D\tau}$ give each cell center mass $\sqrt{p_j}/B$ using the actual cell masses. Every such launch hits any target in its cell with probability bounded below by a positive constant for all three clocks by Brownian scaling. In F the span at stopping is at least $2\sqrt{2/3}\,l$. At least one side of the starting point has therefore been explored to distance $\sqrt{2/3}\,l$. By reflection symmetry the probability of reaching this distance on any prescribed side is at least $1/2$. This suffices because the center-to-target distance is at most $l/2$. Propose transitions independently with matrix $I_K+2\delta(1-\zeta)Q$, stochastic for small $\delta$.

The normalized cost is bounded above by assigning $2\delta$ per started attempt in expectation, since success shortens the duration. Ignoring protective successes further increases this bound. With the remaining successes its linear system has right side $\mathbf1$ and matrix

$$
-(1-\zeta)Q+
\operatorname{diag}\left(\frac{(1-\zeta)h_i}{2\delta}\right)
(I_K+2\delta(1-\zeta)Q).
$$

At almost every point with $q>0$ the limit is invertible since all limiting intensities are positive there. Hence the pointwise limsup is bounded by the chosen conditional objective divided by $1-\zeta$.

For uniform integrability the true normalized conditional cost on cell $j$ is at most $C\delta B/(\zeta\sqrt{p_j})$. Its integral on a measurable set $E$ against $q$ is at most

$$
(C/\zeta)\delta B\sum_j\sqrt{\int_{E\cap{\mathrm{cell}}_j}q}.
$$

For $l\le1$, the sum multiplied by $\sqrt l$ is bounded by $\sqrt3\sum_k\sqrt{\int_{E\cap[k,k+1)}q}$ by splitting at integers and Cauchy. Apply this also to $B$ with $E=\mathbb R$. The unit-cell assumption gives uniform integrability by controlling the tail of the series and then finitely many terms. Integrate the limsup, let $\xi,\zeta$ decrease to zero and approach the infimum. A compulsory first start can use a duration of mean $\tau$ and then the prescribed initial distribution, adding at most $2\delta$ in normalized units. Finally the extra charge $\tau$ vanishes on this scale. This proves (3).

### 6. Proof of Theorem 3 and a one-bit comparison

For a chain path in (2) the cumulative intensity $u(x)=\int_0^t b_{Y_v}(x)dv$ has integral at most $t$. On a set of length $L>0$, Jensen gives $\int e^{-u}\ge L e^{-t/L}$ with integration on that set. Apply this to each superlevel set of $q$, then integrate in level, time and path. Tonelli gives

$$
F_K(q)\ge\int_0^\infty |\{q>y\}|^2dy
=\iint\min(q(x),q(z))\,dx\,dz . \tag{11}
$$

For the uniform interval of length one this equals $F_1=1$. For even decreasing densities it equals $4\mathbb E|X|$ by integrating $|x|$ over centered level intervals. For example a centered Gaussian with standard deviation $\sigma$ has $F_1=\sqrt{8\pi}\,\sigma$.

For a one-sided search start at zero. Stop each excursion on the first drawdown $b=\sqrt{2D\tau}$ from its running maximum. The terminal maximum $M$ relative to the start is exponential of mean $b$. Indeed the chance of attaining the next increment $a < b$ from a record before drawdown lies between $(b-a)/b$ and $b/(b+a)$ by the fixed lower barriers at $a-b$ and $-b$. Multiply for increments $a=x/n$ using the strong Markov property and let $n\to\infty$. Drawdown time has mean $b^2/(2D)=\tau$: the reflected distance from the maximum squared minus $2Dt$ is a martingale up to drawdown by Itô's formula, with zero reflection term. Stopping first at bounded times proves integrability and then equality.

Restart at the latest maximum rounded down to a grid of spacing $h=e\sqrt{D\tau}$. Before contact all starts lie in $[0,1)$ in the unit experiment. Any proposal outside this range is mapped to zero by the finite controller, since a hit has already occurred in that case. For the count bound only, extend the grid beyond the target without this remapping. The grid increments on that auxiliary path are iid $h\lfloor M/h\rfloor$ of mean at least $b-h$. Running until the grid reaches or passes $x$ dominates the required number of cycles. This index has finite mean by positive probability of a grid step. Its expected overshoot is at most $h+b$ by exponential memorylessness at the grid level rounding $x$ up. Wald's identity bounds the expected cycle count by $(x+h+b)/(b-h)$. Each started cycle costs at most $2\tau$ in conditional mean. Averaging gives (4). Without rounding the mean count is $1+x/b$ for $x>0$.

More precisely for $x=nh+r>0$ with $0\le r < h$ the actual mean count is
$N(x)=\exp(r/b)+n(\exp(h/b)-1)$. To verify, put $z=\exp(-h/b)$ and $u=\exp(-r/b)$. For $n=0,r>0$ the count is geometric of mean $1/u$. For $n\ge1$, conditioning on the first maximum gives

$$
N(nh+r)=1+\sum_{k=0}^{n-1}(1-z)z^k N((n-k)h+r)
+z^n(1-u)N(r),
$$

where the last term vanishes at $r=0$. Substitution sums the geometric series and the coefficient on the unknown after rearranging is $z>0$. At first contact the particle is at a new maximum, so the unused part of that excursion has conditional mean $\tau$ by the strong Markov property. The physical mean is exactly $2\tau(N(x)-1)$ after also removing the final charge. Thus the uniform average's normalized limit is $(\exp(e/\sqrt2)-1)/e$. Letting $e$ decrease proves that taking the infimum over finite controllers before the small-cost limit gives a strictly smaller upper limit than taking the limits in reverse order.

For even targets alternate right and left excursions, retaining separate outward maxima and starting each time at that side's prior frontier. Ignore hits on the opposite side for an upper bound. For $x\ne0$ the expected count is at most $2(1+|x|/b)$. This proves the history assertion.

**Two states.** Unless $q$ is constant on its positive set up to null sets, $F_2 < F_1$. Put $f=\sqrt q/S$ in the second state with no exit. Start in the first, switch irreversibly at rate $a>0$, and use intensity $f+t g$ there. The conditional objective on the positive set is $(1+a/f)/(f+t g+a)$. At $t=0$ the derivative after averaging is $-S^2\int g f/(f+a)$. Choose two finite positive-measure sets with separated $f$ values bounded above and away from zero. Take $g$ as the normalized indicator of the higher set minus that of the lower one. Differentiation on these sets is dominated, the derivative is negative and feasibility holds for small positive $t$. The single extra state exploits prior heterogeneity.

### 7. The sharp state scale

The sufficient growth condition in the resolvent proof can be removed all the way to the spatial resolution of one excursion. A different argument is needed because individual transition errors accumulate across a growing alphabet.

**Theorem 4.** Under Theorem 2's density assumption, (3) holds for **every** $K=K(\tau)$ with $K\sqrt{D\tau}\to0$. When also $K\to\infty$, replace $F_K(q)$ there by

$$
G(q)=\int_0^\infty L_q(t)\,dt,\qquad
L_q(t)=\inf_{u\ge0,\ \int u\le t}\int q(x)e^{-u(x)}\,dx . \tag{12}
$$

For the uniform unit interval let $K_a(\tau)$ be the minimum number of feedback states needed to have mean time below $a\sqrt{\tau/D}$. For every fixed $1/\sqrt2 < a < \sqrt{2/3}$,

$$
K_a(\tau)=\Theta_a((D\tau)^{-1/2}) . \tag{13}
$$

Thus the threshold in bits is $\tfrac12\log_2(1/(D\tau))+O_a(1)$ in unit-interval coordinates. This counts retained information, not the numerical precision of fixed design parameters.

**The deterministic allocation and its approximation.** The functional in (12) is the classical exponential-effort problem [13,14]. For $t>0$ take $u_t=\log_+(q/c_t)$, zero where $q=0$, with $\int u_t=t$. The integral is continuous in $c>0$ by domination locally by $2q/c$, decreases strictly wherever positive, and runs from infinity to zero. Pointwise minimization of $q e^{-u}+c_t u$ gives $L_q(t)=\int\min(q,c_t)$. Here $\log_+(z)=\max(0,\log z)$ for positive $z$. Put $u_0=0$. These allocations increase pointwise with $t$ and $L_q$ is continuous, including at zero by dominated convergence. Pathwise cumulative intensities in (2) give $F_K\ge G$.

In fact $F_K\downarrow G$. Fix a finite horizon $T_0$ and partition it into equal lengths $\Delta$. Use the successive intensities $(u_{j\Delta}-u_{(j-1)\Delta})/\Delta$ on those segments. Each integrates to one. After $T_0$ use $\sqrt q/S$. On each segment survival lies between the optimum values at its endpoints after integration over $q$. Hence the integrated cost up to $T_0$ tends to $\int_0^{T_0}L_q(t)dt$ as the mesh vanishes. The tail is $S\int\sqrt q\,e^{-u_{T_0}}$, tending to zero as $T_0\to\infty$. For fixed partition, replace each segment by $n$ consecutive exponential stages of rate $n/\Delta$ with the same intensity, then switch to the final state. The random segment lengths converge jointly in probability to the prescribed lengths. The cost before the final state is bounded by their sum with uniformly bounded second moment. The residual cost is bounded by $S^2$. For almost every $x$ all finitely many intensities are finite and the integrated survival to the last switch is continuous in the lengths. Truncate the lengths at a common bound, apply dominated convergence and then uniform integrability. This proves approximation by finite chains. For any diverging $K(\tau)$ the upper bound $G/\lambda$ in units $\delta$ follows by first using any fixed finite approximation in Theorem 2.

**A uniform lower bound by pre-sampling.** Fix a horizon $t\delta$ in physical time, with $t>0$, $\delta=\sqrt{\tau}$. On the path without a target, prepare for each state an independent sequence of complete experiments, using one fresh entry per visit. Each entry includes the proposed update. Through this horizon at most $N=\lfloor t/\delta\rfloor+1$ entries are started. The selected entries are prefixes of lengths $n_i$, $\sum n_i\le N$. They need not be independent conditional on those counts. Instead we control **all deterministic prefixes at once**. Their number has logarithm

$$
\log {N+K\choose K}\le K\log(e(1+N/K))=o(1/\delta)
\quad\text{if }K\delta\to0. \tag{14}
$$

Fix large constants $A,B$. Replace each entry by its trace through $T\wedge A\tau$ intersected with the interval of radius $B\delta$ about its start. Charge $(T\wedge A\tau+\tau)/\delta$ in normalized time. For a deterministic vector $n$, let $C_n$ be the **expected** total charge, $p_i(x)$ the probability of covering $x$ by one clipped entry from row $i$, and $U_n=\sum n_i p_i$. By the span bounds,

$$
\int U_n\le\lambda_A C_n,\qquad \lambda_A\longrightarrow\lambda . \tag{15}
$$

For F and O take $\lambda_A=\lambda$. For P with intended mean at most $\sqrt A\,\tau$, truncation retains at least $1-e^{-\sqrt A}$ of the expected duration, so the full exponential span costs at most $\lambda/(1-e^{-\sqrt A})$ per normalized time. For larger means the truncated mean is at least $\sqrt A\,\tau(1-e^{-\sqrt A})$, so the stopped span per normalized time is $O_D(A^{-1/4})$. Taking the larger bound suffices.

First use the bounded weight $q_M=\min(q,M)$. For any deterministic prefixes the $q_M$-mass missed by the union changes by at most $4MB\delta$ on replacing one entry. Total normalized charges change by at most $(A+1)\delta$. For each fixed tolerance $\eta>0$ the bounded-differences inequality gives a joint deviation probability at most $4\exp(-c/\delta)$ for some $c>0$ depending only on the fixed parameters. This follows also by exposing entries one at a time: the conditional expectation martingale has increment ranges bounded by the replacement bounds, and the sum of squared ranges is $O(\delta)$. By (14) both errors are at most $\eta$ simultaneously with probability tending to one. For the selected prefixes, actual truncated charges sum to at most $t+(A+1)\delta$, since only the last started attempt might extend beyond the horizon. Consequently $C_n\le t+(A+1)\delta+\eta$ on that good event.

For deterministic prefixes the expected missed mass is $\int q_M\prod_i(1-p_i)^{n_i}$. Outside a set of length at most $2BK\delta/\epsilon$, all $p_i$ are at most $\epsilon\in(0,1)$ because $\int p_i\le2B\delta$. The product is at least $\exp(-U_n/(1-\epsilon))$ there. For every vector satisfying the budget just proved, its expected missed mass is therefore at least

$$
L_q\left(\frac{\lambda_A(t+(A+1)\delta+\eta)}{1-\epsilon}\right)
-\|q-q_M\|_1-2MBK\delta/\epsilon . \tag{16}
$$

The simultaneous concentration permits evaluating this deterministic estimate at the random counts, subtracting $\eta$.

It remains to control actual trace missed by clipping. Write $R_j$ for the span actually traveled in started excursion $j$ by the horizon. Conditional on the past, the elapsed duration is cut at the remaining horizon, so the same maximal inequality as in (7) gives $\mathbb E\sum_j R_j^2\le32Dt\delta$. There are at most $t/(A\delta)$ elapsed pieces longer than $A\tau$. Cauchy bounds their expected total span by $\sqrt{32D}\,t/\sqrt A$. Those with $R_j>B\delta$ have expected total span at most $32Dt/B$. All other actual traces are included in the selected union. These losses cost at most $M$ times the length bounds in missed $q_M$-mass. This uses actual elapsed pieces even if the planned clock has infinite mean. A compulsory first experiment can be put in its own extra state used once.

A hit by time $t\delta$ occurs precisely when the independent target lies in the actual target-free trace by that time. First let $\delta\to0$, then $\eta,\epsilon\to0$, then $A,B\to\infty$ at fixed $M$, finally $M\to\infty$. The survival liminf is at least $L_q(\lambda t)$. Fatou gives the mean lower bound $G/\lambda$ in units $\delta$ for any policy sequence. This proves the conclusion for diverging subcritical $K$. Any other subsequence admits a further constant or diverging subsequence, proving the general statement by Theorem 2. For the uniform density $G=1$ by Jensen. If the lower order bound in (13) failed, a subsequence with $K_a\sqrt{D\tau}\to0$ would contradict this result. The matching upper bound follows from (4) using sufficiently small fixed $e$.

### 8. Transfer beyond Brownian paths

**Theorem 5.** Let each attempt start an independent copy of a continuous symmetric displacement process $Y$ from zero with self-similar law $(Y_{ct})\overset{d}{=}(c^H Y_t)$ for $0 < H < 1$. Assume $R_*=\mathbb E\,{\mathrm{span}}(Y_{[0,1]})$ is finite and positive. In the open-loop class O, for the same densities as Theorem 2 and $K\to\infty$, $K\tau^H\to0$,

$$
\frac{V_K}{\tau^{1-H}}\longrightarrow
\frac{G(q)}{R_* H^H(1-H)^{1-H}} . \tag{17}
$$

For the process $Y_t=\sigma t^H$, where each new sign is independently fair and observed through the path, (17) holds even in F. In this model, for the uniform unit target, achieving any normalized time strictly between $2^{-H}/[H^H(1-H)^{1-H}]$ and $1/[H^H(1-H)^{1-H}]$ as an upper target requires and suffices to use order $\tau^{-H}$ states in F.

**Proof.** Put $l=\tau^H$ and $\Lambda=R_*H^H(1-H)^{1-H}$. The mean span for fixed duration $v$ is $R_* v^H$. The best ratio to $(v+\tau)/\tau^{1-H}$ is $\Lambda$, attained at $v_*=H\tau/(1-H)$. This applies conditionally to preselected durations and their truncations. For the sign process the span identity is pathwise even for stopped durations.

In (14)–(16) replace $\delta$ as spatial scale by $l$, horizon by $t\tau^{1-H}$, normalized charge by $(T\wedge A\tau+\tau)/\tau^{1-H}$ and $\lambda_A$ by $\Lambda$. There are at most $t/l+1$ entries. To remove clipping, the expected span contributed by elapsed pieces of length $v>A\tau$ is bounded by $R_*(A\tau)^{H-1}t\tau^{1-H}=R_*t A^{H-1}$ since their elapsed lengths up to the horizon are preselected given prior history and the fresh clock in O. In the sign process use the pathwise bound. For shorter pieces the expected spatial loss is at most $(t+l) A^H \mathbb E[Z\mathbf1_{A^H Z>B}]$, where $Z$ is the unit-time span. Indeed each start is decided before the fresh path and its first $A\tau$ dominates the shorter piece. Send $B$ to infinity before $A$. This proves the lower bound.

For recovery use the fixed finite chains approximating (12). The deterministic duration $v_*$ has normalized charge $d=(v_*+\tau)/\tau^{1-H}$ and hit kernel of mass $\Lambda d$, a symmetric decreasing approximate identity after normalization, by continuity and self-similarity. Use the construction after (10) with $\lambda=\Lambda$, $2\delta$ replaced by $d$, and protection mesh $c l$ for a sufficiently small constant $c>0$. The probability of reaching $c l$ in a prescribed direction is positive for sufficiently small $c$ by symmetry and positive expected span. Simultaneous reach in both directions is unnecessary. The same argument applies since $d/l$ is constant. This proves (17).

For the fair sign process try moving to the right. After observing the sign at time $\epsilon\tau$, abandon a wrong direction. A rightward attempt runs for $v=2H\tau/(1-H)$ unless successful. Use $\epsilon$ smaller than $v/\tau$. Advance the remembered grid point by $v^H$ after such a failure, staying put after a leftward one. A proposal outside the unit interval can be mapped back to zero, since such a rightward excursion necessarily succeeds. Each full advance costs at most $v+(2+\epsilon)\tau$ in expectation by geometric waiting. The number of advances needed for a uniform target averages at most $1/(2v^H)+1$. The normalized limsup as $\epsilon\downarrow0$ is at most $2^{-H}/[H^H(1-H)^{1-H}]$. For a fixed strict target choose small fixed $\epsilon$. The lower bound follows as in (13), allowing extra unused states if necessary. This example uses complete renewal of the displacement process and permits neither free persistent direction information nor target sensing before contact.

### 9. Checks, implications and limits

For $D=1$ and $\tau=10^{-6}$, uniform targets and independent uniform starts give normalized times 0.885687001 and 0.999386294 for deterministic and exponential durations of mean $\tau$, respectively. The grid rule at $e=0.1$ gives 0.732705739. Its limiting coefficient is 0.732706603, about 10.3 percent below the best fixed-memory feedback coefficient. This is a comparison of limiting coefficients. It does not bound arbitrary finite-$\tau$ competitors by 0.8165. Run the [numerical check](reproduction/check.py) with Python 3, NumPy and SciPy using the command below. It integrates the Brownian hitting CDF and checks the grid recurrence. The [output](reproduction/check.txt) is a diagnostic independent of the proofs.

~~~sh
python3 reproduction/check.py
~~~

The model charges latency, with no displacement-dependent transport energy, no sensing noise and no capture while relocating. A retained physical coordinate is a memory resource here. Implementing a clock and observing the current excursion cost no additional time. Theorem 4 gives the order of the state threshold. The optimal coefficient when $K\sqrt{D\tau}$ tends to a positive constant, the unrestricted sharp constant and a closed evaluation of (2) for general fixed $K,q$ remain open in this analysis. The fixed-rate Laplace optimization and the present small-cost limit answer different questions about the same search process.

## 参考文献

1. M. R. Evans and S. N. Majumdar (2011). [Diffusion with optimal resetting](https://doi.org/10.1088/1751-8113/44/43/435001). Journal of Physics A 44, 435001.
2. J. Snider (2011). [Optimal random search for a single hidden target](https://doi.org/10.1103/PhysRevE.83.011105). Physical Review E 83, 011105.
3. M. Coppey et al. (2004). [Kinetics of target site localization of a protein on DNA. A stochastic approach](https://doi.org/10.1529/biophysj.104.045773). Biophysical Journal 87, 1640–1649.
4. M. R. Evans and S. N. Majumdar (2019). [Effects of refractory period on stochastic resetting](https://doi.org/10.1088/1751-8121/aaf080). Journal of Physics A 52, 01LT01.
5. A. Pal and S. Reuveni (2017). [First Passage under Restart](https://doi.org/10.1103/PhysRevLett.118.030603). Physical Review Letters 118, 030603.
6. M. R. Evans and S. Ray (2025). [Stochastic Resetting Prevails Over Sharp Restart for Broad Target Distributions](https://doi.org/10.1103/2wpq-gl2j). Physical Review Letters 134, 247102.
7. T. D. Keidar et al. (2025). [Adaptive resetting for informed search strategies and the design of non-equilibrium steady-states](https://doi.org/10.1038/s41467-025-62398-2). Nature Communications 16, 7259.
8. G. García-Valladares et al. (2026). [How target distributions shape optimal stochastic resetting](https://doi.org/10.1103/9m8d-yjhw). Physical Review E 113, 024107.
9. L. E. Dubins, D. Gilat and I. Meilijson (2009). [On the expected diameter of an L²-bounded martingale](https://doi.org/10.1214/08-AOP406). Annals of Probability 37, 393–402.
10. J. L. Massey (1994). [Guessing and entropy](https://doi.org/10.1109/ISIT.1994.394764). IEEE ISIT.
11. W. Huleihel, S. Salamatian and M. Médard (2017). [Guessing with limited memory](https://doi.org/10.1109/ISIT.2017.8006930). IEEE ISIT, 2253–2257.
12. S. N. Majumdar, S. Sabhapandit and G. Schehr (2015). [Random walk with random resetting to the maximum](https://doi.org/10.1103/PhysRevE.92.052126). Physical Review E 92, 052126.
13. J. de Guenin (1961). [Optimum Distribution of Effort. An Extension of the Koopman Basic Theory](https://doi.org/10.1287/opre.9.1.1). Operations Research 9, 1–7.
14. B. O. Koopman (1953). [The Optimum Distribution of Effort](https://doi.org/10.1287/opre.1.2.52). Journal of the Operations Research Society of America.

## 文献可得性与查新范围

Equation numbers for [1] and [6] refer to [the 2011 preprint](https://arxiv.org/abs/1107.4225) and [the 2025 article's preprint](https://arxiv.org/abs/2410.01941). The comparison with [10,11,13,14] uses bibliographic abstracts for the problem settings. The discrete argument above is self-contained. The search covers named resetting, stopping and guessing models. It does not establish exhaustive priority.
