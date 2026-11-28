# Sharp tree bounds and regular-graph separation for adversarial exploration

**Research manuscript, 27 November 2026.** This is an analytic research manuscript, not an externally peer-reviewed publication. Finite exact checks accompany the proofs; no proof-assistant verification is claimed.

## Abstract

We compare the perturbations that a random walk can tolerate before its worst hitting time or cover time increases by a fixed factor. The adversary may observe the complete history. For the entrywise relative-error model, we prove that the optimal adversarial hitting time on every finite tree is log-convex in the perturbation parameter. Consequently, on an $N$-vertex tree and for every budget $C>1$, the ratio of cover tolerance to hitting tolerance is at most $1+\log\mathsf H_{N-1}/\log C$. A complete binary tree with one long pendant path attains order \(\log\log N\) for every sufficiently large fixed budget. This determines the sharp order on trees; the same order is sharp for the stronger edge-supported mixture model on bounded-degree trees. We also construct simple $q$-regular separating families for every fixed odd $q\ge3$. Their exact projected odds retain the original perturbation parameter and distinguish the two adversarial models: the ratio of their cover tolerances tends to $2/q$. Finally, a boundary-load identity gives sharp leading tolerance constants for a decorated-expander family for every fixed $C>1$, removing the large-budget restriction for that family. The proofs combine exact tree Bellman recursions, conditional excursion estimates, stopped occupation bounds, and a stationary perturbation calculation used only for an attaining single-target policy.

## 1. The question and the scope of the results

Reaching one difficult target and visiting every vertex impose different workloads on a random walk. Following Zuckerman [R1], we ask how much an adversary can change each transition before the corresponding worst expected time exceeds its ordinary value by a prescribed factor. The adversary can depend on the entire history, and the factor is fixed while graph size grows.

The principal result concerns a whole graph class. On every finite tree, the standard adversary's optimal hitting response is log-convex in the original perturbation parameter. This shape constraint converts the ordinary Matthews bound into a universal upper bound on the ratio of the two tolerances. A degree-three tree family matches its order. Thus the tree question has an extremal answer, rather than only an example of separation. The lower construction is stated for sufficiently large fixed budgets; the universal upper bound holds for every $C>1$.

The regular-graph result addresses a different structural restriction. A fixed completion of a subdivided cubic expander with short and long teeth gives a simple graph in which every vertex has the same prescribed odd degree. The proof counts every inserted vertex in coverage. Its local calculation also distinguishes standard and strong adversaries without an unspecified rescaling of the perturbation parameter. This is a theorem for the explicitly described family; it is not a robustness-preserving transformation for arbitrary input graphs.

The last refinement concerns the nonregular decorated-expander family. Its exact boundary load is asymptotic to twice the number of base edges. This yields the hitting tolerance constant for every fixed multiplicative budget and the leading cover-tolerance constant. The statement does not assert a limiting cover-time distribution or the full finite-size transition profile.

| Result | Graphs | Budgets | Conclusion |
| --- | --- | --- | --- |
| Theorem T1 | Every finite tree; no degree restriction for standard control | Every $C>1$ | Explicit universal tolerance-ratio upper bound of order \(\log\log N\) |
| Theorem T2 and Corollary T3 | A complete binary tree with one pendant path; maximum degree three | Every sufficiently large fixed $C$ for the tolerance conclusion | Matching order \(\log\log N\) for both models |
| Theorems R1–R2 | Explicit simple $q$-regular families, fixed odd $q\ge3$ | Every sufficiently large fixed $C$ | Separation and the model-dependent cover-tolerance ratio $2/q$ |
| Theorem K | Decorated fixed-degree absolute expanders | Every fixed $C>1$ | Exact leading hitting and cover tolerance constants |
| Appendix O | The same nonregular decorated cores over a wider parameter range | Time estimates, and sufficiently large budgets | Complete underlying uniform comparison theorem |

Throughout, “sharp order on trees” means a universal upper bound together with a matching infinite family of sizes. No lower bound at every exact integer size is asserted. The sharp universal separation for graphs with cycles, the degree-free sharp strong-adversary tree bound, and the corresponding extremal question for regular graphs remain open here.

### 1.1 Relation to previous work

Zuckerman [R1] formulated the models and the hitting/cover robustness comparison. His tree analysis gives a safe perturbation scale in terms of diameter, while his cover comparison bounds the two time functions at the same perturbation parameter. The log-convexity and parameter-inversion argument in Part T address the ratio of tolerances at their respective threshold parameters.

The closest prior separation candidate [R2] uses a complete core, private leaves, and a long path. It already contains the mechanism of concealing a hard endpoint below a larger cover workload, as well as fine profiles and all-fixed-budget results for its high-degree family. We do not claim those mechanisms or that profile form as new. Its stated bounded-degree, regular-graph and maximal-separation questions motivate the restrictions considered here. A second candidate [R4] already gives cubic graphs with hitting and cover fragility, and explicitly leaves their relative tolerances unresolved. The regular contribution here is their diverging tolerance ratio and its quantitative model dependence. Both [R2] and [R4] are unrefereed candidates; none of their theorems is used as a proof input.

Olesker-Taylor, Sauerwald and Sylvester [R3] study friendly time-dependent control and robustness properties of weighted expanders. Their controller minimizes cover time, whereas our value maximizes it over all allowed policies. Their results provide a related structural perspective but do not supply our adversarial cover upper bounds. Work on mixing sensitivity and decorated expanders [R7,R8], as well as earlier friendly control [R9], supplies further methodological context. The precise component tools used here—Bellman verification, gambler's ruin, Matthews bounds, Kac's identity, and expander existence—are classical and are credited as such.

The contribution is the proved combination of a universal shape theorem and matching tree construction, together with the stated regular and sharp-budget extensions. Directed examination of the closest sources does not establish global priority. The exact source inventory distinguishes fully inspected texts from abstract-only context.

## 2. Models, notation, and proof organization

Let $G$ be a finite connected simple graph, $P$ its simple random-walk kernel, and $0\le\varepsilon<1$. At every step, a causal randomized policy chooses a probability row $q_t$ on the neighbors of its current vertex, conditional on the complete past. The **standard** model requires

\[
(1-\varepsilon)P(x,y)\le q_t(y)\le(1+\varepsilon)P(x,y).
\]

The **strong** model requires

\[
q_t=(1-\varepsilon)P(x,\cdot)+\varepsilon b_t,
\]

where $b_t$ is any probability row supported on actual neighbors. It does not permit teleportation. Standard rows are strong rows; on a degree-two vertex the two admissible sets coincide exactly. A degree-one step is forced.

For $A\in\{\mathrm{std},\mathrm{str}\}$, put

\[
H_A(\varepsilon)=\max_{x,z}\sup_\pi\mathbb E_x^\pi\tau_z,
\qquad V_A(\varepsilon)=\max_x\sup_\pi\mathbb E_x^\pi\tau_{\rm cov}.
\]

Hitting permits time zero and coverage includes the starting vertex. Write $H_0,V_0$ for the ordinary values. For $R\in\{\mathrm{hit},\mathrm{cov}\}$,

\[
\rho_R^A(G;C)=\sup\{\varepsilon\in[0,1):t_R^{+,A}(\varepsilon)\le C t_R\},\qquad C>1.
\]

All expectations are finite on a fixed finite graph at a fixed \(\varepsilon<1\): every required edge retains a positive lower transition probability, and a fixed finite walk visiting all vertices gives a conditional geometric-tail bound. Both admissible row sets increase with \(\varepsilon\), so both time responses are nondecreasing. The notation $\asymp$ denotes two-sided bounds by positive constants with only the indicated dependencies. All logarithms are natural, and \(\mathsf H_j=\sum_{i=1}^j i^{-1}\).

We use $e$ and \(\varepsilon\) interchangeably as perturbation parameters. Put $S_j(r)=\sum_{i=0}^{j-1}r^i$, with $S_0=0$, and $T_j(r)=\sum_{i=0}^{j-2}(j-1-i)r^i$, with $T_1=0$. The regular degree $q$ in Part R is distinct from a transition-probability row, and the binary-core size $n$ in Part T is distinct from the expander-core size $n$ in Parts R, K and O.

Parts T, R and K give the new class-wide bound, regular construction, and sharp-budget analysis. Appendix O gives a self-contained proof of the decorated-core estimates and common conditional trace estimates used by the later refinements. Its statements remain valid with their original parameter ranges. The Bellman certificate in Lemma O2.1 proves upper bounds against every full-history policy; stationary policies are used only to attain single-target values or to prove lower bounds. Section and equation labels carry their part letters to keep these dependencies explicit.

## Part T. Sharp tree bounds and a matching degree-three family

### T1. Scope and precise statements

Use the standard and edge-supported strong adversaries of Section 2, with
arbitrary causal dependence on the complete history. For a finite connected
graph write

\[
H_A(e)=t_{\rm hit}^{+,A}(e),\qquad V_A(e)=t_{\rm cov}^{+,A}(e),
\qquad H_0=H_A(0),\quad V_0=V_A(0).
\]

The hitting convention is time zero if the start is the target. For a fixed
budget \(C>1\), use the tolerance definition in Section 2.
Let \(\mathsf H_j=\sum_{i=1}^j1/i\).

**Theorem T1 (all-tree upper bound).** If \(T\) is any finite tree with
\(N\ge3\) vertices, then \(e\mapsto H_{\rm std}(e)\) is log-convex on
\([0,1)\). Consequently, for every \(C>1\),

\[
\frac{\rho_{\rm cov}^{\rm std}(T;C)}
     {\rho_{\rm hit}^{\rm std}(T;C)}
\le 1+\frac{\log\mathsf H_{N-1}}{\log C}.                 \tag{TA.1}
\]

If the maximum degree is \(\Delta\ge2\), then

\[
\frac{\rho_{\rm cov}^{\rm str}(T;C)}
     {\rho_{\rm hit}^{\rm str}(T;C)}
\le (\Delta-1)
\left(1+\frac{\log\mathsf H_{N-1}}{\log C}\right).       \tag{TA.2}
\]

Thus the upper bound is \(O_C(\log\log N)\) for the standard model on
**all trees, without a degree assumption**, and \(O_{\Delta,C}(\log\log N)\)
for the strong model on bounded-degree trees.

An additional bound, useful when the degree is unbounded, is

\[
\frac{\rho_{\rm cov}^{\rm str}(T;C)}
     {\rho_{\rm hit}^{\rm str}(T;C)}
\le \frac{C\mathsf H_{N-1}-1}{C-1}.                      \tag{TA.3}
\]

This last \(O_C(\log N)\) bound is not claimed sharp.

**Theorem T2 (degree-three parameter family).** Let \(B_h\) be the complete
rooted binary tree of height \(h\), with
\(n=2^{h+1}-1\) vertices. Attach one additional pendant path of \(L\) edges
to its root \(o\). Denote the resulting tree by \(T_{h,L}\). It has
\(N=n+L\) vertices and maximum degree three. Put

\[
r(e)=\frac{1+e}{1-e},\qquad S_L(r)=\sum_{j=0}^{L-1}r^j.
\]

There are absolute constants \(c,a,A>0\) and \(h_0\) such that, whenever
\(h\ge h_0\), \(h\le L\le n\), and \(eh\le c\), both adversary classes
satisfy

\[
a nS_L(r(e))\le H_A(e)\le A nS_L(r(e)),                 \tag{TB.1}
\]

\[
a\{nh^2+nS_L(r(e))\}\le V_A(e)
\le A\{nh^2+nS_L(r(e))\}.                              \tag{TB.2}
\]

The constants are uniform over the full-history policies and all starts.
The path parameter in \(r(e)\) is the original \(e\), not a degree-scaled
parameter.

**Corollary T3 (optimal order within bounded-degree trees).** Set
\(L_h=\lceil h^{3/2}\rceil\). There is an absolute \(C_0>1\) such that,
for every fixed \(C\ge C_0\), both adversary classes satisfy

\[
\rho_{\rm hit}^A(T_{h,L_h};C)\asymp_C L_h^{-1},\qquad
\rho_{\rm cov}^A(T_{h,L_h};C)\asymp_C
\frac{\log h}{L_h}.                                   \tag{TC.1}
\]

Their ratio is \(\Theta_C(\log\log N_h)\). Together with Theorem T1, this
determines the largest possible order of the separation on bounded-degree
trees under the sufficiently-large-fixed-budget convention. It also gives
a matching family for the degree-free standard-adversary upper bound on
all trees. For this matching tree family we do **not** yet claim the lower
bound for every budget \(1< C< C_0\).

This is a substantive enlargement of the original expander-core example:
it gives a universal upper bound on an entire graph class, a matching
degree-three family, and a tree-specific exact Bellman response mechanism.
It does not claim a universal upper bound for graphs with cycles.

### T2. An exact rooted-tree Bellman recursion

Fix a target \(z\) in a finite tree and orient every edge toward \(z\).
For \(v\ne z\), let \(p(v)\) be its parent and \(C(v)\) its children.
Let \(d_v=|C(v)|+1\).

All expected hitting times are finite at each fixed \(e<1\), uniformly over
causal policies: a prescribed path to the target has positive probability
bounded below over all histories, and block repetition gives a geometric
tail. We will construct the value directly, so no stationary optimality
theorem is required as a black box.

Assign a positive edge increment \(D_v\) recursively, starting at leaves.
If \(v\) has no children, its only step is forced, so set \(D_v=1\).
For a nonleaf define

\[
D_v=\max_{q\in\mathcal Q_e(v)}
\frac{1+\sum_{u\in C(v)}q(u)D_u}{q(p(v))}.             \tag{T2.1}
\]

The maximum exists, since the row set is compact and
\(q(p(v))\ge(1-e)/d_v>0\). Define

\[
h_z(z)=0,\qquad h_z(x)=\sum_{v\in[x,z),\ v\ne z}D_v.  \tag{T2.2}
\]

Thus \(h_z(v)-h_z(p(v))=D_v>0\), and a child has value
\(h_z(v)+D_u\). Equation (T2.1) is exactly

\[
h_z(v)=1+\max_{q\in\mathcal Q_e(v)}\sum_wq(w)h_z(w).
                                                               \tag{T2.3}
\]

The Bellman supermartingale argument gives
\(\mathbb E_x^\pi\tau_z\le h_z(x)\) for every causal policy. Choosing at
each vertex a row attaining (T2.1) gives a stationary policy attaining
equality. Consequently (T2.2) is the exact full-history hitting value.
In particular, a target-rooted tree lets us eliminate the children before
the parent without any circular assumption about the value ordering.

#### T2.1. Standard rows

At a nonleaf, the maximizing row in (T2.1) may be taken to put its minimum
allowed mass \((1-e)/d_v\) on the parent. Indeed, if this mass is larger,
there is available capacity at some child. Moving a positive amount from
the parent to that child increases the numerator and decreases the
denominator. After the parent mass is minimized, the numerator is a
linear maximization over the child row polytope.

An extreme standard row places \((1+e)/d_v\) on the
\(\lfloor d_v/2\rfloor\) highest child increments, places
\((1-e)/d_v\) on the \(\lfloor d_v/2\rfloor-1\) lowest child increments,
and, when \(d_v\) is odd, places \(1/d_v\) on the remaining middle child.
At ties any maximizing assignment is allowed. Thus

\[
D_v=\frac{d_v}{1-e}+
\max_{\sigma}\sum_{u\in C(v)}c_{\sigma,u}(e)D_u,       \tag{T2.4}
\]

where each coefficient is one of

\[
1,\qquad r(e)=\frac{1+e}{1-e},\qquad\frac1{1-e}.       \tag{T2.5}
\]

The maximum runs over a finite, parameter-independent set of assignments
with the multiplicities just specified. This representation includes all
possible ranking changes as \(e\) varies.

#### T2.2. Strong rows

Let \(t=e/(1-e)\). At a nonleaf a strong row puts its entire discretionary
mass on a child of largest increment, while the parent retains its
baseline mass \((1-e)/d_v\). Formula (T2.1) becomes

\[
D_v=d_v(1+t)+\sum_{u\in C(v)}D_u
       +d_vt\max_{u\in C(v)}D_u.                     \tag{T2.6}
\]

For a leaf, \(D_v=1\); one must not substitute an empty maximum into (T2.6).
There is no claim here that the strong response is log-convex in \(e\).

### T3. Proof of the universal upper bounds

#### T3.1. Log-convexity in the standard model

Every function in (T2.5) is positive and log-convex on \([0,1)\). For the
only nontrivial one,

\[
\frac{d^2}{de^2}\log r(e)
=\frac{4e}{(1-e^2)^2}\ge0.
\]

The function \(d_v/(1-e)\) is also log-convex. Products, finite sums and
finite maxima of positive log-convex functions are log-convex. The sum
closure follows directly from Hölder's inequality, and the maximum
closure follows by taking the maximum of convex logarithms.

Starting at \(D_v=1\) at leaves, induction in (T2.4) proves that every
\(D_v\) is log-convex. Equation (T2.2), followed by maxima over starts and
targets, therefore proves that \(H_{\rm std}(e)\) is log-convex. Its
continuity is also immediate from the same finite recursion.

For \(N\ge3\), \(H_{\rm std}(e)\) is nondecreasing and tends to infinity
as \(e\uparrow1\). Monotonicity follows from the row-set inclusion or
directly from the nondecreasing coefficients in the recursion. Every
tree with at least three vertices contains a two-edge path. Choose a
target for which the middle vertex is a nonleaf away from the target;
its increment contains \(d_v/(1-e)\), which proves divergence. Strict
monotonicity is not needed.

Thus, for \(a=\rho_{\rm hit}^{\rm std}(C)\),
\(0< a<1\) and \(H_{\rm std}(a)=CH_0\). Set
\(f(e)=\log(H_{\rm std}(e)/H_0)\). Convexity and \(f(0)=0\) imply

\[
f(e)\ge\frac ea\log C\qquad(e\ge a).                 \tag{T3.1}
\]

#### T3.2. The cover comparison

For every graph and every \(e\),

\[
V_A(e)\ge H_A(e).                                    \tag{T3.2}
\]

For ordinary random walk the classical Matthews upper bound gives

\[
V_0\le H_0\mathsf H_{N-1}.                           \tag{T3.3}
\]

For completeness, the version needed later also holds for any fixed
causal policy whenever all conditional expected target hitting times are
bounded above by a common \(M\). Fix the starting state, choose a uniform
random ordering of the other target states independently of the walk and
the policy, and let \(\theta_j\) be the first time that the first \(j\)
ordered targets have all been seen. Conditional on the past at
\(\theta_{j-1}\), the extra hitting time is at most \(M\) if the new target
is unvisited, and is zero otherwise. For a fixed full sample path,
symmetry of the independent ordering makes the new target the last
first-visited among those \(j\) targets with probability \(1/j\).
Therefore \(\mathbb E(\theta_j-\theta_{j-1})\le M/j\).
Summing proves the upper bound. The policy never sees the auxiliary
ordering, and the conditional hitting bound is uniform over the complete
history, so this argument does not assume Markovian control.

For a target subset of size s, the same argument gives \(M\mathsf H_s\)
when the starting state is outside the subset, and \(M\mathsf H_{s-1}\)
when it is a specified member. In Section K5 we use the former bound
for the n short tips; both harmonic numbers have leading term \(\log n\).

If \(e\) is feasible for the cover budget, (T3.2)-(T3.3) give

\[
H_{\rm std}(e)\le C H_0\mathsf H_{N-1}.                \tag{T3.4}
\]

For \(e\ge a\), combine this with (T3.1); for \(e< a\) the desired bound
already holds since its right side is at least one. Taking the supremum
over feasible \(e\) proves (TA.1). No assumption that the cover supremum is
attained is needed.

For different budgets \(C_h,C_c>1\), the same argument gives the safe form

\[
\frac{\rho_{\rm cov}^{\rm std}(C_c)}
     {\rho_{\rm hit}^{\rm std}(C_h)}
\le\max\left\{1,
\frac{\log(C_c\mathsf H_{N-1})}{\log C_h}\right\}.      \tag{T3.5}
\]

#### T3.3. Bounded-degree strong adversaries

On a degree-\(d\) vertex a strong \(e\)-row has entries between
\((1-e)/d\) and \((1+(d-1)e)/d\). Consequently,

\[
\mathcal Q_e^{\rm std}\subseteq\mathcal Q_e^{\rm str}
\subseteq\mathcal Q_{(\Delta-1)e}^{\rm std}             \tag{T3.6}
\]

whenever the parameter on the far right is less than one. The inclusions
apply pointwise after every full history. They imply

\[
\rho_{\rm hit}^{\rm str}(C)
\ge\frac{\rho_{\rm hit}^{\rm std}(C)}{\Delta-1},\qquad
\rho_{\rm cov}^{\rm str}(C)\le\rho_{\rm cov}^{\rm std}(C).
\]

Combining these with (TA.1) proves (TA.2). The two-vertex tree, on which every
step is forced and both tolerances have supremum one, is excluded from
the log-convex inverse argument and can be handled separately.

#### T3.4. Arbitrary-degree strong adversaries

For each fixed choice of a preferred child at every nonleaf, (T2.6)
produces a polynomial in \(t\) with nonnegative coefficients. Recursive
maximization is equivalent to the maximum over the finite set of such
choices. Each start value, and then \(\widetilde H(t)=H_{\rm str}(t/(1+t))\),
is a finite maximum of nonnegative-coefficient polynomials. It is
therefore convex and nondecreasing on \([0,\infty)\).

Let \(a=\rho_{\rm hit}^{\rm str}(C)\) and \(u=a/(1-a)\). The response is
continuous, nondecreasing and divergent by (T2.6), so
\(\widetilde H(u)=CH_0\). For \(t\ge u\), convexity gives

\[
\widetilde H(t)\ge H_0+\frac tu(C-1)H_0.
\]

If the corresponding \(e=t/(1+t)\) is feasible for coverage, (T3.2)-(T3.3)
show that
\(t/u\le(C\mathsf H_{N-1}-1)/(C-1)\). Also, when \(t\ge u\),

\[
\frac ea=\frac tu\frac{1+u}{1+t}\le\frac tu.
\]

When \(e< a\), the claimed bound is again automatic. This proves (TA.3).

### T4. Auxiliary estimates for the binary-tree construction

We prove every estimate used in Theorem T2 for the strong model; lower
bounds are supplied by standard policies and therefore apply to both.
Throughout, \(eh\le c\) for a sufficiently small absolute constant and
\(h\ge h_0\), so in particular \(e\le1/4\).

#### T4.1. Tree hitting comparison under uniformly small relative row errors

Consider a finite tree rooted at a target \(z\). Suppose that all
nonforced transition probabilities belong to
\([(1-\eta)/d_v,(1+\eta)/d_v]\), where \(0\le\eta\le1/2\).
The Bellman increment recursion satisfies

\[
D_v\le\frac{d_v}{1-\eta}
   +\frac{1+\eta}{1-\eta}\sum_{u\in C(v)}D_u.          \tag{T4.1}
\]

The corresponding unbiased increments are
\(D_v^0=d_v+\sum_uD_u^0\), with leaves equal to one. Expanding the
recursion down the descendants shows that, if the target-rooted depth is
at most \(D\), then

\[
D_v\le\frac1{1-\eta}
\left(\frac{1+\eta}{1-\eta}\right)^D D_v^0.            \tag{T4.2}
\]

The same factor compares any start value. This is a Bellman upper
certificate and hence covers full-history policies. On a degree-three
tree, strong \(e\)-rows fit the comparison with \(\eta=2e\).

For a binary-tree child \(u\) of the root,
\(\mathbb E_u^0\tau_o=n-2\). Indeed, the component below \(u\) has
\((n-1)/2\) vertices, and the ordinary expected crossing time toward its
parent is twice this number minus one. More generally, from any binary
tree vertex the mean return to the root is at most \(2n\), by summing the
geometrically increasing descendant component sizes on the path to the
root. Applying (T4.2) with depth \(h\) gives

\[
\sup_\pi\mathbb E_x^\pi\tau_o\le Cn
\quad(x\in B_h).                                    \tag{T4.3}
\]

Until the root is hit, the attached long path cannot be entered, so (T4.3)
also holds for these starts in \(T_{h,L}\).

#### T4.2. Seeing a specified binary leaf during a core excursion

A core excursion starts at \(o\), takes one of its two binary-tree edges,
and ends at the next return to \(o\). Long-path excursions returning to
\(o\) are ignored for this definition.

Fix a binary leaf \(z\), and let \(o=v_0,v_1,\ldots,v_h=z\) be its unique
root path. At an interior path vertex, delete all excursions into side
branches returning to that same vertex. On an individual exit attempt,
each of the two path-edge probabilities is between
\((1-e)/3\) and \((1+2e)/3\). Therefore, conditionally on exiting along a
path edge, the probability of the forward edge is at least

\[
\alpha_e=\frac{1-e}{2+e},\qquad
\frac{1-\alpha_e}{\alpha_e}=
R_e=\frac{1+2e}{1-e}.                                \tag{T4.4}
\]

The eventual path-exit row is a mixture of these conditional attempt
rows over the complete histories of earlier side excursions. The same
bound survives the mixture. All excursions return almost surely, by
the fixed finite-graph lower transition bound. This justifies the trace
even under causal switching policies.

The usual increasing harmonic barrier for an inward-biased path then
gives

\[
\mathbb P_{v_1}^{\pi}(\tau_z<\tau_o)
\ge\frac1{S_h(R_e)}\ge\frac{c_1}{h}.                 \tag{T4.5}
\]

The last inequality uses \(\log R_e\le C e\) and \(eh\le c\).
Conditional on the first root exit being a core exit, the correct child
has probability bounded below by an absolute constant by the same row
ratio calculation. Hence every core excursion, conditional on its entire
starting history, sees \(z\) with probability at least \(c_2/h\).

By (T4.3), the conditional expected length of a core excursion is at most
\(Cn\), including its initial edge.

#### T4.3. Number of root excursions needed to cover the binary core

Let \(J\) be the number of completed core excursions by which all
\(2^h\) binary leaves have been seen. For each fixed leaf, conditional
failure probabilities multiply to give

\[
\mathbb P(z\hbox{ unseen after }j\hbox{ core excursions})
\le (1-c_2/h)^j.
\]

Taking a union bound and summing the resulting tail yields

\[
\mathbb EJ\le\sum_{j\ge0}
\min\{1,2^h\exp(-c_2j/h)\}\le C h^2.                \tag{T4.6}
\]

The event that another excursion is needed is known at the beginning of
that excursion. Thus all later duration bounds can be summed with this
stopping indicator; no future success event is inserted into a
pre-excursion conditional expectation. Seeing every binary leaf covers
every vertex of \(B_h\).

For a single specified leaf, the same argument without a union bound
gives an expected number of core excursions at most \(Ch\).

#### T4.4. Charging the long path and controlling its endpoint

From its first vertex, the largest expected return duration to its root
on a length-\(L\) path is at most \(5S_L(r(e))\), by the original
one-dimensional Bellman recurrence. From an arbitrary long-path vertex
it is at most \(5L S_L(r(e))\).

At the root the total baseline mass of the two core edges is at least
\(2(1-e)/3\). Before the next core excursion, the conditional expected
number of intervening long-path excursions is consequently bounded by
an absolute constant. A full cycle consisting of these intervening
excursions and one completed core excursion has conditional mean at most

\[
C\{n+S_L(r(e))\}.                                   \tag{T4.7}
\]

To hit the long endpoint, let \(g\) be the maximal hitting potential to
\(o\) on \(B_h\), with \(g(o)=0\). Equation (T4.3) gives
\(\max g\le Cn\). At the root of the full graph the long-edge probability
is at least \(u=(1-e)/3\). Choose

\[
\delta_1=(1+\max g)/u,\qquad
\delta_{j+1}=r(e)\delta_j+2/(1-e).
\]

Putting the value \(\sum_{j=1}^L\delta_j+g(x)\) on the base and decreasing
by \(\delta_j\) on the long path gives the same Bellman upper certificate
as the decorated-expander comparison. Since \(L\le n\),

\[
\sup_{x,\pi}\mathbb E_x^\pi\tau_{x_L}
\le C\{n+L\}S_L(r(e))\le CnS_L(r(e)).               \tag{T4.8}
\]

The certificate retains the original path parameter \(e\).

### T5. Proof of Theorem T2

#### T5.1. Upper bounds

Start on the core. To hit a specified binary leaf, use the single-leaf
version of (T4.6) and the cycle bound (T4.7). The mean is at most
\(C h\{n+S_L\}\). To hit an arbitrary core vertex, it suffices to hit a
descendant binary leaf. Since \(S_L\ge L\ge h\) and \(h\le n\), this bound
is at most \(CnS_L\).

An initial core state can first return to the root at cost \(Cn\), and an
initial long-path state can return at cost \(5L S_L\le5nS_L\). To hit an
arbitrary long-path target, it suffices after this return to hit its
endpoint, which is bounded by (T4.8). This proves the upper half of (TB.1).

For coverage, first return to the root, then complete the root-excursion
collection of all binary leaves, then hit the long endpoint. Equations
(T4.6)-(T4.8) give

\[
V_A(e)\le C\{nh^2+h^2S_L+nS_L+LS_L\}.
\]

For \(h\ge h_0\), \(h^2\le n\), and by hypothesis \(L\le n\).
Absorbing these terms proves the upper half of (TB.2). This accounting
includes revisits to a long path whose endpoint was already seen, so
adaptive changes of the delaying objective do not escape the bound.

#### T5.2. The long-endpoint lower bound

Keep every transition on the binary tree and at the root unbiased, and
use inward probability \((1+e)/2\) at interior long-path vertices. This
is a standard policy and hence is also strong-admissible. The exact
endpoint formula from the decorated-expander comparison, with base edge count
\(m_0=n-1\), gives

\[
\mathbb E_o\tau_{x_L}
=(2n-1)S_L(r(e))+\frac2{1-e}T_L(r(e))
\ge nS_L(r(e)),                                    \tag{T5.1}
\]

where \(T_L=\sum_{j=0}^{L-2}(L-1-j)r^j\ge0\).
This proves the lower hitting bound and one lower cover bound.

#### T5.3. The ordinary binary-core cover workload

Let \(\ell=\lceil h/2\rceil\), and choose one binary leaf below every
vertex at level \(\ell\). The selected set has \(s=2^\ell\) leaves.
Two selected leaves have their lowest common ancestor above level
\(\ell\), so their distance is at least \(h\).

For any two binary leaves \(u,v\), there is an automorphism of the full
decorated tree that exchanges \(u,v\) while fixing \(o\) and the attached
long path. Their ordinary hitting times are therefore equal. The tree
commute identity, with \(m=n-1+L\) edges, yields

\[
\mathbb E_u^0\tau_v= m\,\operatorname{dist}(u,v).      \tag{T5.2}
\]

One can verify the commute identity here without invoking an electrical
network theorem: along an oriented tree edge toward a target, the
ordinary crossing mean is twice the number of vertices on the starting
side minus one; adding the opposite orientation gives \(2m\). Summing
over the unique \(u,v\) path gives commute time
\(2m\operatorname{dist}(u,v)\), and symmetry gives (T5.2).

The classical subset Matthews lower argument, already proved in the
decorated-expander comparison, now gives

\[
V_0\ge m h\,\mathsf H_{2^\ell-1}\ge c_3 n h^2.       \tag{T5.3}
\]

The unbiased policy is admissible at every \(e\). Combining (T5.1) and
(T5.3), and using \(\max\{a,b\}\ge(a+b)/2\), proves the lower half of
(TB.2). The two lower bounds need not use the same policy.

### T6. Robustness inversion and optimality

For \(L_h=\lceil h^{3/2}\rceil\), Theorem T2 at zero perturbation gives

\[
H_0\asymp nL_h,\qquad V_0\asymp nh^2.                \tag{T6.1}
\]

For fixed \(a\ge0\),

\[
\frac{S_{L_h}(r(a/L_h))}{L_h}
\longrightarrow g(a)=\int_0^1e^{2at}\,dt
=\begin{cases}(e^{2a}-1)/(2a),&a>0,\\1,&a=0.\end{cases}
                                                               \tag{T6.2}
\]

The small-perturbation condition is valid because \(h/L_h\to0\).
Choosing one positive fixed \(a\) in the upper bound makes \(a/L_h\)
feasible at a sufficiently large fixed hitting budget. Since \(g(a)\)
diverges, choosing \(a\) sufficiently large violates any fixed budget.
Monotonicity of the adversary sets then gives the first part of (TC.1).

For fixed \(b>0\), put \(e=b\log h/L_h\). Then \(eh\to0\), and

\[
L_h\log r(e)=2b\log h+o(1),\qquad
\frac{S_{L_h}(r(e))}{h^2}
\sim\frac{h^{2b-1/2}}{2b\log h}.                     \tag{T6.3}
\]

For \(b=1/8\) this tends to zero, making the perturbation feasible for a
sufficiently large fixed cover budget by (TB.2) and (T6.1). For \(b=1/2\)
it diverges, and (T5.1) violates every fixed cover budget. Monotonicity
gives the second part of (TC.1). One common sufficiently large \(C_0\)
works for both budgets and both adversary models.

Finally, \(N_h=2^{h+1}-1+O(h^{3/2})\), so
\(\log\log N_h\asymp\log h\). The universal bounds (TA.1)-(TA.2) and
the degree-three lower family have the same order. All degree, policy,
and budget quantifiers in Corollary T3 follow.

### T7. Scope and attribution

Bellman verification, Matthews bounds, elementary parameter conversion and
path geometric sums are classical tools [R1,R6]. The results proved in this
part are the log-convex optimal tree response, its universal tolerance-ratio
bound, and the matching degree-three construction. The arbitrary-degree
strong bound of order \(\log N\) is not claimed sharp. The lower family
uses sufficiently large fixed budgets and an infinite sequence of sizes.
No universal upper bound for graphs with cycles follows from this part.

## Part R. Odd-regular separation and the exact adversarial parameter

### R1. Precise statements

Appendix O proves bounded-maximum-degree separation on graphs with degree-one
tips and degree-two corridors. This part proves a regular-graph extension with an explicit
local perturbation law. A fixed odd regular degree is denoted by **q**; it is not a transition
probability. The distinction between the two adversaries becomes quantitative after
completion: on a completed corridor their exact worst projected odds are

\[
 r_{\mathrm{standard},q}(\varepsilon)=\frac{1+\varepsilon}{1-\varepsilon},
 \qquad
 r_{\mathrm{strong},q}(\varepsilon)=\frac{1+(q-1)\varepsilon}{1-\varepsilon}.
 \tag{R1}
\]

Thus this result does not silently replace the original perturbation parameter by an
unspecified constant multiple. It identifies the actual parameter for each model.

#### Construction

Fix an odd integer q >= 3, a positive spectral-gap constant gamma, and a fixed finite a >= 1.
Let H be a connected simple 3-regular graph on n vertices whose lazy random-walk kernel
has spectral gap at least gamma. Necessarily n is even. Subdivide every edge e of H once,
writing its new midpoint as s_e. On one designated edge subdivide one of its two halves
once more, obtaining an additional vertex o. Let J be this subdivided core. Attach a
private K-edge path at every s_e, and attach a private L-edge path at o. These teeth
intersect J only at their roots and are pairwise disjoint. Call the resulting skeleton G_s.

Its maximum degree is three. Its core has 5n/2+1 vertices and 3n+1 edges; it has 3n/2 short
teeth. Its total vertex and edge counts are

\[
 V_s=5n/2+1+(3n/2)K+L,\qquad E_s=3n+1+(3n/2)K+L.
 \tag{R2}
\]

Define a fixed one-port q-completion gadget F_q on q+2 vertices. Start with K_{q+2};
choose three vertices p,b,c; delete pb and pc; pair the remaining q-1 vertices and delete
their perfect matching. Then p has internal degree q-1 and every other vertex has degree
q. This graph is connected: every component would have at least q vertices, whereas
2q > q+2 for q >= 3. For q=3, F_3 is K_4 with one edge subdivided, and p is the new
subdivision vertex.

For each skeleton vertex v of degree D, attach q-D disjoint copies of F_q by a single
edge from v to the port p of each copy. Call the completed graph G_q(H,K,L,o).
It is simple, connected and exactly q-regular. There are no leaves and no degree-two
vertices. The number of attached gadgets is q V_s-2 E_s, and

\[
 N=(q^2-3)V_s-(q+2)n=\Theta_q(nK+L),\qquad |E(G_q)|=qN/2.
 \tag{R3}
\]

For q=3 this gives N=10n+6+9nK+6L. All graphs, vertices, edges, and attachments are
specified without requiring a weighted graph, loops, multiple edges, or teleportation.

**Theorem R1 (uniform regular-graph comparison).** There exist positive constants c,b,B
and n_0, depending only on q, gamma and a, such that the following holds. Suppose n>=n_0,

\[
 1\le K\le L\le nK,\qquad K\le n^a,\qquad
 \varepsilon(K+\log n)\le c.
 \tag{R4}
\]

For either the standard relative-error adversary or the edge-supported strong mixture
adversary, with complete-history randomized policies and the original epsilon, put
r=r_{A,q}(epsilon) from (R1), and S_j(r)=1+r+...+r^{j-1}. Then

\[
 b nK S_L(r)\le t_{\mathrm{hit}}^{+,A}(\varepsilon)
                \le B nK S_L(r),
 \tag{R5}
\]

\[
 b\{nK^2\log n+nK S_L(r)\}
 \le t_{\mathrm{cov}}^{+,A}(\varepsilon)
 \le B\{nK^2\log n+nK S_L(r)\}.
 \tag{R6}
\]

The constants are uniform over H, the chosen edge, all displayed parameters and all initial
states. In particular, at zero perturbation the two baseline orders are nKL and
nK^2 log n+nKL. The allowance K<=n^a, rather than K<=n, follows from using root-neighbor
potential values in the long-corridor barrier; the global short-tooth starting cost K^2
is retained and then absorbed, not discarded.

**Theorem R2 (regular separation and two diverging tolerance terms).** Take
K=ceil(log n), L=ceil(K sqrt(log n)), and an unbounded family of the above cores. There is
C_0=C_0(q,gamma)>1 such that for every fixed C>=C_0 and either adversary,

\[
 \rho_{\mathrm{hit}}^A(G_q;C)=\Theta_{q,\gamma,C}(L^{-1}),
 \tag{R7}
\]

\[
 \alpha_{A,q} L\rho_{\mathrm{cov}}^A(G_q;C)
   =\tfrac12\log\log n+\log\log\log n+O_{q,\gamma,C}(1),
 \qquad
 \alpha_{\mathrm{standard},q}=2,\quad
 \alpha_{\mathrm{strong},q}=q.
 \tag{R8}
\]

In particular the cover/hitting robustness ratio is Theta(log log N) even for simple
3-regular graphs, and on the same fixed-q graph family

\[
 \frac{\rho_{\mathrm{cov}}^{\mathrm{strong}}(G_q;C)}
 {\rho_{\mathrm{cov}}^{\mathrm{standard}}(G_q;C)}\longrightarrow\frac2q.
 \tag{R9}
\]

Different fixed budgets, both at least C_0, may be used in the numerator and denominator
of (R9). This statement does not claim the all-C>1 regime, a bounded third term in (R8)
with a specified limit, or an optimal separation over all regular graphs.

### R2. Finite local completion lemma

All actual vertices have degree q. For epsilon<=1/2, every actual edge has conditional
transition probability at least 1/(2q), under either adversary. A gadget contains q+2
vertices, so from every one of them there is a path of at most q+2 steps back to its
attachment vertex. The conditional probability of following such a path is at least
(2q)^(-(q+2)). Repetition in fixed-length blocks proves a constant C_q upper bound on
the expected return time from any gadget state, uniformly over the complete past and
all policies. This also gives almost-sure return. No stationary distribution for the
controlled walk is used.

Erase every gadget excursion that returns to the same skeleton vertex. At a skeleton
vertex v of degree D>=1, an actual trial exits along a skeleton edge with conditional
probability at least D(1-epsilon)/q. Hence the number of failed gadget excursions before
the next skeleton step has a uniformly bounded mean. The conditional expected physical
time of each completed skeleton step is between one and another constant C_q.

Let F_j contain all physical history, including all erased excursions, through the j-th
skeleton step. If T is an integrable F_j stopping time, Tonelli and conditional expectation
give

\[
 \mathbb E T\le\mathbb E\sigma_T\le C_q\mathbb E T.
 \tag{R10}
\]

This is only asserted when stopping is at a skeleton-step boundary. Stopping inside a
gadget is treated separately in Section R6 below. From a gadget initial state add C_q.

#### Exact two-neighbor law

At a corridor vertex the two skeleton neighbors have actual probabilities u_- and u_+.
Conditional on a given trial exiting to the skeleton, its direction probabilities are
u_-/(u_-+u_+) and u_+/(u_-+u_+). The eventual direction after failed gadget excursions is
a mixture of such rows over their full histories.

Under the standard adversary,

\[
 (1-\varepsilon)/q\le u_-,u_+\le(1+\varepsilon)/q,
\]

so its projected forward probability is in [(1-epsilon)/2,(1+epsilon)/2]. Both endpoints
are attained by putting (1+epsilon)/q on one corridor neighbor, (1-epsilon)/q on the other,
and 1/q on every gadget edge.

Under the strong adversary, put u=(1-epsilon)/q. Then u_-,u_+>=u and
u_-+u_+<=2u+epsilon. Consequently each projected direction is at least

\[
 \frac{u}{2u+\varepsilon}=
 \frac{1-\varepsilon}{2+(q-2)\varepsilon}.
 \tag{R11}
\]

The extreme is attained by assigning all extra epsilon to the opposite corridor neighbor.
Its outward/inward odds are exactly the second expression in (R1). Convex mixtures of
the extreme direction intervals preserve them, so the assertion remains true after
arbitrarily adaptive and history-dependent erased excursions. At a skeleton endpoint
there is one skeleton neighbor and the projected next step is forced.

Equivalently the strong corridor has effective two-neighbor bias

\[
 \eta_q(\varepsilon)=\frac{q\varepsilon}{2+(q-2)\varepsilon},
 \quad \frac{1+\eta_q}{1-\eta_q}=r_{\mathrm{strong},q}(\varepsilon).
 \tag{R12}
\]

This equality is a local law, not a statement that the entire projected graph is a
strong-eta_q perturbation of one global base chain. That stronger statement is neither
needed nor used.

#### Core exit rows

At a core vertex, ultimately exit along one of its D_J in {2,3} core edges after deleting
both gadget excursions and tooth excursions. At an actual trial every core-edge
probability is between u=(1-epsilon)/q and u+epsilon. Conditional on using a core edge,
each direction is therefore between u/(D_J u+epsilon) and (u+epsilon)/(D_J u).
Dividing by 1/D_J bounds this row between 1-b_q epsilon and 1+b_q epsilon times the
unperturbed simple-walk row on J, for a fixed b_q and sufficiently small epsilon.
The eventual exit is a mixture of these rows. Each trial has a positive uniform chance
of exiting, and every tooth excursion returns almost surely, so the mixture has total
weight one. It follows that the full-history core trace has these same conditional bounds.

### R3. Subdivided-core mixing and trace estimates

The simple-walk stationary distribution on J is pi_J(v)=deg_J(v)/(6n+2), so pi_J(v)
is between constant multiples of 1/n. The lazy kernel L_J=(I+P_J)/2 has a spectral gap
bounded below by a positive constant depending only on gamma.

For completeness, here is the bounded-subdivision Poincare argument. For a function f on J,
let a_0 be its average on the n original H vertices. The Poincare inequality on H bounds
sum_{v in H}(f(v)-a_0)^2 by C/gamma times the sum of (f(u)-f(v))^2 over H edges. Each H edge
has been replaced by a path of length at most three, so Cauchy-Schwarz bounds the latter
energy by three times the energy on J. Assign each new subdivision vertex to an endpoint
of its old H edge; at most a fixed number are assigned to any endpoint. Along a length-at-
most-three path,

\[
 (f(w)-a_0)^2\le2(f(u)-a_0)^2+6\sum_{xy\text{ on its old edge}}(f(x)-f(y))^2.
\]

After multiplying by degrees in {2,3} and summing, this bounds the weighted variance on J
by C/gamma times its edge energy. The Rayleigh quotient gives the desired lazy gap.
This proof also handles the extra subdivision on the distinguished edge.

The nonlazy J may be periodic, so we do not assume an absolute gap for P_J. Introduce
independent virtual fair-coin holds in the core trace: at each virtual step, either do
nothing, or execute the next actual core-edge traversal. The physical clock increment
is zero on a hold. The enlarged filtration records the virtual coin and all actual
history. The conditional virtual row is (I+Q)/2; it is entrywise within 1+O_q(epsilon)
of L_J. The genuine physical process has not been altered: only a proof index was enlarged.

Let Y_j be this virtual core trace. Its reversible reference has stationary masses
Theta(1/n), and eigenvalues in [0,1-gamma'] for some gamma'>0. Thus

\[
 |L_J^s(x,y)-\pi_J(y)|\le C(1-\gamma')^s.
\]

Take t_0=C_gamma log n. Multiplying conditional row comparisons along each path for
s<=t_0, and using epsilon log n small, gives a uniform constant comparison with L_J^s.
At s=t_0 its transition probabilities are between c/n and C/n. Applying that last-window
bound conditionally at time j+s-t_0 yields, for every complete history,

\[
 \mathbb P(Y_{j+s}=y\mid F_j)\le C\{n^{-1}+(1-\gamma')^s\},
\]

and two-sided bounds c/n <= P(Y_{j+s}=y|F_j) <= C/n for s>=t_0.

The usual second-moment visit count on the next n virtual steps now gives a uniformly
positive probability of hitting a prescribed core vertex: its first moment is bounded
below and its second moment above, using the geometric return bound in the displayed
heat-kernel estimate. Repeating n-step blocks conditionally on failure proves

\[
 \sup_{\text{full histories}}\mathbb E\tau_v^{\mathrm{core}}\le Cn,
 \tag{R13}
\]

and the same bound plus one for a positive return.

For every integrable virtual-trace stopping time T,

\[
 \mathbb E\sum_{j< T}{\bf1}_{\{Y_j=o\}}
 \le t_0+\frac Cn\mathbb E T.
 \tag{R14}
\]

Indeed, for j>=t_0, replace the event {T>j} by the larger event {T>j-t_0}, condition at
F_{j-t_0}, and apply the t_0-step upper bound. Summing gives (R14). This is a stopped
occupation bound; a deterministic-time marginal estimate is not multiplied by E T.

### R4. Tooth estimates, base-region coverage, and its clock

In projected skeleton time each tooth has the exact two-neighbor interval in Section R2.
For odds r, the harmonic gambler's-ruin barrier S_i(r)/S_j(r) proves that starting at 1,
every policy hits j before 0 with probability at least 1/S_j(r). The constant inward bias
attains equality. The return-time difference recurrence gives, with reflection at j,

\[
 M_j=r^{j-1}+(1+r)S_{j-1}(r)\le C_q S_j(r),
 \tag{R15}
\]

for the worst expected return from 1 to 0; from any initial coordinate it is at most
C_q j S_j(r). The increasing return potential and the decreasing target potential are
Bellman certificates, so these comparisons include complete-history policies. The
bounded gadget clock multiplies their upper bounds only by C_q.

Under (R4), log r <= C_q epsilon and S_K(r)<=C K. Thus every short-tooth excursion from
its first vertex has conditional physical mean at most C K, and a worst arbitrary starting
point in that tooth returns to its core root in at most C K^2 expected steps.

Let B be the base region: J, all short teeth, and all gadgets attached to these vertices.
Gadgets attached to the long root o belong to B; gadgets attached to coordinates 1,...,L
of the long tooth do not. For each fixed target y in B, visits to its corresponding core
root give trials of conditional success probability at least c/K before the next actual
core exit. For a short-tooth skeleton vertex this follows from the gambler's-ruin bound.
For a vertex inside one of its gadgets, first reach its attachment coordinate and then
follow a prescribed constant-length route inside that gadget, an event of conditional
probability at least a fixed positive constant. Core and core-gadget targets are easier.
The virtual coin costs an additional factor two, already in c.

Together with (R13), this gives an expected virtual-trace target time at most CnK from
every complete core history. Applying conditional Markov's inequality in successive
2CnK-step blocks gives a geometric tail. Union over |B|<=C_q nK targets therefore gives

\[
 \mathbb E T_B\le CnK\log(nK)\le C_{q,\gamma,a}nK\log n.
 \tag{R16}
\]

Here T_B is the first completed virtual-trace stage by which B has been covered. It is
a genuine stopping time. This covers every base gadget vertex, not only the skeleton
tips. It is the sole place where the polynomial restriction K<=n^a is used.

At a core vertex all failed local gadget attempts have a bounded mean cost; short-tooth
excursions cost C K, and the long excursion costs C S_L only when the current root is o.
The number of attempts before a core exit has a geometric tail. For the physical clock
increment D_j of a virtual step,

\[
 \mathbb E(D_j\mid F_j)\le CK+CS_L(r){\bf1}_{\{Y_j=o\}}.
\]

Tonelli, stopping-time measurability and (R14) imply

\[
 \mathbb E\sigma_T\le CK\mathbb ET+
 CS_L(r)\{\log n+\mathbb ET/n\}.
 \tag{R17}
\]

For T=T_B this is at most C[nK^2 log n+nK S_L]. For a single base target it is at most
C[nK^2+S_L(K+log n)] <= CnK S_L, because S_L>=L>=K and K+log n<=C nK.

An arbitrary initial state is returned to the core first. Its extra cost is at most
C K^2 on a short tooth, C L S_L on the long tooth, or C_q to exit a gadget before applying
these bounds. Both are absorbed by CnK S_L using K<=L<=nK.

### R5. The root-neighbor barrier

For the projected base skeleton with o absorbing, let g(x) be the robust expected
number of skeleton steps to hit o. To specify the admissible model precisely, at each
nonabsorbing vertex v let

\[
\mathcal R_v=\operatorname{conv}\left\{
 \frac{a|_{N_s(v)}}{a(N_s(v))}:a\in\mathcal Q_\varepsilon(v)
\right\}.
\]

Here \(N_s(v)\) is the set of retained skeleton neighbors and \(\mathcal Q_\varepsilon(v)\)
is the original actual row set. The retained mass has a fixed positive lower bound,
so this is a compact convex set. Use these sets independently at the different states.
Every projected full-history conditional row lies in the corresponding set. The
two-neighbor intervals remain exact. The core comparison also survives convexification:
for each core neighbor y its directional bound can be written as the linear inequalities

\[
\frac{1-b_q\varepsilon}{D_J}\sum_{w\in N_J(v)}p(w)
 \le p(y)\le
\frac{1+b_q\varepsilon}{D_J}\sum_{w\in N_J(v)}p(w).
\]

The core-exit mass itself has a fixed positive lower bound. Thus the conditional trace
estimates apply to this rectangular row model as well. A Bellman value in this model
is an upper bound for every original projected process; a converse realization of all
rows is not needed.

The preceding trace argument, without the long tooth, proves

\[
 g(x)\le CnK\quad(x\text{ on the core}),\qquad
 \max_xg(x)\le C(nK+K^2).
 \tag{R18}
\]

In particular every projected base neighbor of o is a core vertex, so

\[
 \max_{y\sim_{B_s}o}g(y)\le CnK.
 \tag{R19}
\]

The dynamic-programming equation g(x)=1+sup_Q sum Q(x,y)g(y) holds away from o by first-step
conditioning and finite-state near-optimal continuation. Only the neighbor bound (R19),
not the larger global maximum in (R18), is used at o.

To hit long coordinate i>=1, let u_0>0 be a fixed lower bound on the projected transition
probability from o into the long tooth. Put delta_1=(1+C nK)/u_0, and recursively

\[
 \delta_{j+1}=r\delta_j+(1+r),\qquad 1\le j< i.
 \tag{R20}
\]

Set h(o)=sum_{j=1}^i delta_j, h(x)=h(o)+g(x) on the base, and
h(x_j)=sum_{k=j+1}^i delta_k on the prefix 1<=j<=i. The potential is nonnegative and zero
at x_i. At the root the drop u_0 delta_1 compensates the one-step cost and every possible
base-neighbor excess. At an interior corridor vertex h decreases toward x_i; the exact
maximizing row has backward probability r/(1+r), giving precisely (R20). Thus h is a
Bellman supersolution. Optional stopping proves its bound for every complete history.
The part of the long tooth beyond x_i cannot be visited before x_i, so truncating there
does not omit any possible pre-target trajectory.

In particular, from its immediate left neighbor,

\[
 \sup_\pi\mathbb E_{x_{i-1}}^\pi\tau_{x_i}
 \le C\{nK r^{i-1}+S_i(r)\},
 \tag{R21}
\]

where (R10) converts skeleton to physical time. From its right neighbor, the reflected
suffix calculation (R15) gives

\[
 \sup_\pi\mathbb E_{x_{i+1}}^\pi\tau_{x_i}
 \le C S_{L-i}(r)\quad(i< L).
 \tag{R22}
\]

The constants are uniform over the current full history. The root-neighbor improvement
is why K may exceed n: the term K^2 affects arbitrary base starting points, but it does
not enlarge the first corridor decrement.

### R6. Covering every long-tooth gadget without a logarithmic penalty

This is the additional coverage issue that a bare time-change or hitting-time comparison
would leave unresolved. A union bound using the largest global hitting time would
unnecessarily insert log L. Instead cover the long region in coordinate order.

Fix a coordinate i and a particular vertex w of one of its attached gadgets. Starting
at x_i, use successive excursions that stop on the next return to x_i or at w, whichever
comes first. Every such excursion has conditional success probability at least p_q>0:
follow the edge to the correct port and a prescribed path of bounded length to w. Its
conditional expected duration is at most

\[
 C_q+\sup\mathbb E_{x_{i-1}}\tau_{x_i}
       +\sup\mathbb E_{x_{i+1}}\tau_{x_i},
\]

omitting nonexistent neighbors. An excursion that enters a gadget has bounded mean;
one that enters a corridor neighbor is bounded by (R21) or (R22). Summing conditional
cycle means times the measurable events that a new cycle is needed, and using the
geometric failure tail, shows

\[
 \sup\mathbb E_{x_i}\tau_w
 \le C\{1+nK r^{i-1}+S_i(r)+S_{L-i}(r)\}.
 \tag{R23}
\]

There is no conditioning of an excursion mean on its future failure. After reaching w,
returning to x_i costs only C_q. Every coordinate has a bounded number of bounded-size
gadgets, so visiting their vertices one at a time and returning to x_i multiplies (R23)
by a constant depending only on q.

Starting at o, for i=1,...,L, first hit x_i from x_{i-1}, then collect all its attached
gadget vertices, returning to x_i after each. The walk is not forced to obey this route;
these are successive target stopping times for its actual trajectory. All the estimates
hold after each complete stopping history, so they may be added regardless of adaptivity.
Earlier incidental visits only help. Equations (R21)-(R23) yield total expected time at most

\[
 C\sum_{i=1}^{L}\{1+nK r^{i-1}+S_i(r)+S_{L-i}(r)\}
 \le C(nK+L)S_L(r)\le CnK S_L(r).
 \tag{R24}
\]

Indeed each of the two sums of S_i is at most L S_L. This proves coverage of the entire
completed long tooth, including the q-1 gadgets at its tip. From another core starting
point add CnK to hit o. Combining (R24), (R16)-(R17), and the arbitrary-start charge proves
the upper cover bound in (R6). The same arguments, stopped at a requested target, prove
the upper hitting bound in (R5).

### R7. Matching lower bounds

#### R7.1. Exact projected endpoint policy

Use the unperturbed actual q-regular walk outside the interior long-tooth vertices. For
the standard adversary, at each interior long vertex put (1+epsilon)/q on the backward
edge, (1-epsilon)/q on the forward edge, and 1/q on every gadget edge. For the strong
adversary, put all extra epsilon on the backward edge, leaving (1-epsilon)/q on every
other edge. Both are legitimate stationary policies at the original epsilon.

After gadget erasure, the base skeleton is ordinary simple random walk and the long
corridor has constant inward odds r from (R1). Let m_B=3n+1+(3n/2)K be the edge count of
the base skeleton, and T_L(r)=sum_{j=0}^{L-2}(L-1-j)r^j, with T_1=0. Its exact projected
endpoint hitting time is

\[
 \mathbb E_o\tau_{x_L}^{\mathrm{skeleton}}
   =(2m_B+1)S_L(r)+(1+r)T_L(r).
 \tag{R25}
\]

To verify this, sum the base Poisson equations for hitting o after multiplying by degrees.
They give sum_{y~_{B_s}o} E_y tau_o=2m_B-deg_{B_s}(o)=2m_B-2. The root has three skeleton
neighbors in the full graph, so its first endpoint decrement is 2m_B+1. Subsequent
decrements satisfy delta_{j+1}=r delta_j+(1+r), and summing gives (R25). Physical time
is at least skeleton time. Since m_B>=c nK, this lower bounds both robust hitting and
robust cover time by c nK S_L(r).

#### R7.2. Base short-tooth workload

For an ordinary simple walk on a finite unweighted graph, if ab is a bridge and A is
the component containing a after deleting it, then

\[
 \mathbb E_a\tau_b=2|E(A)|+1.
 \tag{R26}
\]

This identity follows directly by summing degree-multiplied Poisson equations on A:
all terms cancel except the value at a, while the degree sum is 2|E(A)|+1.

Every edge of a short tooth remains a bridge after regular completion. In the component
on the root side there are all the other short teeth and their gadgets, hence at least
c_q nK edges, uniformly for large n. To reach the tip of one short tooth from its root
one must cross its K successive bridges, so (R26) and the strong Markov property give
expected time at least c nK^2. Starting at a different short tip must pass through the
target root first, hence the same lower bound holds for every ordered pair of distinct
short tips. There are 3n/2 such tips. The classical Matthews subset lower bound, already
proved in Lemma O6.2, gives

\[
 t_{\mathrm{cov}}\ge c nK^2\log n.
 \tag{R27}
\]

The unperturbed policy is admissible at every epsilon. Taking the maximum of the lower
bounds (R25) and (R27), which is at least half their sum, proves the lower cover bound.
They need not be achieved by the same adversarial policy. This completes Theorem R1.

### R8. Tolerance inversion and the model-dependent coefficient

Use K=ceil(log n) and L=ceil(K sqrt(log n)). Then N=Theta_q(n log n), L/(K log n)->0,
and at epsilon=0 Theorem R1 gives t_hit=Theta(nKL) and t_cov=Theta(nK^2 log n).
For epsilon=z/L with z fixed, S_L(r)/L converges to
(exp(alpha z)-1)/(alpha z), where alpha=2 in the standard model and alpha=q in the
strong model, with value one at z=0. This quantity is bounded at fixed z and tends to
infinity with z. The upper/lower bounds and monotonicity therefore prove (R7) for every
sufficiently large fixed C.

For coverage let

\[
 w_n=\tfrac12\log\log n+\log\log\log n,
 \qquad \varepsilon_t=\frac{w_n+t}{\alpha L},
 \tag{R28}
\]

with any fixed real t. The small-perturbation condition (R4) holds eventually. Since
log r=alpha epsilon+O_q(epsilon^2) and L epsilon_t^2->0,

\[
 L\log r=w_n+t+o(1),\qquad
 r-1=\frac{w_n+t}{L}(1+o(1)).
\]

The exact geometric sum therefore satisfies

\[
 \frac{S_L(r(\varepsilon_t))}{K\log n}
 =\frac{L}{K\log n}\frac{e^{w_n+t+o(1)}-1}{w_n+t}(1+o(1))
 \longrightarrow 2e^t.
 \tag{R29}
\]

Let b,B be fixed valid comparison constants from Theorem R1. Increase C_0 beyond the
constant B/b arising from the base cover upper and lower bounds. For each C>=C_0, choose
a fixed sufficiently negative t_- so that the upper robust bound at epsilon_{t_-}
is at most C times the lower ordinary baseline for large n. Choose a fixed sufficiently
positive t_+ so that the endpoint lower bound at epsilon_{t_+} exceeds C times the upper
ordinary baseline. Equation (R29) makes both choices possible. Monotonicity gives

\[
 w_n+t_-\le\alpha L\rho_{\mathrm{cov}}^A(G_q;C)
                 \le w_n+t_+,
\]

which proves (R8). Its leading diverging term proves (R9). Replacing n by N inside the
iterated logarithms changes these expressions by o(1). This proof explains exactly why
comparison constants affect only the bounded third term, whereas the original local
perturbation law determines both diverging terms.

### R9. Scope and attribution

The fixed graph-completion gadget and bounded subdivisions are classical
graph constructions. The statements proved here concern the fully regular
robust-time comparison, the exact model-specific projected odds, coverage
of every inserted vertex without a logarithmic loss, and the two diverging
cover-tolerance terms. The local calculation is not a general theorem that
preserves robustness for arbitrary input graphs.

The neighboring robustness questions are documented in [R1,R2,R4]. In
particular [R4] already contains cubic fragility examples, whereas the
present construction separates the two tolerances. Existence of unbounded
simple cubic expander families is a classical consequence of [R5]; only a
fixed positive lazy spectral gap is needed. No new expander existence
result is asserted.

## Part K. Exact leading tolerances for every fixed budget

### K1. Result

Keep the fixed-degree absolute-expander cores of Appendix O, with degree \(d\)
and gap \(\gamma\), and the original parameters

\[
K_n=\lceil\log n\rceil,\qquad
L_n=\lceil K_n\sqrt{\log n}\rceil.
\]

Let \(G_n\) be the original graph, \(B_n\) the graph with the single long
path removed, and \(m_B=dn/2+nK_n\). For either original adversary class,
put \(H_A(e)=t_{\rm hit}^{+,A}(e)\) and
\(V_A(e)=t_{\rm cov}^{+,A}(e)\).

**Theorem K.** Uniformly over cores and the designated root, the following
hold for both standard and edge-supported strong full-history policies.

1. Along any parameter sequence satisfying
   \(e_n(K_n+\log n)\to0\),

   \[
   H_A(e_n)=(1+o(1))\,2nK_nS_{L_n}(r(e_n)).             \tag{K.1}
   \]

2. The ordinary cover time satisfies

   \[
   V_0=(1+o(1))\,2nK_n^2\log n.                       \tag{K.2}
   \]

3. For each fixed \(b\in(0,1/4)\), at
   \(e_n=b\log\log n/L_n\),

   \[
   V_A(e_n)/V_0\longrightarrow1.                       \tag{K.3}
   \]

   For every fixed \(b>1/4\) the same ratio tends to infinity.

4. For every fixed budget \(C>1\), let \(a_C>0\) be the unique solution of

   \[
   g(a_C)=C,\qquad g(a)=\int_0^1e^{2at}\,dt.
   \]

   Then

   \[
   L_n\rho_{\rm hit}^A(G_n;C)\longrightarrow a_C,
   \qquad
   \frac{L_n\rho_{\rm cov}^A(G_n;C)}{\log\log n}
       \longrightarrow\frac14.                       \tag{K.4}
   \]

   In particular, writing \(N_n=|V(G_n)|\),

   \[
   \frac{\rho_{\rm cov}^A(G_n;C)}
        {\rho_{\rm hit}^A(G_n;C)}
   =\left(\frac1{4a_C}+o(1)\right)\log\log N_n.        \tag{K.5}
   \]

The statement is an exact leading-scale tolerance result, not an exact
finite-size profile. No critical \(\log\log\log n\) correction or
limiting cover-time distribution is asserted.

### K2. A stationary perturbation lemma on the short-path base

The following elementary lemma is the source of the sharper constant.
Its conclusion concerns **every stationary admissible kernel**. We use
it to analyze a stationary Bellman optimizer for a single target, and
then use Bellman verification to return to all causal policies.

#### K2.1. Core stationary mass

Let \(P\) be the simple random-walk matrix of the original \(d\)-regular
core. Let \(Q=P+E\) be any stochastic matrix supported on the core edges
such that \(|E_{xy}|\le\delta/d\). Write \(\nu\) for its stationary
probability distribution. Assume \(\delta\log n\to0\).

Define \(J=\mathbf1\mathbf1^T/n\) and

\[
R=\sum_{t\ge0}(P^t-J).
\]

By the fixed absolute spectral gap,

\[
\|P^t-J\|_{\infty\to\infty}
\le\min\{2,\sqrt n(1-\gamma)^t\},
\qquad \|R\|_{\infty\to\infty}\le C_\gamma\log n.     \tag{K2.1}
\]

Because the core is regular, every column has \(d\) possible nonzero
entries of \(E\), and therefore
\(\|E^T\|_{\infty\to\infty}\le\delta\). Put
\(f=n\nu\), so \(Jf=\mathbf1\). The stationarity equation gives
\((I-P)f=E^Tf\). The right side has zero coordinate sum since
\(E\mathbf1=0\). Consequently,

\[
f-\mathbf1=RE^Tf.                                    \tag{K2.2}
\]

For \(u=C_\gamma\delta\log n<1\),
\(\|f-\mathbf1\|_\infty\le u\|f\|_\infty\) and thus

\[
\|f-\mathbf1\|_\infty\le\frac u{1-u}.
\]

We have proved the uniform relative estimate

\[
\nu(v)=\frac1n\{1+O_\gamma(\delta\log n)\}.           \tag{K2.3}
\]

This argument uses the summable core Green operator; it does not assume
that the perturbed kernel is reversible.

#### K2.2. Restoring the short paths

On the decorated base \(B\), allow the core rows to differ relatively
from ordinary rows by \(O(e)\), while path rows obey the original
degree-two relative bounds. At a core vertex \(v\), let
\(c_v\) be the probability of taking a core edge. Deleting the short
excursions gives the core kernel

\[
\widehat Q(v,w)=Q(v,w)/c_v.
\]

It satisfies the preceding relative bound with \(\delta=O_d(e)\).
For the stationary distribution \(\pi_Q\) on \(B\), its stationary core
edge flux satisfies

\[
\pi_Q(v)c_v=\lambda\nu(v)                             \tag{K2.4}
\]

for one normalizing constant \(\lambda>0\). In the ordinary base,
\(c_v^0=d/\deg_B(v)\). Thus (K2.3)-(K2.4) give
\(\pi_Q(v)/\deg_B(v)\) equal across core vertices up to a relative error
\(O_d(e\log n+e)\).

Every short-path edge is a bridge, so stationarity forces zero net
probability flow across it. Along an attached path
\(v=x_0,x_1,\ldots,x_K\),

\[
\pi_Q(x_{j-1})Q(x_{j-1},x_j)
=\pi_Q(x_j)Q(x_j,x_{j-1}).                            \tag{K2.5}
\]

Multiplying at most \(K\) ratios and comparing to the ordinary degree
weights introduces a relative factor \(\exp(O_d(eK))\). Finally
normalize the masses over all vertices. If
\(\eta_n=e(K+\log n)\to0\), we obtain

\[
\pi_Q(x)=\{1+O_{d,\gamma}(\eta_n)\}
          \frac{\deg_B(x)}{2|E(B)|}
\quad\hbox{uniformly in }x,Q.                         \tag{K2.6}
\]

The same proof permits one short arm to be absent: the corresponding
core vertex then has degree \(d\), its core-exit probability is one, and
the degree-weight identity (K2.4) is unchanged. The edge count in (K2.6)
is always the edge count of the graph actually used.

This version also allows the core row at one vertex to have a different
fixed constant in its \(O(e)\) relative bound. In particular it covers
the conditional row obtained by deleting the long excursions at the
designated root of \(G\).

### K3. Boundary load for a target pendant path

Let \(D\) be either the full short-path base or that base with one short
arm removed. Fix a core vertex \(v\). Use a fixed compact admissible row
set at each non-target state. For the original long-endpoint problem,
these are exactly the original standard or strong rows away from \(v\).
The row at the absorbing target \(v\) does not affect first hitting;
when restoring a stochastic kernel, set that row to the ordinary uniform row.

For the base process obtained by deleting long excursions in Section K5,
only the designated long-path root may acquire a normalized conditional row.
For an upper bound, contain all of these rows in a fixed compact convex
set of probability rows with relative error at most \(c_d e\) from the
ordinary base row, where \(c_d\) is a sufficiently large fixed constant.
Keep the original degree-two path intervals at all path vertices and the
original allowed rows at other core vertices. The ordinary row belongs
to every such set. These statewise choices form a rectangular control
model. The trace and stationary estimates of Sections O4 and K2 apply
uniformly to it with only fixed changes in comparison constants.
Its optimal value bounds every actual deleted-excursion process; no
claim that every enlarged row can be realized by that process is used.

Let \(g(x)\) be the maximal full-history expected time to hit \(v\)
in the chosen row model on \(D\), with \(g(v)=0\).
The Appendix O trace and short-excursion estimates give

\[
\max_D g\le C_{d,\gamma}nK.                           \tag{K3.1}
\]

This remains true with one arm missing: before the target root is hit,
adding or deleting its own arm does not change the process.

The finite value satisfies the Bellman equations away from \(v\).
Choose an attaining row at each such vertex, and use the **ordinary
uniform row** at \(v\). This produces an irreducible stationary kernel
\(Q_*\) under the row bounds. Bellman equality and stopped boundedness
show that \(g\) is its hitting-time function to \(v\).

For any finite stationary kernel and its hitting function, summing the
Poisson equation against \(\pi\) gives the exact identity

\[
\sum_y Q_*(v,y)g(y)=\frac1{\pi_{Q_*}(v)}-1.           \tag{K3.2}
\]

Indeed, the stationary weighted sum of \((I-Q_*)g\) is zero; its terms
outside \(v\) are one, while its term at \(v\) is the negative of the
left side. Since the row at \(v\) is uniform, (K2.6) and (K3.2) give

\[
\sum_{y\sim_Dv}g(y)
=\deg_D(v)\left(\frac1{\pi_{Q_*}(v)}-1\right)
=\{1+O(\eta_n)+O(1/(nK))\}\,2|E(D)|.                 \tag{K3.3}
\]

This is the needed boundary sum. Replacing it by
\(\deg_D(v)\max g\), as in a coarse supersolution, loses the exact leading
constant.

Now attach a target path of length \(j\) at \(v\). Before first hitting
\(v\), the optimal endpoint value on \(D\) differs from its value at
\(v\) by exactly \(g(x)\). Let \(q_0\) denote the root probability of
the first target-path vertex. The maximal first decrement is

\[
\delta_1=\max_{q\in\mathcal Q(v)}
\frac{1+\sum_{y\sim_Dv}q(y)g(y)}{q_0}.                \tag{K3.4}
\]

Every root entry equals the ordinary entry times \(1+O_d(e)\), for
either model and for the conditional root rows discussed above. Hence
(K3.3) implies

\[
\delta_1=\{1+O(\eta_n)+o(1)\}\,2|E(D)|.             \tag{K3.5}
\]

On the degree-two target path the maximizing row is exactly the inward
row, because all decrements are positive. Thus

\[
\delta_{i+1}=r(e)\delta_i+\frac2{1-e},\qquad
h(v)=\delta_1 S_j(r(e))+\frac2{1-e}T_j(r(e)),          \tag{K3.6}
\]

where \(T_j\le jS_j\). The function equal to \(h(v)+g(x)\) on the base
and decreasing by these increments on the target path is an exact
Bellman solution in the chosen rectangular row model. It bounds every
complete-history policy in that model and is attained by its selected
stationary rows. In the original long-endpoint problem these rows are
actual admissible rows, so the value is attained in the original model.
For the enlarged deleted-excursion model we use only the upper bound;
its optimizer is not asserted to be realizable by an original projected
policy. The matching original-model lower bound is also supplied by
the fixed inward policy of Lemma O6.1. Thus (K3.5)-(K3.6) never combine
extrema belonging to incompatible strategies.

### K4. Sharp worst hitting time in the original graph

Take \(D=B_n\), \(j=L_n\). We have
\(m_B\sim nK_n\), \(L_n/(nK_n)\to0\), and \(L_n\to\infty\).
By (K3.1), (K3.5)-(K3.6),

\[
\max_x\sup_\pi\mathbb E_x^\pi\tau_{x_{L_n}}
=(1+o(1))\,2nK_nS_{L_n}(r(e_n)).                      \tag{K4.1}
\]

Here the additive base potential is negligible by a factor \(1/L_n\),
and the triangular-sum correction is negligible by a factor
\(L_n/(nK_n)\).

For completeness, no other target invalidates this leading constant.
The Appendix O short-tip trace bound and the stopped occupation estimate
give, after returning an arbitrary start to the core, a bound

\[
C nK_n^2+C(K_n+\log n)S_{L_n}
\]

for hitting any short tip, and hence any core or short-path target.
The initial return costs at most \(CK_n^2\) from a short path and
\(5L_nS_{L_n}\) from the long path. All these quantities are
\(o(nK_nS_{L_n})\), because \(S_{L_n}\ge L_n\),
\(K_n/L_n\to0\), and \(L_n/(nK_n)\to0\).

For a target at an interior long-path vertex, a start on the base can
be bounded by subsequently hitting the long endpoint. A start beyond
the target can return to the core at the negligible cost just given
and then use (K4.1). Thus the full maximum differs from (K4.1) by a
relative \(o(1)\). This proves (K.1).

At \(e=0\), in particular,

\[
H_0=(1+o(1))2nK_nL_n.                                \tag{K4.2}
\]

### K5. Sharp short-tip covering workload

Consider any base walk obtained from \(G_n\) by deleting all long-path
excursions. Away from the designated root its rows remain unchanged;
at that root its next base-edge row is a mixture of rows normalized by
the probability of taking a base edge. Each such row differs from the
ordinary base row by relative \(O_d(e_n)\), even though the mixture
depends on earlier excursion histories.

Fix a short tip \(z_v\), remove its arm, and apply Section K3 with
\(j=K_n\) and \(|E(D)|=m_B-K_n\). Since
\(e_nK_n\to0\),
\(S_{K_n}(r(e_n))=(1+o(1))K_n\) and
\(T_{K_n}=O(K_n^2)\). The base potential (K3.1) is smaller than the main
term by \(1/K_n\). We conclude that the maximal expected time, in base
steps, to hit any specified short tip from any complete base history is
at most

\[
M_n=(1+o(1))2nK_n^2.                                 \tag{K5.1}
\]

The little-oh is uniform over tips, starts and admissible histories.
Here Section K3 is used in its enlarged-model upper-bound sense.
The all-history subset Matthews bound \(M_n\mathsf H_n\) from Section T3.2
therefore bounds the expected base time to collect all \(n\) short tips
by

\[
(1+o(1))2nK_n^2\log n.                               \tag{K5.2}
\]

Finishing the last short excursion and the current core trace stage
adds \(O(K_n^2)\) in conditional expected base time. At that point every
short tip and every base vertex has been visited, and the walk is on
the core.

The Appendix O trace-time estimates are still available for the same
stopping rule \(T\):

\[
\mathbb ET\le CnK_n\log n,\qquad
\mathbb E\sum_{j< T}\mathbf1_{\{Y_j=o\}}
\le C(K_n+1)\log n.                                  \tag{K5.3}
\]

The root occupation estimate is the shifted stopping-time estimate
from Appendix O, not an unjustified deterministic-time marginal
bound multiplied by \(\mathbb ET\). Each such core stage contains a
bounded expected number of long excursions, each with conditional mean
at most \(5S_{L_n}\). Hence the mean additional physical time removed in
forming the base walk is at most

\[
C K_nS_{L_n}(r(e_n))\log n.                           \tag{K5.4}
\]

Combining (K5.2)-(K5.4), allowing the initial return to the core, and finally
hitting the long endpoint using (K4.1), gives

\[
V_A(e_n)\le (1+o(1))2nK_n^2\log n
 +C K_nS_{L_n}\log n
 +(1+o(1))2nK_nS_{L_n}+C L_nS_{L_n}.                  \tag{K5.5}
\]

For the ordinary walk, the Appendix O pairwise short-tip identity and
subset Matthews lower bound give

\[
V_0\ge2|E(G_n)|K_n\mathsf H_{n-1}
=(1+o(1))2nK_n^2\log n.                              \tag{K5.6}
\]

At \(e_n=0\), \(S_{L_n}=L_n\), and all extra terms in (K5.5) are lower
order than (K5.6). This proves (K.2).

### K6. Inverting the two leading scales

At \(e_n=a/L_n\) for fixed \(a\ge0\), the Appendix O geometric-sum limit
and (K.1),(K4.2) give

\[
\frac{H_A(e_n)}{H_0}\longrightarrow
g(a)=\int_0^1 e^{2at}\,dt.                            \tag{K6.1}
\]

The function \(g\) is continuous, strictly increasing from one to
infinity. Comparing values just below and above \(a_C\), and using
monotonicity in \(e\), proves the hitting part of (K.4) for **every**
fixed \(C>1\).

At \(e_n=b\log\log n/L_n\) for fixed \(b>0\),
\(e_n(K_n+\log n)\to0\) and

\[
\frac{S_{L_n}(r(e_n))}{K_n\log n}
\sim\frac{(\log n)^{2b-1/2}}{2b\log\log n}.           \tag{K6.2}
\]

If \(b<1/4\), this tends to zero. Each extra term in (K5.5), divided by
\(2nK_n^2\log n\), tends to zero: for the root-excursion term the ratio
is \(O(S_{L_n}/(nK_n))\), and for the initial long return it is
\(O(L_nS_{L_n}/(nK_n^2\log n))\). Since
\(V_A(e_n)\ge V_0\), equations (K5.5)-(K5.6) imply (K.3).

If \(b>1/4\), the right side of (K6.2) diverges. The fixed inward-bias
endpoint policy has mean at least \(2m_BS_{L_n}\), and therefore
\(V_A(e_n)/V_0\to\infty\). Monotonicity now squeezes the cover tolerance
between every \(b<1/4\) and every \(b>1/4\), proving its limit in (K.4).

Finally \(N_n\sim n\log n\), so
\(\log\log N_n/\log\log n\to1\). This proves (K.5).

### K7. Scope and attribution

The finite Green-operator perturbation calculation, stationarity on
bridges, and Poisson/Kac return identity are classical tools and are not
claimed as new inventions. Their use here replaces the coarse boundary
maximum by an exact boundary load and closes the former restriction to
sufficiently large fixed budgets in the original decorated-core family.
The proof gives a leading tolerance constant; it deliberately avoids a
claim about the full critical cover-time distribution or a universal
constant beyond the stated fixed-degree/gap graph family.

## Appendix O. Uniform decorated-expander comparisons

### O1. Parameter theorem and separation

#### O1.1. Main parameter theorem

Fix an integer d ≥ 3 and γ ∈ (0,1). Let H be a connected simple d-regular graph on n vertices. Write P_H for its nonlazy simple-random-walk transition matrix and assume

$$
\max_{i\ge2}|\lambda_i(P_H)|\le 1-\gamma. \tag{O1.1}
$$

Attach to every core vertex v a private path of K edges, with outer endpoint z_v. At a designated core root o, attach one further private path of L edges, written o = x_0,x_1,...,x_L. All new vertices are distinct. Call the resulting simple graph G = G(H,K,L,o), and call the graph with the long path deleted B. Put

$$
m_0=|E(B)|=dn/2+nK,\qquad m=|E(G)|=m_0+L,
\qquad N=|V(G)|=n(K+1)+L. \tag{O1.2}
$$

The maximum degree of G is d+2. Its pendant endpoints have degree one, so G is not regular. For 0 ≤ ε < 1 define

$$
r=r(\varepsilon)=\frac{1+\varepsilon}{1-\varepsilon},\qquad
S_j(r)=\sum_{a=0}^{j-1}r^a\ (j\ge1),\qquad S_0(r)=0, \tag{O1.3}
$$

and

$$
T_j(r)=\sum_{a=0}^{j-2}(j-1-a)r^a\ (j\ge2),\qquad T_1(r)=0. \tag{O1.4}
$$

**Theorem O1.1 (uniform decorated-core comparison).** There are constants c > 0, a > 0, A < ∞ and n_0, depending only on d and γ, such that the following holds. Assume n ≥ n_0,

$$
1\le K\le\min\{L,n\},\qquad L\le nK,\qquad
\varepsilon(K+\log n)\le c. \tag{O1.5}
$$

For either adversary class A ∈ {standard, strong} defined in Section O2,

$$
a\,nK S_L(r)\le t_{\rm hit}^{+,A}(\varepsilon)
\le A\,nK S_L(r), \tag{O1.6}
$$

$$
a\bigl(nK^2\log n+nK S_L(r)\bigr)
\le t_{\rm cov}^{+,A}(\varepsilon)
\le A\bigl(nK^2\log n+nK S_L(r)\bigr). \tag{O1.7}
$$

The constants are uniform over the core H, the designated root, K, L, ε, initial vertex, and every allowed history-dependent policy. The capital A used for a comparison constant in (O1.6)-(O1.7) is unrelated to the superscript denoting an adversary class.

At ε=0 the theorem gives

$$
t_{\rm hit}\asymp_{d,\gamma}nKL,\qquad
t_{\rm cov}\asymp_{d,\gamma}nK^2\log n+nKL. \tag{O1.8}
$$

#### O1.2. Bounded-degree separation

All logarithms are natural. Set

$$
K_n=\lceil\log n\rceil,\qquad
L_n=\lceil K_n\sqrt{\log n}\rceil. \tag{O1.9}
$$

For a fixed multiplicative budget C > 1 and R ∈ {hit,cov}, define

$$
\rho_R^A(G;C)=\sup\{\varepsilon\in[0,1):
t_R^{+,A}(\varepsilon)\le C t_R\}. \tag{O1.10}
$$

**Theorem O1.2 (matching robustness orders).** There is C_0=C_0(d,γ)>1 such that, for every fixed C ≥ C_0 and every unbounded family of cores satisfying (O1.1), the graphs in (O1.9) obey, for both adversary classes,

$$
\rho_{\rm hit}^A(G_n;C)\asymp_{d,\gamma,C}\frac1{L_n},
\qquad
\rho_{\rm cov}^A(G_n;C)\asymp_{d,\gamma,C}
\frac{\log\log n}{L_n}. \tag{O1.11}
$$

Consequently,

$$
\frac{\rho_{\rm cov}^A(G_n;C)}{\rho_{\rm hit}^A(G_n;C)}
\asymp_{d,\gamma,C}\log\log N_n\longrightarrow\infty. \tag{O1.12}
$$

The same divergent order holds if two different fixed budgets, both at least C_0, are used in the numerator and denominator. These are sufficiently-large-fixed-budget statements; this appendix alone does not give a sharp constant or the special budget C=2. Part K proves the sharper all-budget conclusion for the parameters in (O1.9). They address the usual robustness convention in [R1], where the omitted multiplicative constant may be sufficiently large.

Fixed-degree, nonbipartite absolute expanders exist by classical results. For example, Friedman's theorem [R5] supplies simple 4-regular families with a fixed positive absolute random-walk spectral gap. Thus the hypotheses are nonvacuous and a maximum degree bound of six can be used. We use only that standard existence consequence; we do not claim a new proof of expander existence or the existence of cores for every arbitrary pair (d,γ).

### O2. Adversaries, stopping times, and verification

Let P be simple random walk on a finite connected graph. A policy is causal: after the entire history X_0,...,X_t and its own past randomization, it chooses a probability row q_t supported on the neighbors of X_t. Randomized causal policies are allowed. A standard ε policy satisfies

$$
(1-\varepsilon)P(X_t,y)\le q_t(y)
\le(1+\varepsilon)P(X_t,y). \tag{O2.1}
$$

A strong ε policy chooses

$$
q_t=(1-\varepsilon)P(X_t,\cdot)+\varepsilon b_t, \tag{O2.2}
$$

where b_t is any probability row supported on actual neighbors. It cannot teleport and cannot remove the baseline probability (1−ε)P. This is not a total-variation-ball model. For ε>0 every row in (O2.1) is in (O2.2), by setting b_t=(q_t−(1−ε)P)/ε; at ε=0 both reduce to P. On a degree-two path vertex the two admissible sets coincide exactly: each directional probability belongs to [(1−ε)/2,(1+ε)/2]. At a degree-one endpoint the next step is forced.

Write τ_z = inf{t ≥ 0:X_t=z} and τ_cov for the first time all vertices, including X_0, have been visited. Define

$$
t_{\rm hit}^{+,A}(\varepsilon)=\max_{x,z}\sup_\pi
\mathbb E_x^\pi\tau_z,\qquad
t_{\rm cov}^{+,A}(\varepsilon)=\max_x\sup_\pi
\mathbb E_x^\pi\tau_{\rm cov}. \tag{O2.3}
$$

At ε=0 omit the superscript. These expectations are finite for each fixed graph and ε<1: every required edge has a positive uniform lower transition probability, and from any history a prescribed walk visiting all vertices has a uniformly positive probability of occurring within a fixed finite block. Repeating blocks gives a geometric tail. This finiteness assertion is not used as a quantitative bound uniform in n.

Our hitting time allows t=0, whereas [R1, Section 1.4] uses a strictly positive first-visit time when the start equals the target. The ordinary maximum over distinct start and target is identical under these conventions. Their worst-policy maxima differ by at most one: a positive return consists of one initial step followed by a hitting problem bounded by (O2.3), uniformly over the resulting complete history. Thus this convention does not change the orders or the sufficiently-large-fixed-budget conclusions proved here; no exact finite-budget equality is asserted.

**Lemma O2.1 (Bellman upper certificate).** If h ≥ 0 vanishes on a target set Z and, outside Z,

$$
h(x)\ge1+\sup_{q\in\mathcal Q(x)}\sum_yq(y)h(y), \tag{O2.4}
$$

then E_x^π τ_Z ≤ h(x) for every causal policy.

**Proof.** Conditional on the full past, (O2.4) implies that h(X_{t∧τ_Z})+t∧τ_Z is a supermartingale. Taking expectations at deterministic t and using h≥0 gives E(t∧τ_Z)≤h(x). Monotone convergence gives the conclusion. No stationary distribution for the adversarial process is assumed. If a fixed policy attains equality and h is bounded, stopping and dominated convergence also give equality for that policy. This is the usual robust dynamic-programming verification argument, included to specify the history quantifier. ∎

Both admissible sets increase with ε. Hence both robust times are nondecreasing in ε. Once one parameter violates a fixed budget, every larger parameter violates it. We use this fact when passing from time estimates to (O1.10).

### O3. One-dimensional estimates with the original perturbation parameter

Consider a path 0,1,...,j with 0 absorbing for the present calculation and with reflection from j to j−1. Put p=(1+ε)/2 and q=(1−ε)/2, so r=p/q.

**Lemma O3.1 (return-time barrier).** For either adversary class, the largest expected return time to 0 is attained by always using probability p away from 0 at interior vertices. If w_i is its expected time from i, then

$$
w_1=M_j(\varepsilon)
=r^{j-1}+\frac2{1-\varepsilon}S_{j-1}(r),\qquad
0\le w_i\le jM_j(\varepsilon). \tag{O3.1}
$$

For 0≤ε≤1/2,

$$
M_j(\varepsilon)\le5S_j(r). \tag{O3.2}
$$

At ε=0, w_i=i(2j−i), M_j=2j−1, and max_i w_i=j².

**Proof.** Let a_i=w_i−w_{i−1}. The endpoint equation is a_j=1, and the interior equations give a_i=q^{-1}+r a_{i+1}. Backward substitution gives (O3.1), with a_i>0 and a_i≤a_1. Thus w is increasing; its maximizing strong row always places the extra ε on the outward neighbor. It therefore satisfies the Bellman equations for all allowed rows, and Lemma O2.1 proves optimality even against history-dependent policies. Since q^{-1}≤4, r^{j−1}≤S_j, and S_{j−1}≤S_j, (O3.2) follows. At ε=0 the difference sequence is 2(j−i)+1, whose sum is the stated quadratic. ∎

For ε>0 the same return value can be written

$$
M_j(\varepsilon)=\frac{(1-\varepsilon)r^j-1}{\varepsilon}; \tag{O3.3}
$$

(O3.1), rather than division by ε, defines the zero-perturbation endpoint.

**Lemma O3.2 (probability of reaching the outer endpoint).** Starting at 1 and stopping at {0,j}, every admissible policy reaches j with probability at least 1/S_j(r). The constant inward bias attains equality.

**Proof.** The increasing function f(i)=S_i(r)/S_j(r) has boundary values 0 and 1. It is harmonic for the inward-biased row, whose forward probability is q. Every other admissible row gives conditional expectation at least f(i). Stopping this bounded submartingale at {0,j} gives the lower bound. The stopping time is almost surely finite by the finite-path lower transition bound. Equality follows for the harmonic policy. The case j=1 is immediate. ∎

When εK≤c and ε≤1/2, log r≤3ε and therefore

$$
S_K(r)\le K\exp(3\varepsilon K)\le C K. \tag{O3.4}
$$

Accordingly, a short-path excursion from its first vertex has conditional expected duration at most CK, its worst initial return duration is at most CK², and its endpoint success probability is at least c'/K. Constants in the rest of this appendix depend only on d and γ after choosing the small constant in (O1.5).

### O4. The core trace under complete-history control

Start at a core vertex. Let σ_0=0. After σ_j, delete all pendant excursions returning to the same core vertex, and let σ_{j+1} be the time of the next move across an edge of H. Set Y_j=X_{σ_j} and let F_j contain the *entire* physical history through σ_j, including elapsed times, visited sets, and controller randomization. The trace need not be Markovian. An excursion eventually returns, and each return to the core has probability at least (1−ε)d/(d+2) of taking a core edge. Hence all σ_j are finite almost surely.

#### O4.1. Conditional rows and transition bounds

**Lemma O4.1 (trace-row comparison).** For ε≤1/2 and a constant b_d depending only on d, the conditional trace row satisfies

$$
(1-b_d\varepsilon)P_H(Y_j,y)
\le\mathbb P(Y_{j+1}=y\mid F_j)
\le(1+b_d\varepsilon)P_H(Y_j,y), \tag{O4.1}
$$

provided the left coefficient is positive.

**Proof.** At a core vertex of full degree D∈{d+1,d+2}, put u=(1−ε)/D. For any attempt to exit along a core edge, each core-neighbor probability lies between u and u+ε and the sum of the d core probabilities lies between du and du+ε. Conditional on that attempt using a core edge, each neighbor's probability is therefore between u/(du+ε) and (u+ε)/(du). Relative to 1/d these bounds are 1−O_d(ε) and 1+O_d(ε). The eventual exit row is a mixture of such conditional rows, weighted by the histories of earlier unsuccessful attempts and excursions. The total exit weight is one. Thus the same bounds survive every adaptive excursion decision. For example b_d=4(d+2) is sufficient after decreasing the permitted ε. ∎

Let ρ=1−γ and

$$
t_0=\left\lceil\frac{\log(2n)}{-\log\rho}\right\rceil. \tag{O4.2}
$$

Choose c in (O1.5) small enough that b_d ε t_0≤1/4 and b_d ε≤1/2. By the spectral theorem,

$$
|P_H^s(x,y)-1/n|\le\rho^s. \tag{O4.3}
$$

**Lemma O4.2 (full-history heat-kernel bounds).** There are constants c_1,C_1>0 such that, conditionally on any F_j, for every s≥1,

$$
\mathbb P(Y_{j+s}=y\mid F_j)
\le C_1(1/n+\rho^s), \tag{O4.4}
$$

and for s≥t_0,

$$
\frac{c_1}{n}\le\mathbb P(Y_{j+s}=y\mid F_j)
\le\frac{C_1}{n}. \tag{O4.5}
$$

**Proof.** For s≤t_0, multiply (O4.1) along each core path and sum over paths. Iterated conditioning on full histories is legitimate even though hidden excursion histories change the conditional rows. The resulting path probabilities lie between (1−b_d ε)^s and (1+b_d ε)^s times the corresponding probabilities for P_H. These factors are bounded above and away from zero. Equation (O4.3) gives (O4.4) and, at s=t_0, the two-sided bound (O4.5). For longer s, apply the t_0-step estimate conditionally at F_{j+s−t_0}, then average. Its upper bound C_1/n also implies (O4.4) for those s. ∎

#### O4.2. Hitting a core vertex without losing a logarithm

**Lemma O4.3 (uniform core hitting and return bound).** From every complete history, the expected additional number of trace steps to hit a specified core vertex is at most C_2 n. A strictly positive return to that vertex has expected trace length at most 1+C_2 n.

**Proof.** Increase n_0 so that t_0≤n/2. In the next n trace steps, count visits to a fixed v at times t_0,...,n−1:

$$
Z=\sum_{s=t_0}^{n-1}{\bf1}_{\{Y_{j+s}=v\}}.
$$

By (O4.5), E(Z|F_j) is bounded above and below by positive constants. For s< t, condition at F_{j+s} and use (O4.4). Summing the bounds 1/n+ρ^{t−s} gives

$$
\mathbb E(Z^2\mid F_j)
\le\mathbb E(Z\mid F_j)
\left[1+2C_1\left(1+\sum_{a\ge1}\rho^a\right)\right]
\le C_3. \tag{O4.6}
$$

Cauchy-Schwarz yields P(Z>0|F_j)≥p_0>0, uniformly over the complete history. Repeating blocks of n trace steps, conditional on failure so far, gives a geometric tail and mean at most n/p_0. For a positive return, take one trace step and apply this bound from the resulting history. This uses every trace time in a block; sampling only at multiples of the mixing time would give an unnecessary logarithmic factor. ∎

#### O4.3. Short endpoints and stopped occupation

**Lemma O4.4 (collecting short-path endpoints in trace time).** Let ν_v be the number of completed trace stages by which the endpoint z_v has been visited, and let τ be the number of completed stages by which every short endpoint has been visited. Then, from any complete core history,

$$
\mathbb E\nu_v\le C_4 nK,\qquad
\mathbb E\tau\le C_5 nK\log n. \tag{O4.7}
$$

Already-visited endpoints may either be omitted or collected again for these upper bounds.

**Proof.** At each visit to v, the probability that the very next physical step enters its short path is at least (1−ε)/(d+2). Conditional on entering, Lemma O3.2 and (O3.4) give probability at least c'/K of visiting z_v before returning to v. This event occurs before the next core-edge exit. Thus each visit is an attempt with conditional success probability at least p/K. The expected number of attempts is at most K/p, by the conditional geometric-tail argument; independence is not needed. Initial arrival and inter-attempt return times have conditional trace means at most Cn by Lemma O4.3. Summing their conditional expectations, with one step to finish the successful stage, gives the first bound.

More explicitly, if J_m is the stage index of the m-th attempt, its failure is measurable in F_{J_m+1}, after that stage has completed. Apply the return bound from this later history, and sum it weighted by the already observed failure event. Each attempt itself costs one trace stage. This justifies the conditional summation without conditioning a pre-attempt return estimate on a future failure.

The same bound holds after every complete trace history, including histories in which z_v has not yet been seen. Put M=C_4 nK. At each block of ⌈2M⌉ additional stages, conditional Markov's inequality gives failure probability at most 1/2. Hence P(ν_v>m⌈2M⌉)≤2^{-m}. A union bound over n endpoints gives P(τ>m⌈2M⌉)≤min{1,n2^{-m}}. Summing block tails proves the second bound. The event that collection is unfinished at the start of a stage is F_j-measurable, so τ is a trace stopping time. ∎

**Lemma O4.5 (occupation before an adaptive stopping time).** For every integrable F_j-stopping time T and every core vertex v,

$$
\mathbb E\sum_{j< T}{\bf1}_{\{Y_j=v\}}
\le t_0+\frac{C_1}{n}\mathbb E T. \tag{O4.8}
$$

**Proof.** For j≥t_0, {T>j}⊂{T>j−t_0}, and the latter event belongs to F_{j−t_0}. Equation (O4.5), conditioned there, gives

$$
\mathbb P(T>j,Y_j=v)
\le\frac{C_1}{n}\mathbb P(T>j-t_0).
$$

Sum over j≥t_0 and add at most t_0 for the initial terms. This shifted stopping-time argument is essential: a deterministic-time marginal bound alone cannot be multiplied by E T. ∎

### O5. The physical clock and the long-path certificate

#### O5.1. Excursion clock

Let D_j=σ_{j+1}−σ_j. At every return to a core vertex the conditional chance of taking a core edge is bounded below by a positive constant. The conditional expected number of pendant excursions before that exit is therefore bounded by a constant. Lemma O3.1 gives, for each complete F_j,

$$
\mathbb E(D_j\mid F_j)
\le C_6 K+C_6 S_L(r){\bf1}_{\{Y_j=o\}}. \tag{O5.1}
$$

This bound allows the adversary to change direction during an excursion or between excursions. One may obtain it by summing over successive core attempts: each excursion has the applicable uniform conditional mean bound, and the probability that the a-th attempt is needed decays geometrically.

For an integrable trace stopping time T, {j< T} is F_j-measurable. Tonelli's theorem, conditional expectation, (O5.1), and (O4.8) give

$$
\mathbb E\sigma_T
\le C_6K\mathbb ET+
C_6S_L(r)\left(t_0+\frac{C_1}{n}\mathbb ET\right). \tag{O5.2}
$$

An initial state off the core incurs an additional return cost at most CK² on a short path or 5L S_L(r) on the long path. Under (O1.5), both are at most C nK S_L(r). In particular, the arbitrary-start long-path cost is not incorrectly replaced by the smaller first-vertex excursion cost.

#### O5.2. A base hit-root potential

**Lemma O5.1 (base potential).** On B, let g(x) be the supremum of the expected time to hit o over strong ε policies, and put g(o)=0. Then

$$
0\le g(x)\le C_7nK. \tag{O5.3}
$$

For x≠o,

$$
g(x)=1+\sup_{q\in\mathcal Q_B(x)}\sum_yq(y)g(y). \tag{O5.4}
$$

**Proof.** With no long path, (O5.1) is simply E(D_j|F_j)≤CK. Lemma O4.3 and conditional summation give a physical expected hit-root time at most CnK from any core point. From a short-path starting point add at most CK²≤CnK. Thus the supremum is finite and uniformly bounded. The dynamic-programming identity follows by first-step conditioning: every continuation is bounded by g of the next state, and after a chosen first row one can choose arbitrarily near-optimal continuations separately for its finitely many possible next states. Past history does not restrict the future admissible rows. ∎

#### O5.3. Hitting the long endpoint without an extra geometric factor

**Lemma O5.2 (long-endpoint upper bound).** From any state and any complete history on G,

$$
\sup_\pi\mathbb E^\pi\tau_{x_L}\le C_8nK S_L(r). \tag{O5.5}
$$

**Proof.** Let M=max_B g, let u=(1−ε)/(d+2), and choose

$$
\delta_1=\frac{1+M}{u},\qquad
\delta_{j+1}=r\delta_j+\frac2{1-\varepsilon}\quad(1\le j< L),
\qquad a_0=\sum_{j=1}^L\delta_j. \tag{O5.6}
$$

Define h(x)=a_0+g(x) for x∈B and

$$
h(x_j)=a_0-\sum_{i=1}^j\delta_i\quad(1\le j\le L). \tag{O5.7}
$$

All δ_i are positive, so h≥0 and h(x_L)=0. Away from o in B, (O5.4) proves the Bellman condition for h. At o, the probability of x_1 is at least u, while all other neighbors have excess g(y)≤M above a_0. Hence

$$
\sum_yq(y)h(y)-a_0\le M-u\delta_1=-1. \tag{O5.8}
$$

At an interior long-path vertex, h is decreasing toward x_L. The maximizing strong row has backward probability (1+ε)/2 and forward probability (1−ε)/2. Recurrence (O5.6) gives exactly

$$
1+\frac{1+\varepsilon}{2}\delta_j
-\frac{1-\varepsilon}{2}\delta_{j+1}=0. \tag{O5.9}
$$

Thus h is a Bellman upper certificate for every complete-history policy, even if the policy switches between delaying a first arrival and prolonging a return excursion. Summing (O5.6),

$$
a_0=\delta_1 S_L(r)+\frac2{1-\varepsilon}T_L(r)
\le C(nK+L)S_L(r)\le CnK S_L(r), \tag{O5.10}
$$

where T_L≤L S_L, u is bounded below, and L≤nK. Also max_B g≤CnK. Lemma O2.1 proves (O5.5). The calculation uses the original ε on degree-two path vertices; it never substitutes a degree-multiplied ε in r. ∎

#### O5.4. Upper bounds in Theorem O1.1

First return an arbitrary starting state to the core, paying at most CnK S_L as above. To hit any point of a short path, or its core root, it suffices from the core to visit the corresponding short endpoint. Apply (O5.2) with T=ν_v and (O4.7):

$$
\mathbb E\sigma_{\nu_v}
\le CnK^2+C S_L(r)(\log n+K)
\le CnK S_L(r). \tag{O5.11}
$$

Here S_L≥L≥K and log n+K≤CnK. To hit any point of the long path from the core, use Lemma O5.2 and the fact that reaching x_L traverses that point. This proves the upper hitting bound, including starting points that lie beyond a target on the same pendant path; the initial core return is what handles that case.

For coverage, let T=τ collect every short endpoint. Equations (O4.7) and (O5.2) give

$$
\mathbb E\sigma_\tau
\le CnK^2\log n+C S_L(r)(\log n+K\log n)
\le CnK^2\log n+CnK S_L(r). \tag{O5.12}
$$

After σ_τ the walk is on the core. Apply Lemma O5.2 conditional on that complete history and then visit x_L. Every vertex of G has now been visited. Add the initial core return cost. This proves the upper cover bound. Reaching the long endpoint earlier, or entering the long path repeatedly while collecting short endpoints, is already allowed and charged by (O5.2). No independence between endpoint collection and long excursions is assumed.

### O6. Matching lower bounds

#### O6.1. Exact endpoint obstruction

Consider a stationary policy that leaves every transition on B and at o unchanged, and uses probability (1+ε)/2 toward o and (1−ε)/2 toward x_L at each interior long-path vertex. The degree-one endpoint is unchanged. This policy is admissible for both adversary classes at the *same* ε.

**Lemma O6.1 (fixed-policy endpoint formula).** For this policy,

$$
\mathbb E_o\tau_{x_L}
=(2m_0+1)S_L(r)+\frac2{1-\varepsilon}T_L(r). \tag{O6.1}
$$

**Proof.** Let v(y)=E_y^B τ_o for the unperturbed walk on B. Multiplying its Poisson equations by degrees and summing over y≠o gives

$$
\sum_{y\sim_B o}v(y)=2m_0-\deg_B(o)=2m_0-(d+1). \tag{O6.2}
$$

Indeed, all terms involving v cancel except those omitted from the root's neighbor sum; v(o)=0. Before a walk in B first hits o it cannot enter the long path, so its endpoint value equals its root endpoint value plus v(y). Since o has degree d+2 in G, the root first-step equation gives the first decrement δ_1=2m_0+1. On the long path the decrements obey δ_{j+1}=rδ_j+2/(1−ε), and the endpoint value is zero. Summing these decrements gives (O6.1). These bounded solutions equal the expected hitting times by the finite-state first-step equations or Lemma O2.1 with equality. ∎

Since m_0≥nK, (O6.1) is at least 2nK S_L(r). This lower bounds both the worst hitting time and the worst cover time.

#### O6.2. The short-endpoint cover workload

We include the needed classical Matthews lower argument [R6] to keep the quantitative comparison explicit.

**Lemma O6.2 (subset cover lower bound).** Let S contain s≥2 states of a finite irreducible Markov chain, and put h_* = min_{u≠v in S} E_u τ_v. The maximum expected time to visit every state of S is at least h_* H_{s−1}, where H_j=∑_{a=1}^j 1/a.

**Proof.** Start at any fixed u_0∈S, independently choose a uniformly random ordering V_1,...,V_{s−1} of S\{u_0}, and let θ_k be the first time V_1,...,V_k have all been visited; θ_0=0. If V_k is unvisited at θ_{k−1}, the current state is in S and differs from V_k, so the conditional expected increment θ_k−θ_{k−1} is at least h_*. Otherwise the increment is zero. For each fixed complete chain trajectory, the first-visit order of any selected k states has no ties. Symmetry of the independent random ordering makes V_k the last first-visited among V_1,...,V_k with probability 1/k. This is precisely the event of being unvisited at θ_{k−1}. The strong Markov property of the unperturbed chain therefore gives E(θ_k−θ_{k−1})≥h_*/k. Summing from k=1 to s−1 proves the claim. The ordering is only a proof device, not an adversarial policy. ∎

**Lemma O6.3 (pairwise short-tip hitting times).** In ordinary simple random walk on G, for distinct short endpoints z_v,z_w,

$$
\mathbb E_{z_v}\tau_{z_w}
=2mK+\mathbb E_v\tau_w\ge2mK. \tag{O6.3}
$$

**Proof.** Returning from z_v to v costs exactly K² by Lemma O3.1 at ε=0. Delete the K-edge path at w and apply the root-decrement calculation in Lemma O6.1, now with target distance K and base edge count m−K. It yields E_w τ_{z_w}=2mK−K². Every trajectory from v to z_w passes through w. The strong Markov property adds these three segments and cancels K². ∎

Apply Lemma O6.2 to the n short endpoints. Since m≥nK and H_{n−1} is comparable to log n,

$$
t_{\rm cov}\ge2mK H_{n-1}\ge c_2nK^2\log n. \tag{O6.4}
$$

The unperturbed policy is admissible at every ε. Combining (O6.4) and (O6.1), the robust cover time is at least the maximum of their two lower bounds, and hence at least half their sum. The two lower bounds need not be attained by the same policy. Together with Section O5, this completes the proof of Theorem O1.1. ∎

### O7. Deriving the robustness scales

Use K_n,L_n from (O1.9). Then K_n∼log n, L_n∼(log n)^{3/2}, K_n≤n, and L_n≤nK_n for all sufficiently large n. Equation (O1.8) becomes

$$
t_{\rm hit}\asymp nK_nL_n,\qquad
t_{\rm cov}\asymp nK_n^2\log n, \tag{O7.1}
$$

because L_n/(K_n log n)∼1/√log n→0.

#### O7.1. Single-target robustness

For any fixed a≥0, put ε=a/L_n. The condition in (O1.5) holds eventually, uniformly over the core. Since L_n log r→2a, the geometric sum is a Riemann sum:

$$
\frac{S_{L_n}(r(a/L_n))}{L_n}\longrightarrow
g(a)=\int_0^1e^{2at}\,dt
=\begin{cases}(e^{2a}-1)/(2a),&a>0,\\1,&a=0.\end{cases} \tag{O7.2}
$$

In particular, taking a=1 in the upper estimate (O1.6) and using the lower baseline estimate in (O7.1) gives a fixed budget C_h, independent of n and the core, for which ε=1/L_n is feasible for all sufficiently large n. Conversely, g(a) tends to infinity. For any fixed C, choose a sufficiently large constant a_C so that the lower bound in (O1.6), divided by the upper baseline bound, exceeds C at ε=a_C/L_n for all sufficiently large n. Monotonicity from Section O2 then gives

$$
1/L_n\le\rho_{\rm hit}^A(G_n;C)\le a_C/L_n
\quad\text{for every fixed }C\ge C_h. \tag{O7.3}
$$

Comparison constants can be enlarged to absorb the finite starting range; the assertion is asymptotic along the core family. No particular numerical value of C_h is claimed.

#### O7.2. Coverage robustness

Fix b>0 and put ε=b log log n/L_n. Then ε(K_n+log n)→0. Also

$$
L_n\log r=2b\log\log n+o(1),\qquad
r-1\sim\frac{2b\log\log n}{L_n}. \tag{O7.4}
$$

The remainder in the first identity follows from L_n ε³→0. Thus

$$
\frac{S_{L_n}(r)}{K_n\log n}
\sim\frac{(\log n)^{2b-1/2}}{2b\log\log n}. \tag{O7.5}
$$

For b=1/8 this tends to zero. The upper bound (O1.7), compared with (O6.4), therefore gives a fixed budget C_c such that b log log n/L_n is feasible for every C≥C_c and all sufficiently large n. For b=1/2 the expression in (O7.5) tends to infinity. The endpoint lower bound (O6.1) then exceeds every fixed multiple of the ordinary cover time at ε=(log log n)/(2L_n). Monotonicity implies

$$
\frac{\log\log n}{8L_n}
\le\rho_{\rm cov}^A(G_n;C)
\le\frac{\log\log n}{2L_n}
\quad\text{for every fixed }C\ge C_c, \tag{O7.6}
$$

once n is sufficiently large depending on C,d,γ. These bounds are convenient constants proving the order, not sharp leading constants for the tolerance.

Take C_0 larger than both C_h and C_c. Equations (O7.3) and (O7.6) prove (O1.11). Finally N_n=n(K_n+1)+L_n∼n log n, so log log N_n∼log log n. This proves (O1.12), including the claim with different sufficiently large fixed budgets. ∎

## 3. Verification scope and open boundaries

The results above are analytic assertions over their displayed graph families,
parameter ranges and complete-history policies. Finite exact rational checks
enumerate all 200 nonisomorphic trees with 2 through 10 vertices and verify
224,190 Bellman rows, together with parameter-shape and model-inclusion checks.
Separate finite checks verify nine completed regular graphs, 591 local
row-polytope vertices and 36 fixed-policy Poisson examples. These calculations
are reproducible diagnostics; they do not prove the universal statements and
are not proof-assistant certificates.

The tree-wide standard upper bound holds at every fixed budget and every
degree. Its matching construction establishes sharp order at sufficiently
large fixed budgets. The bounded-degree strong upper bound incurs an explicit
degree factor; the degree-free strong bound is only (O_C(log N)).
Part R proves regular separation for fixed odd degrees and sufficiently large
budgets. Part K proves every-(C>1) leading constants for its own nonregular
family; this conclusion is not transferred without proof to Parts T or R.
No assertion determines the globally largest separation on general cyclic
graphs, gives an even-regular construction, or proves a critical cover-time
distribution. No practical finite-network performance claim is implied.

The two nearest research candidates are unrefereed [R2,R4]. The decorated-
expander context in [R8] was inspected only at abstract and metadata level;
no argument depends on its unavailable details. Expander existence is the
credited input [R5]. Full primary-text comparisons with [R1,R3] and the
fixed candidate versions support the stated positioning, without a claim
of exhaustive priority certification.

## References


- **[R1]** David Zuckerman. *Markov Chain Robustness*. ITCS 2026, LIPIcs 362, 118:1-118:22. DOI: [10.4230/LIPIcs.ITCS.2026.118](https://doi.org/10.4230/LIPIcs.ITCS.2026.118). Definitions of the two adversaries and robustness; Conjecture 1.17. Official full text: [DROPS HTML](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.118/LIPIcs.ITCS.2026.118.html).
- **[R2]** Anonymous. *Cover-time robustness can stay positive while hitting-time robustness vanishes*. Evidence Press, version 0.1.0-candidate, 4 November 2026. DOI: [10.5281/zenodo.23934558](https://doi.org/10.5281/zenodo.23934558). Unrefereed research candidate; high-degree separation and Section 10 bounded-degree question. [Fixed manuscript](https://github.com/ipitchford/cover-time-robustness-separation/blob/a41d17adc423af10e5662b434c6343a58d92ba17/markov_robustness/manuscript.md).
- **[R3]** Sam Olesker-Taylor, Thomas Sauerwald, and John Sylvester. *Time-Biased Random Walks and Robustness of Expanders*. Proceedings of SODA 2026, 2928-2941. DOI: [10.1137/1.9781611978971.109](https://doi.org/10.1137/1.9781611978971.109). [Author accepted manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/32740bdd-e2af-42e8-bf37-f5063283bc87/content); [arXiv:2412.13109](https://arxiv.org/abs/2412.13109).
- **[R4]** Anonymous. *Small diameter does not control hitting-time robustness*. Evidence Press, version 1.0.0-candidate, 22 October 2026. DOI: [10.5281/zenodo.23575572](https://doi.org/10.5281/zenodo.23575572). Unrefereed research candidate, including cover-fragility consequences that explicitly leave Conjecture 1.17 unsettled. [Research release](https://evidencepress.org/releases/diameter-hitting-time-robustness/).
- **[R5]** Joel Friedman. *A Proof of Alon's Second Eigenvalue Conjecture and Related Problems*. Memoirs of the American Mathematical Society 195 (910), 2008. DOI: [10.1090/memo/0910](https://doi.org/10.1090/memo/0910). Author preprint [arXiv:cs/0405020](https://arxiv.org/abs/cs/0405020). Used only for classical existence of a simple fixed-degree absolute expander family; the source ledger specifies the inspected version.
- **[R6]** Peter Matthews. *Covering Problems for Markov Chains*. The Annals of Probability 16 (1988), 1215-1228. DOI: [10.1214/aop/1176991686](https://doi.org/10.1214/aop/1176991686). The subset lower bound used here is proved in Lemma O6.2.
- **[R7]** Jian Ding and Yuval Peres. *Sensitivity of mixing times*. Electronic Communications in Probability 18 (2013), article 88, 1-6. DOI: [10.1214/ECP.v18-2765](https://doi.org/10.1214/ECP.v18-2765). Decorations and mixing sensitivity under bounded conductance changes; not the hitting/cover robustness separation. The inspected primary PDF is recorded in the source inventory.
- **[R8]** Itai Benjamini, Gady Kozma, and Nicholas Wormald. *The mixing time of the giant component of a random graph*. Random Structures & Algorithms 45(3) (2014), 383-407. DOI: [10.1002/rsa.20539](https://doi.org/10.1002/rsa.20539). Decorated-expander methodology; only abstract and original metadata inspected.
- **[R9]** John Haslegrave, Thomas Sauerwald, and John Sylvester. *Time Dependent Biased Random Walks*. ACM Transactions on Algorithms 18(2) (2022), article 12. DOI: [10.1145/3498848](https://doi.org/10.1145/3498848). [arXiv:2006.02475v2](https://arxiv.org/abs/2006.02475v2). Friendly control and bounded-degree complexity gadgets; not the present worst-policy comparison.
