# Random Sources for Irreversible Online Allocation

## Exact knapsack laws, complete matching tests, and finite-horizon policy transfer

Research manuscript · 28 November 2026

## Abstract

We study online allocation when the complete probability space driving an
algorithm is prescribed. For irreversible assignment with arbitrary
independent resource capacities and nonnegative consumptions,
we prove that a source can replace unrestricted randomness uniformly over
every fixed request horizon if and only if its largest atomic mass tends to
zero. The guarantee is independent of the number of offline resources, the
cardinality of the input family, and the nonnegative edge weights. At two
requests the worst-task deficiency is exactly the largest atom, and exactly
half that mass in the unweighted case. At three requests it is of the same
linear order; a uniform K-point source loses at most 3/K. The proof combines
a residual coupling of actual and virtual first actions with deterministic
rounding that respects already assigned seeds. If one option may consume
a bundle of resources, the criterion changes: even at two requests,
uniform replacement requires the source's total atomic mass to vanish.
We compute the exact weighted and unit-reward deficiencies of this broader
class for every standard source. We also characterize the
entire deterministic source-simulation order using only two-request matching
tests, and realize full joint source laws through several irreversible
allocations. These qualitative tests do not yield quantitative control
uniformly over growing horizons. A separate application of established
matching lower bounds and rounding algorithms gives prescribed-source
spectral bounds and a Shannon threshold for repeated nonuniform symbols.
The cumulative manuscript retains the complete earlier knapsack and
outside-option source laws, entropy costs, and full proofs. Classical
source conversion, discrepancy, matrix rounding, and matching results are
credited separately from the policy-transfer and operational classification
statements.

## Plain-language overview

A fixed random source can have two different limitations. Its largest atom
is the largest chance on which an algorithm is forced to make one definite
decision. Its total atomic mass is the total chance carried by all such
indivisible pieces. These quantities need not be close: a uniform source on
100 points has largest atom 0.01 and total atomic mass 1.

For two-request allocation in which each chosen option uses one resource,
the exact worst loss of competitive fraction for this source is 0.01 with
arbitrary nonnegative rewards. At three requests the proved upper bound is
0.03. These bounds hold irrespective of how many resources are available.
If an option may instead need an arbitrarily wide bundle of resources, the
exact two-request loss is 0.5, even with unit rewards. These are worst-task
comparisons with the performance achievable using unrestricted randomness;
they are not the algorithm's absolute competitive fraction on every task.

The proof of the single-resource result separates two questions. First,
how can changing the initial random decision obstruct the future? A
coupling bounds the total reward lost on the newly consumed resource.
Second, how can the remaining randomness be reused consistently? The
three-request proof preserves the seeds already assigned to the first
decision, and the general proof conditions on the actual event that
occurred. No fresh random coins are introduced in the final policy.

For the bundle result, the upper bound allocates the indivisible mass
between serving the first request and serving the second. The matching
lower bound uses one fixed future bundle that covers the choices made by
a finite set of source atoms. Its width may grow across tasks. This is why
the theorem does not imply a failure of approximation for a single fixed
finite problem or for every fixed bound on bundle width.

**Keywords:** online matching; online knapsack; prescribed randomness;
finite horizon; deterministic source simulation; competitive analysis;
rounding; information spectrum.

## 1. Question and model

An online algorithm's random source is usually treated as freely available.
We instead fix a standard probability space P, give the algorithm one sample
from P, and allow no additional random bits. Conditional on that sample,
the algorithm can use the complete observed history. The input is chosen
independently of the sample. This is private algorithmic randomness, rather
than randomness in the arrival order or advice about the future input.

Write alpha=p_*(P) for the largest positive atom, with alpha=0 when P is
nonatomic. The nonatomic mass is c. Standard probability spaces have at
most countably many positive atoms, and their nonatomic components admit
the usual measurable partitions and simulations. The transformations below
are information-theoretic: no finite representation of arbitrary real
probabilities or polynomial-time implementation is assumed.

In matching, the offline vertices are labelled and finite. Each online
request reveals its adjacent vertices and nonnegative edge weights. The
algorithm chooses at most one currently free neighbor immediately, or
rejects the request. A chosen edge cannot be removed or reassigned, and
free disposal is unavailable. The horizon may end at any prefix, subject
to a known upper bound h when a theorem uses h. A task T is a known family
of permitted oblivious inputs; its size need not be finite. For positive
offline optimum, let v_P(T) be the best worst-input ratio of expected
online gain to offline optimum. This is a competitive fraction; the
competitive ratios used in the retained knapsack part are its reciprocal.
Throughout all parts, if a task has no positive-optimum input, set its
competitive fraction to one for every source; its deficiency is zero.

All statements require measurability in the source for each fixed input.
Fixed labels resolve finite ties and select admissible optimization
solutions. We do not claim joint measurability or computational access as
the real input varies. Zero-probability conditional events may use any
fixed legal continuation and have no effect on the guarantees.

## 2. Main new results

Let U be a nonatomic source and define

\[
 \Delta_h^{\mathrm w}(P)=
 \sup_{T:\,\text{at most }h\text{ requests}}
       \bigl(v_U(T)-v_P(T)\bigr).
\]

The supremum includes every finite offline resource set, every known input
family, and every nonnegative edge-weight assignment. Its unweighted
counterpart is denoted by Delta_h^u(P).

### 2.1 A complete criterion at every fixed horizon

For two requests,

\[
 \Delta_2^{\mathrm w}(P)=\alpha,
 \qquad \Delta_2^{\mathrm u}(P)=\alpha/2.
 \tag{O1}
\]

The weighted equality remains true if every positive edge weight is a
rational number at most one. The sharpness is a supremum over tasks; it
does not require a single finite task to attain the limiting deficiency.
For three requests,

\[
 \alpha\le\Delta_3^{\mathrm w}(P)\le\min\{1,9\alpha\},
 \qquad
 \frac1K\le\Delta_3^{\mathrm w}(U_K)\le\min\{1,3/K\}.
 \tag{O2}
\]

Thus the linear order at three requests is sharp, although the displayed
upper constants are not claimed to be optimal. For every fixed h>=3,

\[
 \Delta_h^{\mathrm w}(P)
 \le\min\{1,(5h-6)\alpha^{1/(h-2)}\}.
 \tag{O3}
\]

The stronger form of each upper bound replaces every particular
unrestricted randomized policy A by one P-driven policy B satisfying

\[
 \mathbb E B(I)\ge\mathbb E A(I)-\varepsilon\operatorname{OPT}(I)
 \quad\text{for every permitted fixed input }I.
 \tag{O4}
\]

It is not necessary that an optimal policy exist. Consequently, for any
sequence P_n and any fixed h>=2,

\[
 \Delta_h^{\mathrm w}(P_n)\to0
 \quad\Longleftrightarrow\quad p_*(P_n)\to0,
 \tag{O5}
\]

and the same equivalence holds for unweighted matching. For discrete
sources this criterion is divergence of min-entropy, not merely divergence
of Shannon entropy. The exponent in (O3) for h>=4 is an upper-bound
guarantee; no matching lower exponent is asserted.

The main mechanism is a coupling of an original first action with a new
first action whose coordinate excesses are small. Its product form on
the excess and deficit masses bounds the cost of blocking one additional
offline vertex by a single source error times OPT, even for an arbitrary
future policy. At three requests, a second-stage transportation rounding
preserves the seed counts already assigned to each first action. The last
request's value depends on only one single-vertex and one two-vertex
occupation event. A sparse-load rounding argument extends this control to
unequal source atoms. Conditional-source recursion then proves (O3).

### 2.2 Independent capacities versus bundled resource use

The same bounds and criterion hold for online generalized assignment:
each request has at most one option per resource, with arbitrary
nonnegative reward and resource consumption; resources have arbitrary
known nonnegative capacities. Each request uses at most one resource,
but a resource may serve many requests. The proof allows zero capacities,
zero consumptions, and repeated assignments to the same resource. Its
terminal-event formula explicitly retains the diagonal joint-action term.

The criterion changes in the broader packing model where one selected
option may consume a vector of resources. Let A be the total atomic mass
of P, and let S(P) be the compact set of all sums of subsets of its atoms.
For all two-request bundle tasks, with no uniform bound on bundle width,

\[
 \Delta_2^{\mathrm{bundle,w}}(P)
 =\frac A2+\operatorname{dist}\!\left(\frac A2,S(P)\right),
 \qquad
 \Delta_2^{\mathrm{bundle,u}}(P)=\frac A2.
 \tag{O6}
\]

These are exact suprema over finite-resource tasks, not assertions that
one finite task attains the supremum. In particular, for every K,

\[
 \Delta_2^{\mathrm{bundle,w}}(U_K)=\frac{\lceil K/2\rceil}{K},
 \qquad\Delta_2^{\mathrm{bundle,u}}(U_K)=\frac12.
 \tag{O7}
\]

Thus a uniform source with increasingly many points approximates all
fixed-horizon single-resource assignment tasks, while its worst deficiency
over two-request bundle tasks stays at least one half. For bundle tasks,
both weighted and unit-reward deficiencies tend to zero exactly when
A tends to zero. The resource count and bundle width may grow in this
comparison; it says nothing adverse about approximation on one fixed
finite task or on a class with a fixed bundle-width bound.

The upper bound in (O6) simulates the reference policy on the nonatomic
component and balances the atomic component between policies serving
only the first or only the second request. The lower bound uses a fixed
oblivious bundle that covers the first choices made by a finite initial
segment of source atoms, then controls the uncovered atomic tail. In the
unit-reward model deterministic greedy supplies the sharp atomic half
factor. This identifies a constraint-dependent difference between the
largest atom and the entire discrete part of a source.

### 2.3 Complete source tests and joint allocations

For a positive target law q, let A_m(P) be the possible probability vectors
of measurable m-partitions of P and put

\[
 D_q(P)=\min_{r\in A_m(P)}\max_j r_j/q_j.
\]

An explicit positive-weight two-request matching task has value
1-beta D_q(P), with unrestricted value 1-beta and unique optimal action
law q. Comparing sources on all these tasks is equivalent to deterministic
measurable simulation, and hence to comparison on all finite online tasks.
Rational weights bounded by one third already give a complete test family.
The proof covers mixed sources and infinitely many atoms.

Several disjoint initial allocations followed by one common terminal
request realize the same formula for an entire joint action law. This
exhibits an operational obstruction invisible to all proper coordinate
marginals. Separately, an unweighted family with r initial universal
requests admits an exact source feasible set, a clipped equalization
formula, and a closed uniform-source value. Its arithmetic divisibility
and linear tail sensitivity differ from the retained knapsack laws.

### 2.4 The limit of fixed-horizon continuity

The uniformity in (O5) cannot extend over arbitrarily growing horizons.
For P_K=U_K the complete two-request weighted deficiency equals 1/K,
yet suitable large unweighted matching tasks have a fixed positive
deficiency. This uses the common finite-policy hard input of Pena--Borodin
[PB19] and the small-support positive-advantage algorithm of
Buchbinder--Naor--Wajc [BNW23]. Those two matching constructions are
imported results. They also yield two-scale spectral bounds for arbitrary
sources and a Shannon threshold, with a Gaussian active-mass window,
when a fixed nonuniform finite source is repeated independently. The
Gaussian bounds have different gain constants; no exact unrestricted
matching value is claimed.

## 3. Related work and precise attribution

General deterministic simulation of random sources and source-constrained
games are established subjects [KH17, VG19, VG21]. Kovačević, Stanojević and
Šenk [KSS15] already prove the corresponding exact source-partition
hardness. The source-order result here claims a complete restricted online
matching test family, not a new notion of deterministic source simulation
or a new source-conversion complexity theorem.

General sparse mixed-strategy results of Lipton--Young [LY94] and Althöfer
[A94] give approximation support depending logarithmically on the number
of opposing pure strategies. Applying such a theorem to an online
algorithm-versus-input game retains an input-family-size dependence.
The fixed-horizon bounds here remove that dependence using the matching
structure and hold for every reference policy, including on infinite
families of inputs. This is an information-theoretic transfer statement;
it does not replace their algorithmic or complexity-theoretic applications.

The matrix and discrepancy ingredients are classical. Bacharach [B66] and
Knuth [K95] study controlled matrix rounding, while Gandhi, Khuller,
Parthasarathy and Srinivasan [GKPS06] establish dependent rounding in
bipartite structures. The floating-variable proof is an instance of the
sparse-discrepancy method associated with Beck--Fiala [BF81]. Our proofs
include the exact versions needed so that their use does not depend on an
unstated strengthened rounding theorem. The new application is the
compatibility of these rounding choices with previously consumed seeds
and the resulting uniform online policy transfer.

Online fractional-matching rounding is a stronger established algorithmic
direction with a different benchmark. BNW23 gives lossless rounding for
specified fractional structures and sharp randomness thresholds for a
positive advantage over deterministic matching. Naor--Srinivasan--Wajc
[NSW25] give generic online dependent rounding, and
Harris--Li--Raju--Valieva [HLRV26] further improve its oblivious-input ratio.
Our target is an already feasible randomized integral policy and a bounded
number of requests; we do not improve those generic fractional rounding
ratios or their correlation guarantees. This distinction is necessary
both for interpreting the theorem and for assessing its novelty.

Generalized assignment and packing have substantial existing theories.
Kesselheim, Radke, Tönnis and Vöcking [KRTV18] develop a primal-rounding
framework for random-order online packing, including generalized
assignment. Klimm--Knaack [KK26] further improve random-order assignment
and knapsack guarantees; their use of virtual allocations and deletion
also predates the present work. Jiang, Ma and Zhang [JMZ22] study known
stochastic input distributions and contention-resolution guarantees.
Our per-input prescribed-source comparison changes neither those
arrival assumptions nor their approximation ratios. Its contribution is
the uniform replacement of an arbitrary feasible reference policy with
no resource-count dependence at a fixed horizon.

Bundled resource use is also established in online hypergraph matching.
Tröbst--Udwani [TU24] study asymptotic competitive limitations as
hyperedge size grows, and Borst--Kashaev--Koh [BKK26] obtain sharp
fractional results and bounded-degree integral guarantees for small
uniform hypergraphs. The bundle theorem here determines the extra
deficiency imposed by a specified source over the whole two-request
class. Its lower-bound bundle width is unbounded across tasks; it does
not improve a fixed-width hypergraph matching ratio.

The earlier exact knapsack laws and their own literature comparisons are
retained in full at the end. They are cumulative antecedents of this
manuscript, not additional new matching results. The classical optimal
knapsack constant, source entropy techniques, and outside-option product
background remain attributed there.

## 4. Reading guide and limitations

| Part | Purpose | Main statements |
|---|---|---|
| I | Sharp two-request source deficiency | R1–R4 |
| II | Arbitrary-policy transfer at every fixed horizon | FH1–FH8 |
| III | Independent capacities and the exact bundle boundary | G0–G9 |
| IV | Complete source comparison and joint-law realization | U1–U5 |
| V | Exact multiple-allocation source geometry | C1–C9 |
| VI | General matching spectra using imported combinatorial results | M1–M8 |
| VII | Complete retained knapsack, outside-option and entropy theory | S, T, E and original appendices |

Each part restates local notation. In particular, r can be a probability
vector in one part and an integer number of allocations in another.
Part VII retains its own section and part numbering; references within that
part use those local labels. Earlier parts refer to it explicitly as Part VII.
For the main transfer theorem, read R1, FH1, FH4–FH7 and G2–G6 in that order.
For the sharp constraint boundary, read the model before G8 and then G9.
All main converses permit history-dependent policies, and all fixed-input
guarantees use an oblivious adversary. The three-request constants, the
best higher-horizon exponent, and the exact unrestricted matching value
are unresolved. The finite-source checks supplied with the manuscript
are exact diagnostics for the written arguments, not proofs of their
infinite or continuous extensions. No claim of exhaustive global
priority, external peer review, or formal proof verification is made.

### Additional references used in the new parts

- [A94] Ingo Althöfer. On sparse approximations to randomized strategies and convex combinations. Linear Algebra and its Applications 199 (1994), 339–355. DOI: 10.1016/0024-3795(94)90357-3.
- [B66] Michael Bacharach. Matrix Rounding Problems. Management Science 12(9) (1966), 732–742. DOI: 10.1287/mnsc.12.9.732.
- [BF81] József Beck and Tibor Fiala. “Integer-making” theorems. Discrete Applied Mathematics 3(1) (1981), 1–8. DOI: 10.1016/0166-218X(81)90022-6.
- [BKK26] Sander Borst, Danish Kashaev and Zhuan Khye Koh. Online matching on 3-uniform hypergraphs. Mathematical Programming (2026), published 27 April 2026. DOI: 10.1007/s10107-026-02360-2.
- [BNW23] Niv Buchbinder, Joseph Naor and David Wajc. Lossless Online Rounding for Online Bipartite Matching (Despite its Impossibility). SODA 2023, 2030–2068. DOI: 10.1137/1.9781611977554.ch78. Technical version inspected: arXiv:2106.04863v2.
- [GKPS06] Rajiv Gandhi, Samir Khuller, Srinivasan Parthasarathy and Aravind Srinivasan. Dependent Rounding and its Applications to Approximation Algorithms. Journal of the ACM 53(3) (2006), 324–360. DOI: 10.1145/1147954.1147956.
- [HLRV26] David G. Harris, George Z. Li, Nitya Raju and Renata Valieva. The Dirichlet Mechanism for Rounding with Strong Negative Correlation, with Applications. ICALP 2026. DOI: 10.4230/LIPIcs.ICALP.2026.107.
- [JMZ22] Jiashuo Jiang, Will Ma and Jiawei Zhang. Tight Guarantees for Multi-unit Prophet Inequalities and Online Stochastic Knapsack. SODA 2022, 1221–1246. DOI: 10.1137/1.9781611977073.51. Detailed comparison uses the author manuscript dated 6 June 2022, not an uninspected final journal version.
- [K95] Donald E. Knuth. Two-Way Rounding. SIAM Journal on Discrete Mathematics 8(2) (1995), 281–290. DOI: 10.1137/S0895480194264757.
- [KK26] Max Klimm and Martin Knaack. Generalized assignment and knapsack problems in the random-order model. Mathematical Programming (2026), published 12 August 2026. DOI: 10.1007/s10107-026-02405-6.
- [KRTV18] Thomas Kesselheim, Klaus Radke, Andreas Tönnis and Berthold Vöcking. Primal Beats Dual on Online Packing LPs in the Random-Order Model. SIAM Journal on Computing 47(5) (2018), 1939–1964. DOI: 10.1137/15M1033708.
- [KSS15] Mladen Kovačević, Ivan Stanojević and Vojin Šenk. On the Entropy of Couplings. Information and Computation 242 (2015), 369–382. DOI: 10.1016/j.ic.2015.04.003. Technical version inspected: arXiv:1303.3235v2.
- [LY94] Richard J. Lipton and Neal E. Young. Simple Strategies for Large Zero-Sum Games with Applications to Complexity Theory. STOC 1994, 734–740. DOI: 10.1145/195058.195447.
- [NSW25] Joseph Naor, Aravind Srinivasan and David Wajc. Online Dependent Rounding Schemes for Bipartite Matchings, with Applications. SODA 2025, 3116–3154. DOI: 10.1137/1.9781611978322.100.
- [PB19] Nicolas Pena and Allan Borodin. On extensions of the deterministic online model for bipartite matching and max-sat. Theoretical Computer Science 770 (2019), 1–24. DOI: 10.1016/j.tcs.2018.10.015. Technical version inspected: accepted author manuscript, 17 October 2018.
- [TU24] Thorben Tröbst and Rajan Udwani. Almost Tight Bounds for Online Hypergraph Matching. Operations Research Letters 55 (2024), 107143. DOI: 10.1016/j.orl.2024.107143. Technical version inspected: arXiv:2402.08775v1.

# Part I. Sharp two-request source deficiency

The proofs concern irreversible online bipartite
matching, without reassignment or free disposal. All edge weights are
nonnegative. The input is oblivious and may stop after its first request.
No efficiency claim is made. The quantifiers below range over arbitrary
nonempty, known families of such inputs on finitely many labelled offline
vertices; the family itself may contain real edge weights. Performance is
expected gain divided by the input's offline optimum, with zero-optimum
inputs omitted. Thus the family can be a promised task, not necessarily the
class of all possible matching inputs.

Let P be a standard probability source, let p_*(P) be its largest atom, and
put p_*(P)=0 for a nonatomic source. The algorithm sees one P-sample and has
no additional randomness. Let U denote a nonatomic source. Write v_P(T)
for the optimal competitive fraction on task T. Define

\[
 \Delta_2^{\mathrm w}(P)=\sup_T\{v_U(T)-v_P(T)\},\qquad
 \Delta_2^{\mathrm u}(P)=\sup_{T\ \mathrm{unweighted}}
 \{v_U(T)-v_P(T)\}.
 \tag{R1}
\]

The number of offline vertices and the task may vary in these suprema.
These are operational worst-task deficiencies, not total-variation
distances between the sources themselves.

## R1. Monotone quantization without an auxiliary coin

**Lemma R1.** Let q=(q_1,...,q_d) be a probability vector and let
a_1>=...>=a_d be nonnegative rewards. There is a measurable partition of
P with masses r_1,...,r_d such that

\[
 r_i-q_i\le p_*(P)\quad(1\le i\le d),\qquad
 \sum_i a_i r_i\ge\sum_i a_i q_i.
 \tag{R2}
\]

*Proof.* Put p=p_*(P). List the positive atoms in any fixed order. Imagine
their masses as consecutive intervals filling [0,A), where A is their
total mass, followed by a nonatomic interval of length 1-A. A measurable
nested family of source sets is obtained by taking initial whole atoms,
then arbitrary initial fractions of the nonatomic component; a standard
nonatomic space admits such a family. For each t in [0,1], round t upward
to the next attainable endpoint of an atom interval, retaining t itself
in the nonatomic interval and at accumulation endpoint A. At t=0 use the
empty set. Denote the resulting cumulative mass by F(t). Then

\[
 t\le F(t)\le t+p,\quad F(0)=0,\quad F(1)=1,
\]

and these source sets are nested. For a countably infinite atomic list,
every t< A lies before some finite endpoint, and t=A uses all atoms;
there is no unattained endpoint. Let Q_j=sum_{i<=j}q_i and take differences
of the nested sets of masses F(Q_j). Their masses r_i form a partition.
Writing delta_j=F(Q_j)-Q_j, we have delta_0=delta_d=0 and 0<=delta_j<=p.
Therefore r_i-q_i=delta_i-delta_{i-1}<=p. Summation by parts gives

\[
 \sum_i a_i(r_i-q_i)
 =\sum_{j=1}^{d-1}(a_j-a_{j+1})\delta_j\ge0.
 \tag{R3}
\]

The construction is a deterministic function of the known source and
the target law. It never splits an atom and consumes no fresh coin. QED.

For U_K, the uniform K-atom source, an equivalent finite construction
rounds each Kq_i downward, then distributes the remaining integer units
to the largest a_i among coordinates with nonzero fractional parts.
The linear reward of this choice is at least that of the original
fractional allocation; each coordinate exceeds Kq_i by at most one.
The cumulative construction also works for unequal or infinitely many
atoms and for a mixed source.

## R2. Approximation of every two-request matching policy

**Theorem R2.** For every randomized online matching policy A driven by U,
there is a P-driven policy B such that, for every fixed input I with at
most two requests,

\[
 \frac{\mathbb E_P B(I)}{\operatorname{OPT}(I)}
 \ge
 \frac{\mathbb E_U A(I)}{\operatorname{OPT}(I)}-p_*(P).
 \tag{R4}
\]

The same B works on every input in its domain. If I stops after its first
request, B's expected reward is at least A's, with no loss term.
Consequently v_P(T)>=v_U(T)-p_*(P) for every two-request task T.

*Proof.* Replace A's action on the second request, if it arrives, by taking a highest-weight
free edge whenever it has positive weight. This pointwise dominates its
original continuation, irrespective of the random source. Conditional on
the observed first request, let q_i be the probability that A takes edge
i, and include rejection as an action with reward a_0=0. Apply Lemma R1
after sorting the first-edge rewards a_i, and use its source partition
to choose the first action of B. On a second request B also takes a
highest-weight free edge. This construction uses only the observed first
request and the fixed law of A, never the future request.

Fix the two-request input. Let b be the largest weight of the second
request, including rejection with reward zero among the candidates;
thus b=0 for an empty neighborhood. For a possible offline vertex i, removing i lowers this best
weight only if i is the unique maximizing vertex. If there is such a
vertex j, put d=b-b', where b' is the largest remaining weight, or zero
when there is no remaining edge. If the maximizer is not unique put d=0
and choose any label j. Rejection removes no vertex. Thus the expected
reward under first-action law q is exactly

\[
 \sum_i a_i q_i+b-dq_j,
 \tag{R5}
\]

where q_j=r_j=0 when j was not a possible first action. Under the rounded
law r, the first term does not decrease and r_j-q_j<=p_*(P).
The expected reward can therefore decrease by at most d p_*(P).
Since OPT(I)>=b>=d, (R4) follows. For a stopped first request only the
first term is present, so it cannot decrease. Null or empty neighborhoods
and tied second-edge weights are covered by d=0. Applying this to
policies approaching v_U(T), then letting their approximation error tend
to zero, proves the value statement; optimal policies need not exist.
QED.

The result is stronger than rounding a fixed terminal probability vector:
the same prescription handles every observed first request and every
possible second request. It does not claim to round a general online
fractional matching or to extend this error bound to longer horizons.

## R3. Exact worst-task deficiencies

**Theorem R3.** For every standard source P,

\[
 \boxed{\Delta_2^{\mathrm w}(P)=p_*(P),\qquad
 \Delta_2^{\mathrm u}(P)=\tfrac12p_*(P).}
 \tag{R6}
\]

The weighted supremum is unchanged if all positive edge weights must be
rational numbers at most one. The suprema need not be attained by a
single task. In particular, uniform K-point randomness has exactly 1/K
worst-task weighted deficiency and exactly 1/(2K) unweighted deficiency.

*Weighted lower bound.* The upper bound is R2. Suppose p=p_*(P)>0; the
case p=0 is immediate. For any integer m>=2, consider m offline vertices.
The first request has weight 1 to every vertex. The adversary may stop,
or submit a second request adjacent only to some i, of weight m.
Let x be the first-acceptance probability and r_i the probability of
accepting at i. The stopped ratio is x. Each continued input has OPT=m+1
and expected reward m+x-mr_i. Their average normalized reward is
m/(m+1), since sum_i r_i=x. A uniform first choice with x=1 attains that
bound on all continuations. Hence the unrestricted value is m/(m+1).

On a largest source atom the first action is constant almost surely. If
it is rejection, x<=1-p and the stopped input gives value at most 1-p.
If it is acceptance at j, r_j>=p and x<=1, so continuation j gives value
at most 1-mp/(m+1). In both cases

\[
 v_P(T_m)\le1-\frac{mp}{m+1},\qquad
 v_U(T_m)-v_P(T_m)\ge\frac{mp-1}{m+1}\longrightarrow p.
 \tag{R7}
\]

Scaling every edge by 1/m changes no normalized reward and gives positive
rational weights 1/m and 1. This proves the weighted equality including
the weight restriction.

*Exact finite-K witnesses.* If P=U_K and m>=K, a policy rejecting on at
least one seed has stopped ratio at most 1-1/K. A policy accepting on all
seeds has some r_i>=1/K. Choosing K distinct first resources gives

\[
 v_{U_K}(T_m)=1-\frac{m}{K(m+1)},\qquad
 v_U(T_m)-v_{U_K}(T_m)=\frac{m-K}{K(m+1)}.
 \tag{R8}
\]

The all-accept value is greater than 1-1/K, so allowing rejection cannot
improve it. The limit as m grows is 1/K.

*Unweighted upper bound.* With at most two unweighted requests, accepting
the first whenever it has a neighbor, then maximizing the second, weakly
dominates rejecting the first: replacing a rejection adds one edge and
can prevent at most one later edge. Thus both the reference and rounded
policies may always accept the first. If its neighborhood has size zero,
the second is trivial. If that size is one, deterministic acceptance is
optimal on every two-request input: either both can be matched or OPT=1.
If that size is at least two, every nonempty second request has OPT=2.
Apply Lemma R1 to the first-action law (all a_i=1). The collision penalty
in (R5) is at most one, so the normalized loss is at most p/2. A missing
second request or an empty second neighborhood causes no loss. This
holds for every input and proves Delta_2^u(P)<=p/2.

*Unweighted lower bound.* Use m offline vertices, a universal first
request and a possible singleton second request, both unweighted. First
acceptance is weakly dominant as above. The unrestricted value is
1-1/(2m). On the largest atom, some first vertex is selected, so the
source-driven value is at most 1-p/2. Therefore the deficiency is at
least p/2-1/(2m), tending to p/2. This completes the proof. QED.

## R4. Qualitative complete tests do not give uniform quantitative control

The U3 source-order theorem says that the small positive-weight tasks
G(q,beta) qualitatively determine dominance on all finite online tasks.
The next result records the precise limitation of that comparison.

**Corollary R4.** There is no function f(epsilon) tending to zero as
epsilon tends to zero such that

\[
 v_U(T)-v_P(T)\le f(\epsilon)
\]

for every finite unweighted online matching task T whenever
Delta_2^w(P)<=epsilon. In particular, arbitrarily small deficiency even
on the entire class of weighted two-request tasks does not uniformly
control all finite horizons.

*Proof.* Take P_K=U_K. By R3, Delta_2^w(P_K)=1/K. Choose an integer N_K
so large that K^K/N_K tends to zero, for example
N_K=ceil(exp(K^2+K)) for K>=2. PB19's common-input bound yields

\[
 V_{N_K}(P_K)\le\tfrac12+\frac{K^K}{N_K},
\]

whereas the BNW23 finite-support algorithm gives V_{N_K}(U)>=1/2+eta.
Thus the all-input unweighted task at horizon N_K has deficiency at
least eta-o(1), contradicting the proposed f. The substantial long-horizon
inputs and positive-advantage algorithms here are those of PB19 and
BNW23; no new lower-bound construction for general matching is claimed.
QED.

For the restricted rational tests of U4, where beta<=min_i q_i/4, one can
be more explicit. Integer rounding gives
D_q(U_K)<=1+1/(K min_i q_i), so every such test has deficiency at most
1/(4K). For a uniform target on m>K points and beta=1/(4m), its exact
deficiency is 1/(4K)-1/(4m). Consequently the supremum over this
qualitatively complete test family is exactly 1/(4K), while the
long-horizon deficiency in R4 stays bounded away from zero.

## R5. Attribution and scope

Deterministic aggregation of a prescribed source, monotone cumulative
rounding, and maximum-atom error bounds are established tools. In
particular, Kumagai--Hayashi, IEEE Transactions on Information Theory,
DOI 10.1109/TIT.2016.2645223, Lemma 17 and Appendix E of arXiv:1306.4166v5,
provide relevant source-conversion background. No claim of invention is
made for these ingredients.

The claims to compare with prior work are the uniform policy-transfer
statement for every two-request irreversible edge-weighted matching
task, its exact operational deficiencies p_* and p_*/2, and their
contrast with the qualitative completeness and long-horizon behavior.
The key matching-specific fact is (R5): removal of a first resource can
reduce the second request's best reward at only its unique maximizing
vertex. These two-request statements do not apply to edge-weighted models allowing
free disposal. Their extension to three and more requests is proved separately
in Parts II and III.

# Part II. Policy transfer at every fixed horizon

We consider online bipartite matching on an arbitrary finite set of offline vertices, with nonnegative edge weights. Requests arrive sequentially; decisions are irrevocable, matched resources are not released, and rejection is permitted. An oblivious adversary chooses the input without observing the random seed. The input family may carry promises. The algorithm knows the task and an upper bound on the number of requests, but not the future realized input. No computational-efficiency guarantee is imposed. Throughout this module, \(h\) denotes the request upper bound; inputs that stop before \(h\) are included in every per-input guarantee.

Let \(P\) be the algorithm's sole random source, a standard probability space, and write
\[
\alpha=p_*(P)
\]
for its largest atom mass, with \(p_*(P)=0\) when \(P\) is nonatomic. Let \(U_K\) denote the uniform source on \(K\) atoms, and let \(U\) be a standard nonatomic source supplying unrestricted randomness. For a task \(T\), set
\[
v_P(T)=
\sup_{A\text{ using }P}\ 
\inf_{\substack{I\in T\\\operatorname{OPT}(I)>0}}
\frac{\mathbb E_P A(I)}{\operatorname{OPT}(I)}.
\]
Define the worst deficiency among weighted tasks with at most \(h\) requests by
\[
\Delta_h^{\mathrm w}(P)=
\sup_{T:\,|I|\le h\ \text{for all }I\in T}
\bigl(v_U(T)-v_P(T)\bigr).
\]
The supremum permits any finite number of offline vertices and any known promised input family; that family need not itself be finite. For each fixed input, the policy must be measurable as a function of its source sample. The constructions below use fixed labels to order and break ties among finite action sets.

We prove the stronger algorithm-by-algorithm, input-by-input replacement statement: for each algorithm \(A\) using \(U\), there is an algorithm \(B\) using \(P\) such that every permitted input \(I\) satisfies
\[
\mathbb E_P B(I)\ge
\mathbb E_U A(I)-\varepsilon\,\operatorname{OPT}(I).
\tag{FH.0}
\]
No attainment of the unrestricted optimal value is therefore required. If \(\operatorname{OPT}(I)=0\), every feasible reward is zero, so no ratio needs to be defined on that input.

## FH1. A residual-product coupling for a changed first action

**Lemma FH1.** Fix a first request that has already arrived. Its legal actions include rejection, denoted by \(0\). A matching action \(i\) has immediate weight \(a_i\), and \(a_0=0\). Suppose that the first-action law of an algorithm \(A\) using \(U\) is \(q\), and that another first-action law \(r\) satisfies
\[
a\cdot r\ge a\cdot q,
\qquad
(r_j-q_j)_+\le\delta
\quad\text{for every }j.
\tag{FH.1}
\]
There are continuation algorithms \(B_j\), each using unrestricted randomness and conditioned on the actual first action \(j\), that are feasible for the remaining matching task with the actually used vertex \(j\) removed. The combined algorithm \(B^*\), with first-action law \(r\) and these continuations, satisfies
\[
\mathbb E B^*(I)\ge
\mathbb E_U A(I)-\delta\,\operatorname{OPT}(I)
\tag{FH.2}
\]
for every full or prematurely stopped input.

**Proof.** Put
\[
d_i=(q_i-r_i)_+,\qquad
s_j=(r_j-q_j)_+,\qquad
D=\sum_i d_i=\sum_j s_j.
\]
If \(D=0\), use the same first action and continue \(A\) directly. If \(D>0\), couple the virtual first action \(i\) to the actual first action \(j\) by
\[
\gamma_{ij}
=\mathbf1_{\{i=j\}}\min(q_i,r_i)
+\frac{d_i s_j}{D}.
\tag{FH.3}
\]
The positive deficit and surplus supports are disjoint, so the second term adds no diagonal mass. The row sums are \(q_i\), and the column sums are \(r_j\). Given an actual first action \(j\) with \(r_j>0\), choose the virtual action \(i\) with probability \(\gamma_{ij}/r_j\), then run the original algorithm's random continuation conditioned on its first action being \(i\). Execute all virtual continuation matches, except that any later virtual edge to the actually occupied vertex \(j\) is discarded on the actual side. The virtual side continues as though that edge had been matched. When \(j=0\), no additional vertex is disabled.

This continuation is feasible. The virtual matching uses each vertex at most once, and every virtual edge other than one to the actual first vertex \(j\) is feasible on the actual side. When \(i\ne j\), the virtual first vertex \(i\) may be free on the actual side; leaving it unused affects reward but does not invalidate feasibility. The virtual conditional randomization is part of the unrestricted randomness of \(B_j\). It will be replaced by the later recursive construction; this lemma does not yet assert that a finite source implements that conditional randomization.

Fix an input \(I\). Let \(W_j^{(i)}\) be the weight of the edge that the original algorithm later matches to offline vertex \(j\), conditioned on virtual first action \(i\), and let it be zero if there is no such edge. Also set \(W_0^{(i)}=0\). Because vertices cannot be reused, the actual discarded reward is at most this variable. On the diagonal, \(W_i^{(i)}=0\). For each virtual first action \(i\), the continuation edges form a feasible matching in \(I\), so on every realization
\[
\sum_j W_j^{(i)}\le\operatorname{OPT}(I).
\]
Consequently the expected continuation loss is at most
\[
\begin{aligned}
\sum_{i,j}\gamma_{ij}\mathbb E W_j^{(i)}
&=\sum_i\frac{d_i}{D}\sum_j s_j\mathbb E W_j^{(i)}\\
&\le
\delta\sum_i\frac{d_i}{D}\mathbb E\sum_jW_j^{(i)}
\le\delta\,\operatorname{OPT}(I).
\end{aligned}
\]
The first-request expected reward does not decrease by hypothesis, proving (FH.2). If there are no further requests, the loss is zero. The coupling depends only on the observed first request, the algorithm, and the source distribution, not on the future realized input. \(\square\)

The adversary must not observe the actual seed: the argument holds for every fixed input. No effective computation of conditional random kernels over an uncountable future-input family is claimed or needed for the information-theoretic statement.

## FH2. One-step source rounding and coarse conditional sources

**Lemma FH2.** Suppose a finite coarsening of a source has positive block masses \(w_1,\ldots,w_s\), summing to one, with each mass at most \(\rho\). For a finite target action law \(q\) and nonnegative immediate weights \(a\), each coarse source block can be assigned whole to one action, yielding a law \(r\) such that
\[
a\cdot r\ge a\cdot q,
\qquad
r_j-q_j\le\rho.
\tag{FH.4}
\]
If every coarse block has mass at least \(\lambda>0\), each positive action mass satisfies \(r_j\ge\lambda\). If the original source has largest atom mass \(\alpha\), its conditional distribution on the actual-action event \(j\) has largest atom mass at most
\[
\frac{\alpha}{r_j}\le\frac{\alpha}{\lambda}.
\]

**Proof.** Order the actions by nonincreasing weight. Lay out the coarse source blocks in any fixed order on \([0,1]\), leaving every block indivisible. For each target cumulative mass \(Q_j\), let \(R_j\) be the first source-block right endpoint at or above \(Q_j\). Set \(R_0=Q_0=0\) and \(R_m=Q_m=1\), and write \(e_j=R_j-Q_j\). Then \(0\le e_j\le\rho\), with both endpoint errors zero. Assign all source blocks in \((R_{j-1},R_j]\) to action \(j\), allowing an empty interval. Hence
\[
r_j-q_j=e_j-e_{j-1}\le\rho.
\]
Abel summation gives
\[
a\cdot(r-q)
=\sum_{j=1}^{m-1}(a_j-a_{j+1})e_j\ge0.
\]
A nonempty action event contains at least one entire coarse block, proving the mass lower bound. Conditioning divides each original atom mass in the event by \(r_j\); it does not create atoms from the nonatomic component. \(\square\)

For \(U_L\), use its \(L\) equal-mass blocks, giving \(\rho=1/L\). Assigning several coarse blocks to the same action only increases the residual randomness available within that conditional event.

## FH3. A first product bound for any fixed request horizon

**Theorem FH3.** For every integer \(h\ge2\) and every integer \(L\ge1\), any matching algorithm using unrestricted randomness and at most \(h\) requests can be replaced by one using \(U_{L^{h-1}}\), with per-input loss at most
\[
\frac{h-1}{L}\,\operatorname{OPT}(I).
\tag{FH.5}
\]

**Proof.** With one request, taking a maximum-weight edge, or rejecting for zero reward when appropriate, is pointwise at least as good as any randomized algorithm. No randomness is needed. For the induction step, express \(U_{L^{h-1}}\) as a first uniform \(L\)-symbol and \(h-2\) remaining independent uniform \(L\)-symbols. By FH2, the first symbol implements a first-action law \(r\) whose coordinatewise excess over the original law \(q\) is at most \(1/L\), while preserving or increasing the immediate expected reward. Lemma FH1 provides unrestricted-randomness continuations \(B_j\) for each actual first action, with total loss at most \(\operatorname{OPT}(I)/L\).

Conditioned on any actual first action, the unread suffix remains an independent \(U_{L^{h-2}}\) source. Apply the induction hypothesis to its continuation, incurring loss at most \((h-2)/L\) times the optimum of the residual instance. That residual instance removes the used vertex and retains only the remaining requests. Every one of its matchings is also a matching of the full input, so its optimum is at most \(\operatorname{OPT}(I)\). Average over first actions and add the two losses to obtain (FH.5). \(\square\)

In particular, a fixed three-request task cannot retain a constant deficiency against every arbitrarily large finite uniform source. The next result gives a stronger linear rate for three requests.

## FH4. Three requests: transportation rounding for a uniform source

**Theorem FH4.** For every \(K\ge1\), every matching algorithm using unrestricted randomness and at most three requests can be replaced by one using \(U_K\), with per-input normalized loss at most \(3/K\). Thus
\[
\Delta_3^{\mathrm w}(U_K)
\le\min\{1,3/K\}.
\tag{FH.6}
\]

**Proof.** Round the first request using FH2 with source \(U_K\). The resulting first-action law has the form \(r_i=n_i/K\), its immediate expected reward does not decrease, and each coordinate excess is at most \(1/K\). Lemma FH1 provides first-action conditional continuations \(B_i\), with total loss at most \(\operatorname{OPT}(I)/K\) relative to the original algorithm.

Once the actual second request arrives, let \(X_{ij}\) be the joint probability that the actual first action is \(i\) and its unrestricted-randomness continuation \(B_i\) takes second action \(j\). The label \(j=0\) denotes rejection. Illegal second actions have \(X_{ij}=0\), including nonneighbors and the already occupied actual vertex \(j=i\ne0\). The row sums are \(n_i/K\), already integer seed counts divided by \(K\).

Consider the transportation polytope
\[
\begin{gathered}
\sum_jY_{ij}=n_i,\\
\left\lfloor K\sum_iX_{ij}\right\rfloor
\le\sum_iY_{ij}\le
\left\lceil K\sum_iX_{ij}\right\rceil,\\
\lfloor KX_{ij}\rfloor\le Y_{ij}
\le\lceil KX_{ij}\rceil.
\end{gathered}
\tag{FH.7}
\]
The real point \(KX\) is feasible. After subtracting the cell lower bounds, this is a bipartite network-flow polytope with integral upper and lower bounds, so it has an integral optimum. Choose an integral point \(Y\) maximizing the second-request immediate reward \(\sum_{i,j}b_jY_{ij}\). Its objective is at least the objective of the feasible point \(KX\). Within each first-action class \(i\), assign the \(n_i\) seeds already belonging to that class to second actions in counts \(Y_{ij}\). This implements \(Y/K\) online, without a new random symbol. Every illegal cell that was zero in \(X\) has both bounds equal to zero, so an illegal action remains assigned zero mass after rounding.

The second-request expected reward therefore does not decrease. The excess of each second-action marginal is at most \(1/K\), and the excess of each directed cell is at most \(1/K\). The first-action marginal is unchanged. Thus the excess probability that any real vertex \(v\) is occupied after two requests is at most \(1/K\): since a real vertex cannot be used twice, its occupancy probability is the sum of its first- and second-action marginals. For any two distinct real vertices \(u,v\), the probability that both are occupied is \(X_{uv}+X_{vu}\), so its excess is at most \(2/K\).

At the third request, always match a currently available maximum-weight neighbor. For the same two actual preceding actions, this is pointwise at least as good as any randomized terminal action of \(B_i\). List the third request's real neighbors in nonincreasing weight order as \(v_1,v_2,v_3,\ldots\), with weights \(c_1\ge c_2\ge c_3\ge\cdots\ge0\). If there are fewer than three neighbors, pad the list with never-occupied virtual vertices of weight zero. Since the first two requests occupy at most two vertices, the occupied set \(S\) satisfies
\[
\max_{v\notin S}c_v
=c_1
-(c_1-c_2)\mathbf1_{\{v_1\in S\}}
-(c_2-c_3)\mathbf1_{\{\{v_1,v_2\}\subseteq S\}}.
\tag{FH.8}
\]
Using the two probability-excess bounds, the final-request expected loss is at most
\[
\frac{c_1-c_2}{K}
+\frac{2(c_2-c_3)}K
\le\frac{2c_1}{K}
\le\frac{2\,\operatorname{OPT}(I)}K.
\]
Adding the first-action coupling loss \(\operatorname{OPT}(I)/K\) proves the claim. If the input stops after two requests or earlier, the terminal-loss term is absent and the same bound remains valid. \(\square\)

Integrality of bipartite transportation networks is classical. The result here combines integral row counts, cell and column excess control, and the second-order occupancy identity for the last step of a three-request matching task to obtain a per-input replacement guarantee for every randomized algorithm. The constant \(3\) is not claimed to be optimal.

## FH5. Rounding arbitrary atoms under sparse load constraints

**Lemma FH5.** Let there be finitely many source blocks, called jobs and indexed by \(a\), of masses \(w_a\le\alpha\). Each job has finitely many allowed actions, with fractional-choice variables \(x_{aj}\ge0\) satisfying \(\sum_jx_{aj}=1\). Suppose each variable occurs in at most \(d\) load constraints and has coefficient \(w_a\) in every constraint where it occurs. For any linear immediate-reward objective, one can select a single action for each job without decreasing the objective, while changing each load from its original fractional value by at most \(2d\alpha\) in absolute value.

**Proof.** Start at the prescribed fractional point and fix variables already at \(0\) or \(1\). Let \(F\) be the number of variables currently strictly between \(0\) and \(1\). Every job that still has fractional variables has at least two of them: otherwise its sum constraint would force the remaining variable to be integral. The number of active job constraints is therefore at most \(F/2\).

Initially retain all load equalities; they may subsequently be dropped. If an active load constraint contains at most \(2d\) currently fractional variables, drop it. At the moment it is dropped, its load still equals its original load. Each of its remaining variables can subsequently change by at most \(1\), with coefficient at most \(\alpha\); its final error is consequently at most \(2d\alpha\).

If there is no load constraint that can be dropped, each active load contains at least \(2d+1\) fractional variables. The total number of variable-to-active-load incidences is at most \(dF\), so the number of active load constraints is at most
\[
\frac{dF}{2d+1}<\frac F2.
\]
Together with the at most \(F/2\) active job constraints, there are strictly fewer equality constraints than fractional variables. A nonzero direction therefore preserves all active equalities. Choose this direction or its negative so that the linear reward does not decrease, and move until a fractional variable first reaches \(0\) or \(1\). Fix the variables reaching a boundary and continue. Each step either drops a load constraint or decreases the number of fractional variables, so the process terminates after finitely many steps. Job constraints are never dropped; each job therefore chooses exactly one action at termination. The reward never decreases, and every load satisfies the stated error bound. \(\square\)

This is an explicit floating-variable argument. The general sparse-discrepancy rounding mechanism is classical, rather than a new theorem attributed to this matching application.

## FH6. Three requests: a linear largest-atom bound for every standard source

**Theorem FH6.** For any standard source \(P\), every unrestricted-randomness algorithm for a matching task with at most three requests can be replaced by an algorithm using \(P\), with per-input loss at most
\[
9p_*(P)\operatorname{OPT}(I).
\]
Consequently
\[
\Delta_3^{\mathrm w}(P)
\le\min\{1,9p_*(P)\}.
\tag{FH.9}
\]

**Proof.** Write \(\alpha=p_*(P)\). If \(\alpha=0\), the standard nonatomic source \(P\) can measurably simulate the complete standard unrestricted-randomness sample used by the reference algorithm, and the deficiency is zero. This assertion is not limited to finite mixtures of deterministic policies.

Suppose \(\alpha>0\). First coarsen \(P\) into finitely many blocks, each of mass at most \(\alpha\): retain enough individual atoms that the remaining atomic mass is at most \(\alpha\), and merge that atomic tail into one block; partition the nonatomic component into finitely many blocks of mass at most \(\alpha\). The largest positive atom mass is attained. If there are only finitely many atoms, retain them directly. These operations use events of the original source and add no randomness.

Apply FH2 at the first action. Its coordinatewise excess is at most \(\alpha\), and its immediate reward does not decrease. Lemma FH1 loses at most \(\alpha\operatorname{OPT}(I)\) and provides unrestricted-randomness continuation algorithms \(B_i\) for the actual first-action classes.

When the second request arrives, regard each finite source block as a job. If that block was assigned to first action \(i\), give it the second-action distribution of \(B_i\) as its fractional action distribution. Introduce no variable for an illegal action. For every cell \((i,j)\), introduce a load equal to the joint mass of actual first action \(i\) and second action \(j\). Also introduce, for each second action \(j\), its total column load. Every variable occurs in exactly its cell load and its total column load, and hence in at most two load constraints. Applying FH5 with \(d=2\) preserves or increases the second-request reward and bounds the absolute error of every cell and column by \(4\alpha\).

The first-action distribution is unchanged. Thus the excess probability of occupying any real vertex is at most \(4\alpha\), and that of occupying both vertices of any real two-vertex set is at most \(8\alpha\). By (FH.8), the final-request expected loss is at most
\[
4\alpha(c_1-c_2)+8\alpha(c_2-c_3)
\le8\alpha c_1
\le8\alpha\,\operatorname{OPT}(I).
\]
Adding the first coupling loss gives \(9\alpha\operatorname{OPT}(I)\). Every subsequent actual action is deterministic on each original source block, so no additional random source is hidden in the construction. \(\square\)

The exact two-request result
\[
\Delta_2^{\mathrm w}(P)=p_*(P)
\]
and the inclusion of two-request tasks among three-request tasks now give
\[
p_*(P)\le\Delta_3^{\mathrm w}(P)
\le\min\{1,9p_*(P)\},
\qquad
\frac1K\le\Delta_3^{\mathrm w}(U_K)
\le\min\{1,3/K\}.
\tag{FH.10}
\]
The largest-atom order is therefore sharp for three requests; its exact constants remain undetermined. These lower bounds use the two-request theorem and do not constitute a separate three-request lower-bound mechanism.

## FH7. Uniform largest-atom continuity at any fixed request horizon

**Theorem FH7.** For every fixed integer \(h\ge3\) and every standard source \(P\), there is an algorithm-by-algorithm, input-by-input replacement bound implying
\[
\boxed{
\Delta_h^{\mathrm w}(P)
\le
\min\bigl\{1,(5h-6)p_*(P)^{1/(h-2)}\bigr\}.
}
\tag{FH.11}
\]
In particular, for fixed \(h\), the condition \(p_*(P_n)\to0\) implies \(\Delta_h^{\mathrm w}(P_n)\to0\), uniformly over all finite numbers of offline vertices, all known promised input families, and all nonnegative edge weights.

**Proof.** The base case \(h=3\) is FH6, with constant \(9=5h-6\). The nonatomic case holds by direct simulation. Suppose \(h\ge4\), write \(\alpha=p_*(P)>0\), and set
\[
\delta=\alpha^{1/(h-2)}.
\]
If \(\delta>1/4\), the untruncated bound is at least \(4\delta>1\), so the trivial normalized-reward bound suffices. It remains to consider \(\delta\le1/4\). Choose
\[
L=\left\lfloor\frac1{2\delta}\right\rfloor\ge2.
\]
The standard source admits a partition into \(L\) coarse blocks, each of mass between \(1/L-\alpha\) and \(1/L+\alpha\). For a direct construction, lay out all indivisible atoms in order, followed by the nonatomic interval. Round each target cumulative mass \(j/L\) upwards to an atomic right endpoint when it lies in an atom, and cut exactly when it lies in the nonatomic interval. Every cumulative error belongs to \([0,\alpha]\), so each successive coarse-block mass differs from \(1/L\) by at most \(\alpha\). At a limit of atomic cumulative masses, take the corresponding countable union; it is still a measurable event.

Since \(\alpha\le\delta\), \(1/L\ge2\delta\), and \(L\ge1/(4\delta)\), each block has mass at least \(\delta\) and at most \(5\delta\). Apply FH2 using these whole coarse blocks. The first-action expected reward does not decrease, every coordinate excess is at most \(5\delta\), and every nonempty actual first-action event has mass at least \(\delta\). Lemma FH1 produces unrestricted-randomness continuation algorithms with total loss at most \(5\delta\operatorname{OPT}(I)\).

Conditioned on actual first action \(j\), the original source has largest atom mass at most
\[
\frac{\alpha}{r_j}\le\frac{\alpha}{\delta}.
\]
At most \(h-1\) requests remain. The induction hypothesis supplies a conditional continuation replacement with loss at most
\[
\begin{aligned}
\bigl(5(h-1)-6\bigr)
\left(\frac{\alpha}{\delta}\right)^{1/(h-3)}
\operatorname{OPT}_{\mathrm{res}}
&=(5h-11)\delta\,
\operatorname{OPT}_{\mathrm{res}}.
\end{aligned}
\]
Here the conditional source is the same original source restricted to the observed actual-action event. The recursive policies are defined separately on these disjoint events; they require no newly drawn independent source. The residual-instance optimum is at most \(\operatorname{OPT}(I)\). Averaging over actual first actions and adding the first-step loss gives \((5h-6)\delta\operatorname{OPT}(I)\). \(\square\)

### Further uniform-source bounds

Using the three-request bound FH4 as the induction base and repeating the product construction of FH3 gives, for \(h\ge3\),
\[
\Delta_h^{\mathrm w}(U_{L^{h-2}})
\le\min\{1,h/L\}.
\tag{FH.12}
\]
More generally, if \(K=L_1\cdots L_{h-2}\), interpret the uniform seed as independent symbols. Use FH1 and FH2 successively for the first \(h-3\) requests, and FH4 for the final three. Then
\[
\Delta_h^{\mathrm w}(U_K)
\le
\min\left\{1,
\sum_{j=1}^{h-3}\frac1{L_j}
+\frac3{L_{h-2}}\right\}.
\tag{FH.13}
\]
This statement assumes the displayed integral factorization. It does not assume that \(U_K\) exactly simulates an arbitrary smaller uniform source.

For arbitrary \(K\), choose \(L=\lfloor K^{1/(h-2)}\rfloor\). Run the algorithm in (FH.12) only on a subset of \(M=L^{h-2}\) seeds, and run any feasible nonnegative-reward policy on the remaining seeds. This yields
\[
\begin{aligned}
\Delta_h^{\mathrm w}(U_K)
&\le
\min\left\{1,\frac hL+1-\frac{L^{h-2}}K\right\}\\
&\le
\min\left\{1,\frac hL+\frac{h-2}{L+1}\right\}.
\end{aligned}
\tag{FH.14}
\]
The last inequality uses \(K<(L+1)^{h-2}\) and Bernoulli's inequality. If \(K=L^{h-2}\), there is no loss from unused seeds.

## FH8. A necessary and sufficient condition for rich randomness at fixed horizons

**Corollary FH8.** Fix an integer \(h\ge2\), and let \(P_n\) be any sequence of standard sources. Then
\[
\Delta_h^{\mathrm w}(P_n)\longrightarrow0
\quad\Longleftrightarrow\quad
p_*(P_n)\longrightarrow0.
\tag{FH.15}
\]
The same equivalence holds for the worst deficiency \(\Delta_h^{\mathrm u}\) when tasks are restricted to unweighted matching.

**Proof.** Necessity follows by embedding the two-request tasks and using
\[
\Delta_2^{\mathrm w}(P)=p_*(P).
\]
For the unweighted case, use \(\Delta_2^{\mathrm u}(P)=p_*(P)/2\). Sufficiency for \(h=2\) follows from these exact formulas, and for \(h\ge3\) from (FH.11). Restricting to unweighted tasks cannot increase deficiency. \(\square\)

This criterion holds uniformly over all tasks with the fixed horizon. The convergence constants do not depend on the size of the input family, the number of offline resources, or the edge-weight range. For discrete sources, the criterion is equivalent to divergence of min-entropy \(-\log p_*(P_n)\). Divergence of Shannon entropy alone is insufficient: a fixed positive-mass atom can be retained while the remaining mass is divided arbitrarily finely.

## FH9. Scope and remaining quantitative questions

The exact largest-atom deficiency for two requests follows from the two-request module. For three requests, the deficiency has sharp linear order in the largest atom. For every fixed request horizon, the bounds above establish uniform largest-atom continuity independently of the number of offline vertices. All upper bounds hold for each unrestricted-randomness algorithm on every input, rather than only for the optimum of a selected testing family.

The exact constants in \(\Delta_3^{\mathrm w}(P)\) remain unknown; neither \(9\) nor \(3\) is claimed to be optimal. For \(h\ge4\), the optimal largest-atom exponent is also unresolved. The exponent in (FH.11) is a guarantee of this construction, not a lower bound or evidence that a linear bound is impossible.

No polynomial-time implementation is established. The conditional policies, fractional action laws, and rounding objectives may depend on the complete reference algorithm. These are information-theoretic source-replacement results.

The horizon must remain fixed in (FH.15). One cannot let \(h\) grow arbitrarily with task size and infer uniform vanishing deficiency from \(p_*(P_n)\to0\). The prescribed-source spectrum bounds for general online matching provide an obstruction; their persistent large-horizon gaps are consistent with the fixed-horizon results here.

There is no unproved conjecture used by the preceding theorems. A hypothetical constant three-request deficiency against arbitrarily fine uniform or general sources is ruled out by FH4 and FH6. Linear rates at higher horizons remain open and are not counted as established results.

# Part III. Independent capacities and the exact bundle boundary

This part extends the policy-transfer mechanism to online generalized assignment with arbitrary nonnegative resource consumptions. It is a mathematical statement about available randomness and makes no claim of computational efficiency. The generalized-assignment model, network-flow integrality, floating-variable rounding, and standard-space source simulation are established ingredients and are not claimed as new.

## G0. Model, sources, and quantifiers

There is a finite labelled set of resources `V`. Resource `v` has a known finite capacity `C_v>=0`. Request `t`, on arrival, reveals at most one option for each resource `v`; that option has a finite nonnegative reward `a_tv` and a finite nonnegative consumption `d_tv`. The algorithm must either reject the request or assign it to exactly one resource whose remaining capacity is at least `d_tv`. An assignment earns `a_tv` and consumes `d_tv` of that resource. Assignments cannot be reassigned or revoked, and capacity is not released. Several requests may use the same resource, including when some consumptions are zero. There are no coupling constraints between different resources other than the requirement to choose at most one option for each request.

An input contains at most `h` requests and may stop sooner. The input is oblivious to the realized random source. The algorithm knows the task, capacities, and the upper bound `h`, but sees each actual request only on arrival. A task may be any known nonempty family of such inputs; the family need not be finite. Resource counts, rewards, consumptions, and task families may vary in the suprema below. For each fixed input, a policy must be measurable as a function of the source sample. No joint measurability or effective computation as the real input varies is asserted. Every construction is specified from the observed prefix with fixed labels and deterministic selection rules; it does not inspect a future request or enumerate the input family. A zero-probability conditional event may use any fixed legal continuation.

Let `OPT(I)` be the maximum total reward of an offline feasible assignment for input `I`. A subset of the assignments of a feasible solution remains feasible, because consumptions are nonnegative and capacities are independent. In particular, its reward is at most `OPT(I)`.

Let `P` be a standard probability source used once, with no other random input. An algorithm may apply any measurable deterministic function to this source sample and the observed request history. Write `alpha(P)` for the largest positive atom mass, with `alpha(P)=0` if the source is nonatomic. For a source with positive atoms this largest mass is attained. Write `U` for a standard nonatomic source and `U_K` for the uniform source on `K` points. A nonatomic standard source can simulate the entire source sample of a fully randomized measurable policy; this is not restricted to a finite mixture of deterministic policies.

For task `T`, define its source-dependent competitive fraction by

\[
v_P(T)=\sup_{A\text{ driven by }P}\ \inf_{I\in T:\,\mathrm{OPT}(I)>0}
\frac{\mathbb E A(I)}{\mathrm{OPT}(I)}.
\tag{G.1}
\]

Zero-optimum inputs have zero achievable reward and are omitted from the ratio. If a task has no positive-optimum input, set `v_P(T)=1` for every source; such a task contributes zero deficiency. Define

\[
\Delta_h^{\mathrm{GA,w}}(P)=\sup_{T:\,|I|\le h}\{v_U(T)-v_P(T)\},
\tag{G.2}
\]

and let `Delta_h^{GA,u}` use only tasks in which every provided assignment option has reward one. Rejection always has reward zero. These deficiencies lie in `[0,1]`. The source-conversion constructions below give the stronger guarantee that, for every `U`-driven policy `A`, a single `P`-driven policy `B` satisfies

\[
\mathbb E B(I)\ge \mathbb E A(I)-\varepsilon\,\mathrm{OPT}(I)
\quad\text{for every input }I\text{ in its domain}.
\tag{G.3}
\]

Thus no optimal policy or worst input is assumed to attain an extremum.

## G1. Two source-rounding facts

### G1.1. Monotone first-action rounding

For any finite action law `q` and nonnegative immediate rewards `a`, there is a measurable `P`-partition with action masses `r` such that

\[
r_j-q_j\le\alpha(P),\qquad a\cdot r\ge a\cdot q.
\tag{G.4}
\]

To see this, sort actions by nonincreasing immediate reward. Lay the positive atoms of `P` consecutively on an interval, followed by an interval representing the diffuse part. Round each target cumulative action mass upward to the next whole-atom endpoint, cutting exactly inside the diffuse interval. At the atomic accumulation endpoint use the union of all preceding atoms. Each cumulative error `e_j` lies in `[0,alpha]`, and the initial and final errors are zero. Taking differences gives `r_j-q_j=e_j-e_{j-1}<=alpha`, and summation by parts gives

\[
a\cdot(r-q)=\sum_j(a_j-a_{j+1})e_j\ge0.
\]

No atom is split. The same argument applies to any finite coarse partition with block masses at most `rho`, with `rho` in place of `alpha`. If every coarse block has mass at least `lambda`, each nonempty rounded action event has probability at least `lambda`. Conditional on that event, the original source's maximum atom is at most `alpha/lambda`.

### G1.2. Finite coarse sources and balanced coarse partitions

If `alpha>0`, the source can be coarsened into finitely many blocks, each of mass at most `alpha`: keep sufficiently many positive atoms that the remaining atomic tail has total mass at most `alpha`, make that tail one block, and split the diffuse mass into finitely many pieces of mass at most `alpha`. This coarsening loses information but adds none, so a policy using it is a valid `P` policy.

For any integer `L>=1`, a possibly different coarse partition has all block masses in

\[
[1/L-\alpha,\ 1/L+\alpha].
\tag{G.5}
\]

Apply the same upward cumulative rounding to the targets `j/L`. Consecutive cumulative errors differ by at most `alpha`, proving (G.5). Whenever `1/L>alpha`, all these blocks have positive mass.

## G2. Residual coupling for arbitrary remaining horizon

**Lemma G2.** Fix the observed first request. Let `q_i` be the first-action law of a fully randomized policy `A`, where `i=0` denotes rejection. Let `r` be another law on the same legal first actions. Suppose its immediate expected reward is no smaller and

\[
(r_j-q_j)_+\le\delta\quad\text{for every }j.
\tag{G.6}
\]

There are fully randomized continuation policies `B_j`, defined on the actual remaining-capacity instance after first action `j`, such that the policy with first law `r` and these continuations loses at most `delta OPT(I)` relative to `A`, for every subsequent input or stopping prefix.

**Proof.** Set

\[
d_i=(q_i-r_i)_+,\quad s_j=(r_j-q_j)_+,\quad
D=\sum_i d_i=\sum_j s_j.
\]

If `D=0`, use identical first actions and continuations. If `D>0`, couple a virtual first action `i` and actual first action `j` with

\[
\gamma_{ij}=\mathbf1_{i=j}\min(q_i,r_i)+d_i s_j/D.
\tag{G.7}
\]

The marginals are `q` and `r`. The residual term is supported only on `i!=j`, since positive deficits and surpluses have disjoint supports. Given actual action `j` with `r_j>0`, sample virtual action `i` with law `gamma_ij/r_j`, then sample and run the original policy conditional on first action `i`. Zero-probability action events use the arbitrary legal convention in G0.

When `i=j`, the actual and virtual initial remaining-capacity vectors coincide: there is only one first-request option per resource. Copy all future virtual assignments. When `i!=j`, copy all future virtual assignments except those to actual first resource `j`; reject every such request in the actual run, while allowing the virtual run to continue as if its assignment occurred. If `j=0`, no resource needs to be suppressed.

This is feasible. Every resource other than `i,j` has identical initial remaining capacity in the two runs. Actual resource `i` has at least as much capacity as virtual resource `i`, because the actual first action did not consume it and consumptions are nonnegative. All future assignments to the only potentially tighter actual resource `j` have been suppressed. The one-assignment-per-request constraint is retained. This argument allows repeated future use of any resource; it does not rely on unit capacities or on consuming a resource at most once.

Let `W_j^{(i)}` be the total reward of all future assignments to resource `j` in the virtual policy conditional on `i`; put `W_0^{(i)}=0`. For each virtual realization,

\[
\sum_jW_j^{(i)}\le\mathrm{OPT}(I),
\tag{G.8}
\]

because the virtual future assignments, with the first assignment omitted, are a feasible assignment for the original full-capacity input. In diagonal coupling outcomes no reward is suppressed. Thus the expected suppression loss is

\[
\begin{aligned}
\sum_{i\ne j}\frac{d_i s_j}{D}\mathbb E W_j^{(i)}
&\le\delta\sum_i\frac{d_i}{D}\mathbb E\sum_jW_j^{(i)}\\
&\le\delta\,\mathrm{OPT}(I).
\end{aligned}
\tag{G.9}
\]

The immediate expected reward does not decrease, proving the lemma. The intermediate `B_j` may use full randomness; later rounding or recursion implements it using the actual conditional source. This intermediate coupling is not an unrecorded extra coin in the final algorithm. QED.

## G3. Exact two-request deficiencies

**Theorem G3.** For every standard source `P`,

\[
\boxed{\quad
\Delta_2^{\mathrm{GA,w}}(P)=\alpha(P),\qquad
\Delta_2^{\mathrm{GA,u}}(P)=\tfrac12\alpha(P).
\quad}
\tag{G.10}
\]

The weighted equality remains true if every positive reward must be rational and at most one.

**Weighted upper bound.** If a second request arrives, replace its decision under the reference policy by a maximum-reward currently feasible option or rejection. This dominates its continuation on every realization. On the observed first request, round its first-action law by (G.4), including rejection with reward zero.

Fix the second request. Rank only its options feasible at original full capacities. Let the largest reward be `b`. If the largest reward is attained on several resources, changing the capacity of only one resource leaves another maximum-reward option available, so the terminal value does not change. If its unique maximizing resource is `j`, let `b'` be the best reward on a different resource, including rejection, and put

\[
\ell=(b-b')\mathbf1_{\{d_{1j}+d_{2j}>C_j\}}.
\tag{G.11}
\]

When `j` is not a possible first action, set `q_j=r_j=0` and define the displayed indicator arbitrarily. The expected reward under first law `q` is exactly

\[
a_1\cdot q+b-\ell q_j.
\tag{G.12}
\]

Only assigning the first request to that same resource can destroy its second-request feasibility. Under the rounded law, the first term does not decrease and the last term decreases the reward by at most `alpha ell<=alpha OPT(I)`. Ties, zero rewards, and empty feasible second-option sets have zero penalty. If the input stops after the first request, there is no loss.

**Weighted lower bound.** Unit-capacity matching is a special case: take `C_v=1` and consumption one for every option. Use `m` resources; the first request has reward one on every resource, and the adversary may stop or submit a singleton second request of reward `m` on any resource. The full-randomness value is `m/(m+1)`.

On a largest source atom of mass `alpha`, the first action is constant almost surely. If it is rejection, the stopped ratio is at most `1-alpha`. If it is assignment to `j`, continuation `j` has ratio at most `1-m alpha/(m+1)`. Therefore the source value is at most `1-m alpha/(m+1)` and the deficiency is at least `(m alpha-1)/(m+1)`, tending to `alpha`. Scaling all rewards by `1/m` gives positive rational rewards `1/m` and `1` without changing a competitive fraction.

**Unit-reward upper bound.** With at most two requests, accepting a legal first assignment weakly dominates rejecting it: the acceptance earns one and can prevent at most the one remaining assignment. There is no future beyond that second request. Thus a reference policy may be modified to accept whenever the first request has any feasible option.

If the first request has no feasible option, the last request is trivial. If it has exactly one feasible resource, accepting it and then taking any feasible last option is pointwise optimal: whenever that algorithm cannot make two assignments, neither can an offline solution, because the first assignment has no alternative resource. This covers repeated use of the same resource when the two consumptions fit.

If the first request has at least two feasible resources, then any second request having an option feasible at original full capacities has offline optimum two. Indeed, choose one feasible second resource and a different feasible first resource. Rounding the always-accept first law by (G.4) has no immediate loss, because every first reward is one; the final collision/infeasibility penalty is at most `alpha`. Dividing by `OPT=2` bounds the ratio loss by `alpha/2`. A missing or initially infeasible second request has no loss.

**Unit-reward lower bound.** Again use unit-capacity matching: a universal first request and a possible singleton second request, both of reward one. Its full-randomness value is `1-1/(2m)`. Acceptance of the first is weakly dominant; the largest source atom assigns the first request to some resource with probability at least `alpha`, so the source value is at most `1-alpha/2`. The deficiency tends to `alpha/2` as `m` grows. QED.

## G4. A terminal identity when two resources may have changed

Fix the first two observed requests and a legal distribution `X_ij` of their actual action pairs, including rejection `0`. Unlike in matching, `X_vv` may be positive. Its row marginal is `r_v` and its column marginal is `z_v`.

Fix a possible third request. Let `V_3` consist of its options feasible at original full capacity. For each `v` in `V_3`, write

\[
\begin{aligned}
A_v&=\mathbf1_{\{d_{1v}+d_{3v}>C_v\}},\\
B_v&=\mathbf1_{\{d_{2v}+d_{3v}>C_v\}},\\
H_v&=\mathbf1_{\{d_{1v}+d_{2v}+d_{3v}>C_v\}}.
\end{aligned}
\tag{G.13}
\]

For an option missing in the first or second request, its corresponding consumption may be set to zero in this notation: that action's row or column is identically zero, so the choice does not affect any event probability. An option infeasible even at full capacity can similarly never occur and has zero row or column. The flags for such unused terms are harmless. Third-request options infeasible at full capacity are excluded from `V_3` entirely.

Let `F_v` denote the event that resource `v`, initially feasible for the third request, is infeasible after the two actual assignments. Directly splitting into neither, first only, second only, and both assignments to `v` gives

\[
\Pr_X(F_v)=A_v r_v+B_v z_v+(H_v-A_v-B_v)X_{vv}.
\tag{G.14}
\]

Nonnegative consumptions imply `H_v>=A_v` and `H_v>=B_v`, so

\[
H_v-A_v-B_v\in\{-1,0,1\}.
\tag{G.15}
\]

For distinct resources `u,v`, both can become infeasible only if the first two assignments use each once. Consequently,

\[
\Pr_X(F_u\cap F_v)=A_uB_vX_{uv}+A_vB_uX_{vu}.
\tag{G.16}
\]

Now replace `X` by a legal distribution `Y` with the same row marginal, and suppose every cell and every column marginal has absolute error at most `epsilon`. Equations (G.14)--(G.16) imply

\[
\begin{aligned}
|\Pr_Y(F_v)-\Pr_X(F_v)|&\le2\varepsilon,\\
|\Pr_Y(F_u\cap F_v)-\Pr_X(F_u\cap F_v)|&\le2\varepsilon.
\end{aligned}
\tag{G.17}
\]

Absolute, rather than merely one-sided, cell control matters in (G.14), because its diagonal coefficient can be negative.

Rank initially feasible third-request resources by reward `c_1>=c_2>=c_3>=...>=0`. Pad with permanently feasible zero-reward dummy options when fewer than three real options exist. The first two assignments affect the capacities of at most two distinct resources. Therefore terminal greedy reward satisfies the pointwise identity

\[
g=c_1-(c_1-c_2)\mathbf1_{F_{v_1}}
       -(c_2-c_3)\mathbf1_{F_{v_1}\cap F_{v_2}}.
\tag{G.18}
\]

From (G.17), its expected decrease under `X` to `Y` is at most

\[
2\varepsilon(c_1-c_2)+2\varepsilon(c_2-c_3)
=2\varepsilon(c_1-c_3)
\le2\varepsilon\,\mathrm{OPT}(I).
\tag{G.19}
\]

The presence of a feasible dummy is only a notation for rejection at zero reward. It does not add a real assignment option or consume capacity.

## G5. Three-request transfer

**Theorem G5.** Every fully randomized policy for at most three requests has a `U_K` replacement with per-input loss at most `3 OPT/K`, and a `P` replacement with loss at most `9 alpha(P) OPT`. Hence

\[
\begin{aligned}
\Delta_3^{\mathrm{GA,w}}(U_K)&\le\min\{1,3/K\},\\
\Delta_3^{\mathrm{GA,w}}(P)&\le\min\{1,9\alpha(P)\}.
\end{aligned}
\tag{G.20}
\]

The same upper bounds hold for unit-reward tasks.

**Uniform source proof.** Round the first law using `U_K`. Its masses are `r_i=n_i/K`; the first expectation does not decrease, and G2 charges at most `OPT/K`. This produces the fully randomized actual-state continuations `B_i`.

After observing the second request, let `X_ij` be the joint distribution of actual first action `i` and second action `j` under these continuations. Any pair violating the second request's capacity constraint has probability zero; a diagonal pair `(v,v)` is allowed exactly when its two consumptions fit. Rejection is allowed. The row sums are `n_i/K`.

Use a transportation-flow rounding of `KX` that preserves each row sum `n_i`, places every cell between its floor and ceiling, and places every column sum between its floor and ceiling. This polytope contains `KX` and has integral vertices: subtracting integer cell lower bounds leaves a bipartite network flow with integral supplies and integral capacity bounds. Maximize second-request reward over this polytope. An integral optimum has objective at least the fractional objective of `KX`.

Assign the `n_i` existing first-action seeds to second actions in the resulting integer counts. This is an actual deterministic assignment of the same `K` seeds; no additional randomness is used. Illegal cells remain zero because both their bounds are zero. The second reward does not decrease. Cell and column absolute errors in probability are at most `1/K`.

At the last request, replace any continuation by the best currently feasible option. On each real state this dominates the possibly more restrictive virtual continuation. Equation (G.19) gives terminal loss at most `2 OPT/K`; add the initial coupling charge `OPT/K` to obtain `3 OPT/K`. If the input stops earlier, its omitted terminal loss is zero.

**General source proof.** The nonatomic case can simulate the whole reference policy exactly. Otherwise first coarsen `P` to finitely many source blocks, each of mass at most `alpha`, as in G1.2. Round the first action, and apply G2 with charge `alpha OPT`.

At the second request, each source block is an indivisible job. If it was assigned to first action `i`, give it the fractional second-action distribution of `B_i`, omitting illegal options. A variable for source block `a` and second action `j` contributes its source weight `w_a<=alpha` to exactly two loads: the joint-action cell `(i,j)` and the total second-action column `j`.

The following elementary floating-variable argument rounds every job to one action, keeps second-request reward nondecreasing, and changes each load by at most `4alpha`. Maintain each job's exact sum-one equation and initially maintain all load equations. If a maintained load contains at most four fractional variables, drop its equation; its future change is at most four times `alpha`. Otherwise, if `F` fractional variables remain, the number of active job equations is at most `F/2`, because a job with a fractional variable has at least two. Each variable occurs in at most two maintained loads, and each maintained load now contains at least five fractional variables, so there are at most `2F/5< F/2` load equations. The total equality count is strictly less than `F`; a nonzero nullspace direction exists. Choose its sign to make the immediate linear reward nondecreasing and move to the first variable boundary. Fix boundary variables and repeat. The process terminates, preserves every job constraint, never decreases the objective, and gives the claimed load errors.

Apply (G.19) with `epsilon=4alpha` to charge at most `8alpha OPT` for the final request. Together with the initial `alpha OPT` charge this is `9alpha OPT`. The final second decision is constant on each original coarse source block, so it consumes no new randomness. QED.

Since two-request matching already lies inside this allocation class, these upper bounds also give the order-sharp statements

\[
\begin{aligned}
\alpha(P)&\le\Delta_3^{\mathrm{GA,w}}(P)\le\min\{1,9\alpha(P)\},\\
1/K&\le\Delta_3^{\mathrm{GA,w}}(U_K)\le\min\{1,3/K\}.
\end{aligned}
\tag{G.21}
\]

For unit rewards the inherited lower bound is `alpha/2`. Neither `3` nor `9` is claimed to be the best constant.

## G6. Arbitrary fixed horizons

**Theorem G6.** For every fixed integer `h>=3`, every fully randomized policy has a `P` replacement with the uniform per-input error bound

\[
\boxed{\quad
\Delta_h^{\mathrm{GA,w}}(P)
\le\min\{1,(5h-6)\alpha(P)^{1/(h-2)}\}.
\quad}
\tag{G.22}
\]

The same upper bound holds with unit rewards.

**Proof.** The base `h=3` is G5. If `alpha=0`, simulate the entire reference policy from the nonatomic source. For the induction step `h>=4`, put `delta=alpha^{1/(h-2)}`. If `delta>1/4`, the claimed upper bound follows from the trivial deficiency bound one; an arbitrary feasible nonnegative-reward policy also satisfies the corresponding per-policy loss bound.

For `delta<=1/4`, set `L=floor(1/(2delta))`. By G1.2, a coarse source partition has block masses between `1/L-alpha` and `1/L+alpha`. Since `alpha<=delta`, `1/L>=2delta`, and `L>=1/(4delta)`, each block has mass between `delta` and `5delta`.

Round the first action using whole coarse blocks. The immediate reward does not decrease, each coordinate's positive overage is at most `5delta`, and every nonempty actual first-action event has probability at least `delta`. G2 incurs at most `5delta OPT` and supplies a fully randomized continuation on the actual remaining-capacity instance for each such event.

The source conditioned on an actual first action has largest atom at most `alpha/delta`. The instance with its updated capacities and remaining requests is again exactly in the same allocation model, including zero remaining capacities and zero consumptions. Apply the induction hypothesis separately on each action event. The remaining-request optimum is at most the full-instance optimum, and its conditional error is at most

\[
(5h-11)(\alpha/\delta)^{1/(h-3)}\mathrm{OPT}
=(5h-11)\delta\,\mathrm{OPT}.
\]

The source used here is the original sample conditioned on its actual first-action event. The continuation algorithms are defined on these disjoint events; no independent suffix or fresh coin is assumed. Average and add the first charge to obtain `(5h-6)delta OPT`. QED.

The uniform-source product constructions also transfer without change. For `h>=3`,

\[
\Delta_h^{\mathrm{GA,w}}(U_{L^{h-2}})\le\min\{1,h/L\}.
\tag{G.23}
\]

More generally, for an integer factorization `K=L_1...L_{h-2}`,

\[
\Delta_h^{\mathrm{GA,w}}(U_K)
\le\min\left\{1,\sum_{j=1}^{h-3}\frac1{L_j}+\frac3{L_{h-2}}\right\}.
\tag{G.24}
\]

Use each independent leading symbol to round a first action and invoke G2, then use G5 on the final three requests. A continuation feasible for updated independent capacities is feasible for the original input, so each charge is normalized by at most the original `OPT`. For arbitrary `K`, with `L=floor(K^{1/(h-2)})`, restriction to `L^{h-2}` source points and a nonnegative fallback on the remainder gives

\[
\Delta_h^{\mathrm{GA,w}}(U_K)
\le\min\left\{1,\frac hL+1-\frac{L^{h-2}}K\right\}.
\tag{G.25}
\]

These statements do not assume that a uniform `K`-point source exactly simulates every smaller uniform source.

**Corollary G6.1 (fixed-horizon characterization).** For every fixed `h>=2` and any sequence of standard sources `P_n`,

\[
\begin{aligned}
\Delta_h^{\mathrm{GA,w}}(P_n)\longrightarrow0
&\quad\Longleftrightarrow\quad\alpha(P_n)\longrightarrow0,\\
\Delta_h^{\mathrm{GA,u}}(P_n)\longrightarrow0
&\quad\Longleftrightarrow\quad\alpha(P_n)\longrightarrow0.
\end{aligned}
\tag{G.26}
\]

The upper implications use G3 for `h=2` and G6 otherwise. For the converse, the task class contains every two-request matching task, giving lower bounds `alpha` and `alpha/2` respectively. The horizon is fixed in this characterization; it cannot be allowed to grow arbitrarily with `n`.

## G7. Scope and attribution boundaries

- Resource capacities and consumptions can be zero. Zero consumption never makes another option infeasible, so all feasibility flags and coupling arguments remain valid. A zero-capacity resource can still accept any number of zero-consumption requests.
- Repeated use of one resource is explicitly represented by the diagonal action-pair cells. Omitting those cells would invalidate the generalized-assignment proof.
- An absent or initially infeasible option has zero action probability. Such options are excluded from terminal greedy ranking, and arbitrary placeholder consumption values in identically zero terms do not affect the formulas.
- Negative consumptions, resource replenishment, cross-resource capacity constraints, multiple options with different consumptions on the same request-resource pair, reassignment, and free disposal are outside the proved model. The proof uses the stated independent-capacity structure rather than claiming every online packing problem has the same transfer theorem.
- The model and the rounding ingredients are classical. The extension established here is the uniform policy-transfer guarantee, exact two-request operational deficiencies, linear three-request maximum-atom bounds, and fixed-horizon continuity criterion for this capacity-and-consumption model.
- For `h>=4`, the exponent in G6 is a proved upper-bound rate, not a claimed optimal exponent. No efficient procedure for computing the reference conditional distributions is asserted.
- Long-horizon matching obstructions already apply to this larger class because matching is a special case. They are compatible with, and limit the interpretation of, the fixed-horizon characterization above.


## G8. A sharp boundary: one option consuming a bundle of resources

The hypothesis that each request consumes capacity on at most one resource is essential. Consider a different, broader model: each request reveals a finite menu of options; each option has a nonnegative additive reward and a nonnegative resource-consumption vector, which may simultaneously use a bundle of resources. An option is legal when its consumption vector fits the current vector of independent remaining capacities. There is still at most one selected option per request, capacities are not released, and inputs are oblivious. The following is a counterexample for this broader model, not a counterexample to the independent single-resource assignment theorems.

**Proposition G8.** For even `K>=2`, there is a two-request bundle task with `m=K^2` unit-capacity resources and rational rewards at most one such that

\[
v_U(T_K)=\frac K{K+1},\qquad v_{U_K}(T_K)=\frac12.
\tag{G.27}
\]

Thus `alpha(U_K)=1/K->0` while the value gap tends to `1/2`, at the fixed horizon two.

**Proof.** Initially use unscaled rewards. The first request may be assigned to any one of the `m` resources, consuming its unit capacity and earning reward one. The input may stop there. Otherwise, the second request contains just one option: a bundle `S` of exactly `K` resources, consuming one unit of capacity on each and earning reward `M=m`. Every `K`-subset is an allowed continuation. Because `m>K`, the offline optimum of each continued input is `M+1`: choose a first resource outside `S`, then take the bundle.

Let an arbitrary first policy accept with total probability `x` and choose resource `i` with probability `r_i`, where `sum_i r_i=x`. Its stopped ratio is `x`. Its continued ratio for bundle `S` is

\[
\frac{M+x-M\sum_{i\in S}r_i}{M+1}.
\tag{G.28}
\]

Averaging over all `K`-subsets gives the upper bound

\[
f(x)=\frac{m-(K-1)x}{m+1}
\tag{G.29}
\]

on its worst continued ratio. Since `x` increases and `f(x)` decreases, the maximum over `x in [0,1]` of `min(x,f(x))` occurs at

\[
x=f(x)=\frac{m}{m+K}=\frac K{K+1}.
\]

A fully randomized policy attains this: accept with that probability, choose its first resource uniformly conditional on accepting, and take the second bundle whenever feasible. Every continuation then has ratio exactly `f(x)=x`. This proves the stated full-randomness value.

For a `U_K` policy, the accepted first resources have support of size at most `K`, because each of its `K` source atoms chooses one definite first action. An oblivious adversary that knows the policy can choose a `K`-subset `S` containing that entire support, padding it if necessary. This is a fixed input chosen from the policy's law, not from the realized seed. On that continuation `sum_{i in S}r_i=x`, so the worst value is at most

\[
\min\left\{x,g(x)\right\},\qquad
g(x)=\frac{M-(M-1)x}{M+1}.
\tag{G.30}
\]

The continuous maximum of this expression is `1/2`, at `x=1/2`. Because `K` is even, a `U_K` policy can assign half its seeds to accepting at one fixed resource and half to rejecting, then accept the terminal bundle whenever feasible. If the bundle contains that resource, its ratio is exactly `1/2`; if not, the ratio is larger. The stopped ratio is also `1/2`. Thus the source value is exactly `1/2`.

Finally divide every reward by `m`. First reward becomes `1/m` and terminal reward becomes one, all positive rational numbers at most one. Competitive fractions are unchanged. QED.

The residual-coupling proof fails precisely at a geometric step in this broader model. A future bundled option can consume many resources simultaneously, so its reward would be counted in several of the quantities `W_j`. The bound `sum_j W_j<=OPT` used in G2 is then unavailable. The witness above shows that this is a real obstruction to the conclusion, not merely a defect of that proof.

For a fixed even `K`, the same construction with any `m>K` has full-randomness value `m/(m+K)` and `U_K` value `1/2`. Letting `m` tend to infinity shows bundle-model worst-task deficiency at least `1/2`. Conversely, a fair source bit can choose between taking only a best first option and taking only a best last option. If their individual full-capacity rewards are `F` and `L`, then `F+L>=OPT`; this policy has expected reward at least `OPT/2`, including stopped inputs. Hence the weighted bundle-model worst-task deficiency of `U_K` is **exactly** `1/2` for every even `K`.

## G9. Exact two-request deficiency in the broader bundle model

The boundary can be characterized for every standard source, not only uniform finite sources. This section concerns only the broader vector-consumption/bundle model of G8. It does not change the single-resource model or the notation of G0--G7.

Let the positive atom masses of `P` be `p_1,p_2,...`, with total mass `A`; write `c=1-A` for diffuse mass. Define

\[
\mathcal S(P)=\left\{\sum_{i\in J}p_i:J\subseteq\mathbb N\right\},\qquad
b(P)=\max_{a\in\mathcal S(P)}\min\{a,A-a\}.
\tag{G.31}
\]

For finitely many atoms the same definition uses their finite index set; for no atoms put `b(P)=0`. The subset-sum set is compact: the map from the countable product of two-point spaces to the sum is continuous in the product topology because the total mass is summable. Thus the maximum in (G.31) is attained. Equivalently,

\[
b(P)=A/2-\min_{a\in\mathcal S(P)}|a-A/2|.
\tag{G.32}
\]

Let `Delta_2^{bundle,w}` and `Delta_2^{bundle,u}` denote the corresponding worst-task deficiencies, with finite resource sets and arbitrary known input families as before.

**Theorem G9.** In the two-request bundle model,

\[
\boxed{\quad
\Delta_2^{\mathrm{bundle,w}}(P)=A-b(P),\qquad
\Delta_2^{\mathrm{bundle,u}}(P)=A/2.
\quad}
\tag{G.33}
\]

The weighted formula remains true with positive rewards restricted to rational numbers at most one. In particular,

\[
\Delta_2^{\mathrm{bundle,w}}(U_K)=\frac{\lceil K/2\rceil}{K},\qquad
\Delta_2^{\mathrm{bundle,u}}(U_K)=\frac12.
\tag{G.34}
\]

**Weighted upper bound.** Fix any fully randomized reference policy. On the diffuse source component, of total mass `c`, simulate its entire random sample and run it. Partition the atoms into two collections of masses `a` and `A-a` attaining `b(P)`. On one collection, take a maximum-reward feasible first option and reject any second request. On the other, reject the first and take a maximum-reward feasible second option if it appears. These are deterministic policies once their source branch has been chosen.

For each fixed input, let `F` and `L` be the maximum rewards individually available from the first and second request at original full capacities, setting `L=0` on a stopped input. Any feasible two-request offline solution has reward at most `F+L`. Therefore the resulting source policy has expected reward at least

\[
c\,\mathbb E\mathrm{Ref}+aF+(A-a)L
\ge c\,\mathbb E\mathrm{Ref}+b(P)(F+L)
\ge c\,\mathbb E\mathrm{Ref}+b(P)\mathrm{OPT}.
\]

Since `E Ref<=OPT`, its loss relative to the reference is at most `[A-b(P)]OPT`. This proves the upper bound without assuming an optimal reference is attained.

**Weighted lower bound.** Use `m>n` unit-capacity resources. The first request has a unit-reward singleton option on every resource; the input may stop. Its possible continuation is one bundle of any `n` resources, with reward `M=m`. As in the mean calculation of G8, this task has full-randomness value

\[
v_U(T_{m,n})=\frac{m}{m+n}.
\tag{G.35}
\]

Enumerate the source atoms, and let `tau_n=sum_{i>n}p_i`. If there are finitely many atoms, include all of them once `n` is sufficiently large and set `tau_n=0`. Consider any source policy for this task. Its accepted atomic mass is some `a in S(P)`, because each atom's first action is constant almost surely. Its accepted diffuse mass is at most `c`, so its stopped ratio is at most `a+c`.

The first `n` atoms choose at most `n` accepted resource labels. Choose a bundle containing all those labels and pad to size `n`. The bundle-blocking probability is at least `a-tau_n`; any diffuse collisions only increase it. If `x` is total acceptance probability, the continued ratio is at most

\[
\frac{m(1-a+\tau_n)+x}{m+1}
\le1-a+\tau_n+\frac1{m+1}.
\tag{G.36}
\]

Consequently, uniformly over all source policies,

\[
\begin{aligned}
v_P(T_{m,n})
&\le\sup_{a\in\mathcal S(P)}
\min\{a+c,1-a+\tau_n+1/(m+1)\}\\
&\le c+b(P)+\tau_n+1/(m+1),
\end{aligned}
\tag{G.37}
\]

because `min(a+c,1-a)=c+min(a,A-a)`. Choose `n` so that the atomic tail tends to zero, and choose `m` much larger than `n`, for example `m>=n^2+1`. Then (G.35) tends to one, while (G.37) gives a limiting gap at least

\[
1-c-b(P)=A-b(P).
\]

For a finite atomic source one may instead keep `n` large enough to contain all atoms and send `m` to infinity. The atomless case has the trivial lower bound zero. Rescale the two rewards by `1/m` to enforce the stated rational reward restriction. This matches the upper bound.

**Unit-reward upper bound.** On the diffuse component, again simulate the reference. On every atomic source outcome, use the deterministic policy that accepts any feasible first option, then accepts any feasible second option. If the first request has a feasible option, this obtains at least one while `OPT<=2`; if it does not, the last decision is optimal. Thus its reward is at least `OPT/2` on every input. The combined source policy has expected reward at least

\[
c\,\mathbb E\mathrm{Ref}+(A/2)\mathrm{OPT},
\]

and hence loses at most `(A/2)OPT` relative to the reference.

**Unit-reward lower bound.** Use the same `m`-resource, `n`-bundle task, now with reward one for both requests. Each continued input has `OPT=2`. If the first acceptance probability is `x`, averaging the continued ratio over all `n`-subsets gives

\[
\frac{1+(1-n/m)x}{2}.
\]

This is increasing in `x`. Always accepting a uniformly selected first resource attains

\[
v_U(T_{m,n}^{\mathrm u})=1-\frac n{2m}.
\tag{G.38}
\]

For an arbitrary source policy, let its atomic accepted mass be `a` and its diffuse accepted mass be `d<=c`. Choose a bundle covering the accepted labels of the first `n` atoms. Its blocking mass is at least `a-tau_n`, so its continued ratio is at most

\[
\frac{1+(a+d)-(a-\tau_n)}2
\le\frac{1+c+\tau_n}2
=1-\frac A2+\frac{\tau_n}2.
\tag{G.39}
\]

This bound does not require the source policy to accept the first request. Take `tau_n->0` and `n/m->0` as above. Comparing (G.38) and (G.39) proves a gap at least `A/2`. QED.

Thus, for a sequence of sources in the broader bundle model, two-request weighted or unit-reward deficiencies tend to zero **if and only if their total atomic masses tend to zero**. Indeed, `A/2<=A-b(P)<=A`, and the unit-reward deficiency is exactly `A/2`. This differs from the maximum-single-atom criterion in the single-resource allocation model. The formulas identify the mathematical boundary; they do not attribute the generalized-assignment model, arbitrary-bundle model, or elementary balanced partition statistic to this work.

The lower-bound tasks in G8--G9 allow the number of resources in one bundle to grow. No claim is made here about the optimal deficiency formula under a fixed bound on bundle width; that is a distinct restriction on the broader model.

# Part IV. Complete source comparison and joint allocations

Exact deterministic source simulation is classical. The structural statement in this part is its complete operational realization within the restricted two-request matching family below.

## 1. Model and conventions

A standard random source is a standard probability space, considered modulo null sets. Write its positive atom masses as `p_i`, with total `A`, and its nonatomic mass as `c=1-A`. Finite, countably infinite, empty atom lists, and mixed sources are permitted. A policy is a measurable deterministic function of this source and the revealed input. No extra coin is available. The adversary fixes the input independently of the source.

For a finite adversarial online task `G`, let `v_P(G)` be its best worst-input normalized expected reward using source `P`. In the matching tasks below the normalization is the input's offline optimum, which is positive. Policies may depend on the full revealed history; no threshold, memory, running-time, or finite-bit restriction is imposed.

Given a positive probability vector `q=(q_1,...,q_m)`, `m>=2`, set

\[
\mathcal A_m(P)=\{(P(E_1),\ldots,P(E_m)):(E_i)_{i=1}^m\text{ is a measurable partition}\},
\qquad
D_q(P)=\min_{r\in\mathcal A_m(P)}\max_i\frac{r_i}{q_i}.
\tag{U1}
\]

The minimum is attained. Indeed an attainable vector has the form

\[
r_j=\sum_{i:f(i)=j}p_i+c_j,\quad f:\mathbb N\to[m],\quad c_j\ge0,\quad\sum_jc_j=c.
\tag{U2}
\]

Given a sequence of such representations, take successive subsequences on which the assignment of atom 1, then atom 2, and so on is constant, and a convergent subsequence of the finite diffuse-mass vector. Uniform control by the atom-mass tail makes the resulting diagonal load vector a limit in (U2). Thus `A_m(P)` is compact, although generally nonconvex. All claims below use this attained, potentially nonconvex feasible set; it is not replaced by its convex hull.

## 2. Any target law is forced by two requests

Fix `0< beta< min_i q_i/2`. Construct an edge-weighted online bipartite matching task `G(q,beta)` on `m` offline vertices, each of unit capacity:

* The first online vertex is adjacent to every offline vertex, with every edge of weight 1.
* The adversary may stop after this request. Otherwise it chooses a label `i` and presents one more vertex whose only edge is to offline vertex `i`, of weight

\[
M_i=\frac{\beta}{q_i-\beta}\in(0,1).
\tag{U3}
\]

The family of permitted inputs and weights is known; the choice of second label and stopping time is not known before the first action. Equivalently one can restrict to exactly two requests, since the one-request prefix imposes no tighter condition on the resulting optimum. There is no hidden random arrival distribution.

**Theorem U1 (exact source value and a uniquely forced law).** For every standard source,

\[
v_P(G(q,\beta))=1-\beta D_q(P),
\qquad
R_P(G(q,\beta))=\frac1{1-\beta D_q(P)}.
\tag{U4}
\]

The unrestricted optimum is `1-beta`, and attaining it is equivalent to being able to generate exactly `q` as a deterministic measurable function of `P`. Among initial action laws the unrestricted optimum is unique.

**Proof.** Rejecting the first request is dominated for every fixed source outcome and every allowed input by assigning it to any fixed offline vertex `j`. On a one-request input, the replacement gives 1 instead of 0. On a two-request input of type `i!=j`, it gives `1+M_i`, at least the original reward `M_i`; for `i=j`, it gives 1, strictly exceeding `M_i` by (U3). After the first action, matching the second request whenever its neighbor is free is also pointwise optimal. These replacements use no randomness and are compatible across all inputs. Hence all policies can be reduced without loss to an initial measurable choice `J` with law `r in A_m(P)`.

For a two-request input of type `i`, the offline optimum is `1+M_i`: because `m>=2`, it assigns the first request to another resource and the second to `i`. The online reward is `1+M_i` unless `J=i`, when it is 1. Therefore

\[
\frac{\mathbb E\mathrm{ALG}}{\mathrm{OPT}}=1-\frac{M_i}{1+M_i}r_i
=1-\beta\frac{r_i}{q_i}.
\tag{U5}
\]

The one-request ratio is 1. Minimizing over the adversarial label and maximizing over attainable laws proves (U4), with attainment following from compactness. The denominator is positive: every `r_i<=1` and `beta/q_i<1/2`.

For every probability vector `r`, `max_i r_i/q_i>=1`, and equality holds only when `r=q`. A nonatomic source realizes `q`; hence the unrestricted value is `1-beta`. This also proves the exact-attainment and uniqueness assertions. No optimality of a restricted policy class was assumed. QED.

This family has genuine coupled capacities: the initial resource use removes a future edge, and the adversary tests all resources simultaneously. Its feasible source object is a probability-partition set that may be nonconvex, rather than the scalar first-acceptance product of the knapsack law in Part VII.

## 3. Exact atomic-plus-diffuse characterization

**Theorem U2 (source defect as indivisible load allocation).** If `P` has atom masses `p_i` and diffuse mass `c`, then

\[
D_q(P)=\max\left\{1,\ \min_{f:\{i:p_i>0\}\to[m]}
\max_j\frac{\sum_{i:f(i)=j}p_i}{q_j}\right\}.
\tag{U6}
\]

The minimum is attained, including for countably many atoms. In particular `P` generates `q` exactly if and only if the source atoms can be assigned whole to `m` bins of capacities `q_j` without overflow.

**Proof.** Fix an atomic assignment with bin loads `a_j`, total `A`. A diffuse allocation `c_j` makes `a_j+c_j<=tq_j` and `sum c_j=1-A` if and only if every `a_j<=tq_j` and

\[
\sum_j(tq_j-a_j)=t-A\ge1-A,
\]

that is, `t>=1`. Necessity is immediate; sufficiency follows by filling these finitely many nonnegative residual capacities until mass `1-A` has been placed. The nonatomic part permits exactly those allocations. Minimizing over atomic assignments proves (U6). Compactness uses the same diagonal argument as (U2), with uniform atom-tail control. QED.

### Consequences with precise scope

1. For `N` equal atoms and uniform `q` on `m` labels,

\[
D_q(P)=\frac{m\lceil N/m\rceil}{N}.
\tag{U7}
\]

The lower bound is the pigeonhole principle and balanced bins achieve it. Exact unrestricted matching performance holds exactly when `m` divides `N`. In particular, any fixed number of fair bits fails to realize the unrestricted optimum when `m=3`, even though the competitive gap tends to zero as more bits become available.

2. Deciding exact unrestricted attainment is weakly NP-complete for two resources and finitely many rational source atoms: with `q=(1/2,1/2)` it is PARTITION. It is strongly NP-complete when the number of resources varies: given a 3-PARTITION instance of `3m` positive integers `a_i` summing to `mB`, with `B/4< a_i< B/2`, use source masses `a_i/(mB)` and uniform target `q_i=1/m`. Exact attainment is precisely the requested equal-sum partition. Both reductions can use `M_i=1/3`, so the matching task itself has only two requests and these fixed edge weights. Membership in NP follows from the atomic assignment certificate. The computational hardness is in the prescribed source, not in the unconstrained two-request matching problem.

3. More Shannon or Rényi entropy does not imply universal superiority. The binary sources `P=(3/5,2/5)` and `Q=(1/2,1/2)` cannot deterministically simulate one another. Task `G(P,beta)` is optimized exactly by `P` and strictly less well by `Q`; task `G(Q,beta)` reverses this relation. Source `Q` has strictly greater Shannon entropy and greater every positive-order Rényi entropy, yet it loses one of these tasks. The full atom multiset of course determines the source; the assertion concerns scalar entropy order, not an impossibility of recovering a finite distribution from all its moments.

4. If a primitive standard source has positive diffuse mass, its `n`-fold product has total atomic mass `A^n`. Every fixed finite target law `q` is exactly simulable once `A^n<=max_j q_j`: put all atoms in a largest target bin and use the diffuse part to fill the remaining target masses. This is a sufficient finite-attainment condition, not asserted to be necessary. A purely discrete source need not ever attain a target, as the fair-bits/three-label example shows.

## 4. A complete comparison theorem for all online tasks

Write `P -> Q` when a deterministic measurable function of `P` has distribution `Q`; no auxiliary randomization is supplied. This is exact deterministic source simulation, not Blackwell comparison with freely randomized garbling.

**Theorem U3 (two-request matching is simulation-complete).** For arbitrary standard probability sources `P` and `Q`, the following are equivalent:

1. `P -> Q`.
2. For every finite online decision task with source-independent adversarial inputs, measurable deterministic policies, and bounded reward, `v_P(G)>=v_Q(G)`.
3. The inequality in 2 holds for every two-request matching task `G(q,beta)` of Section 2.
4. Every finite probability law obtainable as a deterministic function of `Q` is obtainable as a deterministic function of `P`.

If the sources are not in this deterministic simulation order, a finite two-request matching task witnesses a strictly positive performance gap. Thus checking arbitrary time horizons and arbitrary irreversible online constraints does not enlarge the qualitative comparison order already witnessed by this small task family.

**Proof.** If `P -> Q`, compose a `Q`-policy with the simulator before processing the input. The complete policy trajectory has exactly its original distribution on each fixed input; its feasibility and reward are unchanged. This proves 1 implies 2 without any compactness or attainment assumption for the general online task. Assertion 2 trivially implies 3.

Suppose 3 holds, and let a finite nondegenerate law `q` be obtainable from `Q`. Source `Q` then attains `1-beta` on `G(q,beta)`. Theorem U1 and assertion 3 force `D_q(P)=1`, so `q` is obtainable from `P`. Degenerate one-point laws are always obtainable. This proves 4.

It remains to show that all finite output laws suffice for a general standard target. Let the atom masses of `P` be `p_i` and those of `Q` be `q_j`, each listed nonincreasingly, padding a finite list by zeros for indexing only. We first prove the exact criterion

\[
P\to Q
\quad\Longleftrightarrow\quad
\text{there exists an assignment }f:\{i:p_i>0\}\to\{j:q_j>0\}
\text{ with }\sum_{i:f(i)=j}p_i\le q_j\text{ for every }j.
\tag{U8}
\]

For necessity, a measurable function from a positive atom into a standard Borel space is almost surely constant on that atom. Its image is a positive atom of `Q`, and all source atoms sent there have combined mass at most `q_j`. For sufficiency, send each source atom according to the displayed assignment. The remaining target measure has nonnegative atomic masses `q_j-sum_{f(i)=j}p_i` and the original nonatomic component of `Q`; its total mass is exactly `1-sum_i p_i`, the nonatomic mass of `P`. A standard nonatomic probability space can realize any prescribed standard probability law, so it realizes this residual measure. One explicit construction uses a uniform random variable on the nonatomic source component, a Borel coding of the target, and the inverse distribution function. This establishes (U8).

Assume assertion 4. For each `n`, isolate the first `n` positive target atoms as individual partition cells. Let

\[
\delta_n=\max\{q_{n+1},1/n\}\longrightarrow0.
\]

Partition the residual target measure into finitely many cells, each of mass at most `2 delta_n`: all its atoms have mass at most `delta_n`; greedily collect them into groups of mass between `delta_n` and `2 delta_n`, leaving at most one smaller final group, and split the diffuse part into finitely many pieces of mass at most `delta_n`. The possible case of an infinite remaining atom list with total at most `delta_n` is just one final group. This is a finite partition of `Q`, so by assertion 4 its vector of cell masses is exactly obtainable from `P`.

Fix any source atom `p_i>0`. For every sufficiently large `n`, residual cells are smaller than `p_i`; that atom must therefore be mapped into one of the individually isolated target atoms with `q_j>=p_i`. There are only finitely many such target atoms. Extract a subsequence on which the image of source atom 1 stabilizes, then of atom 2, and so on. The diagonal limit defines `f(i)`. For every fixed finite collection of source atoms and every target atom `j`, the total mass assigned to `j` remains at most `q_j`, since this was true in all sufficiently late finite partitions. Increasing the finite collection gives

\[
\sum_{i:f(i)=j}p_i\le q_j.
\]

This is (U8), hence 1 follows. If `P` is entirely nonatomic the empty assignment already proves 1; if `Q` has no atoms but `P` has one, the finite partitions with vanishing maximum cell immediately contradict assertion 4. Thus these boundary cases are also covered.

Finally, if `P` does not simulate `Q`, the proven equivalence gives some finite output law `q` of `Q` which `P` cannot generate. Compactness of `A_m(P)` implies its attained `D_q(P)>1`, rather than merely an unattained infimum of 1. Equation (U4) then gives the strict gap `beta(D_q(P)-1)`. QED.

**Corollary U4 (rational, bounded-weight witnesses suffice).** Assertion 3 of U3 remains equivalent to all the others if it is restricted to rational positive edge weights, with the first weights equal to 1 and every second weight at most `1/3`. Hence the comparison theorem does not require exact real-valued probability data as part of its online inputs.

**Proof.** If a finite target law `q` separates the sources with `D_q(P)=D>1` and `D_q(Q)=1`, choose `0< eta<(D-1)/(D+1)`. Approximate `q` by a positive rational probability vector `q'` satisfying `(1-eta)q_i<=q'_i<=(1+eta)q_i` for every `i`. For every source `S`, direct comparison in (U1) gives

\[
\frac{D_q(S)}{1+\eta}\le D_{q'}(S)\le\frac{D_q(S)}{1-\eta}.
\tag{U9}
\]

Thus `D_{q'}(P)>=D/(1+eta)>1/(1-eta)>=D_{q'}(Q)`. Choose a positive rational `beta<=min_i q'_i/4`. Formula (U3) then has rational weights `M_i<=1/3`. By (U4), this rational task retains a strictly positive gap, at least

\[
\beta\left(\frac D{1+\eta}-\frac1{1-\eta}\right)>0.
\tag{U10}
\]

The converse direction follows by simulation as before. QED.

### A finite obstruction interpretation

For each source atom `p_i`, only finitely many target atoms can hold it. The product of these finite assignment sets is compact. If no assignment satisfies all target capacities, finitely many source atoms and capacity tests already witness infeasibility. Refining the rest of `Q` into cells smaller than those source atoms converts this finite obstruction into the matching test in U3. This explains why infinite atom lists or a diffuse component do not require an infinite online input to separate the sources.

### Mutual comparison

Two standard sources are equivalent for all these online tasks if and only if they have the same multiset of positive atom masses and the same nonatomic mass. To check the nontrivial direction, (U8) in both directions gives equality of total atomic mass. No diffuse mass is then used to fill atom deficits in either simulation, so the atomic distributions are coarsenings of one another. Grouping probabilities can only increase every ordered top-`k` partial sum; the two directions force equality of all such sums and hence of every ordered atom. The converse is a measure-preserving isomorphism modulo null sets.

## 5. Multiple irreversible allocations test the whole joint source law

The previous two-request realization selects a single resource. A second construction shows how the same complete law test can arise from multiple physically distinct allocations whose marginal distributions are insufficient.

Fix a finite integer `k>=1` and finite disjoint resource blocks `B_t`, each with `m_t>=2` unit-capacity vertices. Let

\[
\mathcal W=\prod_{t=1}^k[m_t]
\]

and let `q=(q_w)_{w in W}` be a positive probability law on words. Choose

\[
0<\beta<\frac{\min_w q_w}{k+1}.
\tag{U11}
\]

The first `k` online requests are deterministic and identical for all allowed inputs. Request `t` is adjacent to every resource in block `B_t`, with all edge weights 1. A terminal request, chosen by the oblivious adversary to have type `w`, has one neighbor in each block, namely resource `w_t` of block `B_t`. All its `k` edges have the same weight

\[
M_w=\frac{k\beta}{q_w-\beta}\in(0,1).
\tag{U12}
\]

The adversary may also stop at a nonempty prefix of the first `k` requests. There is no arrival or type dependence on the source realization or on the algorithm's actions. Only the terminal request couples the otherwise disjoint capacities. Denote this task by `G_k(q,beta)`.

**Theorem U5 (joint-law realization by `k` irreversible allocations).** For every standard source `P`,

\[
v_P(G_k(q,\beta))=1-\beta D_q(P),
\tag{U13}
\]

where `D_q` uses the full word alphabet `W`, not the individual coordinate alphabets. The unrestricted value is `1-beta`; exact attainment requires and is equivalent to a deterministic realization of the entire joint law `q`. The construction uses `sum_t m_t` offline resources and `k+1` online requests; the number of possible terminal types is `prod_t m_t` and is not claimed to have a smaller encoding.

**Proof.** We first justify accepting every one of the first `k` requests without assuming a special policy class. Simulate any original policy virtually, using the same source. If that policy accepts an initial request, keep its choice. If it rejects, assign the real request to any fixed vertex in its own block. The blocks are disjoint and no other initial request uses this block, so these replacements cannot interfere with the virtual choices of later initial requests. The virtual policy may retain its own original action history; this is deterministic computation and does not consume a coin.

On a stopped initial prefix, each replacement increases the reward by 1. On a full terminal input, let `r` be the number of replaced rejections. The new policy's initial reward is increased by `r`; greedily matching the terminal request whenever possible can lose at most `M_w` relative to the original terminal decision. If `r>=1`, its total improvement is at least `r-M_w>0` by (U12). If `r=0`, its initial actions are unchanged and the greedy terminal action is weakly better. Thus the transformed policy weakly dominates the original simultaneously on every input and uses the same prescribed source. We may restrict without loss to policies accepting all first `k` requests and greedily matching the terminal request.

Let `J_t` be the chosen resource label in block `t`, and `J=(J_1,...,J_k)` its joint word, with law `r`. Since the initial request sequence is fixed and the source is available to the policy, `r` lies in `A_|W|(P)`. Conversely any measurable map from `P` to a word is implemented by taking its coordinates sequentially; every such choice is feasible before the terminal request.

On terminal type `w`, every one of its neighbors is occupied if and only if `J=w`. Therefore its best terminal reward is `M_w` exactly on the event `J!=w` and zero on `J=w`. The offline optimum is `k+M_w`: it chooses, in at least one block, a first-request resource different from `w_t`, possible because `m_t>=2`, and matches the terminal request to the thus-free neighbor in that block. It obtains all `k` initial edges plus the terminal one, which is the maximum possible total reward. Consequently

\[
\frac{\mathbb E\mathrm{ALG}}{\mathrm{OPT}}
=\frac{k+M_w(1-r_w)}{k+M_w}
=1-\beta\frac{r_w}{q_w}.
\tag{U14}
\]

All stopped-prefix ratios are 1. Optimizing the minimum of (U14) over terminal types gives (U13); compactness, exact attainment and the unique unrestricted joint law follow as in U1. QED.

### A two-allocation example with identical one-coordinate marginals

Take `k=2`, binary blocks, and uniform `q` on the four words. Independent uniform choices have word probabilities `1/4` and give value `1-beta`. Reusing the same fair bit in both blocks gives `J=(0,0)` or `(1,1)`, each with probability `1/2`. Both individual allocations are still uniformly distributed, but the terminal obstruction has worst probability `1/2` and the value is `1-2 beta`. These are also the respective source-optimal values for a four-atom uniform source and a two-atom uniform source: no map of two equal atoms can spread its mass over four words more finely than `1/2`, and the shared-bit map attains that lower bound. This distinguishes source-optimal values, rather than merely comparing a good implementation with an avoidably poor implementation under one rich source.

### All proper coordinate marginals can agree while the obstruction doubles

Take `k>=2`, binary blocks and uniform `q` on `2^k` words. Compare the uniform full-word law with the uniform law on the `2^{k-1}` even-parity words. Every projection to at most `k-1` coordinates is uniform under both laws: prescribing such a projection leaves `2^{k-|S|-1}` parity completions when `|S|<=k-1`. Yet the largest full-word mass is `2^{-k}` in the first law and `2^{-(k-1)}` in the second. Equation (U14) gives values `1-beta` and `1-2 beta`. With respectively `2^k` and `2^{k-1}` equal source atoms these values are exact source optima, by the largest attainable atom bound and the explicit maps. Thus even the complete collection of proper coordinate marginals is insufficient to determine performance on this coupled online instance.

No novelty is claimed for the existence of parity-based higher-order dependence. The result is its exact, all-policy-optimal operational realization through irreversible matching allocations and a source-independent terminal request. The proof uses a genuinely joint event and cannot replace `r_w` by products of one-coordinate marginals without an additional, generally false independence assumption.

## 6. Literature boundary and current evidence

The following source families must be credited rather than redescribed as new:

* Deterministic simulation from a prescribed source and source-constrained zero-sum maxmin are established questions. Valizadeh and Gohari, *Playing games with bounded entropy*, Games and Economic Behavior 115 (2019), 363–380, DOI `10.1016/j.geb.2019.03.013`, studies actions generated deterministically from a random source and repeated-game limits. This comparison uses the publisher abstract.
* Valizadeh and Gohari, *Simulation of a Random Variable and its Application to Game Theory*, Mathematics of Operations Research 46(2) (2021), 452–470, DOI `10.1287/moor.2020.1067`, gives source simulation with side information and total-variation/Rényi bounds. The official publisher metadata/abstract and institutional description were retrieved. These materials establish the existence and stated scope of the prior source-simulation theory; the full proof is not used here.
* Part VII credits Kumagai–Hayashi's general second-order source conversion and smooth-entropy backgrounds. U3 does not claim to invent deterministic source simulation, exact partition feasibility, diagonal compactness, or entropy nonmonotonicity under constrained actions.
* Kovačević, Stanojević and Šenk, *On the Entropy of Couplings*, Information and Computation 242 (2015), 369–382, DOI `10.1016/j.ic.2015.04.003`, Theorem 3.4 and Remark 3.5 in arXiv:1303.3235v2, already establish subset-sum and 3-PARTITION hardness for exact deterministic source simulation. The complexity observations in this module are online-matching realizations of that existing obstruction; the underlying source-conversion complexity is not new.
* The mathematical contribution is the positive-weight, two-request online-matching realization (U3), together with the exact standard-source formula (U4)–(U6). The complete unrestricted online-task comparison is proved by reduction to this small coupled-capacity family.

Retrieved primary URLs:

1. https://www.sciencedirect.com/science/article/pii/S089982561930048X
2. https://pubsonline.informs.org/doi/abs/10.1287/moor.2020.1067
3. https://research.cuhk.edu.hk/en/publications/simulation-of-a-random-variable-and-its-application-to-game-theor-2/

The primary-source comparisons above do not establish exhaustive global priority. The difficulty of unrestricted randomized weighted matching must not be confused with this task-specific two-request classification.

# Part V. Exact multiple-allocation source geometry

This part studies the exact source geometry of a specified multiple-allocation family. It does not determine the unrestricted online-matching optimum.

## 1. Scope and exact model

Fix integers \(m\ge2\) and \(1\le r< m\); write \(h=m-r\). There are \(m\) offline vertices, each usable once. The online instance has the following promised form:

1. Exactly \(r\) universal vertices arrive first, each adjacent to all offline vertices.
2. The adversary has chosen a subset \(B\subseteq[m]\) with \(|B|=h\). Then one singleton-neighborhood vertex arrives for each member of \(B\), in any order.

Each match has value one. Decisions are irrevocable. The adversary chooses \(B\) independently of the policy's seed, and knows the policy and its probability source. The full input has \(m\) arrivals; its offline optimum is exactly \(m\), by matching the universal vertices to \([m]\setminus B\) and the others to their forced endpoints. This is a specific promised online matching family, not the family of all online bipartite graphs. All normal-form and converse statements below allow arbitrary history-dependent policies within this family.

Let \(P\) be a standard probability source, with atomic masses \(p_i>0\) (finite or countable), total atomic mass \(A=\sum_i p_i\), and nonatomic mass \(c=1-A\). Conditional on the single source outcome, the policy has no further randomness. Write

\[
\Delta_{m,r}=\{z\in[0,1]^m:\sum_jz_j=r\},
\qquad
T_h(q)=\max_{|B|=h}\sum_{j\in B}q_j.
\]

The best worst-input expected number of matches is denoted \(G_{m,r}(P)\); its competitive fraction is \(G_{m,r}(P)/m\), and its reciprocal competitive ratio is \(m/G_{m,r}(P)\).

## 2. Full-source capacity feasible-set formula

**Theorem C1 (exact attainable source geometry).** Define the compact set

\[
\mathcal Q_{m,r}(P)
=\left\{\sum_i p_i\mathbf1_{S_i}+c z:
          S_i\in\binom{[m]}r,\ z\in\Delta_{m,r}\right\}.
\tag{C1}
\]

Then

\[
\boxed{G_{m,r}(P)=m-\min_{q\in\mathcal Q_{m,r}(P)}T_h(q).}
\tag{C2}
\]

The minimum is attained. In particular, this is an exact all-policy formula, not a restriction to an assumed threshold or ranking policy.

**Proof.** It is harmless to match every universal arrival. To see this without assuming in advance that the original policy does so, simulate its original initial decisions on a separate internal state. Maintain an actual used set containing its simulated used set. If its selected endpoint is actually free, use it. Otherwise use any free endpoint; at a simulated rejection also use any free endpoint. At initial time \(t\le r< m\), a free endpoint always exists. At the end, the actual set \(S'\) has size \(r\) and contains the simulated set \(S\) of some size \(k\le r\). For every later \(B\), accepting all available singleton requests gives gain \(r+h-|S'\cap B|\), while the old policy can achieve at most \(k+h-|S\cap B|\). Their difference is

\[
r-k-| (S'\setminus S)\cap B|\ge0.
\]

Thus the transformation dominates the original policy pointwise for every source outcome and every input. The first phase of a normal policy selects an \(r\)-subset \(S\). Let \(q_j=\Pr\{j\in S\}\). Its expected final gain on \(B\) equals

\[
r+h-\mathbb E|S\cap B|=m-\sum_{j\in B}q_j.
\tag{C3}
\]

Each source atom must select one whole \(r\)-subset, contributing \(p_i\mathbf1_{S_i}\). Conditional on the nonatomic component, the possible inclusion marginals are exactly \(\Delta_{m,r}\). Here is a direct proof of the latter assertion. Every distribution on \(r\)-subsets has coordinates between zero and one with sum \(r\). Conversely, if a point in this polytope has fractional coordinates, it has at least two because its coordinate sum is an integer. Vary two fractional coordinates in opposite directions until one reaches zero or one in each direction; the original point lies on the segment between the resulting two points. Repeating this reduction expresses it as a finite convex combination of \(0\)-\(1\) vectors of sum \(r\). A standard nonatomic source can be partitioned into the corresponding finite mixture masses. This proves (C1) in both directions.

To verify compactness with countably many atoms, take any sequence of assignments and pass to a subsequence on which the choice for each atom eventually stabilizes; this is possible successively because each atom has finitely many possible subsets. The tail error in each marginal is bounded by \(\sum_{i>N}p_i\), uniformly over all assignments. After also taking a convergent subsequence of \(z\) in the compact polytope, the resulting diagonal subsequence converges to another point of (C1). Therefore \(\mathcal Q\) is sequentially compact in finite-dimensional Euclidean space. The continuous function \(T_h\) attains its minimum. Equation (C3) proves (C2). Conversely, realize a minimizing assignment from the source and match the universal vertices to its chosen subset in a fixed order. This is an admissible policy attaining the formula. \(\square\)

The whole-atom constraint can make (C1) nonconvex. Its convex hull is always \(\Delta_{m,r}\): the feasible set is contained in that polytope, and assigning every source outcome to the same \(r\)-subset realizes each of its incidence vertices. Thus convexification gives the unrestricted value, but need not change the attainable set or its optimum. In particular, pure atomicity alone does not imply nonconvexity. For the countable source \(p_i=2^{-i}\), \(i\ge1\), with \(m=2,r=1,c=0\), binary expansions realize every subset-sum mass \(t\in[0,1]\) (the endpoint one uses all atoms), so \(\mathcal Q_{2,1}(P)=\{(t,1-t):0\le t\le1\}=\Delta_{2,1}\). Conversely, even a nonconvex feasible set may already attain the unrestricted optimum, as \(U_2\) does for \(m=2,r=1\).

**Corollary C2 (unrestricted optimum and exact attainment).** The unrestricted-source value is

\[
G^*_{m,r}=m-\frac{r(m-r)}m.
\tag{C4}
\]

A prescribed source attains it if and only if its atomic subsets can be chosen so that all atomic marginals \(a_j=\sum_i p_i\mathbf1_{\{j\in S_i\}}\) satisfy

\[
\frac rm-c\le a_j\le\frac rm\qquad(1\le j\le m).
\tag{C5}
\]

**Proof.** Every feasible \(q\) has coordinate sum \(r\), so its \(h\) largest coordinates sum to at least \(hr/m\). As \(1\le h< m\), equality requires all coordinates to be equal: equality of the top-group mean and the whole-vector mean forces the bottom group to have the same mean, and ordering then forces every coordinate to coincide. The uniform vector \((r/m,\ldots,r/m)\) is in \(\Delta_{m,r}\), giving (C4). It belongs to (C1) if and only if the residual vector \(y_j=r/m-a_j\) has \(0\le y_j\le c\). Its sum is automatically \(rc\), so for \(c>0\) the vector \(y/c\) belongs to \(\Delta_{m,r}\). For \(c=0\), (C5) requires each \(a_j=r/m\). This proves both directions. \(\square\)

**Corollary C3 (complement symmetry).** For every source,

\[
G_{m,r}(P)=G_{m,m-r}(P).
\tag{C6}
\]

**Proof.** Complementing each selected subset maps its marginals \(q\) to \(1-q\). Since \(\sum_jq_j=r\),

\[
m-T_r(1-q)=m-r+\min_{|S|=r}\sum_{j\in S}q_j
=m-T_{m-r}(q).
\]

This maps feasible source assignments bijectively and preserves their worst-input payoff. \(\square\)

## 3. Nonatomic mass admits exact capped equalization

The atomless part can be optimized without enumerating its distributions. The remaining difficulty is the indivisible assignment of the atoms.

**Lemma C4 (simultaneous majorization-minimal completion).** Fix any atomic marginal vector \(a\), with \(\sum_ja_j=r(1-c)\). Among vectors

\[
a_j\le q_j\le a_j+c,\qquad\sum_jq_j=r,
\]

choose a real \(t\) so that

\[
q^*_j=\min\{a_j+c,\max\{a_j,t\}\},\qquad\sum_jq^*_j=r.
\tag{C7}
\]

Such a \(t\) exists, and \(q^*\) minimizes the sum of the largest \(k\) coordinates simultaneously for every \(1\le k\le m\).

**Proof.** If \(c=0\), the feasible vector is already unique. Otherwise the sum in (C7) is a continuous nondecreasing function of \(t\), ranging from \(r(1-c)\le r\) to \(r(1-c)+mc\ge r\), so existence follows. Fix any \(u\in\mathbb R\). If \(u\ge t\), every coordinate of \(q^*\) exceeding \(u\) must equal the corresponding lower bound \(a_j>u\). Thus

\[
\sum_j(q_j-u)_+\ge\sum_j(q^*_j-u)_+.
\]

If \(u\le t\), every coordinate of \(q^*\) below \(u\) must equal its upper bound \(a_j+c< u\). Consequently \(\sum_j(u-q_j)_+\ge\sum_j(u-q^*_j)_+\). Because the coordinate sums agree, the identity

\[
\sum_j(q_j-u)_+=r-mu+\sum_j(u-q_j)_+
\]

gives the same inequality. Finally,

\[
T_k(q)=\min_u\left\{ku+\sum_j(q_j-u)_+\right\}
\]

and pointwise comparison of these expressions proves all the claimed minima. \(\square\)

This lemma is a standard bounded-equalization/majorization argument, supplied here for a self-contained use. It should not be claimed as a new general water-filling theorem.

## 4. Uniform sources: exact arithmetic obstruction

Let \(U_K\) denote the uniform source on \(K\ge1\) atoms. Write

\[
Kr=mt+s,\qquad 0\le s< m.
\]

**Theorem C5 (exact uniform-source law).**

\[
\boxed{
G_{m,r}(U_K)
=m-\frac{(m-r)t+\min\{m-r,s\}}K
=G^*_{m,r}-\frac{\min\{rs,(m-r)(m-s)\}}{mK}.
}
\tag{C8}
\]

In particular,

\[
G_{m,r}(U_K)=G^*_{m,r}\quad\Longleftrightarrow\quad m\mid Kr.
\tag{C9}
\]

**Proof.** Under a source assignment, \(Kq_j=d_j\) is an integer, \(0\le d_j\le K\), and \(\sum_jd_j=Kr\). Among all such integer vectors, the sum of the largest \(h=m-r\) entries is minimized by a balanced vector with \(s\) entries \(t+1\) and \(m-s\) entries \(t\). A proof is the finite balancing procedure: if two coordinates differ by at least two, transfer one unit from a larger to a smaller coordinate. This cannot increase a sum of largest coordinates; it strictly decreases the sum of squares, and preserves the bounds, so it terminates at a balanced vector. Its top-\(h\) sum is \(ht+\min\{h,s\}\).

It remains to realize this balanced vector by \(K\) actual \(r\)-subsets; integrality of its coordinates alone is not an assumed sufficiency. List the cyclic labels \(1,2,\ldots,m,1,2,\ldots\) for exactly \(Kr\) positions and split them into \(K\) consecutive blocks of length \(r\). Because \(r< m\), each block contains distinct labels and is an \(r\)-subset. Each label occurs either \(t\) or \(t+1\) times, with exactly \(s\) labels of the latter type. This achieves the integer lower bound. Substitution into (C2) gives the first formula. Subtracting \(hr/m\) gives

\[
\frac{\min(h,s)-hs/m}{K}
=\frac{\min\{rs,h(m-s)\}}{mK},
\]

which is zero exactly when \(s=0\). \(\square\)

For a uniform \(d\)-symbol primitive source read \(n\) times, \(K=d^n\). Exact attainment at a finite block length is possible if and only if every prime factor of \(m/\gcd(m,r)\) divides \(d\); the least such length is the least positive \(n\) satisfying \(m\mid rd^n\). If that divisibility never occurs, (C8) gives an order-\(d^{-n}\) positive gap with an explicitly periodic coefficient because the residue \(rd^n\bmod m\) is eventually periodic. This is an arithmetic deterministic-simulation effect, not a new entropy limit theorem.

## 5. Exact source design is already partition-hard

The special case \(r=1\) gives

\[
G_{m,1}(P)=m-1+\max_{q\in\mathcal Q_{m,1}(P)}\min_jq_j.
\tag{C10}
\]

For purely atomic finite sources, the final term is exactly the best smallest load obtained by assigning jobs of sizes \(p_i\) to \(m\) bins. This is the classical machine-covering problem. The claimed contribution here is the exact operational embedding and its source consequence, not a new complexity theorem for scheduling.

**Theorem C6 (source-attainment complexity).** For finite rational source masses and \(m=2,r=1\), deciding whether the unrestricted value \(3/2\) is attained is NP-complete by PARTITION. If \(m\) is part of the input, deciding whether \(G_{m,1}(P)=m-1+1/m\) is strongly NP-complete in the natural common-denominator encoding; hardness persists for sources \(p_i=a_i/(mB)\) with \(3m\) atoms and \(B/4< a_i< B/2\), where \(B\) is polynomially bounded on the standard strong-hardness family.

**Proof.** For \(m=2\), a source assignment is a subset of the atoms placed into the first bin. If their sum is \(x\), the attained gain is \(1+\min(x,1-x)\). It is \(3/2\) precisely for a half-mass subset. Given a PARTITION instance of positive integers \(a_i\), let \(p_i=a_i/\sum_ja_j\). This is a polynomial-time encoding and proves hardness. A proposed subset is a polynomial certificate.

For variable \(m\), take a 3-PARTITION instance of \(3m\) positive integers of total \(mB\), each strictly between \(B/4\) and \(B/2\), and assign the displayed source probabilities. The smallest bin probability can be at least \(1/m\) if and only if every bin probability is exactly \(1/m\), since all probabilities sum to one. This is equivalent to every bin's integer total being \(B\), which under the size promises requires exactly three integers in every bin. Thus exact unrestricted attainment is equivalent to 3-PARTITION. The assignment is a polynomially checkable certificate, and the strong-hardness promise keeps all numeric encoding sizes polynomial. \(\square\)

This does not say that evaluating the original proportional-knapsack source functional is hard. That functional has the sorting/root algorithm proved in Part VII. It says that once the source is used for coupled-capacity choices, an exact optimum may require an indivisible source partition, even in a short fully specified online family.

### 5.1. Balanced capacities admit a further complete formula

For a standard source, its attainable event probabilities form the compact set

\[
\mathcal E(P)=\left\{\sum_{i\in I}p_i+u:
                  I\subseteq\mathbb N,\ 0\le u\le c\right\}.
\]

Compactness follows from the same diagonal extraction and uniform tail bound used for (C1). Let

\[
\delta(P)=\min_{x\in\mathcal E(P)}|x-1/2|.
\tag{C14}
\]

**Theorem C9 (balanced multiple-allocation formula).** For every integer \(r\ge1\) and every standard source,

\[
\boxed{G_{2r,r}(P)=r\bigl(3/2-\delta(P)\bigr).}
\tag{C15}
\]

Thus the optimization remains an exact event-partition problem even for an arbitrary number \(r\) of irrevocable initial matches. The formula is not a solution of unrestricted online bipartite matching.

**Proof.** Each coordinate of a feasible marginal vector is an attainable event probability. Hence every coordinate is at most \(1/2-\delta\) or at least \(1/2+\delta\). The coordinate sum is \(r\). If at least \(r\) coordinates are in the upper range, the largest \(r\) have sum at least \(r(1/2+\delta)\). Otherwise the smallest \(r\) are in the lower range and have sum at most \(r(1/2-\delta)\). Subtracting their sum from the total \(r\) gives the same lower bound for the largest \(r\). This includes \(\delta=0\), where the lower bound also follows directly from averaging. Equation (C2) now gives the upper bound in (C15).

For attainment, choose an event \(E\) with probability at distance \(\delta\) from one half and fix one \(r\)-subset \(S\) of \([2r]\). Select \(S\) on \(E\) and its complement otherwise. The resource marginals consist of \(r\) copies each of \(\Pr(E)\) and \(1-\Pr(E)\), so the largest \(r\) sum to exactly \(r(1/2+\delta)\). This source-realizable policy attains (C15). \(\square\)

For each fixed \(r\), including every \(r\ge2\), exact unrestricted attainment is equivalent to a half-mass event. For finite purely atomic rational sources this is the same PARTITION decision problem, so the fixed-dimensional hardness is not limited to a single initial allocation. A finite source's event probabilities can be tabulated by the usual subset-sum dynamic program when a common integer denominator is provided; its pseudopolynomial complexity is inherited, not a newly invented algorithm. With a diffuse part, (C14) takes the distance from one half to the union of intervals \([s,s+c]\), where \(s\) ranges over the atomic subset sums.

## 6. All entropy orders and majorization can rank the two tasks oppositely

**Corollary C7 (explicit source-order reversal).** Let \(P=U_2\) and \(Q=U_3\). Every Rényi entropy of \(Q\), including orders zero, one and infinity, is \(\log3>\log2\). In the usual padding convention, \(P\) majorizes \(Q\). Nevertheless:

| Task | Source \(U_2\) | Source \(U_3\) | Better source |
|---|---:|---:|---|
| Full proportional unbounded knapsack, reciprocal ratio | \(2\) | \((\sqrt{45}-3)/2\) | \(U_3\) |
| Two-offline-vertex matching family, expected matches | \(3/2\) | \(4/3\) | \(U_2\) |
| Same matching family, reciprocal ratio | \(4/3\) | \(3/2\) | \(U_2\) |

**Proof.** The knapsack entries follow from Part VII formula (A3). For \(K=2\), its optimum root is \(2\). For \(K=3\), the maximizing prefix has size two and its equation is \((2R/3)(1+R/3)=2\), whose positive root is \((\sqrt{45}-3)/2<2\). The matching entries follow from (C8) with \(m=2,r=1\). Uniform-source entropy formulas and direct partial sums prove the remaining assertions. \(\square\)

Entropy and majorization are therefore not task-independent sufficient orderings of usable internal randomization. This agrees with classical deterministic source-conversion limitations. The contribution is the exact joint operational comparison; no claim is made that entropy previously characterized all conversions.

## 7. Source coarsening changes the approximation geometry

**Theorem C8 (linear tail stability and sharp order).** If \(Q\) is obtained from \(P\) by merging a set of atoms of total mass \(\tau\) into one atom, then

\[
0\le G_{m,r}(P)-G_{m,r}(Q)\le\min\{r,m-r\}\tau.
\tag{C11}
\]

The order \(\tau\) cannot be replaced by \(o(\tau)\), even for \(m=2,r=1\) and for a sorted tail merge. For every \(0< u\le1/6\), take

\[
P_u=(1/2-u,1/2-u,u,u),\qquad
Q_u=(1/2-u,1/2-u,2u).
\tag{C12}
\]

Then

\[
G_{2,1}(P_u)=3/2,\qquad
G_{2,1}(Q_u)=3/2-u,
\tag{C13}
\]

and the merged tail has mass \(\tau=2u\).

**Proof.** A policy using \(Q\) can be simulated from \(P\) by forgetting which atom in the merged set occurred, so \(G(P)\ge G(Q)\). For the other direction, take an optimal source assignment of \(P\), retain all other assignments, and assign the merged atom any fixed \(r\)-subset. For a fixed adversarial \(B\), the payoff difference between any two \(r\)-subset decisions is bounded in absolute value by \(\min(r,m-r)\), because their overlap counts with \(B\) lie in \([0,\min(r,m-r)]\). The changed expected gain is therefore at most that bound times \(\tau\), uniformly in \(B\). This proves (C11).

For (C13), \(P_u\) has a half-mass subset \((1/2-u)+u\), so its value is \(3/2\). The possible subset sums for \(Q_u\), up to complements, are \(0,2u,1/2-u\). Their distances to \(1/2\) are \(1/2,1/2-2u,u\), and the smallest is \(u\) for \(u\le1/6\). Formula (C10) gives the claimed value. The two merged atoms are the two smallest in \(P_u\); the bound on \(u\) also ensures their merged mass is no greater than either remaining atom. \(\square\)

The knapsack law in Part VII has an eventual quadratic tail-coarsening bound after its initial prefix is retained. The matching family has a first-order obstruction caused by exact subset balance. This is a concrete reason a universal quadratic source-loss formula cannot survive arbitrary coupled-capacity constraints.

## 8. Verified finite diagnostics

A direct exact-rational enumeration checked (C8) against every deterministic source-to-subset assignment for 40 parameter triples with \(2\le m\le5\), \(1\le r< m\), \(1\le K\le4\), skipping any family exceeding 100,000 assignments. It also checked (C13) for \(u=1/d\), \(7\le d\le25\), and the source reversal. The balanced-capacity formula (C15) was independently compared with exhaustive assignments in 18 finite source/capacity instances. Two additional three-bin instances compare the source-matching formula against a direct enumeration of every bin assignment, including exact attainment and a strict obstruction. All checks passed. These are finite diagnostics, not a proof of the theorems.

The accompanying exact-rational diagnostic records each parameter family, enumeration count, source probabilities and gains. The self-contained code below illustrates the core enumeration.

The enumeration is:

```python
from fractions import Fraction as F
from itertools import combinations, product

def brute(weights, m, r):
    sets = list(combinations(range(m), r))
    best = None
    for acts in product(sets, repeat=len(weights)):
        q = [sum((p for p, S in zip(weights, acts) if j in S), F(0))
             for j in range(m)]
        value = F(m) - sum(sorted(q, reverse=True)[:m-r])
        if best is None or value > best:
            best = value
    return best

checks = 0
for m in range(2, 6):
    for r in range(1, m):
        for K in range(1, 5):
            if len(list(combinations(range(m), r)))**K > 100000:
                continue
            t, s = divmod(K*r, m)
            formula = F(m) - F((m-r)*t + min(m-r, s), K)
            assert brute([F(1, K)]*K, m, r) == formula
            checks += 1
assert checks == 40
for d in range(7, 26):
    u = F(1, d)
    assert brute([F(1, 2)-u, F(1, 2)-u, u, u], 2, 1) == F(3, 2)
    assert brute([F(1, 2)-u, F(1, 2)-u, 2*u], 2, 1) == F(3, 2)-u
assert brute([F(1, 2)]*2, 2, 1) == F(3, 2)
assert brute([F(1, 3)]*3, 2, 1) == F(4, 3)
```

## 9. Literature boundaries requiring independent positioning

The elementary two-vertex obstruction is classical online matching material. The official full text of Fahrbach et al., *Edge-Weighted Online Bipartite Matching*, JACM, DOI [10.1145/3556971](https://doi.org/10.1145/3556971), section 3 uses exactly the first-universal-then-singleton example and its expected gain \(1.5\) with a fair bit. It also emphasizes correlated decisions and online correlated selection. Therefore neither the base gadget nor the unrestricted \(3/4\) fraction is new.

Dürr, Konrad and Renault, *On the Power of Advice and Randomization for Online Bipartite Matching*, ESA 2016, DOI [10.4230/LIPIcs.ESA.2016.37](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESA.2016.37), study fair random bits and give \(cn\)-bit algorithms approaching the general \(1-1/e\) optimum. Their retrieved official abstract concerns general input graphs, unlike this exact arbitrary-source law on a promised family. Detailed comparison should not infer absence of overlap merely from that distinction.

Most importantly, Buchbinder, Naor and Wajc, *Lossless Online Rounding for Online Bipartite Matching (Despite its Impossibility)*, SODA 2023, pages 2030–2068, characterize nonconvex constraints allowing lossless online rounding and obtain sharp randomness/advice thresholds for beating deterministic matching. The exact paper DOI is [10.1137/1.9781611977554.ch78](https://doi.org/10.1137/1.9781611977554.ch78). The technical comparison uses arXiv:2106.04863v2, including its two-level algorithm and finite-support consequence; Part VI states the exact imported results.

Machine-covering complexity and equalization are established optimization facts. The exact derivations above exhibit their role inside the source-constrained online game. They are not new scheduling-complexity results or a generally new partition principle.

Kovačević, Stanojević and Šenk, *On the Entropy of Couplings*, Information and Computation 242 (2015), 369–382, DOI 10.1016/j.ic.2015.04.003, already prove the associated exact deterministic source-conversion hardness through subset sum and 3-PARTITION. The present paper claims the matching realization and exact source values, not a new source-conversion hardness theorem.

# Part VI. Prescribed-source spectra for general online matching

The two imported matching results below are credited explicitly; their
rounding algorithms and common-instance adversaries are not claimed as new.

## M1. Model and the two imported results

There are N labelled offline vertices and at most N online vertices. An online
vertex reveals its neighbourhood on arrival and must immediately be matched to
one free neighbour or rejected. Edges are unweighted. The input is finite and
fixed independently of the random source. N is known. No running-time bound is
imposed. Write

\[
 V_N(P)=\sup_A\inf_{I:\operatorname{OPT}(I)>0}
 \frac{\mathbb E_P|A(I)|}{\operatorname{OPT}(I)}.
 \tag{M1}
\]

The policy uses one sample from a standard probability space P and no other
randomness. Conditional on this sample it may depend on the entire observed
input. Let p_1>=p_2>=...>0 be the atomic masses, padded by zeros if finite, and
let c=1-sum p_i. Put

\[
 T_m(P)=c+\sum_{i>m}p_i,\qquad
 L_P(a)=c+\sum_{i:p_i\le a}p_i\quad(a>0).
 \tag{M2}
\]

The sources P and the algorithms may depend on N. An algorithmic guarantee on
all graphs is always a statement for every fixed oblivious input, not an
adversary that observes the source outcome.

We use the following established facts.

**PB.** For every m deterministic online matching policies and every N, there is
a single N-by-N graph with a perfect matching, with a fixed online arrival
order, on which every policy obtains at most N/2+c_m edges. The constants in
Pena--Borodin [PB19, Theorem 6 and Corollary 1] satisfy c_1=1 and c_m<=m^m.
Their adversary can simulate all m deterministic policies before the source is
drawn; its conclusion is a common-instance bound.

**BNW.** There are absolute constants eta>0 and K< infinity and, for every N>=2,
a family of M_N deterministic online policies, M_N<=K log(N+1), whose uniform
mixture has competitive fraction at least 1/2+eta. This is a consequence of
Buchbinder--Naor--Wajc [BNW23, Theorem 4.7, Lemma 2.3 and Theorem C.4]. For a
fixed two-level precise fractional algorithm, their almost-independence seed
bound is log_2 log_2 N+O(1); a sufficiently small fixed approximation error
preserves a positive part of the 19/36-1/2 fractional advantage. More
explicitly, the fractional algorithm has minimum positive edge 1/8.
Taking their fixed approximation parameter delta=1/304 gives expected
fraction at least (1-8 delta)(19/36)=37/72, so eta=1/72 is valid after
absorbing fixed constants into K.

The logarithm base changes only K. PB and BNW are the substantial imported
combinatorial results. The new statements below transfer them to arbitrary
prescribed atom spectra. They do not improve their fair-bit threshold or claim
a new lossless rounding method.

## M2. A deterministic balancing lemma

**Lemma M2.** Let a standard subprobability space have mass t, and every atom
have mass at most a. For every integer M>=1 it has a measurable partition into
M sets of masses r_1,...,r_M such that

\[
 \sum_j r_j=t,\qquad
 \max_jr_j-\min_jr_j\le a,\qquad
 \frac12\sum_j|r_j-t/M|\le Ma/2.
 \tag{M3}
\]

*Proof.* List the atoms in any order and assign each, without splitting it, to a
currently least-loaded bin, breaking ties by label. Initially the loads agree.
If their spread is at most a, the new load in a least-loaded bin is at most the
old minimum plus a; all other loads stay between the old minimum and maximum.
Thus their spread remains at most a. For countably many atoms each bin load
increases to a finite limit, and the same inequality holds in the limit. Split
the nonatomic mass so as to fill the lowest bins first. Equivalently choose
h>=min_j r_j so that sum_j(max(r_j,h)-r_j) equals the available nonatomic mass.
The left side is continuous, starts at zero and tends to infinity; this choice
exists. It cannot increase the spread. The average lies between the largest and
smallest final load, so each deviation from t/M is at most a. Summing proves the
last assertion. All bin sets are measurable. This construction is deterministic
once the source law is specified. It consumes no additional coin. QED.

## M3. Source-dependent upper and lower bounds

**Theorem M3 (two-scale spectral bounds).** With the constants and families in
BNW, for every standard source P, every a>0 and every integer m>=1,

\[
 \frac12+\max\{0,\eta L_P(a)-M_Na/2\}
 \ \le V_N(P)\ \le
 \frac12+\frac12T_m(P)+\frac{m^m}{N}.
 \tag{M4}
\]

The trivial upper bound one can of course be intersected with the right side.
There is no assertion that the two finite-N source functionals coincide.

*Proof of the upper bound.* Fix any P-driven policy. On a positive source atom
it is a deterministic policy modulo null events. Because the family of finite
labelled matching inputs at fixed N is finite, one can remove a common null set
and select these policies consistently for all inputs. Apply PB to the first m
atomic policies (or all atoms if fewer). On its one common graph, their total
contribution divided by OPT=N is at most
(1-T_m)(1/2+m^m/N). All other source outcomes achieve at most OPT and contribute
at most T_m. Hence the competitive fraction of the original policy is at most
1/2+T_m/2+(1-T_m)m^m/N. Taking its supremum gives (M4). Padding with zero-mass
policies in the finite case changes nothing.

*Proof of the lower bound.* Let E be the nonatomic part together with all atoms
of mass at most a, so P(E)=t=L_P(a). On its complement run deterministic greedy;
every maximal matching has at least half the maximum cardinality. On E use
Lemma M2 to choose one of the M_N policies in the BNW uniform family. For a
fixed input let g_j=|A_j(I)|/OPT(I), so 0<=g_j<=1. Since the two coefficient
vectors r and (t/M_N,...,t/M_N) have equal total mass,

\[
 \sum_jr_jg_j\ge\frac{t}{M_N}\sum_jg_j
 -\frac12\sum_j|r_j-t/M_N|
 \ge t(1/2+\eta)-M_Na/2.
\]

Adding the complement yields 1/2+eta t-M_Na/2 for every fixed input. The
alternative of using greedy on the whole source yields 1/2, proving the max
with zero. Neither policy construction observes the future input. QED.

**Corollary M4 (fixed-source atomic dichotomy).** If P is purely atomic, then
V_N(P)->1/2 as N->infinity, even when its Shannon entropy is infinite. If its
nonatomic mass c is positive, then

\[
 \frac12+\eta c\le\liminf_N V_N(P)
 \le\limsup_N V_N(P)\le\frac12+\frac c2.
 \tag{M5}
\]

*Proof.* For each fixed m use the upper bound, take N to infinity and then m to
infinity. Its tail tends to c. For the lower bound run BNW exactly on the
nonatomic component, which can realize any finite uniform distribution, and
greedy elsewhere. This gives the left inequality for every N. In the atomic
case both sides equal 1/2. QED.

This is a consequence of PB's simultaneous finite-family hardness and standard
source decomposition, not a new proof of that hardness. In particular it does
not imply that a countable random seed is useless at each fixed N.

**Corollary M5 (entropy alone cannot certify usefulness).** There are finite
sources P_N with H(P_N)/(log log N)->infinity but V_N(P_N)->1/2. At the same time
there are uniform sources Q_N with H(Q_N)=log log N+O(1) and
V_N(Q_N)>=1/2+eta.

*Proof.* For N>=3 take epsilon_N=1/log N, one atom of mass 1-epsilon_N, and
L_N=ceil(exp((log N)^3)) equal remaining atoms, each of mass epsilon_N/L_N. Then
H(P_N)=h_b(epsilon_N)+epsilon_N log L_N is asymptotic to (log N)^2. The upper
bound with m=1 gives V_N(P_N)<=1/2+epsilon_N/2+1/N. To obtain the stated entropy
equality, repeat every member of the BNW family exactly
b_N=ceil(log(N+1)/M_N) times and use the uniform source on the repeated list.
The induced policy mixture is unchanged, while its source size M'_N satisfies
log(N+1)<=M'_N<=(1+K)log(N+1). This gives H(Q_N)=log log N+O(1). QED.

## M4. Fixed iid raw sources: the Shannon threshold and its Gaussian window

Let q=(q_1,...,q_d) be a fixed finite source with all q_i>0 and d>=2. Set

\[
 H=-\sum_iq_i\log q_i,\qquad
 V=\operatorname{Var}_q(-\log q_i).
 \tag{M6}
\]

Drawing k iid symbols before the input supplies source q^{tensor k}. At most k
adaptively requested iid symbols give exactly the same class of policies:
unused symbols can be sampled beforehand, and pre-reading them is allowed.
The source is known and there is no computational extractor restriction.

**Theorem M6 (first-order threshold).** Let k=k_N and N->infinity.

1. If limsup kH/log log N<1, then V_N(q^{tensor k})->1/2.
2. If liminf kH/log log N>1, then
   liminf V_N(q^{tensor k})>=1/2+eta.

The same eta works for every fixed q. The transition position is determined by
Shannon entropy, not the largest-atom exponent or collision entropy. This
statement concerns whether a fixed positive competitive advantage is possible;
it does not determine the optimal value above the threshold.

*Proof.* Put r_N=log log N and, for sufficiently large N,

\[
 m_N=\left\lfloor\frac{\log N}{2\log\log N}\right\rfloor.
 \tag{M7}
\]

Then m_N^{m_N}/N<=N^{-1/2}, and
log m_N=r_N-O(log r_N). Let S_k be the sum of k independent self-information
variables -log q_X. In the subcritical regime choose a constant epsilon>0 so
that kH<=(1-2epsilon)r_N eventually. The set of words with
S_k<=(1-epsilon)r_N has at most exp((1-epsilon)r_N)< m_N words. If k->infinity,
the weak law shows its probability tends to one; the same conclusion is
immediate on bounded subsequences of k because their support size is bounded.
Thus the first m_N word masses cover probability tending to one, and M3 proves
the first claim.

In the supercritical regime choose epsilon>0 with
kH>=(1+2epsilon)r_N and take a_N=exp(-(1+epsilon)r_N). The weak law gives
L_{q^{tensor k}}(a_N)=Pr(S_k>=(1+epsilon)r_N)->1, while
M_N a_N<=K log(N+1)(log N)^{-(1+epsilon)}->0. Apply the lower bound. QED.

**Lemma M7 (largest-mass tail versus information spectrum).** For any discrete
law on words, with self-information S, and every integer m>=1 and w>0,

\[
 \Pr\{S\ge\log m+w\}-e^{-w}
 \le T_m\le\Pr\{S>\log m-w\}.
 \tag{M8}
\]

*Proof.* Every word with probability at least exp(w)/m is among the m largest
ones: there are at most m exp(-w) such words. This gives the upper bound. At
most m words can belong to both the top-m set and the event with probabilities
at most exp(-w)/m; their combined mass is at most exp(-w). Removing them from
the latter event gives the lower bound. Ties can be resolved arbitrarily and
the weak/strict endpoints in (M8) avoid an ambiguity. QED.

**Theorem M8 (Gaussian critical mass, with distinct gain constants).** Assume
V>0, k=k_N->infinity, kH/r_N->1 and

\[
 z_N=\frac{kH-r_N}{\sqrt{kV}}\longrightarrow z
 \quad\hbox{in }[-\infty,\infty].
 \tag{M9}
\]

Then, writing Phi(-infinity)=0 and Phi(infinity)=1,

\[
 \eta\Phi(z)\le
 \liminf_N\bigl(V_N(q^{tensor k})-1/2\bigr)
 \le\limsup_N\bigl(V_N(q^{tensor k})-1/2\bigr)
 \le\tfrac12\Phi(z).
 \tag{M10}
\]

Thus every finite z leaves a positive asymptotic competitive advantage, while
z=-infinity forces that advantage to vanish. This is not an exact formula
V_N=1/2+constant*Phi(z): the optimal gain coefficient remains between different
constants, and the theorem does not assert its convergence.

*Proof.* Choose w_N=k^{1/4}. Since k is asymptotic to r_N/H,
log r_N=o(sqrt k) and w_N=o(sqrt k), with w_N->infinity. Use (M8) at m_N from
(M7). Both centered thresholds
(log m_N plus or minus w_N-kH)/sqrt(kV) equal -z_N+o(1). The central limit
theorem gives T_{m_N}->Phi(z) for finite z; tightness of the normalized sums
gives the same conclusion at either infinite endpoint. Insert this in the
upper bound (M4), whose m_N^{m_N}/N term vanishes.

For the lower bound take a_N=exp(-r_N-w_N). Its small-atom mass is
Pr(S_k>=r_N+w_N), which tends to Phi(z) by the same argument. Meanwhile
M_Na_N<=K(log(N+1)/log N)exp(-w_N)->0. The lower bound in (M4) yields (M10).
QED.

For uniform q the variance is zero. The first-order result M6 remains valid,
but no normal-window statement is asserted. For non-iid or N-dependent source
laws, M3 is the applicable statement; neither Shannon entropy alone nor a
single exact cutoff is asserted to suffice.

## M5. Scientific attribution and limitations

The source partition construction, the particular two-scale bounds and the
iid operational consequences are proved here. PB supplies the key common
hard instance; BNW supplies the decisive O(log N)-support positive-advantage
algorithm. Shannon typical sets and the central limit theorem are classical.
Accordingly, this module is a prescribed-source extension of existing matching
theory, not an improvement to fair-bit complexity or a new rounding technique.
Its role alongside the exact source-order theorem is to show explicitly why a
large coupled online problem can consume a source very differently from a
single irreversible acceptance problem.

[PB19] Nicolas Pena and Allan Borodin, On extensions of the deterministic
online model for bipartite matching and max-sat, Theoretical Computer Science
770 (2019), 1--24. DOI: 10.1016/j.tcs.2018.10.015. Theorems checked in the
author-hosted accepted manuscript, dated 17 October 2018: Theorem 6 on
printed pp.23--25 and Corollary 1 on printed p.26.

[BNW23] Niv Buchbinder, Joseph Naor and David Wajc, Lossless Online Rounding
for Online Bipartite Matching (Despite its Impossibility), SODA 2023,
2030--2068. DOI: 10.1137/1.9781611977554.ch78. Technical content checked in
arXiv:2106.04863v2, 7 November 2022; version distinction is retained.

# Part VII. Retained exact knapsack and outside-option theory

# Random-Source Minimax Laws for Online Knapsack and Search with an Outside Option

Research manuscript · 28 November 2026

## Abstract

A randomized online policy is often evaluated as if its random source were freely available. We instead prescribe the complete probability space driving the policy and ask for its exact competitive ratio. For proportional unbounded knapsack, we characterize this ratio for every standard source, including countably many atoms and a nonatomic component, prove attainment on the full mixed-size problem, and reduce finite-source evaluation to a sorted prefix and a scalar root. An exact loss identity identifies the squared masses remaining after an initial probability block has been removed. We then solve online search with an exogenous outside option. Its optimal initial block vanishes at an explicit boundary, changing the approximation exponent of a fixed nonuniform independent source from Shannon entropy to collision entropy. We determine the Gaussian second-order term in the positive-block regime, the exact collision prefactor in the zero-block regime, and the large-deviation curve when the outside option approaches its boundary exponentially. Finally, for freely designed discrete seeds in knapsack, we obtain the exact additive Shannon cost, all fixed positive Rényi-order asymptotics, a first-correction transition at order three halves, and an exact unattained min-entropy infimum. The converse arguments cover all history-dependent policies. Classical search constants, finite weighted-search products, and information-spectrum and smooth-entropy tools are explicitly separated from the source-specific operational conclusions.

**Keywords:** online algorithms; unbounded knapsack; random source; outside option; competitive analysis; smooth entropy; information spectrum; Rényi entropy.

## Overview

The question is how the structure of an online decision problem determines which features of a random source are useful. We study a fixed adversarial input, a source independent of that input, and a policy with no randomness beyond the prescribed source. Randomization of the arrival order, advice about the input, and extra sampling coins are different models.

The principal structural result is an exact correspondence between source masses and competitive feasibility. A finite increasing input forces a multiplicative balance inequality for the first-acceptance groups of every policy. Conversely, a source-dependent threshold map realizes equality, and a residual-capacity argument transfers it to the full knapsack problem. This establishes an operational source functional before an entropy approximation is made. In particular, restricting attention to threshold policies is a conclusion of the minimax analysis, not a hypothesis in its lower bound.

An initial group of source outcomes can be assigned to an immediate action without paying the later atomic-resolution penalty. In knapsack this group has limiting mass \(1/(1+\log2)\). In search with an outside option its limiting mass is a continuous function of that option and eventually becomes zero. This is the mechanism linking the online problem to a trimmed source spectrum. A positive trimming mass gives a Shannon exponent; when the mass vanishes, the full collision sum controls the error. Smooth entropy already explains why trimming can change information rates [RW04, ST20, H08]. The contribution here is the exact adversarial decision problem that forces a particular trimming mass, together with matching policies, a sharp boundary, and its approach-to-boundary law.

### Results and their dependencies

| Question | Answer | Proof location |
|---|---|---|
| What does an arbitrary standard source permit in full proportional unbounded knapsack? | An attained root formula; a sorted-prefix optimizer; exact atomic deficit and a quadratic tail-approximation bound. | Theorem S1, Lemma S2, equations (S18)–(S22). |
| How many independent symbols of a fixed source are needed? | Shannon exponent and a specified varentropy quantile; a distinct uniform-source constant; finite exact attainment with nonatomic mass. | Lemma S3, Theorem S4, equations (S30)–(S34). |
| What does changing the outside option do to the random resource? | Complete source formula, a sharp atomic-attainment boundary, and Shannon versus collision approximation phases. | Theorems T1–T4. |
| How do the two phases meet when the model changes with block length? | An explicit tilted-distribution large-deviation curve and the collision prefactor beyond its critical slope. | Theorem T5. |
| What is the least entropy of a freely chosen seed? | Exact Shannon additive constant; fixed-order Rényi laws; a transition at order \(3/2\); an unattained exact min-entropy infimum. | Theorems E-A–E-C. |

Every logarithm is natural unless a base is explicitly shown. \(\Phi\) is the standard normal distribution function. The approximation limits keep model parameters and entropy order fixed unless a theorem explicitly varies them. Each part restates its local notation; in particular, the source's nonatomic mass is always denoted by \(c\), while the outside payoff in Part II is \(b\).

### The knapsack model

The capacity is one. A finite sequence of sizes in \([0,1]\) arrives online, and the value of an item equals its size. At an arrival the policy may take an integer number of copies that fit. It cannot remove items or return to a previous arrival. The horizon is unknown. Zero-size items have no effect. The offline optimum may pack any nonnegative integer number of copies of the types that appeared, subject to unit capacity. For every fixed input \(I\), a ratio \(R\) requires

\[
\mathbb E[\operatorname{ALG}(I)]\ge \operatorname{OPT}(I)/R.
\]

Empty or zero-value inputs satisfy the inequality trivially. Conditional on the source outcome, policies may use the entire observed history and arbitrary deterministic computation. Measurability is assumed. No finite-bit representation or efficient sampler for an arbitrary real probability space is claimed.

The initial threshold governs items larger than one half. At the first positive item of size at most one half, the policy fills its residual capacity with copies of that item and may then stop taking further items. The previously packed large item is retained. The proof covers later continuations because their offline value is at most one.

### Prior results retained

Put \(C=1+\log2\). The unrestricted infimum \(C\), its harmonic threshold law, the finite-partition transfer, the optimum \(1+K(2^{1/K}-1)\) with freely chosen probabilities on at most \(K\) modes, the leading Shannon cost, and purely countable-source nonattainment are antecedent results. The finite prescribed-source subset formula, the bounded-fair-bit specialization, the mixed-source attainment criterion, and the leading expected adaptive fair-bit cost are also antecedents. They are retained as special cases or proved in Appendix A. The new source theorem does not rename these finite results as new discoveries: it closes the complete standard-source minimax problem, gives its sorted evaluation and quantitative loss, and supports the further operational consequences.

## Literature and contribution boundary

### Online packing and search

Böckenhauer et al. [B25] study the same proportional unbounded-knapsack model, prove the lower bound \(C\), and analyze limited random decisions. Their large-item argument already contains the harmonic distribution. Jiang et al. [JLTZ21] give the harmonic optimum for zero-fallback online selection with an arbitrary value range. First-small-item transitions and threshold methods have an established history; the full-model lemma here proves the exact residual-capacity inequality needed for countable and continuous source partitions.

The infimum \(C\) is also implied by the multiple-knapsack theorem of Bienkowski, Pacut, and Piecuch [BPP20]. This is a reduction from their result: for \(n\) virtual knapsacks, replace each positive type \(x\) by a batch of \(n\lfloor1/x\rfloor\) copies, simulate their deterministic algorithm, and select one virtual knapsack uniformly. The expanded offline optimum equals \(n\operatorname{OPT}(I)\), since an original optimum can be copied into each knapsack and every virtual packing is individually legal. Their gain fraction tending to \(1/C\) therefore gives an arbitrarily close randomized ratio in our model. The constant alone is not a new contribution.

El-Yaniv et al. [EFKT01] establish classical online-search and one-way-trading constants and balancing methods. Lorenz, Panagiotou, and Steger [LPS09] give the equal-weight \(k\)-search root. Schwarz and Dochow [SD26] solve weighted \(k\)-search; their finite maximum-search equation can be written as the same product that occurs at the full-fallback endpoint of Part II. Their ordered-conversion and offline constraints differ from our single randomized stopping policy, but the coincident product must be credited. Part II's contribution is the complete standard-source minimax problem with an exogenous outside option and the resulting source-information boundary. It does not claim a new classical constant or a newly invented finite weighted product. Static pricing in selection [SNTB24] and unit-density 0–1 knapsack [MSZ26] provide further threshold neighbors, with different inventory and copying rules.

### Randomness in online algorithms and games

Kesselheim, Kleinberg, and Niazadeh [KKN15] show how nonuniform arrival distributions affect secretary problems and obtain structural and entropy consequences. Low-entropy online decision making [HKKO24], barely-random algorithms [KK11], and extraction from random arrivals [BKZ26] further establish that random-resource optimality is a substantial existing subject. Our source is private and independent of a fixed adversarial order; it does not randomize arrivals. A mode count with freely chosen biases is also not a worst-case fair-bit budget.

Source-constrained maxmin has a long history in repeated games. Gossner and Vieille [GV02] characterize the value supplied by a biased coin through an entropy-payoff function. Valizadeh and Gohari [VG19, VG21] develop entropy-constrained games and Rényi-based source simulation. Their results prevent a general novelty claim for entropy-payoff analysis or source dependence itself. They do not directly specify the exact infinite-prefix competitive guarantee of the irreversible decisions considered here. This paper treats one global source budget for the entire input rather than a new independent source allocation at each repeated-game stage.

### Information spectrum, smoothing, and entropy cost

Hayashi [H08] and Kumagai and Hayashi [KH17] establish information-spectrum and second-order conversion theorems. Renner and Wolf [RW04] introduce smooth Rényi entropy and its independent-source convergence to Shannon entropy. Sakai and Tan [ST20] provide asymptotic smooth-entropy expansions and one-shot coding consequences; their author version proves second- and third-order formulas under stated moment assumptions. Our information-spectrum lemma uses the same classical law of large numbers and central limit reasoning. We do not present the normal quantile, the difference between smoothed and unsmoothed information, or exponential tilting as a new probability technique. The exact loss functional established by the online converse has a whole-atom initial prefix and an overshoot penalty; its identification and the outside-option transition are the operational content.

The leading coefficient in the knapsack Shannon cost is consistent with the information dimension of a discrete/continuous mixture [WV10]. Sharp constants under Rényi constraints and order-dependent regimes already occur in quantization [KL11, K10]. Part III proves a different, competitive-feasibility budget for arbitrary online policies, from which its additive constants and order-\(3/2\) transition follow. Entropy-optimal sampling and randomness recycling [DS26] likewise mean that converting a finite seed to expected fair bits within an additive constant is background, not an additional novelty claim.

The formal publication and the author version are distinguished where both are cited. In particular, the use of [ST20] is to its accessible 2020 author text, and the source-simulation theorem numbering associated with [VG21] refers to the 2019 author version. The results below are proved directly and do not depend on transferring an uninspected theorem between versions. The comparison does not assert exhaustive priority across all literature.

# Part I. Complete source classification for knapsack

## I.1. Model and notation

Capacity is one; item value equals item size; copies can be taken only on their
arrival; no removal, recall, or knowledge of the finite horizon is allowed. The
adversary chooses a finite deterministic input independently of the source.
An algorithm is a measurable deterministic function of its observed history and
one sample from a specified standard probability space. It has no additional
randomness. All lower bounds allow unrestricted history-dependent policies.

Every such source has at most countably many positive atoms. Write their masses
in nonincreasing order as

\[
p_1\ge p_2\ge\cdots>0,\qquad A=\sum_i p_i,\qquad c=1-A.
\]

The number \(c\) is the source's nonatomic mass. A finite list
is allowed; the empty list means an entirely nonatomic source. Let

\[
C=1+\log2,\quad \theta=C^{-1},\quad q=1-\theta,
\quad h(x)=x-\log(1+x)\quad(x\ge0).
\]

Null sets do not affect a source. A standard nonatomic component can be split
into sets of any requested mass and mapped measurably onto any prescribed Borel
probability law. This standard measure-space fact is the sole source-realization
fact used below.

## I.2. Exact minimax ratio for every standard source

For \(R \ge  1\) and a subset \(I\) of the atoms, put \(v_I=\sum_{i \in I}p_i\). Define

\[
\mathcal H_P(R)=\max_{I,\ 0\le u\le c}
 R(v_I+u)\exp(R(c-u))\prod_{i\notin I}(1+Rp_i).
\tag{S1}
\]

The expression is zero if \(v_I+u=0\). All products converge, because the sum of
their nonnegative logarithms is bounded by \(R A\). The maximum, rather than only
a supremum, exists. To see this, take a maximizing sequence, extract successively
a constant membership subsequence for each atom, and extract a convergent
subsequence for \(u\). The atom-mass tails and the logarithmic product tails are
uniformly bounded by \(\sum_{i>N}p_i\) and \(R \sum_{i>N}p_i\); consequently the resulting
diagonal limit preserves the expression. This also proves continuity jointly
with \(R\) on any compact positive interval.

**Theorem S1 (complete source formula and attainment).** The exact competitive ratio
attainable using source \(P\) is the unique number \(R_P\) in \([C,2]\) satisfying

\[
\mathcal H_P(R_P)=2.
\tag{S2}
\]

It is attained by a threshold policy with a first-small-item
residual-capacity transition. For every \(R \ge  1\), (S1) has the explicit form

\[
\mathcal H_P(R)=
\begin{cases}
 e^{R-1},& A\le R^{-1},\\
 R s_k e^{Rc}\displaystyle\prod_{i>k}(1+Rp_i),&A>R^{-1},
\end{cases}
\quad
s_k=\sum_{i\le k}p_i,\quad
k=\min\{j:s_j\ge R^{-1}\}.
\tag{S3}
\]

Thus the finite-source optimization does not require enumerating all subsets:
one sorts the masses and takes the first prefix crossing \(1/R\).

### I.2.1. Necessity for all online policies

Fix an \(R\)-competitive policy and an increasing finite grid from \(\alpha>1/2\)
to \(1\), with mesh \(\delta\). On this input every source realization accepts at
most one item. The initial acceptance event contains whole source atoms indexed
by some \(I\), together with nonatomic mass \(u\). Put \(v=v_I+u\). The one-item
prefix forces \(v>0\).

Let the policy run on the full grid. If the current expected gain is \(S\) and
a new acceptance group of total mass \(w\) accepts at price \(x\), the immediately
preceding prefix implies \(x \le  R S+\delta\). Hence updating this group increases
\(R S+\delta\) by a factor at most \(1+R w\). If the group contains atoms of masses
\(r_j\) and nonatomic mass \(w_0\), then

\[
1+R\Bigl(w_0+\sum_j r_j\Bigr)
\le e^{Rw_0}\prod_j(1+Rr_j).
\tag{S4}
\]

For a countable group this follows by finite expansion followed by monotone
limits. Multiplying over the finitely many acceptance groups and inserting
any never-accepting source mass in the right-hand side gives

\[
1+\delta
\le (R\alpha v+\delta)
 e^{R(c-u)}\prod_{i\notin I}(1+Rp_i)
\le\alpha\mathcal H_P(R)+\delta e^R.
\tag{S5}
\]

The first inequality uses the final-prefix requirement \(R S \ge  1\). Let the
mesh tend to zero and then \(\alpha\) decrease to \(1/2\). Thus
\(\mathcal H_P(R)\ge 2\). The selected initial event and all later groups may change
from grid to grid; the maximum in (S1) makes such consistency unnecessary.
The lower-bound input is always finite and fixed before observing the source.

### I.2.2. Sorting and optimization of the initial event

For an admissible \((I,u)\) with \(v=v_I+u>0\), write \(F(I,u)\) for the
objective in (S1) at the fixed value of \(R\). Its logarithm is

\[
\log(Rv)+R(1-v)
 -\sum_{i\notin I}h(Rp_i)
\le R-1,
\tag{S6}
\]

where \(\log(Rv) \le  Rv-1\). If \(A \le  1/R\), include all atoms initially and take
\(u=1/R-A\). This is feasible since \(R\ge 1\), and gives equality in (S6). This proves
the first branch of (S3).

Assume now \(A>1/R\) and take a maximizer. Its initial mass obeys \(v\ge 1/R\):
if \(v<1/R\), increasing \(u\) while possible improves the objective; if all diffuse
mass is already initial, adding any remaining atom improves it, because

\[
\frac{F(I\cup\{j\},u)}{F(I,u)}
=\frac{v+p_j}{v(1+Rp_j)}>1.
\tag{S7}
\]

Moreover \(u=0\). If \(v>1/R\) and \(u>0\), decreasing \(u\) a little improves
\(\log F\), whose derivative with respect to \(u\) is \(1/v-R<0\). If \(v=1/R\)
and \(u>0\), at least one atom remains outside, since \(A>1/R\); adding it leaves
the objective unchanged by (S7), and then decreasing \(u\) improves it. Both
contradict maximality.

For every included atom of size \(a\), removal cannot improve the maximum. Thus

\[
v-a\le 1/R.
\tag{S8}
\]

If \(a\) is included and \(d>a\) is excluded, replacing \(a\) by \(d\) changes the
objective by a factor whose comparison with one has the sign of

\[
(d-a)(1+Ra-Rv)\ge0.
\tag{S9}
\]

An infinite maximizing \(I\) is impossible: if \(v>1/R\), (S8) fails for sufficiently
small included atoms; if \(v=1/R\), some atom is excluded and is larger than a
sufficiently small included atom, making (S9) strictly positive. Therefore a
maximizer is finite. Swapping out-of-order atoms finitely many times, preserving
maximality after every swap, gives a prefix \(I=\{1,\ldots,k\}\). For prefix objectives,

\[
\frac{F_{k+1}(R)}{F_k(R)}
=\frac{s_k+p_{k+1}}{s_k(1+Rp_{k+1})},
\tag{S10}
\]

which is greater than, equal to, or less than one according as
\(s_k < 1/R\), \(s_k=1/R\), or \(s_k>1/R\). Since \(A>1/R\), the crossing prefix is
finite and maximizes the expression. An exact crossing may tie with the next
prefix; the displayed minimum convention is valid. This proves (S3).

### I.2.3. Existence and uniqueness of the root

Each positive objective in (S1), divided by \(R\), is nondecreasing in \(R\).
Consequently, for \(R'>R>0\),

\[
\mathcal H_P(R')\ge (R'/R)\mathcal H_P(R),
\tag{S11}
\]

so \(\mathcal H_P\) is strictly increasing wherever positive. It is continuous by
the compactness and tail argument above. Inequality (S6) gives
\(\mathcal H_P(C)\le e^{C-1}=2\). Putting the entire source into the initial event
gives \(\mathcal H_P(2)\ge 2\). This proves the unique root in \([C,2]\).

### I.2.4. Exact attainment, including infinite tails and endpoints

Suppose first \(A>1/R_P\). Take the crossing prefix in (S3), with mass \(v=s_k\).
Assign all its atoms threshold \(1/2\); enumerate the remaining atoms in any
order as \(r_1,r_2,\ldots\). Define

\[
z_0=R_Pv/2,\qquad
z_j=z_{j-1}(1+R_Pr_j).
\tag{S12}
\]

Assign atom \(r_j\) threshold \(z_{j-1}\). By the root equation,

\[
z_\infty=\tfrac12R_Pv\prod_j(1+R_Pr_j)=e^{-R_Pc}\le1.
\tag{S13}
\]

Map the nonatomic component to the threshold measure with density
\(dt/(R_P t)\) on \((z_\infty,1)\). Its mass is exactly \(c\). Every atom threshold is
strictly below one unless the corresponding tail is empty. If \(z_0=1/2\), the
first tail atom also has threshold \(1/2\) and simply merges with the initial
threshold mass. Zero-length intervals have no effect. If the tail is infinite,
its thresholds increase to \(z_\infty\); no additional atom at that limit is
introduced. If \(c=0\), the limit may be one, which causes no missing mass.

If \(A\le 1/R_P\), the root is \(C\). Include all atoms and nonatomic mass
\(1/C-A\) at threshold \(1/2\), and map the remaining mass to \(dt/(C t)\) on
\((1/2,1)\). This is the original exact harmonic law realized from the prescribed
source.

The following measure version of the partition transfer verifies that these
laws achieve their claimed ratio on the full knapsack model. It also avoids
interchanging a limit of policies with a worst-input supremum.

## I.3. A countable and continuous partition-transfer lemma

Partition \([1/2,1]\), up to endpoints, into disjoint left-closed gaps and their
complement. A gap \([t,t+d)\) is assigned to its left endpoint \(t\). On the
complement assign each point to itself. Let \(\tau(x)\) be this assignment, so
\(1/2 \le  \tau(x) \le  x\), and assume the gaps arise in increasing order, as in
(S12). Define an unnormalized measure

\[
\mu=\delta_{1/2}+\tau_*\bigl(dx/\tau(x)\bigr),
\qquad R=\mu([1/2,1]).
\tag{S14}
\]

This includes finite partitions, countably many gaps, and intervening continuous
pieces. It satisfies

\[
\int t\,\mu(dt)=1,
\qquad
\int_{t\le M}t\,\mu(dt)\ge M
\quad(1/2\le M\le1).
\tag{S15}
\]

Indeed the first integral is \(1/2+\int_{1/2}^1 dx=1\). For the second, every
\(x\le M\) has \(\tau(x)\le M\), so at least length \(M-1/2\) is included. Also

\[
R=1+\int_{1/2}^1\frac{dx}{\tau(x)}\ge1+\log2>3/2.
\tag{S16}
\]

**Lemma S2 (general partition transfer).** Draw the threshold from \(\mu/R\),
accept the first large item meeting it, and greedily fill the remaining capacity
at the first positive item of size at most \(1/2\). Then the policy is
\(R\)-competitive on the full proportional unbounded-knapsack model.

**Proof.** On all-large inputs of maximum \(M\), (S15) gives expected gain at
least \(M/R\). A first positive item \(m\le 1/3\) produces realized load exceeding
\(2/3\ge 1/R\). For \(1/3< m\le 1/2\), set \(a=1-m\) and \(d=2m\) (the letter \(d\) here is
a clipping endpoint). An empty realization takes exactly two copies and reaches load \(d\). If a large item of size \(u\ge t\) was accepted, greedy filling has load greater than \(1-m=a\) and at least \(u\ge t\). Thus, in either case, the resulting load is at least \(\phi(t)=\min\{d,\max\{a,t\}\}\). Using the first identity in (S15),

\[
\int\phi(t)\mu(dt)
=1+\int(a-t)_+\mu(dt)-\int(t-d)_+\mu(dt).
\]

The initial atom supplies an increase of at least
\(a-1/2=(1-d)/2\). For the loss, the initial atom contributes zero and

\[
\int(t-d)_+\mu(dt)
=\int_{\tau(x)>d}\Bigl(1-\frac d{\tau(x)}\Bigr)dx
\le(1-d)^2,
\tag{S17}
\]

since \(\tau(x)>d\) implies \(x>d\), the integration set has length at most \(1-d\),
and \(\tau(x)\le 1\). Therefore the clipped integral is at least
\(1+(1-d)/2-(1-d)^2 \ge  1\). Normalizing gives gain at least \(1/R\); the offline
optimum of every continuation is at most one. This proves the lemma. All
integrands are nonnegative or bounded on a compact interval, so countable gaps
and their limit endpoints are covered directly. □

For (S12), the initial gap is \([1/2,z_0)\), each subsequent gap is
\([z_{j-1},z_j)\), and the last interval \((z_\infty,1)\) is continuous. Its measure
(S14) has initial mass \(R_Pv\), atom masses \(R_P r_j\), and density \(dt/t\).
Thus it is exactly \(R_P\) times the source-realizable law constructed above.
This completes Theorem S1.

## I.4. Exact source-loss spectrum and quantitative stability

If \(A\le 1/C\), Theorem S1 gives \(R_P=C\). Conversely equality in (S6) requires
initial mass \(1/C\) and no atoms outside the initial event, so \(R_P=C\) forces
\(A\le 1/C\). This gives the exact-attainment boundary as part of the complete minimax function.

If \(A>1/C\), then \(R_P>C\) and the second branch of (S3) holds at the root.
Indeed, the alternative \(A\le 1/R_P\) would give \(R_P=C\). Let \(s\) be its crossing
prefix mass. Taking logarithms in (S2) gives the exact identity

\[
\boxed{
R_P-C=h(R_Ps-1)+\sum_{i>k}h(R_Pp_i).
}
\tag{S18}
\]

The first term is the penalty for excess initial mass; all other terms are the
atomic-resolution penalty after initial acceptance. The diffuse part has no
such penalty. These are source probabilities, not assumed policy-threshold
parameters: the all-policy lower bound already established their necessity.

For \(x\ge 0\), integration of \(h'(x)=x/(1+x)\) gives

\[
\frac{x^2}{2(1+x)}\le h(x)\le\frac{x^2}{2}.
\tag{S19}
\]

Since \(R_P\le 2\), (S18) is uniformly equivalent, with explicit positive constants,
to \((R_Ps-1)^2+R_P^2 \sum_{i>k}p_i^2\). In particular one may use lower coefficient
\(1/6\) and upper coefficient \(1/2\) for the whole expression.

For comparisons that do not require knowing the root, evaluate (S3) at \(C\).
If \(A>\theta\), let \(k_C=\min\{k:s_k\ge\theta\}\) and define

\[
D_C(P)=h(C(s_{k_C}-\theta))+
\sum_{i>k_C}h(Cp_i)
=\log2-\log\mathcal H_P(C).
\tag{S20}
\]

Set \(D_C(P)=0\) when \(A\le \theta\). Then

\[
\boxed{D_C(P)\le R_P-C\le2D_C(P).}
\tag{S21}
\]

To justify both constants, (S11) gives logarithmic growth at least
\((R'-R)/2\) on \([C,2]\). In the nontrivial case \(A>\theta\), the relevant prefix
indices on the whole interval \([C,2]\) are at most \(k_C\), so there are only
finitely many change points. On every fixed-prefix interval the logarithmic
derivative is

\[
\frac1R+c+\sum_{i>k}\frac{p_i}{1+Rp_i}
\le\frac1R+1-s_k\le1.
\]

The last inequality uses \(s_k\ge 1/R\). The derivative is also at least
\(1/R\ge 1/2\). The maximum is continuous at prefix changes by (S10). Integration
on the finitely many intervals gives
\((R'-R)/2 \le  \log H(R')-\log H(R) \le  R'-R\). At the root this is (S21).

## I.5. Effective computation and certified countable-tail truncation

For \(K\) positive atoms plus specified diffuse mass, sorting requires
\(O(K \log K)\) comparisons. Each evaluation of (S3) requires at most \(O(K)\)
arithmetic operations, and bisection on \([C,2]\) yields additive error \(\eta\) in
\(O(\log(1/\eta))\) evaluations. This is an arithmetic complexity statement. For
rational masses with no diffuse part, evaluating a candidate rational \(R\)
uses rational arithmetic and products of at most \(K\) factors, with polynomial
bit growth; rational bisection initialized on \([1,2]\) is also polynomial in the input bit
length, \(K\), and \(\log(1/\eta)\). No claim of a radical expression for the root is
made. With diffuse mass, certified evaluation additionally needs certified
exponential/logarithmic arithmetic.

For a countable source merge every atom after \(N\) into a single atom of mass
\(\tau_N=\sum_{i>N}p_i\), retaining the same diffuse part; call the resulting source
\(P_N\). A deterministic coarsening of randomness cannot improve competitive
performance, so \(R_{P_N}\ge R_P\). If \(A\le \theta\), both ratios are \(C\). Otherwise,
once \(N\) includes the optimal initial prefix at \(R_P\),

\[
0\le R_{P_N}-R_P\le4\tau_N^2.
\tag{S22}
\]

Indeed use the old initial prefix as a feasible choice for the coarsened
source at \(R_P\). The ratio of its new objective to the old one is

\[
\frac{1+R_P\tau_N}{\prod_{i>N}(1+R_Pp_i)}.
\]

Its logarithmic loss is between zero and
\(R_P\tau_N-\log(1+R_P\tau_N)\le R_P^2\tau_N^2/2\le2\tau_N^2\).
The logarithmic derivative lower bound \(1/2\) then gives (S22). Sorting of the
coarsened atom list may change; this only increases its maximum relative to
the feasible prefix used in the argument. Thus (S22) does not incorrectly
presume that the merged tail remains the smallest atom.

## I.6. An information-spectrum lemma for a fixed trimmed mass

This section is stated independently of knapsack for use in other prefix
selection models. Fix \(\alpha \in (0,1)\) and \(\kappa>0\). For a countable probability
vector \(w=(w_i)\) in nonincreasing order, let

\[
k=\min\{j:s_j\ge\alpha\},\quad s_j=\sum_{i\le j}w_i,
\quad T_\alpha(w)=\sum_{i>k}w_i^2,
\]

and define

\[
\mathcal D_{\alpha,\kappa}(w)
=h(\kappa(s_k-\alpha))+\sum_{i>k}h(\kappa w_i).
\tag{S23}
\]

Write \(a_\alpha(w)=-\log w_k\). It is a lower \(\alpha\)-quantile of the random
information \(I=-\log w_Z\): \(\Pr(I< a_\alpha)<\alpha\le\Pr(I\le a_\alpha)\).
One has \(0\le s_k-\alpha\le w_k\) and, by (S19),

\[
\frac{\kappa^2}{2(1+\kappa)}T_\alpha(w)
\le\mathcal D_{\alpha,\kappa}(w)
\le\frac{\kappa^2}{2}\{T_\alpha(w)+w_k^2\}
\le \kappa^2 e^{-a_\alpha(w)}.
\tag{S24}
\]

The final inequality uses \(T_\alpha\le w_k \sum_{i>k}w_i\le w_k\) and \(w_k\le 1\).
For any \(U>a_\alpha(w)\), all excluded atoms having information at most \(U\)
have squared masses at least \(e^{-U}\) times their masses. Hence

\[
T_\alpha(w)\ge e^{-U}
\bigl(1-s_k-\Pr\{I>U\}\bigr)_+.
\tag{S25}
\]

One can similarly restrict to any information band strictly above
\(a_\alpha(w)\); all atoms in that band are excluded from the prefix.

**Lemma S3 (IID information spectrum).** Let \(P=(p_j)\) be a countable discrete
law, and let \(w^{(n)}\) be the ordered atom masses of \(P^{\otimes n}\). Let
\(H=\mathbb E[-\log p_Z]\), allowing \(H=+\infty\).

* For every nondegenerate \(P\),

\[
\lim_{n\to\infty}-\frac1n\log
\mathcal D_{\alpha,\kappa}(w^{(n)})=H.
\tag{S26}
\]

* If \(0< V=\operatorname{Var}(-\log p_Z)<\infty\), then \(H<\infty\) and

\[
-\log\mathcal D_{\alpha,\kappa}(w^{(n)})
=nH+\sqrt{nV}\,\Phi^{-1}(\alpha)+o(\sqrt n).
\tag{S27}
\]

Here \(\Phi\) is the standard normal distribution function. No nonlattice
assumption, local central limit theorem, or special arrangement of equal
probability words is required. The result concerns deterministic block length
\(n\) and a fixed source independent of every online input.

**Proof of the first-order statement.** The information of a word is the sum
\(I_n=\sum_{j=1}^n(-\log p_{Z_j})\). For finite \(H\), the weak law gives
\(I_n/n\to  H\) in probability. Hence its fixed interior quantile \(a_n\) satisfies
\(a_n/n\to  H\). A nondegenerate countable probability law has a largest atom
\(p_{\max}<1\); thus \(w_k\le p_{\max}^n\to 0\) and \(s_k\to  \alpha\).
The upper bound in (S24) gives
\(\liminf_n[-\log D]/n\ge H\). For any \(\delta>0\), set \(U=n(H+\delta)\) in (S25).
The bracket tends to \(1-\alpha>0\), so (S24)'s lower bound gives
\(\limsup_n[-\log D]/n\le H+\delta\). Let \(\delta\) decrease to zero.
If \(H=\infty\), the nonnegative information variables obey
\(I_n/n\to  \infty\) in probability: apply the law of large numbers to their
bounded truncations, whose means increase without bound. Therefore every
fixed interior quantile satisfies \(a_n/n\to  \infty\); (S24) gives (S26) in
the extended sense.

**Proof of the second-order statement.** The ordinary central limit theorem
gives

\[
\frac{a_n-nH}{\sqrt{nV}}\longrightarrow
z_\alpha=\Phi^{-1}(\alpha).
\tag{S28}
\]

This quantile conclusion follows from continuity and strict increase of the
limiting normal CDF, and therefore includes arithmetic information laws.
The final inequality in (S24) implies

\[
\liminf\frac{-\log D-nH}{\sqrt{nV}}\ge z_\alpha.
\]

For any \(\delta>0\), the band
\(nH+\sqrt{nV}(z_\alpha+\delta)< I_n\le nH+\sqrt{nV}(z_\alpha+2\delta)\) lies strictly
above \(a_n\) for all sufficiently large \(n\). Its probability tends to the
strictly positive number
\(\Phi(z_\alpha+2\delta)-\Phi(z_\alpha+\delta)\). All its atoms belong to the excluded
tail, so

\[
T_\alpha(w^{(n)})\ge
e^{-nH-\sqrt{nV}(z_\alpha+2\delta)}
\Pr\{I_n\text{ is in this band}\}.
\]

Use (S24)'s lower bound, then let \(\delta\) decrease to zero. This proves (S27).
The initial overshoot cannot upset the upper bound because it is at most one
word atom and appears squared. No estimate of individual lattice masses is
needed. □

**Degenerate variance.** If \(V=0\), all positive probabilities of a discrete
law are equal, so it is uniform on a finite number \(d\) of atoms. For \(d\ge 2\),
\(K=d^n\), \(k=\lceil\alpha K\rceil\), and

\[
\mathcal D_{\alpha,\kappa}(w^{(n)})
\sim\frac{\kappa^2(1-\alpha)}{2K}.
\tag{S29}
\]

The overshoot term is \(O(K^{-2})\), whereas the tail term is
\((K-k)h(\kappa/K)=\kappa^2(1-\alpha)/(2K)+O(K^{-2})\). A deterministic one-atom source
does not satisfy (S29), because its maximal atom does not tend to zero.

## I.7. Shannon entropy and varentropy govern a primitive discrete source

An algorithm may inspect \(n\) IID symbols from a fixed discrete source before
or during the input, but uses at most those \(n\) symbols on every realization.
Their product is its global source; conversely every policy using that product
law is permitted. Thus adaptive reading of at most \(n\) symbols has exactly the
same optimum \(R_n=R_{P^{\otimes n}}\). Put \(\varepsilon_n=R_n-C>0\).

**Theorem S4 (primitive-source exponent and second order).** For every
nondegenerate countable discrete source,

\[
\lim_{n\to\infty}\frac{-\log\varepsilon_n}{n}=H(P),
\tag{S30}
\]

allowing infinite entropy. If \(0< V(P)<\infty\),

\[
\boxed{
-\log\varepsilon_n
=nH(P)+\sqrt{nV(P)}\,\Phi^{-1}(1/C)+o(\sqrt n).
}
\tag{S31}
\]

**Proof.** Apply Lemma S3 with \(\alpha=\theta=1/C\) and \(\kappa=C\). Its deficit is
exactly \(D_C(P^{\otimes n})\) from (S20). The multiplicative bounds (S21) alter
the negative logarithm by at most \(\log2\), which is negligible in both limits.
Purely atomic product sources cannot attain \(C\), so \(\varepsilon_n\) is strictly
positive and the logarithms are defined. □

For a uniform \(d\)-symbol primitive source with \(d\ge 2\), the sharper result is

\[
\boxed{
\varepsilon_n\sim\frac{C\log2}{2}\,d^{-n}.
}
\tag{S32}
\]

To prove the exact constant rather than only a constant-factor bound, write
\(K=d^n\). At the root, \(k=\lceil K/R_n\rceil\) and \(s=k/K\). The exact loss (S18) is

\[
\varepsilon_n=h(R_n s-1)+(K-k)h(R_n/K).
\]

Here \(0\le R_n s-1< R_n/K\) except for harmless exact-equality endpoints.
The first term is \(O(K^{-2})\). Since \(R_n\to C\), the second term is
\([C^2(1-1/C)/2]K^{-1}(1+o(1))\), which gives (S32).
The constant is different from the old optimum with freely chosen probabilities
on \(K\) modes, whose loss is \(((\log2)^2/2)K^{-1}(1+o(1))\). Imposed equal atoms
and optimizable mode probabilities are different resources.

Let \(N_P(\eta)=\min\{n\ge1:R_n-C\le\eta\}\) for a nondegenerate source with finite
positive \(H\) and finite positive \(V\). Product-source refinement makes \(R_n\)
nonincreasing. Inverting (S31) gives

\[
N_P(\eta)=\frac{\log(1/\eta)}H
-\frac{\sqrt V\,\Phi^{-1}(1/C)}{H^{3/2}}
\sqrt{\log(1/\eta)}
+o\!\left(\sqrt{\log(1/\eta)}\right),
\tag{S33}
\]

For a formal inversion,
bracket the proposed real-valued approximation by plus/minus \(\delta\sqrt L\),
\(L=\log(1/\eta)\), use (S31) at the rounded integers, and then let \(\delta\) decrease
to zero. This avoids assuming strict monotonicity or differentiating an
asymptotic remainder.

## I.8. A nonatomic component causes finite-block exact attainment

For a general standard primitive source with total atomic mass \(A\), its
\(n\)-fold product has total atomic mass exactly \(A^n\): the product is atomic
precisely when every coordinate belongs to an atom. All remaining product
components are nonatomic. Consequently

\[
\boxed{R_{P^{\otimes n}}=C\quad\Longleftrightarrow\quad A^n\le1/C.}
\tag{S34}
\]

If \(A<1\), the smallest positive block length giving exact performance is
\(\min\{n\ge1:A^n\le1/C\}\); for \(A=0\) it is one. If \(A=1\), no finite block attains
\(C\), even when the single-symbol entropy is infinite. Thus there are two
different mechanisms: finite exact attainment from any nonzero nonatomic
component after enough independent copies, and asymptotic approximation
governed by the information spectrum for purely discrete sources.

# Part II. Search and the outside-option boundary

## II.0. Model and conventions

Fix real numbers

\[
0< a< M<\infty,\qquad 0\le b\le a.
\]

Offers form an arbitrary fixed finite nonempty sequence in \([a,M]\), of unknown length. On seeing an offer, a policy either accepts it, terminating with that payoff, or rejects it irrevocably. If it never accepts, it receives an exogenous outside-option payoff \(b\) when the sequence ends. The offline payoff is the largest offer. The adversary does not see the realized random source. All policies may depend on the entire observed history. A ratio \(R\) means expected payoff at least the largest offer divided by \(R\), on every finite sequence. An empty sequence can be admitted separately with both benchmarks equal to \(b\), without changing any conclusion.

The policy's entire randomization is a prescribed standard probability space. Its positive atomic masses are \(p_1,p_2,\ldots\), with a finite or countable index set, and its remaining atomless mass is

\[
c=1-\sum_i p_i.
\]

Conditional on the source outcome, the policy is deterministic. Standardness is used only to partition the atomless part into any requested masses and to realize a specified one-dimensional distribution on it. No computational representation of an arbitrary real source is asserted. For \(I\) a subset of the atomic indices put \(p(I)=\sum_{i\in I}p_i\), and set \(d=a-b\).

The case \(b=0\) is zero-fallback online selection. The case \(b=a\) has the minimum-price fallback of classical online search. This is not an assertion that the intermediate outside-option model is the same as a model that grants a price-dependent last-offer payoff. A mandatory terminal offer of value \(a\) realizes the classical endpoint; exogenous salvage \(b< a\) is a distinct assumption.

## II.1. Exact minimax functional of every standard source

For \(R\ge1\), define

\[
\mathcal H_{a,b,\mu}(R)=
\max_{I,\ 0\le t\le c}
\left[(R-1)b+Rd\bigl(p(I)+t\bigr)\right]
e^{R(c-t)}\prod_{i\notin I}(1+Rp_i).
\tag{T1.1}
\]

If there are no atoms, the maximum is only over \(t\). If \(b=0\) and the initial mass \(p(I)+t\) is zero, that candidate has value zero. Infinite products converge because \(0\le\log(1+Rp_i)\le Rp_i\).

**Theorem T1.** The best competitive ratio using precisely the available source is attained and equals the unique \(R_\mu>1\) satisfying

\[
\mathcal H_{a,b,\mu}(R_\mu)=M-b.
\tag{T1.2}
\]

The lower bound covers all history-dependent policies, not merely threshold policies. A threshold map from the prescribed source attains the bound on arbitrary, not necessarily increasing, offer sequences.

### Proof: existence of a maximum and a root

For countably many atoms, identify subsets with \(\{0,1\}^{\mathbb N}\). The maps \(I\mapsto p(I)\) and \(I\mapsto\sum_{i\notin I}\log(1+Rp_i)\) are continuous in the product topology: their tail sums converge uniformly in \(I\). The product with the compact interval \([0,c]\) is compact. Thus (T1.1) is a maximum, including for countably many atoms. The same bounds, uniformly on compact \(R\)-intervals, prove that \(\mathcal H\) is continuous.

Write \(v=p(I)+t\). At \(R=1\), a candidate is at most

\[
d v e^{1-v}\le d< M-b.
\]

Here \(v e^{1-v}\le1\) on \([0,1]\). Every nonzero candidate is strictly increasing in \(R\), and taking all source mass initially gives \(Ra-b\), tending to infinity. Therefore \(\mathcal H\) is strictly increasing on \([1,\infty)\) and has the unique root claimed.

### Proof: a single deterministic mesh yields the all-policy lower bound

Fix an \(R\)-competitive policy and run all its source realizations on the same complete increasing grid

\[
a=x_0< x_1<\cdots< x_N=M,\qquad x_{j+1}-x_j=\delta.
\]

Let \(F_j\) be the expected payoff on the prefix ending at \(x_j\), including payoff \(b\) for every realization that has not accepted. Prefix consistency holds because the horizon is unknown and the policy cannot see future offers. If a group of source mass \(w\) first accepts at \(x_j\), then

\[
F_j=F_{j-1}+w(x_j-b).
\]

The preceding prefix's guarantee gives \(x_j\le R F_{j-1}+\delta\). Define \(B_j=R F_j-b\). It follows that

\[
B_j+\delta\le (1+Rw)(B_{j-1}+\delta).
\tag{T1.3}
\]

At the first offer, let \(I\) be the atoms accepting and let \(t\) be the atomless mass accepting. Then

\[
B_0=(R-1)b+Rd\bigl(p(I)+t\bigr).
\]

For each later acceptance group, its multiplier is at most the product of \(1+Rp_i\) over its atomic members, times \(e^{Ru}\) for its atomless mass \(u\). This follows by repeatedly using \(1+x+y\le(1+x)(1+y)\) and \(1+x\le e^x\), and then passing to an increasing limit for a countable group. Atoms and atomless mass that never accept may be added to this upper bound. The endpoint guarantee gives \(B_N\ge M-b\), so

\[
M-b+\delta
\le (B_0+\delta)e^{R(c-t)}\prod_{i\notin I}(1+Rp_i)
\le \mathcal H(R)+\delta e^R.
\]

Let \(N\to\infty\), hence \(\delta\to0\). This proves \(\mathcal H(R)\ge M-b\). The grid is an oblivious finite input; no choice is conditioned on the realized source. The accepting partition may change with the grid, which is harmless because the maximum and mesh error bound are uniform.

### Proof: exact threshold construction

Take a maximizing \((I,t)\) at the root, and put

\[
v=p(I)+t,\qquad B=(R-1)b+Rd v.
\]

One can choose a maximizing pair with \(B\ge d\). Indeed, if \(B< d\) and an atom \(p_j\) remains outside \(I\), moving it into \(I\) increases the objective, because

\[
B+Rd p_j-B(1+Rp_j)=Rp_j(d-B)>0.
\]

If instead atomless mass remains, increasing \(t\) has positive logarithmic derivative \(Rd/B-R\). If no mass remains, then \(B=Ra-b\ge a-b=d\), a contradiction. For \(d=0\) the inequality is automatic.

Assign threshold \(a\) to the selected initial mass \(v\). Enumerate the remaining atoms in any order. Starting with \(z=B\), assign the next atom \(p_i\) the threshold \(b+z\), then replace \(z\) by \(z(1+Rp_i)\). If there are infinitely many such atoms, the thresholds increase to a finite limit; their product converges. After these atoms the current surplus endpoint is

\[
z_A=B\prod_{i\notin I}(1+Rp_i).
\]

Map the remaining atomless source to thresholds with density

\[
\frac{1}{R(x-b)}\,dx,
\qquad b+z_A< x< M.
\tag{T1.4}
\]

By the root equation the integral of (T1.4) is exactly \(c-t\). When \(c=t\), the interval is empty and its endpoint equals \(M\). All thresholds are legal because the first noninitial threshold is \(b+B\ge a\), and subsequent endpoints do not exceed \(M\). Equal thresholds at \(a\) cause no problem; they simply combine their masses.

For every threshold \(T\), accept the first offer at least \(T\), or receive \(b\) if no such offer arrives. If an input has largest offer \(x\), its expected payoff is at least

\[
F(x)=b+\int_{T\le x}(T-b)\,d\mu.
\tag{T1.5}
\]

Immediately after the initial mass is counted, \(RF-b=B\), so \(RF\) reaches the first subsequent threshold. At an atom assigned threshold \(b+z\), the quantity \(RF-b\) increases from \(z\) to \(z(1+Rp_i)\), exactly the next surplus endpoint. Thus \(RF(x)\ge x\) throughout every interval between atomic thresholds. Passing to monotone limits proves the same inequality at an accumulation point. Along (T1.4), \(dF/dx=1/R\), so equality propagates to \(M\). Before any noninitial threshold, \(RF=b+B\ge x\) is sufficient. Hence (T1.5) is at least \(x/R\) for every input. This completes the proof. ∎

### Finite-source evaluation needs only sorted prefixes

For finitely many atoms sorted as \(p_1\ge\cdots\ge p_K\), there is a maximizing subset in (T1.1) of the form \(\{1,\ldots,k\}\). This is an optimization statement, not an assumption on a policy.

To prove it, fix an optimal initial set and atomless allocation. If an included atom has mass \(p\), removing it cannot improve the objective, and therefore its current \(B\) satisfies \(B\le d(1+Rp)\). If an excluded atom has mass \(q>p\), exchanging them changes the numerator, after multiplying by the positive denominator \(1+Rq\), by

\[
R(q-p)\bigl[d(1+Rp)-B\bigr]\ge0.
\]

Successive exchanges produce a prefix. If \(d=0\), the empty prefix is optimal. For any fixed prefix of mass \(s_k\), its best atomless initial allocation is

\[
t_k=\operatorname{clip}_{[0,c]}
\left(\frac{a-Rb}{Rd}-s_k\right)
\quad(d>0).
\tag{T1.6}
\]

Thus a finite source can be evaluated by sorting, scanning the \(K+1\) prefixes, and one monotone scalar root search. Exact comparison of transcendental real expressions and a polynomial bit-complexity bound are not asserted. In the purely finite case, every candidate at rational \(R,a,b\) is rational.

For a purely atomic finite source, the scan simplifies further. Let \(B_k=(R-1)b+Rd s_k\) be the initial budget of the first \(k\) atoms. Adding the next atom of mass \(p\) changes the candidate by the positive factor

\[
\frac{B_k+Rd p}{B_k(1+Rp)},
\]

whenever \(B_k>0\); it increases the objective exactly when \(B_k< d\), and decreases it exactly when \(B_k>d\). If \(B_k=0< d\), adding a positive atom increases the zero candidate directly. Therefore, for \(d>0\) and \(Rb< a\), the first sorted prefix whose mass is at least \((a-Rb)/(Rd)\) is optimal. If \(Rb\ge a\) or \(d=0\), the empty prefix is optimal. A prefix with budget exactly \(d\) may tie its immediate successor. For a positive target, the chosen prefix has mass \(s_k\) satisfying

\[
\frac{a-Rb}{Rd}\le s_k\le\frac{a-Rb}{Rd}+p_k.
\tag{T1.7}
\]


## II.2. Continuous optimum, outside-option boundary, and exact attainment

Let \(R_{\mathrm{crit}}=R_{\mathrm{crit}}(a,M,b)\) denote the best ratio when arbitrary standard randomization is available. Taking a wholly atomless source in (T1.1) gives

\[
\mathcal H_\infty(R)
=\max_{0\le v\le1}\bigl[(R-1)b+Rd v\bigr]e^{R(1-v)}.
\tag{T2.1}
\]

For \(d>0\), the maximizing initial mass is

\[
v_*(R)=\left[\frac{a-Rb}{Rd}\right]_+.
\tag{T2.2}
\]

The positive part never exceeds one for \(R\ge1\). When \(d=0\), set \(v_*(R)=0\). Direct differentiation of (T2.1) gives

\[
\mathcal H_\infty(R)=
\begin{cases}
d\exp\!\left(\dfrac{a(R-1)}d\right),&Rb\le a,\quad d>0,\\[4pt]
b(R-1)e^R,&Rb\ge a.
\end{cases}
\tag{T2.3}
\]

At \(Rb=a\), the expressions and their logarithmic derivatives agree. The unrestricted optimum is the unique root \(\mathcal H_\infty(R_{\mathrm{crit}})=M-b\). Equivalently:

* If \(b=0\), then \(R_{\mathrm{crit}}=1+\log(M/a)\) and \(v_*=1/R_{\mathrm{crit}}\).
* If \(0< b< a\) and \(M-b<(a-b)e^{a/b}\), then
  \[
  R_{\mathrm{crit}}=1+\frac{a-b}{a}\log\frac{M-b}{a-b},
  \qquad R_{\mathrm{crit}}b< a,
  \qquad v_*:=v_*(R_{\mathrm{crit}})>0.
  \tag{T2.4}
  \]
* If \(0< b\le a\) and \(M-b\ge(a-b)e^{a/b}\), interpreting the right side as zero at \(b=a\), then
  \[
  b(R_{\mathrm{crit}}-1)e^{R_{\mathrm{crit}}}=M-b,\qquad R_{\mathrm{crit}}b\ge a,\qquad v_*=0.
  \tag{T2.5}
  \]

In particular, at \(b=a\), the established classical ratio is

\[
R_{\mathrm{crit}}=1+W\!\left(\frac{M/a-1}{e}\right),
\tag{T2.6}
\]

where \(W\) is the nonnegative inverse of \(u\mapsto ue^u\). Formula (T2.6) is included for orientation, not claimed as new.

**Theorem T2 (source-attainment criterion).** A prescribed standard source attains the unrestricted ratio \(R_{\mathrm{crit}}\) if and only if its total atomic mass satisfies

\[
\sum_i p_i\le v_*.
\tag{T2.7}
\]

Thus in the positive-initial-mass regime some atomic randomness is harmless, while at and beyond the outside-option boundary any positive atomic mass prevents exact optimality.

**Proof.** For every candidate in (T1.1), replacing each remaining atomic factor \(1+R_{\mathrm{crit}}p_i\) by \(e^{R_{\mathrm{crit}}p_i}\) gives the corresponding candidate in (T2.1). Equality requires every atom to be placed initially, because \(\log(1+x)< x\) for \(x>0\). The scalar maximum (T2.1) has the unique maximizing initial mass \(v_*\), including \(v_*=0\) at the boundary. Compactness guarantees that equality of maxima is actually achieved and is not merely a limiting supremum. Therefore all atoms must fit into initial mass \(v_*\). Conversely, if they do, place all atoms initially, fill the initial mass to \(v_*\) with atomless source, and use the rest for (T1.4). ∎

For a fixed \(a< M\), there is a unique critical outside option \(b_c\in(0,a)\), specified by

\[
M-b_c=(a-b_c)e^{a/b_c},\qquad R_{\mathrm c}=a/b_c.
\tag{T2.8}
\]

Indeed, with \(\theta=M/a\) and \(\beta=b/a\), the right boundary is \(\theta=\beta+(1-\beta)e^{1/\beta}\), a continuous strictly decreasing function from infinity to one on \(0<\beta<1\). Positive initial mass occurs for \(b< b_c\), and none for \(b\ge b_c\).

## II.3. Exact deficit identities and entropy cost

Define the two nonnegative elementary functions

\[
g(y)=y-\log(1+y),\quad y\ge0,
\qquad
f(x)=x-1-\log x,\quad x>0.
\tag{T3.1}
\]

Their useful bounds are

\[
\frac{y^2}{2(1+y)}\le g(y)\le\frac{y^2}{2},
\qquad
f(x)=\frac{(x-1)^2}{2}+O(|x-1|^3)\quad(x\to1).
\tag{T3.2}
\]

The bounds for \(g\) follow by integrating \(g'(y)=y/(1+y)\).

If \(d>0\) and \(Rb< a\), set \(\kappa=(R-1)b/d\) and, for a positive candidate \(H_{I,t}(R)>0\) in (T1.1), \(x=\kappa+Rv>0\). Algebra gives the exact identity

\[
\log\mathcal H_\infty(R)-\log H_{I,t}(R)
=f(x)+\sum_{i\notin I}g(Rp_i).
\tag{T3.3}
\]

The atomless part contributes no loss. For a purely atomic source at its root, provided \(R_\mu b< a\), maximizing in (T3.3) yields

\[
\frac{a}{d}(R_\mu-R_{\mathrm{crit}})
=\min_I\left\{
f\!\left(\frac{(R_\mu-1)b}{d}+R_\mu p(I)\right)
+\sum_{i\notin I}g(R_\mu p_i)
\right\}.
\tag{T3.4}
\]

The minimum in (T3.4) is over sets with positive argument of \(f\). When \(b=0\), this excludes the empty initial set; its zero candidate cannot maximize the positive source functional at a root. Thus no evaluation of \(f(0)\) or \(\log0\) is used.

If \(Rb\ge a\), the empty initial set and no atomless initial allocation maximize (T1.1): adding any mass cannot increase the objective because its current \(B\) is already at least \(d\). Consequently

\[
\mathcal H_\mu(R)=b(R-1)e^{Rc}\prod_i(1+Rp_i),
\quad
\log\mathcal H_\infty(R)-\log\mathcal H_\mu(R)
=\sum_i g(Rp_i).
\tag{T3.5}
\]

This remains valid at equality \(Rb=a\), even though a single-atom initial set can tie the empty set.

**Theorem T3 (Shannon cost).** Restrict now to a freely chosen finite or countable discrete global seed, and let \(H_{\min}(\varepsilon)\) be the infimum of its Shannon entropy among policies with ratio at most \(R_{\mathrm{crit}}+\varepsilon\). Then

\[
H_{\min}(\varepsilon)
=(1-v_*)\log(1/\varepsilon)+O(1).
\tag{T3.6}
\]

The constants depend on the fixed model parameters. In particular, the coefficient is one at and above \(b_c\), and is strictly smaller than one below \(b_c\).

**Proof of the lower bound.** Put \(R=R_{\mathrm{crit}}+\varepsilon\). An admissible source satisfies \(\mathcal H_\mu(R)\ge M-b\). In the positive-initial-mass regime, (T3.3) bounds its minimum deficit by \(a\varepsilon/d\). Hence some initial set has \(|x-1|=O(\sqrt\varepsilon)\), its tail mass is \(w=1-v_*+O(\sqrt\varepsilon)\), and (T3.2) gives \(\sum_{i\notin I}p_i^2=O(\varepsilon)\). The entropy of that tail alone satisfies, by normalizing it and using Shannon entropy at least collision entropy,

\[
-\sum_{i\notin I}p_i\log p_i
\ge w\log\frac{w}{\sum_{i\notin I}p_i^2}
\ge(1-v_*)\log(1/\varepsilon)-O(1).
\]

The error \(O(\sqrt\varepsilon\log(1/\varepsilon))\) is bounded. At and above the boundary, use (T3.5); it gives \(\sum_i p_i^2=O(\varepsilon)\), hence \(H\ge\log(1/\varepsilon)-O(1)\). The collision-entropy inequality follows from Jensen applied to \(-\log\), so it applies also to countable alphabets and infinite entropy.

**Proof of the upper bound.** Below the boundary, use one seed atom of mass \(v_*\) and \(K\) equal atoms totaling \(1-v_*\). With the heavy atom initially selected, (T3.3) at \(R=R_{\mathrm{crit}}\) has zero initial mismatch and tail deficit \(O(1/K)\). The candidate multiplier's logarithmic derivative is bounded below by a positive model constant near \(R_{\mathrm{crit}}\), so its root differs from \(R_{\mathrm{crit}}\) by \(O(1/K)\). Its entropy is the binary entropy of \(v_*\) plus \((1-v_*)\log K\). At and above the boundary use \(K\) equal atoms and (T3.5). Choosing \(K\) of order \(1/\varepsilon\) proves the upper bound. ∎

## II.4. The same iid random source has Shannon and collision phases

Fix a finite source alphabet with probabilities \(q_1,\ldots,q_L>0\), \(L\ge2\). A policy is allowed at most \(n\) draws from this source, and these draws are independent. It may request them adaptively while offers arrive. This is equivalent in power to a policy with the complete \(n\)-word drawn before the input: unused draws may be pre-sampled, and conversely pre-reading all \(n\) is allowed. The source word masses are

\[
p_w=\prod_{j=1}^n q_{w_j}.
\]

Define, in natural-log units,

\[
H=-\sum_iq_i\log q_i,\quad
V=\operatorname{Var}_q[-\log q_i],\quad
H_2=-\log\sum_iq_i^2.
\tag{T4.1}
\]

Write \(R_n\) for the exact minimax ratio and \(\varepsilon_n=R_n-R_{\mathrm{crit}}\). Purely atomic nontrivial sources have \(\varepsilon_n>0\) by T2.

**Theorem T4.**

1. If \(b< b_c\), hence \(v_*>0\), and \(V>0\), then
   \[
   -\log\varepsilon_n
   =nH+\sqrt{nV}\,\Phi^{-1}(v_*)+o(\sqrt n).
   \tag{T4.2}
   \]
2. If \(b\ge b_c\), including equality, then
   \[
   \varepsilon_n
   \sim\frac{R_{\mathrm{crit}}(R_{\mathrm{crit}}-1)}{2}
   \left(\sum_iq_i^2\right)^n.
   \tag{T4.3}
   \]
3. For a uniform source, in either regime,
   \[
   \varepsilon_n\sim\frac{R_{\mathrm{crit}}(R_{\mathrm{crit}}-1)}2L^{-n}.
   \tag{T4.4}
   \]

Thus for a nonuniform source the leading exponent changes from \(H\) to the strictly smaller \(H_2\) at the exact outside-option boundary. The model's unrestricted optimum \(R_{\mathrm{crit}}\) is continuous there; the exponent of approximation with a prescribed source is not. The limits are for fixed model parameters, so they are not asserted uniformly as \(b\uparrow b_c\).

### Proof of the collision phase, including the boundary

If \(R_{\mathrm{crit}}b\ge a\), then \(R_n\ge R_{\mathrm{crit}}\) puts every root in the no-initial-mass regime. At the boundary, strict \(R_n>R_{\mathrm{crit}}\) still gives the same conclusion. Equation (T3.5) becomes

\[
\log\frac{R_n-1}{R_{\mathrm{crit}}-1}+R_n-R_{\mathrm{crit}}
=\sum_w g(R_n p_w).
\tag{T4.5}
\]

Because \(\max_w p_w=(\max_iq_i)^n\to0\), the sum on the right is

\[
\frac{R_n^2}{2}\sum_w p_w^2\,(1+o(1)).
\]

The root converges to \(R_{\mathrm{crit}}\): the deficit at \(R_{\mathrm{crit}}\) is at most a constant times \(\sum p_w^2\), and the left side is increasing with derivative bounded below. Its derivative at \(R_{\mathrm{crit}}\) is \(1+1/(R_{\mathrm{crit}}-1)=R_{\mathrm{crit}}/(R_{\mathrm{crit}}-1)\). Since \(\sum_w p_w^2=(\sum_iq_i^2)^n\), (T4.3) follows.

### Proof of the positive-initial-mass phase

For large \(n\), \(R_n b< a\). First, choose a sorted initial prefix whose mass first crosses \(v_*(R_{\mathrm{crit}})\). Its overshoot is at most \(\max p_w\), and (T3.3) bounds its deficit at \(R_{\mathrm{crit}}\) by \(O(\max p_w)\). A positive derivative bound as in T3 yields \(R_n-R_{\mathrm{crit}}\to0\).

Choose an optimal sorted initial prefix at \(R_n\), of mass \(s_n\), and let \(p_k\) be its last atom. Addition and removal comparisons give

\[
1\le x_n:=\frac{(R_n-1)b}{d}+R_ns_n\le1+R_np_k.
\tag{T4.6}
\]

Thus \(s_n\to v_*\). The self-information of a random source word is

\[
S_n=-\log p_{Z_1\cdots Z_n}
=\sum_{j=1}^n(-\log q_{Z_j}).
\]

Its central limit theorem, with \(V>0\), implies that the information cutoff of this sorted prefix equals

\[
t_n=nH+\sqrt{nV}\,\Phi^{-1}(v_*)+o(\sqrt n).
\tag{T4.7}
\]

Partial selection of a tied probability level is permitted. CLT convergence to a continuous strictly increasing distribution ensures that jumps at the cutoff have vanishing total mass, so ties do not affect (T4.7). The same formula holds for a prefix first crossing exactly \(v_*(R_{\mathrm{crit}})\), which will be used for the upper bound on the deficit.

For that comparison prefix, its boundary atom has mass \(e^{-t_n+o(\sqrt n)}\); initial mismatch squared is at most a constant times its square, and its tail square sum is at most its largest remaining atom. Hence its deficit is at most \(e^{-t_n+o(\sqrt n)}\). The derivative bound converts this into \(\varepsilon_n\le e^{-t_n+o(\sqrt n)}\).

For the opposite inequality, use the optimal prefix. Fix \(\eta>0\). Source words whose self-information is between \(t_n+\eta\sqrt n\) and \(t_n+2\eta\sqrt n\) all lie outside that prefix. By the CLT their total probability is bounded below by a positive constant depending on \(\eta\). Each such word has probability at least \(e^{-t_n-2\eta\sqrt n}\). Therefore its tail square sum, and by (T3.2) its deficit, is at least a positive constant times \(e^{-t_n-2\eta\sqrt n}\). The exact identity (T3.4) relates the deficit to \(\varepsilon_n\). Letting \(\eta\downarrow0\) proves (T4.2). No nonlattice hypothesis or local limit theorem has been used.

For a uniform source with \(K=L^n\), (T4.6) gives initial overshoot \(O(1/K)\). The tail square sum is \((1-v_*)/K+o(1/K)\), while initial mismatch contributes \(O(1/K^2)\). Since

\[
1-v_* =\frac{a(R_{\mathrm{crit}}-1)}{R_{\mathrm{crit}}(a-b)},
\]

(T3.4) yields (T4.4) below the boundary. The collision-phase calculation gives the same formula above it. ∎

## II.5. A large-deviation crossover when the outside option approaches its boundary

This theorem resolves the nonuniformity excluded after T4. Fix \(a< M\) and a finite **nonuniform** positive probability vector \(q\). Define

\[
Z_2=\sum_iq_i^2,\quad Q_{2,i}=q_i^2/Z_2,\quad
s_2=\sum_iQ_{2,i}(-\log q_i),\quad
\tau_c=H_2-s_2=D(Q_2\|q)>0.
\tag{T5.1}
\]

Let \(X=-\log q_Z\), \(Z\sim q\), and define its finite-alphabet large-deviation rate function

\[
I(s)=\min\left\{D(r\|q):\ r\text{ is a probability vector},\
\sum_i r_i(-\log q_i)=s\right\}.
\tag{T5.2}
\]

For \(0\le\tau\le\tau_c\), let \(s_\tau\in[s_2,H]\) be the unique point satisfying \(I(s_\tau)=\tau\), with \(s_0=H\). The tilt calculation below proves strict monotonicity on this interval using the nonconstancy of \(X\).

Take a sequence \(b_n< b_c\) with \(b_n\to b_c\), and write \(R_{\mathrm{crit},n}=R_{\mathrm{crit}}(a,M,b_n)\) and

\[
v_n=\frac{a-R_{\mathrm{crit},n}b_n}{R_{\mathrm{crit},n}(a-b_n)}>0.
\]

Assume

\[
-\frac1n\log v_n\longrightarrow\tau\in[0,\infty].
\tag{T5.3}
\]

Monotone approach \(b_n\uparrow b_c\) is allowed but not necessary. Use exactly the \(n\)-fold source \(q^{\otimes n}\), and let

\[
\varepsilon_n=R_{q^{\otimes n}}(a,M,b_n)-R_{\mathrm{crit},n}.
\]

**Theorem T5.** The exponential approximation rate is

\[
\lim_{n\to\infty}-\frac1n\log\varepsilon_n
=E(\tau):=
\begin{cases}
s_\tau+\tau,&0\le\tau\le\tau_c,\\
H_2,&\tau\ge\tau_c.
\end{cases}
\tag{T5.4}
\]

For every \(\tau>\tau_c\), including \(\tau=\infty\), the stronger asymptotic holds:

\[
\varepsilon_n\sim\frac{R_{\mathrm c}(R_{\mathrm c}-1)}2Z_2^n.
\tag{T5.5}
\]

At \(\tau=\tau_c\), only the exponent in (T5.4) is claimed; subexponential details of \(v_n\) can influence the prefactor.

### Elementary finite-alphabet rate facts

Put \(z_i=-\log q_i\), and \(z_{\min}=-\log\max_iq_i>0\). For a word of type \(r\), its probability is \(e^{-nz(r)}\), where \(z(r)=\sum r_i z_i\). The number of such words is between \((n+1)^{-L}e^{nH(r)}\) and \(e^{nH(r)}\); the number of types is at most \((n+1)^L\). Here is an elementary proof of the word-count bounds. Write \(n_i=nr_i\). Under the product law with letter probabilities \(r_i\), every word of type \(r\) has probability \(e^{-nH(r)}\), which proves the upper bound. Moreover, the count vector \((n_i)_i\) is a mode of this multinomial law. Indeed, the ratio of the probability of any other count vector \((k_i)_i\) to its probability is

\[
\prod_i r_i^{k_i-n_i}\frac{n_i!}{k_i!}
=\prod_i n_i^{k_i-n_i}\frac{n_i!}{k_i!}\le1.
\]

The powers of \(n\) cancel because both count vectors sum to \(n\). For \(k_i>n_i>0\), its factor is \(\prod_{j=n_i+1}^{k_i}(n_i/j)\le1\); for \(k_i< n_i\), it is \(\prod_{j=k_i+1}^{n_i}(j/n_i)\le1\). A coordinate with \(n_i=0< k_i\) has probability zero, and a zero coordinate with \(k_i=0\) contributes one. Since there are at most \((n+1)^L\) count vectors, the mode has probability at least \((n+1)^{-L}\), which proves the lower word-count bound.

Multiplication by each word's probability gives a type probability between \((n+1)^{-L}e^{-nD(r\|q)}\) and \(e^{-nD(r\|q)}\). Multiplication by its squared probability gives a type square-mass sum between \((n+1)^{-L}e^{-n[D(r\|q)+z(r)]}\) and \(e^{-n[D(r\|q)+z(r)]}\). Summing over types introduces only another polynomial factor. Compactness of the probability simplex, continuity of the two exponents for positive \(q\), and approximation of a real vector by type vectors then give the following assertions. For a strict constraint one first chooses a real vector strictly inside the constraint and then approximates it by types; sending its distance to the boundary to zero supplies the matching lower estimate.


* For \(s\in(z_{\min},H)\), the lower information tail has exponent
  \[
  -\frac1n\log\Pr_q(S_n/n\le s)\longrightarrow I(s).
  \tag{T5.6}
  \]
* For a cutoff tending to \(s\), the residual squared-mass sum has exponent
  \[
  J(s)=\min_{r:z(r)\ge s}\{D(r\|q)+z(r)\}.
  \tag{T5.7}
  \]
  For the cutoffs used here, \(s\in[s_2,H]\) lies strictly inside the range of \(-\log q_i\). Consequently open or closed cutoff boundaries have the same limiting infimum: a boundary minimizer can be approximated by probability vectors with slightly larger information mean. A prefix that takes only part of a tied level leaves a square sum between the strict and the inclusive information tails. Both have exponent \(J(s)\), so partial ties have the same exponent as a full cutoff. This applies at both endpoints \(s=s_2\) and \(s=H\).

The identity

\[
D(r\|q)+z(r)=H_2+D(r\|Q_2)
\tag{T5.8}
\]

shows that \(J(s)=H_2\) for \(s\le s_2\). For \(s_2\le s\le H\), the constrained minimizer has the exponential-tilt form \(r_i\propto q_i^\beta\), with \(1\le\beta\le2\); either the Lagrange multiplier equations, or the identity obtained by subtracting its relative entropy, proves

\[
J(s)=I(s)+s.
\tag{T5.9}
\]

For completeness, if \(r^{(\beta)}_i=q_i^\beta/Z_\beta\) and \(z(r^{(\beta)})=s\), then

\[
D(r\|q)-D(r^{(\beta)}\|q)
=D(r\|r^{(\beta)})+(1-\beta)(z(r)-s).
\]

The tilted mean has derivative \(d z(r^{(\beta)})/d\beta=-\operatorname{Var}_{r^{(\beta)}}(z_i)<0\), so it parametrizes \([s_2,H]\) uniquely as \(\beta\) decreases from two to one. Along it, \(I(s)=-(\beta-1)s-\log Z_\beta\), and differentiation gives \(I'(s)=1-\beta<0\) for \(s< H\). This proves the existence and uniqueness of \(s_\tau\). At a fixed mean \(z(r)=s\), the first term gives the minimizer in (T5.2). For the objective in (T5.7), the corresponding difference is \(D(r\|r^{(\beta)})+(2-\beta)(z(r)-s)\), nonnegative whenever \(z(r)\ge s\) and \(\beta\le2\). This proves (T5.9) without assuming a differentiability theorem for a constrained optimization problem.

Two strict inequalities used below are

\[
\tau_c< z_{\min},\qquad 2z_{\min}>H_2,
\tag{T5.10}
\]

because \(Z_2>(\max_iq_i)^2\) and \(s_2\ge z_{\min}\). Also \(s_2>\tau_c\), since \(2s_2-H_2=H(Q_2)>0\).

### Uniform small-deficit bound

Near \(b_c\), all model constants stay in compact positive ranges. At \(R=R_{\mathrm{crit},n}\), choose a sorted source prefix first crossing \(v_n\). Its overshoot is at most the largest word mass \(e^{-nz_{\min}}\). Formula (T3.3) and (T3.2) bound its deficit by a constant times

\[
e^{-2nz_{\min}}+\sum_w p_w^2=O(Z_2^n).
\]

Its logarithmic derivative is bounded below uniformly, as in T3, so

\[
0<\varepsilon_n=O(Z_2^n).
\tag{T5.11}
\]

In particular, \(R_n\to R_{\mathrm c}\). The purely atomic source never attains \(R_{\mathrm{crit},n}\) exactly, by T2.

### Regime \(0\le\tau\le\tau_c\)

By (T5.10), both \(\varepsilon_n\) and the largest word mass are \(o(v_n)\). Thus the source root remains below the outside-option boundary for all sufficiently large \(n\); otherwise the root shift would have to erase an initial mass of order \(v_n\), contrary to (T5.11). More explicitly, \(v_*(R,b_n)\) has derivative \(-a/[R^2(a-b_n)]\), uniformly bounded and bounded away from zero near the boundary.

Choose an optimal sorted prefix at the source root. Its mass \(u_n\) satisfies

\[
v_*(R_n,b_n)\le u_n\le v_*(R_n,b_n)+p_k,
\]

by (T4.6). Hence \(u_n=v_n(1+o(1))\). The information threshold of a sorted prefix with this probability mass satisfies

\[
-\frac1n\log p_k\longrightarrow s_\tau.
\tag{T5.12}
\]

For \(\tau>0\), this follows by sandwiching its cumulative mass between fixed lower information tails and using (T5.6) and the strict decrease of \(I\) on \([s_2,H]\). At \(\tau=0\), exponentially small tails below \(H-\eta\) are too small to have mass \(v_n=e^{-o(n)}\), while the law of large numbers puts almost all mass below \(H+\eta\); send \(\eta\downarrow0\). Ties at the cutoff do not change these sandwiches.

The square-mass tail in the optimal deficit consequently has exponent \(J(s_\tau)=s_\tau+\tau\), by (T5.7)–(T5.9). Its initial mismatch is at most a constant times \(p_k^2\), whose exponent is \(2s_\tau>s_\tau+\tau\), using \(s_\tau\ge s_2>\tau_c\ge\tau\). Thus the initial mismatch is exponentially negligible. Bounds (T3.2) make the \(g\)-sum and square-mass sum equivalent up to fixed factors. Identity (T3.4), with \(b=b_n\), now proves (T5.4) in this regime, including \(\tau=\tau_c\).

### Regime \(\tau>\tau_c\)

If the source root is still below the boundary, an optimal sorted initial set \(A_n\) has

\[
\Pr_q(A_n)\le v_n+e^{-nz_{\min}}.
\tag{T5.13}
\]

Choose \(\eta>0\) so that \(\tau_c+\eta<\min\{\tau,z_{\min}\}\); this is possible by (T5.10). Under the tilted product source \(Q_2^{\otimes n}\), the mean of \(S_n/n\) is \(s_2\). Consequently

\[
\begin{aligned}
\Pr_{Q_2}(A_n)
&\le\Pr_{Q_2}(S_n< n(s_2-\eta))
 +e^{n(H_2-s_2+\eta)}\Pr_q(A_n)\\
&\longrightarrow0.
\end{aligned}
\tag{T5.14}
\]

The first term tends to zero by the law of large numbers; the second tends to zero by (T5.3), (T5.10), and (T5.13). Hence the noninitial square sum is \((1-o(1))Z_2^n\). The initial mismatch is \(O(e^{-2nz_{\min}})=o(Z_2^n)\). The exact deficit is therefore \((R_{\mathrm c}^2/2+o(1))Z_2^n\). Multiplying (T3.4) by \((a-b_n)/a\to(R_{\mathrm c}-1)/R_{\mathrm c}\) yields (T5.5).

If the source root is at or above the boundary, its initial set may be taken empty and (T3.5) gives the same deficit \((R_{\mathrm c}^2/2+o(1))Z_2^n\). Apply the mean value theorem to \(\log\mathcal H_\infty(R)\) between \(R_{\mathrm{crit},n}\) and \(R_n\). The logarithmic derivative is \(a/(a-b_n)\) below the boundary and \(R/(R-1)\) above it; both tend uniformly on this shrinking interval to \(R_{\mathrm c}/(R_{\mathrm c}-1)\). This again gives (T5.5). Alternating across the boundary along subsequences is therefore harmless. ∎

### Parametric form of the crossover

The nonconstant part of the curve needs no numerical inversion of a rate function. For \(1\le\beta\le2\), put

\[
Z_\beta=\sum_iq_i^\beta,\quad
r_i^{(\beta)}=q_i^\beta/Z_\beta,\quad
s_\beta=-\sum_i r_i^{(\beta)}\log q_i.
\]

Then

\[
\tau_\beta=-(\beta-1)s_\beta-\log Z_\beta,
\qquad
E(\tau_\beta)=s_\beta+\tau_\beta
              =-\log Z_\beta+(2-\beta)s_\beta.
\tag{T5.15}
\]

It joins \((0,H)\) to \((\tau_c,H_2)\). The constant continuation is \(H_2\). This curve concerns the accuracy of a minimax online policy driven by a prescribed random source; it is not a claim about source coding with arbitrary additional randomness.

# Part III. Exact entropy costs for designed knapsack seeds

## III.1. Entropy of a global seed

In this part the model is the proportional unbounded knapsack of Part I. Write
\(L=\log2\), \(C=1+L\), and \(q=L/C\). A finite or countably supported seed
\(Z\), independent of the input, determines a possibly history-dependent online
policy. For \(\alpha>0\), \(\alpha\ne1\), its Rényi entropy is
\[
H_\alpha(Z)=\frac{1}{1-\alpha}\log\sum_z\Pr(Z=z)^\alpha.
\]
Use Shannon entropy at \(\alpha=1\) and
\(H_\infty(Z)=-\log\max_z\Pr(Z=z)\) at infinity. Let
\(E_\alpha(\varepsilon)\) be the infimum of this entropy over all seeds and
policies with ratio at most \(C+\varepsilon\). Infinite entropies are allowed;
all asymptotics have \(\varepsilon>0\) and a fixed order \(\alpha\).

The original Shannon result specified its leading coefficient and a bounded
remainder. We determine the additive limit, the other fixed-order costs, and a
transition in their first correction. These are operational entropy costs of
unrestricted online policies. They are not obtained by assuming beforehand that
the policy is a quantized threshold. Classical Rényi entropy inequalities and
high-resolution quantization theory [WV10, KL11, K10] provide context; the
online feasibility constraint below is the additional ingredient.

## III.2. Exact resource budget and the finite-trace converse

Set \(R=C+\varepsilon\), and retain \(h(t)=t-\log(1+t)\).
The controlling finite vectors are
\[
\left(\frac{1+y}{R},\frac{x_1}{R},\ldots,\frac{x_k}{R}\right),\qquad
y\ge0,\quad x_i>0,\quad y+\sum_i x_i=R-1,
\quad h(y)+\sum_i h(x_i)\le\varepsilon.
\tag{E1}
\]
Every such vector is a sufficient seed for an \(R\)-competitive full-knapsack
policy. Conversely, every competitive policy yields finite deterministic
coarsenings of its seed satisfying the mass identity and the budget
\(\varepsilon+o(1)\), with entropy no larger than the seed's, at every stated
order. The grid limit giving \(o(1)\) is taken at fixed \(R\).

**Proof.** On a finite increasing grid from \(a>1/2\) to one with mesh
\(\delta\), let \(v\) be the initial acceptance mass, \(u_i\) the later first
acceptance masses, and \(r\) the never-accepting mass. The first prefix requires
\(v\ge1/R\). With \(S\) denoting current expected gain, an accepting group at
price \(t\) satisfies \(t\le RS+\delta\). Consequently
\[
(Rav+\delta)\prod_i(1+Ru_i)\ge1+\delta,
\qquad \prod_i(1+Ru_i)\le e^R.
\]
Merge the never-accepting event into the initial event, set \(v'=v+r\),
\(y=Rv'-1\), and \(x_i=Ru_i\). Then
\[
h(y)+\sum_i h(x_i)
=R-1-\log\left((1+y)\prod_i(1+x_i)\right)
\le R-1+\log a+o_\delta(1).
\]
First let \(\delta\downarrow0\) and then \(a\downarrow1/2\). Acceptance index
and the merge are deterministic functions of the seed. Coarsening decreases
all the stated entropies, by the power-sum inequalities for \(\alpha\ne1\),
the Shannon grouping identity, and the maximum-atom inequality. Countable
distributions follow by monotone limits. One applies a uniform bound with
budget \(\varepsilon+\eta\), then lets \(\eta\downarrow0\) at fixed
\(\varepsilon\); no compactness of policies or entropy minimizer is assumed.

For sufficiency the finite vector satisfies
\[
Rv\prod_i(1+Ru_i)
=\exp\left(R-1-h(y)-\sum_i h(x_i)\right)\ge2.
\]
The exact source formula in Part I therefore gives ratio at most \(R\), with
the full mixed-size transfer. If \(y=0\), two initial thresholds can coincide;
their source modes can be coalesced without changing the product. This does
not affect the existence of a legal policy. \(\square\)

Let \(\rho(\varepsilon)>0\) solve \(h(\rho)=\varepsilon\). The integral
formula for \(h\) implies
\[
\frac{t^2}{2(1+t)}\le h(t)\le\frac{t^2}{2},
\qquad \rho(\varepsilon)=\sqrt{2\varepsilon}+O(\varepsilon).
\]
Each budget coordinate \(y,x_1,\ldots,x_k\) in (E1) is at most \(\rho\). Put \(M=\sum_i x_i\) and
\(V=\sum_i x_i^2\). Uniformly over the feasible vectors,
\[
y^2+V\le2\varepsilon(1+\rho),\qquad
M=L+\varepsilon-y=L+O(\sqrt\varepsilon).
\tag{E2}
\]
Hölder interpolation gives
\[
\begin{array}{ll}
\sum_i x_i^\alpha\ge M^{2-\alpha}V^{\alpha-1},&0<\alpha<1,\\
\sum_i x_i^\alpha\le M^{2-\alpha}V^{\alpha-1},&1<\alpha<2,\\
\sum_i x_i^\alpha\le V^{\alpha/2},&\alpha\ge2.
\end{array}
\]
For the first inequality interpolate the moment of order one between orders
\(\alpha\) and two, and rearrange. Equal positive coordinates attain the first
two comparisons. Shannon entropy dominates collision entropy, so
\[
-\sum_i x_i\log x_i\ge M\log(M/V).
\tag{E3}
\]

## III.3. Exact additive constants at and below order one

**Theorem E-A.** For each fixed \(0<\alpha<1\),
\[
E_\alpha(\varepsilon)=\log(1/\varepsilon)
+\frac{(2-\alpha)\log L-\alpha\log C}{1-\alpha}
-\log2+o(1).
\tag{E4}
\]
At order one,
\[
E_1(\varepsilon)
=q\log(1/\varepsilon)+\log C+q\log(L/2)+o(1).
\tag{E5}
\]

**Proof.** For \(\alpha<1\), discard the positive initial power
\((1+y)^\alpha\), and apply (E2) and interpolation to obtain, uniformly,
\[
\sum_i x_i^\alpha\ge
L^{2-\alpha}(2\varepsilon)^{\alpha-1}(1+o(1)).
\]
Divide by \(R^\alpha\), take the logarithm and divide by \(1-\alpha\).
For Shannon entropy the vector's entropy is
\[
\log R-\frac{(1+y)\log(1+y)+\sum_i x_i\log x_i}{R}.
\]
Use (E3). Here \(M/R=q+O(\sqrt\varepsilon)\), and its error multiplied by
\(\log(1/\varepsilon)\) tends to zero. Also
\((1+y)\log(1+y)=O(\sqrt\varepsilon)\). This proves both lower bounds,
including their constants, via the trace converse.

For the upper bounds take
\[
y=0,\quad M=R-1,\quad
k=\left\lceil\frac{M^2}{2\varepsilon}\right\rceil,
\qquad x_i=M/k\quad(1\le i\le k).
\]
Then \(\sum_i h(x_i)\le M^2/(2k)\le\varepsilon\), so the seed is feasible.
Since \(k\sim L^2/(2\varepsilon)\), substitution in its exact entropy gives
(E4) and (E5). Integer rounding changes these expressions by \(o(1)\).
\(\square\)

## III.4. The transition at Rényi order three halves

**Theorem E-B.** The limiting higher-order cost is
\(\alpha\log C/(\alpha-1)\). Its first correction is as follows:
\[
E_\alpha(\varepsilon)
=\frac{\alpha\log C}{\alpha-1}
-\frac{2^{\alpha-1}L^{2-\alpha}}{\alpha-1}
 \varepsilon^{\alpha-1}+o(\varepsilon^{\alpha-1}),
\quad1<\alpha<\tfrac32.
\tag{E6}
\]
\[
E_{3/2}(\varepsilon)
=3\log C-\sqrt{18+8L}\,\sqrt\varepsilon+o(\sqrt\varepsilon).
\tag{E7}
\]
\[
E_\alpha(\varepsilon)
=\frac{\alpha\log C}{\alpha-1}
-\frac{\alpha\sqrt2}{\alpha-1}\sqrt\varepsilon+o(\sqrt\varepsilon),
\quad\alpha>\tfrac32.
\tag{E8}
\]
Each assertion fixes \(\alpha\); the remainders are not asserted uniform in
\(\alpha\) near either one or three halves.

**Proof.** For \(\alpha>1\), minimizing entropy amounts to maximizing
\[
T_\alpha=(1+y)^\alpha+\sum_i x_i^\alpha,
\qquad H_\alpha=
\frac{\alpha\log R-\log T_\alpha}{\alpha-1}.
\]
If \(1<\alpha<3/2\), the initial contribution beyond one is
\(O(\sqrt\varepsilon)=o(\varepsilon^{\alpha-1})\). Therefore
\[
T_\alpha\le1+L^{2-\alpha}(2\varepsilon)^{\alpha-1}
+o(\varepsilon^{\alpha-1}).
\]
The preceding equal-tail construction attains this asymptotic expression.
Expanding \(\log T_\alpha\) proves (E6).

If \(\alpha>3/2\), the tail power sum is \(o(\sqrt\varepsilon)\), by
the \(V^{\alpha-1}\) bound below order two and the \(V^{\alpha/2}\) bound
above it. Thus \(T_\alpha\le1+\alpha\sqrt{2\varepsilon}
+o(\sqrt\varepsilon)\). To attain it choose any
\(\delta=\delta(\varepsilon)\downarrow0\), set
\[
y=\rho((1-\delta)\varepsilon),\quad M=R-1-y,
\quad k=\left\lceil\frac{M^2}{2\delta\varepsilon}\right\rceil,
\quad x_i=M/k.
\]
This is feasible and has \(y\sim\sqrt{2\varepsilon}\), proving (E8).
The construction approaches an infimum; it does not assert an optimal finite
seed exists.

At \(\alpha=3/2\), Cauchy--Schwarz and (E2) give
\[
T_{3/2}-1\le\tfrac32 y+\sqrt L\sqrt V+O(\varepsilon)
\le\sqrt{\tfrac94+L}\sqrt{2\varepsilon}+o(\sqrt\varepsilon).
\]
For the upper entropy bound take
\[
t=\frac{3/2}{\sqrt{9/4+L}},\qquad y=t\sqrt{2\varepsilon},\qquad
k=\left\lceil\frac{(R-1-y)^2}{2\varepsilon(1-t^2)}\right\rceil,
\quad x_i=(R-1-y)/k.
\]
The quadratic upper bound on \(h\) proves feasibility. Also
\(V\sim2\varepsilon(1-t^2)\), attaining Cauchy--Schwarz to first order.
Expansion of the logarithm proves (E7). The change
\(\log R-\log C=O(\varepsilon)\) is smaller than each retained correction.
\(\square\)

The transition has a concrete origin in (E1). A larger initial seed atom costs
a quadratic amount of competitive slack, while the remaining probability must
be distributed among smaller atoms. Below order three halves the residual
power sum gives the leading improvement; above it the initial atom does; at
the critical order their optimization is simultaneous. This differs from a
claim about Rényi-constrained Euclidean quantization distortion.

## III.5. An exact minimum-entropy infimum

**Theorem E-C.** For \(0<\varepsilon<2-C\), with \(R=C+\varepsilon\) and
\(h(\rho)=\varepsilon\),
\[
E_\infty(\varepsilon)=\log R-\log(1+\rho).
\tag{E9}
\]
No finite or countably supported seed attains this infimum. In particular it
is \(\log C-\sqrt{2\varepsilon}+O(\varepsilon)\) near zero. At
\(\varepsilon=2-C\) a deterministic seed has entropy zero.

**Proof.** Since \(R<2\),
\(h(R-1)-\varepsilon=\log(2/R)>0\), so \(\rho< R-1<1\).
The largest coordinate of (E1) is its initial coordinate: it is at least
\(1/R\), whereas every tail coordinate is at most \(\rho/R<1/R\).
It is at most \((1+\rho)/R\). The trace coarsening followed by its grid limit
proves the lower bound. Taking \(y\uparrow\rho\) and dividing the residual
mass into sufficiently many equal tail coordinates proves the matching
infimum.

For nonattainment, a countable source has a largest positive atom. If this
atom were \((1+\rho)/R\), the maximizing prefix at the feasible value \(R\)
in (S3) would consist of that single atom, since it exceeds \(1/R\).
Its initial loss is exactly \(h(\rho)=\varepsilon\). Because that atom has
mass less than one, some residual atom has positive mass and strictly positive
loss. Consequently the exact source objective is less than two, contradicting
all-policy feasibility. This argument evaluates the source maximum at the
given feasible \(R\), which need not be its optimal root. \(\square\)

The entropy constants refer to a global countable seed. An exact additive
Shannon constant does not automatically equal an exact additive cost for
adaptively read fair bits; distribution simulation has its own redundancy.
Likewise the finite limiting costs above order one do not contradict the
impossibility of exact optimality for a countable seed: all these limits
approach zero slack through strictly positive values.

## Appendix A. Earlier resource statements as exact special cases

This appendix retains the established finite-mode and fair-bit statements. It distinguishes the resource models explicitly, so expanding to a prescribed general source does not discard the earlier conclusions.

### A.1. Freely chosen probabilities on at most \(K\) modes

For every integer \(K\ge1\), the best ratio over arbitrary source probabilities on at most \(K\) atoms is

\[
R_K=1+K(2^{1/K}-1).
\tag{A1}
\]

To prove necessity from Theorem S1, fix a maximizing initial set at a candidate ratio \(R\), let its mass be \(v\), and let the remaining positive atom masses be \(r_1,\ldots,r_m\), with \(m+1\le K\). The source functional is
\(Rv\prod_{i=1}^m(1+Rr_i)\). Append \(K-m-1\) unit factors. The \(K\) factors sum to \(R+K-1\), since \(v+\sum r_i=1\). AM–GM gives

\[
2\le Rv\prod_{i=1}^m(1+Rr_i)
\le\left(\frac{R+K-1}{K}\right)^K,
\]

which implies (A1). With \(r=2^{1/K}\), take source masses

\[
p_1=\frac r{R_K},\qquad
p_i=\frac{r-1}{R_K}\quad(2\le i\le K).
\tag{A2}
\]

They sum to one, and the candidate containing just the first atom has product \(r^K=2\). The source formula and its full-model threshold construction give sufficiency. Equivalently the thresholds are \(t_i=\frac12r^{i-1}\). Thus \(R_1=2\), \(R_2=2\sqrt2-1\), and
\(R_K-C\sim(\log2)^2/(2K)\).

### A.2. At most a fixed number of fair bits

Reading at most \(m\) fair bits, even adaptively during the input, is equivalent to having a uniform global seed on \(K=2^m\) words. One may pre-sample unused bits, and conversely read the entire word in advance. The exact ratio is the root

\[
\max_{1\le k\le K}\frac{Rk}{K}
\left(1+\frac RK\right)^{K-k}=2,
\qquad k=\min\{K,\lceil K/R\rceil\}
\text{ is a maximizer}.
\tag{A3}
\]

This follows directly from (S3). In particular, one fair bit has ratio two, whereas an optimally biased binary seed has ratio \(2\sqrt2-1\). The large-\(K\) gap in (A3) is \(C\log2/(2K)\) by (S32), rather than the free-probability constant in (A1).

### A.3. Expected adaptive fair-bit cost

Suppose a policy requests independent fair bits as the input arrives, with no fixed upper limit on their number. Charge the supremum over deterministic finite inputs of its expected number of requested bits. The least charge for ratio \(C+\varepsilon\) is

\[
\frac{\log2}{C}\log_2(1/\varepsilon)+O(1)
=q\log_2(1/\varepsilon)+O(1),\qquad q=\frac{\log2}{C}.
\tag{A4}
\]

For the converse, use the one finite increasing mesh in Part III. If the expected number of reads on that input is infinite, the lower bound holds. Otherwise the reader terminates almost surely on that input. Its terminal bit strings form a prefix code, and each terminal string of length \(\ell\) has probability \(2^{-\ell}\). Their Shannon entropy in bits equals the expected length. Acceptance index is a deterministic coarsening of the terminal string. The finite-trace entropy bound of Part III therefore bounds the expected reads from below. The mesh limit is taken at fixed \(\varepsilon\), followed by the small-error limit. No common stopping time or one global countable seed representation for all input histories is assumed in this argument.

For sufficiency, the finite seed used in Theorem E-A has entropy \(q\log_2(1/\varepsilon)+O(1)\). It can be sampled with expected fair-bit cost at most its entropy plus four. Here is a self-contained construction. Partition \([0,1)\) into adjacent intervals of lengths \(p_i\), generate the binary expansion of a uniform point, and stop when its current dyadic interval lies wholly within one partition interval. Boundary points are a null set. Conditional on output interval \(i\), failure after \(k\) bits has probability at most \(\min\{1,2^{1-k}/p_i\}\), since it requires proximity to an endpoint. Summing this tail bound gives conditional expected length at most \(\log_2(1/p_i)+4\). Averaging proves the claim, and sampling before the first arrival gives the upper bound in (A4). Modern sampling results such as [DS26] give stronger general guarantees, but those are not needed here.

At exact ratio \(C\), the supremum expected bit cost is infinite: any finite bound would contradict the lower bound for every \(\varepsilon>0\). This statement does not require infinite expected cost on each individual finite input. No exact additive constant for adaptive bit cost is asserted.

### A.4. Countable nonattainment and mixed-source attainment

For a purely atomic source, \(A=1>1/C\), and Theorem S1 forces \(R_P>C\), regardless of whether its Shannon entropy is finite. A standard source with nonatomic mass attains \(C\) exactly if and only if \(A\le1/C\). These preserve the established impossibility and mixed-source boundary. The new block criterion (S34) applies the same exact source theorem to products.

## Computational evidence and limitations

The mathematical statements are proved above; finite checks serve as implementation diagnostics. The source checks compare all subsets with the sorted-prefix formula on 1,900 instances using exact rational arithmetic. The 28,080 full mixed-size knapsack input checks use floating-point source roots and exact integer packing on a finite size grid; they are numerical diagnostics. A further 1,484 mixed-source comparisons also use floating point. The separate transfer script uses exact rational arithmetic to compare all subsets with the outside-option prefix formula on 1,320 instances, verify 4,560 pre-jump inequalities, and check 56,456 short search inputs in arbitrary order. These exhaust only the explicitly enumerated finite families.

The entropy and information-law script uses 130-digit arithmetic and compact binomial probability levels for a biased binary source. It checks feasibility of the constructed entropy vectors, evaluates exact source roots numerically, and displays convergence trends. It is not an interval-arithmetic certificate, and finite-block second-order convergence can be slow. No table of decimal values substitutes for an all-source or all-input proof.

The scope remains finite oblivious inputs, known source law, standard probability spaces, and unrestricted deterministic computation conditional on a source outcome. Nonproportional knapsack, source-dependent adversaries, a computational representation of arbitrary real sources, and extra randomization are excluded. The Gaussian expansion requires its stated moment conditions. The large-deviation crossover is proved for a finite nonuniform alphabet and an explicitly specified approach to the outside-option boundary. The entropy-order asymptotics fix the order before taking the competitive gap to zero.

## References

**[B25]** Hans-Joachim Böckenhauer; Matthias Gehnen; Juraj Hromkovič; Ralf Klasing; Dennis Komm; Henri Lotze; Daniel Mock; Peter Rossmanith; Moritz Stocker. *Online Unbounded Knapsack*. Theory of Computing Systems 69, article 14 (2025). [10.1007/s00224-025-10215-0](https://doi.org/10.1007/s00224-025-10215-0).

**[BKZ26]** Allan Borodin; Christodoulos Karavasilis; David Zhang. *Deterministically Simulating Barely Random Algorithms in the Random-Order Arrival Model*. arXiv:2510.18049v2, March 26, 2026. [Author source](https://arxiv.org/abs/2510.18049).

**[BPP20]** Marcin Bienkowski; Maciej Pacut; Krzysztof Piecuch. *An Optimal Algorithm for Online Multiple Knapsack*. ICALP 2020, LIPIcs 168, 13:1–13:17. [10.4230/LIPIcs.ICALP.2020.13](https://doi.org/10.4230/LIPIcs.ICALP.2020.13).

**[DS26]** Thomas L. Draper; Feras A. Saad. *Efficient Online Random Sampling via Randomness Recycling*. SODA 2026, 2473–2511. [10.1137/1.9781611978971.89](https://doi.org/10.1137/1.9781611978971.89).

**[EFKT01]** Ran El-Yaniv; Amos Fiat; Richard M. Karp; Gordon Turpin. *Optimal Search and One-Way Trading Online Algorithms*. Algorithmica 30, 101–139 (2001). [10.1007/s00453-001-0003-0](https://doi.org/10.1007/s00453-001-0003-0).

**[GV02]** Olivier Gossner; Nicolas Vieille. *How to play with a biased coin?*. Games and Economic Behavior 41(2), 206–226 (2002). [10.1016/S0899-8256(02)00507-9](https://doi.org/10.1016/S0899-8256(02)00507-9).

**[H08]** Masahito Hayashi. *Second-Order Asymptotics in Fixed-Length Source Coding and Intrinsic Randomness*. IEEE Transactions on Information Theory 54(10), 4619–4637 (2008). [10.1109/TIT.2008.928985](https://doi.org/10.1109/TIT.2008.928985).

**[HKKO24]** Mohammad Taghi Hajiaghayi; Dariusz R. Kowalski; Piotr Krysta; Jan Olkowski. *Online Sampling and Decision Making with Low Entropy*. IJCAI 2024, 4080–4088. [10.24963/ijcai.2024/451](https://doi.org/10.24963/ijcai.2024/451).

**[JLTZ21]** Zhihao Jiang; Pinyan Lu; Zhihao Gavin Tang; Yuhao Zhang. *Online Selection Problems against Constrained Adversary*. ICML 2021, PMLR 139, 5002–5012. [Author source](https://proceedings.mlr.press/v139/jiang21h.html).

**[K10]** Wolfgang Kreitmeier. *Error bounds for high-resolution quantization with Rényi-α-entropy constraints*. Acta Mathematica Hungarica 127, 34–51 (2010). [10.1007/s10474-010-9079-9](https://doi.org/10.1007/s10474-010-9079-9).

**[KH17]** Wataru Kumagai; Masahito Hayashi. *Second-Order Asymptotics of Conversions of Distributions and Entangled States Based on Rayleigh-Normal Probability Distributions*. IEEE Transactions on Information Theory 63(3), 1829–1857 (2017). [10.1109/TIT.2016.2645223](https://doi.org/10.1109/TIT.2016.2645223).

**[KK11]** Dennis Komm; Richard Královič. *Advice Complexity and Barely Random Algorithms*. RAIRO Theoretical Informatics and Applications 45, 249–267 (2011). [10.1051/ita/2011105](https://doi.org/10.1051/ita/2011105).

**[KKN15]** Thomas Kesselheim; Robert Kleinberg; Rad Niazadeh. *Secretary Problems with Non-Uniform Arrival Order*. STOC 2015, 879–888. [10.1145/2746539.2746602](https://doi.org/10.1145/2746539.2746602).

**[KL11]** Wolfgang Kreitmeier; Tamás Linder. *High-Resolution Scalar Quantization With Rényi Entropy Constraint*. IEEE Transactions on Information Theory 57(10), 6837–6859 (2011). [10.1109/TIT.2011.2165809](https://doi.org/10.1109/TIT.2011.2165809).

**[LPS09]** Julian Lorenz; Konstantinos Panagiotou; Angelika Steger. *Optimal Algorithms for k-Search with Application in Option Pricing*. Algorithmica 55, 311–328 (2009). [10.1007/s00453-008-9217-8](https://doi.org/10.1007/s00453-008-9217-8).

**[MSZ26]** Will Ma; David Simchi-Levi; Jinglong Zhao. *The Competitive Ratio of Threshold Policies for Online Unit-Density Knapsack Problems*. Management Science 72(7), 5681–5697 (2026); online October 17, 2025. [10.1287/mnsc.2023.01577](https://doi.org/10.1287/mnsc.2023.01577).

**[RW04]** Renato Renner; Stefan Wolf. *Smooth Rényi Entropy and Applications*. ISIT 2004. [10.1109/ISIT.2004.1365269](https://doi.org/10.1109/ISIT.2004.1365269).

**[SD26]** Michael Schwarz; Robert Dochow. *The Weighted k-Search Problem*. Mathematics 14(2), 206 (2026). [10.3390/math14020206](https://doi.org/10.3390/math14020206).

**[SNTB24]** Bo Sun; Hossein Nekouyan Jazi; Xiaoqi Tan; Raouf Boutaba. *Static Pricing for Online Selection Problem and its Variants*. Author preprint arXiv:2410.07378 (2024). [Author source](https://rboutaba.cs.uwaterloo.ca/Papers/Conferences/2023/sun-wine24.pdf).

**[ST20]** Yuta Sakai; Vincent Y. F. Tan. *Asymptotic Expansions of Smooth Rényi Entropies and Their Applications*. arXiv:2003.05545v1 (2020), author version. [Author source](https://arxiv.org/abs/2003.05545).

**[VG19]** Mehrdad Valizadeh; Amin Gohari. *Playing Games with Bounded Entropy*. Games and Economic Behavior 115, 363–380 (2019). [10.1016/j.geb.2019.03.013](https://doi.org/10.1016/j.geb.2019.03.013).

**[VG21]** Mehrdad Valizadeh; Amin Gohari. *Simulation of a Random Variable and its Application to Game Theory*. Mathematics of Operations Research 46(2), 452–470 (2021). [10.1287/moor.2020.1067](https://doi.org/10.1287/moor.2020.1067).

**[WV10]** Yihong Wu; Sergio Verdú. *Rényi Information Dimension: Fundamental Limits of Almost Lossless Analog Compression*. IEEE Transactions on Information Theory 56(8), 3721–3748 (2010). [10.1109/TIT.2010.2050803](https://doi.org/10.1109/TIT.2010.2050803).
