# Finite random seeds in risk-sensitive ski rental

## Exact performance, a sharp quadratic resource scale, and the next continuous asymptotic term

Research manuscript, 30 November 2026. Written mathematical results; no external peer review or completed Lean verification is asserted.

### Abstract

We determine the optimal continuous-time ski-rental algorithm when its private randomization consists of one uniform choice among $m$ seeds and performance is measured by the worst $q$-fraction of its costs. For every integer $m\ge1$ and every real $0\lt q\le1$, the optimum is given by a positive triangular recurrence and a unique scalar root. The matching lower bound covers every seed-to-purchase-time map, including repeated outputs and initially unrestricted purchase times. Randomization improves on the deterministic ratio two exactly when $mq>1$. That existence threshold is much smaller than the resource scale needed to preserve the advantage of the ideal continuously randomized optimum. Writing $\Delta_m(q)$ and $\Delta(q)$ for the two advantages below two, we prove, uniformly in all integers $m\ge1$,

$$
\frac{\Delta_m(q)}{\Delta(q)}
=\exp\!\left(-\frac{\beta}{mq^2}\right)+O(q),
\qquad
\beta=\frac{c^2}{2c-1},\quad e^c=1+2c,
\qquad q\downarrow0.
$$

Thus $mq^2$, rather than $mq$, governs retention of the exponentially small optimal advantage. All fractional parts of $mq$ are covered. We also identify the exact second continuous asymptotic term, separating the moving-parameter correction from the smaller spectral remainder. The original continuous amplitude, explicit remainder bounds, and distributional results are retained with their proofs in the baseline appendix. The claims concern fixed uniform seeds and exact real purchase times; they are not entropy bounds or finite-clock-precision bounds.

## 1. Model, inherited results, and what changes

Normalize the rental rate and buying price to one. A season has an adversarially fixed length $s>0$. Purchasing at time $x$ incurs

$$
L_s(x)=\begin{cases}s,&x>s,\\1+x,&x\le s,\end{cases}
\qquad \operatorname{OPT}(s)=\min(s,1).
$$

Purchase at equality is included. A never-buy time has cost $s$. For an integrable loss $Y$ and tail mass $q\in(0,1]$, use

$$
\operatorname{CVaR}_{1-q}(Y)
=\inf_{z\in\mathbb R}\left\{z+q^{-1}\mathbb E(Y-z)_+\right\}.
$$

Risk is over the algorithm's private randomness, not over a random season. A uniform-seed algorithm is a deterministic map from $\{1,\ldots,m\}$ to $[0,\infty]$, sampled with probabilities $1/m$. Different seeds may return the same time. Set

$$
a_m(q)=\inf_{x_1,\ldots,x_m}
\sup_{s>0}\frac{\operatorname{CVaR}_{1-q}(L_s(X))}{\min(s,1)},
\qquad \Delta_m(q)=2-a_m(q).
\tag{F1}
$$

Let $a(q)$ be the corresponding infimum over arbitrary laws and $\Delta(q)=2-a(q)$. Deterministic purchase at one is admissible, and unrestricted randomization includes every finite seed map. Consequently

$$0\le\Delta_m(q)\le\Delta(q).\tag{F2}$$

Christianson, Sun, Low, and Wierman [R1] characterize the unrestricted optimum by a delay equation. Their characteristic constant $c>0$ satisfies $e^c=1+2c$; neither that equation nor $c$ is a new contribution here. The preserved baseline establishes

$$
\Delta(q)\sim A e^{-c/q},\qquad
A=\frac{e^c}{c(2c-1)}\int_0^1\frac{e^{cv}-1}{1+v}\,dv.
\tag{F3}
$$

Its positive averaging argument, uniform parameter control, two explicit error estimates, logarithmic quantile limit, and upper-end profile remain valid and are reproduced in the baseline appendix. The present principal addition is the complete optimum under a fixed uniform seed resource, followed by a uniform comparison of its exponentially small advantage with (F3).

The resource models must be distinguished. A uniform $m$-seed map is not an arbitrary distribution supported on at most $m$ points. A fixed string of $b$ independent fair bits gives exactly the uniform model with $m=2^b$, including maps that discard information by returning repeated times. Variable-length bit generation, expected entropy, arbitrary nonuniform seeds, time quantization, and costs of storing real thresholds are outside (F1).

Dinitz et al. [R2] study expected competitive cost subject to tail-probability constraints. Their SODA 2024 paper provides a close structural comparison, but its objective differs from CVaR and is not subsumed by our theorem. Input-prediction CVaR [R3] and risk-sensitive Bahncard/energy models [R4] are likewise distinct. We do not claim transfer to them without a new optimization-to-recurrence proof. The finite-seed existence obstruction resembles the source paper's atom argument; our principal claims are the complete finite-resource lower and upper bounds and the uniform quadratic resource law. Nekouyan et al. [R6] already combine internal-randomness CVaR with bounded price adaptivity in online selection. Their resource bound counts price changes, and their correlated mechanism uses a continuous uniform seed. We do not claim the first joint study of tail risk and algorithmic resources; the resource in (F1) is the cardinality of a fixed equiprobable sample space.

## 2. The complete finite-parameter optimum

Write

$$r=mq,\qquad k=\lfloor r\rfloor,\qquad \theta=r-k.\tag{F4}$$

**Theorem Finite1 (exact uniform-seed frontier).** If $r\le1$, then $a_m(q)=2$. If $r>1$, define for every $a>1$

$$
u_i(a)=\sum_{j=0}^{i-1}\frac1{r(a-1)+j}
\quad(1\le i\le k),
\tag{F5}
$$

and, for $k\lt i\le m$,

$$
u_i(a)=\frac{r+\sum_{j=1}^{k-1}u_{i-j}(a)+\theta u_{i-k}(a)}{ra-1}.
\tag{F6}
$$

An empty sum is zero, and a term multiplied by $\theta=0$ is omitted. There is exactly one $a\in(1,2)$ satisfying

$$u_m(a)=1.\tag{F7}$$

That root equals $a_m(q)$. The times $u_1(a),\ldots,u_m(a)$ are strictly increasing in $(0,1]$ and give an optimal algorithm. Every purchase-jump competitive ratio equals $a_m(q)$. The lower bound is valid for the full algorithm class in (F1), rather than only for equalizer strategies.

This is an exact characterization at all parameters, including $q=1$, integer $mq$, and noninteger $mq$. It uses a finite recurrence with monotone scalar root finding. A rolling sum evaluates (F5)-(F6) in $O(m)$ arithmetic operations for each trial $a$; this is an arithmetic-operation statement, not a bit-complexity bound at arbitrary real input precision.

### 2.1 A valid restriction of the purchase domain

Any positive probability at zero gives an unbounded ratio as $s\downarrow0$. Any positive probability at infinity gives an unbounded ratio as $s\to\infty$. Thus an algorithm with finite ratio uses positive finite times. Sort these as $t_1\le\cdots\le t_m$.

Replace each by $\widetilde t_i=\min(t_i,1)$. For $s\lt 1$ the cost vector is unchanged. For $s\ge1$ the truncated cost vector is $1+\widetilde t_i$, coordinatewise no larger than $1+t_i$. The original algorithm has cost vector $1+t_i$ at any season exceeding all its finitely many times. CVaR monotonicity therefore shows that this replacement cannot increase the supremum ratio. This argument compares suprema; truncation does not decrease the cost at every individual season.

Every finite-ratio strategy has ratio strictly greater than one: at its first positive purchase time a positive mass pays strictly more than the offline optimum, and all other losses are at least that optimum. Thus the comparison value $a>1$ used in the recursions loses no feasible better strategy. It is consequently enough to consider

$$0\lt t_1\le\cdots\le t_m\le1.\tag{F8}$$

For seasons strictly between consecutive distinct purchase times below one, the set of purchased seeds is fixed. If it has at least $q$ mass, the top-tail cost is constant; otherwise the top tail consists of all purchases and a fixed amount of still-renting mass. Its cost is affine in $s$ with a nonnegative constant term. After division by $s$, the ratio is nonincreasing. At a purchase time the entire atom is included. At and above one the ratio is constant, and the last purchase-jump ratio is at least that value. Checking the purchase jumps therefore controls all seasons.

### 2.2 Finite tail sorting and a lower bound for every algorithm

At a virtual prefix of $i$ purchased seeds, bought losses $1+t_j$ exceed the rental loss $t_i$ and are ordered by $t_j$. Sorting the losses and filling the worst $r=mq$ seed units gives

$$
R_i=
\begin{cases}
\displaystyle\frac{i+\sum_{j=1}^{i}t_j+(r-i)t_i}{rt_i},&i\le r,\\[6pt]
\displaystyle\frac{r+\sum_{j=0}^{k-1}t_{i-j}+\theta t_{i-k}}{rt_i},&i>r.
\end{cases}
\tag{F9}
$$

For distinct times this is the actual ratio at season $s=t_i$. With tied times, the actual jump includes all the tied seeds. Replacing some of their losses by rental losses can only reduce CVaR, so every virtual-prefix inequality $R_i\le a$ is still necessary. This treats repeated outputs without perturbing their times or silently splitting an atom across seasons.

For $r>1$, inequalities (F9) are equivalent to

$$
[r(a-1)+i-1]t_i\ge i+\sum_{j\lt i}t_j\quad(i\le k),
\tag{F10}
$$

$$
(ra-1)t_i\ge r+\sum_{j=1}^{k-1}t_{i-j}+\theta t_{i-k}\quad(i>k).
\tag{F11}
$$

All denominators are positive and all prior-time coefficients nonnegative. The equality solution of (F10) has successive increments $1/[r(a-1)+i-1]$, giving (F5); the remaining equality recursion is (F6). Induction therefore proves

$$t_i\ge u_i(a)\quad(1\le i\le m)\tag{F12}$$

for every feasible algorithm with ratio at most $a$. This is the matching lower bound; the equalizer form was derived from necessary inequalities, not imposed on the algorithm class.

### 2.3 Root and attaining construction

Every $u_i(a)$ is positive, continuous, and strictly decreasing in $a>1$. This is clear in (F5), and follows inductively in (F6) from the positive, decreasing numerator and increasing positive denominator. The sequence in $i$ is strictly increasing. At the first delayed step direct subtraction yields

$$
(ra-1)(u_{k+1}-u_k)
=\theta+(1-\theta)(u_k-u_1)>0.
\tag{F13}
$$

If $k=1$, then $r>1$ forces $\theta>0$. If $\theta=0$, then $k\ge2$ and $u_k>u_1$. Subsequent differences are positive weighted sums of previous differences divided by $ra-1$. If $k=m$, no delayed step is needed.

At $a=2$, all initial values are below one because $k\le r$ and

$$\sum_{j=0}^{k-1}\frac1{r+j}\lt 1.$$ 

For $k=1$ use $r>1$; for $k\ge2$ the estimate is strict even at $k=r$. The delayed recursion has fixed point one, and its lag coefficients sum to $(r-1)/(2r-1)\lt 1$. Every later value is also below one. On the other hand, $u_1(a)\to\infty$ as $a\downarrow1$, and hence $u_m(a)\to\infty$. Existence and uniqueness of (F7) follow.

At that root the strictly increasing times $t_i=u_i(a)$ lie in $(0,1]$, end at one, and satisfy (F9) with equality. The jump reduction proves they attain $a$. If a smaller ratio $a'$ were feasible, (F12) would imply $1\ge t_m\ge u_m(a')>1$, a contradiction. This proves Theorem Finite1 for $r>1$.

If $r\le1$, every seed carries mass at least $q$. At its finite positive purchase time $t$, an atom of mass at least $q$ has loss $1+t$. The resulting ratio is at least $(1+t)/\min(t,1)\ge2$. Zero or infinite times instead give an unbounded ratio. Purchase at one attains two. This completes the theorem. $\square$

### 2.4 Existence threshold, bit budget, and an important nonmonotonicity

**Corollary Finite2 (first beneficial randomization).** Uniform seeds can beat two exactly when $mq>1$. The same *existence threshold* holds if only support cardinality at most $m$ is prescribed and the probabilities may be arbitrary: necessity follows from an atom of mass at least $1/m$, and the uniform construction proves sufficiency. The exact optimal values of these two classes are not identified with each other.

For $b$ fair bits the least bit count allowing any strict advantage is

$$b_{\rm first}(q)=\lfloor\log_2(1/q)\rfloor+1.\tag{F14}$$

Uniform resource classes are nested when the seed count is multiplied by an integer: repeat every output the same number of times. Thus

$$\Delta_m(q)\le\Delta_{\ell m}(q)\quad(\ell\in\mathbb N_{\ge1}).\tag{F15}$$

They need not be nested for consecutive seed counts. For example at $q=1/2$, exact rational recursion certificates enclose

$$
1.9784\lt a_3(1/2)\lt 1.9786,
\qquad
1.9807\lt a_4(1/2)\lt 1.9808.
\tag{F16}
$$

The three-seed optimum is strictly better. The certificate evaluates $u_m$ at each rational endpoint and verifies $u_m(a_{\rm low})>1>u_m(a_{\rm high})$. The statements about arbitrary $m$ below do not assume monotonicity in every integer $m$. Fair-bit counts, whose seed counts double, do have the inclusion property (F15).

## 3. Stable evaluation and the first resource band

Let $b=a-1$ and $D_i(a)=1/b-u_i(a)$. For $1\le i\le k$,

$$D_i(a)=\frac1b-\sum_{j=0}^{i-1}\frac1{rb+j}>0.\tag{F17}$$

The strict positivity follows by comparing the sum with $i/(rb)\le1/b$, with strictness when $i=r\ge2$. Subsequently

$$
(ra-1)D_i=\sum_{j=1}^{k-1}D_{i-j}+\theta D_{i-k}.
\tag{F18}
$$

At the optimum, the exact endpoint equation is

$$\Delta_m=(1-\Delta_m)D_m(2-\Delta_m).\tag{F19}$$

It avoids a late subtraction of nearly equal numbers when the advantage is exponentially small. For $1\lt r\le2$, the single effective lag gives the exact special case

$$
\Delta_m=\frac{r-1}{r}
\left(\frac{r-1}{2r-1-r\Delta_m}\right)^{m-1}.
\tag{F20}
$$

The endpoint $r=2$ agrees with the two-point initial segment and $\theta=0$. The optimizing root is always the one specified by (F7); no other algebraic root is declared optimal.

At $q=1$ the whole sequence is in the initial segment, so the exact risk-neutral finite-seed value satisfies

$$\sum_{j=0}^{m-1}\frac1{m(a_m(1)-1)+j}=1.\tag{F21}$$

This endpoint provides a useful check. Limited randomness in risk-neutral ski rental is already a familiar question: an IISc 2022 course problem asks for a one-fair-bit algorithm with ratio at most $1.81$ [R5]. The main new scaling theorem concerns $q\downarrow0$, not a new claim of priority for the finite-randomness concept or risk-neutral special cases.

## 4. The sharp resource law

The uniform renewal and implicit-parameter analysis in the next part proves the following theorem using (F18)-(F19).

**Theorem Resource1 (uniform critical law).** There are constants $K\lt \infty$ and $q_0>0$, independent of $m$, such that for $0\lt q\lt q_0$,

$$
\sup_{m\ge1}\left|
\frac{\Delta_m(q)}{\Delta(q)}
-\exp\!\left(-\frac{\beta}{mq^2}\right)
\right|\le Kq,
\qquad \beta=\frac{c^2}{2c-1}>0.
\tag{F22}
$$

For $r=mq$ sufficiently large there is also the more informative logarithmic estimate

$$
\log\frac{\Delta_m(q)}{\Delta(q)}
=-\frac{\beta}{mq^2}
+O\!\left(\frac1{mq}+\frac1{m^2q^3}
+q^{-1}e^{-\kappa/q}\right),
\tag{F23}
$$

where all constants are uniform in $m,q$ and $\{mq\}$. The logarithm is used only in the positive-gap regime. Formula (F22) covers $mq\le1$ as well.

In particular, for arbitrary integer-valued $m=m(q)$ as $q\downarrow0$,

$$
\frac{\Delta_m(q)}{\Delta(q)}\longrightarrow
\begin{cases}
0,&mq^2\to0,\\
e^{-\beta/\lambda},&mq^2\to\lambda\in(0,\infty),\\
1,&mq^2\to\infty.
\end{cases}
\tag{F24}
$$

These are fractions of the exponentially small advantage below two. They are not relative errors of the full competitive ratio, which tends to two throughout the high-risk limit. The absence of a fractional-part correction in the leading critical law is proved; it is not inferred from integer-subsequence data.

For completeness, the small-$mq^2$ conclusion can also be obtained from the large-$r$ theorem without a hidden assumption $mq\to\infty$. Choose

$$M=m\left\lceil q^{-3/2}/m\right\rceil.$$

Then (F15) gives $\Delta_m\le\Delta_M$, while $Mq\ge q^{-1/2}\to\infty$ and $Mq^2\le q^{1/2}+mq^2\to0$. The large-$r$ limit and (F2) squeeze the desired ratio to zero. This explicitly covers bounded $mq$ and the no-advantage region.

### 4.1 Exact leading seed complexity for retaining a prescribed fraction

Fix $\eta\in(0,1)$. For sufficiently small $q$, let

$$m_\eta(q)=\min\{m\ge1:\Delta_m(q)\ge\eta\Delta(q)\}.$$

**Corollary Resource2 (resource inversion).**

$$
m_\eta(q)=\frac{\beta}{\log(1/\eta)}q^{-2}+O(q^{-1}).
\tag{F25}
$$

Indeed $f(\lambda)=e^{-\beta/\lambda}$ is strictly increasing with nonzero derivative at $\lambda_\eta=\beta/\log(1/\eta)$. The uniform error (F22) excludes every integer with $mq^2\le\lambda_\eta-Cq$ and provides a successful integer just above $(\lambda_\eta+Cq)/q^2$, for a sufficiently large fixed $C$. This also proves the minimizing set is nonempty in the stated regime. It does not assume monotonicity for consecutive $m$.

For fair bits, the corresponding minimum satisfies

$$
b_\eta(q)=2\log_2(1/q)+\log_2\!\frac{\beta}{\log(1/\eta)}+O(1).
\tag{F26}
$$

Integer rounding is retained in the $O(1)$ term. Asymptotically complete retention is possible along a bit sequence exactly when

$$b(q)-2\log_2(1/q)\longrightarrow+\infty.\tag{F27}$$

Equations (F14) and (F26) distinguish the first nonzero benefit from preserving a fixed fraction of the ideal benefit. They do not assign a positive practical value to an exponentially tiny difference in competitive ratios.

## 5. Verification scope and reproducible evidence

The proof of Finite1 is finite and exact; the resource theorem is a uniform analytic statement. A separate reproduction program checks finite instances using rational arithmetic, evaluates the actual tail by sorting losses, and compares floating-point optimization inequalities with the scalar recurrence. It includes $m=1$, $q=1$, the no-gain boundary, fractional tail masses, and the nonmonotone example (F16). High-precision computations compare the critical law against the original continuous DDE under two numerical configurations. Those configurations share one solver; they are not represented as independent solvers or rigorous global integration certificates.

The constant $\beta$ is defined exactly in (F22); its illustrative value is approximately $1.0434652642617072568$. Numerical checks support implementation and reveal finite-parameter deviations; the all-parameter and uniform conclusions rely on the displayed proofs. No physical experiment, finite-clock guarantee, entropy lower bound, or completed formal verification is claimed.

## 6. Preservation and references

The subsequent analytic part gives full proofs of the resource theorem and the next continuous asymptotic term. The final baseline appendix reproduces all mathematical statements and proofs of the original amplitude manuscript, with its source attributions and limits. Historical text in that appendix describes its own earlier verification state; the current artifact's verification state is recorded separately. No prior correct conclusion is replaced by the finite-seed restriction.

- **[R1]** N. Christianson, B. Sun, S. Low, A. Wierman. *Risk-Sensitive Online Algorithms*. Full proof version: arXiv:2405.09859v2. [Full text](https://arxiv.org/html/2405.09859v2). COLT 2024 extended abstract: PMLR 247:1140-1141. A separate short presentation appears in *ACM SIGMETRICS Performance Evaluation Review* 52(2):6-8, DOI [10.1145/3695411.3695415](https://doi.org/10.1145/3695411.3695415); this DOI is not the COLT item.
- **[R2]** M. Dinitz, S. Im, T. Lavastida, B. Moseley, S. Vassilvitskii. *Controlling Tail Risk in Online Ski-Rental*. SODA 2024:4247-4263. DOI [10.1137/1.9781611977912.147](https://doi.org/10.1137/1.9781611977912.147). [Author full text](https://arxiv.org/html/2308.05067v1).
- **[R3]** S. Angelopoulos, C. Dürr, G. Melidi. *Decision-Theoretic Approaches for Improved Learning-Augmented Algorithms*. arXiv:2501.17701v2, 2025; ICLR 2026 conference record. [Inspected preprint](https://arxiv.org/html/2501.17701v2).
- **[R4]** L. Himmelreich, N. Christianson, A. Wierman. *Risk-Sensitive Peak-Aware Energy Scheduling: Competitive and Learning-Augmented Algorithms*. ACM e-Energy 2026:240-271. DOI [10.1145/3744255.3811739](https://doi.org/10.1145/3744255.3811739). Publication metadata and author/institutional summaries were obtained; its full proof text was not obtained in this research round. No equivalence or exclusion theorem about its full results is asserted.
- **[R5]** S. Barman. *Algorithms under Uncertainty, Homework 2*, IISc, 2022, problem 1, "Ski-rental with Limited Randomness." [Original course PDF](https://www.csa.iisc.ac.in/~barman/AlgUncertain/static/HWs/hw2.pdf). This is cited as an earlier pedagogical example, not as a peer-reviewed research contribution.

- **[R6]** H. Nekouyan, B. Sun, R. Boutaba, X. Tan. *Risk-Sensitive Online Selection with Bounded Adaptivity*. arXiv:2512.02427v2, 12 May 2026. [Full text](https://arxiv.org/html/2512.02427v2). The inspected model and principal statements are in Sections 2–3, including Algorithm 1 and Theorems 1–4; no complete independent verification of its appendices is asserted. The v1 title was *Posted Pricing for Online Selection: Limited Price Changes and Risk Sensitivity*.

The bounded source search did not identify a theorem matching the complete uniform-seed frontier and uniform quadratic critical law. This is not a certification of global priority. The model is a precisely specified extension of an established CVaR problem, not a claim that the source authors explicitly stated this exact finite-seed problem as an open question.


# Analytic proofs of the resource law and the second term

## Uniform renewal estimates for finite random seeds

Write $a(q)$ for the optimal continuous-randomness competitive ratio and
$\Delta(q)=2-a(q)$. Let $a_m(q)$ be the optimum obtained from $m$ equally
likely random seeds, allowing different seeds to prescribe the same purchase
time, and set $\Delta_m(q)=2-a_m(q)$. Theorem Finite1 supplies the exact
finite-parameter characterization used below. We prove a uniform asymptotic
comparison, including the resource scale required to preserve a prescribed
fraction of $\Delta(q)$.

Put

$$
r=mq,\qquad k=\lfloor r\rfloor,\qquad \theta=r-k.
$$

For $r>1$, Theorem Finite1 characterizes $a_m(q)$ by $t_m(a)=1$, where

$$
t_i(a)=\sum_{j=0}^{i-1}\frac{1}{r(a-1)+j},
\qquad 1\le i\le k,
\tag{Renew1}
$$

and

$$
(ra-1)t_i(a)
=r+\sum_{j=1}^{k-1}t_{i-j}(a)+\theta t_{i-k}(a),
\qquad i\ge k+1.
\tag{Renew2}
$$

The last coefficient is zero when $r$ is an integer. All arguments involving
large $r$ below are uniform in the fractional part $\theta$.

Let $c_a>0$ be the unique positive solution of

$$
e^{c_a}=1+a c_a,
$$

and define

$$
\begin{aligned}
C_a&=\frac{e^{c_a}}{c_a(ac_a-a+1)}
\int_0^1\frac{e^{c_av}-1}{a-1+v}\,dv,\\
B(a)&=(a-1)C_a,\qquad c=c_2,\qquad A=B(2),\\
\mu_a&=\int_0^1s\frac{e^{c_as}}a\,ds
=\frac{ac_a-a+1}{ac_a}.
\end{aligned}
\tag{Renew3}
$$

The continuous-randomness result gives
$\Delta(q)=Ae^{-c/q}(1+O(e^{-\gamma_c/q}))$ for some fixed
$\gamma_c>0$. The constant governing the finite-seed correction is

$$
\boxed{\beta=\frac{c^2}{2c-1}}.
\tag{Renew4}
$$

In particular, $\beta>0$.

### The characteristic root, uniformly in the fractional part

Fix the compact parameter interval

$$
I=[39/20,2].
$$

**Lemma Renew5.** For all sufficiently large $r$ and every $a\in I$, there is
one positive number $z_r(a)$ satisfying

$$
ra-1=\sum_{j=1}^{k-1}e^{z_r(a)j/r}
+\theta e^{z_r(a)k/r}.
\tag{Renew5}
$$

Uniformly for $a\in I$ and $\theta=\{r\}\in[0,1)$,

$$
z_r(a)=c_a+\frac{\beta_a}{r}+O(r^{-2}),
\qquad
\beta_a=\frac{a c_a^2}{2(e^{c_a}-a)}
=\frac{c_a}{2\mu_a}.
\tag{Renew6}
$$

Moreover, $z_r(a)$ and $\partial_a z_r(a)$ are uniformly bounded, and $z_r(a)$
has a positive lower bound independent of $a$ and sufficiently large $r$.

*Proof.* The right side of (Renew5) is $r-1$ at zero and is strictly increasing
to infinity. Its positive solution is therefore unique. Dividing by $r$ gives
a Riemann sum converging uniformly on compact $z$-intervals and $a\in I$ to

$$
\int_0^1e^{zs}\,ds=a.
$$

The latter equation has the positive solution $c_a$. Its derivative with
respect to $z$ is positive and bounded away from zero on a fixed neighborhood
of the compact set $\{c_a:a\in I\}$. Uniform monotonicity consequently places
$z_r(a)$ in that neighborhood for all sufficiently large $r$.

To obtain the first correction without losing uniformity at integer values of
$r$, put $E=e^{z/r}$. Summation of the finite geometric progression gives the
exact equivalent equation for positive $z$:

$$
e^{z(1-\theta/r)}\bigl(1-\theta+\theta e^{z/r}\bigr)
=1+ra(e^{z/r}-1).
\tag{Renew7}
$$

Indeed, multiplying (Renew5) by $E-1$ and rearranging gives
$1+ra(E-1)=E^k(1-\theta+\theta E)$. The equation (Renew7) also holds at
$z=0$ after multiplication, but only its positive root corresponds to
(Renew5).

For bounded $z$ and $0\le\theta\le1$,

$$
e^{-\theta z/r}\bigl(1-\theta+\theta e^{z/r}\bigr)
=1+O(r^{-2}),
$$

because the terms of order $r^{-1}$ cancel. The Taylor remainders are bounded
uniformly on these compact sets. Hence (Renew7) implies

$$
e^z=1+az+\frac{az^2}{2r}+O(r^{-2}).
\tag{Renew8}
$$

First, the nonvanishing derivative at $c_a$ gives $z_r-c_a=O(r^{-1})$.
Substituting this estimate into (Renew8), and then applying Taylor's theorem
once more, gives

$$
(e^{c_a}-a)(z_r-c_a)
=\frac{a c_a^2}{2r}+O(r^{-2}).
$$

The quantity $e^{c_a}-a=ac_a-a+1$ is positive and uniformly separated from
zero on $I$, proving (Renew6).

Finally, implicit differentiation of (Renew5) gives

$$
\partial_a z_r(a)
=\frac{r}{\displaystyle
\sum_{j=1}^{k-1}(j/r)e^{z_r(a)j/r}
+\theta(k/r)e^{z_r(a)k/r}}.
\tag{Renew9}
$$

The denominator divided by $r$ converges uniformly to
$\int_0^1s e^{c_as}\,ds>0$. This proves the derivative bound. The positive
lower bound for $z_r$ follows from uniform convergence to $c_a$.
$\square$

### A uniform contraction for the discrete renewal equation

Define

$$
D_i(a)=\frac1{a-1}-t_i(a),\qquad
\rho=e^{-z_r(a)/r},\qquad H_i=\rho^{-i}D_i(a).
\tag{Renew10}
$$

The constant $1/(a-1)$ is exact: the coefficients on the right of
(Renew2) have total mass $r-1$, and
$(ra-1)-(r-1)=r(a-1)$. Thus

$$
(ra-1)D_i=\sum_{j=1}^{k-1}D_{i-j}+\theta D_{i-k}.
$$

Put

$$
p_j=\frac{e^{z_r(a)j/r}}{ra-1}\quad(1\le j\le k-1),
\qquad
p_k=\frac{\theta e^{z_r(a)k/r}}{ra-1}.
\tag{Renew11}
$$

Equation (Renew5) says $\sum_{j=1}^kp_j=1$, so the tilted recurrence is

$$
H_i=\sum_{j=1}^kp_jH_{i-j},\qquad i\ge k+1.
\tag{Renew12}
$$

For $1\le j\le k-1$ we have

$$
p_j\ge\frac1{2r}.
\tag{Renew13}
$$

No lower bound on $p_k$ is needed; it may be zero.

**Lemma Renew14.** There are constants $K\lt \infty$, $c_0>0$, and $r_0\lt \infty$
such that for every $r\ge r_0$ and $a\in I$, the sequence in (Renew12) has a
limit $C_{a,r}\ge c_0$ and

$$
|H_i-C_{a,r}|\le K e^{-\gamma i/r},\qquad i\ge1,
\qquad \gamma=\log(32/31).
\tag{Renew14}
$$

The constants do not depend on $a$, $r$, $i$, or $\{r\}$.

*Proof.* First consider arbitrary initial data $H_1,\ldots,H_k$. Repeatedly
apply (Renew12) to express $H_{k+x}$, $1\le x\le k$, as a convex combination
of these initial data. The recursion terminates because each lag is positive
and the index strictly decreases. It cannot jump below one before entering
the initial block, because the largest lag is $k$. Write

$$
H_{k+x}=\sum_{v=1}^k W_x(v)H_v,
\qquad W_x(v)\ge0,\qquad \sum_{v=1}^kW_x(v)=1.
$$

If $v\ge x+1$, a direct jump from $k+x$ to $v$ has lag between one and
$k-1$, so (Renew13) gives $W_x(v)\ge1/(2r)$. If $2\le v\le x$, retain the
two-jump paths whose first lag $j$ runs through

$$
x-v+1,\ x-v+2,\ldots,x-1.
$$

There are $v-1$ such paths. After the first jump the index is still at least
$k+1$, and the second lag is between one and $k-1$. Each path has weight at
least $1/(4r^2)$. Combining both cases, including the trivial zero bound for
$v=1$, yields

$$
W_x(v)\ge\frac{v-1}{4r^2}.
\tag{Renew15}
$$

The common subprobability measure on the right has mass

$$
\varepsilon_r=\frac{k(k-1)}{8r^2}\ge\frac1{32},\qquad r\ge4.
$$

The contribution of this common measure is independent of $x$. The remaining
positive measure has mass at most $31/32$. Therefore the range width of the
next block is at most $31/32$ times that of the preceding block, and the next
range is contained in the preceding range. Translation applies the same
argument to every pair of successive blocks. The nested ranges have a
one-point intersection, and the sequence converges to that point.

For the specific initial data (Renew1), the elementary decreasing-function
sum and integral bounds give, uniformly for $1\le i\le k$ and $a\in I$,

$$
t_i(a)=\log\left(1+\frac{i}{r(a-1)}\right)+O(r^{-1}).
\tag{Renew16}
$$

The continuous initial deficit

$$
\frac1{a-1}-\log\left(1+\frac{u}{a-1}\right),\qquad 0\le u\le1,
$$

is bounded below on $I\times[0,1]$ by $1-\log2>0$. It follows that, for
sufficiently large $r$, all initial $D_i$ have a uniform positive lower bound.
Since $\rho^{-i}\ge1$, the same is true of the initial $H_i$. These values
also have a uniform upper bound, because $i/r\le1$, $z_r$ is bounded, and
$D_i$ is bounded. The limit lies between their minimum and maximum, proving
$C_{a,r}\ge c_0$ and a uniform initial range bound.

After $n$ complete blocks the range width is bounded by $K_0(31/32)^n$.
Since each block has $k\le r$ entries, replacing the block count by $i/r$
changes only the fixed multiplicative constant. This proves (Renew14).
$\square$

### An exact invariant and convergence of the amplitude

For $0\le l\le k-1$, define the tail probabilities

$$
P_l=\sum_{j=l+1}^kp_j,
\qquad
\mu_{a,r}=\sum_{j=1}^k j p_j
=\sum_{l=0}^{k-1}P_l.
\tag{Renew17}
$$

**Lemma Renew18.** The limit in Lemma Renew14 satisfies the exact formula

$$
C_{a,r}
=\frac{\displaystyle\sum_{l=0}^{k-1}P_lH_{k-l}}
{\mu_{a,r}}.
\tag{Renew18}
$$

Furthermore,

$$
C_{a,r}=C_a+O(r^{-1}),\qquad
\partial_a C_{a,r}=O(1),
\tag{Renew19}
$$

uniformly for $a\in I$ and sufficiently large $r$.

*Proof.* Set

$$
J_i=\sum_{l=0}^{k-1}P_lH_{i-l}.
$$

Because $P_0=1$ and $P_{l-1}-P_l=p_l$, direct telescoping gives

$$
J_i-J_{i-1}=H_i-\sum_{j=1}^k p_jH_{i-j}=0,
\qquad i\ge k+1.
$$

Thus $J_i=J_k$ thereafter. Taking the limit using Lemma Renew14 gives
$J_k=\mu_{a,r}C_{a,r}$, proving (Renew18).

Write

$$
k_a(s)=\frac{e^{c_as}}a,\qquad
\overline K_a(s)=\int_s^1k_a(v)\,dv,
$$

and let the continuous initial tilted deficit be

$$
H_a(u)=e^{c_au}
\left[\frac1{a-1}-\log\left(1+\frac{u}{a-1}\right)\right],
\qquad 0\le u\le1.
$$

Uniform Riemann-sum estimates, (Renew6), and (Renew16) imply

$$
\begin{aligned}
\frac{\mu_{a,r}}r&=\mu_a+O(r^{-1}),\\
P_l&=\overline K_a(l/r)+O(r^{-1}),\qquad 0\le l\le k-1,\\
H_i&=H_a(i/r)+O(r^{-1}),\qquad 1\le i\le k.
\end{aligned}
\tag{Renew20}
$$

Here is a direct check of uniformity. On $I\times[0,1]$, the relevant
functions and their first derivatives are bounded. Replacing $z_r$ by $c_a$
changes each exponential factor by $O(r^{-1})$. Replacing
$(ra-1)^{-1}$ by $(ra)^{-1}$ changes it by $O(r^{-2})$. The weight at the
last grid point is at most one, and the omitted endpoint segment has length
$\theta/r\le1/r$. Each cumulative Riemann sum therefore has error
$O(r^{-1})$, even when its lower endpoint varies with $l$. The harmonic
initial-data error is bounded by the first summand $1/[r(a-1)]$.

Since $k/r=1-\theta/r$, replacing $(k-l)/r$ by $1-l/r$ changes $H_a$ by
$O(r^{-1})$. Multiplying the bounded factors in (Renew20), summing, and
dividing by $r$ gives

$$
\frac1r\sum_{l=0}^{k-1}P_lH_{k-l}
=\int_0^1\overline K_a(s)H_a(1-s)\,ds+O(r^{-1}).
\tag{Renew21}
$$

The continuous renewal invariant evaluates the integral as $\mu_a C_a$.
Also $\mu_a\ge1/2$, so division by $\mu_{a,r}/r$ is uniformly safe for
large $r$. Equations (Renew18), (Renew20), and (Renew21) prove the first part
of (Renew19).

For the derivative bound, differentiate the finite formula (Renew18) at
fixed $r$, so $k$ and $\theta$ remain fixed. Formula (Renew9) bounds
$\partial_a z_r$. Each $p_j$ has derivative $O(r^{-1})$, uniformly for
$j\le k$, and hence each $P_l$ has derivative $O(1)$. Differentiating the
harmonic initial sum gives a bounded result, because it is a sum of at most
$r$ terms, each of size at most a constant times $r^{-1}$. Consequently the
initial $H_i$ and their parameter derivatives are uniformly bounded. The
numerator in (Renew18), its derivative, and the derivative of its denominator
are therefore $O(r)$, while the denominator itself is bounded below by a
positive multiple of $r$. The quotient rule proves
$\partial_a C_{a,r}=O(1)$. This argument differentiates an explicit finite
formula; it does not interchange differentiation with an unproved uniform
limit. $\square$

### Uniform evaluation at the implicit optimum

**Theorem Renew22.** There are fixed positive constants $q_0,r_0,C,\kappa$
such that for $0\lt q\le q_0$ and $mq\ge r_0$,

$$
\boxed{
\log\frac{\Delta_m(q)}{\Delta(q)}
=-\frac{\beta}{mq^2}
+O\left(\frac1{mq}+\frac1{m^2q^3}
+q^{-1}e^{-\kappa/q}\right).
}
\tag{Renew22}
$$

The absolute value of the $O$ term is bounded by $C$ times the displayed
expression. All constants are independent of $m$, $q$, and $\{mq\}$.

*Proof.* We first locate the finite-parameter optimum uniformly in $I$.
At $a=2$ and sufficiently large $r$, the initial deficits are positive by
(Renew16), and the positive recurrence preserves positivity. Thus
$t_m(2)\lt 1$. At $a=39/20$, the initial $H_i$ and every subsequent $H_i$ are
bounded above by a fixed constant. The positive lower bound for $z_r(a)$
therefore gives

$$
D_m(a)\le K e^{-\kappa_0/q}
$$

for one $\kappa_0>0$, uniformly in sufficiently large $r$. Since
$1/(39/20-1)>1$, this implies $t_m(39/20)>1$ for sufficiently small $q$.
Continuity, together with the uniqueness from Theorem Finite1, places
$a=a_m(q)$ in $I$.

At this root, $t_m=1$, so the endpoint identity is exactly

$$
\Delta_m(q)=(a-1)D_m(a)
=(a-1)e^{-z_r(a)/q}H_m.
\tag{Renew23}
$$

The uniform upper bound on $H_m$ first proves
$\Delta_m(q)=O(e^{-\kappa_0/q})$. This preliminary bound is obtained before
freezing the parameter. Let

$$
B_r(a)=(a-1)C_{a,r}.
$$

Lemmas Renew14 and Renew18 show that $B_r$ is bounded above and away from
zero, has a bounded first derivative, and satisfies
$B_r(2)=A+O(r^{-1})$. They also give

$$
\Delta_m(q)=B_r(a)e^{-z_r(a)/q}
\bigl(1+O(e^{-\gamma/q})\bigr).
\tag{Renew24}
$$

For small $q$ the relative error is less than one half, so logarithms are
legitimate. The bounded derivatives of $B_r$ and $z_r$, combined with
$|a-2|=\Delta_m(q)=O(e^{-\kappa_0/q})$, yield

$$
\log\Delta_m(q)
=\log B_r(2)-\frac{z_r(2)}q
+O\left(e^{-\gamma/q}+q^{-1}e^{-\kappa_0/q}\right).
\tag{Renew25}
$$

On the other hand, the continuous result gives

$$
\log\Delta(q)=\log A-\frac cq+O(e^{-\gamma_c/q}).
$$

The amplitude comparison gives
$\log B_r(2)-\log A=O(r^{-1})$, and Lemma Renew5 gives

$$
z_r(2)-c=\frac\beta r+O(r^{-2}).
$$

Subtracting proves (Renew22), after taking $\kappa$ no larger than the
positive constants in the exponential errors and using $r=mq$.
$\square$

### A uniform phase curve for every seed budget

The logarithmic estimate was proved for sufficiently large $mq$. We now
remove that restriction from the normalized phase curve. Its extension uses
an exact inclusion of strategy classes, not an unproved monotonicity in an
arbitrary change of the integer $m$.

If $M$ is a positive integer multiple of $m$, duplicate every one of the $m$
seeds exactly $M/m$ times. This represents the same probability law using
$M$ equally likely seeds. Consequently

$$
a_M(q)\le a_m(q),\qquad
0\le\Delta_m(q)\le\Delta_M(q).
\tag{Renew26}
$$

Also $0\le\Delta_m(q)\le\Delta(q)$ because the unrestricted strategy class
contains every finite-seed strategy.

**Theorem Renew27 (uniform finite-seed phase curve).** There are constants
$K\lt \infty$ and $q_1>0$ such that, for every $0\lt q\le q_1$,

$$
\boxed{
\sup_{m\in\mathbb N,\,m\ge1}
\left|
\frac{\Delta_m(q)}{\Delta(q)}
-\exp\left(-\frac\beta{mq^2}\right)
\right|\le Kq.
}
\tag{Renew27}
$$

This is an absolute error for the ratio of the two advantages below two. It
is not a uniform relative error for a ratio that may itself be exponentially
small.

*Proof.* Write

$$
R_m(q)=\frac{\Delta_m(q)}{\Delta(q)},\qquad
\lambda=mq^2=rq,\qquad
\varepsilon_q=q^{-1}e^{-\kappa/q}.
$$

For $r\ge r_0$, Theorem Renew22 says

$$
\log R_m(q)=-\frac\beta\lambda+E,
\qquad
|E|\le C\left(\frac q\lambda+
\frac q{\lambda^2}+\varepsilon_q\right).
\tag{Renew28}
$$

Choose a fixed $R\ge r_0$ sufficiently large that $C/R\le\beta/4$.
If $r\ge R$, then $q/\lambda=1/r\le1/R$ and
$Cq/\lambda^2=(C/r)/\lambda\le\beta/(4\lambda)$. Hence

$$
\max(E,0)\le \frac CR+\frac\beta{4\lambda}+C\varepsilon_q.
$$

The elementary inequality $|e^E-1|\le|E|e^{\max(E,0)}$ now gives

$$
\left|R_m(q)-e^{-\beta/\lambda}\right|
\le e^{C/R+C\varepsilon_q}e^{-3\beta/(4\lambda)}
C\left(\frac q\lambda+\frac q{\lambda^2}+\varepsilon_q\right).
\tag{Renew29}
$$

Both $\lambda^{-1}e^{-3\beta/(4\lambda)}$ and
$\lambda^{-2}e^{-3\beta/(4\lambda)}$ are bounded on $(0,\infty)$, while
$\varepsilon_q=o(q)$. Thus (Renew29) is $O(q)$ uniformly in $r\ge R$.

For $r\lt R$, choose the integer multiple

$$
M=m\left\lceil\frac Rr\right\rceil.
$$

Then $R\le Mq\lt R+r\le2R$. Applying (Renew28) to $M$ and absorbing its
$r^{-2}q^{-1}$ error as above gives

$$
0\le R_m(q)\le R_M(q)
\le K_0\exp\left(-\frac{3\beta}{8Rq}\right).
$$

The first inequality is (Renew26). Meanwhile
$e^{-\beta/(rq)}\le e^{-\beta/(Rq)}$. Both terms are $o(q)$ uniformly for
$r\lt R$. Combining the two ranges proves (Renew27). $\square$

**Corollary Renew30 (three resource scales).** Let $q\downarrow0$ and let
$m=m(q)\ge1$ be arbitrary integers.

- If $mq^2\to0$, then $\Delta_m(q)/\Delta(q)\to0$.
- If $mq^2\to\lambda\in(0,\infty)$, then
  $\Delta_m(q)/\Delta(q)\to e^{-\beta/\lambda}$.
- If $mq^2\to\infty$, then $\Delta_m(q)/\Delta(q)\to1$.

Moreover, $\Delta_m(q)/\Delta(q)\to1$ **if and only if** $mq^2\to\infty$.

*Proof.* The three limits follow immediately from Theorem Renew27 and the
continuous extension of $e^{-\beta/\lambda}$ at $\lambda=0$ and
$\lambda=\infty$, with values zero and one, respectively. For necessity in
the last assertion, if $mq^2$ does not tend to infinity, it has a bounded
subsequence. A further subsequence converges to a finite
$\lambda\in[0,\infty)$, along which Theorem Renew27 gives a limit strictly
less than one. $\square$

The scale here concerns retention of the exponentially small randomized
advantage, not the full competitive ratio. All finite positive limits in
Corollary Renew30 remain compatible with both competitive ratios tending to
two.

### Resource inversion and unbiased random bits

**Corollary Renew31.** Fix $\eta\in(0,1)$, and define

$$
m_\eta(q)=\min\left\{m\ge1:
\frac{\Delta_m(q)}{\Delta(q)}\ge\eta\right\}.
$$

For sufficiently small $q$ this set is nonempty, and

$$
\boxed{
m_\eta(q)=
\frac{\beta}{\log(1/\eta)}q^{-2}+O_\eta(q^{-1}).
}
\tag{Renew31}
$$

No monotonicity of the exact function $m\mapsto\Delta_m(q)$ is required.

*Proof.* Let $Kq$ be the error in Theorem Renew27 and take $q$ so small that
$0\lt \eta-Kq\lt \eta+Kq\lt 1$. Put

$$
\lambda_\pm(q)=\frac\beta{\log(1/(\eta\pm Kq))},
\qquad
\lambda_\eta=\frac\beta{\log(1/\eta)}.
$$

The function $u\mapsto\beta/\log(1/u)$ is continuously differentiable on a
neighborhood of $\eta$, so
$\lambda_\pm(q)=\lambda_\eta+O_\eta(q)$. If $R_m(q)\ge\eta$, the uniform
estimate implies $e^{-\beta/(mq^2)}\ge\eta-Kq$, whence
$mq^2\ge\lambda_-(q)$. Conversely the specific integer

$$
m=\left\lceil\frac{\lambda_+(q)}{q^2}\right\rceil
$$

satisfies $e^{-\beta/(mq^2)}\ge\eta+Kq$, and therefore $R_m(q)\ge\eta$.
These bounds prove nonemptiness and (Renew31). $\square$

For $b$ independent unbiased random bits, there are $m=2^b$ equally likely
seeds. Define the centered bit budget

$$
s=b-2\log_2(1/q).
$$

The uniform phase curve becomes

$$
\frac{\Delta_{2^b}(q)}{\Delta(q)}
=\exp(-\beta 2^{-s})+O(q),
\tag{Renew32}
$$

uniformly over all nonnegative integers $b$. The least bit budget retaining a
fixed fraction $\eta$ therefore obeys

$$
b_\eta(q)
=2\log_2(1/q)
+\log_2\left(\frac\beta{\log(1/\eta)}\right)+O_\eta(1).
\tag{Renew33}
$$

To justify this directly, the proof of Corollary Renew31 brackets every
successful seed count below by $\lambda_-(q)/q^2$ and supplies a sufficient
condition $m\ge\lambda_+(q)/q^2$. Restricting to powers of two and taking
logarithms changes these bounds by at most the integer rounding and an
$O_\eta(q)$ term. Integer rounding prevents a uniform $o(1)$ error in
(Renew33) for all $q$.

Finally, Corollary Renew30 gives

$$
\frac{\Delta_{2^{b(q)}}(q)}{\Delta(q)}\longrightarrow1
\quad\Longleftrightarrow\quad
b(q)-2\log_2(1/q)\longrightarrow+\infty.
\tag{Renew34}
$$

These statements count unbiased random bits. They do not make a claim about
arbitrary biased entropy sources or the precision needed to represent the
deterministic purchase times associated with individual seeds.

## A sharper continuous-randomness expansion

The finite-seed phase curve uses only the leading continuous amplitude.
Independently, the continuous optimum admits a strict second-order
expansion. We retain $T=1/q$, $c=c_2$, $A=B(2)$, and the definitions in
(Renew3).

**Theorem Second1.** As $T\to\infty$,

$$
\boxed{
\Delta(q)
=Ae^{-cT}+
\left(A^2\frac{c}{2c-1}T-A B'(2)\right)e^{-2cT}
+O(e^{-13T/5}).
}
\tag{Second1}
$$

The remainder has a strictly faster exponential decay than the second
term, because $2c\lt 13/5$.

### A uniform pole-free strip

Let $a\in I=[39/20,2]$. The derivative renewal kernel without exponential
tilting is

$$
K_a(t)=a^{-1}\mathbf1_{[0,1]}(t),
\qquad
\widehat K_a(z)=\frac{1-e^{-z}}{az},
$$

where the value at zero is $1/a$. A zero of $1-\widehat K_a(z)$ corresponds
to a nonzero $w=-z$ satisfying

$$
e^w=1+aw,
\qquad\text{equivalently}\qquad
\int_0^1e^{ws}\,ds=a.
\tag{Second2}
$$

The algebraic root $w=0$ is removable and is not a zero of
$1-\widehat K_a$.

**Lemma Second3.** The only zero in (Second2) with
$\operatorname{Re}w\le13/5$ is $w=c_a$.

*Proof.* The triangle inequality in the integral form of (Second2) implies
$\operatorname{Re}w\ge c_a$. Equality forces the phase of $e^{ws}$ to be
constant almost everywhere on an interval, and hence
$\operatorname{Im}w=0$. Suppose that a nonreal zero has
$w=s+iy$ with $c_a\lt s\le13/5$. Conjugation allows us to assume $y>0$.
The two real equations are

$$
e^s\cos y=1+as>0,\qquad e^s\sin y=ay>0.
$$

Consequently $y\in(2\pi j,2\pi j+\pi/2)$ for some integer $j\ge0$.
The case $j=0$ would imply

$$
\frac{\tan y}{y}=\frac1{s+1/a}\lt 1,
$$

contradicting $\tan y>y$ on $(0,\pi/2)$. Here $c_a>1$ on $I$, so
$s+1/a>1$. Thus $j\ge1$. Moreover,

$$
s+\frac1a\le\frac{13}{5}+\frac{20}{39}\lt 2\pi,
$$

and therefore

$$
\tan(y-2\pi j)=\frac{y}{s+1/a}>1.
$$

It follows that $y>9\pi/4$. The imaginary equation then gives

$$
e^s\ge ay>
\frac{39}{20}\frac{9\pi}{4}
=\frac{351\pi}{80}>e^{13/5},
$$

which contradicts $s\le13/5$. The last strict inequality follows, for
example, from $\pi>3.14$ and $e^{13/5}\lt 27/2$. Both are conservative
bounds; the exponential bound follows by a finite positive Taylor sum and
a geometric bound on its remaining tail. $\square$

The root $c_a$ is simple because $e^{c_a}-a=ac_a-a+1>0$. Elementary
exponential bounds also give $1\lt c_a\lt 13/10$ on $I$. In particular,

$$
2c\lt 13/5\lt 3c.
\tag{Second4}
$$

### Uniform inversion and the continuous deficit

Set $h_a=\psi_a'$ with the right derivative at the junction, and extend it
by zero to negative times. The exact renewal equation is

$$
h_a=f_a+K_a*h_a,
$$

where the compact forcing is

$$
f_a(t)=
\left[\frac1{a-1+t}-\frac1a\log\left(1+\frac{t}{a-1}\right)\right]
\mathbf1_{[0,1)}(t).
\tag{Second5}
$$

The function $f_a$ is piecewise continuously differentiable, with uniform
bounds for $a\in I$. Compact-support integration by parts shows that both
$\widehat f_a$ and $\widehat K_a$ are
$O((1+|\operatorname{Im}z|)^{-1})$ in every fixed closed vertical strip,
uniformly in $a$. Subtracting the forcing gives the transform of the
continuous convolution $K_a*h_a$:

$$
G_a(z)=
\frac{\widehat f_a(z)\widehat K_a(z)}{1-\widehat K_a(z)}.
\tag{Second6}
$$

By Lemma Second3, its only pole between a positive vertical line and
$\operatorname{Re}z=-13/5$ is the simple pole at $-c_a$. On the new
vertical line, the denominator has a positive lower bound on each compact
frequency segment, uniformly in $a$: otherwise compactness would produce a
zero on that line. For large frequencies,
$\widehat K_a(z)=O(|\operatorname{Im}z|^{-1})$, so the denominator is
uniformly separated from zero there as well. It follows that

$$
|G_a(-13/5+iy)|\le\frac K{1+y^2}
\tag{Second7}
$$

with one constant $K$ for every $a\in I$.

On a positive vertical line the transform and its inverse are ordinary
absolutely integrable Fourier transforms of an exponentially integrable
continuous convolution. A rectangular contour shift is therefore valid.
The horizontal integrals vanish because (Second6) is
$O(|\operatorname{Im}z|^{-2})$ in the fixed strip away from its single
pole. The residue at $-c_a$ is $c_a C_a$, as follows by integration by
parts in the compact forcing integral. Since $f_a(t)=0$ for $t>1$,
(Second7) gives

$$
h_a(t)=c_a C_a e^{-c_at}+O(e^{-13t/5}),\qquad t>1,
\tag{Second8}
$$

uniformly in $a\in I$. The previously established renewal limit is
$\psi_a(t)\to1/(a-1)$. Integrating (Second8) from $t$ to infinity yields

$$
D_a(t)=\frac1{a-1}-\psi_a(t)
=C_a e^{-c_at}+O(e^{-13t/5}),
\tag{Second9}
$$

again with a constant uniform in $a$. This argument uses a finite strip
and ordinary absolutely integrable inversion. In particular, it does not
infer a spectral gap from a numerical search for characteristic roots.

### Expansion of the moving endpoint parameter

The leading continuous theorem gives $\Delta(q)=O(e^{-cT})$ and
$a(q)\to2$. At the optimal endpoint the exact identity is
$\Delta=(a-1)D_a(T)$. Applying (Second9) therefore gives

$$
\Delta=B(2-\Delta)e^{-c_{2-\Delta}T}
+O(e^{-13T/5}).
\tag{Second10}
$$

Both $B$ and $a\mapsto c_a$ are twice continuously differentiable near
two. Put

$$
c_1=c'_2=\frac{c}{2c-1},\qquad
B_1=B'(2),\qquad x=e^{-cT}.
$$

Since $T\Delta\to0$, Taylor's theorem with uniform remainders gives

$$
\Delta=x\left[A+(Ac_1T-B_1)\Delta
+O((1+T)^2\Delta^2)\right]+O(e^{-13T/5}).
\tag{Second11}
$$

First use $\Delta=O(x)$ in (Second11). Because $13/5>2c$, it follows
that $\Delta=Ax+O(Tx^2)$. Substituting this sharper estimate into the
linear term of (Second11) yields

$$
\Delta=Ax+A(Ac_1T-B_1)x^2
+O(T^2x^3)+O(e^{-13T/5}).
$$

By (Second4), $T^2e^{-3cT}=O(e^{-13T/5})$. This proves Theorem Second1.

The coefficient $B'(2)$ can be evaluated from real integrals alone. Set

$$
d=2c-1,\qquad
J=\int_0^1\frac{e^{cv}-1}{1+v}\,dv,
\qquad U=\frac{e^c}{cd},\qquad c_1=\frac cd.
$$

Then

$$
B'(2)=A\left(1-\frac{2c}{d^2}\right)
+Uc_1\left[e^c-2c(J+\log2)\right].
\tag{Second12}
$$

For completeness, let

$$
U(a)=\frac{(a-1)e^{c_a}}{c_a(ac_a-a+1)},\qquad
J(a)=\int_0^1\frac{e^{c_av}-1}{a-1+v}\,dv,
$$

so that $B(a)=U(a)J(a)$. Logarithmic differentiation and
$c'_2=c/d$ give $U'(2)/U(2)=1-2c/d^2$. To evaluate $J'(2)$,
differentiate under the integral sign and integrate the denominator-squared
term by parts. The identities

$$
\begin{aligned}
\int_0^1\frac{v e^{cv}}{1+v}\,dv
&=2-(J+\log2),\\
\int_0^1\frac{e^{cv}-1}{(1+v)^2}\,dv
&=c(J+\log2)-c
\end{aligned}
$$

then give

$$
J'(2)=c_1\left[e^c-2c(J+\log2)\right].
$$

The product rule proves (Second12). These expressions specify both
second-order coefficients independently of any numerical delay-equation
solver.


# Appendix: Preserved continuous-amplitude baseline

The following baseline text retains its original local section and equation numbers; its references [R1]-[R4] are local to this appendix. The 24 November 2026 mathematics appears in the [public edition](https://github.com/LUOLINGc325/EDGE-Public/blob/aa60da7dfded3eaa33aa152e7c94486b83ef6be9/papers/continuous-high-risk-prefactor/paper.en.md). Reproduction here preserves the full preceding theorem chain; it does not count it as a new result. The earlier verification discussion is historical, not a statement about the current artifact.

## Abstract

We refine the existing delay-equation characterization of optimal continuous-time ski rental under conditional value-at-risk. If the retained tail mass is \(q\), write the optimal competitive ratio as \(2-\Delta(q)\). The characteristic constant \(c>0\), determined by \(e^c=1+2c\), is inherited from earlier work. We evaluate the leading amplitude:
\[
\Delta(q)\sim A e^{-c/q},\qquad
A=\frac{e^c}{c(2c-1)}\int_0^1\frac{e^{cv}-1}{1+v}\,dv
=1.1062346581287343915\ldots.
\]
A positive averaging equation and an explicit contraction between successive unit windows give a parameter-uniform remainder. This uniformity justifies evaluating the asymptotic at the implicitly determined optimal parameter. We also obtain a uniform limit law after logarithmically rescaling the optimal purchase time and an upper-quantile boundary profile. An independent spectral argument yields the stronger explicit relative bound \(20000e^{-1/(2q)}\) for \(q\le1/20\). The source optimization theorem is cited, not reproved. Exact rational certificates cover the constants; numerical delay-equation calculations provide separate illustrative checks.

## 1. Model, source bridge, and contribution

Normalize the purchase price and rental rate to one. For a season of length \(s>0\), a randomized purchase time \(X\in[0,\infty]\) incurs
\[
L_s(X)=s\mathbf1_{\{X>s\}}+(1+X)\mathbf1_{\{X\le s\}},
\qquad \operatorname{OPT}(s)=\min\{s,1\}.
\]
The value \(X=\infty\) means never purchasing and is assigned cost \(s\); the indicator expression is interpreted piecewise at that value.
For a loss \(Y\), use
\[
\operatorname{CVaR}_{1-q}(Y)
=\inf_{z\in\mathbb R}\left(z+q^{-1}\mathbb E[(Y-z)_+]\right),
\qquad 0\lt q\le1.
\]
The adversary fixes \(s\); risk is measured over the algorithm's internal randomness. The optimal value is
\[
a(q)=\inf_X\sup_{s>0}
\frac{\operatorname{CVaR}_{1-q}(L_s(X))}{\min\{s,1\}},
\qquad \Delta(q)=2-a(q).
\tag{1}
\]
This is the continuous model of Christianson, Sun, Low, and Wierman [R1].

We import the following specific bridge from [R1, Theorem 7]. Set \(T=1/q\), and define
\[
\psi_a(t)=\log\!\left(1+\frac{t}{a-1}\right)\quad(0\le t\le1),
\qquad
a\psi_a'(t)=\psi_a(t)-\psi_a(t-1)\quad(t>1).
\tag{2}
\]
Then the optimal value satisfies \(\psi_{a(q)}(T)=1\), and the optimal purchase-time quantile is
\[
\phi_q(u)=\psi_{a(q)}(u/q),\qquad 0\le u\le1.
\tag{3}
\]
Equation (3) is an imported optimality result; the analysis below concerns its long-time asymptotics.

For clarity, (2) defines a unique function on **all** \([0,\infty)\), for each \(a>1\). Once the solution is known on \([0,n]\), its equation on \([n,n+1]\) is a linear ordinary differential equation with known forcing \(-\psi_a(t-1)/a\) and the specified value at \(n\). Successive solution gives a unique continuous, locally absolutely continuous, piecewise continuously differentiable extension. The left and right derivatives at \(1\) need not coincide. All integral identities below respect that junction.

The original work establishes exponential order and gives a comparison strategy with gap \((e^{c/q}-1)^{-1}\) [R1, Theorems 6–8]. The same \(c\) occurs in the prior discrete transition theorem [R2, Section 8]. That theorem, combined with the original discrete–continuous comparison, already implies \(\Delta(q)=\Theta(e^{-c/q})\). Neither the characteristic exponent nor this order estimate is claimed as new. Our contribution is the amplitude, uniform error control, and the resulting distributional information. The advantage of the optimal strategy over the source comparison strategy has asymptotic ratio \(A\); this compares their exponentially small gaps below two, not their entire competitive ratios.

Two related models should be distinguished. Dinitz et al. optimize expected performance under tail-probability constraints [R3]. Angelopoulos, Dürr, and Melidi evaluate risk under a distributional input prediction, with a robustness constraint [R4, Sections 2.2 and 3.2]. Neither inspected formulation is (1). A bounded literature and public-artifact search found no matching prefactor theorem as of the stated date; it does not establish global priority.

## 2. Main theorem

Let \(c>0\) be the unique positive solution of \(e^c=1+2c\), and set
\[
\gamma=\log(8/7),\qquad
A=\frac{e^c}{c(2c-1)}\int_0^1\frac{e^{cv}-1}{1+v}\,dv.
\tag{4}
\]
The integral is positive. Equivalently,
\[
A=\frac{\operatorname{Ei}(2c)-\operatorname{Ei}(c)-e^c\log2}
{c(2c-1)},
\tag{5}
\]
where the difference of exponential integrals is unambiguously
\(\operatorname{Ei}(2c)-\operatorname{Ei}(c)=\int_c^{2c}e^x/x\,dx\).

**Theorem 1 (amplitude and uniform remainder).** As \(q\downarrow0\),
\[
\Delta(q)=Ae^{-c/q}
+O\!\left(q^{-1}e^{-2c/q}+e^{-(c+\gamma)/q}\right).
\tag{6}
\]
In particular, the relative error is \(O(e^{-\gamma/q})\). More explicitly, for every \(0\lt q\le1/10\),
\[
\left|\Delta(q)-Ae^{-c/q}\right|
\le\frac{e^2}{3}\left(1600+\frac{256}{q}\right)e^{-2c/q}
+\frac{64e}{7}e^{-(c+\gamma)/q}.
\tag{7}
\]
The constants are conservative. Appendix A independently proves, for \(0\lt q\le1/20\),
\[
\left|\frac{\Delta(q)}{Ae^{-c/q}}-1\right|
\le20000e^{-1/(2q)}.
\tag{8}
\]

The leading coefficient is determined by the initial logarithmic segment in (2), not merely by the characteristic root. A fixed-parameter decay estimate alone would also be insufficient: the parameter in (2) varies with \(T\). The next three sections supply that uniform control directly.

The two error terms in (6) have different sources. The averaging dynamics relax to a constant after exponential tilting; this produces the term involving \(\gamma\). Changing the parameter from \(a(q)\) to two changes both the amplitude and the decay exponent. The latter change is multiplied by the observation time \(T\), which produces \(T e^{-2cT}\). Keeping these errors separate exposes the point at which uniformity is required. The proof establishes a preliminary bound on \(\Delta\), improves it at the correct exponential scale, and only then freezes the parameter. No numerical estimate of a characteristic root's separation is needed in the main argument.

## 3. A positive averaging equation

Differentiate \(a\psi_a(t)-\int_{t-1}^t\psi_a(s)\,ds\) for \(t>1\). Equation (2) makes the derivative zero, while
\[
\int_0^1\log\!\left(1+\frac{s}{a-1}\right)ds
=a\log\!\left(\frac a{a-1}\right)-1.
\]
Continuity across the junctions therefore gives the exact invariant
\[
a\psi_a(t)-\int_{t-1}^t\psi_a(s)\,ds=1\qquad(t\ge1).
\tag{9}
\]
Define the deficit without presupposing a limit:
\[
D_a(t)=\frac1{a-1}-\psi_a(t).
\]
The invariant becomes
\[
D_a(t)=\frac1a\int_0^1D_a(t-s)\,ds\qquad(t\ge1).
\tag{10}
\]

Let \(c_a>0\) solve \(e^{c_a}=1+ac_a\). Uniqueness follows because
\((e^z-1)/z=\int_0^1e^{zs}ds\) is strictly increasing from one to infinity for \(z>0\). Set
\[
H_a(t)=e^{c_at}D_a(t),\qquad
k_a(s)=a^{-1}e^{c_as}\mathbf1_{[0,1]}(s).
\]
The kernel integrates to one, so
\[
H_a(t)=\int_0^1 k_a(s)H_a(t-s)\,ds\qquad(t\ge1).
\tag{11}
\]
Throughout Sections 3–6, parameters range over \(I=[3/2,2]\). Elementary exponential bounds give
\[
\frac12\lt c_{3/2}\le c_a\le c\lt \frac32,
\qquad e^{c_a}\lt 4,\qquad k_a(s)\ge\frac12.
\tag{12}
\]
For example, \(e^{1/2}\lt 7/4\) and \(e^{3/2}>4\) bracket the required positive roots, and monotonicity of \((e^z-1)/z\) orders them. The identity \(e^{c_a}=1+ac_a\) then supplies the upper bound four. All these inequalities hold on the fixed parameter interval; they are not asymptotic assertions about a parameter already assumed close to two.
On the initial interval, \(D_a\) decreases in both \(a\) and \(t\). Since
\(D_2(1)=1-\log2>1/4\) and \(D_a(t)\le2\), we obtain
\[
\frac14\lt H_a(t)\lt 8\qquad(0\le t\le1).
\tag{13}
\]
The following elementary lemma propagates these bounds and quantifies convergence.

**Lemma 2 (one-window contraction).** Suppose \(k\) is bounded, supported on \([0,1]\), integrates to one, and satisfies \(k\ge1/2\) there. If continuous \(H\) satisfies (11), define
\(m_n=\min_{[n,n+1]}H\) and \(M_n=\max_{[n,n+1]}H\). Then
\[
m_{n+1}\ge m_n,\qquad M_{n+1}\le M_n,\qquad
M_{n+1}-m_{n+1}\le\frac78(M_n-m_n).
\tag{14}
\]

*Proof.* Transfer initial data \(h(v)=H(v)\), \(0\le v\le1\), to the next window. Writing \(t=1+x\) gives a Volterra equation
\[
H(1+x)=g(x)+\int_0^x k(s)H(1+x-s)\,ds,
\qquad
g(x)=\int_x^1k(1+x-v)h(v)\,dv.
\]
Its resolvent is \(r=\sum_{j\ge1}k^{*j}\). If \(k\le K\), then
\(k^{*j}(s)\le K^js^{j-1}/(j-1)!\) on \([0,1]\), so the series converges locally uniformly. Iteration gives
\[
H(1+x)=\int_0^1 W_x(v)h(v)\,dv,
\]
\[
W_x(v)=\mathbf1_{\{v\ge x\}}k(1+x-v)
+\int_{\max(0,x-v)}^x r(s)k(1+x-v-s)\,ds.
\tag{15}
\]
These densities are nonnegative. Applying the unique Volterra solution to \(h\equiv1\) proves \(\int W_x=1\).

For \(v\ge x\), the direct term is at least \(1/2\). For \(v\lt x\), retain \(r(s)\ge k(s)\ge1/2\) over \([x-v,x]\); the second kernel is also at least \(1/2\). Thus \(W_x(v)\ge v/4\) almost everywhere. This common density has mass \(1/8\). Its contribution is independent of \(x\); the remaining positive measure has mass \(7/8\). The image range consequently has width at most \(7/8\) of the input range, and lies inside that range. Translation proves (14). \(\square\)

Nested ranges and (13)–(14) yield \(C_a\in(1/4,8)\) such that, simultaneously for every \(a\in I\) and \(t\ge0\),
\[
|H_a(t)-C_a|\le8(7/8)^{\lfloor t\rfloor}
\le\frac{64}{7}e^{-\gamma t}.
\tag{16}
\]
In particular, \(D_a(t)\to0\), so the previously unassumed limit is
\(\psi_a(t)\to1/(a-1)\). The contraction factor is shared by the entire parameter interval.

To spell out the convergence step, the closed intervals \([m_n,M_n]\) are nested and their lengths tend to zero. Their intersection is one point, denoted \(C_a\). Every value on the \(n\)-th time window lies in that interval, so its distance from \(C_a\) is at most the interval length. The factor \(64/7\) in (16) only compensates for replacing \(\lfloor t\rfloor\) by \(t\). Thus neither compactness in the parameter nor an unstated uniform version of a renewal theorem is being used to obtain the rate.

## 4. Evaluating the amplitude

Write
\[
\overline K_a(s)=\int_s^1 k_a(r)\,dr,
\qquad \mu_a=\int_0^1s k_a(s)\,ds
=1-\frac{a-1}{ac_a}.
\]
For \(t\ge1\), consider
\(J_a(t)=\int_0^1\overline K_a(s)H_a(t-s)\,ds\).
Integration by parts, using local absolute continuity, gives
\[
J_a'(t)=H_a(t)-\int_0^1k_a(s)H_a(t-s)\,ds=0.
\]
The invariant is continuous across step endpoints. Taking its limit with (16) and evaluating it at one gives
\[
\mu_a C_a=J_a(1)
=\frac{e^{c_a}}{ac_a}
\int_0^1(e^{c_av}-1)D_a(v)\,dv.
\tag{17}
\]
On the initial interval \(D_a'(v)=-1/(a-1+v)\). Compatibility at one in (10) says \(\int_0^1D_a(v)dv=aD_a(1)\). Integrating by parts in (17), and using \(e^{c_a}-ac_a=1\), therefore yields
\[
\int_0^1(e^{c_av}-1)D_a(v)\,dv
=\frac1{c_a}\int_0^1\frac{e^{c_av}-1}{a-1+v}\,dv.
\]
Explicitly, the boundary terms from integrating \(e^{c_av}D_a(v)\) leave
\((D_a(1)-D_a(0))/c_a\) after subtracting \(\int D_a=aD_a(1)\). Their difference is
\(-\log(a/(a-1))/c_a\), which subtracts exactly the integral of \(1/[c_a(a-1+v)]\). This explains the numerator \(e^{c_av}-1\) in the final amplitude and checks the endpoint contribution.
Consequently,
\[
C_a=\frac{e^{c_a}}{c_a(ac_a-a+1)}
\int_0^1\frac{e^{c_av}-1}{a-1+v}\,dv,
\qquad C_2=A.
\tag{18}
\]
This evaluates the limiting average from the initial data. It is independent of any numerical solution of the delay equation.

## 5. The implicit optimal parameter

For completeness, the endpoint equation has a unique solution in \((3/2,2)\) for every \(T\ge1\). To see this, let \(h_a=\psi_a'\). Away from the initial derivative junction,
\[
h_a(t)=\frac1a\int_{t-1}^t h_a(s)\,ds\quad(t\ge1),
\qquad h_a(t)=\frac1{a-1+t}\quad(0\le t\lt 1).
\]
Positive Volterra iteration propagates strict positivity. It also propagates strict decrease with \(a\): for \(a\lt b\), the difference satisfies
\[
h_a(t)-h_b(t)=\frac1a\int_{t-1}^t(h_a(s)-h_b(s))\,ds
+\left(\frac1a-\frac1b\right)\int_{t-1}^t h_b(s)\,ds,
\]
with positive initial difference. Thus \(\psi_a(T)\) strictly decreases with \(a\), and depends continuously on it by the method of steps. Finally,
\(\psi_{3/2}(T)\ge\log3>1\), whereas the positive deficit gives \(\psi_2(T)\lt 1\). This proves the assertion and agrees with the imported optimum.

At the root, the endpoint identity is exactly
\[
\Delta=(a-1)D_a(T)=(a-1)e^{-c_aT}H_a(T).
\tag{19}
\]
Hence
\[
0\lt \Delta\le8e^{-c_{3/2}T}\le8e^{-T/2}.
\tag{20}
\]
This first bound proves \(a(q)\to2\) before any moving-parameter asymptotic is invoked.

Differentiation of the root equation gives
\[
c_a'=\frac{c_a}{e^{c_a}-a}=\frac1{a\mu_a}.
\tag{21}
\]
The increasing density \(k_a\) has mean \(\mu_a\ge1/2\), as follows by pairing \(s\) with \(1-s\). Therefore \(c_a'\le4/3\), and
\(0\le c-c_a\le(4/3)\Delta\). For \(T\ge10\), (20) implies \((c-c_a)T\lt 1\). With \(R=e^{(c-c_a)T}\),
\[
1\le R\le e,\qquad
R-1\le\frac{4e}{3}T\Delta,\qquad
\Delta\le8e\,e^{-cT}.
\tag{22}
\]
For the numerical threshold in this elementary estimate, \((32/3)Te^{-T/2}\lt 1\) at \(T=10\) and decreases thereafter. The inequality \(e^x-1\le ex\) for \(0\le x\le1\) proves the middle bound in (22). Substituting the bound \(R\le e\) back into (19), rather than continuing with the weaker rate in (20), proves its final bound. This is the only preliminary improvement of the exponent needed by the main proof.

## 6. Quantitative freezing of the parameter

Here are explicit derivative bounds to keep every constant uniform. On the initial interval,
\[
|\partial_a k_a(v)|\le2k_a(v),\qquad
|\partial_aD_a(v)|\le4,\qquad
|\partial_aH_a(v)|\le80/3.
\tag{23}
\]
The first follows from \(\partial_a k_a=k_a(c_a'v-1/a)\). For the second,
\[
\partial_aD_a(v)=-\frac1{(a-1)^2}
+\frac{v}{(a-1)(a-1+v)}
\]
is nonpositive with magnitude at most four. The third follows from (12), (21), and \(D_a\le2\).

Consequently, \(|\partial_a\overline K_a|\le2\overline K_a\) and \(|\mu_a'|\le2\mu_a\). Differentiate the initial-data expression \(\mu_a C_a=J_a(1)\), obtaining
\[
|C_a'|\le176/3,
\qquad |B'(a)|\le200/3,
\qquad B(a)=(a-1)C_a.
\tag{24}
\]
Indeed, the derivative of \(J_a(1)\) is bounded by
\((16+80/3)\mu_a\); differentiating its denominator adds at most \(2C_a\le16\).

Write \(r_a(T)=H_a(T)-C_a\). Combining (16), (19), and (22) gives
\[
\Delta=e^{-cT}R\,[B(a)+(a-1)r_a(T)].
\]
Since \(B(2)=A\le8\), the triangle inequality yields
\[
\begin{aligned}
|\Delta-Ae^{-cT}|
&\le e^{-cT}\left[
\frac{200e}{3}\Delta+\frac{32e}{3}T\Delta
+\frac{64e}{7}e^{-\gamma T}\right]\\
&\le\frac{e^2}{3}(1600+256T)e^{-2cT}
+\frac{64e}{7}e^{-(c+\gamma)T}.
\end{aligned}
\]
This is (7). Since \(c>\gamma\), the first error term is absorbed by the second asymptotically. Theorem 1 follows without an interchange of a fixed-parameter limit and an implicit optimization. \(\square\)

## 7. Shape of the optimal buying-time distribution

The same estimate explains how a randomized strategy concentrates near purchase time one while retaining a nontrivial range of exponential scales.

**Corollary 3 (logarithmic quantile spread).** For \(u\) in any compact subinterval of \((0,1)\),
\[
1-\phi_q(u)=Ae^{-cu/q}(1+o(1))
\tag{25}
\]
uniformly. If \(X_q\) has the optimal purchase-time distribution, then
\[
q\log\frac1{1-X_q}\ \Rightarrow\ \operatorname{Uniform}[0,c].
\tag{26}
\]

*Proof.* The endpoint condition gives
\[
1-\phi_q(u)=D_{a(q)}(uT)-D_{a(q)}(T).
\]
Apply (16) and (18) to the two deficits. The relative renewal error is \(O(e^{-\gamma uT})\); the terminal deficit contributes \(O(e^{-c_a(1-u)T})\); changing \(c_a\) to \(c\) contributes \(O(T\Delta)\). All vanish uniformly on such compact subintervals. The prefactor tends to \(C_2=A\). Under the quantile coupling \(X_q=\phi_q(U)\), with one uniform \(U\in(0,1)\), equation (25) implies almost surely
\(q\log(1/(1-X_q))\to cU\), proving (26). The endpoint \(u=1\), where the logarithm is infinite, has probability zero. \(\square\)

In particular, each fixed interior quantile tends to one, but different quantiles do so at different exponential rates. Ordinary weak convergence of \(X_q\) to the point mass at one suppresses this information. Formula (26) retains it through a deterministic logarithmic rescaling. The assertion concerns the distribution of the algorithm's purchase time; it does not place a probability law on the adversary's season length.

**Corollary 4 (upper-quantile profile).** For each fixed finite \(V\), uniformly over \(0\le v\le V\),
\[
\frac{1-\phi_q(1-qv)}{\Delta(q)}\longrightarrow e^{cv}-1.
\tag{27}
\]
For sufficiently small \(q\), the uniform error is bounded by
\(K_V[\Delta(q)+e^{-\gamma/q}]\), for a finite constant depending only on \(V\).

*Proof.* Once \(T\ge V+1\), the exact ratio is
\[
\frac1{a-1}
\left[e^{c_av}\frac{H_a(T-v)}{H_a(T)}-1\right].
\]
The denominator is at least \(1/4\). Equation (16) controls the ratio of the two \(H_a\) values uniformly in \(v\); (21) controls the exponent, and \(a-1=1-\Delta\). This gives the claimed bound and limit, including \(v=0\), where both profiles vanish. \(\square\)

## 8. Reproducible arithmetic and numerical checks

The integral in (4) defines \(A\). The accompanying `certify_constants.py` uses exact rational arithmetic, positive exponential-series tails, and
\(\log2=2\sum_{j\ge0}3^{-(2j+1)}/(2j+1)\). To bound the integral it uses moments
\(J_n=\int_0^1t^n/(1+t)dt\), with \(J_0=\log2\) and \(J_n=1/n-J_{n-1}\). Positive coefficients permit termwise integration and geometric tail bounds. Independent numerator and denominator bounds avoid assuming monotonicity of the prefactor.

The resulting outward decimal enclosures, whose endpoints are exact decimal rationals, are
\[
1.256431208626169676982737616609\lt c
\lt 1.256431208626169676982737616610,
\]
\[
1.1062346581287343915159084319\lt A
\lt 1.1062346581287343915159084320.
\tag{28}
\]
This is a certificate for constants, not a formal proof of the delay dynamics or the optimization bridge.

The root certificate uses two rational trial points and bounds \(e^x-1-2x\) by signs on their respective sides. This function is strictly increasing in the certified interval above one. The amplitude certificate then bounds the increasing integral at those endpoints while enclosing the remaining positive factors separately. The checked inequalities also certify \(A>1\). Consequently the source comparison strategy has a strictly smaller leading high-risk advantage, with difference \((A-1)e^{-c/q}(1+o(1))\); the absolute difference still tends to zero exponentially.

Separately, `verify_asymptotics.py` solves the endpoint equation at seven recorded values with \(q\lt 1\), using the same method-of-steps Taylor implementation at 110 working decimal digits with two discretizations: eight substeps with order 100 and sixteen substeps with order 80. These are two configurations of one solver, not independent implementations. The following rounded values are illustrative floating-point results.

| Tail mass \(q\) | Computed \(\Delta(q)\) | Computed \(e^{c/q}\Delta(q)\) | Relative deviation from \(Ae^{-c/q}\) |
|---|---:|---:|---:|
| \(1/4\) | \(7.43255800980\times10^{-3}\) | 1.131834351263 | \(2.31413\times10^{-2}\) |
| \(1/8\) | \(4.77188663732\times10^{-5}\) | 1.106570897589 | \(3.03949\times10^{-4}\) |
| \(1/16\) | \(2.05716449236\times10^{-9}\) | 1.106234687749 | \(2.67761\times10^{-8}\) |
| \(1/32\) | \(3.82552245212\times10^{-18}\) | 1.106234658129 | \(1.00625\times10^{-16}\) |

Among those seven DDE cases, from \(q=1/2\) through \(q=1/64\), the largest relative difference between the two discretizations was approximately \(4.1\times10^{-61}\). The additional \(q=1\) row is evaluated separately by its closed form; its zero configuration difference is not evidence of DDE mesh accuracy. Agreement is a numerical consistency check, not a certified error estimate. Neither these calculations nor the constant certificate replaces the analytical proof or the full formal gate.

## Appendix A. Independent spectral bound

This appendix proves (8) by a second route. Restrict \(a\) to \([7/4,2]\), and put \(b=a-1\), \(d_a=e^{c_a}-a=1-a+ac_a\). Then
\[
1\lt c_a\lt 3/2,\quad d_a\ge1,\quad c_a'\le3/2,\quad e^{c_a}\le4.
\tag{A1}
\]
The original lower bound on the optimal ratio gives
\(0\lt \Delta\le2^{1-\lfloor T\rfloor}\le4\,2^{-T}\) [R1, Theorem 8], so the relevant parameter belongs to this interval for \(T\ge3\).

Set \(Z_a(t)=e^{c_at}\psi_a'(t)\), taking the right derivative at one, and extend it by zero to negative arguments. With the same probability kernel as above,
\[
Z_a=r_a+k_a*Z_a,
\qquad
r_a(t)=e^{c_at}\left[\frac1{b+t}-\frac1a\log(1+t/b)\right]
\mathbf1_{[0,1)}(t).
\tag{A2}
\]
For \(t\ge1\), this is positive averaging. The initial bounds \(1/2\le Z_a\le20/3\) propagate: the positive part of a bound violation is at most \(\|k_a\|_\infty\) times its preceding integral, and integral Gronwall makes it zero. This also accommodates the derivative jump. In particular the transforms exist on every positive vertical line.

The kernel transform is the entire function
\[
K_a(z)=\frac{e^{c_a-z}-1}{a(c_a-z)},\qquad
K_a(0)=1,\qquad -K_a'(0)=\mu_a=\frac{d_a}{ac_a}.
\]
The apparent singularity at \(z=c_a\) is removable. The only zero of \(1-K_a\) in \(\Re z\ge-1/2\) is its simple zero at zero. Indeed \(\Re z>0\) implies \(|K_a(z)|\lt 1\); on the imaginary axis equality can hold only at zero because the kernel is positive on an interval. For a remaining zero write \(z-c_a=-s+iy\), with \(c_a\lt s\le c_a+1/2\le2\). It would satisfy
\[
e^s\cos y=1+as>0,\qquad e^s\sin y=ay.
\tag{A3}
\]
For \(y>0\), either \(0\lt y\lt \pi/2\) or \(y>2\pi\). The first contradicts \(\tan y/y=a/(1+as)\lt 1\); the second contradicts
\(a|-s+iy|>10.5>1+e^2\). Conjugation handles negative \(y\); a real zero would require \(s=c_a\). Multiplication by the removable denominator introduces a spurious root at \(z=c_a\), where actually \(K_a(c_a)=1/a\).

Let \(R_a\) transform \(r_a\), and subtract the compact forcing:
\[
F_a(z)=\frac{R_a(z)K_a(z)}{1-K_a(z)}.
\tag{A4}
\]
Compact-support integration by parts makes both numerator factors \(O(|\Im z|^{-1})\) in fixed vertical strips. Thus \(F_a=O(|\Im z|^{-2})\) away from the pole. Its inverse is the continuous function \(k_a*Z_a\). Fourier inversion and a rectangular contour shift to \(\Re z=-1/2\), whose horizontal contributions vanish, give for \(t>1\)
\[
Z_a(t)=M_a+\frac1{2\pi i}\int_{-1/2-i\infty}^{-1/2+i\infty}
e^{zt}F_a(z)dz,
\qquad M_a=\frac{R_a(0)}{\mu_a}.
\tag{A5}
\]
Subtracting the forcing is necessary for this ordinary absolutely integrable inversion: \(Z_a\) itself can jump at one, so its transform need not decay quadratically. The convolution is continuous because the kernel is integrable and the tilted derivative is locally bounded. On a positive vertical line it is also exponentially integrable. In the closed strip, the compact-support transforms have uniform large-frequency bounds; after excluding the single pole, the contour deformation therefore has no additional residues or unresolved horizontal tails.

Here are quantitative bounds for that integral. Put \(r=c_a+1/2\in[3/2,2]\) and
\(N_a(y)=1+a(r-iy)-e^{r-iy}\). Then
\[
|N_a(y)|\ge1/10\quad(y\in\mathbb R),\qquad
|N_a(y)|\ge|y|\quad(|y|\ge12).
\tag{A6}
\]
For \(0\le y\le1/4\), \(e^r-1-ar\ge1/2\) and
\(e^r(1-\cos y)\le4y^2\le1/4\), so \(\Re N_a\le-1/4\).
For \(1/4\le y\le\pi/2\), use \(\sin y\ge3y/5\) and \(e^r>4\) to get \(\Im N_a\ge2y/5\ge1/10\).
For \(\pi/2\le y\le3\pi/2\), the real part exceeds one. For \(3\pi/2\le y\le2\pi\), the imaginary part has magnitude at least \(ay\). Beyond \(2\pi\), use \(|N_a|\ge ay-(1+e^r)>1\); for \(y\ge12\), \((7/4)y-9\ge y\). Conjugation proves the other half-line.

The bracket in (A2) is nonnegative, decreasing, at most \(4/3\), and has derivative magnitude below three. Applying integration by parts to its product with \(e^{rt}\) therefore gives
\[
|R_a(-1/2+iy)|\le11,\qquad
|R_a(-1/2+iy)|\le64/|y|\quad(y\ne0).
\]
Equations (A4)–(A6) yield \(|F_a|\le990\) for \(|y|\le12\) and \(|F_a|\le576/y^2\) otherwise. Hence
\[
|Z_a(t)-M_a|
\le\frac{24\cdot990+96}{2\pi}e^{-t/2}
\lt 4000e^{-t/2}.
\tag{A7}
\]
Evaluation of the residue by integration by parts gives
\[
M_a=\frac{e^{c_a}}{d_a}
\int_0^1\frac{e^{c_av}-1}{b+v}\,dv=c_aC_a,
\]
agreeing with (18). Since \(M_a\ge1/2\), integrating (A7) to infinity proves
\[
D_a(t)=C_ae^{-c_at}(1+\varepsilon_a(t)),
\qquad |\varepsilon_a(t)|\le8000e^{-t/2},
\qquad C_a\ge1/3.
\tag{A8}
\]
The limit used in this integration follows either from (9) and integrability of \(\psi_a'\), or from Section 3.

It remains to freeze the parameter with explicit constants. Write
\[
P(a)=(a-1)C_a=U(a)J(a),\quad
U(a)=\frac{(a-1)e^{c_a}}{c_ad_a},\quad
J(a)=\int_0^1\frac{e^{c_av}-1}{a-1+v}\,dv.
\]
On the current interval, \(J\le4\), \(U\le4\), and
\[
|J'|\le\frac{24}{7}+\frac{16}{3}=\frac{184}{21}\lt 10.
\]
For the first term use \(v/(a-1+v)\le1/a\), \(c_a'\le3/2\), and \(e^{c_av}\le4\); the second uses \(e^{c_av}-1\le3\) and \((a-1)^{-2}\le16/9\). Also
\[
|U'/U|\le4/3+3/2+3/2+7/2\lt 8,
\]
since \(0\lt d_a'=c_a-1+ac_a'\le7/2\). Thus \(|P'|\le168\), and, as \(P(2)=A\ge1/3\),
\[
|P(a)/A-1|\le2016\,2^{-T},\qquad
0\le(c-c_a)T\le6T2^{-T}.
\]
For \(T\ge20\), divide (19) with (A8) by \(Ae^{-cT}\), expand its three factors, and obtain
\[
\left|\frac{\Delta}{Ae^{-cT}}-1\right|
\le8064\,2^{-T}+24T2^{-T}+8000e^{-T/2}.
\]
Finally \(2^{-T}\le e^{-T/2}\) and \(T2^{-T}\le2e^{-T/2}\), proving (8). This estimate emphasizes an explicit uniform rate; its numerical coefficient is not optimized.

## 9. Historical verification and scope of the baseline

The mathematical proof is self-contained after the cited source bridge. The two convergence arguments agree on the exact amplitude, and the rational certificate and numerical calculations have distinct, stated scopes. A complete Lean formalization of the source-model bridge, averaging equation, asymptotic estimate, and distributional corollaries has not been completed. The written results and computational checks therefore do not establish full formal verification.

We do not claim a full elementary formula for the optimal ratio at arbitrary \(q\), a new solution of the original optimization problem, a new exponent, or a theorem for other risk criteria. The estimates quantify one high-risk regime and provide explicit information about its optimal distribution. The bounded novelty search is documented separately; no worldwide priority or external acceptance is asserted.

## References

**[R1]** Nicolas Christianson, Bo Sun, Steven Low, and Adam Wierman. *Risk-Sensitive Online Algorithms*. arXiv:2405.09859v2, 2024. [Full version](https://arxiv.org/html/2405.09859v2). Extended abstract in *Proceedings of the Thirty-Seventh Conference on Learning Theory*, PMLR 247:1140–1141. [Conference record](https://proceedings.mlr.press/v247/christianson24a.html).

**[R2]** *Exact risk phases in discrete ski rental*. Research manuscript, 2026, Section 8, Theorem 7. [Public manuscript](https://github.com/LUOLINGc325/EDGE-Public/blob/aa60da7dfded3eaa33aa152e7c94486b83ef6be9/papers/risk-sensitive-ski-rental/paper.en.md). This is an earlier research manuscript.

**[R3]** Michael Dinitz, Sungjin Im, Thomas Lavastida, Benjamin Moseley, and Sergei Vassilvitskii. *Controlling Tail Risk in Online Ski-Rental*. arXiv:2308.05067v1, 2023. [Full text](https://arxiv.org/html/2308.05067v1).

**[R4]** Spyros Angelopoulos, Christoph Dürr, and Georgii Melidi. *Decision-Theoretic Approaches for Improved Learning-Augmented Algorithms*. arXiv:2501.17701v2, 2025; conference version listed at ICLR 2026. [Inspected full text](https://arxiv.org/html/2501.17701v2); [official conference PDF](https://openreview.net/pdf?id=XGEZ9q02Ys).
