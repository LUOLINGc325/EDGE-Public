# Exact Capacity and Finite Signaling for Peak-Constrained Uniform-Noise Channels

30 November 2026

# Abstract

We give complementary exact solutions of the finite-peak uniform-noise
capacity problem. For every continuously differentiable, increasing convex
cost, the unique optimizing input is constructed by inverting finite-column
Gibbs probabilities, including every atom, resonance, cost regime and the
sharp fixed-width low-budget power law. For every continuous cost concave
on finitely many intervals, with no monotonicity assumption, we prove that
every optimizing input lies on an explicit finite alphabet. This resolves
the finite-piecewise-concave support conjecture posed by Stapmanns et al.
The new ingredient is a synchronized endpoint-randomization operator: it
preserves affine moments, does not increase any cost lying above its grid
chords, and strictly increases information unless the input already lies
on the grid. Its information gain is an exact relative entropy. For a
partition into K concave pieces on [0,A], the alphabet has at most
(K+1)(floor(A/d)+1) points; the exact K+1 bound when d is at least A is
attained. We obtain an exact finite channel, all-budget uniqueness, finite
primal-dual certificates, several simultaneous costs, a common-lattice
step-noise extension, quantitative Wasserstein stability, and computable
capacity brackets for arbitrary continuous costs at every budget strictly
above the minimum. Finite reduction, numerical verification, and
machine-checked proof are distinguished throughout.

# Reading map and notation

Sections 1--7 retain the full constructive convex-cost solution on [0,1].
Sections 8--9 treat the new finite-signaling principle on [0,A] and do not
assume convexity, differentiability, or monotonicity unless stated.
Equation numbers (1)--(24) refer to the convex solution; (R1)--(R29) to
exact atomization; and (T1)--(T21) to transfer and quantitative consequences.
All logarithms are natural. A capacity maximum is always over arbitrary
Borel input laws until a proved reduction states otherwise.

# 1. Problem, normalization and relation to earlier work

Throughout, logarithms are natural, so information is measured in nats.
Fix $d>0$ and an independent noise variable $U\sim\mathrm{Unif}[0,d]$.
An admissible input is an arbitrary Borel probability measure $\mu$ on
$[0,1]$, including atomic and singular measures. Assume

$$
c\in C^1([0,1]),\qquad c\text{ convex and strictly increasing},\qquad
c(0)=0,\quad c(1)=1.                                      \tag{1}
$$

Convexity need not be strict. Its derivative is continuous and nondecreasing;
for $t>0$, convexity gives $c'(t)\ge(c(t)-c(0))/t>0$.
At zero the derivative may vanish. Define

$$
\mathcal C_{d,c}(B)=\sup_{\mu:\,\int c\,d\mu\le B}I(X;X+U),
\qquad B\ge0.                                             \tag{2}
$$

We also write $I(\mu)=I(X;X+U)$ when the input has law $\mu$.

The normalization loses no increasing convex costs. For any $C^1$ convex
strictly increasing $g$ on $[0,1]$, put $\Delta=g(1)-g(0)>0$ and
$c=(g-g(0))/\Delta$. The original budget $B_g$ becomes
$B=(B_g-g(0))/\Delta$. A budget below $g(0)$ is infeasible; all other budgets
are covered by (2). The multiplier for the original cost is
$\lambda_g=\lambda/\Delta$. Likewise an input interval $[0,A]$, $A>0$,
reduces to this model by dividing both input and noise width by $A$ and
composing the cost with $x\mapsto Ax$. Translating a centered uniform noise
does not change mutual information.

## 1.1. Precise contribution and attribution

Stapmanns, Eilers, Dias, Kühn and Pfister [1, Section IV.E, p. 4572] leave
the exact capacity-achieving law for strictly convex active costs as a
future-work problem. Their paper already supplies full-support structure,
grid atom locations and an adjacent-output log-ratio relation. Zhang [2]
solves the unrestricted real-input quadratic-power problem using
periodization, Gibbs optimization and cumulative inversion. We use this
methodological background to solve the finite-peak problem in (1).

The new closure is an explicit valid inverse for all finite-column
geometries, all atom masses, the exact budget-capacity parametrization and
the power-cost constant. Section 4 proves the feasibility that a merely
formal output optimization would leave open. The wider locally convex Case III in [1] can include costs outside this
globally convex class; no exact Gibbs formula for that entire class is
asserted. Sections 8--9 instead prove a different exact finite reduction
for continuous finite-piecewise-concave costs, including nonmonotone
costs, resolving the finite-partition reading of Conjecture 1 in the
published paper [1, Section V, p. 4572]. They supply an explicit support
alphabet, a strict information-improving projection, finite certificates,
and certified approximations for every continuous cost above its minimum
budget. The amplitude-only and linear-cost reductions are checks against
known results, not new claims. The comparison is limited to the cited literature and does not establish global priority.

# 2. Finite-column formula and main theorem

Call $t\in(0,d)$ regular if $t+id\ne1$ for every integer $i\ge0$.
The exceptional set is finite. Set

$$
\begin{aligned}
m(t)&=\#\{i\ge0:t+id<1\},\\
b_0(t)&=0,\qquad
b_\ell(t)=\sum_{i=0}^{\ell-1}c'(t+id),\quad 1\le\ell\le m(t),\\
w_{\lambda,\ell}(t)&=\exp[-\lambda d b_\ell(t)],\qquad
Z_\lambda(t)=\sum_{\ell=0}^{m(t)}w_{\lambda,\ell}(t),\\
p_{\lambda,\ell}(t)&=w_{\lambda,\ell}(t)/Z_\lambda(t),\qquad\lambda\ge0.
\end{aligned}                                             \tag{3}
$$

An empty sum is zero. If $m(t)=0$, the only entry is $p_{\lambda,0}=1$.
Define, up to values on a null set,

$$
q_\lambda(t+\ell d)=\frac{p_{\lambda,\ell}(t)}d,
\quad 0\le\ell\le m(t),                                  \tag{4}
$$

and let this density vanish outside $[0,1+d]$. For $0< x<1$ away from the
grid boundaries, write uniquely $x=t+jd$, $0< t< d$, and put

$$
F_\lambda(x)=\sum_{\ell=0}^j p_{\lambda,\ell}(t).           \tag{5}
$$

At internal boundaries use the right limit, and set $F_\lambda(x)=0$
for $x<0$ and $F_\lambda(x)=1$ for $x\ge1$; the value at zero is its
right limit. Finally define

$$
\begin{aligned}
\Phi(\lambda)&=\frac1d\int_0^d\log Z_\lambda(t)\,dt,\\
\mathcal B(\lambda)&=\int_0^d\sum_{\ell=0}^{m(t)}
p_{\lambda,\ell}(t)b_\ell(t)\,dt,\qquad B_0=\mathcal B(0).
\end{aligned}                                             \tag{6}
$$

**Theorem 1 (complete capacity and optimizing law).** Under (1), (5) is a
probability CDF on $[0,1]$ for every finite $\lambda\ge0$. Denote its law by
$\mu_\lambda$. Its channel output is exactly (4), and its cost is
$\mathcal B(\lambda)$. Moreover $0< B_0<1$,
$\mathcal B$ decreases continuously and strictly from $B_0$ to zero, and

$$
\mathcal C_{d,c}(B)=
\begin{cases}
0,&B=0,\\
\lambda B+\Phi(\lambda),&0< B< B_0,
\quad\mathcal B(\lambda)=B,\\
\Phi(0),&B\ge B_0.
\end{cases}                                               \tag{7}
$$

The root in the middle line exists and is unique with $\lambda>0$.
The unique optimal inputs in the three lines are respectively
$\delta_0$, $\mu_\lambda$ and $\mu_0$.
For any feasible input $\mu$ at an active budget,

$$
\mathcal C_{d,c}(B)-I(\mu)
=\lambda\left(B-\int c\,d\mu\right)
 +D(q_\mu\Vert q_\lambda).                               \tag{8}
$$

Here $D$ is relative entropy of densities. Every term in (8) is finite and
nonnegative. The formulas for all atoms are in Proposition 4; the
additional density under $C^2$ regularity is in Proposition 5.

# 3. Reduction and the exact dual identity

**Lemma 2 (column identities and injectivity).** Let $F$ be the CDF of any
admissible $\mu$, and let $q_\mu$ be its output density. For almost every
$y$,

$$
dq_\mu(y)=F(y)-F(y-d).                                    \tag{9}
$$

For almost every regular $t$, the numbers
$p_{\mu,\ell}(t)=dq_\mu(t+\ell d)$, $0\le\ell\le m(t)$, form a
probability vector, and

$$
\begin{aligned}
F(t+jd)&=\sum_{\ell=0}^j p_{\mu,\ell}(t),\quad t+jd<1,\\
I(\mu)&=\frac1d\int_0^d H(p_\mu(t))\,dt,\\
\int c\,d\mu&=\int_0^d\sum_{\ell=0}^{m(t)}
p_{\mu,\ell}(t)b_\ell(t)\,dt.
\end{aligned}                                             \tag{10}
$$

Also, equality of output densities almost everywhere implies equality of
input measures.

*Proof.* Averaging the uniform conditional density over $\mu$ gives (9);
endpoint conventions at atoms affect only a Lebesgue null set. Since
$F(t-d)=0$ and $F(t+m(t)d)=1$ at regular residues, telescoping proves the
probability and cumulative identities. The output is supported on a
bounded interval and bounded above by $1/d$, so its differential entropy
is finite. Conditional entropy is $\log d$. Splitting the output integral
into residue columns gives

$$
h(q_\mu)=-\frac1d\int_0^d\sum_\ell
p_{\mu,\ell}\log(p_{\mu,\ell}/d)\,dt
=\log d+\frac1d\int_0^d H(p_\mu)\,dt.
$$

This proves the mutual-information identity even for singular input laws.
For the cost, the fundamental theorem of calculus and Tonelli's theorem
give $\int c\,d\mu=1-\int_0^1c'(x)F(x)\,dx$. In a column,

$$
\sum_{i=0}^{m-1}c'(t+id)\sum_{\ell=0}^{i}p_{\mu,\ell}
=b_m(t)-\sum_{\ell=0}^{m}p_{\mu,\ell}b_\ell(t).
$$

Integration uses $\int_0^d b_{m(t)}(t)\,dt=\int_0^1c'(x)\,dx=1$,
yielding the last identity in (10). In particular there is no factor
$1/d$ in that cost identity.

To prove injectivity, (9) implies
$F(x)=dq_\mu(x)+F(x-d)$ almost everywhere. Iterating a finite number of
times reaches a negative argument on every bounded interval. Equal
output densities therefore give equal CDFs almost everywhere.
Two right-continuous CDFs equal almost everywhere are equal everywhere:
take decreasing sequences outside the exceptional null set approaching
each point. Thus their measures coincide. $\square$

**Lemma 3 (finite Gibbs identity).** For every $\lambda\ge0$ and every
admissible input,

$$
\Phi(\lambda)-I(\mu)+\lambda\int c\,d\mu
=\frac1d\int_0^dD(p_\mu(t)\Vert p_\lambda(t))\,dt
=D(q_\mu\Vert q_\lambda)\ge0.                            \tag{11}
$$

*Proof.* For a probability vector $a$ and the strictly positive vector
$p_{\lambda,\ell}=e^{-\lambda db_\ell}/Z_\lambda$, expand the definition
of relative entropy to obtain

$$
D(a\Vert p_\lambda)
=-H(a)+\lambda d\sum_\ell a_\ell b_\ell+\log Z_\lambda.
$$

Its nonnegativity follows, for example, from $\log z\le z-1$ applied to
$p_{\lambda,\ell}/a_\ell$ on indices with $a_\ell>0$.
Equality holds exactly when $a=p_\lambda$; equality requires full support
as well as equality in the logarithmic inequality. Integrating and using
(10) proves the first equality in (11). Decomposing the density relative
entropy into the same columns proves the second. For fixed $d,c,\lambda$,
the number of entries and all $b_\ell$ are uniformly bounded, so
$p_{\lambda,\ell}$ has a positive uniform lower bound on its columns.
This also justifies finiteness and all displayed integrals. $\square$

Lemma 3 initially optimizes over column vectors that need not come from
inputs. It is an upper bound until the next section establishes
realizability.

# 4. A globally nonnegative inverse, including all boundaries

## 4.1. Monotonicity inside every cell

Fix $t_1< t_2$ in an interval on which $m(t)$ is constant. Convexity gives
$c'(t_2+id)-c'(t_1+id)\ge0$. Consequently
$b_\ell(t_2)-b_\ell(t_1)$ is nondecreasing in $\ell$, so

$$
\frac{p_{\lambda,\ell}(t_2)}{p_{\lambda,\ell}(t_1)}
=\frac{Z_\lambda(t_1)}{Z_\lambda(t_2)}
 e^{-\lambda d[b_\ell(t_2)-b_\ell(t_1)]}
$$

is nonincreasing in $\ell$. Here is the needed elementary ordering
argument. If positive probability vectors $a,b$ have $b_\ell/a_\ell$
nonincreasing, then $b_k a_\ell\ge a_k b_\ell$ whenever $k\le j<\ell$.
Summing over these pairs and writing
$A_j=\sum_{k\le j}a_k$, $B_j=\sum_{k\le j}b_k$ gives
$B_j(1-A_j)\ge A_j(1-B_j)$, hence $B_j\ge A_j$.
Thus (5) is nondecreasing within each cell. It is continuous there because
$c'$ is continuous. Only the grids $x=jd$ and $x=1-jd$ can have jumps.

## 4.2. Explicit jumps

Write $n=\lfloor1/d\rfloor$ and $r=1-nd$, so $0\le r< d$.

**Proposition 4 (all finite-multiplier atom masses).** If $0< r< d$, the
atoms are exactly the two disjoint grids $jd$ and $r+jd$,
$j=0,\ldots,n$. Define

$$
\begin{gathered}
u_\ell=\exp\!\left[-\lambda d\sum_{i=1}^{\ell}c'(id)\right],
\quad 0\le\ell\le n,\qquad U=\sum_{\ell=0}^n u_\ell,\\
a=e^{-\lambda d c'(0)},\qquad S_j=\sum_{\ell=0}^{j-1}u_\ell.
\end{gathered}
$$

The mass at $jd$ is

$$
\mu_\lambda\{jd\}=\frac{U-S_j}{U(1+aU)}.                  \tag{12}
$$

For the other grid define

$$
\begin{gathered}
v_\ell=\exp\!\left[-\lambda d\sum_{i=0}^{\ell-1}c'(r+id)\right],
\quad 0\le\ell\le n+1,\\
V=\sum_{\ell=0}^{n+1}v_\ell,\qquad v=v_{n+1},
\qquad T_j=\sum_{\ell=0}^jv_\ell.
\end{gathered}
$$

The mass at $r+jd$ is

$$
\mu_\lambda\{r+jd\}=\frac{T_jv}{V(V-v)}.                 \tag{13}
$$

If $r=0$, then $d=1/n$ with $n\ge1$. Define $u_\ell,U,a,S_j$ as above,
and $v=u_n$, $R=1+a(U-v)$. The atoms are exactly $jd$, $0\le j\le n$,
with masses

$$
\mu_\lambda\{jd\}=\frac{U-S_j+aS_jv}{UR}.                \tag{14}
$$

All masses in (12)--(14) are strictly positive at finite $\lambda$.

*Proof.* In the noninteger case $m=n+1$ on $(0,r)$ and $m=n$ on $(r,d)$.
On wrapping a residue from $d-$ to $0+$, the unnormalized weight vector
changes from $(u_0,\ldots,u_n)$ to $(1,au_0,\ldots,au_n)$.
At $x=jd$, the left and right CDF values are

$$
\frac{S_j}{U},\qquad \frac{1+aS_j}{1+aU}.
$$

Subtracting gives (12). For $j=0$ the first expression is zero, as
required at the left endpoint. At the residue $r$, the final weight is
deleted; the left and right CDF values at $x=r+jd$ are
$T_j/V$ and $T_j/(V-v)$. Their difference is (13). At $j=n$,
$T_n=V-v$, so the right CDF is one. Positivity is immediate since
$U-S_j>0$, $T_j>0$ and $v>0$. This argument also includes $d>1$,
where $n=0$ and $r=1$.

At a reciprocal-integer width, both columns have $n+1$ entries. The
left vector is $(u_0,\ldots,u_n)$ and the right vector is
$(1,au_0,\ldots,au_{n-1})$: a terminal weight is deleted and an initial
one is added. The two CDF limits are $S_j/U$ and $(1+aS_j)/R$.
Subtracting gives (14). The numerator is positive. At zero this gives
$1/R$; at one it gives $v/U$, because $S_n=U-v$. Thus both endpoint
conventions also hold. Continuity inside cells excludes any other atoms.
$\square$

## 4.3. Completion of realizability

Within-cell monotonicity and Proposition 4 make (5), with its specified
boundary values, a globally nondecreasing right-continuous function
with limits zero and one. It therefore defines a probability measure.
For a regular residue, subtract consecutive partial sums in (5).
The first difference uses the zero CDF below the support, and the last
uses the value one above it. These differences are exactly
$p_{\lambda,\ell}(t)$ for $0\le\ell\le m(t)$. Hence (9) is precisely
(4) almost everywhere. This proves that the relaxed Gibbs output is
attainable by an actual input measure, with no unproved deconvolution
positivity assumption.

# 5. Budget inversion, optimality and endpoints

For fixed $d$ there are at most $n+2$ entries in each column, and $c'$ is
bounded. Finite-sum differentiation and bounded domination give

$$
\Phi'(\lambda)=-\mathcal B(\lambda),\qquad
\mathcal B'(\lambda)=-d\int_0^d
\operatorname{Var}_{p_\lambda(t)}(b_\ell(t))\,dt<0.         \tag{15}
$$

The strict inequality holds because on $(0,\min(d,1))$ there are entries
$b_0=0$ and $b_1=c'(t)>0$, both with positive weights. These functions
are continuously differentiable in every finite multiplier, including a
right derivative at zero. At zero, the constructed measure has positive
atoms at both endpoints; since $0\le c\le1$, this gives $0< B_0<1$.
For regular $t>0$, every nonzero-index $b_\ell(t)$ is positive, so its
weight tends to zero as $\lambda\to\infty$. Bounded domination yields
$\mathcal B(\lambda)\to0$. The intermediate value theorem and (15)
prove the unique-root assertion.

If $0< B< B_0$, choose this root. The constructed input has cost exactly
$B$, and equality in (11) gives (7). Subtracting its equality from (11)
for any feasible input gives (8). Equality requires the same output
density and therefore, by Lemma 2, the same input law. For $B\ge B_0$,
take $\lambda=0$ in (11); $\mu_0$ is feasible and attains the bound,
with the same uniqueness argument. If $B=0$, nonnegativity and strict
increase of $c$ force $X=0$ almost surely. This proves Theorem 1.

For completeness, $\mu_\lambda$ converges weakly to $\delta_0$:
for each $0<\varepsilon\le1$,
$\mu_\lambda([\varepsilon,1])\le\mathcal B(\lambda)/c(\varepsilon)
\to0$. This is not convergence of the masses at zero. When $c'(0)=0$,
(12) or (14) gives $\mu_\lambda\{0\}\to1/2$, because every $u_\ell$
with $\ell\ge1$ tends to zero. If $c'(0)>0$, that atom tends to one.
Both facts are compatible with weak convergence: remaining mass can
concentrate at arbitrarily small positive inputs.

On the active budget interval the curve is differentiable twice and

$$
\mathcal C_{d,c}'(B)=\lambda(B),\qquad
\mathcal C_{d,c}''(B)=1/\mathcal B'(\lambda(B))<0.           \tag{16}
$$

Indeed the inverse function theorem applies to (15), and differentiation
of $\lambda B+\Phi(\lambda)$ cancels the multiplier derivative through
$\Phi'=-B$. Thus the active part is strictly concave and the inactive
part is constant. Equation (7) is an exact expression through finite
sums, integrals and a unique scalar root; it need not be an elementary
closed-form function of $B$.

# 6. Measure structure and illustrative exact reductions

**Proposition 5 (regularity and density).** Under the additional assumption
$c\in C^2([0,1])$, the input consists of the atoms in Proposition 4 and
an absolutely continuous part. Inside a cell, with $x=t+jd$, its density is

$$
f_\lambda(t+jd)=\lambda d
\sum_{k\le j<\ell}p_{\lambda,k}(t)p_{\lambda,\ell}(t)
\sum_{i=k}^{\ell-1}c''(t+id).                              \tag{17}
$$

Under (1) alone the law may have a singular continuous part; (5) and the
atom formulas remain valid. If $c$ is strictly convex and $\lambda>0$,
the support is all of $[0,1]$.

*Proof.* Write $A=\sum_{k\le j}p_k$ and differentiate finite sums:
$p_k'=-\lambda d p_k(b_k'-\sum_\ell p_\ell b_\ell')$.
The contributions with both indices at most $j$ cancel in pairs, leaving

$$
A'=\lambda d\sum_{k\le j<\ell}p_kp_\ell(b_\ell'-b_k').
$$

Since $b_\ell'-b_k'=\sum_{i=k}^{\ell-1}c''(t+id)$, this is (17),
which is nonnegative. On each closed one-sided cell, the derivative is
bounded and continuous; there are only finitely many cells. Thus the CDF
is absolutely continuous on them, and the only remaining measure is
the listed finite set of jumps. At $\lambda=0$, or for $c(x)=x$, (17)
vanishes. A nonaffine $C^2$ convex cost has $c''>0$ somewhere; continuity
and the term $k=j,\ell=j+1$ show that the continuous component then has
positive mass for $\lambda>0$.

For strictly convex differentiable $c$, its nondecreasing derivative
cannot have equal values at two distinct points: that would make it
constant between them and $c$ affine there. Consequently every ordering
comparison in Section 4.1 across a nontrivial CDF split is strict when
$t_1< t_2$ and $\lambda>0$. Every open cell therefore has strictly
increasing CDF, and the finitely many boundaries do not remove any
interval from the support. No absolute continuity conclusion follows
from this argument under only $C^1$. $\square$

## 6.1. Why the $C^1$ qualification is necessary

Let $K$ be the standard Cantor distribution function on $[0,1]$, and set
$c(x)=2\int_0^xK(t)\,dt$. Symmetry $K(1-t)=1-K(t)$ gives $c(1)=1$.
Since $K$ is continuous and nondecreasing, $c$ is $C^1$ and convex.
Also $K(t)>0$ for $t>0$, so $c$ is strictly increasing. For $d\ge1$
and $\lambda>0$, (5) becomes a smooth increasing function of $K(x)$,
as displayed next. Its interior increase is positive but it is locally
constant off the Cantor set. This gives a nonzero singular continuous
part, together with the endpoint atoms. Thus a universal assertion of
an ordinary interior density at $C^1$ regularity would be false.

## 6.2. Width at least the input interval

For $d\ge1$, the columns on $(0,1)$ have two entries and those on
$(1,d)$, if present, have one. Hence

$$
\begin{aligned}
F_\lambda(x)&=\frac1{1+e^{-\lambda d c'(x)}},\quad 0< x<1,\\
\mathcal B(\lambda)&=\int_0^1\frac{c'(t)}{1+e^{\lambda d c'(t)}}\,dt,\\
\Phi(\lambda)&=\frac1d\int_0^1\log(1+e^{-\lambda d c'(t)})\,dt.
\end{aligned}                                             \tag{18}
$$

For $C^2$ cost the interior density is
$\lambda d c''(x)F_\lambda(x)(1-F_\lambda(x))$.
For $c(x)=x$, the optimum at $0\le B\le1/2$ is
$(1-B)\delta_0+B\delta_1$, with capacity $h_2(B)/d$;
for $B\ge1/2$ the capacity is $(\log2)/d$ and the input has equal endpoint
masses. These follow directly from (18) and include the limiting
zero-budget law.

The convexity assumption has a precise role in this reduction. For any
$C^1$ strictly increasing cost, convex or not, the Gibbs candidate in
(18) is a valid CDF at a fixed $\lambda>0$ if and only if $c'$ is
nondecreasing, equivalently $c$ is convex. The logistic function is
strictly increasing, so this equivalence follows without approximation.
For example, $c(x)=2x-x^2$ has a decreasing candidate CDF and the same
relaxation is not attainable. This is a boundary of this method, not an
assertion that the nonconvex channel problem has no optimizer.

## 6.3. Zero multiplier and resonance checks

When $d=1/n$, $\lambda=0$ gives uniform columns with $n+1$ entries.
Equations (5) and (14) yield the uniform input on
$\{0,d,\ldots,1\}$ and capacity $\log(n+1)$.
For $0< r< d$ the two column lengths instead give

$$
\Phi(0)=\rho\log(n+2)+(1-\rho)\log(n+1),\qquad
\rho=1/d-n=r/d.                                          \tag{19}
$$

These are the classical amplitude-only capacities reported in [1].
The exact linear-cost case in the final version of [1] also retains
positive masses at all applicable grid points for every positive active
budget. Equations (12)--(14) agree with it; we claim no correction of
that published linear boundary.

# 7. Sharp small-budget law for power costs

**Theorem 6 (power-cost constant).** Let $c(x)=x^\alpha$ with $\alpha>1$,
and keep $d>0$ fixed. Define

$$
\beta=\frac1{\alpha-1},\qquad p=\beta+1=\frac\alpha{\alpha-1},
\qquad J_\beta=\int_0^\infty\frac{u^\beta}{1+e^u}\,du.
$$

Then

$$
\mathcal C_{d,x^\alpha}(B)
\sim\frac{(pJ_\beta)^{1/p}}d\,B^{1/\alpha},
\qquad B\downarrow0.                                    \tag{20}
$$

In particular,

$$
\mathcal C_{d,x^2}(B)\sim\frac\pi{d\sqrt6}\sqrt B.          \tag{21}
$$

*Proof.* Put $L=\lambda d$. Choose $0<\varepsilon<\min(d,1)$, also
$\varepsilon< r$ when $r>0$. The index bound $m(t)$ is constant on
$(0,\varepsilon)$ and satisfies $m(t)\ge1$, so the column has at least
two entries. Its first two weights are
$1$ and $e^{-L\alpha t^{\alpha-1}}$. If further weights exist, each
of their costs includes $c'(t+d)\ge\alpha d^{\alpha-1}>0$.
There are finitely many such weights and all $b_\ell$ are uniformly
bounded. Their total contribution to $Z$, to $\log Z$ and to the
normalized cost is therefore $O(e^{-\eta L})$ uniformly on this
interval, for some $\eta>0$. To see the last two assertions explicitly,
the first-two-weight denominator is at least one, $\log$ is Lipschitz
on $[1,\infty)$, and the difference of the two normalized cost ratios
is bounded by a constant times the omitted weight sum.

On $(\varepsilon,d)$, any column with $m\ge1$ has
$b_\ell\ge\alpha\varepsilon^{\alpha-1}$ for every $\ell\ge1$.
All nonzero-index contributions to both integrals in (6) are then
uniformly exponentially small. Columns with $m=0$ contribute zero
exactly. Thus, after decreasing $\eta$ if needed,

$$
\begin{aligned}
\mathcal B(\lambda)
&=\int_0^\varepsilon\frac{\alpha t^{\alpha-1}}
 {1+e^{L\alpha t^{\alpha-1}}}\,dt+O(e^{-\eta L}),\\
\Phi(\lambda)
&=\frac1d\int_0^\varepsilon
 \log(1+e^{-L\alpha t^{\alpha-1}})\,dt+O(e^{-\eta L}).
\end{aligned}                                             \tag{22}
$$

Substitute $u=L\alpha t^{\alpha-1}$, so
$dt=\beta(L\alpha)^{-\beta}u^{\beta-1}\,du$.
The transformed upper limit tends to infinity. The integrands are
integrable at zero since $\beta>0$, and have exponentially decreasing
tails. Monotone convergence of the truncated integrals gives

$$
\mathcal B(\lambda)\sim
\beta\alpha^{-\beta}J_\beta L^{-p}.                       \tag{23}
$$

For the other integral, integration by parts has zero boundary terms:
$u^\beta\log(1+e^{-u})$ vanishes at zero and infinity. Hence

$$
\int_0^\infty u^{\beta-1}\log(1+e^{-u})\,du=J_\beta/\beta,
$$

and

$$
\Phi(\lambda)\sim
\frac{\alpha^{-\beta}J_\beta}{d}L^{-\beta}.                \tag{24}
$$

Let $K=\beta\alpha^{-\beta}J_\beta>0$. For the root corresponding to
$B\downarrow0$, strict inversion gives $L\to\infty$ and
$L\sim(K/B)^{1/p}$. Combining (7), (23) and (24) yields

$$
\mathcal C_{d,x^\alpha}(B)
\sim\frac{p\alpha^{-\beta}J_\beta}{d}
 \left(\frac{B}{\beta\alpha^{-\beta}J_\beta}\right)^{\beta/p}.
$$

Since $\beta/p=1/\alpha$ and $\alpha\beta=p$, the coefficient
simplifies to $(pJ_\beta)^{1/p}/d$, proving (20).
For $\alpha=2$, expand
$1/(1+e^u)=\sum_{k\ge1}(-1)^{k-1}e^{-ku}$ for $u>0$.
The integrals of the absolute terms after multiplying by $u$ sum to
$\sum_{k\ge1}1/k^2<\infty$, so termwise integration is justified.
It gives $J_1=\sum_{k\ge1}(-1)^{k-1}/k^2=\pi^2/12$, using the
classical Basel identity. Equation (21) follows. All estimates above
hold for each fixed $d$, including reciprocal integers; they do not
claim uniformity in a simultaneous $d\to0$ limit. $\square$


# 8. Exact finite signaling beyond globally concave costs

## 8.1. Statement with the exact cost hypothesis

Let $A,d>0$, let $U\sim\operatorname{Unif}[0,d]$, and allow every Borel
probability law $\mu$ on $[0,A]$ as the law of an independent input $X$.
Write $I(\mu)=I(X;X+U)$, in nats. This quantity is always finite:
the output has compact support and a density bounded by $1/d$.

A finite set $G\subset[0,A]$ is called **translation closed** here if it
contains $0,A$ and

$$
g\in G,\quad g+kd\in[0,A],\quad k\in\mathbb Z
\quad\Longrightarrow\quad g+kd\in G.
\tag{R1}
$$

Write its distinct nodes in increasing order as
$0=g_0< g_1<\cdots< g_{N-1}=A$. For a continuous real cost $c$, let
$L_Gc$ be the continuous function that agrees with $c$ at every node
and is affine on each interval $[g_j,g_{j+1}]$.

**Theorem A (exact grid reduction and all optimizers).** If

$$
c(x)\ge L_Gc(x)\qquad(0\le x\le A),
\tag{R2}
$$

then, for every feasible budget $B$, the capacity problem

$$
C(B)=\sup_{\mu:\int c\,d\mu\le B}I(\mu)
\tag{R3}
$$

has a unique optimizing input. It is supported on the finite set $G$.
The problem is exactly a finite-dimensional strictly concave maximization
over masses at those nodes, with no discretization error.

For **every** input law there is an explicit projection $\Pi_G\mu$ onto
$G$ with

$$
\int c\,d(\Pi_G\mu)\le\int c\,d\mu,
\qquad I(\Pi_G\mu)\ge I(\mu).
\tag{R4}
$$

The information inequality is strict unless $\mu(G)=1$. The cost
inequality in (R4) holds for every input law **if and only if** (R2) holds.
Thus (R2), rather than differentiability, monotonicity or concavity by
itself, is the precise cost condition for this fixed projection.

### Finite piecewise concavity

Suppose $c$ is continuous and concave on each of the finitely many
intervals of a partition

$$
0=a_0< a_1<\cdots< a_K=A.
$$

No monotonicity is required. Then use

$$
G=\{a_i+kd:0\le i\le K,\ k\in\mathbb Z\}\cap[0,A].
\tag{R5}
$$

Every adjacent grid interval lies inside one concavity interval, so its
chord is below $c$; hence (R2) holds. Each arithmetic progression in
(R5) contributes at most $\lfloor A/d\rfloor+1$ points, giving

$$
N\le(K+1)(\lfloor A/d\rfloor+1).
\tag{R6}
$$

Coincident residue classes and coincident nodes are identified. In
particular, if $d\ge A$, then $G=\{a_0,\ldots,a_K\}$, and
$N=K+1$. No reciprocal-integer or breakpoint resonance is excluded.

## 8.2. The explicit projection and exact cost criterion

For a grid point, set $\Pi_G\delta_{g_j}=\delta_{g_j}$. For
$g_j< x< g_{j+1}$, put

$$
\Pi_G\delta_x
=\frac{g_{j+1}-x}{g_{j+1}-g_j}\delta_{g_j}
 +\frac{x-g_j}{g_{j+1}-g_j}\delta_{g_{j+1}}.
\tag{R7}
$$

Integrate this Markov kernel against $\mu$. It preserves total mass and
the conditional first moment of every rounded point. Linearity gives the
identity

$$
\int c\,d(\Pi_G\mu)-\int c\,d\mu
=\int(L_Gc-c)\,d\mu.
\tag{R8}
$$

Consequently (R2) implies the desired inequality. Conversely, testing the
inequality on each Dirac law $\delta_x$ proves (R2). This converse
concerns universal **cost nonincrease of this projection**; it does not
claim that (R2) is necessary for every possible cost to have a discrete
optimizer.

Let $F$ be the CDF of $\mu$, extended by zero below zero and one at
and above $A$, and let $\widehat F$ be the CDF of $\Pi_G\mu$.
For $a,b$ consecutive nodes and $a< x< b$, Tonelli's theorem gives

$$
\widehat F(x)
=\mu([0,a])+\int_{(a,b)}\frac{b-z}{b-a}\,d\mu(z)
=\frac1{b-a}\int_a^b F(s)\,ds.
\tag{R9}
$$

The endpoints cause no ambiguity: an atom at $a$ contributes its full
mass, while an atom at $b$ contributes zero to this open-cell formula.

## 8.3. Synchronized residue cells and the exact information gain

Form the distinct residues modulo $d$ of all nodes of $G$, add zero
and $d$, and order them as

$$
0=r_0< r_1<\cdots< r_s=d.
$$

Take any residue cell $J=(r_{h-1},r_h)$. Its length is denoted
$\ell_J>0$. The number

$$
m_J=\#\{j\ge0:t+jd< A\}
$$

is constant for $t\in J$: the residue of $A$ is already a boundary.
For $j=0,\ldots,m_J-1$, the interval $J+jd$ is exactly an adjacent
grid interval inside $(0,A)$. Conversely every adjacent grid interval
occurs this way. To check the first assertion, its endpoints are translates
of grid nodes and lie in $[0,A]$, so (R1) places them in $G$; no grid
node can lie in its interior, because its residue would split $J$.
The presence of the residues of $0$ and $A$ handles the support
endpoints. If $m_J=0$, there are no input intervals in that cell.

For a.e. $t\in J$, define

$$
p_{\mu,j}(t)=F(t+jd)-F(t+(j-1)d),
\qquad 0\le j\le m_J.
\tag{R10}
$$

These are a probability vector. The first CDF below the support is zero,
the last CDF above it is one, and the differences telescope. Their output
interpretation is
$p_{\mu,j}(t)=d\,q_\mu(t+jd)$, up to the usual null set of endpoint
conventions. Let

$$
\overline p_J=\frac1{\ell_J}\int_Jp_\mu(t)\,dt.
\tag{R11}
$$

Equation (R9), applied to every translated input interval with the **same**
residue cell, shows

$$
p_{\Pi_G\mu}(t)=\overline p_J
\quad\text{for a.e. }t\in J.
\tag{R12}
$$

This is the essential alignment step. Arbitrary independent input-cell
rounding without a translation-closed grid would not justify (R12).

The original finite-column entropy identity is

$$
I(\mu)=\frac1d\sum_J\int_J H(p_\mu(t))\,dt,
\qquad H(p)=-\sum_jp_j\log p_j,
\tag{R13}
$$

with $0\log0=0$. Expanding finite relative entropy proves the exact
identity

$$
\boxed{
I(\Pi_G\mu)-I(\mu)
=\frac1d\sum_J\int_J
D(p_\mu(t)\Vert\overline p_J)\,dt\ge0.
}
\tag{R14}
$$

If a component of $\overline p_J$ vanishes, the corresponding
nonnegative component of $p_\mu(t)$ vanishes a.e. on $J$; the relative
entropy formula is therefore well defined a.e. Its integral is finite,
as also follows directly from the entropy difference of finite probability
vectors. No positive-density assumption on the original input is needed.

Equality holds in (R14) exactly when
$p_\mu(t)=\overline p_J$ for a.e. $t$ on every $J$. Cumulatively
summing (R10) then makes $F$ constant a.e. on each adjacent grid interval.
A monotone CDF constant a.e. on $(a,b)$ cannot assign positive mass to
$(a,b)$: otherwise there would be two positive-length subintervals with
different CDF values. Thus equality implies $\mu(G)=1$. Conversely a
law supported on $G$ is fixed by (R7), so equality holds.

This proves (R4), strictness, and all of Theorem A except existence and
uniqueness, which follow from the exact finite program below.

## 8.4. The finite channel and exact capacity program

Order the distinct output endpoints in
$E=G\cup(G+d)$ as

$$
0=e_0< e_1<\cdots< e_M=A+d.
$$

For $1\le h\le M$, write $L_h=e_h-e_{h-1}>0$ and

$$
R_{hi}=\mathbf 1\{(e_{h-1},e_h)\subset(g_i,g_i+d)\},
\qquad W_{hi}=\frac{L_h}{d}R_{hi}.
\tag{R15}
$$

Using open rather than closed intervals only changes endpoints of
Lebesgue measure zero. Every column of $W$ sums to one. Every row is
reachable, because (R1) and the two support endpoints force consecutive
grid gaps to be at most $d$; hence the translated intervals cover
$[0,A+d]$. For a mass vector $p\in\Delta_N$, define

$$
y_h(p)=\sum_iR_{hi}p_i,
\qquad Q_h(p)=(Wp)_h=\frac{L_h}{d}y_h(p).
$$

Conditional on output bin $h$, the continuous output is uniform in that
bin independently of the input node. Therefore binning is an exact
sufficient statistic, and the continuous-channel mutual information is
the finite-channel mutual information

$$
\begin{aligned}
f(p)
&=H(Wp)-\sum_i p_iH(W_{\cdot i})\\
&=-\sum_{h=1}^{M}\frac{L_h}{d}\,y_h(p)\log y_h(p).
\end{aligned}
\tag{R16}
$$

The cancellation of $\log(L_h/d)$ in the first line proves the second.
For $c_i=c(g_i)$, the exact answer is

$$
\boxed{C(B)=\max\{f(p):p\in\Delta_N,\ \sum_i c_i p_i\le B\}.}
\tag{R17}
$$

This is a finite strictly concave program, not an elementary closed-form
formula for all node masses. Its data are the actual grid coordinates,
noise width and finitely many cost values. Two costs satisfying (R2) for
the same $G$ and agreeing on $G$ have exactly the same capacity curve
and optimal input at every common budget.

### Feasibility, existence and uniqueness

Let $c_{\min}=\min_i c_i$. By (R2), the minimum of $c$ over the whole
input interval is exactly $c_{\min}$. Budgets below it are infeasible;
they must not be assigned capacity zero by convention. For $B\ge c_{\min}$,
the feasible simplex slice in (R17) is nonempty and compact, and $f$ is
continuous, so the maximum exists.

The matrix $W$ is injective on signed mass vectors. One proof is the
finite-measure injectivity of convolution with the uniform density:
if two output step functions agree, their CDF difference $D$ satisfies
$D(x)-D(x-d)=0$ a.e.; finite backward iteration reaches a negative
argument and yields $D=0$ a.e.; right continuity yields identical
measures. For signed vectors, the same recursion applies without a
probability normalization. Equivalently, take the leftmost nonzero
coefficient in a signed linear combination of translated uniform kernels;
immediately to its right and before the next node or its own right end,
all earlier coefficients vanish and later kernels have not started, so
the output cannot vanish there.

Thus distinct $p$ have distinct $Wp$. Entropy is strictly concave on
probability vectors, and the second term of the first line of (R16) is
linear, so $f$ is strictly concave. It has exactly one maximizer on
each nonempty feasible slice. Any continuum optimizer outside $G$ would
be strictly improved by (R14), so this proves uniqueness for the original
problem, not only for the finite program.

## 8.5. Interior budgets: exact finite certificates and continuous-domain KKT

Fix $B>c_{\min}$ and let $p^*$ be the unique optimum. There exists a
full-support mass vector of cost strictly below $B$: mix a minimum-cost
node with a sufficiently small amount of the uniform law on all nodes.
If $(Wp^*)_h=0$ for a row $h$, mixing this strictly feasible vector
into $p^*$ gives an entropy increase of positive order
$\varepsilon\log(1/\varepsilon)$, while all contributions on positive
rows and the conditional-entropy term vary by $O(\varepsilon)$. This
would improve the objective while preserving feasibility. Consequently

$$
Q_h^*=(Wp^*)_h>0\quad\text{for every output bin }h.
\tag{R18}
$$

Finite multipliers $\lambda\ge0$, $\nu\in\mathbb R$ exist with

$$
\begin{split}
D(W_{\cdot i}\Vert Q^*)-\lambda c_i&\le\nu&&\text{for every }i,\\
D(W_{\cdot i}\Vert Q^*)-\lambda c_i&=\nu&&\text{if }p_i^*>0,\\
\lambda\left(B-\sum_i c_i p_i^*\right)&=0.
\end{split}
\tag{R19}
$$

Their value satisfies $\nu=C(B)-\lambda B$. One justification of finite
$\lambda$ uses a finite supergradient of the concave capacity function
at the interior budget $B$; beyond the unconstrained threshold use
$\lambda=0$. Then $p^*$ maximizes $f(p)-\lambda\sum_i c_i p_i$
on the simplex. At its positive output, the derivative in coordinate
$i$ is $D(W_{\cdot i}\Vert Q^*)-1-\lambda c_i$. The directional
derivatives towards the simplex vertices give (R19), and averaging with
$p^*$ gives the equality value. This argument does not require positive
input mass at every grid node.

Conversely, every feasible vector with positive output and a certificate
(R19) is the unique optimum: for any other feasible $p$,

$$
f(p)=\sum_i p_iD(W_{\cdot i}\Vert Q^*)-D(Wp\Vert Q^*)
\le\nu+\lambda B=C(B).
\tag{R20}
$$

### Why finitely many node inequalities certify every input point

Let $q^*$ be the continuous output density of $p^*$. It is positive
and constant on each output bin. Let $W_x$ denote the uniform density
on $[x,x+d]$, and set

$$
k(x)=D(W_x\Vert q^*)
=-\frac1d\int_x^{x+d}\log(dq^*(y))\,dy.
\tag{R21}
$$

This continuous function is affine on each adjacent grid interval. Indeed,
on such an interval both $x$ and $x+d$ stay within fixed output
bins: otherwise an interior output endpoint would, by translation closure,
create an interior grid node. Differentiating the sliding integral a.e.
there gives a constant derivative. Therefore $k=L_Gk$.

Combining (R2), $\lambda\ge0$, and (R19) proves

$$
k(x)-\lambda c(x)
\le L_G(k-\lambda c)(x)\le\nu
\qquad(0\le x\le A).
\tag{R22}
$$

This is an exact continuum KKT certificate obtained from finitely many
node inequalities. In particular it does not replace the original
arbitrary Borel input domain by an unproved finite-support ansatz.

For any continuum-feasible $\mu$, define the nonnegative slack
$s(x)=\nu+\lambda c(x)-k(x)$. The relative-entropy decomposition gives

$$
C(B)-I(\mu)
=\lambda\left(B-\int c\,d\mu\right)
 +D(q_\mu\Vert q^*)+\int s\,d\mu.
\tag{R23}
$$

All terms are finite for $B>c_{\min}$, because $q^*$ has a positive
minimum on the finitely many output bins and $c$ is continuous.
The identity includes inactive budgets with $\lambda=0$.

## 8.6. Minimum budget and inactive budgets

At $B=c_{\min}$, use

$$
S_{\min}=\{i:c_i=c_{\min}\}.
$$

The exact finite problem is the unconstrained capacity of the restricted
input alphabet $S_{\min}$. Delete output rows unreachable from this
alphabet. On the remaining finite channel the unique optimum has positive
output, and the ordinary radius/KKT certificate with no cost multiplier
applies. This solves the boundary even if the continuum minimum-cost set
contains intervals. The atomization theorem still forces the optimizer
to be supported on the minimum-cost grid nodes.

One must **not** claim that the original full-alphabet problem always has
a finite multiplier $\lambda$ at this endpoint. For example, if there
is a unique cheapest node and an additional node with a positive cost
gap, arbitrarily small mass on the latter often yields information of
order $\varepsilon\log(1/\varepsilon)$, which beats any fixed linear
cost penalty near zero. The correct full-alphabet multiplier can therefore
diverge. Restriction to $S_{\min}$ is the exact boundary construction.

Let $p^{\rm amp}$ be the unique unconstrained optimum and put
$B_0=\sum_i c_i p_i^{\rm amp}$. For $B\ge B_0$, it is feasible and
remains the unique optimum. For $c_{\min}< B< B_0$, the optimal cost is
exactly $B$: if slack remained, a small mixture with
$p^{\rm amp}$ would be feasible and strictly improve the information.
The active interval can be empty if $B_0=c_{\min}$.

The capacity is strictly concave between distinct budgets in
$[c_{\min},B_0]$ when $B_0>c_{\min}$. The unique optimizers have
different exact costs, so they differ; strict concavity of $f$ then
strictly improves their mixture relative to the chord of their values.
No claim of globally unique multipliers, a unique scalar inversion,
or differentiability at every budget is made for arbitrary nonmonotone
costs. Those stronger regularity assertions need additional hypotheses.

## 8.7. Finite upper and lower bounds that can actually be verified

For any feasible mass vector $p$, any $\lambda\ge0$, and any strictly
positive probability vector $Q$ on the output bins, define

$$
\begin{aligned}
L(p)&=f(p),\\
U(\lambda,Q)&=\lambda B+
\max_i\{D(W_{\cdot i}\Vert Q)-\lambda c_i\}.
\end{aligned}
\tag{R24}
$$

Then

$$
L(p)\le C(B)\le U(\lambda,Q).
\tag{R25}
$$

The bounds apply to the original continuum-input channel because of exact
atomization. If $v=\max_i\{D(W_{\cdot i}\Vert Q)-\lambda c_i\}$,
the finite gap decomposes exactly as

$$
U-f(p)=D(Wp\Vert Q)+\lambda(B-c\cdot p)
 +\sum_i p_i\{v-D(W_{\cdot i}\Vert Q)+\lambda c_i\}.
\tag{R26}
$$

Every displayed term is nonnegative. With $B>c_{\min}$, the optimizer
and its certificate make this gap zero. Equivalently,

$$
C(B)=\min_{\lambda\ge0,\ Q\in\Delta_M,\ Q_h>0}
\left[\lambda B+\max_i\{D(W_{\cdot i}\Vert Q)-\lambda c_i\}\right]
\tag{R27}
$$

for $B>c_{\min}$. At $B=c_{\min}$, apply the same zero-cost radius
formula to the restricted alphabet and its reachable output rows;
do not assert full-alphabet attainment in (R27).

Formula (R25) supplies a concrete numerical stopping certificate. Exact
rational grid/cost data and rigorous enclosures of the logarithms give
rigorous enclosures of both bounds. For arbitrary unspecified real
breakpoints and noncomputable continuous costs, (R17) is an exact
mathematical finite reduction, not an unconditional finite-time algorithm
claim. Any implementation must state its representation and tolerance
assumptions. Mere floating-point solver convergence is not a rigorous
certificate.

## 8.8. The number of concavity pieces cannot be ignored

The $K+1$ support bound when $d\ge A$ is attained. Take a continuous
piecewise affine cost on the given $K$-piece partition, with strictly
increasing positive slopes

$$
0< s_1< s_2<\cdots< s_K.
$$

Each affine piece is both concave and convex, so this is in the present
piecewise-concave class. Fix a finite $\lambda>0$. The optimal CDF
on the interior of piece $j$ is

$$
F(x)=\sigma(\lambda d s_j),
\qquad \sigma(z)=\frac1{1+e^{-z}}.
\tag{R28}
$$

This follows either by the two-entry finite-column Gibbs identity or by
maximizing the binary entropy integrand with its linear cost term. The
resulting CDF is nondecreasing, so it is feasible and attains the dual
bound. Its atom masses are

$$
\begin{aligned}
p_0&=\sigma(\lambda d s_1)>0,\\
p_j&=\sigma(\lambda d s_{j+1})-\sigma(\lambda d s_j)>0
\quad(1\le j< K),\\
p_K&=1-\sigma(\lambda d s_K)>0.
\end{aligned}
\tag{R29}
$$

Its budget is its own exact expected cost. Positive slopes and finite
positive multiplier place this budget strictly between the minimum and
the unconstrained threshold; an affine normalization of the cost does not
change the argument. Strict concavity proves that this optimizer is
unique. It uses all $K+1$ breakpoints. Thus even in the simple regime
$d\ge A$, no uniform support bound independent of the number of
concavity pieces can hold. This establishes sharpness of the exact
$K+1$ bound in that regime, not sharpness of the general product bound
(R6) for every $d< A$.


# 9. Transfer, stability, and certified approximation

## 9.1. Several costs and preserved affine resources

Let $c_1,\ldots,c_r$ be continuous real functions and let a common finite
translation-closed grid $G$ satisfy $c_j\ge L_Gc_j$ for every $j$.
For arbitrary real budgets $B_1,\ldots,B_r$, define

$$
\mathcal P(B)=\{\mu\in\mathcal P([0,A]):\int c_j\,d\mu\le B_j
\text{ for every }j\}.
\tag{T1}
$$

If this set is nonempty, the same projection $\Pi_G$ maps it into the
finite simplex polytope

$$
P_G(B)=\{p\in\Delta_{|G|}:\sum_i c_j(g_i)p_i\le B_j
\text{ for every }j\}.
\tag{T2}
$$

The two information suprema agree, and both have the same unique maximizing
measure. Existence follows from compactness of $P_G(B)$, and uniqueness
from strict concavity and the strict projection improvement (R14).
Infeasibility also agrees, since one direction is inclusion and the other
is projection. Every affine moment is exactly preserved by (R7).
Consequently any finite number of affine equalities or inequalities can be
imposed at the same time. This assertion does not require a strictly
feasible point or finite Lagrange multipliers at a boundary of the budget
polytope.

For finitely piecewise-concave costs, use the union of all their partition
endpoints before taking translation closure. If that union has $q$
distinct points, then $|G|\le q(\lfloor A/d\rfloor+1)$.
The proof is (R8), applied separately to each cost, followed by (R14).

## 9.2. Finite step-noise transfer

Let $a_0,\ldots,a_L\ge0$, $\sum a_k=1$, with $a_0>0$, and let

$$
N=dK+U,\qquad \Pr(K=k)=a_k,\qquad
U\sim\operatorname{Unif}[0,d],
\tag{T3}
$$

where $K,U,X$ are mutually independent. Thus $N$ has a finite step
density on a common lattice. Leading zero weights can be removed by a
translation of the noise; internal zero weights are allowed. Its
differential entropy is $h(N)=\log d+H(a)$. The atomization theorem,
the exact grid criterion, the cardinality bound, and the several-cost
version all remain valid for this channel and the same grid $G$.

Here is a proof that does not appeal to a general deconvolution theorem.
Write $q^0_\mu$ for the uniform-noise output. Then

$$
q^a_\mu(y)=\sum_{k=0}^L a_kq^0_\mu(y-kd).
\tag{T4}
$$

Partition the entire output interval $[0,A+(L+1)d]$ by all translates
of the grid residues. In each translated residue cell, every nonzero
summand in (T4) is on a complete matching uniform-output cell; all remaining
summands vanish there. Equation (R12) therefore gives, on every output bin

$$
q^a_{\Pi_G\mu}
=\text{the average of }q^a_\mu\text{ on that bin}.
\tag{T5}
$$

No shorter averaging interval is silently substituted: an endpoint in the
interior of a translated residue cell would have a new residue and would
already have split the original residue partition. Both support endpoints
are among the partition points. The density is bounded by $1/d$ on a
compact interval, so all entropies are finite. Expanding relative entropy
bin by bin, with zero-average bins discarded, proves

$$
I_a(\Pi_G\mu)-I_a(\mu)
=D(q^a_\mu\Vert q^a_{\Pi_G\mu})\ge0.
\tag{T6}
$$

For strictness, first take a finite signed measure supported on $[0,A]$.
More generally, any compactly supported finite signed measure can first
be translated so that its support lies in a finite interval starting at
zero. If $F$ is its signed cumulative distribution function, then almost
everywhere

$$
dq^a(y)=a_0F(y)+\sum_{k=1}^L(a_k-a_{k-1})F(y-kd)
-a_LF(y-(L+1)d).
\tag{T7}
$$

If $q^a=0$, start with $F=0$ below zero. On $(0,d)$, (T7) gives
$a_0F=0$ a.e.; induction over the intervals $(nd,(n+1)d)$ gives
$F=0$ a.e. everywhere. Right continuity then gives the zero measure.
The same argument applied to a difference proves injectivity. Equality
in (T6) consequently forces $\mu=\Pi_G\mu$, hence $\mu(G)=1$.
Finite existence and strict concavity now follow exactly as in (R17).

The finite transition matrix is particularly concrete. Partition the
output at all endpoints $g_i+kd$, $0\le k\le L+1$. If bin $h$ has
length $L_h$, put $W^a_{hi}=L_hf_N(y_h-g_i)$, with any interior
$y_h$ in that bin. Each column sums to one. Conditional output inside a
bin is uniform independently of the input node, so

$$
C_a(B)=\max_{p\in P_G(B)}
\{H(W^ap)-\sum_i p_iH(W^a_{\cdot i})\}.
\tag{T8}
$$

This is a transfer to common-lattice finite step densities. It does not
cover arbitrary incommensurate noise breakpoints, arbitrary continuous
noise, or an infinite step sequence. Basic finite-channel reductions for bounded-input channels with
piecewise-constant noise have a precedent in Oettli [3]; that broad
phenomenon is not claimed as new. The contribution claimed for this
particular derivation is limited to the common cost-preserving projection,
its exact chord-dominance criterion, and the strict relative-entropy gain
identity under the stated hypotheses. This statement does not establish
priority over claims in a source whose full theorem has not been checked.

## 9.3. Near-optimal inputs are close to the unique optimizer

Return to uniform noise. Under the cost conditions of Theorem A or T1,
let $\mu_*$ be the unique optimum for any nonempty feasible set described
there. For every feasible $\mu$, including every minimum-budget boundary,

$$
C-I(\mu)\ge D(q_\mu\Vert q_{\mu_*}).
\tag{T9}
$$

To include boundaries without assuming a finite multiplier, let $P$ be
the nonempty feasible polytope of grid masses. Let $S$ be the set of
coordinates positive in at least one point of $P$, and let $R$ be the
output rows reachable from $S$. Averaging one such feasible witness for
each coordinate gives a feasible $p^0$ positive on every coordinate of
$S$. Every feasible $p$ is supported on $S$.

At the maximizing $p_*$, the output is positive on every row of $R$.
Otherwise mixing $p^0$ into $p_*$ increases entropy by a positive
$\epsilon\log(1/\epsilon)$ term from newly positive rows; the finitely
many already positive rows and the linear conditional entropy vary by
$O(\epsilon)$. This contradicts optimality. Thus the objective is
differentiable in every feasible direction at $p_*$. Here we restrict
input coordinates to $S$ and output rows to $R$, and write $\nabla_S f$
for the gradient of this restricted function; coordinates outside $S$
are identically zero throughout $P$. This does not assert existence of a
full-alphabet gradient at a boundary optimum. The restricted derivative
in the direction $p-p_*$ is nonpositive. Expanding finite entropy gives

$$
C-f(p)=D(Wp\Vert Wp_*)-\nabla_S f(p_*)\mathbin{\cdot}(p-p_*)
\ge D(Wp\Vert Wp_*).
\tag{T10}
$$

For an arbitrary feasible $\mu$, put $\widehat\mu=\Pi_G\mu$.
On each output bin, $q_{\widehat\mu}$ is the average of $q_\mu$,
whereas $q_{\mu_*}$ is constant. Hence the binwise expansion gives

$$
D(q_\mu\Vert q_{\mu_*})
=D(q_\mu\Vert q_{\widehat\mu})
 +D(q_{\widehat\mu}\Vert q_{\mu_*}).
\tag{T11}
$$

If a bin has zero output for every feasible grid law, its average under
$q_\mu$ is zero, hence $q_\mu=0$ a.e. there. On all other bins
$q_{\mu_*}$ is strictly positive. This justifies every term in (T11).
Combine (R14), (T10), and (T11) to obtain (T9).

Let $W_1$ denote the Wasserstein distance with cost $|x-y|$ on
$[0,A]$, and put $J=\lceil A/d\rceil$. Then

$$
W_1(\mu,\mu_*)
\le\min\{A,\ dJ\sqrt{2(C-I(\mu))}\}.
\tag{T12}
$$

Indeed the CDF identity $W_1(\mu,\nu)=\int_0^A|F_\mu-F_\nu|\,dx$
follows from monotone quantile coupling: for ordered real values,
$|x-y|=\int|\mathbf1_{x\le t}-\mathbf1_{y\le t}|dt$, and Tonelli
with common uniform quantiles yields the displayed formula. For any
coupling the same integral is a lower bound by the triangle inequality,
so the coupling is optimal. Finite inversion of (9), for a.e. $0< x< A$,
gives

$$
F_\mu(x)-F_\nu(x)=d\sum_{j\ge0}
(q_\mu-q_\nu)(x-jd),
$$

where at most $J$ summands are nonzero. Integration and the triangle
inequality give $W_1(\mu,\nu)\le dJ\|q_\mu-q_\nu\|_1$.
Pinsker's inequality in natural logarithms then gives (T12) from (T9).
For completeness, Pinsker follows by merging the set where $q\ge r$
and its complement into two bins: the log-sum inequality lowers relative
entropy to binary relative entropy, whose second derivative in its first
argument is $1/[u(1-u)]\ge4$. Taylor's formula at equality gives
$D(q\Vert r)\ge\tfrac12\|q-r\|_1^2$; endpoint cases follow by limits.

This is a quantitative stability estimate, not a sharp-constant claim.
It controls near-optimal arbitrary measures, rather than only grid mass
vectors. A total-variation conclusion for the input is not asserted:
moving an atom slightly can give disjoint atomic supports while making
output densities close.

## 9.4. Certified finite approximations for every continuous cost

Let $c:[0,A]\to\mathbb R$ be any continuous cost, without curvature or
monotonicity assumptions. Start with any finite partition of maximal
length $h$, include its endpoints in a translation-closed grid $G$,
and let $C_G(B)$ be the exact finite-channel optimum using the actual
node costs $c(g_i)$. Define

$$
\eta_G=\max\{0,\sup_{x\in[0,A]}(L_Gc(x)-c(x))\},
\qquad m_G=\min_{g\in G}c(g).
\tag{T13}
$$

For every $B\ge m_G$,

$$
\boxed{C_G(B)\le C_c(B)\le C_G(B+\eta_G).}
\tag{T14}
$$

The lower bound is inclusion. For the upper bound, (R8) yields
$\int c\,d\Pi_G\mu\le\int c\,d\mu+\eta_G$, and (R14) still increases
information because it does not depend on the cost. Taking suprema proves
(T14), without an assumed continuum optimizer. The grid's maximum gap
is at most $h$. If $\omega_c(h)=\sup_{|x-y|\le h}|c(x)-c(y)|$, then
$\eta_G\le\omega_c(h)$: the chord at $x$ is a convex combination of
two endpoint values each within this modulus of $c(x)$.

When $B>m_G$, the bracket has the explicit bound

$$
0\le C_G(B+\eta_G)-C_G(B)
\le\frac{\eta_G}{B-m_G+\eta_G}\,C_0(A,d),
\tag{T15}
$$

where the right side is zero if $\eta_G=0$, and the known amplitude-only
capacity is

$$
C_0(A,d)=(1-\rho)\log(n+1)+\rho\log(n+2),\quad
n=\lfloor A/d\rfloor,\quad \rho=A/d-n.
\tag{T16}
$$

To prove (T15), mix an optimizer at $B+\eta_G$ with a cheapest grid
node, using coefficient
$\theta=(B-m_G)/(B+\eta_G-m_G)$ on the optimizer. The mixture is
feasible at $B$. Concavity and zero information of the cheapest Dirac
law give $C_G(B)\ge\theta C_G(B+\eta_G)$, which implies (T15).
Using the known amplitude-only result only bounds the numerical gap;
the finite reduction itself did not use that result.

As $h\downarrow0$, $m_G\to\min c$ and $\eta_G\to0$ by uniform
continuity. Thus for every fixed $B>\min c$, (T14)--(T15) give convergent
finite lower and upper bounds with an explicit modulus-based rate. For a
Lipschitz cost with constant $L_c$, one can use $\eta_G\le L_ch$.
If $c\in C^2$ and $\|c''\|_\infty\le M$, standard linear
interpolation gives $\eta_G\le Mh^2/8$: subtract the endpoint chord
and compare with the two parabolas
$\pm(M/2)(x-a)(b-x)$ on every cell. These comparisons follow from the
sign of the second derivative and the endpoint values. The bound and
the cost-slack denominator are explicit.

This is a certified approximation result for arbitrary continuous costs,
not a finite-support theorem for all such costs. At the exact minimum
budget $B=\min c$, the convergence statement is not asserted without
additional information: a grid can miss an isolated minimizing input.
An effective numerical algorithm additionally requires computable grid
coordinates, cost values, a modulus or rigorous error bound, and certified
finite optimization. No claim of polynomial bit complexity is made.

## 9.5. A strictly larger class than finite piecewise concavity

The exact criterion $c\ge L_Gc$ is strictly more general than a finite
concavity partition. On $[0,1]$, take $d\ge1$, $G=\{0,1\}$, and

$$
c(0)=0,\qquad
c(x)=x+\varepsilon x^4(1-x)^2(2+\sin(1/x))\quad(x>0),
\quad\varepsilon>0.
\tag{T17}
$$

This function is continuous, has endpoints zero and one, and satisfies
$c(x)\ge x=L_Gc(x)$. Therefore the unique optimal input has only the
two endpoints, and

$$
C_c(B)=d^{-1}h_2(B)\quad(0\le B\le1/2),\qquad
C_c(B)=d^{-1}\log2\quad(B\ge1/2).
\tag{T18}
$$

The cost is not concave on any initial interval of positive length.
In fact, as $x\downarrow0$ through positive values,

$$
c''(x)=-\varepsilon\sin(1/x)+O(x),
\tag{T19}
$$

because the leading second derivative from $x^4\sin(1/x)$ is
$-\sin(1/x)$, and differentiating $(1-x)^2$ contributes only
vanishing remainders. Along sequences with sine equal to $1$ and $-1$,
the second derivative has opposite signs for sufficiently small $x$.
Hence no finite partition of $[0,1]$ into concave pieces exists: its
first positive-length interval would have to be concave. This example
does not claim that chord dominance is necessary for all discrete
optimizers, only that the cost class of the exact projection theorem
strictly extends the finite-piecewise-concave class.

## 9.6. A nonmonotone, nonresonant test that needs a new grid point

Take $A=1$, $d=2/5$, $c(x)=|x-1/3|$, and $B=1/60$. The partition
breakpoints $0,1/3,1$ give the exact grid

$$
G=\{0,1/5,1/3,2/5,3/5,11/15,4/5,1\}.
\tag{T20}
$$

The six-point amplitude grid from only $0,1$ does not contain $1/3$.
The minimum positive node cost on $G$ is $1/15$, attained at $2/5$.
After Theorem A establishes that the optimizer is supported on $G$,
its budget implies

$$
\mu_*\{1/3\}\ge1-15B=3/4.
\tag{T21}
$$

Every amplitude-grid node has cost at least $1/15$, so the unconstrained
optimum has cost at least $1/15>B$. This is a strictly active positive
budget example. Thus its optimizer necessarily uses a point absent from
the old two endpoint orbits. The mass bound (T21) is for the grid-supported
optimizer; it is not asserted for every feasible measure. A Dirac
mass at $1/3+\epsilon$, with $0<\epsilon< B$, is feasible and has no
atom at $1/3$.

# 10. Scope, reproducibility, and computational interpretation

The convex theorem and its low-budget asymptotic concern every fixed d>0;
they do not assert uniformity when noise width tends to zero with the budget.
The finite-signaling theorem assumes a finite specified concavity partition,
or the more general verified chord-dominance condition on a finite
translation-closed grid. It does not assert a finitely supported optimizer
for every continuous cost. The exact finite program determines node masses;
an elementary closed formula for those masses is not claimed.

The algorithmic statements require represented inputs. With rational peak,
noise width and breakpoints, grid construction and every transition
probability use exact rational arithmetic. Node costs and logarithms must
have computable certified values if numerical bounds are to be rigorous.
The primal-dual formulas give stopping certificates; a floating-point
optimizer status by itself is not such a certificate. No strong-polynomial
or polynomial bit-complexity claim is made. The common-lattice step-noise
transfer excludes incommensurate breakpoints and infinite step sequences.

The accompanying code checks exact rational geometry, projection mass and
mean conservation, pointwise concave-cost contraction at selected rational
inputs, and finite transition matrices. High-precision entropy/KL comparisons
and floating-point optimizations are separate supplementary diagnostics.
The nonmonotone example (T20)--(T21) and the support-size family (R28)--(R29)
have complete analytical proofs, independent of these numerical checks.
The exact execution counts and tolerances are recorded with the code output.


For the rational example (T20), a separate integer/rational certificate
constructs a feasible mass vector and positive output reference, encloses
every logarithm by the positive series for $2\operatorname{atanh}(z)$,
and applies (R24)--(R25). With decimal endpoints rounded outwards, it gives

$$
\begin{aligned}
L&=0.198779640943322071086350810232936660893257535,\\
U&=0.198779640943322071086350810232936887679735209,\\
L&\le C(1/60)\le U,\qquad U-L<10^{-32}\quad\text{nats}.
\end{aligned}
$$

Here logarithm arguments are reduced to $1\le y<2$, and
$z=(y-1)/(y+1)\in[0,1/3]$. After $N=60$ terms, the omitted tail is at most
$2z^{2N+1}/((2N+1)(1-z^2))$. All feasibility, series and rounding checks
use rational arithmetic. The certificate does not require a numerical
optimizer to report convergence and does not assert that its rational
candidate is the exact optimizer.

The literature comparison is limited to the primary materials inspected.
The published journal text of [1] was examined at the stated locations.
The full HTML text of [2] was obtained during the final source check;
Theorem 1 and Lemmas 2--5, including the periodization, Gibbs/KL bound,
and cumulative-inversion proofs, were examined. Those methods are
explicitly attributed. Its theorem concerns a quadratic-power constraint
on the whole real line; it does not give the finite-peak general-cost or
finite-piecewise-concave results proved here.
The primary abstract of [3] establishes that an explicit discrete-channel
reduction for amplitude-limited piecewise-constant noise was already known.
Its complete proof was not available for comparison. Consequently, no
priority claim is made for that basic reduction or against unread methods.
The contribution asserted here is the proved cost-compatible projection,
its exact entropy gain and equality case, and the stated constraint and
quantitative consequences.

# References

[1] J. Stapmanns, L. Eilers, C. Dias, T. Kühn and J.-P. Pfister.
*Phase Transitions of the Additive Uniform Noise Channel With Peak
Amplitude and Cost Constraint*. IEEE Transactions on Information Theory
72(7), 4565--4586 (2026).
[doi:10.1109/TIT.2026.3687151](https://doi.org/10.1109/TIT.2026.3687151).
The published journal text is available through
[this full-text carrier](https://www.researchgate.net/publication/404137513_Phase_Transitions_of_the_Additive_Uniform_Noise_Channel_with_Peak_Amplitude_and_Cost_Constraint).
Section IV.E contains the convex-cost exact-law question; Section V,
p. 4572, states Conjecture 1 about piecewise-concave costs. The earlier
[arXiv:2510.12427v1](https://arxiv.org/html/2510.12427v1) is a different
version and its theorem numbering is not used for this conjecture.

[2] Yihan Zhang. *Capacity of Uniform Noise Channels Under Average Input
Power Constraints*. [arXiv:2607.14352v1](https://arxiv.org/abs/2607.14352v1),
15 July 2026. Its unrestricted-input quadratic-power problem and
periodization method are antecedents, not claimed inventions here.
Theorem 1 and Lemmas 2--5 were inspected in the
[full HTML text](https://arxiv.org/html/2607.14352v1).


[3] W. Oettli. *Capacity-Achieving Input Distributions for Some
Amplitude-Limited Channels with Additive Noise*. IEEE Transactions on
Information Theory (1974).
[doi:10.1109/TIT.1974.1055225](https://doi.org/10.1109/TIT.1974.1055225).
The [IBM Research primary abstract](https://research.ibm.com/publications/capacity-achieving-input-distributions-for-some-amplitude-limited-channels-with-additive-noise)
was inspected; a new full-text comparison of its proof is not asserted.
