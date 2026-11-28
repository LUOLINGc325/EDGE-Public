# Exact Information Laws for Completion-Feedback Routing

## Abstract

We study learning unknown rewards while routing Poisson arrivals through a finite skill-based queueing network. Jobs are assigned once, retained until completion, and served by FCFS servers; rewards are observed only at completion. The comparator is a known compact feasible routing polytope with strictly positive capacity slack. For independent Bernoulli rewards, we identify the complete joint information-allocation coefficient and construct a single horizon-free policy attaining it at every unique optimum satisfying an explicit finite noncriticality test. The service laws may differ between servers and need only have finite second moments. The policy is uniformly efficient on the entire interior Bernoulli parameter cube, including ties and parameters excluded from the exact-coefficient assertion. It satisfies all-time expected departure caps and convergence of each expected type backlog.

The coefficient depends on the feasible allocation geometry and reward information, while the service distribution affects finite transients and pending work. Thus, with the arrival rates, feasible set and service means fixed, the leading coefficient is invariant to the shape of the service distributions. The proof treats action-dependent regenerative cycle lengths, random vector observations, and adaptation explicitly. A workload argument supplies finite second cycle moments without a third service moment; a cumulative information-allocation construction avoids continuity or uniqueness assumptions on the allocation optimizer; and a physical-time argument establishes the literal backlog limit.

Additional results give an exact zero-coefficient test, a sufficient bounded-regret region, and a closed expression on cyclic two-matching networks where every single-edge alternative is uninformative although the joint coefficient is strictly positive. We also retain an explicit logarithmic policy for bounded rewards using at most \(2M+1\) linear optimization calls per slot, extend that policy to general light-tailed service, and give a fully admissible counterexample to a published weak-consistency lower-bound hypothesis. The exact-coefficient policy and the economical finite-time policy are different constructions, with different computational guarantees.

## A plain-language guide

A routing learner decides where each incoming job will be served, but learns that job's reward only after service finishes. A good assignment can therefore still look unproductive while its jobs are waiting. Moreover, a queueing system must remain well behaved throughout learning, not just earn a good long-run average.

The main question is how much experimentation is unavoidable. Competing reward models can change several unseen edges together. Testing one edge at a time can miss the actual difficulty. The joint information program below accounts for all competing models and for which edge observations can be produced by feasible routing decisions. Its value is the smallest possible coefficient multiplying \(\log T\) in completion regret.

The construction reaches this coefficient while keeping every job. It changes its routing rule only when the whole network is empty, so each completed cycle supplies a complete batch of feedback. Such cycles can be long and their lengths depend on the chosen route. We prove that these costs cancel from the leading information coefficient, and separately verify that learning does not cause the expected queues to oscillate indefinitely. This is an asymptotic statement for each fixed network; it does not promise short cycles or small finite-horizon constants on large networks.

## Setting, contributions, and scope

The physical system has finitely many customer types and servers, known positive Poisson arrival rates, and a known nonempty compact polytope \(F\) of feasible nonnegative routing rates. Every rate in \(F\) conserves each type's arrival rate and respects fixed server caps. Each server's service requirements are independent and identically distributed across its jobs, independent of their type and reward, and hidden from routing decisions. General-service results assume known service means and a strict stability margin at every retained cap. Full service distributions and second-moment bounds are not supplied to the learning policy. The sharp regenerative theorem assumes strictly positive service requirements almost surely; the more general accounting lemmas explicitly state their separate zero-size-job convention.

For a reward parameter \(\theta\), completion regret is the static optimal reward rate multiplied by elapsed time, minus expected reward from completed jobs. Uniform efficiency means \(R^\xi(T)=o(T^a)\) for every interior reward parameter \(\xi\) and every \(a>0\). The exact-coefficient theorem uses this entire parameter class; its upper bound is not justified merely by good behavior at the target instance.

| Result | Scope and meaning |
|:--|:--|
| Explicit logarithmic policy | Independent rewards in \([0,1]\), unique optimum, arbitrary feasible subpolytope, exponential service; no vertex enumeration and at most \(2M+1\) LP calls per slot. |
| Weak-consistency counterexample | A fully admissible nondegenerate \(K_{2,2}\) Poisson-reward instance disproves a positive logarithmic coefficient under the published weak condition. |
| Joint information law | All interior Bernoulli alternatives and all feasible directions are retained; the lower bound applies to every uniformly efficient feasible-rate policy. |
| General-polytope attainment | A single policy attains the complete coefficient at a unique optimum away from explicitly specified corner-critical hyperplanes; general server-dependent service requires only finite second moments. |
| Zero and bounded regimes | One LP decides whether the joint lower coefficient is zero. A separate strict sufficient condition yields bounded regret for a specified certificate policy; zero coefficient alone is not asserted to imply bounded regret. |
| Cyclic exact example | The full cyclic routing polytope has an explicit joint coefficient, including examples where all single-edge information bounds vanish. |
| Service and physical boundaries | The sparse finite-time theorem extends to light-tailed service. A missing second service moment already prevents finite expected-backlog admissibility in a fixed single-server instance. |

The main exact-coefficient theorem does not assume nondegenerate routing bases, strict complementarity, fixed server loads across actions, or a unique optimal information allocation. Its policy may enumerate the finitely many routing vertices and solve a semi-infinite information-allocation problem exactly. No polynomial-time implementation or dimension-uniform transient is asserted for that policy. These limitations do not alter the separate LP-oracle guarantees of the sparse policy.

The exact coefficient is not established here on the corner-critical parameter hyperplanes. Uniform efficiency and physical admissibility still hold there. Unknown arrival or service means, type-dependent service laws, reward-dependent service durations, heavy-tailed rewards, zero capacity slack, and dynamic comparators are outside the stated general theorem.

## Reading the proof

Part I gives the original exponential-service model, the full sparse-certificate proof, the weak-consistency counterexample, and its single-edge information repair. Its equation numbers are retained for the extensions that reuse them. Part II replaces the single-edge repair by the complete feasible-direction information program and proves its zero and bounded-regret statements. Part III establishes the general-service envelope and physical accounting tools. Part IV proves the regeneration moment lemma. Part V gives the complete general-polytope learning policy and its matching coefficient. Part VI derives the explicit cyclic specialization and a simpler KL-index policy. The final discussion separates established ingredients, the physical implementation contribution, and unresolved scope.

Within Part V, \(K\) denotes the number of distinct vertices; Part I uses the same letter only for its explicit exploration-threshold constant. The labels J, GS, GR and G distinguish the new results and equation families. Service random variables carry server subscripts, while the un-subscripted \(S\) in the information program denotes the optimal edge support.

The classical Graves--Lai information principle, structured-bandit allocation, regenerative sampling, and the Pollaczek--Khinchine queueing formulas are used as prior ideas. The claims concern the stated physical completion-feedback system and the complete proofs of its guarantees. Written proofs and deterministic numerical checks are provided; no complete formal verification of the stochastic theorems is claimed.

# Part I. Exponential-service guarantees and the weak-consistency boundary

This part uses the original exponential-service model. Its four theorem statements, proof arguments and equation numbers are retained. The subsequent parts explicitly state their enlarged service and information assumptions.

## Model and notation

Let $\mathcal E$ be the edges of a finite bipartite graph with customer types $i\in\{1,\ldots,I\}$ and servers $j\in\{1,\ldots,J\}$; write $M=|\mathcal E|$. Type-$i$ customers arrive as independent Poisson processes of known rates $\lambda_i>0$. Server $j$ has independent exponential service times with known rate $\mu_j>0$, independent of type. Arrival, service, reward, and routing-randomization primitives are mutually independent before adaptation. The system starts empty.

An arriving customer is assigned once to a compatible server. It is retained until completion and never rerouted. Let $A_e(t)$ and $D_e(t)$ count assignments and completions on edge $e$, and let $Q_e(t)=A_e(t)-D_e(t)$ count pending jobs, including those in service. Write $Q_j=\sum_iQ_{ij}$ and $Q_i=\sum_jQ_{ij}$. An edge reward is independent of physical primitives and other rewards and is revealed only at completion. Its mean is $\theta_e\ge0$.

Fix $\epsilon>0$ with $c_j:=\mu_j-\epsilon>0$ and define

$$
\mathcal P=\left\{x\ge0:
\sum_{j:(i,j)\in\mathcal E}x_{ij}=\lambda_i\ \forall i,
\quad\sum_{i:(i,j)\in\mathcal E}x_{ij}\le c_j\ \forall j\right\}.
$$

Assume $\mathcal P$ is nonempty. It is compact. The fixed-slack benchmark is

$$
v^*(\theta)=\max_{x\in\mathcal P}\theta\cdot x,
\qquad
R_\pi^\theta(T)=T v^*(\theta)-\sum_e\theta_e\mathbb E_\theta D_e(T).
\tag{1}
$$

The latter is expected completed reward regret. Equivalently one may subtract the actual random sum of completed payoffs inside the expectation. A job's hidden reward cannot determine its own selection for completion, so the two definitions agree.

A **feasible-rate policy** chooses a predictable matrix $x(t)\in\mathcal P$ before observing the next arriving type and assigns a type-$i$ arrival to $j$ with probability $x_{ij}(t)/\lambda_i$. This is stronger than merely imposing an asymptotic average server constraint. Choosing separate feasible matrices after seeing different types would not imply the required aggregate rate bound and is not our policy class.

The admissibility requirements in [VKSW26, equations (7)--(8)] are, literally,

$$
\lim_{T\to\infty}\left(T\lambda_i-\sum_j\mathbb E_\theta D_{ij}(T)\right)
\text{ exists and is finite for every }i,
\tag{2}
$$

$$
\sum_i\mathbb E_\theta D_{ij}(T)\le c_jT
\quad\text{for every }j\text{ and every }T\ge0.
\tag{3}
$$

Because no arrivals are lost, the expression in (2) is $\mathbb E_\theta Q_i(T)$. A uniform bound on this expression alone would not prove (2).

For Theorem 1, assume the standard-form primal LP is nondegenerate: after adding one nonnegative capacity slack per server, every feasible basic solution has strictly positive basic coordinates. Assume that $x^*$ is the unique optimum. If there are at least two vertices, define the **vertex gap**

$$
\Delta=\min_{v\in\operatorname{vert}(\mathcal P),\ v\ne x^*}
\theta\cdot(x^*-v)>0.
\tag{4}
$$

This is not an infimum over all nonoptimal feasible points; that infimum would generally be zero. The upper proof does not need dual nondegeneracy at every empirical objective, connectedness, or [VKSW26]'s graph-size restriction. The counterexample to [VKSW26]'s lower theorem will nevertheless satisfy its stronger stated hypotheses.

## A sparse-certificate policy

### Initialization without vertex enumeration

For each edge $e$, solve the LP

$$
m_e=\max_{x\in\mathcal P}x_e,
\qquad x^{(e)}\in\arg\max_{x\in\mathcal P}x_e,
\qquad q^0=\frac1M\sum_{e\in\mathcal E}x^{(e)}.
\tag{5}
$$

Then $q^0\in\mathcal P$ and $q^0_e\ge m_e/M$. Forced-zero edges have $m_e=0$ and need no observations. Initialization uses $M$ LP solves and does not enumerate vertices. Let $\Lambda=\sum_i\lambda_i$; then $m_e\le\Lambda$.

Divide time into slots $[n-1,n)$, $n=1,2,\ldots$. The decision for slot $n$ uses only observations available at $n-1$ and fixes its routing matrix for the whole slot. Each server uses FCFS.

### Confidence box and exact certificate

Let $d_e=D_e(n-1)$ and let $\widehat\theta_e$ be the empirical mean of its completed rewards, with $\widehat\theta_e=0$ if $d_e=0$. Set

$$
\ell_n=\log(n+2),\qquad
r_e(n)=\min\left\{1,\sqrt{\frac{8\ell_n}{d_e\vee1}}\right\},
\tag{6}
$$

$$
\mathcal C_n=\prod_e
\left[\max(0,\widehat\theta_e-r_e),\min(1,\widehat\theta_e+r_e)\right].
\tag{7}
$$

Solve the empirical objective LP and obtain a feasible optimal vertex basis $B$. In standard form $Az=d$, $z=(x,s)\ge0$, and objective $\widetilde c(\zeta)=(\zeta,0)$, its nonbasic reduced cost is

$$
\rho_k(\zeta)=\widetilde c_k(\zeta)
-\widetilde c_B(\zeta)^\top A_B^{-1}A_k.
\tag{8}
$$

This is a known affine function of the edge objective coordinates. Its maximum over $\mathcal C_n$ is obtained by selecting the upper endpoint for a positive coefficient and the lower endpoint for a negative coefficient. Certify $B$ if these maxima are nonpositive for all nonbasic $k$. A stricter negative test is also valid. Repeated occurrences of an objective coordinate must first be collected into one coefficient; naive interval arithmetic that treats them as independent need not yield the exact test.

The certificate proves optimality for every objective in the box. A mathematical implementation uses exact LP and sign oracles. A numerical implementation may conservatively refuse a certificate when its sign is uncertain. Such refusal preserves soundness, but by itself does not preserve the regret bound: a numerical implementation must additionally be proved to accept on the positive-margin event established below. An implementation that always refuses can explore too long. Declaring an uncertified sign negative with a floating-point tolerance is not covered by the theorem. The per-slot operations are one LP solve and polynomial basis algebra; no bit-complexity claim for an arbitrary floating-point solver is made.

### Decision rule

Fix any finite $\beta\ge1$ and a feasible default vertex. Define independent coins for every slot, independently of the physical and reward primitives, with success probabilities

$$p_n=\min\{1,\beta/\sqrt{n+1}\}.$$

1. Form the completion-based confidence box and run the exact robust test.
2. If the test succeeds, use its vertex for the current slot and record the current slot as the latest successful certificate time, even when the vertex has not changed.
3. If the test fails and the slot's coin succeeds, use $q^0$.
4. Otherwise use the most recently certified vertex, or the default vertex if there is none.

A previously stored certificate is not assumed to stay valid for the expanding clock-time confidence requirement. Its vertex is only an exploitation choice until a fresh test succeeds. The policy uses neither $T$ nor $\Delta$ nor the constants in the analysis.

## Logarithmic completion regret

**Theorem 1 (explicit upper bound and literal admissibility).** Suppose rewards are independent and supported on $[0,1]$, the model assumptions above hold, and $\mathcal P$ is nondegenerate with at least two vertices and unique optimum $x^*$. Define

$$
h=\max_j\frac1{\log(\mu_j/c_j)},\qquad b_0=12h+2,
$$

$$
b=\lceil2e\Lambda+20\rceil,\qquad
C_{\rm conf}=2M(b+1)+1,
$$

$$
K=1+\frac{4096M^3\Lambda}{\Delta^2}
+\frac{32M^2(b_0+64)}{\Delta},\qquad
C=C_{\rm conf}+M+J,
\tag{9}
$$

$$
N_0=\left\lceil\bigl(128K\log(128K)\bigr)^2\right\rceil.
\tag{10}
$$

The sparse-certificate policy, for any fixed finite $\beta\ge1$, satisfies for all $T\ge0$,

$$
R_\pi^\theta(T)\le
\Lambda\left[K\log(T+3)+N_0+4C+2^{16}C_{\rm conf}+2052\right]
+\sum_j\frac{c_j}{\epsilon}.
\tag{11}
$$

It retains and eventually completes every assigned job almost surely. It satisfies (3) for every real $T$, and

$$
\lim_{T\to\infty}\mathbb E_\theta Q_i(T)
=\sum_j\frac{x^*_{ij}}{\mu_j-\sum_kx^*_{kj}}< \infty.
\tag{12}
$$

If the polytope has a single vertex, using that vertex forever has regret at most $\sum_jc_j/\epsilon$ and the same limit (12); no empty minimum in (4) is needed.

The logarithmic coefficient and the additive constants contain no vertex-count factor and no inverse minimum positive routing rate. The leading coefficient has linear dependence on $h\le\max_j\mu_j/\epsilon$. The complete bound is not linear in inverse slack: $N_0$ is quadratic in $K$ up to logarithms, and the vertex gap itself may change when the slack changes.

### Queue domination for adaptive feasible rates

We first justify the physical realization rather than treating adaptive server arrivals as homogeneous Poisson processes. At each server $j$, take an independent proposal Poisson process of rate $c_j$ and an independent potential-service Poisson process of rate $\mu_j$. At a proposal time $t$, accept the proposal as type $i$ with probability $x_{ij}(t)/c_j$; otherwise it is a phantom. Use independent marks. At a potential-service event, complete the actual head job precisely if the actual queue is nonempty.

The accepted type-$i$ point process has predictable intensity $\sum_jx_{ij}(t)=\lambda_i$. The vector of accepted type counts has no simultaneous jumps and deterministic component intensities. The point-process characterization, or its conditional increment generating function, therefore gives independent Poisson type processes of the required rates. This characterization also holds conditional on fixed full service-clock and reward-stream realizations: the routing remains predictable in the proposal history and its type intensities remain deterministic. Thus the accepted exogenous arrivals have the required independence from those primitives. Conditional on a type-$i$ event, the server probabilities are $x_{ij}/\lambda_i$. The policy ignores phantom events. This realizes the original model in law without asserting that accepted arrivals to a given server remain homogeneous under adaptation.

Let $Z_j$ accept every server proposal and use the same potential-service clock. Initialize it in its stationary geometric distribution,

$$
\Pr(Z_j(0)=k)=(1-\rho_j)\rho_j^k,
\qquad\rho_j=c_j/\mu_j< 1.
$$

Since the actual queue starts empty, monotonicity of common births and deaths gives $Q_j(t)\le Z_j(t)$ pathwise. Consequently,

$$
\sup_t\mathbb E Q_j(t)\le\frac{c_j}{\epsilon},\qquad
\sup_t\mathbb E Q_j(t)^2
\le\frac{\rho_j(1+\rho_j)}{(1-\rho_j)^2}.
\tag{13}
$$

Conservation and the predictable assignment compensator imply

$$
\mathbb E D_j(t)\le\mathbb E A_j(t)
=\mathbb E\int_0^t\sum_i x_{ij}(s)\,ds\le c_jt,
\tag{14}
$$

which proves (3), including the transient. FCFS, a finite number of preceding jobs, and finite service times imply eventual completion of every job. The geometric envelope also visits zero infinitely often.

### Confidence at random completion counts

Preassign independent iid reward streams to the edges in assignment order. FCFS makes the same-edge completion order equal its assignment order, although completions on different edges interleave adaptively. Thus observed rewards on each edge form a prefix of its stream. For any fixed positive prefix length $d$, Hoeffding's inequality gives

$$
\Pr\left(\left|\overline Y_{e,d}-\theta_e\right|
>\sqrt{8\ell_n/d}\right)\le2(n+2)^{-16}.
$$

The sample count itself need not be independent of rewards. We do not apply a fixed-sample law conditional on that count. Let $N(t)$ count all exogenous arrivals. Since $N(n-1)$ is Poisson with mean $\Lambda(n-1)$, exponential Markov at parameter one gives

$$
\Pr\{N(n-1)>b(n+2)\}
\le\exp((e-1)\Lambda n-b(n+2))
\le e^{-20(n+2)}\le(n+2)^{-15}.
$$

Every completion count is at most $N(n-1)$. Union over $M$ edges and the at most $b(n+2)$ positive prefix lengths. If the radius is clipped at one, the interval already contains all means in $[0,1]$. Writing $G_n=\{\theta\in\mathcal C_n\}$, we obtain

$$\Pr(G_n^c)\le C_{\rm conf}(n+2)^{-15}.$$

This finite truncation is essential; union over all infinitely many possible counts with a clock-only failure bound would be invalid.

### Arrival concentration in adaptively selected exploration slots

Let $E_k$ indicate that slot $k$ is actually used for exploration, and let $S_n=\sum_{k< n}E_k$. Let $A_e^0(n)$ count assignments to edge $e$ in those completed exploration slots. Their selection depends on past rewards and queues; conditional on the random total $S_n$, these arrivals need not be Poisson.

Instead, for $q=q_e^0$, use the nonnegative exponential martingale

$$
\mathcal M_n=
\exp\left[-(\log2)A_e^0(n)+\frac q2S_n\right].
$$

Once an exploration slot has been chosen, its rate is frozen at $q^0$. Its edge count $X$ is conditionally Poisson with mean $q$ and
$\mathbb E[2^{-X}e^{q/2}]=1$. A nonexploration increment is one. Thus $\mathbb E\mathcal M_n=1$. On the event $A_e^0(n)< qS_n/2$ and $S_n\ge s$,

$$
\mathcal M_n\ge
\exp\left(\frac{1-\log2}{2}qs\right)\ge e^{qs/8}.
$$

It follows that

$$
\Pr\{A_e^0(n)< qS_n/2,\ S_n\ge s\}\le e^{-qs/8}.
\tag{15}
$$

### A certificate after logarithmically many exploration slots

The stationary geometric tail and (13) imply

$$
\Pr\{\exists j:Q_j(n-1)>b_0\ell_n\}
\le J(n+2)^{-12}.
\tag{16}
$$

Call edge $e$ large if $m_e>\Delta/(16M)$. For each such edge,
$q_e^0\ge m_e/M>\Delta/(16M^2)$ and $q_e^0K\ge128$.
Using (15) with $s=K\ell_n$, the probability that any large edge violates $A_e^0(n)\ge q_e^0S_n/2$ while $S_n\ge K\ell_n$ is at most $M(n+2)^{-16}$.

Suppose these arrival inequalities, the complementary event in (16), and $G_n$ all hold. If $S_n\ge K\ell_n$, then for a large edge $e=(i,j)$,

$$
D_e(n-1)\ge A_e^0(n)-Q_j(n-1)
\ge(q_e^0K/2-b_0)\ell_n.
$$

The constants satisfy

$$
q_e^0K/2-b_0
\ge\frac{2048M^2m_e^2}{\Delta^2}+64.
\tag{17}
$$

Indeed, the $\Delta^{-2}$ term of $K$ contributes at least
$2048M^2m_e\Lambda/\Delta^2\ge2048M^2m_e^2/\Delta^2$; its $\Delta^{-1}$ term contributes more than $b_0+64$ by the definition of a large edge. Therefore $m_er_e\le\Delta/(16M)$. A small edge satisfies the same inequality from $r_e\le1$. In particular,

$$\sum_e m_er_e\le\Delta/8.$$

For every $\zeta\in\mathcal C_n$, goodness of the box gives $|\zeta_e-\theta_e|\le2r_e$. For every other vertex $v$, $|x_e^*-v_e|\le m_e$, so

$$
\zeta\cdot(x^*-v)
\ge\Delta-2\sum_e m_er_e\ge3\Delta/4>0.
\tag{18}
$$

Thus $x^*$ is the unique optimizer throughout the box. It is also the empirical optimizer. At its nondegenerate basis, each nonbasic direction permits a positive feasible step. Unique optimality therefore makes every reduced cost strictly negative. Each reduced cost is continuous, and the box is compact, so its maximum is negative. The exact robust test succeeds.

Let $F_n$ be the union of the confidence failure, the queue failure in (16), and the large-edge arrival failures restricted to $S_n\ge K\ell_n$. We have proved

$$
\Pr(F_n)\le C(n+2)^{-12},\qquad
\{S_n\ge K\ell_n,\ \text{no current certificate}\}\subseteq F_n.
\tag{19}
$$

Small-capacity edges need no observations precise enough to introduce an inverse $m_e$. This is the reason (9) has no minimum-positive-rate term.

### Expected exploration and wrong exploitation

Fix an integer horizon $N$. At most $\lceil K\log(N+2)\rceil$ exploration increments occur before the preceding count reaches that threshold. Every later exploration slot $n\le N$ has $S_n\ge K\ell_n$ and no current certificate; by (19) it lies in $F_n$. Hence

$$
\mathbb E\sum_{n\le N}E_n
\le K\log(N+2)+1+2C.
\tag{20}
$$

Let $\tau_n$ be the latest successful certificate slot available for slot $n$, taking zero if there is none. A wrong certificate at $k$ entails $G_k^c$. A union bound therefore gives

$$
\Pr\{\text{some wrong certificate in }[\lceil n/2\rceil,n]\}
\le2^{15}C_{\rm conf}(n+2)^{-14}.
\tag{21}
$$

On $\{\tau_n< n/2\}$ every slot from $\lceil n/2\rceil$ to $n-1$ lacked a successful current certificate. All the independently predefined exploration coins in that interval were therefore eligible. For $n\ge2$ their sum has mean at least $\sqrt n/4$: there are $\lfloor n/2\rfloor$ coins, each with probability at least $1/\sqrt n$. Chernoff's inequality implies

$$
\Pr\{\text{that coin sum}< \sqrt n/16\}\le e^{-\sqrt n/32}.
\tag{22}
$$

For $n\ge N_0$, the explicit definition (10) ensures
$\sqrt n/16\ge K\log(n+2)$. At $N_0$ this follows from
$\log(N_0+2)\le8\log(128K)$; thereafter
$\sqrt n/\log(n+2)$ is increasing. If the old-certificate event holds and the coin sum is not small, (19) applies to its failing current certificate. Therefore

$$
\Pr\{\tau_n< n/2\}
\le C(n+2)^{-12}+e^{-\sqrt n/32}
\quad(n\ge N_0).
\tag{23}
$$

Any wrong exploitation slot uses either an old/default vertex or a recent wrong certificate. Equations (21)--(23), and
$\sum_{n\ge1}e^{-\sqrt n/32}\le\int_0^\infty e^{-\sqrt x/32}dx=2048$,
give

$$
\mathbb E[\text{total wrong exploitation slots}]
\le N_0+2C+2^{16}C_{\rm conf}+2049.
\tag{24}
$$

Refreshing the timestamp after every successful test is necessary for this argument. It is not sufficient to refresh it only when the optimum changes.

### Conversion to the completion objective

Conservation and the assignment compensator give the exact expectation identity

$$
R_\pi^\theta(T)=
\mathbb E_\theta\int_0^T[v^*(\theta)-\theta\cdot x(t)]\,dt
+\sum_e\theta_e\mathbb E_\theta Q_e(T).
\tag{25}
$$

The identity is not asserted pathwise for the realized reward sum: arrival and reward martingales would then remain. Since $\theta_e\in[0,1]$, the feasible instantaneous assignment loss is in $[0,\Lambda]$, and it is zero for an exploitation slot using $x^*$. The pending contribution is at most $\sum_jc_j/\epsilon$ by (13). Apply (20) and (24) to $N=\lceil T\rceil$; the harmless endpoint constants yield (11).

### Convergence of expected type backlogs

The previous bounds also give, for all sufficiently large $n$,

$$
\Pr\{x_n\ne x^*\}\le p_n+C(n+2)^{-12}
+2^{15}C_{\rm conf}(n+2)^{-14}+e^{-\sqrt n/32}\longrightarrow0.
\tag{26}
$$

The exploration probabilities need not be summable, so this statement does not imply eventual permanent optimal routing. We use a finite-window coupling instead.

For fixed routing $x^*$, put $a_j^*=\sum_ix^*_{ij}$. A stationary FCFS server has geometric queue length of mean $a_j^*/(\mu_j-a_j^*)$ and iid type marks with probabilities $x^*_{ij}/a_j^*$, independent of its length. Thus the stationary mean type backlog is the right side of (12); zero-arrival servers contribute zero.

Fix $H>0$ and large $t$, and set $u=t-H$. At $u$, start an independent stationary marked $x^*$ system, then drive it with the same future proposal marks and service clocks as the actual system. For each server start an envelope from the maximum of the two initial queue lengths, accepting all future proposals. Both initial lengths are stochastically bounded by the geometric law with parameter $\rho_j=c_j/\mu_j$. With

$$
\alpha_j=\log(\mu_j/c_j),\qquad
\kappa_j=(\sqrt{\mu_j}-\sqrt{c_j})^2>0,
$$

the envelope's initial exponential moment is at most four. Indeed, the geometric moment at $\alpha_j/2$ is $1+\sqrt{\rho_j}\le2$, and the exponential of a maximum is at most the sum of the two exponentials. Before the envelope first hits zero, the birth-death generator satisfies

$$\mathcal L e^{\alpha_jq/2}=-\kappa_je^{\alpha_jq/2}.$$

Stopping the corresponding nonnegative exponential supermartingale gives

$$
\Pr\{\text{envelope has not emptied during }[u,t]\}
\le4e^{-\kappa_jH}.
\tag{27}
$$

If every intersecting slot uses $x^*$, actual and reference systems receive identical marked arrivals during the window. Once an envelope empties, both underlying server queues are empty and their complete FCFS lists agree thereafter. Their state-disagreement probability at $t$ is consequently bounded by

$$
\sum_{n:\,[n-1,n)\cap[u,t]\ne\varnothing}\Pr\{x_n\ne x^*\}
+4\sum_j e^{-\kappa_jH}.
\tag{28}
$$

For fixed $H$ the first term tends to zero by (26). The uniform second moments in (13), also valid for the reference, imply by Cauchy--Schwarz that state coupling transfers to convergence of expected type counts. Let $t\to\infty$ and then $H\to\infty$. This proves (12), and therefore the literal condition (2). Theorem 1 is proved.

## A counterexample to the displayed weak-consistency lower bound

The consistency condition in [VKSW26, equation (24)] is

$$
\text{for every admissible }\xi,\ e\in\mathcal O(\xi),\ b>0,
\qquad
\Pr_\xi\{D_e(T)< b\log T\}\longrightarrow0,
\tag{29}
$$

where $\mathcal O(\xi)$ is the support of the optimal routing at $\xi$. We now give a policy that satisfies (29), (2), and (3) everywhere in its reward family, but violates the stated positive logarithmic lower bound at one parameter. The reward domain in this section is Poisson, not bounded.

**Theorem 2 (fully admissible weak-consistency separation).** There is a connected $K_{2,2}$ instance satisfying the graph-size, primal/dual nondegeneracy, and fixed-slack restrictions of [VKSW26, Theorem 1], and one nonanticipating retained-job policy $\pi$, such that (2), (3), and (29) hold for every $\xi\in[0,\infty)^4$. At the distinguished parameter $\theta^0$ below,

$$
R_\pi^{\theta^0}(T)
=\frac9{10}\log\log(e+T)+C_\pi+\frac{71}{52}+o(1),
\tag{30}
$$

where $0\le C_\pi< \infty$. In particular $R_\pi^{\theta^0}(T)/\log T\to0$, whereas the coefficient asserted by the cited theorem is strictly positive on this instance. A fully explicit, conservative bound is

$$
0\le R_\pi^{\theta^0}(T)
\le\frac9{10}\log\log(e+T)+\frac{19052}{5}.
\tag{31}
$$

### Exact instance and source assumptions

Take all four edges, and set

$$
(\lambda_1,\lambda_2)=(2/5,3/5),\qquad
\mu_1=\mu_2=3,\qquad\epsilon=1.
\tag{32}
$$

Thus $c_1=c_2=2$ and $\Lambda=1$. The graph has $4>I+J-1=3$ edges, and [VKSW26]'s strict load inequalities hold. Every row-feasible allocation sends at most one unit of aggregate rate to either server, so the two capacity inequalities are strictly slack.

Each reward is $\operatorname{Poi}(\theta_e)$, independently, with $\theta_e\ge0$. This is one common nonnegative discrete family. For $0\le a< b$,

$$
\operatorname{KL}(\operatorname{Poi}(a),\operatorname{Poi}(b))
=a\log(a/b)+b-a\in(0,\infty),
\tag{33}
$$

using $0\log0=0$. Fix the design parameter and two routings

$$
\theta^0=\begin{pmatrix}4&1\\2&3\end{pmatrix},\qquad
x^0=\begin{pmatrix}2/5&0\\0&3/5\end{pmatrix},\qquad
q=\begin{pmatrix}1/5&1/5\\3/10&3/10\end{pmatrix}.
\tag{34}
$$

The unique optimum is $x^0$, with value $17/5$. The full-support routing $q$ has value $5/2$, so its gap is $9/10$.

All primal vertices have one positive routing edge per row and both server slack variables positive. These four coordinates form an invertible basis. Conversely, because both capacity slacks must be positive at every feasible point, any feasible basis includes them; the remaining two basic variables must include one flow per row. This enumerates exactly four feasible bases, all nondegenerate. They remain feasible as $\epsilon$ changes from zero to one. The source's equation (12) gives one-server subtree bounds drawn from $\{2,12/5,13/5,3\}$, with minimum two over all these bases. Thus $0< \epsilon=1< 2$ satisfies its required strict restriction.

For completeness, the dual in free row potentials $v_1,v_2$ and nonnegative capacity prices $w_1,w_2$ is
$v_i+w_j\ge\theta^0_{ij}$, $w_j\ge0$.
At a vertex at least one $w_j$ is zero: otherwise shifting both $v_i$ down and both $w_j$ up, or the reverse, gives a nontrivial feasible local direction. If both $w_j=0$, the only vertex is $(4,3,0,0)$. If $w_1=0< w_2$, three reward inequalities must be active; only the row-2 double equality is possible, giving $(4,2,0,1)$. If $w_2=0< w_1$, only the row-1 double equality is possible, giving $(1,3,3,0)$. Each of these three vertices has exactly four independent active inequalities. Both rows cannot be simultaneously double-tight because they would require $w_1-w_2=3$ and $w_1-w_2=-1$. Thus all dual vertices at the distinguished parameter are nondegenerate. The exact-arithmetic script independently reproduces these finite checks.

At other parameter vectors ties and dual degeneracy may occur. The policy and consistency proof below still apply to all of them under any choice of optimal support. Hence they also apply to every intended nondegenerate subclass of [VKSW26]'s parameter domain; we do not assert that every mean vector has a nondegenerate dual.

### Policy with frozen priority episodes

Let

$$
p(t)=\frac1{(e+t)\log(e+t)},\qquad
H(T)=\int_0^Tp(t)dt=\log\log(e+T).
\tag{35}
$$

Write $\widehat\theta_e(n)$ for the mean of the first $n$ completed edge rewards. At sample level $n\ge1$, flag an edge as bad when

$$B_e(n)=\{|\widehat\theta_e(n)-\theta^0_e|>n^{-1/4}\}.$$

The zero-sample flag is good. The numerical entries of $\theta^0$ are fixed policy design constants, used under every true parameter; the learner is not given the unknown environment.

In **inactive mode**, route by $x(t)=(1-p(t))x^0+p(t)q$ and use FCFS at both servers. Immediately after a completion, if any current flag is bad, select the lexicographically first bad edge $e=(i,j)$ and start an **active episode**. During this episode freeze routing at $q$, and give nonpreemptive strict priority to type $i$ at server $j$, retaining FCFS within each type. The other server uses FCFS. A service already begun is not interrupted. End this episode at the next completion on its particular target edge. Completions elsewhere update their observations but cannot change the target. On ending, update the target's flag and retest all flags: start a new episode if any is bad, otherwise return to inactive mode.

All decisions use revealed information. The target stays fixed until its completion. This detail prevents unrelated bad flags from prolonging an episode and is essential to the expected-time proof. Let $U(t)$ denote the active-mode indicator.

### Stable domination and infinitely many samples

For each server construct a dominating queue $Z_j$ that receives a birth at every system arrival, of total rate one, and uses the actual rate-three potential-service clock. Start each marginal dominator in its stationary geometric law with ratio $1/3$. Their common arrivals may make the dominators dependent, which does not affect the argument. Total queue length is unaffected by the identity selected under a work-conserving priority discipline. Thus

$$
Q_j(t)\le Z_j(t),\qquad
\sup_t\mathbb E Q_j(t)\le\frac12,\qquad
\sup_t\mathbb E Q_j(t)^2< \infty.
\tag{36}
$$

Each dominator visits zero infinitely often almost surely. At those times the actual queue is empty, so every assigned job completes in finite time even though priorities can change.

In both modes, the conditional routing probability from each type to either server is at least $p(t)/2$. Realize the server choice by an independent uniform mark. The deterministic intervals $[0,p(t)/2]$ and $[1-p(t)/2,1]$ always lead to servers one and two respectively. For each edge they supply a nonhomogeneous Poisson subset of assignments of deterministic rate $\lambda_i p(t)/2$. Its integrated intensity diverges, hence every edge receives infinitely many jobs almost surely. Eventual service then proves

$$D_e(t)\longrightarrow\infty\quad\text{almost surely for every edge.}$$

This proof precedes and does not assume flag stabilization. Moreover, geometric tails give $\sum_n\Pr(Z_j(n)>\eta n)< \infty$ for every $\eta>0$. Between integers the queue is bounded by its initial length plus that interval's total Poisson arrivals; the latter also have summable linear-threshold tails. Borel--Cantelli yields

$$Q_j(t)/t\longrightarrow0\quad\text{almost surely.}$$

### Classification and consistency at every parameter

Fix any true $\theta$. When $\theta_e=\theta^0_e$, Poisson Chernoff inequalities imply

$$
\Pr_\theta(B_e(n))
\le2\exp\left(-\frac{\sqrt n}{2(\theta^0_e+1)}\right).
\tag{37}
$$

Here is a direct bound sufficient for (37). For $u>0$, the upper-tail rate
$(\theta+u)\log(1+u/\theta)-u$
is $\int_0^u\log(1+s/\theta)ds\ge u^2/[2(\theta+u)]$.
The lower-tail rate for $u\le\theta$ is at least $u^2/(2\theta)$; for $u>\theta$ the lower event is impossible. Apply these at $u=n^{-1/4}\le1$ and $\theta=\theta_e^0\ge1$. The resulting probabilities are summable, so equal-coordinate flags are eventually good at every sample level.

For a differing coordinate, the iid strong law gives
$|\widehat\theta_e(n)-\theta_e^0|\to|\theta_e-\theta_e^0|>0$;
its shrinking threshold means the flag is eventually bad at every sample level. There are only four coordinates and all counts tend to infinity. After an almost-surely finite time the current flags have their permanent correct classification, and any episode in progress then finishes in finite time.

It follows that at $\theta^0$ the policy eventually remains inactive. At every $\theta\ne\theta^0$, it eventually routes exactly by $q$ and always targets the lexicographically first differing coordinate, with its corresponding fixed priority rule.

For clarity, rate convergence does not require conditioning at this last stabilization time. For any edge its assignment count $A_e$ has predictable compensator $I_e(t)=\int_0^tx_e(s)ds$ and martingale $M_e=A_e-I_e$, with $\mathbb E M_e(t)^2\le\lambda_i t$. Doob's inequality gives

$$
\Pr\left\{\sup_{s\le2^k}|M_e(s)|>\eta2^k\right\}
\le\frac{\lambda_i}{\eta^2 2^k}.
$$

The series converges, so a dyadic comparison gives $M_e(t)/t\to0$ almost surely. The eventual routing regimes and $p(t)\to0$ imply

$$
\frac{D_e(t)}t\longrightarrow
\begin{cases}
x_e^0,&\theta=\theta^0,\\
q_e>0,&\theta\ne\theta^0,
\end{cases}
\qquad\text{almost surely},
\tag{38}
$$

using $D_e=A_e-Q_e$ and the sublinear backlog. At $\theta^0$ both optimal edges have positive limits, and at every other parameter all four edges do. Therefore (29) holds, and indeed its under-sampling event eventually fails almost surely for every fixed $b$.

### Finite expected active occupation at the distinguished parameter

An episode targeting edge $e=(i,j)$ at observed sample count $n$ can be charged to the pair $(e,n)$. Such a pair is selected at most once, because the episode ends with a new target completion and counts never decrease. Its selection event is contained in the fixed-stream event $B_e(n)$.

Conditional on the observed history at the episode's stopping-time start, its expected duration is at most

$$C_e=1/q_e+2/\mu_j.$$

If no target-type job is present, wait for its next Poisson arrival, of mean $1/q_e$, under the frozen routing. At most one non-target residual service can precede the target, with mean at most $1/\mu_j$ by exponential memorylessness, followed by one target service of mean $1/\mu_j$. If a target is already present or in service the bound only decreases. The target freeze is what makes this bound independent of future flags and the initial backlog.

Condition at the episode start and then sum by Tonelli. No independence of flag and episode selection is assumed. Equation (37) yields

$$
\mathbb E_{\theta^0}\int_0^\infty U(t)dt
\le\sum_e C_e\sum_{n\ge1}\Pr_{\theta^0}(B_e(n))
\le\frac{12688}{3}.
\tag{39}
$$

For the last constant, put $a_e=1/[2(\theta^0_e+1)]$ and use
$\sum_{n\ge1}2e^{-a_e\sqrt n}\le4/a_e^2$.
The type-one edges have $C_e=17/3$ and the type-two edges have $C_e=4$. Thus the finite sum equals
$16\sum_eC_e(\theta_e^0+1)^2=12688/3$.

### Literal limiting expected backlog at every parameter

For $\theta=\theta^0$, take a fixed reference policy with routing $x^0$ and FCFS. For $\theta\ne\theta^0$, take routing $q$ with the fixed priority determined by the first differing coordinate. Each reference system is a stable finite-class queue with total arrival rate strictly less than three per server. Its empty state is regenerative, with finite mean cycles; from empty its distribution converges to the stationary law. The geometric domination gives convergence of first moments as well.

Start reference and adaptive systems empty at time zero, driven by common system arrivals, routing marks, and potential-service clocks. Both are dominated by the same stationary $Z_j$ from (36). Let $S$ be the almost-surely finite time after which the limiting routing and service regime identified above holds. It need not be a stopping time, and we make no strong Markov assertion at $S$.

Fix $H>0$. The probability $\Pr(S>T-H)$ tends to zero. On its complement, at $\theta\ne\theta^0$ both systems' rules agree throughout $[T-H,T]$. At $\theta^0$ the service rules agree, and their routing can disagree only on sparse-mixture marks, with expected number at most $\int_{T-H}^Tp(t)dt\to0$. If each $Z_j$ visits zero during this window and there are no rule or routing disagreements, each actual/reference pair is simultaneously empty at that visit and its entire labelled state agrees thereafter.

For stationary positive recurrent $Z_j$, the probability of no zero visit in an interval of length $H$ tends to zero as $H\to\infty$. Thus, first taking $T\to\infty$ at fixed $H$, then $H\to\infty$, proves that the coupled states disagree with probability tending to zero. Their uniform second moments and Cauchy--Schwarz give convergence of expected type backlogs. This proves (2) for every parameter, not just boundedness.

At $\theta^0$, the reference has type one only at server one and type two only at server two, so

$$
\lim_T\mathbb E Q_1(T)=\frac{2/5}{3-2/5}=\frac2{13},\qquad
\lim_T\mathbb E Q_2(T)=\frac{3/5}{3-3/5}=\frac14.
\tag{40}
$$

The expected pending counts on the two unpreferred edges tend to zero.

### Capacity and exact regret asymptotics

In either mode every server's assigned intensity is at most $3/5$. Consequently, for every parameter and every $T$,

$$\mathbb E D_j(T)\le\mathbb E A_j(T)\le(3/5)T\le2T,$$

which is (3). At $\theta^0$, identity (25) gives exactly

$$
R_\pi^{\theta^0}(T)=
\frac9{10}\,\mathbb E\int_0^T
\bigl[U(t)+(1-U(t))p(t)\bigr]dt
+\sum_e\theta_e^0\mathbb E Q_e(T).
\tag{41}
$$

The weighted pending term is at most four by (36). Equations (35) and (39) therefore give (31), since
$(9/10)(12688/3)+4=19052/5$.
Moreover, monotone convergence and (40) imply

$$
C_\pi:=\frac9{10}\,\mathbb E\int_0^\infty U(t)(1-p(t))dt< \infty,
$$

$$
\sum_e\theta_e^0\mathbb E Q_e(T)\longrightarrow
4\cdot\frac2{13}+3\cdot\frac14=\frac{71}{52}.
$$

Substitution into (41) proves (30).

### Comparison with the asserted coefficient

At $\theta^0$, the optimal dual is $v=(4,3)$ and $w=(0,0)$. The inactive-edge reduced-cost gaps are $\phi_{12}=3$ and $\phi_{21}=1$. Changing only mean $\theta_{12}$ makes that edge optimal when the new mean exceeds four; changing only $\theta_{21}$ does so when its new mean exceeds three. Taking the KL infima at the thresholds gives

$$
K_{12}=3-\log4>0,\qquad
K_{21}=1-2\log(3/2)>0.
$$

Sequences approaching these thresholds can avoid isolated dual-degenerate alternative values, so imposing the intended nondegenerate subclass does not change the infima. The coefficient in [VKSW26, Theorem 1] is consequently

$$
\frac3{3-\log4}+\frac1{1-2\log(3/2)}>0.
\tag{42}
$$

Equation (30) has a zero limiting logarithmic coefficient. This is a counterexample to the stated theorem under its displayed condition, and also to a version with a liminf conclusion. The argument is not merely an observation of a gap in a published proof; it supplies the full policy and verifies all the relevant model assumptions. Theorem 2 is proved.

The same construction works for any deterministic measurable $p(t)\in(0,1]$ with $p(t)\to0$, $H(T)=\int_0^Tp(t)dt\to\infty$, and $H(T)=o(\log T)$. Its active-time bound is unchanged and $R_\pi^{\theta^0}(T)=(9/10)H(T)+O(1)$. The failure is therefore not specific to $\log\log T$. At other parameters this policy can have linear regret, as permitted by (29). It does not satisfy the efficiency condition used next.

## A replacement information lower bound

The preceding counterexample shows why a rate-free sampling condition cannot supply the quantitative likelihood comparison needed for a logarithmic lower bound. The general distinction between weak consistency and uniform efficiency is classical [SAE13]. We give the queue-specific argument, including the pending-job correction and the observed-history likelihood.

### Assumptions and statement

Allow known server slacks $\epsilon_j>0$ and write $c_j=\mu_j-\epsilon_j\in(0,\mu_j)$. Let $\mathcal P$ be the corresponding feasible routing polytope. A policy chooses predictable $x(t)\in\mathcal P$, retains all jobs, and uses nonanticipating work-conserving service. Rewards are nonnegative independent edge draws, independent of physical primitives, and are revealed only on completion. The reward family and its admissible parameter set $\Theta$ are fixed in advance. Assume the optima under the parameters considered below are unique.

The additional requirement is **uniform efficiency**:

$$
R_\pi^\xi(T)=o(T^a)
\quad\text{for every }\xi\in\Theta\text{ and every }a>0.
\tag{43}
$$

At the true $\theta$, fix a strictly complementary optimal dual and let $\phi_e>0$ be its reduced-cost gap for an inactive edge, meaning $x_e^\theta=0$. Define

$$
\operatorname{Alt}_e(\theta)=
\{\xi\in\Theta:\xi_f=\theta_f\ (f\ne e),\
x_e^\xi>0,\ x^\xi\text{ is the unique optimum}\},
$$

$$
K_e=\inf_{\xi\in\operatorname{Alt}_e(\theta)}
\operatorname{KL}(P_{\theta_e},P_{\xi_e}),
\qquad\inf\varnothing=\infty.
\tag{44}
$$

For alternatives used in the comparison assume the one-observation divergence is positive and finite and that the sequential reward likelihood is integrable. Poisson and interior Bernoulli alternatives satisfy the required factorization and integrability. If some alternatives have infinite divergence, omitting them does not improve the lower bound. All alternatives must remain within the chosen family; a Bernoulli mean cannot be increased beyond one.

**Theorem 3 (uniformly efficient feasible-rate lower bound).** Under these assumptions, for each inactive edge,

$$
\liminf_{T\to\infty}\frac{\mathbb E_\theta D_e(T)}{\log T}
\ge\frac1{K_e},
\tag{45}
$$

and

$$
\liminf_{T\to\infty}\frac{R_\pi^\theta(T)}{\log T}
\ge\sum_{e:\,x_e^\theta=0}\frac{\phi_e}{K_e}.
\tag{46}
$$

Here $1/\infty=0$ and $1/0=+\infty$; if $K_e=0$ the right side of (45) is infinite. No strict positivity is claimed when admissible confusing alternatives are absent. This theorem does not assert that (43) is the weakest sufficient condition.

### Nonnegative regret and true-environment under-sampling

The compensator and conservation identity (25) holds with nonnegative rewards. Both terms are nonnegative. If $v_i,w_j$ are optimal row potentials and capacity prices, duality gives for every feasible $x$,

$$
v^*(\theta)-\theta\cdot x
=\sum_e\phi_ex_e+\sum_jw_j\left(c_j-\sum_ix_{ij}\right)
\ge\sum_{e:\,x_e^\theta=0}\phi_ex_e.
$$

It follows that

$$
R_\pi^\theta(T)
\ge\sum_{e:\,x_e^\theta=0}\phi_e\mathbb E_\theta A_e(T)
\ge\sum_{e:\,x_e^\theta=0}\phi_e\mathbb E_\theta D_e(T).
\tag{47}
$$

Thus (43) implies $\mathbb E_\theta D_e(T)=o(T^a)$ for every $a>0$ on an inactive edge.

### Quantitative under-sampling probability under an alternative

Fix $\xi\in\operatorname{Alt}_e(\theta)$ and put $x'=x^\xi$, $x'_e>0$. The finite vertex set and uniqueness imply the existence of a finite constant $B$ such that

$$
(x'_e-x_e)_+\le B[v^*(\xi)-\xi\cdot x]
\quad\text{for all }x\in\mathcal P.
\tag{48}
$$

For example take the maximum, over nonoptimal vertices $v$, of
$(x'_e-v_e)_+/[v^*(\xi)-\xi\cdot v]$, and extend by convexity. This maximum is positive because the original optimum has zero $e$ coordinate and is nonoptimal under $\xi$.

Let $I_e(T)=\int_0^Tx_e(t)dt$ and
$G(T)=\int_0^T[v^*(\xi)-\xi\cdot x(t)]dt$.
If $I_e(T)< 3x'_eT/4$, integration of (48) gives
$G(T)>x'_eT/(4B)$. Hence

$$
\Pr_\xi\{I_e(T)< 3x'_eT/4\}
\le\frac{4B R_\pi^\xi(T)}{x'_eT}.
\tag{49}
$$

For the assignment count with compensator $I_e$, the process
$\exp[-sA_e+(1-e^{-s})I_e]$ is a nonnegative supermartingale. At $s=\log(3/2)$,

$$
\Pr_\xi\{A_e(T)\le x'_eT/2,\ I_e(T)\ge3x'_eT/4\}
\le e^{-\kappa x'_eT},
\quad\kappa=\tfrac14-\tfrac12\log(3/2)>0.
\tag{50}
$$

The feasible-rate domination used for (13) applies to total queue length under any nonanticipating work-conserving discipline, since service is type-independent exponential. In particular $\mathbb E_\xi Q_e(T)\le B_Q< \infty$ uniformly. From $D_e=A_e-Q_e$, (49)--(50), and Markov's inequality,

$$
\Pr_\xi\{D_e(T)\le x'_eT/4\}
\le\frac{4B R_\pi^\xi(T)}{x'_eT}
+\frac{4B_Q}{x'_eT}+e^{-\kappa x'_eT}
=o(T^{a-1})
\tag{51}
$$

for every $a>0$. The $O(T^{-1})$ queue term is $o(T^{a-1})$ for each such $a$. This quantitative probability bound is the step that weak condition (29) does not supply.

### Revealed-history change of measure

Let $E_T=\{D_e(T)\le x'_eT/4\}$. Equation (47) and Markov's inequality imply $\Pr_\theta(E_T)\to1$. Equation (51) gives the required polynomially small probability under $\xi$.

Only edge $e$'s revealed reward law changes between the two environments. All service, arrival, and policy kernels are identical conditional on the revealed history. Each next reward is exposed after the decision to complete its job, and its hidden value cannot have affected that decision. Sequential likelihood factorization and its expectation therefore yield

$$
\operatorname{KL}\bigl(\mathcal L_\theta(\mathcal H_T),
\mathcal L_\xi(\mathcal H_T)\bigr)
=\mathbb E_\theta D_e(T)
\operatorname{KL}(P_{\theta_e},P_{\xi_e}).
\tag{52}
$$

The history $\mathcal H_T$ contains actions, arrival and completion events, and revealed rewards. It excludes all unrevealed values in the analysis-only infinite reward streams. Inserting those latent streams into the likelihood would invalidate the finite-observation identity. The expected number of observations is finite because completions are bounded by exogenous arrivals; the assumed likelihood integrability justifies the conditional-expectation sum, or equivalently truncation followed by convergence. The physical delay contributes no extra likelihood factor.

Apply data processing to $\mathbf1_{E_T}$ and the binary-entropy bound to obtain

$$
\mathbb E_\theta D_e(T)\operatorname{KL}(P_{\theta_e},P_{\xi_e})
\ge\Pr_\theta(E_T)\log\frac1{\Pr_\xi(E_T)}-\log2.
\tag{53}
$$

For any $0< a< 1$, divide by $\log T$ and use (51). The right side has liminf at least $1-a$. Let $a\downarrow0$, then optimize over legal alternatives. This proves (45), including its empty-set and zero-infimum conventions. Finally use (47) and the finite sum of nonnegative terms to get (46). Theorem 3 is proved.

## An extension allowing arbitrary degeneracy and additional constraints

The basis certificate in Theorem 1 uses nondegeneracy to turn a unique vertex optimum into strict negativity of every reduced cost of its chosen basis. A degenerate vertex can have different optimal bases for different objectives, even when the primal point stays optimal. We now replace the basis test by a sufficient certificate that fixes only the common primal optimizer. It allows arbitrary degeneracy without changing the sample threshold or regret constants.

Robust optimality for uncertain LP objectives and outer approximation are established subjects; Gao and Inuiguchi [GI23] study these questions directly. We use an elementary enclosing cross-polytope as a certificate within the queue-learning theorem, not as a claim to invent geometric robust optimality.

### Extended theorem and certificate

Let $\mathcal F$ be any known nonempty compact polytope contained in the physical routing polytope $\mathcal P$. It may impose additional linear allocation constraints and may be lower-dimensional or arbitrarily degenerate. Assume the true objective has a unique maximizing vertex $x^*$ over $\mathcal F$. Define its vertex gap $\Delta$ over the other vertices of $\mathcal F$, and define $m_e$, $x^{(e)}$, and $q^0$ as in (5), with optimization over $\mathcal F$. If $\mathcal F$ has one vertex, use it forever as before.

At a decision time write $a=\widehat\theta$ and choose an empirical maximizing vertex $v\in\mathcal F$. Keep exactly the confidence radii and box from (6)--(7). For each edge $e$ and sign $\sigma\in\{-1,1\}$, form the objective

$$
c^{e,\sigma}=a+\sigma M r_e u_e,
\tag{54}
$$

where $u_e$ is the coordinate unit vector. Solve the $2M$ LPs maximizing these objectives over $\mathcal F$. Certify $v$ if and only if

$$
\max_{x\in\mathcal F}c^{e,\sigma}\cdot x
=c^{e,\sigma}\cdot v
\quad\text{for every }e,\sigma.
\tag{55}
$$

Different tests may use different optimal bases and different dual witnesses. Some coordinates of $c^{e,\sigma}$ may be negative or exceed one; these are optimization objectives used for certification, not reward parameters. If numerical exactness cannot be established, the test must refuse certification. Replace only the certificate step of the previous policy by (55); retain the same coins, exploration matrix, stored vertex, and timestamp refresh rule.

**Theorem 4 (degenerate feasible-subpolytope upper bound).** Under the physical and bounded-reward assumptions of Theorem 1, let $\mathcal F\subseteq\mathcal P$ be as above, without any primal or dual nondegeneracy hypothesis. The policy using (54)--(55) satisfies exactly bound (11), with $\Delta$ and the optimum taken over $\mathcal F$. The comparator is $\max_{x\in\mathcal F}\theta\cdot x$. It satisfies the all-time physical capacity constraint (3), retains every job, and has the same literal expected-backlog limit (12). Initialization uses $M$ linear optimization calls over $\mathcal F$; each slot uses at most $2M+1$ calls. There is no enumeration of vertices or dependence on the smallest positive basic coordinate or routing rate.

The oracle count describes arithmetic optimization operations. It is not a claim of bounded rational bit complexity for irrational confidence radii or arbitrary numerical solvers. The theorem uses exact optimization and equality certificates. A conservative numerical refusal rule guarantees soundness only; to inherit the regret bound it must also be proved to accept on the positive-margin event in (58), for example by verified primal-dual certificates. The test is sufficient for robust optimality over the original box; it need not be necessary.

### Soundness of the enclosing certificate

The full unclipped box $\{a+d:|d_e|\le r_e\}$ lies in

$$
\operatorname{conv}\{a+\sigma M r_e u_e:
e\in\mathcal E,\ \sigma\in\{-1,1\}\}.
\tag{56}
$$

To verify this directly, put $t_e=d_e/r_e$ and
$w_e^+=\max(t_e,0)/M$, $w_e^-=\max(-t_e,0)/M$.
These weights sum to $M^{-1}\sum_e|t_e|\le1$; the weighted displacement from $a$ is exactly $d$. Put any remaining weight on $a$, which itself is the midpoint of either opposite pair of axis points. This produces a convex combination of the points in (56). Our radii are positive at every finite decision time. If a different implementation admits zero radii, the corresponding displacements and weights are zero; if all radii are zero, the empirical LP alone suffices.

If $v$ maximizes each objective in (56), then for every $x\in\mathcal F$ its optimality inequalities may be multiplied by the convex weights and summed. Hence it maximizes every objective in their convex hull, and therefore every objective in the clipped box $\mathcal C_n$. A successful certificate on $G_n$ is thus truly optimal, regardless of how many bases represent $v$.

### Success at the unchanged sample threshold

The proof of (17) actually gives the coordinatewise inequalities

$$
m_er_e\le\frac{\Delta}{16M}\quad\text{for every edge},
\qquad\sum_e m_er_e\le\frac{\Delta}{16},
\tag{57}
$$

on the good event when $S_n\ge K\log(n+2)$. The argument uses only $q_e^0\ge m_e/M$, $m_e\le\Lambda$, geometric queue domination, and the vertex gap. All hold for $\mathcal F\subseteq\mathcal P$.

On $G_n$, $|a_e-\theta_e|\le r_e$. For every other vertex $w\in\operatorname{vert}(\mathcal F)$ and each axis objective,

$$
\begin{aligned}
c^{e,\sigma}\cdot(x^*-w)
&\ge\theta\cdot(x^*-w)-\sum_fm_fr_f-Mm_er_e\\
&\ge\Delta-\Delta/16-\Delta/16
=7\Delta/8>0.
\end{aligned}
\tag{58}
$$

The same inequality without its last loss term makes $x^*$ the unique empirical optimum. Thus the empirical vertex selected in the first LP is $v=x^*$, and all $2M$ axis tests succeed. This argument uses the finite vertex representation of a compact polytope only in the proof; it does not enumerate vertices in the algorithm and does not require any feasible direction associated with a degenerate basis.

### Transfer of the stochastic argument

We spell out exactly what is reused. Every allocation remains in $\mathcal F\subseteq\mathcal P$, so its row sums and server intensity caps are unchanged. The proposal-process construction, geometric domination, prefix confidence bound, and adaptive exploration martingale therefore apply with the same constants. The two certificate implications used in (19) are:

1. A successful certificate on $G_n$ is truly optimal.
2. On the combined good event, $S_n\ge K\ell_n$ forces a successful current certificate.

The convex-hull proof establishes the first; (57)--(58) establish the second. Thus the same event $F_n$ has probability at most $C(n+2)^{-12}$. The pathwise exploration count (20), recent-wrong-certificate estimate (21), and independent-coin freshness argument (22)--(24) depend on no further feature of a basis, and give the same bounds. The completion identity (25) is physical and unchanged, proving (11) for the new comparator. Finally (26) still gives convergence in probability to the unique $x^*$; the finite-window coupling (27)--(28) and uniform second moments prove (12). This proves Theorem 4 with all assumptions and constants specified.

### Optimizing the exploration coverage

The dimension factor in the exploration coverage can be replaced by a property of the feasible polytope. After obtaining $m_e$, let $\mathcal E_+=\{e:m_e>0\}$ and solve one additional LP:

$$
\eta^*=\max\{\eta:q\in\mathcal F,\ q_e\ge\eta m_e
\text{ for all }e\in\mathcal E_+\},
\qquad\kappa=1/\eta^*.
\tag{59}
$$

The set $\mathcal E_+$ is nonempty because the total arrival rate is positive. The averaged allocation (5) proves $\eta^*\ge1/M$, while $q_e\le m_e$ proves $\eta^*\le1$. Hence $1\le\kappa\le M$. Use an optimizing $q$ as the exploration allocation instead of the coordinatewise average.

**Corollary 4.1 (optimized feasible exploration).** All statistical and queue conclusions of Theorem 4 hold after the replacement below. Initialization now uses $M+1$ LP calls, including the coverage optimization (59); each slot still uses at most $2M+1$ calls. Replace $K$ everywhere, including its occurrence in $N_0$, by

$$
K_\kappa=1+\frac{4096\kappa M^2\Lambda}{\Delta^2}
+\frac{32\kappa M(b_0+64)}{\Delta}.
\tag{60}
$$

**Proof.** The only coverage property required for the completion threshold is $q_e\ge m_e/\kappa$. The first principal term of $q_eK_\kappa/2$ is at least
$2048M^2m_e\Lambda/\Delta^2\ge2048M^2m_e^2/\Delta^2$.
On a large edge the second term is
$16M m_e(b_0+64)/\Delta>b_0+64$.
These imply both (17) and $q_eK_\kappa\ge128$, which were precisely the two inequalities used in the arrival and radius bounds. All confidence, queue, exploration-count, and freshness estimates are otherwise unchanged. This proves the claim.

The coverage optimum also has the exact minimax characterization

$$
\eta^*=\min_{p\in\mathcal D(\mathcal E_+)}
\max_{q\in\mathcal F}\sum_{e\in\mathcal E_+}p_e\frac{q_e}{m_e},
\tag{61}
$$

where $\mathcal D$ denotes the probability simplex. For fixed $q$, the minimum over $p$ is $\min_e q_e/m_e$. The compact convex feasible sets and bilinear payoff permit interchange of minimum and maximum by finite-dimensional minimax, equivalently LP duality. This proves (61). It identifies the least-covered relative coordinate of the best feasible exploration allocation. Neither this classical max-min LP nor the minimax principle is claimed as new, and $K_\kappa$ is not asserted to be a statistically optimal regret coefficient.

### An exact degenerate instance

Take $K_{2,2}$, $\lambda_1=\lambda_2=1/2$, $\mu_1=\mu_2=3/2$, and $\epsilon=1/2$, so each server cap is one. The physical routing polytope contains

$$
v=(x_{11},x_{12},x_{21},x_{22})=(1/2,0,1/2,0).
$$

Its standard-form equality matrix has rank four and six nonnegative variables: four flows and two slacks. At this point only $x_{11},x_{21},s_2=1$ are positive. Consequently every basis representing it is degenerate. For
$a=(4/5,1/5,7/10,1/10)$ it is the unique optimum, of value $3/4$. Let every radius be $1/100$. Each of the eight axis objectives changes a row advantage by at most $4/100$, whereas both initial row advantages are $3/5$. Therefore every test retains server one as the preferred server for both types and (55) passes. This example shows a case covered by Theorem 4 beyond the assumptions of Theorem 1. Exact rational feasibility, primal-dual objective equality, and the rank/support calculation can be checked independently of simulation.

# Part II. Complete joint information and the zero-coefficient region

This section uses the queue and feasible-rate definitions of Part I. All rewards in this section are independent Bernoulli variables with parameter vector in the open cube \(\Theta=(0,1)^M\). Let \(F\subseteq P\) be any known nonempty compact polytope. The benchmark and policy rates both use \(F\). Theorems J1 and J2 allow any service laws independent of the unknown reward parameter, including the general-service laws treated later. Their proofs use only predictable assignment rates, retention until completion, and the completion accounting identity. The bounded-regret policy theorem J3 initially uses the exponential-service assumptions. No nondegeneracy or strict complementarity is assumed.

## The complete confounding set

Fix a parameter \(\theta\) at which \(x^*\) is the unique maximizer. Put \(S=\{e:x_e^*>0\}\), \(g_\theta(x)=\theta\cdot(x^*-x)\), and

\[
K=\operatorname{cone}(F-x^*),\qquad
B(\theta)=\{\xi\in(0,1)^M:\xi_S=\theta_S,\ \max_{x\in F}\xi\cdot x>\xi\cdot x^*\}.
\tag{J1}
\]

Here the cone is the closed finitely generated polyhedral cone. Write \(d(p,q)=p\log(p/q)+(1-p)\log((1-p)/(1-q))\). Define

\[
C_F(\theta)=\inf_{w\in K}\left\{-\theta\cdot w:
\sum_{e\notin S}w_e d(\theta_e,\xi_e)\ge1\quad\hbox{for every }\xi\in B(\theta)\right\}.
\tag{J2}
\]

If \(B(\theta)\) is empty the constraints are vacuous and the value is zero. For \(w\in K\), coordinates outside \(S\) are nonnegative. Coordinates in \(S\) need not be nonnegative: forcing all coordinates of \(w\) to be positive would destroy conservation and give the wrong problem.

**Theorem J1 (joint feasible-rate information lower bound).** Suppose the policy is uniformly efficient: \(R_\pi^\xi(T)=o(T^a)\) for every \(\xi\in\Theta\) and every \(a>0\). Then

\[
\liminf_{T\to\infty}\frac{R_\pi^\theta(T)}{\log T}\ge C_F(\theta).
\tag{J3}
\]

The theorem holds for every unique optimizing \(\theta\), including degenerate polytopes. It is a queue-specific realization of the classical joint change-of-measure/Graves--Lai allocation principle; the principle itself is prior work. It does not assert attainability for an arbitrary \(F\).

**Proof.** If \(F\) is a singleton, the assertion follows from nonnegativity. Otherwise let \(V\) be its finite vertex set and define

\[
\kappa_\theta=\min_{v\in V\setminus\{x^*\}}
\frac{g_\theta(v)}{\|v-x^*\|_1}>0.
\]

A convex vertex decomposition and the triangle inequality imply
\(g_\theta(x)\ge\kappa_\theta\|x-x^*\|_1\) for all \(x\in F\).
The exact completion identity gives
\(R_\pi^\xi(T)=E_\xi\int_0^T g_\xi(x(t))dt+\sum_e\xi_e E_\xi Q_e(T)\), with both terms nonnegative. At \(\theta\), it follows that
\(E_\theta\int_0^T\|x(t)-x^*\|_1dt=o(T^a)\) for every \(a>0\).

Fix \(\xi\in B(\theta)\), and set \(h=\max_F\xi\cdot x-\xi\cdot x^*>0\). For the observable average chosen rate \(\bar x_T=T^{-1}\int_0^T x(t)dt\), consider
\(E_T=\{\|\bar x_T-x^*\|_1\le h/(2\|\xi\|_\infty)\}\).
The previous bound implies \(P_\theta(E_T)\to1\). On \(E_T\), the average assignment loss at \(\xi\) is at least \(h/2\), hence
\(P_\xi(E_T)\le2R_\pi^\xi(T)/(hT)=o(T^{a-1})\).
This argument does not require a unique optimum at \(\xi\); it uses only a strict advantage over \(x^*\).

The physical primitives and routing randomizations have parameter-independent conditional laws. Every revealed reward is the next independent reward on its edge. The observed-history likelihood chain rule therefore gives

\[
\operatorname{KL}(P_\theta^{H_T},P_\xi^{H_T})
=\sum_e E_\theta D_e(T)d(\theta_e,\xi_e).
\tag{J4}
\]

Interior Bernoulli parameters make every log-likelihood increment bounded for a fixed pair. There are finitely many arrivals in finite time with integrable count, so truncation of the history and dominated convergence justify this identity. A pending, unobserved reward contributes no likelihood factor. Data processing to \(1_{E_T}\) yields

\[
\liminf_{T\to\infty}\frac{\sum_e E_\theta D_e(T)d(\theta_e,\xi_e)}{\log T}\ge1.
\tag{J5}
\]

Indeed the binary relative entropy is at least
\(P_\theta(E_T)\log(1/P_\xi(E_T))-\log2\); first use any \(a\in(0,1)\), then let \(a\downarrow0\).

Take a sequence on which the regret ratio has its finite liminf, the infinite case being immediate. Set
\(w_T=[E_\theta\int_0^T x(t)dt-Tx^*]/\log T\).
Then \(w_T\in K\), \(\|w_T\|_1\le R_\pi^\theta(T)/(\kappa_\theta\log T)\), and
\(-\theta\cdot w_T\le R_\pi^\theta(T)/\log T\).
A subsequence converges to \(w\in K\). For \(e\notin S\), conservation gives
\((w_T)_e=E A_e(T)/\log T\ge E D_e(T)/\log T\).
Since \(d(\theta_e,\xi_e)=0\) on \(S\), (J5) and convergence imply every constraint in (J2). The same limit \(w\) works for all fixed \(\xi\), with no exchange of an infimum and a limit. Its cost is at most the selected liminf. This proves (J3). Notice that this lower-bound argument needs no bounded pending-queue correction: nonnegativity and \(D\le A\) suffice. \(\square\)

## Finiteness and an exact zero-information criterion

Let \(u_e=\theta_e\) for \(e\in S\) and \(u_e=1\) otherwise. This vector is a testing objective, not an admissible interior parameter.

**Theorem J2 (one-LP test for zero joint coefficient).** For a unique maximizing \(\theta\),

\[
C_F(\theta)=0
\quad\Longleftrightarrow\quad B(\theta)=\varnothing
\quad\Longleftrightarrow\quad
\max_{x\in F}u\cdot x=u\cdot x^*.
\tag{J6}
\]

If the confusing set is nonempty, then \(0< C_F(\theta)< \infty\). The last equality can be decided by one linear optimization call after the support of the true optimizer is given. It is not a statistical procedure that knows this support in advance.

**Proof.** If \(F\) is a singleton, its cone is \({0}\), its confusing set is empty, and all three quantities in (J6) have the stated values. Otherwise the strictly positive \(\kappa_\theta\) above is available. Since \(x^*_{S^c}=0\) and every feasible rate is nonnegative, increasing each unobserved coordinate to one is simultaneously worst for the optimality of \(x^*\). If \(x^*\) remains optimal for \(u\), it remains optimal for every \(\xi\) agreeing on \(S\). Conversely, a strict advantage of some \(v\) at \(u\) persists when all coordinates outside \(S\) are moved slightly below one, producing an interior confusing parameter. This proves the second equivalence, including equality cases at the boundary.

For positivity fix one \(\xi\in B(\theta)\). Put \(d_{\max}=\max_e d(\theta_e,\xi_e)< \infty\), which is positive. The vertex inequality above extends by scaling and addition to
\(-\theta\cdot w\ge\kappa_\theta\|w\|_1\) on \(K\). Every feasible \(w\) in (J2) therefore has cost at least \(\kappa_\theta/d_{\max}>0\).

For finiteness choose a rate \(q\in F\) positive on every coordinate that is positive somewhere in \(F\), for example the mean of the coordinate maximizers. Write \(m_e=\max_F x_e\), let \(E_0=\{e\notin S:m_e>0\}\), and let \(\Delta=\min_{v\ne x^*}g_\theta(v)>0\). The set \(E_0\) is nonempty whenever \(B(\theta)\ne\varnothing\). Every confusing parameter makes some vertex \(v\ne x^*\) better, so
\(\sum_{e\in E_0}m_e|\xi_e-\theta_e|>\Delta\).
Weighted Cauchy--Schwarz and Bernoulli Pinsker give

\[
\sum_{e\in E_0}q_e d(\theta_e,\xi_e)
\ge 2\sum_{e\in E_0}q_e(\xi_e-\theta_e)^2
\ge\frac{2\Delta^2}{\sum_{e\in E_0}m_e^2/q_e}>0.
\tag{J7}
\]

The last bound is uniform over \(B(\theta)\). Thus a sufficiently large finite multiple of \(q-x^*\) is feasible in (J2). If the confusing set is empty, \(w=0\) has cost zero. \(\square\)

Theorem J2 characterizes the value of the information lower program, not the attainable rate at every boundary point. In particular, zero lower coefficient alone does not prove bounded regret. The next result gives a concrete sufficient strictness condition.

## Bounded expected regret when the optimizer reveals all needed information

Retain the sparse-certificate policy of Part I, but replace its basis or cross-polytope certificate by the following exact box certificate. Choose an empirical maximizing vertex \(v\). Certify it if it maximizes every corner objective of the clipped confidence box. The box has at most \(2^M\) corners; thus this variant is finite but is not claimed to be an efficient polynomial oracle implementation. All exploration coins, the covering allocation, timestamp refresh, and confidence radii remain exactly as in Part I. Call the resulting policy \(\pi_{\mathrm{box}}\).

**Theorem J3 (strict free-information region).** The policy \(\pi_{\mathrm{box}}\) has the Part I \(O(\log T)\) completion-regret guarantee at every unique optimum over \(F\). At any such \(\theta\) satisfying

\[
\gamma=\min_{v\in\operatorname{vert}(F),\ v\ne x^*}u\cdot(x^*-v)>0,
\tag{J8}
\]

it has bounded expected cumulative assignment regret and hence
\(\sup_{T\ge0}R_{\pi_{\mathrm{box}}}^\theta(T)< \infty\).
It is horizon-free and is not given \(\gamma\), \(\theta\), or \(S\). Its expected type backlogs converge to the Part I stationary formula. Singleton polytopes again have bounded regret by constant routing.

**Proof.** A vertex optimal at every corner is optimal throughout their convex hull, giving certificate soundness. The baseline small-radius estimate forces a unique common optimum throughout the box after \(K\log(n+2)\) exploratory slots on its good event. Hence its confidence, exploration, recent-wrong-certificate and certificate-freshness estimates (19)--(26) remain valid without any basis nondegeneracy. In particular, the expected total number of wrong exploitation slots is finite. More quantitatively their probabilities, for sufficiently large slot index \(k\), are bounded by \(C_1 k^{-12}+C_2e^{-c\sqrt{k}}\), after changing finite constants.

Fix a large \(n\), and inspect the slots in \([\lceil n/2\rceil,n-1]\). By a union bound the probability of any wrong exploitation there is at most \(C_3n^{-11}+C_4 n e^{-c\sqrt{n/2}}\). Every actual exploration indicator is bounded by its independently predefined coin, whose success probability is at most \(\beta/\sqrt{k+1}\). A Chernoff bound shows that the probability of more than \(n/8\) exploration slots in this window is at most \(e^{-c_1 n}\), for all sufficiently large \(n\). On the complementary events there are at least \(n/4\) slots using \(x^*\).

Let \(A_e^*(n)\) count assignments on edge \(e\) in completed slots before \(n\) whose slot-start decision was \(x^*\). For each \(e\in S\), apply the same exponential-martingale argument as (15) to the adaptively selected slots using the fixed matrix \(x^*\). It gives
\[
P\{A_e^*(n)< x_e^*n/8,\ \#\{x^*\text{ slots before }n\}\ge n/4\}
\le e^{-x_e^*n/32}.
\tag{J9}
\]
The bound concerns only assignments in those slots; other assignments need not be discarded. The stationary geometric envelope further gives
\(P\{Q_j(n-1)>x_e^* n/16\}\le C_e e^{-c_e n}\).
Consequently, except for a summable probability bounded by the errors above,
\(D_e(n-1)\ge x_e^*n/16\) simultaneously for \(e\in S\). Thus every radius on \(S\) is \(O_\theta(\sqrt{\log n/n})\). No shrinking radius is required on \(S^c\).

On the confidence event, any \(\zeta\) in the clipped box satisfies \(|\zeta_e-\theta_e|\le2r_e\) on \(S\) and \(\zeta_e\le1\) on \(S^c\). For every other vertex,
\[
\zeta\cdot(x^*-v)
\ge u\cdot(x^*-v)-2\sum_{e\in S}m_e r_e
\ge\gamma-2\sum_{e\in S}m_e r_e>0
\tag{J10}
\]
for sufficiently large \(n\). The empirical objective itself belongs to the clipped box, so the empirical optimizer is \(x^*\), and the exact box certificate succeeds. The probability of certificate failure is therefore summable. Exploration can occur only on such a failure, so its expected total count is finite. Combining this fact with the already summable wrong exploitation and the uniformly bounded pending term proves bounded completion regret. Finally the unchanged probability estimate (26) and finite-window coupling prove the literal backlog limit. \(\square\)

This sufficient strict region may be empty for some routing geometries, including the symmetric two-matching cycle treated later. It also occurs for full physical routing polytopes. For one type with arrival rate one and two servers with retained capacities \(c_1=c_2=3/4\) and service rates \(\mu_1=\mu_2=1\), the full feasible set is the segment between \((3/4,1/4)\) and \((1/4,3/4)\). If \(\theta_1>\theta_2\), the first endpoint is optimal, its support contains both edges, and \(\gamma=(\theta_1-\theta_2)/2>0\). Thus the same physically admissible policy has bounded expected regret on this entire nonempty parameter region. We do not infer that (J8) is necessary for bounded regret, and make no claimed classification of the boundary \(\gamma=0\).

# Part III. General-service accounting, envelopes and logarithmic guarantees

## 1. Setting and precise service assumptions

Retain the finite bipartite graph, independent type-Poisson arrivals of rates
`lambda_i > 0`, bounded independent edge rewards, and the predictable routing
polytope from Part I. Replace the exponential server service law
by the following assumption. At server `j`, service requirements are iid copies of
a nonnegative finite random variable `B_j`, with

\[
0< b_{1j}:=\mathbb E B_j< \infty,\qquad
\mu_j=b_{1j}^{-1},\qquad 0< c_j< \mu_j.
\tag{GS1}
\]

Service laws depend on the server but **not** on customer type. Service requirements
are independent of edge rewards, all arrival primitives, and all unused routing
randomness. A new job's service requirement is not available to the routing decision.
The service discipline is nonpreemptive FCFS, including a consistent instantaneous
completion convention for zero-sized jobs. The initial system is empty. Every job
is retained and is never rerouted. The policy selects a predictable `x(t)` in

\[
\mathcal P_c=\{x\ge0:\sum_jx_{ij}=\lambda_i,
\quad\sum_ix_{ij}\le c_j\}.
\tag{GS2}
\]

The upper-bound policy may optimize over any known nonempty compact polytope
`F subset P_c`, as in the original Theorem 4. Its unique maximizing vertex is `x*`;
`Delta` is the positive gap to the other vertices, not to all other feasible points.
For a singleton `F`, the separate constant-routing statement applies.

Two service-moment assumptions will be kept distinct:

* **(M2):** `b_2j = E B_j^2 <  infinity` for every server.
* **(EXP):** `m_j(s) = E exp(s B_j) <  infinity` for some `s > 0` at every server.

EXP implies M2. The policy itself needs the feasible caps and the mean-rate input,
not the service density or the exponential-moment constants. Constants in its
analysis depend on the actual service laws; there is no uniform bound over all
light-tailed laws with only their means fixed.

## 2. A samplewise FCFS envelope under adapted routing

At each server create an independent proposal Poisson process of rate `c_j`. Give
each proposal a fresh independent service mark of law `B_j`, an independent uniform
mark, and all needed reward marks. At a proposal at time `t`, accept it as type `i`
with probability `x_ij(t)/c_j`; otherwise it is a phantom. The acceptance decision
does not inspect the fresh service or reward mark. The policy does not observe
phantoms.

The marked accepted process has predictable compensator

\[
x_{ij}(t)\,dt\,\mathcal L(B_j)(db)\,P_{\theta_{ij}}(dy).
\tag{GS3}
\]

Its aggregated type intensities are the deterministic `lambda_i`. Equivalently, the
conditional kernel is a type-i exogenous Poisson event followed by server choice
`x_ij/lambda_i` and independent fresh service and reward marks. The marked
point-process construction therefore realizes the original physical model in law.
It does **not** assert that each adaptively thinned server input is a homogeneous
Poisson process. The exclusion of size-aware acceptance is essential to (GS3).

Let the envelope at server `j` accept every proposal, retain every job, and process
its service marks FCFS. Start the envelope with its stationary `M/G/1` state, using
an independent proposal past and the same future proposals as the actual queue.
Its traffic intensity is `rho_j=c_j b_1j< 1`.

**Lemma GS1 (jobwise envelope).** Every actual job completes no later than the
corresponding envelope job. Consequently, at every deterministic time,

\[
Q_j(t)\le \bar N_j(t),\qquad W_j(t)\le\bar W_j(t)
\quad\text{samplewise}.
\tag{GS4}
\]

Here `Q_j` counts jobs including service, `W_j` is unfinished work, and barred
quantities denote the stationary envelope. The same domination holds for any fixed
feasible routing reference system.

**Proof.** Enumerate the envelope's future jobs in arrival order. Their departure
times satisfy `Dbar_k=max(A_k,Dbar_(k-1))+B_k`, with the stationary initial workload
inserted before them. Actual accepted jobs are an adapted subsequence `k_1,k_2,...`.
Their recursion is `D_l=max(A_(k_l),D_(l-1))+B_(k_l)`. Inductively
`D_(l-1)< =Dbar_(k_(l-1))< =Dbar_(k_l-1)`, so `D_l< =Dbar_(k_l)`. Each actual job
remaining at time `t` is therefore an envelope job remaining at `t`; this proves the
count inequality. The workload inequality follows from monotonicity of the workload
reflection map under deletion of nonnegative input marks. The same argument starts
with the actual empty list and any stationary envelope initial list. Adaptation of
the accepted subsequence causes no problem for this deterministic comparison. QED.

Every individual job finishes almost surely: it has only finitely many predecessors
at its arrival, and all their service requirements are finite. No memorylessness or
exponential potential-service clock is used.

The classical stationary `M/G/1` mean is

\[
\bar q_j:=\mathbb E\bar N_j
=\rho_j+\frac{c_j^2 b_{2j}}{2(1-\rho_j)}.
\tag{GS5}
\]

Under M2 it is finite. This formula is Pollaczek--Khintchine, not a new result. One
derivation uses the embedded departure chain
`N_(k+1)=(N_k-1)_+ + A_(k+1)`, where, conditional on the next service length `b`,
`A_(k+1)` is Poisson(`c_j b`). Its stationary generating function is

\[
\mathbb E z^{\bar N_j}
=\frac{(1-\rho_j)(z-1)m_j(c_j(z-1))}
{z-m_j(c_j(z-1))}.
\tag{GS6}
\]

Initially the identity is interpreted at `0< =z< 1` via the Laplace transform.
Its derivative at one yields (GS5), including the infinite-mean conclusion when
`b_2j=infinity`. Level crossing and PASTA identify the post-departure and ordinary
stationary count distributions. Under EXP, (GS6) also holds at any `z>1` for which
`m_j(c_j(z-1))< z`. To justify finiteness rather than assume analytic continuation,
apply the drift test `V(n)=z^n` to the embedded chain: outside zero its conditional
expectation is `m_j(c_j(z-1)) V(n)/z`, a strict contraction. Truncation and stationary
limits give a finite exponential moment, after which the generating-function
algebra is legitimate.

## 3. Finite-second-moment accounting and information transfer

Let

\[
G_\pi^\theta(T)=\mathbb E_\theta\int_0^T
\bigl[v^*(\theta)-\theta\cdot x(t)\bigr]dt
\]

be the expected assignment loss of the **actual completion-feedback policy**.

**Theorem GS2 (physical loss and likelihood transfer under M2).** For every
predictable feasible-rate FCFS policy satisfying GS1--GS2 and M2, with reward means
in `[0,1]`,

\[
R_\pi^\theta(T)=G_\pi^\theta(T)
+\sum_e\theta_e\mathbb E_\theta Q_e(T),
\qquad
0\le R_\pi^\theta(T)-G_\pi^\theta(T)\le B_Q:=\sum_j\bar q_j.
\tag{GS7}
\]

It also obeys the original all-time capacity condition

\[
\mathbb E_\theta D_j(T)\le c_jT\quad(T\ge0).
\tag{GS8}
\]

For two reward environments `theta,xi` with unchanged physical primitives and
finite one-observation divergences `k_e=KL(P_theta_e,P_xi_e)`, assume the sequential
log likelihood is integrable. Their revealed-history divergence is

\[
\operatorname{KL}(\mathcal L_\theta(H_T),\mathcal L_\xi(H_T))
=\sum_e k_e\mathbb E_\theta D_e(T).
\tag{GS9}
\]

Thus its deficit relative to the assigned-sample information is bounded uniformly:

\[
0\le\sum_e k_e\mathbb E_\theta A_e(T)
-\operatorname{KL}(\mathcal L_\theta(H_T),\mathcal L_\xi(H_T))
\le\sum_j\bar q_j\max_{i:(i,j)\in\mathcal E} k_{ij}.
\tag{GS10}
\]

An empty maximum is zero. These statements preserve any already proved logarithmic
coefficient for assignment loss or information for the same policy. They do not
prove that an instantaneous-feedback policy has the same actions when run with
delayed observations.

**Proof.** Conservation gives `D_e=A_e-Q_e`. The predictable assignment compensator
is `E A_e(T)=E integral x_e`. A hidden reward cannot affect its own service or
completion before being revealed; completed rewards therefore have expected value
`theta_e E D_e`, even though decisions use previous completed rewards. This gives
(GS7). Lemma GS1 and (GS5) bound the pending term. Similarly
`E D_j< =E A_j=E integral sum_i x_ij< =c_jT`, proving (GS8).

For (GS9), expose only the actual observed history in chronological order. Arrival,
service, and policy kernels are identical in the two environments conditional on
that history; the age-dependent service hazard in a nonexponential system is still
the same kernel in the two environments. At a reward reveal, the only new likelihood
factor is that reward's edge-law ratio. The job's unobserved reward did not determine
its completion. Conditional expectation of these factors and integrability yield
(GS9). Unrevealed latent reward streams are excluded from `H_T`. Subtract using
`A-D=Q`, then apply (GS4)--(GS5), to prove (GS10). QED.

**Corollary GS2.1 (the manuscript's lower bound beyond exponential service).**
The original Theorem 3, with its precise uniform-efficiency condition, unique
optima, legal alternatives, and strictly complementary dual gaps, remains valid
for the present FCFS model under M2. In particular the same `K_e` and `phi_e`
give equations (45)--(46) of the original paper. The original proof's sole
queue-specific input beyond (GS9) was a uniform first-moment pending bound in (51);
replace it by (GS5). The Poisson assignment exponential martingale and all
geometric/duality arguments are unchanged. This corollary does not extend to
arbitrary service disciplines without a separate envelope proof.

## 4. Literal limiting type backlogs under only M2

This theorem is useful independently of the sparse-certificate learner. A uniform
bound on mean queue lengths alone does not imply the required limit.

**Theorem GS3 (limiting backlog for convergent routing).** Assume GS1--GS2 and M2.
Suppose a policy fixes a feasible routing matrix `x_n` on every unit slot and

\[
\Pr\{x_n\ne x^*\}\longrightarrow0
\tag{GS11}
\]

for a deterministic feasible matrix `x*`. Put `a_j*=sum_i x_ij*`. Then

\[
\lim_{t\to\infty}\mathbb E Q_i(t)
=\sum_j x^*_{ij}
\left[b_{1j}+\frac{a_j^* b_{2j}}
{2(1-a_j^*b_{1j})}\right]< \infty.
\tag{GS12}
\]

For `a_j*=0`, the summand is zero. In particular this proves [VKSW26]'s literal
limit `lim_t(t lambda_i-sum_j E D_ij(t))`, because the expression equals `E Q_i(t)`.
This is equality convergence in probability of discrete routing choices, not the
weaker statement `x_n -> x*` merely in norm; a corresponding norm theorem would need
an additional coupling estimate and is not claimed here.

**Proof.** Fix a backward window length `H` and `u=t-H`. At time `u`, start a
reference system in the stationary marked FCFS distribution for routing `x*`.
Drive actual and reference systems with the same proposal marks after `u`. For
server `j`, concatenate their unfinished service lists at `u` to initialize an
envelope, then accept every future proposal. Its initial workload is
`W_j(u)+W_j^ref(u)`, and its workload dominates both systems. Its initial workload
has a uniformly tight distribution, by (GS4) and stationarity. More explicitly,
for every `M>0`,

\[
\Pr\{W_j(u)+W_j^{ref}(u)>M\}
\le2\Pr\{\bar W_j>M/2\}.
\tag{GS13}
\]

The compound-Poisson net-work process with proposal rate `c_j` has strictly negative
mean drift. Its time `tau_(j,M)` to clear from any initial workload at most `M` is
almost surely finite. Therefore the probability that this window envelope has not
emptied by `t` is at most

\[
2\Pr\{\bar W_j>M/2\}+\Pr\{\tau_{j,M}>H\}.
\tag{GS14}
\]

If every slot intersecting `[u,t]` uses `x*`, the actual and reference systems receive
the same marked accepted input in the window. Once its envelope empties, both
systems at that server are empty and then have identical FCFS states. Consequently
their state-disagreement probability is bounded by the sum of (GS14) over servers
plus

\[
\sum_{n:[n-1,n)\cap[u,t]\ne\varnothing}\Pr\{x_n\ne x^*\}.
\tag{GS15}
\]

At fixed `H`, the latter tends to zero by (GS11). First let `t` tend to infinity,
then `H` to infinity at fixed `M`, and finally `M` to infinity. The state
disagreement probability tends to zero in this iterated bound.

M2 gives finite **first** moment of the stationary count envelope. It need not give
a finite second moment of the queue length. Accordingly use uniform integrability,
not an unjustified Cauchy--Schwarz step: all actual and reference server counts are
stochastically dominated by the fixed integrable `Nbar_j`. Truncate each count at a
fixed `K`, use coupling for the truncated expectation, and then let `K` increase.
The expected type counts converge to their stationary-reference means.

In the fixed-reference system, accepted server input is homogeneous Poisson of
rate `a_j*`, and its independent type marks have probabilities `x_ij*/a_j*`.
Since service law does not depend on type, marks do not affect membership in the
FCFS queue. Multiply the stationary total mean
`a_j* b_1j+(a_j*)^2 b_2j/[2(1-a_j*b_1j)]` by the type proportion and sum. This is
(GS12). QED.

**Corollary GS3.1 (continuous-time agreement criterion).** The same limiting
formula holds for any predictable feasible-rate FCFS policy satisfying, for every
fixed \(H>0\),

\[
\Pr\{\text{there is }s\in[t-H,t]\text{ with }x(s)\ne x^*\}\longrightarrow0.
\tag{GS15a}
\]

The policy need not use unit slots. In the preceding proof replace the sum in
(GS15) by the single probability in (GS15a). On its complement, both systems
receive identical accepted marked inputs throughout the window. All workload
clearing and uniform-integrability arguments are unchanged. This proves the
corollary, including the same order of limits in \(t,H,M\). Agreement of routing
rates at just one deterministic time, without a window statement, is not the
hypothesis of this corollary.

### An explicit light-tail coupling estimate

Under EXP choose `eta_j>0` sufficiently small that

\[
c_j(m_j(\eta_j)-1)< \eta_j.
\tag{GS16}
\]

This is possible because the derivative at zero is `c_j b_1j< 1`. The stationary
workload is the supremum of a compound-Poisson process with unit negative drift.
The exponential supermartingale gives

\[
\Pr\{\bar W_j>w\}\le e^{-\eta_jw},\qquad
\mathbb E e^{\eta_j\bar W_j/2}\le2.
\tag{GS17}
\]

Let `gamma_j=eta_j/4` and
`kappa_j=gamma_j-c_j(m_j(gamma_j)-1)>0`. Cauchy--Schwarz on the two initial workload
marginals gives `E exp(gamma_j(W_actual+W_ref))< =2`. Until the window envelope first
empties, the generator acting on `exp(gamma_j w)` is `-kappa_j exp(gamma_j w)`.
Stopping its exponential supermartingale proves the explicit replacement for the
original birth-death estimate:

\[
\Pr\{\text{window envelope has not emptied in length }H\}
\le2e^{-\kappa_jH}.
\tag{GS18}
\]

The workload generator, rather than the queue-length birth-death generator, is the
correct object for nonexponential service. Counts alone are not Markov.

## 5. An explicit logarithmic upper bound for general light-tailed service

For each server choose `z_j>1` such that

\[
m_j(c_j(z_j-1))< z_j,
\qquad
C_j=\frac{(1-\rho_j)(z_j-1)m_j(c_j(z_j-1))}
{z_j-m_j(c_j(z_j-1))}.
\tag{GS19}
\]

Such a choice exists under EXP; for example, with `eta_j` from (GS16), take
`z_j=1+eta_j/(2c_j)` and use convexity of `m_j`. Then `C_j=E z_j^Nbar_j>=1`.
Define the new queue threshold

\[
b_0=2+\max_j\frac{12+\log(C_j)/\log3}{\log z_j}.
\tag{GS20}
\]

For every integer `n>=1`, (GS4) and Markov's inequality give

\[
\Pr\{\exists j:Q_j(n-1)>b_0\log(n+2)\}
\le J(n+2)^{-12}.
\tag{GS21}
\]

Take all the original sparse-certificate policy definitions unchanged: coordinate
cover `q`, completion-prefix confidence radii, either the robust basis certificate
under nondegeneracy or the `2M`-axis certificate for arbitrary `F`, stored
certificate/timestamp refresh, and independent coins
`p_n=min(1,beta/sqrt(n+1))` with finite `beta>=1`.

**Theorem GS4 (general-service logarithmic completion regret).** Assume GS1--GS2,
EXP, bounded independent edge rewards, and a unique optimum over `F`. If `F` has
at least two vertices, write `M=|E|`, `Lambda=sum_i lambda_i`, and define

\[
b=\lceil 2e\Lambda+20\rceil,\qquad
C_{conf}=2M(b+1)+1,\qquad C=C_{conf}+M+J,
\]

\[
K=1+\frac{4096M^3\Lambda}{\Delta^2}
+\frac{32M^2(b_0+64)}{\Delta},\qquad
N_0=\left\lceil\bigl(128K\log(128K)\bigr)^2\right\rceil.
\tag{GS22}
\]

Then the original sparse-certificate policy, now run at the FCFS general-service
servers, has for all real `T>=0`

\[
R_\pi^\theta(T)\le
\Lambda\bigl[K\log(T+3)+N_0+4C+2^{16}C_{conf}+2052\bigr]+B_Q.
\tag{GS23}
\]

The cap (GS8), eventual completion of every job, and literal mean-backlog limit
(GS12) all hold. The count of LP oracle calls remains `M` at initialization and at
most `2M+1` per slot for arbitrary `F`; the alternate common-basis version keeps
its original oracle count under its stronger geometric assumptions. No constant
contains the number of vertices or the inverse of the smallest positive routing
rate. The assumptions about exact/conservatively verified certificate acceptance
are exactly those of Part I.

If the optional max-min coverage allocation has `q_e>=m_e/kappa` with
`1< =kappa< =M`, replace `K` by

\[
K_\kappa=1+\frac{4096\kappa M^2\Lambda}{\Delta^2}
+\frac{32\kappa M(b_0+64)}{\Delta}.
\tag{GS24}
\]

No other change is needed. A singleton polytope has completion regret at most `B_Q`
and limit (GS12) under its fixed policy, already under M2.

**Proof with the service-dependent steps isolated.**

1. FCFS makes each edge's completion order its assignment order. Completed rewards
   are prefixes of iid edge streams. The original prefix union bound, truncated by
   the total exogenous Poisson arrival count, still gives
   `P(theta notin C_n)< =C_conf(n+2)^(-15)`. It uses no service-law formula.
2. During each selected exploration slot, routing is frozen at `q`. The original
   predictable exponential martingale for the Poisson edge assignment counts gives
   `P(A_e^0< q_e S_n/2,S_n>=s)< =exp(-q_e s/8)`. Adaptively selected slots do not
   become conditionally Poisson after conditioning on their total number; the
   martingale is still the required argument.
3. Replace only the old geometric-tail step by (GS21). On its complement,
   `D_e>=A_e^0-Q_j`. The algebra of (17)--(18) and (57)--(58) is unchanged with
   (GS20) in place of the old `b_0`. When `S_n>=K log(n+2)`, every large edge has
   enough **completed** samples and the current exact certificate succeeds outside
   an event `F_n` of probability at most `C(n+2)^(-12)`.
4. The deterministic exploration-count argument and independent-coin freshness
   argument then give, exactly as in (20) and (24),

   `E exploration_slots(1..N)< =K log(N+2)+1+2C`, and

   `E total_wrong_exploitation_slots< =N_0+2C+2^16 C_conf+2049`.

   These deductions depend only on the certificate implications and the displayed
   failure probabilities, not on a memoryless service process.
5. Every exploration/wrong-exploitation slot loses at most `Lambda` in assignment
   reward; correct exploitation loses zero. Apply (GS7) and the same endpoint
   rounding as the original proof to obtain (GS23). The exact all-time cap follows
   from (GS8).
6. The same probability estimate as original (26) gives `P(x_n!=x*)->0`.
   Apply Theorem GS3, or its explicit EXP coupling (GS18), to obtain (GS12).

This proves the whole statement without equating a nonexponential queue length
process to a birth-death chain. QED.

## 6. A necessary moment boundary for the physical completion objective

The above algorithmic light-tail result is not claimed for every finite-mean
service law. There is an obstruction even before statistical learning starts.

**Proposition GS5 (exact no-learning first-moment boundary).** Consider one type,
one server, fixed arrival rate `0< lambda< c< 1/E B`, FCFS, deterministic unit rewards,
and the singleton routing polytope `{lambda}`. Then

\[
R(T)=\lambda T-\mathbb E D(T)=\mathbb E Q(T).
\tag{GS25}
\]

Its limiting expected backlog is finite if and only if `E B^2< infinity`. In that
case

\[
\lim_{T\to\infty}R(T)=
\lambda\mathbb E B+
\frac{\lambda^2\mathbb E B^2}{2(1-\lambda\mathbb E B)}.
\tag{GS26}
\]

If `E B^2=infinity`, then `E Q(T)->infinity`, so the literal finite-limit
admissibility condition fails despite positive slack and stable workload.

**Proof.** Equation (GS25) is conservation. For a stable FCFS `M/G/1` queue started
empty, the regenerative process converges in distribution to its stationary law.
When the stationary count mean is finite, the stationary count envelope gives
uniform integrability, and the expectation converges to the Pollaczek--Khintchine
mean (GS26). If the stationary count mean is infinite, apply convergence to every
bounded truncation `min(Q,K)` and then let `K` tend to infinity. This gives
`liminf_T E Q(T)=infinity`. By (GS5) with rate `lambda`, its mean is infinite exactly
when the second service moment is infinite. QED.

**Proposition GS6 (a polynomial physical obstruction).** In the same singleton
system, suppose that for some `1< p< 2`, `a>0`, and sufficiently large `u`,

\[
\Pr\{B>u\}\ge a u^{-p}.
\tag{GS27}
\]

Then for all sufficiently large `T`,

\[
R(T)=\mathbb E Q(T)
\ge \frac{a\lambda^2}{8}(3/4)^{1-p}T^{2-p}.
\tag{GS28}
\]

In particular fixed slack plus finite mean service does not imply logarithmic
completion regret, even with known deterministic rewards and no decisions.

**Proof.** Let `tau_k` be successive service-start times and `V(t)` their count.
If the service beginning at `tau_k< =T` lasts longer than `T-tau_k`, it is still in
service at `T`, and every arrival after `tau_k` is still waiting. At most one such
service-start event can be active at `T`. Thus, using fresh service marks and the
strong Markov property of the exogenous Poisson process,

\[
\begin{aligned}
\mathbb E Q(T)
&\ge\mathbb E\sum_{k:\tau_k\le T}
\mathbf1\{B_k>T-\tau_k\}\,[A(T)-A(\tau_k)]\\
&=\lambda\,\mathbb E\sum_{k:\tau_k\le T}
(T-\tau_k)\Pr\{B>T-\tau_k\}.
\end{aligned}
\tag{GS29}
\]

Here the service mark used when a waiting customer starts has not influenced its
start time under FCFS. Its conditional law is still `B`. Standard regenerative
rate conservation gives `V(t)/t->lambda` almost surely. Since
`V(t)< =A(t)+1`, the normalized family is uniformly integrable, and also
`E V(t)/t->lambda`. Hence, for all sufficiently large `T`,

\[
\mathbb E[V(T/2)-V(T/4)]\ge\lambda T/8.
\]

For the starts in this interval, `u=T-tau_k` lies in `[T/2,3T/4]`. Equation (GS27)
and `1-p< 0` give `u P(B>u)>=a(3T/4)^(1-p)`. Restrict (GS29) to these starts and
multiply the two bounds. This proves (GS28). Pareto-type laws with `1< p< 2` have a
finite mean and can be scaled to satisfy the strict load condition, so the class
is nonempty. QED.

These two boundary propositions are consequences of classical physical queue
phenomena. Their role here is to delimit which completion-learning statements can
hold; the Pollaczek--Khintchine boundary is not claimed as a novel queueing fact.

# Part IV. Finite second moments of fresh global regeneration

For the regeneration lemma, consider the following independent queues. There may be independent Poisson arrival rates `lambda_j>0` and independent, server-dependent service laws `S_j`, with

\[
\rho_j=\lambda_j E S_j< 1,\qquad E S_j^2< \infty,
\qquad \Lambda=\sum_j\lambda_j.
\tag{GR4}
\]

Let L include the first idle wait and the ensuing excursion up to the first return to the completely empty network. Write Z_j for its arrival/completion count at server j and Z_tot for their sum. Each service requirement is strictly positive almost surely. The common-law cyclic application is treated separately in Part VI.

## 2. A complete finite-second-moment global-regeneration lemma

**Lemma GR-A.** For the product of the independent queues in (GR4), started completely empty, let L include the first arrival and end on the subsequent first return of the entire network to empty. Then

\[
E L^2< \infty,\qquad E Z_{\rm tot}^2< \infty,
\tag{GR5}
\]

and, writing `pi_0=prod_j(1-rho_j)`,

\[
\ell=E L=\frac1{\Lambda\pi_0},\qquad
E Z_j=\lambda_j\ell.
\tag{GR6}
\]

These are cycles from a fresh empty state. The lemma makes no assertion that the stationary workload has a finite second moment. That stronger stationary moment generally requires a third service moment, and it is not used here.

### 2.1 Workload generator and two drift inequalities

The workload vector `W=(W_1,...,W_m)` is a strong Markov process. Between arrivals, every positive coordinate decreases at speed one. A rate-`lambda_j` arrival increases coordinate j by an independent `S_j`. Put

\[
V(w)=1+\sum_j w_j^2,\qquad U(w)=\sqrt{V(w)},\qquad
\delta=\min_j(1-\rho_j)>0,\qquad
D_2=\sum_j\lambda_j E S_j^2.
\]

Its generator satisfies exactly

\[
\mathcal L V(w)
=-2\sum_j(1-\rho_j)w_j+D_2
\le-2\delta\sum_j w_j+D_2.
\tag{GR7}
\]

Because the square root is concave, each jump satisfies

\[
\sqrt{V(w+S_je_j)}-\sqrt{V(w)}
\le\frac{V(w+S_je_j)-V(w)}{2\sqrt{V(w)}}.
\]

The deterministic-flow derivative obeys the exact chain rule. Hence

\[
\mathcal L U(w)\le\frac{\mathcal L V(w)}{2U(w)}.
\tag{GR8}
\]

Choose

\[
R=\max\{2,2D_2/\delta\},\qquad
C=\{w:U(w)\le R\},\qquad
a=\delta/4,\quad c=\delta/2.
\]

When `U(w)>R`, one has `sum_j w_j>=sqrt(U(w)^2-1)>=U(w)/2`. Therefore

\[
\mathcal L V(w)\le-cU(w),\qquad
\mathcal L U(w)\le-a
\quad\text{outside }C.
\tag{GR9}
\]

All these calculations require only the second moments in (GR4). There is no hidden derivative involving a third moment.

### 2.2 The compact-set hitting time has a second moment

Let `tau_C=inf{t>=0:W(t) in C}`; it is zero for an initial state in C. Stopped Dynkin identities for (GR9) give

\[
E_w\tau_C\le U(w)/a,
\qquad
E_w\int_0^{\tau_C}U(W(s))\,ds\le V(w)/c.
\tag{GR10}
\]

For completeness, first stop at `tau_C wedge t`, apply Dynkin, and discard the nonnegative terminal values of U or V. On a deterministic finite interval, the workload is bounded by its initial workload plus the compound-Poisson input, whose second moment is finite. Thus the stopped identities follow by localization and dominated convergence using only `E S_j^2< infinity`. Letting t increase proves (GR10) by monotone convergence. In particular, `tau_C` is almost surely finite.

The second moment follows from the two **different** drift bounds, rather than by squaring the first-moment bound. By Tonelli and the strong Markov property,

\[
\begin{aligned}
E_w\tau_C^2
&=2\int_0^\infty E_w[1_{\{s< \tau_C\}}(\tau_C-s)]\,ds\\
&\le\frac2a E_w\int_0^{\tau_C}U(W(s))\,ds
\le\frac{2V(w)}{ac}.
\end{aligned}
\tag{GR11}
\]

The inequality inside the integral uses `E_{W(s)} tau_C< =U(W(s))/a` on `{s< tau_C}`. Tonelli applies to nonnegative quantities, so no a priori assumption of `E tau_C^2< infinity` is being made. This is the step that prevents a spurious third-moment requirement.

### 2.3 From the compact set to a completely empty network

Set `H=R+1` and `p=exp(-Lambda H)>0`. Starting from any state in C, every coordinate workload is at most R. If no arrival occurs anywhere during the next H units of time, the network is empty at the interval's end. The probability of this event, conditionally on the whole past at the starting stopping time, is exactly p.

Construct an upper bound on the first hitting time of the empty state as follows. From C, wait H. If no arrival occurred, stop. Otherwise, wait until the process next enters C and repeat. The real process may become empty earlier in a failed attempt; ignoring such an earlier empty time only increases this upper bound.

For an attempt begun at `w in C`, define the **additional** return time after H by `sigma=inf{t>=0:W(H+t) in C}`. Thus the time from the attempt's beginning to this return is `H+sigma`, not sigma. Since (GR7) also gives `LV< =D_2` everywhere,

\[
E_w V(W(H))\le R^2+D_2H=:D_0.
\]

Using (GR11) after time H,

\[
E_w\sigma^2\le\frac{2D_0}{ac}.
\]

If Y denotes the attempt duration, including this return only following failure, then uniformly over the starting state in C,

\[
E_wY^2\le 2H^2+\frac{4D_0}{ac}=:D< \infty.
\tag{GR12}
\]

Let N be the first successful attempt. The strong Markov property of the Poisson inputs implies

\[
P(N\ge k)=(1-p)^{k-1}.
\]

No independence between an attempt's length and its success/failure event is asserted. Instead, if `Y_k` is the kth attempt duration, the conditional bound (GR12) gives

\[
E[1_{\{N\ge k\}}Y_k^2]\le D(1-p)^{k-1}.
\]

Minkowski's inequality for finite partial sums, followed by monotone convergence, therefore yields

\[
\left\|\sum_{k=1}^N Y_k\right\|_2
\le\sqrt D\sum_{k\ge1}(1-p)^{(k-1)/2}
=\frac{\sqrt D}{1-\sqrt{1-p}}=:M_C< \infty.
\tag{GR13}
\]

Thus the empty-state hitting time from C has a uniformly bounded second moment. For arbitrary initial workload w, first wait until C, then use the same construction. If `tau_0` is the first empty-state hitting time, (GR11) and (GR13) imply

\[
\|\tau_0\|_{L^2(P_w)}
\le\sqrt{2V(w)/(ac)}+M_C.
\tag{GR14}
\]

### 2.4 A fresh-cycle start needs a second service moment, not a third

The first idle holding time is `I~Exp(Lambda)`. Its arriving server J has probability `lambda_j/Lambda`, and immediately after that arrival the workload is `S_J e_J`, with a **fresh** service requirement. Consequently

\[
E V(S_Je_J)
=1+\sum_j\frac{\lambda_j}{\Lambda}E S_j^2< \infty.
\]

Applying (GR11) and (GR13) to this random initial state and using Minkowski gives, for example, the explicit finite bound

\[
\|L\|_2
\le\frac{\sqrt2}{\Lambda}
+\sqrt{\frac{2}{ac}
\left(1+\sum_j\frac{\lambda_j}{\Lambda}E S_j^2\right)}
+M_C.
\tag{GR15}
\]

The initial workload has not been sampled from a stationary residual-service distribution. Substituting such a residual distribution here would change the problem and could indeed introduce a third moment. Formula (GR15) shows explicitly why this is unnecessary.

### 2.5 Stopped arrival counts and the exact mean cycle length

Let A denote the total rate-`Lambda` arrival count. The cycle has `Z_tot=A(L)`. It is generally false that this stopped count, conditionally on L, is Poisson with mean `Lambda L`. We use compensators instead.

Since `E L< infinity`, the stopped compensated Poisson integral is square integrable and satisfies

\[
E[A(L)-\Lambda L]^2=\Lambda E L,
\qquad E A(L)=\Lambda E L.
\]

Equivalently, apply the Poisson stochastic-integral isometry to `1_{s< =L}` and pass from bounded stopping times in L2. Hence

\[
E Z_{\rm tot}^2
\le2\Lambda^2E L^2+2\Lambda E L< \infty.
\tag{GR16}
\]

The same compensator argument for the jth stream gives `E Z_j=lambda_j E L`.

Each stable M/G/1 has stationary empty probability `1-rho_j`; the independent product has empty probability `pi_0=prod_j(1-rho_j)`. Its regenerative cycles are now known to have finite mean. Within a cycle the only time spent at the fully empty state is the initial exponential holding time of mean `1/Lambda`. The regenerative occupation identity therefore gives

\[
\pi_0=\frac{1/\Lambda}{E L},
\]

which proves (GR6). The usual stable M/G/1 stationary law and occupation calculation are classical queue facts, not claimed as a new theory of regeneration. The preceding proof supplies the precise moment guarantee needed here without concealing it in a generic ergodicity assertion. \(\square\)

### 2.6 The second-moment condition is exact for these cycle moments

For positive service laws, if any `E S_j^2=infinity` with `lambda_j>0`, the first arrival is to server j with positive probability. The cycle cannot end before that first job finishes, so `L>=S_J`, and `E L^2=infinity`.

Moreover, conditionally on that fresh first service requirement `S_J=s`, the number of further arrivals during its service interval is Poisson with mean `Lambda s`, independently of this service requirement. All those arrivals occur before the global cycle can end. Therefore

\[
E Z_{\rm tot}^2\ge
E[\operatorname{Pois}(\Lambda S_J)^2]
=\Lambda E S_J+\Lambda^2E S_J^2.
\]

Thus a missing second service moment also forces `E Z_tot^2=infinity`. This conditional-Poisson calculation is legitimate because it conditions on an independent **fresh service time**, not on the endogenous cycle length. Combined with Lemma GR-A, the cycle-length and total-count second moments are finite exactly when every accessible service law has finite second moment.

### 2.7 General fixed-routing actions: the precise bridge for arbitrary polytopes

The preceding lemma is not restricted to the cyclic two-matching example. Let the full routing model have finitely many types and servers, independent Poisson type rates `lambda_i`, total rate `Lambda=sum_i lambda_i>0`, and server-specific independent FCFS service laws `S_j`. Assume

\[
E S_j^2< \infty,\qquad
c_j E S_j< 1\quad\text{for every server }j.
\tag{GR-A1}
\]

Let v be any fixed feasible rate matrix in a known compact routing polytope F, with row sums `lambda_i` and column sums

\[
a_j(v)=\sum_i v_{ij}\le c_j.
\]

Route each type-i arrival independently using probabilities `v_ij/lambda_i`, hold this action until the network returns to empty, and start from empty. Poisson splitting gives independent edge streams of rates `v_e`, and independent server streams of rates `a_j(v)`. A zero-rate server stays empty and can simply be omitted from the product. The nonzero-rate servers satisfy Lemma GR-A with arrival rates `a_j(v)` and services `S_j`.

If `L_v` is its complete empty-to-empty cycle and `Z_e(v)` is its edge-e arrival/completion count, then

\[
\begin{aligned}
\pi_0(v)&=\prod_j[1-a_j(v)E S_j],\\
\ell_v=E L_v&=\frac1{\Lambda\pi_0(v)},\\
E Z_e(v)&=v_e\ell_v,\\
E Z_e(v)^2&\le2v_e^2E L_v^2+2v_e\ell_v< \infty.
\end{aligned}
\tag{GR-A2}
\]

The last bound follows from the stopped **edge** compensator:

\[
E[A_e(L_v)-v_eL_v]^2=v_e E L_v.
\tag{GR-A3}
\]

Cycle stopping can depend on this arrival stream, every other stream, and every service requirement. Isometry remains valid because L is a stopping time for the full independent-input filtration. No conditional-Poisson assertion about `A_e(L_v)` is used. If `v_e=0`, its count is identically zero and it should be omitted from relative count-deviation events.

These cycle second moments can be bounded **uniformly over all feasible v**, not just a finite vertex set. Indeed, in the proof of Lemma GR-A take

\[
\underline\delta=\min_j[1-c_jE S_j]>0,
\qquad \overline D_2=\sum_j c_j E S_j^2< \infty.
\]

Then replace delta by `underline delta`, D2 by `overline D2`, and retain the common total arrival rate Lambda in (GR7)–(GR15). The first-arrival service mixture has second moment

\[
\sum_j\frac{a_j(v)}\Lambda E S_j^2
\le\overline D_2/\Lambda.
\]

Thus one finite constant `M_2` satisfies

\[
\sup_{v\in F} E L_v^2\le M_2< \infty.
\tag{GR-A4}
\]

Also

\[
\frac1\Lambda\le\ell_v\le
\frac1{\Lambda\prod_j[1-c_jE S_j]}=:\ell_{\max}< \infty.
\tag{GR-A5}
\]

This remains valid when the support of v changes or some server becomes inactive. There is no minimum-positive-routing-rate assumption in the uniform cycle-moment bound itself.

Here is the exact lower-tail estimate needed when a tolerance tends to zero. For any nonnegative random variable Z with `mu=E Z>0` and `nu=E Z^2< infinity`, the elementary inequality `e^{-x}< =1-x+x^2/2`, for `x>=0`, gives, for every `s>=0`,

\[
E e^{-s(Z-\mu)}\le e^{s^2\nu/2}.
\tag{GR-A6}
\]

To justify the logarithm used in this step, `1-s mu+s^2 nu/2` is at least `1-mu^2/(2nu)>=1/2`; applying `log(1+y)< =y` is therefore legitimate. Optimizing exponential Markov at `s=eta mu/nu` yields, for iid copies and every `0< eta< 1`,

\[
P\!\left\{\sum_{k=1}^n Z_k< (1-\eta)n\mu\right\}
\le\exp\left\{-\frac{\eta^2\mu^2n}{2\nu}\right\}.
\tag{GR-A7}
\]

Apply (GR-A7) to `Z_e(v)`, using (GR-A2). It is uniform in the tolerance eta, including sequences `eta=eta_k downarrow0`. For a finite collection of actions, the finitely many positive edge means and finite second moments give a single constant `c_*>0` such that

\[
P\!\left\{\sum_{h=1}^n Z_{e,h}(v)
< (1-\eta)n\ell_vv_e\right\}
\le e^{-c_*\eta^2n}
\tag{GR-A8}
\]

for every action-edge pair with `v_e>0`. As an example, `eta_k=k^{-1/8}` and at least k iid exploration cycles of each relevant action give a bound `exp(-c_* k^{3/4})`, summable in k. A quantitative bound uniform over a continuum of actions with arbitrarily small positive edge rates is not asserted; (GR-A4) is uniform, whereas a **relative** count-concentration constant naturally deteriorates when its mean tends to zero.

With services independent of rewards, a physical cycle's complete history and its edge count vector have the same law under every reward parameter. Conditional on them, the edge reward observations are independent Bernoulli sequences. Thus for a fixed action v and any two interior reward vectors theta and xi,

\[
\operatorname{KL}(Q_{v,\theta},Q_{v,\xi})
=\ell_v\sum_e v_e d(\theta_e,\xi_e).
\tag{GR-A9}
\]

Its expected assignment-regret cost is exactly `ell_v g_theta(v)`. The shared cycle multiplier therefore cancels in cost/information ratios for **every fixed action**, although designing an allocation that attains a full polytope information program still requires the separate allocation, tracking and certification proof.

For any adaptive sequence of such cycles, the proposal-envelope construction from Part III gives

\[
\sup_t E\sum_j Q_j(t)
\le\sum_j\left[c_jE S_j+
\frac{c_j^2 E S_j^2}{2(1-c_jE S_j)}\right]=:B_Q< \infty,
\tag{GR-A10}
\]

and `E D_j(T)< =E A_j(T)< =c_j T` for every real T. Thus an assignment-regret coefficient proved for the actual completed-cycle policy transfers to its completion-regret coefficient with only the additive `B_Q` term.

For reference, a system held at any fixed v has the limiting expected type backlog

\[
q_i(v)=\sum_j v_{ij}\left[E S_j+
\frac{a_j(v)E S_j^2}{2(1-a_j(v)E S_j)}\right].
\tag{GR-A11}
\]

At each server, FCFS type marks are iid with proportions `v_ij/a_j(v)`, independent of its unlabelled queue length, because the service law is server-dependent but type independent. Formula (GR-A11) follows from the stationary M/G/1 queue mean. Zero arrival-rate servers contribute zero. To assert this literal limit for a changing general-polytope learning policy, one must additionally prove a suitable finite-window coupling or vanishing probability of research phases at deterministic physical times. It does **not** follow from the cycle mean calculation alone; the special ring exchangeability proof in Part VI is not available for an arbitrary v-dependent service load pattern.

# Part V. Exact attainment on a general finite routing polytope

## G1. Model, information constant, and theorem

There are finitely many types and servers. Type \(i\) arrivals form independent Poisson processes of known rates \(\lambda_i>0\), and

\[
\Lambda=\sum_i\lambda_i>0.
\]

Server \(j\) uses nonpreemptive FCFS. Its successive service requirements are independent copies of \(S_j\), independent of arrivals, routing randomization, and rewards. The service law is server dependent but type independent. Throughout the theorem assume

\[
S_j>0\quad\text{almost surely},\qquad
b_{1j}=\mathbb E S_j\in(0,\infty),\qquad
b_{2j}=\mathbb E S_j^2< \infty,
\qquad c_jb_{1j}< 1.
\tag{G1}
\]

The means \(b_{1j}\), arrival rates, and retained capacities \(c_j\) are known. The policy below does not need the second moments, moment bounds, or service-law transforms as inputs. A fresh service requirement is not available to the routing decision. Allowing zero-sized services requires an additional instantaneous-completion cycle convention; it is not part of the theorem as stated.

Let \(F\) be any known nonempty compact polytope of feasible routing rates:

\[
F\subseteq\left\{x\ge0:
\sum_jx_{ij}=\lambda_i,\quad
a_j(x):=\sum_ix_{ij}\le c_j\right\}.
\tag{G2}
\]

Write its distinct vertices as \(v^1,\ldots,v^K\), in a fixed order. Vertices may overlap arbitrarily and their server loads may differ. Remove coordinates that vanish on all of \(F\); let \(E\) be the remaining edge set and \(M=|E|\). Edge \(e\) has independent Bernoulli rewards with mean \(\theta_e\in(0,1)\), independent of all physical primitives and other reward streams. A job's reward is disclosed only at its completion. All jobs are retained and never rerouted.

Let

\[
r^*(\theta)=\max_{x\in F}\theta\cdot x,
\qquad
R_\theta(T)=Tr^*(\theta)-
\mathbb E_\theta[\text{total reward completed by }T].
\tag{G3}
\]

At a parameter with unique maximizing vertex, write \(\star\) for its index,

\[
S=\operatorname{supp}(v^\star),\qquad
\Delta_a(\theta)=\theta\cdot(v^\star-v^a)>0
\quad(a\ne\star).
\]

For Bernoulli relative entropy write

\[
d(p,q)=p\log\frac pq+(1-p)\log\frac{1-p}{1-q}.
\]

Use its usual extended continuous values on \([0,1]^2\). A term with observation or information weight zero is defined to be zero, including \(0\,d(p,0)\) and \(0\,d(p,1)\).

The confusing alternatives and physical-time information constant are

\[
\mathcal B(\theta)=
\left\{\xi\in(0,1)^E:
\xi_S=\theta_S,\quad
\max_a\xi\cdot v^a>\xi\cdot v^\star\right\},
\tag{G4}
\]

\[
\begin{aligned}
C(\theta)=\min_{t\in\mathbb R_+^K}\quad
&\sum_{a\ne\star}\Delta_a(\theta)t_a\\
\text{subject to}\quad
&t_\star=0,\\
&\sum_a t_a\sum_e v_e^a d(\theta_e,\xi_e)\ge1
\quad(\xi\in\mathcal B(\theta)).
\end{aligned}
\tag{G5}
\]

If \(\mathcal B(\theta)=\varnothing\), the constraints are vacuous and \(C(\theta)=0\). Each \(t_a\) measures physical time per \(\log T\), not number of cycles. The joint lower-bound theorem in Part II uses exactly (G5), equivalently its tangent-cone formulation.

To verify the equivalence explicitly, the finite vertex representation gives
\[
\operatorname{cone}(F-v^\star)
=\left\{\sum_{a\ne\star}t_a(v^a-v^\star):t_a\ge0\right\}.
\]
For the direction \(w\) represented by \(t\),
\[
w_e=\sum_{a\ne\star}t_av_e^a\quad(e\notin S),
\qquad
-\theta\cdot w=\sum_{a\ne\star}t_a\Delta_a(\theta).
\]
The divergences on \(S\) vanish for every confusing alternative. Thus each
feasible allocation in (G5) gives a feasible direction in (J2) with identical
information and cost, and every direction in (J2) has such a representation.
The two optimal values are exactly equal, not merely comparable.


Define the finite list of corner gaps

\[
g_a(\theta)=
\sum_{e\in S}\theta_e(v_e^a-v_e^\star)
+\sum_{e\notin S}v_e^a,
\qquad a\ne\star.
\tag{G6}
\]

Call a uniquely optimal parameter **corner regular** if \(g_a(\theta)\ne0\) for every \(a\ne\star\). This is a finite, directly checkable condition. It excludes the boundaries at which a confusing alternative first reaches the Bernoulli endpoint one. No uniqueness or continuity of the optimizer in (G5) is assumed. For each fixed pair of distinct vertices the corner equality is a proper affine hyperplane: if its coefficients on \(S\) all vanished, equal total rates would force the two vertices to coincide. Together with objective ties, the exclusions lie in a finite union of proper hyperplanes.

**Theorem G.** Under (G1)–(G2), there is one horizon-free, predictable routing policy using only completed rewards such that:

1. For every \(\theta\in(0,1)^E\), including objective ties and corner-critical parameters, \(R_\theta(T)\) is polylogarithmic, hence \(o(T^\alpha)\) for every \(\alpha>0\).
2. At every corner-regular parameter with unique maximizing vertex,

   \[
   \limsup_{T\to\infty}\frac{R_\theta(T)}{\log T}
   \le C(\theta).
   \tag{G7}
   \]

   With the matching joint lower bound, the limit equals \(C(\theta)\).
3. Every job eventually completes; at every real \(T\ge0\), server departures satisfy \(\mathbb E D_j(T)\le c_jT\); and every type has a finite literal mean-backlog limit. If \(v^\dagger\) is the first true optimal vertex in the fixed order, then

   \[
   \lim_{t\to\infty}\mathbb E Q_i(t)
   =q_i(v^\dagger)
   :=\sum_j v^\dagger_{ij}
   \left[b_{1j}+
   \frac{a_j(v^\dagger)b_{2j}}
   {2\{1-a_j(v^\dagger)b_{1j}\}}\right].
   \tag{G8}
   \]

The theorem permits unequal action-dependent cycle durations, overlapping edge observations, and service laws with no positive exponential moment. It makes no polynomial-time or dimension-uniform claim. The mathematical policy enumerates the finite vertex set and uses exact finite-dimensional information oracles. Constants may deteriorate with the number of vertices, small positive vertex coordinates, or small physical slack. At corner-critical unique optima, only the universal efficiency and physical conclusions are asserted, not the sharp upper coefficient.

If \(K=1\), use the sole vertex forever. Then assignment loss is zero, completion regret is bounded by the stationary envelope below, and (G8) follows from the ordinary fixed-routing coupling. This settles the singleton case; all following algorithmic definitions assume \(K\ge2\).

## G2. The physical reduction, including finite-second-moment regeneration

At a globally empty state choose one vertex \(v^a\). Route type \(i\) arrivals with probabilities \(v^a_{ij}/\lambda_i\) and hold this vertex until the next global-empty return after the first new arrival. A cycle includes the strictly positive initial idle wait. All its jobs have completed at its endpoint. Let \(L^a\) be its duration and \(B_e^a\) its edge arrival/completion counts.

For fixed \(a\), Poisson splitting produces independent server inputs of rates \(a_j(v^a)\). Thus the unlabelled queues are independent M/G/1 queues. Their stationary global-empty probability and cycle mean are

\[
\pi_0^a=\prod_j\{1-a_j(v^a)b_{1j}\},
\qquad
\ell_a:=\mathbb E L^a=\frac1{\Lambda\pi_0^a}.
\tag{G9}
\]

Zero-load servers contribute a factor one. The initial idle time is \(\operatorname{Exp}(\Lambda)\), independent of the subsequent busy excursion. The law of a physical cycle, conditionally on its chosen action, is independent of all prior history and of \(\theta\).

### G2.1 Complete moment argument

The regeneration lemma of Part IV is restated with its proof to identify the exact moment requirement. Let \(W\) be the vector of unfinished workloads under any fixed feasible action. Put

\[
V(w)=1+\sum_jw_j^2,
\quad U(w)=\sqrt{V(w)},
\quad \delta=\min_j(1-c_jb_{1j})>0,
\quad D_2=\sum_jc_jb_{2j}< \infty.
\]

The generator satisfies

\[
\mathcal LV(w)
=-2\sum_j\{1-a_j(v)b_{1j}\}w_j
+\sum_ja_j(v)b_{2j}
\le-2\delta\sum_jw_j+D_2,
\qquad
\mathcal LU\le\frac{\mathcal LV}{2U}.
\tag{G10}
\]

The second inequality uses concavity of the square root on jumps and the exact chain rule along deterministic workload decrease. Choose

\[
R=\max\{2,2D_2/\delta\},\quad
\mathcal C=\{U\le R\},\quad
\alpha=\delta/4,\quad \gamma=\delta/2.
\]

Outside \(\mathcal C\), \(\mathcal LU\le-\alpha\) and \(\mathcal LV\le-\gamma U\). For the hitting time \(\tau_\mathcal C\), stopped Dynkin formulas give

\[
\mathbb E_w\tau_\mathcal C\le U(w)/\alpha,
\qquad
\mathbb E_w\int_0^{\tau_\mathcal C}U(W(s))\,ds
\le V(w)/\gamma.
\]

Localization is valid on deterministic finite intervals because the workload is bounded by its initial value plus compound-Poisson input with finite second moment. Strong Markov and Tonelli then give

\[
\begin{aligned}
\mathbb E_w\tau_\mathcal C^2
&=2\int_0^\infty
\mathbb E_w[1_{\{s< \tau_\mathcal C\}}(\tau_\mathcal C-s)]\,ds\\
&\le\frac2\alpha
\mathbb E_w\int_0^{\tau_\mathcal C}U(W(s))\,ds
\le\frac{2V(w)}{\alpha\gamma}.
\end{aligned}
\tag{G11}
\]

This uses two drift inequalities; it does not square a first-moment bound.

From \(\mathcal C\), wait \(H=R+1\). With probability \(p=e^{-\Lambda H}>0\), no arrival occurs and the network empties. After a failed attempt, return to \(\mathcal C\) and repeat. Since \(\mathcal LV\le D_2\) everywhere,

\[
\sup_{w\in\mathcal C}\mathbb E_w V(W(H))
\le R^2+D_2H.
\]

By (G11), the duration \(Y\) of one attempt, including a return to \(\mathcal C\) after failure, obeys a uniform bound

\[
\mathbb E Y^2\le
2H^2+\frac{4(R^2+D_2H)}{\alpha\gamma}=D< \infty.
\]

If \(N\) is the first successful attempt, strong Markov gives \(\Pr(N\ge k)=(1-p)^{k-1}\). Conditional second-moment bounds and Minkowski imply

\[
\left\|\sum_{k=1}^N Y_k\right\|_2
\le\sqrt D\sum_{k\ge1}(1-p)^{(k-1)/2}< \infty.
\tag{G12}
\]

No independence between attempt duration and success is needed. A fresh cycle starts after its exponential idle at workload \(S_Je_J\), where \(\Pr(J=j)=a_j(v)/\Lambda\). Its initial \(V\)-moment is at most \(1+D_2/\Lambda\). Combining (G11)–(G12) with the idle time proves

\[
\sup_{v\in F}\mathbb E L_v^2< \infty.
\tag{G13}
\]

The initial service is fresh, not a stationary residual service; no third service moment or second stationary-workload moment is used.

The independent stationary M/G/1 product has empty probability \(\pi_0(v)\). A cycle's only positive-duration global-empty occupation is its initial idle, with mean \(1/\Lambda\). Regenerative occupation therefore yields (G9). For each edge, stopped compensated-Poisson isometry gives

\[
\mathbb E B_e^a=\ell_av_e^a,
\qquad
\mathbb E(B_e^a-v_e^aL^a)^2=v_e^a\ell_a,
\qquad
\mathbb E(B_e^a)^2
\le2(v_e^a)^2\mathbb E(L^a)^2+2v_e^a\ell_a< \infty.
\tag{G14}
\]

It would be incorrect to condition a stopped arrival count on \(L^a\) and call it Poisson. Isometry applies to the predictable stopped integral and uses the established finite cycle mean.

### G2.2 Information, pending rewards, and cycle construction

For any two reward parameters, the physical batch law is unchanged. Conditional on it, the edge rewards are independent Bernoulli samples. Hence exact one-cycle divergence and mean assignment loss are

\[
\operatorname{KL}(Q_{a,\theta},Q_{a,\xi})
=\ell_a\sum_ev_e^a d(\theta_e,\xi_e),
\qquad
\mathbb E[\text{assignment loss of an }a\text{-cycle}]
=\ell_a\Delta_a(\theta).
\tag{G15}
\]

The same \(\ell_a\) enters information and cost. It need not be common across actions.

For concentration, preassign an independent iid physical-cycle sequence to every action, and an independent iid Bernoulli reward stream to every edge. Playing an action consumes its next physical batch and the corresponding next edge-reward prefixes. This has the correct controlled iid law. Shared edges use their one pooled stream, not fictitious independent copies for different actions.

For physical bounds, use rate-\(c_j\) proposal queues with iid service marks, accepting a proposal as type \(i\) with predictable probability \(x_{ij}/c_j\). The accepted process has the original type-Poisson/routing law. An actual job is a subsequence member of the proposal FCFS queue; the departure recursion

\[
D_n=\max\{A_n,D_{n-1}\}+S_n
\]

shows that deleting proposals cannot delay any retained job. Starting the proposal queue in stationarity therefore dominates every actual queue samplewise. Pollaczek–Khintchine gives its finite mean

\[
\bar q_j=c_jb_{1j}+
\frac{c_j^2b_{2j}}{2(1-c_jb_{1j})},
\qquad B_Q=\sum_j\bar q_j< \infty.
\tag{G16}
\]

Consequently the family of actual queue lengths is uniformly integrable, although it need not have uniformly bounded second moments. Conservation and the predictable arrival compensator give

\[
R_\theta(T)=
\mathbb E_\theta\int_0^T[r^*(\theta)-\theta\cdot x(t)]\,dt
+\sum_e\theta_e\mathbb E_\theta Q_e(T),
\qquad
0\le\sum_e\theta_e\mathbb E Q_e(T)\le B_Q.
\tag{G17}
\]

These standard queue facts and their marked coupling are detailed in Part III. They do not assert that an arbitrary instantaneous-feedback policy works unchanged with delayed feedback.

## G3. Finite information oracle and its local stability

Let \(p\in(0,1)^E\) have unique best vertex \(u\), and put \(S_u=\operatorname{supp}(v^u)\). For \(t_u=0\), define

\[
w_e(t)=\sum_{a\ne u}t_av_e^a,\qquad e\notin S_u.
\]

A competitor \(b\ne u\) admits a strict confusing alternative exactly when \(g_b(p)>0\). Its constraint in (G5) is equivalent to

\[
\inf\left\{
\sum_{e\notin S_u}w_e(t)d(p_e,q_e):
q\in[0,1]^{S_u^c},\quad
\sum_{e\notin S_u}v_e^b(q_e-p_e)\ge\Delta_b(p)
\right\}\ge1.
\tag{G18}
\]

This inner problem is convex, separable, and has one linear constraint. A scalar multiplier solves its positive-weight coordinates; zero-weight coordinates are optimized as genuinely free coordinates, not replaced by positive artificial weights. The strict alternative set and its closure have the same infimum because \(g_b(p)>0\) provides an interior strict competitor. Coordinates with positive weight and endpoint divergence have infinite objective. Competitors with \(g_b(p)\le0\) supply no strict alternative and no constraint.

The outer feasible set is convex: each left side in (G18) is an infimum of linear functions of \(t\), hence concave. It can also be defined directly as an intersection of closed halfspaces indexed by interior alternatives; this avoids any extended-value ambiguity.

At every uniquely optimal interior \(p\), the minimum is finite and attained. To see finite feasibility, assign positive weight to every nonoptimal vertex. Every reachable off-support coordinate then has positive weight. The positive minimum vertex gap separates all confusing alternatives from \(p\); Pinsker gives a strictly positive uniform information separation. Scale these weights to feasibility. Since every nonoptimal objective gap is positive, an objective sublevel bounds \(\|t\|_1\), and the feasible sublevel is compact. If there are no alternatives, the optimizer is simply zero.

### G3.1 Uniform perturbation lemma

Fix a corner-regular \(\theta\) with unique best vertex \(\star\). There is a neighborhood \(U\) on which this vertex and its support \(S\) stay fixed, all coordinates remain in \([\eta,1-\eta]\) for some \(\eta>0\), positive vertex gaps are bounded below, and every corner gap preserves its sign with absolute value at least \(\gamma_0>0\).

For every fixed \(R< \infty\), there is \(K_R< \infty\) such that, if \(p,p'\in U\), \(\|p-p'\|_\infty\le\delta\), and \(t\) is feasible at \(p\) with \(\|t\|_1\le R\), then

\[
(1+K_R\delta)t
\quad\text{is feasible at }p'
\tag{G19}
\]

for sufficiently small \(\delta\). The factor is enlarged if needed to bound the reciprocal of \(1-O(\delta)\).

Here is a version that also treats the closed alternatives in a likelihood test. Let \(q\in[0,1]^E\) make some competitor at least as good as \(\star\), and suppose

\[
\|q_S-p_S\|_\infty\le h,
\qquad p,p'\in U.
\]

If a positive-corner competitor exists, then for every bounded feasible \(t\) at \(p\),

\[
\sum_{e\notin S}w_e(t)d(p'_e,q_e)
\ge1-K_R\{h+\|p-p'\|_\infty\}.
\tag{G20}
\]

More precisely, a competitor with negative corner gap cannot compete under the stated small support perturbation. Any competitor that does compete must have positive corner gap, and (G20) follows from its constraint. If all corner gaps are negative, there is no such \(q\) when \(h\) is small; no inequality \(0\ge1\) is asserted for the zero allocation.

**Proof.** A competing vertex \(b\) has score difference at most \(g_b(p)+2\Lambda h\), so a negative corner is excluded for small \(h\). Reset \(q_S\) to \(p_S\). This loses only \(O(h)\) in the competitor's advantage. To handle endpoints without assuming they disappear, first move every off-support coordinate a fraction \(\zeta>0\) toward \(p_e\). This produces interior coordinates and loses at most \(O(\zeta)\) in advantage. Then move the off-support coordinates a fraction

\[
z=O(h+\zeta)
\]

toward the all-one vector. The positive corner margin, uniformly at least \(\gamma_0\), allows this fraction to be chosen so the resulting vector \(q^{\zeta}\) is an interior strict confusing alternative at \(p\). If necessary enlarge the fraction by another \(O(\zeta)\) to make the advantage strictly positive.

Bernoulli relative entropy is convex in its second argument, so the first move toward \(p_e\) does not increase \(d(p_e,q_e)\). The second move satisfies

\[
d(p_e,(1-z)q_e+z)
\le d(p_e,q_e)-\log(1-z).
\tag{G21}
\]

Indeed, its success log term decreases and its failure denominator is multiplied by \(1-z\). For \(p_e,p'_e\in[\eta,1-\eta]\), coefficient comparison in the cross-entropy formula gives, uniformly over interior \(q_e\),

\[
d(p_e,q_e)
\le(1+K\delta)d(p'_e,q_e)+K\delta,
\qquad\delta=\|p-p'\|_\infty.
\tag{G22}
\]

If a positive-weight coordinate of \(q\) has infinite divergence, the desired lower bound is immediate. Otherwise the weighted inequalities remain valid, with zero-weight coordinates ignored. Since \(\sum_e w_e(t)\le\Lambda R\), feasibility at \(p\) yields

\[
1\le\sum_{e\notin S}w_e(t)d(p_e,q_e^{\zeta})
\le(1+K\delta)\sum_{e\notin S}w_e(t)d(p'_e,q_e)
+K_R(\delta+h+\zeta).
\]

Let \(\zeta\downarrow0\). This proves (G20), with the coefficient enlarged. Taking \(q_S=p'_S\) proves (G19). The interiorization step is necessary: simply mixing an endpoint-one coordinate toward one would not make it interior. \(\square\)

### G3.2 Value continuity without allocation continuity

Fix one optimal allocation at \(\theta\). Repairing it by (G19) gives a uniformly bounded feasible cost throughout a smaller neighborhood. The positive gap bound then bounds **every** optimal allocation there. Apply (G19) in both directions to optimal allocations and use the Lipschitz dependence of the linear objective gaps. It follows that

\[
|C(p)-C(p')|\le K\|p-p'\|_\infty
\tag{G23}
\]

locally at \(\theta\), and all optimal allocations are uniformly bounded. This argument first bounds the value using a fixed feasible vector; it does not assume the optimizer bound in order to prove that same bound. Individual optimizer coordinates may be discontinuous. The policy tracks cumulative increments specifically to avoid requiring their continuity.

## G4. A completely specified horizon-free policy

Number completed cycles by \(n=0,1,2,\ldots\). For every action maintain its total completed-cycle count \(C_a\), and for every edge its total sample count \(D_e\) and success count \(Y_e\). Define an empirical mean to be \(Y_e/D_e\) when \(D_e>0\), and \(1/2\) otherwise. All samples are pooled across actions. Every top-up below is performed in the fixed order of actions and completes whole global-empty cycles.

Set

\[
\begin{gathered}
n_k=\lceil e^{k^2}\rceil,\qquad
\beta_k=\log n_{k+1}+(3M+6)\log\log n_{k+1},\qquad
\beta_0=0,\\
d_k=\beta_k-\beta_{k-1}>0,\qquad
\varepsilon_k=k^{-1/16},\qquad
\tau_k=k^{-1},\qquad B_k=Kk^8.
\end{gathered}
\tag{G24}
\]

Initialize all cumulative real-valued targets \(W_a=0\). Use vertex 1 for the first \(n_1\) cycles. Epoch \(k\) begins after cycle \(n_k\) and ends after cycle \(n_{k+1}\).

**Precheck.** If

\[
n_{k+1}-n_k< 2B_k+2,
\tag{G25}
\]

use vertex 1 throughout this epoch, set \(t^{(k)}=0\) for accounting, and leave every \(W_a\) unchanged. No research phase or target increment is attempted. Only finitely many epochs fail (G25). This deterministic precheck prevents an initialization phase from overrunning an epoch.

In every remaining epoch perform the following steps.

1. **Forced floor.** Top up every action to at least \(k\) completed cycles in total. Form the pooled empirical vector and clip each coordinate to \([1/(k+2),1-1/(k+2)]\); call the result \(p_k\). Let \(u_k\) be its first maximizing vertex.

2. **Oracle and bounded increment.** Initialize \(t^{(k)}=0\) and the fallback flag to false. Set the flag if \(p_k\) does not have a unique maximizing vertex, or if any corner gap relative to \(u_k\) is exactly zero. Otherwise solve (G5) at \(p_k\), with \(t_{u_k}=0\). Among all optimal allocations choose the unique one of minimum Euclidean norm. If the program has no finite minimizer, or the selected vector has \(\|t\|_1>k\), set the fallback flag and retain \(t^{(k)}=0\). In a flagged case there is no information increment. In every unflagged case put \(t^{(k)}=t\) and update

   \[
   W_a\leftarrow W_a+
   \frac{(1+\varepsilon_k)d_k}{\ell_a}\,t_a^{(k)}.
   \tag{G26}
   \]

   The finite-minimizer failure cannot occur at a uniquely optimal interior input by G3, but its branch is specified. A failed norm cap replaces the **whole** vector by zero; it does not truncate a feasible allocation coordinatewise and then treat it as feasible. The selected minimum-norm optimizer is uniquely defined on a compact convex optimal set. In addition, all clipped Bernoulli empirical inputs belong to a countable set, so this fixed selection is measurable without any continuity assumption.

3. **Quota guard.** If any \(\lceil W_a\rceil>k^8\), set the fallback flag. If a flag is set, go directly to step 5. Thus a quota or oracle truncation triggers the statistically justified fallback; it is never treated as a successful primary test.

4. **Primary research and certificate.** Top up each action to \(\lceil W_a\rceil\) total cycles, and top up \(u_k\) to \(k^8\) total cycles. Recompute the actual, **unclipped** empirical means \(\widehat p\). Define

   \[
   Z(u_k)=\min_{b\ne u_k}\;
   \inf_{\substack{q\in[0,1]^E\\q\cdot(v^b-v^{u_k})\ge0}}
   \sum_eD_e\,d(\widehat p_e,q_e).
   \tag{G27}
   \]

   Each inner optimization is convex on a compact set, with a lower semicontinuous extended objective. A common constant vector makes all vertices tie, so the competing set is nonempty and has a finite feasible objective. If \(Z(u_k)>\beta_k\), commit to \(u_k\) for all remaining cycles of the epoch and end research. Otherwise continue to step 5.

5. **Fallback and canonical tie rule.** Top up every action to \(k^8\) total cycles. Recompute the pooled empirical scores \(\widehat r_a=\widehat p\cdot v^a\), and choose the first vertex in

   \[
   \left\{a:\widehat r_a\ge\max_b\widehat r_b-\tau_k\right\}.
   \tag{G28}
   \]

   Commit to this one vertex for the remainder of the epoch. No second likelihood certificate is required; the fallback has its own explicit probability bound below.

All research targets in an epoch are at most \(k^8\), and existing counts are never discarded. Thus at most \(B_k\) cycles are used for research. By (G25) a long constant-action exploitation block always remains. All newly disclosed rewards are stored during exploitation, but they do not change its already chosen action.

The caps do not distort large-epoch regular behavior. Because \(\|t^{(j)}\|_1\le j\),

\[
W_a(k)\le\frac2{\ell_a}\sum_{j\le k}j d_j
\le\frac{2k\beta_k}{\ell_a}=O(k^3)
\tag{G29}
\]

uniformly over every possible history. Hence the quota guard is inactive for all sufficiently large \(k\), on every history. At a fixed regular parameter, G3 also makes the oracle norm cap and corner flags inactive on all sufficiently accurate late estimates.

## G5. A leading-one anytime likelihood bound with shared edges

For each deterministic integer \(N\ge3\), define

\[
b_N=\log N+(3M+6)\log\log N.
\]

For any adaptive cycle policy with action set \(\{v^a\}\), there is a finite constant \(A\) such that

\[
\Pr_\theta\left\{\exists r\le N:
\sum_eD_e(r)d(\widehat\theta_e(r),\theta_e)>b_N\right\}
\le\frac{A}{N(\log N)^6}+\frac{A}{N^2}.
\tag{G30}
\]

The time \(r\) here is a completed-cycle time, not an arbitrary partial cycle. The constant depends on the fixed physical instance and \(M\); the coefficient of \(\log N\) is exactly one.

**Proof.** Conditional on each chosen action, the expected total count in the next cycle is at most \(\overline B=\max_a\Lambda\ell_a\). Thus the expected total sample count in the first \(N\) cycles is at most \(N\overline B\). Monotonicity of counts and Markov give

\[
\Pr\{\max_{r\le N,e}D_e(r)>N^3\}\le\overline B/N^2.
\tag{G31}
\]

No upper exponential moment of counts is needed.

On the complement, write \(b=b_N\) and divide positive counts up to \(N^3\) into geometric cells of ratio \(1+1/b\), adding a separate zero cell. There are \(O(b\log N)\) cells per edge. If the sum of empirical divergences exceeds \(b\), choose integer budgets \(r_e\in\{0,\ldots,\lceil b\rceil\}\) such that

\[
r_e\le D_e d(\widehat\theta_e,\theta_e),
\qquad \sum_er_e\ge b-M,
\]

and record the signs of the empirical deviations. Such budgets exist by taking integer parts, or assigning \(\lfloor b\rfloor\) to an edge whose divergence already exceeds \(b\).

For a fixed edge cell \([A_e,B_e]\), budget, and sign, select \(z_e\) on the corresponding side of \(\theta_e\) satisfying

\[
d(z_e,\theta_e)=r_e/B_e.
\]

If this equation is outside the attainable endpoint range, the event is empty. When \(r_e=0\), take \(z_e=\theta_e\). On its specified cell and divergence event, monotonicity in the empirical mean gives

\[
\log L_z(r)
=\sum_e\left[
Y_e(r)\log\frac{z_e}{\theta_e}
+\{D_e(r)-Y_e(r)\}\log\frac{1-z_e}{1-\theta_e}
\right]
\ge\sum_e\frac{r_e}{1+1/b}\ge b-M-1.
\tag{G32}
\]

For a fixed vector \(z\), \(L_z(r)\) is a mean-one nonnegative martingale under \(\theta\). Conditional on past and chosen action, the physical batch is parameter independent; conditional on its counts, each new reward likelihood ratio has mean one. Pooling the same edge across actions preserves this identity. Ville's inequality therefore bounds a crossing of the threshold in (G32) at **any** \(r\le N\) by \(e^{M+1-b}\).

The number of cells, budgets, and signs is at most

\[
A_M(b+1)^{2M}(1+\log N)^M.
\]

Since \(b_N=O(\log N)\), their union bound is \(A/[N(\log N)^6]\). Add (G31) to obtain (G30). This is an anytime bound; a fixed-time Markov argument alone would not justify a data-dependent end of research. \(\square\)

If a primary certificate chooses a nonoptimal vertex, \(\theta\) belongs to its closed competing set, so (G30) must fail. If the true objective has multiple optimal vertices, \(\theta\) belongs to the closed competing set of **every** candidate, including every true optimum. Thus any primary strong certificate at a true tie requires the same failure event. This stronger observation is needed for a canonical backlog limit.

Using \(N=n_{k+1}\), the expected number of incorrectly committed primary exploitation cycles in epoch \(k\) is at most

\[
n_{k+1}\left[
\frac{A}{n_{k+1}(\log n_{k+1})^6}+
\frac{A}{n_{k+1}^2}\right].
\tag{G33}
\]

Its sum over \(k\) is finite. For this statement, any primary commitment at a true tie may be counted as incorrect, even though its regret may be zero.

## G6. Simultaneous physical-count and reward-prefix events

If \(X\ge0\), \(\mathbb EX=b>0\), and \(\mathbb EX^2=\nu< \infty\), then

\[
\mathbb Ee^{-s(X-b)}\le e^{s^2\nu/2}
\quad(s\ge0),
\]

because \(e^{-sX}\le1-sX+s^2X^2/2\) and \(\log(1+y)\le y\). Consequently independent copies satisfy

\[
\Pr\left\{\sum_{h=1}^nX_h< (1-\zeta)bn\right\}
\le\exp\left(-\frac{\zeta^2b^2n}{2\nu}\right)
\quad(0< \zeta< 1).
\tag{G34}
\]

Apply this to every action-edge pair with \(v_e^a>0\), using (G14). Finitely many such pairs give one positive lower-tail constant. Put

\[
\zeta_k=\delta_k=k^{-1/8}.
\tag{G35}
\]

For every sufficiently large \(k\), let \(\mathcal E_k\) contain the following two simultaneous events:

* For every positive action-edge pair and every physical prefix length \(n\ge k\),

  \[
  \sum_{h=1}^nB_{e,h}^a
  \ge(1-\zeta_k)n\ell_av_e^a.
  \tag{G36}
  \]

* Every pooled edge Bernoulli prefix of length \(n\ge c_0k\) has empirical mean within \(\delta_k\) of \(\theta_e\), where a fixed \(c_0>0\) is chosen smaller than

  \[
  \frac12\min_e\max_a\ell_av_e^a.
  \]

The latter quantity is positive because every retained edge occurs in a vertex. Formula (G34), followed by a geometric sum over \(n\ge k\), and Hoeffding followed by a sum over \(n\ge c_0k\), show that for constants \(A,c>0\),

\[
\Pr_\theta(\mathcal E_k^c)
\le A k^{1/4}e^{-c k^{3/4}}.
\tag{G37}
\]

Changing constants absorbs integer endpoints and finitely many small \(k\). After forcing \(k\) cycles per action, (G36) guarantees at least \(c_0k\) observations of every edge. Thus every later pooled estimate, including the oracle input and the final research estimate, is within \(\delta_k\) of \(\theta\) on \(\mathcal E_k\). Clipping cannot increase this error once the clipping interval contains the fixed interior \(\theta\).

The prefix statements are over the preassigned iid action batches and edge reward streams. They hold at their adaptive sample counts without conditioning an iid concentration inequality on a data-dependent count. Finite first moments alone would not supply the uniform shrinking-tolerance bound (G34); the finite second moment established in G2 is essential to this argument.

## G7. Success of primary research at every regular instance

Fix a corner-regular \(\theta\) with unique best vertex \(\star\), and set

\[
h_k=\lceil k^{3/4}\rceil,
\qquad
\mathcal H_k=\bigcap_{j=h_k}^k\mathcal E_j.
\]

By (G37),

\[
\Pr(\mathcal H_k^c)
\le A k^{5/4}e^{-c k^{9/16}}.
\tag{G38}
\]

On \(\mathcal H_k\), for sufficiently large \(k\), every retained \(p_j\) lies in the neighborhood \(U\), has the true unique best vertex, and has the same nonzero corner signs. All its optimal allocations are uniformly bounded. The oracle cap and flags are inactive, and (G29) makes quota overflow impossible, uniformly over earlier history.

### G7.1 The cumulative targets give actual pooled information

At the primary test in epoch \(k\), every action has at least \(k\) cycles, and

\[
C_a^{\rm pri}(k)\ge\lceil W_a(k)\rceil.
\]

For an off-support edge, (G36) applied to its **total actual action count** gives

\[
\begin{aligned}
D_e
&=\sum_a\sum_{r=1}^{C_a^{\rm pri}(k)}B_{e,r}^a\\
&\ge(1-\zeta_k)\sum_a\ell_av_e^aC_a^{\rm pri}(k)\\
&\ge(1-\zeta_k)\sum_a\ell_av_e^aW_a(k)\\
&\ge(1-\zeta_k)
\sum_{j=h_k}^k(1+\varepsilon_j)d_jw_e(t^{(j)}).
\end{aligned}
\tag{G39}
\]

The last step discards old nonnegative increments. This is the exact connection between accumulated targets, cycle counts, and pooled edge information; no expected-count substitution is made in the likelihood test.

For every \(e\in S\), the true-leader top-up additionally gives

\[
D_e\ge\tfrac12\ell_\star v_e^\star k^8
\tag{G40}
\]

for all sufficiently large \(k\).

### G7.2 Excluding all low-information competitors

Suppose the primary test failed. Then there would be \(q\in[0,1]^E\) making a competitor at least as good as \(\star\) and satisfying

\[
\sum_eD_ed(\widehat p_e,q_e)\le\beta_k.
\]

By Pinsker and (G40),

\[
\|q_S-\widehat p_S\|_\infty
\le A\sqrt{\beta_k/k^8}=O(k^{-3}).
\tag{G41}
\]

First consider \(\mathcal B(\theta)=\varnothing\). Regularity then means **all** corner gaps are strictly negative. Since \(\widehat p\) is close to \(\theta\), (G41) makes \(q_S\) close to \(\theta_S\). Even putting every off-support coordinate at one leaves every competitor's score gap negative. Thus such a \(q\) cannot exist. This proves primary success in the \(C(\theta)=0\) case directly, without applying a positive-information inequality to \(t=0\).

Otherwise a positive-corner competitor exists. Apply (G20) to each recent \(t^{(j)}\), with \(p=p_j\) and \(p'=\widehat p\). The support error is at most \(O(k^{-3}+\delta_j+\delta_k)\), so

\[
\sum_{e\notin S}w_e(t^{(j)})d(\widehat p_e,q_e)
\ge1-A(\delta_j+\delta_k+k^{-3}).
\tag{G42}
\]

Combining with (G39), total discrepancy is at least

\[
(1-\zeta_k)
\sum_{j=h_k}^k(1+\varepsilon_j)d_j
\{1-A(\delta_j+\delta_k+k^{-3})\}.
\tag{G43}
\]

This exceeds \(\beta_k\) for all sufficiently large \(k\). Indeed,

\[
\beta_k\asymp k^2,
\quad \frac{\beta_{h_k-1}}{\beta_k}=O(k^{-1/2}),
\quad \delta_{h_k}=O(k^{-3/32}),
\quad \varepsilon_k=k^{-2/32},
\quad \zeta_k=k^{-4/32}.
\]

Throughout the retained range, \(\varepsilon_j\ge\varepsilon_k\) and \(\delta_j\le\delta_{h_k}\). The positive inflation therefore dominates the discarded old weight, both estimation errors, and count error. Expression (G43) is at least \(\beta_k(1+\varepsilon_k/2)\) after increasing the deterministic instance-dependent threshold for \(k\). This contradicts the assumed discrepancy budget.

Hence the primary test succeeds on \(\mathcal H_k\), and

\[
\Pr\{\text{fallback in epoch }k\}
\le A k^{5/4}e^{-c k^{9/16}}
\tag{G44}
\]

at each regular instance, for sufficiently large \(k\). Multiplication by any polynomial research budget remains summable. No convergence of individual optimal allocations is used: all sufficiently recent allocations satisfy information constraints near the same true parameter, and their information adds.

## G8. Fallback gives universal efficiency and resolves true ties

At a fallback decision all actions have at least \(k^8\) cycles. Use (G34) with a fixed relative error to obtain lower physical counts, then apply Hoeffding to every reward prefix above the resulting count threshold. With the explicit edge tolerance

\[
\frac{\tau_k}{4\Lambda}=\frac1{4\Lambda k},
\]

one obtains

\[
\Pr\left\{\text{a fallback decision has }
\max_e|\widehat p_e-\theta_e|>
\frac1{4\Lambda k}\right\}
\le A e^{-c k^6}.
\tag{G45}
\]

The bound is unconditional and follows from simultaneous prefixes, so conditioning on the event of fallback is unnecessary. Polynomial prefactors from geometric sums are absorbed by decreasing \(c\).

On the complementary event, every score has error at most \(\tau_k/4\). Every true optimum is within \(\tau_k/2\) of the empirical maximum. For sufficiently large \(k\), each truly nonoptimal vertex is excluded from (G28) by its fixed positive gap. Thus (G28) is exactly the set of true optimal vertices, including when there are several, and the fallback picks \(v^\dagger\). If all vertices are optimal, the same conclusion holds with the whole vertex set.

The expected total number of wrong fallback exploitation cycles is finite, because

\[
\sum_kn_{k+1}Ae^{-c k^6}< \infty.
\tag{G46}
\]

There are at most \(O(\sqrt{\log(N+2)})\) epochs up to a deterministic cycle horizon \(N\), and each uses at most \(Kk^8\) research cycles. Combining (G33) and (G46), for every interior parameter,

\[
\sum_a\ell_a\Delta_a(\theta)\mathbb E_\theta C_a(N)
=O_\theta\bigl((\log(N+2))^{9/2}\bigr)+O_\theta(1).
\tag{G47}
\]

Here \(\Delta_a=r^*(\theta)-\theta\cdot v^a\ge0\) also when the optimum is not unique. Thus uniform efficiency is proved on the full interior parameter family, not only on the subset where sharp attainment is asserted.

## G9. Exact exploration cost without optimizer continuity

Fix a regular uniquely optimal \(\theta\). On \(\mathcal E_j\), for sufficiently large \(j\), G3 and the exact oracle imply

\[
\sum_a\Delta_a(\theta)t_a^{(j)}
=C(\theta)+O(\delta_j).
\tag{G48}
\]

Indeed its objective at \(p_j\) is exactly \(C(p_j)\); (G23) and the uniform allocation norm bound control both parameter substitutions. On the complementary event, the cap gives the deterministic upper bound \(\Lambda j\). Formula (G37) makes its product with \(d_j=O(j)\) summable. Therefore the total weighted target cost satisfies

\[
\begin{aligned}
\sum_a\ell_a\Delta_a(\theta)\mathbb EW_a(k)
&=\sum_{j\le k}(1+\varepsilon_j)d_j
\mathbb E\sum_a\Delta_a(\theta)t_a^{(j)}\\
&\le C(\theta)\beta_k+o(\beta_k)+O(1).
\end{aligned}
\tag{G49}
\]

Skipped initialization increments are zero and affect only a finite constant. Explicitly, the inflation term is \(O(k^{31/16})\), the estimation term is \(O(k^{15/8})\), and both are \(o(k^2)\).

It remains to account for actual cycles, not just targets. Since each \(W_a\) is a nondecreasing cumulative sum, the number of cycles ever caused by its quota top-ups through epoch \(k\) is at most \(\lceil W_a(k)\rceil\). There is one final rounding error per action, not one per epoch. Forced-floor cycles contribute at most \(k\) per action. Correct-leader top-ups cost zero. Wrong-leader top-ups cost at most a constant times \(B_j1_{\mathcal E_j^c}\), whose expectations are summable by (G37). Fallback research costs at most a constant times \(B_j\) on its invocation event; (G44) makes these expectations summable. Incorrect exploitation has finite total expected cost by (G33) and (G46).

It follows from (G49) that for deterministic cycle horizons,

\[
\limsup_{N\to\infty}
\frac{\sum_a\ell_a\Delta_a(\theta)\mathbb EC_a(N)}{\log N}
\le C(\theta).
\tag{G50}
\]

For \(n_k\le N< n_{k+1}\), all of epoch \(k\)'s target may already have been paid, but

\[
\frac{\beta_k}{\log n_k}\longrightarrow1,
\]

so this does not inflate the leading coefficient.

This accounting is the reason for cumulative **increments** in (G26). Coordinatewise maxima of unrelated optimal allocation vectors could accumulate incompatible extreme optimizers and overpay; the present sum charges every information allocation exactly once at its own near-optimal objective value.

## G10. Conversion to physical-time completion regret

Let \(K(T)\) count cycles started before physical time \(T\). Each extra cycle requires a new external arrival, so pathwise

\[
K(T)\le A_{\rm tot}(T)+1,
\qquad A_{\rm tot}(T)\sim\operatorname{Pois}(\Lambda T).
\tag{G51}
\]

For \(N_T=\lceil2\Lambda T+2\rceil\), a Poisson upper-tail bound gives

\[
\mathbb E[K(T)1_{\{K(T)>N_T\}}]
\le A(1+T)e^{-cT}.
\tag{G52}
\]

Extend the last started cycle to its actual endpoint. Its added assignment loss is nonnegative. At each cycle **start**, its action and the event that it has started before \(T\) are known; its conditional mean duration is \(\ell_a\). Tonelli and conditional expectation therefore yield

\[
\mathbb E\int_0^T[r^*(\theta)-\theta\cdot x(t)]\,dt
\le\sum_a\ell_a\Delta_a(\theta)
\mathbb EC_a(K(T)),
\tag{G53}
\]

where the right side counts the actions of those started cycles, extending the cycle sequence to their eventual completion. It does not apply Wald's identity at a duration-biased completed-cycle stopping index. All action-dependent \(\ell_a\) remain explicit.

Replace \(K(T)\) by \(N_T\); (G52) bounds the excess weighted cycle counts by an exponentially small term. Then (G50) and the bounded pending correction (G17) prove (G7). Applying the same argument to (G47) proves polylogarithmic calendar-time regret for every interior parameter. The complete argument requires neither common server loads nor exponential service tails.

## G11. Literal mean-backlog convergence under adaptive cycle lengths

Bounded expected queues alone would not prove the literal limits required by the model. A Gamma-convolution argument for an entire adaptive sequence of cycle durations would also be invalid, because an action may depend on previous holding times. The following argument uses only a long segment whose action is fixed before its future durations are generated.

Let \(\sigma_k\) be the physical start of epoch \(k\)'s research phase, and \(V_k\) its research duration; a skipped early phase has duration zero. Conditional on the complete history at the end of the preceding research phase, the next exploitation action and the number \(J_k\) of cycles until \(n_k\) are already fixed. For sufficiently large \(k\),

\[
J_k\ge n_k-n_{k-1}-B_{k-1}
=n_k(1-o(1)).
\tag{G54}
\]

Those \(J_k\) future cycles are iid under their fixed action. Each decomposes as an independent \(\operatorname{Exp}(\Lambda)\) idle plus a busy excursion, and the whole idle sequence is independent of the busy-excursion sequence. Thus, conditional on that history, the start time \(\sigma_k\) is a shift of a Gamma\((J_k,\Lambda)\) variable convolved with an independent distribution. The Gamma density has supremum at most \(A\Lambda/\sqrt{J_k}\). Conditioning and mixing therefore prove

\[
\sup_s f_{\sigma_k}(s)\le\frac{A}{\sqrt{n_k}}
\tag{G55}
\]

for all sufficiently large \(k\). No density bound for an arbitrary adaptive cycle sum has been asserted.

Research uses at most \(B_k\) cycles, each with conditional expected duration at most \(\ell_{\max}=\max_a\ell_a\), so

\[
\mathbb EV_k\le B_k\ell_{\max}.
\tag{G56}
\]

Fix a physical window length \(H>0\) and put \(H_k=n_k^{1/4}\). For every deterministic \(t\),

\[
\begin{aligned}
\Pr\{[\sigma_k,\sigma_k+V_k]\cap[t-H,t]\ne\varnothing\}
&\le\Pr\{\sigma_k\in[t-H-H_k,t]\}+\Pr\{V_k>H_k\}\\
&\le\frac{A(H+H_k)}{\sqrt{n_k}}
+\frac{B_k\ell_{\max}}{H_k}.
\end{aligned}
\tag{G57}
\]

The right sides are summable over \(k\), and their tails tend to zero uniformly in \(t\). Each fixed early phase has finite duration almost surely, so its probability of intersecting a window tending to infinity goes to zero. Therefore the probability that a late fixed physical window meets any research phase tends to zero. This step uses only the mean duration in (G56), not a positive moment-generating function.

Outside research, the policy holds its committed vertex. At unique optima, nonoptimal primary commitments have the summable probabilities from G5. At true ties, **every** primary commitment has those probabilities, since the true parameter belongs to the closed competing set of every candidate. Fallback chooses the same \(v^\dagger\) except on the summable events in (G45). Tail union bounds exclude noncanonical late exploitation phases; fixed early phases occupy only finite physical time almost surely. Consequently, at every interior parameter and every fixed \(H>0\),

\[
\Pr\{\exists s\in[t-H,t]:x(s)\ne v^\dagger\}
\longrightarrow0.
\tag{G58}
\]

Apply the companion general-service finite-window coupling (Corollary GS3.1). For completeness, use a stationary rate-\(c_j\) proposal envelope at each server and a stationary fixed-routing \(v^\dagger\) reference, constructed from the same proposal primitives. On a window where the actual action is \(v^\dagger\), all future acceptances, service marks, and type marks agree. When the stable envelope empties, both actual and reference queues empty and then coincide. A stationary subcritical M/G/1 envelope hits empty in finite time almost surely, so its probability of failing to empty in a window of length \(H\) tends to zero as \(H\to\infty\). The integrable stationary envelopes in (G16) give uniform integrability of both marked queue counts. This transfers convergence in coupling probability to convergence of expected type counts without requiring any queue-length second moment. First let \(t\to\infty\) using (G58), and then let \(H\to\infty\).

In the stationary fixed-routing reference, type marks at server \(j\) are iid with probabilities \(v^\dagger_{ij}/a_j(v^\dagger)\), independently of its unlabelled queue. Its M/G/1 mean therefore gives exactly (G8). Zero-rate servers contribute zero. For exponential service \(b_{1j}=1/\mu_j\), \(b_{2j}=2/\mu_j^2\), this specializes to

\[
q_i(v^\dagger)=\sum_j
\frac{v^\dagger_{ij}}{\mu_j-a_j(v^\dagger)}.
\]

Finally, conservation and feasibility give

\[
\mathbb ED_j(T)\le\mathbb EA_j(T)
=\mathbb E\int_0^Ta_j(x(t))\,dt\le c_jT
\]

at every real time. Under FCFS each job has finitely many predecessors on arrival and finite service requirements; all those predecessors and the job eventually finish. This proves the remaining physical admissibility assertions.

# Part VI. Closed coefficients on cyclic two-matching queues

## 1. Model and exact candidate

Fix an integer m >= 2 and μ > 1. There are m types, each arriving as an independent rate-one Poisson process, and m servers of independent exponential rate μ. The retained capacity is c_j=1, so the positive slack is μ-1. Type i may use server i or server i+1 (cyclic subscripts). The two perfect matchings are denoted A and B.

Every feasible routing matrix is

    x(u) = (1-u)x^A + u x^B,  0 < = u < = 1.

Indeed, total arrival rate equals total retained capacity, so every column sum is one. If u_i is type i's rate on its shifted edge, column i has rate 1-u_i+u_{i-1}; hence all u_i are equal. The graph is connected and cyclic. The routing polytope is generally degenerate in the original standard-form sense, which is explicitly allowed by the existing arbitrary-subpolytope extension. Do not claim this example satisfies that original extra nondegeneracy hypothesis.

The m rewards on matching A are independent Bernoulli variables of unknown means a=(a_1,...,a_m) in (0,1)^m; those on B have means b in (0,1)^m. Rewards are independent across jobs and from physical primitives and are disclosed only at service completion. Assume, by relabeling, that

    r_A = sum_i a_i > r_B = sum_i b_i,
    Δ = r_A-r_B > 0.

Define

    I(b,r_A) = inf { sum_i kl(b_i,q_i) : q in [0,1]^m, sum_i q_i >= r_A },

where kl is Bernoulli relative entropy, with its usual extended endpoint values. Since sum b <  r_A <  m and b_i are interior, this is positive and finite. The infimum is attained at a unique interior vector with sum q_i=r_A and q_i>b_i for every i.

**Theorem C (exact optimum within the full physical two-matching model).** Among all uniformly efficient predictable feasible-rate policies on this instance class, the optimal logarithmic completion-regret coefficient is

    C(a,b) = Δ / I(b,r_A).

The lower bound holds for the entire predictable feasible-rate class, allowing every mixture u(t). The upper bound below is attained by one horizon-free policy that uses only A or B and switches at global-empty regeneration times. Its statements hold at every interior mean vector with unequal matching sums. At ties, assignment loss is zero for every feasible action and completion regret is bounded; therefore the same policy is uniformly efficient on the whole interior family.

For a_i=a and b_i=b with 0< b< a< 1, strict convexity and the symmetry of the constraint give

    I(b 1,ma) = m kl(b,a),
    C(a 1,b 1) = (a-b)/kl(b,a).

The KL-index policy in this subsection is first proved for exponential service on the cyclic family. The common-law nonexponential extension is proved below. The general-polytope policy is the separate construction in Part V; neither result covers unknown physical means, zero slack or arbitrary correlated rewards.

The dimension and slack are fixed in the asymptotic statement. Regenerative cycles can be very long: ell=1/[m(1-1/μ)^m]. The proof does not give polynomial finite-horizon constants in m or inverse slack, and does not preserve the original sparse policy's explicit dimension/gap guarantee. The two policies are separate valid results. An implementer may prefer the original policy at finite horizons even though the cycle policy has the smaller asymptotic coefficient on this special family.

## 2. The one-dimensional numerical formula for I

Let r in (sum b,m). Lagrange multipliers give a unique η>0 for which

    sum_i q_i(η) = r,
    (q_i-b_i)/(q_i(1-q_i)) = η,

and

    q_i(η) = [η-1+sqrt((1-η)^2+4η b_i)]/(2η).

Use the continuous limit q_i(0)=b_i. Each coordinate is strictly increasing in η, and tends to one as η tends to infinity, so the scalar root exists and is unique. At the solution,

    I(b,r) = sum_i kl(b_i,q_i(η)).

Proof: kl(p,q) is strictly convex in q for p in (0,1), because its second derivative is p/q^2+(1-p)/(1-q)^2>0. A finite minimizer cannot be on q_i=0 or 1. If q_i< b_i, increasing it toward b_i lowers cost and preserves feasibility, so q_i>=b_i. Strict inequality follows from the positive common multiplier. The sum constraint is active because otherwise each positive displacement could be reduced. The implicit scalar equation and strict monotonicity also show continuity of I in (b,r) on the displayed open domain. This elementary convex program is not a new generic information-projection principle.

## 3. Regeneration removes the feedback delay without changing the coefficient

A cycle starts with the entire network empty, includes the wait until its next arrival, and ends at the next time the entire network is empty. Choose a matching at cycle start and hold it for the entire cycle. The decision is measurable from completed past cycles and independent randomization. Every job in a cycle completes before the next decision, so the cycle's whole observation is then available.

During either matching, every server receives an independent rate-one Poisson input. Its type label changes with the matching, but its unlabelled queue has exactly the same birth-death generator. Conditional on the past and the matching decision, the next unlabelled cycle is independent of the past and has one common physical law. Its duration L and vector B=(B_1,...,B_m) of arrivals/completions at the m servers are independent of all reward values. The distribution of B is exchangeable.

Write

    π_0 = (1-1/μ)^m,
    ell = E L = 1/(m π_0).

For each coordinate, E B_i=ell. The total B_tot is at least one in every cycle. Both L and B_tot have a finite positive exponential moment. A proof that does not incorrectly condition a stopped Poisson count on its stopping time follows in Section 4.

The observed cycle on a selected matching consists of the physical history, B, and B_i Bernoulli rewards for each component i. Given B, the reward streams are independent. Consequently, changing matching B's parameter b to q changes the one-cycle divergence by exactly

    KL(Q_b,Q_q) = E sum_i B_i kl(b_i,q_i)
               = ell sum_i kl(b_i,q_i).

The expected total reward of one completed A cycle is ell r_A and of one B cycle is ell r_B. Their expected time is the same ell. Thus exploration's reward loss and its information are multiplied by the same physical constant. The cancellation is an identity; it is not a claim that arbitrary delayed-feedback algorithms automatically retain their constants.

## 4. Exponential cycle moments, proved for every μ>1

Let Q be the product of m independent rate-one/rate-μ M/M/1 queues. Its invariant law is

    π(q) = (1-ρ)^m ρ^(sum q_i),  ρ=1/μ.

For one coordinate the Dirichlet form is

    E_1(f,f) = sum_{k>=0} (1-ρ)ρ^k [f(k+1)-f(k)]^2.

Put d_k=f(k+1)-f(k) and choose z=ρ^(-1/2)>1. Weighted Cauchy-Schwarz gives

    [f(k)-f(0)]^2
      < = z^k/(z-1) sum_{j< k} z^(-j)d_j^2.

Multiplying by (1-ρ)ρ^k and summing k yields

    Var_π(f) < = E_π[(f-f(0))^2]
             < = [ρz/((z-1)(1-ρz))] E_1(f,f)
              = (sqrt(μ)-1)^(-2) E_1(f,f).

Initially prove this for finitely supported differences and extend by closure. Variance tensorization therefore gives the product Poincaré inequality with

    g = (sqrt(μ)-1)^2 > 0.

If f vanishes at the all-zero state, Cauchy-Schwarz on its complement gives

    (π f)^2 < = (1-π_0)||f||_2^2,
    Var_π(f) >= π_0 ||f||_2^2.

Therefore the product process killed upon hitting zero has Dirichlet form at least g π_0 times the squared L2 norm. Its killed semigroup K_t satisfies

    ||K_t f||_2 < = exp(-g π_0 t)||f||_2.

For a process starting at the unit vector e_j,

    P_{e_j}(τ_0>t)
      = (K_t 1_{q!=0})(e_j)
      < = sqrt((1-π_0)/π(e_j)) exp(-g π_0 t).

This also follows by differentiating ||K_t f||_2^2 and applying Gronwall, so no exact spectral characterization is needed. The empty holding time is Exp(m). After that first arrival, the state is some e_j. Thus L has an exponential tail and a finite positive exponential moment.

To handle B_tot, let A(t) count all exogenous arrivals. For 0< c< 1/m,

    P(B_tot>=n) < = P(L>cn)+P(A(cn)>=n).

The first term is exponentially small by the preceding result, and the second by the ordinary deterministic-time Poisson Chernoff bound. Hence B_tot has an exponential tail and a finite positive exponential moment. No conditional-Poisson-at-a-random-duration assertion is used.

The regenerative reward identity gives π_0 = (1/m)/ell, hence ell=1/(mπ_0). Applying the stopped arrival compensator, justified by these moment bounds, gives E B_i=E L=ell for every server. Alternatively first stop at L∧n and use uniform integrability. All moments and laws here concern only the physical process and are independent of the unknown rewards and chosen matching.

## 5. The horizon-free cycle policy

At the beginning of cycle n, let N_{u,i}(n) be the total number of Bernoulli rewards observed on component i of matching u in completed earlier cycles, and let hatθ_{u,i}(n) be their empirical means. If the count is zero use any empirical value, and define its weighted KL term to be zero.

Set

    f(n) = log(max(n,3)) + (3m+4) log log(max(n,3)).

For u in {A,B}, define

    U_u(n) = sup { sum_i q_i : q in [0,1]^m,
                   sum_i N_{u,i}(n) kl(hatθ_{u,i}(n),q_i) < = f(n) }.

Play a matching with maximal U_u(n), with a fixed deterministic tie rule. Initial forced cycles, if desired, add only a finite constant; they are not required for the convention above. Hold the matching until the network next becomes empty. This is a valid predictable retained-job routing policy and uses no terminal horizon.

The weighted constraint is convex and compact in extended-value convention; the supremum is attained. This is the familiar KL optimism principle with a vector observation and known random batch-size mechanism. We do not claim to have invented KL-UCB.

## 6. A self-contained multistream confidence bound with leading coefficient one

Fix a matching whose true component means p_i lie in (0,1). At the decision for cycle n, write N_i and hat p_i for its cumulative counts and empirical means, and

    X_i = N_i kl(hat p_i,p_i),  with X_i=0 when N_i=0.

There are constants C,c>0 depending on the fixed physical instance and m such that

    P{ sum_i X_i >= f(n) }
       < = C/[n(log n)^4] + C exp(-c n^2)

for all sufficiently large n. In particular this probability is summable.

Here is the complete peeling argument. The first n physical cycles have iid total arrival counts with a positive exponential moment. Exponential Markov therefore bounds the event that their total exceeds n^2 by exp(C_1 n-c_1 n^2), which can be absorbed in the last term. Thus all N_i can be truncated at n^2.

Put f=f(n) and η=1/f. Each positive N_i belongs to one of at most

    1 + log(n^2)/log(1+η) < = 1+4 f log n

geometric intervals [a_i,b_i] with b_i/a_i< =1+η. There is also a zero-count cell.

If sum X_i>=f, there are integers r_i in {0,...,ceil f} such that r_i< =X_i and sum r_i>=f-m. For example truncate each X_i at f and round down; if one exceeds f its rounded truncated contribution already exceeds f-1. Choose for each positive r_i the sign of hat p_i-p_i. On the chosen side of p_i let q_i solve

    kl(q_i,p_i)=r_i/b_i.

If this equation has no solution on that side, the proposed cell/event is empty. Use q_i=p_i when r_i=0. The one-stream likelihood ratio for alternative q_i against p_i is

    M_i = (q_i/p_i)^(N_i hat p_i)
          ((1-q_i)/(1-p_i))^(N_i(1-hat p_i)).

On the event X_i>=r_i with the chosen sign and count cell, monotonicity implies hat p_i is at least as far from p_i on that side as q_i. Therefore

    log M_i >= N_i kl(q_i,p_i)
             >= r_i/(1+η).

Endpoint q_i values are read by the usual likelihood-ratio limit; their event requires all successes or all failures. The product M=product_i M_i is a mean-one nonnegative likelihood-ratio martingale over the successive observed cycles, and remains mean one at the deterministic global decision n. To see this directly, condition on a selected matching's next batch counts: its reward likelihood ratio has conditional mean one. A cycle of the other matching contributes multiplier one. The choice of matching is based only on the past. Physical count probabilities are identical under both environments. Thus Markov's inequality applies despite adaptive matching selection and random cumulative counts.

On the specified joint event,

    M >= exp((f-m)/(1+1/f)) >= exp(f-m-1).

Union over count cells, signs, and integer divergence allocations yields

    P{sum X_i>=f, all N_i< =n^2}
      < = C_m (f+1)^(2m) (1+log n)^m exp(-f)
      < = C'_m (log n)^(3m) exp(-f).

With the displayed f(n), this is at most C/[n(log n)^4]. This proof is an explicit instance of classical likelihood peeling; its role here is to certify the precise leading constant under random regenerative batches. Constants need not be uniform near reward endpoints, because the theorem is instance-wise.

In particular, if the true best matching is A, then

    sum_n P{ U_A(n) <  r_A } <  infinity,

since a is a feasible index parameter whenever its weighted empirical divergence is at most f(n).

## 7. Number of suboptimal cycles

Let C_B(N) be the number of B cycles among the first N cycles. The successive observations obtained on B can be coupled to an iid sequence of cycle observations with its fixed law Q_b: adaptively selecting the next B cycle merely reveals the next independent element. For s such cycles let N_i(s) and hat b_i(s) denote its cumulative component statistics.

Fix ζ>0 and ε>0 sufficiently small. Since the iid cycle count B_i has mean ell and an exponential moment, and its rewards conditional on the counts are independent Bernoulli,

    P{ some N_i(s) <  (1-ζ)ell s
       or max_i |hat b_i(s)-b_i| > δ }
        < = C exp(-c s)

for every fixed δ>0. For the second event first use the lower count bound, then condition on the count vector and apply Hoeffding. The iid per-action coupling justifies this fixed-s statement; we do not condition on the adaptive total number of B plays.

Choose δ small enough that continuity from Section 2 gives

    I(hat b(s),r_A) >= I(b,r_A)-ε

whenever the empirical vector is within δ. On this good event, every q with sum q_i>=r_A satisfies

    sum_i N_i(s) kl(hat b_i(s),q_i)
       >= (1-ζ)ell s [I(b,r_A)-ε].

Consequently, if

    s > f(N)/[(1-ζ)ell (I(b,r_A)-ε)],

then B cannot be selected at a decision n< =N unless the best matching's index is below r_A or the displayed fixed-s good event fails. Every integer s is encountered before a B selection at most once. Therefore

    E C_B(N)
       < = 1 + f(N)/[(1-ζ)ell (I(b,r_A)-ε)]
          + sum_{n< =N}P{U_A(n)< r_A}
          + sum_{s>=0} C exp(-cs).

Both sums are finite constants. Letting first N tend to infinity and then ζ,ε down to zero proves

    limsup E C_B(N)/log N < = 1/[ell I(b,r_A)].

No optimal-index probability bound is needed at an adaptively selected cycle number: the proof first treats deterministic N and sums over its deterministic decisions. No pending-job estimate has been substituted for a completed observation.

## 8. Conversion to physical time and completion regret

Let S_0=0 and S_k=sum_{h=1}^k L_h. Let K(T) be the number of cycles started strictly before T. At every cycle start at least one additional arrival is required before the next start; hence pathwise

    K(T) < = A_total(T)+1,

where A_total(T) is the exogenous Poisson count of rate m. For N_T=ceil(2mT+2), Poisson tail bounds imply

    E[ K(T) 1{K(T)>N_T} ] < = C(1+T)exp(-cT).

Thus

    E C_B(K(T)) < = E C_B(N_T)+C(1+T)exp(-cT).

The instantaneous assignment loss is Δ on B cycles and zero on A cycles. Extend the final, possibly incomplete cycle to its true endpoint. Its added loss is nonnegative. At cycle k, the event S_{k-1}< T and the matching decision are measurable before its next independent physical duration. Therefore Tonelli and conditional expectation give

    E integral_0^T [v*-θ dot x(t)]dt
       < = E sum_{k: S_{k-1}< T} Δ 1{a_k=B} L_k
        = ell Δ E C_B(K(T)).

This conditioning is on cycle starts, not on whether a cycle finishes before T. Using completed-cycle stopping counts in that identity without this correction would be invalid.

The existing assignment-to-completion identity and the stationary queue domination give

    R(T) < = ell Δ E C_B(K(T)) + m/(μ-1).

Since log N_T/log T tends to one, Section 7 proves

    limsup_{T->infinity} R(T)/log T < = Δ/I(b,r_A).

This establishes uniform efficiency at every unequal interior pair, and matches the joint information lower bound. There is no cycle-length multiplier left in the coefficient. No asymptotic replacement K(T)≈T/ell and no assertion about independent random stopping times is needed for the upper proof.

## 9. All physical admissibility requirements

Every chosen matching has server rates exactly one, so the instantaneous retained capacity constraint is satisfied. For every server and every real T,

    E D_j(T) < = E A_j(T) = T.

Every arrival is retained and assigned once. FCFS service and positive recurrence imply eventual completion of every job. The network always starts empty.

The unlabelled queue process has the same product M/M/1 law under the adaptive matching policy. More precisely, conditional on the entire history at a cycle start and the selected matching, the next unlabelled physical cycle has the same fixed law under either matching. The matching decisions can depend on past queue observations and are not asserted to be statistically independent of the queue process. Its expected total queue length converges to m/(μ-1).

For the literal type-backlog limit, consider the cycle containing deterministic time t. It began empty and its matching is fixed; thus all jobs at server σ(i) in that cycle are of type i. Conditional on the cycle's start history and chosen matching, its future unlabelled process is exchangeable in servers. The event that it has not yet returned to zero is permutation invariant, so this exchangeability persists after conditioning on that event and its elapsed time. Summing over the possible start histories/cycles proves the exact identity

    E Q_i(t) = (1/m) E sum_j Q_j(t).

It follows that

    lim_{t->infinity} E Q_i(t) = 1/(μ-1)

for every i, under every parameter vector, including tied means. This proves the original literal limit, not just a uniform bound. It avoids assuming that KL-UCB's action at every deterministic physical time converges in probability, which is not needed here.

## 10. Strict separation from one-edge alternatives

At a symmetric true instance a_i=a, b_i=b, changing only one inactive B edge within the Bernoulli family can raise B's total reward by at most 1-b. Therefore if

    m(a-b) >= 1-b,

every one-edge alternative set in the old Theorem 3 is empty (the equality case permits only a tie at endpoint one, not a uniquely better alternative). The old sum of φ_e/K_e is zero.

Joint alternatives remain available: raise every B mean to a+h with 0< h< 1-a. Their limit information per unit B time is m kl(b,a). Hence the exact unavoidable and attained coefficient is strictly positive:

    (a-b)/kl(b,a) > 0.

Example: m=2, a=9/10, b=1/10. One-edge alternatives are impossible because 8/5>9/10. Yet kl(1/10,9/10)=(4/5)log9, and the optimal coefficient is 1/log9. This is a physical routing instance, not an arbitrary auxiliary polytope; its standard-form degeneracy has been disclosed above. It shows that merely summing legal one-edge changes can miss the entire first-order cost even when a uniformly efficient policy with that exact cost exists.

### A direct lower proof for this family

The sharp lower bound does not have to rely on the general tangent-cone theorem. Let any predictable feasible-rate policy choose x(t)=x(u(t)), and put H(T)=integral_0^T u(t)dt. Conservation and nonnegative means imply

    R^(a,b)(T) >= Δ E_(a,b) H(T).

Fix an interior vector q with sum q_i>r_A and use the alternative parameter (a,q). Its gap is Δ'=sum q_i-r_A>0 and

    R^(a,q)(T) >= Δ' E_(a,q)[T-H(T)].

For E_T={H(T)< T/2}, uniform efficiency at both environments gives

    P_(a,b)(E_T) -> 1,
    P_(a,q)(E_T) = o(T^(α-1)) for every α>0.

The recorded control path is part of the revealed history, so E_T is measurable for change of measure. The reward laws on A do not change. Each B component has predictable assignment intensity u(t), and the revealed-history likelihood identity plus D_Bi< =A_Bi gives

    KL(Hist_(a,b),Hist_(a,q))
      = sum_i E_(a,b)D_Bi(T) kl(b_i,q_i)
      < = E_(a,b)H(T) sum_i kl(b_i,q_i).

The binary data-processing bound therefore implies

    liminf E_(a,b)H(T)/log T >= 1/sum_i kl(b_i,q_i).

Optimize over legal interior q with sum q_i>r_A. By continuity, the infimum over this strict set equals I(b,r_A): the unique boundary minimizer in Section 2 is interior and can be increased slightly. Hence

    liminf R^(a,b)(T)/log T >= Δ/I(b,r_A).

The argument uses the full feasible-rate class and does not require regeneration or pure actions on the lower-bound side. It does require the usual hidden-reward independence and integrable revealed-likelihood factorization, both automatic for interior Bernoulli means. It does not derive a quantitative lower bound from the old weak consistency condition.

## The common-law finite-second-moment extension

The two-matching cyclic queue theorem extends from exponential services to **any common independent FCFS service law with finite second moment and mean strictly below one**. Its optimal logarithmic completion-regret coefficient is unchanged:

\[
\lim_{T\to\infty}\frac{R_\pi(T)}{\log T}
=\frac{r_A-r_B}{\inf_{\sum_i q_i\ge r_A}\sum_i d(b_i,q_i)}.
\tag{GR1}
\]

The equality holds for the regenerative KL-index policy at every fixed interior Bernoulli instance with unequal matching sums, and the corresponding lower bound holds for every uniformly efficient predictable feasible-rate policy on this full physical routing polytope. The original all-time expected departure caps remain exact. For every type, the literal limiting expected backlog is

\[
\lim_{t\to\infty} E Q_i(t)
=\rho+\frac{E S^2}{2(1-\rho)},\qquad \rho=E S< 1.
\tag{GR2}
\]

This includes service distributions with no positive exponential moment, such as appropriately scaled Pareto laws with tail exponent strictly greater than two. The algorithm requires neither a service moment bound nor a service moment-generating function.

There are two distinct facts behind this extension.

1. Full-network empty-to-empty cycles of independent subcritical M/G/1 queues have finite second moments when the service laws have finite second moments. Part IV gives a complete workload proof; it does not invoke unspecified geometric ergodicity and does not assume a third service moment.
2. The leading-one KL confidence argument and suboptimal-cycle bound actually need only **finite first moments of the regenerative batch counts**. A cubic count truncation and a one-sided negative-Laplace argument replace the exponential-moment hypotheses in the original cycle-bandit proof. Hsu–Robbins is valid but unnecessary here.

The finite second service moment is used to ensure bounded pending reward and a finite literal mean backlog. It also gives the stronger cycle-moment result proved below. These roles should not be conflated.

### Physical assumptions for the common-law extension

For the cyclic routing application there are `m>=2` types of independent rate-one Poisson arrivals, `m` servers with retained caps one, and the two cyclic perfect matchings A and B from the cyclic theorem. Every feasible rate matrix belongs to the complete segment between these matchings. Each server uses work-conserving FCFS service at unit workload speed. Service requirements have a common law S, independent across all jobs and independent of arrivals, all rewards, and policy randomization. Assume

\[
S>0\ \text{a.s.},\qquad 0< \rho=E S< 1,\qquad b_2=E S^2< \infty.
\tag{GR3}
\]

Allowing an atom at zero is possible with immediate service of zero-size jobs and the same arrival-based cycle convention. Assuming strictly positive service makes the cycle endpoints unambiguous and covers the intended general-service extension. The effective service rate is `mu=1/rho>1`, so the retained cap has fixed strictly positive slack.

The reward vector on matching A is `a=(a_1,...,a_m)`, and on matching B is `b=(b_1,...,b_m)`, with all coordinates in `(0,1)`. Rewards are Bernoulli and are first disclosed at completion. A fresh service requirement is not available to the routing decision. For the upper policy, matching changes occur only when every queue is empty, and a chosen matching is held for an entire subsequent empty-to-empty cycle.

Write L for a full cycle duration, including its initial idle holding time. To avoid confusing the service variable with matching B, write `Z_j` for a cycle's number of arrivals/completions at server j and `Z_tot=sum_j Z_j`. These are the variables denoted `B_j` and `B_tot` in the cyclic theorem.

## 4. Why the regenerative learning proof needs only finite mean batches

For the equal-service cyclic model, Lemma GR-A gives

\[
\pi_0=(1-\rho)^m,\qquad
\ell=E L=\frac1{m(1-\rho)^m},\qquad E Z_i=\ell.
\tag{GR21}
\]

Conditional on the past and on the matching chosen at a global-empty time, future physical primitives have the same law for either matching. Every server receives an independent rate-one Poisson input and the same service law. Thus the next unlabelled physical cycle is independent of the past with one common law. Its counts are exchangeable. Conditional on these counts, all reward observations are independent Bernoulli observations on the chosen matching.

This conditional statement does **not** say that the whole queue path is statistically independent of all action decisions: later decisions can depend on earlier cycle counts and rewards. It says that the next physical cycle has a common conditional law, which is the exact fact used by the proof.

For a general random-batch bandit with this property, the two changes below remove the positive-exponential-moment hypothesis from Sections 6 and 7 of the cyclic theorem in Part VI.

### 4.1 Cubic count truncation preserves the leading-one confidence bound

At deterministic global decision n, every coordinate's observed count is at most the total number of arrivals in the first n physical cycles. Finite means alone imply

\[
P\!\left\{\sum_{k=1}^n Z_{{\rm tot},k}>n^3\right\}
\le\frac{n E Z_{\rm tot}}{n^3}
=\frac{m\ell}{n^2}.
\tag{GR22}
\]

This probability is summable. Independence is not even needed for this Markov step; identical finite conditional means suffice.

Keep exactly the index threshold from the cyclic proof above,

\[
f(n)=\log(\max\{n,3\})+(3m+4)\log\log(\max\{n,3\}).
\tag{GR23}
\]

On the event in which all counts are at most `n^3`, apply the same likelihood peeling with ratio `1+1/f(n)`. Each positive coordinate now has at most

\[
1+\frac{3\log n}{\log(1+1/f(n))}
\le1+6f(n)\log n
\]

count cells, instead of the previous `1+4f(n)log n`. This changes only the finite multiplicative constant, not a power of log n.

For completeness, the rest of the argument is as follows. Write `X_i=N_i d(hat p_i,p_i)`. If `sum_i X_i>=f`, select integer allocations `0< =r_i< =ceil f`, with `r_i< =X_i` and `sum_i r_i>=f-m`. In each count cell `[a_i,b_i]`, select the side of `hat p_i-p_i` and a fixed alternative `q_i` on that side satisfying `d(q_i,p_i)=r_i/b_i`; cells without such a point are empty. The likelihood ratio of this fixed alternative has logarithm at least `r_i/(1+1/f)` on the selected event. The product ratio therefore exceeds `exp(f-m-1)`.

At a deterministic global decision its expectation is one, even with adaptive matching selection: condition on the next selected cycle's physical counts, integrate its independent Bernoulli likelihood ratios to one, and iterate. A cycle of the other matching contributes one. Union over count cells, signs and allocations gives

\[
P\!\left\{\sum_i N_i d(\widehat p_i,p_i)\ge f(n)\right\}
\le\frac{C}{n(\log n)^4}+\frac{m\ell}{n^2}
\tag{GR24}
\]

for all sufficiently large n. Hence the best matching's index is below its true total mean only on a summable sequence of probabilities. No positive count moment beyond the first is used.

The alternatively available second-count-moment proof is also valid: retain the old `n^2` cutoff, use independence and Chebyshev to bound its overflow by `O(n^{-3})`. The cubic-cutoff version is simpler and records the genuinely weaker probabilistic requirement.

### 4.2 Lower count tails are exponential without an upper exponential moment

The only fixed-s count deviation used in the suboptimal-cycle proof is a **lower** deviation. Let Z be any nonnegative integrable random variable with `E Z=ell>0`. Its negative Laplace transform is always finite, and dominated convergence gives

\[
\log E e^{-hZ}=-h\ell+o(h)\quad(h\downarrow0).
\]

For fixed `0< zeta< 1`, choose `h>0` small enough that

\[
\log E e^{-hZ}\le-h(1-\zeta/2)\ell.
\]

For independent copies this yields

\[
P\!\left\{\sum_{k=1}^s Z_k< (1-\zeta)\ell s\right\}
\le e^{-h\zeta\ell s/2}.
\tag{GR25}
\]

Applying this separately to the finitely many cycle-count coordinates controls every needed count lower tail exponentially. Conditional on the count vector, Hoeffding controls the empirical Bernoulli means whenever every count is at least `(1-zeta)ell s`. Thus for every fixed small empirical tolerance delta,

\[
P\{\exists i:N_i(s)< (1-\zeta)\ell s
\ \text{or}\ \max_i|\widehat b_i(s)-b_i|>\delta\}
\le C e^{-cs}.
\tag{GR26}
\]

The iid sequence here is a pre-generated sequence of observations for matching B. An adaptive selection reveals its next unused element. We do not condition on the adaptively realized number of B plays or on whether the sth play eventually occurs. At a selection with s previous B plays, its bad statistics are contained in the fixed-s bad event of this coupled sequence.

Hsu and Robbins' finite-variance complete-convergence theorem would also give a summable sequence of bad count probabilities, since Lemma GR-A supplies finite count variance. However, (GR25) is elementary, stronger for the required one-sided event, and uses only a first moment. No Hsu–Robbins theorem or unverified rate is needed in the final proof.

## 5. Exact coefficient with finite-second-moment FCFS service

Let

\[
r_A=\sum_i a_i>r_B=\sum_i b_i,\qquad
\Delta=r_A-r_B,
\]

and define the same positive finite information number

\[
I(b,r_A)=\inf\left\{\sum_i d(b_i,q_i):
q\in[0,1]^m,\ \sum_i q_i\ge r_A\right\}.
\tag{GR27}
\]

The strict-convexity proof, unique interior minimizer, scalar multiplier formula and continuity of this information projection in the cyclic proof above are unchanged. These are reward-law facts independent of service times.

### 5.1 Horizon-free policy

At the beginning of cycle n, for each matching u use all the completed earlier cycles of that matching to form counts `N_{u,i}(n)` and means `hat theta_{u,i}(n)`. Define

\[
U_u(n)=\sup\left\{\sum_i q_i:
q\in[0,1]^m,\
\sum_i N_{u,i}(n)d(\widehat\theta_{u,i}(n),q_i)\le f(n)\right\}.
\tag{GR28}
\]

A zero-count coordinate has weighted divergence zero. Choose a matching with maximal index, use a fixed tie rule, and keep that matching until the next global-empty time. All rewards of the previous cycle have then been disclosed. The policy is exactly the one in the cyclic proof above, with the same threshold f; the proof's count cutoff is not an algorithmic parameter.

### 5.2 One-cycle information and cost

Changing matching B's reward mean from b to q leaves the entire physical-cycle law unchanged. Conditional on the physical counts, reward likelihoods factor. Therefore

\[
\operatorname{KL}(Q_b,Q_q)
=E\sum_i Z_i d(b_i,q_i)
=\ell\sum_i d(b_i,q_i).
\tag{GR29}
\]

The expected assignment reward difference between an A cycle and a B cycle is `ell Delta`. Its duration mean is ell for either matching. Thus information and expected assignment loss share the same cycle multiplier. This is a proved identity for the selected cyclic physical family, not a black-box claim that arbitrary delayed bandit policies preserve sharp constants.

### 5.3 Expected suboptimal cycle count

Write `C_B(N)` for B selections among the first N cycles. The summable optimal-index bound (GR24), fixed-s deviation bound (GR26), and continuity of (GR27) give exactly the threshold argument of the cyclic proof above. For every sufficiently small `zeta,epsilon>0`,

\[
E C_B(N)
\le 1+\frac{f(N)}{(1-\zeta)\ell[I(b,r_A)-\varepsilon]}
+K_{\zeta,\varepsilon},
\tag{GR30}
\]

where `K_{zeta,epsilon}< infinity` does not depend on N. Indeed, beyond the displayed number of B observations, its index cannot reach `r_A` unless the optimal index is too small or its fixed-s count/mean good event fails. Each integer s is encountered immediately before a B selection at most once. Summing these error probabilities gives the finite constant.

Consequently

\[
\limsup_{N\to\infty}\frac{E C_B(N)}{\log N}
\le\frac1{\ell I(b,r_A)}.
\tag{GR31}
\]

### 5.4 Conversion to real time

Let `S_0=0`, `S_k=sum_{h< =k}L_h`, and let `K(T)` count cycles started strictly before T. Every completed cycle contains at least one arrival, so

\[
K(T)\le A_{\rm total}(T)+1
\tag{GR32}
\]

pathwise, where the exogenous total arrival count is rate-m Poisson. Set `N_T=ceil(2mT+2)`. Ordinary deterministic-time Poisson tails give

\[
E C_B(K(T))
\le E C_B(N_T)+C(1+T)e^{-cT}.
\tag{GR33}
\]

This bound has no cycle-length exponential-tail assumption. It uses only the external arrivals, so long service tails do not invalidate it.

The instantaneous assignment regret is Delta during a B cycle and zero during an A cycle. Extend the last started cycle to its eventual endpoint; the added regret is nonnegative. The event `{S_{k-1}< T}` and the kth matching decision are measurable before the next independent physical cycle. Tonelli and conditional expectation therefore give

\[
\begin{aligned}
G(T)&=E\int_0^T[v^*-\theta\cdot x(t)]\,dt\\
&\le E\sum_{k:S_{k-1}< T}\Delta1_{\{a_k=B\}}L_k
=\ell\Delta E C_B(K(T)).
\end{aligned}
\tag{GR34}
\]

One must condition on cycle **starts**, as in this display. Replacing them by cycles completed before T would introduce stopping bias.

### 5.5 Pending rewards and the matching lower bound

Every unlabelled server has the M/G/1 law with arrival rate one and service law S, started empty. The stationary mean queue length is the Pollaczek–Khinchine expression

\[
q=\rho+\frac{b_2}{2(1-\rho)}< \infty.
\tag{GR35}
\]

An empty-start FCFS queue is dominated by its stationary version driven by the same arrivals and service requirements. Hence `sup_t E sum_j Q_j(t)< =mq`. The completion accounting identity, with reward means in `[0,1]`, gives

\[
0\le R(T)-G(T)\le mq.
\tag{GR36}
\]

Combining (GR31), (GR33), (GR34) and (GR36) proves the upper half of (GR1). If the two matching sums are tied, assignment regret is identically zero and (GR36) bounds completion regret. Swapping A and B gives the other strict case. The one policy is therefore uniformly efficient over the full interior Bernoulli family.

For the lower half, allow any predictable feasible mixture `x(t)=(1-u(t))A+u(t)B`, and put `H(T)=integral_0^T u(t)dt`. The assignment loss at the true instance is `Delta E H(T)`. For any alternative q with `sum_i q_i>r_A`, only the rewards on B change, while every service and arrival conditional law remains identical. The observed-history divergence is

\[
\operatorname{KL}(P_{a,b}^{H_T},P_{a,q}^{H_T})
=\sum_i E_{a,b}D_{B,i}(T)d(b_i,q_i)
\le E_{a,b}H(T)\sum_i d(b_i,q_i).
\tag{GR37}
\]

The inequality uses conservation `D< =A` and the assignment compensator, not a bounded delay. Uniform efficiency at the true and alternative instances, applied to `{H(T)< T/2}`, gives the same leading `log T` change-of-measure lower bound as in the cyclic proof above. Taking the infimum over q and approaching the boundary `sum q_i=r_A` proves

\[
\liminf_{T\to\infty}\frac{R(T)}{\log T}
\ge\Delta/I(b,r_A).
\tag{GR38}
\]

The service distribution need not be exponential for this likelihood identity. It must be reward-parameter independent, with no reward information carried by unobserved service marks. The lower bound applies to the full physical feasible-rate class, not only cycle policies.

## 6. Full-time departure caps and literal type-backlog convergence

### 6.1 All real-time physical constraints

Either matching assigns every arrival exactly once and gives every server rate one. Thus, for every real `T>=0`,

\[
E D_j(T)\le E A_j(T)=T.
\tag{GR39}
\]

This is the physical cap in the original model, with no asymptotic relaxation. Every job is retained and is eventually served under FCFS; new arrivals join behind it and cannot displace it. The process starts empty and the policy uses only past completions. At isolated cycle boundaries use the pre-event predictable value for any arrival at that same instant; the selected next matching applies to future arrivals. With positive service and independent Poisson arrivals, simultaneous arrival/return events have probability zero.

### 6.2 Autonomous unlabelled queue law

At any cycle start, all queues are empty. Conditional on its history and matching, future input streams are independent rate-one Poisson processes after a permutation of the type labels, and all services have the common independent law S. Its unlabelled evolution is therefore that of the same product of independent M/G/1 queues. Concatenating at global-empty regeneration times preserves this autonomous unlabelled process law. In particular, each marginal at any deterministic time is an empty-start rate-one M/G/1 queue.

Again, this is an assertion about the physical transition law. It does not assert that a subsequent matching decision is independent of previously observed queue trajectories.

### 6.3 Exact exchangeability identity for the type counts

Within a cycle of matching u, there is a permutation `sigma_u` such that all jobs at server `sigma_u(i)` have type i. There are no leftover jobs from the previous cycle. Fix deterministic t and a cycle k that starts at `S_{k-1}`. Conditional on its start history and action, its fresh unlabelled path is exchangeable under server permutations. For every fixed elapsed time h, the event `{L_k>h}` that the cycle has not yet ended is permutation invariant. Hence

\[
E[Q_{\sigma_u(i)}^{(k)}(h)1_{\{L_k>h\}}
\mid\mathcal F_{S_{k-1}},a_k=u]
=\frac1m E\left[\sum_j Q_j^{(k)}(h)1_{\{L_k>h\}}
\mid\mathcal F_{S_{k-1}},a_k=u\right].
\tag{GR40}
\]

Apply this with the start-history-measurable elapsed time `h=t-S_{k-1}` on `{S_{k-1}< =t}`, and sum over k. Empty boundary states contribute zero. Tonelli is valid for the nonnegative counts. This proves the exact identity, for all t,

\[
E Q_i(t)=\frac1m E\sum_j Q_j(t).
\tag{GR41}
\]

The matching can depend arbitrarily on past completed rewards and counts. No assertion that the matching at deterministic physical time t converges in probability is required.

### 6.4 Convergence in mean needs uniform integrability, not a queue second moment

Couple each empty-start M/G/1 queue with an independent stationary initial state, using common future arrivals and service marks. The stationary queue's finite initial workload drains in finite time almost surely under the negative workload drift. Once it empties, the two FCFS systems coincide. This gives convergence in distribution to the stationary law.

FCFS also gives samplewise domination of the empty-start count by the stationary count: each common future job completes no later in the system with no initial jobs. The stationary queue count is integrable by (GR35). Thus the family of empty-start counts is uniformly integrable. Distributional convergence consequently gives

\[
E Q_j(t)\longrightarrow q.
\tag{GR42}
\]

No second moment of the stationary queue count is presumed. Under a merely finite second service moment that stronger queue moment may fail. Combining (GR41) and (GR42) proves the literal limit (GR2), including at reward ties.

# Worked examples and reproducibility

## A full polytope with overlapping routes and different server loads

Take one arrival type of rate one and three retained server caps \(c_j=3/4\).
The full feasible set in the general-service formulation is

\[
F=\{x\in[0,3/4]^3:x_1+x_2+x_3=1\}.
\]

Its six vertices are the permutations of \((3/4,1/4,0)\). Thus the actions share
edges, and changing the action changes the individual server loads. Let
\(\theta=(4/5,3/5,1/5)\). The unique optimal vertex is
\(x^*=(3/4,1/4,0)\), with value \(3/4\). Its optimal support is \(S=\{1,2\}\).
The objective used for the corner test is \(u=(4/5,3/5,1)\).

| Competing vertex \(v\) | \(u\cdot(v-x^*)\) |
|:--|--:|
| \((0,1/4,3/4)\) | \(3/20\) |
| \((0,3/4,1/4)\) | \(-1/20\) |
| \((1/4,0,3/4)\) | \(1/5\) |
| \((1/4,3/4,0)\) | \(-1/10\) |
| \((3/4,0,1/4)\) | \(1/10\) |

None vanishes, so this is a regular instance. A confusing parameter must preserve
the first two means. The first competitor to improve is
\(v^{\rm ex}=(3/4,0,1/4)\), when the third mean exceeds \(3/5\).
All other competitors that can improve require a larger third mean. Consequently
the information constraint is exactly

\[
d(1/5,3/5)\sum_{v\ne x^*}t_vv_3\ge1.
\]

The ratio \(\theta\cdot(x^*-v)/v_3\) is minimized by \(v^{\rm ex}\) and equals
\(2/5\). Vertices with \(v_3=0\) supply no required information. Hence

\[
C_F(\theta)=\frac{2/5}{d(1/5,3/5)}
\approx1.194759949955036.
\tag{EX1}
\]

The optimal exploration duration per \(\log T\) is
\(4/d(1/5,3/5)\). If the service means are
\((b_{11},b_{12},b_{13})=(1/2,3/4,1)\), all retained loads are below one and the
mean cycle length for \(v^{\rm ex}\) is \(32/15\). The corresponding cycle quota
is the duration quota divided by \(32/15\); the mean regret per such cycle is
\((32/15)(1/10)\). Multiplying them gives (EX1), with no residual cycle-length
factor.

## Service shape changes the queue correction, not this coefficient

Keep those service means, the same arrivals and the same feasible set. Compare
deterministic service, exponential service, and Pareto service of shape
\(\alpha=11/5\), scaling each server's Pareto distribution separately to have
its specified mean. For a Pareto variable with scale
\(s=b_1(\alpha-1)/\alpha\), direct integration gives
\(E B^r=\alpha s^r/(\alpha-r)\) for \(r< \alpha\). Thus these Pareto laws have
finite second moments, infinite third moments, and no positive exponential
moment. Their second-moment multiplier is
\((\alpha-1)^2/[\alpha(\alpha-2)]=36/11\).

| Service shape | \(E B_j^2/(E B_j)^2\) | \(C_F(\theta)\) | Limiting mean backlog of the single type |
|:--|--:|--:|--:|
| Deterministic | \(1\) | 1.194759949955036 | 0.696634615384615 |
| Exponential | \(2\) | 1.194759949955036 | 0.830769230769231 |
| Pareto, shape \(11/5\) | \(36/11\) | 1.194759949955036 | 1.001486013986014 |

The last column is calculated from the stationary formula at \(x^*\), which is
also the limiting mean backlog of the policy in Theorem G. The common coefficient
and different backlog limits illustrate the precise scope of service-shape
invariance. They do not imply equal transient regret or equal queue-length
distributions.

## Deterministic computational checks

The accompanying standard-library Python program
`code/check_information_examples.py` checks the six vertices and all corner signs
using exact rational arithmetic, reduces this example's information program,
and verifies the cycle-cost cancellation numerically. It also solves the cyclic
information projection by one-dimensional bisection and checks its KKT residuals.
For the symmetric two-matching example with \(a_i=9/10\), \(b_i=1/10\), and
\(m=2\), it returns

\[
C=1/\log9\approx0.455119613313419,
\]

while verifying that no legal single-edge alternative can reverse the optimum.
It checks a full-support bounded-regret instance as well. These checks verify
specific identities and examples; the asymptotic theorems rely on the complete
proofs above, not on simulations or fitted regret curves.

# Relation to earlier work and limitations

## Information allocation is an established principle

The joint program in Part II is a physical-routing realization of the
Graves--Lai information-allocation principle [GL97]. Structured stochastic
bandits already optimize exploration against alternative parameters:
OSSB [OSSB17], the saddle-point methods of Degenne, Shao, and Koolen [DSK20], and
DUSA [VPG24] provide different algorithms and guarantees. Their assumptions and
tuning statements differ. In particular, the fixed tuning parameters in OSSB and
the inspected DUSA theorem retain explicit asymptotic slack; [DSK20] gives an
exact asymptotic information coefficient under its stated assumptions.
We do not claim to introduce the information program or structured asymptotic
efficiency.

The mixed-action polytope model of Hadiji, Gerchinovitz, Loubes, and Stoltz
[HGLS24] is a particularly close abstract comparison. After normalization by the
total arrival rate, feasible routing vectors are mixed distributions over edges.
Their immediate-feedback model already includes a joint Graves--Lai lower
bound, logarithmic regret, and bounded regret when optimal mixtures reveal all
arms. It also shows why bounded reward means complicate bounded-versus-logarithmic
classification. Accordingly, the support-based information geometry and the
general self-revealing mechanism are not claimed as new. Parts II and V prove
their specified completion-feedback counterparts, with physical constraints and
the exact joint coefficient.

Cuvelier, Combes, and Gourdin [CCG21] study polynomial-time Graves--Lai
optimization for Gaussian combinatorial semi-bandits. Theorem G does not claim
that computational guarantee. A recent matching-bandit preprint [XMWX26] states
in its official abstract that positively weighted optimal exploration can be
attained without uniqueness of the allocation optimizer. Only that abstract was
available in the literature check. Thus the absence of an allocation-uniqueness
assumption is not presented here as a new general principle or as a claim about
all earlier algorithms.

The general-state controlled-chain setting of [GL97] is broader than ordinary
finite-arm bandits. Its complete proof was not available in the present source
check, so we do not assert that its recurrence assumptions categorically exclude
every queue considered here. The present argument proves the needed cycle
moments, statistical bounds, calendar-time conversion and marked-backlog limits
directly, rather than assuming that a generic adaptive-control theorem supplies
these physical conclusions.

## What physical completion feedback adds

The closest skill-routing source is van Kempen, Sanders, Sloothaak, and Wolf
[VKSW26]. In its exponential-service model, its displayed upper theorem is
\(O(\log^{2\beta}T)\) for fixed \(\beta>1\), and its episode transition can
redistribute waiting jobs. Its discussion already identifies edge-observation
sharing and direct LP optimization as promising. Part I supplies an explicit
\(O(\log T)\) retained-job policy; Part V supplies the complete joint coefficient
on the stated regular class and extends that physical information law to
server-dependent finite-second-moment service.

Delayed-feedback learning is also established. The QPM-D bound of Joulani,
György, and Szepesvári [JGS13] involves the expected maximum outstanding feedback
over a horizon. A bounded expected queue at each fixed time is insufficient to
make that maximum term negligible relative to \(\log T\). Theorems GS1--GS3
therefore do not assert a wrapper for an arbitrary immediate-feedback policy.
The regenerative construction proves the action sequence and its coefficient
under the feedback it actually receives.

Fu and Modiano [FM22] and Steiger, Li, and Lu [SLL24] already study learning with
utility observed after queueing delay. Their objectives, physical controls and
rates differ from the present fixed-slack benchmark. Chen, Liu, and Hong
[CLH24] study pricing and capacity learning in a \(GI/GI/1\) system. Theorem 3,
equation (23), of their inspected author manuscript gives a squared-logarithmic
bound in cumulative completed customers under light-tail and optimization
regularity assumptions. Comparing only powers of a logarithm across these
different decision problems would not rank their generality or significance.

## Regeneration and service moments

Regenerative bandit methods precede this work. Tekin and Liu [TL11] analyze a
regenerative-cycle algorithm; Tekin's dissertation [T13, Section 3.5.2] already
combines regenerative blocks with KL-UCB. Cayci, Eryilmaz, and Srikant [CES19]
study renewal learning with possibly heavy-tailed task durations and completion
rewards, with permitted interruption. Cohen, Subramanian, and Zhang [CSZ24]
require empty-queue transitions in a learning admission policy. Consequently,
neither waiting for an empty queue nor applying a KL index to cycles is a new
standalone idea here.

The specific cancellation in this paper uses both
\(E Z_e(v)=\ell_v v_e\) and mean cycle loss
\(\ell_v\theta\cdot(x^*-v)\), for each overlapping action with its own server
loads. The allocation and likelihood analysis preserves the complete joint
coefficient despite these random batches. The fresh-cycle moment proof and
physical-time window argument supply the additional requirements for finite
second service moments and literal expected-backlog convergence.

The Pollaczek--Khinchine formula, Poisson splitting, compensated-count identities,
FCFS monotonicity and regenerative occupation are classical queueing tools;
the background formula used here is stated, for example, in Whitt [W12]. The
single-server second-moment obstruction is a boundary of the stipulated
expected-backlog admissibility and completion objective. It is not a universal
necessary condition for delayed learning. For example, Lancewicki et al.
[LSKM21] allow external delay distributions with unbounded expectations. The
service-shape invariance assertion here keeps arrivals, the feasible set and
service means fixed and permits different shapes within the stated moment class.

## Scope that remains unresolved

The exact-coefficient policy is a theoretical construction. It may require
enumerating many vertices and solving a semi-infinite convex information program.
It also waits for a globally empty network, whose mean return time can grow very
rapidly with dimension and decreasing stability slack. The simple cyclic formula
\(1/[m(1-1/\mu)^m]\) makes this limitation explicit. The separate sparse
certificate policy retains its stated LP-call and finite-time guarantees; the
two policies should not be conflated.

The explicit corner-critical hyperplanes are excluded from exact attainment,
although the same policy remains uniformly efficient and physically admissible
there. A complete bounded-regret classification at zero-information boundary
instances is not proved. Neither are a zero-slack benchmark, unknown physical
means, type-dependent or reward-dependent service, heavy-tailed rewards,
or an unrestricted dynamic comparator covered. The source's weak-consistency
condition remains insufficient: the fully specified counterexample in Part I is
preserved, and the information-law statements use the stronger full-parameter
uniform-efficiency assumption.

The literature comparison is a targeted check of primary sources, not a global
priority certificate. The proof is self-contained in the stated mathematical
ingredients; unavailable source proofs are not used as missing lemmas. The
stochastic results are written theorems, and are not represented as fully
verified by a formal proof assistant.

# References

**[VKSW26]** Sanne van Kempen, Jaron Sanders, Fiona Sloothaak, and Maarten G. Wolf. *Learning Payoffs While Routing in Skill-Based Queues*. Stochastic Systems 16(2):140--164, 2026. DOI: [10.1287/stsy.2024.0095](https://pubsonline.informs.org/doi/full/10.1287/stsy.2024.0095). [Official supplementary material](https://pubsonline.informs.org/doi/suppl/10.1287/stsy.2024.0095/suppl_file/stsy.2024.0095.sm1.pdf). The publication supplies the equation numbering used here; the earlier author preprint is [arXiv:2412.10168](https://arxiv.org/abs/2412.10168).

**[JGS13]** Pooria Joulani, András György, and Csaba Szepesvári. *Online Learning under Delayed Feedback*. Proceedings of ICML, PMLR 28(3):1453--1461, 2013. [Original paper](https://proceedings.mlr.press/v28/joulani13.pdf).

**[WC17]** Qinshi Wang and Wei Chen. *Improving Regret Bounds for Combinatorial Semi-Bandits with Probabilistically Triggered Arms and Its Applications*. Advances in Neural Information Processing Systems, 2017. [Original paper](https://proceedings.neurips.cc/paper_files/paper/2017/file/a8e864d04c95572d1aece099af852d0a-Paper.pdf).

**[FM22]** Xinzhe Fu and Eytan Modiano. *Joint Learning and Control in Stochastic Queueing Networks with Unknown Utilities*. Proceedings of the ACM on Measurement and Analysis of Computing Systems 6(3), Article 58, 2022. DOI: [10.1145/3570619](https://doi.org/10.1145/3570619). [Author-hosted paper](https://www.mit.edu/~modiano/papers/CV_J_130.pdf).

**[SLL24]** Juaren Steiger, Bin Li, and Ning Lu. *Backlogged Bandits: Cost-Effective Learning for Utility Maximization in Queueing Networks*. IEEE INFOCOM, 2024. DOI: [10.1109/INFOCOM52122.2024.10621295](https://doi.org/10.1109/INFOCOM52122.2024.10621295). [Author-hosted paper](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/a/136919/files/2024/02/INFOCOM2024_QueueingBandit-268c16c4723624dc.pdf).

**[SAE13]** Antoine Salomon, Jean-Yves Audibert, and Issam El Alaoui. *Lower Bounds and Selectivity of Weak-Consistent Policies in Stochastic Multi-Armed Bandit Problem*. Journal of Machine Learning Research 14:187--207, 2013. [Original paper](https://jmlr.org/papers/volume14/salomon13a/salomon13a.pdf).

**[SZM26]** Ofir Schlisselberg, Mengxiao Zhang, and Yishay Mansour. *Near-Optimal Stochastic Linear Bandits with Delay*. arXiv:2606.16656, 2026. [Primary manuscript](https://arxiv.org/abs/2606.16656). Cited as a preprint; no conference-acceptance claim is made.

**[GI23]** Zhenzhong Gao and Masahiro Inuiguchi. *Robust optimality analysis for linear programming problems with uncertain objective function coefficients: an outer approximation approach*. Kybernetika 59(1):64--87, 2023. DOI: [10.14736/kyb-2023-1-0064](https://www.kybernetika.cz/content/2023/1/64). [Original paper](https://www.kybernetika.cz/content/2023/1/64/paper.pdf).

**[GL97]** Todd L. Graves and Tze Leung Lai. *Asymptotically Efficient Adaptive Choice of Control Laws in Controlled Markov Chains*. SIAM Journal on Control and Optimization 35(3):715--743, 1997. DOI: [10.1137/S0363012994275440](https://doi.org/10.1137/S0363012994275440). The literature comparison above is limited to verified official metadata and abstract.

**[OSSB17]** Richard Combes, Stefan Magureanu, and Alexandre Proutiere. *Minimal Exploration in Structured Stochastic Bandits*. Advances in Neural Information Processing Systems 30, 2017. [Official paper](https://proceedings.neurips.cc/paper_files/paper/2017/file/e19347e1c3ca0c0b97de5fb3b690855a-Paper.pdf).

**[DSK20]** Rémy Degenne, Han Shao, and Wouter Koolen. *Structure Adaptive Algorithms for Stochastic Bandits*. ICML, PMLR 119:2443--2452, 2020. [Official paper](https://proceedings.mlr.press/v119/degenne20b.html).

**[VPG24]** Bart Van Parys and Negin Golrezaei. *Optimal Learning for Structured Bandits*. Management Science 70(6):3951--3998, 2024. DOI: [10.1287/mnsc.2020.02108](https://doi.org/10.1287/mnsc.2020.02108). [Author-deposited manuscript](https://optimization-online.org/wp-content/uploads/2020/02/7618.pdf); its theorem and equation numbering is distinguished from the final journal pagination.

**[CCG21]** Thibaut Cuvelier, Richard Combes, and Eric Gourdin. *Asymptotically Optimal Strategies For Combinatorial Semi-Bandits in Polynomial Time*. Algorithmic Learning Theory, PMLR 132:505--528, 2021. [Official paper](https://proceedings.mlr.press/v132/cuvelier21a.html).

**[HGLS24]** Hédi Hadiji, Sébastien Gerchinovitz, Jean-Michel Loubes, and Gilles Stoltz. *Diversity-Preserving K-Armed Bandits, Revisited*. Transactions on Machine Learning Research, July 2024. [Official publication](https://openreview.net/forum?id=Viz7KBqO4A); [author manuscript, arXiv:2010.01874](https://arxiv.org/abs/2010.01874).

**[XMWX26]** Lishang Xu, Guodong Ma, Pengcheng Weng, and Zixuan Xia. *Exact Regret Frontiers and Externality Scheduling in Centralized Serial-Dictatorship Bandits*. arXiv:2609.19963, 2026. [Primary abstract](https://arxiv.org/abs/2609.19963). Only the official indexed abstract was available for the comparison; no published-venue or full-proof inspection is asserted.

**[TL11]** Cem Tekin and Mingyan Liu. *Online Learning in Opportunistic Spectrum Access: A Restless Bandit Approach*. IEEE INFOCOM, 2011. [Author-hosted paper](https://web.eecs.umich.edu/~mingyan/pub/Infocom11.pdf).

**[T13]** Cem Tekin. *Online Learning in Bandit Problems*. Doctoral dissertation, University of Michigan, 2013. [University repository](https://deepblue.lib.umich.edu/bitstream/handle/2027.42/97798/cmtkn_1.pdf;sequence=1). The relevant regenerative KL-UCB discussion is Section 3.5.2, Lemma III.4 and Theorem III.5; these passages were checked through the official repository's indexed text when direct PDF retrieval failed.

**[CES19]** Semih Cayci, Atilla Eryilmaz, and R. Srikant. *Learning to Control Renewal Processes with Bandit Feedback*. Proceedings of the ACM on Measurement and Analysis of Computing Systems 3(2), Article 43, 2019. DOI: [10.1145/3326158](https://doi.org/10.1145/3326158). [Author-hosted published paper](https://www.atillaeryilmaz.com/RenewalBanditsSigmetrics2020.pdf).

**[CSZ24]** Asaf Cohen, Vijay Subramanian, and Yili Zhang. *Learning-Based Optimal Admission Control in a Single-Server Queuing System*. Stochastic Systems, published online 5 January 2024. DOI: [10.1287/stsy.2022.0042](https://doi.org/10.1287/stsy.2022.0042).

**[CLH24]** Xinyun Chen, Yunan Liu, and Guiyu Hong. *An Online Learning Approach to Dynamic Pricing and Capacity Sizing in Service Systems*. Operations Research 72(6):2677--2697, 2024. DOI: [10.1287/opre.2020.0612](https://doi.org/10.1287/opre.2020.0612). [Author terminal manuscript](https://yunanliu.wordpress.ncsu.edu/files/2023/05/Main_paper_final.pdf).

**[LSKM21]** Tal Lancewicki, Shahar Segal, Tomer Koren, and Yishay Mansour. *Stochastic Multi-Armed Bandits with Unrestricted Delay Distributions*. ICML, PMLR 139:5969--5978, 2021. [Official paper](https://proceedings.mlr.press/v139/lancewicki21a.html).

**[W12]** Ward Whitt. *The M/G/1 Queue*. Columbia University IEOR 6711 lecture notes, 1 November 2012. [Official academic notes](https://www.columbia.edu/~ww2040/6711F12/lect1101.pdf). Cited for classical queueing background, not as an original research contribution.
