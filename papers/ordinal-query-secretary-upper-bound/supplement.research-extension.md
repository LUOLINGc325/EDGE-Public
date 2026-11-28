# Beyond 1/e with one ordinal query

## Abstract

We study single-choice secretary selection with an algorithm-chosen uniform training sample, a preliminary arrival order fixed before sampling, and one ordinal count query. The algorithm observes comparisons among all revealed elements, including arrivals below the sample maximum. We prove that these observations strictly improve the worst-case guarantee: for every population size, an algorithm querying immediately after sampling succeeds with probability at least $e^{-1}+10^{-12}$. More generally, for each fixed independent sampling probability $p\in(0,1)$, the optimal immediate-query guarantee, uniformly over population sizes, is strictly larger than $-p\log p$. The proof combines a record-selection stability estimate with an observable count between the two best initial samples. Near-optimality at the classical benchmark would force uniform prefix counts and vanishing geometric-tail covariances, which are incompatible. A finite quantitative version gives the explicit constant using rational inequalities. Separately, an exact certificate on 68 eight-rank preliminary heads yields the unrestricted upper bound $149/400+28/n$. Thus the unrestricted uniform value lies in $[e^{-1}+10^{-12},0.3725]$. The exact value and an efficient explicit mixture achieving the improved lower bound remain undetermined.

## Reader summary

A single query tells the selector how many future candidates exceed the best training-sample candidate. Selecting one of those future positions uniformly gives the classical benchmark. This paper proves that the positions of less competitive arrivals also contain useful information when the adversary must fix its order before sampling. A count relative to the best two sample candidates is enough to force a strict improvement in the worst-case success guarantee. The explicit improvement is small, and the proof establishes the existence of suitable randomization without supplying efficient mixing weights.

## 1. Model and statements

There are $n\ge1$ candidates with distinct positive values. Numerical ranks are used only for analysis, with rank 1 best. The algorithm knows $n$, privately chooses a sample size $s\in\{0,\ldots,n\}$, and observes the complete relative ordering of a uniformly random $s$-subset. Every sampled item is ineligible. An adversary fixes a preliminary permutation before the sample size, the sample, and the algorithm's private random choices are realized. It may know the algorithm and its sampling distribution. The unsampled candidates arrive in the restriction of that permutation.

An arrival is observed through its comparisons with all previously seen candidates. The algorithm may accept one current arrival and stop; rejected candidates cannot be recalled. At most once, between arrivals after a rejection, or immediately after the initial sample, it may query how many unseen candidates exceed the best observed candidate. If nothing has been seen, the response is $n$. In particular, a query cannot certify and then recover an already rejected candidate. Names carry no information about hidden ranks. Success means selecting the best candidate in the entire population, including the sample in the benchmark.

Write $\alpha_n$ for the optimal worst-permutation success probability with an adaptively timed single query, and $\alpha_n^{\rm imm}$ when that query is required to be immediate. For fixed $p\in(0,1)$, write $\beta_n(p)$ for the latter game's value with the sample size constrained to $\operatorname{Bin}(n,p)$. Then
\[
\alpha_n\ge\alpha_n^{\rm imm}\ge\beta_n(p).
\]
The binomial size followed by a uniform sample is exactly independent Bernoulli sampling; the algorithm still learns the realized sample size, although the policies below do not exploit that extra information.

**Theorem A (strict improvement for every sampling probability).** For every fixed $p\in(0,1)$,
\[
\inf_{n\ge1}\beta_n(p)>-p\log p.
\]
In particular, with the same model and all finite sizes included,
\[
\beta_n(e^{-1})\ge e^{-1}+10^{-12}\qquad(n\ge1).
\]
This disproves the $1/e$ value conjecture for the complete-observation offline-adversary model. The lower-bound policies use only one immediate query and comparisons with already observed items.

**Theorem B (certified unrestricted upper bound).** For every $n\ge8$ and every legal randomized ordinal algorithm, there is a fixed preliminary permutation under which its success probability is at most
\[
\frac{149}{400}+\frac{28}{n}.
\]
The same rational distribution on 68 eight-rank heads works for all realized sample sizes. Consequently, for $\alpha_*=\inf_{n\ge1}\alpha_n$,
\[
e^{-1}+10^{-12}\le\alpha_*\le\frac{149}{400}=0.3725.
\]

The finite-head exhaustion theorem from the preceding manuscript [H] implies that $\alpha_n$ converges to $\alpha_*$; its full transfer argument is recalled below. The preceding best certified asymptotic upper bound was $0.3744340$ [H]. The quantitative upper improvement is separate from the structural lower theorem.

## 2. Why the second sample matters

The first query reveals exactly how many online candidates exceed the sample maximum. Selecting a uniformly random position among those candidates gives the familiar benchmark $-p\log p$. An adversary trying to make this rule optimal must satisfy more than uniformity of that position. A record-aware policy detects any nonrecord before the maximum. Near the benchmark, this forces each fixed group of best ranks to appear in increasing value order before the maximum.

Under that constraint, candidates between the best and second-best initial samples appear early precisely when their ranks precede the maximum. Their count is visible before the first selectable above-threshold candidate must be accepted or rejected. If this count gave no selection advantage, several neighboring prefix counts would have to be uniform and nearly independent of a geometrically weighted tail. Their variance identities contradict that independence. This argument uses the consistency of one preliminary permutation across different sampling outcomes; an adversary that may reorder after seeing the sample does not satisfy that constraint.

No additional oracle reports the second sample's global rank or the sizes of sample gaps. The algorithm knows the two sampled candidates through their relative ordering and counts only candidates that actually arrive. With only one sampled candidate, the lower comparison threshold is set below all positive values. The proof retains finite-population truncation and treats empty samples separately.

### Notation

| Symbol | Meaning |
|---|---|
| $n$ | Number of candidates; known before sampling |
| $p$, $a=1-p$ | Sampling and nonsampling probabilities |
| $k$ | Initial query reply; number of candidates above the sample maximum |
| $j=m+2$ | Global rank of the best sampled candidate on the query branch used for $S_m$ |
| $J$ | Global rank of the second-best sample; $n+1$ if it is absent |
| $X_i$ | Indicator that global rank $i+1$ precedes rank 1 in the preliminary order |
| $S_m$ | Number of ranks $2,\ldots,m+1$ preceding rank 1 |
| $B_m$ | Observable count between the two initial sample thresholds, before the first eligible arrival |
| $T_m^{(n)}$ | Conditional mean of an auxiliary geometric-window count, given the preliminary order |
| $D_K$ | Event that the top-$K$ subsequence before rank 1 contains a nonrecord |

Only $B_m$ and the initial query reply are used by the new index-selection rules. The hidden ranks, $X_i$, $S_m$, $T_m^{(n)}$, and $D_K$ are analysis variables, not additional information supplied to the algorithm. The second sampled item's global rank $J$ is also unobserved.

### A visible information difference

Take $n=6$ and condition on the initial sample being ranks $\{3,6\}$. The query reply is 2. The two fixed preliminary orders below illustrate the extra observation:

| Preliminary order | Online order after removing the sample | Gap count before the first eligible item | Maximum's eligible position |
|---|---|---:|---:|
| $(5,4,2,1,3,6)$ | $(5,4,2,1)$ | 2 | 2 |
| $(1,2,4,5,3,6)$ | $(1,2,4,5)$ | 0 | 1 |

At the first eligible arrival, its comparison with the sample maximum alone does not distinguish these cases. The earlier gap count does. This conditional example explains the observation; the uniform guarantee requires the argument below across all preliminary orders and sampling outcomes.

## 3. A baseline whose success is independent of the order

We first prove the qualitative assertion $\inf_{n\ge1}\beta_n(1/e)>1/e$, denoted (T). Fix $p=1/e$, and write $a=1-p$. Draw a sample size $s\sim \operatorname{Bin}(n,p)$ and then a uniform $s$-subset. This is a legal randomized-size sampler and is exactly independent Bernoulli sampling of the ranks.

Query immediately. If the reply is $k>0$, there are exactly $k$ online items better than the best sampled item. Call these items *eligible*. Select a uniformly random integer in $\{1,\ldots,k\}$ and accept that numbered eligible arrival. If the sample is empty use the threshold below every item, so the reply is $n$ and all items are eligible. Reply zero cannot lead to success.

For every preliminary order this policy has the same success probability

\[
R_n(p)=\sum_{k=1}^{n-1}\frac{p a^k}{k}+\frac{a^n}{n}.
\tag{1}
\]

Indeed, sample minimum rank $k+1$ has probability $p a^k$, and then rank 1 is one of the $k$ eligible arrivals and has probability $1/k$ of being selected. The empty sample has probability $a^n$.

Since

\[
R_n(p)+p\log p
=p\sum_{k=n}^{\infty} a^k\left(\frac1n-\frac1k\right)>0,
\tag{2}
\]

we have $R_n(1/e)>1/e$ for every finite $n$. The strict inequality uses the positive summands at $k>n$. This alone does not establish a uniform gap.

## 4. A record policy forces near-extremal orders to be locally increasing before the maximum

Make the same immediate query. At eligible arrival number $i$, accept with probability $1/(k-i+1)$ if it is a record among the eligible arrivals seen so far; otherwise reject it. The independent random choices can be made in advance. All lower-than-threshold arrivals are ignored by this policy.

For a fixed eligible order, let the maximum arrive at position $t$. Its success probability is

\[
\frac1{k-t+1}\prod_{\substack{i\lt t\\i\text{ is a record}}}
\frac{k-i}{k-i+1}.
\tag{3}
\]

The product over **all** $i\lt t$, with no records omitted, telescopes to $(k-t+1)/k$. Deleting factors in $[0,1]$ can only increase it. Thus (3) is at least $1/k$, the baseline payoff for the same sample. If at least one nonrecord occurs before the maximum, then $k\ge 2$ and a missing factor is at most $(k-1)/k$. Therefore (3) is at least $1/(k-1)$, improving the baseline by at least

\[
\frac{1}{k(k-1)}.
\tag{4}
\]

For a preliminary permutation of $n$ ranks and $K\le n$, define $D_K$ to be the event that its ranks in $[K]$ occurring before rank 1 do **not** occur in strictly decreasing numerical order. Equivalently, the top-$K$ portion before rank 1 contains an eligible nonrecord. On the sample event that ranks $1,\ldots,K$ are unsampled and rank $K+1$ is sampled, the query reply is $K$; this event has probability $p a^K$, independently of the preliminary order. If $D_K$ occurs, (4) applies.

For any distribution $\mu$ on preliminary orders, the record policy consequently has expected success at least

\[
R_n(p)+\frac{p a^K}{K(K-1)}\mu(D_K),
\qquad n\ge K+1,\quad K\ge3.
\tag{5}
\]

If every legal immediate-query policy using this sampler has success at most $1/e+\varepsilon$ under $\mu$, then

\[
\mu(D_K)\le
\frac{K(K-1)}{p a^K}\epsilon.
\tag{6}
\]

No general sorting/Blackwell dominance theorem is asserted. Formula (6) is a stability statement only for a sequence approaching the baseline.

## 5. An observable gap statistic

For each order define

\[
X_i=\mathbf1\{\text{rank }i+1\text{ occurs before rank }1\},
\qquad S_m=X_1+\cdots+X_m.
\tag{7}
\]

Fix $m$, take $n\ge m+2$, and condition on the initial query revealing that the best sampled item has rank

\[
j=m+2.
\]

This event means ranks $1,\ldots,j-1$ are unsampled and rank $j$ is sampled. Its probability is $w_m=p a^{m+1}$, independent of the order. There are exactly $m+1$ eligible items. **For every order**, the maximum is the $(S_m+1)$st eligible arrival. No valley assumption is needed for this fact.

Let $J$ be the global rank of the second-best sampled item. If there is no such sample item, set $J=n+1$ and interpret it as a threshold below every item. Conditional on the query event, the sampling beyond rank $j$ remains independent Bernoulli sampling.

Before the first eligible arrival, count online items strictly between the best and the second-best sampled items. Denote the resulting count by $B_m$. It is fully observable from comparisons with the **initial** two sample items. In particular it is not the insertion rank relative to a growing set of online records. When the first eligible candidate arrives, the count is complete and the algorithm can still accept that current candidate.

The algorithm can select any index $g(B_m)+1$ in $\{1,\ldots,m+1\}$ and accept that eligible arrival. It uses no further query. If $P_m$ is the joint law of $(S_m,B_m)$ under the conditioned experiment, the best such rule improves the uniform-index baseline by

\[
\Delta_m=\sum_b\max_{0\le i\le m}P_m(i,b)-\frac1{m+1}\ge0.
\tag{8}
\]

Replace the baseline only on query answer $m+1$, retaining it on every other answer. This is a legal policy with expected success $R_n(p)+w_m \Delta_m$. Consequently a distribution satisfying the premise of (6) also satisfies

\[
\Delta_m\le\epsilon/w_m.
\tag{9}
\]

For each $b$, subtract $P(B_m=b)/(m+1)$ from every entry of the column in (8). The deviations sum to zero. Their positive sum is at most $m$ times their largest positive deviation. It follows that

\[
\left\|\mathcal L(S_m,B_m)
-\operatorname{Unif}\{0,\ldots,m\}\otimes\mathcal L(B_m)\right\|_{TV}
\le m\Delta_m.
\tag{10}
\]

Here the second marginal is the actual marginal of $B_m$. This conclusion does not assert that different gap experiments have a common sampling realization.

## 6. The geometric window represented by the gap

Put $G=J-j-1$. Its conditional distribution is a geometric waiting count, truncated at $n-j$. In particular, uniformly in $n$,

\[
\Pr(G\ge\ell)\le a^\ell,\qquad
E G\le a/p,
\tag{11}
\]

and its tails and all fixed moments are uniformly integrable. Always $0\le B_m\le G$.

Define a possibly unobservable comparison statistic on the same order and sample,

\[
\widetilde B_m=
\sum_{r=j+1}^{J-1}\mathbf1\{r\text{ occurs before }1\}.
\tag{12}
\]

If $D_K$ is false and $J\le K$, the top-$K$ ranks occurring before rank 1 are decreasing in numerical rank. Hence every pre-maximum rank between $j$ and $J$ occurs before every eligible pre-maximum rank. Therefore

\[
B_m=\widetilde B_m\quad\text{on }D_K^c\cap\{J\le K\}.
\tag{13}
\]

Ranks below the second-best sample can be arbitrarily interleaved; they are ignored in both sides of (13). Thus this is a legitimate observation transfer in arbitrary full-population permutations, not a deletion of potentially informative observations without an error bound.

A stronger bound also covers $J>K$. On $D_K^c$, every rank in the gap that is at most $K$ contributes identically to $B_m$ and $\widetilde B_m$: if it occurs before rank 1, its decreasing-rank position puts it before every eligible arrival; if it occurs after rank 1, it cannot precede the first eligible arrival. Thus any discrepancy is caused only by the gap ranks above $K$. Consequently, pointwise,

\[
|B_m-\widetilde B_m|\le G\mathbf1_{D_K}+(G-(K-j))_+.
\]

The event $D_K$ depends only on the order; $G$ depends only on independent sampling. For $K\ge j$ this proves

\[
E|B_m-\widetilde B_m|
\le\frac ap\mu(D_K)
+\frac{a^{K-j+1}}p.
\tag{14}
\]

The second term uses $E[(G_\infty-L)_+]=a^{L+1}/p$ for the infinite geometric waiting count, and bounds the truncated variable as well. 

Conditional on an order, each rank $r>j$ appears in the gap before the next sample with probability $a^{r-j}$. Thus

\[
E[\widetilde B_m\mid\text{order}]
=T_m^{(n)}:=
\sum_{i=m+2}^{n-1}a^{i-m-1}X_i,
\qquad 0\le T_m^{(n)}\le a/p.
\tag{15}
\]

As $S_m$ depends only on the order,

\[
\operatorname{Cov}(S_m,\widetilde B_m)
=\operatorname{Cov}(S_m,T_m^{(n)}).
\tag{16}
\]

## 7. A finite binary-prefix / geometric-window inequality

The following elementary structural inequality isolates the mechanism. Let $X_1,\ldots,X_N$ be arbitrary jointly distributed Bernoulli variables, let $0\lt p\lt 1$, $a=1-p$, and define $S_r=\sum_{i\le r}X_i$ and

\[
T_r=\sum_{i=r+2}^{N} a^{i-r-1}X_i.
\]

For every integer $m\ge 3$ with $N\ge m+2$, write

\[
v_r=\left|\operatorname{Var}(S_r)-\frac{r(r+2)}{12}\right|,
\qquad c_r=|\operatorname{Cov}(S_r,T_r)|.
\]

Then

\[
\boxed{
\frac{m-2}{12}-\frac{a}{4p}
\le\frac{c_m}{a}+c_{m+1}+\frac{v_{m+1}+v_{m+2}}2.}
\tag{BI}
\]

To prove this, $S_{m+2}=S_{m+1}+X_{m+2}$ and $\operatorname{Var} X_{m+2}\le 1/4$ imply

\[
\operatorname{Cov}(S_{m+1},X_{m+2})
\ge \frac{m+1}{12}-\frac{v_{m+1}+v_{m+2}}2.
\]

Subtract $\operatorname{Cov}(X_{m+1},X_{m+2})\le 1/4$ to obtain a lower bound for $\operatorname{Cov}(S_m,X_{m+2})$. On the other hand, $T_m=a(X_{m+2}+T_{m+1})$ gives

\[
\operatorname{Cov}(S_m,X_{m+2})
=a^{-1}\operatorname{Cov}(S_m,T_m)
-\operatorname{Cov}(S_{m+1},T_{m+1})
+\operatorname{Cov}(X_{m+1},T_{m+1}).
\]

Because $0\le T_{m+1}\le a/p$, the last covariance is at most $a/(4p)$ by the bounded-variance inequality and Cauchy-Schwarz. Combining the bounds proves (BI). In particular, if

\[
m>2+3a/p=3/p-1,
\]

the two adjacent prefix distributions cannot both have uniform variances while the two indicated prefix-window covariances vanish. This is a finite-array inequality and does not assume exchangeability or independence of the bits.

## 8. Contradiction from three neighboring query answers

Suppose (T) is false. Formula (2) and the finite-game minimax theorem give sizes $n_l\to\infty$, numbers $\varepsilon_l\to 0$, and distributions $\mu_l$ on $S_{n_l}$ such that **every** legal immediate-query algorithm using the fixed sampler has expected success at most $1/e+\varepsilon_l$ against $\mu_l$.

The finite-game minimax application is valid because each size has finitely many deterministic observation-tree policies after sampling, and the sampling distribution at $p$ is fixed. Arbitrary subsequent private randomization is a mixture of those finite policies. The sizes must diverge: (2) supplies a strict positive baseline gap at each of the finitely many bounded sizes.

For each fixed $m$, (9)-(10) imply

\[
E_{\mu_l}S_m\longrightarrow m/2,
\qquad
\operatorname{Var}_{\mu_l}(S_m)\longrightarrow m(m+2)/12.
\tag{17}
\]

They also imply $\operatorname{Cov}(S_m,B_m)\to 0$. To see this rigorously, first replace $B_m$ by $\min(B_m,L)$ and apply the bounded-function consequence of (10); then let $L\to\infty$, using $B_m\le G$ and (11) to control the tails uniformly in $l$. No unbounded-function inference is made directly from total variation.

For every fixed $K$, (6) gives $\mu_l(D_K)\to 0$. First let $l\to\infty$ at fixed $K$ in (14), then let $K\to\infty$. The geometric tail vanishes, so $E|B_m-\widetilde B_m|\to 0$. Since $S_m$ is bounded, (16) yields

\[
\operatorname{Cov}_{\mu_l}(S_m,T_m^{(n_l)})\longrightarrow0
\quad\text{for every fixed }m.
\tag{18}
\]

All of these are relations between finite-size variables; no infinite random order, weak-limit construction, or exchange of unbounded moments is needed.

Now fix $m=8$. At every sufficiently large finite size,

\[
T_8=a(X_{10}+T_9),\qquad S_9=S_8+X_9.
\]

Taking covariances and rearranging gives the **exact** identity

\[
\operatorname{Cov}(S_8,X_{10})
=a^{-1}\operatorname{Cov}(S_8,T_8)
-\operatorname{Cov}(S_9,T_9)
+\operatorname{Cov}(X_9,T_9).
\tag{19}
\]

Because $0\le X_9\le 1$ and $0\le T_9\le a/p$, the variance bound for a bounded variable and Cauchy-Schwarz give

\[
\operatorname{Cov}(X_9,T_9)\le a/(4p).
\]

Combining this with (18),

\[
\limsup_l\operatorname{Cov}(S_8,X_{10})
\le\frac{a}{4p}=\frac{e-1}{4}\lt \frac12.
\tag{20}
\]

On the other hand, $X_{10}=S_{10}-S_9$. Formula (17) implies $E X_{10}\to 1/2$, and because it is Bernoulli, $\operatorname{Var} X_{10}\to 1/4$. The variance identity for $S_{10}=S_9+X_{10}$ therefore gives

\[
\operatorname{Cov}(S_9,X_{10})\longrightarrow
\frac12\left(10-\frac{99}{12}-\frac14\right)=\frac34.
\]

Every pair of Bernoulli variables has covariance at most $1/4$. Hence

\[
\operatorname{Cov}(S_8,X_{10})
=\operatorname{Cov}(S_9,X_{10})-\operatorname{Cov}(X_9,X_{10}),
\qquad
\liminf_l\operatorname{Cov}(S_8,X_{10})\ge\frac12.
\tag{21}
\]

Equations (20) and (21) contradict each other; $e\lt 3$ suffices for strictness. This proves (T).

Only the posterior-index rules at sample minimum ranks 10 and 11, the marginal index rule at sample minimum rank 12, and the common record policy are needed for the limiting contradiction. The distribution-dependent best responses in the proof are legitimate in the dual minimax argument. The quantitative argument below gives a numerical improvement constant and uses only a finite set of capped-count rules. It proves existence of a suitable mixing distribution rather than displaying its weights.


## 9. An explicit uniform improvement

The following gives a quantitative version of the covariance argument. Set
\[
p=e^{-1},\qquad a=1-p,\qquad K=26,\qquad L=24,
\qquad \delta=10^{-12}.
\]
Then, for every population size \(n\ge1\), the optimal success probability with immediate querying and the fixed Bernoulli sampler is at least
\[
\beta_n(e^{-1})\ge e^{-1}+\delta.
\tag{Q1}
\]
The constant is deliberately conservative. This is a numerical positive gap,
not a determination of the optimal success probability or an efficient
implementation of an optimal policy.

### 9.1. Finite observation rules and quantitative consequences

For \(n\ge K+1\), suppose a distribution on preliminary orders made every
immediate-query rule using this sampler succeed with probability at most \(e^{-1}+\delta\).
Use the order-independent uniform-index baseline and the record-hazard rule
from the preceding proof. Its defect estimate gives
\[
\Pr(D_K)\le H\delta,\qquad
H=\frac{K(K-1)}{p a^K}.
\tag{Q2}
\]

For the query answer \(m+1\), let \(S_m\), \(B_m\), and \(T_m\) have the
definitions in the covariance proof. Use only the *capped* observable count
\(Z_m=\min(B_m,L)\). At the first eligible arrival a rule may choose the
eventual eligible index as any function of \(Z_m\). The number of possible
functions is finite and independent of \(n\). The posterior-index bound,
applied to \((S_m,Z_m)\), yields
\[
d_m:=\left\|\mathcal L(S_m,Z_m)-
 U_m\otimes\mathcal L(Z_m)\right\|_{\rm TV}
\le\frac{m\delta}{w_m},\qquad w_m=p a^{m+1},
\tag{Q3}
\]
where \(U_m\) is uniform on \(\{0,\ldots,m\}\).

The bounded-function estimate for total variation implies
\[
|ES_m-m/2|\le m d_m,\qquad
\left|\operatorname{Var}(S_m)-\frac{m(m+2)}{12}\right|
\le\frac52m^2d_m.
\tag{Q4}
\]
For the second inequality, the second-moment error is at most \(m^2d_m\),
while the error in the square of the mean is at most
\(m d_m(ES_m+m/2)\le(3/2)m^2d_m\).

The same comparison with \(U_m\otimes\mathcal L(Z_m)\), using
\(EZ_m\le a/p\), gives
\[
|\operatorname{Cov}(S_m,Z_m)|\le m(L+a/p)d_m.
\tag{Q5}
\]
Indeed, the error in \(E(S_mZ_m)\) is at most \(mL d_m\), and the
remaining mean error is at most \(m d_m EZ_m\). If \(G\) is the geometric
gap dominating \(B_m\), then
\[
E(B_m-Z_m)\le E(G-L)_+\le a^{L+1}/p.
\tag{Q6}
\]
Since \(|S_m-ES_m|\le m\), replacing \(Z_m\) by \(B_m\) costs at most
\(m a^{L+1}/p\) in covariance.

### 9.2. A sharper observation-transfer tail

Put \(j=m+2\). On \(D_K^c\), each gap rank at most \(K\) that is before
rank 1 is before the first eligible arrival; conversely, each such rank
observed before that arrival is before rank 1. Thus these indicators agree
one by one, even when the second-best sampled rank exceeds \(K\). Only gap
ranks strictly larger than \(K\) can disagree. Their number is at most
\((G-(K-j))_+\). On \(D_K\), bound the difference by \(G\), independent
of the order. Consequently
\[
E|B_m-\widetilde B_m|
\le\frac ap\Pr(D_K)+\frac{a^{K-j+1}}p.
\tag{Q7}
\]
This estimate remains true when the geometric gap is truncated by the end of
the finite population. Taking the conditional expectation over the gap gives
\(E[\widetilde B_m\mid\mathrm{order}]=T_m\). Combining (Q2)--(Q7), for
\(m=8,9\),
\[
|\operatorname{Cov}(S_m,T_m)|\le A_m\delta+B_m^*,
\tag{Q8}
\]
where
\[
A_m=\frac{m^2(L+a/p)}{p a^{m+1}}
        +\frac{ma}{p}\frac{K(K-1)}{p a^K},\qquad
B_m^*=\frac m p\left(a^{L+1}+a^{K-m-1}\right).
\tag{Q9}
\]
The symbol \(B_m^*\) denotes a deterministic error bound, not the observed
random count \(B_m\).

### 9.3. The final strict rational inequality

Using the identities
\(S_{10}=S_9+X_{10}\) and \(S_9=S_8+X_9\), the variance bounds (Q4),
and the universal covariance bound \(\operatorname{Cov}(X_9,X_{10})\le1/4\),
\[
\operatorname{Cov}(S_8,X_{10})\ge\frac12-D\delta,
\quad
D=\frac54\left(\frac{9^3}{p a^{10}}+
                         \frac{10^3}{p a^{11}}\right).
\tag{Q10}
\]
Here \(\operatorname{Var}(X_{10})\le1/4\) is sufficient; no approximation
to its mean is needed.

The exact recurrence \(T_8=a(X_{10}+T_9)\), together with (Q8), instead gives
\[
\operatorname{Cov}(S_8,X_{10})
\le\frac{a}{4p}
 +\left(\frac{A_8}{a}+A_9\right)\delta
 +\frac{B_8^*}{a}+B_9^*.
\tag{Q11}
\]
Thus the assumed order distribution would require
\[
\frac{3-e}{4}
\le\left(D+\frac{A_8}{a}+A_9\right)\delta
 +\frac{B_8^*}{a}+B_9^*.
\tag{Q12}
\]

All constants in the contradiction can be bounded by rational numbers. The
series for the exponential function gives
\[
\frac{27}{10}\lt \frac{65}{24}\lt e\lt 
\frac{163}{60}+\frac{7}{4320}\lt \frac{68}{25}.
\tag{Q13}
\]
For the upper series bound, the tail beginning with \(1/6!\) is bounded
by a geometric series with subsequent ratio at most \(1/7\). Hence
\[
\frac{25}{68}\lt p\lt \frac{10}{27},\quad
\frac{17}{27}\lt a\lt \frac{43}{68},\quad a/p\lt \frac{43}{25}.
\tag{Q14}
\]
Substitute the lower rational bounds into positive denominators and the
upper bounds into positive numerators in (Q9)--(Q12). Exact integer cross
multiplication gives
\[
\left(D+\frac{A_8}{a}+A_9\right)10^{-12}
 +\frac{B_8^*}{a}+B_9^*
 \lt \frac1{20}\lt \frac7{100}\lt \frac{3-e}{4},
\tag{Q15}
\]
contradicting (Q12). The standard-library program
`../code/verify_strict_gap_constants.py` reproduces these rational inequalities and
records their complete numerator/denominator pairs in
`../certificates/strict_gap_constants.json`. Neither a floating-point approximation of \(e\)
nor a numerical comparison supplies any proof step.

### 9.4. The remaining finite sizes

For \(1\le n\le K\), the single \(k=n+1\) summand of the exact baseline
tail identity gives
\[
R_n(p)-e^{-1}
\ge\frac{p a^{n+1}}{n(n+1)}
\ge\frac{(25/68)(17/27)^{27}}{26\cdot27}
>10^{-9}>\delta.
\tag{Q16}
\]
The same exact checker verifies the last comparison. Finite minimax for each
population size therefore proves (Q1). The rules used in the argument consist
of the baseline, the record-hazard rule, and the finitely many capped-count
index rules at query answers 9, 10, and 11. All of them query only immediately
after sampling and choose an eligible index before irrevocably accepting its
candidate.

## 10. Every fixed sampling probability

For fixed $0\lt p\lt 1$, let $\beta_n(p)$ be the optimal worst-order success probability when the sampler is required to use independent Bernoulli sampling at that parameter and the single query is required immediately after sampling. Initial sample cardinality and all ordinal comparisons remain available. Then

\[
\inf_{n\ge1}\beta_n(p)>-p\log p.
\tag{GP}
\]

This is the general form of the same argument, not a distinct proof mechanism. Formula (2) supplies the pointwise strict baseline gap. If the infimum in (GP) were the baseline, finite minimax would provide a sequence of near-extremal priors at diverging population sizes. For every fixed $K$, the record policy forces $\mu(D_K)\to 0$ by (5). For every fixed $m$, the observable index policies force the uniform-prefix moments and zero prefix-window covariances by (8)-(18). Choose any integer $m>3/p-1$. The left side of (BI) is then strictly positive, while its right side tends to zero, a contradiction.

At $p=1/e$, $m=8$ suffices. The general theorem explains why the effect is intrinsic to retaining lower-than-threshold information at any fixed sampling rate; it does not identify the optimal rate or the optimal overall competitive constant.



## 11. A finite portfolio and the meaning of the existential guarantee

The numerical gap does not require a different class of rules as the population grows. At $p=1/e$, fix the baseline and the record-hazard rule. For each $m$ in $\{8,9,10\}$, include every rule that modifies the baseline only on query answer $m+1$, chooses a function

\[
g:\{0,\ldots,24\}\longrightarrow\{0,\ldots,m\},
\]

and accepts eligible arrival $g(\min(B_m,24))+1$. This is a finite portfolio, independent of $n$; internal baseline randomization is part of each rule. Every rule uses only the initial query. The best and second-best sample items, current eligible record, and a fixed number of counters suffice to execute a selected rule.

There exists one probability distribution on this finite portfolio that guarantees at least $1/e+10^{-12}$ simultaneously for all $n\ge 27$. To justify the common distribution, first consider any finite collection of pairs $(n,\sigma)$, allowing the adversary to mix population sizes as well as orders, with each size at least 27. The proof of Section 9 applies unchanged to such a mixture. Its conditioning events have probabilities $p a^{m+1}$ and $p a^{26}$ independent of $n$; the geometric bounds are uniform; the binary identities hold at each size with their finite truncated sums. Therefore no prior on the finite collection makes all portfolio rules have payoff at most the claimed bound. Finite minimax supplies a mixture on the portfolio that attains the bound on every pair in that finite collection.

The simplex of portfolio mixtures is compact. The closed subsets of mixtures attaining the bound on individual pairs $(n,\sigma)$ have the finite intersection property by the preceding finite minimax statement. Their intersection is therefore nonempty. This proves the common-mixture assertion. At sizes at most 26 use the baseline alone, whose margin is explicitly bounded in (Q16).

This is an existence and separation result. The proof does not display the mixing weights, establish a practical method to find them, or optimize the improvement constant. In particular it must not be read as an efficient algorithm attaining the exact unknown minimax value. The strength of the conclusion is that the $1/e$ barrier is strictly exceeded even when querying is immediate and the sampling probability is fixed.

## 12. Finite heads and the preserved transfer theorem

This section recalls the finite-head framework proved in [H]. It is included to make the new upper certificate's scope explicit, and is not a new structural contribution of this paper.

For $n\ge k$, let $\Gamma_{n,k}$ be the game whose preliminary permutations are
\[
(\sigma(1),\ldots,\sigma(k),k+1,\ldots,n),\qquad\sigma\in S_k.
\]
The algorithm may know this family. In the reduced game, it privately selects $p\in[0,1]$ jointly with a policy, and the $k$ head ranks are sampled independently with probability $p$. The number and identities of sampled head ranks are hidden. An arriving unsampled head is observed by its number of better seen head ranks. The query returns the smallest seen head rank minus one, with symbol $k$ if no head has been seen. The value against all $S_k$ is $C_k$.

**Proposition (finite-head transfer and exhaustion, [H]).** For $n\ge k\ge1$,
\[
C_k\le\Gamma_{n,k}\le C_k+\binom{k}{2}/n.
\tag{H1}
\]
Moreover $C_{k+1}\le C_k$ and
\[
\inf_n\alpha_n=\lim_{n\to\infty}\alpha_n=\inf_k C_k.
\tag{H2}
\]

**Proof.** Fix a sample size $s$ and a prior on the $k$-head permutations. On a play that can still win, every arrival through rank 1 belongs to the head, and every seen item better than such an arrival is also a head item. Starting with the canonical ranking of the $s$ sample positions, the reduced insertion numbers reconstruct the full ordinal history. Thus no observation relevant to the success payoff is erased. If a head item has been seen, the reduced query reply is exact. If none has been seen, the query is before the first online arrival on every still-winnable play. Conditional on this event the sample is a uniform $s$-subset of the common tail, independent of the head permutation. A reduced policy can simulate the full tail reply from that common conditional law after receiving the symbol $k$. Such auxiliary randomization cannot improve the supremum over policies. Worlds where rank 1 was sampled or already rejected contribute zero payoff and can be discarded without renormalization.

Conversely a reduced policy lifts to the full game by using the same insertion numbers and replacing every oracle reply at least $k$ by $k$. This proves equality of best-response values for the actual head-mask law at a fixed $s$. For $p=s/n$, that law is the sequence of marks seen in $k$ draws without replacement from $n$ positions, of which $s$ are marked. The corresponding draws with replacement give independent Bernoulli($p$) indicators. Couple them to coincide if there is no repeated position. The probability of a collision is at most $\binom{k}{2}/n$, so every success probability differs by at most that quantity.

There are finitely many deterministic reduced observation policies. Their payoff vectors against $S_k$ depend polynomially on $p$. The convex hull of their compact family of payoff curves is compact in $\mathbb R^{k!}$. Finite-dimensional minimax therefore gives a minimizing head prior with best response at most $C_k$ for every $p$ and every policy. Use this same prior for every realized $s$, apply the coupling, and average any private randomization of $s$. This proves the upper half of (H1). A prior-average upper bound implies an individual preliminary order attaining an upper obstruction against any fixed algorithm.

For the lower half, draw a reduced parameter-policy pair from a maximizing mixture, draw $s\sim\operatorname{Bin}(n,p)$, and request a uniform $s$-subset. Each particular subset has exactly the probability prescribed by independent Bernoulli($p$) sampling. Lifting the reduced policy therefore preserves its payoff against every restricted head order with zero error. Embedding the $k$-head family in the $(k+1)$-head family and then letting $n$ grow in (H1) gives $C_{k+1}\le C_k$. Finally $\alpha_n\ge C_n\ge\inf_k C_k$, whereas for each fixed $k$, $\alpha_n\le C_k+\binom{k}{2}/n$ for all $n\ge k$. Taking the limit superior and then the infimum over $k$ proves (H2). $\square$

## 13. An exact upper certificate on eight ranks

For an explicit prior with integer numerators $q_\sigma$ and common denominator $Q$, an active world is $(\sigma,T)$ with $T\subseteq\{2,\ldots,k\}$. Rank 1 is unsampled in every active world. Its unnormalized mass is
\[
q_\sigma p^{|T|}(1-p)^{k-|T|}.
\tag{U1}
\]
Delete $T$ from the head and truncate the online sequence after rank 1. At a state consisting of compatible worlds, the number of rejected arrivals, and the remaining query budget, waiting partitions by the next insertion observation. On each observation branch choose the larger of the mass won by acceptance and the continuation after rejection. Sum over observation branches. Querying, if available, partitions by the current reply and sums the branch continuations with no query left. Take the maximum of waiting and querying. Empty states have value zero.

Induction on remaining arrivals and query budget proves that this acyclic sum/max recurrence gives the exact best response, including every adaptive query time. In particular, querying happens before a new arrival, or in a successor reached only after rejection. The recurrence never queries about a candidate and then accepts that rejected candidate. Every leaf is a nonnegative linear function of the world masses, so the root is coordinatewise monotone and positively homogeneous in the vector
\[
f_h(p)=p^h(1-p)^{k-h},\quad 0\le h\le k-1.
\]

To certify a continuum of $p$, first partition $[0,1]$ at $j/k$. The only interior turning point of $f_h$ is $h/k$, so each function is monotone on each initial interval and every bisected subinterval. On a subinterval $[j/D,(j+1)/D]$ with $D=k2^d$, set
\[
M_h=\max\{j^h(D-j)^{k-h},\ (j+1)^h(D-j-1)^{k-h}\}.
\tag{U2}
\]
Then $f_h(p)\le M_h/D^k$. Evaluate the integer recurrence with the weights $M_h$. Its output divided by $QD^k$ bounds every policy throughout the entire interval. The coordinatewise envelope need not itself be a probability law: monotonicity of the unnormalized payoff recurrence is the reason this substitution is valid. Every comparison with the target uses integer cross multiplication. Intervals are bisected when the envelope is insufficient; exact rational adjacency checks verify that the accepted leaves cover $[0,1]$ without gaps.

For $k=8$, the prior listed in Appendix A has 68 positive numerators summing to $Q=10^9$. The recurrence contains 8,704 active worlds and 630 states. The supplied exact certificate uses 741 intervals with maximum subdivision depth 11 and proves
\[
\max_{p\in[0,1]}\max_{\text{legal policies}} R(q,p)\le149/400.
\tag{U3}
\]
Apply (H1) to this particular prior to obtain Theorem B. The computation proposes no equality for $C_8$ and no restriction of arbitrary adversarial permutations to these 68 orders. Finding one valid hard prior is sufficient for the upper bound. The code, prior, and complete interval list are supplied with the manuscript.

The same method gives a retained seven-rank certificate: 37 positive heads, 2,368 active worlds, 310 states, and 442 covering intervals establish $C_7\le747/2000=0.3735$. This implies the finite bound $0.3735+21/n$ for $n\ge7$.

## 14. Relation to prior work and limits of the conclusions

Soto and Valdevenito [SV26] introduce the count-query model with the present sampling and offline-order timing. Their Algorithm 2 gives the $-p\log p$ benchmark; their Section 2.5.2 conjectures the value $1/e$ for unrestricted SBOffAO1. They prove the corresponding upper bound when all arrivals below the sample maximum are hidden, and explicitly identify information from those arrivals as an obstacle in the full model. Theorem A shows that this information necessarily has positive worst-case value. It does not contradict their restricted theorem. Their immediate-query upper bound of 0.3787 also remains consistent with the new lower result. The problem source was checked through its indexed mirror text, including the ordinal assumptions, sampling and query definitions, and the relevant one-query section; official PDF byte identity was not verified.

The preceding manuscript [H] already proves (H1)--(H2), the two-sided enclosures
\[
0.3903568\le C_4\le0.3903573,\quad
0.3785752\le C_5\le0.3785758,\quad
0.3744319\le C_6\le0.3744340,
\]
and the exact six-support value and stability result described in Appendix B. Those statements and their original complete proofs are retained in the accompanying exact snapshot. Neither the hierarchy nor those earlier constants are counted as new here. At each finite size one may take the minimum of every applicable old and new upper bound; a smaller asymptotic constant need not give the best finite bound when its $\binom{k}{2}/n$ term is larger.

Kaplan, Naori, and Raz [KNR20, KNR25] develop secretary selection with a historical sample. The accessible author version studies an adversarial order chosen after the sample and benchmarks expected reward against the online portion's maximum, without this count oracle. Correa et al. [CCFOT] study independent sampling with an order fixed in advance; their target is the best unsampled item. Their last-zero and conflict-graph approach supplies a methodological neighbor for consistency constraints across observations. These changes in adversary timing, benchmark, and information prevent a direct substitution of their ratios into the present model. The new contribution is the geometric-gap covariance obstruction for a fixed preliminary order with one count query, not the general use of samples or finite minimax.

Buchbinder, Jain, and Singh [BJS] develop the linear-programming approach to secretary algorithms and dual upper bounds. Finite policy optimization and searching for hard distributions are established tools. Here numerical optimization only discovers the rational upper prior; the upper claim is checked independently by integer arithmetic. The lower claim uses analytic lemmas and a separate rational-inequality checker. The latter verifies constants, not the correctness of the probability model or the minimax argument.

The lower improvement is strict but deliberately small. This paper does not determine the optimal value, the sharp improvement for any fixed $p$, an efficient algorithm for the mixture weights, or the best possible finite-head prior. It requires observation of arrivals below the sample maximum. It gives no result for an adversary that learns the sample before choosing the order, an oracle that certifies the current candidate before rejection, or a benchmark that removes sampled items. Claims of novelty are limited to the retrieved problem source, the stated adjacent literature, and the preserved preceding manuscript.

## 15. Reproducibility

From this manuscript's directory, the two principal exact checks are:

```sh
python -I -S -B ../code/verify_strict_gap_constants.py --out ../certificates/strict_gap_replay.json
python -I -S -B ../code/verify_upper_certificate.py --prior ../certificates/upper_k8_prior.json --target 149/400 --out ../certificates/upper_k8_replay.json
```

Both programs use only the Python standard library. The first verifies the rational bounds for $e$, the covariance-error inequality, and the finite-size baseline bound. The second regenerates the information graph from the displayed prior and covers the full parameter interval by exact integer comparisons. A floating-point optimizer is not imported by either check. The written lemmas specify the interpretation and scope of these computations.


## Appendix A. The eight-rank rational prior

Every displayed head is followed by the common tail $9,10,\ldots,n$. Each weight is divided by $10^9$. The table gives the complete positive support.

| Head | Integer weight | Head | Integer weight |
|---|---:|---|---:|
| 18765432 | 40800904 | 21876543 | 26365041 |
| 31876542 | 4576381 | 32187654 | 19701521 |
| 41876532 | 8033363 | 43187652 | 16792972 |
| 43218765 | 28002551 | 51876432 | 5118849 |
| 52187643 | 413923 | 53187642 | 1875956 |
| 54187632 | 5638500 | 54318762 | 10524571 |
| 54321876 | 18961715 | 61875432 | 8802609 |
| 62187543 | 7372009 | 64318752 | 2308638 |
| 65187432 | 4454987 | 65418732 | 10426268 |
| 65431872 | 18630657 | 65432187 | 25260678 |
| 71865432 | 33831979 | 72186543 | 21102915 |
| 73218654 | 13013195 | 74321865 | 6087141 |
| 75321864 | 60327 | 75432186 | 4279901 |
| 76185432 | 693620 | 76218543 | 5089362 |
| 76321854 | 192994 | 76521843 | 5195556 |
| 76532184 | 216454 | 76541832 | 11554378 |
| 76543182 | 23592201 | 76543218 | 33019867 |
| 81765432 | 218457 | 82176543 | 3358351 |
| 83176542 | 9970854 | 83217654 | 11702864 |
| 84176532 | 121921 | 84317652 | 6431964 |
| 84321765 | 12476512 | 85176432 | 7440865 |
| 86175432 | 32501740 | 86217543 | 13370782 |
| 86321754 | 3097664 | 86521743 | 1002067 |
| 86541732 | 777637 | 86543172 | 10535684 |
| 86543217 | 11537751 | 87165432 | 26119130 |
| 87216543 | 18211278 | 87316542 | 478402 |
| 87321654 | 12820280 | 87432165 | 824911 |
| 87516432 | 4674859 | 87543162 | 4352263 |
| 87543216 | 4352263 | 87615432 | 33324530 |
| 87621543 | 20750953 | 87632154 | 9475019 |
| 87643215 | 4325054 | 87651432 | 45951385 |
| 87652143 | 31533248 | 87653214 | 13191641 |
| 87654132 | 47488908 | 87654213 | 14573651 |
| 87654312 | 64049935 | 87654321 | 96965194 |

## Appendix B. Preserved historical six-support conclusions

For the heads $1432,2143,4132,4213,4312,4321$, followed by the common tail $5,6,\ldots,n$, the preceding manuscript [H] proves that
\[
q_*=(4,2,2,1,3,4)/16
\]
is the unique minimizing prior in the reduced single-query subgame. Its exact value is $C_*=A(p_*)$, where
\[
A(p)=\frac{4+15p-28p^2+11p^3-2p^4}{16},\qquad
8p_*^3-33p_*^2+56p_*-15=0,
\]
and $p_*$ is the unique root in $(0,1)$. Thus $C_*\approx0.39204985783479\lt 7841/20000$. Under this prior the exact best response at a parameter $p$ is the maximum of $A(p)$ and $3(1-p^2)^2/8$. The finite-family value is at least $C_*$ and at most $C_*+6/n$. These are conclusions for the six specified orders, not lower bounds against all permutations.

The initial, weaker prior $(2,1,2,1,2,3)/11$ and its bound $14845259/37748736$ remain part of the preserved historical argument. They are superseded for the present upper-bound comparison by the full six-rank result $C_6\le0.3744340$.

For completeness, the prior's quantitative stability statement in [H] is also retained. With the explicitly displayed invertible dual-policy matrix $M=M(p_*)$, strictly positive dual weights $\lambda_i$, and $\lambda_{\min}=\min_i\lambda_i$, every prior satisfying $F(q)\le C_*+\eta$ obeys
\[
\|q-q_*\|_\infty\le
\|M^{-1}\|_{\infty\to\infty}
\max\left\{1,\frac{1-\lambda_{\min}}{\lambda_{\min}}\right\}\eta.
\]
The reverse estimate is $F(q)-C_*\le\|q-q_*\|_{\rm TV}$. The matrices, legal policy witnesses, proofs, and original exact-verifier references are in the accompanying unchanged manuscript, Section 5. No new uniqueness or stability result is claimed here.

## References

[SV26] José A. Soto and Felipe Valdevenito. *Secretary Problems with Interactive Ordinal Queries*. arXiv:2609.19016v1. [Canonical record](https://arxiv.org/abs/2609.19016). Relevant text: ordinal assumptions in §2; §§2.1--2.2; Algorithm 2; §2.5.2. [Retrieved mirror](https://borowiecki.dev/pdf/2609.19016). Preprint; no refereed venue is asserted.

[H] *Full permutation hierarchies for one-query secretary selection*. [Earlier manuscript](paper.en.md). Its original four-, five-, and six-rank certificates remain associated with that manuscript.

[KNR20] Haim Kaplan, David Naori, and Danny Raz. *Competitive Analysis with a Sample and the Secretary Problem*. Proceedings of SODA 2020, 2082--2095. [doi:10.1137/1.9781611975994.128](https://doi.org/10.1137/1.9781611975994.128). Detailed model comparison uses the accessible [2019 author version](https://arxiv.org/pdf/1907.05350); no byte equivalence with the published version is asserted.

[KNR25] Haim Kaplan, David Naori, and Danny Raz. *Competitive Analysis with a Sample and the Secretary Problem*. SIAM Journal on Computing 54(6), 1489--1513, 2025. [doi:10.1137/24M1650223](https://doi.org/10.1137/24M1650223). Publisher metadata and abstract checked; this is the same work line as [KNR20], not an independent additional result used here.

[CCFOT] José Correa, Andrés Cristi, Laurent Feuilloley, Tim Oosterwijk, and Alexandros Tsigonias-Dimitriadis. *The Secretary Problem with Independent Sampling*. Management Science 71(4), 2778--2801, 2025; online 2024. [doi:10.1287/mnsc.2021.01580](https://doi.org/10.1287/mnsc.2021.01580). Comparison uses the author-hosted publisher-formatted article, particularly §§2, 3.2, and 5. Conference version: SODA 2021, [doi:10.1137/1.9781611976465.122](https://doi.org/10.1137/1.9781611976465.122).

[BJS] Niv Buchbinder, Kamal Jain, and Mohit Singh. *Secretary Problems via Linear Programming*. Mathematics of Operations Research 39(1), 190--206, 2014. [doi:10.1287/moor.2013.0604](https://doi.org/10.1287/moor.2013.0604). The earlier full author manuscript is from IPCO 2010.
