# Temporal fairness for chores: fixed-parameter tractability in excess and sharp ordinal robustness

## Abstract

We study a fixed, fully known order of indivisible chores and require one irrevocable allocation to be envy-free up to one own chore at every prefix. For arbitrary nonnegative additive costs, we prove that this problem is fixed-parameter tractable in the excess k=max{0,m−n}, with time 2^{O(k^4)} poly(n,m,B) on rational inputs. The same bound gives the exact optimal multiplicative fairness factor. The central structural theorem is that every instance with n>F(k) admits exact temporal EF1, for an explicit F(k)=2^{O(k^3)}. We extract a sunflower of cheapest-seed sets, use a hyperplane sign-pattern bound to find agents agreeing on the relevant subset-sum comparisons, and allocate each tail chore either to a common minimum core bundle or to an unused private-petal owner. All comparisons are preserved at every prefix, including zero costs and ties. Consequently, a nonexistence family with n tending to infinity requires excess Omega((log n)^{1/3}).

We also characterize finite versus unbounded cardinal robustness for every strict ordinal profile. A maximum-rank matrix recognizes the property in polynomial time for fixed n and determines the exact exponent and leading coefficient under geometric scaling. Among strict ordinal profiles with finite robustness, the sharp universal ordinal information bound is max{1,m−n}, including randomized rules evaluated by the expected realized maximum fairness factor. The population theorem yields this exact ordinal minimax value for n>F(k). With the additional parameter d counting distinct full cost columns, a short-word algorithm optimizes social cost exactly; this cost claim retains d. A small exact polynomial certificate gives optimum h²/(h+1) on a strict refinement of an attributed nine-chore geometric family. The complete three-agent eight/nine threshold proof and arbitrary-agent active-bundle reduction are included with their computational verification boundary and attribution.

## Plain-language summary

Chores must be assigned in a fixed order, and the allocation cannot be changed
after an assignment is executed. At every intermediate time, each person must
be able to remove at most one chore from their own bundle so that its remaining
cost is no larger than their evaluation of anyone else's bundle. The whole
sequence and all costs are known when the plan is chosen.

The main result identifies the number of chores beyond one per person as a
parameter controlling exact solvability. If that excess is fixed, an exact
algorithm has polynomial dependence on the remaining input size, even with
arbitrary heterogeneous costs, zeros and ties. The proof also shows that a
sufficiently large number of people, relative to the excess, guarantees a fair
plan. The stated threshold is very large; the result is a structural and
complexity classification, not a practical running-time guarantee.

A second group of results asks what can be guaranteed when only cost rankings
are known. A finite guarantee exists exactly when a simple rank certificate can
be satisfied at every prefix. Among profiles admitting such a certificate, the
uniform bound is sharp, even if a rule randomizes. The final structural theorem
identifies a population range where every strict profile admits the certificate.

## Scope, contribution map, and reading conventions

All results concern a complete instance known before allocation, fixed arrival order, and no reassignment. The ordinal theorems use positive costs with strict rankings. The exact typed algorithm and retained original threshold allow zero costs and ties. A multiplicative factor is the maximum prefix own-residual/comparison-bundle ratio, floored at one; positive-over-zero is infinity and 0/0 is zero. Randomization means the expectation of that realized maximum ratio, with costs chosen before the random draw.

The manuscript has six complete parts. The numbered labels inside each part are local to that part.

| Symbol | Meaning |
|---|---|
| `n`, `m` | Number of agents and ordered chores |
| `k=max(0,m-n)` | Excess number of chores |
| `d` in Part II | Number of distinct complete cost columns |
| `B` in Part VI | Total bit length of the explicitly encoded rational input |
| `R_i(A)` | Cost of bundle `A` after removing its largest-cost chore in row `i` |
| `alpha` | Largest prefix EF1 ratio, floored at one |
| `F(k)` | Explicit sufficient population threshold in Part VI, equation (10) |

For the single-parameter theorem, read Part VI together with the normalization
and matching proofs in Part V. Parts I and III develop the information and
geometric consequences; Part II gives the separate exact social-cost result.
The three-agent eight-chore corollary additionally uses the complete
computer-assisted proof in Part IV.

| Part | Result and proof | New or retained |
|---|---|---|
| I | All-profile ordinal finite/unbounded classification; exact fixed-path robustness; maximum-state recognition and geometric exponent; sharp deterministic/randomized information price | New general results, with geometric and stochastic-dominance ingredients explicitly attributed |
| II | Exact (surplus,joint-types) FPT, finite-factor and social-cost optimization | New short-word compression; inherited active-bundle matching and normalization |
| III | Exact h²/(h+1) nine-chore geometric frontier | New optimization of a strict refinement of Teh's construction; the obstruction is attributed |
| IV | Universal eight-chore existence and precise three-agent nine-chore threshold | Retained original computer-assisted proof; historic replays remain historic |
| V | Arbitrary-agent nonempty normal form, active-bundle matching, XP enumeration and Hall certificates | Retained earlier addendum, which is the baseline for Part II |
| VI | Cheapest-seed sunflower, realizable subset-sum signatures, universal large-population existence, exact single-excess FPT, and a necessary growing-excess bound | New general results; classical sunflower and arrangement counting explicitly attributed |

Part VI supersedes the earlier limitation to a joint `(k,d)` parameter for **existence and optimal factor**. The separate exact minimum-social-cost result in Part II still uses both parameters. Its new quantitative population theorem holds for all nonnegative real costs; the algorithmic bit bound assumes rational input.

Parts IV and V give the complete three-agent threshold proof and active-bundle reduction. Their reference labels, like their theorem numbers, are local to the corresponding part. The comparison with Choi–Li–Teh uses Theorem 3.2 and Appendix B.2 of that work; the explicit running-time comparison is given in Part II.

The eight-chore certificate has 1490 assertions, 126909 checked proof nodes and 7906 exact rational arithmetic checks in the execution records of 25 November 2026. Those full certificate replays were not repeated for the present revision. Part IV states the complete written reduction and computational implementation boundary; its execution claims refer to those dated records. All qualitative results in Parts I–III and VI, except the three-agent small-horizon corollary in Part I, are independent of that large certificate. The new implementations and the small polynomial certificate have been executed. Full Lean verification of the complete manuscript has not been completed.

## Position relative to primary research

Elkind, Lam, Latifian, Neoh and Teh establish the informed temporal model and two-agent existence [E]. Teh gives all-factor nonexistence with n+O(log n) chores for every n≥3 (nine for n=3), fixed-n numeric hardness even near uniformity, and fixed-n approximation algorithms [T]. Chen also uses geometric second-largest-own obstructions [C]. These mechanisms and the nine-chore construction are not claimed here.

Choi, Li and Teh use type-count states with a bound O((mn+Tn²d)(m+1)^(d(n−1))) for their fixed-agent/type regime [M]. Our joint-parameter bound f(m−n,d) poly(n,m,L) allows n to be unbounded. Teh's static bounded-surplus algorithm is an additional close comparator [B]; it does not enforce a single allocation at every arrival prefix. The new temporal compression depends on the last singleton's position and the two possible minimum singleton comparison values, rather than an uncredited generic application of matching.

Upper-set representations of ordinal comparisons are established stochastic-dominance methods [P], and temporal SD-EF1 has been studied for goods and daily allocations [D]. Part I distinguishes the new chore robustness classification and information price from those tools and models. It does not claim that ordinal information itself or stochastic dominance is new.

The new single-excess result in Part VI removes the full-column-type restriction for feasibility and optimal multiplicative factor. Its mechanism is a temporal allocation lemma for a sunflower of cheapest seed sets whose agents share a complete weak order on relevant subset sums. The classical Erdős–Rado bound and elementary hyperplane sign-cell counting supply the finite extraction; neither classical theorem is claimed as new. The resulting no-instance bound links the algorithmic classification to a growing lower bound on the excess needed for general-agent failure. Teh's fixed-n NP-hardness is compatible with this result because the excess grows with the number of chores when n is fixed.

Related static chore results provide a complementary comparison. Garg, Murhekar and Qin's STOC 2025 work establishes universal constant-factor EFX [F]; Garg and Murhekar's AAAI 2026 result improves the existence factor to two [G]. Those are static guarantees. Our contribution addresses consistency across all prefixes and the information/parameter regimes above. No theorem here is described as a universal solution to general temporal nonexistence or as stronger than those static results in their own models.

### Primary references for the new material

[E] Edith Elkind, Alexander Lam, Mohamad Latifian, Tzeh Yuan Neoh, and Nicholas Teh. *Temporal Fair Division of Indivisible Items*. AAMAS 2025. https://www.ifaamas.org/Proceedings/aamas2025/pdfs/p676.pdf . arXiv:2410.14593.

[T] Nicholas Teh. *Closing Gaps in Temporal Fair Division for Chores*. arXiv:2611.25892v1, 19 November 2026. https://arxiv.org/abs/2611.25892 . Sections 3, 4, 7 and Appendix A.

[C] Tianqi Chen. *Temporal Fair Division: Simultaneous Guarantees for Goods and Chores*. arXiv:2611.23782v1, 18 November 2026. https://arxiv.org/abs/2611.23782 . Lemma 5.2.

[M] Kui-Wang Choi, Minming Li, and Nicholas Teh. *Temporal Fair Division of Indivisible Mixed Manna: Tractable Settings*. arXiv:2608.20033. https://arxiv.org/abs/2608.20033 . Theorem 3.2 and Appendix B.2.

[B] Nicholas Teh. *Computing Fair and Efficient Indivisible Chore Allocations with Bounded Surplus*. SAGT 2026. https://doi.org/10.1007/978-3-032-38782-0_22 . Online publication 13 October 2026; proceedings copyright 2027.

[P] Vishwa Prakash H. V. and Prajakta Nimbhorkar. *Weighted Proportional Allocations of Indivisible Goods and Chores: Insights via Matchings*. AAMAS 2024, pp. 780–788. https://www.ifaamas.org/Proceedings/aamas2024/pdfs/p780.pdf .

[D] Benjamin Cookson, Soroush Ebadian, and Nisarg Shah. *Temporal Fair Division*. AAAI 2025, pp. 13727–13734. https://doi.org/10.1609/aaai.v39i13.33500 .

[F] Jugal Garg, Aniket Murhekar, and John Qin. *Constant-Factor EFX Exists for Chores*. STOC 2025, pp. 1580–1589. https://doi.org/10.1145/3717823.3718305 .

[G] Jugal Garg and Aniket Murhekar. *Existence of 2-EFX Allocations of Chores*. AAAI 2026, pp. 16922–16929. https://doi.org/10.1609/aaai.v40i20.38738 .

### Source availability and comparison limits

The relevant model and theorem statements in [E] and [P] were checked in the
official proceedings PDFs; [D] was checked in the author-hosted full text.
The relevant sections of [T] and Theorem 3.2 and Appendix B.2 of [M] were
checked in available copies of their research PDFs, without a byte comparison
to the official arXiv files. The comparison with [C] uses the accessible
model and Section 5 passages, including Lemma 5.2. For [B], [F] and [G], the
comparison is limited to the publisher or official indexed abstract and
verified publication metadata; their complete proofs were not inspected.
The Erdős–Rado statement in Part VI was checked in the author's archival
scan. The Zaslavsky citation was verified bibliographically; the memoir's
full text was not obtained. The sign-cell bound and the sunflower bound
needed here are both proved in full in Part VI. These comparisons identify
the scope of inspected sources and do not assert exhaustive global priority.

---

# Part I. Ordinal certificates, robustness, and the cost of cardinal information

## 1. Model and the two different minimax questions

Let there be n≥2 agents and m≥0 indivisible chores in the known order 1,…,m. The entire arrival sequence is known before allocation. A path π:[m]→[n] is irrevocable: at time t, bundle A_j^t={g≤t:π(g)=j}. Costs are positive and additive. Put

    R_i(A_i^t)=c_i(A_i^t)−max({c_i(g):g∈A_i^t}∪{0}),
    α(π;c)=max(1, max_{t,i≠j} R_i(A_i^t)/c_i(A_j^t)),
    α*(c)=min_π α(π;c),

where 0/0=0 and x/0=∞ when x>0. A maximum over an empty collection of comparison ratios is taken as zero. Thus α=1 is temporal EF1. For m=0 there is a unique empty instance and its factor is one. Every statement in this part about normalizing a row to sum one is restricted to m≥1, since positive rows then have positive sums; no unit-sum normalization of an empty row is asserted.

A strict ordinal profile ρ=(ρ_i)_i specifies, for each agent, a bijection ρ_i:[m]→{0,…,m−1}. Larger rank means greater cost. Let C(ρ) consist of all strictly positive cost matrices satisfying

    c_i(g)< c_i(h) iff ρ_i(g)<ρ_i(h).

For a fixed profile there are two genuinely different robustness questions.

* Cardinal adaptation: is sup_{c∈C(ρ)} α*(c) finite? Here the path may be chosen after all numeric costs are known.
* Ordinal allocation: the algorithm sees ρ and the whole arrival order but no cardinal costs, and must choose a single path, or a distribution over paths, before the unknown cardinal realization is specified.

Our first theorem gives the same finite-versus-unbounded classification for both questions. Their finite values can differ substantially. Section 5 proves a sharp gap even when all realized cost functions are identical.

All statements about finiteness and the worst-case sharp examples below remain valid if the cost class is restricted to matrices whose rows have the same multiset of entries, or, when m≥1, to row-normalized costs with each row summing to one. The proofs state why; these restrictions are not inferred merely from scale invariance.

## 2. A certificate involving only largest ranks

For a prefix bundle define M_ij^t=max({ρ_i(g)+1:g∈A_j^t}∪{0}); the +1 reserves 0 for an empty bundle. Let S_i^t be the second largest value of ρ_i(g)+1 in i's own prefix bundle, or 0 if the bundle has at most one item.

Call π **rank-admissible** when

    S_i^t ≤ M_ij^t for every t and i≠j.                     (RA)

Since each row is a strict order and the bundles are disjoint, when S_i^t>0 its comparison to a nonempty other bundle is actually strict. The weak symbol conveniently handles the empty/singleton cases.

The use of the second-largest own chore and largest comparison chore as a necessary condition under geometric costs appears already in Teh's nonexistence construction. The equivalence and all-profile classification below must not be presented as inventing that geometric mechanism.

### Lemma 2.1: an exact geometric representative

For h≥2 set c_i^h(g)=h^{ρ_i(g)}. Then, for every path π,

    π is rank-admissible  iff  α(π;c^h)=1.                (2.1)

Moreover, if π is not rank-admissible, α(π;c^h)>h−1.

**Proof.** Suppose a prefix comparison violates (RA). Its second-largest own exponent s is strictly greater than every exponent in the other bundle. The residual contains h^s. The other bundle contains a subset of the distinct powers h^0,…,h^{s−1}, so its total is at most

    1+h+⋯+h^{s−1}=(h^s−1)/(h−1)< h^s/(h−1).

The ratio is consequently greater than h−1. If the comparison bundle is empty, the ratio is infinite instead. In particular every violation makes exact TEF1 fail for every h≥2.

Conversely, suppose (RA) holds. A positive own residual has all its exponents strictly below the maximum exponent r in every other bundle. It is therefore at most

    1+h+⋯+h^{r−1}=(h^r−1)/(h−1)< h^r/(h−1)≤h^r.

The other bundle contains the chore of cost h^r, so the EF1 inequality holds. Zero residuals are harmless. Apply this at every prefix. ∎

The distinct-powers argument is specific to strict orders. For weak rankings with repeated positive levels, the rank condition still separates finite from unbounded robust factors: a valid path has at most m residual terms, each bounded by every comparison maximum, while a strict rank gap in a base-h realization gives a ratio at least h/m. This observation concerns only finiteness, not the base-two representative. Equivalence (2.1) is not asserted for repeated levels, and the stated five-way theorem below is restricted to strict profiles.

### Theorem 2.2: complete finite-versus-unbounded classification

For every fixed strict profile ρ the following are equivalent:

1. sup_{c∈C(ρ)} α*(c)<∞.
2. A rank-admissible path exists.
3. The single integer instance c_i(g)=2^{ρ_i(g)} admits an exact TEF1 path.
4. One ordinally chosen path has a finite uniform TEF1-factor bound on C(ρ).
5. Some ordinal randomized distribution over paths has finite worst-case expected factor on C(ρ).

If these conditions hold, there is a deterministic ordinal path with uniform factor at most

    K=max{1,m−n}.                                       (2.2)

If they do not hold, the same-cardinality, same-multiset family c_i^h(g)=h^{ρ_i(g)} satisfies α*(c^h)>h−1 for every h≥2. Its row-normalized version has the same factor.

**Proof.** Lemma 2.1 proves 2⇔3. If condition 2 fails, every path violates (RA), and the *same* cost instance c^h defeats every path by more than h−1. Thus condition 1 fails. This is a simultaneous witness, not a choice of costs after observing the realized path.

Now take a rank-admissible path. If m≤n, an all-singleton path is available and gives factor one. Suppose m>n. Any rank-admissible path must have every final bundle nonempty: if one were empty, another would contain at least two chores, violating (RA). A final bundle therefore contains at most m−n+1 chores. Every item remaining after the own maximum is removed has cost at most the most costly item in each comparison bundle, by (RA). There are at most m−n such remaining items. Summing gives R_i(A_i^t)≤(m−n)c_i(A_j^t), at every prefix and for every compatible cardinal cost matrix. This proves 2⇒4 and (2.2).

Clearly 4⇒5. For a randomized distribution, if a positive total probability p is assigned to non-admissible paths, the common geometric instance c^h gives expected factor greater than p(h−1), so its supremum is infinite. Consequently any distribution satisfying condition 5 must be supported entirely on rank-admissible paths. This proves 5⇒2. Finally 4⇒1 because cardinal adaptation can use the same fixed path.

Each ρ_i is a permutation of 0,…,m−1. Hence every row of c^h has exactly the same multiset {1,h,…,h^{m−1}} and the same sum. Normalizing all rows leaves every intra-row ratio unchanged. The impossibility implications thus persist under both advertised restrictions, while the deterministic upper bound was proved on the larger unrestricted class. ∎

This theorem classifies robustness of the fully informed cardinal optimum itself. It does not merely define a different ordinal problem. It also does not assert that cardinal exact TEF1 exists for every compatible realization whenever these conditions hold: its general guarantee is the finite bound (2.2).

## 3. Exact worst-case factor of a fixed ordinal path

For any prefix and observer i, let g_i^t be i's highest-ranked own chore if the own bundle is nonempty. For each upper rank set U_i(r)={g:ρ_i(g)≥r}, r=0,…,m−1, define

    a_{i,j,t,r}=|(A_i^t\{g_i^t})∩U_i(r)|,
    b_{i,j,t,r}=|A_j^t∩U_i(r)|.

If the own bundle is empty, the trimmed set is empty. Define a/b=∞ for a>0,b=0 and 0/0=0.

### Theorem 3.1: the upper-set count formula

For every fixed path π,

    sup_{c∈C(ρ)} α(π;c)
      = max(1, max_{t,i≠j,r} a_{i,j,t,r}/b_{i,j,t,r}).     (3.1)

The same supremum holds if all rows must have the same multiset of costs. For m≥1 it is also unchanged by row normalization; for m=0 the sole empty instance has factor one without normalization.

**Proof.** In a given row write the increasing costs in rank order as 0< w_0<⋯< w_{m−1}. Let δ_0=w_0 and δ_r=w_r−w_{r−1} for r≥1. Every δ_r is positive. Since the removed own maximum is determined by the ordinal profile,

    R_i(A_i^t)=Σ_r δ_r a_{i,j,t,r},
    c_i(A_j^t)=Σ_r δ_r b_{i,j,t,r}.

If every a_r≤B b_r, their positive combination gives the same ratio bound B. If a_r>0 while b_r=0, put almost all weight on δ_r and let the remaining positive increments tend to zero; the ratio diverges. Otherwise concentrate the increments on an r maximizing a_r/b_r. The resulting strictly increasing, strictly positive cost vectors approach that ratio. This proves the supremum for each comparison. A finite maximum of functions commutes with taking a supremum: the upper bound holds for every comparison, and a comparison attaining the finite combinatorial maximum supplies a matching approximating sequence. Taking the outer maximum with one gives (3.1).

For the shared-multiset restriction, use the same increasing vector w in rank order in every row. The selected comparison still approaches its extremal ratio; other rows cannot reduce the maximum defining α. This proves the same lower bound within the restricted class. Rowwise scaling does not change the ratios. ∎

The positive-combination argument is the standard upper-set/stochastic-dominance representation of a monotone utility cone. The new claim is its exact application to the maximum-own-chore deletion and every temporal prefix, followed by the consequences below; the underlying stochastic-dominance method must be credited as classical.

The right side of (3.1) is finite exactly when (RA) holds. Indeed, if an own trimmed chore is ranked above all comparison chores, its upper set has positive numerator and zero denominator. Conversely a positive numerator and zero denominator supplies exactly such a trimmed chore. In particular exact ordinal robustness at factor one has the full family of count inequalities a≤b, whereas finite robustness only needs (RA). These are different properties.

For a fixed path, (3.1) is computable by explicitly enumerating all prefixes, observers, comparison bundles and rank thresholds. It is not an assertion that the best fixed-profile factor, or the best randomized factor, can be computed by the maxima-only dynamic program in Section 4.

## 4. A polynomial fixed-agent classifier

The following dynamic program recognizes the equivalent properties in Theorem 2.2 and constructs a rank-admissible path when one exists.

At a prefix store only the n×n integer matrix

    M_ij=max({ρ_i(g)+1:g assigned to j so far}∪{0}).

Only matrices reached by an admissible path are retained, together with one predecessor. Initially M=0. When chore g arrives, a transition assigning it to agent a is legal exactly when

    min(M_aa, ρ_a(g)+1) ≤ min_{j≠a} M_aj.              (4.1)

The update changes column a only:

    M'_ia=max(M_ia,ρ_i(g)+1),

and leaves the other columns unchanged.

### Theorem 4.1: sufficiency of the maxima matrix

This dynamic program is sound and complete. Put S=(m+1)^{n²}. A deterministic implementation that stores full matrices in a balanced search dictionary takes at most

    O(m n³ S log(2+S))

rank-word operations for m≥1, with at most S distinct states per layer. Rank words have O(log(m+1)) bits; bit complexity incurs only the corresponding polynomial bookkeeping factor. The empty instance is handled immediately. In particular the profile's finite-versus-unbounded classification is polynomial-time decidable for every fixed number of agents, and a finite certificate path is returned in the positive case.

**Proof.** Suppose a prefix path is admissible and the next item is given to a. No other agent receives an item. Every other agent's second-largest own rank is unchanged; comparison maxima can only increase, so their inequalities remain valid. Let S_a denote a's old second-largest own rank. Its new second-largest rank is

    S'_a=max(S_a, min(M_aa,ρ_a(g)+1)).

All comparison bundles in row a are unchanged. The old term S_a already satisfies every required inequality because the old path is admissible. Therefore the new inequalities hold if and only if (4.1) holds. This test is independent of the previous second-largest rank beyond that already certified invariant. Two admissible prefix paths with the same M thus have exactly the same legal next recipients and updated matrices; their earlier histories need not be retained separately. Induction proves soundness, completeness, and safe merging of states.

Each of n² entries has m+1 possibilities, giving at most S matrices. From each state consider n recipients. The numerical test and changed column use O(n) rank operations, but copying a full matrix uses O(n²). A lexicographic matrix comparison also uses at most O(n²) rank operations; a balanced search dictionary performs O(log(2+S)) such comparisons per lookup or insertion. Multiplying by n recipients, S states and m layers gives the displayed conservative deterministic bound. A predecessor pointer for each retained state reconstructs a full witness. The supplied Python implementation uses hashed tuples, whose copying and hashing must likewise not be counted as constant-time matrix operations; its executable diagnostics verify the recurrence, not a tight machine-time bound. ∎

The complexity assertion concerns fixed n. It is not an FPT result in the excess m−n or in n, nor a polynomial algorithm for exact numeric TEF1 on arbitrary costs. Teh proves that the latter numeric problem is NP-complete already for each fixed n≥3, including arbitrarily near-uniform costs. The difference is that our task asks for the entire ordinal profile's finite/unbounded robustness classification; its exact representative has separated power costs rather than arbitrary near-equal costs.

### 4.2 Exact geometric growth exponent

Let P_fin be the paths that never give a second chore to any agent while another agent is empty. These are precisely the paths with finite temporal factor under positive costs. Equivalently, the first min{n,m} recipients are distinct. For π∈P_fin let

    D(π)=max( {0} ∪ {s_i^t−f_ij^t:
                     |A_i^t|≥2, i≠j, 1≤t≤m} ),
    γ(ρ)=min_{π∈P_fin} D(π),

where s_i^t is the second-largest own exponent ρ_i(g), and f_ij^t the largest exponent in the comparison bundle. Those comparison bundles are nonempty whenever they appear in this definition. In particular γ is a nonnegative integer, at most max{0,m−1}. This exponent is determined entirely by the ordinal profile and the arrival order.

**Theorem 4.2.** The same maxima-state dynamic program computes γ exactly, with the same asymptotic bound as in Theorem 4.1. For the common geometric family c_i^h(g)=h^{ρ_i(g)}, h≥2:

* γ=0 if and only if rank-admissible paths exist, in which case α*(c^h)=1 for every h≥2.
* If γ≥1, then

      (1−1/h)h^γ < α*(c^h) < h^γ/(1−1/h),             (4.2)

  and consequently α*(c^h)/h^γ→1 as h→∞. The constants in (4.2) do not depend on the number of chores.

**Proof.** At a positive-residual comparison, the residual is a sum of distinct powers with largest exponent s. The comparison cost is a sum of distinct powers with largest exponent f. Therefore

    h^s ≤ R_i < h^s/(1−1/h),
    h^f ≤ c_i(A_j) < h^f/(1−1/h).

Their ratio lies strictly between (1−1/h)h^{s−f} and h^{s−f}/(1−1/h). If γ≥1, every finite path has some difference s−f≥γ, giving the strict lower bound in (4.2); paths outside P_fin have infinite factor and cannot improve it. A path attaining γ has every exponent difference at most γ and gives the upper bound after taking the finite maximum and the outer maximum with one. The γ=0 case is Lemma 2.1. Dividing (4.2) by h^γ and taking h→∞ gives the limit.

For the algorithm retain, for each reachable maxima matrix M, the smallest bottleneck D attained on any prefix reaching it. A transition giving the next chore g to a introduces the potential second-largest rank

    u=min(M_aa,ρ_a(g)+1),

in the +1 coordinate system. If min_{j≠a}M_aj=0 and u>0, reject the transition: it leaves P_fin. If u=0 it introduces no positive residual. Otherwise the only new candidate difference is

    u−min_{j≠a}M_aj.

Update the bottleneck to the maximum of its previous value, zero, and this difference, and update column a as before. The old second-largest rank can only reproduce an earlier bottleneck because row a's comparison bundles are unchanged. For agents other than a, the own ranks are unchanged and comparison maxima only increase. Thus this recurrence records exactly the maximum over all prefixes. Among paths with the same M, a smaller past bottleneck weakly dominates a larger one for every possible future, so retaining only its smallest value is sound. Induction proves optimality; no extra state dimension is needed. ∎

The second-largest/maximum obstruction under geometric scaling is inherited from Teh and Chen. What is added here is the exact all-profile minimax exponent, a uniform leading coefficient one, and its finite-state optimization. The theorem concerns the canonical common-base family, not an arbitrary family of cost perturbations.

## 5. Sharp ordinal information cost, including randomization

Set k=m−n. Consider n≥2 and k≥1. All agents have the same strict ranking. The arrival sequence is

    s, a_1,…,a_{n−1}, b_1,…,b_k,

with common cost order

    s < b_1 < ⋯ < b_k < a_1 < ⋯ < a_{n−1}.             (5.1)

The arrival order has a jump to large anchors followed by an increasing run of intermediate chores; it is not a monotone-arrival example.

### Lemma 5.1: every finite-robust path is forced to concentrate the tail

Every rank-admissible path for (5.1) assigns the first n chores to distinct agents and assigns all k tail chores b_1,…,b_k to the recipient of s.

**Proof.** Before each agent has at least one item, giving a second item to anyone creates a positive second-largest own rank against an empty bundle. Therefore the first n recipients are distinct. Suppose inductively that b_1,…,b_{r−1} have gone to the s-recipient. If b_r were given to an anchor recipient, that recipient's second-largest own chore would be b_r, while the largest chore in the s-recipient's bundle would be b_{r−1}, or s when r=1. This violates (RA). Hence b_r also goes to the s-recipient. The forced paths are themselves rank-admissible because their one nontrivial recipient always compares to larger anchor singletons. ∎

### Theorem 5.2: exact sharp information price

On the profile (5.1), the best deterministic ordinal worst-case factor and the best randomized ordinal worst-case *expected* factor both equal max{1,k}. These equalities remain true when the admissible cost realizations are restricted to identical cost functions for all agents, and to normalized identical costs. Every one of those identical-cost realizations nevertheless has a cardinally informed exact TEF1 allocation.

Consequently the factor K in Theorem 2.2 is the best possible universal bound among all finite-robust profiles; randomization cannot improve it in the worst case.

**Proof.** Theorem 2.2 supplies the upper bound. For the lower bound, put common cardinal costs w_r=1+εr at rank r. The ranks of s,b_1,…,b_k are 0,…,k, and the cheapest anchor has rank k+1. Any admissible path has, at its last prefix, residual

    k + ε k(k−1)/2

for the s-recipient and comparison cost 1+ε(k+1) for the cheapest anchor. Its factor is therefore at least

    max{1, [k+ε k(k−1)/2]/[1+ε(k+1)]},

which tends to max{1,k} as ε↓0. These costs are positive and strictly ordered, so no tie extension is hidden in the lower bound. The value k for k>1 is a supremum and need not be attained at a strictly ordered matrix.

Any randomized ordinal distribution assigning positive probability p to non-admissible paths has infinite worst-case expected factor, because the *same identical-cost* geometric instance w_r=h^r makes every such path's factor exceed h−1. Thus every distribution with finite objective is supported on the forced admissible paths. All those paths have the same lower-bound ratio under the identical near-uniform realization above, independently of their recipient labels. Randomization therefore cannot reduce the limiting k. The adversarial costs are fixed before the random draw; this is not an adaptive-adversary argument.

Finally, when all cost functions are identical, the numerical greedy rule that assigns each arriving chore to an agent of smallest current total cost is exact TEF1. Deleting the newly assigned chore restores the chosen agent's old minimum-cost bundle, which is no more costly than any other old bundle. Other agents' residuals do not increase and their comparisons only increase. Induction proves TEF1 at every prefix. This establishes the claimed strict information separation. Normalize common costs if desired; all statements are unchanged. ∎

Randomization here is evaluated by the expectation of the realized path's maximum-over-prefix fairness factor. A different objective, such as a ratio of expected costs or expected envy, is not covered by this theorem.

## 6. Exact two-agent and three-agent ordinal minimax laws

Let V_det(n,m) be the smallest worst-case factor achievable by a deterministic algorithm that is given the complete ordinal profile and arrival order. Let V_rand(n,m) be the corresponding smallest worst-case expected factor for randomized algorithms. Supremums range over positive, strictly ranked cardinal profiles, with the cost matrix chosen before the random draw.

### Theorem 6.1: two agents

For every m≥0,

    V_det(2,m)=V_rand(2,m)=max{1,m−2}.                  (6.1)

**Proof.** Elkind et al.'s two-agent existence theorem supplies an exact TEF1 path for every positive cost matrix. Apply it to the base-two representative 2^{ρ_i(g)} of an arbitrary profile. Lemma 2.1 makes the returned path rank-admissible, so Theorem 2.2 gives the upper bound. The sharp profile (5.1), or the trivial factor-one lower bound for m≤3, gives the matching lower bound for both deterministic and randomized algorithms. ∎

This argument is constructive with polynomial bit complexity for two agents: all representative entries are integers of at most m bits, and the cited two-agent temporal algorithm has polynomial running time. The maxima-state dynamic program also gives a self-contained fixed-agent alternative.

### Theorem 6.2: three agents and the original eight/nine boundary

Using the current project's already established, computer-assisted universal eight-chore theorem as an input,

    V_det(3,m)=V_rand(3,m)=max{1,m−3},   0≤m≤8,
    V_det(3,m)=V_rand(3,m)=∞,            m≥9.          (6.2)

The infinite side can be witnessed with positive normalized costs having an identical multiset in all three rows and no ties.

**Proof.** For m≤8, apply the existing universal existence theorem to the base-two representative of any strict profile. Lemma 2.1 again yields an admissible path and Theorem 2.2 gives the displayed upper bound. Lemma 5.1 and Theorem 5.2 give sharpness when m≥5; factor one supplies the remaining cases.

For m=9, refine the tie in the last two columns of Teh's exponent construction. In arrival order the three strict rank rows are

    p: 2,0,1,3,5,6,4,7,8;
    d: 1,2,0,3,4,6,5,7,8;
    q: 3,1,0,2,5,4,6,7,8.

Teh's original weak-rank construction has no admissible path: if one existed, summing its at most eight residual terms would give a finite cardinal-factor bound on Teh's geometric family, contradicting his all-factor impossibility. Refining a weak order to a strict order cannot repair an existing strict coarse-rank defect, so the displayed strict profile still has no admissible path. Equivalently, this last finite statement is verified directly by prefix enumeration: numbers of admissible paths after 0,…,9 chores are

    1,3,6,6,6,6,5,5,3,0.

The accompanying check emits all surviving length-eight paths and one strict rank-defect witness for each of their nine final extensions; this is a transparent alternate verification of the refined finite construction, not a new claim to Teh's original counterexample.

Theorem 2.2 gives a same-multiset geometric family with optimal factor exceeding h−1. Append any m−9 higher-ranked chores to extend the profile when m>9. No full path can repair an already defective prefix. Each row remains a permutation of 0,…,m−1, so the geometric costs have identical multisets; normalizing their common row sum preserves the obstruction. ∎

The finite side of (6.2) depends on the original universal proof and its declared certificate-verification boundary. No new claim of a Lean proof is obtained by this corollary. The upper-bound obstruction is attributed to Teh; the new classification is the exact ordinal minimax law and its information-theoretic interpretation.

## 7. Dependencies and scope

This part establishes an arbitrary-agent finite-factor classification for each strict ordinal profile, an exact fixed-path worst-case formula, a fixed-agent polynomial recognition algorithm, and sharp ordinal information costs that recover the original three-agent threshold as an exact finite/infinite transition. This ordinal part alone does not resolve a tight general-n existence threshold in m, arbitrary-cardinal exact TEF1 existence, or the best finite factor of every fixed profile. The separate single-excess algorithm and population bound are established in Part VI.

The results use the following primary dependencies:

* Elkind, Lam, Latifian, Neoh and Teh, *Temporal Fair Division of Indivisible Items*, AAMAS 2025; arXiv:2410.14593. Its two-agent arbitrary-horizon existence theorem is used in (6.1).
* Teh, *Closing Gaps in Temporal Fair Division for Chores*, arXiv:2611.25892v1. Its geometric second-largest/maximum mechanism, Table 2 obstruction, fixed-n numeric hardness, and same-multiset nonexistence construction are prior work.
* The three-agent eight-chore certificate proof in Part IV and its dated computational verification are used only for the m≤8 side of (6.2), with their exact original scope.
* Chen, *Temporal Fair Division: Simultaneous Guarantees for Goods and Chores*, arXiv:2611.23782v1, Lemma 5.2, also uses second-largest-own versus largest-other exponent comparisons to certify geometric impossibility.
* The upper-set decomposition in Theorem 3.1 is standard stochastic-dominance/monotone-cone reasoning, adapted here to own-max deletion and temporal prefixes. Relevant retrieved primary comparisons include Prakash and Nimbhorkar, *Weighted Proportional Allocations of Indivisible Goods and Chores: Insights via Matchings*, AAMAS 2024, Section 2, and Cookson, Ebadian and Shah, *Temporal Fair Division*, AAAI 2025. Their information model and fairness claims must be distinguished from the complete ordinal-profile robust factor studied here.


---

# Part II. Exact fixed-parameter temporal EF1 with bounded excess and types

## Exact statement

Let `n >= 2`, let `m` chores have a fixed known arrival order, and let all agent costs be nonnegative and additive. Costs may be arbitrary real numbers in the comparison model; rational-input bit complexity is as below. Two chores have the same **joint type** if their complete `n`-dimensional cost columns are equal. Let `d` be the number of types, and `k = max(0,m-n)`.

Temporal chore EF1 existence, and a witnessing recipient map when one exists, can be computed in

\[
 O\!\left(k(2k+2)(kd)^{2k}\operatorname{poly}(n,m,L)\right)
\]

bit operations for rational costs of input length `L` (the case `k=0` is handled directly). Thus the problem is fixed-parameter tractable in the **combined parameter `(k,d)`**, with no bound on the number of agents and no dependence on the numerical magnitude of costs outside the polynomial bit factor. This particular short-word algorithm is FPT in `(k,d)`. Part VI separately obtains single-parameter FPT in `k` for feasibility and optimal factor; it does not remove `d` from the social-cost theorem here.

The underlying nonempty normal form and active-bundle count are inherited from the existing manuscript `addenda/excess-active-bundles/manuscript.en.md`, Theorem 3 and Corollary 4. The new contribution is an exact short-word representation that removes the `m^(2k)` position enumeration whenever `d` is a parameter.

## 1. Inherited normalization

If `m <= n`, assign all chores to distinct agents. Otherwise put `k=m-n>0`. Any feasible instance has a feasible final partition with every bundle nonempty. If `r` final bundles have at least two chores, their total number of chores is `h=k+r <= 2k`, and `1 <= r <= min(n,k)`. The other `s=n-r` bundles are singletons.

Call the `h` chores in nonsingleton bundles the **active events**. List them in arrival order. Once their joint types and their bundle labels are specified, the costs of every active bundle after every active event are determined independently of their actual positions in the full arrival sequence.

## 2. The last-singleton reduction

Assume `s>0`. In the full input word, let `ell` be the index (using one-based indices in this note) of the last chore assigned to a singleton bundle. Let `q` active events occur strictly before `ell`. Then:

\[
\ell=s+q=m-h+q.
\tag{A}
\]

Indeed, the prefix through `ell` consists of all `s` singleton chores and precisely `q` active events. Every event after `ell` is active. Thus `ell` is determined by `q`, not another enumerated position.

At every prefix strictly before `ell`, at least one final singleton bundle is still empty. Since all costs are nonnegative, the minimum cost of the singleton comparison bundles is **exactly zero**, for every observer. At every prefix at or after `ell`, every singleton is present; their costs do not change again. Their minimum for observer `i` is the number

\[
 \mu_i = \min\{c_i(\tau): N_\tau-a_\tau>0\},
\tag{B}
\]

where `N_tau` is the full input type count and `a_tau` is the active short-word type count. This minimum is over a nonempty set because `s>0`.

The entire singleton contribution to all TEF1 tests therefore has only two states: zero before the last singleton, and `mu_i` afterwards. The relative arrival order or identities of the earlier singleton chores introduce no additional restriction. The fact that singleton bundles have residual zero is crucial; this statement does not apply to arbitrary inactive multi-chore bundles.

## 3. Patterns and realizability

For each `r`, enumerate words of length `h=k+r` over the alphabet

\[
 \{1,\ldots,d\}\times\{1,\ldots,r\},
\]

requiring every bundle label to occur at least twice. Write the word as `((tau_1,b_1),...,(tau_h,b_h))`. Labels can be canonicalized by order of first occurrence; this is an optional speedup, not needed in the bound.

When `s>0`, also enumerate `q` from `0` through `h` and put `ell=s+q` by (A). The pattern can be embedded into the actual type sequence if and only if:

1. `tau_1,...,tau_q` is a subsequence of the first `ell-1` input types;
2. input types at positions `ell+1,...,m` are exactly `tau_(q+1),...,tau_h`.

The event at position `ell` is declared a singleton; the other unselected events in the initial prefix are singletons. Their number is `(ell-1-q)+1=s`. A greedy subsequence scan supplies an embedding when one exists. This costs polynomial time, without enumerating any active positions.

When `s=0`, every event is active and the type word must agree with the whole input word. There is no `q` or singleton comparison. In this branch `r=n<=k` and `m=h<=2k`.

The total singleton counts in (B) depend only on the active type word, so every embedding of one realizable pattern has the same matching tests below. It is therefore sound to keep just one greedy embedding.

## 4. Exact acceptability graph

For an observer `i`, active label `b`, and short-word prefix `j`, write

\[
 C_{i,b}(j)=\sum_{a\le j:b_a=b}c_i(\tau_a),\qquad
 R_{i,b}(j)=C_{i,b}(j)-\max(\{c_i(\tau_a):a\le j,b_a=b\}\cup\{0\}).
\]

Join `i` to active label `b` when, for every `j=0,...,h`,

\[
 R_{i,b}(j)\le C_{i,b'}(j)\quad\text{for all }b'\ne b,
\tag{C}
\]

and, if `s>0`,

\[
 R_{i,b}(j)\le
 \begin{cases}0,&j\le q,\\ \mu_i,&j>q.\end{cases}
\tag{D}
\]

At `j=q` the short-word state occurs on both sides of the last-singleton arrival. We deliberately require the stronger, pre-arrival zero condition; it is necessary because that state occurs immediately after the `q`th active event and before the last singleton. For `q=0` the state is empty and the condition is automatic. At the singleton arrival itself there is no active-bundle change and the comparison bound only increases from zero to `mu_i`, so no untested violation can occur. For `q=h`, the terminal active state must have zero residuals, as it occurs before the final singleton arrival.

These conditions are necessary and sufficient for assigning active label `b` to agent `i` in any realization of the pattern. Between consecutive active events active costs do not change, and singleton events only cause the one weak relaxation described above. All singleton owners satisfy own-residual-zero EF1 automatically. Hence, exactly as in the inherited fixed-partition theorem, the pattern admits TEF1 if and only if this graph has a matching saturating all `r` active labels. A saturating matching extends to singleton owners by an arbitrary bijection among the other agents.

## 5. Proof of the algorithm

Soundness: An accepted pattern has a concrete embedding and a saturating matching. Apply its labels at the active positions and allocate singletons bijectively to the unmatched agents. Conditions (C)-(D), the last-singleton reduction, and zero residuals of singletons prove every original-prefix inequality. The output is one fixed recipient map; no reassignment is used.

Completeness: Normalize any feasible map to all nonempty final bundles. Read off its `r`, active type/label word, and, if present, `q`. The algorithm enumerates this pattern. Its original active positions show realizability. Its original active recipients show that the graph has a saturating matching. Any greedy embedding has exactly the same graph, hence also supplies a feasible output. Therefore a feasible instance cannot be rejected.

Complexity: For each `r`, there are at most `(dr)^h` words and at most `h+1` cuts (`s=0` has one branch). Summing over at most `k` values gives at most `k(2k+2)(kd)^(2k)` patterns. Embedding, exact graph construction, and bipartite matching are polynomial in `n,m,L`; rational sums and comparisons have polynomial bit cost. Type detection is also polynomial. Zero costs and ties are handled exactly, with no perturbation assumption.

## 6. Exact multiplicative-factor and social-cost optimization

The exact minimum achievable multiplicative TEF1 factor can be found by the same pattern enumeration and bottleneck matching. For each potential edge calculate the maximum of all required residual/comparison ratios, defining `0/0=0` and positive-over-zero as infinity; singleton owners contribute zero. For each pattern choose the bottleneck matching minimizing the maximum active edge weight, and take the minimum over patterns. For the customary range `alpha>=1`, take the maximum with one. The inherited nonempty normalization remains valid for every finite `alpha>=1`: an empty final bundle still forces all own residuals to be zero. Thus restricting to nonempty maps does not lose finite-factor existence when `m>=n`; for `m<=n` singleton allocations give factor one.

For social-cost optimization **normalization does not preserve cost**. For example, a zero-cost agent can receive all chores at cost zero, while forcing a positive-cost second agent to be nonempty increases total cost. This obstruction requires a separate branch; it is not erased by the structural theorem.

### Zero-residual branch

Any feasible map with an empty final bundle and a finite multiplicative factor has zero final own residual for every agent. Conversely, a map with zero final own residual has zero own residual at every prefix and is exactly TEF1. For nonnegative additive costs this is equivalent to assigning each agent at most one chore of strictly positive cost to that agent; arbitrary many zero-cost chores may also be assigned to her.

Let `U` be the set of chores whose costs are strictly positive for every agent. Each such chore must go to a distinct agent in a zero-residual map. Every other chore can be assigned at zero cost to any agent who values it at zero, without changing anyone's positive-cost count. Therefore the exact minimum social cost among zero-residual maps is the minimum-cost injection of `U` into the agents; it is infeasible if `|U|>n`. This is a polynomial-time bipartite matching problem. This argument applies whether or not the resulting map actually has an empty final bundle, which is harmless because the branch is part of a union.

### Nonempty-pattern branch

For a fixed realizable pattern and fixed finite factor `alpha`, keep each active agent/label edge only if its ratio threshold is at most `alpha`. Add one singleton-bundle vertex for every remaining chore type occurrence. Every singleton vertex is acceptable to every agent. Weight a bundle-agent edge by the observer's total cost of that bundle. A minimum-cost perfect matching now gives the cheapest `alpha`-TEF1 map with this pattern. Costs and acceptability are independent of the chosen embedding because joint types preserve complete cost columns; only type counts within each bundle matter to social cost. Unused singleton chores are truly separate vertices, even if they share a type.

Taking the minimum over the nonempty-pattern solutions and the zero-residual branch gives the globally cheapest `alpha`-TEF1 allocation. Completeness follows because every map either is nonempty (covered without cost-changing normalization) or has an empty bundle and belongs to the zero-residual branch. For `m< n`, every map has an empty bundle; for `m=n`, a nonempty map consists entirely of singletons and also has zero residual. Thus the zero-residual branch alone covers all cost optima when `m<=n`.

For lexicographic minimization of `(finite temporal factor, social cost)`, test the finite active-edge threshold values of every pattern in sorted order, taking the first threshold with a perfect matching, and at that threshold use the minimum-cost matching. Include the zero-residual branch with factor one. A matching bottleneck is attained at one of its active edge thresholds (or at one), so this finite enumeration is exact. The extra number of thresholds per pattern is at most `nr`, and all are exact rational numbers of polynomial bit length. This remains FPT in `(k,d)`.

Additive slack is also compatible with the pattern checks, but neither the nonempty normalization nor the zero-residual dichotomy is automatic for additive slack. No general additive-slack FPT claim is made here. No counting theorem is asserted without a separate canonical-labelling and multiplicity analysis.

## 7. Novelty boundary and sources

The active/singleton decomposition, acceptability matching, and nonempty normalization are proved in Part V, which gives the `m^(2k)` XP approach. The contribution in this part is the additional compression needed for the joint-parameter bound. Choi–Li–Teh, *Temporal Fair Division of Indivisible Mixed Manna: Tractable Settings*, [arXiv:2608.20033](https://arxiv.org/abs/2608.20033), gives fixed-agent/type-count polynomial algorithms and bounded-integer pseudo-polynomial results. Theorem 3.2 and Appendix B.2 of that work use at most `(m+1)^(d(n-1))` type-count matrix states, giving time `O((mn+T n^2 d)(m+1)^(d(n-1)))` in their notation. That bound does not give FPT in `(m-n,d)` for unbounded `n`. Their two-type online existence result is also inherited, not claimed here.

Teh, *Closing Gaps in Temporal Fair Division for Chores*, [arXiv:2611.25892](https://arxiv.org/abs/2611.25892), already gives a fixed-number-of-agents FPTAS for the optimal multiplicative factor, so Section 6 is an **exact combined-parameter** comparison, not a new fixed-`n` approximation claim. Teh's static bounded-surplus work [B] provides an additional comparator: its surplus-based running time is XP and it does not impose all-prefix temporal constraints.

The decisive new proof step here is that the positions of arbitrarily many singleton chores can be eliminated by a two-state comparison bound and a short-word embedding, preserving all temporal constraints.

## 8. Executed exact diagnostics

`typed_fpt.py` implements the representation, exact rational bottleneck tests, and an exact rational Hungarian assignment solver. To avoid spending time on impossible type words, it constructs the distinct length-`q` subsequences of the appropriate prefix by a bounded-length dynamic program, then appends the compulsory suffix. There are at most `d^q` distinct complete prefix words and at most `sum_(j<=q) d^j` intermediate words, so the same combined-parameter FPT bound applies. The `d=1` sum is `q+1`, not a division by `d-1`.

The independent reference in `validate_typed_fpt.py` enumerates labelled recipient maps and, for every prefix and observer, every permissible own-chore deletion. It does not reuse active normalization, short-word compression, matching, or the residual-as-total-minus-maximum formula. The Hungarian solver is separately compared with all permutations of small assignment matrices, including forbidden edges.

The executed report `validation.json` records all 256 binary `2x4` cost matrices, 70 seeded rational typed instances, four `m< n` fixtures, and Teh's attributed three-agent nine-chore instance: **331 instances**, **1,324 exact optimization comparisons**, **23,015 realizable pattern evaluations**, and **80 independent Hungarian checks**, all passing. These are implementation checks, not a proof of the general theorem or a novelty certificate.

For Teh's Table 3, both the short-word solver and labelled-map exhaustive reference return exact optimal temporal factor `11/10`; among allocations with that factor the minimum social cost is `40`. A zero-based recipient map attaining both is `(1,0,2,0,2,1,0,2,1)`. The record `teh_exact_optimum.json` preserves the exact matrix, witness and attribution. This is a finite optimum calculation for a known counterexample, not a new counterexample family.


---

# Part III. An exact geometric approximation frontier

## III.1 Family and statement

In arrival order, let the three exponent rows be

\[
\begin{array}{c|rrrrrrrrr}
p&2&0&1&3&5&6&4&7&8\\
d&1&2&0&3&4&6&5&7&8\\
q&3&1&0&2&5&4&6&7&8
\end{array}
\]

and set c_i(g)=h^{e_i(g)} for every real h≥2. Each row is a permutation of the same powers. This is the strict refinement of Teh's attributed nine-chore exponent obstruction used in Part I, not a newly discovered obstruction. Let α*(h) denote the minimum, over all 3^9 recipient paths, of the maximum temporal EF1 factor.

**Theorem III.1.** For all real h≥2,

\[
\alpha^*(h)=\frac{h^2}{h+1}.
\]

Dividing every row by its common positive sum preserves the equality. The following proof uses a finite certificate of integer polynomial inequalities. The certificate and its complete generation and independent reconstruction are supplied with the manuscript.

## III.2 Exact upper certificate

Use zero-based agent numbers (p,d,q)=(0,1,2) and the fixed path

\[
(2,0,1,0,1,2,0,0,1).
\]

For every prefix t and ordered pair i≠j, form R=the sum of i's own powers after removing the largest and D=the sum of i's powers in j's bundle. Because h>1, the removed chore is determined by its exponent. Each is an integer polynomial in h. The desired inequality is

\[
h^2D-(h+1)R\ge0.
\]

For all 9·3·2=54 comparisons, substitution h=2+x yields a polynomial with nonnegative integer coefficients. Every such inequality therefore holds for all x≥0. At prefix six, observer q against p has exactly R=h³ and D=h+h². Its ratio equals h²/(h+1). Since this target exceeds one when h≥2, the chosen path has exactly the claimed factor, rather than merely an upper bound.

## III.3 Exact lower certificate and completeness

Because costs are positive, any path whose first three recipients are not distinct gives a second own item while another bundle is empty. It has infinite factor. There are 3^9−6·3^6=15309 such paths.

Start the finite tree at the six permutations of (0,1,2). Extend each live prefix by each of the three recipients. At a new prefix, prune it if there is a comparison whose polynomial

\[
(h+1)R-h^2D
\]

has only nonnegative coefficients after h=2+x. At every root and extension all three bundles are nonempty, so D>0. Such a prefix has ratio at least h²/(h+1), and all its completions inherit that prefix ratio. Zero polynomials are valid weak lower witnesses and are intentionally included.

The live prefix counts at lengths 3 through 9 are

\[
6,6,6,5,5,4,0.
\]

The complete recorded tree has 96 extension nodes, of which 70 are pruned. Every live node has exactly its three recorded children at the next step. Its empty last layer covers all 6·3^6=4374 initially injective paths. Together with the infinite-factor paths this covers all 19683 allocations and establishes the lower bound. The upper certificate proves equality. ∎

## III.4 Certificate representation and verification boundary

For a polynomial P(h)=sum_j a_j h^j, the coefficient of x^r after h=2+x is exactly

\[
b_r=\sum_{j\ge r} a_j {j\choose r}2^{j-r}.
\]

`code/ordinal/power_family.py` records each node's path, comparison pair, and the entire integer coefficient list b. `code/ordinal/POWER_FAMILY_CERTIFICATE.json` contains all 96 nodes and all 54 upper inequalities. The separate reconstruction in `code/complexity/root_local_review/check_root_modules.py` uses symbolic expansion rather than the author's binomial-shift routine; it reconstructs R and D from the original exponents, checks all child branches, and enumerates all 19683 paths for coverage. No sampled parameter values, floating arithmetic, or optimization-solver trust are used to justify the real-parameter theorem. The resulting finite identity/nonnegativity checks are a computer-assisted component with a declared Python/SymPy implementation boundary, not a Lean-kernel certificate.

The same instance has canonical exponent γ=1 by Part I. The exact formula strengthens the leading-order asymptotic statement for this family alone; no exact finite-h formula for every ordinal profile is asserted.



---

# Part IV. The three-agent nine-chore threshold

## Overview and verification scope

The two complete Python certificate replays described in this part were executed on 25 November 2026. They are retained computational evidence, not new executions for the present revision.

For three agents with arbitrary nonnegative real additive costs and a fixed, known arrival order, we prove that every instance of at most eight chores admits an irrevocable allocation that is envy-free up to one own chore at every prefix. Together with Teh's existing nine-chore counterexample, this determines the minimum failure size to be nine. The upper-bound instance is attributed, not claimed as a new construction.

We reduce eight-chore existence to a seven-chore allocation with a completely unenvying final agent. A family of 486 paths with distinct recipients for the first three chores, paired with three possible final agents, gives 1,458 candidates. Their simultaneous failure is exactly a quantifier-free linear-real-arithmetic formula in 21 variables. A valid initial-block symmetry reduction leaves 1,490 assertions. The fixed proof certificate is checked in full by a guarded version of the preserved author checker and a separately implemented Python-standard-library checker. Both accept all 126,909 proof nodes, including 7,906 exact Farkas combinations. Independent symbolic reconstruction binds the input to the allocation definition. No bounded integer grid or floating-point tolerance is used for the universal theorem.

This is a written computer-assisted proof with an explicitly identified implementation boundary. It does not constitute a full Lean proof or an online allocation guarantee without future information. The dated execution records and content hashes identify the certificate evidence used below.

**Theorem.** The smallest number of chores for which a three-agent nonnegative-real additive instance can fail to admit a temporal EF1 allocation in the fixed-known-order, no-reassignment model is nine.

## 1. Original problem and scope

Let the agent set be \(N=\{0,1,2\}\), and let the chores arrive in the order \(0,\ldots,m-1\). Agent \(i\)'s cost for chore \(k\) is \(c_{ik}\geq0\); her cost for a set is the sum of its individual costs. The complete instance and arrival order are known in advance. An assignment \(a(k)\in N\), once made, cannot be changed.

At a prefix of length \(t\), agent \(j\)'s bundle is

\[
A_j^t=\{k< t:a(k)=j\}.
\]

The prefix satisfies chore EF1 exactly when, for every pair \(i,j\), deleting at most one chore from agent \(i\)'s own bundle leaves cost no greater than her evaluation of agent \(j\)'s bundle:

\[
\exists r\in A_i^t\cup\{\bot\},\qquad
\sum_{k\in A_i^t\setminus\{r\}}c_{ik}
\leq\sum_{k\in A_j^t}c_{ik}.
\]

Here \(\bot\) denotes no deletion. TEF1 requires this condition at every prefix \(t=0,\ldots,m\). The allocations at different prefixes must be consistent restrictions of one assignment. This is not the online model in which future costs are unknown.

Section 7 of Teh's original paper explicitly asks: “what is the minimum number needed in each case?” [1] Our fixed target is the minimum size for failure of exact TEF1. The paper also asks how many chores are needed for a family of instances to have unbounded optimal approximation factors. A single fixed numerical nine-chore example does not replace the proof of that parameterized family.

## 2. Reducing the eight-chore problem to seven chores

Call agent \(i\) completely unenvying at a prefix if

\[
\sum_{k\in A_i}c_{ik}\leq\sum_{k\in A_j}c_{ik}
\quad\text{for every }j.
\]

This describes agent \(i\)'s own comparisons. It does not mean that the other agents do not envy her.

### 2.1 A sufficient recipient for the next chore

If the current prefix is EF1 and agent \(i\) is completely unenvying, assigning any new chore to \(i\) preserves EF1.

To see this, delete the newly received chore in agent \(i\)'s next EF1 comparison. Her remaining bundle is exactly her old bundle, whose cost is no greater than any comparison bundle's old cost. Every other agent keeps her own bundle, so her previous deletion witness remains available. Her evaluation of agent \(i\)'s bundle can only increase, and her evaluations of the remaining bundles do not change. This step uses nonnegativity of the new chore's costs. All comparisons therefore remain valid.

Consequently, the following seven-chore property suffices for universal existence with eight chores:

> **Seven-chore covering lemma.** Every three-agent, seven-chore instance with nonnegative real additive costs has a TEF1 path whose final prefix contains at least one completely unenvying agent.

### 2.2 The reverse implication

Universal eight-chore existence also implies this seven-chore property. Given a seven-chore instance, append an eighth chore with cost \(1+\sum_{k<7}c_{ik}\) for agent \(i\). In any eight-chore TEF1 allocation, the appended chore is the most costly own chore of its recipient. Deleting a most costly chore minimizes the remaining cost, so the final EF1 comparisons also hold after this deletion. The remaining cost is precisely the recipient's own bundle cost at the seven-chore prefix. Thus she was completely unenvying at that prefix.

This equivalence shows that searching for a safe final recipient preserves the difficulty of the original problem. It does not restrict arbitrary costs to a special family. The actual certificate only needs to address the 21 real costs of the first seven chores.

## 3. Finite candidates and the exact arithmetic formula

We use only candidates that assign the first three chores to distinct agents. At each of the first three prefixes, every agent has at most one chore, so EF1 holds automatically for nonnegative costs. Each of the remaining four chores has three possible recipients, giving

\[
3!\,3^4=486
\]

seven-step paths. Designating an agent \(u\) as a candidate recipient of the eighth chore gives 1,458 candidates. For zero-cost instances this family does not contain every feasible path. The proof only needs it to be a sufficient covering family.

Fix a candidate path \(a\). For chore index \(t\in\{3,4,5,6\}\), only the recipient \(i=a(t)\) can newly violate an EF1 comparison upon this arrival. The preceding EF1 conditions and nonnegativity preserve the other agents' comparisons. Let \(O\) be the recipient's bundle at this point and \(J\) the bundle of another agent \(j\). The set \(O\) is nonempty because it contains the newly assigned chore. Failure of this EF1 comparison is equivalent to

\[
\bigwedge_{r\in O}
\left(\sum_{k\in O\setminus\{r\}}c_{ik}
      -\sum_{k\in J}c_{ik}>0\right).
\]

The requirement that strict envy remain after every possible own-chore deletion is a conjunction. With nonnegative costs, deleting nothing cannot improve the comparison, so this formula also captures the at-most-one-deletion definition. Replacing this conjunction by a disjunction would change the problem. The author formula and an independent standard-library reconstruction have been compared symbolically, with exact arithmetic, for all 1,458 candidates.

For the designated final agent \(u\), failure of the completely unenvying condition is

\[
\bigvee_{j\ne u}
\left(\sum_{k\in A_u^7}c_{uk}
      -\sum_{k\in A_j^7}c_{uk}>0\right).
\]

Take the disjunction of the failed comparisons from rounds four through seven and the failed final comparisons. This gives the candidate-failure formula \(F_{a,u}(c)\). Some cost instance is not covered by this restricted candidate family exactly when the following formula is satisfiable:

\[
\Phi(c)=
\left(\bigwedge_{i<3,\,k<7}c_{ik}\geq0\right)
\wedge\left(\bigwedge_{(a,u)}F_{a,u}(c)\right).
\]

This is a formula of quantifier-free linear real arithmetic. The variables are not restricted to integers or a grid, and no floating-point tolerance is introduced. A satisfying model of \(\Phi\) would show only that this restricted family fails to cover the instance: a TEF1 path outside the family, also ending with a completely unenvying agent, might still exist. Such a model cannot automatically be called a counterexample to the original problem. In the other direction, unsatisfiability of \(\Phi\) suffices to give a required candidate for every cost instance, and hence the seven-chore property and eight-chore existence. Sections 4 and 7 supply the symmetry bridge and complete exact certificate replay for this formula.

## 4. Valid symmetry reduction on the initial block

Agent labels may be renamed arbitrarily. In the candidate paths, the first three chores are assigned to distinct agents. Their relative order can therefore also be used for symmetry reduction: the first three prefixes remain fair because bundles are singletons or empty, and every later prefix contains the same three initial chores. The arrival order of the remaining four chores cannot be changed arbitrarily in this way.

Choose a global minimum in the initial \(3\times3\) cost block and move it to position \((0,0)\). Next, if necessary, interchange columns 1 and 2 so that \(c_{01}\leq c_{02}\), and interchange rows 1 and 2 so that \(c_{10}\leq c_{20}\). These latter operations fix column 0 and row 0, respectively, and do not destroy the earlier conditions. We obtain

\[
c_{00}\leq c_{ij}\quad(i,j<3),\qquad
c_{01}\leq c_{02},\qquad c_{10}\leq c_{20}.
\]

There are \(3!\,3!=36\) row/column relabelings. Ties do not omit any instance: choose any minimizer and make swaps according to weak inequalities.

The formal bridge uses an explicit restoration direction. If the transformed costs are \(c'(i,t)=c(\rho(i),\sigma_{\rm ext}(t))\), where \(\sigma_{\rm ext}\) permutes only the first three indices and fixes all later indices, then the original path restored from a transformed path \(b\) is

\[
a(s)=\rho\bigl(b(\sigma_{\rm ext}^{-1}(s))\bigr).
\]

For prefixes of length at least three, a set bijection preserves the bundle costs. The deletion index is mapped forward by \(\sigma_{\rm ext}\) at the same time. Shorter prefixes are handled directly by injectivity of the first three recipients. A solver's `UNSAT` output does not supply this semantic bridge.

Let \(C(c)\) denote the initial ordering conditions in this section. The formula submitted for verification is \(\Phi_{\rm sym}(c)=\Phi(c)\wedge C(c)\). It has 21 nonnegativity assertions, 1,458 candidate-failure assertions, and 11 ordering assertions. The last group includes the redundant but harmless \(c_{00}\leq c_{00}\), giving 1,490 assertions altogether. Every original cost profile can be moved into this ordering region by the stated permutations, and any successful candidate can be restored to a path for the original instance. Thus proving \(\Phi_{\rm sym}\) unsatisfiable suffices for the target; no additional restriction on the cost domain is being imposed.

## 5. The existing nine-chore upper bound and independent recomputation

The following nine-chore cost matrix is Teh's Table 3 [1], not a new counterexample discovered by this project:

| Agent | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p | 2 | 1 | 2 | 2 | 8 | 8 | 4 | 8 | 8 |
| d | 2 | 3 | 1 | 3 | 3 | 5 | 5 | 5 | 5 |
| q | 5 | 2 | 1 | 2 | 10 | 5 | 10 | 10 | 10 |

The independent checker starts from the empty allocation, tries all three recipients at every step, and tests every possible own-chore deletion according to the original definition. It does not call the author checker. The numbers of surviving prefixes at lengths zero through nine are

\[
1,3,6,6,6,6,5,5,3,0.
\]

Only three paths survive at length eight, and all nine possible final extensions have strict failed comparisons. This finite calculation has been recomputed exactly. The corresponding Lean source uses prefix pruning, a case analysis on the unrestricted deletion index at each failed leaf, and exact integer-valued arithmetic over the reals. Those historical Lean sources do not supply complete current formal verification; only the exact Python recomputation is used in this written proof.

Combining the universal eight-chore existence established here with this attributed nine-chore counterexample gives a minimum of nine. For instances with fewer than eight chores, append zero-cost chores, apply the eight-chore statement, and restrict the resulting path to the original prefix. Thus the theorem includes every smaller number of chores, including zero.

## 6. Relation to nearby work

The AAMAS 2025 work of Elkind et al. introduced the temporal fair-division framework and studied feasible settings including two agents [2]. Teh's subsequent work already establishes that three-agent chore TEF1 can fail in general [1]. Our target is the exact minimum number of chores left open in that paper, not the already resolved general nonexistence question.

Xinkai Zhang's static EFX work proves existence for three agents and seven or eight chores, allows arbitrary nonnegative real costs, and uses linear-real-arithmetic solvers in computer-assisted proofs [3]. It is a close neighbor both in method and in instance size and must be credited explicitly. It does not require fairness at every arrival prefix, and its chore-reordering operations cannot be used directly to prove the present statement. Encoding a finite problem in linear arithmetic is not claimed as an original method of this project.

Chen's independent work [5], submitted on 18 November 2026, also gives a three-agent nine-chore construction ruling out every finite temporal-EF1 approximation factor. This is another prior general nonexistence result, not a contribution of this project. Its Section 5 does not provide the universal eight-chore existence proved here. The concrete bounded-integer matrix in Section 5 of this manuscript remains attributed specifically to Teh's Table 3.

The contribution comparison is limited to the cited and inspected sources. It does not establish global priority.

## 7. Complete certificate proof and implementation boundary

### 7.1 Fixed input and complete replay

The preserved archive `code/replay_bundle.tar.gz` has SHA-256 `bd3ae31055cddaffde4f7752502de7a4a6447ef23f0f783f933d6e2d365466fb`. Its query and certificate have SHA-256, respectively,

- `ff9bb4ca88db0497699be272409d58c187ac14c8d3df0424bbef05d7a375377c`;
- `fc56a793107dc5d60a2767b9e530d901c077bc3badf7d69befffa0c7623fc2f6`.

The query differs from the independently checked assertion-only file solely by a `QF_LRA` logic declaration and a final `check-sat` command; this byte relation was checked in the dated execution record. The standard-library semantic audit reconstructs every candidate directly from prefix bundles and every possible own deletion. It agrees on all 1,490 assertions, including the 21 domain conditions and 11 symmetry conditions. Separately, the standard-library certificate checker expands SMT `let` bindings with their parallel scope and compares the ordered raw assertion ASTs, before arithmetic normalization, against the certificate. Thus the replay cannot silently certify an easier normalized input or a different finite-grid problem.

The proof graph contains 156,616 nodes in all and 126,909 proof nodes. Every proof node is checked, including any node not used at the final root. The rule inventory is:

| Rule | Nodes |
|---|---:|
| Original assertion | 715 |
| Propositional definition axiom | 1,385 |
| Local hypothesis | 2,254 |
| Hypothesis-discharge lemma | 7,285 |
| Modus ponens | 706 |
| Exact rewrite | 706 |
| Arithmetic lemma | 7,906 |
| Unit resolution | 105,952 |

Only 715 assertion leaves occur in the proof; this does not mean that the 1,490-assertion input was partially bound. All input assertions were bound, and every assertion leaf must refer to one of them. The unused assertions only strengthen an already inconsistent conjunction.

### 7.2 Soundness of the Boolean proof rules

Let \(A\) be the set of bound original assertions, \(\Delta(v)\) the undischarged local assumptions of proof node \(v\), and \(\varphi(v)\) its conclusion. In topological order the invariant is

\[
 (\bigwedge A)\land(\bigwedge\Delta(v))\Longrightarrow\varphi(v).
\]

Assertion leaves must belong to \(A\). A hypothesis node introduces its own conclusion. Ordinary inference nodes keep the union of all premise hypotheses; duplicate formulas may be contracted. Modus ponens checks the actual endpoints of a proved Boolean equivalence. Unit resolution requires a complementary literal for each proved unit and checks that the residual clause is exactly the stated conclusion. A whole compound formula may serve as a literal; this is ordinary propositional substitution, not a new assumption.

A discharge node has one proof premise whose conclusion is false. For every still-active hypothesis, its negation must occur in the output clause, allowing only double-negation elimination and literal treatment of whole compound formulas. If that clause were false, all active hypotheses would hold, contradicting the premise. Hence the clause follows from \(A\) alone and the local assumption set may be emptied. Omitting even one active hypothesis is rejected. The final root concludes literal false with an empty active-assumption set.

Each definition axiom is checked as a propositional tautology by exhaustive truth tables with the raw arithmetic comparisons treated as independent atoms. Each rewrite is checked by exact rational affine normalization, positive rescaling of inequalities, and valid Boolean identities (associativity, commutativity, idempotence, constants, complements, double negation, and equivalence). No arithmetic inequality is accepted merely because a solver labels it a rewrite.

### 7.3 Soundness of every arithmetic lemma

For each arithmetic clause, negate all its literals. In this fixed certificate the arithmetic nodes have no proof premises. Each held inequality is converted exactly to
\(a_\ell\cdot c+b_\ell\le0\), or to its strict version. The supplied weights are rational numbers. For every lemma the checker verifies

\[
 \lambda_\ell\ge0,\qquad
 \sum_\ell\lambda_\ell a_\ell=0,\qquad
 B=\sum_\ell\lambda_\ell b_\ell\ge0.
\]

It requires either \(B>0\), or \(B=0\) with at least one strict inequality whose multiplier is strictly positive. The first case contradicts the nonpositive weighted sum. The second contradicts its strict negativity. A zero-weight strict inequality supplies no strictness. Therefore the original clause is true over all real assignments, not only rational assignments. All 7,906 such combinations were recomputed with exact `Fraction` arithmetic, and their multipliers, residuals and strictness witnesses are recorded individually.

The accepted syntax is deliberately narrow: real numerals and declared variables, addition, unary negation, scalar multiplication, weak comparisons, and the listed Boolean connectives. Division, nonlinear products (including syntactically nonlinear products whose coefficients might cancel), mismatched operator names/kinds, unsupported rules, ill-typed nodes, and forward or cyclic references are rejected. Four acceptance controls and twenty targeted rejection tests exercise the principal soundness risks. Those tests support implementation review; the full-instance replay remains a separate run with the fixed input and certificate hashes enforced.

### 7.4 From the checked contradiction to the threshold

The rule invariant and the empty-assumption false root show that the bound query is unsatisfiable. Sections 3 and 4 identify it as simultaneous failure of every candidate after a valid symmetry reduction. Hence every nonnegative real seven-chore instance has a candidate path and a completely unenvying final agent. Section 2 extends this path to any eighth chore, and Section 5 supplies the attributed nine-chore obstruction. This proves the theorem.

The separate exact-rational constructor `code/recovery_2026_11_25/construct_allocation.py` enumerates the 486 paths, tests the definition directly, selects a completely unenvying agent, and appends the eighth chore. Shorter inputs are padded with zeros and then restricted. Integers and rational strings are accepted; floating-point inputs, negative costs and more than eight chores are rejected. The constructor supplies witnesses for rational inputs, while the symbolic certificate proof covers arbitrary real inputs. Its finite diagnostic examples are not used as evidence of universal coverage.

### 7.5 Executed verification and computational assumptions

The first recorded replay entry point is `code/recovery_2026_11_25/run_hardened_precheck.py`, with the `narrow_fragment.py` guard around the preserved author checker. It binds the archive query and certificate and traps the five named Z3 Python entry points `Context`, `Solver`, `SolverFor`, `SimpleSolver`, and `main_ctx`; no such call was attempted. This is a statement about those trapped entry points, not an omniscient count of every native-library operation.

The second entry point is `code/recovery_2026_11_25/independent_certificate_verifier.py`, SHA-256 `6539816b2ddcf931e3d8fd21d5a6b75d92c3a6529c57d74736681b4f1cbfbdaa`. It was run with `python -I -S`, imports only the Python standard library, and imports neither the author checker, upstream reconstruction functions, Z3 nor other solver bindings. Its implementation was developed separately with knowledge of the certificate schema. Separate implementation does not constitute external peer review.

The computational assumptions include Python, its exact-integer/rational arithmetic, the inspected checker implementations, their parsers, and the written semantic arguments. Hashes bind this particular evidence; they are not proofs of mathematical correctness. The dated execution records are in `results/p1_recovery_2026_11_25/`. No complete Lean reconstruction of this certificate and its semantic connection to all statements in this manuscript has been completed. Partial formalization of individual components does not remove the stated implementation assumptions.

## Appendix A. Fixed upstream sources and local adaptations

For source reproducibility, the official GitHub API was used to inspect commit `c46c64088ad41a47766a27bd2464d222557a5169`. The Git blob SHA values of the following three files at that commit match the source-object identifiers recorded at retrieval. A byte-level check found that each local file has one extra LF newline byte at its end. Removing that byte and recomputing the Git blob SHA gives exactly the official object identifier in each case. The SHA-256 values below refer to the actual retained local files, including the extra newline. This provides a reproducible content anchor for the retained files.

- [`examples/python/proof_certificate.py`](https://github.com/Z3Prover/z3/blob/c46c64088ad41a47766a27bd2464d222557a5169/examples/python/proof_certificate.py)  
  Git blob SHA: `6134905d9140213e81643c224443fdc0177c88a9`.  
  SHA-256: `26bde2e31bf88382e59017fc8d6d088fb933d3a54d0e7acd16ab3ce403c63c4e`.
- [`examples/python/proof_clause_log.py`](https://github.com/Z3Prover/z3/blob/c46c64088ad41a47766a27bd2464d222557a5169/examples/python/proof_clause_log.py)  
  Git blob SHA: `f9e5f92542c82c68c439e160a55a3f0065dfa042`.  
  SHA-256: `b313f7daa93ae33e7c3e837c7cd0f63665a4202b18b79d3610c9b05891cbaf6e`.
- [`examples/python/proof_to_lean.py`](https://github.com/Z3Prover/z3/blob/c46c64088ad41a47766a27bd2464d222557a5169/examples/python/proof_to_lean.py)  
  Git blob SHA: `dbf2a679e7f460cb2e1bccb6a20f772fe3ab85df`.  
  SHA-256: `a03efc5495dfd11b2b104634f7b39f5bd199916a1e672eea2b8f262f24cda188`.

Apart from the documented final newline, the three files retain the upstream code and copyright notices. `adapt_z3_real.py` and `adapt_z3_real_stream.py` remain early Lean export adapters. They are not the current Python proof-checking entry points. The actual two replay routes are specified in Section 7.5 and their dated execution records are included. The preserved author's dependency is `z3-solver 5.4.1.0`; the independent checker has no external package dependency. Lean 4.19.0 is the historical target toolchain; no complete Lean build is asserted here.

## References

[1] Nicholas Teh. *Closing Gaps in Temporal Fair Division for Chores*. arXiv:2611.25892v1, 19 November 2026. https://arxiv.org/html/2611.25892v1

[2] Edith Elkind, Alexander Lam, Mohamad Latifian, Tzeh Yuan Neoh, and Nicholas Teh. *Temporal Fair Division of Indivisible Items*. AAMAS 2025; arXiv:2410.14593v1. https://www.ifaamas.org/Proceedings/aamas2025/pdfs/p676.pdf

[3] Xinkai Zhang. *EFX Allocations for Three Agents and Seven or Eight Chores*. arXiv:2609.10585v2, 6 October 2026. https://arxiv.org/abs/2609.10585v2

[4] Microsoft Corporation and Z3 contributors. *Native proof-certificate export, clause-log reconstruction, and Lean reconstruction scripts*. `Z3Prover/z3`, `examples/python`, content verified at commit `c46c64088ad41a47766a27bd2464d222557a5169`, accessed 24 November 2026. [Official fixed version](https://github.com/Z3Prover/z3/tree/c46c64088ad41a47766a27bd2464d222557a5169/examples/python). Appendix A records the file identifiers, verification method, and local adaptations.

[5] Tianqi Chen. *Temporal Fair Division: Simultaneous Guarantees for Goods and Chores*. arXiv:2611.23782v1, 18 November 2026, Section 5. https://arxiv.org/html/2611.23782v1


---

# Part V. Active bundles, a nonempty normal form, and an exact XP algorithm

This part proves the arbitrary-agent structural reduction and XP algorithm used
in Parts II and VI. Its enumeration alone is XP in the excess. Part VI combines
this reduction with a population bound to obtain the single-parameter FPT result.

## 1. Model and statements

There are \(n\ge2\) agents and \(m\) chores, arriving in the fixed order
\(0,\ldots,m-1\). All costs \(c_i(g)\) are finite, nonnegative, and additive.
The entire instance is known before any assignment. An allocation is a single
recipient map; earlier assignments are not revised during its execution. For a
set of chores \(S\), put

\[
R_i(S)=\sum_{g\in S}c_i(g)-\max(\{c_i(g):g\in S\}\cup\{0\}).
\]

This is the least cost remaining after deleting at most one own chore. A path
is temporal EF1 (TEF1) if
\(R_i(A_i^t)\le c_i(A_j^t)\) for every prefix \(t\) and every pair of distinct
agents \(i,j\), with \(A_i^t\) denoting the chores owned by \(i\) before \(t\).

An **active bundle** is a final bundle with at least two chores. A singleton or
empty bundle is nonactive. This definition concerns the final allocation;
every bundle may still be empty at earlier prefixes.

The results are the following.

1. For a fixed unlabelled partition into \(n\) bundles, TEF1 assignment of those
   bundles to agents is equivalent to a matching that saturates just its active
   bundles in a temporal acceptability graph. All comparisons, including empty
   prefix bundles, remain in the edge definition.
2. If \(m\ge n\), existence of any TEF1 allocation implies existence of one with
   every final bundle nonempty. This requires proof when zero costs are allowed.
3. With \(k=m-n\ge0\), a feasible instance has such a witness with at most \(k\)
   active agents and at most \(2k\) chores in active bundles. Enumerating those
   unlabelled bundles and using matching decides existence in
   \(T(n,m)\operatorname{poly}(n,m,L)\) bit operations for rational costs of input
   length \(L\), where, for \(k\ge1\),

   \[
   T(n,m)=\sum_{r=1}^{\min(n,k)}
   {m\choose k+r}\,p_{\ge2}(k+r,r)
   \le k\,m^{2k}k^{2k}.
   \tag{1}
   \]

   Here \(p_{\ge2}(h,r)\) counts partitions of \(h\) labelled chores into \(r\)
   unlabelled blocks, every block of size at least two. There is no factor
   enumerating assignments of the \(r\) active bundles to \(n\) agents.
4. A negative decision has a finite Hall-obstruction certificate with explicit
   strict prefix inequalities witnessing the necessary absent graph edges.

For \(m\le n\), assigning the chores to distinct agents is immediately TEF1.
The algorithm is therefore polynomial for each fixed nonnegative excess
\(\max(0,m-n)\). The exponent in (1) depends on that excess: this is membership
in XP, with no claim of fixed-parameter tractability, an optimal exponent, a
kernel, or a new universal existence threshold for arbitrary \(n\).

## 2. A matching characterization for a fixed partition

Fix disjoint bundles \(P_1,\ldots,P_n\) partitioning all chores, allowing empty
bundles. Put \(P_b^t=P_b\cap\{0,\ldots,t-1\}\). Join agent \(i\) to bundle
\(b\) exactly when

\[
R_i(P_b^t)\le c_i(P_d^t)
\quad\text{for all }t=0,\ldots,m\text{ and all }d\ne b.
\tag{2}
\]

**Theorem 1.** A TEF1 recipient map with these final bundles exists if and only
if this graph has a perfect matching. Equivalently, the subgraph induced by the
active bundle vertices has a matching saturating all those vertices.

**Proof.** A bijection assigning bundles to agents is TEF1 precisely when every
selected pair satisfies (2). The identity of the agent receiving a comparison
bundle does not occur in (2): every comparison uses the observing agent's own
costs. Thus the selected pairs are exactly a perfect matching.

For an empty or singleton final bundle, every prefix bundle is also empty or
singleton, so its residual is zero. All comparison costs are nonnegative.
Consequently every nonactive bundle is adjacent to every agent. Any matching
saturating the active bundles can therefore be extended by an arbitrary
bijection from the remaining agents to the nonactive bundles. The reverse
implication is restriction of a perfect matching. \(\square\)

This explains precisely why the names of singleton recipients may be ignored
once the active bundles and their recipients are fixed. It does not permit
ignoring singleton chores or their arrival times. If a singleton chore has not
arrived, its bundle contributes the comparison value zero. A permanently empty
bundle contributes zero at every prefix.

The edge test may include \(d=b\) without changing it, because
\(R_i(P_b^t)\le c_i(P_b^t)\) always holds. The implementation uses this equivalent
form to compare each residual with the minimum cost of all prefix bundles.

## 3. Nonempty normal form, including zero costs

**Lemma 2.** If \(S\subseteq T\), then \(R_i(S)\le R_i(T)\).

**Proof.** It suffices to add one chore of cost \(x\ge0\). If the previous largest
cost is \(M\ge0\), the residual increases by
\(x+M-\max(M,x)=\min(M,x)\ge0\). \(\square\)

**Theorem 3.** If \(m\ge n\) and a TEF1 allocation exists, a TEF1 allocation with
all final bundles nonempty exists.

**Proof.** Start with any feasible recipient map. If its final bundles are all
nonempty, there is nothing to do. Otherwise choose a finally empty agent \(e\).
For every agent \(i\ne e\), the final comparison against \(e\) gives
\(R_i(A_i^m)\le c_i(\varnothing)=0\). Residuals are nonnegative, so they are zero.
The empty agent also has zero residual. Lemma 2 implies that every agent's
residual is zero at every prefix.

Because \(m\ge n\) and some final bundle is empty, another final bundle has at
least two chores. Move one of its chores to agent \(e\) in the recipient map.
The donor's prefix bundles only shrink, so its prefix residuals remain zero by
Lemma 2. The new recipient owns at most one chore at every prefix. Every other
agent's own prefix bundle is unchanged. Thus every prefix residual is still
zero, which is no greater than any nonnegative comparison-bundle cost. The new
map is TEF1 and has one fewer empty final bundle. Repeating finishes after at
most \(n-1\) moves. \(\square\)

The moves construct a different map before execution. They do not claim that a
planner may reassign already completed chores during execution. This normal form
concerns final nonemptiness, not distinct recipients for the first \(n\) arrivals.

**Corollary 4.** Let \(m=n+k\), and take a nonempty feasible final partition. If
it has \(r\) active bundles containing \(h\) chores in all, then

\[
m=h+(n-r),\qquad h=k+r,\qquad r\le k,\qquad h\le2k.
\tag{3}
\]

**Proof.** The other \(n-r\) bundles contain exactly one chore each. Every active
bundle contains at least two, so \(h\ge2r\). Substitute \(h=k+r\). \(\square\)

These bounds apply to the existence of a normalized witness, not to every
feasible allocation. With \(n=m=2q\) and all costs zero, assign two chores to each
of \(q\) agents and nothing to the other \(q\). This path is TEF1 and has \(q\)
active agents although \(k=0\). Theorem 3 supplies a different, all-singleton
witness. Even a finally nonempty zero-cost path need not start with distinct
recipients: for \(n=2,m=3\), the path \((0,0,1)\) is an example.

## 4. Exact algorithm and complexity

For \(m>n\), enumerate \(r=1,\ldots,\min(n,k)\). Choose a set \(H\) of
\(k+r\) chores and partition \(H\) into \(r\) unlabelled blocks of size at least
two. Make each chore outside \(H\) its own singleton bundle. There are exactly
\(m-(k+r)=n-r\) of those bundles. For each resulting template, construct the graph
in Theorem 1 and seek a matching saturating its active bundle vertices.

When such a matching exists, assign the active bundles according to it and the
singleton bundles arbitrarily to the remaining agents. Otherwise continue. A
failed search over all templates returns that no TEF1 allocation exists.

**Theorem 5.** This procedure is correct, with the template bound (1).

**Proof.** Theorem 1 proves that any returned assignment is TEF1. Conversely, if
any TEF1 map exists, Theorem 3 gives a nonempty one. Its active bundles satisfy
(3), so their set \(H\) and partition occur in the enumeration. Theorem 1 gives a
saturating matching for that template, which the matching algorithm will find.
Therefore the procedure cannot reject a feasible instance.

For fixed \(r\), there are \({m\choose k+r}\) choices of \(H\) and
\(p_{\ge2}(k+r,r)\) partitions. Labelling the blocks only overcounts, giving
\(p_{\ge2}(k+r,r)\le r^{k+r}\). Since \(r\le k\) and \(k+r\le2k\), summing yields
(1). The zero-excess case was already handled by distinct recipients.

For each template, a direct edge computation maintains all \(n\) prefix-bundle
costs in each observer row, checking its \(r\) candidate active residuals at every
prefix. This takes \(O(nm(n+r))\) rational arithmetic and comparison operations.
An augmenting-path algorithm finds a maximum matching in \(O(nr^2)\) further
steps. Prefix sums and comparisons of rational input costs have polynomial bit
cost in the input length and \(m,n\). This proves the claimed bound. \(\square\)

For arbitrary real costs the same finite procedure is an arithmetic/comparison
oracle algorithm. The bit-complexity assertion is specifically for exact
rational input. The supplied Python implementation uses `Fraction`, accepts
integer or rational-string data, and rejects floating-point and negative inputs.

## 5. Hall certificates of a negative decision

For a template without a saturating matching, Hall's theorem supplies a nonempty
set \(Q\) of active bundles whose neighbor set has size less than \(|Q|\).
The certificate may give any set \(U\) of agents satisfying

\[
\Gamma(Q)\subseteq U,\qquad |U|<|Q|.
\tag{4}
\]

To certify the inclusion, for each \(b\in Q\) and \(i\notin U\) give a prefix
\(t\) and another bundle \(d\) such that

\[
R_i(P_b^t)>c_i(P_d^t).
\tag{5}
\]

Exact recomputation of (5) verifies that \((i,b)\) is absent. Thus no matching can
saturate \(Q\), because its possible recipients are contained in the smaller set
\(U\). One such record for every enumerated template proves a negative decision,
using Theorem 3 to cover allocations with finally empty agents as well.

The supplied certificate verifier does not run the matching algorithm or reuse
the edge-computation routine. It checks the complete canonical template sequence,
the strict cardinality deficit, and each prefix inequality directly. It shares
the documented template enumerator with the decision routine; it is not claimed
to be a separately implemented or Lean-kernel verifier of this new algorithm.

The original nine-chore counterexample in Teh's Table 3 [1] was processed by this
algorithm. All 3,025 unlabelled nonempty templates failed and received Hall
certificates; every stored strict prefix witness passed exact recomputation.
This is a new verification representation of an attributed known counterexample,
not a new nonexistence construction or a substitute for the original universal
eight-chore certificate.

## 6. Validation and boundaries

The recorded tests compare the algorithm with an independent recursive search
using the original existential deletion condition, rather than the residual-max
edge formula. They cover all 256 binary cost matrices of size \(2\times4\), 72
seeded rational matrices, 384 feasible paths subjected to nonempty normalization,
and all relevant singleton-recipient permutations in a four-agent fixture.
Canonical templates were compared with all surjective recipient maps in six
small \((n,m)\) cases. The zero-cost counterexample above, nonuniform zero costs,
prefix-empty singletons, and permanently empty bundles were checked explicitly.
Four damaged Hall certificates were correctly rejected.

For example, with three agents, four chores, and all costs one, the template
\(\{0,1\},\{2\},\{3\}\) is EF1 at the end but cannot be TEF1 under any labelling:
at prefix two its active recipient has residual one and compares against an empty
bundle. The algorithm rejects this template. Omitting those zero comparisons
would make its edge test unsound.

These finite checks support the implementation. Theorems 1–5 establish the
arbitrary-instance statements. These statements have not been completely
formalized in Lean.

## 7. Relation to the main result and prior work

Part IV settles the three-agent 8/9 boundary. This part
handles arbitrary agent counts and identifies a small set of multi-chore bundles
whose assignment is the only nontrivial labelling problem when the excess is
small. It neither strengthens the threshold nine nor asserts universal TEF1
existence for unbounded excess.

The informed temporal model and two-agent/restricted-class results originate in
the work of Elkind et al. [2]. Teh [1] gives fixed-agent hardness and nonexistence
results, while Chen [4] independently gives general finite-factor impossibility.
The current algorithm varies the number of agents and fixes the excess instead.

Bundle-agent acceptability graphs and matching are established fair-division
tools. Zhang [3, Section 4.1] recalls a static EFX graph and its matching criterion,
attributing it to Kobayashi, Mahara, and Sakamoto. We do not claim invention of
that method. Our edge predicate includes every arrival prefix; the nonempty
normal form and (3) supply this addendum's excess-based enumeration.

Choi, Li, and Teh [5] give temporal algorithms with fixed agent/type counts and
bounded integer costs. Their Theorem 3.2 and Appendix B.2 use a type-count state
space with at most `(m+1)^(d(n-1))` states. The corresponding comparison is given
in Part II. Fixing excess `m-n` permits an unbounded agent count and is a
different parameter regime. All mathematical arguments here are included in
full and do not depend on uninspected auxiliary lemmas of that source.

The elementary results of this part give the structural and XP foundations.
The FPT algorithm is established separately in Part VI. A sharp arbitrary-agent
threshold for the least infeasible excess remains open.

## References

[1] Nicholas Teh. *Closing Gaps in Temporal Fair Division for Chores*.
arXiv:2611.25892v1, 19 November 2026. Sections 2, 3, 7; Table 3.
<https://arxiv.org/html/2611.25892v1>.

[2] Edith Elkind, Alexander Lam, Mohamad Latifian, Tzeh Yuan Neoh, and Nicholas
Teh. *Temporal Fair Division of Indivisible Items*. arXiv:2410.14593v1;
AAMAS 2025. Sections 2–3. <https://arxiv.org/html/2410.14593v1>.

[3] Xinkai Zhang. *EFX Allocations for Three Agents and Seven or Eight Chores*.
arXiv:2609.10585v2, 6 October 2026. Sections 1.2, 4.1, 5.
<https://arxiv.org/html/2609.10585v2>.

[4] Tianqi Chen. *Temporal Fair Division: Simultaneous Guarantees for Goods and
Chores*. arXiv:2611.23782v1, 18 November 2026. Sections 2 and 5.
<https://arxiv.org/html/2611.23782v1>.

[5] Kui-Wang Choi, Minming Li, and Nicholas Teh. *Temporal Fair Division of
Indivisible Mixed Manna: Tractable Settings*. arXiv:2608.20033, 20 August 2026.
<https://arxiv.org/abs/2608.20033>.


---

# Part VI. Single-excess tractability through cheapest-seed sunflowers

This note concerns the original offline temporal EF1 problem, with a fixed
known arrival order, unrestricted nonnegative additive costs, and no
reassignment during execution. It does not prescribe the allocation of the
first `n` chores. The construction chooses that allocation before execution.

The main conclusion is fixed-parameter tractability in the single
parameter `k=max(0,m-n)`, with a `2^{O(k^4)}` parameter factor. A sufficient
population threshold for universal feasibility is `2^{O(k^3)}`. The
constants are intentionally coarse; this is not a claim of practical
efficiency or a sharp extremal threshold.

## 1. Model and elementary update fact

Let `n>=2` agents have nonnegative additive costs `c_i`, and let the ordered
chores be `g_1,...,g_m`. For a bundle `B`, put

\[
 R_i(B)=c_i(B)-\max(\{c_i(g):g\in B\}\cup\{0\}).
\]

An allocation path is temporally EF1 when, at every prefix,
`R_i(A_i)<=c_i(A_j)` for every `i!=j`.

We use two elementary facts repeatedly.

1. If a new chore `x` is given to agent `i`, then
   \[
   R_i(A_i\cup\{x\})\le c_i(A_i), \tag{1}
   \]
   because deleting `x` is an admissible single-chore deletion.
2. Only the recipient's own EF1 inequalities need a new check: every other
   own residual stays fixed, and the right side of each comparison either
   stays fixed or increases, by nonnegativity.

We call the first `n` chores **seeds** and the last `k=m-n` chores **tails**.
The case `m<=n` is immediate by giving distinct chores to distinct agents.
Below assume `k>=1` and `n>=k+2` when invoking the large-population theorem.

## 2. Common signatures on a sunflower

Put `s=k+1`. For each agent `i`, let `S_i` be a set of its `s` cheapest seeds.
Resolve equal costs with one fixed global ordering of seed identities, so
`S_i` is unambiguously defined. Consequently,

\[
 c_i(u)\le c_i(v)\quad(u\in S_i,\ v\notin S_i). \tag{2}
\]

Suppose an indexed subfamily of these sets is a sunflower with core `C`:

\[
 S_i\cap S_j=C\qquad(i\ne j).
\]

Distinct indices mean distinct agents; the sets themselves may coincide.
Write `c=|C|`, so `0<=c<=k+1`, and set

\[
 \mu_i=\min_{u\text{ a seed},\,u\notin C}c_i(u).
\]

The set in this minimum is nonempty under `n>=k+2`. If `c<=k`, the petal
`S_i\setminus C` is nonempty, and a minimum-cost seed `p_i` in that petal
satisfies

\[
 c_i(p_i)=\mu_i. \tag{3}
\]

Indeed, every noncore seed in `S_i` has cost at least that of `p_i`, and
every seed outside `S_i` also does, by (2). For distinct sunflower agents,
their petal seeds `p_i` are distinct and are all outside `C`.

Let the tail identities be `T={x_1,...,x_k}`. Fix one ordering of `C` and
one ordering of all subsets of `T`. For each agent `i` in this sunflower,
form the labeled real values

\[
 \mathcal V_i(C)=
 \bigl(c_i(u)+c_i(W):u\in C,\ W\subseteq T\bigr)
 \quad\text{together with }\mu_i. \tag{4}
\]

The **signature** records, for every two labels in (4), whether the first
value is smaller, equal, or larger. Two agents with the same signature
therefore agree on every comparison between possible core-bundle loads,
and between any such load and their own threshold `mu_i`. These are
comparisons of whole subset sums, not only rankings of individual chores.

An immediate, very coarse bound on the number of signatures is

\[
 L=(k+1)2^k+1,\qquad Q_0=3^{\binom L2}. \tag{5}
\]

The actual number of labels is `c 2^k+1<=L`. This initial bound counts
inconsistent sign vectors as well. We will improve it to `2^{O(k^2)}`
before applying the sunflower lemma.

## 3. Constructive sunflower lemma for allocation

The allocation invariant has two parts. A common minimum core bundle may
receive the next tail while its old load is below the recipient's noncore-seed
threshold. Once every core load exceeds that threshold, an unused reserve
owner can receive one tail and delete its more costly chore. The common
signature makes each comparison valid in the actual recipient's cost row;
it does not require different agents to have equal numerical costs.

### Lemma 1

If there are at least `2k+1` agents whose cheapest-`k+1` seed sets form a
sunflower and whose signatures (4) agree, the full instance admits a
temporally EF1 recipient map.

### Proof when `0<=c<=k`

Select `c` of these agents as **core owners**, and assign the `c` seeds of
`C` bijectively to them. Select another `k` of these agents as **reserve
owners**. There are enough distinct agents because `c+k<=2k`.
Assign to each reserve owner `i` its seed `p_i` from (3). These assignments
use distinct seeds and distinct agents, since petals are disjoint and do
not meet the core. Extend them arbitrarily to a bijection from all `n`
seeds to all `n` agents. This entire seed map is selected before the
allocation process starts.

Only core owners and reserve owners receive tails. A core bundle always
consists of its fixed core seed and a subset of the tails. A reserve owner
receives at most one tail, after which it is not used again.

Assume the path has been temporally EF1 up to the arrival of the next
tail `x`. If the core is nonempty, choose a core bundle `B` of minimum
current load according to any one of the common-signature agents. It is
also a minimum core bundle according to every such agent: all its load
comparisons are among the labels in (4). Break ties by the fixed ordering
of core-seed identities.

If

\[
 c_i(B)\le\mu_i \tag{6}
\]

holds for one common-signature agent, it holds for all of them. Give `x`
to the fixed owner `b` of `B`. By (1), its new own residual is at most
`c_b(B)`. This is at most every other core-bundle load, by the selection
of `B`. It is also at most `mu_b`, by (6). Every noncore bundle contains
its initially assigned noncore seed, whose cost in row `b` is at least
`mu_b`; any additional tails have nonnegative cost. The recipient therefore
satisfies every EF1 comparison, and all other comparisons remain valid.

If the core is nonempty and (6) fails, every core bundle `D` satisfies

\[
 c_i(D)\ge c_i(B)>\mu_i
\]

for every common-signature agent `i`. Give `x` to a reserve owner `r` that
has not yet received a tail. Its bundle becomes `{p_r,x}`, so

\[
 R_r(\{p_r,x\})=\min\{c_r(p_r),c_r(x)\}\le\mu_r.
\]

Every core bundle has cost greater than `mu_r` in row `r`, and every
other noncore bundle contains a noncore seed with cost at least `mu_r`.
Again the recipient satisfies every comparison, while all other
comparisons remain valid. If `C` is empty, use this reserve-owner rule
directly, with no core comparisons to check.

At most `k` tails arrive, and there are `k` reserve owners, so whenever the
reserve rule is used, an unused reserve owner exists. Through the first
`n` prefixes every bundle is a singleton or empty, hence every own
residual is zero. Induction proves temporal EF1 at all prefixes.

### Proof when `c=k+1`

In this case every sunflower set equals `C`. Select `k+1` of the
common-signature agents as core owners and assign them the core seeds
bijectively. Extend the map arbitrarily to all other seeds and agents.
Give every tail to the owner of a current minimum core bundle, using the
common signature as above.

Before any of the `k` tail arrivals, at most `k-1` core bundles have
received a tail. In particular, some core bundle is still an unchanged
singleton `{u}`. For every selected agent `i`, equation (2), with
`S_i=C`, implies

\[
 c_i(u)\le\mu_i.
\]

The common minimum core bundle therefore also has cost at most `mu_i`.
The argument for (6) proves that giving the new tail to its owner
preserves EF1. This proves the lemma in all cases, including zero costs,
ties, and an empty sunflower core. No already executed chore is moved.

## 4. Counting realizable signatures

The signature vectors in (4) are not arbitrary ternary vectors. Introduce
one real variable for each of the `c` core costs, one for each of the `k`
tail costs, and one for `mu_i`. Each label in (4) is a linear form in these
`d=c+k+1<=2k+2` variables. Each comparison between two labels is the sign
of the difference of two such forms. Hence the signatures are sign
patterns of at most

\[
 H=\binom L2
\]

linear forms in a space of dimension at most `D=2k+2`.

### Lemma 2: elementary sign-pattern count

Let `T(H,d)` be the largest number of nonempty sign cells of `H` affine
hyperplanes in real `d`-space, counting cells of all dimensions and
retaining zero signs. Then

\[
 T(H,d)\le\sum_{j=0}^{d}2^j\binom Hj\le(2H+1)^d. \tag{7}
\]

Here `binom(H,j)=0` for `j>H`. Repeated hyperplanes and identically zero
forms cannot increase the number of sign cells.

### Proof

The empty arrangement has one sign cell, and zero-dimensional space has
at most one. Add a new proper hyperplane `J` to an arrangement of `H-1`
hyperplanes. Each existing nonempty sign cell is relatively open and
convex in its affine hull. It either stays in one part, lies wholly in
`J`, or meets `J` in its relative interior without being contained in it.
Only the last case increases the number of sign cells: it replaces one
cell by its two open sides and its intersection with `J`, increasing the
count by two. The intersections of those split cells with `J` have
distinct sign vectors in the arrangement induced on `J`. There are at
most `T(H-1,d-1)` such intersections. Thus

\[
 T(H,d)\le T(H-1,d)+2T(H-1,d-1).
\]

Induction and Pascal's identity give the sum in (7). The last inequality
follows termwise from
`binom(H,j)<=H^j<=binom(d,j)H^j` for `0<=j<=d`, and the binomial theorem.
This also covers lower-dimensional faces and equality signs; counting
only full-dimensional regions would not suffice here.

This is a standard hyperplane-arrangement counting argument, included
for completeness rather than claimed as a new geometric theorem. The
classical general face-count literature includes T. Zaslavsky, *Facing
Up to Arrangements: Face-Count Formulas for Partitions of Space by
Hyperplanes*, Memoirs of the AMS 154 (1975),
DOI [10.1090/memo/0154](https://doi.org/10.1090/memo/0154).

Applying Lemma 2 to the signature comparisons gives the sufficient bound

\[
 Q=(2H+1)^{2k+2}=2^{O(k^2)}. \tag{8}
\]

There is no need to realize every sign vector or solve an arrangement:
the bound is used only in a pigeonhole argument. Actual signatures are
obtained by directly comparing the rational subset sums.

## 5. A population threshold depending only on excess

We use the classical Erdős–Rado sunflower lemma: a family of distinct
`s`-element sets with more than `s! (R-1)^s` members contains `R` members
whose pairwise intersections coincide. For indexed families permitting
repeated sets, the following deliberately loose bound suffices:

\[
 N>s!(R-1)^{s+1}\quad\Longrightarrow\quad
 \text{an indexed sunflower of size }R. \tag{9}
\]

To see (9), if some set occurs at least `R` times, those occurrences are
a sunflower. Otherwise each set occurs at most `R-1` times, so the number
of distinct sets exceeds `s!(R-1)^s`, and the usual lemma applies.

For completeness, the distinct-set bound follows by induction on `s`.
At `s=1`, distinct singleton sets are pairwise disjoint. A maximal
disjoint subfamily either has at least `R` members or its union `U` has at
most `s(R-1)` elements and meets every set. In the latter case some
`u` belongs to more than `(s-1)!(R-1)^(s-1)` sets; deleting `u` from these
distinct sets and applying induction yields a sunflower, to whose core
one restores `u`.

This proof is constructive. First group identical sets and either take
`R` occurrences of one set or retain one representative of each distinct
set. At each recursive step, greedily build a disjoint family, stopping
if its size reaches `R`. Otherwise compute frequencies of the elements
in its union, retain a sufficiently frequent element, and recurse after
deleting it. The recursion has depth at most `s`. Naive scans take
`O(N s^2 R)` set-membership operations over the whole recursion; any
polynomial overhead in `N` with a parameter-dependent factor would also
suffice. The returned representatives retain their original agent
indices.

This combinatorial ingredient is standard and is not claimed as new.
Primary source: P. Erdős and R. Rado, *Intersection Theorems for Systems of
Sets*, Journal of the London Mathematical Society 35 (1960), 85–90,
DOI [10.1112/jlms/s1-35.1.85](https://doi.org/10.1112/jlms/s1-35.1.85);
[author archive PDF](https://www.renyi.hu/~p_erdos/1960-04.pdf).

Define the following explicit computable function for `k>=1`:

\[
\begin{aligned}
 s(k)&=k+1,\\
 L(k)&=(k+1)2^k+1,\\
 H(k)&=\binom{L(k)}2,\\
 Q(k)&=\bigl(2H(k)+1\bigr)^{2k+2},\\
 R(k)&=(2k+1)Q(k),\\
 F(k)&=(k+1)!\bigl(R(k)-1\bigr)^{k+2}.
\end{aligned} \tag{10}
\]

Since `log L=O(k)`, `log Q=O(k^2)` and therefore

\[
 \log F(k)=O(k^3). \tag{11}
\]

### Theorem 3: universal large-population feasibility

For every `k>=1`, every ordered instance of `n+k` chores and `n>F(k)`
agents, with arbitrary nonnegative additive costs, admits temporal EF1.

### Proof

Apply (9) to the indexed family of the `n` cheapest-seed sets `S_i`, each
of size `k+1`. The hypothesis `n>F(k)` gives a sunflower with `R(k)`
agents. For its fixed core `C`, there are at most `Q(k)` signatures (4),
so at least `2k+1` of these agents have a common signature. Their sets
remain a sunflower with the same core. Lemma 1 applies. The threshold is
larger than `k+1`, so all minima and cheapest-seed sets used in the proof
are well-defined. This proves the theorem.

## 6. Fixed-parameter tractability in `k` alone

### Corollary 4

On explicitly encoded nonnegative rational cost matrices, deciding
temporal EF1 existence, and constructing a recipient map whenever one
exists, are fixed-parameter tractable in the single parameter
`k=max(0,m-n)`, in time

\[
 2^{O(k^4)}\operatorname{poly}(n,m,B), \tag{12}
\]

where `B` is the total rational input bit length. The same time form
suffices for the exact minimum multiplicative temporal-EF1 factor,
with factor convention `alpha>=1`. The optimum is finite on every
individual input in this nonnegative finite-instance model, as recalled
below; this is distinct from unbounded worst-case factors over a family.

### Proof

When `m<=n`, allocate every chore to a distinct agent. Otherwise `k>=1`.
If `n>F(k)`, Theorem 3 guarantees exact temporal EF1, so the optimum factor
is `1`. Compute each agent's `k+1` cheapest seeds and apply the
constructive extraction following (9). Group the returned sunflower
agents by signature, take `2k+1` agents from one group, and execute Lemma
1. The extraction has parameter factor bounded by `2^{O(k^2)}`; signature
formation also has at most that order of parameter overhead. Complete the
initial bijection and output the full recipient map.

Suppose instead that `n<=F(k)`. Then `m<=F(k)+k=2^{O(k^3)}`. We use the
active-bundle enumeration from the original excess-parameter addendum,
whose proof is recalled here to make the dependence explicit.

Every finite-factor feasible path can be replaced by one whose final
bundles are all nonempty. Indeed, if a final bundle is empty, comparison
with it forces every agent's own residual to be zero at every prefix.
Transfer one chore from a nonsingleton final bundle to an empty agent in
the planned map. The donor's own residual cannot increase, the new
recipient has only a singleton, and all other own residuals are still
zero. Thus all-prefix feasibility is retained. Repeat until every final
bundle is nonempty; this is possible because `m>=n`. This replacement is
performed in the offline plan, not during execution.

If `r` final bundles have size at least two, their union contains

\[
 h=k+r\le2k,\qquad 1\le r\le k.
\]

Enumerate their `h` chores and their partition into `r` blocks of size at
least two. Treat every remaining chore as a singleton block. The total
number of candidates is at most

\[
 \sum_{r=1}^{k}\binom m{k+r}r^{k+r}
 \le k m^{2k}k^{2k}. \tag{13}
\]

For a fixed unlabelled partition into `n` blocks, whether agent `i` can
receive a specified active block is checked against all other blocks at
all prefixes. This does not depend on the identities assigned to those
other blocks. A matching saturating the `r` active blocks therefore
decides whether they can be assigned to distinct suitable agents; assign
the singleton blocks arbitrarily to the remaining agents.

For exact factor optimization, give edge `(i,B)` the maximum, over all
prefixes and other blocks `D`, of

\[
 \max\left\{1,\frac{R_i(B\cap[t])}{c_i(D\cap[t])}\right\},
\]

where zero divided by zero is zero and a positive numerator divided by
zero is infinite. A minimum bottleneck matching saturating the active
blocks yields the minimum factor for this partition. Every edge weight
is a rational number or infinity and is computed in polynomial bit
complexity; sorting finite weights and testing matching thresholds is
polynomial. Minimize over the enumerated partitions. The nonempty-bundle
normalization proves completeness for the optimum. Infinite edge weights
exclude unsuitable assignments; they do not create an infinite optimum
for an individual input in the present model.

For completeness, the individual-instance finiteness fact is already
proved in Teh [T, Lemma 2.3]. Assign every chore having a zero cost for
some agent to such an agent. Assign the remaining chores, each strictly
positive for every agent, cyclically through all agents in their arrival
order. Every assigned zero-cost chore contributes zero to its owner.
Whenever an own residual is positive, its owner has received at least
two of the fully positive chores, so every other agent has already
received at least one fully positive chore. Every denominator in that
positive-residual comparison is then positive. The finite collection of
ratios is therefore bounded. This does not provide a uniform bound over
a cost family and does not imply exact EF1.

Finally, substituting `m<=2^{O(k^3)}` into (13) gives
`k m^{2k}k^{2k}=2^{O(k^4)}`. Each candidate requires polynomial time in
the original input size and rational bit length. This proves (12).
The algorithm uses the complete known input and produces one fixed map
before execution. It is not an online algorithm.

## 7. Consequences and exact scope

- Every infeasible instance with `k>=1` has `n<=F(k)` and
  `m<=F(k)+k`. This is a bound on the number of agents and chores in a
  no-instance. It is not by itself a kernel whose **bit length** depends
  only on `k`, since arbitrary rational weights may have large encodings.
- By (11), an infeasible sequence with `n` tending to infinity must have
  `k=Omega((log n)^{1/3})`. This is a necessary condition, not a sharp
  asymptotic formula for the smallest infeasible excess.
- The algorithmic classification is unconditional and does not depend on
  a parameterized-hardness conjecture.
- The statement permits arbitrarily many distinct full cost columns,
  arbitrary arrival order, arbitrary ties, and zero costs.
- No initial seed assignment is assumed fixed. Choosing it before
  execution is essential to the construction.
- The coarse upper threshold is consistent with known counterexamples
  whose excess grows logarithmically in the number of agents. It does not
  determine the optimal dependence of the smallest bad excess on `n`.
- The theorem does **not** assert single-parameter tractability for
  minimum social cost among all fair paths. In the large-population
  branch it constructs a fair path, with no claim of social-cost
  optimality. The fixed-parameter cost optimization available with an
  additional item-type parameter remains a separate result.

## 8. Connection to the ordinal information price

Combine Theorem 3 with the ordinal results proved in the companion part.
For `n>F(k)` and `m=n+k`, the strict base-two realization of every ranking
profile has an exact temporally EF1 map by Theorem 3. The base-two
equivalence therefore supplies a rank-admissible map for every profile,
whose robust factor is at most `max{1,k}`. The common-ranking
seed/anchors/tails construction in the ordinal part gives the matching
lower bound, including randomized rules measured by the worst expected
path factor. Consequently the global deterministic and randomized
ordinal minimax values in this large-population range are both exactly
`max{1,k}`. This is a direct connection of the new population theorem to
the previously established information-price classification; it does not
change its quantifier order or replace expected factor by a ratio of
expected costs.

