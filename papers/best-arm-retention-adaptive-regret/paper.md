# Output constraints and exact instance frontiers in best-arm retention

27 November 2026

## Abstract

An adaptive algorithm samples independent bounded reward streams and retains a nonempty list whose expected loss is at most $r$. Its cost is cumulative regret before stopping. We study how the discarded count $D$, with $\mathbb E D\ge k$ and $\mathbb E D^2\le u\mathbb E D$, interacts with sampling time. For $\varepsilon=nr/k\in(0,1)$, the uniform minimax regret is
$$
\Theta\!\left((1-\varepsilon)\min\left\{
\frac{k}{\varepsilon^2},\frac{k}{\varepsilon}\sqrt{\frac n u}
\right\}\right),
\tag{1}
$$
while the optimal mean sample count remains $\Theta((1-\varepsilon)k/\varepsilon^2)$. We also characterize, up to universal constants in a stated feasible region, the joint effect of a deterministic pull deadline and a second moment of stopping time. A relative change-of-measure argument preserves arbitrarily rare activity in these lower bounds.

At each fixed interior Bernoulli instance with a unique best arm, let $d_i=\operatorname{kl}(\mu_i,\mu_*)$ and let $C_k$ be the sum of the $k$ smallest ratios $(\mu_* -\mu_i)/d_i$. The exact minimum leading regret constant is $C_k$ across all the output-moment classes. Attaining it requires superlogarithmic sampling, but any prescribed arbitrarily slow diverging overhead is sufficient; one family also attains the preceding uniform resource orders. At a finite expected sample coefficient, the excess regret constant is of order the reciprocal coefficient. More precisely, a finite convex program gives the exact pointwise regret frontier. Its variables condition sample allocation on the entire output set, and its information constraints reduce to binary comparisons with a shared best-arm anchor. The lower bound applies to arbitrary adaptive output rules; a uniformly valid construction attains every feasible design, and one policy independent of the unknown means attains the exact frontier at every fixed feasible instance, including the budget boundary. For three symmetric arms, this yields an exact, strictly decreasing affine dependence of the minimum sample coefficient on $u$, although the unlimited-time regret constant is independent of $u$.

On a deterministic spike family, two discrete convex envelopes give an additional exact finite-risk frontier with a four-state optimal policy and an $O(n)$ exact arithmetic algorithm. The stochastic minimax classification includes all accuracy endpoints and refutes the proposed uniform adaptive-regret order for hard-output retention. All pointwise limits keep the instance and dimension fixed. The finite-coefficient optimum is a pointwise value and does not impose a deterministic logarithmic deadline.

## 1. The question and the contribution

Keeping several promising choices can require much less information than identifying a single winner. A sampling procedure can nevertheless be expensive when its observations come from arms that are inferior to an unseen arm. These are different requirements: a retained set can be accurate even when the path used to produce it has accumulated large global regret.

Chen, He and Zhang [1] studied this distinction and proposed a uniform regret order $k^2/(nr)$ in Conjecture 17. Their upper bound differs by the factor $1+\sqrt{m/k}$; they suggested that an adaptive stopping rule might remove the gap. Their pure-exploration budget also gives a regret bound because each pull costs at most one. The first result below is a matching lower bound for the better of those two bounds, including fully adaptive stopping. The upper-bound ideas remain attributed to [1]; their bandit primitive is due to Lattimore and György [2].

The proof must do more than apply a fixed-horizon regret lower bound at a presumed sample size. An admissible algorithm may stop at different times on different instances. We instead force effort on one common reference instance, then transfer a bounded statistic of its stopped record. The quantifier over algorithms is preserved throughout. Sections 7–11 extend the result to every accuracy level and isolate the effect of averaging the output cardinality. Sections 13–15 then give the output-dispersion continuum, the joint deadline and squared-duration frontier, and the exact moment-constrained search solution. The intermediate lower bounds hold over all adaptive policies, rather than only the family of randomized policies used to attain them. Section 16 gives exact fixed-instance regret constants, the necessary and sufficient sampling overhead, and a simultaneous global guarantee. Section 17 characterizes the entire finite logarithmic-budget frontier by output-conditioned information and shows a strict noisy sampling benefit from output dispersion. Section 18 constructs one mean-agnostic family attaining the entire finite-budget frontier pointwise. Section 19 compares the results with existing regret–identification, subset-selection, and running-time tradeoffs.

The main distinction is between two questions. Uniform minimax bounds protect against the hardest instance at a given risk level. Instance bounds instead keep the means fixed while the risk tends to zero, so the information available in those particular gaps determines the leading constants. Output randomization improves the uniform regret order and can reduce the minimum finite sample coefficient, even though the unlimited-time instance regret constant stays the same.

| Question | Result | Proof location |
| --- | --- | --- |
| Does adaptive stopping validate the proposed uniform hard-output rate? | Theorems 1–2 give the matching obstruction and all accuracy endpoints. | Sections 2–11 |
| What output and duration resources are necessary for low worst-case regret? | Theorems 4–5 give matched orders and simultaneous witnesses. | Sections 13–14 |
| Can a finite deterministic search model be solved exactly? | Theorem 6 gives a four-state optimum and an exact arithmetic algorithm. | Section 15 |
| What is the minimum regret constant at a fixed noisy instance? | Theorem 7 gives the constant, its equality restrictions, and arbitrarily slow sufficient overhead. | Section 16; Appendices A–C |
| What happens when the logarithmic sample coefficient is finite? | Theorems 8–9 give the approach rate and the exact value; Proposition 6 reduces the optimization to quadratic size. | Sections 16–17; Appendix D |
| Can one policy learn the unknown means and attain that exact value? | Theorem 10 does so at every fixed feasible instance, including boundary budgets. | Section 18; Appendix E |

The two proof scales are complementary. The uniform lower bounds transfer truncated occupation between nearby instances without discarding rare activity. The exact instance frontier retains the probability and sampling allocation of each entire output event. A dominance argument then replaces all retained-arm observations by one best-arm anchor, and a second dominance argument makes nested deletion sets sufficient. Fresh validation and recovery permit the upper policies to use estimated designs while remaining correct on every bounded-reward instance.

### 1.1 Model and notation

**Definition 1 (Uniformly correct retention).** An instance is a product $\nu=(\nu_1,\ldots,\nu_n)$ of probability laws on $[0,1]$. Each pull of arm $i$ reveals a fresh draw from $\nu_i$; all reward streams are independent. Set

$$
\mu_i=\int x\,\nu_i(dx),\qquad
\mu_\star=\max_i\mu_i.
$$

An algorithm uses internal randomization independent of the reward streams, chooses its next arm from the observed history, and stops at an integer-valued stopping time $\tau\ge0$. Its output $S_\tau$ is measurable with respect to the stopped history and its internal randomization, and contains exactly $m$ arms. It is admissible at accuracy $r$ if it stops almost surely on every instance and

$$
\mathbb E_\nu\!\left[\mu_\star-\max_{i\in S_\tau}\mu_i\right]\le r
\quad\text{for every }\nu.
\tag{2}
$$

Its expected cumulative pseudo-regret is

$$
R_\nu(\mathcal A)=
\mathbb E_\nu\!\left[\sum_{s=1}^{\tau}
(\mu_\star-\mu_{A_s})\right]\in[0,\infty].
\tag{3}
$$

The benchmark in (3) is the best arm among all $n$ arms, even if the algorithm samples only a subset. Define

$$
\mathcal R^\star(n,m,r)
=\inf_{\mathcal A\ \mathrm{admissible}}
\sup_{\nu\in\mathcal P([0,1])^n}R_\nu(\mathcal A).
\tag{4}
$$

No bound on $\mathbb E_\nu\tau$ is imposed. Ties between optimal arms are allowed. All constants below are independent of $n,m,r$. We write

$$
k=n-m,\qquad
\varepsilon=\frac{nr}{k},\qquad
A=\frac{k}{\varepsilon^2},\qquad
B=\frac{\sqrt{nk}}{\varepsilon}.
\tag{5}
$$

The letter $A_s$ denotes the selected arm, whereas the unindexed $A$ in (5) is a numerical scale.

### 1.2 Main theorem

**Theorem 1 (The complete uniform rate).** If $n\ge2$, $1\le m\lt n$, and $0\lt r\le k/(32n)$, then

$$
2^{-18}\min\{A,B\}
\le \mathcal R^\star(n,m,r)
\le 42\min\{A,B\}.
\tag{6}
$$

The lower bound already holds when the supremum is restricted to Bernoulli instances. The upper bound holds for all reward laws on $[0,1]$, and is attained up to the stated constant by a procedure with a deterministic finite number of pulls.

The constants are convenient certificates, not optimal leading constants.

## 2. Information in a truncated adaptive record

Write $\operatorname{kl}(u,v)$ for binary relative entropy, with its usual extended-value conventions. Under $P_0$, all arms have law $\operatorname{Ber}(1/2)$. Under $P_i^a$, arm $i$ has law $\operatorname{Ber}(1/2+a)$ and all other arms retain the reference law.

For an integer $t\ge1$, put $\sigma=\tau\wedge t$. The truncated record contains the actions and rewards up to $\sigma$, the stopping decision by time $t$, and the output set if the algorithm has stopped. It may also include the internal random seed. After stopping, one may pad it with fixed dummy symbols. Let $N_i$ count the pulls of arm $i$ in this record, so that $\sum_iN_i=\sigma$. Denote the record laws by $P_0^t$ and $(P_i^a)^t$.

**Lemma 1 (Finite-record likelihood identity).** For $0\le a\lt 1/2$,

$$
D\!\left(P_0^t\,\middle\|\,(P_i^a)^t\right)
=d(a)\mathbb E_0N_i,\qquad
d(a)=-\frac12\log(1-4a^2).
\tag{7}
$$

For $0\le a\le1/8$,

$$
d(a)\le3a^2.
\tag{8}
$$

**Proof.** Factor the finite-history likelihood into the kernels that select an action, generate its reward, decide whether to stop, and generate the final output. The algorithm uses the same kernels under both instances. Their likelihood factors cancel. A reward factor differs only when arm $i$ is pulled, and its expected log-likelihood ratio under the reference law is $d(a)$. Summing the conditional expectations over at most $t$ rounds proves (7). Equivalently, condition on a common random seed first and integrate afterward. Dummy observations contribute zero. This argument uses a finite chain rule, not an unbounded optional-stopping assertion.

For (8), apply $-\log(1-u)\le u/(1-u)$ at $u=4a^2\le1/16$:

$$
d(a)\le\frac{2a^2}{1-4a^2}
\le\frac{32}{15}a^2\le3a^2.
\qquad\square
$$

We will also use data processing for a measurable event, joint convexity of binary relative entropy, and Pinsker's inequality in the convention

$$
\operatorname{TV}(P,Q)=\sup_E|P(E)-Q(E)|,\qquad
\operatorname{TV}(P,Q)\le\sqrt{D(P\|Q)/2}.
\tag{9}
$$

In particular, $0\le Z\le1$ implies
$|\mathbb E_PZ-\mathbb E_QZ|\le\operatorname{TV}(P,Q)$.
These are standard information inequalities. The applications below only involve finite stopped records.

## 3. Correctness forces a stopping quantile on the flat instance

The reference instance has zero regret on every sample path. It is still informative about how an algorithm is compelled to behave.

**Lemma 2 (A forced median under the flat instance).** For every admissible algorithm in Theorem 1, let

$$
t=\left\lfloor\frac{k}{1024\varepsilon^2}\right\rfloor.
\tag{10}
$$

Then $t\ge1$ and

$$
P_0(\tau>t)>\frac12.
\tag{11}
$$

**Proof.** Since $\varepsilon\le1/32$, the quantity inside the floor is at least $k\ge1$. Use alternatives with gap $a=4\varepsilon\le1/8$. On $P_i^a$, arm $i$ is uniquely optimal. Its deletion produces retained loss exactly $a$; keeping it produces loss zero. Uniform correctness therefore gives

$$
P_i^a(i\notin S_\tau)\le\frac{r}{a}
=\frac{k}{4n}.
\tag{12}
$$

Let $p=P_0(\tau\le t)$ and introduce the truncated events

$$
E_i=\{\tau\le t,\ i\notin S_\tau\},\qquad
q_i=P_0(E_i),\qquad v_i=P_i^a(E_i).
$$

On every stopped path exactly $k$ arms are deleted. Hence

$$
\sum_iq_i=kp,\qquad 0\le v_i\le\frac{k}{4n}.
\tag{13}
$$

Suppose that $p\ge1/2$. Data processing, (7), and joint convexity imply

$$
\begin{aligned}
d(a)\mathbb E_0\sigma
&\ge\sum_{i=1}^n\operatorname{kl}(q_i,v_i)\\
&\ge n\operatorname{kl}
 \left(\frac{kp}{n},\frac1n\sum_{i=1}^nv_i\right)\\
&\ge n\operatorname{kl}
 \left(\frac{k}{2n},\frac{k}{4n}\right).
\end{aligned}
\tag{14}
$$

For the last inequality, the first argument is at least $k/(2n)$ and the second is at most $k/(4n)$. Above the diagonal, binary relative entropy increases in the first argument and decreases in the second. Cases with a zero second argument follow by continuity or give an immediate infinite lower bound.

For $0\lt v\lt q\lt 1$,

$$
\operatorname{kl}(q,v)\ge q\log(q/v)+v-q.
\tag{15}
$$

Indeed, applying $\log z\ge1-1/z$ to the complementary term proves
$(1-q)\log((1-q)/(1-v))\ge v-q$. Thus the final expression in (14) is at least

$$
k\left(\frac{\log2}{2}-\frac14\right)>\frac{k}{12}.
\tag{16}
$$

Here $\log2>2/3$, which follows by differentiating
$\log x-2(x-1)/(x+1)$ on $x>1$. In contrast, (8) and (10) yield

$$
d(a)\mathbb E_0\sigma
\le48\varepsilon^2t
\le\frac{3k}{64}
\lt \frac{k}{12}.
\tag{17}
$$

This contradiction proves (11). $\square$

The argument retains the small deletion probabilities in (12). Replacing all event divergences separately by an unscaled additive total-variation estimate would lose this information. It also proves a probability statement, which is stronger than the expected sample-size estimate needed in a conventional pure-exploration lower bound.

## 4. Transferring forced effort to regret

The gap used to force effort need not be the gap that creates maximal regret.

**Lemma 3 (A bounded-record effort-to-regret inequality).** For any algorithm as in Definition 1, any integer $t\ge1$, and $0\lt b\le1/8$, write $s_t=\mathbb E_0(\tau\wedge t)$. Then

$$
\frac1n\sum_{i=1}^n R_{P_i^b}(\mathcal A)
\ge b\left[
\left(1-\frac1n\right)s_t
-t\sqrt{\frac{d(b)s_t}{2n}}
\right].
\tag{18}
$$

This inequality does not require correctness or finite $\mathbb E\tau$.

**Proof.** Define the bounded record statistic

$$
Z_i=\frac{\sigma-N_i}{t}\in[0,1].
\tag{19}
$$

It is the fraction of the horizon spent on arms other than $i$, before stopping. Under the reference law,

$$
\frac1n\sum_i\mathbb E_0Z_i
=\left(1-\frac1n\right)\frac{s_t}{t}.
\tag{20}
$$

Apply (9) and (7), then average and use Cauchy-Schwarz:

$$
\begin{aligned}
\frac1n\sum_i
\left|\mathbb E_i^bZ_i-\mathbb E_0Z_i\right|
&\le\frac1n\sum_i
\sqrt{\frac{d(b)\mathbb E_0N_i}{2}}\\
&\le\sqrt{\frac{d(b)s_t}{2n}}.
\end{aligned}
\tag{21}
$$

Each $Z_i$ is the same function of the record under the two laws being compared. Different indices may use different functions; this does not affect the separate bounded-statistic inequalities.

On $P_i^b$, every pull other than $i$ incurs pseudo-regret $b$. Nonnegativity permits truncation, giving $R_{P_i^b}\ge bt\,\mathbb E_i^bZ_i$, even when the untruncated expectation is infinite. Combine this with (20)-(21). $\square$

**Proposition 1 (Uniform adaptive lower bound).** Under the assumptions of Theorem 1,

$$
\sup_\nu R_\nu(\mathcal A)\ge2^{-18}\min\{A,B\}
\tag{22}
$$

for every admissible algorithm.

**Proof.** Use $t$ from (10). Lemma 2 gives $s_t/t>1/2$. Choose a second gap

$$
b=\frac1{16}\min\left\{1,\sqrt{\frac nt}\right\}.
\tag{23}
$$

The reference mean in (20) is greater than $1/4$, because $n\ge2$. Moreover, by (8),

$$
\sqrt{\frac{d(b)s_t}{2n}}
\le\sqrt{\frac32}\,b\sqrt{\frac tn}
\le\frac{\sqrt{3/2}}{16}\lt \frac18.
\tag{24}
$$

Thus the average of $\mathbb E_i^bZ_i$ is at least $1/8$, and

$$
\sup_\nu R_\nu(\mathcal A)
\ge\frac{bt}{8}
=\frac1{128}\min\{t,\sqrt{nt}\}.
\tag{25}
$$

For every $x\ge1$, $\lfloor x\rfloor\ge x/2$. Consequently

$$
t\ge\frac{A}{2048},\qquad
\min\{t,\sqrt{nt}\}
\ge2^{-11}\min\{A,\sqrt{nA}\}.
\tag{26}
$$

Since $\sqrt{nA}=B$, (25) proves (22). All the alternatives are Bernoulli laws with means strictly between zero and one. $\square$

Correctness was used only for the gap $4\varepsilon$, to constrain the algorithm on the common reference instance. The regret conclusion concerns the separate gap (23). The algorithm itself is unchanged. This is the step that addresses the source's proposal to improve the rate by varying the stopping time with the instance.

## 5. Matching procedures and complete boundary handling

The following established finite-horizon primitive is the only algorithmic input.

**Known theorem K (Finite-horizon bandit primitive [2]).** On any set of $q\ge2$ arms with rewards in $[0,1]$, for every positive integer $T$, there is an explicit randomized procedure whose expected regret to the best arm in that set is at most $\sqrt{2qT}$. Theorem 11 of [2] provides such a procedure through half-Tsallis mirror descent and its specified loss estimator, with rewards transformed into losses by $1-X$.

The primitive is the cited theorem of Lattimore and György [2].

**Lemma 4 (Uniform-time recommendation).** Run the primitive on a fixed input set $U$, with $|U|\ge2$, for $T\ge1$ rounds and then select one of its played arms using a fresh uniform index in $\{1,\ldots,T\}$. Denote this procedure by $\operatorname{Select}(U,T)$, and its recommendation by $J$. Then

$$
\mathbb E\left[\max_{i\in U}\mu_i-\mu_J\right]
\le\sqrt{\frac{2|U|}{T}},
\tag{27}
$$

while its cumulative regret within $U$ is at most $\sqrt{2|U|T}$. These statements hold conditionally on a random input set selected before the procedure uses fresh observations.

**Proof.** Conditional on the played arms, the expected gap of the recommendation is their average gap. Taking expectations turns it into the primitive's expected regret divided by $T$. A conditioning on the input set preserves independence of all future samples. $\square$

### 5.1 Procedure A: a random candidate pool

Choose a uniform subset $U\subseteq[n]$ of size $q=k+1$, set

$$
T_A=\left\lceil\frac{2q^3}{n^2r^2}\right\rceil,
\tag{28}
$$

and obtain $J=\operatorname{Select}(U,T_A)$. Return
$([n]\setminus U)\cup\{J\}$.

**Proposition 2 (Pure-pool upper bound).** Procedure A returns exactly $m$ arms, satisfies (2), and incurs at most $17A$ expected global regret.

**Proof.** The output has size $n-q+1=m$. Fix any one globally optimal arm $i_\star$. If $i_\star\notin U$, it is retained and the loss is zero. Otherwise $U$ contains an optimal arm, and the conditional bound (27) applies. Therefore

$$
\mathbb E\left[\mu_\star-\max_{i\in S_\tau}\mu_i\right]
\le\frac qn\sqrt{\frac{2q}{T_A}}\le r.
\tag{29}
$$

Every pull has global pseudo-regret at most one. Hence regret is at most $T_A$, irrespective of whether $U$ contains an optimal arm. Since $q\le2k$ and $A\ge1$,

$$
T_A\le\frac{2(2k)^3}{k^2\varepsilon^2}+1
\le17A.
\tag{30}
$$

This is a sample-count bound on global regret, not an assertion that the pool-relative bound applies globally. $\square$

### 5.2 Procedure B: a retained global anchor

Suppose $m\ge2$. Put $q=k+1$, $h=k+2\le n$, and

$$
T_B=\left\lceil
\frac{2q^2h}{(n-1)^2r^2}
\right\rceil.
\tag{31}
$$

1. Run $\operatorname{Select}([n],T_B)$; call its recommendation $I$.
2. Independently conditional on $I$, choose a uniform $q$-subset $U$ of $[n]\setminus\{I\}$.
3. With fresh observations, run $\operatorname{Select}(U\cup\{I\},T_B)$; call its recommendation $J$.
4. If $J\ne I$, delete $U\setminus\{J\}$. If $J=I$, keep any predetermined element of $U$ and delete the other $k$ elements of $U$. Return all arms not deleted.

Both $I$ and $J$ are retained, and the two stages use the same strictly positive integer budget. A smaller first-stage budget can improve constants, but is unnecessary here.

**Proposition 3 (Anchor upper bound).** Procedure B returns exactly $m$ arms, satisfies (2), and incurs less than $42B$ expected global regret.

**Proof.** Each branch deletes exactly $k$ arms. Fix an optimal arm $i_\star$. Loss is possible only when $i_\star\in U$. Conditional on $I$, this probability is zero if $I=i_\star$ and otherwise $q/(n-1)$. Conditional on $I,U$ with $i_\star\in U$, the second pool has optimal mean $\mu_\star$, and $J$ is retained. Thus

$$
\mathbb E\left[\mu_\star-\max_{i\in S_\tau}\mu_i\right]
\le\frac q{n-1}\sqrt{\frac{2h}{T_B}}
\le r.
\tag{32}
$$

The first-stage regret is at most $\sqrt{2nT_B}$. If
$\mu_V=\max_{i\in U\cup\{I\}}\mu_i$, the second-stage global regret is the sum of its pool-relative regret and
$T_B(\mu_\star-\mu_V)$. Because $I$ lies in the pool, (27) applied to the first stage gives

$$
\mathbb E(\mu_\star-\mu_V)
\le\mathbb E(\mu_\star-\mu_I)
\le\sqrt{\frac{2n}{T_B}}.
\tag{33}
$$

Consequently the total expected regret is at most

$$
2\sqrt{2nT_B}+\sqrt{2hT_B}
\le3\sqrt{2nT_B}.
\tag{34}
$$

Using $q\le2k$, $h\le3k$, $n/(n-1)\le2$, and $A\ge1$, we have

$$
T_B\le96A+1\le97A.
\tag{35}
$$

Since $3\sqrt{194}\lt 42$, (34) is less than $42B$. $\square$

The proof includes $m=2$: then $h=n$, and both stages still have positive budgets. It never evaluates a zero-round recommendation.

### 5.3 A single retained arm

**Proposition 4 (The $m=1$ boundary).** If $m=1$, return
$\operatorname{Select}([n],\lceil2n/r^2\rceil)$. Its risk is at most $r$, and its regret is less than $7B$.

**Proof.** Equation (27) gives the risk. Since $r\le1$, the budget is at most $3n/r^2$, so regret is at most $\sqrt6\,n/r$. Here $k=n-1\ge n/2$, and

$$
\frac{n/r}{B}=\left(\frac nk\right)^{3/2}\le2\sqrt2.
$$

Therefore regret is at most $4\sqrt3\,B\lt 7B$. This also covers $n=2$. $\square$

### 5.4 Completing the upper bound

Choose Procedure A when $A\le B$. Otherwise choose Procedure B if $m\ge2$, and Proposition 4 if $m=1$. The parameters needed for this choice are known. Each branch has a deterministic finite budget and risk at most $r$. Propositions 2-4 give the upper bound in (6); Proposition 1 gives the lower bound. This proves Theorem 1.

## 6. Phase transition and consequences

**Corollary 1 (The two regimes).** Within the domain of Theorem 1, the transition is

$$
\varepsilon=\sqrt{k/n},
\qquad\text{equivalently}\qquad
r=(k/n)^{3/2}.
\tag{36}
$$

For $r$ above this transition, the rate is $k^3/(n^2r^2)$. For $r$ below it, the rate is $k^{3/2}/(\sqrt n\,r)$. A regime whose inequalities are incompatible with $r\le k/(32n)$ is simply empty. For example, the first regime can occur in this domain only when $k/n\le1/1024$.

**Proof.** The inequality $A\le B$ is equivalent to
$\varepsilon\ge\sqrt{k/n}$. Substitute (5). The last assertion follows by requiring simultaneously $\sqrt{k/n}\le1/32$. $\square$

**Corollary 2 (Failure of the proposed uniform order).** The ratio of the hard-output order $\min\{A,B\}$ in (6) to $k^2/(nr)=k/\varepsilon$ is

$$
\min\left\{\frac1\varepsilon,\sqrt{\frac nk}\right\}.
\tag{37}
$$

It is unbounded over the domain. For every integer $L\ge32$, the following three families are admissible:

| Parameters, always $k=1$ | Correct minimax order | Proposed order |
|---|---:|---:|
| $n=L^4,\ r=L^{-5}$ | $L^2$ | $L$ |
| $n=L^2,\ r=L^{-3}$ | $L^2$ | $L$ |
| $n=L^2,\ r=L^{-4}$ | $L^3$ | $L^2$ |

The first and third families are on opposite sides of the transition, and the middle family lies on it.

**Proof.** Divide the two scales in (5) by $k/\varepsilon$ and substitute the displayed parameters. Their $\varepsilon$ values are $L^{-1},L^{-1},L^{-2}$, respectively. $\square$

This refutes a uniform statement with absolute constants in $n,m,r$. If $n,m$ are fixed first and hidden constants are allowed to depend arbitrarily on them, the $1/r$ exponent as $r\downarrow0$ is unchanged. The distinction is necessary when interpreting the conjecture.

**Corollary 3 (Adaptive stopping and deterministic budgets).** Under the small-risk assumptions of Theorem 1, let $\mathcal R^\star_{\rm det}$ be (4) restricted to algorithms with a deterministic number of pulls. Then

$$
2^{-18}\min\{A,B\}
\le\mathcal R^\star
\le\mathcal R^\star_{\rm det}
\le42\min\{A,B\}.
\tag{38}
$$

Thus adaptive stopping cannot improve this worst-case order. This does not exclude instance-dependent savings.

**Proof.** The restricted infimum is larger. All upper-bound procedures above have deterministic budgets. $\square$

**Corollary 4 (Optimal order of the null median).** Under the small-risk assumptions of Theorem 1, let $M_0(\mathcal A)$ be the smallest integer $t\ge0$ with $P_0(\tau\le t)\ge1/2$. Among uniformly $r$-correct algorithms,

$$
\inf_{\mathcal A}M_0(\mathcal A)=\Theta(A).
\tag{39}
$$

**Proof.** Lemma 2 and (26) lower-bound every such median by $A/2048$. Procedure A stops deterministically by $17A$, which proves the upper bound. Almost sure stopping ensures a finite median for every admissible algorithm. $\square$

## 7. Pathwise and expected output budgets

The original problem constrains the number returned on each run. A distinct relaxation constrains that number only in expectation. These are constraints on the **output set**, not on the algorithm's working memory.

**Definition 2 (Expected-cardinality retention).** Keep the reward model, internal randomization, measurability, almost surely finite stopping, expected-loss requirement and global regret of Definition 1. Replace the requirement $|S_\tau|=m$ by

$$
1\le |S_\tau|\le n\quad\text{almost surely},\qquad
\mathbb E_\nu |S_\tau|\le m\quad\text{for every }\nu.
\tag{40}
$$

Call these the hard and expected-cardinality classes, respectively. Write their regret minimax values as $\mathcal R_h^\star$ and $\mathcal R_e^\star$. Thus $\mathcal R_h^\star$ is exactly (4). Define their sample minimax values by

$$
\mathcal T_j^\star(n,m,r)
=\inf_{\mathcal A\text{ admissible in class }j}
  \sup_\nu\mathbb E_\nu\tau,
\qquad j\in\{h,e\}.
\tag{41}
$$

The infimum of an empty class is $+\infty$. All endpoint and attainment statements use the non-strict loss requirement $\le r$ of Definition 1. Sample cost and regret are separate objectives; an assertion about one does not automatically bound the other. The upper witnesses below will attain both stated orders simultaneously.

Random-sized subset selection and its expected output size are established topics [8]-[9]. Definition 2 isolates a different minimax question: the size bound and loss bound both hold uniformly on every reward instance, and the objective charges global cumulative regret. Multiple-answer pure-exploration formulations [10] and earlier simple-versus-cumulative regret comparisons [11] provide related context without giving the result below.

**Theorem 2 (Complete accuracy and output-budget classification).** Let $n\ge2$, $1\le m\lt n$, $k=n-m$, and $r\ge0$. If $0\lt r\lt k/n$, set

$$
\varepsilon=\frac{nr}{k},\quad
\eta=1-\varepsilon,\quad
A=\frac{k}{\varepsilon^2},\quad
B=\frac{\sqrt{nk}}{\varepsilon},\quad
Q=\min\{A,B\},\quad D=\frac{k}{\varepsilon}.
\tag{42}
$$

Then

$$
2^{-18}\eta Q\le\mathcal R_h^\star\le2^{15}\eta Q,
\qquad
2^{-9}\eta D\le\mathcal R_e^\star\le2^9\eta D,
\tag{43}
$$

and

$$
2^{-10}\eta A
\le\mathcal T_e^\star
\le\mathcal T_h^\star
\le2^{15}\eta A.
\tag{44}
$$

For each output-budget class a single algorithm satisfies its regret upper bound in (43) and the sample upper bound in (44). All constants are independent of $n,m,r$. When $r\ge k/n$, all four minimax values are zero. When $r=0$, both admissible classes are empty, so all four values are $+\infty$.

The small-risk hard upper bound in Theorem 1 has a deterministic budget. The full-range witnesses in Theorem 2 may randomize between sampling and taking no samples; the hard witness still returns exactly $m$ arms on every run. This distinction is needed near the zero-cost threshold.

## 8. Expected-cardinality retention at small risk

### 8.1 The inherited lower bound survives averaging the output size

**Lemma 5 (Expected-cardinality regret lower bound).** Suppose $0\lt \varepsilon\le1/32$. Every expected-cardinality admissible algorithm has

$$
\sup_\nu R_\nu(\mathcal A)\ge\frac{k}{288\varepsilon}.
\tag{45}
$$

**Proof.** Put $a=2\varepsilon\le1/16$. Fix an arm $i$. Let $H_i$ have mean $1/2+a$ on $i$ and mean $1/2$ elsewhere, using Bernoulli rewards. For $j\ne i$, let $H_{ij}$ additionally raise arm $j$ to mean $1/2+2a$. At $H_i$, deleting $i$ has loss exactly $a$. At $H_{ij}$, deleting $j$ has loss at least $a$. Hence

$$
P_{H_i}(i\notin S_\tau)\le\frac{k}{2n},
\qquad
P_{H_{ij}}(j\notin S_\tau)\le\frac{k}{2n}.
\tag{46}
$$

By (40), the expected number deleted at $H_i$ is at least $k$. Therefore

$$
\sum_{j\ne i}P_{H_i}(j\notin S_\tau)
\ge k-\frac{k}{2n}
>\frac{k(n-1)}n.
\tag{47}
$$

Almost sure stopping and monotone convergence of the finitely many event probabilities give a finite integer $t\ge1$ such that the left side remains at least $k(n-1)/n$ after intersecting every event with $\{\tau\le t\}$. Write these truncated probabilities as $q_j$ under $H_i$ and $v_j$ under $H_{ij}$. Their averages satisfy $\bar q\ge k/n$ and $\bar v\le k/(2n)$.

The finite-record proof of Lemma 1 applies to a change in arm $j$ while all other reward laws, including the raised law at $i$, stay fixed. Thus

$$
\begin{aligned}
12a^2\sum_{j\ne i}\mathbb E_{H_i}N_j(\tau\wedge t)
&\ge\sum_{j\ne i}\operatorname{kl}(q_j,v_j)\\
&\ge(n-1)\operatorname{kl}\!\left(\frac kn,\frac{k}{2n}\right)\\
&>\frac{k}{12}.
\end{aligned}
\tag{48}
$$

Here $d(2a)\le12a^2$, joint convexity and monotonicity give the second line, and (15) with $\log2>2/3$, together with $(n-1)/n\ge1/2$, gives the last line. At $H_i$, each pull of a different arm costs exactly $a$. Nonnegativity of the full regret therefore gives $12aR_{H_i}\ge k/12$, proving (45). The conclusion also holds if this regret is infinite. No finite expected stopping time was used. In fact the bound holds at every one of the instances $H_i$. $\square$

This lower-bound architecture is closely related to the source's proof: Theorem 11 and Lemma 12 of [1] aggregate retention probabilities, and §4.2.2 turns suboptimal pulls into regret. Replacing equality of expected output size by an upper bound preserves that direction. Lemma 5 supplies a finite-record presentation and constants for the explicitly relaxed class; it is not claimed as a new change-of-measure principle.

**Lemma 6 (Mean sample lower bound for both classes).** If $0\lt \varepsilon\le1/32$, every expected-cardinality admissible algorithm satisfies

$$
\mathbb E_0\tau\ge\frac{A}{576}
\tag{49}
$$

on the flat Bernoulli instance. The same holds for the hard class.

**Proof.** The null expected number deleted is at least $k$. Use single-raised-arm alternatives with gap $a=4\varepsilon$, so their deletion probabilities are at most $k/(4n)$. Since the null algorithm stops almost surely, choose finite $t$ with
$\sum_iP_0(\tau\le t,\ i\notin S_\tau)\ge k/2$.
Exactly the data-processing and convexity calculation in Lemma 2 gives
$48\varepsilon^2\mathbb E_0(\tau\wedge t)>k/12$.
Since $\tau\wedge t\le\tau$, (49) follows, including when the latter expectation is infinite. Hard output is a special case of (40). This argument bounds a mean; it does not force a stopping median in the relaxed class. $\square$

### 8.2 A size-randomized upper witness

**Proposition 5 (Joint expected-cardinality upper witness).** If $0\lt \varepsilon\le1/32$, there is an admissible procedure with

$$
\mathbb E_\nu|S_\tau|=m,\qquad
R_\nu\lt 10D,\qquad
\mathbb E_\nu\tau\le24A
\quad\text{for every }\nu.
\tag{50}
$$

If $k\le(n-1)/2$, its lower stopping median is zero on every instance.

**Proof.** Set

$$
\theta=\frac{k}{n-1},\qquad
T=\left\lceil\frac{2n\theta^2}{r^2}\right\rceil.
\tag{51}
$$

Use an independent coin. With probability $1-\theta$, take no samples and return all $n$ arms. With probability $\theta$, run $\operatorname{Select}([n],T)$ and return only its recommendation. The expected size is $n-\theta(n-1)=m$, independently of the instance. The expected retained gap is at most
$\theta\sqrt{2n/T}\le r$.

Because $r/\theta=\varepsilon(n-1)/n\le1/32$, the quantity inside the ceiling is at least $2n\cdot32^2\ge4096$. In particular, for that quantity $x$ we have $\lceil x\rceil\le3x/2$, and
$T\le3n\theta^2/r^2$. Hence

$$
\begin{aligned}
R_\nu&\le\theta\sqrt{2nT}
\le\sqrt6\frac{n\theta^2}{r}
=\sqrt6\left(\frac{n}{n-1}\right)^2D\lt 10D,\\
\mathbb E_\nu\tau&=\theta T
\le3\left(\frac{n}{n-1}\right)^3A\le24A.
\end{aligned}
\tag{52}
$$

Finally, $P_\nu(\tau=0)=1-\theta\ge1/2$ under the stated condition. The lower median is therefore zero. This procedure violates a pathwise $m$-output bound when its first branch returns all arms; it is used only in the expected-cardinality class. $\square$

## 9. Null-path counting and an exact search calibration

This section uses a second, simpler reference family. Let $Q_0$ have deterministic reward zero on every arm. Let $Q_i$ have deterministic reward one on arm $i$ and zero elsewhere. These are degenerate Bernoulli instances. They are distinct from the flat mean-$1/2$ reference denoted by $P_0$ above. Regret that charges unsuccessful searches has an established search-game interpretation [12]; the calculation below is a list-output and risk-budget calibration, not a new search paradigm.

**Lemma 7 (Null-path counting).** For any algorithm correct at risk $r$ on $Q_0,Q_1,\ldots,Q_n$, with either output budget, let $V$ count distinct queried arms on its $Q_0$ path and let $Z$ count queried arms excluded from the output on that path. Then

$$
\mathbb E_{Q_0}Z\ge k-nr,
\qquad
\frac1n\sum_{i=1}^nR_{Q_i}\ge
\mathbb E_{Q_0}g_n(V),
\quad
g_n(v)=v-\frac{v(v+1)}{2n}.
\tag{53}
$$

Consequently, writing $x_+=\max(x,0)$ and
$c_{n,k}=1-(k+1)/(2n)$,

$$
\begin{aligned}
\sup_\nu R_\nu&\ge c_{n,k}(k-nr)_+ &&\text{in the hard class},\\
\sup_\nu R_\nu&\ge\tfrac12(k-nr)_+ &&\text{in the expected-cardinality class},\\
\sup_\nu\mathbb E_\nu\tau&\ge(k-nr)_+ &&\text{in either class}.
\end{aligned}
\tag{54}
$$

**Proof.** Couple all $n+1$ runs using the same internal random seed. Rewards on these instances are deterministic. On a common probability-one set of seeds all runs stop. If arm $i$ is never queried on the null path, its $Q_i$ path has exactly the same observations, decisions and output. Therefore

$$
P_{Q_0}(i\notin S_\tau,\ i\text{ never queried})
\le P_{Q_i}(i\notin S_\tau)\le r.
\tag{55}
$$

The null expected number excluded is at least $k$. Subtract (55) and sum over $i$ to obtain $\mathbb E_{Q_0}Z\ge k-nr$. Also $\tau\ge V\ge Z$, proving the sample bound.

For a fixed seed, order the $V$ distinct queried arms by their first appearance on the null path. If $i$ is the $j$-th such arm, the coupled $Q_i$ path agrees until the first query of $i$. At least $j-1$ other-arm pulls have occurred, each costing one. If $i$ is not queried, the whole null path is reproduced and costs at least $V$. Thus the sum of the $n$ coupled regrets is at least

$$
\sum_{j=1}^{V}(j-1)+(n-V)V
=nV-\frac{V(V+1)}2.
\tag{56}
$$

Integrate and divide by $n$. Repeated pulls and later actions after a hit can only add nonnegative regret, so this reasoning allows arbitrary policies and infinite expected costs.

For each integer $0\le v\le n$,

$$
g_n(v)\ge c_{n,k}\min(v,k).
\tag{57}
$$

For $v\le k$, divide by $v>0$ and use
$1-(v+1)/(2n)\ge c_{n,k}$; $v=0$ is immediate. For $v\ge k$, use
$g_n(v+1)-g_n(v)=1-(v+1)/n\ge0$ on the relevant integer interval. In the hard class $Z\le\min(V,k)$, so (57) yields the first regret bound in (54). For the expected-cardinality class, nonempty output gives $Z\le\min(V,n-1)$. Apply (57) with $k=n-1$ to get $g_n(V)\ge Z/2$. Nonnegativity supplies the positive parts. $\square$

The following theorem gives exact constants on this reference family. It is a calibration of the boundary argument, not a replacement of the full reward model by a finite test set. The single-object, equal-cost endpoint $(n-1)/2$ at $m=1,r=0$ is classical; it follows, for example, from Lemma 15 of [12]. The calculation here adds explicit list-output budgets, allowed retained loss, the null instance and a simultaneous worst-case sample guarantee.

**Theorem 3 (Exact joint frontier on the spike family).** Restrict the instance class to
$\mathcal I_n=\{Q_0,Q_1,\ldots,Q_n\}$, and impose each budget and risk requirement on every member of this class. For every $r\ge0$, with $h=(k-nr)_+$,

$$
\mathcal R^\star_{h,\mathcal I_n}=c_{n,k}h,
\quad
\mathcal R^\star_{e,\mathcal I_n}=\frac h2,
\quad
\mathcal T^\star_{h,\mathcal I_n}
=\mathcal T^\star_{e,\mathcal I_n}=h.
\tag{58}
$$

In each budget class a single procedure attains its regret and sample values simultaneously, including $r=0$.

**Proof.** Lemma 7 gives all lower bounds. If $r\ge k/n$, a uniform $m$-subset without samples has loss $k/n$ on each spike and zero on $Q_0$, proving the result. Otherwise let $p=(k-nr)/k$.

First build a hard zero-loss procedure. Query a uniform random ordering without replacement until the first reward one or $k$ queries. On a hit, return an $m$-set containing that arm. Without a hit, return the $m$ unqueried arms. The spike is always retained; at $Q_0$ every output has zero loss. The null duration is $k$, and all other durations are at most $k$. Uniform rank of the spike gives its regret

$$
\frac1n\left[\sum_{j=1}^k(j-1)+(n-k)k\right]
=g_n(k)=c_{n,k}k.
\tag{59}
$$

Run this procedure with probability $p$, and otherwise return a uniform $m$-subset without sampling. Its risk on every spike is exactly $r$; its worst expected duration is $pk=h$, attained at $Q_0$; its worst regret is $pc_{n,k}k=c_{n,k}h$.

For an expected-cardinality zero-loss procedure, with probability $\theta=k/(n-1)$ run the same search with $k'=n-1$ and return its single retained arm. Otherwise return all $n$ arms without sampling. Expected output size is $m$ on every instance, worst expected duration is $k$, and worst regret is $\theta g_n(n-1)=k/2$. Mix this with the no-sample uniform $m$-subset using the same weight $p$. Expected size stays $m$, risk is $r$, worst expected duration is $h$, and worst expected regret is $h/2$. $\square$

For positive $h$, the regret ratio on $\mathcal I_n$ is only
$2-(k+1)/n\lt 2$. Thus deterministic search alone does not account for the unbounded-factor separation in the full stochastic model. Also, exact zero loss is possible on $\mathcal I_n$; the full-model endpoint below is different because it includes mutually absolutely continuous reward laws.

## 10. Proof of the complete accuracy classification

### 10.1 Zero sampling and zero accuracy

For arbitrary $[0,1]$ reward laws, a uniform $m$-subset retains any fixed optimal arm with probability $m/n$. The loss is zero on that event and at most one otherwise. Its expected loss is at most $k/n$, proving that all costs in Theorem 2 are zero for $r\ge k/n$. Lemma 7 gives a strictly positive cost lower bound for every $r\lt k/n$ when the admissible class is nonempty. The threshold observation has close precedents in the PAC discussion of [1]; the matching boundary dependence and the full classification are the claims here.

At $r=0$, suppose a full-model admissible policy exists. On the flat Bernoulli law $P_0$, the expected number excluded is at least $k>0$. Hence some arm $i$ has positive exclusion probability. Almost sure stopping supplies finite $t\ge1$ such that
$P_0(\tau\le t,\ i\notin S_\tau)>0$.
Raise only $i$ to mean $1/2+a$ for any $0\lt a\lt 1/2$. Finite-record absolute continuity, as in Lemma 1, transfers positivity of this event to $P_i^a$. Its loss is exactly $a$, contradicting zero expected retained loss. This works for both budgets. Thus both classes are empty at zero accuracy.

### 10.2 Lower bounds throughout the positive interior

Suppose first that $0\lt \varepsilon\le1/32$. Theorem 1, Lemma 5 and Lemma 6 yield, respectively,
$2^{-18}Q$, $D/288$ and $A/576$ as lower bounds. Since $\eta\le1$, these imply the lower constants in (43)-(44).

For $1/32\lt \varepsilon\lt 1$, observe

$$
Q\le A\lt 1024k,\qquad k-nr=k\eta,
\qquad D\lt 32k.
\tag{60}
$$

Lemma 7 and $c_{n,k}\ge1/2$ give
$\mathcal R_h^\star\ge k\eta/2\ge\eta Q/2048$,
$\mathcal R_e^\star\ge k\eta/2\ge\eta D/64$, and
$\mathcal T_j^\star\ge k\eta\ge\eta A/1024$.
These imply the displayed constants uniformly. Hard policies are a subset of expected-cardinality policies, giving the middle inequality in (44).

### 10.3 Simultaneous upper witnesses

For $0\lt \varepsilon\le1/32$, use the hard algorithm of §5.4. Its regret is at most $42Q$. Its deterministic budget is at most $194A$: Procedure A uses at most $17A$; Procedure B uses $2T_B\le194A$; and the single-arm branch uses at most $3n/r^2\le24A$, since $k=n-1\ge n/2$. In the expected-cardinality class use Proposition 5. Since $\eta\ge31/32$, all required upper constants follow.

For $1/32\lt \varepsilon\lt 1$, put

$$
\varepsilon_0=\frac1{32},\qquad r_0=\frac{k}{32n},
\qquad p=\frac{1-\varepsilon}{1-\varepsilon_0}
=\frac{32\eta}{31}\in(0,1).
\tag{61}
$$

Mix an $r_0$-correct policy with probability $p$ and the no-sample uniform $m$-subset with probability $1-p$, using an independent initial coin. Its risk is at most

$$
pr_0+(1-p)\frac kn=r.
\tag{62}
$$

In the hard class choose specifically Procedure A at $r_0$. Its size is exactly $m$, and both its regret and duration are at most $17\cdot1024k$. Thus after mixing, each expected cost is at most

$$
\frac{557056}{31}k\eta\lt 18000k\eta\lt 2^{15}k\eta.
\tag{63}
$$

Since $Q\ge k$ and $A\ge k$ on $0\lt \varepsilon\lt 1$, the same procedure achieves both required hard bounds. Specifying the pure-pool branch avoids implicitly attributing this budget constant to an arbitrary anchor procedure.

In the expected-cardinality class, use Proposition 5 at $r_0$. Its expected size is $m$, its regret is at most $320k$, and its expected duration is at most $24576k$. The mixture consequently has

$$
R_\nu\le\frac{10240}{31}k\eta\lt 2^9k\eta\le2^9\eta D,
\qquad
\mathbb E_\nu\tau\le\frac{786432}{31}k\eta
\lt 2^{15}k\eta\le2^{15}\eta A.
\tag{64}
$$

Both branches have the same expected size budget, so (40) is preserved on each instance. All sampling branches stop after finite prescribed budgets; their mixtures also stop almost surely. This completes Theorem 2.

## 11. What averaging the output budget changes

**Corollary 5 (Regret separation at the same sample order).** Uniformly on $0\lt r\lt k/n$,

$$
\frac{\mathcal R_h^\star}{\mathcal R_e^\star}
=\Theta\!\left(\min\left\{\frac1\varepsilon,
\sqrt{\frac nk}\right\}\right),
\qquad
\mathcal T_h^\star=\Theta(\mathcal T_e^\star).
\tag{65}
$$

**Proof.** The values are finite and positive in this interval. Divide the upper and lower bounds in Theorem 2; the common factor $\eta$ cancels. The sample assertion follows from (44). $\square$

In particular, for $n=L^2$, $k=1$, $r=L^{-3}$ and $L\ge32$, hard retention has regret order $L^2$, expected-cardinality retention has regret order $L$, and both have sample order $L^2$. The difference comes from the feasible output-budget rule; it is not a faster mean sampling rate.

**Corollary 6 (A mean-versus-median distinction).** In the small-risk domain, every hard-correct algorithm has null stopping median at least $A/2048$. If additionally $k\le(n-1)/2$, an expected-cardinality algorithm simultaneously attains the optimal regret and sample orders and has null stopping median zero.

**Proof.** The hard statement is Corollary 4's pointwise lower bound. Proposition 5 gives the relaxed witness and its zero median. Lemmas 5-6 show its regret and sample upper bounds have the optimal orders. $\square$

The source's proposed order $k^2/(nr)=D$ is therefore correct, up to absolute constants, for the expected-cardinality class at small risk. It fails for the original hard class by an unbounded factor. This comparison does not redefine the source problem: the hard theorem remains a theorem about exactly $m$ returned arms.

The full positive-interior laws can also be written

$$
\begin{aligned}
\mathcal R_h^\star
&=\Theta\!\left[\left(1-\frac{nr}{k}\right)
\min\left\{\frac{k^3}{n^2r^2},\frac{k^{3/2}}{\sqrt n\,r}\right\}\right],\\
\mathcal R_e^\star
&=\Theta\!\left[\left(1-\frac{nr}{k}\right)\frac{k^2}{nr}\right],\\
\mathcal T_h^\star, \mathcal T_e^\star
&=\Theta\!\left[\left(1-\frac{nr}{k}\right)\frac{k^3}{n^2r^2}\right].
\end{aligned}
\tag{66}
$$

The two branches of the hard regret rate meet at $r=(k/n)^{3/2}$, now inside the complete positive interval. As $r\uparrow k/n$, all costs have order $k-nr$, with uniform constants; Theorem 3 gives exact constants for the explicit spike calibration. Exact leading constants for the uniform minimax stochastic rates remain undetermined; Sections 16–17 concern different, fixed-instance asymptotic constants.

**Corollary 7 (Deterministic budgets near the zero-sampling boundary).** For the full hard-budget model and every $0\lt r\lt k/n$, the deterministic-budget minimax regret satisfies $\mathcal R^\star_{\rm det}\ge(n-1)/n$. For fixed $n,m$, the unrestricted hard regret tends to zero as $r\uparrow k/n$. Thus the ratio between these two regret values is unbounded near the boundary, in contrast to their small-risk equivalence in Corollary 3.

**Proof.** A procedure with deterministic budget zero has the same output distribution on all spike instances. Averaging its exclusion probabilities over the $n$ spikes gives $k/n$, so uniform correctness at $r\lt k/n$ rules it out. Every admissible deterministic budget is therefore at least one. Let $p_i$ be the probability of its first action being arm $i$; this distribution is chosen before observations. On $Q_i$, its first-pull expected regret is $1-p_i$. Averaging gives $(n-1)/n$, and subsequent regret is nonnegative. The mixed hard procedure in §10.3 has regret at most $(557056/31)(k-nr)$ for $k/(32n)\lt r\lt k/n$, which tends to zero. Lemma 7 keeps the unrestricted value positive in the interior, so the ratio is well-defined and diverges. $\square$

## 12. Attribution and limits of the stochastic conclusions

The hard-output adaptive lower bound and the all-accuracy comparison in Sections 1–11 establish the two endpoint problems. Sections 13–14 impose genuinely intermediate output or running-time restrictions and prove matching dependence on their budgets. Section 15 resolves the separate exact finite-search problem. Binary relative entropy, data processing, likelihood factorization, online-to-batch recommendation, random candidate pools, and global anchors are established tools. Stopped change of measure is also established; see [5]. The upper-policy mechanisms are inherited from [1–2]. The relative transfer in Lemma 8 is a specific consequence of classical binary information inequalities; its role here is to retain the rare-activation factor in a uniform lower bound.

The stochastic results concern population means and ordinary expected pseudo-regret. Constants in the uniform minimax inequalities are not asserted optimal. The exact finite-risk constants of Theorems 3 and 6 apply only to the explicitly restricted spike family. Sections 16–17 separately identify exact fixed-instance leading constants and a finite expected-sample-coefficient frontier for interior Bernoulli instances with a unique best arm. No high-probability regret or streaming working-memory and pass frontier is claimed. Theorem 5 covers its displayed feasible resource region; it does not settle the exact feasibility boundary for smaller time budgets. The deterministic spike family's feasible zero-risk endpoint must not be confused with zero risk in the full stochastic model, whose admissible class is empty.

The numerical diagnostics accompanying the exact algorithm compare it with the unreduced moment linear program and check its rational witnesses. They are finite checks of implementation and examples. Universal validity is supplied by the proofs, rather than by numerical enumeration.

## 13. A continuous budget between the two output rules

We retain the product reward model, almost surely finite stopping, global cumulative pseudo-regret, and the uniform expected retained-loss requirement of Definition 1. The output is now any nonempty subset. In Sections 13–16, $D$ denotes a random deletion count, replacing the numerical scale denoted by $D$ in Sections 7–11. Write

$$
D=n-|S_\tau|\in\{0,1,\ldots,n-1\},\qquad k=n-m.
$$

For a real parameter $k\le u\le n-1$, impose, on **every** reward instance $\nu$,

$$
\mathbb E_\nu D\ge k,\qquad
\mathbb E_\nu D^2\le u\,\mathbb E_\nu D.                 \tag{67}
$$

The second inequality controls the average deletion count seen by a randomly chosen deletion. It is a restriction on output dispersion, not on storage used while sampling. For algorithms with $\mathbb E_\nu D=k$, it is equivalently $\operatorname{Var}_\nu(D)\le k(u-k)$.

Denote this class by $\mathcal A_u(n,k,r)$, and its regret and expected-sample minimax values by $\mathcal R_u^\star$ and $\mathcal T_u^\star$. Expectations in (67) always exist, since $D$ is bounded. Expected stopping time and regret are allowed to be infinite unless a later resource condition says otherwise.

The endpoint classes agree **exactly** with the old classes. At $u=k$, Jensen gives $(\mathbb E D)^2\le\mathbb E D^2\le k\mathbb E D$, hence $\mathbb E D=k$ and $D=k$ almost surely on every instance. At $u=n-1$, the second inequality is automatic from $D^2\le(n-1)D$, leaving precisely the expected-cardinality class. For intermediate $u$, no pathwise upper bound $D\le u$ is assumed.

**Theorem 4 (Sharp output-dispersion law).** Let $n\ge2$, $1\le k\lt n$, $k\le u\le n-1$, and $r\ge0$. If $0\lt r\lt k/n$, put

$$
\varepsilon=\frac{nr}{k},\qquad \eta=1-\varepsilon,\qquad
A=\frac{k}{\varepsilon^2},\qquad
F_u=\min\left\{\frac{k}{\varepsilon^2},
                 \frac{k\sqrt{n/u}}{\varepsilon}\right\}.
                                                               \tag{68}
$$

Then, with constants independent of all four parameters,

$$
2^{-19}\eta F_u\le\mathcal R_u^\star\le 2^{15}\eta F_u,
\qquad
2^{-10}\eta A\le\mathcal T_u^\star\le 2^{15}\eta A.              \tag{69}
$$

A single explicit policy simultaneously attains both upper bounds and satisfies $\mathbb E_\nu D=k$ on every instance. At $r\ge k/n$ both values are zero; at $r=0$ the admissible class is empty and both values are infinite. The lower bound in the small-risk range uses only Bernoulli reward laws, and its output-moment assumption is needed only on the flat Bernoulli reference instance.

This theorem classifies all intermediate second-moment restrictions; it is not obtained by interpolating the two previously known endpoint lower bounds. Those endpoint lower bounds alone do not constrain the dependence on $u$.

### 13.1 Relative transfer of stopped occupation

The absolute total-variation bound (18) loses a square root of the activation probability when useful work is rare. The following consequence of binary data processing avoids that loss. The information inequalities themselves are classical.

**Lemma 8 (Relative stopped-occupation transfer).** Consider any adaptive policy with nonempty output; correctness and output budgets are not required. Let $t\ge1$ be an integer, $\sigma=\tau\wedge t$, $s=\mathbb E_0\sigma$, and

$$
b=\frac1{16}\min\{1,\sqrt{n/t}\}.
$$

For the single-raised-arm Bernoulli instances $P_i^b$ from Section 2,

$$
\frac1n\sum_i R_{P_i^b}(\mathcal A)\ge\frac{b s}{4}.             \tag{70}
$$

This conclusion holds without a positive lower bound on $s/t$ and without finite $\mathbb E\tau$.

**Proof.** The claim is immediate if $s=0$. Otherwise put $Z_i=(\sigma-N_i)/t\in[0,1]$. Pass each finite record through the same randomized kernel that returns a Bernoulli variable of conditional success probability $Z_i$. Data processing of relative entropy, the finite-record identity (7), and joint convexity give

$$
 n\operatorname{kl}(z_0,z_1)\le d(b)s,\quad
 z_0=\frac1n\sum_i\mathbb E_0Z_i=(1-1/n)\frac{s}{t},\quad
 z_1=\frac1n\sum_i\mathbb E_i^b Z_i.                             \tag{71}
$$

Here the randomized kernel is the same under the two laws for a fixed index $i$; different indices may use different kernels. If $z_1\le z_0/2$, inequality (15) and monotonicity of binary relative entropy imply

$$
 n\operatorname{kl}(z_0,z_1)
 \ge n z_0(\log 2-1/2)
 >\frac{n z_0}{6}\ge\frac{n s}{12t}.                            \tag{72}
$$

But $d(b)\le3b^2$ and $b^2t\le n/256$, so $d(b)s\le3ns/(256t)\lt ns/(12t)$, a contradiction. Thus $z_1>z_0/2$. Regret on $P_i^b$ is at least $bt\mathbb E_i^b Z_i$ by nonnegativity and truncation. Averaging gives (70). $\square$

### 13.2 Output moments force truncated effort

**Lemma 9 (Dispersion-to-effort inequality).** Suppose $0\lt \varepsilon\le1/32$ and the policy is uniformly $r$-correct. Assume (67) on $P_0$ and set

$$
 t=\left\lfloor\frac{u}{1024\varepsilon^2}\right\rfloor.
$$

Then $t\ge1$ and

$$
 \mathbb E_0(\tau\wedge t)\ge\frac{k t}{4u}.                    \tag{73}
$$

**Proof.** Write $K=\mathbb E_0D\ge k$, $s=\mathbb E_0(\tau\wedge t)$, and suppose $s\lt Kt/(4u)$. Since $P_0(\tau>t)\le s/t$, Cauchy--Schwarz and (67) yield

$$
 \mathbb E_0[D\mathbf1_{\{\tau>t\}}]
 \le\sqrt{\mathbb E_0D^2\,P_0(\tau>t)}
 \le\sqrt{uK s/t}\lt K/2.                                        \tag{74}
$$

No independence between $D$ and $\tau$ is used. Consequently the expected number deleted on stopped paths by $t$ exceeds $K/2$.

Take a different perturbation scale $a=4\varepsilon\le1/8$ and events $E_i=\{\tau\le t,i\notin S_\tau\}$. Their null probabilities sum to more than $K/2$, whereas uniform correctness gives $P_i^a(E_i)\le r/a=k/(4n)\le K/(4n)$. Exactly the finite-record event calculation in (14)--(16) now gives

$$
 d(a)s> K/12.                                                  \tag{75}
$$

On the other hand,

$$
 d(a)s\le48\varepsilon^2s
 \lt 12\varepsilon^2Kt/u\le3K/256\lt K/12.
$$

This contradiction proves $s\ge Kt/(4u)\ge kt/(4u)$. The floor is legitimate because $u/(1024\varepsilon^2)\ge u\ge1$. $\square$

**Proof of the small-risk lower bounds in Theorem 4.** Combine Lemmas 8 and 9 to obtain

$$
 \sup_\nu R_\nu\ge\frac{k}{256u}\min\{t,\sqrt{nt}\}.
$$

Since $t\ge u/(2048\varepsilon^2)$, this is at least $2^{-19}F_u$. Lemma 6 already applies because (67) implies the expected-cardinality condition, and gives $\mathbb E_0\tau\ge A/576$. These arguments apply separately to every admissible algorithm; no interchange of an infimum, a stopping rule, or an instance is involved. $\square$

### 13.3 Explicit upper witnesses and all accuracy levels

Let $v=\lfloor u\rfloor$, so $k\le v\le n-1$ and $u\lt 2v$. For $\varepsilon\le1/32$, with initial probability $q=k/v$ run the hard-output policy of Sections 5.1--5.4 with deletion count $v$ and accuracy

$$
 r_v=\frac{v\varepsilon}{n};
$$

otherwise stop immediately and retain all arms. On the active branch, $D=v$ deterministically. Therefore, on every instance,

$$
 \mathbb E D=k,\qquad \mathbb E D^2=kv\le uk,
 \qquad\mathbb E[\text{retained loss}]\le q r_v=r.              \tag{76}
$$

The previously proved hard policy has a deterministic active duration $T_v\le194v/\varepsilon^2$ and regret at most $42\min\{v/\varepsilon^2,\sqrt{nv}/\varepsilon\}$. Hence the mixture satisfies

$$
 R_\nu\le42\min\{A,k\sqrt{n/v}/\varepsilon\}\lt 60F_u,
 \qquad \mathbb E_\nu\tau\le194A.                              \tag{77}
$$

Both guarantees belong to this one policy. The coin and all selection randomizations are independent of the reward streams; adaptive observation choices inside the active policy remain allowed.

If $1/32\lt \varepsilon\lt 1$, use the hard pure-pool construction at $r_0=k/(32n)$ with probability $p=32\eta/31$ and a uniform $m$-subset without sampling otherwise. Both branches have $D=k$, so (67) holds for every $u\ge k$. As in (62)--(63), the expected loss is at most $r$, and each expected cost is less than $18000\eta k\le2^{15}\eta\min\{F_u,A\}$. For the lower bounds in this range, null-path counting gives regret at least $k\eta/2$ and expected samples at least $k\eta$. Since $F_u\le A\lt 1024k$, these imply (69). For small risk, $\eta\ge31/32$, and (77) gives the same displayed upper constants. The old zero-sampling witness has $D=k$; the finite-record absolute-continuity obstruction at $r=0$ uses only $\mathbb E_0D\ge k$. Thus all endpoints follow as stated. $\square$

**Corollary 8 (A pathwise deletion cap).** For integer $k\le u\le n-1$, replace the second condition in (67) by $D\le u$ almost surely on every instance while retaining $\mathbb E_\nu D\ge k$. The same bounds (69) hold. Indeed the capped class is contained in the moment class, and the witness (76), or its moderate-risk hard mixture, satisfies the cap. In particular the cap theorem is a consequence of a lower bound valid on a strictly larger class.

## 14. A joint frontier for output dispersion, deadlines, and squared duration

The cheapest expected-regret policy can work very rarely and for a long time. To quantify this effect, impose either or both of the following additional constraints, uniformly on every reward instance:

$$
 \tau\le H\ \text{almost surely},\qquad
 \mathbb E_\nu\tau^2\le M.                                    \tag{78}
$$

An omitted constraint is represented by the corresponding budget $+\infty$. A deadline bounds the maximum number of pulls; it does not require every run to last exactly that many pulls. The second budget limits squared running time and thus the tail cost of rare long runs. It is a budget on the second moment itself, not a claim of a high-probability regret bound.

**Theorem 5 (Matched three-resource frontier).** Let $0\lt \varepsilon=nr/k\le1/32$ and $A=k/\varepsilon^2$. Assume

$$
 H\ge194A,
 \qquad M\ge194^2 A^2,                                       \tag{79}
$$

with the usual convention for infinite budgets. Among policies in $\mathcal A_u(n,k,r)$ satisfying (78), put

$$
 L=\min\{u/\varepsilon^2,\ H,\ M/A\},\qquad
 F=A\min\{1,\sqrt{n/L}\}.                                    \tag{80}
$$

Their regret minimax value obeys

$$
 2^{-22}F\le\mathcal R_{u,H,M}^\star\le2^{14}F.                \tag{81}
$$

One explicit policy realizes the upper bound, both budgets, and $\sup_\nu\mathbb E_\nu\tau\le194A$. Every admissible policy has $\mathbb E_0\tau\ge A/576$. Thus the optimal expected sample order remains $A$ throughout the stated resource region. The theorem does not assert exact feasibility thresholds in the constant-factor strips below (79).

**Proof: deadline lower bound.** If $H\lt \infty$, take $t=\lceil H\rceil\le2H$. Then $s=\mathbb E_0\tau\ge A/576$ by Lemma 6. Lemma 8 gives

$$
 \sup_\nu R_\nu
 \ge\frac{A}{576\cdot64\sqrt2}
        \min\{1,\sqrt{n/H}\}
 \ge2^{-17}A\min\{1,\sqrt{n/H}\}.                             \tag{82}
$$

The deadline is needed here only on the flat reference instance.

**Proof: squared-duration lower bound.** If $M\lt \infty$, choose $t=\lceil1152M/A\rceil\le2304M/A$. The last inequality follows from (79). Since $(\tau-t)_+\le\tau^2/t$, and the second moment is finite,

$$
 s=\mathbb E_0\min(\tau,t)
 =\mathbb E_0\tau-\mathbb E_0(\tau-t)_+
 \ge A/576-M/t\ge A/1152.                                   \tag{83}
$$

Using Lemma 8 once more,

$$
 \sup_\nu R_\nu
 \ge\frac{A}{1152\cdot64\cdot48}
          \min\{1,\sqrt{nA/M}\}
 \ge2^{-22}A\min\{1,\sqrt{nA/M}\}.                            \tag{84}
$$

The output-dispersion lower bound gives $2^{-19}A\min\{1,\sqrt{n/(u/\varepsilon^2)}\}$. The maximum of the three expressions, with absent constraints omitted, is at least the lower bound in (81), because $x\mapsto\min\{1,\sqrt{n/x}\}$ is decreasing. The witness instance may differ between these lower bounds; each still lower-bounds the same supremum over instances for every fixed policy.

**Proof: a simultaneous upper witness.** Set

$$
 v=\left\lfloor\min\left\{
       u,\frac{H\varepsilon^2}{194},
       \frac{M\varepsilon^4}{194^2 k}\right\}\right\rfloor,     \tag{85}
$$

omitting infinite entries. Conditions (79) ensure $v\ge k$. Use the same two-branch policy as (76), with activation probability $k/v$. Its active deterministic duration satisfies $T_v\le194v/\varepsilon^2$, and hence

$$
 T_v\le H,\qquad
 \mathbb E_\nu\tau^2=\frac{k}{v}T_v^2
 \le\frac{194^2 k v}{\varepsilon^4}\le M,\qquad
 \mathbb E_\nu\tau\le194A.                                   \tag{86}
$$

Output moments and retained risk satisfy (76). Also

$$
 v\ge\frac{\varepsilon^2 L}{2\cdot194^2}.
$$

Indeed every unrounded entry in (85) is at least $\varepsilon^2L/194^2$, and the minimum is at least $k\ge1$, so flooring loses at most a factor of two. Combining (77) with this inequality gives regret at most $42\sqrt2\,194\,F\lt 2^{14}F$. This is one policy, rather than separate optimizers of the three resources. $\square$

### 14.1 Quantitative necessity and attainable tradeoffs

Theorem 5 yields a useful distinction between a mean cost and a tail-cost budget. For example, in a small-risk regime with $u$ of order $n$, the unrestricted regret order is $k/\varepsilon$, and it is attainable together with

$$
 \mathbb E\tau=O(k/\varepsilon^2),\quad
 \tau\le O(n/\varepsilon^2),\quad
 \mathbb E\tau^2=O(nk/\varepsilon^4).                           \tag{87}
$$

These are achieved by the explicit rare-activation policy. They cannot all be compressed to the hard-output running-time scale while preserving the same low regret. Precisely, let $R=\sup_\nu R_\nu\lt  cA$ with $c=2^{-22}$ for a policy satisfying the relevant resource bounds. The lower inequalities above imply

$$
 u\ge\frac{c^2 n k^2}{\varepsilon^2R^2},\qquad
 H\ge\frac{c^2nA^2}{R^2},\qquad
 M\ge\frac{c^2nA^3}{R^2},                                    \tag{88}
$$

whenever the corresponding budget is imposed and is in the stated region. At $R\le Ck/\varepsilon$ these imply $u\gtrsim_C n$, $H\gtrsim_C n/\varepsilon^2$, and $M\gtrsim_C nk/\varepsilon^4$, provided $C\varepsilon\lt c$. This small-risk qualification is explicit: the saturated branch $R\asymp A$ does not support inversion of the square-root lower bound.

For an illustrative growing family, let $n=J^2$, $k=1$, $\varepsilon=J^{-1}$, and $J\ge32$. Within the resource region (79), the optimal expected sample order is $J^2$. Without a latency constraint, output dispersion $1\le u\le J^2-1$ yields regret order $J^2/\sqrt u$. Moving from order $J^2$ to order $J$ requires an allowed deletion dispersion of order $J^2$; achieving the latter low-regret order with a deadline and squared-duration budget requires their orders $J^4$ and $J^6$ as $J\to\infty$. The construction attains those orders. No claim is made about its regret quantiles or instance-optimality.

## 15. Exact finite calibration under a moment budget

The full stochastic results are uniform-order theorems. This section gives exact constants only on $\mathcal I_n=\{Q_0,Q_1,\ldots,Q_n\}$ from Section 9. Under $Q_0$ every reward is zero; under $Q_i$ only arm $i$ has reward one. Output-moment and risk constraints are required on every member of this restricted family. Policies may otherwise be arbitrary randomized, history-adapted, and almost surely finite.

Put $N=n-1$. Define $L_N$ on $[1,N]$ by linear interpolation of $(d,1/d)$ at integers $d=1,\ldots,N$ and $H_N$ on $[0,N]$ by linear interpolation of $(d,d^2)$ at integers $d=0,\ldots,N$. For $N=1$, $L_1$ has singleton domain and $L_1(1)=1$. On nondegenerate adjacent intervals,

$$
L_N(x)=\frac{2a+1-x}{a(a+1)}\quad(a\le x\le a+1),\qquad
H_N(y)=(2b+1)y-b(b+1)\quad(b\le y\le b+1).                 \tag{89}
$$

Both functions are continuous and convex. Their last endpoint values are $L_N(N)=1/N$ and $H_N(N)=N^2$; no $N+1$ term is used there.

**Theorem 6 (Exact soft-moment search frontier).** Let $1\le k\le N$, $k\le u\le N$, and $0\le r\lt k/n$. Set

$$
h=k-nr>0,\qquad \ell=nr=k-h,\qquad \alpha_n=1-\frac1{2n}.
$$

For $B\in[kh,Nh]$, define

$$
P(B)=hL_N(B/h),\quad q(B)=1-P(B),\quad
C(B)=\begin{cases}0,&\ell=0,\\q(B)H_N(\ell/q(B)),&\ell>0,\end{cases}
\quad F(B)=B+C(B),                                            \tag{90}
$$

and

$$
B_\star=\max\{B\in[kh,Nh]:F(B)\le ku\}.                       \tag{91}
$$

The exact minimax regret and expected sample complexity are

$$
\mathcal R_{u,\mathrm{spike}}^\star=\alpha_n h-\frac{B_\star}{2n},
\qquad \mathcal T_{u,\mathrm{spike}}^\star=h.                  \tag{92}
$$

One policy attains both values and has an initial distribution on at most four states. When $r\ge k/n$, both values are zero. For rational $u,r$, the optimum and its policy are computed exactly with $O(n)$ rational arithmetic operations, integer divisions, and comparisons.

The $B$ and $F$ in (90) are local to this section; they are not the hard-output scale from (5) or the resource expression in (80). When $\ell>0$, the inequalities $P(B)\le h/k$ and $q(B)\ge\ell/k>0$ ensure that $\ell/q(B)\le k\le N$. When $\ell=0$, the declared value $C(B)=0$ removes the irrelevant $0/0$. The feasible baseline below shows that (91) is nonempty.

### 15.1 Reduction from arbitrary adaptive policies

On the null path of any admissible policy, let $D$ be its deletion count and $Z$ its queried-and-deleted count. The coupling in Lemma 7 gives

$$
0\le Z\le D\le N,\qquad \mathbb E_0D\ge k,\qquad
\mathbb E_0(D-Z)\le nr,\qquad \mathbb E_0D^2\le u\mathbb E_0D.
                                                                  \tag{93}
$$

Indeed, if the spike arm is unqueried and deleted on its coupled null path, the spike run loses its one. Summing this necessary error over the $n$ possible spike locations proves the third inequality. If $V$ is the number of distinct arms queried on the null path, Lemma 7 also gives

$$
\sup_{i\ge1}R_{Q_i}\ge\mathbb E_0g_n(V)\ge\mathbb E_0g_n(Z),
\qquad \mathbb E_0\tau\ge\mathbb E_0Z,
\qquad g_n(z)=z-\frac{z(z+1)}{2n}.                            \tag{94}
$$

Here $g_n$ is nondecreasing at integers $0,\ldots,n$ and $V\ge Z$. Thus minimizing $\mathbb E g_n(Z)$ over the finite moment region (93) gives a lower bound for every adaptive policy, without a finite-mean stopping assumption.

Conversely, every distribution on integer pairs $(D,Z)$ satisfying (93) has an exact operational realization. Predraw the pair, and query a uniform random permutation without replacement until finding a one or completing $Z$ queries. On a hit, retain the hit in a set of exactly $n-D$ arms. On no hit, delete all $Z$ queried arms and a uniform $(D-Z)$-subset of the unqueried arms. This subset exists because $D\le n-1$. The deletion count equals the predrawn $D$ on every instance, so the output constraints hold on the whole spike family.

For any spike, conditional on $(D,Z)$, its probability of being lost is $(D-Z)/n$, its expected regret is $g_n(Z)$, and its number of pulls is at most $Z$. On the null instance the number of pulls equals $Z$. Thus the realized policy has risk $\mathbb E(D-Z)/n$, worst regret $\mathbb E g_n(Z)$, and worst mean duration $\mathbb EZ$. The finite moment reduction is therefore exact, not merely an optimization over a selected subclass of policies.

### 15.2 Equality normalization and all-or-none querying

It suffices to consider $\mathbb ED=k$ and $\mathbb EZ=h$. Given any feasible pair law with $K=\mathbb ED\ge k$, keep the pair with probability $k/K$ and replace it by $(0,0)$ otherwise. The new deletion mean is $k$, its moment constraint is preserved, and both its objective and unqueried-deletion mean decrease. Its mean queried deletion is at least $k-nr=h$. Keeping $D$ fixed, independently replace $Z$ by zero with the probability needed to make $\mathbb EZ=h$. This preserves the deletion moments, gives $\mathbb E(D-Z)=nr$, and weakly reduces regret because $g_n\ge0$. Each transformation is a transformation of a feasible pair law; its realization is the policy of Section 15.1.

For each state $(d,z)$ with $d>0$, replace $z$ by $d$ with probability $z/d$ and by zero otherwise. Mean queried deletion and both deletion moments are preserved. Since

$$
g_n(z)-\frac zd g_n(d)=\frac{z(d-z)}{2n}\ge0,                 \tag{95}
$$

this transformation cannot increase regret. Call states with $Z=D>0$ active and those with $Z=0$ inactive. Their first moments are $h$ and $\ell$, respectively. The objective becomes

$$
\mathbb E g_n(Z)=\alpha_n h-\frac{1}{2n}
\mathbb E[D^2\mathbf1_{\mathrm{active}}].                    \tag{96}
$$

One must therefore maximize the active second moment $B$. The law $D=k$ always, active with probability $h/k$, is feasible and gives $B=kh$ and total second moment $k^2\le ku$. Also $B\le Nh$ for every law. No optimizer with $B\lt kh$ is needed.

### 15.3 Two discrete convex envelopes and four-state attainment

Fix $B\in[kh,Nh]$, and write $a_d$ for the active probability at deletion size $d$. The size-biased probabilities $w_d=da_d/h$ have total mass one and mean $B/h$. Convexity of $L_N$ implies

$$
\sum_d a_d=h\sum_d\frac{w_d}{d}\ge hL_N(B/h)=P(B).           \tag{97}
$$

Equality is achieved on the integers adjacent to $x=B/h$. For $a\le x\le a+1\lt N+1$ with $a\lt N$, their active probabilities are

$$
a_a=\frac{h(a+1-x)}{a},\qquad
a_{a+1}=\frac{h(x-a)}{a+1}.                                  \tag{98}
$$

At $x=N$, only size $N$ is used, with probability $h/N$.

The largest possible inactive probability is consequently $q(B)=1-P(B)$. Given inactive mass $q(B)$ and first moment $\ell$, convexity of $H_N$ makes its smallest second moment $C(B)$. It is attained on the integers adjacent to $y=\ell/q(B)$: if $b\le y\le b+1$ and $b\lt N$, use

$$
b_b=q(B)(b+1-y),\qquad b_{b+1}=q(B)(y-b).                    \tag{99}
$$

At $y=N$, use only size $N$. At $\ell=0$, use size zero with all the remaining mass. Allowing less inactive mass cannot lower this minimum: adding missing probability at deletion zero preserves the first and second moments, so the minimum with the larger mass is no larger. Equivalently, the perspective $qH_N(\ell/q)$ is nonincreasing in its feasible mass argument.

It follows that $F(B)$ is exactly the least total second moment compatible with active second moment $B$. Its feasibility is equivalent to $F(B)\le ku$. Equations (91), (96), and (98)–(99) prove the regret formula and four-state attainment. The same witness has $\mathbb EZ=h$, whereas (93) forces $\mathbb EZ\ge k-nr=h$ for every policy, proving simultaneous sample optimality.

### 15.4 Monotonicity and exact linear-time computation

At $B=kh$, $P=h/k$, $C=k\ell$, and $F=k^2$. If $\ell>0$, $k\lt N$, and $B>kh$, then $x=B/h>k$ and $y=\ell/(1-P(B))\lt k$. On an open linearity interval put $a=\lfloor x\rfloor\ge k$ and $b=\lfloor y\rfloor\le k-1$. Direct substitution gives

$$
P(B)=\frac{(2a+1)h-B}{a(a+1)},\qquad
F(B)=B+(2b+1)\ell-b(b+1)(1-P(B)),
$$

$$
F'(B)=1-\frac{b(b+1)}{a(a+1)}>0.                             \tag{100}
$$

At the baseline the right-hand inactive piece is $b=k-1$; the endpoint values agree. All right-hand slopes lie in $[2/(k+1),1]$. Thus $F$ is continuous and strictly increasing on any nontrivial interval. If $F(Nh)\le ku$, the answer is $B_\star=Nh$; otherwise it is the unique root $F(B)=ku$.

The active breakpoints are $B=hj$ for $j=k,\ldots,N$. Inactive breakpoints correspond to integers $1\le b\le k-1$ at which $y=b$, or $P(B)=1-\ell/b$. Keep only targets $p_b=1-\ell/b$ strictly between $h/N$ and $h/k$. For such a target, the interval containing its inverse has

$$
a=\min\{N-1,\lfloor h/p_b\rfloor\},\qquad
B=(2a+1)h-a(a+1)p_b.                                        \tag{101}
$$

To verify the interval choice, $L_N(a)=1/a$ and $L_N(a+1)=1/(a+1)$, so $h/p_b\in[a,a+1]$ locates exactly the required secant. Endpoint choices give the same value.

The active list increases with $j$; the inactive list increases as $b$ runs downward. Merging and deduplicating them needs $O(n)$ comparisons. There are at most $(N-k+1)+(k-1)=N$ entries before deduplication. Evaluate $F$ along the merged list until $ku$ is bracketed, then solve on that affine interval by one exact interpolation. Each evaluation uses a bounded number of rational arithmetic operations and exact integer divisions to identify the adjacent interpolation nodes. This proves the stated $O(n)$ operation count in that model. It is not a bit-complexity bound independent of the input encoding.

### 15.5 Endpoints and a discrete example

If $r\ge k/n$, the state $D=k,Z=0$ gives zero regret and zero samples. If $r=0$, then $\ell=0$, $F(B)=B$, and $B_\star=ku$, so

$$
\mathcal R_{u,\mathrm{spike}}^\star
=k\left(1-\frac{u+1}{2n}\right),\qquad
\mathcal T_{u,\mathrm{spike}}^\star=k,                        \tag{102}
$$

including noninteger $u$. At $u=k$, Jensen forces $D=k$ almost surely and $B_\star=kh$, recovering the hard-output value of Theorem 3. If $k=N$, the interval is a singleton and the regret equals $h/2$; this includes $n=2$. At $u=N$, the moment condition is automatic and $B_\star=Nh$, recovering expected-output regret $h/2$.

The positive-risk moment problem cannot be replaced by a pathwise-cap formula. For example,

$$
n=7,\quad k=3,\quad u=7/2,\quad r=1/7
\quad\Longrightarrow\quad
h=2,\quad B_\star=77/9,\quad
\mathcal R^\star=157/126,\quad \mathcal T^\star=2.             \tag{103}
$$

An optimal initial distribution is

| $D$ | $Z$ | Probability |
| ---: | ---: | ---: |
| 1 | 0 | $1/18$ |
| 2 | 0 | $17/36$ |
| 4 | 4 | $13/36$ |
| 5 | 5 | $1/9$ |

Its mean deletion is $3$, total second moment $21/2=uk$, unqueried-deletion mean $1$, and active second moment $77/9$. The tempting expression $[1-(u+1)/(2n)]h=19/14$ is strictly larger than the optimum. It fails because the moment condition on $D$ does not imply the analogous size-biased condition on $Z$ when unqueried deletion is allowed.

The accompanying exact solver was compared with the unreduced linear program on every pair $0\le Z\le D\le n-1$, retaining its original inequality constraints. Across 1,071 such comparisons and 1,271 exact rational witness checks, including exact-only instances up to $n=1001$, all diagnostic checks passed. The maximum absolute discrepancy against the floating-point linear-program optimum was $1.68\times10^{-13}$, rounded upward. The largest witness support had four states. These finite comparisons do not replace the preceding all-policy proof.

## 16. Fixed noisy instances: exact constants and approach rates

Instance-dependent analysis of best-arm retention is explicitly identified as future work in [1]. For one retained arm, KL regret constants, superlogarithmic sampling at the minimum regret constant, and inverse-budget approach mechanisms have precedents in the identification and exploration–regret literature; see [4,10,14,16,19]. The results below extend these mechanisms to arbitrary retained-list sizes and randomized deletion laws, and establish their simultaneous compatibility with the global resource guarantees of Theorem 5.

Throughout this section, $n\ge2$ and $1\le k=n-m\le n-1$ are fixed. A uniformly $r$-correct policy stops almost surely on every product reward instance on $[0,1]$, returns a nonempty set $\widehat S_r$, and satisfies
$$
\sup_\nu\mathbb E_\nu\!\left[
 \mu_*(\nu)-\max_{i\in\widehat S_r}\mu_i(\nu)\right]\le r.
$$
Write $D_r=n-|\widehat S_r|$. For $k\le u\le n-1$, let $\mathscr A_{k,u}(r)$ consist of these policies satisfying $\mathbb E_\nu D_r\ge k$ and $\mathbb E_\nu D_r^2\le u\mathbb E_\nu D_r$ on every instance. The lower bounds below use only the common condition $\mathbb E_\nu D_r\ge k$; the stronger moment condition is needed to identify the admissible output class.

Fix an interior Bernoulli instance $\mu\in(0,1)^n$ with unique best arm $b$. Define
$$
\begin{gathered}
q=\mu_b=\mu_*,
\qquad \Delta_i=q-\mu_i,\qquad
d_i=\operatorname{kl}(\mu_i,q),\qquad
c_i=\frac{\Delta_i}{d_i}\quad(i\ne b),\\
\Delta_{\min}=\min_{i\ne b}\Delta_i,\qquad
c_{\min}=\min_{i\ne b}c_i,\qquad
C_k(\mu)=\sum_{j=1}^k c_{(j)},\qquad L_r=\log(1/r),
\end{gathered}                                                     \tag{104}
$$
where $c_{(1)}\le\cdots\le c_{(n-1)}$ includes multiplicities. Let $I_k$ be any set of $k$ arms attaining this sum. The function $(q-x)/\operatorname{kl}(x,q)$ is strictly increasing for $x\lt q$: strict convexity of $\operatorname{kl}(x,q)$ makes its secant quotient $\operatorname{kl}(x,q)/(q-x)$ strictly decreasing. Thus $I_k$ consists of the $k$ lowest-mean suboptimal arms, and cost ties are exactly mean ties.

**Theorem 7 (Exact instance constants and simultaneous global guarantees).** The following assertions hold.

**(i) Universal lower constant.** Every uniformly $r$-correct family with $\mathbb E_\nu D_r\ge k$ on every instance satisfies
$$
\liminf_{r\downarrow0}\frac{R_\mu(A_r)}{L_r}\ge C_k(\mu).
                                                                    \tag{105}
$$
Neither finite expected stopping time nor an output second-moment bound is required.

**(ii) Optimal deletion face and necessary sampling overhead.** Suppose $R_\mu(A_r)/L_r\to C_k(\mu)$. Put $p_i(r)=\Pr_\mu(i\notin\widehat S_r)$. For every joint subsequential limit
$$
p_i(r)\longrightarrow p_i,\qquad
\frac{\mathbb E_\mu N_i(r)}{L_r}\longrightarrow w_i
\quad(i\ne b),
$$
one has
$$
w_i=\frac{p_i}{d_i},\qquad
\sum_{i\ne b}p_i=k,\qquad
\sum_{i\ne b}c_ip_i=C_k(\mu).
                                                                    \tag{106}
$$
Equivalently, $p_i=1$ below the $k$th cost threshold, $p_i=0$ above it, and the probabilities tied at that threshold may share the remaining mass. Moreover,
$$
\frac{\mathbb E_\mu\tau_r}{L_r}\longrightarrow\infty,
\qquad
\frac{\mathbb E_\mu N_b(r)}{L_r}\longrightarrow\infty.
                                                                    \tag{107}
$$
These are necessary properties of optimal families and their subsequential limits; realization of every tied face point is not asserted. The conclusions allow randomized outputs, ties among suboptimal means, and infinite expected best-arm sample counts.

**(iii) Attainment with arbitrarily slow superlogarithmic overhead.** Let $g(r)$ be any deterministic function satisfying $1\le g(r)\le L_r$ for sufficiently small $r$ and $g(r)\to\infty$. There is a family, independent of the unknown instance, that is uniformly $r$-correct on all product $[0,1]$ reward instances, always has $D_r=k$, and satisfies, at every fixed interior Bernoulli instance with unique best arm,
$$
\frac{R_\mu(A_r)}{L_r}\longrightarrow C_k(\mu),
\qquad
\mathbb E_\mu\left|\frac{\tau_r}{L_rg(r)}-1\right|^p
\longrightarrow0
\quad\text{for every fixed }p\ge1.
                                                                    \tag{108}
$$
In particular, $\mathbb E_\mu\tau_r^p/[L_rg(r)]^p\to1$.

**(iv) Compatibility with the three-resource minimax frontier.** Recall the small-risk parameters
$$
\varepsilon=\frac{nr}{k}\le\frac1{32},\qquad
A=\frac{k}{\varepsilon^2},\qquad
\Lambda=\min\left\{\frac{u}{\varepsilon^2},H,\frac{M}{A}\right\},
\qquad
F=A\min\left\{1,\sqrt{\frac n\Lambda}\right\}.
                                                                    \tag{109}
$$
Infinite $H$ or $M$ are permitted, with the corresponding constraint omitted. If
$$
H\ge2^{11}A,\qquad M\ge2^{22}A^2,                                  \tag{110}
$$
one resource-parameterized family satisfies, on every instance,
$$
\begin{gathered}
\mathbb E_\nu D_r=k,\qquad \mathbb E_\nu D_r^2\le uk,\qquad
\tau_r\le H\ \text{almost surely},\qquad
\sup_\nu\mathbb E_\nu\tau_r^2\le M,\\
\sup_\nu R_\nu(A_r)\le2^{19}F,\qquad
\sup_\nu\mathbb E_\nu\tau_r\le2^{10}A,
\end{gathered}                                                       \tag{111}
$$
and also has the pointwise limits (108). These limits remain valid if the supplied parameters $u,H,M$ vary with $r$ subject to (110). This family may randomize its output size; when $u=k$, its output necessarily has $D_r=k$.

The proof of (i)–(ii) is in Appendix A. Appendix B proves (iii), and Appendix C establishes (iv). Together with the lower bounds of Theorem 5, (111) attains the global minimax orders in the displayed resource region. The concentration in (108) is a fixed-instance statement; it does not assert a uniform logarithmic deadline.

To quantify the cost of approaching $C_k(\mu)$ with a finite sample coefficient, define
$$
\mathcal V_{k,u}(S;\mu)=
\inf_{\substack{\{A_r\}: A_r\in\mathscr A_{k,u}(r)\\
 \limsup_{r\downarrow0}\mathbb E_\mu\tau_r/L_r\le S}}
\ \limsup_{r\downarrow0}\frac{R_\mu(A_r)}{L_r},
\qquad 0\le S\lt \infty,
                                                                    \tag{112}
$$
with value $+\infty$ if the feasible set is empty. All correctness and output constraints in this definition hold on every bounded-reward instance; the sample-coefficient constraint is imposed at the fixed instance $\mu$. Put
$$
K_i=\frac{\Delta_i^2}{q(1-q)},\qquad
a_\mu=\frac{k c_{\min}}{2(n-1)},\qquad
S_0(\mu)=
\max\left\{2,\,
16\max_{i\ne b}\frac{K_i}{d_i^2},\,
4\sum_{i\ne b}\frac1{d_i}\right\}.
                                                                    \tag{113}
$$

**Theorem 8 (Finite-coefficient approach rate).** For every $k\le u\le n-1$ and every finite $S\ge0$,
$$
\mathcal V_{k,u}(S;\mu)\ge C_k(\mu)
+\frac{c_{\min}a_\mu}{2}
\min\left\{\frac{\Delta_{\min}}2,\,
\frac{a_\mu q(1-q)}{4(S+1)}\right\}.
                                                                    \tag{114}
$$
For every fixed $S\ge S_0(\mu)$, a uniformly correct family with the hard output size $D_r=k$ satisfies the sample constraint in (112), and hence
$$
\mathcal V_{k,u}(S;\mu)\le C_k(\mu)
+\frac{16}{S q(1-q)}\sum_{i\in I_k}c_i^3.
                                                                    \tag{115}
$$
Consequently, for all sufficiently large $S$, with the threshold independent of $u$,
$$
\boxed{
\frac{k^2c_{\min}^3q(1-q)}{64(n-1)^2S}
\le \mathcal V_{k,u}(S;\mu)-C_k(\mu)
\le \frac{16\sum_{i\in I_k}c_i^3}{q(1-q)S}.}
                                                                    \tag{116}
$$
For example, it suffices to take
$S\ge\max\{S_0(\mu),1,a_\mu q(1-q)/(2\Delta_{\min})\}$.

Thus the excess regret constant is $\Theta_{\mu,k}(1/S)$ throughout the output-moment classes. Equivalently, approaching the minimum regret constant within an additive $\xi$ requires and permits a sample coefficient of order $1/\xi$ as $\xi\downarrow0$. The result gives an order-sharp approach rate, not the exact finite-$S$ value or a matched coefficient of $1/S$. The limits are iterated: first $r\downarrow0$ with $\mu,n,k,S$ fixed, and then $S\to\infty$. No uniformity is asserted for shrinking gaps, means approaching the boundary, growing dimension, or arbitrary joint schedules $S=S(r)$. Appendix A proves (114), and Appendix D proves (115) and the resulting bound (116).

## 17. The exact noisy frontier at a finite sample coefficient

The finite-coefficient value in (112) admits an exact characterization. In this section $B$ denotes that sample coefficient, independently of the minimax scale named $B$ in (5). Conditioning on the entire output, rather than retaining only marginal deletion probabilities, preserves the information needed to resolve the finite-budget problem. The initial program has one block per output set; Proposition 6 reduces it exactly to a convex program with $O(n^2)$ variables and constraints. No bit-complexity bound for real-valued inputs is claimed.

### 17.1. Model, the optimization problem, and the exact theorem

Fix integers $n\ge 2$ and $1\le k\le n-1$, and a real number $u$ with $k\le u\le n-1$. A reward instance is a product of independent iid arm streams supported on $[0,1]$; its vector of means is denoted by $\nu$. For every risk tolerance $r>0$, an admissible policy stops almost surely on every such instance, returns a nonempty set $S$, and, writing $D=n-|S|$, satisfies on **every** instance

$$
\mathbb E_\nu\left[\nu_*-\max_{i\in S}\nu_i\right]\le r,
\qquad \mathbb E_\nu D\ge k,
\qquad \mathbb E_\nu D^2\le u\,\mathbb E_\nu D.
\tag{117}
$$

Policies may use independent internal randomization, choose arms adaptively, and use instance-dependent stopping times. A single policy does not get to consult the true unknown instance. The pointwise infimum over uniformly valid policies permits different fixed policies to be optimal at different reference instances. The constructive upper bound below fixes its reference in advance; its risk and output constraints remain valid for every actual instance.

Fix an interior Bernoulli instance $\mu \in  (0,1)^n$ with a unique best arm $b$. Set

$$
q=\mu_b,\qquad \Delta_i=q-\mu_i>0\ (i\ne b),
\qquad L_r=\log(1/r).
$$

For the expected pseudo-regret,

$$
R_\mu(A_r)=\sum_{j=1}^n(q-\mu_j)\mathbb E_\mu N_j(r),
\qquad \tau_r=\sum_{j=1}^nN_j(r).
\tag{118}
$$

For $0\le B\lt \infty$, define

$$
\mathcal V_{k,u}(B;\mu)=\inf_{\{A_r\}}
\limsup_{r\downarrow0}\frac{R_\mu(A_r)}{L_r},
\tag{119}
$$

where the infimum is over families satisfying (117), almost-sure stopping and nonempty output on all instances, and

$$
\limsup_{r\downarrow0}\frac{\mathbb E_\mu\tau_r}{L_r}\le B.
\tag{120}
$$

The infimum of the empty class is $+\infty$.

Let $E$ range over all subsets of $[n]\setminus\{b\}$; it represents an excluded set, and put $d_E=|E|$. Introduce probabilities $p_E\ge 0$. For each nonempty $E$, introduce weights $a_{E,i}\ge 0$ for $i \in  E$ and a shared-anchor weight $c_E\ge 0$. There are no sampling variables for the empty set. For $i\ne b$, define

$$
J_i(a,c)=
\min_{z\in[\mu_i,q]}
\left\{a\operatorname{kl}(\mu_i,z)+c\operatorname{kl}(q,z)\right\}.
\tag{121}
$$

For $a+c>0$, its minimizing point is

$$
z_i(a,c)=\frac{a\mu_i+cq}{a+c},
$$

and thus

$$
J_i(a,c)=a\operatorname{kl}(\mu_i,z_i(a,c))
+c\operatorname{kl}(q,z_i(a,c)).
\tag{122}
$$

Set $J_i(0,0)=0$. Formula (121) also gives $J_i(a,0)=J_i(0,c)=0$.

The finite-dimensional program is

$$
\boxed{
\begin{aligned}
F_{k,u}(B;\mu)=\min_{p,a,c}\quad &
\sum_{E\ne\varnothing}\sum_{i\in E}\Delta_i a_{E,i}\\
\text{subject to}\quad &p_E\ge0,\qquad \sum_Ep_E=1,\\
&\sum_Ed_Ep_E\ge k,\\
&\sum_Ed_E^2p_E\le u\sum_Ed_Ep_E,\\
&a_{E,i}\ge0,\quad c_E\ge0,\\
&J_i(a_{E,i},c_E)\ge p_E
\quad(E\ne\varnothing,\ i\in E),\\
&\sum_{E\ne\varnothing}\left(c_E+\sum_{i\in E}a_{E,i}\right)\le B.
\end{aligned}}
\tag{123}
$$

Its value is $+\infty$ when infeasible. The weights represent limiting expected counts divided by $L_r$, conditioned on the exact output event.

**Theorem 9 (exact conditional frontier).** For every finite $B\ge 0$,

$$
\boxed{\mathcal V_{k,u}(B;\mu)=F_{k,u}(B;\mu).}
\tag{124}
$$

The program is convex and, when feasible, has a minimizer. Every admissible policy family obeying (120) satisfies the stronger lower bound

$$
\liminf_{r\downarrow0}\frac{R_\mu(A_r)}{L_r}
\ge F_{k,u}(B;\mu).
\tag{125}
$$

Conversely, given any feasible design, first remove all weights attached to zero-probability outputs. There is a policy family, uniformly valid on all bounded-reward instances, for which

$$
\frac{\mathbb E_\mu\tau_r}{L_r}\longrightarrow
\sum_{E\ne\varnothing}\left(c_E+\sum_{i\in E}a_{E,i}\right),
\tag{126}
$$

$$
\frac{R_\mu(A_r)}{L_r}\longrightarrow
\sum_{E\ne\varnothing}\sum_{i\in E}\Delta_i a_{E,i}.
\tag{127}
$$

All constants used to tune this upper construction are fixed when the policy is defined. At another actual instance the same policy still satisfies (117) and stops almost surely, but the limits (126)--(127) are asserted only at its reference instance.

### 17.2. Conditional information at an exact stopped-output event

The essential refinement over marginal deletion lower bounds is to condition sample allocation on the **entire** output set.

#### 17.2.1. Stopped likelihood and its square-integrable martingale remainder

Fix two interior Bernoulli mean vectors $\mu,\lambda$, and a policy with $\mathbb E_\mu \tau\lt \infty$ and almost-sure stopping under both instances. On a pull of arm $j$, its log-likelihood increment is

$$
\ell_j(X)=X\log\frac{\mu_j}{\lambda_j}
+(1-X)\log\frac{1-\mu_j}{1-\lambda_j},
$$

with $\mathbb E_\mu \ell_j(X)=\kappa_j=\operatorname{kl}(\mu_j,\lambda_j)$. These increments, their centered versions, and their variances are bounded by constants depending on the fixed pair $(\mu,\lambda)$. In a filtration that contains the policy's randomization before its next arm choice, the stopped centered sums

$$
M_t=\sum_{s=1}^{t\wedge\tau}
\bigl(\ell_{I_s}(X_s)-\kappa_{I_s}\bigr)
$$

are martingales. Orthogonality of martingale differences gives

$$
\mathbb E_\mu M_t^2\le v_\lambda\mathbb E_\mu(t\wedge\tau),
$$

and, for $s\ge t$,

$$
\mathbb E_\mu(M_s-M_t)^2
\le v_\lambda\mathbb E_\mu[(\tau-t)_+].
$$

The last bound tends to zero as $t\to \infty$, since $\mathbb E_\mu \tau\lt \infty$. Thus $M_t$ converges in $L^2$ to the almost-sure finite stopped sum $M_\tau$, and

$$
\mathbb E_\mu M_\tau=0,
\qquad \mathbb E_\mu M_\tau^2\le v_\lambda\mathbb E_\mu\tau.
\tag{128}
$$

On the stopped transcript, the likelihood ratio is

$$
\Lambda_\tau
=\log\frac{dP_\mu}{dP_\lambda}
=\sum_jN_j\kappa_j+M_\tau.
\tag{129}
$$

To justify the first identity, decompose stopped records according to each finite value of $\tau$. On each such stratum, all action, stopping, randomization, and output kernels cancel; only reward likelihoods remain. Both instances stop almost surely and each Bernoulli reward likelihood is strictly positive. Consequently their stopped laws are mutually absolutely continuous. The log-likelihood is integrable under $P_\mu$, since its absolute value is at most a constant times $\tau$. This argument does not require an unverified optional-stopping assertion for an unbounded likelihood process.

#### 17.2.2. The subprobability entropy inequality

Let $A$ be any stopped-record event, and write $p=P_\mu(A)$ and $q_A=P_\lambda(A)$. If $p>0$, then $q_A>0$ and

$$
\frac{q_A}{p}=\mathbb E_\mu[e^{-\Lambda_\tau}\mid A].
$$

Jensen's inequality, applied conditionally on $A$, gives

$$
\boxed{
\mathbb E_\mu[\mathbf1_A\Lambda_\tau]
\ge p\log\frac p{q_A}.}
\tag{130}
$$

For $p=0$, both sides are interpreted as zero. Notice that the left side contains the event-conditioned counts, not the unconditional counts.

For a fixed nonempty output $S$, put

$$
g_\lambda(S)=\max_j\lambda_j-\max_{j\in S}\lambda_j.
$$

Whenever $g_\lambda(S)>0$, uniform expected-loss correctness implies

$$
P_\lambda(S_r=S)\le \frac r{g_\lambda(S)}.
\tag{131}
$$

Apply (130) to $A=\{S_r=S\}$ and use (128)--(131). With $p_{S,r}=P_\mu(S_r=S)$,

$$
\begin{aligned}
\sum_j\operatorname{kl}(\mu_j,\lambda_j)
\mathbb E_\mu[N_j\mathbf1_{\{S_r=S\}}]
\ge{}& p_{S,r}L_r+p_{S,r}\log p_{S,r}
+p_{S,r}\log g_\lambda(S)\\
&-\sqrt{p_{S,r}v_\lambda\mathbb E_\mu\tau_r}.
\end{aligned}
\tag{132}
$$

If $\mathbb E_\mu \tau_r=O(L_r)$, the last term is $O(\sqrt{L_r})$, uniformly in the event probability. Also $p \log  p\ge -1/e$, and $|p \log  g_\lambda(S)|\le |\log  g_\lambda(S)|$. Dividing (132) by $L_r$ therefore leaves only the leading term $p_{S,r}$ in any limit. The alternative $\lambda$ is fixed while taking this limit; its positive retained-loss gap may be arbitrarily small but does not depend on $r$.

### 17.3. Extracting one allocation for each exact output

Consider an admissible family with (120). Choose a sequence tending to zero along which normalized regret attains its lower limit. For all sufficiently small $r$, the expected stopping time is finite and at most $(B+1)L_r$. For every nonempty $S \subseteq [n]$ and every arm $j$, define

$$
p_{S,r}=P_\mu(S_r=S),\qquad
w_{S,j,r}=\frac{\mathbb E_\mu[N_j\mathbf1_{\{S_r=S\}}]}{L_r}.
$$

There are finitely many coordinates. After taking a subsequence, all of them converge to numbers $p_S,w_{S,j}$. They obey

$$
\sum_Sp_S=1,\quad
\sum_S(n-|S|)p_S\ge k,\quad
\sum_S(n-|S|)^2p_S\le u\sum_S(n-|S|)p_S,
\tag{133}
$$

$$
\sum_{S,j}w_{S,j}\le B,
\tag{134}
$$

and

$$
\liminf_{r\downarrow0}\frac{R_\mu(A_r)}{L_r}
=\sum_{S,j}(q-\mu_j)w_{S,j}.
\tag{135}
$$

Let $\Delta_{\min}=\min_{i\ne b}\Delta_i>0$. Deleting $b$ incurs retained loss at least $\Delta_{\min}$, so

$$
P_\mu(b\notin S_r)\le r/\Delta_{\min}.
$$

It follows that $p_S=0$ whenever $b \notin  S$. Those outputs may still carry nonzero limiting conditional sampling weight; we discard that weight. More generally, discard all weight on every $S$ with $p_S=0$, and discard all weight on $S=[n]$. This can only reduce the time and regret totals, does not change (133), and cannot hurt any information constraint with a positive right side.

For every remaining $S$, (132) implies, for **each** fixed interior alternative $\lambda$ with $g_\lambda(S)>0$,

$$
\sum_jw_{S,j}\operatorname{kl}(\mu_j,\lambda_j)\ge p_S.
\tag{136}
$$

There is no uncountable subsequence-selection issue: the finite vector of counts already converges, and (132) can be applied to an arbitrary fixed alternative along that same subsequence. Thus

$$
\inf_{\lambda\in(0,1)^n:\ g_\lambda(S)>0}
\sum_jw_{S,j}\operatorname{kl}(\mu_j,\lambda_j)\ge p_S.
\tag{137}
$$

The next section evaluates this infimum and simplifies its sampling variables.

### 17.4. Exact alternative projection and domination by a best-arm anchor

Fix $S$ with $b \in  S$, put $E=[n]\setminus S$, and suppose $E$ is nonempty. Write $w_j=w_{S,j}$.

#### 17.4.1. Computing the wrong-output information

The output is wrong precisely when some $i \in  E$ satisfies

$$
\lambda_i>\max_{j\in S}\lambda_j.
$$

For each candidate $i$, all other excluded-arm means may be left unchanged. Fixing $\lambda_i=z \in  (0,1)$, the infimum over a retained arm's mean under the strict constraint $\lambda_j\lt z$ is

$$
\inf_{0\lt v\lt z}\operatorname{kl}(\mu_j,v)
=\begin{cases}
\operatorname{kl}(\mu_j,z),&\mu_j>z,\\
0,&\mu_j\le z.
\end{cases}
\tag{138}
$$

At equality, the value zero is approached from below; for $\mu_j>z$, the boundary value is also approached from below. This proves that strict alternatives have the same information infimum as the indicated closed-boundary projection. Consequently

$$
\inf_{\lambda:\ g_\lambda(S)>0}
\sum_jw_j\operatorname{kl}(\mu_j,\lambda_j)
=\min_{i\in E}I_{S,i}(w),
\tag{139}
$$

where

$$
I_{S,i}(w)=\inf_{z\in(0,1)}
\left\{w_i\operatorname{kl}(\mu_i,z)
+\sum_{j\in S:\ \mu_j>z}w_j\operatorname{kl}(\mu_j,z)\right\}.
\tag{140}
$$

The infimum may be restricted to the closed interval $[\mu_i,q]$. Indeed, when $z\lt \mu_i$, increasing $z$ to $\mu_i$ cannot increase the candidate term or any retained-arm projected term. This follows from

$$
\partial_z\operatorname{kl}(x,z)=\frac{z-x}{z(1-z)}
$$

while the term is active; it decreases to zero and remains zero after crossing $x$. When $z>q$, every retained-arm projected term is zero, and reducing $z$ to $q$ cannot increase the candidate term. The projected objective is continuous because an active retained-arm term vanishes at its switching point. Hence

$$
\boxed{
I_{S,i}(w)=\min_{z\in[\mu_i,q]}
\left\{w_i\operatorname{kl}(\mu_i,z)
+\sum_{j\in S:\ \mu_j>z}w_j\operatorname{kl}(\mu_j,z)\right\}.}
\tag{141}
$$

All endpoints in (141) are strictly inside $(0,1)$. No boundary-infinite KL issue is hidden here, even when some weights vanish.

#### 17.4.2. Moving every retained-arm weight to the true best

Define the reduced weights

$$
a_{E,i}=w_i\quad(i\in E),\qquad
c_E=\sum_{j\in S}w_j,\qquad p_E=p_S.
\tag{142}
$$

For each $z \in [\mu_i,q]$ and each retained arm $j$,

$$
\mathbf1_{\{\mu_j>z\}}\operatorname{kl}(\mu_j,z)
\le\operatorname{kl}(q,z).
\tag{143}
$$

If $\mu_j\le z$, the left side is zero. If $\mu_j>z$, this follows because $x \to  \operatorname{kl}(x,z)$ is increasing for $x\ge z$, and $\mu_j\le q$. Therefore, pointwise in $z$,

$$
w_i\operatorname{kl}(\mu_i,z)+c_E\operatorname{kl}(q,z)
\ge w_i\operatorname{kl}(\mu_i,z)
+\sum_{j\in S:\ \mu_j>z}w_j\operatorname{kl}(\mu_j,z).
$$

Taking the minima over the same interval and using (137), (139), and (141),

$$
J_i(a_{E,i},c_E)\ge I_{S,i}(w)\ge p_S=p_E.
\tag{144}
$$

Moving retained-arm weight to $b$ preserves total sampling weight exactly. It removes only nonnegative regret contributions, since the true best has zero regret per observation. Thus the transformed variables satisfy every constraint in (123), and their objective is no greater than (135). This proves (125). In particular, if (123) is infeasible, no admissible family can have a finite logarithmic sample coefficient at most $B$.

The direction of (144) is essential: placing retained observations at the best anchor makes each wrong-output alternative **at least as costly** in information. It is a domination argument for the lower bound, not a claim that an original policy already samples only its eventual excluded arms and one anchor.

### 17.5. Convexity, compactness, and normalizing a design

For every $i$, (121) writes $J_i$ as an infimum of linear functions of $(a,c)$. Consequently it is concave and positively homogeneous. It is coordinatewise nondecreasing because all coefficients in those linear functions are nonnegative. It is continuous on the full nonnegative quadrant: the minimizing interval is compact and contained in $(0,1)$, and both KL coefficient functions are bounded and continuous there. This also follows directly from a uniform Lipschitz bound in the weights on that fixed interval.

For positive $a,c$, $J_i(a,c)>0$, since a sum of two positively weighted KL terms could vanish only at the impossible equality $z=\mu_i=q$. If either weight is zero, its minimum is zero. Hence a positive-probability nonempty output necessarily has

$$
a_{E,i}>0\quad(i\in E),\qquad c_E>0.
\tag{145}
$$

The constraint $p_E\le J_i(a_{E,i},c_E)$ is a hypograph constraint for a concave function, so it is convex and closed. All other constraints in (123) are linear. At a finite $B$, the probability coordinates lie in a simplex and each sampling coordinate lies in $[0,B]$; the feasible set is therefore compact. The continuous linear objective has a minimizer whenever the set is nonempty.

The program deliberately permits positive weights when $p_E=0$, so its feasible set stays closed. Such weights can always be set to zero: the associated information constraints then read $0\ge 0$, and time and regret only decrease. We call the resulting design canonical. An objective-minimizing design may be chosen canonical, and the upper construction below starts from one.

Feasibility occurs for some finite $B$: choose any set $E$ of size $k$, put $p_E=1$, and give its anchor and all candidates a sufficiently large common weight $t$. Since $J_i(t,t)=tJ_i(1,1)>0$, every information constraint eventually holds. Its output moments are $\mathbb E D=k$ and $\mathbb E D^2=k^2\le uk$.

### 17.6. A uniformly valid policy for an arbitrary feasible design

Fix a canonical feasible design. Its reference mean vector, reference anchor $b$, probabilities, and allocations are constants in the policy's specification. The policy can be run on any actual collection of bounded reward laws without knowing their means.

It is enough to describe $0\lt r\le e^{-1}$. For $e^{-1}\lt r\lt 1$, use the same pre-drawn output size and the fallback below. For $r\ge1$, pre-draw that size and return any corresponding nonempty set with zero observations; the retained loss is at most one. Set

$$
L=\log(1/r),\quad \rho=L^{-1/8},\quad Q=\lceil L^2\rceil,
$$

$$
x_0=\log\frac{8n}{r},\qquad
\beta=x_0+4\log(x_0+1)+\log100,
\qquad \beta_C=\log\frac{8n}{r}.
\tag{146}
$$

All stages use fresh observations. Tie-breaking is fixed in advance.

#### 17.6.1. The complete procedure

1. **Pre-draw the output size and proposed excluded set.** Draw $E$ with probabilities $p_E$, independently of all reward streams. Put $d=|E|$. If $E$ is empty, return $[n]$ immediately with zero observations.

2. **Main deterministic batches.** For a nonempty selected $E$, define

   $$
   \alpha_{E,i}=a_{E,i}/p_E,\qquad \gamma_E=c_E/p_E.
   $$

   Draw

   $$
   m_{E,i}=\left\lceil(1+\rho)\alpha_{E,i}L\right\rceil
   \quad(i\in E),\qquad
   m_{E,b}=\left\lceil(1+\rho)\gamma_EL\right\rceil
   \tag{147}
   $$

   observations from each candidate and the shared anchor. These are deterministic counts conditional on the independent draw of $E$. For each $i \in  E$, with empirical means $\widehat\mu_i,\widehat\mu_b$, put

   $$
   \widehat z_i=
   \frac{m_{E,i}\widehat\mu_i+m_{E,b}\widehat\mu_b}
   {m_{E,i}+m_{E,b}},
   $$

   $$
   Z_i=m_{E,i}\operatorname{kl}(\widehat\mu_i,\widehat z_i)
   +m_{E,b}\operatorname{kl}(\widehat\mu_b,\widehat z_i).
   \tag{148}
   $$

   A candidate certifies if $\widehat\mu_i\lt \widehat\mu_b$ and $Z_i>\beta$. If every candidate certifies, return $[n]\setminus E$. Otherwise enter recovery.

3. **Fresh recovery.** Draw $Q$ new observations from every arm. Let $\bar\mu_j$ be their empirical means and set

   $$
   h_C=\sqrt{\frac{\beta_C}{2Q}},\qquad
   \ell_j=\max\{0,\bar\mu_j-h_C\},\qquad
   U_j=\min\{1,\bar\mu_j+h_C\}.
   $$

   Choose an empirical largest arm $h$. If at least $d$ arms satisfy $U_i\lt \ell_h$, delete any $d$ such arms and return their complement. Otherwise enter fallback.

4. **Fresh finite fallback.** Take

   $$
   t_F=\left\lceil\frac{32}{r^2}\log\frac{8n}{r}\right\rceil
   \tag{149}
   $$

   new observations from every arm. Return any set of size $n-d$ containing an empirical best arm from these new observations.

Every branch has exactly $D=d$, even if the main proposed excluded set is abandoned. Thus for every actual instance,

$$
\mathbb E_\nu D=\sum_Ed_Ep_E,
\qquad \mathbb E_\nu D^2=\sum_Ed_E^2p_E.
\tag{150}
$$

The required output moments hold exactly and uniformly. Outputs are nonempty because $d\le n-1$. Each positive-probability conditional allocation is finite, and there are finitely many possible draws of $E$, so

$$
\tau_r\le
\max_{E:p_E>0,E\ne\varnothing}
\left(m_{E,b}+\sum_{i\in E}m_{E,i}\right)
+nQ+nt_F
\tag{151}
$$

on every sample path; an empty maximum can be interpreted as zero. Almost-sure stopping, indeed a deterministic finite cap, holds on every instance.

#### 17.6.2. A fixed-time ordered GLR bound for arbitrary bounded rewards

For independent $[0,1]$ observations with common mean $v$, convexity gives

$$
\mathbb E e^{\theta X}\le1-v+ve^\theta.
$$

The exponential Markov inequality optimized over positive or negative $\theta$ yields the Bernoulli-KL empirical upper and lower tail inequalities. Hence, for $m$ observations,

$$
\Pr\{m\operatorname{kl}(\widehat v,v)>x\}\le2e^{-x},
\qquad x\ge0.
\tag{152}
$$

Endpoint means give constant rewards and satisfy the same statement.

For independent nonnegative variables $X,Y$ each satisfying (152), and $\beta>1$, put $\theta=1-1/\beta$. The tail-integral identity gives

$$
\mathbb E e^{\theta X}
=1+\theta\int_0^\infty e^{\theta x}\Pr(X>x)\,dx
\le1+\frac{2\theta}{1-\theta}\le2\beta.
$$

Thus

$$
\Pr(X+Y>\beta)\le4e\beta^2e^{-\beta}.
\tag{153}
$$

Consider a candidate and anchor with sample counts $m,M$, empirical means $a\lt c$, and pooled mean $z=(ma+Mc)/(m+M)$. The function

$$
f(v,w)=m\operatorname{kl}(a,v)+M\operatorname{kl}(c,w)
$$

is convex in its second-argument parameters. At $(z,z)$, its gradient equals $(\kappa,-\kappa)$, where

$$
\kappa=\frac{mM(c-a)}{(m+M)z(1-z)}>0.
$$

Therefore $f(v,w)\ge f(z,z)+\kappa(v-w)\ge f(z,z)$ whenever $v\ge w$. If the candidate's true mean is at least the anchor's true mean, its ordered statistic is consequently bounded by

$$
Z\le m\operatorname{kl}(\widehat v,v)
+M\operatorname{kl}(\widehat w,w).
\tag{154}
$$

Endpoint true means are handled by the extended KL convention or continuity; endpoint empirical means still give an interior pooled mean whenever $a\lt c$. The candidate and anchor samples are independent, so (153) applies to (154). A false ordered certificate at these fixed counts has probability at most $4e\beta^2 e^{-\beta}$ for all bounded reward laws.

For the threshold in (146), $x_0\ge 1$, and

$$
\beta\le5(x_0+1)\le\tfrac52(x_0+1)^2.
$$

It follows that

$$
4e\beta^2e^{-\beta}
=e^{-x_0}\frac{4e\beta^2}{100(x_0+1)^4}
\le\frac e4e^{-x_0}\lt e^{-x_0}.
\tag{155}
$$

Conditional on the independent draw of $E$, each pair has deterministic sample counts and independent arm streams. Comparisons may share the same anchor; a union bound needs no independence across comparisons. No conditioning on the observed anchor data is used in the two-stream argument.

#### 17.6.3. Uniform expected retained loss

Conditional on any nonempty selected $E$, the probability of any false main certificate is at most

$$
|E|e^{-x_0}\le ne^{-x_0}=r/8.
$$

When all main certificates are true, every excluded arm has true mean strictly below the retained anchor, so the output contains a true optimal arm. The main-stage contribution to expected retained loss is therefore at most $r/8$.

Conditional on every pre-recovery history, Hoeffding's inequality for the fresh recovery streams gives

$$
\Pr\{\text{some recovery interval fails to cover}\}
\le2ne^{-\beta_C}=r/4.
$$

If all intervals cover, every recovery-deleted arm is strictly worse than a retained anchor; recovery then incurs zero retained loss. Its contribution is at most $r/4$.

Conditional on every pre-fallback history, the fresh fallback observations satisfy

$$
\Pr\left\{\max_j|\widehat\nu_j^F-\nu_j|>r/8\right\}
\le2n e^{-t_Fr^2/32}\le r/4.
$$

On the complementary event, the retained empirical best is within $r/4$ of the true best. Since loss is at most one, conditional fallback expected loss is at most $r/4+r/4=r/2$.

Summing the three possible output-stage contributions proves

$$
\sup_\nu\mathbb E_\nu\left[\nu_*-\max_{i\in S}\nu_i\right]
\le r/8+r/4+r/2=7r/8\le r.
\tag{156}
$$

This proof includes ties, endpoint means, arbitrary reference constants, and every permitted value of the pre-drawn deletion count.

### 17.7. Exact leading coefficients at the reference instance

Fix the reference instance $\mu$ used in the design. For each positive-probability nonempty $E$, homogeneity and feasibility give

$$
J_i(\alpha_{E,i},\gamma_E)
=\frac{J_i(a_{E,i},c_E)}{p_E}\ge1.
\tag{157}
$$

All the $\alpha$ and $\gamma$ appearing in (157) are strictly positive, by (145). There are finitely many such coordinates, so they have a positive minimum and a finite maximum.

#### 17.7.1. Main failure has exponentially small probability in $L^{3/4}$

The true-means version of the normalized statistic at the rounded sample counts satisfies

$$
J_i(m_{E,i}/L,m_{E,b}/L)
\ge(1+\rho)J_i(\alpha_{E,i},\gamma_E)
\ge1+\rho.
\tag{158}
$$

Here rounding only increases the weights, and $J_i$ is coordinatewise nondecreasing.

The empirical statistic is a smooth function of its two empirical means in a fixed interior neighborhood of $(\mu_i,q)$. To make this explicit, with $H(v)=-v \log  v-(1-v)\log (1-v)$,

$$
J(a,c;v,w)=(a+c)H\left(\frac{av+cw}{a+c}\right)
-aH(v)-cH(w).
\tag{159}
$$

On a compact interior interval containing every sufficiently close empirical mean, $H'$ is bounded. The normalized weights in (158) are uniformly bounded. Thus a common finite constant $K$, valid for all finitely many selected pairs and all sufficiently large $L$, bounds the change in normalized statistic by

$$
K\left(|\widehat\mu_i-\mu_i|+|\widehat\mu_b-q|\right).
$$

Choose a fixed $\eta>0$ small enough that $2K \eta\le 1/4$. If all main empirical means differ from their true means by at most $\eta \rho$, then for large $L$ the empirical ordering is correct and

$$
Z_i/L\ge1+3\rho/4.
$$

Since

$$
\beta/L=1+O(\log L/L),\qquad
\rho=L^{-1/8},
$$

this exceeds $\beta/L$ eventually. Hoeffding's inequality and the positive minimum allocation give constants $C,c>0$, depending only on the fixed design and reference instance, for which

$$
\Pr_\mu(\text{main fails}\mid E)
\le C\exp(-cL\rho^2)
=C\exp(-cL^{3/4})
\tag{160}
$$

for every positive-probability nonempty $E$, for sufficiently large $L$. The constants can be chosen common because there are only finitely many such sets. Therefore

$$
nQ\Pr_\mu(\text{recovery invoked})=o(L).
\tag{161}
$$

#### 17.7.2. Recovery suppresses the long fallback

Let $\Delta_{\min}=\min_{i\ne b}(q-\mu_i)>0$. For sufficiently large $L$, $h_C\le \Delta_{\min}/8$. If every recovery mean is within $\Delta_{\min}/8$ of its true mean, the empirical anchor is $b$ and all $n-1$ suboptimal arms satisfy $U_i\lt \ell_b$. Thus recovery can meet every possible positive pre-drawn count $d\le n-1$.

Conditional on any pre-recovery history, its observations are fresh, so

$$
\Pr_\mu(\text{recovery fails}\mid\text{pre-recovery history})
\le2n\exp(-\Delta_{\min}^2Q/32).
\tag{162}
$$

Since $nt_F=O_n(e^{2L}L)$ and $Q=\lceil L^2\rceil$,

$$
\mathbb E_\mu[\text{fallback samples}]
\le nt_F\,2n e^{-\Delta_{\min}^2Q/32}=o(L).
\tag{163}
$$

Regret is bounded above by sample count, so (161) and (163) also make all recovery and fallback regret negligible after division by $L$.

#### 17.7.3. Completing attainment

The main phase always takes its full deterministic batches conditional on $E$. Its expected total sample count is exactly

$$
\sum_{E\ne\varnothing}p_E
\left(m_{E,b}+\sum_{i\in E}m_{E,i}\right)
=(1+\rho)L\sum_{E\ne\varnothing}
\left(c_E+\sum_{i\in E}a_{E,i}\right)+O_n(1).
\tag{164}
$$

The reference anchor is the true best and contributes zero regret. The expected main-phase regret is similarly

$$
(1+\rho)L\sum_{E\ne\varnothing}\sum_{i\in E}
\Delta_i a_{E,i}+O_n(1).
\tag{165}
$$

Equations (161)--(165), together with $\rho\to 0$, prove (126)--(127). Taking a canonical minimizer of (123) proves the upper direction of (124), including the boundary where its total sample weight is exactly $B$. Inflation affects finite-$r$ counts but vanishes in the limiting coefficient. No deterministic finite-$r$ cap of the form $BL$ is claimed.

This completes Theorem 9.

### 17.8. Direct consequences for the regret floor

Put

$$
d_i=\operatorname{kl}(\mu_i,q),\qquad
\chi_i=\Delta_i/d_i,
$$

and let $C_k(\mu)$ be the sum of the $k$ smallest $\chi_i$, including multiplicities.

For finite $a,c$ with $a>0,c>0$,

$$
J_i(a,c)\lt a\operatorname{kl}(\mu_i,q)=ad_i.
\tag{166}
$$

Indeed, evaluating the minimized objective at $z=q$ gives $ad_i$, but its derivative there is $a(q-\mu_i)/(q(1-q))>0$, so a sufficiently small decrease of $z$ gives a strictly lower value. Consequently, for every positive-probability nonempty output,

$$
a_{E,i}>p_E/d_i\quad(i\in E).
$$

Let $\pi_i=\sum_{E:i\in E}p_E$ be the marginal deletion probabilities. They lie in $[0,1]$ and have sum at least $k$. Hence every finite feasible design has

$$
\sum_{E,i\in E}\Delta_i a_{E,i}
>\sum_i\chi_i\pi_i\ge C_k(\mu).
\tag{167}
$$

The strict inequality holds because $\mathbb E D\ge k\ge 1$ forces at least one positive-probability nonempty output. Compact attainment therefore yields

$$
F_{k,u}(B;\mu)>C_k(\mu)
\quad\text{whenever }B\lt \infty\text{ and the program is feasible}.
\tag{168}
$$

The last non-strict inequality in (167) is the elementary linear optimization over $\pi_i \in [0,1]$ with total mass at least the integer $k$: place mass one on the $k$ cheapest coordinates.

Conversely, fix one set $E$ of the $k$ cheapest arms and put $p_E=1$. For any $\epsilon>0$, choose $a_i=(1+\epsilon)/d_i$. As $c\to \infty$, the pooled mean tends to $q$ and

$$
J_i(a_i,c)\longrightarrow a_i d_i=1+\epsilon.
$$

This limit follows, for example, by the identity

$$
J_i(a,c)=a\operatorname{kl}(\mu_i,q)
-(a+c)\operatorname{kl}\left(\frac{a\mu_i+cq}{a+c},q\right),
$$

whose last term tends to zero by a local quadratic bound on KL. Thus a finite common $c$ eventually makes all constraints hold. Its regret is $(1+\epsilon)C_k$, and its output has $D=k$. Therefore

$$
\lim_{B\to\infty}F_{k,u}(B;\mu)=C_k(\mu)
\tag{169}
$$

for every moment budget $u$. This confirms that the moment budgets share the same infinite-budget regret floor even though their finite-budget feasible regions can differ strictly. The quantitative $\Theta(1/B)$ approach rate in Theorem 8 is compatible with, and is sharpened in finite-budget value by, Theorem 9.

### 17.9. Exact moment-dependent feasibility threshold for three symmetric arms

Take

$$
n=3,\qquad k=1,\qquad \mu=(q,p,p),\qquad 0\lt p\lt q\lt 1,
\qquad 1\le u\le2.
$$

Arm $1$ is the best. Both bad arms have the same information function

$$
J(a,c)=\min_{z\in[p,q]}
\{a\operatorname{kl}(p,z)+c\operatorname{kl}(q,z)\}.
$$

Define

$$
T_1=\min_{a,c\ge0}\{a+c:J(a,c)\ge1\},
\tag{170}
$$

$$
T_2=\min_{a,c\ge0}\{2a+c:J(a,c)\ge1\}.
\tag{171}
$$

$T_1$ is the least conditional sample coefficient for excluding one specified bad arm; $T_2$ is that for excluding both and sharing one anchor batch.

#### 17.9.1. Optimizers exist and their sample-saving inequality is strict

Both problems have finite feasible points, since $J(t,t)=tJ(1,1)>0$. Restricting to a level set below any finite feasible objective makes the feasible set compact, so both minima are attained. Every optimizer has $a>0,c>0$; otherwise $J=0$. Also $J=1$ at an optimizer, because positive homogeneity would allow a simultaneous scale-down if $J>1$.

Let $(a_1,c_1)$ minimize (170). Then

$$
T_2\le2a_1+c_1=2T_1-c_1\lt 2T_1.
\tag{172}
$$

Let $(a_2,c_2)$ minimize (171). Since $a_2>0$,

$$
T_2=2a_2+c_2>a_2+c_2\ge T_1.
\tag{173}
$$

Thus

$$
\boxed{0\lt T_1\lt T_2\lt 2T_1.}
\tag{174}
$$

For the two-arm excluded set, allowing unequal allocations cannot improve (171). If $J(a_2',c)\ge 1$ and $J(a_3',c)\ge 1$, concavity gives

$$
J((a_2'+a_3')/2,c)\ge1,
$$

and replacing both allocations by their average preserves $a_2'+a_3'+c$. This proves the exact reduction to the symmetric objective $2a+c$.

#### 17.9.2. The exact threshold and a matching output law

**Corollary 9 (continuous strict moment dependence).** The smallest finite logarithmic sample coefficient for an admissible family at this fixed instance is

$$
\boxed{
B_{\min}(u)=(2-u)T_1+\frac{u-1}{2}T_2.}
\tag{175}
$$

In particular,

$$
V_{1,u}(B;(q,p,p))
\begin{cases}
=+\infty,&B\lt B_{\min}(u),\\
\lt +\infty,&B\ge B_{\min}(u).
\end{cases}
\tag{176}
$$

The threshold is attained. It is an affine, continuous, strictly decreasing function of $u$ on $[1,2]$.

**Lower proof.** Let $s$ be total probability of singleton excluded sets, and $t$ the probability of excluding both bad arms. Write $m=\mathbb E D=s+2t$. The output moment constraints give

$$
m\ge1,\qquad s+4t\le u(s+2t),
\quad\text{hence}\quad 0\le t\le\frac{u-1}{2}m.
\tag{177}
$$

By homogeneity, every singleton output of probability $p_E$ costs at least $p_ET_1$ in sampling weight. Every double output costs at least $p_ET_2$, using the symmetrization just proved. Hence every feasible design has total sampling weight at least

$$
\begin{aligned}
sT_1+tT_2
&=mT_1+t(T_2-2T_1)\\
&\ge m\left[T_1+\frac{u-1}{2}(T_2-2T_1)\right]\\
&=m\left[(2-u)T_1+\frac{u-1}{2}T_2\right]\\
&\ge B_{\min}(u).
\end{aligned}
\tag{178}
$$

The middle inequality uses the strict negative sign $T_2-2T_1\lt 0$; the last uses $m\ge 1$ and positivity of the bracket. Theorem 9 then rules out an admissible family with smaller coefficient.

**Attainment.** Choose

$$
p_\varnothing=p_{\{2,3\}}=\frac{u-1}{2},
\qquad
p_{\{2\}}=p_{\{3\}}=\frac{2-u}{2}.
\tag{179}
$$

For each singleton $E$, use its probability times the one-candidate optimizer $(a_1,c_1)$. For $E=\{2,3\}$, give each candidate weight $p_Ea_2$ and the shared anchor weight $p_Ec_2$. The information constraints follow from homogeneity. The probabilities have

$$
ED=1,\qquad ED^2=u,
$$

and their total sample weight is exactly (175). Theorem 9 supplies a uniformly valid family attaining that coefficient. Its regret coefficient is finite, explicitly

$$
(q-p)\bigl[(2-u)a_1+(u-1)a_2\bigr].
\tag{180}
$$

This is an attainable regret at the time threshold, without requiring a uniqueness assertion about the two minimizers. Finally, the slope in (175) is $T_2/2-T_1\lt 0$, proving the claimed strict monotonicity.

The equivalent thinning interpretation is also useful. Any feasible design with $\mathbb E D=m\ge 1$ can scale every nonempty-output probability and its sampling weights by $1/m$, putting the remaining probability on the empty excluded set. Homogeneity preserves information feasibility, output moments remain admissible, and $\mathbb E D$ becomes one. At $\mathbb E D=1$, probabilities necessarily satisfy $p_{\mathrm{double}}=p_{\varnothing}=t$, total singleton probability $1-2t$, and $0\le t\le (u-1)/2$; strict sharing savings force the largest permitted $t$.

At $u=1$, the moment constraints themselves force $D=1$ almost surely on every instance. At $u=2$, the optimal law has probability one half of keeping all arms with no samples and one half of deleting both bad arms after a shared-anchor test. The separation

$$
B_{\min}(2)=T_2/2\lt T_1=B_{\min}(1)
$$

is therefore a strict noisy-information resource obstruction, even though the infinite-budget regret floor is the same

$$
C_1(\mu)=\frac{q-p}{\operatorname{kl}(p,q)}
$$

throughout $u \in [1,2]$.


For a numerical illustration, take $(q,p)=(0.8,0.2)$. Solving the two one-dimensional information maximizations gives $T_1\approx5.188208568948$ and $T_2\approx7.544003090167$. Substitution into the exact formula (175) gives:

| $u$ | $B_{\min}(u)$, approximately | Probabilities for $D=0,1,2$ |
| ---: | ---: | --- |
| $1$ | $5.188208568948$ | $(0,1,0)$ |
| $1.5$ | $4.480105057016$ | $(1/4,1/2,1/4)$ |
| $2$ | $3.772001545084$ | $(1/2,0,1/2)$ |

These rounded values illustrate the symbolic theorem; the exact threshold is (175). The sampling coefficient is measured relative to $\log(1/r)$, and the comparison fixes the means and dimension.

### 17.10. Exact reduction to nested output sets

Fix the setting of the exact conditional-frontier theorem. Write the suboptimal arms in nondecreasing mean order:
$$
\mu_{\pi_1}\le\cdots\le\mu_{\pi_N}\lt q,\qquad N=n-1,
$$
with a fixed tie rule, and let $G_d=\{\pi_1,\ldots,\pi_d\}$, $G_0=\varnothing$.

**Proposition 6 (Nested outputs suffice).** The finite-budget convex program has the same value when its output probabilities are restricted to the $n$ nested complements $[n]\setminus G_d$, $0\le d\le N$. Thus its exact value is given by a convex program with $O(n^2)$ variables and information constraints. This is a dimension statement, not a bit-complexity bound for real-valued inputs.

**Proof.** For a candidate mean $x\lt q$, define
$$
J(a,c;x,q)=\min_{z\in[x,q]}
\{a\operatorname{kl}(x,z)+c\operatorname{kl}(q,z)\}.
$$
Fix a regret weight $t>0$ and anchor weight $c>0$, and write
$$
I_t(x)=J\left(\frac{t}{q-x},c;x,q\right).
$$
The unique minimizing point is
$z(x)=(a(x)x+cq)/(a(x)+c)\in(x,q)$ with $a(x)=t/(q-x)$.
Direct differentiation, or the envelope identity at this unique smooth minimizer, gives
$$
\begin{aligned}
I_t'(x)
&=\frac{t}{(q-x)^2}
\left[
\operatorname{kl}(x,z)
+(q-x)\log\frac{x(1-z)}{z(1-x)}
\right]\\
&=\frac{t}{(q-x)^2}
\left[\operatorname{kl}(q,z)-\operatorname{kl}(q,x)\right]\lt 0.
\end{aligned}
$$
The final strict inequality follows because $x\lt z\lt q$ and
$\partial_y\operatorname{kl}(q,y)=(y-q)/(y(1-y))\lt 0$ for $y\lt q$.
If $t=0$ or $c=0$, the information value is zero and the corresponding weak monotonicity is immediate. Therefore, for $x'\le x\lt q$ and $a,c\ge0$,
$$
J\left(a\frac{q-x}{q-x'},c;x',q\right)
\ge J(a,c;x,q).
$$
Replacing a tested candidate by one with a smaller mean preserves its regret weight, weakly reduces its sample weight, and weakly increases information against the same anchor.

Now take an arbitrary canonical feasible design. For each nonempty excluded set $E$ of size $d$, pair every arm in $E\setminus G_d$ with a distinct arm in $G_d\setminus E$. Every newly inserted mean is no larger than every removed mean. Keep the anchor weight $c_E$ and probability $p_E$. Keep weights on common arms, and for each pair $i\mapsto j$ set
$$
\widetilde a_{E,j}=a_{E,i}\frac{q-\mu_i}{q-\mu_j}.
$$
The inequality just proved gives
$J_j(\widetilde a_{E,j},c_E)\ge p_E$.
All $d$ constraints remain valid. This transformation preserves the regret objective exactly and weakly reduces total sample weight.

Several original sets now use the same $G_d$. Aggregate them by
$$
p_d=\sum_{E:|E|=d}p_E,\qquad
c_d=\sum_{E:|E|=d}c_E,\qquad
a_{d,j}=\sum_{E:|E|=d}\widetilde a_{E,j}\quad(j\in G_d).
$$
The function $J_j$ is concave and positively homogeneous, hence superadditive:
$$
J_j\left(\sum_E\widetilde a_{E,j},\sum_Ec_E\right)
\ge\sum_E J_j(\widetilde a_{E,j},c_E)
\ge\sum_E p_E=p_d.
$$
The two output moments are unchanged. The time constraint remains satisfied and the regret objective is unchanged. The resulting design uses only the nested sets.

Conversely, any feasible nested design is a feasible full design. The two optimal values are equal, including infeasibility. The reduced variables are $p_0,\ldots,p_N$, $c_1,\ldots,c_N$, and $a_{d,\pi_i}$ for $1\le i\le d\le N$. There are $N(N+1)/2$ information constraints, and all remaining constraints are linear. Compact attainment follows either directly or from the original program and the reduction. This proves the proposition.

An explicit display of the reduced program is
$$
\begin{aligned}
\min\quad &\sum_{d=1}^N\sum_{i=1}^d(q-\mu_{\pi_i})a_{d,\pi_i}\\
\text{subject to}\quad&
p_d\ge0,\quad \sum_{d=0}^N p_d=1,\quad
\sum_{d=0}^Ndp_d\ge k,\quad
\sum_{d=0}^Nd^2p_d\le u\sum_{d=0}^Ndp_d,\\
&a_{d,\pi_i},c_d\ge0,\qquad
J_{\pi_i}(a_{d,\pi_i},c_d)\ge p_d\quad(1\le i\le d\le N),\\
&\sum_{d=1}^N\left(c_d+\sum_{i=1}^d a_{d,\pi_i}\right)\le B.
\end{aligned}
$$

The result states existence of an optimal nested design. It does not assert that every optimal design has nested support, that every optimum is unique, or that a finite-$r$ adaptive algorithm must have nested outputs on its recovery paths.

## 18. Universal attainment of the exact finite-budget frontier

**Theorem 10 (universal pointwise attainment at a finite sample coefficient).** Fix integers $n\ge 2$ and $1\le k\le n-1$, a moment budget $k\le u\le n-1$, and a finite number $B>0$. There is a family of policies $A_r^{B,k,u}$, depending on $n,k,u,B,r$ and not on the unknown reward instance, with the following properties.

For every $r>0$ and every product of independent iid reward streams supported on $[0,1]$, the policy has a deterministic finite upper bound on its number of observations, returns a nonempty set $S$, and, with $D=n-|S|$, satisfies

$$
\mathbb E_\nu\left[\nu_*-\max_{i\in S}\nu_i\right]\le r,
\qquad\mathbb E_\nu D\ge k,
\qquad\mathbb E_\nu D^2\le u\,\mathbb E_\nu D.
\tag{181}
$$

For every fixed interior Bernoulli instance $\mu$ with a unique best arm at which the conditional program is feasible, $F_{k,u}(B;\mu)<\infty$, the **same family** satisfies

$$
\boxed{
\limsup_{r\downarrow0}\frac{\mathbb E_\mu\tau_r}{\log(1/r)}\le B,
\qquad
\lim_{r\downarrow0}\frac{R_\mu(A_r^{B,k,u})}{\log(1/r)}
=F_{k,u}(B;\mu).}
\tag{182}
$$

The statement includes instances at the boundary of finite-budget feasibility. Its convergence is pointwise in the instance; it does not assert a uniform rate over shrinking gaps, boundary means, or growing dimension.

**Construction and proof outline.** A negligible pilot stage determines a candidate anchor and a shrinking confidence box. The policy solves a conservative version of the conditional program using each candidate's upper mean and the anchor's lower mean, allows a vanishing relative enlargement of the sample budget, and caps every conditional allocation. It samples a proposed excluded set according to the program's output probabilities and verifies it with fresh fixed-time ordered GLR tests. Fresh recovery and finite fallback stages preserve correctness at every actual instance. The deletion count is fixed after the pilot and is preserved on every subsequent branch, so conditional feasibility of the program implies the required output moments without an accuracy assumption on the pilot.

At a fixed feasible instance, a fixed optimal design has finite conditional allocations. A vanishing inflation makes this design feasible for every sufficiently accurate pilot, including when its original sample weight is exactly $B$. The caps eventually accommodate it. The pilot objective converges to the true regret objective, and the fresh tests fail so rarely that recovery and fallback contribute $o(\log (1/r))$ expected samples and regret. A measurable optimizer is selected by a compact convex penalty construction. Appendix E supplies the complete proof.

## 19. Relation to earlier resource and identification frontiers

The closest problem source is best-arm retention [1]. Its Conjecture 17 concerns uniform regret with a fixed-size retained list and explicitly raises adaptive stopping as a possible way to improve the existing upper bounds. Sections 2–6 answer that question within its original bounded-reward model. Sections 13–15 ask a further question: how much output dispersion or running-time capacity is required to obtain the advantage of averaging list size? Endpoint formulas alone do not determine that dependence. Lemma 9 forces truncated effort from a second output moment, and Lemma 8 converts that effort into regret without requiring that activity occur with constant probability.

Random-sized subsets and their moments have substantial precedents. Van der Laan [13] considers subset-size variation in selection, while Zhang and Chen [8–9] analyze curtailed random-sized subset procedures. The notions of random output size, expected size, variance, and initial randomization are therefore not new. The present contribution in this direction is the all-policy minimax law in (69), with exact endpoint classes and a common regret/sample witness, together with the discrete all-policy optimum (92). Working memory in streaming bandits [3] is a different resource: a final output-moment condition does not restrict the arms accessible during sampling, and no streaming theorem is inferred from it.

Several papers already study tradeoffs between identifying an arm and incurring regret. Yang, Tan and Jin [4] treat fixed-confidence, single-recommendation identification in one-parameter exponential families and establish an asymptotic cost of regret-optimal identification in expected time. Zhang and Ying [14] analyze fast commitment and regret over a fixed total horizon, including rewards after commitment. Zhong, Cheung and Tan [15] prove fixed-horizon risk–regret bounds for single-arm identification. Qin and Russo [16] characterize experiment-length and deployment-regret tradeoffs in an asymptotic adaptive-experiment model. These are direct precedents for the general aim of combining decision accuracy, time, and regret. Sections 13–15 give finite-parameter, worst-case list-retention rates in the expected-gap criterion, with simultaneous control of output dispersion, a maximum pull count, and squared duration. Model distinctions alone do not imply superiority to those results; the new content is the matched budget dependence and the all-policy lower-bound obstruction.

Deadline-constrained identification [17] and variability–regret tradeoffs [18] are also relevant comparisons. The deadline in (78) bounds the total number of pulls of an individual sequential run, whereas [17] studies a deadline through parallel sampling and adaptive rounds. The variability in (67) concerns the final deletion count, while [18] studies variability of arm allocations. Theorem 5 does not imply their claims or a high-probability regret frontier. It quantifies the particular tail resources required by list-size randomization. For $n=s^2$, $k=1$, and $\varepsilon=s^{-1}$, the optimal mean sample order is $s^2$ across the output continuum, while its low-regret endpoint requires maximum-duration and squared-duration orders $s^4$ and $s^6$ as $s\to\infty$. Those necessities and their joint attainment are not consequences of comparing two scalar endpoint optima.

The exact search analysis uses elementary null-path coupling and convex envelopes, not a claim that randomized search is new; see [12] for broader search-game context. Its specific content is the exact elimination of the moment-constrained pair distribution, the four-state optimizer, the treatment of noninteger dispersion, and the linear arithmetic-operation algorithm. The nonlinear tradeoff in the underlying parameters includes an integrality effect illustrated by (103).

The literature comparison uses the primary materials retrieved through 27 November 2026. The full texts of [4], [13–18], and the author version of [3] were inspected. The final publisher text of [3] was unavailable; [8] was available through publisher model and abstract material, without its full proof. The official title and acceptance metadata for [7] were verified, but its abstract and full text remained inaccessible. No theorem from those unavailable materials supports a proof here. These source-specific limitations remain relevant to priority assessment. The comparison does not certify worldwide priority or external peer-review acceptance.


The fixed-instance question is explicitly left open in [1, §5]. For a single retained arm, however, the regret constant and the need for superlogarithmic sampling are already established by [4]. General multiple-correct-answer exploration is studied in [10], and cost-aware sequential testing in [19] allows zero observation costs. Theorem 7 identifies the cheapest-$k$ deletion face for retention under an expected retained-gap constraint, proves that any prescribed divergent overhead suffices, and combines that pointwise limit with the uniform output/time resource bounds. These claims preserve the known single-answer endpoint rather than presenting it as new.

The reciprocal-budget mechanism also has direct precedents. Qin and Russo [16, §5.6 and Appendix K] give parameterized experiment-length/deployment-regret frontiers, including a Gaussian inverse-slack relation and an exponential-family characterization. Zhang and Ying [14, Theorem 3 and Appendix B.5] quantify the time cost of near-optimal regret in their commitment model. Theorem 8 does not claim the general $1/B$ mechanism as new. Its role is a uniform-across-output-classes rate statement for this retention criterion. The additional exact conclusion is Theorem 9: output-event-conditioned information, moment constraints on the output law, and a common best-arm anchor give the entire finite-budget value against fully adaptive policies. Corollary 9 turns that characterization into an exact noisy feasibility threshold, with a strict benefit from dispersion even though the infinite-budget regret floor is unchanged.

Conditioning a lower bound on the final answer is already used in Degenne and Koolen [10, Appendix B.5]; that technique and the multiple-correct-answer formulation are not claimed as new. Here the conditional probabilities and sampling weights are retained jointly under output-moment, time, and regret constraints, rather than minimized over a single easiest answer. Proposition 6 additionally shows that the optimal design can use nested excluded sets, reducing the full answer-indexed program to quadratic size.

Huang, Hou and Tan [20, Appendix F] prove a uniform frequentist abstention result despite their paper's primarily Bayesian title. For Gaussian rewards, their Theorem 7 and Proposition 36 identify the leading sample coefficient as $(1-\alpha)H(\mu)$ under an abstention allowance $\alpha$, attained by initial random abstention and classical identification. Thus the sampling benefit of a full-retention/one-arm mixture has a direct predecessor. Theorem 9 instead retains all intermediate list sizes, the first two moments of their distribution, and the joint regret/time objective. Corollary 9 resolves their interaction in a symmetric noisy instance; it does not present random abstention itself as new.


Theorem 10 strengthens the pointwise infimum characterization by constructing a single mean-agnostic policy family attaining it at every fixed feasible instance, including boundary budgets. Its proof controls vanishing output probabilities, conditional moment feasibility, exact measurable optimization, and recovery costs. The convergence is pointwise; neither a uniform gap-independent logarithmic sample cap nor a polynomial running-time guarantee for the policy is inferred.

## References

1. Houshuang Chen, Yuchen He, and Chihao Zhang. *On the Problem of Best Arm Retention*. Theoretical Computer Science 1041 (2025), 115213. Inspected version: [arXiv:2504.11866, v1](https://arxiv.org/pdf/2504.11866), particularly §2.3, Algorithms 5-6, Theorem 4, and Conjecture 17. [DOI](https://doi.org/10.1016/j.tcs.2025.115213).
2. Tor Lattimore and András György. *Mirror Descent and the Information Ratio*. COLT 2021, Proceedings of Machine Learning Research 134. [Official full text](https://proceedings.mlr.press/v134/lattimore21b/lattimore21b.pdf), Theorem 11 and Appendix D.
3. Yuchen He, Zichun Ye, and Chihao Zhang. *Understanding Memory-Regret Trade-Off for Streaming Stochastic Multi-Armed Bandits*. SODA 2025, pp. 3450–3485. [DOI](https://doi.org/10.1137/1.9781611978322.114). Inspected full version: [arXiv:2405.19752v2](https://arxiv.org/abs/2405.19752v2); publisher metadata and abstract also inspected. No streaming conclusion is inferred here.
4. Junwen Yang, Vincent Y. F. Tan, and Tianyuan Jin. *Best Arm Identification with Minimal Regret*. Journal of Machine Learning Research 27(86), 2026, 1-41. [Official full text](https://jmlr.org/papers/volume27/24-1612/24-1612.pdf). Its fixed-confidence, single-arm, exponential-family asymptotics are different from the finite-parameter retention criterion studied here.
5. Emilie Kaufmann, Olivier Cappé, and Aurélien Garivier. *On the Complexity of Best-Arm Identification in Multi-Armed Bandit Models*. Journal of Machine Learning Research 17(1), 2016, 1-42. [Official full text](https://www.jmlr.org/papers/volume17/kaufman16a/kaufman16a.pdf), Lemma 1 and Appendix A.1.
6. Anonymous authors. *Online Learning with Recency: Algorithms for Sliding-Window Streaming Multi-Armed Bandits*. Retrieved manuscript marked as under review at ICLR 2026; acceptance not verified. [Official manuscript](https://openreview.net/pdf/105fe07a298b9d92e2e6207768510bc1024983c1.pdf) and [supplementary material](https://openreview.net/attachment?id=XuQfB6RqSd&name=supplementary_material). Only the stable model distinction is used; the versions are not merged into a single theorem claim.
7. Tianyuan Jin, Junwen Yang, and Vincent Y. F. Tan. *On Minimizing Regret in Fixed-Confidence ε-Best Arm Identification*. [Author publication page](https://vyftan.github.io/conf.html) lists NeurIPS 2026, December 2026, and links to [OpenReview](https://openreview.net/forum?id=48e13H6fg5). Official abstract and full text not retrieved; listed as an unresolved literature-access limitation, not as theorem evidence.
8. Yifang Zhang and Pinyuen Chen. *Curtailed procedures for binomial random-sized subset selection*. Journal of Biopharmaceutical Statistics 36(6), 2026, 1587–1614; first published online 12 November 2025. [Publisher](https://www.tandfonline.com/doi/full/10.1080/10543406.2025.2575945). Publisher abstract and indexed model/performance passages inspected; full proof not retrieved.
9. Yifang Zhang and Pinyuen Chen. *Adaptive Elimination in Curtailed Subset Selection: A Refined Procedure*. Mathematics 14(14), 2026, 2518. [Official text](https://www.mdpi.com/2227-7390/14/14/2518), published 13 July 2026.
10. Rémy Degenne and Wouter M. Koolen. *Pure Exploration with Multiple Correct Answers*. NeurIPS 2019. [Official text](https://papers.nips.cc/paper_files/paper/2019/file/60cb558c40e4f18479664069d9642d5a-Paper.pdf). [Complete author version, including Appendix B.5](https://arxiv.org/pdf/1902.03475).
11. Sébastien Bubeck, Rémi Munos, and Gilles Stoltz. *Pure Exploration in Multi-Armed Bandits Problems*. ALT 2009. [Author-hosted text](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/ALT09_BMS.pdf).
12. Thomas Lidbetter and Kyle Lin. *Searching for Multiple Objects in Multiple Locations*. [arXiv:1710.05332](https://arxiv.org/abs/1710.05332), 2017. [Journal DOI](https://doi.org/10.1016/j.ejor.2019.05.002).

13. Paul van der Laan. *Subset Selection: Robustness and Imprecise Selection*. Eindhoven University of Technology, COSOR memorandum 92-10, 1992. [Institutional full text](https://pure.tue.nl/ws/portalfiles/portal/2391823/376005.pdf), especially §4.
14. Qining Zhang and Lei Ying. *Fast and Regret Optimal Best Arm Identification: Fundamental Limits and Low-Complexity Algorithms*. NeurIPS 2023, Main Conference Track. [Official proceedings](https://proceedings.neurips.cc/paper_files/paper/2023/hash/35fdecdf8861bc15110d48fbec3193cf-Abstract-Conference.html). [DOI](https://doi.org/10.52202/075280-0732).
15. Zixin Zhong, Wang Chi Cheung, and Vincent Y. F. Tan. *Achieving the Pareto Frontier of Regret Minimization and Best Arm Identification in Multi-Armed Bandits*. Transactions on Machine Learning Research, 2023. Inspected [author version, arXiv:2110.08627v3](https://arxiv.org/pdf/2110.08627), Theorems 5.1 and 5.3; acceptance metadata verified on the author publication page.
16. Chao Qin and Daniel Russo. *Optimizing Adaptive Experiments: A Unified Approach to Regret Minimization and Best-Arm Identification*. [arXiv:2402.10592v2](https://arxiv.org/pdf/2402.10592), especially §5 and Appendix K, Proposition 22. This reference identifies the inspected preprint version.
17. Brijen Thananjeyan, Kirthevasan Kandasamy, Ion Stoica, Michael I. Jordan, Ken Goldberg, and Joseph E. Gonzalez. *PAC Best Arm Identification Under a Deadline*. [arXiv:2106.03221](https://arxiv.org/pdf/2106.03221). The inspected model includes parallel sampling and adaptive rounds.
18. Yilun Chen and Jiaqi Lu. *Bandit Allocational Instability*. [arXiv:2602.07472](https://arxiv.org/abs/2602.07472). Inspected full preprint; its variable is sampling-allocation variability rather than output-list size.

19. Di Wu, Chengshuai Shi, Ruida Zhou, and Cong Shen. *Cost-Aware Optimal Pairwise Pure Exploration*. AISTATS 2025, Proceedings of Machine Learning Research 258, 4492–4500. [Official proceedings and full text](https://proceedings.mlr.press/v258/wu25c.html). The answer partition, zero-cost observations, and regret specialization are compared in the text.

20. Yuqi Huang, Yunlong Hou, and Vincent Y. F. Tan. *Bayesian Fixed-Confidence Best-Arm Identification with Abstention*. [arXiv:2610.30384v1](https://arxiv.org/pdf/2610.30384), 21 October 2026. Inspected Appendix F, including Theorem 7, Lemma 35, and Proposition 36, for its uniform frequentist Gaussian result.

## Appendix A. Information lower bounds and the optimal deletion face

### A.1. Stopped-event information without a mean-time assumption

Let $\mu,\lambda\in(0,1)^n$ be two Bernoulli instances and $E$ an event determined by the stopped output. For an integer $t$, set $\sigma=\tau\wedge t$ and $E_t=E\cap\{\tau\le t\}$. The finite stopped record contains the output whenever the procedure has stopped. Likelihood factorization for this record and data processing give
$$
\sum_{j:\mu_j\ne\lambda_j}
\mathbb E_\mu N_j(\sigma)\operatorname{kl}(\mu_j,\lambda_j)
\ge
\operatorname{kl}\bigl(\Pr_\mu(E_t),\Pr_\lambda(E_t)\bigr).
                                                                    \tag{A1}
$$
The action, stopping and output kernels are common to both instances and cancel in the likelihood ratio. Only reward laws contribute. Almost-sure stopping under both instances gives $\Pr_\mu(E_t)\to\Pr_\mu(E)$ and $\Pr_\lambda(E_t)\to\Pr_\lambda(E)$. The untruncated nonnegative sum dominates the left side of (A1). Lower semicontinuity of binary relative entropy therefore yields
$$
\sum_{j:\mu_j\ne\lambda_j}
\mathbb E_\mu N_j(\tau)\operatorname{kl}(\mu_j,\lambda_j)
\ge
\operatorname{kl}\bigl(\Pr_\mu(E),\Pr_\lambda(E)\bigr).
                                                                    \tag{A2}
$$
If a changed arm has infinite expected count, the conclusion is immediate. Omitting unchanged arms avoids any undefined product of zero and infinity. No unbounded optional-stopping identity is needed.

For $p,z\in[0,1]$, the entropy expansion gives
$$
\operatorname{kl}(p,z)\ge p\log(1/z)-\log2,                          \tag{A3}
$$
with the usual extended-value conventions. Indeed, the negative binary entropy is at least $-\log2$ and the remaining term $-(1-p)\log(1-z)$ is nonnegative.

### A.2. The instance regret lower bound

Deleting the unique best arm incurs retained loss at least $\Delta_{\min}$. Thus, with $p_i(r)=\Pr_\mu(i\notin\widehat S_r)$,
$$
p_b(r)\le\frac r{\Delta_{\min}},\qquad
\sum_{i\ne b}p_i(r)\ge k-\frac r{\Delta_{\min}}.                     \tag{A4}
$$
Fix $\delta\in(0,1-q)$ and change only arm $i\ne b$ to mean $q+\delta$. In that alternative, deleting $i$ incurs loss at least $\delta$, so its deletion probability is at most $r/\delta$. For $r\lt \delta$, (A2)–(A3) imply
$$
\mathbb E_\mu N_i(r)d_i(\delta)
\ge p_i(r)(L_r+\log\delta)-\log2,\qquad
d_i(\delta)=\operatorname{kl}(\mu_i,q+\delta).                       \tag{A5}
$$
Let $c_i(\delta)=\Delta_i/d_i(\delta)$, let $C_k(\delta)$ be the sum of their $k$ smallest values, and let $c_{\max}(\delta)=\max_{i\ne b}c_i(\delta)$. For a vector $p\in[0,1]^{n-1}$ with $\sum_i p_i\ge k-s$,
$$
\sum_i c_i(\delta)p_i\ge C_k(\delta)-c_{\max}(\delta)s.              \tag{A6}
$$
If the coordinate sum is below $k$, add at most $s$ mass without exceeding one in any coordinate. The objective increases by at most $c_{\max}(\delta)s$, and every vector of sum $k$ costs at least $C_k(\delta)$. If the sum is already at least $k$, reducing coordinates to total $k$ can only decrease the objective.

Tonelli's theorem gives
$R_\mu(A_r)=\sum_{i\ne b}\Delta_i\mathbb E_\mu N_i(r)$,
without requiring finite expected best-arm sampling. Multiplying (A5) by $\Delta_i/d_i(\delta)$, summing, and using (A4)–(A6) gives, for sufficiently small $r$,
$$
\begin{aligned}
R_\mu(A_r)\ge{}&
(L_r+\log\delta)
\left[C_k(\delta)
-c_{\max}(\delta)\frac r{\Delta_{\min}}\right]\\
&-(\log2)\sum_{i\ne b}c_i(\delta).
\end{aligned}                                                       \tag{A7}
$$
After division by $L_r$, the lower limit is at least $C_k(\delta)$. Letting $\delta\downarrow0$ proves (105): all $d_i$ are positive and finite, and the sum of the $k$ smallest among finitely many continuous costs is continuous. Infinite regrets cause no difficulty; only a finite subsequence is relevant when the lower limit is finite.

### A.3. Equality and the deletion-probability face

Assume $R_\mu(A_r)/L_r\to C_k(\mu)$. Each normalized suboptimal expected count is bounded because $\Delta_i>0$. Along any sequence $r_j\downarrow0$, extract simultaneous subsequential limits
$p_i(r_j)\to p_i$ and $\mathbb E_\mu N_i(r_j)/L_{r_j}\to w_i$ for $i\ne b$. From (A4), $\sum_i p_i\ge k$. Applying (A5) at each fixed $\delta>0$ and then letting $\delta\downarrow0$ gives $w_i d_i\ge p_i$. Hence
$$
C_k(\mu)=\sum_{i\ne b}\Delta_iw_i
\ge\sum_{i\ne b}c_ip_i\ge C_k(\mu).                                \tag{A8}
$$
Every summand in the first difference is nonnegative, so $w_i d_i=p_i$ for every $i\ne b$. The coordinate sum must be $k$: if it exceeded $k$, reducing it to $k$ would decrease the objective by at least $c_{\min}(\sum_i p_i-k)>0$. This proves (106).

The minimizers of a positive linear functional on
$\{p\in[0,1]^{n-1}:\sum_i p_i=k\}$
have the stated threshold form. If a strictly cheaper coordinate had unused mass while a strictly more expensive coordinate had positive mass, moving mass from the latter to the former would improve the objective. This also proves the characterization when costs tie. No convergence of each deletion probability along the full family is assumed.

### A.4. Superlogarithmic sampling at equality

Suppose, contrary to (107), that $\mathbb E_\mu\tau_r/L_r$ is bounded along some sequence. Extract limits as in A.3 and additionally
$\mathbb E_\mu N_b(r)/L_r\to w_b\lt \infty$.
At least one arm $i\ne b$ has $p_i>0$ because $\sum_i p_i=k\ge1$. Fix
$0\lt \delta\lt \Delta_{\min}/2$ and $0\lt \gamma\lt \delta$. Change the old best mean to $q-\delta$ and arm $i$ to $q-\delta+\gamma$, leaving the other arms unchanged. All means remain interior. Since every unchanged suboptimal mean is at most $q-\Delta_{\min}\lt q-\delta$, arm $i$ is the unique alternative best with gap $\gamma$.

Its alternative deletion probability is at most $r/\gamma$. Applying (A2)–(A3), dividing by $L_r$, and taking the selected limit gives
$$
w_b\operatorname{kl}(q,q-\delta)
+w_i\operatorname{kl}(\mu_i,q-\delta+\gamma)\ge p_i.
$$
Let $\gamma\downarrow0$ and substitute $w_i=p_i/d_i$ from (106):
$$
w_b\operatorname{kl}(q,q-\delta)
\ge\frac{p_i}{d_i}
\left[d_i-\operatorname{kl}(\mu_i,q-\delta)\right].                 \tag{A9}
$$
Binary relative entropy satisfies
$$
\frac{\partial}{\partial y}\operatorname{kl}(x,y)
=\frac{y-x}{y(1-y)}.                                                \tag{A10}
$$
Divide (A9) by $\delta$ and let $\delta\downarrow0$. Its left side tends to zero, while its right side tends to
$p_i\Delta_i/[d_iq(1-q)]>0$, a contradiction. Therefore no bounded normalized sample subsequence exists. The suboptimal expected counts are $O(L_r)$, so the divergence is also necessary for the best-arm count. This proves (107).

### A.5. A quantitative gap at a finite sample coefficient

Suppose
$\limsup_{r\downarrow0}\mathbb E_\mu\tau_r/L_r\le S\lt \infty$.
Select a sequence attaining the lower limit of normalized regret, and extract joint limits $w_j,p_j$ as above, now including $w_b\le S$. The sample bound makes all these expected-count limits finite. Set
$$
s_i=w_i d_i-p_i\ge0\quad(i\ne b),\qquad
\delta_S=\min\left\{\frac{\Delta_{\min}}2,\,
\frac{a_\mu q(1-q)}{4(S+1)}\right\}.                               \tag{A11}
$$
Since $\sum_{i\ne b}p_i\ge k$, some $i\ne b$ has $p_i\ge k/(n-1)$. The same two-arm alternatives as in A.4, after taking the selected limit and then $\gamma\downarrow0$, imply
$$
s_i\ge
w_i\left[d_i-\operatorname{kl}(\mu_i,q-\delta)\right]
-w_b\operatorname{kl}(q,q-\delta)
\quad(0\lt \delta\le\Delta_{\min}/2).                                 \tag{A12}
$$
For $y\in[q-\delta,q]$, (A10) has numerator at least $\Delta_i/2$ and denominator at most one. Consequently
$$
d_i-\operatorname{kl}(\mu_i,q-\delta)\ge\frac{\Delta_i\delta}{2}.
                                                                    \tag{A13}
$$
The elementary inequality $\operatorname{KL}(P,Q)\le\chi^2(P,Q)$ follows from $\log x\le x-1$. Since $\delta\le\Delta_{\min}/2\lt q/2$, its Bernoulli specialization gives
$$
\operatorname{kl}(q,q-\delta)
\le\frac{\delta^2}{(q-\delta)(1-q+\delta)}
\le\frac{2\delta^2}{q(1-q)}.                                       \tag{A14}
$$
Using $w_i\ge p_i/d_i$, (A12)–(A14) yield
$$
s_i\ge\frac{p_i c_i\delta}{2}
-\frac{2S\delta^2}{q(1-q)}
\ge a_\mu\delta-\frac{2S\delta^2}{q(1-q)}.
$$
At $\delta=\delta_S$, the last quadratic term is at most $a_\mu\delta_S/2$. Therefore
$$
\begin{aligned}
\liminf_{r\downarrow0}\frac{R_\mu(A_r)}{L_r}
&=\sum_{j\ne b}c_jp_j+\sum_{j\ne b}c_js_j\\
&\ge C_k(\mu)+c_{\min}s_i
\ge C_k(\mu)+\frac{c_{\min}a_\mu\delta_S}{2}.
\end{aligned}                                                       \tag{A15}
$$
Every such lower limit also bounds the corresponding upper limit. Taking the infimum over the families in (112) proves (114). This argument imposes no condition beyond the common expected deletion constraint on the output law.

## Appendix B. Uniformly correct attainment and concentration of duration

### B.1. Confidence intervals and a finite fallback

For an independent $[0,1]$ reward stream of mean $\theta$, convexity of the exponential function gives
$\mathbb E e^{\lambda X}\le1-\theta+\theta e^\lambda$.
Exponential Markov's inequality, optimized separately over positive and negative $\lambda$, therefore gives the Bernoulli KL upper and lower deviation inequalities for its empirical mean $\widehat\theta_s$. Monotonicity of $\operatorname{kl}(x,\theta)$ on each side of $\theta$ implies
$$
\Pr\{s\operatorname{kl}(\widehat\theta_s,\theta)>\beta\}
\le2e^{-\beta}\qquad(s\ge1,\ \beta>0).                              \tag{B1}
$$
This argument uses bounded rewards, not a Bernoulli reward assumption. If $\theta$ is zero or one, the rewards are almost surely constant and the same bound is immediate.

For a fixed threshold $\beta$, define the nonempty closed interval and its endpoints by
$$
\mathcal I_s(x;\beta)
=\{\theta\in[0,1]:s\operatorname{kl}(x,\theta)\le\beta\},
\qquad
\ell_s(x;\beta)=\inf\mathcal I_s(x;\beta),\quad
U_s(x;\beta)=\sup\mathcal I_s(x;\beta).                              \tag{B2}
$$
The interval contains $x$, and the extended KL conventions apply at zero and one. The elementary Bernoulli inequality
$\operatorname{kl}(x,\theta)\ge2(x-\theta)^2$
shows that every point of this interval is within
$\sqrt{\beta/(2s)}$ of $x$.

For $0\lt r\le1$, we shall use the following fresh fallback at accuracy parameter $r$. Take
$$
h_F(r)=\left\lceil\frac{32}{r^2}\log\frac{8n}{r}\right\rceil,
\qquad T_F(r)=n h_F(r)                                               \tag{B3}
$$
observations from each arm and in total, respectively. Return any set of size $n-k$ containing an empirical best arm. Hoeffding's inequality gives
$$
\Pr\left\{\max_i|\widehat\mu_i^F-\mu_i|>r/8\right\}
\le2n e^{-h_F(r)r^2/32}\le r/4.
$$
On the complementary event, the retained empirical best has true mean within $r/4$ of the true best. Since loss is at most one, the expected retained loss is at most $r/2$. If this procedure uses fresh observations after any triggering history, the same bound holds conditionally on that history. Its output always has $D=k$, and $T_F(r)=O_n(r^{-2}L_r)$ for small $r$.

### B.2. The policy attaining the exact constant

Extend $g$, if necessary, to $0\lt r\le e^{-1}$ by choosing values in $[1,L_r]$ outside the region where its stated bounds already hold. This changes none of its small-risk limits. Write $L=L_r$ and set
$$
t_0=\left\lceil[\log(L+1)]^2\right\rceil,\qquad
Q=\lceil Lg(r)\rceil,\qquad
\beta=\log\frac{4n(Q+1)}r.                                         \tag{B4}
$$
For $r>e^{-1}$, use (B3) at accuracy parameter $e^{-1}$, whose risk is at most $e^{-1}/2\lt r$. All empirical ties use a fixed total order. Each phase uses observations independent of all previous phases.

First, take $t_0$ pilot observations from every arm. Let $a$ be a pilot empirical best arm and let $I$ consist of the $k$ smallest pilot empirical means among the other arms.

In the focused phase, take $Q$ fresh observations of the anchor $a$ and compute its lower endpoint $\ell_a=\ell_Q(\widehat\mu_a;\beta)$. For each $i\in I$, draw from a new stream until the first $s\le Q$ for which
$U_s(\widehat\mu_{i,s};\beta)\lt \ell_a$.
If every candidate certifies, delete precisely $I$ and stop. If a candidate reaches $Q$ without certifying, enter recovery; the remaining candidates need not be sampled.

In recovery, take $Q$ fresh observations of every arm. Choose an empirical best arm and test whether at least $k$ other arms have upper endpoints strictly below its lower endpoint, using the same threshold $\beta$. If so, delete any $k$ such arms and stop. Otherwise run (B3) with fresh observations and return its output.

Every output has exactly $k$ deletions, and every run satisfies the deterministic bound
$$
\tau_r\le P_r+T_F(r),\qquad
P_r=nt_0+(n+k+1)Q.                                                  \tag{B5}
$$
In particular, the procedure stops almost surely on every instance.

Conditional on the pilot, the focused phase examines at most $nQ$ fixed-sample-size intervals: one for the anchor and at most $kQ$ for the candidates, with $1+kQ\le nQ$. Its confidence failure probability is at most $2nQe^{-\beta}$. Conditional on reaching recovery, the fresh recovery intervals fail with probability at most $2ne^{-\beta}$. The combined probability is at most
$$
2n(Q+1)e^{-\beta}=r/2.                                             \tag{B6}
$$
When all intervals in the output-producing certification phase cover their means, every deleted arm has mean strictly below that of a retained anchor. Hence retained loss is zero. The loss contribution from confidence failures is at most $r/2$, and the fresh fallback has conditional expected loss at most $r/2$. The policy is therefore uniformly $r$-correct on all bounded-reward instances, including ties. This correctness argument does not condition on the pilot identifying the right anchor.

### B.3. Pilot selection and focused regret

Fix the instance in (104), and let
$$
\delta_L=[\log(L+1)]^{-1/4},\qquad
\mathcal G_L=
\left\{\max_i|\widehat\mu_i^{\mathrm{pilot}}-\mu_i|\le\delta_L\right\}.
$$
Hoeffding's inequality gives
$$
\Pr_\mu(\mathcal G_L^c)
\le2n\exp\{-2[\log(L+1)]^{3/2}\}=:p_L.                             \tag{B7}
$$
For sufficiently large $L$, the event $\mathcal G_L$ forces $a=b$ and orders all distinct fixed means correctly. The selected set can then differ from $I_k$ only among equal-mean arms at the cutoff; every possible selected set has total cost $C_k(\mu)$. There are finitely many distinct means, so this statement also covers ties. Since $Q\le L^2+1$, one has $P_rp_L=o(L)$. Thus the expected non-fallback regret on $\mathcal G_L^c$ is $o(L)$.

On $\mathcal G_L$, the anchor is best and its $Q$ observations have zero pseudo-regret. Set
$$
\zeta=g(r)^{-1/4},\qquad
\gamma=g(r)^{-1/8},\qquad
t_i=\left\lceil\frac{(1+\gamma)\beta}{d_i}\right\rceil
\quad(i\ne b).                                                      \tag{B8}
$$
For small enough $r$, $\beta/L\to1$, $t_i\lt Q$, and $\gamma\to0$. If the anchor empirical mean is within $\zeta$ of $q$, then
$$
q-2\zeta\le\ell_b\le q+\zeta
$$
for sufficiently small $r$, because
$\sqrt{\beta/(2Q)}\le\zeta$.
If additionally the empirical mean of the first $t_i$ fresh candidate observations is within $\zeta$ of $\mu_i$, then it is below $\ell_b$, and smoothness of binary relative entropy on a fixed interior neighborhood gives
$$
\operatorname{kl}(\widehat\mu_{i,t_i},\ell_b)
\ge d_i-C_\mu\zeta.
$$
Here and below, constants with subscript $\mu$ may depend on the fixed instance and on $n,k$, but not on $r$. Since $\zeta/\gamma\to0$, (B8) implies
$t_i\operatorname{kl}(\widehat\mu_{i,t_i},\ell_b)>\beta$
for small enough $r$. Monotonicity in the second KL argument above the empirical mean then gives
$U_{t_i}(\widehat\mu_{i,t_i};\beta)\lt \ell_b$.
Thus the arm has certified by $t_i$.

Pre-generate each candidate's fresh stream, and let $T_i$ denote its first certification time capped at $Q$, whether or not the actual procedure reaches it. Conditional on a pilot outcome with the correct anchor,
$$
\begin{aligned}
\Pr_\mu(T_i>t_i)
&\le2e^{-2Q\zeta^2}+2e^{-2t_i\zeta^2}\\
&\le C_\mu e^{-c_\mu\sqrt L}.
\end{aligned}                                                       \tag{B9}
$$
Indeed $Q\zeta^2\ge L\sqrt{g(r)}$, while
$t_i\zeta^2\ge L/[d_i\sqrt{g(r)}]\ge\sqrt L/d_i$.
Failure to certify by $Q$ is bounded by the same right side. Consequently
$$
\mathbb E_\mu T_i
\le t_i+Q\Pr_\mu(T_i>t_i)
\le(1+o(1))\frac{L}{d_i}.                                          \tag{B10}
$$
The actual number of focused candidate observations is at most this potential count. Summing $\Delta_i\mathbb E_\mu T_i$ over any correctly selected set gives focused regret at most $(C_k(\mu)+o(1))L$. The pilot itself costs $nt_0=o(L)$.

Recovery is invoked only after a bad pilot or failure of at least one correctly selected candidate. By (B7) and (B9), its invocation probability is at most
$p_L+C_\mu e^{-c_\mu\sqrt L}$.
It costs at most $nQ$, so both its expected sample count and its expected regret are $o(L)$.

### B.4. Rare fallback and all fixed moments

Conditional on reaching recovery, its data are fresh. If every recovery empirical mean is within $\Delta_{\min}/8$ of its true mean, then for sufficiently small $r$ all interval radii are at most $\Delta_{\min}/8$, since $\beta/Q\to0$. The recovery empirical best is $b$, and every suboptimal upper endpoint is strictly below the lower endpoint of $b$. Hoeffding's inequality therefore gives, conditionally on any pre-recovery history,
$$
\Pr_\mu(\text{recovery fails}\mid\text{pre-recovery history})
\le2n\exp\{-\Delta_{\min}^2Q/32\}.                                 \tag{B11}
$$
The unconditional probability of invoking fallback obeys the same bound. As $Q/L\to\infty$ and $T_F(r)=O_n(e^{2L}L)$, for every fixed $p\ge1$,
$$
T_F(r)^p\Pr_\mu(\text{fallback invoked})
\le C_{n,p}L^p
\exp\{2pL-\Delta_{\min}^2Q/32\}
\longrightarrow0.                                                  \tag{B12}
$$
In particular, fallback contributes $o(L)$ expected regret. Together with (B7)–(B10), this proves the upper limit $C_k(\mu)$, and (105) supplies the matching lower limit.

Every run includes the focused anchor's $Q$ observations. On the event that the pilot is good and every selected arm certifies by its $t_i$, the duration lies between $Q$ and
$Q+nt_0+\sum_{i\in I}t_i=Q+O_\mu(L)$.
The probability of its complement tends to zero. Without fallback, (B5) bounds $\tau_r/Q$ by a constant depending only on $n,k$ for sufficiently small $r$. Its contribution to the $p$th deviation moment therefore vanishes. On fallback runs, use (B5), (B12), and the elementary inequality
$(x+y)^p\le2^{p-1}(x^p+y^p)$.
It follows that
$$
\mathbb E_\mu\left|\frac{\tau_r}{Q}-1\right|^p\longrightarrow0,
\qquad
\frac{\mathbb E_\mu\tau_r^p}{Q^p}\longrightarrow1
\quad(p\ge1\text{ fixed}).                                         \tag{B13}
$$
The second conclusion follows as well from the triangle inequality in $L^p$. Finally $Q/[Lg(r)]\to1$, proving (108).

## Appendix C. One family with global minimax and exact instance performance

Use the notation (109) and assume (110). Apply the constructive upper bound of Theorem 5 at risk $r/2$, output parameter $u$, deadline $H/2$, and squared-duration budget $M/4$. Its risk parameter is $\varepsilon'=\varepsilon/2$ and its sample scale is $A'=4A$. The sufficient conditions of that theorem hold because
$$
\frac H2\ge1024A\ge194(4A),\qquad
\frac M4\ge2^{20}A^2\ge194^2(4A)^2.                               \tag{C1}
$$
Infinite constraints are omitted. The effective length of this fallback is
$$
\Lambda'=\min\left\{
\frac{4u}{\varepsilon^2},\,\frac H2,\,\frac{M}{16A}\right\}
\ge\frac{\Lambda}{16}.
$$
Hence its regret scale
$A'\min\{1,\sqrt{n/\Lambda'}\}$
is at most $16F$. Theorem 5 therefore supplies a fresh fallback with
$$
\begin{gathered}
\sup_\nu R_\nu^{\mathrm{fb}}\le2^{18}F,\qquad
\sup_\nu\mathbb E_\nu\tau_{\mathrm{fb}}\le776A,\qquad
\tau_{\mathrm{fb}}\le H/2,\\
\sup_\nu\mathbb E_\nu\tau_{\mathrm{fb}}^2\le M/4,\qquad
\mathbb E_\nu D_{\mathrm{fb}}=k,\qquad
\mathbb E_\nu D_{\mathrm{fb}}^2\le uk.
\end{gathered}                                                       \tag{C2}
$$
For clarity, the constructive policy there selects an integer $v\in[k,n-1]$, takes its active hard-output branch with probability $k/v$, and otherwise returns all arms without sampling. Thus $D_{\mathrm{fb}}\in\{0,v\}$ and the displayed output moments hold exactly as stated. Its active duration is at most
$$
194\,\frac{v}{(\varepsilon')^2}
\le\frac{776(n-1)}{\varepsilon^2}=O_{n,k}(r^{-2}),                 \tag{C3}
$$
independently of the supplied $u,H,M$. This finite deterministic bound also holds when either resource budget is infinite.

Take the pilot, focused certification, and recovery phases from Appendix B, with $t_0,Q,\beta$ as in (B4), and let $P_r$ be their deterministic maximum length (B5). The final procedure makes an initial choice using only known parameters. If $P_r>F$, run the fallback (C2) immediately. If $P_r\le F$, run those certification phases, using (C2) as the fresh fallback after recovery failure.

The correctness proof (B6) is unchanged: the certification stages contribute at most $r/2$ expected loss, and the fresh fallback has conditional expected loss at most $r/2$. Immediate fallback is itself $r/2$-correct. Successful certification has $D=k$; conditional on any fallback-triggering history, the fresh output satisfies the moments in (C2). Consequently the full policy has
$\mathbb E_\nu D=k$ and $\mathbb E_\nu D^2\le uk$
on every instance, irrespective of the observation-dependent invocation probability.

In the prefix branch, $P_r\le F\le A$. Since regret per observation is at most one, freshness and (C2) give
$$
\sup_\nu R_\nu(A_r)
\le P_r+2^{18}F\lt 2^{19}F,\qquad
\sup_\nu\mathbb E_\nu\tau_r
\le P_r+776A\lt 2^{10}A.                                             \tag{C4}
$$
For finite $H$, the pathwise duration is at most
$P_r+H/2\le A+H/2\le H$.
For finite $M$, the square inequality and the fresh fallback's conditional moment guarantee imply
$$
\begin{aligned}
\mathbb E_\nu\tau_r^2
&\le2P_r^2+
2\mathbb E_\nu[
\mathbf1_{\{\mathrm{fallback}\}}\tau_{\mathrm{fb}}^2]\\
&\le2A^2+M/2\le M.
\end{aligned}                                                       \tag{C5}
$$
The immediate-fallback branch satisfies stronger bounds. This proves (111).

It remains to show that this initial choice does not affect the pointwise limits. Since $\Lambda\le u/\varepsilon^2$, $u\le n-1\lt n$, and $\varepsilon\le1$,
$$
F\ge A\min\left\{1,\varepsilon\sqrt{\frac n u}\right\}
\ge A\varepsilon=\frac{k}{\varepsilon}=\frac{k^2}{nr}.              \tag{C6}
$$
For fixed $n,k$, however, $P_r=O_{n,k}(L_r^2)$ because $g(r)\le L_r$. Thus $P_r\le F$ for all sufficiently small $r$, uniformly over all admissible choices of $u,H,M$, including choices varying with $r$. The certification prefix is then always selected.

All focused-regret and recovery estimates of Appendix B apply without change. Its fallback analysis requires only a uniform conditional expected loss of at most $r/2$ and a sufficiently small deterministic maximum duration. Bound (C3) is stronger than the maximum length used in (B12), so every fixed-moment conclusion in Appendix B continues to hold. The lower bound (105) applies because the mixed output still has $\mathbb E_\nu D=k$. Consequently this same resource-parameterized family has both (108) and (111), proving Theorem 7(iv).

## Appendix D. A finite sample coefficient and the inverse-budget upper bound

### D.1. An ordered pairwise certificate

For a fixed sample size, (B1) says that a nonnegative empirical KL statistic $X$ satisfies $\Pr(X>x)\le2e^{-x}$. If $X,Y$ are the statistics of two independent fresh streams, then for $\beta>1$, with $\lambda=1-1/\beta$, tail integration gives
$$
\mathbb E e^{\lambda X}
=1+\lambda\int_0^\infty e^{\lambda x}\Pr(X>x)\,dx
\le1+\frac{2\lambda}{1-\lambda}
=2\beta-1\le2\beta.
$$
Thus
$$
\Pr(X+Y>\beta)
\le e^{-\lambda\beta}
\mathbb E e^{\lambda X}\mathbb E e^{\lambda Y}
\le4e\beta^2e^{-\beta}.                                             \tag{D1}
$$
At $\beta=1$ the same bound is trivial.

Suppose a candidate has $t$ observations and empirical mean $x$, while an anchor has $Q_b$ observations and empirical mean $y$. When $x\lt y$, set
$$
z=\frac{tx+Q_b y}{t+Q_b},\qquad
Z_{i,a}(t)=t\operatorname{kl}(x,z)+Q_b\operatorname{kl}(y,z).         \tag{D2}
$$
The certificate is $x\lt y$ and $Z_{i,a}(t)>\beta$; its null hypothesis is $\mu_i\ge\mu_a$.
To verify its error bound, define the convex function
$$
f(v,w)=t\operatorname{kl}(x,v)+Q_b\operatorname{kl}(y,w).
$$
Because $x\lt y$, $z$ is interior and
$$
\nabla f(z,z)=(\kappa,-\kappa),\qquad
\kappa=\frac{tQ_b(y-x)}{(t+Q_b)z(1-z)}>0.
$$
Convexity implies $f(v,w)\ge f(z,z)+\kappa(v-w)\ge f(z,z)$ whenever $v\ge w$. Hence
$$
Z_{i,a}(t)=\inf_{v\ge w}f(v,w)
\le t\operatorname{kl}(\widehat\mu_{i,t},\mu_i)
+Q_b\operatorname{kl}(\widehat\mu_a,\mu_a)
\quad\text{if }\mu_i\ge\mu_a.                                     \tag{D3}
$$
The endpoint cases follow with extended-value KL, or by limits. Combining (D1) and (D3) bounds the fixed-time false-certificate probability by $4e\beta^2e^{-\beta}$ for arbitrary bounded reward laws.

All fresh streams can be pre-generated. Conditional on the pilot data only, the fresh anchor and each fresh candidate stream are independent. The bound is then applied at each deterministic $t$ and summed. No independence between tests sharing an anchor, or between different sample sizes of a candidate, is required.

### D.2. The policy and uniform correctness

Fix $S>0$. For $0\lt r\le e^{-1}$, put $L=L_r$, $B=S/2$, and
$$
\begin{gathered}
t_0=\left\lceil[\log(L+1)]^2\right\rceil,\qquad
Q_b=\lceil BL\rceil,\qquad Q=\lceil L^2\rceil,\\
x_0=\log\frac{8n(Q+1)}r,\qquad
\beta=x_0+4\log(x_0+1)+\log100,\qquad
\beta_C=\log\frac{8n}r.
\end{gathered}                                                       \tag{D4}
$$
For $r>e^{-1}$, use (B3) at accuracy parameter $e^{-1}$. Use the same pilot rule as Appendix B: take $t_0$ observations per arm, choose a pilot empirical best anchor $a$, and select the $k$ smallest pilot empirical means among the other arms.

Take $Q_b$ fresh anchor observations. For each selected candidate, draw from a fresh stream and test (D2) after every sample $t=1,\ldots,Q$. Stop sampling that candidate at its first certificate. If all $k$ candidates certify, delete exactly those candidates and stop. If any candidate reaches $Q$ without certification, enter recovery.

In recovery, take $Q$ fresh observations per arm. Form the intervals (B2) with threshold $\beta_C$. Choose a recovery empirical best anchor and, if possible, delete any $k$ arms whose upper endpoints are strictly below its lower endpoint. Otherwise use the fresh fallback (B3).

The output always has $D=k$, and the duration satisfies
$$
\tau_{r,S}\le nt_0+Q_b+(k+n)Q+T_F(r).                              \tag{D5}
$$
Thus the procedure stops after a deterministic finite upper bound on every instance.

For the explicit threshold (D4), $x_0\ge1$, and
$$
\log(x_0+1)\le x_0,\qquad
\beta\le5(x_0+1)\le\frac52(x_0+1)^2.
$$
Consequently
$$
4e\beta^2e^{-\beta}
=e^{-x_0}\frac{4e\beta^2}{100(x_0+1)^4}
\le\frac e4e^{-x_0}\lt e^{-x_0}.                                    \tag{D6}
$$
Conditional on any pilot outcome, a union bound over at most $nQ$ potential tests gives
$$
\Pr(\text{some false main-phase certificate}\mid\text{pilot})
\le nQe^{-x_0}
=\frac{rQ}{8(Q+1)}\lt r/8.                                          \tag{D7}
$$
If no certificate is false, every deleted candidate has mean strictly below the retained anchor. Therefore the main-phase contribution to expected retained loss is at most $r/8$.

The fresh recovery confidence failure probability, conditionally on any preceding history, is at most
$2ne^{-\beta_C}=r/4$
by (B1). Valid recovery intervals likewise imply zero retained loss if recovery produces the output. The fresh fallback has conditional expected loss at most $r/2$ by B.1. Summing the contributions of the three possible output stages gives expected retained loss at most
$r/8+r/4+r/2=7r/8\le r$.
This proves uniform correctness on all bounded-reward instances, including tied or endpoint means. Since $D=k$, the same policy belongs to every $\mathscr A_{k,u}(r)$ with $u\ge k$.

### D.3. Information rate at a fixed instance

For positive $s,B$, define
$$
z_i(s,B)=\frac{s\mu_i+Bq}{s+B},\qquad
J_i(s,B)=s\operatorname{kl}(\mu_i,z_i(s,B))
+B\operatorname{kl}(q,z_i(s,B)).
$$
The weighted Bernoulli KL identity gives
$$
J_i(s,B)
=s d_i-(s+B)\operatorname{kl}(z_i(s,B),q).
$$
Since $\operatorname{kl}(z,q)\le(z-q)^2/[q(1-q)]$, it follows that
$$
J_i(s,B)\ge s d_i-\frac{K_i s^2}{s+B}
\ge s d_i-\frac{K_i s^2}{B}.                                      \tag{D8}
$$
Assume now that $S\ge S_0(\mu)$. Set the analysis-only coefficient
$$
s_i=\frac1{d_i}+\frac{8K_i}{B d_i^3},
\qquad t_i=\lceil s_i L\rceil.                                    \tag{D9}
$$
These quantities are not inputs to the algorithm. Condition (113) implies
$B\ge8K_i/d_i^2$, so $s_i\le2/d_i$. Substitution in (D8) yields the strictly positive margin
$$
J_i(s_i,B)\ge
1+\frac{8K_i}{B d_i^2}-\frac{4K_i}{B d_i^2}
=1+\frac{4K_i}{B d_i^2}>1.                                       \tag{D10}
$$
For fixed $\mu$ and $B$, eventually $t_i\le Q$, while
$t_i/L\to s_i$, $Q_b/L\to B$, and $\beta/L\to1$.
By continuity of the empirical version of $J_i$ near the interior pair $(\mu_i,q)$, the strict margin (D10) and the strict mean ordering persist whenever both fresh empirical means are sufficiently close to their means. More precisely, one can choose a fixed neighborhood, depending on $\mu,B$, so that for all sufficiently large $L$ it implies both empirical ordering and $Z_{i,b}(t_i)>\beta$. Hoeffding's inequality then gives constants $c_i'>0$ with
$$
\Pr_\mu(\text{candidate }i\text{ is not certified at }t_i)
\le4e^{-c_i'L}.                                                    \tag{D11}
$$
This calculation is conditional on any pilot outcome whose anchor is the true best; the relevant data remain fresh.

Define the potential first certification time $T_i$ capped at $Q$ on each pre-generated candidate stream. Failure by $Q$ is contained in failure at the fixed time $t_i$. Moreover,
$$
\mathbb E_\mu T_i
\le t_i+Q\Pr_\mu(T_i>t_i)
\le s_iL+1+4Qe^{-c_i'L}=s_iL+o(L).                                \tag{D12}
$$
Thus the sequential stopping rule is controlled by a fixed-time calculation, with no additional optional-stopping concentration assumption.

### D.4. Negligible branch costs and the sample coefficient

Use the pilot event $\mathcal G_L$ from B.3. Bound (B7) applies unchanged and forces the correct best anchor and a lowest-cost candidate set for all sufficiently large $L$. Since $Q=O(L^2)$, $Qp_L=o(L)$, while $nt_0=o(L)$. The main-phase length on a bad pilot is at most $Q_b+kQ=O_{S,n}(L^2)$, so its expected contribution to both sampling and regret is $o(L)$.

On a good pilot, (D11) and a union bound show that recovery is invoked with probability at most $4k e^{-cL}$ for some $c=c_{\mu,S}>0$. Hence
$$
\Pr_\mu(\text{enter recovery})\le p_L+4k e^{-cL},
\qquad
nQ\Pr_\mu(\text{enter recovery})=o(L).                             \tag{D13}
$$
Recovery has fresh data. Its interval radii are at most
$\sqrt{\beta_C/(2Q)}$, which are eventually at most $\Delta_{\min}/8$. If every recovery empirical mean is within $\Delta_{\min}/8$ of its mean, the empirical best is $b$ and all suboptimal arms certify below it. The same argument as (B11) therefore gives
$$
\Pr_\mu(\text{recovery fails}\mid\text{pre-recovery history})
\le2n e^{-\Delta_{\min}^2Q/32}.
$$
Using the deterministic fallback length (B3),
$$
\mathbb E_\mu[\text{fallback sample count}]
\le T_F(r)\,2n e^{-\Delta_{\min}^2Q/32}=o(L),                      \tag{D14}
$$
because $T_F(r)=O_n(e^{2L}L)$ and $Q=\lceil L^2\rceil$. Regret per observation is at most one, so (D13)–(D14) also control the recovery and fallback regret. In particular, a bad pilot is never multiplied directly by the large fallback duration; the fresh recovery supplies the stronger conditional failure bound.

On a good pilot, the anchor contributes $Q_b$ observations and zero regret. The possible candidate sets differ only among equal-mean arms, so their sums of $s_i$ and $\Delta_i s_i$ are identical. Equations (D12)–(D14) imply
$$
\limsup_{r\downarrow0}\frac{\mathbb E_\mu\tau_{r,S}}{L}
\le B+\sum_{i\in I_k}s_i
\le B+2\sum_{i\ne b}\frac1{d_i}
\le2B=S,                                                          \tag{D15}
$$
where the last inequality follows from $S\ge S_0(\mu)$. Similarly,
$$
\begin{aligned}
\limsup_{r\downarrow0}\frac{R_\mu(A_{r,S})}{L}
&\le\sum_{i\in I_k}\Delta_i s_i\\
&=C_k(\mu)+\frac8B\sum_{i\in I_k}\frac{\Delta_iK_i}{d_i^3}\\
&=C_k(\mu)+\frac{16}{S q(1-q)}
\sum_{i\in I_k}c_i^3.
\end{aligned}                                                       \tag{D16}
$$
All ceiling operations contribute bounded terms per phase or arm, which vanish after division by $L$. The assertion $t_i\le Q$ is needed only for sufficiently small $r$, exactly as required for the fixed-$S$ limit. The policy uses only $n,k,r,S$, and (D15) makes it feasible for (112). This proves (115).

Finally, for sufficiently large $S$, the second branch of the minimum in (114) is selected. For $S\ge1$,
$$
\frac{c_{\min}a_\mu^2q(1-q)}{8(S+1)}
\ge\frac{c_{\min}a_\mu^2q(1-q)}{16S}
=\frac{k^2c_{\min}^3q(1-q)}{64(n-1)^2S}.
$$
Combining this lower bound with (D16) proves (116), with constants and a sufficiently-large-$S$ threshold independent of $u$. All estimates in D.3–D.4 hold with $S$ fixed while $r\downarrow0$, which is precisely the iterated limit used in Theorem 8.

## Appendix E. A universal policy and its proof

### E.1 Definitions, schedules, and the robust program

Write $\operatorname{kl}$ for binary relative entropy, with the usual extended endpoint conventions. For $0\lt v\lt w\lt 1$, define

$$
J(a,c;v,w)=\min_{z\in[v,w]}
\{a\operatorname{kl}(v,z)+c\operatorname{kl}(w,z)\},
\qquad a,c\ge0.
\tag{E.1}
$$

It is continuous, concave and positively homogeneous in $(a,c)$, is nondecreasing in each weight, and is zero when either weight is zero. For positive total weight its minimizing point is $(av+cw)/(a+c)$.

First define the policy for $0\lt r\le \exp (-e)$. Put

$$
L=\log(1/r),\qquad H=\log L,\qquad
t_0=\lceil H^2\rceil,
$$

$$
\delta=H^{-1/4},\qquad \rho=H^{-1/8},\qquad
\eta=H^{-1/16},\qquad K=H,
\qquad Q=\lceil L^2\rceil.
\tag{E.2}
$$

Thus $H\ge 1$, $\delta/\rho\to 0$, $\rho\to 0$, $\eta\to 0$, and $K\to \infty$. The ordered-test and recovery thresholds are

$$
x_0=\log\frac{8n}{r},\qquad
\beta=x_0+4\log(x_0+1)+\log100,
\qquad \beta_C=\log\frac{8n}{r}.
\tag{E.3}
$$

Take $t_0$ pilot observations from each arm and denote their means by $\widehat\mu_j$. The pilot passes its gate if all intervals $[\widehat\mu_j-\delta,\widehat\mu_j+\delta]$ lie strictly inside $(0,1)$ and there is an arm $h$ satisfying

$$
\widehat\mu_h-\delta>
\max_{i\ne h}(\widehat\mu_i+\delta).
\tag{E.4}
$$

Such an arm is unique. On this gate, put

$$
v_i=\widehat\mu_i+\delta\quad(i\ne h),
\qquad w=\widehat\mu_h-\delta,
\qquad \widehat\Delta_i=\widehat\mu_h-\widehat\mu_i.
\tag{E.5}
$$

For all sets $E\subseteq[n]\setminus\{h\}$, use probabilities $p_E$; for nonempty $E$, use weights $a_{E,i}$ for its candidates and $c_E$ for the shared anchor. The robust program minimizes

$$
\widehat C(a)=\sum_{E\ne\varnothing}\sum_{i\in E}
\widehat\Delta_i a_{E,i}
\tag{E.6}
$$

under

$$
\begin{gathered}
p_E\ge0,\qquad\sum_Ep_E=1,\qquad
\sum_E|E|p_E\ge k,\qquad
\sum_E|E|^2p_E\le u\sum_E|E|p_E,\\
a_{E,i}\ge0,\qquad c_E\ge0,\qquad
\sum_{E\ne\varnothing}\left(c_E+\sum_{i\in E}a_{E,i}\right)
\le B(1+\rho),\\
a_{E,i}\le Kp_E,\qquad c_E\le Kp_E,\\
J(a_{E,i},c_E;v_i,w)\ge p_E
\quad(E\ne\varnothing, i\in E).
\end{gathered}
\tag{E.7}
$$

The sampling caps are imposed for each applicable candidate and anchor coordinate. In particular, all weights vanish when $p_E=0$. The program is convex and compact when feasible. Section E.3 below specifies a Borel measurable minimum-norm optimizer, including a measurable feasibility test.

### E.2 The complete policy and uniform guarantees

If the pilot gate fails, or the robust program is infeasible, set $d=k$ and enter fresh recovery immediately.

Otherwise choose the specified optimizer and draw $E$ with probabilities $p_E$, using new independent randomization. Put $d=|E|$. If $E$ is empty, return all arms. If $E$ is nonempty, its positive-probability coordinates satisfy $a_{E,i}>0$ and $c_E>0$. Take fresh deterministic batches, conditional on the pilot and $E$, of sizes

$$
m_{E,i}=\left\lceil(1+\eta)\frac{a_{E,i}}{p_E}L\right\rceil,
\qquad
m_{E,h}=\left\lceil(1+\eta)\frac{c_E}{p_E}L\right\rceil.
\tag{E.8}
$$

Test every candidate against the common anchor using its ordered two-sample GLR: empirical candidate mean strictly below empirical anchor mean, and the pooled statistic strictly above $\beta$. If every candidate passes, return $[n]\setminus E$; otherwise enter fresh recovery.

Recovery uses $Q$ new observations of every arm. Form clipped Hoeffding intervals of radius

$$
h_C=\sqrt{\beta_C/(2Q)}.
$$

Choose an empirical best anchor. If at least $d$ other arms have upper endpoints strictly below its lower endpoint, delete any $d$ such arms and return the complement. If not, use a fresh fallback with

$$
t_F=\left\lceil\frac{32}{r^2}\log\frac{8n}{r}\right\rceil
\tag{E.9}
$$

observations from every arm, returning any $n-d$ arms containing a resulting empirical best arm.

The deletion count is never changed after it is selected. Conditional on the pilot, either $D=k$ surely or the distribution of $D$ is the feasible law in (E.7). In both cases,

$$
\mathbb E[D\mid\text{pilot}]\ge k,
\qquad
\mathbb E[D^2\mid\text{pilot}]
\le u\,\mathbb E[D\mid\text{pilot}].
\tag{E.10}
$$

Averaging establishes the output moment constraints on every actual instance, even when its pilot is inaccurate. Nonempty output holds because every possible $d$ is at most $n-1$.

The caps imply the deterministic observation bound

$$
\tau_r\le nt_0+n\left\lceil(1+\eta)KL\right\rceil+nQ+nt_F.
\tag{E.11}
$$

The main batches are deterministic conditional on the pilot and the independently drawn set. Their fresh candidate and anchor streams are independent, so the ordered GLR bound from equations (152)--(155) applies conditionally. Each false certificate has probability at most $e^{-x_0}$, and the union over at most $n-1$ candidates costs at most $r/8$. If all certificates are true, every deleted arm is worse than a retained anchor. Sharing observations across pairwise tests does not affect this union bound.

Fresh recovery has conditional confidence failure probability at most $2n \exp (-\beta_C)=r/4$, and on valid intervals its output retains a true best arm. The fallback has conditional expected retained loss at most $r/2$: with probability at least $1-r/4$, every fresh empirical mean is within $r/8$ of its true mean, and then its retained empirical best is within $r/4$ of the true best. These are exactly the stage-wise arguments in Section 17.6.3, and they are valid after conditioning on arbitrary earlier observations because each stage uses new observations. Therefore expected retained loss is at most $r/8+r/4+r/2\le r$ on every actual bounded-reward instance.

For $\exp (-e)\lt r\lt 1$, define the policy by $D=k$ and the fresh fallback (E.9) alone. For $r\ge 1$, take zero observations and return any fixed set of $n-k$ arms: loss is at most $1\le r$. All guarantees remain valid, and these definitions have no effect on the limits in (182).

### E.3 A Borel measurable exact optimizer

Fix $r$ and an anchor label $h$. The set of pilot vectors passing the gate with this anchor is open. The dimension of the program is finite. Let $\mathcal K$ be the set specified by all the constraints in (E.7) **except** its information inequalities. This set does not depend on the pilot means. It is a nonempty compact convex set: all sampling variables can be zero, while one may put output probability one on any set of size $k$. Its coordinate bounds follow from the simplex and the fixed time bound.

For a gated pilot vector $\theta$ and a design vector $z=(p,a,c) \in  \mathcal K$, define

$$
G(\theta,z)=\sum_{E\ne\varnothing}\sum_{i\in E}
\left[p_E-J(a_{E,i},c_E;v_i(\theta),w(\theta))\right]_+^2.
\tag{E.12}
$$

It is continuous in $(\theta,z)$ and convex in $z$. Convexity follows because $p_E-J$ is convex, its positive part is nonnegative and convex, and squaring preserves convexity on nonnegative inputs. The robust feasible set is precisely $\{z\in\mathcal K:G(\theta,z)=0\}$. Compactness and joint continuity imply that

$$
g(\theta)=\min_{z\in\mathcal K}G(\theta,z)
$$

is continuous. For example, convergence of parameters makes the continuous objective converge uniformly on the fixed compact set locally, so the minima converge. Feasibility is the Borel event $\{g(\theta)=0\}$.

Here is an explicit Borel selector, requiring no unverified selection theorem. Let $f(\theta,z)$ be the linear pilot objective (E.6). For every $\epsilon>0$ and positive integer $m$, minimize on $\mathcal K$

$$
f(\theta,z)+\epsilon\|z\|_2^2+mG(\theta,z).
\tag{E.13}
$$

This continuous objective is strictly convex, hence has a unique minimizer $z_{\epsilon,m}(\theta)$. That minimizer is continuous in $\theta$: along any convergent parameter sequence, compactness provides convergent subsequences of minimizers, and each subsequential limit minimizes the limiting continuous objective; uniqueness identifies that limit and yields convergence of the whole sequence.

At a feasible $\theta$, as $m\to \infty$, these minimizers converge to the unique minimizer $z_\epsilon(\theta)$ of

$$
f(\theta,z)+\epsilon\|z\|_2^2
$$

over the robust feasible set. To see this, compare (E.13) with any feasible design. The violation $G$ tends to zero along minimizers, because $mG$ remains bounded on the compact base. Every cluster point is therefore feasible. The same comparison shows that it minimizes the constrained regularized objective, whose strict convexity gives uniqueness. This proves convergence.

Thus $z_\epsilon$ is Borel as a pointwise limit of continuous maps on the Borel feasible parameter set. Extend it by a fixed base design on infeasible parameters if a total map is desired.

Finally let $\epsilon$ decrease to zero through $1,1/2,1/3,...$. The constrained linear optimum has a compact convex set of minimizers and therefore a unique member $z_*$ of minimum Euclidean norm. If $f_*$ is its linear value, optimality of $z_\epsilon$ gives

$$
f(\theta,z_\epsilon)+\epsilon\|z_\epsilon\|_2^2
\le f_*+\epsilon\|z_*\|_2^2,
\qquad f(\theta,z_\epsilon)\ge f_*.
$$

Consequently $f(\theta,z_\epsilon)\to f_*$ and $\|z_\epsilon\|_2\le\|z_*\|_2$. Every cluster point is a linear minimizer with norm no larger than the minimum norm, hence equals $z_*$. The full sequence converges, so the minimum-norm exact optimizer is Borel.

There are only finitely many possible anchor labels and their gate regions are Borel. Combining the selectors with the fallback decision therefore gives a Borel policy. For the output draw, take an independent uniform variable in $[0,1)$ and choose the first set, in a fixed ordering, whose cumulative probability is strictly larger than that variable. This always selects a positive-probability branch because zero-probability intervals are empty. Ratios in (E.8) are evaluated only on these positive-probability branches. All later arithmetic, rounding, tests, and finite stage transitions are Borel. This completes the measurability obligation. The result asserts no bound on the computational complexity of solving the convex program.

### E.4 Monotonicity in the candidate and anchor means

For $a+c>0$, the binary entropy identity is

$$
J(a,c;v,w)=(a+c)H_2\left(\frac{av+cw}{a+c}\right)
-aH_2(v)-cH_2(w),
\tag{E.14}
$$

where $H_2(t)=-t \log  t-(1-t)\log (1-t)$; its value at $(a,c)=(0,0)$ is zero by continuity. For positive weights, writing $z=(av+cw)/(a+c)$ and using that $H_2'$ is decreasing,

$$
\partial_vJ=a[H_2'(z)-H_2'(v)]\lt 0,
\qquad
\partial_wJ=c[H_2'(z)-H_2'(w)]>0.
\tag{E.15}
$$

For a zero weight, $J$ is identically zero and the corresponding weak monotonicity follows directly. Therefore decreasing the candidate mean or increasing the anchor mean cannot decrease the information. In particular,

$$
\mu_i\le v_i\lt w\le q
\quad\Longrightarrow\quad
J(a,c;\mu_i,q)\ge J(a,c;v_i,w).
\tag{E.16}
$$

The same identity gives a uniform local perturbation bound. If $v,w$ and the compared means lie in a fixed compact interval inside $(0,1)$, then

$$
|J(a,c;v,w)-J(a,c;v',w')|
\le C\bigl(a|v-v'|+c|w-w'|\bigr),
\tag{E.17}
$$

where $C$ depends only on that interval, not on the nonnegative weights. Indeed, $H_2'$ is bounded there, and multiplying the change in the pooled mean by $a+c$ gives at most $a|v-v'|+c|w-w'|$. This proves (E.17), including zero weights.

### E.5 Robust feasibility, including the boundary budget

Fix an interior Bernoulli instance $\mu$ with unique best arm $b$, put $q=\mu_b$, and suppose $F=F_{k,u}(B;\mu)\lt \infty$. Define the pilot event

$$
\mathcal G_r=\left\{\max_j|\widehat\mu_j-\mu_j|\le\delta\right\}.
$$

Hoeffding's inequality gives

$$
\Pr_\mu(\mathcal G_r^c)
\le2n\exp(-2t_0\delta^2)
\le2n\exp(-2H^{3/2}).
\tag{E.18}
$$

For this fixed instance, all sufficiently small $r$ have the following property on every pilot outcome in $\mathcal G_r$: the gate passes, its anchor is $b$, and

$$
\mu_i\le v_i\le\mu_i+2\delta,
\qquad q-2\delta\le w\le q,
\qquad v_i\lt w.
\tag{E.19}
$$

This follows by making $2\delta$ smaller than the fixed distances of all means from the endpoints and $4\delta$ smaller than the smallest best-arm gap.

Choose one canonical optimal design $(p^*,a^*,c^*)$ of the true program at budget $B$; canonical means its weights vanish whenever $p_E^*=0$. There are finitely many positive-probability branches, so

$$
M=\max_{E:p_E^*>0,E\ne\varnothing}
\left\{\frac{c_E^*}{p_E^*},\max_{i\in E}\frac{a_{E,i}^*}{p_E^*}\right\}
\lt \infty.
\tag{E.20}
$$

The design is fixed only for this proof; the policy does not know it. By (E.17)--(E.19), for a constant $C_\mu$ and every sufficiently small $r$, uniformly over all good pilot outcomes,

$$
\begin{aligned}
J(a_{E,i}^*,c_E^*;v_i,w)
&\ge J(a_{E,i}^*,c_E^*;\mu_i,q)
-C_\mu\delta(a_{E,i}^*+c_E^*)\\
&\ge p_E^*(1-2C_\mu M\delta).
\end{aligned}
\tag{E.21}
$$

Scale all nonzero weights by $1+\rho$ and leave $p^*$ unchanged. Positive homogeneity gives robust information at least

$$
(1+\rho)(1-2C_\mu M\delta)p_E^*\ge p_E^*
\tag{E.22}
$$

eventually, because $\delta/\rho\to 0$. The scaled total sample weight is at most $B(1+\rho)$, even if the original optimum uses exactly $B$. The caps hold eventually because $(1+\rho)M\le K$. Zero-probability branches remain zero. All output moment constraints are unchanged. Thus (E.7) is feasible on **every** good pilot outcome for all sufficiently small $r$.

This proves robust feasibility at the boundary without assuming that $B$ exceeds the instance's minimum feasible sample coefficient or that the original optimum has strict information slack.

### E.6 Uniform control of the selected objective on good pilots

Let $(\widehat p,\widehat a,\widehat c)$ be the selected robust optimizer on a good pilot outcome. Its anchor is the true best. The pilot gap error is

$$
|\widehat\Delta_i-\Delta_i|\le2\delta.
\tag{E.23}
$$

Compare its estimated objective with the scaled witness from E.5. Its optimality yields

$$
\widehat C(\widehat a)
\le (1+\rho)\widehat C(a^*)
\le(1+\rho)(F+2\delta B).
$$

Its total sampling weight is at most $B(1+\rho)$, so (E.23) also bounds the difference between its true and estimated objectives. Therefore

$$
C_\mu(\widehat a):=
\sum_{E\ne\varnothing}\sum_{i\in E}\Delta_i\widehat a_{E,i}
\le(1+\rho)(F+4\delta B).
\tag{E.24}
$$

This is a deterministic bound for every good pilot outcome, once $r$ is sufficiently small. It requires no continuity or uniqueness of the true optimizer and no convergence of the selected allocation vector.

### E.7 Uniform main-stage success despite small output probabilities

On a good pilot, take any positive-probability nonempty selected branch and write

$$
\alpha_i=\widehat a_{E,i}/\widehat p_E,
\qquad \gamma=\widehat c_E/\widehat p_E.
$$

The robust information constraint, homogeneity, and (E.16) imply

$$
J(\alpha_i,\gamma;\mu_i,q)\ge1,
\qquad 0<\alpha_i,\gamma\le K.
\tag{E.25}
$$

These conditional weights also have a common positive lower bound depending only on the fixed true instance. Indeed, evaluating the minimization at $z=q$ and $z=\mu_i$ gives

$$
J(\alpha_i,\gamma;\mu_i,q)
\le\alpha_i\operatorname{kl}(\mu_i,q),
\qquad
J(\alpha_i,\gamma;\mu_i,q)
\le\gamma\operatorname{kl}(q,\mu_i).
$$

Consequently

$$
\alpha_i\ge\frac1{\operatorname{kl}(\mu_i,q)},
\qquad
\gamma\ge\frac1{\operatorname{kl}(q,\mu_i)}.
\tag{E.26}
$$

Let $h_\mu>0$ be the minimum of these finitely many reciprocal divergences. Every used main stream has at least $h_\mu L$ observations. This conclusion holds even when some selected output probabilities tend to zero.

After the inflation and rounding in (E.8), monotonicity in sample weights yields a true-means normalized statistic at least $1+\eta$. The two normalized weights are at most $3K$ for sufficiently small $r$. On a fixed interior neighborhood of the true means, (E.17) therefore bounds its change under empirical errors of size $\epsilon_L$ by at most $C_\mu K \epsilon_L$.

Choose a fixed sufficiently small $c_\mu>0$ and set

$$
\epsilon_L=c_\mu\eta/K.
\tag{E.27}
$$

If all used main empirical means are within this distance of their true means, the normalized empirical statistic is at least $1+3\eta/4$, and the empirical ordering is correct, for all sufficiently small $r$. Since

$$
\beta/L=1+O(\log L/L)=1+o(\eta),
$$

every candidate then certifies. Hoeffding's inequality and (E.26) give constants $C_\mu',c_\mu'>0$ for which, uniformly in all good pilots and all their positive-probability nonempty branches,

$$
\Pr_\mu(\text{main fails}\mid\text{pilot},E)
\le C_\mu'\exp\left(-c_\mu'\frac{L\eta^2}{K^2}\right)
=C_\mu'\exp\left(-c_\mu'\frac{L}{(\log L)^{17/8}}\right).
\tag{E.28}
$$

The constants depend only on the fixed instance and $n$, not on the pilot-selected design or its smallest positive output probability. The caps and the lower bounds (E.26) are what make this uniform statement possible.

### E.8 Recovery, fallback, and all first-order costs

For all sufficiently small $r$, good pilots pass the gate and have a feasible program. Hence, by (E.18) and (E.28),

$$
\Pr_\mu(\text{recovery invoked})
\le2n e^{-2(\log L)^{3/2}}
+C_\mu'\exp\left(-c_\mu'\frac{L}{(\log L)^{17/8}}\right).
\tag{E.29}
$$

Both terms multiplied by $Q=O(L^2)$ are $o(L)$. Thus expected recovery samples and regret are $o(L)$.

Write $\Delta_{\min}=\min_{i\ne b}(q-\mu_i)>0$. The recovery radius tends to zero. For large $L$, if each recovery empirical mean is within $\Delta_{\min}/8$ of its true mean, its empirical anchor is $b$, and all other $n-1$ arms certify below that anchor. Every possible pre-drawn $d\le n-1$ is therefore satisfied. Freshness gives, conditional on every pre-recovery history,

$$
\Pr_\mu(\text{recovery fails}\mid\text{pre-recovery history})
\le2n\exp(-\Delta_{\min}^2Q/32).
\tag{E.30}
$$

Because $nt_F=O_n(e^{2L}L)$, its product with (E.30) is $o(L)$. Expected fallback samples and regret are $o(L)$, including after bad pilots or infeasible robust programs.

The pilot costs $nt_0=O_n((\log  L)^2)=o(L)$. Conditional on any pilot with a feasible program, averaging (E.8) over its output probabilities gives expected main samples at most

$$
(1+\eta)B(1+\rho)L+n.
\tag{E.31}
$$

This bound holds for bad as well as good pilots; when the gate or feasibility test fails, there are no main samples. Equations (E.29)--(E.31) therefore prove

$$
\limsup_{r\downarrow0}\mathbb E_\mu\tau_r/L\le B.
\tag{E.32}
$$

On a good pilot, the anchor is the true best. The averaged main regret is at most $(1+\eta)L C_\mu(\widehat a)+n$, so (E.24) makes its normalized limsup at most $F$. On a bad pilot, the pathwise main sample cap in (E.11), together with (E.18), bounds expected main regret by

$$
O_n(KL)\,2n e^{-2(\log L)^{3/2}}=o(L).
\tag{E.33}
$$

Adding pilot, recovery, and fallback proves

$$
\limsup_{r\downarrow0}R_\mu(A_r^{B,k,u})/L
\le F_{k,u}(B;\mu).
\tag{E.34}
$$

The uniformly valid policy and (E.32) meet the hypotheses of the exact-frontier lower bound, equation (125). It supplies the reverse liminf inequality. Hence the regret ratio converges to $F$, proving (182) and Theorem 10.

### E.9 Quantifiers and limits of the assertion

For every fixed finite input budget $B$, this construction is one family of policies, independent of $\mu$. The proof may fix a different optimal design and different constants when analyzing different instances, but those designs and constants do not enter the policy. It follows that the family simultaneously has the claimed pointwise limit at **every** fixed feasible interior unique-best Bernoulli instance. The construction can take $B,k,u$ as parameters, so there is no need to supply a separate reference vector when changing them.

At an instance for which the conditional program at $B$ is infeasible, the same policy remains uniformly risk-correct, has the prescribed output moments, and stops after a deterministic finite cap. No finite logarithmic sample bound at that instance is claimed or possible under the exact-frontier theorem. $B=0$ can be covered by the same fallback convention; since $k\ge 1$, no interior unique-best instance has a feasible zero-budget program, so its pointwise attainment assertion is vacuous.

The theorem does not give a rate uniform over the feasible instance set and does not claim a computational complexity bound for its convex optimization step. These qualifications do not weaken its sample-complexity and regret statements or the boundary-feasibility result.
