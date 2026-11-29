# Predictive Placement with Additive Portfolio Complexity

## Abstract

An online stream of n colored items must be placed irrevocably into exactly n
array positions. At each arrival a learner observes the current recommended
position of each of h permutation predictors and may use any empty actual
position. The cost of a completed array is its number of unequal adjacent
pairs. For realized support size K and best fixed-predictor cost C_*, we give a
causal randomized algorithm satisfying

\[
 \mathbb E C_A\le(3K^2+2)\bigl(2(\log2)C_*+2\log h\bigr)+2K^2+2.
\]

The algorithm does not know K, C_*, a final histogram, or future
recommendations. It applies to arbitrary predictor layouts, including
repeated color runs and arbitrarily fragmented empty regions. Its geometric
ingredient compresses every zero-increment epoch of a selected predictor by
the endpoint-color sets of its initial gaps. Chronological deletion of the
learner's completed epoch blocks yields a global cost account independent of
the selected predictor's historical cost. Classical small-loss weights and
low-switch sampling can then be implemented in the physical array.

For at most three colors, we also determine the total-cost minimax order on
the full original-model class C_*<=B:

\[
 V(n,h,B)=\Theta\!\left(\min\{B+\log(h+1),\log(n+1)\}\right),
 \qquad n\ge7,\ h\ge1,\ B\ge2.
\]

The upper policy needs no advance budget B. The lower bounds hold against
every randomized learner using arbitrary empty positions, with all complete
joint inputs fixed independently of its random seed. The result changes the
fixed-support budget guarantee from a product dependence to a sum dependence.
The coefficient on C_* is not one; the general small-portfolio additive-regret
question and the unrestricted deterministic multiplicative question remain
open. The dependence on K is not claimed sharp or uniform in a growing
alphabet.

## Reader's guide

Think of placing arriving colored tiles into a row of fixed, initially empty
boxes. Several advisers point to boxes in their own rows, but a box suggested
by an adviser may already be occupied in the learner's row. Good advice
therefore cannot simply be copied after switching advisers. The problem is
to preserve useful advice while respecting all previous placements.

The first theorem supplies this missing implementation. During a period of
zero boundary increase for one adviser, only one or two endpoint colors can
enter each of its original empty gaps. Pooling gaps by those color sets gives
at most $K^2$ monochromatic blocks in the order of the learner's empty boxes.
Older items may interrupt those blocks in the physical row. The proof pays
for that interference by deleting older periods first from the final row.
This deletion is an analysis of the finished placement, never an operation
performed by the online algorithm.

The second theorem asks a different question: if at least one adviser has
cost at most $B$, what total cost is unavoidable in the worst case? With
three colors the exact order is the smaller of $B+\log(h+1)$ and
$\log(n+1)$. The matching lower constructions are specially chosen streams,
whereas the upper algorithm works for every legal stream in the class.

### Notation

| Symbol | Meaning |
|---|---|
| $n$, $h$ | Number of arriving items/real positions, and number of predictors |
| $K$; $k$ | Realized number of colors; a fixed upper bound on that number |
| $C_A$, $C_j$, $C_*$ | Learner cost, cost of predictor $j$, and $\min_j C_j$ |
| $c(P)$ | Cost of a partial array after deleting all its empty positions |
| $\delta_{t,j}$, $\ell_{t,j}$ | Condensed-cost insertion increment and its positive-increment indicator |
| $F$, $S$, $P$ | Selected losses, changes of selected index, and number of tracking epochs |
| $B$, $V(n,h,B)$ | Comparator budget and worst-input optimal expected total cost |

An *epoch* is one uninterrupted compression period; a positive selected loss
ends it even when the predictor index does not change. The symbol $P$ for an
epoch count is local to Section 7; in the counterexample and Section 12 it
denotes a partial array. Independence is always with respect to the learner's
private random seed. No measure-theoretic prerequisites beyond finite
probability and conditional expectation are needed for the argument.

## 1. Problem, motivation and exact information boundary

At time t an item x_t and positions a_(1,t),...,a_(h,t) in [n] are observed.
For every j, the column (a_(j,1),...,a_(j,n)) is a permutation. Predictor j's
colored array puts x_t at a_(j,t). The learner chooses an empty position in
its own array, permanently. The terminal cost C is the number of adjacent
unequal colors. The comparison C_*=min_j C_j is to one fixed predictor chosen
in hindsight, not to a predictor allowed to change its identity over time.

The entire input and advice matrix is fixed before the learner's private
randomness is drawn. Predictors need not themselves be online algorithms:
their columns may be arbitrary fixed permutations correlated with the full
input. Only the current tuple is available to the learner. Our lower bounds
use causal predictors as a special case, so they do not gain force by hiding
unavailable randomization in the advice.

This is the uniform-metric online TSP/placement model of Bercea et al. [1].
Their multiple-prediction theorem gives a deterministic O(h) and randomized
O(1+log h) factor relative to C_*. The no-advice bound of Abrahamsen et al. [2]
is O(K log n) on K colors. For fixed K these yield the inherited budget upper
order min{B(1+log h),log n}. The present work improves it to
min{B+log(h+1),log(n+1)} and supplies matching lower bounds.

The new mechanism is needed because an algorithm cannot move its earlier
items when its preferred predictor changes. In particular, no uniform bound
on future transfer cost holds between arbitrary given prefix layouts. For
example, the same chronological prefix a,(b,c)^L can have arrays

\[
 P=a\,(b\,\square^M\,c)^L,
 \qquad Q=a\,\square^{LM}\,(bc)^L.
\]

Both condensed prefix costs equal 2L. The suffix a^(LM) increases P's cost by
exactly L and Q's by zero. This example identifies a boundary of the switching argument; it is not a
lower bound forcing the learner to build the layout P. Our accounting pays for the
algorithm's own chosen epochs over the whole run; it does not assert a
constant future transfer cost from an arbitrary prescribed P.

### Contributions and inherited components

| Component | Status and exact role |
|---|---|
| Frozen endpoint-set compression | New physical implementation for arbitrary zero-increment predictor epochs; no assumption of one interval, grouped words or known histogram |
| Chronological block accounting | New use of that compression to bound the whole final placement by a schedule's losses and switches; not a bound on each epoch's immediate cost |
| Small-loss weights and low-switch sampling | Classical methods [3–5], proved in the needed binary-loss form; not claimed as a new learning principle |
| Fixed-support budget frontier | New full-class consequence and matching classification, with an explicitly budgeted one-predictor lower family and the preserved perfect-portfolio lower construction |
| No-advice O(K log n) fallback | Published theorem [2], used as an explicitly cited ingredient in a budget-free robust wrapper |

### Scope

This article proves the general randomized implementation theorem and the
fixed-support budget classification. The unrestricted deterministic ratio
D(n,h) and the leading-one regret question remain open, as specified in
Section 17. Earlier perfect-expert, deletion-error and restricted
one-interval results are not claimed as contributions of this article.

## 2. Relationship to prior work

The closest placement-specific predecessor is [1], especially Section 4 and
Appendix B. It compacts insertions and remaps unused positions when changing
predictors. Its proof charges a phase and its transition by the selected
predictor's condensed cost accumulated so far, then uses a harmonic expected
number of selected predictors in a doubling epoch. That analysis gives the
product C_*(1+log h). Our construction uses the same permissible operation of
labelling currently empty positions in physical order, but changes the
within-epoch implementation: all original gaps with the same endpoint-color
set share one block, regardless of how often that type occurred in the
predictor's physical prefix. The whole-run deletion account is therefore
bounded by the number of color types, rather than by historical predictor
cost. The proof explicitly pays every crossing with older epochs.

Weighted majority and multiplicative-weights potential arguments are
classical [3]. Low-switch expert sampling with service-loss and switching-cost
guarantees is already present in online buffering [4]; more refined bounds
appear in [5]. Merely applying these algebraic bounds without a valid
physical placement implementation would not prove our theorem. The new
compression and global accounting are the bridge that was absent from the
earlier one-interval result and from the cited placement combiner.

Other multiple-prediction frameworks, such as the covering models in [6],
allow different monotone fractional decisions and do not directly realize
irrevocable choices in exactly n physical slots. Classical metrical task
systems [7] permit state transitions at an assigned movement cost. We do not
import their generic lower bounds to an algorithm that can build layouts
outside every predictor's state. The model distinction is substantive.

The friendly-cell forcing argument and no-advice logarithmic law are due to
[2]. The perfect-portfolio lower family is inherited from the earlier project
work and is restated with complete information-flow details. Our additional
budget construction ensures a single causal predictor has cost at most B on
every support word; matching the resulting two independent obstructions with
the new upper theorem establishes the stated total-cost frontier.

The source comparison is bounded. The official ESA 2024/2026 texts and the
relevant learning-framework sources were inspected in the recorded ranges.
For Olson's 2026 single-prediction follow-up [8], only an official-domain
indexed abstract was accessible in this round; no full-text exclusion claim
is made for it. A search that did not identify a prior identical theorem is
not a worldwide priority certificate.

## 3. Proof roadmap

First, record the observable indicator that a predictor's insertion creates
a new unequal boundary. Its total is at most the predictor's final cost.
Next, freeze one predictor's gap types at the start of an epoch and reproduce
its zero-increment requests in at most K^2 monochromatic virtual blocks in
the learner's actual empty positions. When the predictor incurs a positive
increment, the current item is consumed as a singleton and a new epoch may
start. A predictor switch also starts a new epoch.

The count of epochs is controlled by losses and switches. Delete completed
epoch blocks in chronological order from the final array to turn this count
into an exact physical cost bound. A sticky binary-loss weight process then
makes the expected number of losses and switches O(C_*+log h). Finally,
combine this result with a no-advice virtual engine, and give two explicit
oblivious lower families for the budget and portfolio-size terms.

## 4. General tracking theorem

There are `n >= 1` array positions and `h >= 1` predictors. At arrival
`t`, the common symbol `x_t` and all recommended positions `a_(j,t)` are
revealed. Every complete recommendation stream is a permutation of the
positions. The learner may choose any currently empty actual position,
without recourse. Its cost and every predictor cost are the numbers of
unequal adjacent symbols in their respective full arrays. Let `K` be the
number of distinct symbols actually occurring and `C_* = min_j C_j`.
The complete joint input/advice matrix is fixed independently of the
learner's private randomness.

**Theorem.** A causal randomized learner, requiring no advance value of
`K` or `C_*`, satisfies

    E C_A <= (3 K^2 + 2) (2 (ln 2) C_* + 2 ln h) + 2 K^2 + 2.

For `K=1` its actual cost is zero. For `h=1`, following the sole predictor
instead gives the exact cost `C_*`. In particular, for every fixed finite
alphabet bound `k`, the general original model has

    E C_A = O_k(C_* + 1 + ln h).

The theorem covers arbitrary expert prefixes, repeated color runs,
arbitrary positions in the current empty set, and arbitrary deterministic
complete advice matrices. Neither a known tail histogram nor publicly
announced monochromatic phases is supplied.

At fixed support size this improves the previously inherited `O(C_* (1+ln h))` general
randomized portfolio guarantee in regimes where both the comparator cost
and the portfolio size grow. It does not replace the coefficient of
`C_*` by one. Consequently it does not settle
`G_h^rand(n) = inf_A sup (E C_A-C_*)` at small `h`.

## 5. Observable binary losses

After the first item every predictor's partial array is nonempty. For
`t >= 2`, insert the current item into predictor `j`'s recommended
position. The change `delta_(t,j)` in its condensed cost is observable
from that item and the nearest already occupied neighbors, without any
future recommendation. The triangle inequality for the uniform metric
gives `delta_(t,j) in {0,1,2}`. Set

    ell_(t,j) = 1[delta_(t,j) > 0].

As the first item has cost zero and condensed costs telescope,

    sum_(t=2)^n ell_(t,j) <= sum_(t=2)^n delta_(t,j) = C_j.       (2.1)

For an internal gap with occupied endpoint colors `u,v`, a zero-change
insertion has color in the set `{u,v}`. For an outer gap the inserted
color must equal its sole occupied endpoint. No prediction about future
losses is involved in this test.

## 6. Frozen gap classes and an actual-slot compression lemma

Fix a start time `r >= 2` and an expert `j`. Partition all of its currently
empty physical positions into the maximal empty gaps of its current
partial array. To each gap assign its nonempty unordered endpoint color
set `S`; this has one or two elements. An inner gap with equal endpoint
colors and an outer gap both have a singleton set. Ignore empty gaps of
length zero. For each set `S`, let `m_S` be the total number of empty
positions in gaps of that type. These values sum to `M=n-r+1`.

Give colors their fixed order of first appearance. Enumerate the learner's
currently empty **actual** positions in their physical order,

    p_1 < p_2 < ... < p_M.

Partition this frozen virtual list into consecutive blocks `I_S` of
lengths `m_S`, in a fixed canonical order of their endpoint sets. There
is no movement of any occupied position. Each expert position that was
empty at time `r` keeps the endpoint set of its original gap as a frozen
label, even if subsequent insertions divide that gap.

Suppose the selected expert has zero condensed-cost increment at every
arrival in the current epoch. For its current recommended position,
read the frozen label `S`. Place the common arriving color as follows:

* for `S={u}`, use the leftmost empty position of the learner block `I_S`;
* for `S={u,v}` with `u< v`, place `u` at the leftmost empty position of
  `I_S`, and `v` at the rightmost empty position of `I_S`.

**Compression lemma.** These instructions always apply and are legal.
Within the frozen virtual order of this epoch, the ordinary items it
places occupy at most `K^2` filled monochromatic intervals. This bound
holds at every prefix at which the epoch is stopped.

**Proof.** A zero-cost insertion inside an old gap can only use a current
endpoint color. Inductively, every descendant gap's occupied endpoint
colors are contained in the original gap's endpoint set `S`. Its exterior
original endpoints stay fixed. Thus every zero-cost arrival assigned by
the expert to a physical position with frozen label `S` has its symbol
in `S`.

The expert's recommendations are distinct. Consequently the number of
arrivals assigned to a frozen class `S` never exceeds `m_S`. The learner
has put exactly that number of ordinary items into `I_S`, so the next
required actual position exists. Each class block has a left filled run
and a right filled run, separated by an empty middle interval, or is full.
A singleton class contributes at most one monochromatic interval and a
two-color class at most two. There are at most `K` singleton sets and
`binom(K,2)` two-color sets; hence the number of intervals is at most

    K + 2 binom(K,2) = K^2.

The empty positions used here are actual physical positions; the virtual
ordering only labels them. QED.

**Important boundary.** The lemma does NOT bound the actual online
condensed-cost increase of an epoch by a constant. Earlier epochs can
occupy many intervening positions. The bound concerns monochromatic
intervals after earlier epoch items have been deleted, and is used by
the whole-run accounting below. Thus it does not contradict the existing
same-prefix `P/Q` switching barrier.

## 7. A pathwise tracker for an arbitrary selected-expert schedule

Place the first item in any fixed actual slot. For `t>=2`, let `J_t` be
an expert index supplied before the current tuple is examined. Start a
new epoch if no epoch is open or if `J_t` differs from the expert of the
open epoch. At that moment construct the frozen classes and actual blocks
from Section 6, using the states before arrival `t`.

If `ell_(t,J_t)=0`, perform the compression placement. If
`ell_(t,J_t)=1`, instead put the item in any empty actual slot, record it
as a singleton, and close the epoch after this item. The next arrival
will start a new epoch even if its selected expert is unchanged. The
offending item is never reconsidered or assigned to two observation
windows. All expert partial arrays are updated using their original
advice streams, whether or not they are selected.

Let

    F = sum_(t=2)^n ell_(t,J_t),
    S = #{t: 2<=t< n and J_(t+1) != J_t}.

There are at most `P <= 1+F+S` ordinary epochs, counting even a newly
opened epoch that immediately fails and contains no ordinary item.

**Pathwise bound.** For every complete legal input and every selected
index schedule,

    C_A <= 2 K^2 (1+F+S) + 2F + 2.                            (4.1)

**Proof.** Consider the final actual array, and delete its items in epoch
chronological order: first the initial singleton, then the ordinary
items of the first epoch, then its failure singleton if present, then
the next epoch, and so on. At the moment an epoch's ordinary items are
deleted, all positions occupied before its start have already been
deleted. The remaining physical order is exactly the frozen virtual
order used at its start, with future items now filling its initially
empty positions. Its ordinary items occupy at most `K^2` monochromatic
intervals in this order by the compression lemma. Later items occur only
in positions left empty during that epoch and cannot split a filled
interval of its ordinary items.

Deleting a monochromatic interval can reduce the adjacent-inequality
cost by at most two, including at an array endpoint. The same is true
for a singleton. Thus all ordinary epochs can be charged at most
`2 K^2 P`, the `F` failure singletons at most `2F`, and the initial
singleton at most two. Once all items have been deleted the cost is zero.
Summing these deletion inequalities proves (4.1). QED.

The proof is a spatial amortization over the learner's own chosen epochs.
It is not a claim about transferring between arbitrary previously given
physical layouts at a uniformly bounded future cost.

## 8. Binary-loss weights with a causal sticky coupling

Initialize all expert weights equally before time two. With
`eta=ln 2`, use

    w_(t,j) = 2^(-sum_(s=2)^(t-1) ell_(s,j)),
    p_(t,j) = w_(t,j) / sum_i w_(t,i).

Choose `J_2` from `p_2`. After observing the complete loss vector at time
`t`, update the weights and couple `J_(t+1)` with `J_t` by a maximal
coupling of `p_t` and `p_(t+1)`. Explicitly, from state `j`, keep `j` with
probability `min{1,p_(t+1,j)/p_(t,j)}`. If it is not kept, sample from
the positive differences `(p_(t+1,i)-p_(t,i))_+`, normalized by their sum.
When the difference mass is zero, keep the index. This is a causal
algorithm using only information available through time `t`.

For a fixed complete input, all loss vectors and distributions `p_t` are
deterministic. The coupling has marginal law `J_t ~ p_t`, and

    Pr(J_(t+1) != J_t) = TV(p_t,p_(t+1)).

Write `r_t = sum_j p_(t,j) ell_(t,j)`. The update normalizer is
`Z_t=1-r_t/2`. Losing experts' probabilities decrease and winning experts'
probabilities increase. The total probability removed from losers is

    TV(p_t,p_(t+1))
      = r_t - r_t/(2 Z_t)
      = r_t(1-r_t)/(2-r_t)
      <= r_t/2.                                             (5.1)

This includes `r_t=0` and `r_t=1`, when the switch probability is zero.
Consequently

    E F = sum_(t=2)^n r_t,
    E S <= (1/2) sum_(t=2)^(n-1) r_t <= (1/2) E F.           (5.2)

Normalize initial total weight to one. The final total weight is at
least `h^(-1) 2^(-L_*)`, where
`L_* = min_j sum_(t=2)^n ell_(t,j) <= C_*` by (2.1). On the other hand,

    ln W_final = sum_(t=2)^n ln(1-r_t/2)
                 <= -(1/2) sum_(t=2)^n r_t.

Comparison gives

    E F <= 2 ln h + 2 (ln 2) L_*
         <= 2 ln h + 2 (ln 2) C_*.                           (5.3)

Substituting (5.2)-(5.3) into (4.1) gives exactly the theorem.

The independent fixed-input condition is essential to this particular
marginal proof. No claim for an adversary observing the learner's private
selected indices or actual placements is being made.

## 9. Implementation and claim boundaries

The construction is finite. Each frozen map can be obtained from the
selected expert's observed partial array by scanning its empty gaps.
Blocks are allocated over the learner's actual currently empty slots.
The unchanged original advice streams suffice to compute all losses.
Integer powers of two and finite rational probability vectors specify
the coupling exactly. No copied expert slot is assumed vacant in the
learner array, and no already occupied learner slot is moved.

The fresh contribution is the endpoint-set compression of arbitrary
zero-increment expert epochs, together with chronological deletion
accounting that makes small-loss and low-switch expert learning usable
in the original irreversible-placement model. Multiplicative weights,
maximal coupling, and the elementary small-loss inequality are classical
methods and are not claimed as new principles.

By the tracking theorem just proved, for every fixed alphabet bound k, there is a causal randomized learner
T, with no supplied histogram, future recommendations or comparator budget,
such that

\[
 \mathbb E C_T\le a_k C_*+b_k\log h+c_k,\qquad
 a_k=2(3k^2+2)\log2,\quad b_k=2(3k^2+2),\quad c_k=2k^2+2.
 \tag{BF.1}
\]

All logarithms in this article are natural unless a base is displayed. This is
a bound on total cost with a constant coefficient on C_*. It is not a bound
of the form C_* plus a small additive regret.

## 10. Exact minimax definition and statement

For integers n>=7 and h>=1 and a real budget B>=2, let I(n,h,B) be the class of
complete joint input/prediction streams in the original placement model with
at most three realized colors and C_*<=B. A stream is fixed independently of
the learner's private random bits. Every predictor column is a permutation of
[n]. Let

\[
 V(n,h,B)=\inf_A\ \sup_{I\in\mathcal I(n,h,B)}\mathbb E C_A(I).
 \tag{BF.2}
\]

The infimum ranges over arbitrary causal randomized policies that can choose
any empty actual position. It does not restrict the learner to a predictor's
state, an endpoint rule or a prescribed phase structure.

**Theorem BF (sharp total-cost budget frontier).** There are positive absolute
constants c and C such that, simultaneously for all n>=7, h>=1 and B>=2,

\[
 c\min\{B+\log(h+1),\log(n+1)\}
 \le V(n,h,B)\le
 C\min\{B+\log(h+1),\log(n+1)\}.
 \tag{BF.3}
\]

The upper bound can be realized, up to an absolute change in C, by a single
causal policy knowing n and h but not B, a final histogram, or a good predictor.
It applies to every legal joint input with at most three colors, not just to
the long monochromatic phases used in the lower bounds.

For every fixed k>=3 the same order holds for the analogous class with at most
k colors, with an upper constant depending on k. The three-color lower bounds
are already contained in that class. We do not claim constants uniform in k.

## 11. A robust wrapper that does not receive B

Let A0 be the deterministic no-prediction algorithm of Abrahamsen et al.
(ESA 2024, Claim 13), which has C_A0<=K log_2 n for realized support K>=2.
This established no-advice theorem is an explicitly cited input, not a new
result. T denotes the tracker in (BF.1), run on the original h predictors.

Run A0 and T as independent virtual placement engines, each with its own
n-slot array. At every arrival both engines produce their current legal
recommendation. Apply a fresh independent copy of T, now with h=2, to those
two recommendation streams. Only the outer engine's position is used in the
actual array. No engine reads a future input or the other's future random bits.

Condition on the complete seed of the inner T. Because the original joint
input is obliviously fixed, the two virtual recommendation columns are now
fixed legal permutations, independent of the outer seed. Applying (BF.1) to
the outer engine and then averaging over the inner seed gives

\[
 \mathbb E C_A
 \le a_k\,\mathbb E\min\{C_T,C_{A0}\}+b_k\log2+c_k
 \le a_k\min\{\mathbb E C_T,C_{A0}\}+b_k\log2+c_k.
 \tag{BF.4}
\]

Use (BF.1) and the no-advice bound. On nonmonochromatic inputs C_*>=1, so the
fixed additive constants can be absorbed. This yields

\[
 \mathbb E C_A
 \le C_k\min\{C_*+\log(h+1),\log(n+1)\}.
 \tag{BF.5}
\]

For a monochromatic input every legal completed array has cost zero, which
handles that case directly. The learner is never given B. Equation (BF.5)
implies the upper bound in (BF.3). Computationally, the wrapper merely runs
two causal virtual engines and one additional tracker. It is not an oracle
selecting the better final outcome.

The conditioning argument is important: the inner recommendations can depend
on their own private seed, but do not depend on the outer learner's choices.
Nothing here asserts an adaptive-adversary guarantee.

## 12. The friendly-capacity forcing fact

For a nonempty partial array P, delete empty positions and count unequal
neighbors in the resulting word; write c(P). Inserting color y between
occupied neighbors u,v changes this quantity by

\[
 \mathbf1\{u\ne y\}+\mathbf1\{y\ne v\}-\mathbf1\{u\ne v\}\ge0.
 \tag{BF.6}
\]

In an outer gap the increment is the corresponding single indicator. An
empty position is friendly to y if at least one of its nearest occupied
neighbors has color y. The increment is zero exactly at friendly positions.
If a friendly position is filled by y, the friendly capacity for y decreases
by exactly one: all other positions in that gap still have a y endpoint.

With M empty positions and the three colors {a,b,c}, the three friendly
capacities sum to at most 2M. Hence at least one color has friendly capacity
at most 2M/3. A block of 3M/4 copies of that color, when M is divisible by
four, necessarily raises condensed cost by at least one, because
3M/4>2M/3. This conclusion allows all learner actions, including insertion in
the middle of any gap. It does not depend on recommendations.

If the block color is conditionally uniform on {a,b,c}, independent of the
past and the learner's private state, its expected cost increase is at least
1/3. This is the established friendly-cell lower-bound mechanism of the
ESA 2024 paper. We use it with explicitly budgeted causal predictors below.

## 13. A one-predictor lower bound with a fixed budget on every input

**Lemma BL (budget lower bound).** There is an absolute c0>0 such that for
all parameters of Theorem BF,

\[
 V(n,h,B)\ge c_0\min\{B,\log(n+1)\}.
 \tag{BF.7}
\]

**Proof.** Put N=floor(log_4(n-3))>=1 and

\[
 m=\max\{0,\min\{\lfloor B\rfloor-3,N\}\},\quad M_0=4^m,
 \quad p=n-M_0\ge3.
 \tag{BF.8}
\]

The chronological prefix is a^(p-2),b,c. At its end exactly M0 positions
remain empty. For i=1,...,m choose Y_i independently and uniformly from
{a,b,c}, then supply 3*4^(m-i) copies of Y_i. Finish with one a. This gives
exactly n arrivals. The complete random word is sampled before play.

Define one causal predictor, and duplicate it h times. During the prefix it
places b in position 1, the p-2 copies of a in positions 2,...,p-1, and c in
position n. Thus its sole empty interval has length M0, distinct endpoint
colors a,c, and condensed cost two. This advice is legal in chronological
order: the a positions are used before b and c, but all are distinct.

For a monochromatic phase of color y and length L< M, if y is an endpoint
color of the predictor's single empty interval, place its L items from that
endpoint inward. Otherwise place the L items from the left endpoint inward,
thereby replacing that endpoint color by y. A hit adds zero to condensed cost;
a miss adds exactly one. The two endpoint colors remain distinct and the
unused interval remains nonempty. The rule uses only the current color and
the predictor's already formed array. Its outputs are fresh positions.

Place the final a in the sole remaining position. This can add at most one.
For m>=1 the comparator cost is therefore at most m+3<=B. For m=0 the sole
gap initially has endpoints a,c, so the final a adds zero and its cost is
exactly two, also at most B. Thus **every** input in the distribution belongs
to I(n,h,B); there is no event on which the budget is exceeded.

The learner has condensed cost at least two after the prefix, because it has
seen all three colors. At phase i it has M=4^(m-i+1) empty positions. The next
color is independent and uniform conditional on its full past and private
state. The friendly-capacity fact therefore gives expected cost at least
2+m/3. The advice supplies no future information: all duplicate columns can
be computed from the observed prefix by the deterministic rule just given.

Consequently some fixed complete legal input/advice matrix in the finite
support gives that expected learner cost. This establishes the required
worst-input lower bound against every randomized learner.

For completeness, the floor terms are uniform. Let L=log(n+1). Since
n+1<=2(n-3), one has L<=log2+(N+1)log4<=2(N+2). If m=N, then
min(B,L)<=2(m+2). If m=floor(B)-3>=0, then B< m+4<=2(m+2). If m=0 because
floor(B)-3<0, then B<3 and the same conclusion holds. Thus in every case
min(B,L)<=2(m+2). Since 2+m/3>=(m+2)/3, c0=1/6 is valid. The case
floor(B)-3=0 is included in the middle alternative. $\square$.

## 14. The perfect-portfolio entropy lower bound, with all information explicit

**Lemma HL (portfolio lower bound).** With the same absolute c0=1/6,

\[
 V(n,h,B)\ge c_0\min\{\log(h+1),\log(n+1)\}.
 \tag{BF.9}
\]

**Proof.** Put

\[
 q=\min\{\lfloor\log_3 h\rfloor,\lfloor\log_4(n-3)\rfloor\}.
 \tag{BF.10}
\]

Use the same long-phase input distribution as in the preceding lemma with
m=q. It has exactly 3^q distinct complete words, each using all three colors.
For each support word s, fix a grouped placement permutation pi_s of cost
two. Its predictor follows pi_s as long as the observed chronological prefix
matches s, including the current observation. At the first mismatch it
switches permanently to the least previously unused position.

Every recommendation is fresh. Before a mismatch the already used positions
are the corresponding earlier entries of pi_s; afterwards the least-unused
rule is legal by definition. Each column is therefore a permutation on each
input in the support. On the realized word, its matching predictor remains
perfect throughout. Duplicate predictors if h>3^q. Hence C_*=2<=B on every
realization.

Although the family of candidate words is fixed, it does not reveal which
independent future phase colors were sampled. Every recommendation vector is
a deterministic function of the actual observed prefix and that fixed public
family. A learner can simulate the advice from its observed input, so the
conditional uniformity used in the friendly-capacity lower bound survives
the entire advice history. It follows that every randomized learner has
mean cost at least 2+q/3; some fixed matrix in the support attains at least
that expectation over the learner's coins.

Write s=floor(log_3 h), N=floor(log_4(n-3)). Then
log(h+1)<=log2+log h< log2+(s+1)log3<=2(s+2),
and log(n+1)<=2(N+2). Their minimum is at most 2(q+2), proving (BF.9).
This is the preserved perfect-portfolio construction from the earlier
manuscript, fully restated for the budget theorem; it is not counted as an
independent new lower-bound mechanism. $\square$.

## 15. Combining the lower bounds

For nonnegative x,y,L,

\[
 \max\{\min(x,L),\min(y,L)\}
 =\min\{\max(x,y),L\}\ge\tfrac12\min\{x+y,L\}.
 \tag{BF.11}
\]

Apply Lemmas BL and HL with x=B, y=log(h+1), L=log(n+1). Equation (BF.3)
follows with c=1/12. The two lower bounds may use different input
distributions, which is legitimate because the same minimax supremum is at
least each of them. They need not be combined into one distribution.

The constructive upper holds over all original-model inputs; the restricted
phase families occur only on the lower-bound side. This asymmetry is normal
in a minimax classification and does not restrict the upper theorem's domain.

## 16. What this resolves and what it does not

For fixed support and arbitrary comparator cost, the previous immediate
upper order was min{B(1+log h),log n}. The new sum B+log h is asymptotically
smaller when both B and log h grow below log n. For example, along
B=sqrt(log n) and log h=sqrt(log n), the old product guarantee is of order
log n, whereas the new sharp total-cost frontier is of order sqrt(log n).
This is a statement about guarantees; it does not claim that any earlier
algorithm must incur the old upper bound on every such instance.

The coefficient on B is an absolute constant for three colors, not one.
Therefore the theorem does not settle the small-h minimax regret E C_A-C_*.
It also does not settle the unrestricted deterministic multiplicative
classification D(n,h), nor give constants uniform over an unbounded
alphabet. The new contribution is the general physical implementation
theorem and the resulting full comparator-budget classification at fixed
support, rather than another promise on the experts' layouts.

## 17. Unresolved questions

The general unrestricted deterministic ratio still lies between a logarithmic
lower bound and the inherited O(min{h,1+log n}) upper bound. The present
randomized compression theorem is not a deterministic derandomization.
Moreover, a bound a C_*+b log h with a>1 does not imply a bound on
E C_A-C_* that is independent of C_*. The earlier small-h leading-one regret
gap therefore remains open. The constants and the quadratic support factor
in our general tracking theorem are not claimed optimal. No theorem here
allows an adversary to inspect the learner's private coin outcomes before
choosing later input or advice.

The model has exactly n positions and prohibits relocation. A compressed
block is an index set of currently empty real positions; it is not extra
storage, a buffered item, or permission to reorder occupied positions. The
working space and expected running time needed for straightforward exact
implementation are polynomial in the explicit finite input and advice
history. Rational sampling may use rejection sampling from independent fair
bits; a deterministic bound on the number of random bits is not asserted.
No sublinear-time claim is made.

## 18. Reproducibility

The accompanying scripts check physical legality, the frozen-gap induction,
chronological deletion bounds, the loss telescoping identity, exact rational
sticky-coupling marginals, and the two lower-family budgets and information
orders. Exhaustive diagnostics apply only to their stated finite ranges;
they supplement the quantified proofs and do not replace them. Random tests
are explicitly seeded. None of these checks is a Lean kernel proof.

## 19. References

1. I. O. Bercea, G. S. Brodal, J. Iacono, L. Kozma and D. Panigrahi,
   *Learning-Augmented Online Sorting and TSP*, ESA 2026, LIPIcs 388,
   78:1–78:23. DOI: [10.4230/LIPIcs.ESA.2026.78](https://doi.org/10.4230/LIPIcs.ESA.2026.78).
   Official full text inspected: model, Theorem 5, Section 5 and Appendix B.
2. M. Abrahamsen, I. O. Bercea, L. Beretta, J. Klausen and L. Kozma,
   *Online Sorting and Online TSP: Randomized, Stochastic, and High-Dimensional*,
   ESA 2024, LIPIcs 308, 5:1–5:15.
   DOI: [10.4230/LIPIcs.ESA.2024.5](https://doi.org/10.4230/LIPIcs.ESA.2024.5).
   Official PDF inspected: Section 3.1, Claims 12–14 and Theorem 3.
3. N. Littlestone and M. K. Warmuth, *The Weighted Majority Algorithm*,
   FOCS 1989, 256–261. DOI: [10.1109/SFCS.1989.63487](https://doi.org/10.1109/SFCS.1989.63487).
   Author-hosted conference text inspected, including Theorem 2.1.
4. S. Geulen, B. Vöcking and M. Winkler, *Regret Minimization for Online
   Buffering Problems Using the Weighted Majority Algorithm*, COLT 2010.
   [Official conference paper](https://www.learningtheory.org/colt2010/conference-website/papers/105geulen.pdf).
   Model, Theorem 3 and switching-charge proof inspected; no DOI asserted.
5. E. Gofer, *Higher-Order Regret Bounds with Switching Costs*, COLT 2014,
   PMLR 35, 210–243. [Official record](https://proceedings.mlr.press/v35/gofer14.html).
   Abstract and model inspected; not all technical results re-audited.
6. K. Anand, R. Ge, A. Kumar and D. Panigrahi, *Online Algorithms with
   Multiple Predictions*, ICML 2022, PMLR 162, 582–598.
   [Official record](https://proceedings.mlr.press/v162/anand22a.html).
   Model and Theorems 2.1–2.3 inspected; no same-model reduction asserted.
7. A. Borodin, N. Linial and M. E. Saks, *An Optimal On-Line Algorithm for
   Metrical Task System*, Journal of the ACM 39(4), 745–763, 1992.
   DOI: [10.1145/146585.146588](https://doi.org/10.1145/146585.146588).
   Author-hosted journal text inspected for its state-transition model.
8. W. Olson, *Building On Learning-Augmented Online Sorting*,
   [arXiv:2610.39105](https://arxiv.org/abs/2610.39105), 2026.
   This round obtained only the official-domain indexed abstract. The
   inaccessible full text is not claimed to have been ruled out theorem by
   theorem. This is a preprint, not a flagship publication benchmark.
