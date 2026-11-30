# Exact comparison domains for LRU caching and successive sampling at every finite capacity

A complete finite-population classification and uniform capacity asymptotics

## Abstract

For the exact stationary hit probability of an LRU cache under independent requests, we determine the largest maximum-to-minimum probability-ratio domain on which every majorization comparison is valid, for every finite population and cache capacity. For every $3\le m\lt N$, put $q=m-1$ and $\ell=N-m-1$. The true all-vector comparison radius is the unique positive root of a scalar rational curvature function for two equal heavy rates and a unit background; its integer numerator has degree $3q$. Every comparison within the boundary domain is strict unless the two vectors are permutations, and every larger domain contains a rational strict counterexample. The proof combines a conditional pair identity with two coordinatewise tilted-moment comparisons, residual-rate monotonicity, and a uniform separation of the curvature root from the end of the concavity interval. It removes all previously sufficient finite-size restrictions, including the almost-full-cache regime. We retain explicit harmonic-window bounds, the fixed-capacity limit, and an asymptotic formula uniform over all nontrivial capacities. Exact rational computations verify the original sequential-sampling model and symbolic endpoint identities. The exceptional capacities $m=1,2,N$ have infinite radius. The claims concern the independent-reference model with equal item sizes; literature access and verification limits are stated explicitly.

## 1. Model, question, and prior work

Let $p=(p_1,\ldots,p_N)$ have positive coordinates summing to one. In successive
sampling, the next previously unselected item is chosen with probability
proportional to its remaining weight. Write $S_m(p)$ for the first $m$ distinct
items and set


$$
H_m(p)=\mathbb E\sum_{i\in S_m(p)}p_i.
$$


Equivalently, take independent exponential clocks with rates $p_i$ and retain
the $m$ smallest. This classical representation follows from the minimum-clock
law and exponential memorylessness. It is also the stationary exponential-age
representation of LRU under the independent reference model: the next request
hits with probability $H_m(p)$.

For positive, unnormalized rates $w$, define
$F_m(w)=\mathbb E\sum_{i\in S_m(w)}w_i$. Multiplying all rates by a common
constant does not change their order, so $F_m(tw)=tF_m(w)$. If
$W=\sum_iw_i$, then $H_m(w/W)=F_m(w)/W$.

A vector $p$ majorizes $q$, written $p\succeq q$, when the sums of their $k$
largest coordinates satisfy the corresponding inequality for every $k\lt N$,
with equal total sums. For $R\ge1$ let


$$
\mathcal D_R=\{p_i\gt 0:\ \sum_i p_i=1,\ p_i\le Rp_j\text{ for all }i,j\},
$$


and define the radius in the extended ordered interval $[1,+\infty]$ by


$$
R_{N,m}=\sup\{R\ge1:\ p,q\in\mathcal D_R,
\ p\succeq q\Longrightarrow H_m(p)\ge H_m(q)\}.
\tag{1}
$$


The set of admissible $R$ contains $1$ and is downward closed. Its supremum is
$+\infty$ when that set is unbounded; we do not assume a finite supremum is
attained. Each $\mathcal D_R$ is a symmetric convex set, since its defining
ratio constraints are linear inequalities. Pair averaging stays in this set.

Kochar and Korwar [1] define this same coverage functional and prove its
Schur-convexity for sample size two. Their broader conjecture must not be
treated as an unresolved new problem: the equivalent move-to-front tail
conjecture was disproved by Hildebrand [2], and the report of Makowski and
Vanichpun [3] explicitly exhibits a four-item two-level counterexample family.
Yu [4] compares inclusion vectors for a fixed drawing vector as the sample size
or design changes; that is a different comparison. Long [5] proves strict
radial improvement away from the uniform vector and provides occupancy
sensitivity identities. Radial monotonicity does not imply all-direction
Schur-convexity on $\mathcal D_R$.

Our subject is the quantitative radius (1), rather than a new disproof of global
Schur-convexity or a new radial theorem. We have compared the exact statements
with the full texts of [1], [3]--[5] and the institutional dissertation [6]. For
Hildebrand [2], the published abstract and the cached full text of the
author's preprint dated 2 November 1998 [11] were inspected, especially its
statements and Section 5. The preprint proposes quantitative study of the
failure of Schur comparisons, using a different output-probability ratio.
Its identity with the 1999 published version has not been established.
We use it as historical motivation, not as a source for the precise
input-ratio radius or for unverified positive theorems. Novelty is restricted
to the documented search, without a worldwide priority or external
peer-review claim. The radius question is an explicitly formulated extension
of prior results, not a verbatim open problem attributed to those authors.

## 2. Main theorem

For $2\le m\lt N$, use the following notation throughout:


$$
s=N-m\ge1,\qquad q=m-1\ge1,
$$



$$
A=\sum_{j=s}^{N-2}\frac1{j+1}=H_{N-1}-H_s,
\quad B=\sum_{j=s}^{N-2}\frac1{(j+1)^2},
\quad \beta=\frac B{A^2},\quad \sigma=\beta+\frac1{NA}.
\tag{2}
$$


Here $H_k=\sum_{j=1}^k1/j$ and
$H_k^{(2)}=\sum_{j=1}^k1/j^2$. In particular $A,B,\sigma$ are positive rational
numbers determined by $N,m$.

**Theorem 1 (finite-population comparison bounds).** For every $2\le m\lt N$,


$$
R_{N,m}\ge 1+\frac{2}{A(1+\beta)}.
\tag{3}
$$


For every $1\le R\le1+2/[A(1+\beta)]$, the function is strictly
Schur-convex on $\mathcal D_R$: comparison is strict unless the vectors differ
only by permutation. If $\sigma\le1/16$, then


$$
R_{N,m}\le 1+\frac{2}{A}(1+8\sigma).
\tag{4}
$$


There are positive probability vectors strictly inside the ratio domain in
(4) for which the more unequal vector has strictly smaller hit probability.
They can be constructed by exact rational arithmetic.

**Theorem 2 (uniform capacity law).** For every sequence with
$m\to\infty$ and $m\lt N$,


$$
(R_{N,m}-1)(H_{N-1}-H_{N-m})\longrightarrow2.
\tag{5}
$$


The convergence is uniform over the population sizes allowed by $m\lt N$.
More precisely, when $\sigma\le1/16$,


$$
\left|(R_{N,m}-1)A-2\right|\le16\sigma,
\qquad
\sigma\le\frac1{2\log(1+(m-1)/2)}+\frac1{m-1}.
\tag{6}
$$


These are bounds on the actual all-population radius, not on a restricted
two-level-family radius.

The endpoints are separate. For $m=1$, $H_1(p)=\sum_i p_i^2$ and
$R_{N,1}=\infty$. For $m=2$ the known theorem of [1] gives
$R_{N,2}=\infty$. For $m=N$, $H_N\equiv1$, so $R_{N,N}=\infty$.
The upper-bound condition in Theorem 1 is not satisfied for $m=2$.
For every $3\le m\lt N$, the radius is finite; Section 5 gives a direct argument.

## 3. Conditional pair identity

Fix all rates except two, denoted $a=h+\delta$, $b=h-\delta$, where
$0\le\delta\lt h$. Order the other $n=N-2$ clocks. Let $U$ be the
$(m-1)$st arrival, and let $V$ be the $m$th. If $m=N-1$, set $V=\infty$.
Let $c$ be the rate of the item arriving at $U$, $d$ the rate at $V$, and
$K$ the sum of the rates of the first $m-2$ other items. For $V=\infty$ use
$d=0$ and $e^{-zV}=0$ for $z\gt 0$. Ties have probability zero.

**Lemma 3 (pair-conditioned selected mass).** Conditional on these other
clocks, the expected selected mass is


$$
\begin{aligned}
G(a,b)={}&K+a+b+(c-a)e^{-aU}+(c-b)e^{-bU}\\
&+\left(\frac{a^2+b^2}{a+b}-c\right)e^{-(a+b)U}
+\left(d-\frac{a^2+b^2}{a+b}\right)e^{-(a+b)V}.
\end{aligned}
\tag{7}
$$


*Proof.* The item of rate $a$ is selected if its clock is earlier than $U$,
or if it lies between $U$ and $V$ and precedes the other focal clock. Its
conditional inclusion probability is therefore


$$
1-e^{-aU}+\int_U^V ae^{-(a+b)t}\,dt
=1-e^{-aU}+\frac a{a+b}(e^{-(a+b)U}-e^{-(a+b)V}).
$$


Use the analogous expression for $b$. The $m-2$ earliest other items are always
selected. The item at $U$ is excluded precisely when both focal clocks precede
$U$, so its inclusion probability is
$e^{-aU}+e^{-bU}-e^{-(a+b)U}$. The item at $V$ is included precisely when both
focal clocks are later than $V$, with probability $e^{-(a+b)V}$. Multiplying by
the respective rates and adding proves (7). $\square$

Let $M_j(k)=\mathbb E[U^j e^{-kU}]$. Differentiating (7) at fixed $h$ gives


$$
\begin{aligned}
\frac{d}{d\delta}F_m={}&2\mathbb E e^{-hU}
 \{(1+(c-h)U)\sinh(\delta U)+\delta U\cosh(\delta U)\}\\
&+\frac{2\delta}{h}\mathbb E(e^{-2hU}-e^{-2hV}).
\end{aligned}
\tag{8}
$$


All differentiation under expectations is legitimate locally in the positive
rates: the derivatives are bounded by finite sums of polynomial factors times
decaying exponentials. Alternatively, the finite ordered-sampling formula is
a rational function of the positive rates.

Suppose all rates belong to $[1,R]$, and put $\eta=R-1$. Then
$c-h\ge-\eta$. For $z\ge0$, $z\cosh z\ge\sinh z$, since the derivative of
$z\cosh z-\sinh z$ is $z\sinh z\ge0$. Consequently (8) implies


$$
\frac{d}{d\delta}F_m\ge
\int_{h-\delta}^{h+\delta}(2M_1(k)-\eta M_2(k))\,dk
+\frac{2\delta}{h}\mathbb E(e^{-2hU}-e^{-2hV}).
\tag{9}
$$


The integral uses
$\int_{h-\delta}^{h+\delta}e^{-ku}\,dk=2e^{-hu}\sinh(\delta u)/u$.
This is an exact positive-mixture identity, so no invalid inequality is
introduced when $2-\eta U$ is negative. The final term in (9) is strictly
positive for $\delta\gt 0$, since $V\gt U$ almost surely.

## 4. A tilted order-statistic comparison and the lower bound

Stochastic comparisons of heterogeneous exponential order statistics have an
established literature; see, for example, Dykstra, Kochar, and Rojo [7]. We give
the moment estimate needed here in full. The comparison machinery itself is
not claimed as a separate first discovery.

**Lemma 4 (uniform tilted-moment comparison).** Let $1\le q\le n$, and let
$U$ be the $q$th order statistic of $n$ independent exponential clocks, all with
rates at least one.
For $k\gt 0$ put


$$
A_{n,q}(k)=\sum_{j=n-q+1}^{n}\frac1{j+k},\qquad
B_{n,q}(k)=\sum_{j=n-q+1}^{n}\frac1{(j+k)^2}.
$$


Then


$$
\frac{\mathbb E[U^2e^{-kU}]}{\mathbb E[Ue^{-kU}]}
\le A_{n,q}(k)+\frac{B_{n,q}(k)}{A_{n,q}(k)}.
\tag{10}
$$


The right-hand side decreases with $k$.

*Proof.* Condition on the complete arrival-label permutation
$\pi=(\pi_1,\ldots,\pi_n)$. If $Y_i$ are its interarrival spacings, their
joint density before normalization is
$\prod_i w_{\pi_i}\exp(-\Lambda_iY_i)$, with
$\Lambda_i=\sum_{j=i}^n w_{\pi_j}$. Integrating shows that the permutation
probability is $\prod_iw_{\pi_i}/\Lambda_i$. Therefore, conditional on the
permutation, the spacings are independent exponentials of rates $\Lambda_i$.
The first $q$ satisfy $\Lambda_i\ge n-i+1$.

For this conditional sum, write
$L=\sum_{i=1}^q1/(\Lambda_i+k)$ and
$Q=\sum_{i=1}^q1/(\Lambda_i+k)^2$. Differentiating the product Laplace
transform gives $M_1=M_0L$ and $M_2=M_0(L^2+Q)$; thus its ratio is
$L+Q/L$.

For positive coordinates $x_i$, the function
$T(x)=S+\sum_i x_i^2/S$, $S=\sum_i x_i$, increases in every coordinate:


$$
\frac{\partial T}{\partial x_i}
=1+\frac{2x_i}{S}-\frac{\sum_jx_j^2}{S^2}\gt 0.
$$


Here $\sum_jx_j^2\le S^2$. Replacing each $\Lambda_i$ by its lower bound
$n-i+1$ proves (10) for every conditional permutation. Unconditioning preserves
it: the ratio of the unconditional moments is a weighted average of the
conditional ratios, with positive weights proportional to the permutation
probability times its conditional $M_1$. Finally, increasing $k$ decreases
every coordinate $1/(j+k)$, proving the last assertion. $\square$

For the $U$ in Section 3, $n=N-2$, $q=m-1$, and $n-q+1=s$. For $k\ge1$,
Lemma 4 gives $M_2(k)\le A(1+\beta)M_1(k)$. If
$R-1\le2/[A(1+\beta)]$, the integral in (9) is nonnegative. The strict
last term then shows that increasing a nonzero pair difference at fixed sum
strictly increases $F_m$.

At an arbitrary $p\in\mathcal D_R$, divide the rates by the smallest
coordinate. This is a fixed positive scaling when testing the directional
derivative, not differentiation of the minimum function. Homogeneity preserves
the derivative sign. The elementary pair-averaging characterization of
majorization now proves Theorem 1's lower bound: any $q$ majorized by $p$ can be
obtained through finitely many such averaging operations and a permutation;
each intermediate vector stays in $\mathcal D_R$. If the endpoints are not
permutations, at least one genuine averaging step is strict.

## 5. Matching strict counterexamples

Take $N-2$ other rates equal to one and two focal rates $r+\delta,r-\delta$.
Write


$$
P(k)=\prod_{j=s}^{N-2}\frac j{j+k},\quad
A(k)=\sum_{j=s}^{N-2}\frac1{j+k},\quad
B(k)=\sum_{j=s}^{N-2}\frac1{(j+k)^2}.
$$


Now $\mathbb Ee^{-kU}=P(k)$. When $s\ge2$, $V-U$ is an independent
exponential variable of rate $s-1$; for $s=1$, $V=\infty$. Thus in both cases


$$
\mathbb Ee^{-kV}=P(k)\frac{s-1}{s-1+k}.
$$


Differentiating (7) twice at $\delta=0$ gives


$$
F_m''(0)=2P(r)\mathcal K(r),\qquad
\mathcal K(r)=2A(r)-(r-1)(A(r)^2+B(r))
+\frac{2}{s-1+2r}\frac{P(2r)}{P(r)}.
\tag{11}
$$


Normalization divides by $N-2+2r$, independent of $\delta$, and hence preserves
this sign. For $r\ge1$,


$$
\frac{P(2r)}{P(r)}
=\prod_{j=s}^{N-2}\frac{j+r}{j+2r}
\le\prod_{j=s}^{N-2}\frac{j+1}{j+2}
=\frac{s+1}{N}.
$$


Since $s-1+2r\ge s+1$, the last term in (11) is at most $2/N$.

Suppose $\sigma\le1/16$ and choose
$\eta=2(1+8\sigma)/A$, $r=1+\eta$. The identity
$1/(x+\eta)\ge1/x-\eta/x^2$ for $x\gt 0$, $\eta\ge0$ yields


$$
A(r)\ge A-\eta B\ge A(1-3\sigma)\ge\frac{13}{16}A.
$$


Moreover


$$
\eta A(r)\ge2(1+8\sigma)(1-3\sigma)
=2+10\sigma-48\sigma^2\ge2+7\sigma.
$$


Dropping the nonpositive $-\eta B(r)$ term in (11), we obtain


$$
\mathcal K(r)\le-7\sigma A(r)+\frac2N
\le-\frac{91}{16}\sigma A+\frac2N
\le-\frac{59}{16N}\lt 0.
\tag{12}
$$


The equal-heavy vector is therefore a strict local maximum along its
pair-spreading direction. For every $R\gt r$, sufficiently small nonzero
$\delta$ lies in $\mathcal D_R$, but gives smaller hit probability and
majorizes the unperturbed vector. This proves (4). There is no boundary
loophole: by continuity first decrease the central rate a little below $r$,
retaining negative curvature, and then choose a still smaller spread. This
places both vectors strictly inside $\mathcal D_r$ itself.

All expressions in (11) and the finite selected-mass formula are rational for
rational rates. A terminating exact witness procedure successively chooses
dyadic centers below $r$ until (11) is negative, then halves a positive dyadic
spread until the exact hit difference is negative. Continuity and strict
negative curvature prove termination. The implementation has a finite
operational iteration guard; exceeding it produces an error, never a positive
certificate.

For completeness, if $3\le m\lt N$ is fixed then $q=m-1\ge2$ and


$$
\lim_{r\to\infty}r\mathcal K(r)=q(1-q)+2^{-q}\lt 0.
$$


This follows term by term from the finite sums and product in (11). Hence
$R_{N,m}\lt \infty$ at every nontrivial capacity in this range. This support
statement is not presented as a new discovery of global failure.

## 6. Uniformity and the capacity regimes

Since every summand of $B$ is at most its corresponding summand of $A$ divided
by $s+1$, and the harmonic sum bounds an integral,


$$
\beta\le\frac1{(s+1)A},\qquad
A\ge\log\left(1+\frac q{s+1}\right).
$$


The function $x\log(1+q/x)$ is increasing for $x\gt 0$: its derivative is
$\log(1+y)-y/(1+y)\gt 0$ with $y=q/x\gt 0$. As $s+1\ge2$,


$$
\beta\le\frac1{2\log(1+q/2)}.
$$


Also $A\ge q/(N-1)$, so $1/(NA)\le1/q$. This proves the second part of (6)
and shows $\sigma\to0$ uniformly as $q\to\infty$. Multiplying (3)--(4) by
$A$ gives


$$
\frac2{1+\beta}\le(R_{N,m}-1)A\le2(1+8\sigma),
$$


which proves (5) and the first inequality in (6).

**Corollary 5 (three capacity regimes).** The following limits hold.

1. If $m/N\to\alpha\in(0,1)$, then

$$
R_{N,m}\to1+\frac2{-\log(1-\alpha)}.
$$

2. If $s=N-m=o(N)$, with $s\ge1$, then

$$
(R_{N,m}-1)\log(N/s)\to2.
$$

3. If $m\to\infty$ and $m=o(N)$, then

$$
(R_{N,m}-1)m/N\to2,
$$

   and equivalently $R_{N,m}\sim2N/m$.

*Proof.* In the first case $A\to-\log(1-\alpha)$. In the second,
$A=\log(N/s)+O(1/s)$, uniformly, and $\log(N/s)\to\infty$. In the third,
the $m-1$ summands of $A$ are uniformly asymptotic to $1/N$, giving
$A\sim m/N$. Apply (5). $\square$

**Corollary 6 (fixed-deficit second order).** For each fixed positive integer
$s$, with $\gamma$ denoting Euler's constant,


$$
R_{N,N-s}=1+\frac2{\log N}
+\frac{2(H_s-\gamma)}{(\log N)^2}
+O_s((\log N)^{-3}).
\tag{13}
$$


*Proof.* Here $A=\log N+\gamma-H_s+O(1/N)$ and $B=O_s(1)$, so
$\sigma=O_s(A^{-2})$. Theorem 1 gives
$R_{N,N-s}=1+2/A+O_s(A^{-3})$. Expanding $1/A$ proves (13).
In particular the originally selected missing-one-slot problem has leading
constant two and second-order coefficient $2(1-\gamma)$. $\square$

## 7. Exact computation and practical interpretation

The formulae in Theorem 1 involve only finite rational sums. For $N=64,m=63$,
the lower and upper radii are approximately $1.513212$ and $1.748686$.
For $N=200,m=100$, they are approximately $3.886608$ and $4.332185$.
These decimal values are displays of exact rational certificates, not
floating-point proof decisions. The two exact certificates contain dyadic
strict counterexamples inside their respective upper domains.

`verify_model.py` compares the closed two-rate formula with a separate recursion
over the original sequential sampling definition on 84 exact cases, covering
$3\le N\le8$, every $2\le m\lt N$, and several unequal focal rates. A historical
four-item counterexample is explicitly labeled as a known control. The programs
use explicit failure guards and remain valid when Python assertions are
disabled. `radius_bounds.py` builds the rational bounds and witnesses;
`verify_upper.py` provides an independently written verification.

The interpretation is precise. Below the certified lower ratio, every
majorization comparison improves or preserves hit probability. Above the
constructive upper radius, some comparison fails. Neither assertion says that
every unequal population is worse or that radial improvement ceases. In the
almost-full regime, the region of all-direction guarantees shrinks to uniformity
at an inverse-logarithmic rate; at proportional capacity it approaches a
nontrivial constant. The harmonic-window theorem alone does not determine the exact radius at each finite $N,m$. Sections 8--10 below add the fixed-capacity global law, an explicit finite-size exact classification range, and a formula uniform over all capacities.

## 8. Fixed-capacity comparison in every majorization direction

The earlier all-growing-capacity theorem leaves a genuine distinction between
an equal-pair Hessian test and a comparison for arbitrary unequal weights.
We now close this distinction. In this section and the next, put


$$
q=m-1\ge2,\qquad \ell=N-m-1=N-q-2.
$$


Thus the symbol $s=N-m$ used in Sections 2--6 is $\ell+1$ here.
Define


$$
\Phi_q(x)=2-(q-1)x+\frac2q\frac{(1+x)^{q+2}}{(1+2x)^{q+1}},
\qquad x\ge0.
\tag{14}
$$


**Lemma 7 (the limiting root).** The function $\Phi_q$ has a unique positive
zero $x_q$, and


$$
\frac2{q-1}\lt x_q\lt \frac3{q-1}.\tag{15}
$$


*Proof.* Write $h_q(x)=(1+x)^{q+2}/(1+2x)^{q+1}$. Its derivative is


$$
h_q'(x)=\frac{(1+x)^{q+1}(2x-q)}{(1+2x)^{q+2}}\lt 1.
$$


For $2x-q\le0$ the inequality is immediate. Otherwise each of
$(1+x)/(1+2x)$ and $(2x-q)/(1+2x)$ is strictly below one.
Hence $\Phi_q'(x)\lt -(q-1)+2/q\le0$. Its value at zero is positive,
and its asymptotic linear coefficient is
$-(q-1)+2/[q2^{q+1}]\lt 0$. At $2/(q-1)$ its last summand is positive.
At $3/(q-1)$ that summand equals


$$
\frac{2(q+2)}{q(q-1)}\left(\frac{q+2}{q+5}\right)^{q+1}\lt 1.
$$


For $q\ge4$ the prefactor is at most one. For $q=2,3$ the expression is,
respectively, $256/343$ and $3125/12288$. This proves the claims. $\square$

**Theorem 8 (the global fixed-capacity law).** For $N\ge m+2$,


$$
R_{N,m}\ge\max\{1,\ell x_q\}.\tag{16}
$$


Whenever $1\lt R\le\ell x_q$, the majorization comparison on $\mathcal D_R$
is strict unless the compared vectors are permutations. For every fixed
$m\ge3$,


$$
\lim_{N\to\infty}\frac{R_{N,m}}N=x_{m-1}.\tag{17}
$$


The lower bound quantifies over all positive populations and all unequal-pair
transfers. No homogeneity restriction is imposed on its background rates.

### 8.1 A moment estimate with an algebraic proof

Let $U$ be the sum of $q$ independent exponential variables with rates
$\Lambda_j\ge L_0\gt 0$. Put


$$
P(z)=\mathbb E e^{-zU}=\prod_{j=1}^q\frac{\Lambda_j}{\Lambda_j+z},
\qquad M_k(z)=\mathbb E[U^k e^{-zU}].
$$


Exponential tilting, or direct differentiation of the product, gives
$M_k(z)=k!P(z)h_k(y)$, where $y_j=(\Lambda_j+z)^{-1}$ and $h_k$ is the
complete homogeneous polynomial. The coefficient-counting identity


$$
(k+1)h_{k+1}(y)=\sum_{|\alpha|=k}y^\alpha
                   \sum_{j=1}^q(\alpha_j+1)y_j
$$


follows because a monomial $y^\beta$ of degree $k+1$ is counted
$\sum_j\beta_j=k+1$ times. Consequently


$$
\frac{M_{k+1}(z)}{M_k(z)}
\le(q+k)\max_j y_j\le\frac{q+k}{L_0+z}.
\tag{18}
$$


For the only higher-moment case used below, this also has the elementary form
$M_3/M_2=(A^3+3AB+2C)/(A^2+B)$, where $A=\sum y_j$, $B=\sum y_j^2$,
$C=\sum y_j^3$. If $M=\max y_j$, then
$A\le qM$, $B\le MA$, $C\le MB$, and


$$
A^3+3AB+2C=A(A^2+B)+2(AB+C)\le(q+2)M(A^2+B).
$$


Thus no implication from ordinary stochastic domination to a tilted-moment
ratio is assumed.

### 8.2 The unequal-pair reduction

Fix the other $N-2$ rates and condition on their complete arrival-label order
$\pi$. As in Lemma 4, conditional interarrival spacings are independent
exponentials. Let $\Lambda_1,\ldots,\Lambda_q$ be the remaining-total rates
before the first $q$ background arrivals. Let $c$ be the rate of the item at
the $q$th arrival, and let $L$ be the total background rate remaining just
after it. Then $\Lambda_q=L+c$, and $\Lambda_j\ge L+c$ for every $j$.
The distribution of $\pi$ depends only on background rates, not on $a,b$.
The Laplace transform of the next arrival time is


$$
\mathbb E[e^{-zV}\mid\pi]=P(z)\frac{L}{L+z}.
$$


For $a=h+\delta\gt b=h-\delta\gt 0$, define


$$
f_c(z)=(c-z)P(z),\qquad g_c(z)=f_c'(z)=-P(z)-(z-c)P'(z).
$$


Let $F_m^\pi(a,b)$ denote the expected selected total rate conditional on
this background-label order; averaging $F_m^\pi$ over $\pi$ gives $F_m$.
Differentiating the exact selected-mass identity (7), while holding $a+b$
fixed, gives


$$
\frac{\partial_{\delta}F_m^\pi(a,b)}{a-b}
=\frac{g_c(a)-g_c(b)}{a-b}+\frac{2P(a+b)}{L+a+b}.
\tag{19}
$$


The factor two arises from
$\partial_\delta[(a^2+b^2)/(a+b)]=2(a-b)/(a+b)$; the rate at the next
background arrival contributes no derivative because $a+b$ is fixed.
Moreover,


$$
g_c'(z)=2M_1(z)-(z-c)M_2(z),\qquad
g_c''(z)=-3M_2(z)+(z-c)M_3(z).
$$


For $z\lt c$, the latter is negative. For $z\ge c$, (18) with $L_0=L$ gives


$$
\frac{g_c''(z)}{M_2(z)}
\le-3+\frac{z(q+2)}{L+z}
=\frac{(q-1)z-3L}{L+z}.
$$


Therefore $g_c$ is concave on $0\lt z\le3L/(q-1)$. The function
$P(t)/(L+t)$ is strictly decreasing. For $0\lt b\lt a\le Lx_q$, (15) and (19)
imply


$$
\frac{\partial_{\delta}F_m^\pi(a,b)}{a-b}
\ge g_c'(a)+\frac{2P(2a)}{L+2a}.
\tag{20}
$$


The inequality is strict if $a\gt b$, since $a+b\lt 2a$. This concavity argument,
rather than tied-pair positivity by itself, is what controls finite spreads.

Write $A=\sum_j(\Lambda_j+a)^{-1}$ and
$B=\sum_j(\Lambda_j+a)^{-2}$. Divide the right side of (20) by $P(a)A\gt 0$.
It is


$$
2-(a-c)(A+B/A)
+\frac{2}{(L+2a)A}\prod_{j=1}^q\frac{\Lambda_j+a}{\Lambda_j+2a}.
\tag{21}
$$


First replacing $c\ge0$ by zero decreases this expression. By
$\Lambda_j\ge L$, $A+B/A\le(q+1)/(L+a)$, $A\le q/(L+a)$, and each
product factor is at least $(L+a)/(L+2a)$. Thus (21) is at least


$$
2-\frac{a(q+1)}{L+a}
+\frac2q\left(\frac{L+a}{L+2a}\right)^{q+1}
=\frac{\Phi_q(a/L)}{1+a/L}\ge0.
\tag{22}
$$


Scale the minimum of all rates to one. Then $L\ge\ell$, since exactly
$\ell$ background items remain. If the full ratio is at most $\ell x_q$,
every largest focal rate obeys $a\le Lx_q$. Average (20)--(22) over all
orders. Normalizing by the total rate does not alter the derivative sign
along a fixed-sum transfer. Pair averaging stays in the symmetric convex
domain $\mathcal D_R$, so the finite averaging characterization of majorization
proves (16) and strictness. If $\ell x_q\lt 1$, the lower bound of one is simply
the singleton uniform domain.

### 8.3 A matching obstruction and the fixed-capacity limit

Take $N-2$ unit background rates and two equal rates $r=Nx$.
Here $\Lambda_j=N-1-j$, $L=\ell$ and $c=1$. For fixed $q$,
direct substitution gives, uniformly for $x$ in compact positive intervals,


$$
N\left(g_1'(Nx)+\frac{2P(2Nx)}{\ell+2Nx}\right)
\longrightarrow\frac{q}{(1+x)^{q+2}}\Phi_q(x).
\tag{23}
$$


The expression in parentheses is half the pair-spreading second derivative.
For $x\gt x_q$ it is negative for sufficiently large $N$. Small nonzero spreads
therefore decrease the hit probability although the spread vector majorizes
the tied vector. Taking the center below any prescribed larger ratio gives
strict witnesses inside that ratio domain. This proves
$\limsup R_{N,m}/N\le x_q$; (16) gives the opposite bound and proves (17).
The two-heavy family supplies the obstruction, while (16) already controls
every heterogeneous background.

## 9. Exact finite-population radius in an explicit dimension range

Put


$$
\ell_q=\max\{2,q(q-1)/2\},\qquad
b_{\ell,q}=\frac{3\ell+q+5}{q-1},
$$


and define the homogeneous-background functions


$$
P_\ell(r)=\prod_{d=1}^q\frac{\ell+d}{\ell+d+r},\quad
A_\ell(r)=\sum_{d=1}^q\frac1{\ell+d+r},\quad
B_\ell(r)=\sum_{d=1}^q\frac1{(\ell+d+r)^2},
$$



$$
J_\ell(r)=P_\ell(r)\{2A_\ell(r)-(r-1)[A_\ell(r)^2+B_\ell(r)]\}
             +\frac{2P_\ell(2r)}{\ell+2r}.
\tag{24}
$$


**Theorem 9 (exact scalar reduction).** If $q=m-1\ge2$ and
$\ell=N-m-1\ge\ell_q$, then $J_\ell$ has exactly one zero $\rho_{\ell,q}$
in $[1,b_{\ell,q}]$. This zero lies in $(\ell x_q,b_{\ell,q})$, and


$$
\boxed{R_{N,m}=\rho_{\ell,q}.}\tag{25}
$$


The comparison holds on the boundary domain $\mathcal D_{\rho_{\ell,q}}$
itself, strictly for nonpermutation pairs. The root has an integer polynomial
of degree $3q$ and a rational isolating interval. The polynomial degree is
independent of $N$. These are sufficient dimension conditions for this intermediate theorem.
Sections 11--16 remove them and classify every smaller $(N,m)$ as well.

| Capacity $m$ | Sufficient population size |
|---|---|
| 3 | $N\ge6$ |
| 4 | $N\ge8$ |
| 5 | $N\ge12$ |
| 6 | $N\ge17$ |
| 7 | $N\ge23$ |
| 8 | $N\ge30$ |

### 9.1 The concavity window and background comparison

Use the sharper bound $\Lambda_j\ge L+c$ in (18). If $z\ge c$,


$$
\frac{g_c''(z)}{M_2(z)}
\le\frac{(q-1)z-3L-(q+5)c}{L+c+z}.
\tag{26}
$$


For $z\lt c$ concavity is direct. With rates normalized to have minimum one,
$L\ge\ell$ and $c\ge1$, so $g_c$ is concave throughout
$0\lt z\le b_{\ell,q}$. Hence the unequal-pair reduction (20) holds throughout
this larger window.

For fixed $r\ge1$, consider the normalized tied expression (21) with $a=r$.
Lowering $c$ to one can only decrease it. Its negative coefficient is now
$-(r-1)\le0$. The function $A+B/A$ increases in each inverse rate
$y_j=(\Lambda_j+r)^{-1}$, as proved in Lemma 4. Increasing any $\Lambda_j$
therefore decreases this moment ratio and increases both the product in (21)
and $1/A$. The resulting expression is increasing in each $\Lambda_j$.
Every such rate satisfies


$$
\Lambda_j\ge L+q-j+1,
$$


because $q-j+1$ items, each of rate at least one, remain in addition to the
residual set of total rate $L$. Thus the smallest comparison vector is
$\{L+1,\ldots,L+q\}$.

For this vector and $r\ge q$, increasing $L$ decreases $A+B/A$ and increases
each product factor. It also increases the reciprocal of $(L+2r)A$, since


$$
\frac{d}{dL}\left[(L+2r)\sum_{d=1}^q\frac1{L+d+r}\right]
=\sum_{d=1}^q\frac{d-r}{(L+d+r)^2}\le0.
\tag{27}
$$


We may therefore lower $L$ to $\ell$. Denoting (21) by $T$, we have proved


$$
T(\Lambda,L,c;r)\ge\frac{J_\ell(r)}{P_\ell(r)A_\ell(r)}
\qquad(r\ge q).\tag{28}
$$


There is no assertion of the sign in (27) for $r\lt q$. That range is covered
by (22): the assumption on $\ell$ and (15) imply $q\lt \ell x_q$.

### 9.2 A unique root and its endpoint signs

In the homogeneous background,
$J_\ell(r)=g_1'(r)+2P_\ell(2r)/(\ell+2r)$. By (26), the first term is
nonincreasing on $[1,b_{\ell,q}]$; the second is strictly decreasing.
Thus $J_\ell'(r)\lt 0$ there. Clearly $J_\ell(1)\gt 0$. Also
$J_\ell(\ell x_q)\gt 0$: the lower comparison (22) is zero at $x_q$, while
the removal of the strictly positive $c=1$ term made that bound strict.

We prove $J_\ell(b_{\ell,q})\lt 0$ for the whole claimed range. Let
$r=b_{\ell,q}\ge q$. Since $\ell+d\le\ell+q$, the arithmetic
mean-square inequality gives


$$
A+B/A\ge\frac{q+1}{\ell+q+r}.
$$


Moreover $P_\ell(2r)/P_\ell(r)\le1$, $A\ge q/(\ell+q+r)$ and $r\ge q$,
so the positive term in (21) is at most $2/q$. As
$r-1=3(\ell+2)/(q-1)$,


$$
\frac{J_\ell(r)}{P_\ell(r)A_\ell(r)}
\le2+\frac2q-
\frac{3(\ell+2)(q+1)}{(q+2)\ell+q^2+5}\lt 0
\tag{29}
$$


whenever $(q-4)\ell\gt 2q^2-6q+10$. For $q\ge8$ and
$\ell\ge q(q-1)/2$, this follows from


$$
q^3-9q^2+16q-20=(q-8)^3+15(q-8)^2+64(q-8)+44\gt 0.
$$


The remaining six integers $q=2,\ldots,7$ have explicit polynomial
certificates, given in Appendix A. They prove the sign on the entire
half-line $\ell\ge\ell_q$ by positive coefficients, with no sampled or
floating-point sign argument. This completes the endpoint proof and the
existence and uniqueness of $\rho_{\ell,q}$.

### 9.3 Identification with the all-vector radius

Suppose every rate lies in $[1,\rho_{\ell,q}]$. For any focal maximum $a$,
(20) is valid by (26). If $a\ge q$, (28) and the decreasing-root property give
a nonnegative lower bound. If $a\lt q$, (22) gives it. The comparison in (20)
is strict for $a\gt b$. Averaging over conditional orders and using fixed-sum
normalization and pair averaging proves every required majorization comparison,
including the boundary ratio. Thus $R_{N,m}\ge\rho_{\ell,q}$.

For any $R\gt \rho_{\ell,q}$ choose
$\rho_{\ell,q}\lt r\lt \min\{R,b_{\ell,q}\}$. The all-unit background has
$J_\ell(r)\lt 0$, so its tied-pair second derivative is $2J_\ell(r)\lt 0$.
A small symmetric spread of the focal rates lowers the hit probability.
Choose the spread also below $r-1$ and $R-r$; both vectors then lie strictly
inside $\mathcal D_R$, and the spread vector majorizes the tied one.
Every larger $R$ is therefore inadmissible. This proves (25). $\square$

### 9.4 Algebraic specification and exact numerical certification

Define


$$
D_\ell(r)=\prod_{d=1}^q(\ell+d+r),\qquad C_\ell=\prod_{d=1}^q(\ell+d),
$$


and, with derivatives taken in $r$,


$$
\begin{aligned}
\mathcal N_{\ell,q}(r)={}&
\{2D_\ell'D_\ell-(r-1)[2(D_\ell')^2-D_\ell''D_\ell]\}
D_\ell(2r)(\ell+2r)\\
&+2D_\ell(r)^3.
\end{aligned}
\tag{30}
$$


Direct differentiation of $P_\ell=C_\ell/D_\ell$ gives


$$
J_\ell(r)=
\frac{C_\ell\mathcal N_{\ell,q}(r)}
{D_\ell(r)^3D_\ell(2r)(\ell+2r)}.\tag{31}
$$


The denominator is positive for $r\gt 0$. The numerator has integer
coefficients and degree $3q$, with leading coefficient
$2^{q+1}q(1-q)+2\lt 0$. Its unique zero in $[1,b_{\ell,q}]$ is the actual
global radius. Rational bisection with exact signs gives any requested
absolute error without optimization over the $N$-dimensional simplex. No
claim is made about other polynomial roots outside the specified interval.

For illustration, the limiting constants for capacities $3,4,5$ are
$x_2\approx2.7166465846$, $x_3\approx1.1293999668$ and
$x_4\approx0.7166651659$. These decimals are displays, not certificates.
The exact limiting root $x_2$ satisfies
$3+15x+24x^2+8x^3-7x^4=0$ with its positive isolating interval (15).

## 10. A single law uniform over all nontrivial capacities

Put $c_m=(m-1)x_{m-1}$. The root equation and
$h_q(x)=(1+x)[(1+x)/(1+2x)]^{q+1}\le1+x$ imply


$$
0\lt q x_q-2\le\frac2{q-1}\left(2+\frac3{q-1}\right),
$$


so $c_m\to2$ as $m\to\infty$.

**Corollary 10 (uniform capacity formula).** With
$A_{N,m}=H_{N-1}-H_{N-m}$,


$$
\lim_{N\to\infty}\sup_{3\le m\lt N}
\left|\frac{(R_{N,m}-1)A_{N,m}}{(m-1)x_{m-1}}-1\right|=0.
\tag{32}
$$


Equivalently,


$$
R_{N,m}=1+\frac{c_m}{H_{N-1}-H_{N-m}}(1+o(1)),
$$


where the relative error is uniform over $3\le m\lt N$ as $N\to\infty$.

*Proof.* For fixed $q$, $A_{N,q+1}\sim q/N$ and Theorem 8 gives
$(R_{N,q+1}-1)A_{N,q+1}\to qx_q$. For large $q$, the bound (6) is uniform
in $N$, and $qx_q\ge2$ while $qx_q\to2$. Given an error tolerance, choose
a fixed $Q$ so that the bounds for all $q\ge Q$ are within tolerance.
The finitely many $2\le q\lt Q$ converge uniformly after taking the maximum
of their individual finite thresholds in $N$. Combining the two ranges
proves (32). $\square$

This unifies bounded, sparse-growing, proportional and almost-full capacities.
The exceptional capacities $m=1,2,N$ remain separate and have infinite radius.

## 11. Exact all-population radii at every finite nontrivial capacity

This section extends the preceding scalar reduction to the entire range
$3\le m\lt N$. Retain the original exponential-race model and the definition
of $R_{N,m}$ in (1). Put


$$
q=m-1\ge2,\qquad \ell=N-m-1\ge0,
$$


and, for real $L\ge0$ and $r\gt 0$, set


$$
P_L(r)=\prod_{d=1}^q\frac{L+d}{L+d+r},\quad
A_L(r)=\sum_{d=1}^q\frac1{L+d+r},\quad
B_L(r)=\sum_{d=1}^q\frac1{(L+d+r)^2},\quad
C_L(r)=\sum_{d=1}^q\frac1{(L+d+r)^3}.
$$


Define


$$
J_L(r)=P_L(r)\{2A_L(r)-(r-1)[A_L(r)^2+B_L(r)]\}
             +\frac{2P_L(2r)}{L+2r}.
\tag{33}
$$


**Theorem 11 (all finite populations).** For every pair of integers
$3\le m\lt N$, the equation $J_\ell(r)=0$ has exactly one solution
$\rho_{\ell,q}$ in $(1,\infty)$, and


$$
\boxed{R_{N,m}=\rho_{\ell,q}.}
\tag{34}
$$


The comparison holds on the boundary domain
$\mathcal D_{\rho_{\ell,q}}$, strictly unless the two vectors differ by
a permutation. In every larger ratio domain there is a strict counterexample
with two slightly unequal heavy rates and all remaining rates equal to one.
The integer polynomial in (30), of degree $3q$, has exactly one real root
in $(1,\infty)$; it specifies the radius without an optimization over the
population simplex. No lower bound on $\ell$ beyond $\ell\ge0$ is
needed.

The proof has three additional ingredients: a background comparison valid at
every focal rate $r\ge1$, uniqueness of the scalar root, and a proof that
this root precedes the end of the exact concavity interval. The last point is
needed to pass from tied-pair curvature to all unequal-pair comparisons.

## 12. Two tilted-moment functions

For a vector $y=(y_1,\ldots,y_q)$ of positive real numbers, write
$A=\sum y_i$, $B=\sum y_i^2$, and $C=\sum y_i^3$. Define


$$
\mathcal R_2(y)=A+\frac BA,\qquad
\mathcal R_3(y)=\frac{A^3+3AB+2C}{A^2+B}.
\tag{35}
$$


For a sum of independent exponentials tilted by $e^{-rU}$, with
$y_i=(\Lambda_i+r)^{-1}$, these are respectively $M_2/M_1$ and
$M_3/M_2$. Both functions are homogeneous of degree one and strictly
increasing in each positive coordinate.

For $\mathcal R_2$, coordinatewise monotonicity follows from


$$
\frac{\partial\mathcal R_2}{\partial y_i}
 =1+\frac{2y_i}{A}-\frac B{A^2}\gt 0.
$$


For $\mathcal R_3$, multiply its derivative with respect to
$x=y_i$ by the positive denominator $(A^2+B)^2$. The result is


$$
A^4+3B^2-4AC+4x(A^3-C)+6x^2(A^2+B)\gt 0.
\tag{36}
$$


Here $A^3\ge C$, and


$$
\begin{aligned}
A^4+3B^2-4AC={}&12\sum_{i\lt j}y_i^2y_j^2\\
 &+12\sum_{i\lt j\lt k}(y_i^2y_jy_k+y_iy_j^2y_k+y_iy_jy_k^2)\\
 &+24\sum_{i\lt j\lt k\lt h}y_iy_jy_ky_h\ge0.
\end{aligned}
\tag{37}
$$


Thus these monotonicities are algebraic facts; they do not rely on an
unjustified inference from ordinary stochastic dominance to ratios of tilted
moments.

## 13. Background monotonicity without a lower bound on the focal rate

Use the notation of (19): condition on the complete background arrival-label
order, let $L$ be the total rate remaining after its $q$-th arrival,
let $c$ be the rate of that arrival, and let $\Lambda_j$ be the total
rate before the $j$-th arrival. After scaling the population minimum to
one, $c\ge1$, $L\ge\ell$, and
$\Lambda_j\ge L+q-j+1$.

The tied-pair expression, divided by its positive factor $P(r)A(r)$, is


$$
T(\Lambda,L,c;r)=2-(r-c)\mathcal R_2((\Lambda_j+r)^{-1})
 +\frac{2}{(L+2r)A(r)}
       \prod_{j=1}^q\frac{\Lambda_j+r}{\Lambda_j+2r}.
\tag{38}
$$


For every $r\ge1$, lowering $c$ to one decreases this expression.
With that replacement, its negative term is
$-(r-1)\mathcal R_2$. Increasing a $\Lambda_j$ decreases
$\mathcal R_2$, increases the corresponding product factor, and increases
$1/A$. Consequently the expression is bounded below by the one for the
ladder $L+1,\ldots,L+q$.

For this ladder put


$$
Q_L(r)=\frac{P_L(2r)}{P_L(r)(L+2r)A_L(r)},\qquad
T_L(r)=\frac{J_L(r)}{P_L(r)A_L(r)}
       =2-(r-1)\mathcal R_2+2Q_L(r).
\tag{39}
$$


At fixed $r\ge1$, $\mathcal R_2$ decreases with $L$. Moreover


$$
\partial_L\log Q_L(r)
 =A_L(r)-A_L(2r)+\frac{B_L(r)}{A_L(r)}-\frac1{L+2r}\gt 0.
\tag{40}
$$


Indeed, since $r\ge1$,


$$
A_L(r)-A_L(2r)
 \ge\sum_{d=1}^q\left(\frac1{L+d+r}-\frac1{L+d+r+1}\right)
 =\frac1{L+r+1}-\frac1{L+r+q+1},
$$


whereas $B_L(r)/A_L(r)\ge1/(L+r+q)$. Their sum is strictly larger
than $1/(L+r+1)$, which is at least $1/(L+2r)$. Thus
$T_L(r)$ is strictly increasing in $L$, for every $r\ge1$.
The resulting background bound is


$$
T(\Lambda,L,c;r)\ge T_\ell(r)\qquad(r\ge1).
\tag{41}
$$


The old requirement $r\ge q$ is absent. In particular (41) remains valid
for a nearly full cache and when $L=\ell=0$.

## 14. A unique scalar root

For fixed $L\ge0$, write $x=r-1\ge0$. By homogeneity,


$$
(r-1)\mathcal R_2((L+d+r)^{-1})
 =\mathcal R_2\left(\frac{x}{L+d+1+x}:1\le d\le q\right).
\tag{42}
$$


Every displayed coordinate is strictly increasing in $x$. Therefore the
left side is strictly increasing on $[1,\infty)$, from zero to $q+1$.

The positive correction $Q_L(r)$ is strictly decreasing in $r$:


$$
\partial_r\log Q_L(r)
 =A_L(r)-2A_L(2r)-\frac2{L+2r}+\frac{B_L(r)}{A_L(r)}\lt 0.
\tag{43}
$$


To see the strict sign, observe that


$$
2A_L(2r)-A_L(r)
 =\sum_{d=1}^q\frac{L+d}{(L+d+r)(L+d+2r)}\gt 0,
\qquad
\frac{B_L(r)}{A_L(r)}\le\frac1{L+1+r}\lt \frac2{L+2r}.
$$


Hence $T_L$ is strictly decreasing. It is positive at $r=1$, and


$$
\lim_{r\to\infty}T_L(r)=1-q+\frac{2^{-q}}q\lt 0
\qquad(q\ge2).
\tag{44}
$$


For $0\lt r\le1$, both terms in (33) are strictly positive, so there
is no additional positive root below one. The intermediate value theorem
proves the unique root $\rho_{L,q}\gt 1$. This argument concerns the normalized function
$T_L=J_L/(P_LA_L)$; no global monotonicity of $J_L$ itself is asserted.

## 15. The root lies within the exact concavity interval

Define $\tau_{L,q}\gt 1$ by


$$
(\tau_{L,q}-1)
\mathcal R_3((L+d+\tau_{L,q})^{-1})=3.
\tag{45}
$$


It exists and is unique. In fact the left side, as a function of $r$,
equals $\mathcal R_3(x/(L+d+1+x):1\le d\le q)$, which is strictly
increasing from zero to $q+2\gt 3$. For
$g_1(r)=[(1-r)P_L(r)]'$,


$$
g_1''(r)=M_2(r)\{-3+(r-1)\mathcal R_3\}.
\tag{46}
$$


Thus $g_1$ is strictly concave on $[1,\tau_{L,q})$. We shall prove


$$
\rho_{L,q}\lt \tau_{L,q}\quad\text{for every }q\ge2,\ L\ge0.
\tag{47}
$$


### 15.1 A uniform estimate for $q\ge3$

For $y_d=(L+d+r)^{-1}$, set
$t=\max y_d/A$, $\beta=B/A^2$, and $\gamma=C/A^3$.
As $L+r+1\ge2$, the first three summands give


$$
t\le\frac1{1+2/3+1/2}=\frac6{13},\qquad
\beta\le t,\qquad \gamma\le t\beta.
\tag{48}
$$


It follows that


$$
\frac{\mathcal R_3}{\mathcal R_2}
 =\frac{1+3\beta+2\gamma}{(1+\beta)^2}
 \le\frac{1+2t}{1+t}\le\frac{25}{19},
\qquad
\frac{\mathcal R_3}{A}\le1+2t\le\frac{25}{13}.
\tag{49}
$$


For the first inequality, replace $\gamma$ by $t\beta$. The function
$[1+(3+2t)\beta]/(1+\beta)^2$ is increasing for
$0\le\beta\le t\le6/13$, since its derivative numerator is at least
$1-t-2t^2=(1-2t)(1+t)\gt 0$. Substitute $\beta=t$.
For the second inequality, multiply by $1+\beta$; the required
comparison reduces to $\beta\le t$.

Now let $r=\tau_{L,q}$, $x=r-1$, and $s=xA$. Equations
(45) and (49) give


$$
x\mathcal R_2\ge\frac{57}{25},\qquad s\ge\frac{39}{25}.
\tag{50}
$$


On the other hand,


$$
\frac{P_L(2r)}{P_L(r)}
 =\prod_{d=1}^q(1+ry_d)^{-1}\le\frac1{1+rA},
$$


so


$$
2Q_L(r)\le\frac1{rA(1+rA)}
 \le\frac1{s(1+s)}\le\frac{625}{2496}.
\tag{51}
$$


We used $L+2r\ge2r$ and $r\gt x\gt 0$. Consequently


$$
T_L(\tau_{L,q})
 \le2-\frac{57}{25}+\frac{625}{2496}
 =-\frac{1847}{62400}\lt 0.
\tag{52}
$$


Since $T_L$ decreases and vanishes at $\rho_{L,q}$, this proves (47)
for every $q\ge3$, uniformly in the population deficit $L$.

### 15.2 The two-spacing case $q=2$

Put $b_L=3L+8$. Exact substitution in (33) and (46) gives


$$
g_1''(b_L)=
-\frac{3(L+1)(L+2)(32L^3+208L^2+447L+317)}
       {8(2L+5)^4(4L+9)^4}\lt 0,
\tag{53}
$$


and


$$
J_L(b_L)=
-\frac{(L+1)(L+2)E(L)}
 {4(2L+5)^3(4L+9)^3(7L+16)(7L+17)(7L+18)}\lt 0,
\tag{54}
$$


where


$$
\begin{aligned}
E(L)={}&1392L^6+18660L^5+104551L^4+313812L^3\\
       &+532951L^2+486314L+186552.
\end{aligned}
\tag{55}
$$


All coefficients and all denominator factors are positive for $L\ge0$.
The identities follow by differentiating
$P_L(r)=(L+1)(L+2)/[(L+1+r)(L+2+r)]$ and clearing positive
denominators; they are identities over the rational function field, not
checks at finitely many parameter values. By (45)--(46), (53) says
$b_L\lt \tau_{L,2}$. By uniqueness and the sign of $T_L$, (54) says
$\rho_{L,2}\lt b_L$. This completes the proof of (47).

## 16. From curvature to every majorization direction

Normalize an arbitrary population so that its minimum rate is one and all
rates are at most $\rho_{\ell,q}$. Condition on any complete background
arrival-label order. Its spacing rates satisfy
$\Lambda_j\ge\ell+q-j+1$. By the coordinatewise monotonicity of
$\mathcal R_3$, its tilted third-to-second moment ratio is no larger
than the homogeneous-ladder ratio for $\ell+1,\ldots,\ell+q$.

For the corresponding $g_c$, if $z\lt c$ then
$g_c''(z)=-3M_2(z)+(z-c)M_3(z)\lt 0$. If $z\ge c\ge1$, then


$$
\frac{g_c''(z)}{M_2(z)}
 \le-3+(z-1)\mathcal R_3((\ell+d+z)^{-1})\lt 0
\quad(1\le z\le\rho_{\ell,q}),
\tag{56}
$$


where the final inequality follows from (47). Thus the exact function
$g_c$ is concave on the entire focal interval required here, for every
heterogeneous background.

Take focal rates $a\gt b\ge1$. The conditional derivative identity (19)
and the decrease of $P(t)/(L+t)$ yield


$$
\begin{aligned}
\frac{\partial_\delta F_m^\pi(a,b)}{a-b}
 &=\frac{g_c(a)-g_c(b)}{a-b}+\frac{2P(a+b)}{L+a+b}\\
 &\gt g_c'(a)+\frac{2P(2a)}{L+2a}\\
 &=P(a)A(a)T(\Lambda,L,c;a)\\
 &\ge P(a)A(a)T_\ell(a)\ge0.
\end{aligned}
\tag{57}
$$


The first inequality is strict because $a+b\lt 2a$. The final inequality
uses $a\le\rho_{\ell,q}$. Average over the background-label orders.
The total rate is constant during a pair transfer, so normalization to a
probability vector preserves the sign. Finite pair averaging, with all
intermediate vectors staying in the symmetric convex ratio domain, proves
the lower bound in (34), including strictness on its boundary.

For the reverse bound, let $R\gt \rho_{\ell,q}$ and select
$r\in(\rho_{\ell,q},R)$. Take $N-2$ unit background rates and two
focal rates $r+\delta,r-\delta$. At $\delta=0$, their second
spreading derivative is $2J_\ell(r)\lt 0$. Hence sufficiently small
$\delta\gt 0$, also satisfying $\delta\lt \min\{r-1,R-r\}$, decreases
the hit probability. Both normalized populations are strictly inside
$\mathcal D_R$, and the spread population majorizes the tied one. Thus
every $R\gt \rho_{\ell,q}$ is inadmissible. This proves Theorem 11.

For integer $\ell,q$, the numerator and denominator identity (31)
continues to hold; its denominator is positive for $r\gt 0$. The numerator
has degree $3q$ and leading coefficient
$2^{q+1}q(1-q)+2\lt 0$. The unique root of $T_\ell$ is therefore the
unique root of this polynomial in $(1,\infty)$. Doubling a rational
right endpoint until its sign is negative, followed by exact rational
bisection, terminates and gives a certified isolating interval of any desired
width. Strict counterexamples can likewise be chosen with rational centers
and rational spreads and checked using the original sequential-sampling
recursion.

The exceptional capacities $m=1,2,N$ retain their previously established
infinite radii. The new result completes the finite-size classification for
the original independent-request LRU/successive-sampling model. It does not
extend the model to dependent requests, unequal object sizes, or different
replacement policies.


## 17. Scientific position, checks and remaining scope

The root in (14) was previously identified only for equal-pair local Hessian
tests. Sections 8--10 retain the global fixed-capacity comparison and uniform
capacity formula. The additional argument in Sections 11--16 proves the
exact finite-population reduction without any dimension restriction. The two-heavy
counterexample family is already present in the earlier cache literature;
its use is not itself a novelty claim. The new lower direction controls
arbitrary heterogeneous backgrounds and arbitrary finite pair differences.

For comparison, Jelenković [8] proves sharp MTF/LRU fault-tail asymptotics for
specified popularity-tail classes; the light-tail constant in that work is
for a fluid approximation. Those performance asymptotics do not assert the
all-vector ordering boundary studied here. Mookerjee and Tan [9] study hit
ratio and delay under age-dependent preferences. O'Neil, O'Neil and Weikum
[10] prove an optimality property of LRU-K under its particular information
model. We do not infer a new caching-policy optimality theorem from a
majorization radius, nor claim that our theorem subsumes these results.

The current reproduction checks compare the original sequential-sampling
model with the conditional derivative using 98 exact rational equalities.
There are 65 strict derivative checks inside proved global domains, 44
rational root brackets, and five strict counterexamples constructed beyond
the exact finite thresholds using a separate state recursion. Appendix A
provides all six infinite-half-line endpoint certificates. These finite checks
support algebra and implementation; the uniform analytic statements rely on
the proofs above.

Theorem 11 completes the exact finite-radius classification and identifies a
universal extremal obstruction family. A classification of every population
with vanishing local curvature, temporally dependent requests, non-LRU policies
and unequal item sizes remains outside this work. The growth-capacity proof
and its finite harmonic bounds remain valid independently of Theorem 9's
former sufficient size condition.

The ratio-radius problem is a source-inspired quantitative question.
Hildebrand's 1998 preprint [11], Section 5, asks how far Schur comparisons can
fail; its specific output-probability-ratio question is distinct from our
maximal input-ratio domain. We do not attribute our definition to that source
or claim to resolve its different ratio problem. The 1999 published version
[2] was checked at abstract/metadata level; equivalence to the inspected
preprint and a complete exclusion of all unpublished or inaccessible results
are not asserted. The full texts of [1], [3]--[5]
and [8] were checked for the distinctions above; [9] and [10] were checked
at abstract/metadata level. These boundaries do not prove worldwide priority.
No external peer review or new Lean verification is asserted.

### 17.1 The smallest finite boundary and a rational strict witness

For $N=4,m=3$, cancellation of positive factors in (30) yields


$$
7r^5-28r^4-157r^3-202r^2-80r-8=0.
$$


Its unique positive root is the exact comparison radius, with certified bracket


$$
\frac{16536719346935}{2199023255552}\lt R_{4,3}
\lt \frac{66146877387747}{8796093022208}.
$$


The displayed decimal is $R_{4,3}\approx7.520029315372$. Take rate vectors
$w=(7.531,7.529,1,1)$ and $v=(7.53,7.53,1,1)$, and divide both by their
common total. The first vector majorizes the second, but the original
successive-sampling recursion gives exactly


$$
H_3(w/\sum w_i)-H_3(v/\sum v_i)
=-\frac{32046243871391525}{102617533818635567977732181409}\lt 0.
$$


These finite values illustrate the completed theorem. The new reproducibility
package verifies 50 selected-mass identities, 50 independent transfer-derivative
identities, 84 homogeneous-curvature identities, 63 rational root intervals,
eight strict original-model counterexamples, and two complete polynomial
coefficient identities for the $q=2$ endpoint formulas. The coefficient identities
hold for every real $L\ge0$; the finite sample checks do not replace the proof
for arbitrary populations. The earlier checks described above are retained
with their original scope and are not added to these new counts.

## Appendix A. Complete integer endpoint certificates

For each $q=2,\ldots,7$, substitute $r=b_{\ell,q}$ in
$-\mathcal N_{\ell,q}(r)$ from (30), multiply by the least positive common
denominator of its coefficients and divide by the positive integer content.
Call the resulting primitive integer polynomial $E_q(\ell)$. The coefficient
lists below represent $E_q(t+\ell_q)$ in descending powers of $t$. Every
coefficient is strictly positive, so the sign holds for every real $t\ge0$.
Together with the positive denominator (31), this proves the required
negative sign of $J_\ell(b_{\ell,q})$ for each full half-line.

The supplied symbolic script regenerates the polynomials directly from (30),
checks the shift identity, and rejects any nonpositive coefficient. A separate
standard-library polynomial checker verifies the same rational identities
without using the symbolic algebra library. The coefficient data below are
also supplied as JSON for exact replay.

### Certificate for q = 2

Here $m=3$, $\ell_q=2$, and the degree is 6.

0. `1392`
1. `28572`
2. `234709`
3. `965205`
4. `1991182`
5. `1665408`
6. `46432`

### Certificate for q = 3

Here $m=4$, $\ell_q=3$, and the degree is 9.

0. `5726875`
1. `259126125`
2. `5188519400`
3. `60307867360`
4. `448133115302`
5. `2205832308178`
6. `7184721323152`
7. `14911853073928`
8. `17863087101255`
9. `9386877540825`

### Certificate for q = 4

Here $m=5$, $\ell_q=6$, and the degree is 12.

0. `6752`
1. `676560`
2. `31017780`
3. `860261200`
4. `16072995093`
5. `213098528949`
6. `2055410642770`
7. `14529431339145`
8. `74688942508401`
9. `272221763570246`
10. `667554582961800`
11. `988576119843840`
12. `668312723372544`

### Certificate for q = 5

Here $m=6$, $\ell_q=10$, and the degree is 15.

0. `52900448490057`
1. `10083057499468380`
2. `896080963369588640`
3. `49252269881178784000`
4. `1872352794871848794624`
5. `52145370994780598384640`
6. `1099045089904950680862720`
7. `17849876437950151173734400`
8. `225222281318180540515680256`
9. `2207589817565399272179630080`
10. `16671260547993301611226071040`
11. `95249120389195849239468441600`
12. `398508140190807509069765541888`
13. `1152542557974039743504056320000`
14. `2060169913885962348493642137600`
15. `1715580156025100953833386803200`

### Certificate for q = 6

Here $m=7$, $\ell_q=15$, and the degree is 18.

0. `4622632179728384`
1. `1505527033761890304`
2. `231425356245621014528`
3. `22309202049220449206272`
4. `1511312986529568316067840`
5. `76402885784091118084585984`
6. `2987104794977780146398636544`
7. `92347720499067601215455767168`
8. `2288534643726878895965285378452`
9. `45800621007624199320354689591510`
10. `741974802127319805695026692919453`
11. `9706689986205293902713208229934053`
12. `101782225749647018294342662093214736`
13. `843824778280178622677931803794279844`
14. `5409330059884341375341525851168420785`
15. `25871747174489648861248541081343477417`
16. `86934352984106031155681083814396078862`
17. `183135794695912224559191290291262300024`
18. `182021266883687940613801782741858541056`

### Certificate for q = 7

Here $m=8$, $\ell_q=21$, and the degree is 21.

0. `2880731709`
1. `1482285428505`
2. `363078685136034`
3. `56306516714918946`
4. `6202270970131205781`
5. `516012770883436934121`
6. `33659551741474336332024`
7. `1763705308367545621815096`
8. `75445044036548726650883514`
9. `2662790924127213564622240338`
10. `78047540240550962702633694444`
11. `1905600638574659359683380720172`
12. `38757098966011347381774490211602`
13. `654598461236351594403935280650426`
14. `9121814235313987778311022413618104`
15. `103764213091130750215738943939725944`
16. `948088962123182173887084505807308585`
17. `6791193638742450528819296184131424885`
18. `36737539396474988307544402487894035394`
19. `141139711755286857306433346761906403842`
20. `343249553421709185836943783971510698809`
21. `397314627091950974681155710971716537725`



## References

1. S. C. Kochar and R. Korwar. *On random sampling without replacement from a finite population*. Annals of the Institute of Statistical Mathematics **53** (2001), 631--646. DOI: [10.1023/A:1014693702392](https://doi.org/10.1023/A:1014693702392). [Publisher full text](https://www.ism.ac.jp/editsec/aism/pdf/053_3_0631.pdf).
2. M. Hildebrand. *On a conjecture of Fill and Holst involving the move-to-front rule and cache faults*. Probability in the Engineering and Informational Sciences **13** (1999), 377--385. DOI: [10.1017/S0269964899133084](https://doi.org/10.1017/S0269964899133084). Published abstract and metadata checked; the 1998 author preprint is separately listed as [11].
3. A. M. Makowski and S. Vanichpun. *Comparing locality of reference: Some folk theorems for the miss rates and the output of caches*. University of Maryland technical report CSHCN TR 2004-6 / ISR TR 2004-10. [Institutional full text](https://api.drum.lib.umd.edu/server/api/core/bitstreams/64badcb5-ca04-4423-9542-8efb75dadb52/content).
4. Y. Yu. *On the inclusion probabilities in some unequal probability sampling plans without replacement*. Bernoulli **18** (2012), 279--289. DOI: [10.3150/10-BEJ337](https://doi.org/10.3150/10-BEJ337). [arXiv:1005.4107v2](https://arxiv.org/abs/1005.4107v2).
5. C. D. Long. *Radial extremality for LRU caching and the Fill--Holst conjecture*. [arXiv:2605.26107v1](https://arxiv.org/abs/2605.26107v1), 2026. Unrefereed preprint; exact model, radial theorem, and Appendix A checked.
6. S. Vanichpun. *Comparing Strength of Locality of Reference: Popularity, Temporal Correlations, and Some Folk Theorems for the Miss Rates and Outputs of Caches*. Ph.D. dissertation, University of Maryland, College Park, 2005. [Institutional record](https://drum.lib.umd.edu/items/d910d57a-570b-4d68-9a49-1c56986f3641). Chapter 8 and the relevant contribution statements were inspected.
7. R. Dykstra, S. Kochar, and J. Rojo. *Stochastic comparisons of parallel systems of heterogeneous exponential components*. Journal of Statistical Planning and Inference **65**(2) (1997), 203--211. DOI: [10.1016/S0378-3758(97)00058-X](https://doi.org/10.1016/S0378-3758(97)00058-X). [Author-hosted full text](https://web.pdx.edu/~kochar/Papers/d_papers/JSPI1997.pdf).

8. P. R. Jelenković. *Asymptotic approximation of the move-to-front search cost distribution and least-recently used caching fault probabilities*. Annals of Applied Probability **9**(2) (1999), 430--464. DOI: [10.1214/aoap/1029962750](https://doi.org/10.1214/aoap/1029962750). [Author full text](https://www.ee.columbia.edu/~predrag/mypub/LRU_AAP99.pdf).
9. V. S. Mookerjee and Y. Tan. *Analysis of a Least Recently Used Cache Management Policy for Web Browsers*. Operations Research **50**(2) (2002), 345--357. DOI: [10.1287/opre.50.2.345.430](https://doi.org/10.1287/opre.50.2.345.430). Publisher abstract and metadata checked; full text not obtained.
10. E. J. O'Neil, P. E. O'Neil and G. Weikum. *An optimality proof of the LRU-K page replacement algorithm*. Journal of the ACM **46**(1) (1999), 92--112. DOI: [10.1145/300515.300518](https://doi.org/10.1145/300515.300518). Official abstract and metadata checked; full proof not obtained.

11. M. Hildebrand. *On a conjecture of Fill and Holst involving the move-to-front rule and cache faults*. Author preprint, 2 November 1998, Section 5. [Cached full text](https://citeseerx.ist.psu.edu/document?doi=2899d05c8f4d9864e15ea31c5313156db2d0529c&repid=rep1&type=pdf). Preprint text inspected; identity with the final published article [2] has not been established.
