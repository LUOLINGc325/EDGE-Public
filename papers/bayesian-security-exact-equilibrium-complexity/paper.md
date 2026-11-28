# Exact Rational Equilibria in Capacitated Catcher–Evader Games

26 November 2026

## Abstract

We give a polynomial-bit algorithm for exact rational equilibrium search in a general capacitated catcher–evader game. Both sides have arbitrary rational resource totals and coordinate capacities. Each evader–site capacity is shared by all allocations to that pair. Payoff intercepts are arbitrary, and the effects of catcher coverage and evader load may be zero. The algorithm first treats positive effects. It uses a finite but implicit price grid, buyer choices constrained by a total resource and target-group capacities, and a separate outside contract for every pair. Every explicit restriction is an ordered-polymatroid stable-allocation instance. A private-demand construction defines a unique coverage vector at a given common quota parameter. We prove its monotonicity by restarting continuous deferred acceptance after quota expansion. Each polynomial-size restriction admits an exact resource-contact oracle by rational pattern separation. A fixed positive-contract witness from the full implicit market, together with interval weight updates, bounds the number of restrictions considered. Validation finds original-game flows in a cutoff-band linear program rather than relying on the ordinary flows returned by the restricted market. A finite rational gap then recovers an exact equilibrium. The weak case follows from a polynomial-bit perturbation and closed-pattern repair. No genericity, favorable static output, or iteration bound for an explicit full-grid sweep is assumed.

## Introduction

Catcher–evader games [CE] represent opposing resource allocations with affine interactions, type-dependent evader payoffs, and independent resource and coordinate-capacity constraints. The original continuation algorithm has an exponential worst-case iteration bound. Recent manuscripts of Kintali [K, K-short] give an exact polynomial algorithm for Bayesian simple security games, where every type can place all of its mass at any one site. A genuine pair capacity can prevent that concentration, and it couples all auxiliary quotes for the same evader and target.

This paper extends the implicit-contract approach to the general capacitated model. The shared bounds are kept as group constraints of an ordered polymatroid, with exact finite-market computation supplied by Iwata and Yokoi [IY]. Separate outside contracts preserve the target of every redirected unit. The continuous choice results of Alkan and Gale [AG] yield private-demand uniqueness; a deferred-acceptance restart proves the quota comparison needed for an exact resource-contact oracle. A separate cutoff-band LP tests original-game feasibility at the returned coverage.

The full-market coverage witness, private-demand encoding, blocking-interval quantiles and multiplicative weight argument originate in [K-short]; they are explicitly attributed below. The additional work is to make these steps valid under shared pair capacities, replace uncapped structural claims, and close the exact binary-input algorithm. The theorem permits arbitrary numbers of sites and evaders, arbitrary intercepts, zero effects and all ties. It computes one exact equilibrium and does not assert interchangeability or convexity of the general equilibrium set.

## 1. Model and theorems

There are `m >= 1` evaders, `n >= 1` sites, and one catcher. For a nonnegative capacity vector `c` and a feasible resource `R`, write

\[
B(R,c)=\{z:0\le z_t\le c_t,\ \sum_tz_t=R\}.
\]

The catcher chooses `x in B(R_0,C)`. Evader `i` chooses `f_i in B(R_i,K_i)`. All capacities and resources are explicitly encoded nonnegative rationals, and feasibility is promised or checked. Put `Y_t=sum_i f_it`. Up to terms independent of the player's own action, the payoffs are

\[
U_0(x,f)=\sum_t x_t(\kappa_t+d_tY_t),
\qquad
U_i(x,f_i)=\sum_t f_{it}(b_{it}-a_{it}x_t),
\tag{1}
\]

where `a_it,d_t >= 0`, while `b_it,kappa_t` are arbitrary rationals. The input length `L` is the ordinary binary length of the explicit data. We also use the evader's marginal cost

\[
F_{it}(x_t)=-b_{it}+a_{it}x_t.
\tag{2}
\]

The capacity `K_it` is a cap on the total resource of evader `i` at site `t`. It must not be replaced by separate copies on different auxiliary price quotes.

**Theorem 1 (strict effects).** When all `a_it,d_t>0`, exact rational Nash allocation search for (1) is in FP. The running time is polynomial in `L`, with no fixed-number-of-types or fixed-number-of-sites assumption. Arbitrary rational `R_0,R_i,C_t,K_it` and arbitrary intercepts are allowed.

**Theorem 2 (weak effects).** The same conclusion holds when `a_it,d_t>=0`. Every output satisfies the original weak best-response conditions, including all payoff ties and zero-capacity coordinates.

Only one exact equilibrium is sought. We do not assert a polyhedral description, interchangeability, or an optimization algorithm for the entire equilibrium set of this unrestricted model.

The cases `R_0=0` and `R_0=sum C_t` are immediate: fix the catcher's only feasible allocation and compute each evader's capped fractional-knapsack best response. Consequently the main algorithm assumes

\[
0< R_0<\sum_tC_t.
\tag{3}
\]

Zero capacities remain legal. An evader with resource zero has a zero allocation; a row whose resource equals its total capacity is fixed. These cases can be retained in the construction or removed and restored. A site with `C_t=0` has no catcher marginal condition.

## 2. Exact best responses and a uniform rational repair gap

### 2.1 Exchange characterization

A linear objective on a capped simplex is optimal exactly when no feasible one-coordinate exchange improves it. Thus a feasible allocation is an equilibrium if and only if

\[
f_{it}>0,\ f_{is}< K_{is}
\quad\Longrightarrow\quad
F_{it}(x_t)\le F_{is}(x_s)
\tag{4}
\]

for every evader and ordered pair of sites, and

\[
x_t>0,\ x_s< C_s
\quad\Longrightarrow\quad
\kappa_t+d_tY_t\ge\kappa_s+d_sY_s.
\tag{5}
\]

Necessity follows by transferring a sufficiently small amount. For sufficiency, decompose the difference between a proposed alternative and the current vector into transfers from decreased coordinates to increased coordinates. Every such source is positive and every receiver has spare capacity, so summing the exchange inequalities proves that the alternative is no better. A zero-capacity coordinate can be neither a positive source nor a receiver with spare capacity.

For the catcher, an equivalent description uses a threshold `theta`: at positive coverage the marginal is at least `theta`, and below the upper bound it is at most `theta`. When `C_t=0`, neither condition is required. Approximate threshold inequalities with error `zeta` imply catcher exchange inequalities with error at most `2 zeta`.

### 2.2 Closed patterns

Record two Boolean boundary facts for each strategy coordinate: whether it equals zero and whether it equals its capacity. Both facts hold when the capacity is zero. A coordinate at neither bound is interior. The closed pattern system has the original boxes and resource equalities, fixes all recorded zero/full coordinates, and imposes exactly the comparisons (4)–(5) whose donor is positive and whose receiver has spare capacity in the recorded profile. A zero-capacity coordinate enables neither predicate. Interior coordinates remain in their closed boxes.

Every feasible point of this closed system is an equilibrium. An interior-labelled coordinate that reaches a boundary only disables some exchanges. Coordinates fixed zero or full cannot enable a new exchange absent from the pattern.

Relax every enabled exchange inequality by one common variable `tau`, impose `0<=tau<=1`, and minimize `tau`. This pattern LP is bounded. Put

\[
v_g=n+mn+1.
\]

Choose a computable integer `B_g>=1` bounding the numerator and denominator bit lengths of every coefficient and constant that can occur in any such LP. The rows use only the original capacities, resources, intercept differences, effect coefficients and constants, so this bound is obtained without enumerating patterns. Define

\[
H_g=2^{(v_g+3)(B_g+2)},\qquad
D_g=v_g!H_g^{v_g}.
\tag{6}
\]

Clearing at most `v_g+1` denominators in a row gives integer coefficients bounded in magnitude by `H_g`. A full-rank selection of tight rows at a vertex has determinant at most `D_g`. Consequently, if the optimum `tau` is positive, it is at least `1/D_g`. This argument also applies to a lower-dimensional feasible polytope, using a full-rank tight-row selection at a vertex in the ambient coordinates.

**Lemma 1 (finite repair).** Suppose a rational feasible profile has every enabled exchange violation strictly less than `1/D_g`. Form its exact zero/interior/full pattern. The corresponding relaxed pattern LP has optimum zero. Solving it returns an exact equilibrium, from every optimum at value zero.

**Proof.** The given profile supplies a feasible point with `tau<1/D_g`. A positive optimum would contradict the vertex denominator bound. At value zero the original exchange system holds, and the closed-pattern observation gives equilibrium. All coefficients and the numbers in (6) have polynomial bit length, so exact rational LP implements the repair in polynomial time. ∎

For the strict construction fix

\[
\eta=\frac1{16D_g},\qquad
A_{\max}=\max_{it}a_{it},\qquad C_{\max}=\max_tC_t,
\]

\[
G=\max\left(2,\left\lceil\frac{8A_{\max}C_{\max}}{\eta}\right\rceil\right),
\qquad
\varepsilon=\max_{it}\frac{a_{it}C_t}{G}\le\frac\eta8,
\tag{7}
\]

\[
\sigma=\frac{\eta}{4(1+\max_t d_tC_t)}.
\tag{8}
\]

Although `G` may be numerically exponential, `log G` is polynomial in `L`. All quantities in (6)–(8) are exact rationals or integers of polynomial encoding length.

## 3. The auxiliary contract market

We now assume `a_it,d_t>0`. Put `R_tot=sum_i R_i` and `d_max=max_t d_t`.

### 3.1 Ordinary real and outside contracts

For each site with `C_t>0`, the physical prices are

\[
p_{tk}=kC_t/G,\qquad k=0,1,\ldots,G.
\tag{9}
\]

A real contract `(i,t,k)` has buyer `i`, receiving site `t`, physical price `p_tk`, and buyer cost `F_it(p_tk)`. The endpoint quotes `k=0,G` are permanent. Interior quotes are optional. If `C_t=0`, retain just one real quote at price zero and no optional quotes for that pair.

For **every pair** `(i,t)` add a permanent outside contract `o_it`, with buyer cost `F_it(C_t)`, received by a private virtual site for that pair. Give each virtual site quota

\[
V=1+\sum_{i,t}K_{it}.
\tag{10}
\]

It is never full, because its only possible flow is at most `K_it< V`.

For buyer `i`, all real quotes for `(i,t)` and its outside contract `o_it` belong to one group `G_it`, whose total capacity is `K_it`. Across all groups the buyer has total capacity `R_i`. The buyer chooses greedily in its strict preference order subject to those total and group capacities.

Buyer order is by increasing quoted cost. At equal cost, every real contract precedes every outside contract; then use increasing target index and, for real contracts at the same target, increasing physical-price index. Identical endpoint copies are identified. In particular a real cap quote at `C_t` precedes `o_it`. All distinct records have a strict order. A real site orders its real contracts by decreasing physical price, breaking equal-price ties by increasing evader index. No cost-above-the-cheapest-cap deletion is performed: such a deletion would be invalid with shared pair capacities.

### 3.2 Private demand and the scalar parameter

At each positive-length site, put one private buyer in every elementary interval `(p_tk,p_t,k+1)`. Its supply is

\[
\sigma C_t/G.
\]

It has a single real contract to that site, preferred to remaining unmatched. The site ranks that private contract strictly between the two endpoint prices. The total private supply at site `t` is `sigma C_t`. For `C_t=0` there are no private buyers.

At scalar `lambda`, the quota of real site `t` is

\[
Q_t(\lambda)=\max\left(0,\frac{\lambda-\kappa_t}{d_t}\right).
\tag{11}
\]

Virtual-site quotas and all buyer choices remain fixed as `lambda` changes. A feasible allocation respects every site's quota, every ordinary buyer's total and group caps, and every private buyer's supply. Initially total caps are inequalities; Lemma 3 below shows that stable allocations fill every ordinary row.

A contract blocks when each endpoint can increase its quantity, either using spare capacity or replacing some strictly worse held quantity within the endpoint's feasible choice system. At an ordinary buyer whose total is full, a real quote can replace any worse positive row contract if its receiver group has spare capacity; when the receiver group is full, it can replace a worse positive contract from that same group. The same rule applies to an outside contract. At a site the usual quota rule applies. A stable allocation has no blocking contract.

Individual contract upper bounds can be chosen redundantly larger than every possible flow, solely to supply a compact ambient offer box for choice-function arguments. One common rational bound larger than the sum of all ordinary resources, virtual quotas, total private supply, and real quotas at the upper search endpoint suffices. These artificial bounds never bind a feasible record and do not change blocking.

A restriction keeps all permanent real endpoints, all pair outside contracts, and all private buyers, and chooses a subset of optional real quotes. The shared capacities `K_it` are unchanged under restriction, zero extension, or union of quote sets.

### 3.3 Exact explicit-market oracle

**Lemma 2 (ordered-polymatroid representation).** Every finite restriction at rational `lambda` is a real-variable ordered-polymatroid stable-allocation instance and can be solved exactly in polynomial bit time in its explicit size and encoding length.

**Proof.** On buyer `i`'s contract set `E_i`, the feasible set is

\[
z\ge0,\quad z(E_i)\le R_i,\quad z(G_{it})\le K_{it}.
\]

It is the polymatroid with rank

\[
h_i(A)=\min\left(R_i,\sum_{t:A\cap G_{it}\ne\varnothing}K_{it}\right).
\tag{12}
\]

Each private buyer has a one-coordinate capacity polymatroid. The receiving side is the direct sum of ranked site quota polymatroids, including the virtual sites. Concatenate the local strict orders to obtain the two global orders required by [IY, Definition 1.1]. Distinct parallel quotes are distinct ground-set elements.

For an ordinary buyer the saturation capacity is the minimum of residual row and receiver-group capacity. A same-group exchange is limited by the displaced positive quantity; a different-group exchange is additionally limited by the receiver-group residual. These local expressions, and the corresponding site expressions, implement the saturation and exchange-capacity oracles. For a direct-sum exchange between records of different buyers, decreasing the source does not release capacity in the receiver row: the increase is bounded by the source quantity, receiver row residual and receiver pair residual. All cases require only polynomially many rational operations. [IY, Theorem 6.6] then supplies an `O(|E|^3 gamma)` strongly polynomial explicit-instance algorithm. Its integral-data correctness is also stated in [IY, Theorem 5.9].

For binary rational data, scale all primitive margins to a common denominator. Its logarithm is polynomial in the explicit input length. The rank, saturation and exchange operations here are sums, differences and minima of values on that scale. The algorithm uses a polynomial number of such operations and keeps flows within the input margins. Hence operand lengths and the exact output length are polynomial. No unit copies of a rational mass are constructed. ∎

## 4. Coverage decoding and original-game residuals

### 4.1 Private prefixes

In a stable allocation, private holdings at each site form a prefix in decreasing site preference: if a higher-ranked private buyer were not fully served while a lower private contract had positive flow, the higher one would block. At most one elementary private buyer is partially served. Let `U_t` be total private flow at site `t`, and set

\[
x_t=C_t-U_t/\sigma.
\tag{13}
\]

Then `0<=x_t<=C_t`; at `C_t=0` this fixes `x_t=0`.

For a real grid price `p`, the total private supply ranked strictly above that quote is exactly `sigma(C_t-p)`. Consequently:

\[
\text{positive real flow at price }p\quad\Longrightarrow\quad p\ge x_t,
\tag{14}
\]

because every higher private contract must be full; and

\[
p>x_t\quad\Longrightarrow\quad
\text{the site accepts an increase at price }p,
\tag{15}
\]

because `U_t>sigma(C_t-p)` leaves positive private flow ranked below that quote. These are exact statements, not grid-rounding approximations.

### 4.2 Row completion and pair-preserving redirection

**Lemma 3.** Every stable allocation assigns total mass `R_i` to ordinary buyer `i`, counting its outside contracts. A positive `o_it` implies `x_t=C_t`. Therefore

\[
q_{it}=\sum_{k\text{ real}} f_{itk}+o_{it}
\tag{16}
\]

satisfies all original row resources and pair capacities.

**Proof.** If the row total is less than `R_i`, feasibility `R_i<=sum_tK_it` implies that at least one group has spare capacity. Its outside contract can increase, and its private virtual site has spare quota. It blocks. Thus every row is full.

Suppose `o_it>0` and `x_t< C_t`. The permanent real cap quote is preferred by the buyer to that outside contract. Replacing outside quantity by the cap quote stays within the same group and preserves the row resource. The site accepts by (15), since `C_t>x_t`. This is a block. When `C_t=0` the conclusion `x_t=C_t` is automatic. Redirection (16) stays in the original pair group, so its capacity is preserved exactly. ∎

### 4.3 Full-grid exchange residuals

**Lemma 4.** For any stable allocation on the complete grid, its decoded `q` obeys

\[
q_{it}>0,\ q_{is}< K_{is}
\quad\Longrightarrow\quad
F_{it}(x_t)\le F_{is}(x_s)+\varepsilon.
\tag{17}
\]

**Proof.** Select a positive source contract contributing to `q_it`. Its quoted cost is at least `F_it(x_t)` by (14), or equal to it for an outside contract by Lemma 3.

If `x_s< C_s`, choose the first grid price strictly above `x_s`. It is at most `x_s+C_s/G`, and its quote costs at most `F_is(x_s)+epsilon`. The site accepts by (15). The receiver group has spare capacity because its full real-plus-outside quantity is `q_is< K_is`. Replacing a small amount of the positive source is therefore feasible for the buyer. If (17) failed, the new quote would be strictly cheaper than the source and would block.

If `x_s=C_s`, use the permanent outside contract `o_is` instead. Its quote costs exactly `F_is(C_s)`, its virtual site accepts, and the same receiver-group exchange is feasible. This proves the boundary case, including `C_s=0`. ∎

**Lemma 5 (pressure residual).** The redirection and pressure statements below hold on every restriction. For a site of positive catcher capacity,

\[
x_t>0\Longrightarrow \kappa_t+d_t\sum_iq_{it}\ge\lambda-\eta/4,
\qquad
x_t< C_t\Longrightarrow \kappa_t+d_t\sum_iq_{it}\le\lambda.
\tag{18}
\]

**Proof.** If `lambda<=kappa_t`, the quota is zero, so `U_t=0`, `x_t=C_t`, and the lower inequality follows from nonnegative loads. Otherwise the quota is `(lambda-kappa_t)/d_t`.

If `x_t>0`, some private supply remains unmatched. A site vacancy would let it block, so the site is full. Deleting its private load leaves real load at least `Q_t(lambda)-sigma C_t`; redirection can only increase it. By (8), `d_t sigma C_t< eta/4`.

If `x_t< C_t`, Lemma 3 prohibits redirected outside mass at that site. Its real load is at most its quota. Positive private holdings imply that this quota is positive, so the upper inequality follows. At `C_t=0` no pressure condition is imposed. ∎

These lemmas do not require that a restricted market have good attacker residuals. The latter will be tested independently in Section 7.

## 5. Choice-function structure: uniqueness and monotonicity of coverage

This section spells out the application of [AG] to the present contract model. It does not presume uniqueness of ordinary flows.

### 5.1 Choice properties and parallel records

Given an offered vector, ordinary buyer `i` scans its strict contract order and takes the minimum of the offered amount, its remaining row resource, and its remaining pair capacity. The following properties hold.

* **Continuity:** each chosen coordinate is built from affine operations and minima of previous continuous expressions.
* **Consistency:** if an offer is reduced but remains coordinatewise at least the previously chosen vector, induction through the order gives the same choice.
* **Persistence/substitutability:** reducing offers cannot reduce the retained amount of a still available previously chosen coordinate, except by reducing that coordinate's own offer. To verify this, a coordinate chosen positively had not been preceded by exhaustion of the row resource. Earlier group usage was therefore determined solely by earlier offered quantities and the group cap. Under smaller offers, neither that group prefix nor the total chosen prefix can increase. Both residual capacities at the coordinate are at least as large. Previously zero coordinates satisfy the persistence inequality trivially.
* **Size monotonicity:** the total chosen amount from offers `v` is
  \[
  \min\left(R_i,\sum_t\min(K_{it},v(G_{it}))\right),
  \tag{19}
  \]
  which cannot decrease when offers increase.

For the prefix statement used above, the greedy total on any initial segment equals (19) restricted to that segment, so it is monotone in the offers. If the row has not filled before a chosen coordinate, global truncation has not constrained any preceding choice; the pair-prefix description follows. This also covers zero resources and zero group capacities. Ranked site quota choice and one-record private-buyer choice are special cases of these properties.

[AG] formulates schedules as coordinates indexed by worker–firm pairs. In the application here, a coordinate is an individual contract record `e` with two endpoints. On each side the incident sets form a partition of the ground set. The choice operators are direct sums over those sets. The proof operations in [AG, Sections 2–3]—coordinatewise maximum and minimum, local choice, satiation of one coordinate, and summing an allocation once at each endpoint—apply unchanged to these two partitions. None requires that their two parts intersect in at most one coordinate. Stability is consequently understood record by record, exactly as in [IY, Definition 1.1]. This establishes the parallel-record version used below; records are not collapsed into one pair edge.

### 5.2 Private holdings are invariant

**Lemma 6 (private uniqueness).** Fix a finite restriction and a scalar. Every stable allocation has the same quantity on each elementary private contract, and therefore the same coverage vector.

**Proof.** The preceding choice functions meet the continuity, consistency, persistence and size-monotonicity hypotheses of [AG]. Their Theorems 4–5 give the stable-lattice structure and Theorem 6 gives equality of each agent's total assigned size across stable allocations. Apply the latter separately to every elementary private buyer, which has exactly one real record. Its total assigned size is precisely the quantity of that record. Its unmatched supply is not counted as an assigned dummy contract. Summing private quantities and using (13) proves the claim. ∎

The assertion concerns private quantities. Ordinary real flows and pair outside flows need not be assumed unique, and no generic scalar is selected to obtain uniqueness.

### 5.3 Quota expansion

**Lemma 7 (quota monotonicity).** If the real site quotas increase componentwise, with all contract sets, ranks, buyer caps and virtual-site choices unchanged, every private buyer's stable holding weakly increases.

**Proof.** Use the site-proposing continuous deferred-acceptance construction in [AG, Theorem 1]. For the old quotas `Q`, let `Bhat` be its limiting remaining-offer-bound vector and let `X` be its stable allocation. Then

\[
C_{\rm site}^{Q}(Bhat)=X,
\]

and `X` is acceptable to the buyer side. All offers lie in one fixed redundant compact coordinate box.

For larger real quotas `Q'`, ranked quota choice gives

\[
C_{\rm site}^{Q'}(Bhat)\ge C_{\rm site}^{Q}(Bhat)=X
\tag{20}
\]

coordinatewise; virtual choices are unchanged. Indeed a larger quota adds lower-ranked offered quantities without reducing earlier selected ones. Start the same DA recursion at offer bounds `Bhat`, now with quotas `Q'`. Its first buyer choice is revealed-preferred to `X`, and the improvement argument in [AG, Theorem 1] makes every later buyer schedule revealed-preferred to its predecessor. The limit `X'` is thus revealed-preferred to `X` for each buyer.

We must check stability in the original menu, not merely in the smaller starting offer box. If a coordinate's limiting old bound is below its original redundant bound, some finite old DA round strictly rejected a positive amount there. By [AG, Lemma 6], that round's buyer schedule is satiated in the coordinate in the original domain. [AG, Lemma 8(i)] preserves satiation under every subsequent revealed-preference improvement, first to `X` and then to `X'`. Thus every quote truncated by the old history remains rejected on the buyer side. Inside the new starting box, the ordinary DA existence proof gives stability. Outside it, these satiation conditions rule out a blocker. The limit is therefore stable for `Q'` in the original menu.

A private buyer has a single record, so revealed-preference improvement means its quantity weakly increases. Lemma 6 identifies its new quantity with that in every stable output at `Q'`, rather than only in the constructed limit. ∎

This is a separate quota-expansion argument. [AG, Theorem 3] concerns entry of agents and is not being cited as if it directly stated Lemma 7. No explicit path or bound on the number of DA rounds is used computationally.

### 5.4 Continuity and resource contacts

**Lemma 8.** For every finite restriction, its coverage vector `x(lambda)` is continuous and coordinatewise nonincreasing. Its sum assumes every value between `sum C_t` and zero on an explicitly bounded rational scalar interval.

**Proof.** The quota functions (11) are continuous and nondecreasing. Lemmas 6–7 give a well-defined coordinatewise nonincreasing coverage vector.

For continuity, take convergent scalars and stable allocations at them. On a bounded scalar interval the finite-dimensional allocation vectors lie in a fixed compact box. Every convergent subsequence has a feasible limit. If a contract blocked that limit, its increase would be witnessed by strictly positive slack or a strictly positive worse quantity at each endpoint. Under the total/group choice rules these are strict inequalities in finitely many continuous quantities; the same blocker would exist sufficiently far along the subsequence. Thus the limit is stable. Its private quantities are the unique quantities at the limiting scalar by Lemma 6. Compactness and uniqueness imply convergence of all private quantities and hence continuity of coverage.

Set

\[
\lambda_{\rm lo}=\min_t\kappa_t,
\qquad
\lambda_{\rm hi}=\max_t\kappa_t+
d_{\max}(R_{\rm tot}+\sigma\sum_tC_t+1).
\tag{21}
\]

At the lower endpoint every real quota is zero, so all private quantities are zero and coverage is `C`. At the upper endpoint each real quota exceeds all possible ordinary real load plus total private supply. Hence every real site has vacancy, and any unserved private buyer would block; all private supply is served and coverage is zero. The intermediate-value theorem gives every resource total in between. Both endpoints have polynomial encoding length. ∎

The full fine market is finite, although exponentially large. Lemma 8 therefore applies to it as an existence statement. The algorithm will never enumerate or solve that full market.

## 6. An exact resource-contact oracle for a finite restriction

### 6.1 Aggregating private demand

At each site, sort the distinct physical prices of retained real quotes, including zero and `C_t`. All elementary private buyers between two consecutive retained prices have identical comparisons with every retained real quote. Replace them by one private buyer of combined supply `sigma` times the interval width, with one contract ranked in that interval.

The grouped market and the fine-private market have the same stable ordinary flows and private group totals. To expand a grouped allocation, serve the group's elementary private buyers in descending site order, splitting at most one. This prevents internal private blocks. A private block using vacancy, a worse ordinary record, or a worse private group would correspond exactly to a grouped block. An ordinary buyer's quantities and acceptance tests are unchanged by the grouping, and a retained real quote has the same comparison with every private record in one group. Conversely the private-prefix property groups every fine stable allocation into a stable grouped one.

Thus a restriction with polynomially many real quotes has a polynomial-size explicit market. Its private total `U_t` suffices to test an omitted real quote against the expanded private allocation using (15).

### 6.2 Closed stable patterns

Fix such an explicit market, with `E` records after grouping. Use its `E` flows and `lambda` as variables, and restrict the scalar to (21). Include all allocation feasibility inequalities. Choose a closed affine branch of each clipped quota at `lambda=kappa_t`.

For each contract choose one of the following refusal reasons, as applicable:

1. the ordinary buyer's row is full and every strictly worse row record has zero flow;
2. its receiver pair group is full and every strictly worse record in that group has zero flow;
3. its receiving site is full and every strictly worse record at that site has zero flow.

A private buyer refuses exactly when its single-record supply is full. A virtual outside site has redundant quota and cannot furnish a site refusal. These reasons are sufficient and exhaustive: if the receiver group has spare capacity, the ordinary buyer accepts precisely when it can use row slack or replace a worse row record; if the group is full, it accepts precisely when it can replace a worse record from that group. The site rule is the corresponding quota statement.

Every choice of refusal reasons defines a **closed rational polytope**. Its points are stable, including points where additional flows become zero or additional caps fill. Every stable allocation belongs to one such polytope. The number of patterns may be exponential; they are used only to bound rational denominators, not enumerated by the algorithm.

### 6.3 A short contact exists

The resource equation is linear:

\[
\sum_tC_t-\sigma^{-1}\sum_{e\text{ private}}f_e=R_0.
\tag{22}
\]

Let `v_c=E+1`. Choose a polynomially computable `B_c` bounding the numerator/denominator bit lengths of every coefficient in any stable pattern, the scalar bounds, and (22). This includes grouped private masses and the coefficients `1/d_t,kappa_t/d_t`. Put

\[
H_c=2^{(v_c+3)(B_c+2)},\qquad D_c=v_c!H_c^{v_c}.
\tag{23}
\]

Every nonempty stable pattern intersected with (22) is bounded and has a vertex. Row denominator clearing and Cramer's rule, as in Section 2, show that the scalar at such a vertex has reduced denominator at most `D_c`. Lemma 8 supplies at least one nonempty intersection. Therefore the resource contact set contains a rational scalar with denominator at most `D_c`.

The fine market's contact scalar needs no such bound. The argument (23) is applied only to an explicit restriction of polynomial size.

### 6.4 Bisection and rational reconstruction

At a rational scalar call the exact oracle of Lemma 2, then compute its unique coverage sum. If it equals `R_0`, return. Otherwise keep a strict bracket

\[
S(\lambda_\ell)>R_0>S(\lambda_h).
\tag{24}
\]

The continuous nonincreasing function `S` has a contact set that is a nonempty closed interval. Every contact lies strictly inside every bracket (24). Bisect until a query succeeds or

\[
\lambda_h-\lambda_\ell<1/(2D_c^2).
\tag{25}
\]

This takes polynomially many queries, since both `log D_c` and the logarithm of the initial interval length are polynomial in the explicit input length. All midpoint encodings remain polynomial.

By Section 6.3, the bracket contains a contact of reduced denominator at most `D_c`. Distinct rationals with such denominators are separated by at least `1/D_c^2`, so this rational is unique. It is also the unique nearest bounded-denominator rational to the bracket midpoint: its distance is below `1/(4D_c^2)`, while any other is farther. Exact continued-fraction reconstruction recovers it in polynomial time. Verify that it lies in the bracket and query the stable oracle there. Its coverage sum is exactly `R_0`.

**Lemma 9 (restricted contact oracle).** Every polynomial-size restriction admits an exact rational allocation at an exact coverage resource contact in polynomial bit time. The oracle may return any stable allocation at every scalar; private uniqueness makes this harmless. No stable pattern or full-grid breakpoint is enumerated. ∎

## 7. Validation at a fixed coverage, with a free pressure threshold

The restricted market's ordinary allocation can have poor original-game attacker residuals. We therefore validate the coverage by solving a separate rational LP.

For a row with `0< R_i< sum_tK_it`, sort its original costs `c_it=F_it(x_t)` and choose a cutoff `u_i` satisfying

\[
\sum_{t:c_{it}< u_i}K_{it}\le R_i
\le\sum_{t:c_{it}\le u_i}K_{it}.
\tag{26}
\]

Such a cutoff is an input cost value and is computed exactly by fractional knapsack. Impose

\[
q_{it}=K_{it}\quad(c_{it}< u_i-\varepsilon),\qquad
q_{it}=0\quad(c_{it}>u_i+\varepsilon),
\tag{27}
\]

with `0<=q_it<=K_it` on the remaining band and `sum_tq_it=R_i`. At row endpoints, set the whole row to zero or to `K_i` directly.

**Lemma 10 (cutoff band).** A row with exchange residual at most `epsilon` satisfies (27). Every row satisfying (27) has exchange residual at most `2 epsilon`.

**Proof.** If positive mass is assigned above `u_i+epsilon`, the total capacity at costs at most `u_i` is at least `R_i`; some such coordinate must have spare capacity. The corresponding exchange violates the stated residual. If a coordinate below `u_i-epsilon` is not full, the capacity at costs strictly below `u_i` is at most `R_i`, so some positive mass must occur at cost at least `u_i`; again the exchange violates the residual. These arguments include equality in the cumulative capacities.

Conversely, a positive source under (27) costs at most `u_i+epsilon`, while a receiver with spare capacity costs at least `u_i-epsilon`. Their difference is at most `2 epsilon`. The fixed endpoint rows have no enabled exchange. ∎

Add one **free variable** `theta` and require

\[
x_t>0\Longrightarrow
\kappa_t+d_t\sum_iq_{it}\ge\theta-\eta/4,
\]

\[
x_t< C_t\Longrightarrow
\kappa_t+d_t\sum_iq_{it}\le\theta+\eta/4.
\tag{28}
\]

Here the coverage `x` is fixed, so the enabled constraints are known. When `C_t=0` neither is enabled. We may bound

\[
\min_t\kappa_t\le\theta\le
\max_t(\kappa_t+d_tR_{\rm tot}).
\tag{29}
\]

Clamping any feasible threshold to this interval preserves (28): every actual marginal lies in it. In particular the full-market pressure witness from Lemma 5 can be clamped without worsening its residual.

Equations (27)–(29) and the row constraints form a rational LP. If feasible, **every** output has evader exchange residual at most `2 epsilon<=eta/4` and catcher exchange residual at most `eta/2`. Since the contact coverage has exact resource `R_0`, Lemma 1 applies and recovers an exact equilibrium.

If this LP fails, the learning algorithm seeks omitted blocking quotes. It does not weaken the feasibility test or return the restricted ordinary flow as an approximate equilibrium.

## 8. A fixed small witness from the implicit full market

### 8.1 At most two positive real quotes per pair

**Lemma 11.** In any stable allocation on any restriction, a pair `(i,t)` has at most two distinct positive real quotes.

**Proof.** Three positive real quotes at prices `p_1< p_2< p_3` would make the middle quote block. The buyer could replace some positive high-price quantity by the cheaper middle quote within the same pair, preserving both group and row totals. The site could replace some positive low-price quantity by the better middle quote. All changes can be chosen sufficiently small. There is no binding per-quote cap; the genuine pair cap is preserved on the buyer side. ∎

The strict slope is used for the buyer's strict numerical improvement. For a zero-length site all real quotes have already been identified as one.

On a complete site grid there is also at most two adjacent occupied site price levels: if an intermediate level lay between two used levels, offer it to the buyer holding the high quote and use the same within-pair exchange. This stronger observation is not needed for the bound below. We use only at most `2mn` positive optional records.

### 8.2 Existential full contact

Apply Lemma 8 to the finite full grid. Choose any stable allocation `X*` at a scalar `lambda*` whose coverage sum is `R_0`. Let `W` be the optional real contracts carrying positive flow in this allocation. Then

\[
|W|\le2mn.
\tag{30}
\]

This is an existential witness for the analysis. The algorithm neither constructs it nor assumes that `lambda*` or the full flow has a short encoding. Each member of `W` is a pair and an integer index between zero and `G`, hence has polynomial description length.

### 8.3 A failed validation exposes the fixed witness

**Lemma 12 (fixed witness; shared-capacity adaptation of [K-short, Lemma 6]).** Let `X_R` be any exact resource contact of a restriction `R`. If the validation LP of Section 7 is infeasible at its coverage, at least one contract of `W` blocks `X_R` in the expanded fine-private market.

**Proof.** Suppose no member of `W` blocks. Add them at zero flow. All buyer group capacities and all retained contracts remain unchanged. Old acceptance tests are unchanged by zero extension, and the newly available contracts do not block by assumption. Hence `X_R` is stable on `R union W` at its scalar `lambda_R`.

The full allocation `X*` uses only permanent records and members of `W`. Removing its unused optional contracts leaves it feasible and stable on `R union W` at `lambda*`. Use the common expanded private market when comparing these allocations; grouping was only an oracle implementation.

At each scalar the union's private vector is unique. Across scalars it is coordinatewise nondecreasing, by Lemmas 6–7. Its two coverage vectors are therefore coordinatewise ordered. Both have sum `R_0`, so they are equal, even if `lambda_R` and `lambda*` differ or the union has a contact plateau.

At this common coverage, decode `X*`. Lemma 4 and Lemma 10 place its rows in the cutoff bands. Lemma 5 supplies the pressure inequalities, with its own threshold clamped as in (29). Thus the validation LP is feasible, a contradiction. Its threshold was deliberately left free; pinning it to `lambda_R` would not justify this inference. ∎

This argument separates coverage from ordinary flow. That separation is already present in [K-short, Lemmas 5–6]: private invariance and monotonicity on the union, together with equal resource sums, identify the coverages without identifying ordinary flows. The present adaptation must justify those premises with shared pair capacities and must replace the output test by the capped cutoff-band LP. Neither the union argument nor the allowance of different ordinary flows is claimed as a new general principle.

## 9. Locating all omitted blockers in polynomial time

The algorithm posts menus separately for every pair `(i,t)`. At a contact allocation, first expand private demand conceptually by its decreasing prefix. The actual quantities needed for a blocking test are only the private total `U_t`, the real-site vacancy, the worst positive real record at the site, the buyer's worst positive row record, and each group's worst positive record and total.

For a site with `C_t>0`, candidate real quotes are indexed by `k=0,...,G`.

**Lemma 13 (one blocking interval per pair).** The indices of blocking real quotes for one pair form a possibly empty consecutive integer interval. Its endpoints are computable exactly in polynomial time in `L`, the current explicit size, and `log G`.

**Proof.** Every ordinary row is full. If the receiver group is full, the buyer accepts a candidate precisely when it is strictly better than some positive record in that group, equivalently better than its worst positive group record. If the group has spare capacity, use the worst positive record in the whole row. A zero row or a full zero-capacity group accepts nothing. As `k` increases, the candidate's cost increases strictly, so buyer acceptance is a prefix of the indices. Exact binary search evaluates the rational costs and the fixed tie order and finds its last index.

At the site, a vacancy accepts every candidate. Without vacancy, acceptance via private mass is equivalent to `p_tk>x_t`, by the private-prefix description. Acceptance via real mass is comparison with the worst positive real record: a larger price is better, and at equal price the fixed evader-priority order decides. Both are suffixes of the grid, and their union is a suffix. Exact comparisons or binary search find its first index. Their intersection is the claimed blocking interval.

For `C_t=0` the only real quote is permanent and cannot block a stable restriction. For positive-length sites the permanent endpoints are also offered and cannot lie in a blocking interval. ∎

The available private groups are expanded only for the comparison with an omitted quote; no elementary private list is materialized. Pair outside contracts are already present, so any outside blocker would contradict the static oracle's stability.

## 10. The deterministic menu-learning algorithm

The pairwise quantiles, blocker intervals, interval doubling and constant-weight run implementation in this section adapt [K-short, pp. 11–12]. The contribution claimed here is their applicability after the shared-capacity lemmas, not the learning scheme itself.

Let the optional index universe contain the indices `1,...,G-1` for all positive-length pairs that may be retained. Zero-capacity pairs may be omitted. Write its cardinality as `N`. It may be exponential numerically, but `log(2+N)` is polynomial in `L`. If `N=0`, the mandatory market is already the full market and its first contact passes validation by Lemmas 4–5.

Otherwise put

\[
k_0=\max(1,2mn),\qquad J=8k_0.
\tag{31}
\]

Initialize the weight of every optional fine index to one. Each round is as follows.

1. **Choose menus.** On each pair axis, form weighted quantiles with denominator `J`; include the first index whose cumulative weight reaches each level `h W_{it}/J`, `h=1,...,J-1`, discarding duplicates. Keep the permanent endpoints as well. If all indices can be listed with fewer points, retain them all. Each open menu gap has weight at most `W_it/J`, where `W_it` is that axis's current total weight.
2. **Find a contact.** Build the explicit restricted market, aggregate private demand, and use Lemma 9 to obtain any stable allocation whose coverage sum is exactly `R_0`.
3. **Validate and repair.** Solve the cutoff-band/pressure LP of Section 7. If feasible, apply Lemma 1 and return its exact equilibrium.
4. **Update.** If validation fails, compute the blocking interval on each pair by Lemma 13 and double the weights on that interval. Repeat.

Fresh quantiles are permitted each round. The proof does not assume that menus only grow.

### 10.1 Weight bound

**Lemma 14 (polynomial number of failed rounds).** There are at most `O(k_0 log(2+N))` failed rounds.

**Proof.** Every offered quote is nonblocking in the contact allocation. The blocking interval for a pair therefore contains no menu point. Since it is consecutive, it lies inside one open menu gap. Its weight is at most `W_it/J`. Thus, if `W_total` is the sum of all ordinary grid weights, one failed round increases it by at most `W_total/J`:

\[
W_{\rm total}^{(T)}\le N(1+1/J)^T.
\tag{32}
\]

By Lemma 12, at least one member of the fixed witness `W` lies in a doubled blocking interval on every failed round. The product of the weights of the witness indices is therefore at least `2^T`. If `W` is empty, no failure is possible. Otherwise `|W|<=k_0`, and each witness weight is at most the total weight. Hence

\[
T\le k_0\log_2N+k_0T\log_2(1+1/J).
\tag{33}
\]

With `J=8k_0`, the coefficient of `T` on the right is at most `1/(8 ln 2)<1/2`. Therefore `T<=2k_0 log_2N`; harmless rounding covers `N=1`. ∎

The fixed witness can change neither with the menus nor with the static solver's tie choices. The proof uses its existence at one full-market contact, chosen before analyzing the run.

### 10.2 Implicit weight representation

On each axis store consecutive integer runs of equal weight. Initially there is one run. Doubling a consecutive blocking interval splits at most two boundary runs and doubles the intervening run weights. After `T` rounds there are `O(T+1)` runs per axis. Run endpoints have `O(log G)` bits, and a weight is an integer power of two with exponent at most `T`. Prefix sums and total weights have `O(T+log G)` bits.

One may use balanced interval trees, but even scanning the polynomial number of runs is sufficient. A weighted rank inside a run is computed by one integer ceiling division using its constant per-index weight. Thus fresh quantiles and interval updates take polynomial bit time and space. No operation loops through all `G` indices.

Each pair menu has `O(J)` real optional quotes and two permanent endpoints. The full restricted market has `O(mnJ+mn+n)` real/outside/private-group records: at a site, the number of private groups is at most one plus its retained distinct real prices. This is polynomial in `L`. It stays polynomial through the number of rounds in Lemma 14, even if an implementation retains old menu points as well; fresh menus are simpler for the stated size bound.

## 11. Correctness and bit complexity for strict effects

**Proof of Theorem 1.** All preprocessing, the gap bound, the grid denominator and the private scale have polynomial encoding length. Every round constructs a polynomial-size rational ordered-polymatroid market. Lemma 2 supplies exact static solutions in polynomial bit time. Lemma 9 finds an exact resource contact using polynomially many such calls, exact arithmetic and bounded-denominator reconstruction. Its determinant bound depends on the polynomial explicit market size, not on `G` itself.

At a failed validation, Lemma 12 guarantees a blocker in one fixed witness. Lemmas 13–14 and the implicit run representation give a polynomial bound on failed rounds and their maintenance cost. Hence some round's validation succeeds.

Every successful validation output has exact original boxes and resources, evader exchange residual at most `2 epsilon<=eta/4`, and catcher exchange residual at most `eta/2`. Both are below `1/D_g`. Lemma 1 recovers an exact rational equilibrium in polynomial time. Any exact repair output at optimum zero is valid.

All algorithmic quantities are rational with polynomial encoding length. The full-grid contact, ordinary allocation and witness are used only to prove termination; they are never queried or output. No numerical approximation to a logarithm, infinitesimal, unit-capacity cloning, generic input perturbation for uniqueness, or full-grid event traversal occurs. The resulting deterministic Turing algorithm has polynomial bit complexity, although no optimized exponent or strongly polynomial full-input claim is made. ∎

The proof is valid for every static stable output and every successful validation/repair output. These universal output quantifiers are necessary: selecting a favorable ordinary stable allocation would not be an exact search reduction.

## 12. Weak effects and exact recovery

Return to arbitrary `a_it,d_t>=0`, keeping the original intercepts, capacities and resources. Compute the original pattern gap bound `D_g^0` by Section 2. Define

\[
E_0=1+2(C_{\max}+R_{\rm tot}),
\qquad
\delta=\frac1{4E_0D_g^0}.
\tag{34}
\]

Perturb only the effects:

\[
a'_{it}=a_{it}+\delta,\qquad d'_t=d_t+\delta,
\tag{35}
\]

and leave `b,kappa,R,C,K` unchanged. The strict input has polynomial length. Run the strict algorithm with its own computed tolerances and obtain an exact equilibrium of the perturbed game.

At any feasible coverage, a leaf marginal cost changes by `delta x_t`. An enabled leaf exchange therefore changes by at most `2 delta C_max`. A catcher marginal changes by `delta Y_t`; an enabled catcher exchange changes by at most `2 delta R_tot`. Thus the returned exact strict profile has every original enabled exchange violation at most

\[
E_0\delta=1/(4D_g^0)<1/D_g^0.
\]

Apply Lemma 1 to its exact original zero/interior/full pattern. The original closed-pattern LP has optimum zero and returns an exact equilibrium of the weak input. This holds for **every** strict equilibrium returned, including all degeneracies. The recovery is a single finite rational computation, not a limiting sequence.

**Proof of Theorem 2.** The perturbation has polynomial encoding length; strict search is polynomial in that length; and the original branch repair is polynomial. The exchange-gap argument above proves exact original optimality after repair. Zero capacities and endpoint resources remain fixed throughout. ∎

## 13. Relation to simple security games and to prior methods

The original Bayesian simple-security model has `C_t=1`, integral `R_0=r`, `kappa_t=0`, and one attack distribution per type. With positive prior `p_i`, use joint resources `R_i=p_i` and pair caps `K_it=p_i`; these caps are then redundant within the row. Divide the resulting joint masses by `p_i`, restore zero-prior types by best responses, and decompose the coverage vector into at most `n` legal `r`-subsets by the standard cumulative-interval construction. This is an exact-output corollary. Kintali's November 2026 manuscripts already provide polynomial search for that original specialization [K], so this corollary is not the novelty claim.

The increment is the complete treatment of genuine shared pair caps with arbitrary resources, catcher boxes and baselines, and unaligned evader intercepts. Several parts are deliberately attributed:

* [K] and [K-short] supply the implicit fine-contract perspective, private-demand coverage encoding, pairwise blocker intervals, quantile/weight-learning scheme, and the cross-restriction coverage witness. In particular [K-short, Lemmas 5–6] already uses private invariance, union of restrictions, monotonicity and equal budget to identify coverages while allowing ordinary flows to differ.
* [IY] supplies the exact finite ordered-polymatroid stable-allocation algorithm. We do not claim a new strongly polynomial static market solver.
* [AG] supplies continuous choice, satiation, stable-lattice and unisize results. The quota-expansion proof is a restart application of its DA and satiation arguments, with the parallel-record mapping stated explicitly.
* The original catcher–evader model and prior continuation algorithms come from [CE].
* Rational pattern-gap repair follows from finite rational linear systems and is included with an explicit coefficient bound.

The pair-specific outside contracts are needed to preserve actual shared capacities on redirection. The cutoff-band LP handles the new capped best-response constraints in an already known coverage-based validation architecture. The support bound, ordered-polymatroid oracle and continuous-choice bridge replace arguments that rely on the uncapped buyer's single row constraint. The exact restricted-contact oracle supplies a finite-bit implementation for these new explicit markets. These are shared-capacity extensions of the prior route; private invariance, the coverage-only union witness and the interval-weight argument are not relabelled as new results.

## 14. Finite diagnostics and limitations

A finite exact diagnostic program constructs explicit rational quote markets and runs both proposal orientations of deferred acceptance. On twenty small markets, including restricted menus, zero capacities and nonzero baselines, it checks 360 stable profiles by directly testing every contract for a block. The two orientations give the same private quantities in 180 comparisons; 160 successive-quota comparisons satisfy coordinatewise private monotonicity. For 180 full-grid profiles, the decoded original allocations satisfy the row exchange-error bound, cutoff-band conditions and catcher pressure-error inequalities. Every comparison uses exact rational arithmetic.

These tests do not implement the implicit-grid algorithm, the Iwata–Yokoi polynomial oracle, the exact contact reconstruction or the full weak-input recovery. Deferred acceptance on these finite examples is only a diagnostic procedure; no polynomial runtime for that procedure is assumed. The universal results rest on the proofs and cited source theorems above. No optimized polynomial exponent, strongly polynomial bound for the complete algorithm, or external peer-review certification is claimed.

### 14.1 Why an uncapped buyer-axis bound does not transfer

Consider one buyer with resource 3, four pair capacities all equal to 1, four catcher capacities all equal to 1, and costs

\[
F_1(p)=p,\quad F_2(p)=2+p,\quad F_3(p)=4+p,\quad F_4(p)=10+p.
\]

Take the explicit three-price grid \(0,1/2,1\), private scale \(\sigma=2\), and all real-site quotas equal to 2. Allocate one ordinary unit at price \(1/2\) at each of the first three sites and none at the fourth. At the first three sites, serve the single private buyer in the upper grid gap; at the fourth, serve both private buyers. Outside flows are zero. All row and pair bounds hold, and the buyer's total capacity is strictly less than its total pair capacity.

This allocation is stable. A lower quote at any used site is rejected by that site, whose held records outrank it. A higher quote cannot improve the buyer within its already full pair. The unused fourth pair has higher cost than every held ordinary unit, so it does not provide a buyer improvement. Unserved private buyers at the first three sites rank below the held real quote. The three positive ordinary costs are \(1/2,5/2,9/2\), showing that a two-total-cost-level assertion for an uncapped buyer cannot be transplanted here. The at-most-two-quotes **per pair** argument in Lemma 11 is the replacement used in this proof. The finite diagnostic independently verifies this example.

### 14.2 Sparse output in the simple-security specialization

For completeness, let \(x\in[0,1]^n\) have integral sum \(r\). Put \(S_0=0\) and \(S_t=\sum_{j\le t}x_j\). For a uniform \(u\in[0,1)\), select target \(t\) when the interval \((S_{t-1},S_t]\) contains one of \(u,u+1,\ldots,u+r-1\), ignoring the finitely many endpoint values of \(u\). Each interval has length at most one, so no target is selected twice; the whole interval of length \(r\) contains exactly \(r\) such points. Target \(t\)'s selection probability is \(x_t\).

The selected subset is constant between consecutive distinct fractional parts of \(S_0,\ldots,S_n\). Since \(S_0\) and \(S_n\) have the same fractional part, there are at most \(n\) intervals and hence at most \(n\) subsets. Their rational interval lengths are the mixture weights. Sorting these fractional parts and choosing one interior representative per interval gives the claimed polynomial-size rational output. Zero-prior types, which do not affect the other players, are restored by choosing an exact best response to this coverage. This output construction is standard and is not an additional novelty claim.

## References and exact source mapping

**[AG]** Ahmet Alkan and David Gale. *Stable schedule matching under revealed preference.* Journal of Economic Theory 112(2) (2003), 289–306. DOI: [10.1016/S0022-0531(03)00096-6](https://doi.org/10.1016/S0022-0531(03)00096-6). [Institutional author copy](https://research.sabanciuniv.edu/id/eprint/266/1/3011800000835.pdf). The direct uses are Section 2's choice properties; Lemma 6 (rejection implies satiation); Lemma 8(i) (improvement preserves satiation); Theorem 1 and its DA-limit/improvement proof; Theorems 4–5 (stable lattice); and Theorem 6 (unisize). Theorem 3, concerning agent entry, is not used as a quota-expansion theorem. Retrieved source SHA-256: `1a8ac833d2f1e3cccc0d3594ef7aa38f8af13f212036d20d0d2fae2a08560527`.

**[IY]** Satoru Iwata and Yu Yokoi. *Finding a Stable Allocation in Polymatroid Intersection.* Mathematics of Operations Research 45(1) (2020), 63–85. DOI: [10.1287/moor.2018.0976](https://doi.org/10.1287/moor.2018.0976). [METR 2017-02 institutional preprint](https://www.keisu.t.u-tokyo.ac.jp/data/2017/METR17-02.pdf); earlier conference version in SODA 2016, pp.1034–1047, DOI [10.1137/1.9781611974331.ch73](https://doi.org/10.1137/1.9781611974331.ch73). The direct uses in the inspected preprint are Definition 1.1, Theorem 5.9, and Theorem 6.6. The one-side optimality of Theorem 7.7 is not required by the static oracle here. Retrieved source SHA-256: `6534d8c7083a88be2961d538a2586631e4a00ed90fd5c3a3088622a9dce61d40`.

**[K]** Shiva Kintali. *A polynomial time algorithm for computing exact equilibria in Bayesian simple security games.* Author-hosted manuscript internally dated 20 November 2026. [31-page version](https://shivakintali.github.io/papers/SecurityGames.pdf), SHA-256 `40f302448256b70e7ac829d5494f0ac783ea180ec2964c11e67a1a79e7bf5a15`; [longer deterministic version](https://shivakintali.github.io/papers/SecurityGames7by2.pdf), SHA-256 `7833fe71f8ebff05a0dd1015f166599e61abf22e972be396664a85771d431ae0`. The main deterministic proof and its exact-recovery appendix, together with the longer version's direct stability-uniqueness argument, were examined. The randomized acceleration and every sharp running-time exponent were not independently reverified. These are author-hosted manuscripts; formal publication or external peer acceptance is not asserted, and posting chronology is not inferred solely from internal dates.

**[K-short]** Shiva Kintali. *A Polynomial-Time Algorithm for Exact Equilibria in Bayesian Simple Security Games.* Author-hosted [12-page short manuscript](https://shivakintali.github.io/papers/SecurityGames-short.pdf), internally dated 24 November 2026, retrieved 26 November 2026, SHA-256 `e1d36a1b5c64a15c343ae17532ea59afe5cd6a1f651abfd88cbfde75ad6c86a6`. The technical comparison uses Lemmas 4–6 and pp. 9–12 of this retrieved version. Lemma 5 proves private-purchase invariance; Lemma 6 gives the union/same-budget/monotonicity coverage witness; pp. 11–12 give blocker intervals, weighted quantiles, failure counting and interval-run implementation. These parts are expressly credited above.

**[CE]** Yuqian Li, Vincent Conitzer and Dmytro Korzhyk. *Catcher–Evader Games.* Proceedings of the Twenty-Fifth International Joint Conference on Artificial Intelligence, 2016, pp.329–336. [Official proceedings entry](https://ijcai.org/proceedings/2016/54). The general model and the earlier resource-continuation approach are inherited background. The official proceedings entry and the model and algorithm sections were read; its unqualified general interchangeability statement is not used.

Source theorem numbers refer to the exact accessible versions identified above. Bibliographic verification and reading of the cited proof sections do not constitute a reproof of every result in those papers.

