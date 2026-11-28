# Rare categorical boundary crossings and certified compound-p calibration

## Abstract

We prove an extremal principle for heterogeneous independent categorical trials under simultaneous cumulative-count constraints. If all crossing thresholds are at least two and the total probability of a tested category, summed over trials, is at most one, the crossing probability is maximized at fixed dimension by identical categorical laws. Its supremum over dimensions is exactly the corresponding independent-Poisson crossing probability. The proof constructs a deletion map that cancels the negative parts of a two-row mixed-difference matrix. The resulting residual-odds condition is sharp as a universal condition for that matrix inequality.

For independent compound p-values under the global null, this mechanism identifies the exact extremizers for the first K Benjamini–Hochberg thresholds whenever alpha <= 1/(2K-1): one exceptional coordinate and identically distributed ordinary coordinates suffice. The all-dimension extremum becomes a finite polynomial-exponential optimization in K-1 parameters. An explicit tail bound encloses the complete, untruncated error probability, with an error smaller than every algebraic order when K grows as 1/(2 alpha). An independent heavy/light compression argument gives an explicit finite-dimensional approximation at every level below one and proves that the dimension-free calibration curve is continuous and strictly increasing. Exact integer Bernstein certificates then locate the unique universally safe boundary nominal level for a 5% global-null target in [0.04882564, 0.04882580), for a 1% target in [0.009950653, 0.009950654), and for a 10% target in [0.095497, 0.0955565). Explicit finite product laws certify the unsafe endpoints. These are guarantees over all dimensions and all admissible independent product laws. They do not assert a mixed-null FDR guarantee or an exact formula at every nominal level.

## 1. Problem, contribution, and relation to previous bounds

Let P_1,...,P_m be mutually independent random variables in [0,1]. Under the global null we assume compound validity:

\[
 \sum_{i=1}^m\Pr(P_i\le u)\le mu\qquad(0\le u\le1).
 \tag{A}
\]

The Benjamini–Hochberg (BH) procedure at nominal level alpha makes at least one rejection exactly on

\[
 E_m(\alpha)=\{N_k\ge k\text{ for some }1\le k\le m\},\qquad
 N_k=\#\{i:P_i\le k\alpha/m\}.
\]

Write M_m(alpha) for the supremum of this probability over the product laws satisfying (A), and M_infinity(alpha)=sup_m M_m(alpha). All null hypotheses are true, so this probability is both family-wise error and BH's false discovery rate. Compound validity permits some individual coordinates to be anti-conservative; it cannot be replaced by individual superuniformity.

Barber and Samworth [1] study this exact model. Their global-null Theorem 4 gives the upper bound alpha+2 alpha^2 for every m>=1 and 0<=alpha<=1. Their Proposition 5 gives a construction with rejection probability at least alpha+alpha^2/4 for every m>=2 and 0<=alpha<=2/3. Their supplementary proof, F.5, actually yields the stronger applicable bound

\[
 U_{\rm BS}(\alpha)=\alpha+\frac{\alpha^2}{2(1-\alpha)^2}.
 \tag{B}
\]

We compare against (B), with the nested-CDF structure retained, rather than treating its rounded simplification as the strongest published result. Their substantially broader mixed-null theory is a different problem, which is not solved here.

The main issue in (A) is joint optimization: separate sharp bounds at different thresholds need not be achieved by the same product law. The result below identifies a common extremal structure for an arbitrary permitted number of thresholds. The new deletion inequality also applies to cumulative-count boundaries unrelated to BH. Separately, a heavy/light compression theorem gives a finite rational approximation hierarchy for the complete extremum at every nominal level below one, and a positive-association argument gives the strict invertibility of the calibration curve. The finite-level certificates use the low-level structure to give an upper bound over the entire parameter box, rather than evaluating a proposed least-favorable family or a local optimizer.

Existing multinomial partial-sum likelihoods are known to be completely log-concave [3], within the Lorentzian theory [4]. That fact does not by itself imply the row-averaging inequality used here: a one-positive-eigenvalue signature does not fix the sign on the ordinary row-simplex tangent. Section 3 proves the required expected matrix sign directly. Classical scalar Hoeffding comparisons and older heterogeneous-law homogenization results are relevant background [5,6]; no exhaustive priority claim is made. Access limits for the older references are specified in Section 12.

Earlier same-project results include a uniform cubic expansion, stability of near-extremizers, exact low-dimensional and two-threshold problems, a Poisson lower family, and a uniform quartic expansion. The full proof of the latest quartic result is retained in Appendix A. Its coefficients are inherited results, not the new contribution. The original exact statements and their complete companion proofs remain unchanged; the new main argument does not assume an unproved assertion from those companions.

**Reading guide.** Sections 2–4 establish the reusable probability theorem. Sections 5–7 solve the finite-threshold extremal problem, bound the unobserved tail, and prove all-level effective approximation and strict invertibility. Sections 8–10 provide the globally certified calibration. Section 11 records further consequences and limitations. Every distribution used for a lower bound is an admissible product distribution or a proved limit of such distributions.

### Meaning of the extremal result

The question asks how badly a collection of independent tests can behave when their validity is guaranteed only on average. A threshold-by-threshold bound can overestimate this risk because its separate worst cases may require incompatible distributions. The deletion argument identifies a distributional structure that optimizes all retained thresholds together. This turns an unknown heterogeneous collection into one distinguished coordinate and a finite list of Poisson means. The upper certificates cover every choice of those means. Feasible product distributions at a slightly larger nominal level establish the opposite bound.

| Symbol | Meaning |
| --- | --- |
| m | Number of independent p-values |
| alpha | Nominal BH level used by the procedure |
| q | Desired global-null error probability |
| M_m(alpha), M_infinity(alpha) | Worst rejection probability in dimension m, and its supremum over dimensions |
| K, V_K(alpha) | Number of retained thresholds, and their exact dimension-free extremum in the stated range |
| t_j | Later-bin probabilities of the exceptional coordinate |
| R, S | Total tested probability mass, and background residual-odds sum, respectively |

## 2. The two-row kernel

Fix a finite ordered set of categories `1,...,d` and a residual category `out`.
A row can contribute one count, at its category and at every later category.
For independent categorical rows, let `N_j` count observations in categories at
most `j`. Fix integer thresholds `b_j >= 2` and the event

\[
 E=\{N_j\ge b_j\text{ for some }1\le j\le d\}.
\]

All claims below allow nondecreasing `b_j`; the proof in fact does not require
monotonicity of the thresholds. The indispensable assumption is `b_j >= 2`.

Consider two variable rows with category vectors `u,v`; their residual masses
are `1-sum(u),1-sum(v)`. Keep all other rows fixed. Their contribution to
`Pr(E)` is a symmetric bilinear polynomial plus an affine function of `u+v`:

\[
 \Pr(E)=C+\ell^T(u+v)+u^TDv.
 \tag{1}
\]

The matrix `D` is the expected mixed finite difference of the event indicator
when the two variable rows, initially residual, are added at categories `r,s`.
Configurations of the remaining rows that already cross contribute zero.
For an accepted configuration define deficits `d_j=b_j-N_j >= 1` and

\[
 L_1=\max(\{j:d_j=1\}\cup\{0\}),\qquad
 L_2=\max(\{j:d_j=2\}\cup\{0\}).
\]

Write `v_I` for the indicator vector of an interval of categories, with the
empty interval giving zero. A direct check of the four event indicators yields

\[
 D=\mathbb E\left[
   v_{(L_1,L_2]}v_{(L_1,L_2]}^T
   -v_{[1,L_1]}v_{[1,L_1]}^T; E^c
 \right],
 \tag{2}
\]

where `(L_1,L_2]` is empty if `L_2 <= L_1`. To verify (2), assume `r<=s`.
A single added row at `r` suffices exactly when `r<=L_1`. If both additions
separately suffice, the mixed difference is `-1`; this is `s<=L_1`.
If neither separately suffices, their combined addition succeeds exactly when
`r>L_1` and `s<=L_2`, giving `+1`. In all other cases the difference is zero.

## 3. Deletion lemma and positive semidefiniteness

For each remaining row let `p_ij` be its category probabilities and let `q_i>0`
be its residual probability. The argument also permits a row to have a further
absorbing outcome which makes the event certain. Such outcomes contribute zero
to (2); restricting to their complement gives a product subprobability measure
with the same probabilities `p_ij,q_i`.

**Lemma 1 (deletion domination).** If

\[
 S=\sum_i\sum_j p_{ij}/q_i\le1,
 \tag{3}
\]

then `D` in (2) is positive semidefinite.

**Proof.** For every accepted configuration with `L_1=L>=1`, let `t` be its
first category with deficit one. Since `b_t>=2`, at least one row has appeared
by `t`: `N_t=b_t-1>=1`. Select such a row deterministically, for example the
least labelled row whose observed category `r` is at most `t`, and replace its
observation by `out`.

Before category `r`, all deficits are unchanged and none equals one, because
`r<=t` and `t` was the first deficit-one category. At and after `r`, every
deficit increases by one. Thus the image configuration has `L_1'=0`.
Its last deficit-two category is precisely `L_2'=L`: after `r` these are
exactly the old deficit-one categories, whose last is `L`; any deficit-two
category before `r` is earlier than `L`.

Consequently the negative rank-one matrix belonging to the original
configuration is exactly the positive rank-one matrix belonging to its image:
both are `v_[1,L] v_[1,L]^T`.

For a fixed image configuration `w`, every preimage is obtained by changing
one residual row `i` of `w` into one category `r`. Its probability weight is
`weight(w) p_ir/q_i`. The deterministic selection rule can only remove
preimages from this list. Hence the total weight of all preimages of `w` is
at most `S weight(w)`. Summing within each value of `L` proves

\[
 \Pr(E^c,L_1=L)\le
 S\Pr(E^c,L_1=0,L_2=L).
 \tag{4}
\]

Separate in (2) the positive configurations with `L_1=0` and combine their
rank-one terms with all the negative terms, using (4). Their resulting
coefficients are nonnegative. All remaining positive terms are already
positive semidefinite. This proves the lemma. No approximation or limiting
argument is used. ∎

If `u=w+h` and `v=w-h`, replacing the pair by `(w,w)` increases the event
probability by exactly `h^T D h`. Thus Lemma 1 certifies simultaneous
averaging of whole category vectors, not only one scalar probability.

There is also a splitting version. Replace one row with vector `v` by two
independent rows with vectors `v/2,v/2`. The probability gain is
`v^T D v/4`, with `D` computed for the unchanged rows. This is nonnegative
whenever (3) holds.

## 4. A dimension-free general crossing theorem

**Theorem 2 (fixed aggregate mass at most one).** Prescribe nonnegative
category totals `lambda_1,...,lambda_d`, whose sum is `R<=1`. Among all
independent `n`-row categorical experiments with these totals, the probability
of any crossing of fixed thresholds `b_j>=2` is maximized by identical rows:

\[
 p_{ij}=\lambda_j/n\quad(1\le i\le n).
 \tag{5}
\]

The supremum over all finite `n` is the crossing probability of independent
Poisson category counts with means `lambda_j`.

**Proof of the fixed-`n` claim.** The feasible polytope is compact. Among
maximizers choose one minimizing the variance of the row totals
`s_i=sum_j p_ij`. If these totals are not all equal, pair a maximum-total row
`i` with a minimum-total row `l`. Every background row has total at most `s_i`.
When `s_i<1`, its total odds satisfy

\[
 \sum_{h\notin\{i,l\}}\frac{s_h}{1-s_h}
 \le\frac{R-s_i-s_l}{1-s_i}\le1.
 \tag{6}
\]

If `s_i=1`, every background total is zero and the odds sum is zero directly.
Lemma 1 therefore permits averaging the two category vectors without lowering
the objective. This strictly decreases the variance of row totals, a
contradiction. All row totals consequently equal `R/n`.

Now among maximizers with these row totals choose one minimizing
`sum_i ||p_i||_2^2`. For any pair, the background total odds are

\[
 \frac{(n-2)R/n}{1-R/n}\le1
 \tag{7}
\]

when `n>=2`; `n=1` is trivial. Pair averaging preserves the row totals and the
aggregate category totals, cannot decrease the objective, and strictly reduces
the squared norm unless the two vectors agree. All vectors must agree, proving
(5).

Adding a zero row embeds any experiment into the next dimension, so the maxima
are nondecreasing. The multinomial category counts in (5) converge jointly to
independent Poisson variables as `n` tends to infinity. The event is on a finite
number of categories, and its probability converges, for example by total
variation Poisson approximation. This proves the supremum claim. ∎

This theorem includes all finite nested count boundaries at height at least
two; it is not restricted to a single tail probability or the BH boundary.
The restriction `b_j>=2` cannot be removed: for a threshold-one event, a single
row carrying all mass `R` gives rejection `R`, whereas the Poisson value is
`1-exp(-R)< R` for `R>0`.

## 5. BH truncation: concentration followed by symmetrization

Let `K>=2`, `m>=K`, and

\[
 0<\alpha\le\frac1{2K-1}.
 \tag{8}
\]

For independent compound p-values, let `T_(m,K)(alpha)` be the supremum of the
union of the first `K` BH crossing events. Write `p_ij` for the probability in
threshold bin `j`, `1<=j<=K`. Feasibility is exactly

\[
 p_{ij}\ge0,\quad\sum_jp_{ij}\le1,\quad
 \sum_i\sum_{j\le k}p_{ij}\le k\alpha\quad(1\le k\le K).
 \tag{9}
\]

Every array satisfying (9) is realized by atoms at `j alpha/m` and residual at
one; this satisfies the compound CDF condition at every real threshold.

The constraints can be saturated without decreasing rejection. First move
residual mass into bin `K` until its cumulative constraint is tight. Then move
mass from bin `K` into `K-1`, from `K-1` into `K-2`, and so forth until each
cumulative bound is tight. Each change moves a coordinate downward and
preserves independence, so rejection cannot decrease. There is enough mass at
each step and enough row slack: the total tested mass never exceeds
`K alpha<1`. The saturated arrays have each column total exactly `alpha`.

Fix all bins except the first. Acceptance as a function of any two first-bin
masses with fixed sum is strictly concave: its coefficient on their product
is the positive probability that the other rows accept when the pair is
residual. In particular this probability is at least the probability that all
other rows are residual, which is positive because every tested row mass is
at most `K alpha<1`. Both endpoints of the fixed-sum segment are feasible,
again because the whole tested mass is less than one. Hence a saturated
maximizer can be chosen with

\[
 p_{11}=\alpha,\qquad p_{i1}=0\quad(i\ge2).
 \tag{10}
\]

Fix the exceptional row's remaining probabilities

\[
 t_j=p_{1j}\in[0,\alpha],\quad 2\le j\le K,
 \qquad T=\sum_{j=2}^K t_j.
\]

For any pair of ordinary rows, the background's first-bin outcome is an
absorbing event and contributes zero to its kernel. Otherwise it is exactly
the product subprobability experiment of Lemma 1, on categories `2,...,K`,
with boundaries `2,...,K`. Its residual probabilities are at least
`1-K alpha`, and its aggregate later-bin probabilities total at most
`(K-1)alpha`. Consequently

\[
 S\le\frac{(K-1)\alpha}{1-K\alpha}\le1.
 \tag{11}
\]

Simultaneously averaging any pair of ordinary category vectors cannot lower
rejection. Among maxima choose one minimizing the sum of squared norms of the
ordinary vectors. Pair averaging strictly reduces this norm unless those
vectors agree. Therefore an optimum has

\[
 p_{ij}=\frac{\alpha-t_j}{m-1},
 \qquad i\ge2,\quad 2\le j\le K.
 \tag{12}
\]

Thus the exact finite-dimensional `mK`-variable extremal problem reduces to
`K-1` exceptional probabilities. There are no remaining optimized ordinary
row vectors. The entire cube `t in [0,alpha]^(K-1)` is feasible under (8),
since `alpha+T<=K alpha<1`.

### A sharper condition at a fixed exceptional vector

The uniform cube restriction (8) is sufficient, not necessary. For a fixed
exceptional vector write

\[
 \Lambda=(K-1)\alpha-T,
 \qquad A=\frac{T}{1-\alpha-T}.
\]

If `Lambda+A<=1`, the ordinary-row conclusion (12) follows by the same
maximum/minimum row-total argument as Theorem 2. When a largest ordinary row
of total `s` is paired with a smallest of total `r`, the background odds are
at most

\[
 A+\frac{\Lambda-s-r}{1-s}\le1,
\]

because `Lambda+A<=1` implies
`Lambda-s-r <= (1-A)(1-s)`.
After ordinary row totals have been equalized, the same bound permits vector
averaging. This is useful if a later argument localizes the exceptional total
`T` much more sharply than the whole cube.

## 6. Exact all-dimension Poisson variational formula

Let independent ordinary counts satisfy

\[
 Z_j\sim\operatorname{Poisson}(\alpha-t_j),\quad 2\le j\le K,
\]

and let `J` be an independent exceptional category, with probabilities
`Pr(J=1)=alpha`, `Pr(J=j)=t_j` for `2<=j<=K`, and
`Pr(J=out)=1-alpha-T`.
Define

\[
 F_K(\alpha,t)=\Pr\left\{
 \mathbf1\{J\le k\}+\sum_{j=2}^kZ_j\ge k
 \text{ for some }1\le k\le K\right\}.
 \tag{13}
\]

**Theorem 3.** Under (8),

\[
 \sup_{m\ge K}T_{m,K}(\alpha)
 =\max_{t\in[0,\alpha]^{K-1}}F_K(\alpha,t).
 \tag{14}
\]

**Proof.** The ordinary counts in (12) are multinomial from `m-1` identical
rows. They converge in total variation, uniformly over the compact cube, to
the independent Poisson counts in (13). A direct coupling gives total
variation error at most `Lambda^2/(m-1)` (a factor two would also suffice).
Indeed couple the total ordinary active count, binomial with parameters
`m-1,Lambda/(m-1)`, to a Poisson variable of mean `Lambda`, and condition on
the total count to use identical categorical labels with probabilities
`(alpha-t_j)/Lambda`. For `Lambda=0`, the two laws coincide.

Therefore maximization commutes with this uniformly controlled limit.
Adding a zero row embeds any lower-dimensional truncated experiment into a
higher-dimensional one by moving its atoms to the rescaled thresholds. Thus
the maxima are nondecreasing in `m`, and the limit equals their supremum.
This proves (14). ∎

The dependence of (13) on `t` is explicit and finite. Let `A_0` denote the
integer occupancy vectors satisfying `sum_(j<=k) z_j <= k-1` for every
`2<=k<=K`. Let `A_r` denote those satisfying the stronger bound `k-2` at all
`k>=r` and the old bound before `r`. Put

\[
 H_r(\lambda)=\sum_{z\in A_r}\prod_{j=2}^K\frac{\lambda_j^{z_j}}{z_j!},
 \quad r=0,2,\ldots,K.
\]

These sums are finite because their final total counts are at most `K-1` or
`K-2`. With `lambda_j=alpha-t_j`,

\[
 1-F_K(\alpha,t)
 =e^{-\Lambda}\left[(1-\alpha-T)H_0(\lambda)
                  +\sum_{r=2}^Kt_rH_r(\lambda)\right].
 \tag{15}
\]

This is a compact finite polynomial-exponential optimization, not a simulation
or a restriction to a chosen lower-bound family.

## 7. A certified interval for the full BH extremum

Let `M_infinity(alpha)=sup_(m>=1) M_m(alpha)` be the full global-null envelope,
and put `V_K(alpha)` equal to the right side of (14). Every truncated law
achieving (or approximating) `V_K` is an admissible full-BH law, so
`M_infinity>=V_K`. For the converse, any independent compound law obeys
`E N_k<=k alpha` for every threshold. Exponential Markov at
`theta=log(1/alpha)>0` gives

\[
 \Pr(N_k\ge k)\le\rho^k,
 \qquad\rho=\alpha e^{1-\alpha}<1.
\]

The crossing events after `K` therefore have combined probability at most
`rho^(K+1)/(1-rho)`, uniformly in the number of hypotheses and in their laws.
Together with (14),

\[
 \boxed{V_K(\alpha)\le M_\infty(\alpha)
 \le V_K(\alpha)+\frac{\rho^{K+1}}{1-\rho}.}
 \tag{16}
\]

The upper endpoint may of course be truncated at one. Cases with `m< K` embed
in dimension `K`, so they are covered as well. Thus (16) is a controlled
finite-level approximation to the complete extremum, with all dimensions and
all independent compound laws covered. It is not just a Taylor coefficient.


### 7.1. A sharper factorial tail and finite-dimension witnesses

For independent Bernoulli indicators with total mean at most k alpha,

\[
 \Pr(N_k\ge k)\le\mathbb E\binom{N_k}{k}
 \le\frac{(k\alpha)^k}{k!}.
\]

The last inequality follows by expanding the elementary symmetric polynomial and allowing repeated indices in the k-th power of the sum. For a_k=(k alpha)^k/k!,

\[
 \frac{a_{k+1}}{a_k}=\alpha(1+1/k)^k\le e\alpha.
\]

Hence, for alpha<1/e, the tail in (16) can be replaced by

\[
 \tau_K(\alpha)=\min\left\{
 \frac{(\alpha e^{1-\alpha})^{K+1}}{1-\alpha e^{1-\alpha}},\quad
 \frac{((K+1)\alpha)^{K+1}}{(K+1)!(1-e\alpha)}
 \right\}.
 \tag{17}
\]

In particular, at alpha=0.05, K=10 is allowed, and the second expression is less than 4.040e-11. This is the analytic truncation error; it is not an assertion that the K=10 numerical optimization has been certified. The certificates below use K=6 and K=5 and include their corresponding larger tails explicitly.

Uniform Poisson approximation in Theorem 3 also proves

\[
 0\le V_K(\alpha)-T_{m,K}(\alpha)
 \le\frac{((K-1)\alpha)^2}{m-1}\qquad(m\ge K).
 \tag{18}
\]

Thus every value below V_K can be witnessed by a finite admissible product law with an explicit dimension bound. The full M_m differs from T_{m,K} by a nonnegative amount at most tau_K. These are distributional probability bounds, not claims that finite enumeration proves the general theorem.

For completeness, the Poisson-approximation constant used here follows from an elementary coupling. The total variation distance between Bernoulli(p) and Poisson(p) is p(1-exp(-p)) <= p^2. Couple n such pairs independently, and assign the same categorical label whenever the numbers of points match. For a total tested mean Lambda this gives error at most n(Lambda/n)^2=Lambda^2/n. Marking by the bin probabilities yields exactly the categorical/independent-Poisson comparison used in (18).

### 7.2. Accuracy beyond every fixed Taylor order

For small alpha take K=floor((1+1/alpha)/2). This satisfies the condition of Theorem 3, and K+1 >= 1/(2 alpha). For e alpha <= 1/2, (17) implies

\[
 0\le M_\infty(\alpha)-V_K(\alpha)
 \le 2(e\alpha)^{K+1}
 \le 2\exp\left\{-\frac{\log(1/(e\alpha))}{2\alpha}\right\}.
 \tag{19}
\]

The right side is o(alpha^r) for every fixed real r>0, since its logarithm divided by log(1/alpha) tends to negative infinity. Unlike a finite-order expansion with an unknown remainder constant, (19) supplies an explicit finite-level envelope. The parameter dimension of V_K increases with the requested accuracy; no constant-dimensional exact formula for every alpha is claimed.

### 7.3. Effective approximation at every level below one

The following result is independent of the Poisson-anchor structural theorem. It applies to every `0< alpha<1`, with no low-level restriction. In this subsection let C_K(alpha)=rho(alpha)^(K+1)/(1-rho(alpha)) denote the Chernoff tail from (16), and use the finite-array constraints (9) with all m bins. The dimension embedding from Theorem 3 also applies to the complete BH event.

**Theorem 4 (all-level finite approximation).** Let `K>=1`, let `N=2L` be an even integer, and assume

\[
 N\ge K,\qquad L\ge K\alpha.
\]

Then

\[
 0\le M_\infty(\alpha)-M_N(\alpha)
 \le \frac{4(K\alpha)^2}{N}+C_K(\alpha).
 \tag{20}
\]

**Categorical–Poisson lemma.** Let `X` take values `0,e_1,...,e_K`, with probabilities `1-s,p_1,...,p_K`, where `s=sum p_j<=1`. Let `Y` have independent Poisson coordinates of means `p_j`. Then

\[
 d_{\rm TV}(X,Y)=s(1-e^{-s})\le s^2.
 \tag{21}
\]

Indeed `X` has greater mass than `Y` precisely at the single-arrival states. The sum of their mass differences there is `s-s exp(-s)`. At zero the Poisson mass is at least `1-s`; at multiple-arrival states only the Poisson law has positive mass. This proves the equality. Tensoring independent maximal couplings and then applying the summation map shows that the total-variation distance between sums of independent categorical rows and the Poisson vector with their aggregate means is at most the sum of the squares of the row totals. This is the usual elementary law-of-small-numbers estimate; no novelty is claimed for (21).

**Proof of Theorem 4.** Fix any admissible finite array, padding dimensions if necessary so that it has at least `K` tested bins. Retain only those first `K` bins and write `s_i=sum_{j<=K}p_ij`. Their total is at most `B=K alpha`.

Keep unchanged every row with `s_i>B/L`. There are at most `L-1` such heavy rows, since `L` of them would have total greater than `B`. Let `mu_j` be the aggregate bin-`j` mass of the remaining light rows and `S=sum_j mu_j<=B`. Replace all light rows by exactly `L` identical categorical rows with probabilities `mu_j/L` and residual probability `1-S/L`. These are valid rows because `S/L<=B/L<=1`.

The old and new light groups have the same aggregate bin masses. The old group is within total variation

\[
 \sum_{i\text{ light}}s_i^2\le (B/L)S\le B^2/L
\]

of the common Poisson vector, by (21). The new group is within `S^2/L<=B^2/L` of the same vector. The triangle inequality gives an error at most `2B^2/L=4B^2/N` for every event of their summed counts. The unchanged heavy rows can be coupled identically, so the same bound applies after including them.

There are at most `2L-1` rows in the replacement. Pad to `N=2L`, place bin masses at `j alpha/N`, `j<=K`, and residual masses at one. Aggregate masses are unchanged, so the complete finite-array feasibility constraints hold. Crossings after `K` add nothing to this particular finite construction: with no atoms in later bins, a later crossing would already have crossed at `K`. It is therefore an admissible `N`-dimensional law whose full rejection probability differs from the original first-`K` crossing probability by at most `4B^2/N`.

Adding the original late-crossing error (16), maximizing the `N`-dimensional law, and then taking the supremum over all original dimensions proves the upper inequality in (20). The lower inequality follows from the definition of the supremum. ∎

For any fixed `a<1`, take `K` proportional to `log N / log(1/rho(a))`. Formula (20) then yields a completely explicit uniform `O_a((log N)^2/N)` convergence rate for `0< alpha<=a`. This is not claimed to be the sharp dimension-convergence rate.

#### A fully finite rational hierarchy

For rational `alpha` and mesh `h=1/q`, maximize the crossing polynomial over all `N` by `N` arrays whose entries are multiples of `h` and satisfy the complete finite-array feasibility constraints. Call this finite maximum `G_{N,h}(alpha)`. Rounding every tested probability of an arbitrary feasible array down to the grid preserves all constraints and moves at most `N^2 h` total probability to residual values. The product coupling bound therefore gives

\[
 G_{N,h}(\alpha)\le M_N(\alpha)\le G_{N,h}(\alpha)+N^2h.
\]

Combining with (20),

\[
 G_{N,h}(\alpha)\le M_\infty(\alpha)
 \le G_{N,h}(\alpha)+N^2h+4(K\alpha)^2/N+C_K(\alpha).
 \tag{22}
\]

Every lower witness in (22) is an actual finite product law; every upper error is explicit. For a requested rational accuracy `epsilon>0`, choose `K` to make the tail at most `epsilon/3`, an even `N` at least `12(K alpha)^2/epsilon` and satisfying the preceding size restrictions, and `h<=epsilon/(3N^2)`. The resulting finite enumeration has error at most `epsilon`.

One can replace the irrational `rho` in this prescription by a rational upper bound `r<1`, obtained by successively refining an upper exponential series for `alpha exp(1-alpha)`. Such an `r` exists for every rational `alpha<1`. The general enumeration is extremely expensive and is **not** presented as the practical calibration algorithm. Its contribution is an effective approximation theorem with a finite feasible witness and a certified upper error at every level, rather than only an unspecified compactness limit.

### 7.4. Existence and uniqueness of the optimal calibration

**Theorem 5 (strict calibration curve).** Extend `M_infinity(0)=0`. Then `M_infinity` is continuous and strictly increasing on `[0,1)`, is less than one at every level below one, and tends to one as `alpha` tends to one. Every error target `0< delta<1` has a unique nominal level `a_delta` satisfying

\[
 M_\infty(a_\delta)=\delta.
 \tag{23}
\]

For computable targets this inverse can be enclosed to arbitrary accuracy using (22) and rational levels. To avoid an undecidable equality test in naive bisection, enumerate rational pairs with separation below the requested accuracy and dovetail refinements of the bounds for both values and for the target. Stop at a pair whose left upper bound is strictly below the target and whose right lower bound is strictly above it. Continuity and strict monotonicity guarantee such a pair around the unique root and eventual certification of both strict inequalities. No claim of efficient general inversion is made.

**Uniform positive acceptance.** For any finite independent array, the events `E_k={N_k< k}` are all coordinatewise increasing in the p-values. Product measures positively associate increasing functions. A short proof starts from the one-variable identity

\[
 \operatorname{Cov}(f(X),g(X))
 =\tfrac12 E[(f(X)-f(X'))(g(X)-g(X'))]\ge0
\]

for an independent copy `X'`, and uses conditional covariance and induction on the number of independent variables. Repeatedly applying association to indicators gives `P(intersection E_k)>=product P(E_k)`.

Markov and the Chernoff bound respectively imply `P(E_k^c)<=alpha` and `P(E_k^c)<=rho(alpha)^k`. Thus

\[
 1-M_m(\alpha)\ge
 \prod_{k=1}^m[1-\min\{\alpha,\rho(\alpha)^k\}]
 \ge b(\alpha):=\prod_{k=1}^\infty[1-\min\{\alpha,\rho(\alpha)^k\}]>0.
 \tag{24}
\]

The infinite product is positive because every factor is positive and the sum of its deficits is finite. Taking the dimension supremum proves `M_infinity(alpha)<1` uniformly in dimension.

**Local Lipschitz continuity.** Fix `0< alpha< beta<=a<1` and any feasible `beta`-array. Independently retain each non-residual observation with probability `q=alpha/beta`; otherwise replace it by a residual. Reposition the retained bin-`j` masses at `j alpha/m`. All cumulative masses are multiplied by `q`, so the new law is feasible at `alpha`.

On an outcome with first crossing index `J`, choose any `J` coordinates witnessing that crossing. If all are retained, the crossing persists. Hence the decrease in crossing probability is at most

\[
 E[(1-q^J)1_{\{\mathrm{crossing}\}}]
 \le (1-q)\sum_{j\ge1}j\Pr(J=j)
 \le\frac{\beta-\alpha}{\beta}\frac{\rho(\beta)}{(1-\rho(\beta))^2}
 \le\frac{e}{(1-\rho(a))^2}(\beta-\alpha).
 \tag{25}
\]

Taking suprema, and using monotonicity in the level, proves a common Lipschitz bound on `[0,a]`. At zero the same conclusion follows directly by the Chernoff sum, or by taking a decreasing positive sequence in (25).

**Strict monotonicity.** Given a feasible `m`-array at `alpha` and `beta>alpha`, add one independent row that takes the first new threshold with probability `d=beta-alpha` and is otherwise residual. Place each old bin-`j` mass at `j beta/(m+1)`. For `k<=m`, the new aggregate prefix mass is at most `k alpha+d<=k beta`; the final constraint also holds. This is an admissible `(m+1)`-dimensional law. If the old crossing probability is p, the new probability is exactly d+(1-d)p, because the new first-bin occurrence triggers a crossing and, when it does not occur, the old crossing events are unchanged. Thus

\[
 M_\infty(\beta)\ge M_\infty(\alpha)
 +(\beta-\alpha)[1-M_\infty(\alpha)]>M_\infty(\alpha),
 \tag{26}
\]

where (24) supplies strictness. Finally `M_infinity(alpha)>=alpha` from a one-coordinate uniform law. Continuity, strict monotonicity, and the endpoint limits prove (23). ∎


## 8. A global certificate over the whole anchor box

The numerical upper bounds use (15), not a concavity assumption. Write A=sum_{j=2}^K t_j and c=(K-1)alpha, so the survival probability is exp(A-c)Q(t). The polynomial Q has rational coefficients whenever alpha is rational. Equivalently, enumerate all accepted ordinary count vectors z with cumulative sums at most k-1. If L(z) is the last k>=2 where this cumulative sum equals k-1, or 1 if none exists, then

\[
 Q(t)=\sum_{z\text{ accepted}}
 \left(1-\alpha-\sum_{r=2}^{L(z)}t_r\right)
 \prod_{j=2}^K\frac{(\alpha-t_j)^{z_j}}{z_j!}.
 \tag{27}
\]

Indeed an exceptional arrival at r causes a crossing exactly when r<=L(z); its first-bin arrival always causes a crossing. The final count bound makes this a finite polynomial of total degree at most K. Formula (27) also proves its nonnegativity on the feasible cube.

To prove V_K(alpha)<=U, it is enough to prove

\[
 Q(t)\ge (1-U)e^{c-A}\quad\text{throughout }[0,\alpha]^{K-1}.
\]

The certificates use an explicit rational upper bound E_14(c) for exp(c):

\[
 E_{14}(c)=\sum_{r=0}^{14}\frac{c^r}{r!}
 +\frac{c^{15}}{15!(1-c/16)}\qquad(0\le c<16).
\]

The geometric remainder bound follows because every successive exponential-series term after degree 14 has ratio at most c/16. The even Taylor polynomial T_8(-A)=sum_{r=0}^8(-A)^r/r! is an upper bound for exp(-A) for every A>=0, by the signed Lagrange remainder. It is positive because it bounds that positive exponential. Consequently the sufficient polynomial inequality is

\[
 P(t):=Q(t)-(1-U)E_{14}(c)T_8(-A)\ge0.
 \tag{28}
\]

Every coefficient in (28) is rational. For the numerical cases K=5 or K=6 below, (28) has total degree at most 8. Rescale t_j=alpha x_j to the unit cube and expand in a tensor Bernstein basis of degree 8 in each variable. For a larger K one would use an even Taylor degree at least K and raise the Bernstein degree accordingly; no larger-K numerical certificate is claimed here. For a polynomial with power coefficients c_r, its Bernstein coefficient at multi-index k is

\[
 b_k=\sum_{r\le k}c_r\prod_j
 \frac{\binom{k_j}{r_j}}{\binom8{r_j}}.
 \tag{29}
\]

Nonnegative Bernstein coefficients imply a nonnegative polynomial because each basis function is nonnegative and they sum to one. A complete binary subdivision tree partitions the cube into dyadic boxes. The de Casteljau midpoint transformations preserve (29) exactly. Clearing all denominators reduces every leaf verification to integer comparisons. Each internal node has both children, so the checked leaves cover the entire cube; a favorable finite grid or a local optimizer is not used as proof.

The supplied standalone replay routine reconstructs Q, the rational exponential bounds, the integer root coefficients, and every subdivision. Floating-point calculations may propose a subdivision during discovery, but they do not determine its acceptance. The saved certificate and its replay use exact rational/integer arithmetic for every logical inequality.

## 9. Feasible lower bounds for excluding larger nominal levels

The following previously derived lower family is retained with its proof because it is used in the certified inverse bounds. For 0< alpha<1 and 0<=delta<=min(alpha,1-alpha), set

\[
 L(\alpha,\delta)=1-(1-\alpha)e^\delta
 \left[\delta+(1-\alpha-\delta)(e^\alpha-\delta)\right].
 \tag{30}
\]

Then M_infinity(alpha)>=L(alpha,delta). For finite m>=2, put mass alpha and delta at alpha/m and 2alpha/m in one coordinate; put mass (alpha-delta)/(m-1) at 2alpha/m and alpha/(m-1) at each later threshold in every ordinary coordinate. Put all remaining mass at 1. All displayed masses are nonnegative. Every threshold bin has aggregate mass alpha, so the compound CDF condition holds at and between thresholds. Independence is imposed directly.

As m grows, the ordinary counts after the first bin converge to independent increments X_1~Poisson(alpha-delta), X_j~Poisson(alpha) for j>=2. With S_n=sum_{j<=n}X_j, let A(delta)=Pr(exists n>=1:S_n>=n) and B(delta)=Pr(exists n>=1:S_n>=n+1). For each fixed truncation horizon, first let m tend to infinity. The common Chernoff tail from Section 7 then bounds the omitted crossings uniformly in m and passes these finite-horizon limits to the infinite-horizon crossing probabilities.

At delta=0, A(0)=alpha by the independent-uniform Simes identity. A short proof is as follows. For N independent uniforms, let R_i be the BH rejection count after replacing coordinate i by zero. It is independent of that coordinate. The event that i is rejected is exactly {U_i<=alpha R_i/N}, and on it the original rejection count equals R_i: otherwise the alleged larger crossing after replacement already existed before replacement. Summing E[1{i rejected}/(R vee 1)] over i therefore gives alpha. Finite Poisson convergence and the common geometric tail give A(0)=alpha. Conditioning on X_1=0 yields A(0)=1-exp(-alpha)+exp(-alpha)B(0), so B(0)=1-(1-alpha)exp(alpha).

Poisson differentiation gives d/dlambda E h(Z_lambda)=E[h(Z_lambda+1)-h(Z_lambda)] for a bounded h. Here only X_1 has mean alpha-delta. Adding one makes the A event occur immediately, and converts the B event to A. Thus

\[
 A'(\delta)=-(1-A(\delta)),\qquad
 B'(\delta)=-(A(\delta)-B(\delta)).
\]

Solving gives A(delta)=1-(1-alpha)exp(delta) and B(delta)=1-(1-alpha)exp(delta)(exp(alpha)-delta). The finite laws' rejection probabilities converge to alpha+delta A(delta)+(1-alpha-delta)B(delta), which is (30). The derivative identity follows by differentiating an absolutely convergent Poisson series for a bounded function; no uncontrolled differentiation of a time-index sum is required. Apply it first for delta< alpha; the endpoint delta=alpha follows by continuity of the bounded Poisson expectation and of the displayed formulas.

The inverse certificates take the rational delta=alpha^2+alpha^3/2, which lies in the required interval for the stated alpha values. Replacing exp(alpha) and exp(delta) by rational exponential upper bounds in (30) gives a rigorous lower bound on L. The bracket inside (30) and its coefficients are nonnegative at these inputs, so the substitution has the asserted direction. Strict lower bounds above the target certify failure at those nominal levels for some finite product distribution, by convergence of the displayed admissible finite family.

The certificates also provide an explicit finite dimension, without relying only on an unspecified limit. Take m=10^9 and truncate the same finite construction at J=12. The ordinary Poisson intensity in these bins is Lambda=(J-1)alpha-delta. The categorical–Poisson bound (21) gives a total-variation error at most Lambda^2/(m-1). The limiting full crossing probability loses at most the factorial tail tau_12(alpha) when truncated. The finite full probability is at least its truncated probability. Consequently the actual finite product law has rejection probability at least

\[
 L(\alpha,\delta)-\tau_{12}(\alpha)
 -\frac{(11\alpha-\delta)^2}{10^9-1}.
 \tag{31}
\]

The same factorial bound applies to the independent Poisson counts and exceptional Bernoulli contribution, because their factorial moment generating function is coefficientwise bounded by the exponential with total mean at most k alpha. All three opposite endpoints below satisfy e alpha<1. Replacing the exponentials and e by the same rational upper bounds gives a strict finite-witness margin at each endpoint. The large dimension is a worst-case mathematical witness, not a sample-size recommendation.


## 10. Certified nearly optimal nominal levels

For a target q define

\[
 \alpha_q^*=\sup\{\alpha\in[0,1):M_\infty(\alpha)\le q\}.
\]

Theorem 5 identifies alpha_q^* as the unique solution of M_infinity(alpha)=q. Thus one certified safe nominal level and one strictly unsafe nominal level rigorously enclose it, with a strict upper endpoint. No uniqueness of the optimizing product distribution is assumed.

The following endpoints and bounds are outward-rounded displays of exact rational certificate results. Safe endpoints include the full factorial tail in (17).

| Target q | Certified safe alpha | K | Upper bound on complete M_infinity at safe alpha | Certified unsafe alpha | Lower bound on M_infinity at unsafe alpha |
| --- | --- | --- | --- | --- | --- |
| 0.01 | 0.009950653 | 5 | <0.009999999965 | 0.009950654 | >0.010000000396 |
| 0.05 | 0.04882564 | 6 | <0.049999998633 | 0.04882580 | >0.050000009602 |
| 0.10 | 0.095497 | 5 | <0.099999880389 | 0.0955565 | >0.100000059708 |

Consequently

\[
 \begin{aligned}
 0.009950653&\le\alpha_{0.01}^*<0.009950654,\\
 0.04882564&\le\alpha_{0.05}^*<0.04882580,\\
 0.095497&\le\alpha_{0.10}^*<0.0955565.
 \end{aligned}
 \tag{32}
\]

The widths are 1e-9, 1.6e-7, and 5.95e-5 respectively. The three global polynomial certificates use 9, 16, and 18 dyadic leaves. The explicit finite-law lower bounds (31) at the unsafe endpoints are respectively greater than 0.010000000384, 0.050000009316, and 0.100000054984; all remain above their target. The numbers of leaves record the actual proof artifact; they do not measure the mathematical value of the result.

For context, inversion of the stronger published bound (B) gives approximately 0.0099495038622 and 0.0486901880289 at those targets. The improvement in the safe nominal level is modest: about 0.01155% and 0.2782% relative to these respective baselines. The substantive advance is that a verified feasible counterexample lies almost immediately above each safe endpoint, thereby resolving the best universal calibration to the displayed tolerance. No claim about power under alternatives follows from these nominal-level comparisons.

## 11. Further consequences, sharpness, and scope

### 11.1. Sharp universal odds condition and a quantitative gain

The deletion proof gives the more explicit inequality

\[
 h^TDh\ge(1-S)\sum_{L\ge1}
 \Pr(E^c,L_1=0,L_2=L)\left(\sum_{r\le L}h_r\right)^2.
 \tag{33}
\]

It follows by retaining the uncancelled fraction of each positive prefix matrix; the other positive interval matrices are discarded. The condition S<=1 cannot be enlarged as a universal sufficient condition in terms of S alone. For one category and threshold two, take a single background Bernoulli variable of parameter p=S/(1+S). The scalar two-row kernel is 1-2p=(1-S)/(1+S), which is negative for every S>1. This proves sharpness of the matrix criterion, not sharpness of every range bound subsequently obtained from it.

### 11.2. A nonlinear two-time alarm under heterogeneous event times

Consider independent units, each of which can have at most one observed event during a fixed monitoring period. Its event time may have any unit-specific distribution; absence of an event is the residual outcome. Suppose the aggregate probability of an early event is a, and the aggregate probability of an event in a later part of the period is b, with a+b<=1. Raise an alarm if at least two events occur early, or at least four occur by the end. Individual event probabilities and early/late proportions need not agree across units.

Theorem 2 gives an exact robust answer. For each fixed number n of units, identical early/late probabilities (a/n,b/n) maximize alarm risk. Over all n the maximum limiting risk is

\[
 1-e^{-(a+b)}\left[
 1+(a+b)+ab+\frac{b^2}{2}+\frac{ab^2}{2}+\frac{b^3}{6}
 \right].
 \tag{34}
\]

To verify (34), independent Poisson early and late counts must satisfy Z_early<=1 and Z_early+Z_late<=3 to avoid alarm. Summing their probabilities gives the displayed polynomial. The finite-n sharp value is

\[
 \sum_{\substack{r\in\{0,1\},\ s\ge0\\r+s\le\min(3,n)}}
 \frac{n!}{r!s!(n-r-s)!}(a/n)^r(b/n)^s
 (1-(a+b)/n)^{n-r-s}
\]

for the no-alarm probability; subtract it from one. Use the usual convention 0^0=1 for boundary probabilities. This is an exact minimax calibration of a nonlinear monitoring boundary from aggregate event-time information, with no BH levels or p-value assumptions. It illustrates the theorem's range; it is not an empirical study of a monitoring system.

### 11.3. Density-compound and support-line transfer

The compound and exact density-compound global-null envelopes coincide. To see this, for any compound product law let H(u)=m^{-1}sum_i F_i(u), and let V_i be fresh independent uniforms. Set

\[
 U_i=H(P_i-)+V_i[H(P_i)-H(P_i-)].
\]

The randomized distributional transform of a draw from the average distribution is uniform. Hence m^{-1}sum_i Pr(U_i<=u)=u for all u; each component is absolutely continuous because their positive mixture is uniform. The averaged density is exactly one. Moreover U_i<=H(P_i)<=P_i almost surely, so BH rejection is not lost. Independence is preserved by the separate transforms. The converse inclusion follows by integrating the average-density constraint. This is the standard average-CDF/randomized-transform argument and is not asserted as new.

With the support-line rule using the largest minimizing rank, its rejection set is nonempty exactly when min_{k>=1}(P_(k)-alpha k/m)<=0. This is the BH nonempty-rejection event. Under the global null its boundary FDR therefore has the same envelope and the same calibration (32), as in the event identity of [2]. The statement does not extend the result to arbitrary mixed-null BH or support-line errors.

### 11.4. Remaining boundaries

The finite-threshold characterization is exact under its explicit K-alpha condition. A simple closed formula for the complete BH curve at every alpha in (0,1) remains open. Theorem 4 provides a convergent certified finite hierarchy at all such levels, but its unrestricted enumeration is intentionally expensive. The practical small-level method (17) is an enclosure, not a closed formula. The rare-total-mass assumption in Theorem 2 is essential to its stated proof. It cannot be dropped altogether: two deterministic hits have probability one of crossing threshold two at total mean two, whereas a Poisson variable of mean two does not. The exact maximal range beyond R<=1 is not asserted.

The independence assumption is essential throughout. The verification here is a complete written proof with exact-arithmetic numerical certificates. It is not a proof-assistant kernel verification or a claim of external peer review.

## 12. References and comparison limits

1. Rina Foygel Barber and Richard J. Samworth (2026), *False discovery rate control with compound p-values*, Journal of the Royal Statistical Society Series B: Statistical Methodology, qkag116. DOI: https://doi.org/10.1093/jrsssb/qkag116. Publisher main text and supplementary F.5 were checked; (B) uses the nested CDF setting of the present problem.
2. Jierui Zhu, Rina Foygel Barber and Nikolaos Ignatiadis (2026), *A Local False Discovery Rate Framework for Compound p-values*, arXiv:2611.24555v1. https://arxiv.org/abs/2611.24555. The global-null transfer uses Remark 3.7 and its proof; this is a preprint, not a claimed journal publication.
3. Bruce Levin and Erik Learned-Miller (2024), *Log-concavity of multinomial likelihood functions under interval censoring constraints on frequencies or their partial sums*, Statistics & Probability Letters 207, 110039. DOI: https://doi.org/10.1016/j.spl.2024.110039. Primary preprint: https://arxiv.org/abs/2311.02763.
4. Petter Brändén and June Huh (2020), *Lorentzian polynomials*, Annals of Mathematics 192(3), 821–891. DOI: https://doi.org/10.4007/annals.2020.192.3.4. The established Hessian-signature theory is background, not a substitute for Lemma 1.
5. Wassily Hoeffding (1956), *On the distribution of the number of successes in independent trials*, Annals of Mathematical Statistics 27(3), 713–721. DOI: https://doi.org/10.1214/aoms/1177728178. Classical scalar comparisons are also explicitly used in [1].
6. P. J. Bickel and W. R. van Zwet (1980), *On a theorem of Hoeffding*, in Asymptotic Theory of Statistical Tests and Estimation, Academic Press, pp.307–324. The original full chapter was not retrieved. Author bibliographic records and the coauthored account *Willem van Zwet's Research*, Annals of Statistics 49(5) (2021), DOI https://doi.org/10.1214/21-AOS2060, were checked. We do not assert that every result in the inaccessible chapter has been excluded.
7. Yossef Rinott (1973), *Multivariate majorization and rearrangement inequalities with some applications to probability and statistics*, Israel Journal of Mathematics 15, 60–77. DOI: https://doi.org/10.1007/BF02771774. Metadata and the abstract were retrieved, not the original full text. The verified iid category-parameter majorization consequence is distinct from fixed-column heterogeneous-row averaging; this is a bounded comparison.
8. R. J. Simes (1986), *An improved Bonferroni procedure for multiple tests of significance*, Biometrika 73(3), 751–754. DOI: https://doi.org/10.1093/biomet/73.3.751. The particular uniform identity needed in Section 9 is proved there directly.

The comparison distinguishes obtained primary full text, accessible primary metadata, and inaccessible older material. It supports a bounded novelty assessment; it is not a certification of worldwide priority. The original same-project cubic, stability, low-dimensional, two-threshold and Poisson-family statements are retained with their original proofs in the accompanying mathematical record. Appendix A reproduces the latest quartic baseline in full so that its correct conclusions and explicit proof obligations remain available with this continuation.

# Appendix A. Retained uniform fourth-order expansion

Let \(P_1,\ldots,P_m\) be mutually independent, with values in \([0,1]\), and assume \(\sum_i\Pr(P_i\le t)\le mt\) for \(t\in[0,1]\). We work under the global null. Write \(M_m(\alpha)\) for the largest probability that Benjamini–Hochberg at level \(\alpha\) rejects at least once. This event occurs if the number of coordinates at or below \(j\alpha/m\) is at least \(j\) for some \(j\).

**Theorem.** There are absolute constants \(C,\alpha_0>0\) such that for all \(m\ge2\) and \(0<\alpha\le\alpha_0\),
\[
 \left|M_m(\alpha)-\left[
   \alpha+\frac{m-1}{2m}\alpha^2
   -\frac{(m-1)(m-2)}{6m^2}\alpha^3
   +\frac{(m-1)(m-2)(7m-9)}{24m^3}\alpha^4
 \right]\right|\le C\alpha^5 .
 \tag{1}
\]
Consequently,
\[
 \sup_{m\ge1}M_m(\alpha)=\alpha+\tfrac12\alpha^2
                          -\tfrac16\alpha^3+\tfrac7{24}\alpha^4+O(\alpha^5).
 \tag{2}
\]
A law attaining the expansion in (1) puts the whole first-bin quota in one coordinate, allocates the third and fourth quotas uniformly, and perturbs the second-bin allocation at order \(\alpha\) in its normalized vector. The construction and error bound work when \(m\) depends on \(\alpha\).

### Reduction to four bins

Let \(k=\min(m,4)\). For each \(1\le j\le k\) record the probability in the \(j\)-th consecutive threshold bin, using \([0,\alpha/m]\) for the first. These bins have aggregate cumulative mass at most \(j\alpha\). Any nonnegative array with those bounds and row mass at most one is realized by putting each bin's probability at its right threshold, with residual at one. This realizes the continuum compound condition. The event of crossing one of the first \(k\) thresholds depends only on the array.

For any \(j\ge5\), independence and the factorial-moment bound give
\[
 \Pr(\#\{i:P_i\le j\alpha/m\}\ge j)
 \le (j\alpha)^j/j!\le(e\alpha)^j.
\]
Thus the largest probability for the first \(k\) thresholds differs from \(M_m(\alpha)\) by a nonnegative number bounded by \(2(e\alpha)^5\) for \(e\alpha\le1/2\).

Maximize the first-\(k\) probability with all \(k\) bounds saturated. This causes no loss because one can first transfer residual mass into bin \(k\) until its bound is saturated, then successively transfer excess mass down to saturate bins \(k-1,\ldots,1\). Every change moves mass down a coordinate's possible values, so crossing probability is nondecreasing. There is always room in the rows because the total tested mass throughout is at most \(k\alpha<1\). At saturation each bin has total mass \(\alpha\).

Fix all bins except bin one at a saturated optimum. In a pair of rows \(i,j\), vary their first-bin probabilities with fixed sum, withdrawing or adding each change to the residual. The probability of *acceptance* has a strictly positive coefficient on the product of the two varying probabilities. Indeed, acceptance excludes bin-one observations altogether, so the coefficient is the conditional acceptance probability when both rows are residual. This is at least the probability all other rows are residual, which is at least \(1-k\alpha>0\). Along the fixed-sum segment the acceptance polynomial is strictly concave. Its minimum cannot be interior, and both endpoints fit the row constraints. Thus first-bin mass in any saturated maximizer is concentrated in a single row, which we label one.

For \(m=2\) this reduction gives \(\alpha+\alpha^2 b_1b_2\), where \(b\) is the normalized second-bin mass vector. Its maximum is \(\alpha+\alpha^2/4\). In the rest of the proof \(m\ge3\), and \(a=e_1,b,c,d\) are the normalized vectors of the first four bins, omitting \(d\) when \(m=3\). Each present vector is in the probability simplex. Let \(W\) be their first-\(k\) rejection probability.

### Uniform polynomial expansion

Let \(e_j(z)\) denote the \(j\)-th elementary symmetric polynomial of the entries of \(z\), and \(z_{-i}\) denote deletion of coordinate \(i\). There is a polynomial expansion
\[
 \begin{split}
 W&=\alpha+\alpha^2 e_2(b)+\alpha^3H_3(b,c)
                +\alpha^4H_4(b,c,d)+O(\alpha^5),\\
 H_3(b,c)&=-2e_3(b)-e_2(b_{-1})+e_3(c)+\sum_i b_i e_2(c_{-i}).
 \end{split}
 \tag{3}
\]
The coefficient of degree two counts second-threshold crossings with two bin-two observations. At degree three, the probability of at least two bin-two observations is \(\alpha^2 e_2(b)-2\alpha^3 e_3(b)+O(\alpha^4)\), by expansion over two or three coordinates. The correction for overlaps with bin one is \(\alpha^3 e_2(b_{-1})\). The remaining third-threshold crossings at degree three have either three bin-three observations or one bin-two and two bin-three observations. This gives the displayed cubic coefficient.

We record two uniform controls on (3). View an individual coordinate law as \(\delta_{\rm out}+\alpha\sum_{j\le k}v_{ji}(\delta_j-\delta_{\rm out})\), where \(v_j\) is its normalized vector over the coordinates. Expand the product of these signed measures against the indicator of crossing. The absolute coefficient of degree \(r\) is at most \((2k)^r/r!\) by total variation and the sum of all tested masses. Hence the \(O(\alpha^5)\) constant in (3) is independent of \(m\) and the arrays.

Also, varying \(b,c\) on their simplexes with \(d\) fixed changes \(H_4\) by at most a constant times the sum of the Euclidean changes of \(b,c\). To see this, the degree-four terms are linear combinations of sums of products of four prescribed bin types over distinct ordered indices. Their coefficients depend only on the bin types because the event is invariant under permuting coordinate labels. The number of types and their coefficient bounds are absolute. When one position is changed by a difference vector \(v\) of total mass zero, the contribution would vanish if that index were allowed to coincide with the three others. The omitted collisions have absolute contribution at most
\(\sum_\ell\sum_i |v_i|z_i^{(\ell)}\le3\|v\|_2\), where the \(z^{(\ell)}\) are the other three probability vectors. Here the omitted terms can be estimated allowing coincidences among the three unchanged positions and using mass one for all factors except the colliding pair. Telescoping over positions proves the asserted bound. This argument also applies with the anchored vector \(a=e_1\).

### Optimizing the coefficients

Put \(u_i=1/m\), \(x=\|b-u\|_2\), \(y=\|c-u\|_2\), and \(g=(1-2/m)(e_1-u)\). Then
\[
 \begin{split}
 e_2(b)&=e_2(u)-x^2/2,\\
 H_3(u,u)&=-\binom m3/m^3,\\
 H_3(b,c)&\le H_3(u,u)+\langle g,b-u\rangle
       +C_1x^2+C_1xy-y^2/6,\\
 H_3(b,u)&=H_3(u,u)+\langle g,b-u\rangle+O(x^2).
 \end{split}
 \tag{4}
\]
For the last line, use \(e_3(b)=(1-3\sum_i b_i^2+2\sum_i b_i^3)/6\) and \(e_2(b_{-1})=e_2(b)-b_1(1-b_1)\). The symmetric terms have zero first variation at \(u\) on the simplex and a dimension-free second derivative bound. The anchor \(b_1(1-b_1)\) has tangent gradient \(g\). With \(b=u\), the part of \(H_3\) that depends on \(c\) is \(e_3(c)+(m-2)e_2(c)/m\). The two elementary symmetric polynomials are maximized at \(u\), and the decrease from the second is at least \(y^2/6\) since \(m\ge3\). The cross term is bounded by \(xy\) using \(\sum_i b_i e_2(c_{-i})=e_2(c)-\sum_i b_i c_i(1-c_i)\) and the Lipschitz bound one for \(z(1-z)\) on \([0,1]\). These facts give (4).

For \(m\ge4\), \(H_4(u,u,d)\) is maximized at \(d=u\). The contribution from the first three thresholds is independent of \(d\). At degree four, the fourth threshold adds outcomes with four tested observations and no earlier crossing. The number in bin two is at most one and the total number in bins two and three is at most two, with no bin-one observation. At \(b=c=u\), the added polynomial is
\[
 e_4(d)+\frac{2(m-3)}m e_3(d)+
       \frac{3}{m^2}\binom{m-2}{2}e_2(d).
\]
For example, after selecting two bin-four coordinates, two further coordinates contribute either two bin-three observations or one from each of bins two and three. This accounts for the coefficient three. The three symmetric polynomials are maximized at \(u\) by the elementary symmetric mean inequality. With the Lipschitz bound after (3), we obtain
\[
 H_4(b,c,d)\le H_4(u,u,u)+C_2(x+y).
 \tag{5}
\]
For \(m=3\), simply omit the absent last vector in (5).

Subtract the value \(\alpha+\alpha^2 e_2(u)+\alpha^3H_3(u,u)+\alpha^4H_4(u,u,u)\) from (3) and divide by \(\alpha^2\). By (4)–(5) the difference is at most
\[
 -x^2/2+\alpha\langle g,b-u\rangle
      +C_1\alpha(x^2+xy)-\alpha y^2/6+C_2\alpha^2(x+y)+O(\alpha^3).
\]
Use \(C_1xy\le y^2/24+C_3x^2\) and \(C_2\alpha y\le y^2/24+C_4\alpha^2\). Dropping the remaining negative term in \(y\), the bound becomes
\(-(\tfrac12-O(\alpha))x^2+(\alpha\|g\|_2+C_2\alpha^2)x+O(\alpha^3)\).
Its maximum over \(x\ge0\) is \(\alpha^2\|g\|_2^2/2+O(\alpha^3)\) since \(\|g\|_2\le1\). Conversely \(b=u+\alpha g\) is in the simplex for all sufficiently small \(\alpha\). Set \(c=u\) and also \(d=u\) when present. The last line of (4), the Lipschitz bound, and (3) show that this choice attains the same quadratic improvement up to \(O(\alpha^3)\) after division by \(\alpha^2\). Thus optimizing adds \(\alpha^4\|g\|_2^2/2+O(\alpha^5)\) to the value with uniform later bins.

### Evaluation at uniform later bins

For \(m\ge4\), write \(p=\alpha/m\). In the law with all later bins uniform, let \(E\) be a crossing in bins two through four with bin one treated as residual. Whether rejection occurs is the union of the first-bin event and \(E\). The marginal probabilities of bins two through four are identical for all rows and exactly \(p\) each, and a first-bin occurrence forces row one to be residual for \(E\). Consequently the union probability is \(\alpha+\Pr_m(E)-\alpha\Pr_{m-1}(E)\), where the subscript is the number of rows for \(E\), with unchanged value \(p\) and unchanged crossing counts.

For exactly two, three, or four active rows the number of bin assignments giving \(E\) is respectively \(1,11,81\). With two active rows both must be bin two. With three active rows, seven assignments contain at least two bin-two observations and four more contain only bins two and three with at most one bin-two observation. With four active rows every assignment crosses. Thus the terms of degree at most four of \(\Pr_\ell(E)\) come from
\[
 \binom\ell2 p^2(1-3p)^{\ell-2}
  +11\binom\ell3 p^3(1-3p)^{\ell-3}
  +81\binom\ell4 p^4(1-3p)^{\ell-4},
\]
omitting terms if the binomial coefficient is zero. The degree-three and degree-four coefficients in \(p\) are \(2\binom\ell3\) and \(3\binom\ell4\), respectively, by binomial expansion. For \(m=3\), there are only bins two and three and at most three rows. In the corresponding enumeration the two-active count is one and the three-active count is eight, so the cubic coefficient is again \(2\binom\ell3\), and the degree-four coefficient is zero. Both cases give
\[
 H_4(u,u,u)=3\binom m4/m^4-2\binom{m-1}3/m^3.
\]
Adding \(\|g\|_2^2/2=(1-2/m)^2(1-1/m)/2\) proves the stated quartic coefficient. The first-\(k\) truncation error proves (1) for the full event.

Finally the coefficient of degree four in (1) does not exceed \(7/24\). Compared with the limiting expansion, the deficit \(1/(2m)\) in the quadratic coefficient dominates the possible gain \((3/m-2/m^2)/6\) in the cubic term whenever \(\alpha\le1\). With \(M_1(\alpha)=\alpha\) this gives the upper bound in (2). Letting \(m\to\infty\) in the uniformly bounded lower error in (1) gives its lower bound.

### Relation to earlier work

Barber and Samworth give the matching order of the quadratic inflation, with bounds \(\alpha+\alpha^2/4\) and \(\alpha+2\alpha^2\) in their global-null Proposition 5 and Theorem 4. The preceding research note already gives the dimension-uniform coefficients through degree three and the exact three-coordinate extremum, including its quartic coefficient \(1/27\). Those coefficients are recovered here. The new contribution is the finite-\(m\) formula in general dimension, a common absolute fifth-order remainder, and the corresponding quartic coefficient of the all-dimension envelope. Zhu, Barber and Ignatiadis, Remark 3.7 and Appendix B.3, connect their global-null density-compound boundary error to the same crossing probability and use the Barber–Samworth bounds. [Barber–Samworth, JRSS B](https://doi.org/10.1093/jrsssb/qkag116) [Zhu–Barber–Ignatiadis, arXiv:2611.24555v1](https://arxiv.org/abs/2611.24555v1)

