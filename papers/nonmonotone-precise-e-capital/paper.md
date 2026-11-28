# Twelve-point certificates and exact structured capital for precise e-value merging

## Reader's guide

An e-value is a nonnegative observation whose expectation under the null is at most one. A merger combines independent observations into another valid e-value. Here precision means that every independent collection of nonnegative mean-one inputs gives output expectation exactly one. The function need not be monotone.

The operational restriction is central. A strategy starts with capital, chooses one unread input at a time, and invests a fraction between zero and one before observing it. Past observations may determine the next index and fraction. An independent seed may randomize the strategy. The required cover dominates the target at every input vector after averaging over that seed.

The main result says that insufficient capital is always exposed by a very small weighted test in the binary precise class. Its locations depend on the function; the twelve-point theorem does not prescribe a universal set of coordinates. Separately, the Borel-spike theorem in Appendix A, Section 7 proves that every predetermined countable evaluation set can miss a strict capital shortfall. Witness coordinates may also grow without bound as a budget approaches the true capital, but that observation alone does not imply countable-grid blindness.

| Symbol | Meaning |
|---|---|
| \(C(F)\), \(\mathcal C(F)\) | Least initial capital of a legal pointwise cover of \(F\) |
| \(C_*\) | Worst binary capital over all finite nonnegative Borel precise targets |
| \(K_n\) | Corresponding worst capital with \(n\) inputs |
| \(r=(x-1)/(x+1)\) | Signed coordinate in \([-1,1)\), corresponding to a finite original input |
| \(H=F\prod_i(1-r_i)\) | Normalized target; the allowed normalized multiplier is \(1+s r\), \(|s|\le1\) |
| \(\mathsf B(q)\) | Maximum integral of a unit-capital strategy against a finite positive witness \(q\) |
| \(C_Q(H)\) | Covering capital restricted to a specified finite product grid |
| \(d\) or \(b\) | Outflow-minus-inflow divergence in the four-partite flow representation |
| \(T(d)\) | Minimum cost of a nonnegative flow with divergence \(d\) |

For the shortest route to the new binary theorem, read the definitions and finite duality in Appendix A, the circulation model in Part 5, and the compression and domain-transfer arguments in Part 7. Part 8 then gives the bounded-breakpoint extremal reduction and algebraic consequences. Parts 1–4 develop continuous-domain approximation, exact finite-knot realization and the all-dimensional sharp parity family. Part 6 explains a concrete obstacle to extending the binary measurability argument to fully arbitrary higher-arity targets.

As an explicit checkable example, the binary parity target has exact capital \(5/3\). The three inputs \((2,0),(0,2),(T,T)\), weighted by \(T(T-1),T(T-1),1\), give the lower bound

\[
\frac{4T(T-1)+(T-2)^2}{T(3T-2)}\longrightarrow\frac53.
\]

At \(T=10000\), this is \(124980001/74995000>33/20\). This example illustrates a strict finite obstruction. The general twelve-point theorem applies to every precise Borel binary target, with no assumption that this example's three points or its algebraic form remain suitable.



The unrestricted binary sharp constant and arbitrary-Borel higher-arity realization remain open.

## Abstract

The unrestricted binary worst-case capital is also the supremum over continuous precise targets with at most eight finite interior axis breakpoints in total. Consequently the universal constant itself is a real algebraic number characterized by a finite semialgebraic decision problem. This theorem does not evaluate that algebraic number; the established interval remains [5/3,2].

For every finite nonnegative Borel precise two-input merger, the exact covering capital equals the supremum of positive witness integrals over measures supported on at most twelve actual finite input pairs. Every strictly insufficient budget therefore has a certificate of uniformly bounded support, independent of its gap to the true capital. The witness can use at most twelve distinct row and column coordinates counted together. The coordinates depend on the target; an optimal dual measure need not be attained. The proof reduces a fixed target to minimum flow, fixes the signs of its divergences, uses only four root-budget constraints, and compresses to four shortest paths sharing four endpoint hubs. Formal finite-label limits handle zero signed coordinates without assuming Borel continuity; actual coefficient subsequences remove the artificial positive endpoints.

As a consequence, the capital of an algebraically specified semialgebraic precise binary merger is an algebraic number computable by real-closed-field quantifier elimination. Algebraic strict witnesses can be extracted, and semialgebraic parameter families have semialgebraic capital graphs. No polynomial-time guarantee or arbitrary-Borel oracle algorithm is asserted. These exact-support and effective-representable-class results strengthen the earlier quantitative grid theorem, whose higher-arity and strategy-approximation consequences remain relevant.

We study the least initial capital needed to dominate a nonnegative payoff of independent e-values using jointly Borel, read-once fractional-betting strategies with adaptive observation order and independent strategy randomization. New quantitative transfer estimates give finite-grid capital approximation, positive certificates and Borel near-optimal policies for arbitrary finite arity when the normalized coordinate section spaces have finite dimension. The grid size depends on intrinsic section rank rather than a chosen tensor decomposition. In the entire arbitrary-Borel precise two-input class, an affine two-dimensional section embedding yields a uniform O(epsilon^(-4)) bound on the number of grid pairs needed to approximate covering capital within epsilon; the grid is target dependent.

For normalized separately piecewise-affine targets we prove an exact finite linear-programming reduction, including attainment by original Borel strategies. A new all-dimensional continuous precise family has exact capital (3n-1)/(n+1), with an explicit randomized-order upper strategy, a lower bound against all adaptive policies, and n+1-point rational certificates whose error is less than 2n/T. A further finite worst-target dualization identifies the binary universal problem with fair matrix completion and a weighted four-partite circulation/transport inequality. We prove that reduction and its exact shortest-path metric, without claiming the unresolved inequality. Finally, an explicit cancellation example shows why sequentially repairing one nonmeasurable overlapping-history control at a time can fail even for the constant target.

The complete earlier mathematical foundations are reproduced in the appendices. The unrestricted numerical sharp constant and the other explicitly identified global questions remain open.

## Precise new claims and scope

| Claim | Established scope | Boundary |
|---|---|---|
| Universal bounded-breakpoint reduction | All Borel precise binary targets have the same worst capital supremum as continuous targets with at most eight total finite interior axis breakpoints | Supremum reduction, without worst-target attainment |
| Algebraic universal constant | C_* is real algebraic and exactly decidable in principle through a finite rational semialgebraic formula | Elimination has not been executed; [5/3,2] remains the numeric bracket |
| Twelve-atom strict witnesses | Every finite nonnegative Borel precise binary target; all strictly insufficient budgets; at most twelve actual input pairs and twelve total row/column vertices | No prescribed universal locations, no optimal-support claim, no finite-dual attainment claim |
| Exact semialgebraic capital | Semialgebraically represented precise binary targets over algebraic coefficients; algebraic capital and extractable strict witnesses | Quantifier elimination is an established tool; no polynomial-time assertion |
| Quantitative transfer | Arbitrary adaptive read-once policies; nonnegative bounded normalized Borel targets admitting finite measurable coordinate quantizers | Does not assume a limiting optimal policy |
| Finite-section-rank approximation | Arbitrary finite arity; explicit rank-dependent grid size and capital error | Not all Borel higher-arity targets |
| Uniform binary certificate size | Every finite nonnegative Borel precise binary target; each coordinate grid at most (1+80/epsilon)^2 for additive error epsilon, 0< epsilon<=1 | Strict separation with gap at least epsilon uses error epsilon/2 and (1+160/epsilon)^2 |
| Exact knot reduction | Normalized targets separately affine between finitely many knots on the compact cube | Virtual endpoint 1 is a table entry, not an infinite original input |
| Sharp parity-cap capital | F_n=1-product(1-min(x_i,2))+product(x_i-2)_+, all n>=1 | Does not identify worst capital K_n |
| Circulation/transport representation | Universal binary worst-target problem, via endpoint-enlarged finite grids and exact limiting argument | The equivalent 5/3 transport inequality remains unproved |
| Repair obstruction | One-control-at-a-time rectification with other nonmeasurable controls frozen | Does not show nonexistence of a simultaneous Borel cover |

## Baselines and non-duplication

The binary foundations reproduced in Appendix A supply precision decomposition, the two-order normal form, qualitative finite-witness completeness, optimal Borel realization in the binary class, the axis-controlled 5/3 theorem, the binary capped example, countable-grid blindness, and pair-block tensorization. Appendix B supplies the general finite-alphabet block argument and the universal bound K_n<=2^(n-1). These earlier results are retained for completeness and are not counted as the new contributions of Parts 1–8.

The quantitative transfer theorem gives explicit certificate and capital-approximation bounds. The arbitrary-arity theorem identifies a continuous-domain class beyond finite alphabets. The parity family gives an all-dimensional exact original-policy optimum. Parts 7 and 8 strengthen the binary finite-witness statement to a uniform exact support bound and a finite-dimensional extremal reduction. The numerical unrestricted sharp constant and the optimal dimension exponent remain unresolved.

## Primary-source comparison and access limits

Vovk and Wang, *The Annals of Statistics* 49(3), 1736-1754 (2021), DOI [10.1214/20-AOS2020](https://doi.org/10.1214/20-AOS2020), establish fundamental calibration, merging and multiple-testing results; Theorem 3.2 treats symmetric merging under arbitrary dependence, while Section 4 treats independent products and related constructions. This is the technically relevant statistical merging comparison. Its complete-class results are not least read-once covering capital or quantitative finite witnesses for nonmonotone precise independent targets. Conversely, our restricted quantitative tools do not claim to replace its general statistical results or demonstrate superior testing power.

Wang, *Biometrika* 112(2), asaf020 (2025), DOI [10.1093/biomet/asaf020](https://doi.org/10.1093/biomet/asaf020), uses increasing Borel e-merging functions and characterizes admissible mergers as convex combinations of the input e-values and the constant one: M_lambda(e)=sum_i lambda_i e_i+lambda_0, with all coefficients nonnegative and summing to one. The dependence class and target are different from independence-only precision and constrained read-once capital. Vovk and Wang, *Electronic Journal of Statistics* 18 (2024), DOI [10.1214/24-EJS2228](https://doi.org/10.1214/24-EJS2228), supply the read-once model and two-order representation, which are credited throughout.

Clerico's *Borel selection of dominating hyperplanes*, arXiv:2603.19973v2, already gives the relevant Borel affine-majorant/analytic-sandwich principle. The inherited final-step selector is not new. Burzoni-Frittelli-Maggis (2017), DOI 10.1214/16-AAP1235, Fahim-Huang (2016), DOI 10.1007/s00780-015-0284-9, and Krsek-Pammer (2025), DOI 10.1007/s00245-025-10240-y, supply substantial measurable or constrained superhedging/transport duality precedents. The new claims concern their explicitly constrained read-once model and quantitative finite witnesses; no new general LP duality, measurable-selection or min-cost-flow theorem is claimed.

A fixed LMLExplore source already supplies qualitative precise and monotone unit-capital non-domination examples. Its upstream research notes were inaccessible in this comparison. Author manuscripts were inspected where publisher text was unavailable, and recent 2026 related preprints were checked within their recorded scopes. This bounded source comparison does not establish global priority. The source registry records actual read scope, versions and short source excerpts.

The uniform twelve-atom theorem supplies a new finite reduction; its algebraic algorithmic corollary uses established real-closed-field elimination and sampling. Basu, Pollack and Roy, *Algorithms in Real Algebraic Geometry*, second edition (2006), DOI [10.1007/3-540-33099-2](https://doi.org/10.1007/3-540-33099-2), is the standard source. Publisher metadata were verified; the author-hosted book PDF timed out. Basu's author-hosted survey, [Algorithms in Real Algebraic Geometry: A Survey](https://www.math.purdue.edu/~sbasu/raag_survey2011.pdf), was inspected in Sections 2.1 and 2.3 for elimination, effective sampling and coefficient-field scope. These general tools are not claimed as new. Larsson, Ramdas and Ruf, *Testing Hypotheses Generated by Constraints*, *Mathematics of Operations Research* (published online 2026-05-12), DOI [10.1287/moor.2025.1129](https://doi.org/10.1287/moor.2025.1129), supplies broader measurable-constraint representations; inspected statements do not directly give the fixed-support read-once capital theorem.

## Reading convention

Parts 1–8 contain the complete new arguments. Appendices A and B reproduce the earlier mathematical foundations, with notation and historical limitations clarified for the present results. Section and theorem numbers restart within each part; references to another part are explicit. The original versions and all mathematical dependencies are retained separately for provenance.


---

## Part 1. Quantitative finite witnesses and arbitrary-arity tensorization

### Quantitative finite witnesses for Borel read-once covering in arbitrary arity


The quantitative theorem does not assert optimal attainment for higher arities or settle the worst precise-merger dimension constant.

### 1. Original model and exact normalization

There are n finite nonnegative inputs x_i. A read-once policy adaptively selects an unread coordinate and a fraction theta in [0,1], multiplying current wealth by 1+theta(x_i-1). An independent seed can randomize the policy; the required pointwise payoff is the average over that seed. The seed/history dependence is jointly Borel measurable. C(F) is the infimum of initial capital covering a finite nonnegative Borel target F on the whole input domain.

Put D=[-1,1), x(r)=(1+r)/(1-r), and

    H(r_1,...,r_n) = F(x(r_1),...,x(r_n)) product_i (1-r_i).

Writing s=2theta-1 gives exactly

    1+theta(x(r)-1) = (1+s r)/(1-r),   -1 <= s <= 1.

Since every coordinate is read exactly once, the product denominator is independent of the adaptive order. Thus C(F) equals the infimum of initial capital whose normalized average terminal product of factors 1+s r covers H. Constant normalized payoff a costs exactly a: take s=0 at every step, which means theta=1/2 in the original model. This is a change of variables, not a change of policy class. It preserves Borel policies, independent seeds, adaptive order, and the capital.

For finite nonempty sets Q_i subset D, write C_Q(H) for the analogous problem restricted to product_i Q_i. There is a finite optimal mixture of deterministic finite-grid policies. Indeed, there are finitely many discrete observation-order trees; their finite-dimensional stake cubes are compact; terminal payoff vectors depend continuously on their stakes; and the convex hull of the resulting compact set is compact in a finite-dimensional Euclidean space. Caratheodory's theorem gives a finite mixture. The same finite-grid duality and interleaving product identity as in Appendix B apply.

### 2. The transfer inequality

**Theorem 1 (quantitative finite alphabet transfer).** Suppose 0 <= H <= M < infinity. Let Q_i be finite nonempty subsets of D, and let q_i:D -> Q_i be Borel maps such that, for every r,

    |r_i-q_i(r_i)| <= delta,  0 < delta < 1,
    |H(r)-H(q_1(r_1),...,q_n(r_n))| <= eta.

Then

    C_Q(H) <= C(F) <= (1-delta)^(-n) C_Q(H) + eta.

The upper bound is realized by an explicit Borel policy obtained from any optimal finite-grid mixture, the maps q_i, and one additional constant-payoff account. It uses a finite initial random seed whenever the finite-grid optimizer does.

**Proof.** The first inequality is restriction. For the upper inequality, run a finite-grid policy on the simulated inputs q_i(r_i), observing the actual input whenever its index is requested. Feed the simulated history to every future order and stake decision. Replace a simulated normalized stake s by the actual normalized stake (1-delta)s. For any r,t in D with |r-t| <= delta and s in [-1,1],

    1+(1-delta)s r -(1-delta)(1+s t)
        = delta+(1-delta)s(r-t)
        >= delta-(1-delta)delta
        = delta^2 >= 0.

Every multiplier is nonnegative. Multiplying this inequality along each seed's adaptive trajectory gives actual normalized terminal wealth at least (1-delta)^n times simulated normalized terminal wealth from the same initial capital. This argument does not require a fixed observation order; the simulated and actual runs request the same coordinates because the actual run deliberately uses the quantized history. After increasing initial capital by (1-delta)^(-n), averaging over the finite seed gives payoff at least H(q(r)). Add a normalized constant-payoff account of capital eta. The result dominates H everywhere. The quantizers and the finite history tables are Borel, so the implemented policy is jointly Borel. The sum of two account payoffs is realized by an independent initial choice of accounts with probabilities proportional to their capitals, using total initial capital. Zero-capital accounts can simply be omitted. QED.

No division by a possibly zero simulated multiplier is used. In particular the construction includes r=-1, endpoint stakes, and paths with zero simulated wealth. A finite-grid policy can be defined arbitrarily at unreachable histories.

### 3. Coordinate section rank and conditioning-free grid size

Let V_i be the real linear span of the bounded functions

    h_{i,t}(r_{-i}) = H(r_1,...,r_{i-1},t,r_{i+1},...,r_n),  t in D,

equipped with the supremum norm on D^(n-1). Assume d_i=dim V_i < infinity for every i. This assumption includes every finite separable-rank Borel H, without assuming continuity, monotonicity, or boundedness of the factors in a particular supplied representation.

**Lemma 2 (Borel section embedding).** The map t -> h_{i,t} into the finite-dimensional normed space V_i is Borel.

**Proof.** Select a basis v_1,...,v_d from the section family. There exist evaluation points z_1,...,z_d in D^(n-1) for which the matrix (v_a(z_b))_(b,a) is invertible. To see this, the evaluation functionals span V_i^*: a vector annihilated by every evaluation is the zero function. Hence a basis can be selected from those functionals. The coordinate vector of h_{i,t} in this basis is the inverse fixed matrix times (H(t,z_b))_b. Each entry is Borel in t. Finite-dimensional norms are continuous, so the section map is Borel. The zero-dimensional case is immediate. QED.

**Theorem 3 (uniform finite grids for finite section rank).** Suppose 0 <= H <= M, where 0 < M < infinity, and all d_i are finite. For each 0 < delta < 1 there exist finite Q_i subset D and Borel quantizers q_i satisfying

    |Q_i| <= floor((1+2/delta)^(d_i+1)),
    |t-q_i(t)| <= delta,
    sup_{r_-i}|H(t,r_-i)-H(q_i(t),r_-i)| <= M delta.

Consequently,

    C_Q(H) <= C(F) <= (1-delta)^(-n) C_Q(H) + n M delta,

and

    C(F) = sup_{finite nonempty Q_1,...,Q_n} C_Q(H).

For 0 < delta <= 1/(2n), the displayed selected grid satisfies the convenient additive guarantee

    0 <= C(F)-C_Q(H) <= 5 n M delta.

**Proof.** Consider the Borel map

    Phi_i(t) = (t, h_{i,t}/M)

into E_i=R x V_i, with norm max(|a|,||v||_infinity). Its image lies in the unit ball of a normed space of dimension d_i+1. Choose a maximal finite delta-separated subset of that image. Such a subset can be constructed greedily and must terminate: open radius-delta/2 balls about its points are disjoint and lie in the radius-(1+delta/2) ball. Lebesgue volume in E_i bounds its size by (1+2/delta)^(d_i+1). A maximal subset is a delta-net. Choose an actual preimage t in D for each center, forming Q_i. Let q_i(t) be the first listed representative whose Phi_i-distance from Phi_i(t) is at most delta. This map is Borel by Lemma 2 and the finiteness of the list. The two required inequalities follow from the max norm.

Replacing coordinates one at a time yields

    |H(r)-H(q(r))| <= sum_i M delta = n M delta.

Theorem 1 proves the two-sided capital bound. Since the normalized constant M is a feasible grid cover, C_Q(H) <= M. Letting delta decrease to zero proves full-domain equality with the supremum over all finite grids. For the additive estimate, -log(1-delta) <= 2delta, so (1-delta)^(-n) <= exp(2n delta). If 2n delta <= 1, convexity gives exp(2n delta)-1 <= (e-1)2n delta < 4n delta. Add n M delta. QED.

If M=0, H and F vanish identically and all claims hold with zero capital. The displayed cardinality bound is a safe upper bound; redundant coordinates or a smaller feature dimension may substantially reduce it. It is independent of the conditioning of any chosen tensor decomposition.

### 4. Finite positive certificates and complexity interpretation

For each chosen finite grid, finite-dimensional separation gives

    C_Q(H) = max_{q >= 0, V_Q(q) <= 1} sum_{r in Q} q(r)H(r),

where V_Q(q) is the maximum q-weighted normalized payoff over unit-capital read-once policies on that grid. Nonnegative separating vectors follow from free payoff disposal. The no-bet normalized policy pays one, so V_Q(q) >= sum q. The dual feasible set is compact; maximum is attained. This is the finite-grid duality already present in the predecessor, now combined with a quantitative all-arity Borel reduction.

For any budget b < C(F), Theorem 3 supplies a finite grid and nonnegative finitely supported q whose dual ratio strictly exceeds b. More quantitatively, if C(F)-b > epsilon and epsilon <= (5/2)M, select delta=min(1/(2n),epsilon/(5nM)) with a strict smaller value if needed. Then the selected grid witnesses infeasibility of b, and each coordinate grid has at most (1+2/delta)^(d_i+1) points. A product bound follows for the number of dual support points. This is a finite certificate-size guarantee depending on accuracy, arity and intrinsic section ranks.

The theorem does not claim a computable representative-selection algorithm for arbitrary Borel feature oracles. To turn it into an algorithm one must supply, or be able to find effectively, finite section nets and their Borel membership rules. For continuous compactly represented features or an explicit partition representation this requirement can be checked directly. Claiming a terminating algorithm from an unrestricted Borel oracle would be unjustified.

### 5. Finite separable rank in the original variables

Suppose F is a finite nonnegative Borel function with a finite separated representation

    F(x_1,...,x_n)=sum_{k=1}^R product_i A_{ik}(x_i),

where the factors are finite-valued Borel functions. Suppose also that the supremum c_* of its original-domain finite-grid covering costs is finite. Then the normalized H is bounded: a unit-capital normalized policy pays at most product_i(1+|r_i|) <= 2^n at every input, so singleton-grid feasibility gives H(r) <= 2^n c_*. Its coordinate section ranks are at most R. Thus Theorem 3 applies and proves

    C(F)=c_*.

It also provides Borel covers with capital arbitrarily close to c_*. This statement does not require the factors A_{ik} to be bounded: only the resulting normalized function must be bounded, and that follows from the stated finite-grid condition. It does not prove a cover attaining c_* in general arity. Binary attainment remains inherited from the stronger existing two-account rectification theorem.

### 6. Arbitrary-arity continuous-domain tensorization

**Corollary 4.** Let F_1,...,F_k be nonnegative Borel targets on disjoint blocks of arbitrary finite arities. Suppose each target has finite normalized section ranks and finite covering capital. Then

    C(product_j F_j) = product_j C(F_j),

even when the left-side policies interleave all blocks adaptively and use an arbitrary jointly Borel independent seed.

**Proof.** For each block choose a finite grid whose covering cost approaches its full-domain cost; this is permitted by Theorem 3. The finite-alphabet interleaving identity proved in Appendix B says that the product-grid covering cost is the product of the block-grid costs. Restricting any full-domain global cover to that product grid gives the required lower bound on its capital; take the limit in the finitely many block approximations. For the upper bound, concatenate independent randomized Borel block covers of capitals approaching the individual infima. Their expected terminal multipliers factor at each fixed input, so the concatenated expected payoff dominates the product target and the starting capital is the product of the block capitals. Let those capitals decrease to their infima. If a factor has zero capital, its target is identically zero by singleton bounds and the equality is immediate. QED.

Appendix B proves continuous-domain tensorization for arbitrary *binary precise blocks* and finite-alphabet tensorization for arbitrary block arities. Here the block arities are arbitrary on the original continuous unbounded input domains, under a precisely stated finite-section-rank hypothesis; precision itself is unnecessary. The new content is the quantitative Borel transfer theorem making this application possible. The finite-alphabet Bellman factorization remains explicitly credited.

### 7. A broader section-compactness variant

The proofs of Theorems 1 and 3 use finite dimensionality only to obtain Borel finite section nets with an explicit cardinality bound. Therefore the same equality and tensorization hold when each coordinate section image is totally bounded in supremum norm and the section map is Borel into that normed function space. The error is controlled by the corresponding covering numbers rather than (1+2/delta)^(d_i+1).

For example, a normalized target extending continuously to the compact cube [-1,1]^n has compact section images and continuous section maps, so it belongs to this class. This statement concerns the normalized payoff: continuity of F on the unbounded original domain alone is insufficient to ensure the needed behavior as r approaches 1. Arbitrary bounded Borel precise n-input functions need not have finite-rank or norm-precompact sections, so the unrestricted higher-arity Borel problem is not claimed solved.

### 8. Mathematical limitations

- No unrestricted sharp binary constant is claimed here.
- No optimal dimension exponential base is identified.
- No all-Borel higher-arity attainment is claimed.
- No arbitrary-Borel-oracle algorithm is claimed.
- Existing binary attainment, prior precision decompositions, the finite LP duality, and finite-alphabet interleaving theorem remain credited and unchanged.
- The theorem provides a specified all-arity extension and an explicit quantitative finite-witness guarantee.

### 9. Uniform finite-certificate size for the entire precise binary class

There is a useful specialization stronger than merely saying that each finite-rank target has some finite witnesses. Every finite-valued nonnegative Borel precise binary target has normalized form

    H(r,s)=1+r A(s)+s B(r),

with finite Borel A,B, by the inherited precision decomposition. Also 0<=H<=4. For coordinate r, the section embedding Phi(r)=(r,H(r,.)/4) lies in the affine subspace

    Phi(0) + span{ (1,A/4), (0,s/4) },

of dimension at most two. Because H(r,s) and H(0,s) both lie in [0,4], the translated image Phi(r)-Phi(0) has max norm at most one. The same statement holds for the other coordinate. Applying exactly the packing and Borel-quantizer proof of Theorem 3 in these translated two-dimensional spaces gives, for every 0< epsilon<=1, target-dependent finite coordinate sets with

    |Q_1|, |Q_2| <= floor((1+80/epsilon)^2),
    C_Q(H) <= C(F) <= C_Q(H)+epsilon.

Here delta=epsilon/40 satisfies delta<=1/4, and the previous additive estimate gives 5*n*M*delta=epsilon with n=2,M=4.

Thus every budget separated from the true capital by more than epsilon has a positive finite dual certificate using at most

    floor((1+80/epsilon)^2)^2

input pairs. The exponent and constant are upper bounds, not claimed optimal. This is uniform in the whole precise binary class, including arbitrarily discontinuous Borel axes. The actual grid depends on the target and on epsilon; it is fully consistent with the inherited impossibility of a predetermined countable universal test set. There is still no claim that a representative grid can be found from a black-box arbitrary Borel oracle by finitely many queries.


---

## Part 2. Exact finite-knot LP reduction and Borel attainment

### Exact finite-knot LP reduction and Borel attainment


### 1. The target class and conclusion

For each i=1,...,n, fix a finite ordered knot set Z_i in [-1,1] containing both endpoints -1 and 1. Let H:[-1,1]^n->[0,infinity) be continuous and separately affine in each coordinate on every rectangular cell of the product knot partition. Equivalently, H is the nonnegative multilinear interpolation of its finitely many vertex values. On finite original inputs define

    r_i=(x_i-1)/(x_i+1),
    F(x)=H(r)/product_i(1-r_i),   x_i in [0,infinity).

The resulting F is finite, nonnegative and Borel. Precision is not needed for the theorem.

Let C_Z(H) be the finite auxiliary read-once covering problem on product_i Z_i, using normalized multipliers 1+s r with |s|<=1 and allowing randomization and adaptive coordinate choice. Let C(F) be the original whole-domain capital with fractions in [0,1], jointly Borel policies and an independent seed.

**Theorem.**

    C(F)=C_Z(H),

and an optimal jointly Borel original strategy exists. The finite problem is an explicit finite linear program whose columns can be taken to be deterministic endpoint-stake policies (s in {-1,+1}). Rational knot and target data give a rational LP with its usual exact primal and dual certificates.

The interpolation of a general adaptive grid policy uses a finite initial mixture plus at most n independent Uniform[0,1] variables pre-sampled in the independent seed. This is finite-dimensional standard Borel randomness, not necessarily a finitely supported seed. If an optimal grid cover is a finite mixture of fixed-order policies, then the wealth-amount construction in Section 5 needs only that finite discrete initial seed and no further randomization. The parity-cap construction belongs to this latter class.

The endpoint r=1 is a virtual knot in the finite auxiliary model. The original policy acts only on finite x, hence r<1. Equality of capital with the endpoint-containing LP is proved by an approximation argument below; it is not obtained by treating infinity as an allowed original observation.

### 2. The finite LP

On a finite product grid, every deterministic policy has a finite table of next-coordinate choices and stakes, indexed by revealed ordered histories. Its terminal wealth vector is multi-affine in the finitely many stake entries of the table. Freeze the next-coordinate table and independently randomize each stake entry s between -1 and +1 with mean s. The resulting finite mixture of endpoint-stake tables has exactly the same average payoff vector. Future coordinate choices follow the frozen original table, not a recomputation from the new random wealth, which is a legal policy convention.

There are finitely many next-coordinate tables and finitely many endpoint assignments. Let P denote that finite set of policies, and let g_p(z) be the unit-capital terminal normalized wealth of p at vertex z. The capital is exactly the finite LP

    minimize sum_p a_p
    subject to a_p>=0 and sum_p a_p g_p(z)>=H(z) for every z.

The constant normalized payoff M=max_z H(z) is feasible at capital M, by using stake zero at every step; stake-zero payoff is itself a finite mixture of endpoint tables. Restricting to total mass at most M makes the feasible coefficient set compact, so an optimum exists. A zero optimum implies H=0 and the zero strategy is immediate. Otherwise the corresponding unit payoff vector can, by finite-dimensional convex reduction, be represented by at most N+1 deterministic policies, where N=product_i |Z_i|.

The finite dual is

    maximize sum_z q_z H(z)
    subject to q_z>=0 and sum_z q_z g_p(z)<=1 for every p.

The constant unit payoff belongs to the convex hull of policy columns, hence sum_z q_z<=1 on the dual feasible set. Thus the dual feasible set is compact and its maximum is attained. These finite LP facts are inherited tools; the new step is their exact use on the original continuous domain through Borel interpolation.

### 3. Exact Borel interpolation of an adaptive grid policy

For each coordinate let p_{i,z}(r) be its barycentric knot weights. Only the two knots enclosing r have nonzero weights (one at a knot), and

    sum_z p_{i,z}(r)=1,  sum_z z p_{i,z}(r)=r.

Fix a deterministic grid policy p and initial wealth c. Run its table on a simulated knot history. If its next unread coordinate is i and its next normalized stake is s, use that same i and s in the actual normalized experiment. After observing the actual r_i, choose the simulated knot z with probability

    K(z | r_i,s)
      = p_{i,z}(r_i)(1+s z)/(1+s r_i)                         (3.1)

when 1+s r_i>0. These are nonnegative probabilities summing to one. They are Borel functions of the actual observation and the simulated history. An independent pre-sampled uniform variable implements the finite inverse-CDF choice. Continue using the grid table at the enlarged simulated history.

If 1+s r_i=0, actual wealth becomes zero. Define future stakes to be zero in normalized coordinates and read the remaining coordinates in increasing label order; the terminal wealth stays zero. This is a legal explicit definition on the zero-wealth branch. The equality argument below still holds because

    sum_z p_{i,z}(r_i)(1+s z)=0,

with all summands nonnegative: every positive-probability simulated branch then has zero grid wealth as well.

For fixed actual input r, the wealth-weighted probability of a simulated transition satisfies

    (1+s r_i) K(z | r_i,s)=p_{i,z}(r_i)(1+s z).

Multiplying these identities along each nonzero branch and using the zero-wealth observation shows

    expected actual terminal normalized wealth
      = sum_{z in product Z_i} [product_i p_{i,z_i}(r_i)] g_p^c(z),

where g_p^c is the grid payoff from capital c. The adaptive observation order causes no extra factor: for every complete simulated vector z the grid policy determines one order/path, each coordinate is read exactly once, and the product of its barycentric probabilities is order independent. Thus the right side is independent-coordinate multilinear interpolation of the grid payoff.

Apply this construction to every component of the finite optimal grid mixture. Since their average grid payoff dominates H at every vertex, its interpolation dominates the interpolation of H, which is H itself on every cell. Transforming s back to theta=(1+s)/2 gives an optimal-capital original Borel cover. The coordinate transformation, finite-history tables, kernels (3.1), and zero-wealth definitions are all Borel. They jointly depend measurably on a finite-dimensional independent seed. This proves

    C(F)<=C_Z(H).

### 4. The endpoint-containing LP is a valid lower bound

The reverse inequality needs care because the original input domain has r<1. For small t>0, replace the knot 1 in each Z_i by 1-t, keeping every other knot fixed; choose t smaller than the last knot spacing to prevent collisions. Call the resulting actual-domain grids Z_i(t). All their inverse original inputs are finite.

Restriction of an arbitrary whole-domain cover of capital C gives

    C_{Z(t)}(H)<=C.

Conversely, take an optimal policy on Z(t) and simulate it on the virtual grid Z by mapping 1 to 1-t and leaving other knots unchanged. Dampen every normalized stake s to (1-t)s. For corresponding virtual z and actual-grid z' with |z-z'|<=t,

    1+(1-t)s z >= (1-t)(1+s z').

Multiplication along all n observations, including adaptive order, yields a cover of the simulated-grid target after multiplying initial capital by (1-t)^(-n). Let

    eta_t=max_{z in product Z_i}|H(z)-H(z'(t))|.

Continuity of H and finiteness of the vertex set imply eta_t->0. Adding normalized constant capital eta_t covers the virtual-grid target. Hence

    C_Z(H)<=(1-t)^(-n) C_{Z(t)}(H)+eta_t
           <=(1-t)^(-n)C+eta_t.

Let t decrease to zero, and then let C decrease to C(F). This proves C_Z(H)<=C(F). Together with the constructed upper bound it establishes equality and original-domain attainment.

In particular, every strictly insufficient original budget has a positive certificate on some finite grid Z(t) of actual finite inputs; one need not quote a virtual-infinity observation as a genuine certificate. The exact auxiliary LP itself may still use its convenient virtual endpoint.

### 5. Finite discrete seed when the observation order is fixed per component

Suppose a grid policy has a fixed order, and let h range over its simulated knot histories of length k. Let w_h be the grid wealth at h, and s_h its next grid stake. At an actual history in that fixed order define

    P_h=product_{j<=k} p_{i_j,z_j}(r_{i_j}),
    W_k=sum_h P_h w_h,
    B_k=sum_h P_h w_h s_h.

Use actual normalized stake B_k/W_k when W_k>0 and zero when W_k=0. Since |B_k|<=W_k the stake is legal. Moreover,

    W_k+B_k r_{i_(k+1)}
      =sum_{h,z} P_h p_{i_(k+1),z}(r_{i_(k+1)}) w_h(1+s_h z)
      =W_(k+1).

Thus one deterministic Borel strategy realizes the interpolation of the fixed-order grid policy's payoff, with no simulated-knot sampling. Zero wealth is safe because all P_h w_h are nonnegative and sum to zero there. A finite mixture of fixed-order grid policies therefore requires only its original finite discrete seed. This is the mechanism used for the parity-cap exact upper bound.

### 6. Scope

The theorem is an exact finite model reduction for a specified normalized piecewise-multiaffine payoff class, in every finite arity. Its grid includes a virtual compactification endpoint, but both the constructed policy and genuine lower witnesses use finite original observations. It covers nonmonotone payoffs and does not need precision.

It is not a reduction for arbitrary Borel precise n-input targets. It does not prove finite-supported-seed realization for general adaptive-order knot policies, does not supply an optimal worst-case dimension constant.


---

## Part 3. Exact all-dimensional parity-cap law

### Exact read-once capital of the n-input parity-cap family


### Theorem

For n>=1 and x_i>=0, define

    F_n(x_1,...,x_n)
      = 1 - product_i [1-min(x_i,2)] + product_i (x_i-2)_+.

This is a continuous nonnegative precise independent e-merger. In the original model of jointly Borel read-once fractional-betting policies, allowing independent randomization of the observation order, its exact covering capital is

    C(F_n) = (3n-1)/(n+1) = 3-4/(n+1).

The infimum is attained by a Borel strategy. For n=1 the target is x_1 and capital one is attained by betting everything. The n=2 case is the inherited capped binary target with capital 5/3. The general n theorem and its exact construction are established in this part.

### 1. Nonnegativity and precision

Each factor 1-min(x_i,2) lies in [-1,1], so their product is at most one. The first difference is therefore nonnegative, and the tail product is nonnegative. Continuity is immediate.

For any nonnegative mean-one random variable X,

    E[1-min(X,2)] = E[(X-2)_+],

because X=min(X,2)+(X-2)_+. The left variable is bounded and the right is integrable. Under independence, the expectations of the two products in F_n coincide. Both products are integrable: the bounded product is bounded, and the nonnegative tail product has expectation equal to the product of finite tail means. Thus E F_n=1 under every product of mean-one laws, including unbounded inputs.

### 2. A one-success payoff-sum bound

Let S_k be the k input vectors in {0,2}^k with exactly one coordinate equal to 2. For every deterministic adaptive read-once policy started from wealth w>=0,

    sum_{x in S_k} terminal_wealth(x) <= (k+1)w.                 (2.1)

The assertion includes arbitrary stake fractions in [0,1] and arbitrary choices of the next unread coordinate based on previous observations.

**Proof by induction.** For k=1, the only input is 2, and terminal wealth is at most 2w. For k>=2, let q in [0,w] be the first amount wagered. Exactly one vector in S_k has value 2 at the first chosen coordinate. On that vector, the first wealth becomes w+q and every later input is zero, so the terminal wealth is at most w+q. All k-1 other vectors give first input zero and share the same continuation policy and wealth w-q. Their remaining vectors constitute S_(k-1), up to relabeling. The induction hypothesis gives total continuation payoff at most k(w-q). Hence the full sum is at most

    (w+q)+k(w-q)=(k+1)w-(k-1)q <= (k+1)w.

This proves (2.1), and also the sharper first-wager form

    sum_{x in S_k} terminal_wealth(x)
        <= (k+1)w-(k-1)q,   k>=2.                              (2.2)

### 3. Global lower bound

Consider any legal randomized cover of F_n with initial capital C, and let K be the expected amount wagered on the first observation, averaging over its independent seed. First-coordinate selection and first stake can depend on that seed but not on the unseen inputs. All fixed-input payoffs are bounded by C product_i max(1,x_i), so the following finite-input averages are integrable.

On the diagonal input (T,...,T), T>=2, each multiplier after the first is at most T. Thus the average terminal payoff is at most

    T^(n-1)[C+(T-1)K].

The target there is

    F_n(T,...,T)=1-(-1)^n+(T-2)^n.

Divide the domination inequality by T^n and let T tend to infinity. The target quotient tends to one and the upper-bound quotient tends to K, proving

    K>=1.                                                      (3.1)

For n>=2, F_n equals 2 at every vector in S_n. Applying (2.2) to every deterministic seed and then averaging gives

    2n <= (n+1)C-(n-1)K <= (n+1)C-(n-1).

Therefore C>=(3n-1)/(n+1). For n=1, (3.1) and K<=C give C>=1 directly. The lower bound is over the full original adaptive randomized policy class, not a symmetric-policy restriction.

### 4. Compact normalized coordinates and exact knot values

Use r=(x-1)/(x+1) in D=[-1,1). With s=2theta-1, a one-step multiplier is

    1+theta(x-1) = (1+s r)/(1-r).

The normalized terminal target is H_n(r)=F_n(x(r)) product_i(1-r_i). Define on the compact interval [-1,1]

    b(r)=max(-2r,r-1),     d(r)=max(3r-1,0).

An exact algebraic calculation gives

    H_n(r)=product_i(1-r_i)-product_i b(r_i)+product_i d(r_i).   (4.1)

For r<=1/3, b(r)=-2r corresponds to (1-r)(1-x); for r>=1/3, b(r)=r-1 corresponds to (1-r)(-1). Also d(r)=(1-r)(x-2)_+ on D. Equation (4.1) extends H_n continuously to [-1,1]^n and makes it separately affine on every cell of the grid with knots

    Z={-1,1/3,1}.

The endpoint r=1 is only a normalized virtual knot; no infinite original input or bet is used by the final strategy. The knot values are:

1. H_n(1,...,1)=2^n.
2. H_n=0 at every knot vector containing both at least one 1 and at least one different knot.
3. On {-1,1/3}^n, with k coordinates equal to 1/3, H_n=0 if k is even and H_n=2^(n+1)/3^k if k is odd.

The last case is the normalized version of F_n=0 or 2 on original inputs {0,2}^n.

### 5. A capital-c strategy on the knot grid

Fix n>=2 and c=(3n-1)/(n+1). Choose a uniformly random permutation of the n coordinate labels before any input is seen. Follow that fixed observation order for the rest of the policy.

The first original fraction is 1/c, so the first original wager amount is one. Equivalently, the first normalized stake is s_0=2/c-1, which belongs to [-1,1].

If the first simulated normalized knot is 1, use normalized stake +1 on every remaining observation. At the all-1 vector the first normalized wealth is c+(2-c)=2; terminal wealth is therefore 2^n, exactly the target. Other knot vectors in this branch have nonnegative terminal wealth and target zero.

If the first knot is -1 or 1/3, use original stake fraction zero (normalized stake -1) on the intermediate observations. On the final observation, use original fraction one if the number of previously observed 1/3 knots is even, and original fraction zero if it is odd. Define the parity decision by counting 1/3 knots even on histories containing a later virtual knot 1; no special action is needed there since its target is zero. All normalized fractions remain in [-1,1].

It remains to check knot vectors in {-1,1/3}^n. Equivalently consider original {0,2}^n. If there are k odd twos, let I_first and I_last indicate whether the first and last inputs in the random order are two. After the first observation the original wealth is c-1+2I_first. The last multiplier is 1+I_last: if the last input is two, the preceding count is even and the final all-in bet doubles wealth; if the last is zero, the preceding count is odd and the final zero stake retains wealth. Therefore the average terminal original wealth is

    (c-1)(1+k/n) + 2k/n + 2k(k-1)/(n(n-1))
      = c(1+k/n)+k/n-1+2k(k-1)/(n(n-1)).                       (5.1)

For k=1 this equals two exactly. For all integer k>=1, every k-dependent coefficient is nonnegative and the expression is increasing, so it is at least two. For even k the target is zero and nonnegativity suffices. Multiplication by the fixed normalization product transfers this cover to H_n on the knot grid. The uniformly randomized permutation strategy consequently covers every knot value at capital c.

The use of first and last indicators requires only that their ordered pair is uniform among distinct coordinate labels; the full uniform permutation is one convenient legal implementation.

### 6. Exact interpolation of a finite-knot strategy

The following fixed-order construction eliminates all measurable-selection and boundary issues for the strategy in Section 5.

For each r in [-1,1], let p_z(r) be the continuous piecewise-affine barycentric weights on Z: if r lies between two successive knots, the weights on those two endpoints sum to one and have weighted mean r; the third weight is zero. At a knot, use its point mass. Thus

    sum_z p_z(r)=1,   sum_z z p_z(r)=r,   p_z(r)>=0.

Fix one permutation in the finite initial mixture, and regard its finite-knot stakes as a deterministic fixed-order table. For every simulated history h=(z_1,...,z_k), let w_h be the normalized wealth generated by that table from capital c; it is a fixed nonnegative number. At an actual history r_1,...,r_k in that order, define

    P_h(r_1,...,r_k)=product_{j<=k} p_{z_j}(r_j),
    W_k(r_1,...,r_k)=sum_h P_h w_h.

For the next normalized stake, let s_h be the knot policy's next stake at simulated history h, and define

    B_k=sum_h P_h w_h s_h,
    s_actual=B_k/W_k  if W_k>0, and s_actual=0 if W_k=0.

Because |s_h|<=1 and all weights are nonnegative, |B_k|<=W_k, so s_actual is legal. It is Borel: finite sums and products of piecewise-affine weights are continuous, and the ratio is taken only on the Borel positive-wealth set, with an explicit definition on its complement.

When the next actual input is r, the resulting wealth is

    W_k+B_k r
      = sum_h P_h w_h(1+s_h r)
      = sum_{h,z} P_h p_z(r) w_h(1+s_h z)
      = W_(k+1).

This identity also covers W_k=0: then every contributing nonnegative P_h w_h is zero, so B_k and W_(k+1) are zero. There is no division by zero, borrowing, or extra observation.

Induction proves that the final normalized wealth equals the independent barycentric interpolation of the fixed-order grid payoff. Averaging over the initial finite permutation seed gives the interpolation of the average grid payoff. Since that grid payoff dominates H_n at all knots and H_n is separately affine in each cell, its interpolation is exactly H_n. The resulting jointly Borel original strategy, with theta=(1+s_actual)/2, therefore dominates F_n everywhere at capital c.

This proves the upper bound with actual attainment and, combined with Section 3, the theorem. The construction uses only the finite original domain through r in [-1,1); the virtual endpoint 1 appears only in a finite table of numbers used to compute legal stakes.

### 7. Consequences and limits

For all n, the worst capital K_n over precise n-input mergers obeys

    K_n >= 3-4/(n+1).

The family is finite separable rank (a sum of three products), so the arbitrary-arity finite-section tensorization theorem in Part 1 also gives, for disjoint blocks of sizes n_1,...,n_k,

    C(product_j F_(n_j)) = product_j [3-4/(n_j+1)],

despite arbitrary adaptive interleaving across blocks. The exact interpolation proof independently gives the single-block upper bound and attainment; the finite-section theorem supplies the full-domain dual lower transfer for products.

This does not improve the best per-coordinate exponential lower base from binary cap blocks: the n=2 factor is 5/3, while this single-block capital stays below three. It does supply an exact, all-dimensional, explicitly attained nonmonotone family and a sharp structural lower-bound mechanism. It does not settle the unrestricted binary constant, the optimal K_n, or the unrestricted Borel higher-arity attainment question.


---

## Part 4. Explicit finite positive parity certificates

### Explicit finite positive certificates for the parity-cap family


Fix n>=2 and T>=2. For any generalized read-once payoff G of capital C and seed-average first wager K, the two inequalities proved in the parity-cap note are

    sum_(i=1)^n G(2e_i) <= (n+1)C-(n-1)K,
    G(T,...,T) <= T^(n-1)[C+(T-1)K].

Multiply the first by T^(n-1)(T-1), the second by n-1, and add. The K terms cancel. This gives the positive finite-point certificate

    T^(n-1)(T-1) sum_i G(2e_i) + (n-1)G(T,...,T)
       <= T^(n-1)((n+1)T-2) C.                         (C1)

All coefficients are positive. For F_n=1-product_i(1-min(x_i,2))+product_i(x_i-2)_+, the corresponding rigorous lower bound is

    L_n(T) = [2n T^(n-1)(T-1) + (n-1)((T-2)^n+1-(-1)^n)]
             / [T^(n-1)((n+1)T-2)].                    (C2)

With c_n=(3n-1)/(n+1),

    0 <= c_n-L_n(T) < 2n/T.                           (C3)

The first inequality follows from the explicit capital-c_n cover in the parity-cap theorem. For the upper bound, direct subtraction yields

    (c_n-L_n(T)) T^(n-1)((n+1)T-2)
      = (n-1)[T^n-(T-2)^n]
        + [2(n-1)^2/(n+1)]T^(n-1)
        -(n-1)(1-(-1)^n).

Use T^n-(T-2)^n<=2nT^(n-1), drop the final nonpositive term, and note

    (n+1)T-2 >= nT,
    (n-1)[n+(n-1)/(n+1)] < n^2.

These prove (C3). Hence a budget at least epsilon below c_n is separated by n+1 actual finite input vectors as soon as T>2n/epsilon. For rational T all coefficients and target evaluations are rational. The corresponding nonnegative finite measure divides the weights in (C1) by its right-side coefficient and has read-once betting norm at most one. It needs no infinite input or limiting numerical calculation.

This does not assert that the bound 2n/T or the witness cardinality is optimal. It turns the asymptotic lower argument into a fully explicit finite certificate family with a certified error bound.


---

## Part 5. Binary circulation and transport reduction

### A circulation model for binary precise-merger capital


### 1. What is inherited and what is proved here

The existing binary manuscript supplies the normalized two-order strategy representation, full-domain finite-witness equality for each finite nonnegative Borel precise binary merger, and finite linear-programming duality. The present note gives a second, exact dualization of the **worst-target** problem. It identifies that problem with completing a nonnegative matrix to have two conditional zero means, then with minimum-cost circulation on a directed four-partite graph. The resulting shortest-path metric has an explicit formula.

None of the reductions below proves the still-open unrestricted bound `C_* <= 5/3`. They isolate a concrete finite transport inequality equivalent to the universal sharp-constant question. Tests of particular completions must not be confused with the optimal completion.

### 2. Signed normalization

Write

\[
r=(x-1)/(x+1),\qquad s=(y-1)/(y+1),\qquad
H(r,s)=(1-r)(1-s)F(x,y).
\]

The finite original input quadrant maps to `[-1,1)^2`. Precision gives a representation

\[
H(r,s)=1+rA(s)+sB(r).                                      \tag{2.1}
\]

The functions `A,B` are bounded Borel. For example, the inherited atom bound gives
`0 <= H <= (1+|r|)(1+|s|) <= 4`. Fixing one nonzero value of `r` in (2.1) bounds `A`, and fixing one nonzero value of `s` bounds `B`. The usual gauge `A(s) -> A(s)+ks`, `B(r) -> B(r)-kr` does not change `H`.

A single original fractional wager transforms as

\[
(1-r)\{1+\theta(x-1)\}=1+(2\theta-1)r,
\]

so normalized stakes lie in `[-1,1]` and capital is unchanged. A two-order strategy is

\[
G(r,s)=l+ur+a(r)s+m+vs+b(s)r,
\quad l+m=c,
\]

\[
l,m\ge0,\quad |u|\le l,\quad |v|\le m,\quad
|a(r)|\le l+ur,\quad |b(s)|\le m+vs.                       \tag{2.2}
\]

#### Adding the missing positive endpoint

The functions `A,B` need not have limits at `1`. Nevertheless an extension preserving nonnegativity exists. Take sequences tending to `1` along which `A(s)` and `B(r)` converge separately, using boundedness. Define their endpoint values by those subsequential limits. Passing to the limit with the other variable fixed proves positivity on each new edge. Passing successively to the limits proves it at `(1,1)`. This extension is Borel and bounded.

The added endpoint only strengthens a covering requirement. For the converse universal comparison, every finite-grid nonnegative kernel of the form (2.1), on grids containing `-1,+1`, extends to the full closed square: interpolate `A` and `B` linearly between consecutive grid values. The resulting `H` is bilinear on every grid rectangle, hence is nonnegative there because its four corner values are nonnegative.

Transforming this interpolant back gives a continuous, finite-valued nonnegative precise merger on the original finite-input domain. Indeed the three terms of

\[
F(X,Y)=\tfrac14(1+X)(1+Y)
 \{1+r(X)A(s(Y))+s(Y)B(r(X))\}
\]

are integrable under independent mean-one inputs because `A,B` are bounded; the last two terms have zero expectation. A finite witness using the added endpoint `+1` is approximated from below by original-domain coordinates, using continuity of the interpolant and of the finite strategy norm. Thus closed-square finite-grid extremal ratios give exactly the same **supremum over all targets** as the original domain. No continuity of an arbitrary original Borel target is asserted.

### 3. Two exact finite programs

Let `I={r_i}` and `J={s_j}` be finite signed grids containing both endpoints, and let `q_ij >= 0`. Define

\[
Q=\sum_{ij}q_{ij},\quad R=\sum_{ij}r_iq_{ij},\quad
S=\sum_{ij}s_jq_{ij},
\]

\[
D_i=\sum_j s_jq_{ij},\qquad E_j=\sum_i r_iq_{ij},
\quad A_q=\sum_i|D_i|,\quad B_q=\sum_j|E_j|.
\]

Optimizing (2.2) over unit capital gives the directional betting norm

\[
\mathsf B(q)=\max\left\{
 Q+A_q+\left|R+\sum_i r_i|D_i|\right|,
 Q+B_q+\left|S+\sum_j s_j|E_j|\right|
\right\}.                                                \tag{3.1}
\]

For example the first order optimizes its last stake to get `|D_i|`; optimizing the first stake gives the absolute value in the first expression. The other order supplies the second expression. Mixtures cannot exceed their maximum and can attain it.

Now optimize the **target**, defining

\[
\mathsf P(q)=\max\left\{\sum_{ij}q_{ij}H_{ij}:
 H_{ij}=1+r_iA_j+s_jB_i\ge0\right\}.                      \tag{3.2}
\]

**Theorem 3.1 (simultaneously fair completion).**

\[
\mathsf P(q)=\min\left\{\sum_{ij}\mu_{ij}:
\mu\ge q,\quad
\sum_j s_j\mu_{ij}=0\ (\forall i),\quad
\sum_i r_i\mu_{ij}=0\ (\forall j)\right\}.               \tag{3.3}
\]

Both extrema exist.

**Proof.** The objective in (3.2) is
`Q + sum_j A_j E_j + sum_i B_i D_i`. Its inequalities are
`-r_i A_j-s_j B_i <= 1`, with the `A_j,B_i` free. The ordinary finite LP dual has multipliers `t_ij >= 0` satisfying

\[
\sum_i r_it_{ij}=-E_j,\qquad \sum_j s_jt_{ij}=-D_i,
\]

and objective `Q+sum t_ij`. Setting `mu=q+t` gives (3.3).

Feasibility of the completion can be seen directly: balance each row by adding its signed deficit at an endpoint column, then balance the columns at endpoint rows, and finally balance the equal residual endpoint-row moments by adding at endpoint columns. All steps use finitely many nonnegative amounts. The target program is feasible (`H=1`) and bounded: independent two-point zero-mean laws on the endpoint-enlarged grids place positive mass at every prescribed grid point, and their expectation of each `H` is one. Hence each `H_ij` has a finite upper bound. Standard finite LP duality and attainment apply; gauge nonuniqueness of `A,B` does not affect the compact attainable `H` set. ∎

Combining the inherited finite-witness theorem, (3.1), (3.2), and the endpoint argument gives

\[
C_* = \sup_{I,J,q\ne0}\frac{\mathsf P(q)}{\mathsf B(q)}.   \tag{3.4}
\]

The ratio is one when `q` already has both conditional means zero. It is the extra price of imposing both conditional fairness constraints, relative to the best one-order betting norm.

### 4. Four-partite directed circulation

First suppose neither grid contains zero. Use a row vertex `R_i` of weight
`p_i=1/|r_i|`, and a column vertex `C_j` of weight `p_j=1/|s_j|`. Every weight is at least one. Direct an edge

- `R_i -> C_j` if `r_i s_j > 0`;
- `C_j -> R_i` if `r_i s_j < 0`.

All edges have cost per unit flow `p_i p_j`. The groups have cyclic order

\[
R_+\longrightarrow C_+\longrightarrow R_-\longrightarrow
C_-\longrightarrow R_+ .                                \tag{4.1}
\]

Put flow `z_ij=|r_i s_j| q_ij` on its directed edge. Its cost is exactly `Q`. Write `b_v` for outflow minus inflow. Direct calculation gives

\[
b_{R_i}=r_iD_i,\qquad b_{C_j}=-s_jE_j.                    \tag{4.2}
\]

The two fairness conditions on `mu` are exactly zero divergence of its associated nonnegative flow. Therefore (3.3) becomes a minimum-cost circulation completion.

For a zero-sum vector `b` on these vertices let `T(b)` be the minimum cost of a nonnegative flow whose divergence is `b`. The graph is strongly connected, so `T(b)` is finite; its minimum exists by finite LP theory. Equation (4.2) yields the exact identity

\[
\mathsf P(q)=Q+T(-b).                                    \tag{4.3}
\]

Define, entirely from the divergence,

\[
V_R(b)=\sum_R p_R|b_R|
 +\left| -\sum_C \operatorname{sgn}(s_C)p_Cb_C
          +\sum_R\operatorname{sgn}(r_R)|b_R|\right|,
\]

\[
V_C(b)=\sum_C p_C|b_C|
 +\left| \sum_R\operatorname{sgn}(r_R)p_Rb_R
          +\sum_C\operatorname{sgn}(s_C)|b_C|\right|,
\qquad V(b)=\max(V_R(b),V_C(b)).                          \tag{4.4}
\]

Substitution into (3.1) gives

\[
\mathsf B(q)=Q+V(b).                                    \tag{4.5}
\]

**Theorem 4.1 (minimum-flow reduction).** For fixed vertex set and divergence `b`, the largest ratio in (3.4) is obtained by a minimum-cost original flow, and equals

\[
\frac{T(b)+T(-b)}{T(b)+V(b)}.                            \tag{4.6}
\]

For `b=0` its nonzero-flow ratio is one; the displayed `0/0` is not used.

**Proof.** A unit-capital normalized strategy is one of the nonnegative targets in (3.2), so `P(q)>=B(q)`. By (4.3)–(4.5), `T(-b)>=V(b)`. For fixed `b`, the function
`(Q+T(-b))/(Q+V(b))` is consequently nonincreasing in `Q`. Every original flow with this divergence has `Q>=T(b)`, and a minimum-cost flow attains equality. Such a flow maps back to a nonnegative `q` by dividing its edge flow by `|r_i s_j|`. This proves the claim. ∎

Thus the sharp `5/3` conjecture is equivalent to the finite transport inequality

\[
3T(-b)-2T(b)\le5V(b)                                   \tag{4.7}
\]

on every such finite graph. The reverse choice of `b` must also be included. The note does not prove (4.7).

#### Zero coordinates

Zero coordinates must not be silently divided out. For a fixed `q`, decompose it into: its nonzero-by-nonzero part; the zero row away from the zero column; the zero column away from the zero row; and its possible origin atom. The zero row's moment can be cancelled at cost exactly `|D_0|`, independently of every nonzero column constraint, because its row coordinate is zero. Similarly the zero column costs exactly `|E_0|`. Accordingly

\[
P(q)=P(q^{\times})+Q_{\mathrm{zero}}+|D_0|+|E_0|.         \tag{4.8}
\]

There is no corresponding additive formula for `B(q)`: zero-row or zero-column moments can cancel a root absolute-value term in (3.1). In particular one must not claim without proof that deleting zeros improves the ratio.

For the **universal supremum** in (3.4), zero-free grids nevertheless suffice. Given any finite-grid optimal target, take the continuous piecewise-linear extension of `A,B` from Section 2 and perturb any zero grid coordinate to a small distinct nonzero coordinate. The target expectation and (3.1) converge to their original values. The perturbed worst-target value is at least the value of this particular interpolated target. Thus each ratio with zero coordinates is approached from zero-free grids. This limiting argument, not an additive cancellation assertion, justifies using (4.6) to represent the universal constant.

### 5. Exact directed shortest-path metric

Every group in (4.1) contains its endpoint vertex of weight one. For vertices `u,v` of weights `p,q`, let `d` be the forward difference of their group labels modulo four. The directed shortest-path distance is

\[
\operatorname{dist}(u,v)=
\begin{cases}
0,&u=v,\\
p+q+2,&d=0,\ u\ne v,\\
\min(pq,p+q+3),&d=1,\\
p+q,&d=2,\\
p+q+1,&d=3.
\end{cases}                                             \tag{5.1}
\]

**Proof.** A path with at least two edges and `L` edges has cost at least `p+q+L-2`: its first and last edge costs are at least `p,q`, and each remaining edge costs at least one. The minimum possible lengths are determined modulo four by (4.1). These lower bounds are attained by using weight-one endpoint vertices internally. For adjacent groups the direct edge has cost `pq`; the next possible length is five, with cost `p+q+3`. Longer walks add at least four. If an endpoint coincides with an internal weight-one vertex, the displayed walk is still a valid walk, and removing repeated cycles cannot improve on the smaller direct alternative. The same-vertex case has the zero-length path. This proves every case. ∎

Consequently `T(b)` is an ordinary finite transportation cost: positive entries of `b` are supplies, negative entries are demands, and the cost matrix is (5.1). Decompose any flow into source-to-sink paths and nonnegative cycles; discarding cycles and replacing paths by shortest paths proves one inequality. Routing a transportation plan along shortest paths proves the other.

The cap-two extremal geometry contains reciprocal weights `p=q=3`. At precisely this pair,
`pq=p+q+3=9`. This equality is an explanatory observation about the known extremizer, not a proof that it is universally extremal.

### 6. A failed completion and an exact counterexample to its proposed bound

A tempting constructive upper bound first balances every row at endpoint columns, then every column at endpoint rows, and finally the equal endpoint-row residuals. Define

\[
E'_s=\sum_r r q^{\mathrm{row-balanced}}(r,s),
\quad M_R=Q+\sum_r|D_r|+\sum_s|E'_s|
                   +\left|\sum_s s|E'_s|\right|,
\]

and define `M_C` by exchanging rows and columns. These are valid completion masses. Their minimum does **not** satisfy the conjectured `5 B/3` bound.

Take four atoms

| `(r,s)` | `q` |
|---|---:|
| `(-1,1)` | `1/40` |
| `(-4/5,-1)` | `1/4` |
| `(1,-1)` | `1/5` |
| `(1,4/5)` | `1/4` |

Direct rational substitution gives `Q=29/40`, `B(q)=1`, and

\[
M_R=M_C=19/10>5/3.
\]

The **optimal** completion is much smaller. Add mass `5/16` at `(-4/5,4/5)` and mass `1/40` at each of `(-1,-1)`, `(1,-1)`, `(1,1)`. This gives a fair completion of mass `89/80`.

It is optimal. In the flow coordinates, the only two imbalance supplies are `1/5` and `1/40`, and the only two demands have those same sizes. The uncrossed completion routes `1/5` along a direct edge of cost `25/16` and `1/40` along a distance-three path of cost `3`; its additional cost is `31/80`. Cross-routing one unit would instead add

\[
17/4+17/4-25/16-3=63/16>0
\]

to the transport objective, by (5.1). Hence `P(q)=89/80`. This example refutes the **proposed construction inequality**, while remaining fully consistent with `C_* = 5/3`.

### 7. Scope of computational evidence

The adjacent scripts use floating-point linear programming to explore finite instances. The numerical searches consistently reached `5/3`, but their finite outcomes are not a proof of (4.7), a global optimum certificate. The exact four-atom counterexample above has a separate rational derivation. All original proved binary results and the unrestricted gap `[5/3,2]` remain intact.


---

## Part 6. Obstruction to one-control-at-a-time Borel repair

### Why the binary sequential Borel repair does not induct directly


### Exact three-input obstruction to repairing one control while fixing the rest

Use the normalized signed domain D=[-1,1), with one-step multipliers 1+s r, |s|<=1. Let h:D->[−1,1] be any non-Borel function. Consider two accounts of initial capital 1/2 each.

Account A reads coordinates 2 and 3 with normalized stakes zero, then reads coordinate 1 with normalized stake s_A(r_2,r_3)=r_2 h(r_3).

Account B reads coordinates 1 and 3 with normalized stakes zero, then reads coordinate 2 with normalized stake s_B(r_1,r_3)=−r_1 h(r_3).

Their last wager amounts are

    U_1(r_2,r_3) = (1/2) r_2 h(r_3),
    U_2(r_1,r_3) = −(1/2) r_1 h(r_3).

All pointwise wealth constraints hold because |r_i|<=1 and |h|<=1. The total terminal normalized payoff is

    1+r_1 U_1(r_2,r_3)+r_2 U_2(r_1,r_3)=1.

Thus this is a pointwise-defined feasible but nonmeasurable representation of the Borel target H=1. It is exactly the kind of representation that unrestricted product compactness can supply before measurability is repaired.

Hold account B fixed and try to replace only U_1 by a Borel function U_1' while keeping the roots and all other controls unchanged. Global domination of H=1 would require

    r_1 [U_1'(r_2,r_3)−(1/2)r_2h(r_3)] >= 0

for every r_1 in D and every r_2,r_3 in D. Taking one positive and one negative r_1 forces

    U_1'(r_2,r_3)=(1/2)r_2h(r_3)

everywhere. At the fixed nonzero r_2=1/2 this is a non-Borel function of r_3. Therefore the requested Borel replacement does not exist. The same argument holds with the roles exchanged.

Jointly setting U_1=U_2=0 is a valid Borel realization of the same target and capital. The example therefore **does not disprove** higher-arity Borel attainment. It disproves the simple one-control-at-a-time repair induction: overlapping observed histories permit nonmeasurable cancellations that cannot be removed by holding the other last-wager functions fixed.

The binary proof avoids this precise issue because its two second-stage controls have disjoint one-variable arguments. A higher-arity proof needs a simultaneous gauge-removal or another construction. It cannot invoke an analytic sandwich on a residual involving the non-Borel frozen h.

### Relation to inspected selection theory

Eugenio Clerico, *Borel selection of dominating hyperplanes*, arXiv:2603.19973v2 (3 June 2026), Theorem 1, assumes an upper-semi-analytic parameterized function before selecting finite-dimensional dominating hyperplanes. Its analytic sandwich lemma has the corresponding upper/lower semi-analytic endpoint hypotheses. The comparison uses the hypotheses of the cited primary theorem and its proof. That result does not license applying the lemma to the displayed non-Borel residual. The one-dimensional sandwich itself is credited prior work, not a new contribution here.

### Current status

The quantitative finite-section theorem in Part 1 uses finite Borel quantizers and avoids this obstruction. General Borel precise n-input payoffs can contain arbitrary joint Borel kernels of n−1 variables and need not have finite coordinate-section rank or compact section images. An all-Borel extension and higher-arity optimal attainment remain unproved here.


---

## Part 7. Uniform twelve-atom witnesses and semialgebraic exact capital

### Twelve-atom strict certificates for precise binary e-mergers


This note uses the signed strategy norm and circulation notation of Part 5. It proves a uniform support bound for **strict** capital obstructions. It does not prove the unrestricted worst constant is `5/3`, does not claim that an optimal dual measure always has finite support, and does not provide a predetermined set of witness coordinates.

### 1. Main statement

Let `F` be any finite-valued nonnegative Borel precise merger of two independent mean-one nonnegative inputs. Let `C(F)` be the least capital of a Borel read-once fractional-betting cover, allowing measurable randomization of reading order, exactly as in the inherited manuscript. For a finite nonnegative atomic measure `q` on actual finite nonnegative input pairs, write `B(q)` for the supremum of its integral against all unit-capital strategies; this is the explicit four-term normalizer of the inherited binary duality theorem.

**Theorem 1.1 (uniform strict-witness bound).**

\[
C(F)=\sup_{\substack{q\ge0\text{ atomic},\ |\operatorname{supp}q|\le12\\
                         B(q)\le1}}
                         \int F\,dq.                     \tag{1.1}
\]

In particular, for every `M< C(F)` there is a certificate with at most twelve input pairs, all having **finite actual original-domain coordinates**, such that `B(q)<=1` and `integral F dq>M`.

The certificate can moreover be chosen with at most twelve distinct row and column coordinate values **counted together** (a row coordinate and a column coordinate count separately even if numerically equal). These bounds are sufficient bounds; their optimality is not asserted.

The theorem is compatible with the prior countable-grid blindness result. The at most twelve coordinates are chosen using `F`, not from a universal predetermined countable set. It is also compatible with an optimum that is approached only by witnesses whose coordinates diverge.

### 2. Signed finite-grid algebra

The signed variables are `r=(x-1)/(x+1)` and `s=(y-1)/(y+1)`. Set

\[
H(r,s)=(1-r)(1-s)F(x,y)=1+rA(s)+sB(r).                    \tag{2.1}
\]

Here `A,B` are bounded Borel functions. A normalized unit-capital two-order strategy has the inherited form

\[
l+ur+a(r)s+m+vs+b(s)r,
\quad l+m=1,
\quad |u|\le l,\ |v|\le m,
\quad |a(r)|\le l+ur,
\quad |b(s)|\le m+vs.
\]

For a nonnegative matrix `q` on finite signed grids define

\[
Q=\sum q_{ij},\quad R=\sum r_iq_{ij},\quad S=\sum s_jq_{ij},
\quad D_i=\sum_j s_jq_{ij},\quad E_j=\sum_i r_iq_{ij},
\]

\[
A_q=\sum_i|D_i|,\quad B_q=\sum_j|E_j|,
\quad X_q=\sum_i r_i|D_i|,\quad Y_q=\sum_j s_j|E_j|.
\]

The strategy norm is

\[
\mathsf B(q)=\max\{K_1(q),K_2(q),K_3(q),K_4(q)\},        \tag{2.2}
\]

\[
K_1=Q+A_q+R+X_q,\quad K_2=Q+A_q-R-X_q,
\]

\[
K_3=Q+B_q+S+Y_q,\quad K_4=Q+B_q-S-Y_q.                 \tag{2.3}
\]

In particular `B(q)>=Q`; if `B(q)<=1` then the total mass of `q` is at most one.

All finite-grid lemmas below hold for an arbitrary matrix of the form
`H_ij=1+r_i A_j+s_j B_i` with finite coefficients. They do **not** require this auxiliary matrix to be nonnegative. This observation is used only in the zero-coordinate approximation; the target `F` in Theorem 1.1 remains nonnegative and precise throughout.

### 3. Compression when no signed coordinate is zero

Assume the finite row and column grids contain both endpoints `-1,+1` and contain no zero. Construct the four-partite graph of Part 5: each row or column vertex has weight `1/|coordinate|`; edges have product costs and are directed cyclically

\[
R_+\to C_+\to R_-\to C_-\to R_+.
\]

An atom `q_ij` becomes flow `z_ij=|r_i s_j|q_ij`. The cost of this flow is `Q`. Its divergence (outflow minus inflow) is

\[
d_{R_i}=r_iD_i,\qquad d_{C_j}=-s_jE_j.                  \tag{3.1}
\]

Define a potential

\[
\pi_{R_i}=B_i/r_i,\qquad \pi_{C_j}=-A_j/s_j.
\]

Direct substitution gives

\[
\sum_{ij}q_{ij}H_{ij}=Q+\sum_v\pi_v d_v.               \tag{3.2}
\]

Furthermore, (2.2) becomes

\[
\mathsf B(q)=Q+V(d),                                   \tag{3.3}
\]

where `V` is the explicit function of divergence in (4.4) of Part 5. It is nonnegative and depends only on `d`, not on the particular flow realizing it.

**Lemma 3.1.** If a finite-grid `q` has

\[
\frac{\sum qH}{\mathsf B(q)}>1,
\]

then it can be replaced by a normalized `q'` with `B(q')<=1`, no smaller objective ratio, at most twelve atoms, and at most twelve row-plus-column vertices.

**Proof, minimum-cost replacement.** Put `L=sum pi_v d_v`. The assumed ratio implies `L>V(d)`. For fixed divergence the function

\[
u\longmapsto\frac{u+L}{u+V(d)}
\]

is nonincreasing for `u>=0` wherever its denominator is positive, since its derivative is `(V(d)-L)/(u+V(d))^2<0`. Replace the original flow by a minimum-cost flow with the same divergence. This weakly decreases `Q` and therefore weakly increases the target-to-strategy ratio. The divergence is nonzero, since otherwise `L=V=0` and the ratio was one.

**Shortest-path form.** Every minimum-cost flow can be decomposed into paths from positive-divergence vertices to negative-divergence vertices and cycles. All edge costs are positive, so cycles may be discarded. Each path may be replaced by a shortest path with the same endpoints. The resulting flow still has the same divergence and minimum cost.

There is one weight-one hub in each group, coming from the four endpoint coordinates. The exact distance formula proved in Part 5 is

\[
\operatorname{dist}(u,v)=
\begin{cases}
p+q+2,&\text{same group, distinct vertices},\\
\min(pq,p+q+3),&\text{next group},\\
p+q,&\text{two groups forward},\\
p+q+1,&\text{three groups forward}.
\end{cases}
\]

Every distance can be attained either by a direct edge, or by a path whose internal vertices are only those four hubs, using at most five edges.

**The four-constraint packing problem.** Fix the disjoint sets `P={v:d_v>0}` and `N={v:d_v<0}`. For every ordered pair `(u,v)` in `P x N`, choose one such canonical shortest path. Use a nonnegative variable `lambda_uv` for its flow amount. For every nonnegative choice of these variables, the resulting divergence is nonnegative on `P`, nonpositive on `N`, and zero outside `P union N`. In particular, the absolute divergence at every vertex is a fixed linear function of the `lambda` variables. Therefore all four quantities `K_1,...,K_4` in (2.3) are linear functions of `lambda`, and so is the target objective in (3.2).

Maximize that target objective subject only to

\[
K_k(\lambda)\le1\quad(k=1,2,3,4),\qquad\lambda\ge0.     \tag{3.4}
\]

The normalized minimum-cost flow just constructed is feasible in (3.4). The feasible set is compact: `Q(lambda)<=B(lambda)<=1`, and `Q` is the sum of the positive path costs times their nonnegative amounts. Consequently a linear objective has an extreme-point optimum. A polytope defined by four inequalities and nonnegative variables has an extreme point with at most four positive variables. For completeness, if more than four coordinates of an extreme point were positive, their columns in the at most four active inequality rows would be linearly dependent. A sufficiently small perturbation in both signs along a dependence would preserve the active equalities, preserve nonnegativity, and preserve the strict inactive inequalities, contradicting extremality.

The chosen optimum uses at most four canonical shortest paths and has objective at least the original ratio. It is not necessary that each path separately maximize its ratio, and no interchange of a minimax order is used.

**Counting actual atoms.** Each canonical path has at most two edges that are not edges between hubs: an initial edge out of its source and a final edge into its sink. A direct one-edge path has at most one such edge. All hub-to-hub edges lie on the same directed four-cycle, so their union has at most four edges. The union of four paths therefore has at most `2*4+4=12` distinct edges, hence at most twelve nonzero atoms after mapping flow back to `q`.

Their vertices comprise at most eight source/sink vertices and the four hubs, hence at most twelve distinct row and column vertices counted together. Some may coincide and only reduce this count. This proves the lemma. ∎

### 4. Zero signed coordinates: a finite-label limit

The previous proof divided by coordinates, so a separate argument is required when a row or column coordinate is zero. No continuity of the original Borel target is used here.

Fix a finite endpoint-enlarged grid and fixed coefficients `A_j,B_i`. Give every row and column its own fixed label. Replace any zero row coordinate by a nonzero `epsilon` and any zero column coordinate by a nonzero `eta`, choosing these small enough to avoid every other coordinate on the respective finite grid. Keep the coefficient values `A_j,B_i` attached to their original labels. Form the **auxiliary matrix**

\[
H^{\epsilon,\eta}_{ij}
  =1+r_i^{\epsilon}A_j+s_j^{\eta}B_i.                   \tag{4.1}
\]

This matrix is not claimed to equal `F` evaluated at changed inputs, and it need not be nonnegative. Lemma 3.1 was deliberately proved without needing that property. Its entries and all four strategy-norm expressions converge to the original finite labeled data as `epsilon,eta -> 0`.

Take any original finite `q` with normalized objective strictly greater than one. For sufficiently small perturbations its ratio remains greater than one and tends to its original ratio. Apply Lemma 3.1 to each perturbed matrix to obtain `q^{epsilon,eta}` with norm at most one, at most twelve atoms and twelve total coordinate vertices, and objective no smaller than the corresponding original perturbed ratio.

The total mass of every such `q^{epsilon,eta}` is at most one. These are arrays on the same finite label set, so a subsequence converges entrywise. There are only finitely many possible supports; pass to a subsequence with a common support of size at most twelve and a common collection of at most twelve vertices. The limiting array `q^*`, restored to the original labels and coordinates, still has those bounds. Continuity of the finite sums, absolute values and maximum in (2.2) gives `B(q^*)<=1`, while continuity of (4.1) gives an objective at least the original ratio.

Thus Lemma 3.1, with a strict starting ratio greater than one, also holds on finite grids containing zero. This is compactness of finite labeled arrays and algebraic continuity of their coefficients, not a continuity assumption on `F`.

### 5. Returning to the actual Borel original domain

The inherited pointwise atom bound makes `A,B` bounded in (2.1). Choose sequences `r_n,s_n -> 1` along which respectively `B(r_n)` and `A(s_n)` converge. Define `B(1)` and `A(1)` by these limits. For each fixed other input, limits preserve `H>=0`; successive limits also preserve positivity at `(1,1)`. This is the endpoint extension proved in Part 5.

By the inherited binary finite-witness theorem, for any `M< C(F)` with `M>=1` there is a finite signed-domain witness whose ratio is greater than `M`, hence greater than one. Enlarge its finite grids by `-1,+1` and retain the actual coefficient values at old coordinates and the chosen limits at the new positive endpoints. Sections 3–4 compress the witness to at most twelve atoms on this enlarged finite grid, with normalized objective still strictly greater than `M`.

It may use the artificial positive endpoints. Replace each positive endpoint row by `r_n` and each positive endpoint column by `s_n`, taking them beyond every other coordinate in the finite support. All target values on this **finite collection** converge to the extended target values:

\[
1+r_n A(s_j)+s_j B(r_n)\to1+A(s_j)+s_jB(1),
\]

and similarly for a changed column; at a changed row and column both bounded coefficient limits apply in (2.1). All strategy norms converge by (2.2). Divide all weights by the larger of one and the perturbed norm, so the normalized budget remains at most one. For all sufficiently large `n`, the strict objective gap above `M` survives.

The new coordinates lie in `[-1,1)`, including any restored zero labels, and therefore correspond to finite actual original inputs. Replacing coordinate labels by these finite values does not increase support size or the number of vertices.

Finally map the normalized atomic measure to the original one. An atom of normalized weight `q` at `(r,s)` becomes original weight

\[
q(1-r)(1-s)
\]

at `((1+r)/(1-r),(1+s)/(1-s))`. Target integrals and strategy norms are unchanged, because every normalized payoff is its original payoff times `(1-r)(1-s)`. Both factors are positive on the actual domain. Thus all atoms remain legal nonnegative finite weights.

If `M<1`, the original single point `(1,1)` gives a witness: `F(1,1)=1`, and every capital-one strategy has value one there. Since `C(F)>=1`, this also ensures that the sparse supremum in (1.1) is at least one. Every sparse witness is a valid ordinary witness, so the reverse inequality in (1.1) is inherited from weak duality. This completes the proof of Theorem 1.1. ∎

### 6. Effective consequence for semialgebraic inputs

**Corollary 6.1.** Suppose `F` is specified by a finite semialgebraic description over the real algebraic numbers and is known to satisfy the hypotheses of Theorem 1.1. Then its exact capital is a real algebraic number and can be determined by real-closed-field quantifier elimination. For every algebraic `M< C(F)`, a certificate using at most twelve algebraic input pairs and algebraic nonnegative weights can be obtained by the same method.

**Proof.** Formula (1.1) expresses `C(F)>M` by existence of twelve labeled atoms (zero weights permit padding), nonnegative weights, the inequality `B(q)<=1`, and `sum q F>M`. This is a finite first-order semialgebraic formula. Row/column coincidences cause no difficulty: there are finitely many equality-pattern partitions of the twelve atom labels; on each pattern the row and column moment sums in the inherited four-term norm are fixed finite polynomial expressions followed by positive-part and maximum operations, all semialgebraic. The graph of `F` can be introduced by its defining formula at each atom. Thus real-closed-field elimination determines the strict lower cut of `C(F)`. Since `1<=C(F)<=2`, its unique boundary is an algebraic number over the coefficient field and can be represented by a defining polynomial and isolating data. Nonempty existential semialgebraic sets over the real algebraic numbers have real-algebraic points, giving the requested strict witnesses. ∎

For a semialgebraic parameter family of such mergers, the graph of the capital function is semialgebraic as well, by the same uniform formula and elimination. This is an exact decidability and finite-certificate consequence, not a polynomial-time claim. It neither constructs an optimal policy from a Borel oracle nor gives an effective procedure for arbitrary non-representable Borel functions. Standard quantifier elimination and algebraic-point facts are established tools; the new input to this corollary is the uniform twelve-atom reduction.


---

## Part 8. Bounded-breakpoint reduction and algebraicity of the universal constant

### A bounded-breakpoint reduction of the unrestricted binary constant


### 1. Universal class reduction

Let `C_*` be the supremum of read-once covering capital over all finite-valued nonnegative Borel precise binary e-mergers. Let `P_8` be the subclass of continuous precise mergers whose two original-coordinate axis profiles are continuous piecewise-affine functions with at most **eight finite interior breakpoints in total across both profiles**. The axes identity then makes their full payoff piecewise bilinear on the resulting rectangles. The final unbounded axis segment is allowed to be affine.

**Theorem 1.**

\[
C_* = \sup_{F\in P_8} C(F).                             \tag{1.1}
\]

This is a reduction of the supremum, not a claim that the unrestricted supremum is attained by one such function.

**Proof.** Given any original Borel precise target and any strict budget below its capital but at least one, use the construction in Part 7. In its closed signed-grid stage, the sparse witness uses at most four shortest paths. All internal vertices belong to the four endpoint hubs, and the paths have at most eight additional source/sink vertices. Retain those vertices and all four hubs, even if a hub carries no final witness mass. Their row and column grids therefore have total size at most twelve. The zero-coordinate finite-label limit preserves this same count by taking a subsequence with a fixed source/sink label set.

Restrict the actual bounded signed coefficients `A,B` to these grids, using the already chosen endpoint subsequential values. Interpolate each coefficient linearly between its grid points. The kernel

\[
\widetilde H(r,s)=1+r\widetilde A(s)+s\widetilde B(r)
\]

is bilinear on each grid rectangle. It is nonnegative at every corner because these are values of the original nonnegative extended target, and hence is nonnegative throughout each rectangle. It is continuous on the closed square. It retains all target values in the sparse witness. Approximate any artificial `+1` witness coordinates from the original domain; continuity of this particular interpolant preserves the strict witness margin.

The transformed original target is a continuous precise merger, as follows either from the inherited axes identity or directly by independence in the bounded-coefficient signed formula. Its axis profiles are affine on the original-coordinate intervals corresponding to each signed interval. For example, on a segment where `B(r)=b_0+b_1r`,

\[
\widetilde F(x,0)
 =\frac{x+1}{4}\{1+rA(-1)-B(r)\}
\]

is affine in `x`, because `(x+1)r=x-1`. The second axis is analogous. The signed endpoint `-1` corresponds to the original endpoint zero; `+1` corresponds to the last unbounded interval, not to a finite breakpoint. The remaining at most eight signed grid points give at most eight finite interior breakpoints in total. Thus the new target belongs to `P_8` and still has capital greater than the prescribed strict budget.

The reverse supremum inequality is immediate because `P_8` is a subclass of the original Borel precise class. Budgets below one are immaterial because every precise target has capital at least one. Taking arbitrarily close strict budgets proves (1.1). ∎

### 2. Finite semialgebraic characterization

**Theorem 2.** The unrestricted constant `C_*` is a real algebraic number. A finite algorithm based on real-closed-field quantifier elimination determines it exactly in principle. No polynomial or practical runtime bound is claimed, and the present note does not execute that elimination or identify the number beyond the inherited interval `[5/3,2]`.

**Proof.** There are finitely many pairs `(m,n)` with `m,n>=2` and `m+n<=12`. For each pair introduce ordered signed coordinate variables

\[
-1=r_1< r_2<\cdots< r_m=1,
\quad -1=s_1< s_2<\cdots< s_n=1,
\]

and finite real coefficients `A_j,B_i`. Impose the finitely many inequalities

\[
1+r_iA_j+s_jB_i\ge0\qquad(1\le i\le m,\ 1\le j\le n).
\]

They guarantee a globally nonnegative continuous interpolated precise target, by Theorem 1's proof. Introduce a nonnegative witness matrix `q` on the grid, require at most twelve of its entries to be nonzero, and impose the explicit strategy-normalizer bound `B(q)<=1`. The support bound is a finite disjunction over possible supports. Absolute values and the four maximum terms are semialgebraic.

For every real number `t`, the assertion that one of these finite systems satisfies

\[
\sum_{ij}q_{ij}\{1+r_iA_j+s_jB_i\}>t                  \tag{2.1}
\]

is a first-order formula with rational coefficients, interpreted in the real field. For `t>=1`, it is equivalent to `C_*>t`: necessity follows from the sparse fixed-target construction, and sufficiency follows from the interpolated genuine precise target and endpoint witness approximation. For `t<1`, both assertions are true, using the constant-one target and a unit witness, or simply treating this range separately. Thus the strict lower cut of `C_*` is semialgebraic over the rationals.

The inherited universal finite bound gives `1<=C_*<=2`. A finite endpoint of a one-dimensional semialgebraic set defined over the rationals is real algebraic. Quantifier elimination produces its exact defining polynomial and isolating information. This proves the theorem. ∎

The content is a finite-dimensional reduction of an originally arbitrary-Borel, unbounded-domain, adaptive-order extremal problem. Quantifier elimination is a standard logical tool, not a newly invented algorithm. The conclusion must not be reported as a calculation of `C_*`, nor as a proof of the conjectural value `5/3`.


---

## Appendix A. Original complete binary manuscript


### Abstract

For two independent e-values, a precise merger has expectation one under every product of mean-one laws. We study its least pointwise domination capital in the read-once fractional-betting class, allowing randomization between the two observation orders. We prove that the full-domain capital of every finite-valued Borel precise merger equals the supremum of its finite-grid capitals, and that an optimal Borel strategy exists. The proof first obtains a possibly nonmeasurable cover by compactness and then repairs the two betting functions sequentially using finite-dimensional affine envelopes. The same argument applies to every finite-separable-rank Borel target whose finite-grid capitals are uniformly bounded. An explicit four-term norm gives positive finite certificates for every strictly insufficient capital budget. These certificates imply exact cost multiplication for products of arbitrary precise pairs, even against adaptive interleaving of their observations.

For the full subclass with F(x,0)<=x and F(0,y)<=y, we determine the sharp worst cost 5/3. A continuous capped family has exact frontier (2t+1)/(t+1), 1<=t<=2, and its products have the corresponding exact multiplicative cost. In contrast to finite-witness completeness, every predetermined countable evaluation set can miss a Borel precise target whose true cost exceeds one. The unrestricted worst cost over all precise pairs remains between 5/3 and 2; its exact value is not proved here. The known monotone corner bound, precision decomposition, finite-grid duality and finite-alphabet tensorization are attributed to prior work.

The following binary foundations establish the stated structural and subclass results. The numerical unrestricted sharp constant remains unresolved; numerical searches do not establish it.

### Contribution map and nearest prior work

The strategy model and the bivariate two-order representation are those of Vovk and Wang [VW24, Example 3, equation (22)]. The present question concerns the capital needed to dominate a precise independent merger, rather than the already answered yes/no question of whether every such merger is itself a unit-capital generalized martingale. LMLExplore [LML26] supplies public negative examples for the original qualitative questions.

The foundational bivariate precision identity is proved in the supplementary precision argument at the end of this appendix (Sections A.1–A.3). The finite-grid program, explicit norm and finite-alphabet interleaving argument are proved in Sections 2, 6 and 8 below. These are earlier ingredients, not new contributions of Parts 1–8. Earlier monotone-class frontiers and more general precision classifications are outside the new claims and are not assumed as external lemmas. The Borel spike in Section 7 explains why a monotone-rounding argument cannot supply the present Borel extension.

The earlier structural step established in this appendix is the passage from arbitrary finite-grid feasibility to an optimal **Borel** cover in this coupled two-order model, without monotonicity. Compactness by itself does not guarantee measurable controls. The two sequential envelope replacements in Section 4 preserve every constraint, including the opposite-sign regions below one. The finite-feature extension in Section 5 explains why this works beyond the precise class. Clerico's hyperplane-selection theorem [CL26] is a close general selection result, but its regularity assumptions cannot be assumed for a residual containing the initially nonmeasurable control obtained by compactness. Our proof supplies the missing regularity directly. It does not claim a new general measurable-selection theorem or a computable synthesis algorithm for arbitrary Borel input data.

Finite-support superhedging duality and optimal hedge existence also have substantial precedents in mathematical finance. Burzoni, Frittelli and Maggis [BFM17, Theorem 1.1] give a model-free duality on the effective path set, with a universal filtration and finite-support martingale measures. Fahim and Huang [FH16, Proposition 3.10 and Theorem 3.14] study portfolio constraints with prescribed marginals and regularity conditions on the payoff and strategies. These are conceptual precedents, not results claimed anew here. A direct reduction of the present separately nonnegative two-order accounts, distinct information constraints U(x) and V(y), and original Borel controls to those statements has not been established. The explicit positive-measure norm B(q), rather than an unrestricted common-filtration martingale dual, is the object proved below. This distinction bounds the present novelty claim; it does not purport to prove that no more general theorem could subsume it.

| Item | Status relative to inspected prior work |
|---|---|
| Two-order betting representation; precision-to-axis identity | Prior ingredients, re-proved where needed for completeness |
| Sharp monotone corner frontier | Earlier context; not used as an external premise and excluded from new contributions |
| Finite-grid LP and finite-alphabet interleaving inequality | Prior ingredients, with an explicit bivariate norm evaluated here |
| Borel attainment and all-finite-grid completeness without monotonicity | Earlier structural extension proved in Sections 3–5 |
| All Borel precise pair-block tensorization | Consequence of the structural extension and the credited finite-alphabet argument |
| Sharp 5/3 axis-controlled class; capped frontier; countable-grid blindness | Additional proved results, with the stated scope |
| Sharp unrestricted constant | Open within this manuscript; only the interval [5/3,2] is established |

The comparison is limited to the identified sources and inspected versions. It is not a claim of worldwide priority. Source access limits are stated in the related-work discussion and references.

### 1. Definitions and prior ingredients

Inputs `x,y` range over finite nonnegative reals. A precise independent e-merger is a finite-valued nonnegative Borel function `F` such that

\[
\mathbb E F(X,Y)=1
\]

for every independent pair of nonnegative mean-one random variables, including unbounded integrable variables. It is not assumed monotone or continuous.

Write

\[
f(x)=F(x,0),\qquad g(y)=F(0,y),\qquad c_0=F(0,0).
\]

The already established precision criterion gives

\[
F(x,y)=xy+(1-y)f(x)+(1-x)g(y)-c_0(1-x)(1-y).
\tag{1.1}
\]

A direct whole-domain proof, including zero and unit inputs and the converse, appears in the supplementary precision argument at the end of this appendix (Sections A.1–A.3). Identity (1.1) is a credited foundational ingredient, not a new precision-classification claim.

Finite-support mean-one tests and nonnegativity also give

\[
0\leq F(x,y)\leq\max(1,x)\max(1,y)\leq(1+x)(1+y).
\tag{1.2}
\]

The bound is valid at every finite point, without continuity. To see it, give a prescribed `x>=1` mass `1/x` in a mean-one law on `{0,x}`. Give a prescribed `x<1` mass `(b-1)/(b-x)` in the mean-one law on `{x,b}` and let `b` tend to infinity. Do this independently in both coordinates. The contribution of the prescribed atom to the expectation one cannot exceed one. This proves (1.2).

The competing class is the original read-once generalized martingale class: before seeing any data a seed chooses a first coordinate and a stake fraction in `[0,1]`; after observing it, a stake fraction in `[0,1]` is chosen for the unread coordinate. Randomized policies are jointly measurable in the seed and revealed history; their observation arguments carry the Borel sigma-algebra. The seed is independent of the inputs. Arbitrary random mixtures satisfying this joint measurability condition are allowed. The payoff is terminal wealth averaged over the seed. Merely assuming Borel sections for each fixed seed would be insufficient for the averaging argument and is not the model used here.

The known two-input representation, in terms of wagered amounts, is

\[
G(x,y)=a+bx+c+dy+U(x)(y-1)+V(y)(x-1),
\tag{1.3}
\]

where

\[
a,b,c,d\geq0,\quad 0\leq U(x)\leq a+bx,\quad
0\leq V(y)\leq c+dy,
\tag{1.4}
\]

and `U,V` are Borel. Its capital is `a+b+c+d`. The `x`-first branch starts with `a+b`, first wagers fraction `b/(a+b)`, and then wagers amount `U(x)` from wealth `a+bx`. The other branch is analogous. Fractions at zero wealth are defined to be zero. Splitting capital and summing branch payoffs is the same as a suitable randomized mixture. Equation (1.3) is Vovk--Wang Example 3, equation (22), rewritten; no originality is claimed for it.

Conversely, average the first unbet and bet amounts on the x-first seeds to obtain a and b, and average their second wager amounts at observation x to obtain U(x). Joint measurability and nonnegative parameter integration make U Borel; integrating the seedwise wealth constraint gives 0<=U(x)<=a+bx. The y-first seeds similarly give c,d,V. This proves the averaged normal form, including arbitrary measurable mixtures. Fixed initial capital suffices for the definition; allowing randomized initial allocations of finite mean yields the same form by the same integration. Every fixed-input payoff is bounded by initial capital times max(1,x)max(1,y), so these averages are finite. The converse account construction above realizes the form with a finite mixture.

Let `C(F)` be the infimum of capital over Borel generalized payoffs satisfying `G>=F` on **all** of `[0,infinity)^2`. Formula (1.2) shows `C(F)<=4`: initial capital four with two successive half-wealth bets pays `(1+x)(1+y)`. Also `C(F)>=1`, since `F(1,1)=1` and every generalized payoff at `(1,1)` equals its initial capital.

### 2. Finite-grid programs

For finite nonempty sets `X={x_i}` and `Y={y_j}`, define `C_{X,Y}(F)` by the finite linear program

\[
\begin{array}{ll}
\text{minimize}& a+b+c+d,\\
\text{subject to}&a,b,c,d\geq0,\\
&0\leq U_i\leq a+bx_i,\quad0\leq V_j\leq c+dy_j,\\
&a+bx_i+c+dy_j+U_i(y_j-1)+V_j(x_i-1)\geq F(x_i,y_j)
   \quad\text{for every }i,j.
\end{array}
\tag{2.1}
\]

It is exactly the smallest capital of a Borel generalized strategy required to dominate only on `X times Y`. Indeed, a global strategy restricts to a feasible vector. Conversely, a finite feasible vector can be extended by setting `U,V` to zero outside their respective finite sets; these extensions are Borel and satisfy their wealth bounds everywhere.

For a precise target, the program is feasible at capital four. Its minimum is attained: restrict to the nonempty feasible set of cost at most four; the root variables and every wager variable are then bounded, and the defining inequalities are closed. The objective has a minimum on this compact finite-dimensional set.

Set

\[
c_* = \sup_{X,Y\text{ finite nonempty}} C_{X,Y}(F).
\tag{2.2}
\]

Then `1<=c_*<=4`. The lower bound follows by using the grid `{1} times {1}`.

### 3. Compactness first: a possibly nonmeasurable optimal cover

**Lemma 3.1.** There exist root parameters `a,b,c,d>=0` with sum at most `c_*` and pointwise-defined functions `U_0,V_0` satisfying (1.4) and `G_0>=F` everywhere. No measurability is initially asserted for these functions.

**Proof.** Consider the compact root simplex

\[
R=\{(a,b,c,d)\in[0,c_*]^4:a+b+c+d\leq c_*\}
\]

and the product space

\[
R\times\prod_{x\geq0}[0,c_*(1+x)]
 \times\prod_{y\geq0}[0,c_*(1+y)].
\tag{3.1}
\]

Tychonoff's theorem makes this space compact. Impose all pointwise wealth inequalities `U(x)<=a+bx`, `V(y)<=c+dy`, together with all dominance inequalities in (1.3). Each is closed in the product topology, because it uses only finitely many coordinates of the product space.

This family of closed sets has the finite intersection property. A finite subfamily involves finitely many `x` and `y` values. Enlarge them, if necessary, to nonempty finite sets `X,Y`. The attained finite-grid optimum is at most `c_*`, so it supplies root parameters and finite wager values satisfying all inequalities in that subfamily. Extend all other wager values by zero. The enlarged product bounds hold because `a+bx<=c_*(1+x)` and similarly in the other coordinate.

Compactness therefore gives a point in the intersection of the entire closed family. Its coordinates are the required roots and functions. \(\square\)

Compactness alone does not complete the theorem: its functions need not be Borel. A generic appeal to measurable selection after inserting such a nonmeasurable function into a residual is not justified. The next step supplies a direct repair using the precise target's special structure.

### 4. Borel rectification with unchanged root capital

**Lemma 4.1.** Under the hypotheses of Lemma 3.1, the functions `U_0,V_0` can be replaced by Borel `U_1,V_1`, leaving the same root parameters, retaining all wealth inequalities, and retaining `G>=F` on the whole quadrant.

**Proof, first coordinate.** Fix `y>1`. The dominance inequality, with `V_0` kept fixed, is a lower bound on `U(x)`. By (1.1) it can be written

\[
U(x)\geq-f(x)+\alpha_y+\beta_y x,
\tag{4.1}
\]

where

\[
\alpha_y=
 \frac{g(y)+c_0(y-1)-a-c-dy+V_0(y)}{y-1},
\]

\[
\beta_y=
 \frac{y-g(y)-c_0(y-1)-b-V_0(y)}{y-1}.
\tag{4.2}
\]

Every coefficient is a finite real number. They need not be measurable as functions of the indexing variable `y`; that will not be required. Define

\[
K(x)=\sup_{y>1}(\alpha_y+\beta_y x),\qquad
U_1(x)=\max\{0,K(x)-f(x)\}.
\tag{4.3}
\]

An arbitrary supremum of continuous affine functions is lower semicontinuous and convex as an extended-real function. On `[0,infinity)`, `K` is finite: a single choice such as `y=2` supplies a finite lower bound, while feasibility of `U_0` supplies

\[
K(x)\leq f(x)+U_0(x)\leq f(x)+a+bx<\infty.
\]

Consequently `K` is Borel on the actual domain, and `U_1` is Borel. Further,

\[
0\leq U_1(x)\leq U_0(x)\leq a+bx.
\tag{4.4}
\]

For `y>1`, the definition of the supremum preserves every lower bound (4.1). For `0<=y<1`, replacing `U_0` by the smaller `U_1` increases the payoff term `U(x)(y-1)`. For `y=1`, that term is zero. Thus `(U_1,V_0)` remains a globally feasible cover.

**Second coordinate.** Now fix `U_1` and let `x>1`. The dominance inequality becomes

\[
V(y)\geq-g(y)+\gamma_x+\delta_x y,
\tag{4.5}
\]

where

\[
\gamma_x=
 \frac{f(x)+c_0(x-1)-a-bx-c+U_1(x)}{x-1},
\]

\[
\delta_x=
 \frac{x-f(x)-c_0(x-1)-d-U_1(x)}{x-1}.
\tag{4.6}
\]

Set

\[
J(y)=\sup_{x>1}(\gamma_x+\delta_x y),\qquad
V_1(y)=\max\{0,J(y)-g(y)\}.
\tag{4.7}
\]

Exactly the same argument shows that `J` is a finite Borel convex envelope on the domain and

\[
0\leq V_1(y)\leq V_0(y)\leq c+dy.
\]

The lower bounds for `x>1` hold by construction; decreasing `V` helps when `x<1`, and is irrelevant at `x=1`. Therefore `(U_1,V_1)` satisfies every global dominance inequality.

Sequentially repairing the two functions causes no circularity: the second repair starts from the already feasible pair `(U_1,V_0)` and preserves all its constraints. The roots and their total capital do not change. Both final functions are Borel, and the amount-to-fraction conversion described in Section 1 gives legal Borel stakes, including at zero available wealth. \(\square\)

### 5. Full-domain finite-witness completeness and optimal attainment

**Theorem 5.1 (full-domain completeness and Borel attainment).** For every finite-valued Borel precise independent e-merger with two inputs,

\[
\mathcal C(F)=\sup_{X,Y\text{ finite nonempty}}C_{X,Y}(F),
\tag{5.1}
\]

and there exists a Borel generalized strategy of capital exactly `C(F)` dominating `F` everywhere.

**Proof.** A global cover restricts to a cover on each finite grid, giving `C(F)>=c_*`. Lemmas 3.1 and 4.1 construct a global Borel cover of capital at most `c_*`, giving the reverse inequality. If its capital were strictly below `c_*`, its restrictions would contradict the definition of the supremum. Thus the constructed cover attains the optimum. \(\square\)

The theorem neither uses nor supplies monotonicity. It is a full-domain statement over finite nonnegative real inputs, not a statement only about a preselected finite alphabet or rational grid.

#### Theorem 5.2: finite-separable-rank extension

The rectification mechanism is not restricted to precision. Suppose a finite nonnegative Borel target has a finite representation

\[
T(x,y)=\sum_{k=1}^r A_k(x)B_k(y),
\tag{5.2}
\]

with finite-valued Borel factors. If `sup_{X,Y} C_{X,Y}(T)` is finite, the same equality and Borel attainment hold for `T`.

To verify the only new step, after compactness hold an arbitrary `V_0` fixed. For every `y>1`, the lower bound on `U(x)` is an affine function of the finite-dimensional Borel feature vector

\[
\Phi(x)=(A_1(x),\ldots,A_r(x),x).
\]

The supremum of these affine functions is a lower semicontinuous extended-real function on feature space, hence Borel. Its composition with `Phi` is Borel and finite on the feature image because the old feasible wager bounds it from above; any one index supplies a finite lower bound. Clipping below at zero repairs `U`, and the sign of `y-1` preserves the other inequalities. Repeat using the feature vector `(B_1(y),...,B_r(y),y)` for `V`. This proves the extension. If the finite-grid supremum is zero, every singleton target value must be zero, and the zero strategy is the required cover.

The axes expression (1.1) has separable rank at most three, by grouping its terms according to the features `x,1,f(x)`. Thus Theorem 5.1 is a concrete application of this finite-feature argument. This is an existence and value theorem, not an algorithm for synthesizing an optimal strategy from an arbitrary Borel oracle.

### 6. Explicit positive finite certificates

Fix finite sets `X={x_i}`, `Y={y_j}`, and nonnegative weights `q_{ij}`. Write

\[
Q_0=\sum_{i,j}q_{ij},\quad
Q_x=\sum_{i,j}x_iq_{ij},\quad
Q_y=\sum_{i,j}y_jq_{ij},
\]

\[
D_i=\sum_jq_{ij}(y_j-1),\qquad
E_j=\sum_iq_{ij}(x_i-1).
\]

Define the explicit normalizer

\[
\begin{aligned}
B(q)=\max\bigg\{&Q_0+\sum_i(D_i)_+,\quad
Q_x+\sum_i x_i(D_i)_+,\\
&Q_0+\sum_j(E_j)_+,\quad
Q_y+\sum_j y_j(E_j)_+\bigg\}.
\end{aligned}
\tag{6.1}
\]

**Lemma 6.1.** `B(q)` is exactly the largest `sum q_{ij} G(x_i,y_j)` over all unit-capital generalized strategies.

**Proof.** For the `x`-first branch in (1.3), the weighted payoff is

\[
aQ_0+bQ_x+\sum_i U_iD_i.
\]

For fixed nonnegative `a,b`, each stake amount is independently chosen in `[0,a+bx_i]`, so its maximizing value is the upper endpoint when `D_i>0` and zero when `D_i<0` (either endpoint when zero). The optimized weighted payoff is

\[
a\left(Q_0+\sum_i(D_i)_+\right)
+b\left(Q_x+\sum_i x_i(D_i)_+\right).
\]

The `y`-first branch supplies the other two coefficients. With nonnegative roots summing to one, the maximum is their largest coefficient, exactly (6.1). Each maximizing finite stake assignment has a Borel extension, so this is an attained maximum in the original strategy class, not merely an upper bound from a relaxation. \(\square\)

**Theorem 6.2 (finite and full-domain dual formulas).**

\[
C_{X,Y}(F)=
\max_{q_{ij}\geq0,\ B(q)\leq1}
       \sum_{i,j}q_{ij}F(x_i,y_j).
\tag{6.2}
\]

Consequently, for every precise Borel two-input target,

\[
\mathcal C(F)=
\sup_{\substack{X,Y\text{ finite},\ q\geq0,\ B(q)\leq1}}
       \sum_{i,j}q_{ij}F(x_i,y_j).
\tag{6.3}
\]

**Proof.** Formula (6.2) is ordinary finite-dimensional linear-programming duality applied to (2.1), with the inner support function evaluated explicitly in Lemma 6.1. This use of LP duality is a standard tool, not a new duality principle. The primal is feasible with finite optimum. The dual is also explicitly compact: `B(q)>=Q_0`, so all feasible nonnegative weights have total mass at most one, and the constraints are closed. Thus its maximum is attained. Equation (6.3) follows from Theorem 5.1 (full-domain completeness and Borel attainment). \(\square\)

**Corollary 6.3 (strict finite obstruction is complete).** For a prescribed `M>=0`, the following are equivalent:

1. No capital-`M` Borel generalized payoff dominates `F` globally.
2. `M< C(F)`.
3. There exist finitely many input values and nonnegative weights with `B(q)<=1` for which `sum q F>M`.

The equivalence of the first two statements uses **attainment**; it would not follow merely from equality of infima. When M is at least the attained optimum, the excess capital can be held as idle cash, so a capital-M cover exists. The witness proves impossibility directly because any capital-`M` generalized payoff satisfies `sum q G<=M B(q)<=M`. The converse follows from (6.3).

The coefficients and input values in an existence witness need not be rational for arbitrary Borel targets. For a continuous target and a dense rational coordinate set, a strict witness can be approximated by rational coordinates and rational weights, with a small rescaling of weights to retain `B<=1`; continuity of the target and of the finite normalizer preserves a strict gap. The next section explains why continuity cannot be omitted from this countable-grid assertion.

### 7. Every predetermined countable grid can miss the true capital

**Theorem 7.1 (countable-grid blindness).** Let `S` be any prescribed countable subset of `[0,infinity)^2`. There exists a finite-valued Borel precise independent e-merger `F` such that

\[
F(x,y)=xy\quad\text{for every }(x,y)\in S,
\]

but `C(F)>1`. In particular, a predetermined countable dense grid does not suffice to replace the supremum over arbitrary finite grids in Theorem 5.1 (full-domain completeness and Borel attainment).

**Proof and exact example cost.** The union of the two coordinate projections of `S` is countable. Choose

\[
a\in(1,2]\setminus\big(\operatorname{proj}_1S\cup\operatorname{proj}_2S\big).
\]

Set `h_a(z)=a 1{z=a}` and

\[
F_a(x,y)=xy+(1-y)h_a(x)+(1-x)h_a(y).
\tag{7.1}
\]

It is Borel and nonnegative. If neither input equals `a`, it is `xy`. If exactly one input equals `a`, it is `a`. If both equal `a`, it is `2a-a^2>=0`. The precision converse in Appendix A therefore gives full precision and e-validity, including unbounded independent e-variables. Since no coordinate in `S` equals `a`, its values on `S` are exactly those of the unit-capital product strategy.

In fact

\[
\mathcal C(F_a)=1+\frac{a}{1+a}>1.
\tag{7.2}
\]

For the upper bound, the axes satisfy `0<=h_a(z)<=z` and

\[
\sup_z\frac{h_a(z)}{1+z}=\frac{a}{1+a}.
\]

Lemma 10.1 below gives the stated capital. Equivalently, put `lambda=a/(1+a)`, `d=1-lambda`, use the `x`-first wealth `L(x)=lambda(1+x)`, second stake `U=L-h_a`, and the `y`-first wealth `dy`, second stake `V=(dy-h_a(y))_+`. The exact surplus is `y-W+x(W-dy)>=0`, where `W=max(h_a(y),dy)<=y`.

For the lower bound let `G` have capital `M`, and let `K` be its average first wager. The same seedwise argument used for the capped family gives

\[
G(a,0)+G(0,a)\leq(a+1)M-K.
\]

For all `T>a`, the target at `(T,T)` is `T^2`, while `G(T,T)<=TM+T(T-1)K`. Dividing by `T^2` and letting `T` increase shows `K>=1`. Since the target equals `a` at each of the two axis points, `2a<=(a+1)M-K<=(a+1)M-1`, proving the lower bound in (7.2).

If `S` contains `(1,1)`, the supremum of capital tests confined to `S` is exactly one, while the full-domain cost is strictly larger. For the usual rational grid choose `a=sqrt(2)`, giving exact true cost `3-sqrt(2)`. \(\square\)

This theorem does not contradict finite-witness completeness: the missing witness uses a value `a` outside the predetermined grid. It also does not claim an undecidability result or an impossibility theorem for every possible adaptive oracle model. It states precisely the failure of a fixed countable evaluation set for the Borel class.

### 8. Finite-alphabet interleaving inequality

The finite-alphabet argument in this section is a foundational ingredient reproduced in full. Its proof makes the extension independent of any unstated regularity premise.

For each block `j=1,...,n`, let `nu_j` be a nonzero finite nonnegative measure on a finite two-coordinate alphabet, and let `B_j=B(nu_j)` be its normalizer (6.1). Write `m_j=nu_j(total)>0` and let `P_j=nu_j/m_j` be its normalized probability law. The two coordinates within a block may be dependent under `P_j`; different blocks are independent under the product law.

For a feasible local history `h_j` in block `j`, define `V_j(h_j)` as the maximal expected remaining wealth multiplier for a unit of current capital, with only the block's unread coordinates available and conditional law `P_j(.|h_j)`. These finite-horizon values are well defined by backward induction:

- When both coordinates have been read, `V_j=1`.
- If only one coordinate `Z` remains, `V_j=max(1,E[Z|h_j])`.
- At an empty local history, maximize over which coordinate is read first and the fraction `s in [0,1]` the conditional expectation of `(1+s(Z-1)) V_j(h_j plus Z)`.

At every maximization the objective is affine in the stake fraction; an endpoint is sufficient. All values are finite and at least one. At the empty history, Lemma 6.1 says

\[
V_j(\varnothing)=B_j/m_j.
\tag{8.1}
\]

Consider **any** generalized strategy allowed to interleave reads among all `2n` coordinates, with adaptive coordinate choices and stake fractions based on the entire revealed history and its independent seed. Conditional on a fixed seed and a feasible global history, the remaining blocks have their independent product laws conditioned on their own revealed coordinates. This follows by induction on the finite reveal tree: the next coordinate choice is determined by the existing history, and learning its value only conditions that block's distribution. A choice made from already revealed information adds no further constraint on an unread value.

If `W` is current wealth, use the potential

\[
W\prod_{j=1}^n V_j(h_j).
\tag{8.2}
\]

At a step reading from block `j`, the conditional expectation of its updated wealth factor times `V_j(new history)` is at most `V_j(old history)` by the defining local optimization. The values for the other blocks are unchanged. Hence (8.2) is a supermartingale along the finite read sequence. At the end all local values are one. All finite-alphabet quantities are bounded by a finite constant times initial wealth, so integration over a seed with finite average capital is legitimate. For a generalized payoff `G` with average initial capital `M`,

\[
\mathbb E_{\otimes_j P_j}G
 \leq M\prod_jV_j(\varnothing).
\]

Multiplying by the masses `m_j` and using (8.1) gives the exact interleaving inequality

\[
\int G\,d(\nu_1\otimes\cdots\otimes\nu_n)
 \leq M\prod_{j=1}^n B_j.
\tag{8.3}
\]

This argument permits arbitrary dependent readings within a block, arbitrary interleaving between blocks, arbitrary independent strategy randomization, zero stakes and stopping. Stopping may be modeled by reading the remaining coordinates with zero stakes.

### 9. Tensorization for arbitrary Borel precise pairs

Let `F_1,...,F_n` be finite-valued Borel precise two-input mergers. Define the `2n`-input target

\[
T(x_1,y_1,\ldots,x_n,y_n)=\prod_{j=1}^n F_j(x_j,y_j).
\]

Let `C_{2n}(T)` be the minimum capital in the original read-once generalized class that permits arbitrary adaptive reading orders across all `2n` inputs.

**Theorem 9.1.**

\[
\mathcal C_{2n}(T)=\prod_{j=1}^n\mathcal C(F_j),
\tag{9.1}
\]

and the minimum is attained by Borel strategies. No monotonicity or continuity assumption on any factor is needed.

**Upper bound and attainment.** By Theorem 5.1, choose an optimal Borel cover `G_j` of `F_j` with capital `C_j=C(F_j)`. Starting with `prod C_j`, process the pairs one after another using the corresponding fractional strategies and independent seeds. Its seed-averaged terminal payoff is `prod G_j`: the scale factors `C_j` cancel and independence of the strategy seeds factors their expectations at each fixed input. It dominates `prod F_j`. This allowed reading order establishes the upper bound and already attains its claimed value.

**Lower bound, including arbitrary cross-pair interleaving.** Fix `epsilon>0` small enough that `C_j-epsilon>0` for every factor. By Theorem 6.2, choose a finite nonnegative witness `nu_j` with

\[
B_j\leq1,\qquad \int F_j\,d\nu_j>C_j-\varepsilon.
\]

Each witness has positive mass. If any capital-`M` generalized payoff `G` dominates `T` on the entire domain, (8.3) and nonnegativity imply

\[
M\geq M\prod_jB_j
 \geq\int G\,d\bigotimes_j\nu_j
 \geq\int T\,d\bigotimes_j\nu_j
 =\prod_j\int F_j\,d\nu_j
 >\prod_j(C_j-\varepsilon).
\]

Let `epsilon` decrease to zero. This proves the lower bound in (9.1). The case `n=1` reduces to Theorem 5.1; an empty product, if adopted, is the constant-one target of capital one. \(\square\)

For the continuous capped family of Theorem 10.3 below, this gives, for any `t_j in [1,2]`,

\[
\mathcal C_{2n}\!\left(\prod_jF_{t_j}\right)
 =\prod_j\frac{2t_j+1}{t_j+1}.
\tag{9.2}
\]

In particular the continuous, symmetric within each pair, **nonmonotone** target product at `t_j=2` has exact capital `(5/3)^n`, despite allowing arbitrary adaptive interleaving. This is a structural payoff-comparison statement, not a claim of universal testing-power superiority.

### 10. Sharp capital for the axis-controlled class

#### 10.1 A constructive covering lemma

**Lemma 10.1 (axis-controlled cover).** Let f and g be finite-valued nonnegative Borel functions. Suppose

\[
F(x,y)=xy+(1-y)f(x)+(1-x)g(y)\geq0,
\qquad 0\leq f(x)\leq x,\quad0\leq g(y)\leq y.
\tag{C5.1}
\]

Define

\[
\lambda_f=\sup_{x\geq0}\frac{f(x)}{1+x},\qquad
\lambda_g=\sup_{y\geq0}\frac{g(y)}{1+y}.
\tag{C5.2}
\]

Then

\[
\mathcal C(F)\leq1+\min(\lambda_f,\lambda_g).
\tag{C5.3}
\]

The upper bound is achieved by a displayed allowed strategy, even if the supremum defining a lambda is not attained.

**Proof.** It is enough to construct the cover using `lambda=lambda_f`, since exchanging the coordinates gives the other bound. The axes assumption gives `0<=lambda<=1`. Put

\[
d=1-\lambda,\quad L(x)=\lambda(1+x),\quad
U(x)=L(x)-f(x),\quad V(y)=(dy-g(y))_+.
\tag{C5.4}
\]

By definition of the supremum, `0<=U(x)<=L(x)`, and `0<=V(y)<=dy`. All these functions are Borel. Use an `x`-first branch with initial capital `2 lambda`, first wager fraction `1/2`, first wealth `L(x)`, and second wager amount `U(x)`. Use a `y`-first branch with initial capital `d`, wager it all on `y`, and then wager amount `V(y)` from wealth `dy`. Their total capital is `2 lambda+d=1+lambda`, and their total payoff is

\[
G(x,y)=L(x)+dy+U(x)(y-1)+V(y)(x-1).
\tag{C5.5}
\]

Let `W(y)=g(y)+V(y)=max(g(y),dy)`. Then `dy<=W(y)<=y`, and direct cancellation yields

\[
G(x,y)-F(x,y)=y-W(y)+x\big(W(y)-dy\big)\geq0.
\tag{C5.6}
\]

Every displayed branch has nonnegative terminal wealth. If `lambda=0`, then `f=0`, the `x`-first branch has zero capital and zero stake, and the remaining branch still implements the formula. If `d=0`, its zero-capital branch is treated in the same way. No measurable-selection theorem, numerical approximation, or limit of strategies is needed. \(\square\)

#### 10.2 The complete axis-controlled class

Let `A` denote **all** finite-valued Borel precise mergers satisfying

\[
F(x,0)\leq x,\qquad F(0,y)\leq y\qquad(x,y\geq0).
\tag{C6.1}
\]

These inequalities imply `F(0,0)=0`; they do not imply coordinatewise monotonicity. Conversely, Theorem A.3 describes this class by (C5.1) and its full nonnegativity condition.

**Theorem 10.2.**

\[
\sup_{F\in A}\mathcal C(F)=\frac53.
\tag{C6.2}
\]

The supremum is attained by a continuous symmetric member of `A`.

**Upper bound.** We claim `min(lambda_f,lambda_g)<=2/3`. Otherwise choose `a,b` such that

\[
f(a)>\frac23(1+a),\qquad g(b)>\frac23(1+b).
\]

Since `f(a)<=a` and `g(b)<=b`, necessarily `a,b>2`. Thus `a-1,b-1` are positive, and the axes identity implies

\[
\begin{aligned}
F(a,b)
&=ab-(b-1)f(a)-(a-1)g(b)\\
&< ab-\frac23\big((b-1)(1+a)+(a-1)(1+b)\big)\\
&=\frac{4-ab}{3}<0,
\end{aligned}
\]

a contradiction. Lemma 10.1 gives the upper bound `5/3`. Notice that no continuity, symmetry, bounded input support, or finite law restriction has been imposed on the class.

Sharpness follows from the continuous family proved in Section 10.3, at `t=2`. \(\square\)

#### 10.3 A continuous extremal family and finite lower certificates

For `1<=t<=2`, let

\[
F_t(x,y)=xy+(1-y)\min(x,t)+(1-x)\min(y,t).
\tag{C7.1}
\]

**Theorem 10.3.** Each `F_t` is continuous, symmetric, precise, valid for independent means at most one, and in the class `A`. Its exact capital is

\[
\mathcal C(F_t)=\frac{2t+1}{t+1}=1+\frac{t}{t+1}.
\tag{C7.2}
\]

**Nonnegativity and precision.** On `x,y<=t`, the formula is `x+y-xy`. This bilinear function has nonnegative values at all four corners of `[0,t]^2`, namely `0,t,t,t(2-t)`, so it is nonnegative throughout the rectangle. On `x<=t<=y`, it is `t-(t-1)x`, at least `t(2-t)>=0`; the transposed region is analogous. On `x,y>=t`, it is

\[
(x-t)(y-t)+t(2-t)\geq0.
\]

Theorem A.3 proves full precision and e-validity, including unbounded laws. Continuity, symmetry and (C6.1) are immediate from the displayed formula. For every `t>1`, the function is not coordinatewise nondecreasing: `F_t(x,t)=t-(t-1)x` strictly decreases on `[0,t]`.

**Upper bound.** The function `min(x,t)/(1+x)` increases up to `x=t` and decreases afterwards, so both lambdas in (C5.2) are `t/(t+1)`. Lemma 10.1 supplies the cost in (C7.2). This also gives a short explicit Borel strategy without a nine-region certificate.

**Lower bound for arbitrary randomized reading orders.** Consider any dominating generalized payoff `G` of average capital `M`. Let `K` be the average amount wagered at the first observation, summed over the two possible orders. In particular `0<=K<=M`.

For a deterministic seed that reads `x` first, starts with `w`, and first wagers `q` (`0<=q<=w`), the payoff at `(t,0)` is at most `w+(t-1)q`, because the last zero cannot increase capital. Its payoff at `(0,t)` is at most `t(w-q)`. Adding gives `(t+1)w-q`. The same inequality holds with the coordinates reversed. Integrating over all seeds proves

\[
G(t,0)+G(0,t)\leq(t+1)M-K.
\tag{C7.3}
\]

For any `T>=1`, the first wealth at `(T,T)` is `w+(T-1)q`; the second observation can multiply it by at most `T`. Hence

\[
G(T,T)\leq TM+T(T-1)K.
\tag{C7.4}
\]

For `T>1`, eliminate `K` to get the positive finite-point certificate

\[
T(T-1)\big(G(t,0)+G(0,t)\big)+G(T,T)
 \leq T\big((t+1)(T-1)+1\big)M.
\tag{C7.5}
\]

Because all coefficients are positive, domination allows substitution of the target values. For `T>=t`, they are `F_t(t,0)=F_t(0,t)=t` and `F_t(T,T)=T^2-2tT+2t`. Thus

\[
M\geq
\frac{(2t+1)T^2-4tT+2t}{(t+1)T^2-tT}.
\tag{C7.6}
\]

Let `T` tend to infinity. This yields the lower bound in (C7.2). Since the upper strategy attains the same value, the infimum in the definition of cost is attained. This reasoning also covers `t=1` directly.

At `t=2`, the exact cost is `5/3`. A strictly finite rational witness already separates it from capital `3/2`: take `T=10` in (C7.5). Then

\[
90\big(G(2,0)+G(0,2)\big)+G(10,10)\leq280M,
\]

whereas the left side for `F_2` equals `424`. Consequently `M>=53/35>3/2`. The stronger exact `5/3` statement uses the complete family of finite certificates, not one finite numerical test. \(\square\)

### 11. A rigorous universal capital-two bound with Borel stakes

**Theorem 11.1.** Every finite-valued Borel precise two-input merger has a globally dominating **fixed-order** Borel strategy of initial capital two. In particular,

\[
1\leq\mathcal C(F)\leq2.
\tag{11.1}
\]

Together with the continuous axis-controlled example of exact cost `5/3`, this gives the rigorous unrestricted-class bracket

\[
\frac53\leq
\sup_{F\text{ Borel, nonnegative, precise}}\mathcal C(F)
\leq2.
\tag{11.2}
\]

No numerical search is used in either inequality. No monotonicity, symmetry, continuity, bounded support, or asymptotic axis limit is assumed.

#### 11.1 An elementary affine-majorant lemma

Let `h:[0,infinity)->[0,infinity)` be finite and suppose `E h(Y)<=H` for every finitely supported nonnegative mean-one `Y`, where `0<=H< infinity`. Then there exists `beta in [0,H]` such that

\[
h(y)\leq H+\beta(y-1)\qquad(y\geq0).
\tag{11.3}
\]

An explicit choice is

\[
\beta=\max\left\{0,\sup_{z>1}\frac{h(z)-H}{z-1}\right\}.
\tag{11.4}
\]

Here is a direct proof of this known one-dimensional majorant fact. A degenerate unit input gives `h(1)<=H`. Testing `{0,z}` gives `h(z)<=Hz` for `z>1`, so the supremum in (11.4) is at most `H`. If `0<=w<1`, embedding `w` with probability tending to one in mean-one two-point laws shows `h(w)<=H`. Finally, the mean-one law on `{w,z}`, for `w<1< z`, gives

\[
\frac{h(z)-H}{z-1}\leq\frac{H-h(w)}{1-w}.
\]

The right side is nonnegative, so (11.4) is at most that right side. This proves (11.3) below one; above one it holds by the definition of the supremum. Both the intercept `H-beta` and slope `beta` are nonnegative. This is a standard affine-majorant tool and is not claimed as new.

#### 11.2 Row capital is at most `max(1,x)`

For any mean-one `Y`, write `g(y)=F(0,y)`. The axis expectation satisfies

\[
0\leq\mathbb E g(Y)\leq1.
\tag{11.5}
\]

To prove the upper bound, independently choose `X_n` with probability `1-1/n` at zero and probability `1/n` at `n`, for `n>1`. Precision and nonnegativity give

\[
1=\mathbb E F(X_n,Y)\geq(1-1/n)\mathbb E g(Y).
\]

Let `n` increase. Integrability is ensured by `g(y)<=max(1,y)`, already proved in Section 1.

For each fixed `x`, take the expectation of the axes identity (1.1) in the second coordinate. All terms are integrable by (1.2), and `E Y=1` removes the terms carrying `1-Y`. Hence

\[
\mathbb E F(x,Y)=x+(1-x)\mathbb E g(Y)
                \leq\max(1,x)=:H(x).
\tag{11.6}
\]

The affine-majorant lemma therefore applies to every row, with this finite `H(x)`.

#### 11.3 Explicit Borel choice and the covering strategy

Define

\[
\beta(x)=\max\left\{0,\sup_{y>1}
       \frac{F(x,y)-H(x)}{y-1}\right\}.
\tag{11.7}
\]

The preceding lemma proves `0<=beta(x)<=H(x)` and

\[
F(x,y)\leq H(x)+\beta(x)(y-1)
\quad\text{for all }x,y\geq0.
\tag{11.8}
\]

It remains to establish Borel measurability rather than choose rowwise majorants without justification. By (1.1), the supremum in (11.7) equals

\[
-f(x)+c_0(1-x)+
\sup_{y>1}
 \frac{xy+(1-x)g(y)-H(x)}{y-1}.
\tag{11.9}
\]

For every fixed `y>1`, the function of `x` inside the last supremum is continuous: `g(y)` is a fixed finite coefficient and `H(x)=max(1,x)` is continuous. Its arbitrary supremum is lower semicontinuous. It is finite on the domain, because (11.7) is bounded above by `H(x)` and any index, such as `y=2`, supplies a finite lower bound. Since `f` is Borel, (11.9) and then `beta` are Borel.

Start with capital two, read `x` first, and wager half the wealth. The first wealth is `1+x`. Before seeing `y`, wager the amount `beta(x)`. This is legal because `0<=beta(x)<=H(x)<=1+x`; its fraction `beta(x)/(1+x)` is Borel. Its payoff is

\[
G(x,y)=1+x+\beta(x)(y-1)\geq F(x,y),
\]

because `1+x>=H(x)` and (11.8) holds. This proves Theorem 11.1, including every boundary input and all Borel requirements. The lower bound one follows from evaluating at `(1,1)`. \(\square\)

The compactness construction in Section 3 used the simpler capital-four majorant only to establish a finite compact budget. The capital-two bound permits that budget to be replaced by two without altering the argument. This bound leaves a real gap to the sharp axis-controlled constant 5/3.


### 12. Verification, scope, and the remaining problem

The proofs use classical real analysis, finite linear-programming duality and Tychonoff compactness. The independent exact-arithmetic script supplements the analytic cap-family proof by checking polynomial identities, legal stakes and finite lower certificates with rational arithmetic. Its finite sample checks are not substitutes for inequalities quantified over every input. Exploratory floating-point LP searches over larger finite alphabets are recorded separately; they neither prove the unrestricted 5/3 conjecture nor certify the absence of another extremal mechanism.

The open quantity is

\[
C_* = \sup\{\mathcal C(F):F\text{ is finite-valued, nonnegative, Borel and precise}\}.
\]

For the numerical unrestricted constant, the proved bracket remains 5/3<=C_*<=2. Its main structural theorems apply to every member of this class, but they do not close the sharp-constant problem. The explicit optimal-cover construction in Section 10 requires the axis inequalities there. Extending it without those inequalities is an unresolved obligation, not an omitted routine step.

Several further distinctions matter. A finite strict obstruction exists for each insufficient budget, but the theorem does not assert that an exact optimal dual measure has finite support. The qualitative theorem of this appendix alone gives no uniform support bound; Part 7 establishes the uniform twelve-atom strict-witness bound. For arbitrary Borel targets, witness coordinates need not be rational, and Section 7 rules out a universal predetermined countable evaluation set. Existence of an optimal Borel strategy does not imply a finite terminating synthesis algorithm. This appendix proves tensorization for products of the specified two-input factors. Part 1 extends the full-domain statement to arbitrary-arity finite-section-rank blocks; neither result classifies every high-dimensional independent merger. The capital comparison concerns pointwise payoffs in the stated strategy class, and does not itself imply a uniform gain in power for statistical tests.

The unrestricted numerical sharp-constant question remains open. Parts 7 and 8 now give uniform strict-witness support and algebraic finite-dimensional reductions, while retaining that numerical boundary.

### References

- **[BFM17]** M. Burzoni, M. Frittelli and M. Maggis. *Model-free superhedging duality*. Annals of Applied Probability 27(3) (2017), 1452–1477. DOI: [10.1214/16-AAP1235](https://doi.org/10.1214/16-AAP1235). [arXiv:1506.06608v3](https://arxiv.org/html/1506.06608v3). Theorem 1.1 and the effective-path and filtration definitions.
- **[FH16]** A. Fahim and Y.-J. Huang. *Model-independent superhedging under portfolio constraints*. [arXiv:1402.2599v3](https://arxiv.org/html/1402.2599v3), inspected preprint revised 2015-06-12; published 2016. Proposition 3.10 and Theorem 3.14.
- **[VW24]** V. Vovk and R. Wang. *Merging sequential e-values via martingales*. Electronic Journal of Statistics 18 (2024), 1185–1205. DOI: [10.1214/24-EJS2228](https://doi.org/10.1214/24-EJS2228). [Author PDF](https://alrw.net/e/05.pdf), inspected version dated 2026-04-04. Example 3, equation (22), and Section 7.
- **[RW25]** A. Ramdas and R. Wang. *Hypothesis Testing with E-values*. [Final author manuscript](https://sas.uwaterloo.ca/~wang/files/e-book-final.pdf), 2025-11-11. Sections 8.2–8.4; precision and admissibility background.
- **[W25]** R. Wang. *The only admissible way of merging arbitrary e-values*. Biometrika 112(2) (2025), asaf020. [Author PDF](https://www.math.uwaterloo.ca/~wang/papers/2025Wang-Biom.pdf). Theorem 1 uses the increasing-Borel convention and includes a constant-one component in its weighted averages. The univariate affine-majorant fact is a credited tool; arbitrary dependence and independence are different null classes.
- **[CL26]** E. Clerico. *Borel selection of dominating hyperplanes*. [arXiv:2603.19973v2](https://arxiv.org/html/2603.19973v2), 2026-06-03. Theorem 1 and Corollary 3.
- **[CL26-S]** E. Clerico. *Sequential testing of conditionally constrained hypotheses*. [arXiv:2606.06769v2](https://arxiv.org/html/2606.06769v2), 2026-11-09. Conditional nulls and predictable-product complete classes; used for scope comparison, not as a proof of the present independence-only theorem.
- **[LML26]** LeanMachineLearning/LMLExplore. [Independent merger examples](https://github.com/LeanMachineLearning/LMLExplore/blob/a46b63ef2169f7195597fb2a24039ac4bcfe4df4/LMLExplore/EValues/Examples/Merging/Independent.lean). Inspected fixed commit a46b63ef2169f7195597fb2a24039ac4bcfe4df4. Public source was read; it was not compiled in this investigation. The cited upstream research notes could not be retrieved.


### Appendix A. Precision and axis decomposition: credited prerequisites

This supplementary argument supplies the complete bivariate precision proof used above. It is a foundational ingredient, not a new general precision-classification claim.

#### A.1 A finite-support rigidity lemma

**Lemma A.1.** Let `h:[0,infinity)->R` be finite valued. If `E h(Z)=K` for every nonnegative finitely supported `Z` with mean one, then

\[
h(z)=zK+(1-z)h(0)\qquad(z\geq0).
\tag{A2.1}
\]

**Proof.** A degenerate law at one gives `h(1)=K`. For `z>1`, use the law putting mass `1/z` at `z` and the remaining mass at zero. This gives (A2.1). For `0<=z<1`, use the law on `{z,2}` with probabilities `1/(2-z)` and `(1-z)/(2-z)`. Since `h(2)=2K-h(0)`, its expectation identity gives

\[
h(z)=(2-z)K-(1-z)h(2)=zK+(1-z)h(0).
\]

This includes zero and completes all cases. No continuity or integrability issue is involved because the test laws have finite support. \(\square\)

#### A.2 Necessity on the whole quadrant

Set

\[
f(x)=F(x,0),\qquad g(y)=F(0,y),\qquad c_0=F(0,0).
\tag{A3.1}
\]

**Theorem A.2 (axes identity).** Every precise `F` satisfies, for every finite `x,y>=0`,

\[
F(x,y)=xy+(1-y)f(x)+(1-x)g(y)-c_0(1-x)(1-y).
\tag{A3.2}
\]

**Proof.** Initially fix `y>1`, and define

\[
h_y(x)=\frac{(y-1)F(x,0)+F(x,y)}{y}.
\]

This is the expectation in the second coordinate under the mean-one law supported on `{0,y}`. For every finitely supported mean-one `X`, precision and independence give `E h_y(X)=1`. Lemma A.1 therefore gives

\[
(y-1)f(x)+F(x,y)
 =xy+(1-x)\big((y-1)c_0+g(y)\big).
\]

Rearranging proves (A3.2) for **all** `x>=0` and `y>1`, rather than merely for `x>1`.

For `y=1`, apply Lemma A.1 to `x -> F(x,1)`, using the degenerate second-coordinate law. It gives `F(x,1)=x+(1-x)g(1)`, exactly (A3.2). For `y=0`, the identity follows directly from `g(0)=c_0`.

It remains to treat `0< y<1`. Let the second coordinate have the mean-one law on `{y,2}` with probabilities `1/(2-y)` and `(1-y)/(2-y)`. Lemma A.1 applied to its averaged section yields

\[
F(x,y)+(1-y)F(x,2)
 =(2-y)x+(1-x)\big(g(y)+(1-y)g(2)\big).
\]

The already proved case `y=2` says

\[
F(x,2)=2x-f(x)+(1-x)g(2)+c_0(1-x).
\]

Substitution and cancellation give (A3.2). Thus the formula includes every zero, unit input, and both sides of one. \(\square\)

#### A.3 Converse, unbounded inputs and e-validity

**Theorem A.3 (converse with an explicit nonnegativity condition).** Let `f,g` be finite-valued Borel functions on `[0,infinity)` with `f(0)=g(0)=c_0`. Define `F` by (A3.2). If `F>=0` on the **whole** nonnegative quadrant, then `F` is precise and is an independent e-merger. In particular, nonnegativity is a genuine condition; it is not automatic for arbitrary choices of the two axes.

**Proof.** The formula is Borel and finite valued, and its axes are indeed `f,g`, so they are nonnegative under the hypothesis. For independent finitely supported mean-one laws, expand the four terms in (A3.2). Every factor containing `1-E X` or `1-E Y` vanishes, leaving

\[
\mathbb E F(X,Y)=1.
\tag{A4.1}
\]

We next establish an integrable bound before applying the formula to general laws. A prescribed value `z>=1` can be given mass `1/z` by a mean-one law on `{0,z}`. A prescribed `0<=z<1` can be given mass

\[
p_b(z)=\frac{b-1}{b-z}\longrightarrow1\quad(b\longrightarrow\infty)
\]

by a mean-one law on `{z,b}`, where `b>1`. In every case the prescribed point has positive probability. Apply (A4.1) to independent such laws containing `x,y`. Nonnegativity implies that the contribution of the atom `(x,y)` is at most one. Let the large companion values tend to infinity when a coordinate is below one. The result is the whole-domain bound

\[
0\leq F(x,y)\leq\max(1,x)\max(1,y)
                  \leq(1+x)(1+y).
\tag{A4.2}
\]

In particular `0<=f(x)<=max(1,x)` and `0<=g(y)<=max(1,y)`.

For arbitrary independent nonnegative `X,Y` with finite means, the right side of (A4.2) is integrable: its expectation factors as `(1+E X)(1+E Y)`. Each term of (A3.2) is absolutely integrable as well; for example,

\[
\mathbb E|f(X)(1-Y)|
 \leq \mathbb E(1+X)\,\mathbb E(1+Y)<\infty.
\]

Consequently the expectation expansion is justified for unbounded mean-one laws and again gives one. This proves precision.

Finally suppose `E X,E Y<=1`. For `epsilon in (0,1)`, replace the law of `X` by the mixture consisting of its original law with weight `1-epsilon` and the constant

\[
a_\varepsilon=
 \frac{1-(1-\varepsilon)\mathbb E X}{\varepsilon}\geq0
\]

with weight `epsilon`; construct `Y_epsilon` analogously and independently. Both augmented variables have mean one. Since `F` is nonnegative, precision gives

\[
1=\mathbb E F(X_\varepsilon,Y_\varepsilon)
 \geq(1-\varepsilon)^2\mathbb E F(X,Y).
\]

Letting `epsilon` decrease to zero proves e-validity. The same augmentation argument proves, in general, that a nonnegative precise `F` is valid for all independent means at most one. \(\square\)

**Corollary 4.2.** Necessity and sufficiency together characterize the finite-valued Borel precise two-input class by its axes, the origin value, formula (A3.2), and whole-domain nonnegativity. This is a mathematical characterization, not a claim that arbitrary Borel axes can be checked by a finite algorithm.


---

## Appendix B. Inherited block-tensorization supplement

### Tensorization of read-once superhedging capital for precise e-mergers

A finite, nonnegative Borel payoff $F$ of $n$ nonnegative inputs is precise if its expectation is one under every product of input laws with means one. A read-once bettor chooses an unread coordinate and a fraction in $[0,1]$ of current wealth to put at risk; observing $x$ multiplies wealth by $1+\theta(x-1)$. Choices may use all previous observations. An independent initial random seed may select a strategy. A cover of a target requires that the **average** terminal payoff over that seed dominate the target at every deterministic input vector. Denote the least possible starting capital (infimum) by $C(F)$. All policies in the original e-value experiment are Borel.

**Theorem 1.** For any number of disjoint pairs and finite Borel precise pair payoffs $F_i$,
$$
 C\!\left(\prod_{i=1}^k F_i\right)=\prod_{i=1}^k C(F_i).
$$
The left side allows arbitrary feedback-dependent interleaving across all $2k$ coordinates. The statement also holds for blocks of arbitrary finite arities on prescribed finite input alphabets, for any nonnegative targets there. If $K_n$ is the worst capital over precise $n$-input payoffs, then
$$
(5/3)^{\lfloor n/2\rfloor}\le K_n\le 2^{n-1}.
$$
These bounds show exponential dimension dependence. They do not identify the optimal exponential base.

### Finite witnesses for an individual binary target

First restrict both coordinate sets to finite lists of finite, nonnegative numbers. Unit-capital terminal payoff vectors obtained by deterministic strategies have a compact convex hull. Indeed the discrete choices of coordinate give finitely many trees, the stakes range over compact intervals, and along each path the final payoff is continuous in all stakes. Independent mixtures generate precisely the convex hull. For a finite nonnegative measure $q$ on the grid write $V(q)$ for the maximum expected terminal unit wealth, integrating with respect to $q$ (not necessarily a probability). Finite-dimensional separation of a compact convex attainable set minus the nonnegative orthant gives
$$
 C_{\rm grid}(F)=\sup_{q\ge0,\ q\ne0}\frac{\int F\,dq}{V(q)}.
$$
Separating vectors must be nonnegative since arbitrary payoff disposal is permitted. The zero strategy of never betting ensures $V(q)\ge q(1)>0$, with $q(1)$ the mass of the grid.

For clarity, finite grids suffice on the entire Borel binary domain for **each** precise $F$. Set $r=(x-1)/(x+1),s=(y-1)/(y+1)$ and $H=(1-r)(1-s)F$. The normalized one-input mean-zero tests give $H=1+rA(s)+sB(r)$ for bounded Borel $A,B$. Here is a derivation. In one signed coordinate, finite measures of mass and first moment zero are spanned by differences of finite mean-zero probability laws: a common positive compensating measure can first be added to the positive and negative parts to obtain zero barycenter, then normalized. Differences of mean-zero probabilities with the point mass at zero test all functions modulo affine ones. Testing $H-1$ first against each mean-zero law in the first coordinate therefore gives a linear function of $s$ vanishing at zero (its mean against every mean-zero law must vanish). Choose two fixed reference values, zero and a nonzero interior $s_0$. With $B(r)=[H(r,s_0)-H(r,0)]/s_0$ one obtains $\int[H(r,s)-1-sB(r)]\,d\nu(r)=0$ for each finite mean-zero law $\nu$. The square bracket is consequently of the form $rA(s)$. Boundedness follows from $F(x,y)\le\max(1,x)\max(1,y)$ by the two-point atom test, and selecting a fixed nonzero $r_0$ determines a bounded Borel $A$. The signed domain is $[-1,1)$; tests of an opposite sign in its interior are sufficient.

A normalized two-order cover at cost $c$ is
$$
l+ur+a(r)s+m+vs+b(s)r,\quad l+m=c,\quad |u|\le l,\ |v|\le m,\ |a(r)|\le l+ur,\ |b(s)|\le m+vs .
$$
This follows by splitting initial wealth between orders and averaging second-stake amounts rather than fractions. It holds in either direction, including at zero capital on a branch. If every finite grid can be covered at $c$, compactness of the Cartesian product of the bounded closed parameter intervals gives a pointwise cover at $c$, initially without measurability. For $s>0$, the lower bound for $a(r)$ from domination is $B(r)$ plus an affine continuous function of $r$ with coefficients depending on $s$. Replace $a(r)$ by the maximum of $-l-ur$ and this supremum over $s>0$. This Borel choice is at most the old $a$, respects its upper bound and improves all $s < 0$ inequalities. At zero nothing changes. Now perform the symmetric replacement for $b(s)$, preserving the first Borel choice. The supremum of continuous affine functions is lower semicontinuous even for an uncountable index family. Thus the unrestricted binary capital is the supremum of its finite-grid capitals. No measurability of optimizing dual laws on arbitrary grids is needed.

### Interleaving independent blocks

For a fixed finite grid in each block take dual probability laws $q_i$ on those grids, normalizing the preceding ratios. Inputs within a block may be dependent. Different blocks in this *dual test* are independent. At any local history $h_i$ of revealed indices and their values, let $v_i(h_i)$ be the optimal expected multiplier from one unit of wealth when only that block remains, under the corresponding conditional law. At a completed block $v_i=1$. On product histories with positive probability, the conditional law of each unrevealed block given the whole observed history is its conditional law given its local values. This holds conditioning also on the independent seed or a deterministic policy: a fixed realized path specifies only its queried values, since all decisions on it depend on earlier values.

The global continuation value equals $\prod_i v_i(h_i)$. Backward induction on total unread indices proves the upper direction. If the next read is in block $j$, every other factor is fixed. Conditional expectation of the one-step wealth multiplier times $v_j$ is at most $v_j(h_j)$ by the local Bellman equation, for every stake and choice of coordinate. A maximizing local choice gives equality; completing the blocks serially also gives it. Randomization cannot improve a linear expectation. Taking the product test in the finite-grid dual ratio yields a cost lower bound equal to the product of the local ratios. Approximating each binary cost separately by its finite grids proves the same lower bound on the full domain. For the upper bound concatenate independent randomized near-optimal block covers: at every input the seed expectation of the product of terminal multipliers factors, and taking the capital infimum gives equality. This also proves the finite-alphabet version.

### Dimension bounds

The capped binary payoff
$$F(x,y)=xy+(1-y)\min(x,2)+(1-x)\min(y,2)$$
is nonnegative, as is seen separately on the four rectangles cut by two. It is precise by independence. For a binary cover with capital $c$ write $K$ for the expected absolute amount wagered on the first draw. At $(T,T)$ with $T\ge2$, even investing all wealth in the last draw gives at most $T(c+(T-1)K)$, whereas $F(T,T)=T^2-4T+4$. Letting $T\to\infty$ gives $K\ge1$. Summing the payoffs at $(2,0)$ and $(0,2)$ gives at most $3c-K$: for each deterministic order and first stake amount $u$, the best second action after $2$ retains $c+u$, and after $0$ yields $2(c-u)$. Both target payoffs are two. Thus $c\ge5/3$. The product theorem and dummy inputs which can be fixed equal to one give the dimension lower bound.

For the upper bound first invest half the current wealth at each of the first $n-1$ draws, starting from $2^{n-1}$. At history $x'$ the resulting wealth is $L=\prod_{j < n}(1+x_j)$. For every probability law $\mu$ of mean one on the last input,
$$
\int F(x',y)\,d\mu(y)\le \prod_{j < n}\max(1,x_j)\le L .
$$
To verify this, choose independent mean-one laws placing mass $1/x_j$ at $x_j>1$, and arbitrarily close to one at each $x_j < 1$ by adding a large compensating point. Nonnegativity bounds the contribution of their joint atom. The one-dimensional two-point mean-one tests imply existence of $u\in[0,L]$ with $L+u(y-1)\ge F(x',y)$ for all $y$. Explicitly a lower constraint comes from each $y>1$ and an upper constraint from each $y < 1$; the two-point tests separate every pair, the nonnegative payoff at zero gives the upper cap $L$, and concentration near $y < 1$ gives $F(x',y)\le L$. The atom at one supplies the remaining inequality.

For full Borel policies write $l$ for the maximum of zero and all the lower constraints on $u$, and $a$ for the minimum of $L$ and all the upper constraints. The sets $\{l>t\}$ and $\{a < t\}$ are disjoint analytic subsets of the standard Borel history space for each rational $t$, by projection of the Borel payoff inequalities. Choose a Borel separator $S_t$ containing the first and disjoint from the second. Then $\sup(\{t\in\mathbb Q:x'\in S_t\}\cup\{0\})$ is a Borel choice in $[l,a]$: every rational strictly below $l$ belongs and no rational above $a$ belongs. Investing this amount on the last variable completes the universal cover. At $n=1$ the same argument starts with unit capital. The bound does not require monotonicity.

Vovk and Wang define the generalized read-once scheme and ask about unit covering of precise independent mergers. Finite-witness arguments and the capped binary example concern one pair. The factorization above applies to pointwise covers after admitting fully adaptive cross-block scheduling, establishing an exponential obstruction from a single binary witness. [Vovk and Wang, Electronic Journal of Statistics 18 (2024), §7](https://doi.org/10.1214/24-EJS2228)
