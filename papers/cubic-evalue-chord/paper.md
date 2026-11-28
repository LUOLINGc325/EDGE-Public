# Range-free relative certificates for e-value discovery matrices and interval geometry of symmetric means

**28 November 2026**

## Abstract

Discovery matrices encode simultaneous evidence about the number of true discoveries in ranked hypothesis sets. Established symmetric monotone merger reductions leave a search over the length of an optional tail. We give a deterministic approximation of that search using one shared grid of binomial normalization constants. For every finite nonnegative input of size \(K\), every fixed highest kernel order \(1\le D\le K\), and \(0<\varepsilon\le1\), the grid returns an original-input attaining-subset upper certificate \(U\) and a conservative lower certificate satisfying
\[
U/(1+\varepsilon)\le D_{\mathrm{exact}}\le U
       \le(1+\varepsilon)D_{\mathrm{exact}}
\]
simultaneously for the whole discovery matrix. The number of sampled lengths has no dependence on the numerical dynamic range or number of distinct observations. The result applies to nonnegative symmetric monotone kernel means and fixed nonnegative mixtures, with kernel evaluation costs stated separately. A constructive finite separable-feature class supplies explicit prefix queries; a known nonlinear independent e-merger outside the elementary-symmetric mixture family admits constant-cost queries.

For the degree-\(d\) elementary-symmetric merger with \(2\le d\le K\), after sorting, one row costs
\[
O\!\left(dK+\frac{d^2K}{\varepsilon}\log(1+K/d)\right)
\]
arithmetic operations, and the full matrix costs
\[
O\!\left(dK^2+\frac{d^2K^2}{\varepsilon}\log(1+K/d)\right).
\]
Thus fixed degree and fixed accuracy give near-linear rows and a full computation within a logarithmic factor of its quadratic output size. These are arithmetic, not bit-independent, bounds. We prove rational bit bounds, exact short-list and zero handling, a stronger posterior lower certificate, and the exact minimax query count in an explicitly restricted monotone-numerator oracle model. The nonlinear example has \(O(K\log K/\varepsilon)\) row cost after sorting. Its statistical use requires independent inputs.

The earlier exact finite-alphabet method and structural results are retained. They include all-degree support by two-endpoint original lists, a complete classification of interval-universal anchors, and the conditional adjacent-mean region for fixed-length insertion. The original unrestricted mixed-gap cubic conjecture and the unrestricted exact linear-row problem remain open. The new approximation does not assume either statement. An exact-rational implementation and independent finite checks accompany the proofs; a complete 1,000-row matrix with 500,500 entries was streamed in a recorded run.

## Contribution and prior-work boundary

For a nonempty indexed list \(C\), write \(e_j(C)\) for its elementary symmetric polynomial and \(U_j(C)=e_j(C)/\binom{|C|}{j}\) when \(j\le |C|\). The merger \(F_d\) uses \(U_d\) at lengths at least \(d\) and the product at shorter lengths. The new main theorem also covers a different family: nonnegative fixed-order kernel averages whose raw subset sums grow when coordinates are appended. The kernels themselves need not be polynomial.

The discovery construction, its symmetric monotone required-block/optional-tail reduction, and statistical merger validity are prior work [AoS21, STS23, VW24]. The fixed-degree cached scan in [VW24, Section 7.1] already has quadratic row and cubic full-matrix arithmetic complexity. The unrefereed quadratic predecessor proves an unrestricted exact linear-row result for degree two and gives a conditional higher-degree route through a gap-chord inequality [Quad26]. We do not claim those results.

Multiplicative approximation sets and sparse representations of monotone functions are established algorithmic tools [HKLOS14]. Propagation of pointwise merger ratio bounds to discovery-matrix entries is also explicit prior work [STS23, Remark B.1]. The elementary monotone-numerator estimate in Part I is used as a method for this computation, without claiming a new general theory of approximation. Its specific consequences here are a single value-independent length grid shared across the matrix, a uniform chosen relative error on general finite input, and explicit query implementations that avoid a hidden enumeration of all kernel subsets.

The kernel
\[
h(x,y)=\tfrac12\left(\frac{x}{1+x}+\frac{y}{1+y}\right)(1+xy)
\]
and its independent-merger admissibility are from [AoS21, Remark 4.3]. Its distinction from sequential merging and its generalized-martingale representation are established in [EJS24, Example 2]. Our contribution involving this kernel is the computational consequence for its all-pairs discovery family, using the three-summary identity proved below. Neither the kernel nor its independent validity is claimed as new. The general finite-feature coefficient recurrence is also a classical algebraic construction used to make preprocessing and query costs explicit.

The following comparison separates proved guarantees from different established objectives.

| Method or result | Input and output | Guarantee and computational scope |
|---|---|---|
| General cached candidate scan [VW24] | Fixed-degree discovery matrix on general input | Exact; quadratic row and cubic matrix cost for fixed degree |
| Quadratic predecessor [Quad26] | Degree-two matrix on general input | Exact linear rows; higher-degree consequences require its chord condition |
| Earlier finite-alphabet method, Part II | Degree \(d\), \(L\) distinct values | Exact \(O(dK(L+1))\) rows; value quantization gives a relative certificate with dynamic-range dependence |
| Global normalizer grid, Part I | General input, fixed-order nonnegative kernel family | Deterministic entrywise relative certificates; explicit kernel query cost; no numerical-range parameter in sampled-length count |
| Conservative permutation closure [VFG23] | Permutation sum tests with a different dependence model and output | Valid iterative lower guarantees and early stopping; no asserted dominance in either direction |
| Incomplete U-statistics [CCB16] | Empirical-risk minimization | Monte Carlo approximation with statistical learning-rate guarantees; a different error and output target |

The formal computational novelty claim is limited to the stated matrix algorithms and their complete guarantees. A bounded primary-source search did not identify the same range-free length-grid discovery algorithm. That search does not certify worldwide priority. The original exact results are preserved because they answer different questions: a finite alphabet can give exact rows more cheaply than a generic approximation, and the interval support and anchor theorems characterize when strong chord properties hold.

The structural proofs use classical Newton inequalities, adjacent-ratio monotonicity, separate affinity and subset averaging. Their antecedents include [ML57, Sra20, XAG21, ABDR26]. Single-vector elementary-symmetric computation and degree optimization [MRSWW26, ZD26] differ from minimizing over every candidate subset of an entire discovery matrix.

## Organization and statistical scope

Part I proves the global-grid theorem, concrete query algorithms, rational costs and the restricted oracle lower bound. Part II retains the exact constant-run algorithm and value quantization. Parts III–V give two-endpoint support, the full anchor classification and the conditional adjacent-mean region. Part VI retains the rational analysis for the value-quantization route. Appendices A and B retain the earlier three-observation and ratio-separated cubic proofs. Equation and theorem numbers are local to each part.

Nonnegative symmetric monotone kernels satisfy the computational hypotheses; these conditions alone do not make a function a valid e-merger. Statistical statements require the corresponding intersection-null validity assumptions. The product-mean family uses its known independence or sequential assumptions. The nonlinear example here is used only for independent inputs. A deterministic lower certificate preserves an already valid procedure by pointwise domination. Its feasible upper certificate is a numerical witness, not itself a conservative replacement statistic. The calibration-axis comparison proved below is not a relative guarantee on statistical power or discovery counts.

The general fixed-feature construction, the posterior tightening, and the common-denominator bit-cost realization are constructive mathematical algorithms. The supplied Python API implements the elementary-symmetric and nonlinear order-two evaluators using exact fractions, with the baseline lower certificate \(U/(1+\varepsilon)\); it does not expose an arbitrary-feature kernel API or the optional posterior tightening. The degree-larger-than-input branch is an exact product computation. This distinction separates mathematical existence and cost proofs from the interfaces actually exercised by the implementation evidence.

## The preserved original question

The original target is the following statement: if \(A=H\mathbin{++}T\) is nonnegative, \(|A|\ge3\), \(H\) is nonempty, and every inserted value \(z\) is separately constrained by every \(t\in T\) through \(t\le z\) and every \(h\in H\) through \(z\le h\), then
\[
2U_2(A)U_3(A\mathbin{++}Z)-3U_3(A)U_2(A\mathbin{++}Z)
       +U_2(A)U_3(A)\ge0.
\]
When \(T\) is empty the upper constraint remains imposed. The two-endpoint theorem settles the bracketing-endpoint case for arbitrary original and inserted lengths. The fixed-insertion optimizer gives an exact finite decision for every specified original list and insertion length. Neither statement eliminates the remaining universal quantifier over arbitrary originals and all insertion lengths. No unrestricted exact linear-row algorithm, or lower bound for such algorithms, is claimed.

# Part I. Global normalizer-grid certificates

## 1. Result and computational setting

Let `e_1>=...>=e_K>=0` be finite observations. For a nonempty indexed list
`C`, let `F(C)` be a nonnegative symmetric function, coordinatewise
nondecreasing at each fixed length. Define the discovery entries

\[
 D_{r,j}=\min_{\substack{\varnothing\ne I\subseteq[K]\\
                         |[r]\setminus I|\le j}}F((e_i)_{i\in I}),
 \qquad 0\le j< r\le K. \tag{1}
\]

For a fixed row `r`, put `T=K-r` and

\[
 H_m=(e_{r-m+1},\ldots,e_r),\quad 1\le m\le r,
 \qquad T_t=(e_{K-t+1},\ldots,e_K),\quad 0\le t\le T,
 \tag{2}
\]

with an empty tail at `t=0`. Symmetry and coordinatewise monotonicity give
the prior reduction

\[
 W_m=\min_{0\le t\le T}F(H_m++T_t),\qquad
 D_{r,j}=\min_{r-j\le m\le r}W_m. \tag{3}
\]

Indeed, for fixed cardinalities inside and outside `[r]`, their smallest
coordinates minimize `F`; the cardinality constraint is `m>=r-j>=1`.
No discovery candidate is empty. Zeros and ties are allowed.

We will cover the following full-length family. Fix `1<=D<=K`, fixed
nonnegative coefficients `c_0,...,c_D`, and, for each positive order `k`,
a fixed nonnegative symmetric kernel `h_k` of `k` arguments. For `N>=D`,
put

\[
 A_k(C)=\sum_{\substack{I\subseteq[N]\\|I|=k}}h_k(C_I),\qquad
 F(C)=c_0+\sum_{k=1}^{D}c_k\frac{A_k(C)}{\binom Nk}.
 \tag{4}
\]

The kernels and weights do not change with total list length. For the
discovery reduction, assume each kernel is coordinatewise nondecreasing,
or verify that the resulting `F` has that property directly. For lengths
`1<=N< D`, specify a nonnegative symmetric coordinatewise nondecreasing
short-list function and evaluate it exactly. Product short lists, and
mixtures with a product convention for each component separately, are
both permitted; their different definitions are not conflated.

Fix `0< epsilon<=1` and write

\[
 \Gamma=1+\epsilon.
\]

The algorithm below returns, for every requested entry, an exact rational
sampled minimum `U_{r,j}` when evaluations are rational, a feasible
two-integer witness attaining it, and the interval

\[
 \boxed{\quad U_{r,j}/\Gamma\le D_{r,j}\le U_{r,j}
                   \le\Gamma D_{r,j}.\quad} \tag{5}
\]

The bound is deterministic and simultaneous over all entries. Its number
of sampled lengths is independent of observation magnitudes, positive
dynamic range, zeros, and the number of distinct observation values.
Kernel evaluations are charged explicitly below; no constant-time oracle
for a general subset sum is assumed.

## 2. The monotone-numerator principle

**Lemma 1.** Let `S_N>=0` be nondecreasing in integer `N`, let `Q_N>0`
be nondecreasing, and let `a<=b`. If `Q_b/Q_a<=Gamma`, then

\[
 \frac{S_a}{Q_a}\le\Gamma\frac{S_b}{Q_b}. \tag{6}
\]

**Proof.** Use `S_a<=S_b` and multiply by `Q_b/Q_a`. ∎

For a nonnegative kernel, inserting coordinates leaves every existing
subset contribution unchanged and adds only nonnegative contributions.
Thus its raw subset sum `A_k(C)` is nondecreasing under inclusion of
indexed lists. This fact does not require coordinatewise monotonicity of
the kernel; that additional hypothesis is needed for (3).

For nested lists `C' subset C` of lengths `D<=N'<=N`,

\[
 \frac{A_k(C')}{\binom{N'}k}
 \le\frac{\binom Nk}{\binom{N'}k}
      \frac{A_k(C)}{\binom Nk}. \tag{7}
\]

For `1<=k<=D`,

\[
 \frac{\binom Nk}{\binom{N'}k}
 =\prod_{i=0}^{k-1}\frac{N-i}{N'-i}
 \le\prod_{i=0}^{D-1}\frac{N-i}{N'-i}
 =\frac{\binom ND}{\binom{N'}D}, \tag{8}
\]

because every additional factor is at least one. Consequently

\[
 \frac{\binom ND}{\binom{N'}D}\le\Gamma
 \quad\Longrightarrow\quad F(C')\le\Gamma F(C). \tag{9}
\]

This also follows from a single monotone numerator. With
`Q_N=binom(N,D)`, write `F(C_N)=S_N/Q_N` along a nested list sequence,
where

\[
 S_N=c_0Q_N+\sum_{k=1}^{D}c_k A_k(C_N)
                         \frac{\binom ND}{\binom Nk}. \tag{10}
\]

Each factor

\[
 \frac{\binom ND}{\binom Nk}
   =\frac{k!}{D!}(N-k)_{\downarrow(D-k)}
\]

is nonnegative and nondecreasing for `N>=D`. Hence `S_N` is
nonnegative and nondecreasing. This identifies the common normalized
monotone-numerator structure even when the kernels are not polynomial.

## 3. A single exact integer grid for every head and every row

Precompute

\[
 Q_N=\binom ND,\qquad N=D,D+1,\ldots,K,
\]

using `Q_D=1` and

\[
 Q_N=Q_{N-1}\frac{N}{N-D}\quad(N>D). \tag{11}
\]

The divisions are exact. Start the grid with `g_0=D`. Scan increasing
integer `N`, appending `N` whenever

\[
 Q_N>\Gamma Q_{g_{\rm last}}. \tag{12}
\]

Let `mathcal G` be the resulting grid and `G=|mathcal G|`. For every
integer `D<=N<=K`, if `g` is the last grid point at or before `N`, then

\[
 Q_N\le\Gamma Q_g. \tag{13}
\]

This is exact integer coverage, including equality in (13): a new point
is appended only for the strict inequality in (12). If
`epsilon=u/v` is rational, implement (12) by comparing
`v Q_N` with `(u+v)Q_g`; no logarithms, irrational powers, or rounding
decisions are used.

Each newly appended normalizer is more than `Gamma` times the previous
one. Therefore

\[
 G\le\min\left\{K-D+1,
              1+\frac{\log\binom KD}{\log(1+\epsilon)}\right\}.
 \tag{14}
\]

The right side is understood as a real upper bound on the integer `G`.
It equals one in the relevant logarithmic term when `D=K`.
Since `log(1+epsilon)>=epsilon/2` and
`binom(K,D)<=(eK/D)^D`, this implies

\[
 G=O\!\left(1+\frac{D}{\epsilon}\log(1+K/D)\right),
 \qquad G\le K-D+1. \tag{15}
\]

The binomial estimate follows from
`binom(K,D)<=K^D/D!` and
`log(D!)>=integral_1^D log(x) dx>=D log D-D`.
The grid and normalizers require `O(K)` arithmetic operations, once for
the entire matrix.

For a given head length `m`, its largest feasible total length is

\[
 N_{\max}=m+K-r, \tag{16}
\]

which can be strictly smaller than `K`. Its first full length is
`N_0=max(m,D)`. If `N_max< N_0`, the head has no full-length candidate.
Otherwise choose the full-length candidate set

\[
 \mathcal N_m=\{N_0\}\cup
       (\mathcal G\cap[N_0,N_{\max}]). \tag{17}
\]

One may additionally include `N_max`; the implementation uses this
optional endpoint. Without it there are at most `G+1` candidates; with
it there are at most `G+2`. Duplicates may simply be removed or evaluated
twice without changing any bound.

**Coverage after clipping.** Given any feasible full length `N`, let
`g<=N` be its predecessor on the global grid and set

\[
 N'=\max\{g,N_0\}. \tag{18}
\]

Then `N'` belongs to (17), satisfies `N_0<=N'<=N<=N_max`, and obeys

\[
 Q_N/Q_{N'}\le Q_N/Q_g\le\Gamma. \tag{19}
\]

The associated shorter tail is feasible and is contained in the original
tail. Equation (9) therefore compares their objective values in the
required direction. There is no need to assume any unimodality,
constant-run property, or gap-chord inequality.

## 4. Short lists, complete rows, and certificates

For every head `m`, also evaluate **all** feasible lengths

\[
 m\le N\le\min\{D-1,N_{\max}\}. \tag{20}
\]

Across one row their total number is at most

\[
 \sum_{m=1}^{\min(r,D-1)}(D-m)\le\frac{D(D-1)}2. \tag{21}
\]

This explicitly handles every short-list transition. For the single
degree merger, `F(C)=prod C` below length `D`, including the usual
agreement of product and `U_D` at length `D`. Empty products are used
only as a prefix identity; no empty list is evaluated as a discovery
candidate.

Let `W_hat_m` be the minimum among (17), its optional final endpoint,
and (20). Every sampled candidate is feasible, so `W_m<=W_hat_m`.
If an exact minimizer is short, it was checked exactly. If it is full,
(18)--(19) provide a sampled shorter candidate whose value is at most
`Gamma` times that minimum. Thus

\[
 W_m\le\widehat W_m\le\Gamma W_m. \tag{22}
\]

Define

\[
 U_{r,j}=\min_{r-j\le m\le r}\widehat W_m. \tag{23}
\]

Taking minima in (22) proves (5). One may compute all entries of a row
by starting from `W_hat_r` and successively taking the minimum with
`W_hat_{r-1},W_hat_{r-2},...`.

Record an attaining head and tail length `(m_*,t_*)`, with
`t_*=N_*-m_*`. They specify

\[
 I_* =\{r-m_*+1,\ldots,r\}\cup
       \{K-t_*+1,\ldots,K\}. \tag{24}
\]

This set is feasible for (1), and

\[
 F((e_i)_{i\in I_*})=U_{r,j}. \tag{25}
\]

Thus the reported upper endpoint is already an exactly evaluated
original-input witness. No separate evaluation on unrounded data is
needed, because no input values were rounded. A deterministic attaining
witness suffices; no global leftmost/rightmost tie convention is claimed.

The inequalities also prove exact agreement of zero entries:
`U_{r,j}=0` if and only if `D_{r,j}=0`. They hold even if every observation
is zero, without defining a positive minimum or a dynamic range. A general
kernel may have a nonzero value on zero inputs; the theorem still applies
and does not incorrectly replace such a kernel's output by zero.

For a threshold `tau>0`, `U/Gamma>=tau` certifies that the exact entry
reaches the threshold, while `U< tau` certifies that it does not. Otherwise
the interval is unresolved. A finer grid can be used. If the grid covers
every feasible length, the sampled optimization is exact and can be
labelled as such. Its ability to fall back to exhaustive length evaluation
is included in the cap `G<=K-D+1`.

Only the lower endpoint is automatically a conservative replacement for
the original discovery statistic. Its pointwise domination preserves
whatever inferential validity the original family has. The upper endpoint
is a numerical certificate and must not be treated as a conservative
e-statistic on that basis alone. No independence property is asserted
about a transformed vector: there is no data transformation here.

There is also a precise calibration-axis interpretation. Write
`B_{r,j}=U_{r,j}/Gamma` and define, at a fixed level `alpha>0`,

\[
 L_r^{\rm exact}(\alpha)=
 \max\bigl(\{0\}\cup\{j+1:D_{r,j}\ge1/\alpha\}\bigr),
 \qquad
 L_r^{\rm grid}(\alpha)=
 \max\bigl(\{0\}\cup\{j+1:B_{r,j}\ge1/\alpha\}\bigr).
\]

Equation (5) also gives `D/Gamma<=B<=D`, and hence

\[
 L_r^{\rm exact}(\alpha/\Gamma)
 \le L_r^{\rm grid}(\alpha)
 \le L_r^{\rm exact}(\alpha). \tag{25a}
\]

This inequality holds deterministically for every row and every level.
Its statistical coverage interpretation still uses the original
procedure's assumptions at a fixed chosen `alpha`; the deterministic
inequality does not assert simultaneous inferential coverage for a
data-selected level. It is a bound along the calibration axis, not a
relative approximation to discovery counts or statistical power.
Propagation of pointwise bounds through thresholding is used here as a
corollary, not as a new inferential validity principle.

### 4.1 A stronger lower endpoint from the evaluated lengths

The same evaluations give a tighter a posteriori lower bound. This is a
certificate refinement of the preceding theorem, not a separate core
method. For a fixed head `m`, write
`F_m(N)=F(H_m++T_{N-m})`. Let its evaluated full lengths be
`a_0<...< a_s`, with `a_0=N_0`, and define

\[
 b_i=a_{i+1}-1\quad(i< s),\qquad b_s=N_{\max}.
\]

These intervals partition the feasible full lengths. When the optional
endpoint `N_max` is evaluated, as in the implementation, the final
interval is the singleton `{N_max}`. On each interval, the monotonicity
of `S_N=Q_N F_m(N)` from (10) gives

\[
 F_m(N)\ge F_m(a_i)\frac{Q_{a_i}}{Q_N}
          \ge F_m(a_i)\frac{Q_{a_i}}{Q_{b_i}}
          =:\lambda_{m,i},
 \qquad a_i\le N\le b_i. \tag{25b}
\]

This applies to the nonnegative fixed kernel mixtures in (4), including
the constant component; it does not assume that the mixture's numerator
is a single raw kernel sum.

Let `ell_m` be the minimum of all interval bounds `lambda_{m,i}` and
all exact short-list values in (20), and let `u_m=W_hat_m` be the
minimum of all evaluated values. If a head has no full lengths, use
its exact short-list minimum for both `ell_m` and `u_m`. Clipped grid
coverage ensures `Q_{b_i}/Q_{a_i}<=Gamma`; adding evaluated lengths
only splits such covered intervals. Therefore every interval bound is
at least `F_m(a_i)/Gamma>=u_m/Gamma`, and every exact short value is
at least `u_m`. Taking minima and using (25b) proves

\[
 \frac{u_m}{\Gamma}\le\ell_m\le W_m\le u_m. \tag{25c}
\]

Regularize the lower and upper head values separately:

\[
 L_{r,j}=\min_{r-j\le m\le r}\ell_m,
 \qquad U_{r,j}=\min_{r-j\le m\le r}u_m.
\]

Taking minima in (25c) gives

\[
 \boxed{\quad U_{r,j}/\Gamma\le L_{r,j}
                    \le D_{r,j}\le U_{r,j}.\quad} \tag{25d}
\]

The upper witness is unchanged. Since also `U>=D`, the strengthened
lower endpoint satisfies `D/Gamma<=L<=D`, so the threshold and
fixed-level calibration conclusions above remain valid. If every
feasible candidate length is evaluated, every full interval is a
singleton and every short value is exact; then `ell_m=u_m=W_m`
and the row endpoints coincide with the exact discovery entries.

All `Q_{b_i}` are already in the normalizer table. This refinement
requires only constant additional arithmetic per evaluated full length
and the same row regularization, without further kernel evaluations.
The arithmetic and rational bit bounds below are unchanged up to
absolute constants.

## 5. Arithmetic costs and the single-degree specialization

Suppose the chosen family has a row preprocessing algorithm costing
`T_D(K)` arithmetic operations and an exact head/tail query algorithm
costing at most `c_D` operations for a full-length candidate. Let
`C_short` be the total short-list work in that row. The method costs

\[
 O\bigl(K+T_D(K)+r\,c_D(G+2)+C_{\rm short}+r\bigr)
 \tag{26}
\]

for one row, including a grid construction if it has not yet been done.
Sorting costs `O(K log K)` comparisons once. For the full matrix, the
grid is constructed once, not once per row. Bounds for a general kernel
must keep `T_D`, `c_D`, and its short-list costs explicit.

For the fixed-degree merger `F_d`, take `D=d` and `h_d(x_1,...,x_d)`
equal to the product. Store head and tail prefix elementary-symmetric
sums through degree `d`. A full query uses

\[
 e_d(H_m++T_t)=\sum_{j=0}^{d}e_j(H_m)e_{d-j}(T_t), \tag{27}
\]

at a cost `O(d)`. Prefix work is `O(dK)`. Store full prefix products
only while their length is `< d`; this supplies `O(1)` short queries
without creating unused long products. Equations (21) and `d<=K`
absorb the short work into `O(dK)`. Hence one row costs

\[
 O\bigl(dK+d\,r(G+2)\bigr)
 =O\!\left(dK+\frac{d^2K}{\epsilon}\log(1+K/d)\right),
 \tag{28}
\]

and the entire matrix costs

\[
 O\bigl(dK^2(G+2)\bigr)
 =O\!\left(dK^2+\frac{d^2K^2}{\epsilon}\log(1+K/d)\right),
 \tag{29}
\]

after sorting. The capped forms with the actual `G` can be much smaller
than the displayed logarithmic upper bounds. No observation-value
dynamic range occurs in any of these arithmetic counts.

If `d>K`, every candidate for `F_d` is a product. Use the exact product
routine instead: for a row, compute all head and tail prefix products,
minimize the tail product once, multiply it by each nonnegative head
product, and regularize. This uses `O(K)` arithmetic operations per row
and avoids a loop of length `d` when `d` is supplied in binary. For a
general family with `D>K`, all lengths lie in its separately specified
short branch; no cost claim for that branch is silently imported from
the full-length theorem.

## 6. A constructive class with explicit prefix queries

The oracle assumptions in (26) can be realized beyond elementary
symmetric products. Suppose an order-`k` kernel has a finite separable
representation

\[
 h_k(x_1,\ldots,x_k)=
 \sum_{\ell=1}^{R_k}\frac{a_{k,\ell}}{k!}
 \sum_{\pi\in\mathfrak S_k}
      \prod_{j=1}^{k}\phi_{k,\ell,j}(x_{\pi(j)}),
 \qquad a_{k,\ell}\ge0. \tag{30}
\]

All feature values are nonnegative. If the features are themselves
nondecreasing, the required coordinatewise monotonicity follows; more
generally it may be checked for the whole kernel. Choose a representation
with at least one term in total. If every sum in (30) is empty, adjoin at
order one a term whose coefficient and feature are identically zero.
This leaves every kernel, the constant component, and the short-length
branch unchanged. In this section, `R=sum_{k=1}^D R_k` counts the terms
in this chosen representation after the normalization, so `R>=1`; it is
not a minimum rank. The costs below use this actual, normalized term
count, rather than assigning zero work to an empty representation.
Feature evaluation costs must be included. In the bounds below their
values on the `K` observations have been precomputed; an `O(1)` exact
arithmetic feature evaluator contributes `O(RDK)` work.

For one term of order `k`, use formal commuting variables satisfying
`z_j^2=0` and maintain coefficients in

\[
 P_C(z)=\prod_{i\in C}\left(1+\sum_{j=1}^{k}\phi_j(e_i)z_j\right)
       =\sum_{S\subseteq[k]}C_S(C)\prod_{j\in S}z_j.
 \tag{31}
\]

There are `2^k` coefficients. Initially `C_empty=1` and all others
are zero. Appending `x` gives

\[
 C_S\leftarrow C_S+\sum_{j\in S}\phi_j(x)C_{S\setminus\{j\}}.
 \tag{32}
\]

Updating in decreasing subset cardinality preserves the old values on
the right. The work is `sum_S |S|=k 2^{k-1}` multiplications and a
comparable number of additions per input. Every operation is on
nonnegative quantities.

The top coefficient is

\[
 C_{[k]}(C)=
 \sum_{\substack{I\subseteq C\\|I|=k}}
 \sum_{\pi\in\mathfrak S_k}\prod_{j=1}^{k}\phi_j(e_{\pi(j)}),
 \tag{33}
\]

where the inner sum ranges over assignments of the `k` labels to that
indexed subset. Thus it is exactly `k!` times the unweighted term's raw
kernel subset sum. For disjoint head and tail prefixes,

\[
 C_{[k]}(H++T)=\sum_{S\subseteq[k]}C_S(H)C_{[k]\setminus S}(T).
 \tag{34}
\]

Dividing by `k! binom(N,k)` and applying the weights gives the kernel
mean. This is an explicit query algorithm, not an enumeration of all
`binom(N,k)` subsets.

Across all terms, row prefix work is `O(RD 2^D K)` and a full query
costs `O(R 2^D)`. If the short branch is also available at that cost
or cheaper, (21) yields the row bound

\[
 O\bigl(RD2^D K+R2^D r(G+2)\bigr), \tag{35}
\]

plus feature evaluation and sorting. The full matrix has the bound

\[
 O\bigl(RD2^D K^2+R2^D K^2(G+2)\bigr), \tag{36}
\]

with feature evaluation and sorting paid once. The exponential dependence
on `D` is explicit; this is a constructive bounded-order class. These
coefficient identities are classical algebraic operations and are not
claimed as a new coefficient-extraction technique. Their role is to
supply an actual implementation of (26).

Statistical validity is a separate property of the kernel. One simple
sufficient construction is to use features with expectation at most one
for every e-variable, and nonnegative term weights summing to at most
one; independence then bounds every product expectation. The nonlinear
admissible kernel in the next section has its own sharper validity
calculation and need not satisfy that sufficient weight restriction.

## 7. An explicit nonlinear independent-merging example

Let

\[
 f(x)=\frac{x}{1+x},\qquad
 h(x,y)=\frac12\bigl(f(x)+f(y)\bigr)(1+xy),
 \qquad x,y\ge0. \tag{37}
\]

This is the existing admissible independent e-merging function in
[AoS21, Remark 4.3]; the kernel itself is not a new result.
For a list of length `N>=2`, define

\[
 F_h(C)=\frac1{\binom N2}\sum_{i< j}h(x_i,x_j),
 \qquad F_h((x))=x. \tag{38}
\]

### 7.1 Nonnegativity, monotonicity, and validity

The kernel is symmetric and nonnegative. Its coordinate derivative is

\[
 \partial_x h(x,y)=\frac12\left[
       \frac{1+xy}{(1+x)^2}+y\bigl(f(x)+f(y)\bigr)\right]\ge0.
 \tag{39}
\]

For independent nonnegative e-variables `X,Y`, put
`a=EX<=1`, `b=EY<=1`, `u=Ef(X)`, and `v=Ef(Y)`. Since
`x f(x)=x-f(x)`, independence gives

\[
 E h(X,Y)
 =ab+\frac12\bigl((1-b)u+(1-a)v\bigr).
 \tag{40}
\]

Use `0<=u<=a` and `0<=v<=b` to obtain

\[
 E h(X,Y)\le ab+\frac12\bigl((1-b)a+(1-a)b\bigr)
             =\frac{a+b}{2}\le1. \tag{41}
\]

All expectations are finite: `f<=1` and `x f(x)<=x` suffice, together
with independence. Averaging (41) over pairs proves validity of (38) for
mutually independent base e-variables. When all their expectations equal
one, every pair expectation and their average equal one. The singleton
definition is also valid and coordinatewise increasing.

The scope is **independent** inputs. This example must not inherit the
sequential-e-value validity of the product-kernel family. Vovk and Wang [VW24, Section 9] explicitly state that (37) is not a sequential
e-merging function, referring to [EJS24, Example 2]. No sequential validity is claimed here.

A direct witness to this known limitation is the joint law

| `(X,Y)` | Probability |
|---|---:|
| `(0,1)` | `1/2` |
| `(2,3)` | `1/6` |
| `(2,0)` | `1/3` |

It has `EX=1` and `E[Y|X]=1`, so these are sequential e-variables.
However,

\[
 Eh(X,Y)=\frac12\cdot\frac14+
         \frac16\cdot\frac{119}{24}+
         \frac13\cdot\frac13=\frac{17}{16}>1.
 \tag{41a}
\]

This is a self-contained check of the previously identified boundary,
not a claim to a new non-sequentiality result.

### 7.2 Constant-cost queries

For a list `C` of length `N`, define

\[
 S_1=\sum_i x_i,\qquad E_2=\sum_{i< j}x_ix_j,\qquad
 S_f=\sum_i\frac{x_i}{1+x_i}.
\]

Then the exact raw kernel sum is

\[
 \boxed{\quad
 \sum_{i< j}h(x_i,x_j)
 =E_2+\frac12\bigl((N-2-S_1)S_f+S_1\bigr).
 \quad} \tag{42}
\]

To verify it, expand each pair as

\[
 h(x,y)=xy+\frac12\bigl(f(x)+f(y)-y f(x)-x f(y)\bigr),
\]

then use
`sum_{i< j}(f_i+f_j)=(N-1)S_f` and
`sum_i x_i f_i=S_1-S_f`. For a head/tail union, its three summaries
are obtained by

\[
 S_1=S_{1,H}+S_{1,T},\quad S_f=S_{f,H}+S_{f,T},\quad
 E_2=E_{2,H}+E_{2,T}+S_{1,H}S_{1,T}. \tag{43}
\]

They have `O(K)` row prefix preprocessing and `O(1)` query cost. Thus
the global grid with `D=2` computes a row in

\[
 O\bigl(K+r(G+2)\bigr)
 =O\bigl(K+K\log(K+1)/\epsilon\bigr), \tag{44}
\]

and the full matrix in `O(K^2(G+2))` arithmetic operations after
sorting. The singleton candidates are checked exactly.

There is also a subtraction-free realization of these costs using
Section 6. Put `g(x)=x^2/(1+x)`. Then

\[
 h(x,y)=\frac12\bigl(f(x)\cdot1+f(y)\cdot1\bigr)
        +\frac12\bigl(g(x)y+g(y)x\bigr). \tag{45}
\]

These are two separable symmetric order-two terms with features
`(f,1)` and `(g,identity)` and term weights one. Every feature is
nonnegative and nondecreasing; in particular
`g'(x)=x(2+x)/(1+x)^2>=0`. The coefficient recurrence (32) and
convolution (34) use only nonnegative arithmetic. This avoids the
cancellation in (42) if desired, while retaining the same exact
asymptotic cost. No floating-point error guarantee is inferred merely
from choosing this representation.

This family is not a fixed linear combination of the elementary
symmetric means on the original coordinates: at length two and
`y=0`, (37) equals `x/(2(1+x))`, whereas such a combination, including
a constant, restricts to an affine function of `x`. The rational
curvature cannot be removed by choosing fixed mixture coefficients.

## 8. Rational bit complexity for the single-degree algorithm

Assume `2<=d<=K`, each original `p_i/q_i` has nonnegative numerator
and positive denominator of at most `B` bits, and
`epsilon=u/v` has numerator and denominator of at most `B_epsilon`
bits. Fractions need not be initially reduced. Set

\[
 L_K=\lceil\log_2(K+1)\rceil,\qquad
 \Theta=8\bigl(KB+dL_K+B_\epsilon+2\bigr). \tag{46}
\]

Here is an exact integer implementation with all intermediates of
`O(Theta)` bits. For an original prefix `C`, maintain

\[
 D_C=\prod_{i\in C}q_i,\qquad
 B_j(C)=D_C e_j((p_i/q_i)_{i\in C}),\quad0\le j\le d.
 \tag{47}
\]

Initialize `B_0=1`, the other entries zero. On appending `p/q`, update
descending degrees by

\[
 B_j\leftarrow qB_j+pB_{j-1},\qquad
 B_0\leftarrow qB_0\text{ last}. \tag{48}
\]

The expansion

\[
 B_j(C)=\sum_{\substack{J\subseteq C\\|J|=j}}
            \prod_{i\in J}p_i\prod_{i\in C\setminus J}q_i
\]

shows that its bit length is at most
`|C| B+j L_K+O(1)`. For disjoint head and tail prefixes, a full
candidate is

\[
 \frac{\sum_{j=0}^{d}B_j(H)B_{d-j}(T)}
      {B_0(H)B_0(T)\binom{m+t}{d}}. \tag{49}
\]

Since their lengths sum to at most `K`, its numerator, denominator,
and convolution partial sums have `O(KB+d log K)` bits. Candidate
comparisons use cross products of the same order of size. Short product
numerators are retained only for prefix lengths `< d`; the required
denominators are already `B_0`. Every short candidate also fits this
bound.

The normalizers have `O(d log K)` bits. Equation (11), and the
integer comparison `v Q_N>(u+v)Q_g`, fit (46). Finally, the lower
certificate is formed by multiplying the selected upper numerator by
`v` and its denominator by `u+v`; this adds only `O(B_epsilon)` bits.
There are no grid powers with size depending on the numerical dynamic
range and no multiplication by a degree-`d` power of the accuracy factor.

Unreduced integer-pair outputs are sufficient. School multiplication and
division cost `O(Theta^2)` per bounded-size operation. The complete
conservative bounds are

\[
 O\bigl(K\log(K+1)B^2+dK(G+2)\Theta^2\bigr)
 \quad\text{for a row}, \tag{50}
\]

\[
 O\bigl(K\log(K+1)B^2+dK^2(G+2)\Theta^2\bigr)
 \quad\text{for the full matrix}. \tag{51}
\]

Grid construction, certificate arithmetic, and output writing are
absorbed in these bounds. Output integers require `O(Theta)` bits
per numerical endpoint and `O(log K)` bits per witness index.
Because `G<=K-d+1`, the capped bounds are polynomial even in the
binary encoding length of `epsilon`, without treating `1/epsilon`
as an additional input-size parameter. Very fine requested accuracy can
force exhaustive length evaluation, whose cost is already included.
The faster accuracy-dependent arithmetic estimates (28)--(29) remain
useful when the actual grid is much smaller than all possible lengths.

The degree-larger-than-`K` product-only branch uses `O(KB)`-bit
products. It also has polynomial bit cost and avoids allocating a
degree-`d` array. Sorting is paid once for the full matrix.

## 9. Rational implementation of the nonlinear example and feature class

For the features in (45), an input `x=p/q` gives

\[
 f(x)=\frac{p}{p+q},\qquad
 g(x)=\frac{p^2}{q(p+q)},\qquad
 x=\frac pq.
\]

Use the per-input common denominator `d_i=q_i(p_i+q_i)`. The
numerators of all four features `(f,g,identity,1)` on this denominator
are respectively `p_i q_i`, `p_i^2`, `p_i(p_i+q_i)`, and `d_i`.
They and the denominators have `O(B)` bits, including at `p_i=0`.

For each prefix and each term, multiply every coefficient in (31) by
`D_C=prod_{i in C}d_i`. Then (32) becomes an integer recurrence

\[
 A_S\leftarrow d_i A_S+
       \sum_{j\in S}a_{ij}A_{S\setminus\{j\}},\qquad
 A_\varnothing\leftarrow d_iA_\varnothing\text{ last}, \tag{52}
\]

where `a_{ij}/d_i` is the applicable feature value. The descending
cardinality rule is retained. A term in the expansion uses one
numerator or denominator from each input, and there are at most
`K^{|S|}` assignments. Every stored integer therefore has
`O(K(B+1)+log K)` bits for order two. Head/tail products, exact
normalization by `2 binom(N,2)`, comparisons, and certificate scaling
are bounded by

\[
 \Theta_h=O(K(B+1)+\log(K+1)+B_\epsilon). \tag{53}
\]

The resulting bit costs are

\[
 O\bigl(K\log(K+1)B^2+K(G+2)\Theta_h^2\bigr)
 \quad\text{for a row}, \tag{54}
\]

and the same expression with `K^2(G+2)` in the second term for
the full matrix. This supplies an exact rational implementation of
the nonlinear application, not merely an evaluation oracle.

For the wider feature class (30), rational feature values can be
handled in the same way: choose a per-input common denominator across
its finitely many features and apply (52). If all supplied feature
numerators, denominators, and term weights have bounded bit length,
the prefix expansion bounds their growth by the input count times
the feature-denominator length, plus the order times `log K`.
For fixed `D` and `R`, this is polynomial bit growth. Computing the
features themselves from the original observations remains a separate,
explicit part of preprocessing; arbitrary real-valued feature oracles
are not being assigned rational bit complexity.

## 10. Exact minimax query count for the abstract numerator oracle

The normalizer grid has a matching query characterization in a more
general oracle model. This section is **not** a lower bound for real
kernel sums, elementary symmetric polynomials, or a discovery matrix;
those objects can have additional exploitable structure.

Fix an integer domain `[n_0,n_1]`, a known positive strictly increasing
sequence `Q_n`, and `Gamma>=1`. An oracle supplies values of an
otherwise arbitrary nonnegative nondecreasing sequence `S_n`. An
algorithm must output an actually queried position whose value
`U=S_n/Q_n` satisfies

\[
 \min_i S_i/Q_i\le U\le\Gamma\min_i S_i/Q_i. \tag{55}
\]

Any output position evaluated at the end is counted as a query. Define

\[
 R(a)=\max\{n\le n_1:Q_n\le\Gamma Q_a\}. \tag{56}
\]

Start at `g_0=n_0` and, while `R(g_j)< n_1`, set

\[
 g_{j+1}=R(g_j)+1. \tag{57}
\]

**Theorem 2 (abstract minimax query count).** The number of points in
(57) is exactly the minimum possible worst-case number of oracle
queries for a deterministic algorithm satisfying (55). Adaptive
choice of the queried positions does not improve this worst-case count.

**Upper bound.** Query (57) and return its smallest objective value.
Every domain index `n` is covered by a queried `a<=n` with
`Q_n/Q_a<=Gamma`. Lemma 1 proves (55).

**Lower bound.** Answer each query with `S_n=Q_n`, so every queried
objective is one. Sort the final distinct query locations as
`a_0<...< a_{t-1}`. They must include `n_0`: otherwise a sequence that
is zero before the first query and equals `Q_n` from that query
onward is consistent with all answers and has minimum zero.

For two consecutive queried positions `a< b`, it is necessary that

\[
 Q_{b-1}\le\Gamma Q_a. \tag{58}
\]

Otherwise set `S_n=Q_a` on the unqueried interval `a< n< b` and
`S_n=Q_n` elsewhere. This is nonnegative and nondecreasing, agrees
with every oracle answer, and has
`S_{b-1}/Q_{b-1}<1/Gamma`. Every reported queried value remains one,
contradicting (55). Similarly the last query must satisfy

\[
 Q_{n_1}\le\Gamma Q_{a_{t-1}}; \tag{59}
\]

if it does not, keep `S_n=Q_{a_{t-1}}` from that position through
the end to obtain the same contradiction.

Equations (58)--(59) require
`a_{j+1}<=R(a_j)+1` and `R(a_{t-1})=n_1`. The function `R` is
nondecreasing. Since `a_0=g_0=n_0`, induction gives `a_j<=g_j`
whenever the greedy point `g_j` is defined. If fewer points were
queried than (57), the last one could not cover `n_1`, contradicting
(59). The adversarial transcript is the same for an adaptive
algorithm, so the lower bound applies to it as well. ∎

The global grid (12) is (57) for domain `[D,K]`. Clipping it to a
head's feasible domain and adding `N_0`, as in (17), uses at most one
more query than the local greedy grid for `[N_0,N_max]`. To see this,
the first global point after `N_0` lies between the local first and
second points. Monotonicity of `R` preserves this interlacing at
each successor. The optional extra `N_max` adds at most one more.
This comparison concerns only the abstract coverage problem and
does not assert bit optimality or a lower bound on the full matrix
algorithm.

## 11. The earlier shifted-length grid as a corollary

A simpler but looser construction can work directly with
`s=N-D+1`. If `N>=N'>=D`, then

\[
 \frac{\binom ND}{\binom{N'}D}
 =\prod_{j=0}^{D-1}\frac{s+j}{s'+j}
 \le(s/s')^D. \tag{60}
\]

Starting at `s_0=max(m,D)-D+1`, use
`s_next=floor(gamma s)+1`, where `gamma=1+epsilon/(2D)`.
Every integer before the next sample is at most `gamma s`, so
the corresponding ratio is at most `gamma^D<=1+epsilon`.
This establishes the original length-grid idea without an off-by-one
gap. The global binomial construction is the primary algorithm
here: it uses the desired factor `Gamma=1+epsilon` directly and
shares one grid across all heads and rows.




# Computational evidence for the global normalizer grid

The exact implementation supports the single-degree product-mean merger and the nonlinear order-two kernel in Part I. It uses rational arithmetic throughout. The global grid is shared across all heads and rows. The public row iterator streams one complete row at a time; the matrix convenience interface materializes all rows. Inputs must already be sorted in nonincreasing order; sorting costs in the theorems are charged separately.

Independent finite diagnostics compare output against direct indexed-product or pair-kernel calculations, an exhaustive candidate scan, and the original subset definition. They verify 8,538 naive-reference certificate entries and their attaining witnesses, 4,902 direct subset-closure brackets, 2,846 nonlinear-kernel entries, 803 pair-prefix identities, 49,864 normalizer-ratio inequalities, and 45,840 head-grid coverage cases. A larger exact-reference suite has 582 entries, including 254 whose sampled upper bound is strictly above the exact entry. A complete \(K=80\) matrix is separately checked against the old independent exhaustive implementation: all 3,240 entries satisfy the bracket, and 926 are genuinely approximate. These checks exercise nontrivial sparse grids, not only grids that happen to enumerate every candidate. Finite checks supplement the proofs and do not establish their unbounded quantifiers.

## Matched dynamic-range experiments

All observations in the following matched examples are distinct. The positive dynamic ranges \(2\) and \(10^{40}\) produce identical grids and candidate counts:

| \(K\) | \(d\) | Row \(r\) | Shared grid size | Sampled candidates | Complete tail-scan candidates |
|---:|---:|---:|---:|---:|---:|
| 1,000 | 3 | 500 | 64 | 9,871 | 250,500 |
| 1,000 | 5 | 500 | 95 | 15,529 | 250,500 |
| 4,000 | 3 | 2,000 | 82 | 40,691 | 4,002,000 |

Here \(\varepsilon=1/4\). Both \(K=1000,d=3\) rows were also computed by a complete exact tail scan. Their maximum sampled-upper/exact-entry ratios were approximately 1.00121 and 1.00385, respectively. Recorded certificate times were approximately 0.080 and 0.138 seconds; the corresponding complete reference-row times were approximately 1.741 and 3.289 seconds. These timings describe one environment and input construction, not universal speedup factors. The reference scan shares a prefix evaluator with the optimized code; it provides large-case optimization comparison, while the separate product, pair and subset checks provide independent arithmetic references.

The nonlinear \(h\) example with \(K=1000\), a large dynamic range and zeros uses 6,985 candidate evaluations. A \(K=200\) distinct-input nonlinear row uses 1,301 evaluations; its complete exact reference gives a maximum upper/exact ratio approximately 1.00606. These counts show the concrete query implementation outside the elementary-symmetric mixture family. They do not claim that a general kernel has a constant-time query.

## A complete streamed matrix

For the 1,000 distinct rational values \(1+i/999\), sorted decreasingly, the \(d=3,\varepsilon=1/4\) implementation streamed all 1,000 rows and 500,500 entries. It used one 64-point grid and 7,329,884 candidate evaluations, of which 2,998 were short-list evaluations. The recorded elapsed time was 56.958 seconds, and peak process resident memory was 13,952 KiB. The run retained current-row output and a running digest, rather than storing the matrix. The canonical stream digest is recorded with exact input and version identifiers in results/length_grid_streamed_matrix.json. A full naive matrix at \(K=1000\) was not run; no such independent full-size comparison is claimed.

The computational evidence is bound to archived source versions, with exact reproduction instructions supplied alongside the implementation. The normalizer-grid paths used by the recorded \(d\le K\) experiments are unchanged in the current implementation. Its additional \(d>K\) exact product branch was checked separately. The large-scale timings describe the archived executed version; no full-size post-repair rerun is claimed.

## A threshold example and its limitations

A single simulated independent Bernoulli likelihood-ratio dataset, specified in the reproduction record, has 46 of the 100 entries in row 100 above the threshold 20 under exact computation. With the basic lower certificate \(U/(1+\varepsilon)\), both \(\varepsilon=1/4\) and \(1/10\) runs certify 44 entries above and 52 below, leaving four unresolved. The runs do not apply the optional posterior tightening of Part I. They demonstrate valid threshold triage, not a power gain, guaranteed small ambiguous set, or a promise that every smaller tolerance changes the reported discovery count.

The implementation, independent verifiers, benchmark scripts, executed-source snapshots and reproduction commands are supplied in code/, results/ and LENGTH_GRID_REPRODUCTION.md. The earlier run-reduction evidence is retained below. No floating-point stability theorem is claimed; the certificates themselves use exact fractions.

# Part II. Exact constant-run reduction and value quantization

### 1. Objects and the precise optimization problem

Fix an integer `d>=2`. For a finite nonempty indexed list `C` of nonnegative finite real numbers, define the Vovk–Wang fixed-degree merger with its short-list convention by

\[
 F_d(C)=\begin{cases}
 \prod_{x\in C}x,&1\le |C|< d,\\
 U_d(C):=e_d(C)/\binom{|C|}{d},&|C|\ge d.
 \end{cases} \tag{1}
\]

At length exactly `d`, the second expression is also the product. Empty products equal one in prefix-product calculations. No empty set is an admissible discovery candidate below.

Let `e_1>=...>=e_K>=0`, let `R_r={1,...,r}`, and let

\[
 D_{r,j}=\min_{\substack{\varnothing\ne I\subseteq\{1,\ldots,K\}\\
                         |R_r\setminus I|\le j}}
 F_d((e_i)_{i\in I}),
 \qquad 0\le j< r\le K. \tag{2}
\]

This is the regularized discovery matrix in Vovk–Wang's construction. The candidate-array reduction and this statistical construction are prior work. Our algorithmic statements concern the exact optimization (2), and use the original construction's assumptions when discussing inferential validity.

For a fixed row `r`, put `T=K-r`. For `1<=m<=r` and `0<=t<=T`, define

\[
 H_m=(e_{r-m+1},\ldots,e_r),\qquad
 T_t=(e_{K-t+1},\ldots,e_K),\qquad T_0=\varnothing,
\]

and

\[
 Q_d(m,t)=F_d(H_m\mathbin{++}T_t),\qquad
 W_m=\min_{0\le t\le T}Q_d(m,t). \tag{3}
\]

Then

\[
 D_{r,j}=\min_{r-j\le m\le r}W_m. \tag{4}
\]

To verify (4), fix the numbers `m=|I∩R_r|` and `t=|I\setminus R_r|`. The merger is symmetric and coordinatewise nondecreasing at every fixed length, including the product convention. Therefore the minimum for these cardinalities is attained by the `m` smallest entries inside `R_r` and the `t` smallest entries outside it, which are exactly `H_m` and `T_t`. The constraint in (2) is `m>=r-j>=1`. Taking the stated minima proves (4). This argument explicitly allows zeros and ties.

### 2. No-return under repetitions of one value

**Lemma 1 (constant-run endpoint principle at full lengths).** Let `C` be any nonnegative finite list and `x>=0`. Fix integers `q_0<=q_1` with `q_0>=0` and `|C|+q_0>=d`. Then

\[
 \min_{q_0\le q\le q_1} U_d(C\mathbin{++}x^q)
 =\min\{U_d(C\mathbin{++}x^{q_0}),
         U_d(C\mathbin{++}x^{q_1})\}. \tag{5}
\]

The minimum is over integer counts. Thus there is no strict interior minimum along a full-length constant run.

**Proof for positive entries.** First assume `C` and `x` are strictly positive. For a list `A` of length `m>=d`, let

\[
 \rho_k(A)=U_k(A)/U_{k-1}(A),\qquad U_0(A)=1.
\]

The elementary-symmetric update identity gives

\[
 U_k(A\mathbin{++}(x))
 =\frac{m+1-k}{m+1}U_k(A)+\frac{kx}{m+1}U_{k-1}(A). \tag{6}
\]

Hence the sign of `U_d(A++(x))-U_d(A)` is the sign of `x-rho_d(A)`. Also

\[
 \rho_d(A\mathbin{++}(x))-x
 =\frac{(m+1-d)(\rho_d(A)-x)
       +(d-1)x(1-x/\rho_{d-1}(A))}
      {(m+2-d)+(d-1)x/\rho_{d-1}(A)}. \tag{7}
\]

The denominator is positive. Classical normalized Newton inequalities give
`rho_{d-1}(A)>=rho_d(A)`. If `rho_d(A)>=x`, both numerator terms in (7) are nonnegative. Therefore a nonincreasing step is followed only by nonincreasing steps under further repetitions of `x`. Before the first such step the values strictly increase. A sequence with that property has its minimum on every finite interval at an endpoint, proving (5).

**Zeros.** For fixed finite `q_0,q_1`, add `eta>0` to every entry of `C` and replace `x` by `x+eta`. The positive-data endpoint inequality holds at every integer `q` in the interval. All symmetric means involved are polynomials in the entries divided by fixed positive binomial coefficients. Letting `eta` decrease to zero proves (5). This continuity argument is needed: initial zero plateaus can precede increases, so one must not apply the positive-ratio no-return implication through undefined ratios. ∎

### 3. The short-list transition is one extra boundary

Inside a constant run, whenever the total list length is at most `d`, (1) is a product. If the fixed prefix has product `P>=0`, the values are `P x^q`. They are nondecreasing when `x>=1`, nonincreasing when `0<=x<=1`, and constant in the applicable zero cases. At length exactly `d`, the product and normalized degree-`d` formula coincide.

Consequently, a run crossing the length threshold `d` can be split at the single position where the total length equals `d`. The product part and the full-degree part both attain their minima at their respective endpoints. Only the first full-length boundary needs to be added; it is unnecessary to scan every short list.

Omitting that boundary is incorrect. For `d=3`, `C=(1/10)` and `x=1/2`, the four values for `q=0,1,2,3` are

\[
 1/10,\quad 1/20,\quad 1/40,\quad 1/20.
\]

The minimum occurs at the first full length, `|C|+q=3`, in the interior of this run.

### 4. Exact finite-alphabet row algorithm

Within the ascending tail sequence `e_K,e_{K-1},...,e_{r+1}`, let

\[
 0=b_0< b_1<\cdots< b_\ell=T
\]

be the cumulative ends of its constant runs. If `T=0`, take `ell=0` and the single boundary `b_0=0`. The number `ell` is at most the number `L` of distinct observed input values, including zero if present.

For each head length `m`, define the candidate tail indices

\[
 \mathcal C_m=\{b_0,\ldots,b_\ell\}
 \cup\bigl(\{d-m\}\cap\{0,1,\ldots,T\}\bigr). \tag{8}
\]

**Theorem 2 (exact run reduction).** For every nonnegative sorted input, all degrees `d>=2`, and all rows `r`,

\[
 W_m=\min_{t\in\mathcal C_m}Q_d(m,t). \tag{9}
\]

Thus each head needs at most `L+2` candidate evaluations.

**Proof.** On each tail run `[b_{u-1},b_u]`, the candidate list is a fixed prefix followed by repetitions of one value. If the whole run has total length at least `d`, apply Lemma 1. If the whole run has total length at most `d`, use product monotonicity. Otherwise split at `t=d-m`; Section 3 applies to the two pieces. The resulting candidate boundaries are exactly those in (8). This proves (9) and covers every integer tail index. ∎

### Exact arithmetic implementation

For every needed head prefix and tail prefix, maintain `S_j=e_j` for `j=0,...,d`, using

\[
 S_0=1,\qquad S_j\leftarrow S_j+xS_{j-1}
\]

in decreasing order of `j` when an entry `x` is appended. Entries with `j` exceeding the prefix length are zero. Store complete prefix products only at lengths below `d`, including product one for the empty tail; longer full products are unused and are not computed. If `m+t< d`, evaluate `Q_d(m,t)` by multiplying the two prefix products. Otherwise use

\[
 Q_d(m,t)=\frac{\sum_{j=0}^d e_j(H_m)e_{d-j}(T_t)}{\binom{m+t}{d}}. \tag{10}
\]

Precomputing binomial coefficients for total lengths `d,...,K` needs `O(K)` arithmetic operations. Formula (10) costs `O(d)` operations per candidate. If `d>K`, every candidate is a product and only prefix products are needed.

A complete row is computed as follows:

1. Construct the tail run boundaries and prefix symmetric sums and products.
2. For `m=1,...,r`, build the head-prefix data, form `C_m`, and evaluate (9).
3. Set `D_{r,0}=W_r`, and for `j=1,...,r-1` set
   `D_{r,j}=min(D_{r,j-1},W_{r-j})`.

For `2<=d<=K`, preprocessing costs `O(dK)`, all candidates cost `O(d r(L+1))`, and regularization costs `O(r)`. Therefore one row takes

\[
 O(dK(L+1)) \tag{11}
\]

arithmetic operations. With unsorted input add `O(K log K)` comparisons once. Repeating for all rows yields

\[
 O(dK^2(L+1)) \tag{12}
\]

arithmetic operations after that one sorting step. Global tail-prefix sums can be reused across rows. One row needs `O(dK)` working storage. The full matrix has `K(K+1)/2` entries and can be streamed row by row; storing it adds `O(K^2)` storage.

These are arithmetic-operation bounds for exact real or rational arithmetic. Part VI supplies separate rational bit-complexity bounds. The present displays do not claim floating-point stability or wall-clock bounds. The theorem is exact on finite alphabets; with unrestricted distinct data `L` can equal `K`, so it does not solve the unrestricted exact linear-row question. The algorithm does not assume the gap-chord conjecture.

### 5. Multiplicative quantization

Let `0< epsilon<=1`, and choose the rational factor

\[
 \gamma=1+\frac{\epsilon}{2d}>1. \tag{13}
\]

Then

\[
 \gamma^d\le e^{\epsilon/2}\le1+\epsilon. \tag{14}
\]

The second inequality follows from
`log(1+epsilon)>=epsilon/2` for `0<=epsilon<=1`, which follows by differentiation or integration.

If all observations are zero, every nonempty candidate contains only zeros and (1) is zero. The entire matrix is exactly zero, with no dynamic-range definition needed.

Otherwise set

\[
 a=\min_{i:e_i>0}e_i>0,\qquad
 R=\frac{\max_i e_i}{a}\ge1.
\]

Keep zeros at zero and define the downward geometric rounding

\[
 \widetilde e_i=a\gamma^{k_i},\qquad
 k_i=\max\{k\in\mathbb N:a\gamma^k\le e_i\}, \tag{15}
\]

for positive entries. The finite maximum exists. Each coordinate satisfies

\[
 e_i/\gamma\le\widetilde e_i\le e_i, \tag{16}
\]

and its zero/nonzero status is unchanged. The rounded input stays sorted. The number of distinct rounded values, including a possible zero, is at most

\[
 \widetilde L\le 2+\left\lfloor\frac{\log R}{\log\gamma}\right\rfloor
 =O\left(1+\frac{d\log R}{\epsilon}\right). \tag{17}
\]

In particular `R=1` uses one positive level, plus a possible zero; no logarithmic expression is allowed to erase the constant work in that case.

The bins can be constructed by repeated multiplication by the rational `gamma` and a sorted sweep. This requires `O(K+M)` arithmetic operations, where
`M=1+floor(log R/log gamma)` is the number of possible positive bins. The algorithm need not evaluate logarithms or irrational powers; those appear only in the complexity bound. On rational inputs and rational `epsilon`, this gives rational rounded values and rational output certificates. Part VI accounts explicitly for those rational bit lengths and gives a polynomial realization; the arithmetic count alone does not bound wall-clock performance.

### 6. Uniform relative certificates for every discovery entry

Let `D` be the exact matrix on the original input and `tilde D` the matrix computed **exactly** from the rounded input using Theorem 2.

**Theorem 3 (certified relative approximation).** For all entries simultaneously,

\[
 \widetilde D_{r,j}\le D_{r,j}
 \le\gamma^d\widetilde D_{r,j}
 \le(1+\epsilon)\widetilde D_{r,j}. \tag{18}
\]

The zero entries of the two matrices are exactly the same. These inequalities hold pointwise for arbitrary nonnegative finite input values; no probability model is used in their computational proof.

**Proof.** Fix any nonempty candidate `I` in (2). If `|I|< d`, multiplying (16) over the `|I|` factors gives

\[
 \gamma^{-d}F_d(e_I)
 \le\gamma^{-|I|}F_d(e_I)
 \le F_d(\widetilde e_I)\le F_d(e_I).
\]

If `|I|>=d`, each degree-`d` monomial has the same sandwich with factor `gamma^d`. Summing these nonnegative monomials and dividing by the unchanged binomial coefficient gives

\[
 \gamma^{-d}F_d(e_I)\le F_d(\widetilde e_I)\le F_d(e_I).
\]

Zeros cause no difficulty. Taking the minimum over the same candidate family preserves both inequalities, proving (18). If either matrix entry is zero, (18) forces the other to be zero. ∎

### Statistical validity and data-dependent bin origins

The origin `a` in (15) is data dependent. Consequently, one must **not** claim that the rounded e-values remain mutually independent or retain a sequential conditional-expectation property. The guarantee needed here is instead the pointwise dominance

\[
 F_d(\widetilde e_I)\le F_d(e_I),\qquad
 \widetilde D_{r,j}\le D_{r,j}.
\]

Whenever the original `F_d(e_I)` and discovery construction have their required validity under independent or sequential e-values, replacing them by these nonnegative dominated statistics preserves the original expectation bounds and conservative discovery guarantees. No independence claim about the rounded vector is needed. The upper endpoints in (18) are numerical certificates for the original matrix; they are not automatically valid conservative e-statistics and must not be substituted for the lower output in an inference rule.

### Complexity of the relative approximation

Combining (11), (17) and the bin construction, a requested row uses

\[
 O\left(K\log K+dK+\frac{d^2K\log R}{\epsilon}\right) \tag{19}
\]

arithmetic operations/comparisons, with the sorting term omitted when input is already sorted. The entire triangular matrix uses

\[
 O\left(K\log K+dK^2+\frac{d^2K^2\log R}{\epsilon}\right). \tag{20}
\]

Quantization and sorting are performed once for the full matrix. These bounds apply for `2<=d<=K`; if `d>K`, only the product convention is needed and the exact run algorithm can be used directly. Formula (17) always permits a direct exact fallback when bin construction would be unhelpful; no improvement over exact brute-force polynomial time is asserted for every possible dynamic range.

For fixed degree and bounded `log R/epsilon`, these are linear-row and quadratic-matrix arithmetic bounds. For fixed degree and polynomial dynamic range in `K`, they are near-linear and near-quadratic respectively, with an explicit relative factor and an explicit conservative lower output. They do not give an unrestricted exact linear-time row algorithm, prove an exact-algorithm lower bound, or resolve the original arbitrary-population gap-chord conjecture.

### 7. Attaining witnesses and a tighter certified upper endpoint

Theorem 2 determines the minimum **value** and a deterministic attaining candidate. It does not promise the globally leftmost or rightmost minimizing tail index among indices that were not evaluated. In zero-valued degenerate runs a minimum can persist through skipped interior positions. Any tie rule among the evaluated candidates is acceptable for the value theorem. No SMAWK tie contract is required or claimed.

When computing each `W_m`, retain a candidate tail index `t_m` attaining its evaluated minimum. During regularization (4), retain a head length `m_*` attaining the corresponding minimum. The two integers `(m_*,t_{m_*})`, together with the row index `r`, specify the feasible original-index set

\[
 I_* =\{r-m_*+1,\ldots,r\}
       \cup\{K-t_{m_*}+1,\ldots,K\}. \tag{21}
\]

The two blocks are disjoint; the second is empty when the tail count is zero. By construction

\[
 F_d(\widetilde e_{I_*})=\widetilde D_{r,j}.
\]

Evaluate the same subset on the original observations and write

\[
 U^*_{r,j}=F_d(e_{I_*}).
\]

Then the sharper interval certificate is

\[
 \boxed{\quad \widetilde D_{r,j}\le D_{r,j}\le U^*_{r,j}
              \le\gamma^d\widetilde D_{r,j}.\quad} \tag{22}
\]

The first inequality is conservative rounding, the second holds because `I_*` is an admissible original candidate, and the third is the monomial sandwich from Section 6 evaluated on that particular subset. A rounded minimum of zero gives an exact original minimum of zero and an original witness attaining it.

Original-data head and tail prefix symmetric sums permit each `U^*` evaluation in `O(d)` arithmetic operations (or one multiplication in the short product regime). Their preprocessing takes `O(dK)` for a row, and the extra work for all row entries is `O(dr)`. Over the full matrix this adds `O(dK^2)` work, already within (20). The witness requires two integers per reported entry, besides the common row index and input ordering.

For a numerical decision threshold `tau>0`, the certificate supports three precise conclusions:

- If `tilde D_{r,j}>=tau`, the original matrix entry reaches the threshold; using the lower endpoint preserves the original conservative inference guarantee.
- If `U^*_{r,j}< tau`, the original matrix entry does not reach the threshold. This is a computational statement about the original evidence statistic, not acceptance of a null hypothesis.
- Otherwise the bracket straddles the threshold and the algorithm reports an unresolved numerical comparison. Reducing `epsilon` can tighten the certificate; no finite exact termination is promised at a threshold equality.

The witness upper endpoint is a bound on the exact original optimization value and must not be used as a conservative e-statistic merely because it is part of a valid numerical interval.

### Primary-source attribution

- Vladimir Vovk and Ruodu Wang, *True and false discoveries with independent and sequential e-values*, Canadian Journal of Statistics 52(4) (2024), e11833, DOI [10.1002/cjs.11833](https://doi.org/10.1002/cjs.11833). The degree merger and the short-list product convention are their equation (5); the discovery optimization and regularization are their equations (6), (7), and (9). Author manuscript: [alrw.net/e/04.pdf](https://alrw.net/e/04.pdf).
- Anonymous, *Linear-time rows for quadratic e-value discovery matrices*, version 0.1.0-candidate (15 November 2026), DOI [10.5281/zenodo.24264048](https://doi.org/10.5281/zenodo.24264048). Its candidate-array reduction and Section 8 conditional higher-degree framework are prior contributions. The independently inspected full LaTeX source is the [author repository](https://github.com/ipitchford/linear-time-discovery-matrices), blob `7d452f145bbbea1e5424a72bd7cd184844fe288b`. This is an unreviewed candidate.

The literature comparison is restricted to the primary sources identified in this article; no exhaustive priority claim is made.


# Part III. All-degree support by two-endpoint original lists

### 1. Definitions

For an indexed nonnegative list `C` of length `m`, write

\[
 e_j(C)=\sum_{|I|=j}\prod_{i\in I} C_i,
 \qquad U_j(C)=e_j(C)/\binom mj,\qquad U_0(C)=1.
\]

Only indices `j<=m` occur below. Repeated entries retain their indices.
For `0<=a<=b` put `C_{m,k}=a^{m-k}b^k`, for integer `0<=k<=m`.

### 2. The theorem

**Theorem (all-degree two-level supporting inequality).** Fix integers
`n>=d>=2`, an integer `h` with `0<=h<=n`, and real numbers `0<=a<=b`.
Let

\[
 A=C_{n,h},\quad v=U_{d-1}(A),\quad w=U_d(A).
\]

For every integer `N>=n` and every indexed list `B` of length `N` with
all entries in `[a,b]`,

\[
 (d-1)vU_d(B)-d w U_{d-1}(B)+vw\ge0. \tag{T}
\]

In particular, this proves the degree-`d` gap-insertion chord inequality
for a two-valued original population when the insertions lie between its
two endpoint values, at arbitrary original and insertion lengths. The
stronger formulation does not require `B` to contain `A`. It does not by
itself cover an external gap below the smaller positive original value.
For the cubic case that external gap is already covered by the preserved
one-side-ratio theorem, since the original ratio lies between the two
original values.

If `0< a< b` and `0< h< n`, then equality at `N=n` holds exactly when `B`
is a permutation of `A`; for every `N>n` the inequality is strict.

These results do not settle the original gap problem when `A` has three
or more values. The general assertion that the required inequality holds
pointwise for every `n`-subset of `A++Z` is false; see Section 8.

### 3. Monotonicity of an elementary-symmetric ratio

First assume all list entries are positive. For any `m>=j>=1`, the ratio
`U_j(C)/U_{j-1}(C)` is coordinatewise nondecreasing and is strictly
increasing in each coordinate.

For `j=1`, this is the arithmetic mean. For `j>=2`, hold all but one
coordinate `x` fixed and let `R` be the other `m-1` entries. Up to the
positive normalization factor `j/(m-j+1)`, the ratio is

\[
 \frac{x e_{j-1}(R)+e_j(R)}{x e_{j-2}(R)+e_{j-1}(R)}.
\]

Its derivative has the sign of

\[
 e_{j-1}(R)^2-e_j(R)e_{j-2}(R)>0. \tag{1}
\]

If `j=m`, then `e_j(R)=0` and `e_{j-1}(R)>0`. Otherwise normalized
Newton inequality gives

\[
 e_{j-1}(R)^2\ge
 \frac{j(m-j+1)}{(j-1)(m-j)}e_{j-2}(R)e_j(R)
 > e_{j-2}(R)e_j(R),
\]

because `R` has positive entries and the displayed factor exceeds one.
This is an application of classical Newton inequalities, not a new
contribution.

Consequently, for `0< a< b`, the sequence

\[
 r_k=\frac{U_{d-1}(C_{n-1,k})}{U_{d-2}(C_{n-1,k})},
 \qquad k=0,\ldots,n-1, \tag{2}
\]

is strictly increasing.

### 4. The deletion-ratio barycenter identity

For an arbitrary positive list `A` of length `n>=d`, set
`rho=U_d(A)/U_{d-1}(A)`. For each index `i`, define

\[
 \lambda_i=A_i e_{d-2}(A\setminus i)>0,
 \qquad R_i=\frac{U_{d-1}(A\setminus i)}{U_{d-2}(A\setminus i)}.
\]

Then

\[
 \rho=\frac{\sum_i \lambda_i R_i}{\sum_i\lambda_i}. \tag{3}
\]

Indeed, counting each monomial by its distinguished index gives

\[
 \sum_i A_i e_{d-2}(A\setminus i)=(d-1)e_{d-1}(A),
\]

\[
 \sum_i A_i e_{d-1}(A\setminus i)=d e_d(A).
\]

The ratio in the numerator has normalization
`(d-1)/(n-d+1)`, and therefore the weighted quotient in (3) equals

\[
 \frac{d}{n-d+1}\frac{e_d(A)}{e_{d-1}(A)}
 =\frac{U_d(A)}{U_{d-1}(A)}.
\]

For the two-level list `A=C_{n,h}` with `0< h< n`, the deletion ratios are
exactly `r_{h-1}` (delete `b`) and `r_h` (delete `a`). Both kinds have
positive total weight, hence

\[
 r_{h-1}<\rho< r_h. \tag{4}
\]

For `h=0`, `rho=r_0=a`; for `h=n`, `rho=r_{n-1}=b`.

### 5. The endpoint coefficients have a minimum at the original count

Keep the anchor `A`, and therefore `v,w`, fixed. Define

\[
 P_k=(d-1)vU_d(C_{n,k})-d wU_{d-1}(C_{n,k})+vw.
\]

The adjacent lists differ in one coordinate from `a` to `b`. By the
separate affinity of the elementary symmetric sums,

\[
 U_j(C_{n,k+1})-U_j(C_{n,k})
 =\frac{j(b-a)}{n} U_{j-1}(C_{n-1,k}). \tag{5}
\]

Thus

\[
 P_{k+1}-P_k
 =\frac{d(d-1)(b-a)v}{n}
 U_{d-2}(C_{n-1,k})(r_k-\rho). \tag{6}
\]

Equations (2) and (4) show that `P_k` decreases up to `k=h` and increases
afterwards; both monotonicities are strict when `0< h< n`. Since
`P_h=(d-1)vw-dwv+vw=0`, all `P_k>=0`. For `h=0`, the first difference
vanishes and all later differences are positive. For `h=n`, the last
difference vanishes and all earlier differences are negative. These
boundary cases also have minimum zero.

### 6. Interpolation and the passage to larger populations

For a list `C` of length `n`, define

\[
 Q_n(C)=(d-1)vU_d(C)-d wU_{d-1}(C)+vw.
\]

This is separately affine in every coordinate. On `[a,b]^n`, repeated
one-coordinate interpolation represents it as a convex combination of
its endpoint values `P_0,...,P_n`. Therefore `Q_n(C)>=0` throughout the
box. If `0< h< n`, only `P_h` vanishes. Any strictly interior coordinate
has both endpoint interpolation weights positive and thereby puts
positive weight on at least two different endpoint counts. Consequently
`Q_n(C)=0` is possible precisely for endpoint-valued `C` with exactly
`h` upper entries.

Let `B` now have length `N>=n`. An exact double count gives, for every
`0<=j<=n`,

\[
 \frac1{\binom Nn}\sum_{|I|=n} U_j(B_I)=U_j(B), \tag{7}
\]

because each `j`-subset occurs in `binom(N-j,n-j)` of the `n`-subsets,
and

\[
 \frac{\binom{N-j}{n-j}}{\binom Nn\binom nj}=\frac1{\binom Nj}.
\]

Averaging `Q_n(B_I)>=0` proves (T).

For the strictness claim, suppose `0< a< b`, `0< h< n`, and equality held
when `N>n`. Every `n`-subset would then have only endpoint entries and
exactly `h` upper entries. Every coordinate belongs to an `n`-subset,
so all `B_i` would be endpoints. Any two indices can be exchanged in
an `n`-subset because `N>=n+1`; constancy of the upper count forces
all entries to be the same endpoint. That contradicts `0< h< n`.

### 7. Zeros, collapsed intervals, and a sharp finite-length optimum

If `a=b`, every entry of `B` equals the original constant and (T) is an
equality. If `a=0< b`, shift all entries of `A`, `B` and both endpoints
by a common `epsilon>0`. The positive-endpoint theorem applies. The
left side of (T) is a polynomial in all entries, so continuity as
`epsilon` decreases to zero proves (T) without division by zero. More
directly, `v=0` implies that `A` has at most `d-2` positive entries, so
also `w=0` and (T) is identically zero. Strict equality statements above
were intentionally restricted to `a>0`.

There is also an exact quantitative extension. For any fixed positive
coefficients `v,w`, interval `0< a< b`, and `N>=d`, define

\[
 L_N=\min_{0\le k\le N}\big[(d-1)vU_d(C_{N,k})
                   -d wU_{d-1}(C_{N,k})+vw\big]. \tag{8}
\]

Separate affinity implies this is the exact minimum of the same
functional over all lists in `[a,b]^N`, and endpoint lists attain it.
The coefficient sequence in (8) is unimodal, by the analogue of (6)
and strict monotonicity of
`U_{d-1}(C_{N-1,k})/U_{d-2}(C_{N-1,k})`. It follows that its minimizers
are the adjacent count(s) at the crossing of this ratio with `w/v`,
with the boundary cases treated by monotone signs. This is a sharp
finite-dimensional optimization rule, not a statement that a decimal
or sampling approximation certifies the minimum.

A direct value evaluation uses

\[
 U_j(C_{m,k})=\frac{\sum_{t=0}^j
      \binom kt\binom{m-k}{j-t}b^t a^{j-t}}{\binom mj}, \tag{9}
\]

where inadmissible binomial coefficients are zero. With exact arithmetic
and fixed `d`, the crossing can be located by binary search. Counting
arithmetic operations and computing binomial coefficients in `O(d)`
operations, this uses `O(d log(N+1))` arithmetic operations; this is
**not** a bit-complexity bound or an unrestricted discovery-row algorithm.

For the mixed positive two-level anchor from the theorem, `L_n=0` and
`L_N>0` for every `N>n`, by the strictness argument.

### 8. A false generalization that must not be used

The proof does not show pointwise positivity on every `n`-subset of an
arbitrary original `A` plus its gap insertions. The exact counterexample
is

\[
 A=(0,1,1,2),\quad [a,b]=[0,1],\quad C=(0,0,1,2).
\]

Here `C` is an `n`-subset of `A++(0)`, but

\[
 v_A=5/6,\quad w_A=1/2,\quad U_2(C)=1/3,\quad U_3(C)=0,
\]

and consequently

\[
 2v_AU_3(C)-3w_AU_2(C)+v_Aw_A=-1/12.
\]

The original one-insertion residual remains zero. Thus an extension of
this method to arbitrary originals must control the average across
subsets; replacing it by pointwise nonnegativity is invalid.

### 9. Monotone sharp constants and their first finite-size correction

Assume `0< a< b`, `0< h< n`, and use the theorem's positive anchor. Let
`rho=w/v` and `L_N` be (8), for `N>=n`. Then

\[
 0=L_n< L_N\quad(N>n),\qquad L_{N+1}\ge L_N, \tag{10}
\]

and

\[
 L_N\longrightarrow v(w-\rho^d)>0. \tag{11}
\]

More precisely, for fixed anchor and degree,

\[
 L_N=v(w-\rho^d)
 -\binom d2\frac{v\rho^{d-2}(\rho-a)(b-\rho)}{N-1}
 +O(N^{-2}). \tag{12}
\]

The remainder constant may depend on `a,b,d,v,w`; this is not a uniform
claim as `a` decreases to zero or `d` grows.

**Proof.** Let `p_N(k)` denote the coefficient in brackets in (8).
Deleting a uniformly random entry from `C_{N+1,k}` gives the exact
identity

\[
 p_{N+1}(k)=\frac{N+1-k}{N+1}p_N(k)
           +\frac{k}{N+1}p_N(k-1), \tag{13}
\]

with the absent endpoint term omitted. Therefore every coefficient at
level `N+1` is at least `L_N`, proving monotonicity. The strict positivity
for `N>n` is already established in Section 6; it does not claim every
successive inequality in (10) is strict.

If `t=a+(b-a)k/N`, the population variance of `C_{N,k}` is
`tau(t)=(t-a)(b-t)`. For each fixed `j`, uniformly in `k=0,...,N`,

\[
 U_j(C_{N,k})
 =t^j-\binom j2\frac{\tau(t)t^{j-2}}{N-1}+O(N^{-2}), \tag{14}
\]

where the correction term is zero for `j=0,1`. To justify the uniform
bound without assuming a limit for `k/N`, sample `j` independent uniform
indices. The probability of a specified pair coincidence is `1/N`, and
the probability of two different pair coincidences is `O(N^{-2})`.
All sampled products are bounded by `b^j`. Inclusion–exclusion therefore
gives the unconditional product restricted to distinct indices as
`t^j - binom(j,2)m_2 t^{j-2}/N + O(N^{-2})`, where
`m_2=t^2+tau(t)`. The probability that all indices are distinct is
`1-binom(j,2)/N+O(N^{-2})`. Dividing yields (14), first with denominator
`N`; replacing it by `N-1` changes only the `O(N^{-2})` remainder.

Consequently

\[
 p_N(k)=f(t)-\frac{g(t)}{N-1}+O(N^{-2}), \tag{15}
\]

uniformly in `k`, where

\[
 f(t)=(d-1)vt^d-dwt^{d-1}+vw,
\]

\[
 g(t)=\tau(t)\left[(d-1)v\binom d2t^{d-2}
                  -dw\binom{d-1}2t^{d-3}\right].
\]

For `d=2`, the second summand in `g` is simply omitted. The identity

\[
 \rho=\frac{\sum_i A_i e_{d-1}(A\setminus i)}
              {\sum_i e_{d-1}(A\setminus i)}
\]

shows `a< rho< b` for the mixed positive anchor. Since

\[
 f'(t)=d(d-1)v t^{d-2}(t-\rho),
\]

`f` has its unique minimum at `rho`. Uniform convergence in (15) and
density of the grid imply (11) except for its strict positivity. The
strict normalized Maclaurin inequality for the nonconstant positive
anchor says `v^d>w^{d-1}`; hence `w-rho^d>0`, as required.

For the sharper expansion, a minimizing integer `k_N` satisfies the
ratio-crossing condition from Section 7. Applying (14) to the two ratios
on the length-`N-1` population gives, uniformly in the index,

\[
 \frac{U_{d-1}(C_{N-1,k})}{U_{d-2}(C_{N-1,k})}
 =t_k+O(N^{-1}),\qquad
 t_k=a+(b-a)k/(N-1). \tag{16}
\]

The denominator is uniformly bounded away from zero since `a>0`.
The strict interior location of `rho` ensures that the minimizing count
is not an endpoint once `N` is sufficiently large. The crossing then
implies `a+(b-a)k_N/N=rho+O(N^{-1})`. Taylor expansion at the stationary
minimum yields `f(t_{k_N})=f(rho)+O(N^{-2})` and
`g(t_{k_N})=g(rho)+O(N^{-1})`. Substituting in (15), and using

\[
 f(\rho)=v(w-\rho^d),\qquad
 g(\rho)=\binom d2 v\rho^{d-2}(\rho-a)(b-\rho),
\]

proves (12). ∎


# Part IV. Complete classification of interval-universal anchors

### Statement

Fix integers n>=d>=2 and real 0< a< b. For a finite list C of length at least d, write U_k(C)=e_k(C)/binom(|C|,k). For a positive n-list A in [a,b]^n let v=U_{d-1}(A), w=U_d(A), and

    F_A(B)=(d-1)v U_d(B)-d w U_{d-1}(B)+vw.

Call A an interval-universal anchor if F_A(B)>=0 for every N>=n and every B in [a,b]^N. Then, up to permutation, the anchors are exactly:

1. all binary lists A=(a repeated n-h, b repeated h), h=0,...,n;
2. one-interior lists A=(R,x_h), where R consists of n-1-h copies of a and h copies of b, 1<=h<=n-2, and

    x_h = (d-1)e_{d-1}(R)/e_{d-2}(R) - d e_d(R)/e_{d-1}(R).

As usual e_k(R)=0 if k>|R|. Every x_h lies strictly between a and b. For R constant a or b the same formula equals that endpoint and recovers a binary list. For d=2 the interior formula is p_2(R)/p_1(R); for n=d=3 and R=(a,b), it is 2ab/(a+b).

The statement for every N>=n is equivalent to its same-size N=n part. Necessity can therefore be decided by a finite cube minimization, and sufficiency lifts by uniform n-subset sampling.

### Input from the two-level theorem

The earlier all-degree two-level proof establishes the following facts. For C_j=(a^(n-j),b^j) and fixed positive v,w, the sequence

    L(j)=(d-1)v U_d(C_j)-d w U_{d-1}(C_j)

has discrete increments whose sign is the sign of

    r_j - w/v,
    r_j=U_{d-1}(a^(n-1-j),b^j)/U_{d-2}(a^(n-1-j),b^j),

and r_j is strictly increasing in j because b>a and the entries are positive. In particular L is unimodal on integer j. Every binary anchor C_h has its minimum at j=h, possibly tying one adjacent value in degenerate all-constant endpoints only. These statements follow by the finite-difference formulas and the weighted deletion identity given in Part III.

### Necessity: no two interior coordinates

For a fixed anchor A, F_A(B) is a symmetric multi-affine polynomial of B. Since F_A(A)=0, A is a global minimizer on the cube [a,b]^n if it is an anchor.

Suppose A has two interior entries x,y and let R be the remaining n-2 entries. Write

    beta=(d-1)v/binom(n,d)>0,
    gamma=d w/binom(n,d-1)>0.

On the two-dimensional face that varies just x,y, the nonconstant part is

    [beta e_{d-1}(R)-gamma e_{d-2}(R)](x+y)
       +[beta e_{d-2}(R)-gamma e_{d-3}(R)]xy.

If d=2 use e_{-1}=0. A bilinear function with an interior local minimum must have zero linear coefficients and zero xy coefficient: its Hessian has eigenvalues c,-c, so c=0; then its gradient forces the linear coefficients to vanish.

For d=2 the xy coefficient equals beta e_0(R)=beta>0, a contradiction. For d>=3 the two vanishing conditions imply

    e_{d-2}(R)^2=e_{d-1}(R)e_{d-3}(R).

The list R is strictly positive and has length n-2>=d-2. Newton's binomially normalized inequalities imply strict unnormalized inequality here whenever d-1<=n-2, because the binomial normalization factor is strictly larger than one. If d-1>n-2 then e_{d-1}(R)=0 whereas e_{d-2}(R)>0. Both possibilities contradict equality. Therefore there is at most one interior entry.

### Necessity: the unique interior value

If A=R+x has exactly one interior entry, the derivative of F_A(B) in the corresponding B coordinate, evaluated at B=A, must vanish. This is

    beta e_{d-1}(R)-gamma e_{d-2}(R)=0.

Substitute

    v=[e_{d-1}(R)+x e_{d-2}(R)]/binom(n,d-1),
    w=[e_d(R)+x e_{d-1}(R)]/binom(n,d).

After multiplication by the positive common denominator the equation becomes

    (d-1)e_{d-1}(R)^2-d e_d(R)e_{d-2}(R)
          -x e_{d-1}(R)e_{d-2}(R)=0.

Both denominator elementary polynomials are positive since n-1>=d-1 and a>0. This gives the asserted x_h uniquely. All other entries of R must be endpoints by the no-two-interior result.

### Sufficiency and location of x_h

The binary cases are the all-degree two-level theorem. For a fixed endpoint list R, consider A_x=R+x. Let D(x) be the self derivative just computed. Its sign is exactly the sign of x_h-x, because the omitted factor and e_{d-1}(R)e_{d-2}(R) are positive.

At x=a the anchor A_a is binary and varying that coordinate into the cube cannot lower F_{A_a}, so D(a)>=0; hence x_h>=a. At x=b the anchor A_b is binary and varying downward cannot lower its residual, so D(b)<=0; hence x_h<=b. If R contains both a and b, the weighted deletion average in the binary theorem is strictly between its two distinct deletion ratios, so these two derivatives are strict. Therefore a< x_h< b. If R is constant, direct substitution gives x_h=a or b.

For A=R+x_h, the fixed polynomial F_A is affine and has zero derivative in its interior coordinate. Thus

    F_A(R+a)=F_A(R+x_h)=F_A(R+b)=0.

The two endpoint lists have adjacent counts h and h+1. The binary count sequence for this fixed v,w is unimodal, so two adjacent equal zero values at a sign change are its global minimum. More explicitly their zero difference says r_h=w/v; strict monotonicity gives negative increments below h and positive increments above h. Hence every binary cube vertex has nonnegative residual. Multi-affine endpoint interpolation proves F_A(B)>=0 for all B in [a,b]^n.

Finally for N>=n, take a uniform n-subset C of B. For k=d-1,d, the indexed-subset counting identity gives E U_k(C)=U_k(B). Therefore F_A(B)=E F_A(C)>=0.

### Scope

This is a complete classification of the stronger interval-universal property for strictly positive compact intervals. It does not assert that an arbitrary original A outside a selected interior gap is an anchor for that gap, and does not prove the original arbitrary-population gap-insertion conjecture. It gives an exact criterion for when the stronger all-output contraction statement is possible, and an explicit witness mechanism for its failure: any non-anchor A in [a,b]^n has a binary n-list B with F_A(B)<0.

### Zero lower endpoint: complete extension

For [a,b]=[0,b] with b>0 the exact classification is:

* every A with U_d(A)=0 is an anchor; equivalently A has at most d-1 strictly positive entries;
* among A with U_d(A)>0, exactly the binary endpoint lists A in {0,b}^n are anchors.

Indeed U_d(A)=0 gives F_A(B)=(d-1)U_{d-1}(A)U_d(B)>=0 for every nonnegative B, so no interval or length restriction beyond defining the means is needed.

If U_d(A)>0, A has at least d positive entries and U_{d-1}(A)>0. Suppose two entries are strictly inside (0,b). Removing them leaves at least d-2 positive entries. Thus e_{d-2}(R)>0; if e_{d-1}(R)=0, the two-flat-face equations contradict this immediately. If e_{d-1}(R)>0, strict unnormalized Newton still applies after ignoring zero entries, and again forbids the flat face. The d=2 argument continues to be the strictly positive constant xy coefficient. There can therefore be at most one interior positive entry.

If exactly one exists, write A=R+x with 0< x< b. The list R contains h copies of b and all other entries zero. U_d(A)>0 requires h>=d-1, so e_{d-1}(R),e_{d-2}(R)>0 and the self-derivative equation still gives x=x_h. Direct binomial ratios yield

    (d-1)e_{d-1}(R)/e_{d-2}(R)=(h-d+2)b,
    d e_d(R)/e_{d-1}(R)=(h-d+1)b,

where the second value is zero when h=d-1. Hence x_h=b, contradicting x< b. Therefore no interior positive entry is allowed and A is binary. Binary sufficiency is already the all-degree theorem with zero lower endpoint, obtained by polynomial continuity from positive a.

When a=b (including a=b=0), the cube has one point and every permitted A,B is constant at that same value. Direct substitution gives F_A(B)=0.


# Part V. Conditional adjacent-mean frontier and fixed-length insertion optimization

### Model

Fix d>=2, an original nonnegative list A of length n>=d with v_A=U_{d-1}(A)>0, an integer q>=1, and 0<=a< b. Put N=n+q. The new list Z ranges over [a,b]^q. No assumption that [a,b] is a gap of A is needed for this optimization theorem. Define

    X(Z)=U_{d-1}(A++Z),  Y(Z)=U_d(A++Z).

For k=0,...,q let Z_k=(a^(q-k),b^k) and (X_k,Y_k)=(X(Z_k),Y(Z_k)). For k=0,...,q-1 let R_k=A++a^(q-1-k)++b^k and

    r_k=U_{d-1}(R_k)/U_{d-2}(R_k).

The denominator is strictly positive because A already has at least d-1 positive entries. Use U_0=1 when d=2.

### The exact region theorem

The sequence X_k is strictly increasing. Consecutive slopes are

    (Y_{k+1}-Y_k)/(X_{k+1}-X_k) = [d/(d-1)] r_k,

and r_k is strictly increasing. Let L be the piecewise linear interpolation of the vertex points (X_k,Y_k).

For each x in [X_0,X_q] there is a unique t(x) in [a,b] satisfying

    U_{d-1}(A++t(x)^q)=x.

Set H(x)=U_d(A++t(x)^q). Then the exact attainable set is

    {(X(Z),Y(Z)): Z in [a,b]^q}
      = {(x,y): X_0<=x<=X_q, L(x)<=y<=H(x)}.

Each lower-boundary point between vertices k,k+1 is attained by q-1 endpoint entries (q-1-k copies a, k copies b) and one intermediate entry. Each upper-boundary point is attained by the constant inserted list t(x)^q. For q>=2 the upper optimizer is unique up to permutation (all entries are the same). Lower optimizers are exactly the indicated endpoint/one-interior lists, with the usual endpoint duplication at vertices.

This is a theorem for arbitrary original A, all d,n,q, and zero interval endpoints. Its universal-gap-sign consequence has not been proved: the frontier gives a computable exact answer for any fixed A,q,a,b, while the original conjecture quantifies over all such A and unbounded q under a gap condition.

### Slopes and monotonicity

Replacing a single entry a by b gives

    X_{k+1}-X_k=(d-1)(b-a)/N * U_{d-2}(R_k),
    Y_{k+1}-Y_k=d(b-a)/N * U_{d-1}(R_k).

For a positive-denominator elementary ratio e_j(S+x)/e_{j-1}(S+x), write p=e_j(S),t=e_{j-1}(S),u=e_{j-2}(S). Then

    d/dx [(p+xt)/(t+xu)] = (t^2-pu)/(t+xu)^2 >0.

Strict unnormalized Newton gives the numerator positivity under the present positive-support assumption; for j=1 take e_{-1}=0 and the derivative is 1. Replacing one a by b in R_k therefore strictly increases r_k. The normalizing binomial factor is independent of k.

### Lower boundary

Both coordinates X,Y are affine in each new entry separately. Endpoint interpolation expresses every attainable point as a convex combination of the q+1 binary vertex points. Strictly increasing edge slopes show that their polygonal chain is the lower convex hull, giving Y>=L(X).

On the face with q-1 fixed endpoints and one variable z in[a,b], both X and Y vary affinely. The face therefore realizes every point on the corresponding polygonal edge exactly. This proves sharpness of the entire lower boundary.

For equality, a supporting functional Y-lambda X has a global minimum at the proposed list. If two new entries are interior, its restriction to their face is bilinear. At an interior minimum its linear and mixed coefficients vanish, forcing e_{d-2}(R)^2=e_{d-1}(R)e_{d-3}(R) for the remaining list R (for d=2 the mixed coefficient is a positive constant). Original A remains in R, so strict Newton applies and rules this out. Consequently at most one new entry is interior. Strictly ordered edge slopes then force the indicated adjacent endpoint counts; the fixed X determines the remaining entry uniquely.

### Upper boundary and filling the interval

Fix X, equivalently fix the raw elementary polynomial e_{d-1}(A++Z). Choose two distinct new entries x< y and let R be all the remaining entries, including A. Set

    D=e_{d-2}(R)>0, E=e_{d-3}(R)>=0, C=e_{d-1}(R),

with E=0 for d=2. Holding X fixed is equivalent to holding

    K=D(x+y)+E xy

fixed. There is a unique t in[x,y] with 2Dt+Et^2=K. Moreover

    sqrt(xy)<=t<=(x+y)/2,

and both inequalities are strict if x< y (apart from the upper equality when E=0). Moving continuously along the arc

    y(z)=(K-Dz)/(D+Ez), x<=z<=t,

keeps both new entries in[x,y] and preserves X. Along this move their product increases. The change in raw e_d is

    Delta e_d = [D^2-CE]/D * Delta(xy) >0,

by strict Newton. Thus any pair of unequal new entries can be equalized at fixed X while strictly raising Y.

Iteratively equalize the current smallest and largest new entries. After one full equalization,

    x^2+y^2-2t^2 >= (x-y)^2/2.

The sum of squares is nonnegative and decreases, so the squared range tends to zero. All new entries converge to one common t, and continuity preserves X. Strict monotonicity of U_{d-1}(A++t^q) in t identifies the limit uniquely as t(X). This proves the upper bound and its equality statement.

Begin at the sharp lower-boundary list at X. The successive continuous equalization arcs raise Y continuously toward H(X). For any y strictly between L(X) and H(X), some finite sequence reaches a value above y, and the intermediate value theorem on the concatenated finite path gives a list realizing y. Endpoints L(X) and H(X) are already attained. This proves equality of the full feasible region, not only its convex hull. For q=1 the single affine image is both boundaries.

### Exact minimization of the original chord for fixed insertion length

Let w_A=U_d(A) and rho_A=w_A/v_A. The fixed-A residual is

    F_A(Z)=(d-1)v_A Y(Z)-d w_A X(Z)+v_A w_A.

Endpoint interpolation reduces its minimum to Z_k. Consecutive increments satisfy

    F_A(Z_{k+1})-F_A(Z_k)
      =d(d-1)(b-a)/N * v_A U_{d-2}(R_k) * (r_k-rho_A).

Because r_k is strictly increasing, there is a single sign change. If rho_A< r_0 the unique minimum is k=0. If rho_A>r_{q-1}, it is k=q. Otherwise choose the first k with r_k>=rho_A; this k is a minimum, and if equality holds k+1 is the only other tied binary minimum. This gives an exact finite witness of either F>=0 for all inserted values, or a violating endpoint insertion for that A,q and interval. It does not claim that a valid original-gap counterexample exists.

### Arithmetic complexity and certificate

Assume rational input and regard q in binary, allowing a succinct repeated-value witness. Precompute e_0(A),...,e_d(A) in O(nd) arithmetic operations. At any k, coefficients through degree d-1 of

    prod_{a_i in A}(1+a_i z) (1+a z)^(q-1-k)(1+b z)^k

can be obtained in O(d^2) arithmetic operations from binomial coefficients of order at most d and the precomputed original coefficients. Exact binary search on the ordered r_k therefore finds a minimizer in O(d^2 log(q+1)) additional arithmetic operations. Constructing the exact minimal residual has the same bounded-degree cost. For fixed d all intermediate rational bit lengths are polynomial in the explicit input bit length and log(q+1); this is not a strongly polynomial bit-complexity claim.

A certificate contains k, the adjacent signs r_{k-1}<=rho_A<=r_k (with missing boundary sides omitted), the exact residual at k, and the stated known monotonicity proof. Only O(d) rational coefficients and O(log q) count bits are needed beyond the original input; no q-entry witness is materialized. A tie is reported explicitly.


# Part VI. Rational encoding and bit complexity

### 1. Model, parameters, and result

The input consists of `K` nonnegative rational observations

\[
 e_i=p_i/q_i,\qquad p_i\ge0,\quad q_i\ge1,
\]

whose numerators and denominators each have at most `B` binary digits, an
integer degree `d`, and a rational accuracy parameter

\[
 \epsilon=u/v\in(0,1],\qquad u,v\in\mathbb N,
\]

whose numerator and denominator each have at most `B_epsilon` binary digits.
Fractions need not initially be in lowest terms. Assume first that
`2<=d<=K` and at least one observation is positive. The all-zero case and
`d>K` are handled in Section 7.

We use ordinary binary integer addition, comparison, multiplication, and
long division. Operations on integers of at most `h` bits cost `O(h^2)` bit
operations under school arithmetic; this deliberately also bounds the
cheaper additions and comparisons. All displayed rational outputs may be
unreduced integer pairs, so no greatest-common-divisor computation is needed
for this implementation.

Define

\[
 P=2dv+u,\qquad Q=2dv,\qquad
 \gamma=P/Q=1+\frac{\epsilon}{2d},\qquad
 \ell=\max\{\operatorname{bits}(P),\operatorname{bits}(Q)\}.
 \tag{1}
\]

Then

\[
 \ell\le B_\epsilon+\lceil\log_2(2d+1)\rceil+1.
 \tag{2}
\]

Let `a=p_*/q_*` be a smallest positive observation, set `R=max_i e_i/a`,
and define the **largest occupied possible exponent**

\[
 M=\max\{k\in\mathbb N:a\gamma^k\le\max_i e_i\}
   =\left\lfloor\frac{\log R}{\log\gamma}\right\rfloor.
 \tag{3}
\]

Here `N` denotes a candidate list length below; `M` is exclusively a grid
exponent. The main proof sometimes counts the number of possible positive
bins instead, which is `M+1` in the present notation. No logarithm is
evaluated by the algorithm.

The following explicit size parameters will suffice:

\[
 \begin{split}
 L_K&=\lceil\log_2(K+1)\rceil,\\
 S&=2B+(M+1)\ell+8,\\
 T&=4d(S+L_K+2).
 \end{split} \tag{4}
\]

Let `L` be the actual number of distinct rounded observations, including
zero if it occurs. Then

\[
 M\le\frac{8dB}{\epsilon},\qquad
 L\le\min\{K,M+2\}. \tag{5}
\]

**Theorem (explicit bit bounds).** The run reduction and downward
quantization of the main proof can be implemented to return one complete
discovery row, with a rational lower bound, its multiplicative upper bound,
and a two-integer attaining witness for every entry, in

\[
 O\!\left(
 K\log(K+1)B^2+(K+M+1)S^2+dK(L+2)T^2
 \right) \tag{6}
\]

bit operations. It can return the full triangular discovery matrix with
these certificates in

\[
 O\!\left(
 K\log(K+1)B^2+(K+M+1)S^2+dK^2(L+2)T^2
 \right). \tag{7}
\]

The sorting and quantization terms are paid once, also for the full matrix.
If the input order is already supplied, omit the sorting term. The constants
in these bounds are absolute. Both bounds are polynomial in
`K, B, d, B_epsilon, 1/epsilon`. They are not claimed to be polynomial in
the binary encoding length `B_epsilon` alone.

An optional exact evaluation of each selected witness on the **original**
observations has the additional costs

\[
 O(dK T_{\rm orig}^2)\quad\text{for one row},\qquad
 O(dK^2 T_{\rm orig}^2)\quad\text{for the full matrix},
 \tag{8}
\]

where one may take

\[
 T_{\rm orig}=4\bigl(KB+dL_K+2\bigr).
 \tag{9}
\]

These additional bounds include the required original-data prefix
preprocessing; they do not assume a separate traversal of every selected
subset.

### 2. Exact grid construction and its integer sizes

Every positive input is larger than `2^{-B}` and smaller than `2^B`, since
`p_i,q_i<2^B` and a positive numerator is at least one. Hence

\[
 \log R\le2B\log 2.
\]

For `0<=x<=1`, the elementary inequality
`log(1+x)>=x/2` follows, for example, by integrating
`1/(1+x)>=1/2`. Apply it at `x=epsilon/(2d)` to get

\[
 \log\gamma\ge\frac{\epsilon}{4d}.
\]

Thus

\[
 M\le\frac{8dB\log 2}{\epsilon}\le\frac{8dB}{\epsilon},
\]

which proves the first part of (5). There are `M+1` possible positive levels
and at most one zero level, proving its second part.

To construct the grid exactly, generate the fractions

\[
 a\gamma^k=\frac{p_*P^k}{q_*Q^k},\qquad k=0,1,\ldots,M+1,
 \tag{10}
\]

by successive integer multiplications. Stop at the first level above the
largest observation. A sweep through the positive input in ascending order
assigns each observation the greatest level no larger than it. Rational
comparison uses cross multiplication. A comparison with `p_i/q_i` has
integers of at most

\[
 2B+(M+1)\ell+O(1)=O(S)
\]

bits. The construction and sorted sweep use `O(K+M+1)` such operations,
therefore `O((K+M+1)S^2)` bit operations. Sorting the original rational
observations takes `O(K log(K+1))` comparisons of `O(B)`-bit cross products,
giving the first term in (6) and (7).

After the exponents `k_i` have been determined, all rounded values have the
single common denominator

\[
 D=q_*Q^M. \tag{11}
\]

More explicitly,

\[
 \widetilde e_i=A_i/D,\qquad
 A_i=\begin{cases}
 0,&e_i=0,\\
 p_*P^{k_i}Q^{M-k_i},&e_i>0.
 \end{cases} \tag{12}
\]

The denominator `D` and every `A_i` have at most
`B+M ell+O(1)` bits. They can be generated with `O(M+K+1)` further
`O(S)`-bit operations: first form `Q^M`, then start at
`A_0=p_*Q^M` and obtain successive integer levels by

\[
 A_{k+1}=(A_k/Q)P,\qquad 0\le k< M. \tag{13}
\]

The division in (13) is exact because `A_k` has the explicit factor
`Q^{M-k}`. Retain only the levels needed by the observations if desired.
This also fits the quantization term already stated. Integer powers are
thus not being treated as unit-cost operations.

The `M+1` in the definition of `S` is intentional. If `R=1`, then `M=0`,
but the first comparison above the sole positive level, and the factor
`gamma^d` in the output certificate, can still involve the full encoding
length of `epsilon`. A bound using only `B+M ell` would omit that work.

### 3. Common-denominator candidate arithmetic

For a list of rounded integer numerators `A_C`, let

\[
 E_j(C)=e_j(A_C),\qquad E_0(C)=1.
\]

Only degrees `0,...,d` are stored. On appending an integer numerator `A`,
use the usual descending-degree recurrence

\[
 E_j\leftarrow E_j+A E_{j-1}. \tag{14}
\]

Since `|C|<=K` and all `A_i<2^S`,

\[
 0\le E_j(C)\le\binom{|C|}{j}2^{jS}
            \le K^j2^{jS}. \tag{15}
\]

Consequently every stored degree-`j` integer has at most
`j(S+L_K)+O(1)` bits. Products and sums in (14), as well as the
head/tail convolutions below, have `O(T)` bits. Nonnegativity also ensures
that each partial sum in a convolution is bounded by its final sum.

Fix a discovery row `r`, and use the head and tail lists from the main
proof:

\[
 H_m=(e_{r-m+1},\ldots,e_r),\qquad
 T_t=(e_{K-t+1},\ldots,e_K).
\]

They are disjoint, and their combined length is `N=m+t<=K`. For `N>=d`,
the rounded candidate is exactly

\[
 F_d(\widetilde H_m\mathbin{++}\widetilde T_t)
 =\frac{C_{m,t}}{D^d b_N},\qquad
 C_{m,t}=\sum_{j=0}^d E_j(H_m)E_{d-j}(T_t),\qquad
 b_N=\binom{N}{d}. \tag{16}
\]

For `1<=N< d`, use the short-list product convention and write it with the
same common denominator power:

\[
 F_d(\widetilde H_m\mathbin{++}\widetilde T_t)
 =\frac{C_{m,t}}{D^d},\qquad
 C_{m,t}=\left(\prod_{i\in H_m\cup T_t}A_i\right)D^{d-N}.
 \tag{17}
\]

Set `b_N=1` in this case. Products for the empty tail equal one; a discovery
candidate itself is never empty because `m>=1`.

Powers `D^h`, `0<=h<=d`, can be precomputed using `O(d)` multiplications.
For the binomial factors, start with `b_d=1` and use

\[
 b_N=b_{N-1}\,N/(N-d),\qquad N=d+1,\ldots,K. \tag{18}
\]

The divisions are exact. Every binomial coefficient has at most
`d L_K+O(1)` bits, and the temporary multiplication by `N` in (18) also
fits `O(T)` bits.

To compare two candidates, cancel the shared positive factor `D^d` and
compare `C_1 b_2` with `C_2 b_1`. Formula (15) bounds each candidate
numerator by `d(S+L_K)+O(1)` bits and each binomial factor by
`d L_K+O(1)` bits. The comparisons therefore have `O(T)`-bit
intermediates. The explicit constant in (4) also covers the denominators
of output fractions and the multiplication by the certificate factor
`P^d/Q^d`.

**Do not retain unused long prefix products.** A separate product shortcut,
if used, is stored only when the prefix length is strictly less than `d`.
At longer lengths, store a sentinel or omit that field; the degree-`d`
symmetric sum handles all relevant full-length evaluations. If a combined
candidate has `N< d`, both of its component prefixes have length `< d`, so
the required shortcuts are present. The empty prefix has product one.
Storing complete products at all prefix lengths, even though they are
never used, can create `O(KS)`-bit integers and would invalidate the
stated `O(d(S+log K))` bound on all stored rounded-data integers when
`K` is much larger than `d`.

All integer operations just described consequently cost `O(T^2)` bit
operations. This is an explicit denominator-managed implementation, not
an assumption that unbounded rational arithmetic has constant cost.

### 4. Candidate counts, witnesses, and output size

The exact run theorem in the main proof says that, for each head length
`m`, it suffices to evaluate all cumulative constant-run boundaries in the
ascending tail, together with `t=d-m` when that index is feasible. There
are at most `L+2` candidates. Its proof includes the first full-length
boundary and the product convention, so no extra scan of all short lists
is hidden in this count.

Building degree-`0,...,d` prefix sums costs `O(dK)` integer operations for
one row. Evaluating one full candidate via (16) costs `O(d)` operations;
(17) is cheaper. Candidate comparisons and regularization of the head
minima use `O(K(L+2))` further operations. The precomputation in (18) and
all powers used above are absorbed by `O(dK(L+2))`. Together with Section
2, this proves (6).

For the full matrix, compute all `K` rows. Reuse the sorting, grid,
integer rounded observations, and the binomial table. Tail prefixes may
also be reused. The conservative bound obtained by allowing `O(dK)`
prefix work per row is `O(dK^2(L+2))` integer operations after
quantization, which proves (7).

For each entry `0<=j< r<=K`, the algorithm records an attaining pair
`(m_*,t_*)` from its searched candidates and subsequent head
regularization. The pair specifies the original-index subset

\[
 I_*={r-m_*+1,\ldots,r\}\cup
      {K-t_*+1,\ldots,K\}. \tag{19}
\]

The rounded input retains the original sorted index order; no fresh
permutation inside newly created ties is required. Each pair needs
`O(log K)` bits. Any deterministic attaining pair is allowed. This does
not claim the globally leftmost or rightmost minimizer over all skipped
indices, which need not be present among run boundaries in degenerate
zero cases.

The main proof supplies the pointwise certificate

\[
 \widetilde D_{r,j}\le D_{r,j}
 \le \gamma^d\widetilde D_{r,j}
 \le(1+\epsilon)\widetilde D_{r,j}. \tag{20}
\]

The lower endpoint is the exact rational represented in (16) or (17) for
the selected pair. The numerical upper endpoint in (20) is obtained by
multiplying it by `P^d/Q^d`. Precompute these two powers in `O(d)`
integer multiplications. Each endpoint has `O(T)`-bit numerator and
denominator. Generating and writing one lower/upper/witness triple costs
at most `O(T^2)` operations, absorbed in (6) and (7). The output size is

\[
 O(K(T+\log K))\quad\text{for one row},\qquad
 O(K^2(T+\log K))\quad\text{for the full matrix}. \tag{21}
\]

The factor upper endpoint is not asserted to equal the original value
at `I_*`. The optional exact original witness evaluation is addressed
next.

### 5. Exact original-data witness upper endpoints

Using the original inputs, define

\[
 U^*_{r,j}=F_d((e_i)_{i\in I_*}).
\]

The witness property and the candidatewise rounding inequality give

\[
 \widetilde D_{r,j}\le D_{r,j}\le U^*_{r,j}
 \le\gamma^d\widetilde D_{r,j}. \tag{22}
\]

Here is a representation that computes these values without an
unnecessary `d`-fold enlargement of the original common denominator.
For an original-data prefix `C`, let

\[
 D_C=\prod_{i\in C}q_i,\qquad
 G_j(C)=D_C e_j((p_i/q_i)_{i\in C}),\qquad 0\le j\le d.
 \tag{23}
\]

For the empty list, `G_0=1` and all positive-degree `G_j` are zero.
On appending `p/q`, update in decreasing degree using

\[
 G_j\leftarrow qG_j+pG_{j-1}\quad(j=d,d-1,\ldots,1),
 \qquad G_0\leftarrow qG_0. \tag{24}
\]

The old `G_0` is used before its final update. Identity (24) follows
directly by multiplying the elementary-symmetric recurrence by
`D_{C++(p/q)}=qD_C`. In particular all `G_j` are integers. More explicitly,

\[
 G_j(C)=\sum_{\substack{J\subseteq C\\|J|=j}}
       \prod_{i\in J}p_i\prod_{i\in C\setminus J}q_i.
 \tag{25}
\]

If `|C|=s`, each summand has at most `sB` bits before a harmless constant,
and there are at most `K^j` summands. Hence

\[
 \operatorname{bits}(G_j(C))\le sB+jL_K+O(1)
                              \le KB+dL_K+O(1). \tag{26}
\]

For disjoint head and tail prefixes with combined length `N>=d`,

\[
 F_d(H_m\mathbin{++}T_t)=
 \frac{\sum_{j=0}^dG_j(H_m)G_{d-j}(T_t)}
      {G_0(H_m)G_0(T_t)\binom{N}{d}}. \tag{27}
\]

Because their lengths sum to at most `K`, the terms in this convolution,
their partial sums, and the output denominator all have
`O(KB+d log K)` bits. One can also check the bound directly by applying
(25) to the union. There is no additional factor of `d` multiplying the
`KB` term.

For `N< d`, retain the original numerator products
`prod p_i` only for prefixes of length `< d` and use

\[
 F_d(H_m\mathbin{++}T_t)=
 \frac{(\prod_{i\in H_m}p_i)(\prod_{i\in T_t}p_i)}
      {G_0(H_m)G_0(T_t)}. \tag{28}
\]

An empty tail numerator product equals one. All numerators and
denominators in (28) also fit `O(T_orig)` bits. The denominators `G_0`
of long prefixes are required by (27) and legitimately have `O(KB)`
bits; this is included in (9), unlike the unused rounded long products
discussed in Section 3.

For one row, constructing these original-data head and tail prefixes
requires `O(dK)` integer operations, and evaluating all `r<=K`
selected witnesses costs `O(dK)` further operations. Their operands,
results, and temporary products fit `O(T_orig)` bits, proving the first
part of (8). Repeating for all rows gives its second part. Storing or
writing the exact upper endpoints adds `O(K T_orig)` output bits per
row or `O(K^2 T_orig)` for the full matrix.

This optional computation is separate from (6) and (7). A global
denominator `prod_i q_i` raised to the `d`th power would also give a
polynomial implementation, but (23)--(27) provide the sharper stated
bound and avoid charging original exact-witness costs to a certificate
that only returns the factor upper endpoint.

### 6. What the polynomial statement means

Combining (2), (4), and (5) gives, conservatively,

\[
 S=O\!\left(B+
       \left(1+\frac{dB}{\epsilon}\right)
       (B_\epsilon+\log(d+1))\right),\qquad
 T=O(d(S+\log(K+1))). \tag{29}
\]

Inserting these into (6) and (7) proves the asserted polynomial bit
bounds with no real-number oracle. The number of occupied levels `L`
can be substantially smaller than `M+1`; this improves candidate
enumeration, while the simple exact grid construction still costs
`O(M+K+1)` operations. We do not replace that grid cost by `O(L+K)`
without providing a different construction.

This establishes implementability in the usual rational model. It does
not claim a strongly polynomial algorithm, a bound polynomial in
`log(1/epsilon)`, or a floating-point stability result. In particular,
`1/epsilon` can be exponential in its encoding length. The exact
discovery problem already has polynomial-time rational algorithms, so
the term FPTAS by itself would not improve its established polynomial-time solvability.
The useful comparison remains the actual candidate count and resulting
cost at a specified accuracy, dynamic range, and number of occupied
levels.

The proof also does not resolve the general cubic gap-chord conjecture.
The run algorithm relies on its own constant-run endpoint theorem and
the first full-length boundary, not on that conjecture.

### 7. Degeneracies and scope of the certificate

**All observations zero.** Every nonempty candidate has value zero under
both the product and the full-degree conventions. Return the exact zero
matrix and any admissible head-only witness. No `a`, `R`, or grid
exponent needs to be defined. Scanning the input and writing the requested
output have polynomial bit cost.

**One positive level, possibly with zeros.** If `R=1`, then `M=0` and
`L<=2`. Equations (4)--(7) retain the required constant and encoding
costs. All positive observations are already at the single grid level;
the rounded data are exact.

**Zeros and equality to a grid boundary.** Zero numerators remain zero,
and exact cross multiplication determines boundary membership, including
ties. All denominators in this proof are strictly positive. The zero
and short-list cases therefore require no division by a vanishing
symmetric sum. The constant-run endpoint theorem's zero-case proof is
the continuity argument in the main document.

**Degree larger than the number of observations.** If `d>K`, every
candidate is a product, so omit quantization and the degree-`d` arrays
and return exact answers. For a fixed row, write the original rational
head and tail prefix products as `h_m` and `t_t`, with `t_0=1`.
Nonnegativity gives

\[
 W_m=h_m\min_{0\le t\le K-r}t_t. \tag{30}
\]

Thus the head/tail minima and the row regularization use `O(K)` rational
operations. Products and rational-comparison intermediates have
`O(KB+1)` bits. After sorting, a conservative bit bound is
`O(K(KB+1)^2)` for one row and `O(K^2(KB+1)^2)` for the full matrix.
This avoids any loop of length `d` when a very large `d` is supplied
in binary. Reading and comparing that degree adds its encoding length
to the cost. The main bounds (6)--(9) concern `2<=d<=K`.

**Statistical interpretation.** Quantization is data dependent and does
not assert independence of the rounded vector. Its conservative
inferential use rests on the pointwise domination in (20), under the
validity assumptions of the original discovery construction. The upper
endpoints in (20) or (22) are numerical certificates, not automatically
conservative e-statistics. Exact integer representation changes none of
these qualifications.



# Computational evidence and reproducibility

The proofs above establish the unbounded statements. The accompanying exact implementation uses Python rational arithmetic and is checked against both direct indexed-subset closure and a separately written exhaustive head/tail scan. These finite checks diagnose implementation and boundary errors; they do not replace the proofs. The original three-observation and ratio-separation symbolic checks remain available with the preserved earlier manuscript.

The current discovery implementation checks 13552 entries against the original subset definition, 22548 against the independent candidate scan, and 22548 corresponding attaining subsets. The 253 input families include 142 with zeros and cover degrees exceeding the input length, where only the product convention applies. A further 1002 quantized entries and 1002 original-data witness brackets are checked exactly. Two deliberate regression examples confirm that omitting the first full-degree boundary loses the true minimum.

The run lemma is additionally attacked on 3,196 full-length constant-run sequences and 115,056 subintervals. Separate exact checks cover 31,488 endpoint coefficients, 552 ratio crossings, 10,128 subset-elevation identities, and the anchor-classification boundary families. Counts refer to finite diagnostics and carry no probability-of-correctness interpretation.

## Candidate counts and exact certificates

| Input size $K$ | Degree $d$ | Requested row | Distinct original values | Evaluated run candidates | Full scan candidates | Interpretation |
|---:|---:|---:|---:|---:|---:|---|
| 1000 | 3 | 500 | 8 | 2,502 | 250,500 | Repeated values compress candidates |
| 2000 | 3 | 1000 | 8 | 5,002 | 1,001,000 | Repeated values compress candidates |
| 4000 | 3 | 2000 | 8 | 10,002 | 4,002,000 | Repeated values compress candidates |
| 1000 | 5 | 500 | 8 | 2,504 | 250,500 | Repeated values compress candidates |
| 1000 | 3 | 500 | 1000 | 250,500 | 250,500 | No compression for distinct values |
| 2000 | 3 | 1000 | 2000 | 1,001,000 | 1,001,000 | No compression for distinct values |

These counts are deterministic operation-level evidence. The accompanying floating-point wall-clock timings are environment-specific and are not certified numerical calculations. For the 4,000-input, eight-value cubic example, the candidate count decreases from 4,002,000 to 10,002. With every value distinct, the exact algorithm correctly exhibits no candidate reduction; it does not promise a general exact speedup.

On a separate 1,000-input rational example with 1,000 distinct values and $\varepsilon=1/4$, exact downward quantization uses 17 levels. For row 500, there are 10 tail runs, 5,502 candidate evaluations and 500 original-witness evaluations. The largest exact ratio of the witness upper certificate to the lower output is approximately 1.06996; the proved bound is $\gamma^3=15625/13824\approx1.13028<1.25$. The reported decimal is descriptive; all certificate comparisons use exact fractions. This experiment does not compute the original full candidate scan at that size and is not used as an independent correctness oracle.

The files `code/discovery_algorithm.py`, `code/verify_discovery_algorithm.py`, and `code/benchmark_discovery.py` provide the implementation, independent checks and deterministic performance examples. `REPRODUCTION.md` records commands, inputs and the distinction between exact certificates and timing-only floating-point runs. The matrix interfaces that return a tuple materialize all entries; the iterator interfaces yield rows with the stated working-memory bound.

## Bernoulli likelihood-ratio demonstration


The benchmark also generates one fixed sample with seed `20261128`, `K=1000`, null success probability `1/50`, and alternatives `p1_i=(700+(i mod 201))/1000`. Indices divisible by five use the alternative probability; the remainder use the null probability. Each success yields exact likelihood ratio `50*p1_i`; each failure yields `(1-p1_i)/(49/50)`. Inputs are sorted before computing degree-three rows.

For threshold 20, “sure above” means `lower>=20`, “sure below” means `upper<20`, and “ambiguous” means the bracket contains the threshold. Every classification is checked against the exact original-input reference row.

| Row | Epsilon | Original candidates | Rounded candidates | Sure above | Sure below | Ambiguous | Exact reference above |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 50 | 1/4 | 16,152 | 1,652 | 0 | 50 | 0 | 0 |
| 50 | 1/10 | 16,152 | 4,002 | 0 | 50 | 0 | 0 |
| 100 | 1/4 | 27,602 | 3,202 | 45 | 54 | 1 | 46 |
| 100 | 1/10 | 27,602 | 7,602 | 46 | 54 | 0 | 46 |

For row 100, the maximum observed upper/lower ratios are approximately `1.07335` and `1.02467`, respectively. The finer grid resolves the single ambiguous entry at omission allowance `j=45`. This is one computational certificate demonstration of the established discovery matrix. It estimates neither statistical power nor a type-I error rate; no new statistical validity theorem is inferred from it.

For row 100 in this implementation run, the exact original finite-alphabet calculation took about 0.222 seconds, the coarser certificate about 0.192 seconds, and the finer certificate about 1.929 seconds. Fewer candidate evaluations therefore do not ensure lower exact-rational wall-clock cost. These timings describe one environment, not an asymptotic or statistical guarantee.


# Appendix A. Preserved three-observation cubic theorem

The following theorem and analytic certificates retain the earlier exact result. The references [1] and [2] in this appendix mean [VW24] and [Quad26], respectively. This result alone has no unrestricted discovery-row complexity consequence.

### 1. Definitions and theorem

For a finite indexed list $C=(c_1,\ldots,c_m)$, let

$$
e_k(C)=\sum_{1\le i_1<\cdots< i_k\le m}c_{i_1}\cdots c_{i_k},
\qquad U_k(C)=\frac{e_k(C)}{\binom mk}\quad(m\ge k).
$$

Repeated values remain different indexed entries in these sums.

**Theorem.** Let $A=H\mathbin{++}T$ be a list of three nonnegative real numbers, with $H$ nonempty. Let $Z$ be any finite list of nonnegative real numbers. Require the two separate conditions

$$
\forall t\in T\ \forall z\in Z:\ t\le z,
\qquad
\forall z\in Z\ \forall h\in H:\ z\le h.
$$

Then, for $B=A\mathbin{++}Z$,

$$
E(A;Z):=2U_2(A)U_3(B)-3U_3(A)U_2(B)+U_2(A)U_3(A)\ge0.
\tag{1}
$$

The theorem does not require $U_2(A)>0$. Thus it covers the polynomial form of the original conjecture as well as its degenerate zero cases. When $U_2(A)>0$, division by $U_2(A)$ gives the source's $G_3(A;Z)\ge0$.

**Empty-block convention.** The two displayed gap conditions must not be replaced by a single quantifier over triples $(t,z,h)\in T\times Z\times H$. That replacement would make both inequalities vacuous when $T$ is empty. Here the upper bound $z\le h$ remains imposed.

### 2. Reduction to the three endpoint problems

The assertion is immediate if $Z$ is empty, because then $B=A$ and $E=0$. Suppose $Z$ is nonempty. The gap conditions imply $t\le h$ for every $t\in T,h\in H$: insert any element of $Z$ between them. Permuting within $T$ and $H$, and using the symmetry of the elementary symmetric sums, write the ordered original observations as

$$
A=(x,x+u,x+u+v),\qquad x,u,v\ge0.
$$

As $H$ is nonempty, $|T|$ is $0$, $1$, or $2$. The admissible closed insertion interval is correspondingly

$$
I_0=[0,x],\qquad I_1=[x,x+u],\qquad I_2=[x+u,x+u+v].
\tag{2}
$$

Ties cause no difficulty; an interval may collapse to a point.

For fixed $A$ and fixed $q=|Z|$, expression (1) is affine in each coordinate of $Z$ separately. Indeed $e_2(B)$ and $e_3(B)$ are separately affine, and they appear linearly in (1). If a separately affine function is nonnegative at every vertex of a box $[\alpha,\beta]^q$, it is nonnegative throughout the box: for $\alpha<\beta$, interpolate one coordinate at a time using

$$
f(z)=\frac{\beta-z}{\beta-\alpha}f(\alpha)+\frac{z-\alpha}{\beta-\alpha}f(\beta).
$$

Both weights are nonnegative and sum to one. Induction on the number of coordinates proves the assertion. If $\alpha=\beta$, there is only one vertex.

It therefore suffices to consider $r$ copies of the lower endpoint and $s$ copies of the upper endpoint, where $r,s\in\mathbb N$ and $q=r+s$. The polynomial certificates below also allow $q=0$.

### 3. A single cleared polynomial

Write

$$
a=e_1(A),\qquad b=e_2(A),\qquad c=e_3(A),\qquad N=3+r+s.
$$

For endpoint values $\ell,h$, define

$$
\begin{aligned}
t_1&=r\ell+sh,\\
2t_2&=r(r-1)\ell^2+2rs\ell h+s(s-1)h^2,\\
6t_3&=r(r-1)(r-2)\ell^3+3r(r-1)s\ell^2h\\
&\hspace{15mm}+3rs(s-1)\ell h^2+s(s-1)(s-2)h^3.
\end{aligned}
\tag{3}
$$

These are $e_1(Z),e_2(Z),e_3(Z)$, because a selected set of two or three indices can be classified by how many indices carry the lower endpoint. The falling factorial formulas remain valid for $r,s=0,1,2$.

The product identity $\prod_{z\in A\mathbin{++}Z}(1+zt)=\prod_{a\in A}(1+at)\prod_{z\in Z}(1+zt)$ gives

$$
e_2(B)=b+at_1+t_2,\qquad e_3(B)=c+bt_1+at_2+t_3.
\tag{4}
$$

Define

$$
P=2b\,e_3(B)-3(N-2)c\,e_2(B)+\binom N3bc.
\tag{5}
$$

Since $U_2(A)=b/3$, $U_3(A)=c$, and $\binom N3/\binom N2=(N-2)/3$,

$$
P=3\binom N3E(A;Z).
\tag{6}
$$

Here $N\ge3$, so $3\binom N3>0$. We prove $6P\ge0$ by three exact identities. No division by $x,u,v,b,c$ occurs.

### 4. A nonnegative quadratic used twice

For nonnegative $U,V,R,S$, set

$$
\begin{aligned}
Q(U,V;R,S)={}&(R-S)^2U^2+S^2(U-V)^2+4R^2U^2\\
&+(5R^2+4RS+S^2)UV+(2R^2+4RS+S^2)V^2\\
&+R(U^2+UV+4V^2)+S(4U^2+7UV+4V^2).
\end{aligned}
\tag{7}
$$

Every summand is nonnegative. Direct expansion also gives

$$
\begin{aligned}
Q(U,V;R,S)={}&(5R^2-2RS+R+2S^2+4S)U^2\\
&+(5R^2+4RS+R-S^2+7S)UV\\
&+2(R+S)(R+S+2)V^2.
\end{aligned}
\tag{8}
$$

The mixed coefficient in (8) can be negative. Formula (7), rather than a claim that all monomial coefficients are positive, is the certificate.

For a natural number $m$, the real quantity $m(m-1)$ is nonnegative: it is zero for $m=0$ and is a product of nonnegative factors for $m\ge1$. This elementary fact is the only discrete-count inequality needed in the certificates.

### 5. Gap zero: insertions in $[0,x]$

Put $\ell=0,h=x$, and define

$$
\begin{aligned}
f&=r(r-1)(r+7),\\
d_4&=5f+15r^2s+6rs(s-1)+3rs,\\
d_{32}&=12f+36r^2s+27rs^2+27rs+5s^3+6s^2+s,\\
d_{302}&=f+3r^2s+3rs^2+3rs+s^3+3s^2+2s,\\
g&=f+3r^2s+3rs^2+6rs+s^3+2s^2+s,\\
j&=f+3r^2s+3rs^2+12rs+s^3+6s^2+5s.
\end{aligned}
\tag{9}
$$

All six quantities are nonnegative. Substituting (3) into (4)-(5) and expanding yields

$$
\begin{aligned}
6P={}&3r(r-1)(r+3s+7)x^5+d_4x^4(2u+v)\\
&+d_{32}x^3u(u+v)+2d_{302}x^3v^2\\
&+3gx^2u(u+v)(2u+v)+jx u^2(u+v)^2.
\end{aligned}
\tag{10}
$$

Every term on the right is nonnegative. This proves the empty-low-block case, including $x=0$, in which all admissible inserted entries are zero.

### 6. Gap one: insertions in $[x,x+u]$

Put $\ell=x,h=x+u$, and write $q=r+s$. Define the following polynomials, each of which has nonnegative coefficients:

$$
\begin{aligned}
A_2={}&r^3+r^2s+2r^2+rs+r+s^3+3s^2+2s,\\
B_2={}&3r^3+5r^2s+6r^2+2rs^2+7rs+3r+8s^2+8s,\\
C_2={}&(q+1)(r^2+2rs+r+s^2+3s),\\
D_1={}&r^3+3r^2s+6r^2+3rs+5r+6s^3+18s^2+12s,\\
E_1={}&2r^3+6r^2s+12r^2+3rs^2+9rs+10r+3s^3+30s^2+27s,\\
F_1={}&r^3+3r^2s+6r^2+3rs^2+6rs+5r+s^3+12s^2+11s.
\end{aligned}
\tag{11}
$$

The exact certificate is

$$
\begin{aligned}
6P={}&x^3(q+1)Q(u,v;r,s)\\
&+x^2u(6A_2u^2+3B_2uv+3C_2v^2)\\
&+xu^2(D_1u^2+E_1uv+F_1v^2)\\
&+2s(s+1)u^3\bigl((s+2)u^2+(s+5)uv+3v^2\bigr).
\end{aligned}
\tag{12}
$$

Equation (7) proves that its first term is nonnegative; every other term is visibly nonnegative. This establishes the middle gap.

### 7. Gap two: insertions in $[x+u,x+u+v]$

Put $\ell=x+u,h=x+u+v$. Write $q=r+s$ and $w=s(s-1)\ge0$, and define

$$
\begin{aligned}
X={}&r^3+r^2s+4r^2+7rs^2+8rs+3r+w(7s+13)+12s,\\
Y={}&3w(s+1)+(r+2)s(s+1),\\
J={}&r^3+9r^2s+12r^2+36rs^2+45rs+11r+28s^3+30s^2+2s,\\
W={}&17w(s+1)+(9r+6)s(s+1),\\
K={}&4w(s+1)+(3r+3)s(s+1).
\end{aligned}
\tag{13}
$$

Every quantity in (13) is nonnegative. The third certificate is

$$
\begin{aligned}
6P={}&x^3(q+1)Q(v,u;s,r)\\
&+x^2\bigl(6q(q+1)(q+2)u^3\\
&\qquad+6(q+1)(3rs+4r+3s^2+2s)u^2v+3Xuv^2+3Yv^3\bigr)\\
&+x\bigl(6q(q+1)(q+2)u^4\\
&\qquad+3(q+1)(r^2+8rs+9r+7s^2+7s)u^3v\\
&\qquad+Ju^2v^2+Wuv^3+4w(s+1)v^4\bigr)\\
&+2q(q+1)(q+2)u^5+2q(q+1)(r+4s+5)u^4v\\
&+6q(s+1)(r+2s+1)u^3v^2+2Ku^2v^3+2w(s+1)uv^4.
\end{aligned}
\tag{14}
$$

Again all displayed summands are nonnegative. This proves the highest gap.

Together, (10), (12), and (14), the endpoint interpolation of Section 2, and the positive factor in (6) prove the theorem. No strict inequality between observations, positivity of the original product, or bound on the number of inserted observations was used.



# Appendix B. Preserved arbitrary-length ratio-separated theorem

The following complementary earlier result permits arbitrary original length. Its same-side condition remains part of the theorem. References [1] and [2] again mean [VW24] and [Quad26].

### S1. Statement and boundary cases

Use the indexed elementary symmetric means $U_j(C)=e_j(C)/\binom{|C|}{j}$. Let $A$ be a list of $n\ge3$ nonnegative real numbers, let $Z$ be any finite nonnegative real list, and set $B=A\mathbin{++}Z$. Write

$$
\mu=U_1(A),\quad v=U_2(A),\quad w=U_3(A),\quad
F=2vU_3(B)-3wU_2(B)+vw.
$$

**Theorem S.** If $v=0$, then $F=0$. If $v>0$, put $\rho=w/v$. Then $F\ge0$ under either of the following conditions: every element of $Z$ lies in $[0,\rho]$, or every element of $Z$ lies in $[\rho,\infty)$. The same side must contain the entire list. No original-gap condition is required.

The empty list is allowed, and gives $F=0$. When $v=0$, each pairwise product of distinct original entries is zero, so $w=0$ and the assertion is immediate. When $w=0< v$, the threshold is zero; the high-side condition includes every nonnegative inserted list, and directly $F=2vU_3(B)\ge0$. Thus neither strict positivity of all entries nor division by $w$ is needed.

### S2. Newton remainders and the exact subset decomposition

For the rest of the proof assume $v>0$. The ordinary finite-list Newton inequalities, with binomial normalization, give

$$
E_0=\mu^2-v\ge0,\qquad \Delta=v^2-\mu w\ge0.
\tag{S1}
$$

These are classical inequalities, not new claims of this work. The first also follows directly from

$$
\mu^2-v=\frac{\sum_{i< j}(A_i-A_j)^2}{n^2(n-1)}.
$$

We have $\mu>0$. Since $\mu w\le v^2\le\mu^2v$, it follows that $\rho\le\mu$ and $2\mu v-w\ge0$. Another useful remainder is

$$
v(v^3-w^2)=\Delta(v^2+\mu w)+w^2E_0\ge0.
\tag{S2}
$$

Consequently $v^3\ge w^2$ and $v\ge\rho^2$.

Let $q=|Z|$ and $N=n+q$. For nonnegative $a,b,c$, define

$$
\begin{aligned}
K_2(a,b)&=vw-\mu w(a+b)+(2\mu v-w)ab,\\
K_3(a,b,c)&=vw-w(ab+ac+bc)+2vabc.
\end{aligned}
$$

Expanding $e_2(A\mathbin{++}Z)$ and $e_3(A\mathbin{++}Z)$, and collecting inserted subsets by cardinality, gives the exact identity

$$
\begin{aligned}
N(N-1)(N-2)F={}&6n(n-1)\Delta\sum_i z_i\\
&+6n\sum_{i< j}K_2(z_i,z_j)
 +6\sum_{i< j< k}K_3(z_i,z_j,z_k).
\end{aligned}
\tag{S3}
$$

To check every coefficient without implicit counting, put $x=e_1(Z)$, $y=e_2(Z)$, $z=e_3(Z)$. The right side of (S3) expands to

$$
\begin{aligned}
&q(q-1)(3n+q-2)vw\\
&\quad+6n\bigl[(n-1)v^2-(n+q-2)\mu w\bigr]x\\
&\quad+6\bigl[2n\mu v-(n+q-2)w\bigr]y+12vz.
\end{aligned}
\tag{S4}
$$

Here a given entry occurs in $q-1$ pairs and a given pair occurs in $q-2$ triples; for $q<2$ or $q<3$, the corresponding subset sums vanish. Substitution of the concatenation formulas and $U_2(B)=2e_2(B)/(N(N-1))$, $U_3(B)=6e_3(B)/(N(N-1)(N-2))$ yields precisely (S4).

### S3. Nonnegative certificates on each side

The pair and triple kernels satisfy

$$
vK_2(a,b)=w(\mu a-v)(\mu b-v)+(2\mu\Delta+wE_0)ab,
\tag{S5}
$$

$$
\begin{aligned}
3v^2K_3(a,b,c)={}&(va-w)(vb-w)(2vc+w)\\
&+(va-w)(vc-w)(2vb+w)\\
&+(vb-w)(vc-w)(2va+w)+3w(v^3-w^2).
\end{aligned}
\tag{S6}
$$

For the low side, $0\le a,b\le\rho$ implies $\mu a,\mu b\le\mu w/v\le v$. The two factors in the first term of (S5) are therefore both nonpositive, and all other factors are nonnegative. Hence $K_2(a,b)\ge0$.

For the high side, write $a=\rho+s$, $b=\rho+t$, with $s,t\ge0$. The following second pair certificate avoids any additional threshold:

$$
K_2(\rho+s,\rho+t)=w(v-\rho^2)
 +w(\mu-\rho)(s+t)+(2\mu v-w)st\ge0.
\tag{S7}
$$

The identity uses $v\rho=w$; its nonnegativity follows from Section S2.

For a triple entirely on either side of $\rho$, the three quantities $va-w$, $vb-w$, and $vc-w$ have the same weak sign. Their pairwise products are nonnegative. Every remaining factor and the remainder in (S6) are nonnegative, so $K_3(a,b,c)\ge0$.

Each term in (S3) is now nonnegative. Since $N\ge3$, the factor $N(N-1)(N-2)$ is positive, proving Theorem S.

### S4. Consequences and the precise remaining obstruction

A constant inserted list lies on one side of $\rho$, so any number of repetitions of one nonnegative value is allowed, for every $n\ge3$. The known one-insertion theorem in the predecessor [2] is also recovered. The proof does not silently obtain this extension by adding successive one-step inequalities: those inequalities use changing reference means and ratios.

For the original gap problem, let $\alpha=\max T$ when $T$ is nonempty and $\alpha=0$ otherwise, and let $\beta=\min H$. Theorem S settles every gap wholly on one side of $\rho$. Together with the predecessor's multiaffine endpoint reduction, it leaves only a critical gap with $\alpha<\rho<\beta$ and positive multiplicities of both endpoints. The three-observation theorem settles this remaining possibility when $|A|=3$. A proof for arbitrary $|A|$ has not been obtained.

The one-side condition cannot be removed without adding another restriction. For $A=(1,1,1)$ and $Z=(0,2)$, exact evaluation gives $F=-3/10$; this inserted list crosses $\rho=1$ and is not a valid gap insertion.

Nor can mixed gap insertions simply be bounded below by constant insertions at their mean. For $A=(1,1,1)$, the valid gap insertion $Z=(0,1)$ has $F=0$, while $Z_0=(1/2,1/2)$ has $F=3/40$. This counterexample concerns the proposed comparison method, not the original gap conjecture.




# References

[AoS21] Vladimir Vovk and Ruodu Wang. *E-values: Calibration, combination and applications*. The Annals of Statistics 49(3), 1736–1754, 2021. [DOI:10.1214/20-AOS2020](https://doi.org/10.1214/20-AOS2020). Technical comparison uses the [author manuscript](https://sas.uwaterloo.ca/~wang/papers/2020Vovk-Wang-AOS.pdf); publication identity was verified separately.

[VW24] Vladimir Vovk and Ruodu Wang. *True and false discoveries with independent and sequential e-values*. Canadian Journal of Statistics 52(4), e11833, 2024. [DOI:10.1002/cjs.11833](https://doi.org/10.1002/cjs.11833). Final publisher text, especially Sections 4.2, 7, 7.1 and 9, and the [author manuscript](https://alrw.net/e/04.pdf).

[Quad26] Anonymous. *Linear-time rows for quadratic e-value discovery matrices*. Version 0.1.0-candidate, 15 November 2026. [DOI:10.5281/zenodo.24264048](https://doi.org/10.5281/zenodo.24264048). Unrefereed candidate; full [author source repository](https://github.com/ipitchford/linear-time-discovery-matrices), manuscript blob `7d452f145bbbea1e5424a72bd7cd184844fe288b`.

[VFG23] Anna Vesely, Livio Finos and Jelle J. Goeman. *Permutation-based true discovery guarantee by sum tests*. Journal of the Royal Statistical Society Series B: Statistical Methodology 85(3), 664–683, 2023. [DOI:10.1093/jrsssb/qkad019](https://doi.org/10.1093/jrsssb/qkad019). Technical comparison uses the [author manuscript, version 5](https://arxiv.org/pdf/2102.11759); the final publication identity is independently verified. The dependence model and output differ from the present matrix.

[MRSWW26] Jiahao Ming, Aaditya Ramdas, Yi Shen, Ruodu Wang and Ian Waudby-Smith. *Combining e-values using demi-supermartingales*. [arXiv:2603.10329v4](https://arxiv.org/abs/2603.10329), 20 October 2026. Section 6 concerns fast ESP evaluation on one vector; this is a preprint.

[ZD26] Yifan Zhu and John C. Duchi. *Finite-sample nonparametric mean tests: Leave-one-out duality and asymptotic optimality*. [arXiv:2609.05360v1](https://arxiv.org/abs/2609.05360), 4 September 2026. The inspected computational results are in Appendices A.2.2 and C.3; this is a preprint.

[XAG21] Yibo Xu, Warren Adams and Akshay Gupte. *Polyhedral Analysis of Symmetric Multilinear Polynomials over Box Constraints*. Working paper, 29 April 2021. [Primary full text](https://optimization-online.org/wp-content/uploads/2020/12/8150.pdf). In particular, Propositions 2.1 and 2.4 and Corollary 4.3 establish relevant general box-optimization machinery.

[ABDR26] Jose Acevedo, Grigoriy Blekherman, Sebastian Debus and Cordian Riener. *The Wonderful Geometry of the Vandermonde map*. Foundations of Computational Mathematics 26, 2005–2051, 2026; first published online 2025. [DOI:10.1007/s10208-025-09718-6](https://doi.org/10.1007/s10208-025-09718-6). Section 5 treats elementary-symmetric images on a simplex, a different domain from the interval boxes here.

[ML57] Marvin Marcus and L. Guillermo Lopes. *Inequalities for Symmetric Functions and Hermitian Matrices*. Canadian Journal of Mathematics 9, 305–312, 1957. [DOI:10.4153/CJM-1957-037-9](https://doi.org/10.4153/CJM-1957-037-9). Classical adjacent-symmetric-ratio background.

[Sra20] Suvrit Sra. *New concavity and convexity results for symmetric polynomials and their ratios*. Linear and Multilinear Algebra 68(5), 2020. [DOI:10.1080/03081087.2018.1527891](https://doi.org/10.1080/03081087.2018.1527891). [Author manuscript](https://arxiv.org/pdf/1803.10141), especially Section 2 and its classical antecedents.


[STS23] Vladimir Vovk and Ruodu Wang. *Confidence and discoveries with e-values*. Statistical Science 38(2), 329–354, 2023. [DOI:10.1214/22-STS874](https://doi.org/10.1214/22-STS874). The [author manuscript](https://sas.uwaterloo.ca/~wang/papers/2022Vovk-Wang-STS.pdf), Section 9 and Appendix B Remark B.1, was inspected for arithmetic-mean algorithms and propagation of relative bounds.

[EJS24] Vladimir Vovk and Ruodu Wang. *Merging sequential e-values via martingales*. Electronic Journal of Statistics 18(1), 1185–1205, 2024. [DOI:10.1214/24-EJS2228](https://doi.org/10.1214/24-EJS2228). The [author manuscript](https://www.math.uwaterloo.ca/~wang/papers/2024Vovk-Wang-EJS.pdf), especially Example 2, supplies the known nonlinear kernel's generalized-martingale representation and its non-sequential boundary.

[HKLOS14] Nir Halman, Diego Klabjan, Chung-Lun Li, James B. Orlin and David Simchi-Levi. *Fully Polynomial Time Approximation Schemes for Stochastic Dynamic Programs*. SIAM Journal on Discrete Mathematics 28(4), 1725–1796, 2014. [DOI:10.1137/130925153](https://doi.org/10.1137/130925153). Inspected [full text](https://pluto.huji.ac.il/~halman/Papers/FPTASSIDMA.pdf), Definition 4.2, Propositions 4.5–4.7 and Sections 5–6. Multiplicative approximation functions and sets are established background.

[CCB16] Stephan Clémençon, Igor Colin and Aurélien Bellet. *Scaling-up Empirical Risk Minimization: Optimization of Incomplete U-statistics*. Journal of Machine Learning Research 17(76), 1–36, 2016. [Primary publication](https://www.jmlr.org/papers/v17/15-012.html). The comparison here uses only the inspected journal abstract: Monte Carlo incomplete U-statistics with empirical-risk learning-rate guarantees, not deterministic relative discovery-matrix certificates.
