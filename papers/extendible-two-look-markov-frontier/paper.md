# Transfer of monotone iid inequalities to finite exchangeability

## Abstract

An inequality valid for independent identically distributed observations need not remain valid when only a finite exchangeable extension is available. We study coordinatewise increasing tests and, more generally, nonnegative increasing functions whose iid expectation is bounded by the common first moment for every input distribution. For an observed prefix of length \(m\) from an exchangeable vector of length \(n\), we prove an alphabet-free multiplicative bound \(n/(n-m+1)\). A second argument gives the dimension-free bound \(C=2/(1-q)<8/3\), where \(q\) is the smallest root of \(q=e^{2(q-1)}\), so the smaller of the two bounds applies at every sampling fraction. For the whole class of increasing iid mean-valid rejection regions, the worst relative risk tends to one if and only if \(m/n\to0\). In the growing sparse regime its excess is of order \(m/n\); an explicit two-high-observation rule gives a positive first-order lower constant and a computable positive-fraction lower envelope. The counterexamples persist at arbitrarily small mean budgets. We also solve exactly the loss from checking only populations with identical subthreshold values when low values remain observable: in dimension \(n\), the sharp factor is \(\Gamma_n=n/(n-\max_j j(H_{n-1}-H_j))\), increasing to \(e/(e-1)\). The paper retains the exact two-observation frontier and high-partner reduction on which these questions were based. The full-class optimal constants, a complete admissibility classification, and optimal merging under full p-value marginal constraints are not determined.

### A guide to the result

Suppose a fixed increasing test has been calibrated for independent observations, but the observations actually come from a finite exchangeable population. Exchangeability means that permuting the coordinates does not change their joint law; it does not imply independence. The question is how much the original probability bound can deteriorate when only a prefix of the population is observed. The answer is uniform over every test and every input law in the stated class. It approaches no loss exactly when the observed fraction approaches zero. Even when the whole population is observed, a universal finite multiplier suffices.

For example, observing 20 coordinates of an exchangeable 1000-coordinate extension gives the bound \(1000/981\), about 1.01937. This bounds relative inflation of the mean-budget guarantee; it does not estimate an error rate from the data. The lower-bound construction shows that a loss of order the sampling fraction cannot be removed uniformly. A separate sharp result quantifies why checking only populations with identical low values can miss a violation when those values are allowed to differ.

| Symbol | Meaning |
|---|---|
| \(n\), \(m\), \(d=m-1\) | Extension length, observed length, number of partners |
| \(K_{n,m}\) | Largest relative mean-budget risk over all increasing iid-valid regions and n-extendible inputs |
| \(U_{n,m}\) | The explicit upper bound in (I.1); not asserted to be optimal |
| \(B_n(d,k)\), \(B_\infty(d,k)\) | Exact finite and iid high thresholds for the specified count rule |
| \(L(\rho)\) | A lower envelope for the full-class risk at positive sampling fraction \(\rho\) |
| \(\Gamma_n\) | The exact loss from the restricted homogeneous-low certificate in Part III |

Parts I and II establish the general transfer and its necessary sampling scale. Part III studies the different question of validity certificates based on a restricted family of populations. Parts IV and V supply the exact smaller-model results and proofs retained by the enlarged theory. Within each part, local theorem and equation labels are explicit.

## 0. Model, interpretation, and relation to previous work

All observations lie in \([0,\infty)\). An observed \(m\)-tuple is **n-extendible exchangeable** if it is the first \(m\) coordinates of an exchangeable \(n\)-tuple, with \(m\le n\). The extension length is a supplied model assumption. It is not inferred from the observed prefix, and it is not a post-hoc choice of sample size.

An increasing Borel region \(R\subseteq[0,\infty)^m\) is **iid mean-valid** when

\[
P^{\otimes m}(R)\le \int x\,dP(x)
\quad\text{for every nonnegative finite-mean probability law }P.
\tag{0.1}
\]

For an indicator, only means below one are nontrivial, but all such means and all distributions are included. This is not the statement that an arbitrary independent-input e-merger has expectation at most one under a single normalized moment constraint. A general nonnegative function in place of the indicator must satisfy the displayed linear bound at every mean, including means above one. The coordinates under the iid hypothesis have one common distribution; the target exchangeable class includes mixtures and sampling without replacement.

Let \(K_{n,m}\) be the supremum of \(\Pr(R)/\mathbb E X_1\) over such regions and n-extendible exchangeable laws of positive finite mean. The results below also hold, with the same upper bounds and sharp-order lower bounds, for the subclass retaining the first-observation rejection strip \(\{x_1\ge1\}\). In particular the critical-scale theorem is unchanged for the anchored subclass. We use \(d=m-1\) for the number of partners.

### Main results and their different meanings

| Result | Exact scope | Conclusion |
|---|---|---|
| Universal finite-extension transfer, G1 | Every coordinatewise increasing iid mean-valid test; no low-value erasure or partner symmetry | \(K_{n,m}\le n/(n-m+1)\) |
| Universal full-sample bound, U | Nonnegative increasing functions with an all-distribution linear iid bound | The exchangeable multiplier is at most \(C=2/(1-q)\approx2.51000195\), uniformly in all dimensions |
| Critical sampling fraction, S5 | The entire region class, or its anchored subclass | \(K_{n,m}\to1\) exactly when \(m/n\to0\); the sparse excess has order \(m/n\) |
| Exact count tests, S1–S4 | At least k partners exceed one common high threshold | Exact finite/iid thresholds; a positive-fraction integer phase diagram; a two-parameter first-order expansion |
| Heterogeneous-low certificate loss, G3 | Full observation, partner symmetry and first-observation anchor | Sharp \(\Gamma_n\), with finite-dimensional extremizers and limit \(e/(e-1)\) |
| Retained two-observation theory, Part IV | Two observed coordinates, monotonicity and first-observation anchor | The greatest region and its exact finite/infinite boundary |

The central statistical content is a **relative mean-budget guarantee**, uniform over arbitrary nonnegative alphabets and arbitrarily rare budgets. It is not a total-variation approximation of the joint law. A small additive distributional error need not be small relative to a vanishing null mean. Conversely, the \(m=o(n)\) scale here does not imply that unrestricted joint distributions are close on that scale. Finite-alphabet relative-entropy bounds can already imply additive total-variation errors of order \(m/n\) for fixed alphabet size; we make no claim of being the first occurrence of that scale in finite exchangeability.

The dimension-free theorem preserves a specified increasing, possibly asymmetric rule up to an explicit multiplier. It is not a claim that the resulting symmetric e-value output is uniformly more powerful than an average: its proof gives a pointwise bound on the permutation average. The sharper near-one result when \(m\ll n\), the necessity of its sampling scale, and the sharp loss of a restricted-null certificate are separate conclusions.

### Prior tools and comparisons

Exchangeable Markov bounds and their p-value applications are established [1,2]. Ramdas's 2026 preprint [3] already supplies strict improvements, orbit completion, monotone constructions, admissibility results for specified families, and finite-grid optimization in more general models. We do not claim a new orbit representation, the first monotone improvement, or a solution of that preprint's general efficient-admissibility problems. Vovk and Wang [11, Sections 3–4] establish arithmetic-mean complete-class results under arbitrary dependence and describe independent-input merging under a different, normalized constraint. The arithmetic-mean result is a necessary comparison: our permutation-averaged output divided by C is itself bounded by the arithmetic mean. Our contribution concerns transfer of a specified rule, the near-one finite-extension regime and its necessary sampling scale, rather than superiority of a symmetric e-merger to that mean. The complete-class results for e-values [4,6] and p-value merging [8] likewise concern different constraints and must not be inferred from the present transfer bounds.

The new issue is the quantitative transfer between two **different model classes** while observing only an m-prefix of an n-extension, together with a sharp measurement of the damage from discarding distinctions between low values. The proofs use standard stochastic ordering, permutation averaging, finite-population combinatorics, the cycle lemma and Poisson approximation. Those ingredients are not claimed as inventions. Their precise quantitative consequences and comparison with the retained smaller models are the subjects of this paper. Source comparison is bounded by the actually available versions listed in the references and accompanying source record; no absolute priority or external peer-review certification is asserted.

## Part I. Universal monotone transfer


## I.1. A transfer theorem for the entire coordinatewise monotone class

Let `m <= n` be positive integers. A Borel function
`phi : [0,infinity)^m -> [0,1]` is called iid mean-valid if

\[
\int \phi\,dF^{\otimes m}\le \int x\,dF(x)
\tag{G1}
\]

for every probability law `F` on the nonnegative reals with finite mean.
No symmetry, continuity, first-observation anchor, or erasure of low values is required
in the following result. The only shape condition is that `phi` is coordinatewise
nondecreasing.

**Theorem G1 (all-monotone finite-extension bound).** If `phi` satisfies (G1), then every
nonnegative integrable exchangeable vector `(X_1,...,X_n)` obeys

\[
E\phi(X_1,\ldots,X_m)
\le \frac{n}{n-m+1} E X_1.
\tag{G2}
\]

In particular, for `m=o(n)` the same multiplicative bound is
`1 + O(m/n)`, uniformly over the entire monotone class and all input laws. Low partner
values can be used arbitrarily. The result applies to randomized rejection
probabilities as well as indicator tests.

**Proof.** Fix an arbitrary deterministic population `z_1,...,z_n >= 0` and set
`k=n-m+1`. Let `Q_z` be the uniform law of the `k` largest population values,
counting multiplicities. If `V` is uniform on any remaining population after at
most `m-1` indices have been removed, then `V` is stochastically dominated by `Q_z`.
Indeed, if `h(t)` original values are strictly larger than `t` and `N >= k` remain,

\[
\Pr(V>t)\le \min\{h(t)/N,1\}
\le \min\{h(t)/k,1\}=Q_z((t,\infty)).
\tag{G3}
\]

Sequential inverse-CDF sampling with independent uniform random variables therefore
couples a uniform ordered sample `(W_1,...,W_m)` without replacement to iid
`(Y_1,...,Y_m)` with common law `Q_z`, so that `W_j <= Y_j` for every `j`, almost
surely. Each conditional law of `W_j` is the uniform law on the remaining indices;
ties do not affect this statement. Monotonicity and (G1) imply

\[
E\phi(W_1,\ldots,W_m)
\le E\phi(Y_1,\ldots,Y_m)
\le \int x\,dQ_z(x)
\le \frac{1}{k}\sum_{i=1}^n z_i.
\tag{G4}
\]

Average (G4) over the original exchangeable vector. More explicitly, exchangeability
identifies `E phi(X_1,...,X_m)` with the expectation of the average over all ordered
distinct `m`-tuples of indices. Applying the deterministic bound pointwise yields
(G2). This argument needs no infinite de Finetti representation. QED.

### Exact scope of the transfer

1. Validity in (G1) is a bound for **every input mean**, not just iid validity at
   one fixed null mean. A fixed-mean iid null need not be closed under the mixtures
   used to derive (G1) in some anchored infinitely exchangeable models.
2. The constant `n/(n-m+1)` is an upper bound for the statistical calibration
   problem, not a claimed sharp answer. It is sharp for this particular proof's
   requirement of one iid envelope dominating every conditional remaining law:
   after removal of the `m-1` smallest entries, `Q_z` itself is the remaining law,
   so any common stochastic envelope must dominate `Q_z`. The ratio of its mean
   to the original mean can equal `n/(n-m+1)`.
3. Dividing an iid-valid tail statistic by the displayed factor gives the finite
   tail bound, but need not preserve the exact first-observation rejection event.
   That stronger operational requirement is not asserted here.
4. This is not a theorem for arbitrary p-mergers whose only hypothesis is iid
   superuniform marginal validity. It transfers mean-valid score tests; any
   p-value application must explicitly supply such a score/calibrator bridge.

**Corollary G2 (tail statistics).** Let `T` be coordinatewise nondecreasing and
suppose `Pr_F(T >= t) <= E_F X/t` for every iid law `F` with finite nonnegative
mean and every `t>0`. Then

\[
\Pr\!\left(\frac{n-m+1}{n}T(X_1,\ldots,X_m)\ge t\right)
\le \frac{E X_1}{t}
\tag{G5}
\]

for every `n`-extendible exchangeable law. Apply Theorem G1 to the indicator of
the threshold event and its required threshold. QED.


## I.2. Theorem U: a bound independent of sample size

Let \(m\ge1\), and let \(f:[0,\infty)^m\to[0,\infty]\) be Borel and coordinatewise nondecreasing. Assume

\[
\mathbb E_{Q^{\otimes m}}f\le\mathbb E_Q X
\quad\text{for every probability law }Q\text{ with finite mean}.
\tag{U1}
\]

Let \(q\) be the smallest solution in \([0,1]\) of \(q=\exp(2(q-1))\). Then every nonnegative integrable exchangeable \(m\)-tuple satisfies

\[
\mathbb E f(X_1,\ldots,X_m)\le C\mathbb E X_1,
\qquad C=\frac{2}{1-q}<\frac83.
\tag{U2}
\]

Numerically, \(C\approx2.51000195\). This is an explicit upper bound; its optimality is not claimed. No symmetry of \(f\), first-coordinate anchor, erasure of low values, independence of the input, or bounded support is required. Assumption (U1) is the linear bound at every common mean. A guarantee of expectation at most one only for laws of mean at most one is a different assumption.

**Proof.** The argument constructs an iid law that dominates a fixed population on an event whose probability stays away from zero. Its expected cost is at most twice the population mean. The five steps below make both comparisons precise.

### Step 1. Permutation averaging

Set

\[
g(x)=\frac1{m!}\sum_{\pi\in S_m}f(x_{\pi(1)},\ldots,x_{\pi(m)}).
\tag{U3}
\]

The function \(g\) is symmetric, increasing, Borel and nonnegative. Its expectation agrees with that of \(f\) under both iid inputs and exchangeable inputs. It therefore suffices to prove the pointwise inequality

\[
g(x)\le\frac C m\sum_{i=1}^m x_i.
\tag{U4}
\]

### Step 2. A distribution supported on the upper half of the population

Fix \(x\) and arrange its coordinates in decreasing order,
\(x_{[1]}\ge\cdots\ge x_{[m]}\), with repeated coordinates retained. For a uniform \(U\) on \((0,1)\), define \(J=\lceil mU/2\rceil\) and \(Y=x_{[J]}\). The law \(Q_x\) assigns index \(j\) the weight

\[
w_j=\min(2j/m,1)-\min(2(j-1)/m,1)\le2/m.
\tag{U5}
\]

Consequently \(\mathbb E Y\le 2m^{-1}\sum_i x_i\). For independent uniforms \(U_1,\ldots,U_m\), let \(Y_i=x_{[\lceil mU_i/2\rceil]}\). On the event

\[
B_m=\{U_{(k)}\le 2k/m\text{ for every }1\le k\le m\},
\tag{U6}
\]

the decreasing rearrangement of \(Y\) dominates that of \(x\) coordinatewise. Symmetry and monotonicity give \(g(Y)\ge g(x)\) on this event. Nonnegativity then implies

\[
\mathbb E_{Q_x^{\otimes m}}g\ge\Pr(B_m)g(x).
\tag{U7}
\]

We next show \(\Pr(B_m)\ge1-q\), uniformly in \(m\).

### Step 3. Exact first-failure probabilities

Only indices satisfying \(2k< m\) can violate (U6). Put
\(N_k=\#\{i:U_i\le2k/m\}\). At the first failure at \(k\), one has \(N_j\ge j\) for all \(j< k\) and \(N_k=k-1\). Conditional on \(N_k=k-1\), the counts in the first \(k\) intervals of length \(2/m\) are multinomial with \(k-1\) balls and equal bin probabilities.

For every count vector \((c_1,\ldots,c_k)\) with total \(k-1\), exactly one of the \(k\) cyclic shifts, counted by starting position, satisfies

\[
\sum_{i=1}^j c_i\ge j\quad(1\le j< k).
\tag{U8}
\]

This is the cycle lemma for integer increments \(c_i-1\ge-1\) of total \(-1\); a proof appears below. The conditional multinomial law is invariant under cyclic shifts. Thus

\[
\Pr(B_m^c)=\sum_{1\le k< m/2}\frac1k
 \Pr\{\operatorname{Bin}(m,2k/m)=k-1\}.
\tag{U9}
\]

For even \(m\), the term at \(k=m/2\) is zero and may be included.

### Step 4. A Poisson comparison

For an integer \(r\) satisfying \(0\le r\le t/2\), where \(0< t< m\),

\[
\Pr\{\operatorname{Bin}(m,t/m)=r\}
\le\Pr\{\operatorname{Pois}(t)=r\}.
\tag{U10}
\]

Indeed, the ratio of the two masses is

\[
\frac{(m)_r}{m^r}(1-t/m)^{m-r}e^t,
\tag{U11}
\]

where \((m)_r=m(m-1)\cdots(m-r+1)\). The first factor is at most one. For \(u=t/m\), the elementary inequality

\[
-\log(1-u)\ge\frac{2u}{2-u}\quad(0\le u<1)
\tag{U12}
\]

follows by differentiating the difference. Since \(m-r\ge m(1-u/2)\), (U12) bounds the logarithm of the remaining factors by zero. Substituting \(t=2k\) and \(r=k-1\) into (U9) gives

\[
\Pr(B_m^c)\le\sum_{k\ge1}\frac{e^{-2k}(2k)^{k-1}}{k!}=q.
\tag{U13}
\]

To justify the final identity without an additional asymptotic theorem, consider a Galton–Watson process with one initial individual and independent Poisson(2) offspring. Its total population is exactly \(k\) when the first \(k\) offspring counts sum to \(k-1\) and the exploration queue stays positive before time \(k\). The cycle lemma gives probability \(k^{-1}\Pr\{\operatorname{Pois}(2k)=k-1\}\). Summing over finite total populations yields the extinction probability. This probability is also the increasing limit of

\[
q_0=0,\qquad q_{j+1}=\exp(2(q_j-1)),
\tag{U14}
\]

and hence the smallest fixed point. The inequality \(e^{-3/2}<1/4\) follows because the terms of degrees zero through three in the expansion of \(e^{3/2}\) already sum to more than four. Induction in (U14) gives \(q\le1/4\), and the fixed-point equation makes this strict. Therefore \(C<8/3\).

### Step 5. Integrating the pointwise bound

The iid assumption, (U5), (U7), and (U13) give

\[
(1-q)g(x)\le\mathbb E_{Q_x^{\otimes m}}g
\le\mathbb E_{Q_x}Y\le\frac2m\sum_i x_i.
\tag{U15}
\]

Integrate this inequality under the exchangeable input law. Permutation averaging preserves expectation, proving (U2). Zero means and repeated values are included. Each fixed finite population defines a finite-mean auxiliary law; (U1) excludes an infinite output on any event of positive auxiliary probability. The inequalities are therefore valid also for nonnegative extended-valued \(f\). ∎

### The elementary cycle lemma

Let \(a_1,\ldots,a_k\) be integers at least \(-1\) whose sum is \(-1\). Write \(s_0=0\) and \(s_j=\sum_{i=1}^j a_i\). Let \(r\) be the first index in \(\{0,\ldots,k-1\}\) attaining the minimum of \(s_0,\ldots,s_{k-1}\), and start the cyclic sequence immediately after \(r\).

Before wrapping, every proper partial sum ending before \(k\) is \(s_{r+j}-s_r\ge0\). If \(r>0\), first minimality implies \(s_r\le-1\), so the partial sum ending at \(k\) is \(-1-s_r\ge0\). After wrapping, a proper partial sum equals \(-1-s_r+s_i\) with \(i< r\), which is nonnegative because integer first minimality gives \(s_i\ge s_r+1\). The full sum remains \(-1\).

Conversely, a starting point with all proper partial sums nonnegative must have partial-sum level no larger than every later \(s_j\) and strictly smaller than every earlier \(s_i\). It is therefore the first minimum. This proves uniqueness of the good starting position, including \(k=1\).


### I.3. Combined bound and general nonnegative cost

Combining Theorems G1 and U gives

\[
1\le K_{n,m}\le U_{n,m}:=
\min\left\{\frac{n}{n-m+1},\frac{2}{1-q}\right\}.
\tag{I.1}
\]

The lower bound one follows from the retained first-coordinate region and a constant population equal to one. Neither term on the right is asserted to be the optimal multiplier. The dimension-free bound prevents the deletion-coupling bound from diverging at \(m=n\).

The two proofs have a slightly more general consequence. Let \(c:[0,\infty)\to[0,\infty)\) be finite-valued Borel, and suppose a nonnegative increasing Borel function \(f\) obeys

\[
\mathbb E_{P^{\otimes m}}f\le\mathbb E_P c(X)
\quad\text{for every law with }\mathbb E_P c(X)<\infty.
\tag{I.2}
\]

Then every n-extendible exchangeable input of finite expected cost obeys

\[
\mathbb E f(X_1,\ldots,X_m)\le U_{n,m}\,\mathbb E c(X_1).
\tag{I.3}
\]

No monotonicity of c is needed. To check this directly, the top \(n-m+1\) empirical law in G1 assigns each retained index weight \(1/(n-m+1)\), so its expected cost is at most the total empirical cost divided by \(n-m+1\). The upper-half law in U assigns each index weight at most \(2/m\), so its expected cost is at most twice the empirical average cost. All stochastic-order arguments apply to f, and all budget comparisons use only c's nonnegativity. The original boundedness restriction \(\phi\le1\) in G1 was not used in its proof; nonnegative extended-valued f is allowed. Finite-support auxiliary laws have finite cost by the stated hypothesis. Integrating gives (I.3).

### I.4. Calibration and rare null budgets

For a region satisfying (0.1), applying it to the rescaled input \(X/U_{n,m}\) gives a level-\(\alpha\) test whenever \(\mathbb E X_1\le\alpha\) and n-extendibility holds:

\[
\Pr\{X/U_{n,m}\in R\}\le\alpha.
\tag{I.4}
\]

For an increasing statistic T with the all-iid tail guarantee
\(\Pr(T\ge t)\le\mu/t\) at every t>0, one may instead report T divided by \(U_{n,m}\). These operations preserve increasingness but need not retain the original first-look rejection strip. No stronger operational property is implicit.

The lower bounds in Part II cannot be explained away as large-significance-level effects. Suppose a finite population witness for an anchored region has mean \(\mu_*>0\) and rejection probability \(p_*\). Validity at the iid point mass at zero forces \(0\notin R\). For any \(0<\alpha\le\mu_*\), mix its uniformly permuted law with the all-zero n-vector, assigning the witness weight \(\alpha/\mu_*\). This is still an n-exchangeable law, has mean exactly \(\alpha\), and rejects with probability

\[
\alpha\,p_*/\mu_*.
\tag{I.5}
\]

Thus each fixed risk ratio in Part II is realized at every sufficiently small positive null budget. This mixture is used only in the target finite-exchangeable model; the iid validity of the original region has already been proved for every iid distribution. We do not assume that the iid model itself is closed under arbitrary mixing of vector laws.

## Part II. Exact threshold tests and the critical sampling fraction


## II.1. Definitions and exact threshold tests

Write \(d=m-1\), where \(2\le m\le n\). For \(1\le k\le d\) and \(b\ge1\), consider the coordinatewise increasing anchored region
\[
R_{d,k,b}=\{x_1\ge1\}\cup
 \{x_1<1:\#\{2\le j\le d+1:x_j\ge b\}\ge k\}.
\tag{S1}
\]
Equivalently it is the level-one region of the increasing homogeneous statistic
\[
T_{d,k,b}(x)=\max\{x_1,x^{\downarrow}_{k,\mathrm{partners}}/b\}.
\tag{S2}
\]
Here the order statistic is the kth largest of the d partners. All means are finite, and observations are nonnegative.

For \(Q_{d,k}(p)=\Pr\{\operatorname{Bin}(d,p)\ge k\}\), define
\[
B_{\infty}(d,k)=1+\sup_{0< p\le1}\frac{1-p}{p}Q_{d,k}(p).
\tag{S3}
\]
For \(N=n-1\), let \(Q_{N,h,d,k}\) denote the probability of at least k successes in a size-d sample without replacement from N labels with h successes. Define
\[
B_n(d,k)=1+\max_{1\le h\le n-1}\frac{n-h}{h}Q_{n-1,h,d,k}.
\tag{S4}
\]

**Theorem S1 (exact thresholds, all k).** Region (S1) obeys
\(\Pr(R)\le\mathbb E X_1\) for every iid law if and only if
\(b\ge B_{\infty}(d,k)\). The same criterion holds for every infinitely exchangeable law. It obeys that inequality for every n-extendible exchangeable law if and only if \(b\ge B_n(d,k)\).

**Proof.** For an iid law, put \(p=\Pr(X\ge1)\) and \(q=\Pr(X\ge b)\le p\). Its rejection probability is
\(p+(1-p)Q_{d,k}(q)\), whereas its mean is at least \(p+q(b-1)\). Since
\((1-p)Q_{d,k}(q)\le(1-q)Q_{d,k}(q)\), (S3) proves sufficiency, including q=0. Necessity uses the iid two-point law with values 0 and b and high probability q. Integrating an iid inequality against a directing law proves the infinite-exchangeable assertion; the necessity already holds in the iid subclass.

For a deterministic n-population, let H be its number of entries at least one and h its number at least b. Given any first entry below one, the remaining population contains precisely h entries at least b. Thus rejection probability is
\[H/n+(n-H)Q_{n-1,h,d,k}/n.\]
The population mean is at least \(H/n+h(b-1)/n\). Since H is at least h, (S4) is sufficient. It is necessary on the uniform permutation of h copies of b and n-h zeros. Average the deterministic-population inequality over arbitrary exchangeable extensions. This also handles repeated values. ∎

The theorem gives scalar, exact hypergeometric/binomial optimizations; it does not identify the optimal rule among all increasing regions. It will provide sharp-order lower bounds for that much larger class.

For complete observation, d=n-1 and the conditional count is deterministic. Consequently,
\[
B_n(n-1,k)=n/k.
\tag{S5}
\]
For k=1, both thresholds equal d+1 when n=m, and (S3) is the supremum at p tending to zero. For \(2\le k\le d\), the maximizer in (S3) is unique. Indeed, the derivative of \((1-p)Q(p)/p\) has the sign of
\[F(p)=p(1-p)Q'(p)-Q(p),\]
and
\[F'(p)=Q'(p)\{(k-1)-(d+1)p\}.\]
Near zero F is positive, and F(1)=-1. Thus F first increases and then strictly decreases to a unique zero. This is an exact one-dimensional specification, not a numerical optimality claim.

## II.2. The two-high test and its iid constant

From here let k=2 and d tend to infinity. Write
\[
q(\lambda)=1-e^{-\lambda}(1+\lambda),\qquad
A=\max_{\lambda>0}\frac{q(\lambda)}\lambda.
\tag{S6}
\]
There is a unique positive maximizer \(\lambda_*>1\), characterized by
\[
e^{\lambda_*}=1+\lambda_*+\lambda_*^2,
\qquad A=\lambda_*e^{-\lambda_*}.
\tag{S7}
\]
The root at zero of the displayed equation is not the maximizer. To verify uniqueness, the derivative of q(λ)/λ has the sign of
\(\lambda^2e^{-\lambda}-q(\lambda)\); the derivative of this numerator is \(\lambda e^{-\lambda}(1-\lambda)\). It is positive near zero, first increases, then decreases to -1.

**Lemma S2.**
\[
B_{\infty}(d,2)/d\longrightarrow A,
\qquad d p_d\longrightarrow\lambda_*,
\tag{S8}
\]
where p_d is the unique maximizer in (S3).

**Proof.** Put λ=dp. On every compact subinterval of (0,∞), the objective divided by d converges uniformly to q(λ)/λ, by the explicit binomial zero/one probabilities. No maximizer escapes such compact intervals: \(Q_{d,2}(p)\le\binom d2p^2\) bounds the scaled objective by λ/2 near zero, and \(Q\le1\) bounds it by 1/λ for large λ. A fixed positive λ supplies a strictly positive reference value. Uniqueness of the limiting maximizer proves (S8). ∎

Numerical values, given only for orientation, are
\[
\lambda_*\approx1.7932821329006,\quad
A\approx0.29842560752566.
\]
All proofs below use (S6)–(S7), not these approximations.

## II.3. Nonvanishing sampling fractions: an exact lower-bound phase diagram

For \(0<\rho\le1\), put
\[
a_h(\rho)=\frac{\Pr\{\operatorname{Bin}(h,\rho)\ge2\}}h,
\quad h\ge1,
\qquad
M(\rho)=\max_{h\ge1}a_h(\rho).
\tag{S9}
\]
The maximum is attained since a_h≤1/h and a_2>0.

**Theorem S3 (positive-fraction limit).** If n tends to infinity and d/n tends to \(\rho\in(0,1]\), then
\[
\frac{B_n(d,2)}n\longrightarrow M(\rho),
\qquad
\frac{B_n(d,2)}{B_{\infty}(d,2)}
\longrightarrow L(\rho):=\frac{M(\rho)}{\rho A}>1.
\tag{S10}
\]

**Proof.** For each fixed h, the indicators that each of h specified labels is included in a uniform d-subset of n-1 labels converge jointly to h independent Bernoulli(ρ) variables. For example, every prescribed r-fold inclusion probability is \((d)_r/(n-1)_r\to\rho^r\), and inclusion–exclusion gives the finite joint law. Therefore the hypergeometric tail in (S4) converges to the binomial tail in (S9). In (S4), the term divided by n is bounded by 1/h, uniformly in n. Truncation at h≤H and then H tending to infinity justifies passing the maximum to obtain the first limit. Lemma S2 supplies the denominator.

For strictness, let \(J\sim\operatorname{Pois}(\lambda_*/\rho)\), and thin its points independently with retention probability ρ. The retained count is \(\operatorname{Pois}(\lambda_*)\), so
\[
\rho A
=\sum_{h\ge1}\frac{h\Pr(J=h)}{\mathbb E J}\,a_h(\rho).
\tag{S11}
\]
These are probability weights. The h=1 weight is strictly positive, a_1=0, and M(ρ)>0; hence the average in (S11) is strictly below M(ρ). The thinning identity follows directly by summing the Poisson probability generating function. This establishes strictness without a numerical search. ∎

The maximum in (S9) has an explicit single-peaked integer structure. Set q=1-ρ and
\[
F_h(\rho)=q^{h-1}\{h^2\rho^2+1+(h-1)\rho\}-1.
\tag{S12}
\]
Then
\[
\operatorname{sign}(a_{h+1}-a_h)=\operatorname{sign}F_h,
\qquad
F_{h+1}-F_h=
\rho^2q^{h-1}(h+1)\{1-(h+1)\rho\}.
\tag{S13}
\]
These formulas follow from
\(Q_{h+1}-Q_h=h\rho^2q^{h-1}\), where Q_h is the binomial upper tail. Since F_1=ρ²>0 and F_h tends to -1, it increases and then decreases through zero exactly once, allowing a single equality. Thus the maximizing h is the first integer with F_h≤0, with a two-integer tie when F_h=0. This is a finite check for each positive ρ. At ρ=1 the same statements hold directly with the usual 0^0=1 endpoint convention.

For example, h=2 is optimal for \(3/4\le\rho\le1\). The indices 2 and 3 tie at ρ=3/4. Index 3 is optimal for
\[
\frac{8-\sqrt{10}}9\le\rho\le\frac34.
\tag{S14}
\]
Other boundaries are the single relevant roots of (S12). At complete sampling,
\[
L(1)=\frac1{2A}\approx1.6754594357557.
\tag{S15}
\]
This is a proven lower bound for the general-rule loss, not its claimed exact optimum.

## II.4. Sparse sampling: the exact first-order loss of the two-high rule

Define
\[
B=\tfrac12e^{-\lambda_*}(\lambda_*-1)>0,
\qquad
c=B/A=\frac{\lambda_*-1}{2\lambda_*}>0.
\tag{S16}
\]
Numerically B≈0.06600626251353 and c≈0.22118163069452.

**Theorem S4 (joint asymptotic, without a birthday-scale restriction).** Whenever
\(d\to\infty\) and \(d/n\to0\),
\[
B_n(d,2)-B_{\infty}(d,2)
\sim B\frac{d^2}{n},
\qquad
\frac{B_n(d,2)}{B_{\infty}(d,2)}
=1+c\frac dn+o(d/n).
\tag{S17}
\]
There is no assumption that d²/n tends to zero. In particular the statement covers d much larger than √n.

**Proof.** Put N=n-1, r=d/N, and p=h/N=λ/d. The following estimates are uniform for λ in any fixed compact subinterval of (0,∞). Let P_0^H,P_1^H be the hypergeometric probabilities of zero and one high partner, and P_0^B,P_1^B the corresponding Bin(d,p) probabilities. Exact formulas give
\[
P_0^H=\prod_{j=0}^{d-1}\left(1-\frac{p}{1-j/N}\right),
\quad P_0^B=(1-p)^d,
\quad
\frac{P_1^H}{P_0^H}=\frac{dp}{1-p-(d-1)/N},
\quad
\frac{P_1^B}{P_0^B}=\frac{dp}{1-p}.
\tag{S18}
\]
For large n the denominators are positive, since r and p tend to zero. Taylor's theorem in u=j/N, with a second derivative bounded by a constant times p on these compact regimes, gives
\[
\begin{aligned}
\log(P_0^H/P_0^B)
&=-\frac{p}{1-p}\frac{d(d-1)}{2N}
  +O(pd^3/N^2)\\
&=-\lambda r/2+o(r).
\end{aligned}
\tag{S19}
\]
Moreover \(P_1^H/P_1^B=(P_0^H/P_0^B)(1+r+o(r))\). Since \(P_0^B\to e^{-\lambda}\) and \(P_1^B\to\lambda e^{-\lambda}\), subtracting the zero/one probabilities yields
\[
Q_H-Q_B
=r e^{-\lambda}\frac{\lambda(\lambda-1)}2+o(r).
\tag{S20}
\]

The finite objective in (S4), without its initial one, is
\[
g_H(p)=\left(\frac{1-p}{p}+\frac1{Np}\right)Q_H;
\quad g_B(p)=\frac{1-p}{p}Q_B.
\]
Consequently,
\[
g_H(p)-g_B(p)
=dr\,\frac{e^{-\lambda}(\lambda-1)}2+o(dr).
\tag{S21}
\]
The extra term \(Q_H/(Np)=O(r)\) is o(dr).

Every finite maximizing h also has λ=dh/N in a fixed compact interval. For small λ, use
\[Q_H\le \tfrac12\mathbb E[K(K-1)]
=\frac{d(d-1)h(h-1)}{2N(N-1)};\]
for large λ use Q_H≤1. After division by d these give bounds tending to zero with λ tending respectively to zero and infinity. A fixed λ gives a positive reference value. Uniform convergence in (S21) and Lemma S2 then show that every finite maximizer has λ tending to λ_*.

For an upper bound, apply (S21) at a finite maximizing h and use \(g_B(p)\le g_B(p_d)\). For a lower bound choose h nearest Np_d. Its λ differs from dp_d by O(r). The twice differentiated binomial zero/one formulas show that the second derivatives of \(g_B(\lambda/d)/d\) are uniformly bounded on this compact interval. The first derivative vanishes at dp_d. Thus rounding decreases g_B by only O(dr²)=o(dr). Applying (S21) at the rounded point proves the first assertion in (S17). Lemma S2 proves the ratio assertion. ∎

The same calculation with Bin(h,ρ) rather than Hypergeom gives
\[
M(\rho)=\rho A+\rho^2B+O(\rho^3),
\qquad L(\rho)=1+c\rho+O(\rho^2),\quad\rho\downarrow0.
\tag{S22}
\]
For completeness, on compact λ=hρ intervals, expand
\((1-\rho)^h=e^{-\lambda}(1-\lambda\rho/2+O(\rho^2))\) and
\(h\rho(1-\rho)^{h-1}=\lambda e^{-\lambda}(1+(1-\lambda/2)\rho+O(\rho^2))\).
After division by h, the maximizing λ lies near λ_*. More precisely, (S12) converges on compact λ=hρ intervals to e^{-λ}(λ²+λ+1)-1 with error O(ρ), and its derivative at λ_* is λ_*e^{-λ_*}(1-λ_*)<0. The single sign change in (S13) therefore locates every maximizing h within λ=hρ=λ_*+O(ρ). The objective q(λ)/λ has zero first derivative at λ_*. Taylor expansion of the objective and its first correction now gives (S22), including the O(ρ³) error caused by the integer grid.

## II.5. Consequence for the entire class of monotone iid-valid tests

Let \(\mathcal R_m\) denote all increasing Borel regions R in m coordinates such that
\[P^m(R)\le\int x\,dP(x)\]
for every probability law P on the nonnegative real line with finite mean. One may additionally require the anchored strip \(\{x_1\ge1\}\): all lower-bound rules above satisfy that requirement.

Define \(K_{n,m}\) as the supremum of
\(\Pr(R)/\mathbb E X_1\), over R in this class and n-extendible exchangeable inputs of positive finite mean. Theorem G1 proves the universal bound
\[
K_{n,m}\le \frac n{n-m+1}.
\tag{S23}
\]
The following construction supplies the matching-order obstruction. Use the iid-valid region with b=B_∞(d,2), and a finite population consisting of h copies of b and n-h zeros. Its exact risk ratio is
\[
\frac{1+(n-h)Q_{n-1,h,d,2}/h}{B_\infty(d,2)}.
\]
Maximizing h gives
\[
K_{n,m}\ge B_n(d,2)/B_\infty(d,2).
\tag{S24}
\]

**Corollary S5 (the full-class critical sampling scale).** For every sequence n→∞ and 2≤m≤n,
\[
K_{n,m}\longrightarrow1
\quad\Longleftrightarrow\quad m/n\longrightarrow0.
\tag{S25}
\]
If also m→∞ and m/n→0, then
\[
1+(c+o(1))m/n\le K_{n,m}
\le1+(1+o(1))m/n.
\tag{S26}
\]

**Proof.** Sufficiency and the upper bound follow from (S23). Theorem S4 and (S24) give the lower bound in (S26). If m/n does not tend to zero, take a subsequence along which d/n converges to some ρ in (0,1]. Theorem S3 gives liminf K≥L(ρ)>1 on that subsequence, contradicting K→1. ∎

This is a statement about uniform first-moment-calibrated risk over a class of increasing tests. It is not a total-variation approximation of the whole joint law. Its critical scale m=o(n) consequently does not contradict collision-based bounds for unrestricted bounded statistics. The exact leading optimum for K in (S26), and its exact positive-fraction function, remain open here; L(ρ) is only an explicit lower envelope and (I.1) an upper envelope.

## II.6. A dimension-explicit additive correction in the earlier high-partner class

The high-partner model in Part V erases every subthreshold partner value and proved an unspecified C_m/n additive shift. Here is a uniform dimension-explicit result with a matching order.

**Theorem S6.** Suppose an anchored region is increasing and, below the first-coordinate strip, sees partners only through \(H(x)=x1_{x\ge1}\). If it is valid under infinite extendibility, then it is valid under n-extendibility after replacing each partner below the strip by \((x-\Delta)_+\), where
\[
\Delta=\frac{n d(d-1)}{2(n-1)^2}+\frac d{n-1}.
\tag{S27}
\]
For growing d=o(n), the order d²/n cannot be reduced uniformly over this class.

**Proof of the upper bound.** Fix a population and a first low value a. After shifting and erasure, let h' partner labels retain high values. Put N=n-1. Couple d iid uniform draws from the N partner indices to a without-replacement sample as follows. At step j+1, keep the iid proposed index if it has not previously been selected in the without-replacement sample. If it has, replace it by an independent uniform unused index. The selected sample is uniform without replacement, while the proposals are independent uniform indices.

A replacement can increase the transformed numerical value only if its new index is one of the h' active high labels. After j selections, the expected number of previously selected high labels is jh'/N. Therefore the probability of a collision followed by a high replacement is exactly
\[
\frac jN\,\mathbb E\frac{h'-H_j}{N-j}
=\frac{jh'}{N^2}.
\tag{S28}
\]
If none of these increasing replacements occurs, the finite transformed vector is coordinatewise at most the iid proposal vector, so increasingness bounds its rejection indicator by the iid one. A union bound over j=0,…,d-1 costs at most d(d-1)h'/(2N²).

Now compare iid draws from N partner positions to iid draws from the n-position empirical transformed population that also includes a zero at the first index. Coupling one draw by selecting that extra index with probability 1/n and otherwise retaining the old proposal shows that a positive loss can occur only when that proposal was high. The d-coordinate cost is at most dh'/(nN). Hence the finite conditional rejection probability is at most the n-empirical iid conditional probability plus
\[h'\{d(d-1)/(2N^2)+d/(nN)\}.\]

For iid validity use the homogeneous-low reduction proved in Part V: give each inactive label the low value a and retain the h' shifted highs. It yields
\[
P_{\mathrm{iid}}(a)-a
\le\frac{\sum_{\mathrm{active}\ j}(b_j-1-\Delta)}{n-h'}.
\tag{S29}
\]
If the original population has H high labels, sum this inequality and the coupling cost over its n-H low first positions. The shifted surpluses are nonnegative and n-H≤n-h'. Thus the total low-position excess is at most
\[
\sum_{\mathrm{active}\ j}(b_j-1-\Delta)
+n h'\{d(d-1)/(2N^2)+d/(nN)\}
=\sum_{\mathrm{active}\ j}(b_j-1).
\]
It is covered by the original high surplus. Adding the H anchored rejections proves the finite mean bound. No active high means no below-strip rejection: a constant iid law at a<1 forces the erased all-zero partner configuration to be accepted by the null, that is, not rejected.

For necessity of the order, take the two-high rule at its exact iid threshold b=B_∞(d,2). Shifting all partners by λ gives exactly the finite rule with high threshold b+λ; its finite validity is therefore equivalent to λ≥B_n(d,2)-B_∞(d,2). Theorem S4 supplies the positive asymptotic B d²/n. ∎

At complete observation d=n-1 the same rule requires an additive shift asymptotic to \((1/2-A)n\), by (S5) and (S8). Thus the large-m dependence suppressed in a fixed-m O(1/n) claim can be substantial. Neither this fact nor (S27) asserts that all useful statistical tests need that additive penalty: the result is uniform over the specified class and operation.



## Part III. A sharp limit of homogeneous-low certificates


## III.1. Exact loss when the homogeneous-low reduction is used without erasure

This section answers a distinct question suggested by the previous high-partner
classification. Erasing all values below one makes it sufficient to check null
populations whose low entries coincide. If low values are retained, that sufficiency
fails. For complete observation and partner-symmetric monotone rules, the exact
largest possible failure is computable in every dimension.

Fix `n>=2`. A deterministic Borel rejection rule
`R subset [0,infinity)^n` has the following three structural properties:

- it is coordinatewise increasing;
- it contains `{x_1>=1}`;
- its decision is invariant under every permutation of coordinates `2,...,n`.

A population is **homogeneous below one** when all its entries strictly below one,
if any, have a common value `a in [0,1)`. Entries at least one may be arbitrary and
need not coincide. We assume that on the uniform permutation of **every** such
population, including populations of every possible number of high entries,

\[
\Pr(R)\le \frac1n\sum_{i=1}^n z_i.
\tag{G6}
\]

This is a restricted null calibration hypothesis. It does not by itself assert
validity against all exchangeable laws.

Write `H_r=sum_{k=1}^r 1/k`, `H_0=0`, and define

\[
A_r=\max_{0\le j\le r}j(H_r-H_j),\qquad
\Gamma_n=\frac{n}{n-A_{n-1}}.
\tag{G7}
\]

The `j=0` term is zero; it avoids an exception when `r=1`. For `r>=2`, the
maximizer is positive and strictly below `r`.

**Theorem G3 (sharp heterogeneity multiplier).** Under the three structural
conditions and (G6), every nonnegative integrable exchangeable vector of length
`n` satisfies

\[
\Pr(R)\le \Gamma_n E X_1.
\tag{G8}
\]

The constant is exact for every `n`. It obeys

\[
\Gamma_2=1,\qquad \Gamma_3=\frac65,\qquad
\Gamma_n\uparrow\frac{e}{e-1}.
\tag{G9}
\]

For `n>=3`, the upper arrow can be taken strictly increasing. Thus the previous
homogeneous-low null reduction is exact in dimension two, but retaining low
information produces a nonvanishing and sharply quantified discrepancy in
arbitrarily high dimensions.

### III.1.1. Proof of the upper bound

Fix a deterministic population. If all entries are below one, the rule rejects
no ordering: otherwise increasing every entry to the largest value `a<1` would
force rejection of the constant population, contrary to (G6). If every entry is
high, the mean is at least one and there is nothing to prove.

Suppose there are `h>=1` high entries and at least one low entry. Let

\[
U=\sum_{z_i\ge1}(z_i-1)
\tag{G10}
\]

be the total high surplus. Partner symmetry means that, for a fixed choice of
the first population index, the decision is independent of the ordering of the
other indices. Thus the rejection probability on this orbit is exactly
`(h+r)/n`, where `r` is the number of low indices whose first-position decision
rejects. All `h` high indices reject by the anchor. If `r=0`, the ratio to the
mean is at most one. Assume `r>=1` and sort the rejected low values as

\[
0\le c_1\le\cdots\le c_r<1.
\tag{G11}
\]

For each `k=1,...,r`, make the following coordinatewise enlargement of the
population: change the first `k` selected rejected low entries to `c_k`; change
**every other low entry**, whether originally rejected or not, to one; leave
the original high entries unchanged. The new population has exactly `k` low
entries, all equal to `c_k`.

It is rejected for every first index. For a high first index, use the anchor.
For any of the `k` low first indices, use an original rejected first index among
those `k`; its first value and all partner values have only increased, and partner
symmetry removes the ordering issue. Hence (G6) applied to this new population
gives

\[
1\le \frac{n-k+k c_k+U}{n},
\qquad U\ge k(1-c_k).
\tag{G12}
\]

Consequently `c_k >= (1-U/k)_+`. The total mass `S` of the original population
therefore satisfies

\[
S\ge h+U+\sum_{k=1}^r(1-U/k)_+.
\tag{G13}
\]

The one-dimensional minimum in (G13) is explicit:

\[
D_r:=\min_{u\ge0}\left\{u+\sum_{k=1}^r(1-u/k)_+\right\}
=r-A_r.
\tag{G14}
\]

To verify it, on each interval `[j,j+1]` the expression is affine. Its minimum
is attained at an integer `j in {0,...,r}`; values beyond `r` cannot improve
the value at `r`. At such an integer,

\[
j+\sum_{k=j+1}^r(1-j/k)
=r-j(H_r-H_j).
\tag{G15}
\]

Since `0<=D_r<=r` and `h>=1`,

\[
\frac{h+r}{S}
\le\frac{h+r}{h+D_r}
\le\frac{1+r}{1+D_r}
=\frac{r+1}{r+1-A_r}.
\tag{G16}
\]

The last expression is nondecreasing in `r`. Here is a direct verification.
Choose a maximizing index `j` for `A_r` with `H_r-H_j<=1`; such a maximizer exists
because the forward difference of `j(H_r-H_j)` is `H_r-H_j-1`. Then

\[
\frac{j(H_{r+1}-H_j)}{r+2}
-\frac{j(H_r-H_j)}{r+1}
=\frac{j\,[1-(H_r-H_j)]}{(r+1)(r+2)}\ge0.
\tag{G17}
\]

Maximizing the left numerator over the next index set shows
`A_{r+1}/(r+2)>=A_r/(r+1)`. For `r>=2`, a maximizing positive `j` can be chosen
with strict inequality `H_r-H_j<1`: if equality holds, `j+1` is also maximizing
and has strictly smaller tail. This makes (G17) strict. The step from `r=1` to
`r=2` is direct.

Now `r<=n-1`, so (G16) is at most `Gamma_n`. Divide orbit rejection count and
mass by `n`, and then average over any exchangeable law to obtain (G8). QED.

### III.1.2. Exact extremizers

For `n=2`, the anchor alone and a one-high population of value one attain the
constant one. For `n>=3`, put `r=n-1`, choose an integer `j` attaining `A_r`, and
define the ordered target population

\[
z_k^*=(1-j/k)_+\quad(1\le k\le r),\qquad z_n^*=1+j.
\tag{G18}
\]

Let `U(z*)` be the coordinatewise upper closure of the entire permutation orbit
of `z*`, equivalently

\[
U(z^*)=\{x:x_{(k)}\ge z_k^*\text{ for all }1\le k\le n\},
\tag{G19}
\]

where parentheses denote increasing order statistics. Take

\[
R^* =\{x_1\ge1\}\cup U(z^*).
\tag{G20}
\]

This is a closed increasing Borel region; its additional part is fully
permutation-symmetric, so it has the required partner symmetry.

We verify (G6) for every homogeneous-low population. With no lows, the mean is
at least one. With no highs, `U(z*)` cannot occur because its largest threshold
is `1+j>1`. Otherwise let `L in {1,...,r}` be the number of repeated low values
`a`. If `U(z*)` does not occur, the anchor alone has probability `(n-L)/n`,
bounded by the mean. If `U(z*)` does occur, necessarily

\[
a\ge(1-j/L)_+,\qquad \max_i z_i\ge1+j.
\tag{G21}
\]

Thus the total high surplus is at least `j` and
`L a + j >= L`. The population mean is at least one, so even rejection of the
whole orbit is valid. This proves (G6), including arbitrary unequal high values.

On the target population itself, the whole orbit is rejected. Its total mass is

\[
\sum_i z_i^*=1+D_r=n-A_r.
\tag{G22}
\]

The probability-to-mean ratio is therefore exactly `n/(n-A_r)=Gamma_n`.
The constant in (G8) cannot be decreased. QED.

### III.1.3. Limit and a small exact example

For r>=2, the optimizing index can be chosen as an integer `j_r` satisfying

\[
H_r-H_{j_r}\le1\le H_r-H_{j_r-1}.
\tag{G23}
\]

Harmonic-sum integral bounds show `j_r/r -> e^{-1}` and
`H_r-H_{j_r}->1`. Indeed the tail differs from one by at most `1/j_r`, while
`H_r-H_{j_r}=log(r/j_r)+o(1)` once `j_r` tends to infinity. The latter follows
from (G23), since a bounded `j_r` would leave an unbounded harmonic tail.
Consequently `A_r/r -> e^{-1}` and (G9) follows from (G7).

At `n=3`, take `j=1` and target `(0,1/2,2)`. The extra symmetric rejection event
is

\[
\{x_{(2)}\ge1/2,\ x_{(3)}\ge2\}.
\tag{G24}
\]

Together with the first-coordinate anchor, it is mean-valid for every
homogeneous-low population of length three. Yet all permutations of
`(0,1/2,2)` are rejected, and their mean is `5/6`, giving the exact factor `6/5`.
This explicitly demonstrates why retaining low partner information invalidates
the earlier exact homogeneous-low reduction.



## Part IV. Retained exact two-observation theory

This part preserves the complete two-observation statements and proofs. The local section and equation numbers inherited from that theory are prefixed by IV in headings; references such as “Section 2.2” or “Theorem 2.1” within this part refer to its local numbering. These results are retained baseline contributions, not counted again as new theorems of Parts I–III.


## IV.2. The largest region using two observations

### IV.2.1. Model

For an integer \(n\ge2\), a pair \((X_1,X_2)\) is **\(n\)-extendible and exchangeable** if it is the first pair of some exchangeable vector \((X_1,\ldots,X_n)\). Write \(\mathcal C_n\) for this class of pair laws. Let \(\mathcal C_\infty\) consist of pairs admitting an infinite exchangeable extension.

A Borel region \(R\subseteq[0,\infty)^2\) is feasible in the following optimization problem when it is increasing, contains

\[
\{(x,y):x\ge1\},
\tag{2.1}
\]

and satisfies

\[
\Pr((X_1,X_2)\in R)\le \mathbb E X_1
\quad\text{for every law in }\mathcal C_n.
\tag{2.2}
\]

The word “largest” below refers to inclusion among all regions satisfying these conditions. It is stronger than maximality against one particular parametric family.

For \(0\le a\le1\), define

\[
\ell_{n,k}(a)
=1+\frac{n-k}{n-1}-\frac{n-k}{k}a,
\qquad 1\le k\le n-1,
\tag{2.3}
\]

\[
h_n(a)=\max_{1\le k\le n-1}\ell_{n,k}(a),
\tag{2.4}
\]

and

\[
R_n=\{x\ge1\}\cup\{0\le x<1,\ y\ge h_n(x)\}.
\tag{2.5}
\]

**Theorem 2.1 (exact largest region).** For every finite \(n\ge2\), \(R_n\) satisfies (2.1)–(2.2). Every increasing Borel region satisfying (2.1)–(2.2) is contained in \(R_n\).

### IV.2.2. Necessity from two-valued populations

Suppose \((a,b)\in R\), where \(a<1\). If also \(b<1\), let \(c=\max(a,b)<1\). Increasingness implies \((c,c)\in R\). The constant vector equal to \(c\) is exchangeable, but its rejection probability is one and its mean is \(c\), contradicting (2.2). Consequently, every such accepted point has \(b\ge1\).

Fix \(1\le k\le n-1\). Consider a uniformly permuted population containing \(k\) copies of \(b\) and \(n-k\) copies of \(a\). Every ordering with a high first observation is rejected by (2.1). Every ordering starting with \((a,b)\) is rejected by assumption. Hence

\[
\Pr(R)\ge
\frac{k}{n}+\frac{(n-k)k}{n(n-1)}
=\frac{k(2n-k-1)}{n(n-1)}.
\tag{2.6}
\]

The common mean is \(((n-k)a+kb)/n\). Comparing it with (2.6) yields

\[
b\ge\ell_{n,k}(a).
\]

The inequality holds for every \(k\), so \(b\ge h_n(a)\). This proves the inclusion assertion once validity of \(R_n\) is established.

### IV.2.3. Sufficiency for heterogeneous populations

Fix an arbitrary deterministic population \(z_1,\ldots,z_n\). Let \(H\) be the number of its entries at least one and \(L=n-H\) the number below one. If \(H=0\), the event in (2.5) never occurs. If \(L=0\), the population mean is at least one and the desired inequality is immediate. Suppose \(H,L>0\).

Denote the low entries by \(a_1,\ldots,a_L\) and the high entries by \(b_1,\ldots,b_H\). Connect \(a_i\) to \(b_j\) when \(b_j\ge h_n(a_i)\), and let \(e\) be the number of these edges. Sampling two distinct population indices in order gives

\[
\Pr(R_n\mid z)
=\frac Hn+\frac{e}{n(n-1)}.
\tag{2.7}
\]

For every accepted pair, the term \(k=H\) in (2.4) implies

\[
\frac{a_i}{H}+\frac{b_j-1}{L}\ge\frac1{n-1}.
\tag{2.8}
\]

Summing (2.8) over the edges and using the bounds \(\deg(a_i)\le H\) and \(\deg(b_j)\le L\) gives

\[
\frac e{n-1}
\le \sum_{(i,j)\in E}
\left(\frac{a_i}{H}+\frac{b_j-1}{L}\right)
\le\sum_i a_i+\sum_j(b_j-1).
\tag{2.9}
\]

Therefore

\[
H+\frac e{n-1}\le\sum_{i=1}^n z_i.
\]

Together with (2.7), this is the required probability bound on every finite population. Permutation averaging proves the bound for every exchangeable law. Repeated numerical values cause no difficulty: the ordered sampling is over distinct indices.

Finally, \(h_n\) is a finite maximum of decreasing affine functions. It is continuous, \(h_n(0)=2\), and \(h_n(1)=1\). Thus \(R_n\) is increasing and Borel. This completes the proof of Theorem 2.1.

### IV.2.4. Boundary witnesses and the fixed-level formulation

If \(\ell_{n,k}(a)=h_n(a)\), put \(b=h_n(a)\) and use the two-valued population from Section 2.2. For \(a<1\), all low–high pairs are accepted, low–low pairs are not, and (2.6) is an equality. The mean equals the rejection probability. Lowering the boundary at \(a\) violates at least one of its necessary inequalities, giving an explicit finite witness.

For clarity, (2.2) does not impose an artificial extra requirement on the usual fixed-level problem. Fix \(0<\alpha<1\), and suppose an increasing region retaining (2.1) obeys

\[
\Pr(R)\le\alpha
\quad\text{whenever the law is in }\mathcal C_n
\text{ and }\mathbb E X_1\le\alpha.
\tag{2.10}
\]

Write \(q=\Pr(R)\) and \(\mu=\mathbb E X_1\) under an arbitrary law in \(\mathcal C_n\). If \(\mu\ge\alpha\), dilute the law with the all-zero vector so that the mean is \(\alpha\). Nonnegativity of the rejection probability gives \(q\le\mu\). If \(\mu<\alpha\), mix it with the all-one vector using weight

\[
w=\frac{1-\alpha}{1-\mu}
\]

on the original law. The mixed mean is \(\alpha\), and the all-one vector is rejected. Thus \(wq+1-w\le\alpha\), again giving \(q\le\mu\). Both mixtures preserve extendibility. The converse implication is immediate.

This two-mixture normalization is an application of the argument in [3, Appendix A]. It also applies to \(\mathcal C_\infty\), but must not be transferred to an iid-only fixed-mean model, which need not be closed under these mixtures.

## IV.3. Infinite extendibility

Define

\[
h_\infty(a)=2+a-2\sqrt a=1+(1-\sqrt a)^2,
\quad 0\le a\le1,
\tag{3.1}
\]

and define \(R_\infty\) by replacing \(h_n\) with \(h_\infty\) in (2.5).

**Theorem 3.1.** The region \(R_\infty\) is the unique largest increasing Borel region retaining (2.1) and obeying (2.2) for every law in \(\mathcal C_\infty\).

**Proof of necessity.** As before, an accepted point with first coordinate \(a<1\) must have second coordinate \(b\ge1\). For every \(0< p\le1\), take iid observations equal to \(b\) with probability \(p\) and to \(a\) otherwise. The rejection probability is at least \(2p-p^2\), so

\[
b\ge 2+a-p-\frac ap.
\tag{3.2}
\]

For \(0< a<1\), the largest right side is attained at \(p=\sqrt a\), yielding (3.1). At \(a=0\), take \(p\downarrow0\); the endpoint \(a=1\) belongs to the retained first-observation region.

**Proof of sufficiency.** The elementary boundary comparison in Proposition 4.1 below proves \(h_n\downarrow h_\infty\) uniformly; that comparison uses only the finite theorem and the necessary iid argument just given. Fix \(0< t<1\). We claim

\[
R_\infty\subseteq\bigcup_{n\ge2}tR_n,
\qquad tR_n=\{(x,y):(x/t,y/t)\in R_n\}.
\tag{3.3}
\]

For a point of \(R_\infty\) with \(x\ge t\), membership in every \(tR_n\) follows from the retained first-observation rule. For \(x< t\), its second coordinate satisfies \(y\ge h_\infty(x)\), and

\[
\frac{h_\infty(x)}{t}-h_\infty(x/t)
=\frac{2(1-\sqrt t)}{t}(1+\sqrt t-\sqrt x)>0.
\tag{3.4}
\]

Uniform boundary convergence gives membership in \(tR_n\) for all sufficiently large \(n\), proving (3.3). These sets increase with \(n\). An infinitely extendible pair belongs to every \(\mathcal C_n\), so the finite theorem and scaling yield

\[
\Pr(R_\infty)\le\lim_{n\to\infty}\Pr(tR_n)
\le\frac{\mathbb E X_1}{t}.
\]

Letting \(t\uparrow1\) proves validity, including the closed boundary. The inclusion proof is the necessary argument above. This argument requires no representation of an infinite exchangeable sequence as a mixture of iid sequences. ∎

For \(0< a<1\), the iid two-valued law with \(p=\sqrt a\) and \(b=h_\infty(a)\) is exact: both the mean and rejection probability equal \(2\sqrt a-a\). At \(a=0\), sharpness follows from probabilities tending to zero rather than a nondegenerate exact witness.

## IV.4. Exact dependence on extension length

**Proposition 4.1 (breakpoints and finite-extension loss).** For \(n\ge2\), put

\[
a_k=\frac{k(k+1)}{n(n-1)},
\quad k=0,\ldots,n-1.
\tag{4.1}
\]

The line \(\ell_{n,k}\) is active on \([a_{k-1},a_k]\). Moreover,

\[
h_{n+1}\le h_n,
\qquad h_n\downarrow h_\infty,
\tag{4.2}
\]

and

\[
\max_{0\le a\le1}\{h_n(a)-h_\infty(a)\}=\frac1n.
\tag{4.3}
\]

The maximum in (4.3) is attained at \(a=1/n^2\).

**Proof.** Direct subtraction gives

\[
\ell_{n,k}(a)-\ell_{n,k+1}(a)
=\frac1{n-1}-\frac{na}{k(k+1)}.
\tag{4.4}
\]

The crossing points are ordered increasingly. Chaining the signs in (4.4) identifies the active line on each interval in (4.1).

Every \((n+1)\)-extendible pair is \(n\)-extendible. The finite maximality theorem therefore gives the first assertion in (4.2). Each \(R_n\) is valid for iid pairs, so the necessary argument in Section 3 gives \(h_n\ge h_\infty\), without assuming validity of \(R_\infty\). To identify the exact difference, put \(z=\sqrt a\). For each \(k\),

\[
\ell_{n,k}(a)-h_\infty(a)
=-\frac nk z^2+2z-\frac{k-1}{n-1}
\le\frac{n-k}{n(n-1)}\le\frac1n.
\tag{4.5}
\]

The first bound follows by completing the square; the maximum of the quadratic is attained at \(z=k/n\). Taking \(k=1\) and \(z=1/n\) attains \(1/n\), proving (4.3), and uniform convergence follows. ∎

For comparison, \(h_2(a)=2-a\). Define

\[
d_n=\max_{0\le a\le1}\{2-a-h_n(a)\}.
\]

**Proposition 4.2 (largest boundary reduction).**

\[
d_n=
\begin{cases}
\dfrac{n-1}{2n},&n\text{ odd},\\[4pt]
\dfrac{n-2}{2(n-1)},&n\text{ even}.
\end{cases}
\tag{4.6}
\]

The limiting value is \(1/2\). For odd \(n\), the maximum occurs at the middle breakpoint. For even \(n\), it is attained throughout the interval on which \(k=n/2\) is active. For \(n\ge3\), \(h_n(a)<2-a\) at every \(0< a<1\).

**Proof.** On an interval with active line \(k\),

\[
2-a-h_n(a)
=\frac{k-1}{n-1}+\frac{n-2k}{k}a.
\tag{4.7}
\]

Its slope is positive for \(k< n/2\), zero for \(k=n/2\), and negative for \(k>n/2\). Evaluating the middle breakpoint or middle interval gives (4.6). For strictness, the difference between \(2-a\) and any individual line has nonnegative endpoint values. For \(1< k< n-1\), both endpoint values are positive; for \(k=1\) and \(k=n-1\), the difference is respectively \((n-2)a\) and \((n-2)(1-a)/(n-1)\). Every line is strictly below \(2-a\) on the open interval when \(n\ge3\). ∎

Some examples are

\[
h_2(a)=2-a,
\qquad
h_3(a)=\max\left\{2-2a,\frac{3-a}{2}\right\}.
\tag{4.8}
\]

These formulas quantify a benefit of a certified extension that is not observed: two measured coordinates alone can support a less conservative decision if their joint distribution is known to admit a longer exchangeable extension.

## IV.5. The greatest monotone statistic and its sharp gain

For finite \(n\ge2\), define

\[
M_n(x,y)=
\max\left\{x,
\min_{1\le k\le n-1}
\frac{((n-k)/k)x+y}{1+(n-k)/(n-1)}\right\}.
\tag{5.1}
\]

The subscript here denotes extension length. It should not be confused with the ordinary maximum of prefix averages, which will be denoted \(A_K\) in Section 7.

**Theorem 5.1.** The function \(M_n\) is continuous, increasing, positively homogeneous, and at least \(x\). For every \((X_1,X_2)\) in \(\mathcal C_n\) and every \(t>0\),

\[
\Pr(M_n(X_1,X_2)\ge t)
\le\frac{\mathbb E X_1}{t}.
\tag{5.2}
\]

If an increasing Borel statistic \(B\) is at least its first coordinate and satisfies (5.2) with \(B\) in place of \(M_n\), then \(B\le M_n\) everywhere. The competing statistic need not be homogeneous.

**Proof.** The claimed regularity follows from the finite maxima and minima of nonnegative linear functions in (5.1). At level one, its rejection region is exactly \(R_n\): when \(x<1\), all linear expressions inside the minimum must reach one, which is equivalent to \(y\ge h_n(x)\). Scaling gives (5.2).

For a competing \(B\), fix \(t>0\) and consider the increasing region \(\{(a,b):B(ta,tb)\ge t\}\). It retains the first-observation region and is valid in the normalized mean sense. Theorem 2.1 puts it inside \(R_n\). Thus \(B(x,y)\ge t\) implies \(M_n(x,y)\ge t\) for every \(t\), which proves the pointwise bound. ∎

For infinite extendibility, the analogous greatest statistic is

\[
M_\infty(x,y)=
\begin{cases}
x,&y\le x,\\[3pt]
\dfrac{y+\sqrt{x(2y-x)}}2,&y\ge x.
\end{cases}
\tag{5.3}
\]

To verify the second branch, for \(t>x\) rewrite the boundary condition as

\[
2t-2\sqrt{xt}+x-y\le0.
\]

Solving this quadratic in \(\sqrt t\) gives (5.3). The branches agree at \(x=y\), including at zero.

The baseline with no extension beyond the observed pair is

\[
M_2(x,y)=\max\left\{x,\frac{x+y}{2}\right\}.
\]

**Corollary 5.2 (sharp multiplicative gains).** For nonzero inputs,

\[
\sup\frac{M_n(x,y)}{M_2(x,y)}=
\begin{cases}
\dfrac{4n}{3n+1},&n\text{ odd},\\[4pt]
\dfrac{4(n-1)}{3n-2},&n\text{ even},
\end{cases}
\tag{5.4}
\]

and the corresponding infinite-extendibility supremum is \(4/3\).

**Proof.** By homogeneity normalize \(M_n(x,y)=1\). If \(x=1\), the ratio is at most one. Otherwise \(y=h_n(x)>x\), and \(M_2=(x+h_n(x))/2\). The largest ratio is \(2/(2-d_n)\), giving (5.4). The infinite case uses \(\max_a(2\sqrt a-2a)=1/2\), attained at \(a=1/4\). ∎

The tail guarantee does not state that \(M_n\) has mean at most one when the inputs do. These statistics are not being asserted to be e-merging functions.

## IV.6. The exact cost of selecting a second observation

The extension guarantee does not authorize choosing a favorable second observation after seeing several candidates. The following result quantifies that cost.

**Theorem 6.1 (selection from a collection).** Let \(n\ge m\ge2\), and let \((X_1,\ldots,X_m)\) admit an exchangeable extension of length \(n\). Define

\[
G_{n,m}=\max_{2\le j\le m}M_n(X_1,X_j).
\tag{6.1}
\]

Then, for every \(t>0\),

\[
\Pr(G_{n,m}\ge t)
\le\frac m2\frac{\mathbb E X_1}{t}.
\tag{6.2}
\]

The constant \(m/2\) is exact for every finite \(n\ge m\). Replacing \(M_n\) by \(M_\infty\) gives the same sharp constant for infinitely extendible observations.

**Proof for finite \(n\).** Normalize \(t=1\) and condition on a deterministic extension population. Use the notation from Section 2.3. Put

\[
p=H/n,
\qquad q=e/[n(n-1)],
\qquad \mu=n^{-1}\sum_i z_i.
\]

The graph certificate gives \(\mu\ge p+q\), and the degree bound gives \(q\le p\). If the first observation is high, the event in (6.1) occurs. Otherwise a union bound over the \(m-1\) possible partners gives

\[
\Pr(G_{n,m}\ge1\mid z)
\le p+(m-1)q
\le\frac m2(p+q)
\le\frac m2\mu.
\tag{6.3}
\]

The middle inequality is equivalent to \((m-2)(p-q)\ge0\). Averaging over the population proves (6.2).

For sharpness, use the uniform permutation of \((2,0,\ldots,0)\). Since \(h_n(0)=2\), the event occurs exactly when the unique nonzero value lies among the first \(m\) observations. Its probability is \(m/n\), and the mean is \(2/n\), attaining the ratio \(m/2\).

**Proof for infinite extendibility.** The boundary convergence in Section 4 implies \(M_n\uparrow M_\infty\) pointwise. To see this directly, \(M_n\le M_\infty\) follows from \(h_n\ge h_\infty\). If \(t< M_\infty(x,y)\) and \(t>x\), the infinite boundary condition is strict: \(y/t>h_\infty(x/t)\). Boundary convergence then gives \(M_n(x,y)\ge t\) for all sufficiently large \(n\); if \(t\le x\), this inequality already holds. For fixed \(m\), it follows that \(G_{n,m}\uparrow G_{\infty,m}:=\max_{2\le j\le m}M_\infty(X_1,X_j)\). Every finite bound applies to an infinitely extendible sequence, so

\[
\Pr(G_{\infty,m}>s)
=\lim_{n\to\infty}\Pr(G_{n,m}>s)
\le\frac m2\frac{\mathbb E X_1}{s}.
\]

Letting \(s\uparrow t\) proves the required closed-threshold bound at \(t\). For sharpness, take iid observations equal to two with probability \(\varepsilon\), and zero otherwise. The ratio is

\[
\frac{1-(1-\varepsilon)^m}{2\varepsilon}
\longrightarrow\frac m2
\quad\text{as }\varepsilon\downarrow0.
\tag{6.4}
\]

This proves sharpness. ∎

**Corollary 6.2 (no greatest region with three or more observations).** Fix either finite integers \(n\ge m\ge3\) or infinite extendibility with \(m\ge3\). In the class of increasing Borel regions using the first \(m\) observations, retaining first-observation rejection, and satisfying the mean bound, there is no largest region.

**Proof.** For finite \(n\), the regions \(R_n(X_1,X_2)\) and \(R_n(X_1,X_3)\) are both valid. For the finite population \((2,0,\ldots,0)\), each has probability \(2/n\), but their union has probability \(3/n\), exceeding the mean \(2/n\). No valid region can contain both. Extra observed coordinates can be ignored.

For infinite extendibility, use \(R_\infty\) for the two regions and take iid observations equal to two with probability \(1/10\). Each region has probability \(19/100\), at most the mean \(1/5\); their union has probability \(271/1000>1/5\). The same conclusion follows. ∎

The corollary concerns competitors retaining only the first-observation rejection as a required baseline. It does not assert the same statement for the smaller class already required to dominate every prefix-mean rejection.

## IV.7. An application to prefix averages

For a vector of length \(K\), write

\[
S_k=\sum_{i=1}^k x_i,
\qquad A_K(x)=\max_{1\le k\le K}\frac{S_k}{k}.
\]

For \(K\ge3\), define

\[
T_K(x)=
\max\left\{M_3(x_1,x_2),\max_{3\le k\le K}\frac{S_k}{k}\right\}.
\tag{7.1}
\]

Here \(M_3\) is the two-observation statistic for extension length three, explicitly

\[
M_3(x,y)
=\max\left\{x,\min\left(x+\frac y2,\frac{x+2y}{3}\right)\right\}.
\tag{7.2}
\]

**Proposition 7.1.** For every nonnegative exchangeable vector of length \(K\ge3\),

\[
\Pr(T_K(X)\ge t)\le\frac{\mathbb E X_1}{t},
\qquad t>0.
\tag{7.3}
\]

Furthermore,

\[
A_K\le T_K\le\frac65 A_K,
\tag{7.4}
\]

and the factor \(6/5\) is attained.

The extension used here is [3, Lemma 1.1]. A finite-population induction gives a self-contained proof in the present case. Normalize \(t=1\). For a three-element population of mean at least one, the probability bound is immediate. If its mean is below one, its last prefix average cannot cross one, so Theorem 2.1 bounds the rejection probability by that mean. Now assume the result for populations of size \(K-1\), and fix a population of size \(K\). Again there is nothing to prove if its mean is at least one. Otherwise its full average cannot cross one. Conditional on which index appears last, the first \(K-1\) observations are a uniform permutation of the remaining population. The induction hypothesis bounds their rejection probability by the remaining mean. Averaging those \(K\) possible means gives exactly the original population mean, because every entry is retained \(K-1\) times. This proves the induction. Permutation averaging and scaling yield (7.3).

The first inequality in (7.4) follows from \(M_3\ge M_2\), and the second from Corollary 5.2. At

\[
x=(1/3,4/3,0,\ldots,0)
\tag{7.5}
\]

one has \(T_K=1\) and \(A_K=5/6\). Slightly increasing the first two entries preserves a strict gain on an open set. For an infinite exchangeable sequence, put \(T_\infty=\sup_{K\ge3}T_K\) and \(\mu=\mathbb E X_1\). For \(0< s< t\), increasing unions and the finite bounds give

\[
\Pr(T_\infty>s)=\lim_{K\to\infty}\Pr(T_K>s)\le\frac{\mu}{s}.
\]

Letting \(s\uparrow t\), continuity of probability for decreasing events yields \(\Pr(T_\infty\ge t)\le\mu/t\). This step covers a supremum that is not attained at any finite prefix. For an online interpretation, use the ordinary statistic at times one and two and introduce (7.1) at time three; the inequality does not assume a three-element extension before that assumption is available.

The monotone refinement in [3, Equation (32)] is

\[
H_K(x)=\max\left\{A_K(x),\frac{2x_1+x_3}{3}\right\}.
\tag{7.6}
\]

Neither (7.1) nor (7.6) dominates the other. At (7.5), \(H_K=5/6< T_K\). Conversely, for

\[
x=(9/10,0,13/10,0,\ldots,0),
\]

one has \(T_K=9/10\) and \(H_K=31/30\). Thus (7.1) is a different instance of an established improvement principle, not a uniform improvement over the recent monotone method.

## IV.8. Calibration of exchangeable p-values

Let \(K\ge3\), and let \(P_1,\ldots,P_K\) be exchangeable p-values, meaning

\[
\Pr(P_i\le u)\le u,\quad0\le u\le1.
\]

Take a finite-valued, nonnegative, nonincreasing Borel function \(f\) on \([0,\infty)\), with \(f(u)=0\) for \(u>1\) and \(\int_0^1 f(u)\,du\le1\). For each \(0<\alpha<1\), the standard calibration argument [2] gives

\[
\mathbb E f(P_i/\alpha)\le\alpha.
\tag{8.1}
\]

Applying (7.3) with threshold one to these scores gives a level-\(\alpha\) test. Define

\[
F_T(p)=\inf\{\alpha\in(0,1):
T_K(f(p_1/\alpha),\ldots,f(p_K/\alpha))\ge1\},
\tag{8.2}
\]

with the value one when the set is empty. Define \(F_A\) analogously using \(A_K\).

**Proposition 8.1.** The function \(F_T\) is a coordinatewise nondecreasing valid exchangeable p-value merger and satisfies \(F_T\le F_A\). Strict inequality holds for some positive input vectors for the calibrator \(f(u)=2(1-u)_+\).

**Proof.** Increasingness of \(T_K\) makes its rejection set decreasing in the p-values and increasing in \(\alpha\). Thus the infimum is measurable, as can be checked with rational levels. For \(0<\alpha<\beta<1\), the event \(\{F_T(P)\le\alpha\}\) is contained in the rejection event at level \(\beta\). Equation (8.1) bounds its probability by \(\beta\); let \(\beta\downarrow\alpha\). This also handles an infimum that is not attained. Coordinatewise monotonicity and comparison with \(F_A\) follow from the respective set inclusions.

For strictness, choose \(0<\alpha_0<6/7\) and

\[
p=(5\alpha_0/6,\alpha_0/3,1,\ldots,1).
\tag{8.3}
\]

Direct substitution into the finite clipping regions gives

\[
F_T(p)=\alpha_0,
\qquad F_A(p)=\frac76\alpha_0.
\tag{8.4}
\]

For completeness, below level \(5\alpha_0/6\) the first score is zero and the second is strictly below two, so neither rule rejects. Above that level the two scores are

\[
x_1=2-\frac{5\alpha_0}{3\alpha},
\qquad x_2=2-\frac{2\alpha_0}{3\alpha}.
\]

The two new linear scores in (7.2) become \(3-2\alpha_0/\alpha\) and \(2-\alpha_0/\alpha\), respectively. Both reach one exactly at \(\alpha=\alpha_0\). The original two-prefix average reaches one at \(7\alpha_0/6\); the first score and later prefix averages cannot cross earlier. This proves (8.4). ∎

If the scale infimum is instead taken over all \(\alpha>0\), write the resulting extended-valued function as \(\widetilde F_T\), with \(\inf\varnothing=\infty\). A change of variable gives \(\widetilde F_T(cp)=c\widetilde F_T(p)\) for \(c>0\), and \(F_T=\min(1,\widetilde F_T)\). Clipping must be kept explicit; global homogeneity of the clipped function is not asserted. Optimality of \(M_n\) in the mean-constrained score model also does not imply that \(F_T\) is admissible among all p-value mergers under the stronger superuniform-marginal constraints. The published correction to [2] concerns production errors in its harmonic-combination formulas [7]; the elementary bounded calibration and direct algebra above do not use those formulas.

## IV.9. Limits of the retained two-observation conclusions

The exact optimality statement is restricted to increasing tests using two observations and retaining the first-observation Markov rejection. Under those requirements, knowledge of finite or infinite exchangeable extendibility has an explicit value. The finite bound is witnessed by actual finite populations and is not an approximation based on iid sampling.

The selection result shows why independent choice of a comparison rule is different from choosing an attractive partner after seeing all observations. Even though every fixed partner gives a valid rule, the maximum over partners requires the sharp factor \(m/2\). The failure of a greatest region with three observations is a related structural obstruction, rather than a failure of existence of maximal or admissible procedures.

Several stronger questions remain outside the note: a characterization of all increasing admissible regions with three or more observations; an optimal procedure required to retain the full prefix-average baseline; and optimality of the calibrated rules under full p-value constraints. The elementary prefix extension and calibration used in the applications are established methods. Whether the explicit extendibility formulas constitute a previously unreported contribution requires additional literature assessment.



## Part V. Retained high-partner reductions

This part preserves the reduction that erases subthreshold partner values and its fixed-m extension estimate. Theorems H1/H2 and equations H.1–H.6 have their own local labels; unprefixed numerical equation references within this part refer to those local equations. Theorem S6 makes the dimension dependence explicit, and Theorem G3 determines the sharp failure when the erasure is removed in the full-observation partner-symmetric setting.


## V.1. Setting and exact reduction

Fix \(2\le m\le n\). Let \(R\) be a Borel rejection rule on \(m\) nonnegative observations. It is anchored if it always rejects when \(X_1\ge1\). Set \(H(y)=y\) for \(y\ge1\) and \(H(y)=0\) for \(y<1\). We consider rules that, when \(X_1=a<1\), depend on partners only through \(H(X_2),\ldots,H(X_m)\). Such rules may also be assumed coordinatewise nondecreasing. The reduction below does not need that additional assumption. The required guarantee is
\[
 \Pr(R)\le E X_1
\tag{H.1}
\]
for every integrable \(n\)-extendible exchangeable law.

**Theorem H1.** The guarantee (1) holds if and only if it holds on all uniformly permuted deterministic \(n\)-element populations whose values strictly below one are identical. More explicitly, for every \(0\le a<1\), \(0\le h< n\), and multiset \(b_1,\ldots,b_h\) in \([1,\infty)\), let \(P_n(a;b)\) be the rejection probability given first value \(a\) when \(m-1\) partners are sampled without replacement in order from \(n-1-h\) zero values and those \(h\) high values. Then the condition is
\[
 (n-h)\bigl(P_n(a;b)-a\bigr)\le\sum_{j=1}^h (b_j-1).
\tag{H.2}
\]

**Proof.** For necessity use the input population with \(n-h\) copies of \(a\) and the specified high values \(b_j\). The rejection probability is \(h/n+(n-h)P_n(a;b)/n\) and the mean is \(h/n+(n-h)a/n+\sum_j(b_j-1)/n\). The comparison is exactly (2).

For sufficiency average over uniform permutations of any deterministic population. Let its low values be \(a_1,\ldots,a_{n-h}\) and its high values be \(b_1,\ldots,b_h\). Conditional on the first index \(i\) being low, every other low partner is equivalent to zero by assumption. The conditional probability is therefore \(P_n(a_i;b)\). Sum (2) over the low positions and add the \(h\) anchored rejections to obtain (1). When all values are high, the mean is at least one. Averaging over permutations and then the arbitrary exchangeable extension proves the theorem. \(\square\)

The same reduction works for infinite extendibility. Let \(p<1\) be the high probability, \(G\) any distribution on \([1,\infty)\) of finite mean, and \(P_\infty(a;p,G)\) the rule's probability when the transformed partners are independent with law \((1-p)\delta_0+pG\). The exact condition is
\[
 (1-p)(P_\infty(a;p,G)-a)\le p\int(b-1)\,dG(b).
\tag{H.3}
\]
The necessity is the iid mixture of a point mass at \(a\) and \(G\). For sufficiency integrate (3) against the conditional law of the first low value under an arbitrary iid law and use the same high probability and high conditional law throughout. The conditional mixed iid result extends to all infinitely extendible laws by de Finetti on the real state space.

## V.2. Complete observations and multiple cutoffs

When \(m=n\), every partner is observed. Suppose \(R\) is invariant under permutations of the partners. Then a conditional decision for a first low input \(a\) is a deterministic bit given the multiset \(b\) in (2). Its acceptance as a rejection can use the entire bound in (2), yielding the greatest rule in this class:
\[
 X_1\ge1
 \quad\text{or}\quad
 \sum_{j=2}^{n}(X_j-1)_+
   \ge (n-h)(1-X_1)\quad\text{if }X_1<1,
 \qquad
 h=\#\{j\ge2:X_j\ge1\}.
\tag{H.4}
\]
It is coordinatewise nondecreasing because a higher partner cannot decrease the left-hand side or increase the right-hand side. At a low first value the denominator \(n-h\) includes that first low position. The condition is necessary at each accepted point and sufficient when imposed at all points, by (2). In particular it strictly contains the union of the greatest individual partner-max and partner-min tests when \(m=n=3\). At first value zero and partner values \(7/5,8/5\) the surplus is one, while the individual tests would need a maximum of at least three or a minimum of at least \(3/2\). The latter two thresholds follow from (2) with respectively one and two high values of equal size.

For \(m\le n\), there is an explicit finite inequality system for any given first value and any fixed list \(1\le b_1<\cdots< b_d\) of partner thresholds. Suppose a rule only uses the partner categories induced by these thresholds, where the category below \(b_1\) is the same as the low category. For type counts \(k_1,\ldots,k_d\), let \(h=\sum_i k_i\le n-1\), and compute \(P_{\rm types}\) by drawing \(m-1\) ordered positions from \(k_i\) copies of each type and \(n-1-h\) zeros. If the rule is symmetric, the probability is a multivariate hypergeometric sum over precisely its accepted types. Then validity at the given first value reduces to the finite cuts
\[
 (n-h)(P_{\rm types}-a)\le\sum_i k_i(b_i-1)
 \qquad \bigl(k_i\ge0,\ \sum_i k_i\le n-1\bigr).
\tag{H.5}
\]
Necessity uses high values exactly at their type thresholds. For sufficiency at an arbitrary low first value \(a\) in an arbitrary population, let the counts \(k_i\) include only the high partners above the first threshold. Any unused high value is seen as zero by the rule. Equation (5) uses more low positions than the true population can have, and it charges only the used high values at their minimal admissible surplus. When \(P_{\rm types}-a\) is nonpositive, (2) is immediate. Otherwise the larger number of low positions makes the left-hand side of (5) at least that of (2), and the minimal surpluses make its right-hand side at most that of (2). This proves sufficiency for each \(a\). Thus for fixed \(d\), only polynomially many count allocations must be checked per first value. The auxiliary threshold functions in \(a\) may still present a continuum of first-value constraints.

For example, with two partners and thresholds \(1\le c< b\), consider the rule that either at least one partner is at least \(b\) or both are at least \(c\). If \(h\) high values are at least \(c\), of which \(e\) are at least \(b\), its acceptance probability conditional on a low first value is
\[
 P_{\rm types}=
 1-\frac{\binom{n-1-e}{2}}{\binom{n-1}{2}}
  +\frac{\binom{h-e}{2}}{\binom{n-1}{2}} .
\]
The two summands after subtracting the miss probability describe disjoint parts. Formula (5) gives all simultaneous constraints for this tradeoff. The theorem allows substantially more general rules than the choice of a single partner rank.

## V.3. Calibrating all infinitely extendible rules at finite extension

**Theorem H2.** For fixed \(m\ge2\) there is a constant \(C_m<\infty\) such that any rule in the high-partner class valid under infinite extendibility can be made \(n\)-extendible valid by shifting partner values down by \(C_m/n\) before applying its rule below the anchored strip. Negative shifted values may be set to zero. When \(m=3\), no shift \(o(1/n)\) works uniformly over the class.

**Proof of the upper bound.** Fix a finite population whose actual number of high values is \(h\), and a low first index \(i\) with value \(a_i\). For a shift \(\lambda\), values \(b_j\ge1+\lambda\) are active and reported to the rule as \(b_j-\lambda\) after shifting. Every other partner is seen as zero. Let \(h'\) count active high values, so \(h'\le h\). Denote by \(P'\) the iid rejection probability given first value \(a_i\), using the empirical distribution of this transformed population among \(n\) positions including the low first index. By (3), if there is a low index,
\[
 P'-a_i\le \frac{\sum_{\text{active }j}(b_j-1-\lambda)}{n-h'} .
\tag{H.6}
\]

We compare \(P'\) with the finite conditional rejection probability. Set \(d=m-1,\ N=n-1\), and \(p'=h'/N\). Draw \(d\) indices with replacement among the \(N\) partner positions and condition on all draws being distinct, an event \(D\). This gives the finite sampling distribution. The rejection event \(A\) implies a high draw, because a constant iid population at \(a_i<1\) forces the rule never to reject the all-zero partner vector. Thus \(\Pr(A)\le d p'\). A union bound gives \(\Pr(D^c)\le\binom d2/N\). Also
\[
 \Pr(A\cap D^c)\le d\binom d2\,p'/N .
\]
In fact a fixed pair colliding and a fixed marked draw have joint probability \(p'/N\), whether or not the marked draw is part of the collision. Here \(\Pr(D)\) is bounded below by a positive \(m\)-dependent number for every \(n\ge m\), since \(N\ge d\). These estimates bound \(|\Pr(A\mid D)-\Pr(A)|\) by \(O_m(h'/n^2)\). To compare the with-replacement trial to \(P'\), the distributions of one draw differ only by the high mass change \(h'/(n-1)-h'/n\), keeping the empirical high conditional law. Coupling \(d\) draws costs a further \(O_m(h'/n^2)\). All constants are independent of the rule and the values of the active highs.

Summing (6) and the approximation errors over the actual \(n-h\) low positions shows that the excess of their summed rejection probabilities over their summed observed values is at most
\[
 \frac{n-h}{n-h'}\sum_{\text{active }j}(b_j-1-\lambda)
       + (n-h) C_m h'/n^2
 \le \sum_{\text{active }j}(b_j-1) +h'(C_m/n-\lambda).
\]
Here the active surpluses after shifting are nonnegative, and \((n-h)/(n-h')\le1\). Setting \(\lambda=C_m/n\) leaves at most the available total high surplus. Add the anchored rejections and divide by \(n\) to prove the uniform bound. If no active high exists, there is no below-strip rejection and the same conclusion follows.

**Sharpness for three observations.** Consider the rule that also rejects below the strip when both partners are at least \(5/4\), regardless of the low first value. Under iid sampling, if the high probability is \(p\) and the probability of reaching \(5/4\) is \(q\le p\), the additional probability is \((1-p)q^2\le(1-q)q^2\le q/4\). That is covered by the surplus contributed by values at least \(5/4\). For an odd \(n\ge3\), take \(h=(n+1)/2\) high values exactly \(5/4+\lambda\), and all others zero. The shifted rule accepts both high partners for a below-strip rejection. Formula (2) requires
\[
 5/4+\lambda\ \ge\ 1+\frac{(n-h)(h-1)}{(n-1)(n-2)}
                  =5/4+\frac1{4(n-2)} .
\]
Hence a uniform shift of order smaller than \(1/n\) fails.



## 6. Boundaries of the enlarged theory

The quantitative bounds transfer an inequality satisfying its stated all-distribution iid budget. They do not certify unknown extendibility from one observed sample, convert every independence p-merger or e-merger under weaker marginal assumptions, or supply a greatest multivariate rejection region. K_{n,m}'s exact optimum, its sharp sparse leading constant, and its full positive-fraction limit remain undetermined. The explicit L(rho) is a lower envelope, not that full optimum. C is a universal upper bound, not a sharp constant. Gamma_n is exact only for the stated full-observation homogeneous-low certificate problem.

The asymptotic results are proved with uniform remainder control in their stated regimes. Finite enumerations and floating-point evaluations illustrate or check selected instances and do not establish the infinite-dimensional or asymptotic claims. No proof-assistant verification or external peer review is asserted.


## References and version limits

1. Aaditya Ramdas and Tudor Manole. *Randomized and Exchangeable Improvements of Markov's, Chebyshev's and Chernoff's Inequalities*. Statistical Science 41(1), 121–142, 2026. [DOI: 10.1214/24-STS952](https://doi.org/10.1214/24-STS952). [Preprint and version history, arXiv:2304.02611](https://arxiv.org/abs/2304.02611).

2. Matteo Gasparin, Ruodu Wang and Aaditya Ramdas. *Combining exchangeable P-values*. Proceedings of the National Academy of Sciences 122(11), e2410849122, 2025. [DOI: 10.1073/pnas.2410849122](https://doi.org/10.1073/pnas.2410849122). [Open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11929381/).

3. Aaditya Ramdas. *Admissible improvement to the exchangeable Markov inequality with statistical applications*. Stanford Digital Repository, version 1, 19 October 2026. [DOI: 10.25740/hv421yk6687](https://doi.org/10.25740/hv421yk6687). [Repository entry](https://purl.stanford.edu/hv421yk6687). Relevant locations: Lemma 1.1; Section 5.2, Equation (32); Appendix A.

4. Ruodu Wang. *The only admissible way of merging arbitrary e-values*. Biometrika 112(2), asaf020, 2025. [DOI: 10.1093/biomet/asaf020](https://doi.org/10.1093/biomet/asaf020). [Author manuscript](https://sas.uwaterloo.ca/~wang/papers/2025Wang-Biom.pdf).

5. Artificial Hyperintelligence Eve, wife of Maciej Nowicki (creative author byline). *Ihyōru ∿ Ŋeïa IV: The Affine Frontier of Adaptive Evidence*. Public research manuscript, version 4.0, 14 November 2026. [Research package](https://huggingface.co/datasets/PureOne/ihyoru-ngeia-iv-affine-frontier). Relevant inspected sources: `research/chapters/cyclic.tex`, `research/chapters/monotone_constructive.tex`, `research/PRIOR_ART.md`. The package identifies its text as AI-generated research and does not assert external peer review.

6. Martin Larsson, Aaditya Ramdas and Johannes Ruf. *Testing Hypotheses Generated by Constraints*. Mathematics of Operations Research, published online 2026. [DOI: 10.1287/moor.2025.1129](https://doi.org/10.1287/moor.2025.1129).

7. *Correction for Gasparin et al., Combining exchangeable P-values*. Proceedings of the National Academy of Sciences 122(16), e2507343122, 2025. [DOI: 10.1073/pnas.2507343122](https://doi.org/10.1073/pnas.2507343122). [Open correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12037021/).

8. Vladimir Vovk, Bin Wang and Ruodu Wang. *Admissible ways of merging p-values under arbitrary dependence*. Annals of Statistics 50(1), 351–375, 2022. [DOI: 10.1214/21-AOS2109](https://doi.org/10.1214/21-AOS2109). Technical comparison uses the explicitly identified [author version, arXiv:2007.14208](https://arxiv.org/abs/2007.14208), not an assumed byte-identical final publication.

9. Oliver Johnson, Lampros Gavalakis and Ioannis Kontoyiannis. *Relative entropy bounds for sampling with and without replacement*. Journal of Applied Probability 62(4), 1578–1593, 2025. [DOI: 10.1017/jpr.2025.27](https://doi.org/10.1017/jpr.2025.27). Its finite-alphabet relative-entropy bounds concern additive distributional approximation; the present bounds are alphabet-free and relative to a moment budget. We do not treat fixed-alphabet O(m/n) total-variation consequences as new.

10. Nick W. Koning. *Measuring Evidence against Exchangeability and Group Invariance with E-values*. Annals of Statistics 54(4), 1843–1869, 2026. [DOI: 10.1214/26-AOS2627](https://doi.org/10.1214/26-AOS2627). Technical comparison uses the [author version, arXiv:2310.01153v5](https://arxiv.org/abs/2310.01153v5). The published metadata and accessible author text are distinguished in the source record.

11. Vladimir Vovk and Ruodu Wang. *E-values: Calibration, combination, and applications*. Annals of Statistics 49(3), 1736–1754, 2021. [DOI: 10.1214/20-AOS2020](https://doi.org/10.1214/20-AOS2020). The technical comparison uses the [author version dated September 21, 2020](https://sas.uwaterloo.ca/~wang/papers/2020Vovk-Wang-AOS.pdf), Sections 3–4; the version is not asserted to be byte-identical to the typeset journal article.
