# Global allocation in sparse two-sided matching

## Strong-premium optimality, small-budget transitions, and allocation reentrance

### Abstract

We study how a fixed budget of flexible agents should be divided between the two sides of a sparse random matching market. The objective is the limiting size of a true maximum matching. Using the exact matching-rate formula of Ameen, Sentenac and Yu as an input, we prove that every positive baseline intensity and every nonfull budget have a unique balanced optimum when the flexibility premium is sufficiently large. The proof controls all maximizing branches, including boundary phases that create a flat limiting objective. We also classify every allocation for sufficiently small budgets at any fixed premium, derive an exact analytic transition surface below the homogeneous critical intensity, and prove persistence of one-sided optimality near full budget. A uniform singular analysis gives an explicit allocation boundary through the homogeneous bifurcation, including all positive budget-to-premium ratios, its nonsmooth seam, and the full sequence of budget transitions in the near-critical weak-premium regime. In particular, increasing the budget can change the optimal allocation from one-sided to balanced and back to one-sided. The unrestricted classification at arbitrary finite parameters remains open.

### Plain-language summary

A platform can spend its flexibility budget on one side of a matching market or divide it across both sides. The better choice depends on the baseline compatibility, the size of the flexibility improvement, and the total budget. We prove exact decisions in several substantial parameter regions. With any fixed positive baseline and any fixed budget below one, sufficiently large flexibility improvements make an equal split uniquely best. At a fixed improvement level, a small budget has an explicit concentration-versus-balance rule, while a nearly full budget is optimally concentrated on one side. Near the critical baseline, we determine every budget transition, including a range in which increasing the budget changes the optimum from concentration to balance and back to concentration.

These are statements about the limiting expected maximum-matching rate in large random markets. A design called one-sided has two equivalent versions, obtained by exchanging the sides. The proofs optimize over every feasible split and account for ties between inner variational branches. The remaining arbitrary-parameter problem and finite-market performance guarantees are not resolved here.

## 1. Problem, contribution, and scope

Each side of the market has $n$ vertices. Independently, a left vertex is flexible with probability $b$ and a right vertex with probability $c$. The budget constraint is $b+c=B\in[0,1]$. Given the types, cross-side edges are independent, with probabilities $\lambda/n$, $(\lambda+d)/n$, and $(\lambda+2d)/n$ for regular-regular, mixed, and flexible-flexible pairs, respectively. Here $\lambda=2\alpha\ge0$ and $d=\alpha_f-\alpha\ge0$ are finite; these probabilities are understood for sufficiently large $n$. If $M_n$ is the true maximum-matching size, the performance measure is

\[
\eta_{\lambda,d}(b,c)=\lim_{n\to\infty}\frac{\mathbb E M_n(b,c)}n,
\qquad
\mathcal A(\lambda,d,B)=\operatorname*{argmax}_{0\le b\le B}\eta_{\lambda,d}(b,B-b).
\tag{I1}
\]

The existence and exact variational expression for this limit are due to Ameen, Sentenac and Yu [1]. All premium and budget limits in this article occur after the large-market limit. We do not claim finite-$n$ optimality, a finite-size convergence rate, or a new proof of the random-graph limit.

There are two natural designs: a one-sided allocation, $b=0$ or $b=B$, and a balanced allocation, $b=B/2$. Restricting attention to those designs requires proof: the objective is a maximum envelope of nonconcave variational branches. Freund, Martin and Zhao [2, Section 8] ask about their sufficiency for the true matching metric. Their results for a different proxy objective do not establish that property here.

The unrestricted problem is to determine $\mathcal A(\lambda,d,B)$ for every finite $\lambda,d\ge0$ and every $B\in[0,1]$, with necessary and sufficient selection rules and all ties and degenerate boundaries. An implicit scalar rule is useful only when its root count and branch selection are established. An isolated comparison, numerical search, or one nonempty parameter region does not solve that unrestricted problem. We retain that problem as open and prove the following complete regional classifications.

| Parameter regime | Complete optimal allocation set and new conclusion |
|---|---|
| Fixed $\lambda>0$, $0 < B < 1$; sufficiently large $d$ | Balanced is the unique optimum among all continuous allocations (Theorem S). |
| Fixed finite $\lambda\ge0$, $d>0$; sufficiently small $B$ | Exact one-sided/balanced criterion, including a finite-budget transition curve and every equality optimizer below $\lambda=e$ (Theorems SB-A and SB-B). |
| Fixed finite $\lambda\ge0$, $d>0$; $B$ sufficiently near one | Exactly the two one-sided optima, uniformly through the possible homogeneous inner bifurcation (Theorem NF). |
| $B,d\downarrow0$, $\lvert\lambda-e\rvert\le M(B+d)^2$ | A complete all-ratio allocation boundary with explicit homogeneous quadratic and cubic terms (Theorems A-C). |
| $\lambda=e+\tau d^2$, bounded $\tau$, sufficiently small $d$ | Complete classification over every $0 < B\le1$, with zero, one, or two positive transition budgets and exact tie rules (Theorem D). |

The contributions solve two distinct obstacles. In the large-premium limit the limiting objective can have an interval of minimizers; exact finite-premium uniqueness follows from slopes at all possible inner phases, not from value convergence. Near the homogeneous bifurcation, the optimizing exposures cannot be differentiated by an invertible full Hessian. Eliminating their common displacement yields an optimized quartic envelope. Exact division by squared imbalance and squared premium supplies the two ratio endpoints and turns a compact scaling calculation into a uniform boundary.

### 1.1 Position relative to existing results

Theorems 4-5 and Section 3.2 of [1] establish eventual balanced-versus-one-sided superiority for all positive baselines when $B\ge2-2e/3$, and for sufficiently small or sufficiently large positive baselines at smaller budgets. The intermediate-baseline comparison at those smaller budgets is left open there. Theorem S closes that comparison for every positive baseline and proves the stronger all-allocation global uniqueness statement. The exact-rate formula and the two canonical-design limits in [1] are inputs, not contributions of this article.

Sparse flexibility design has a broader operations-research literature. Désir, Goyal, Wei and Zhang [3] prove long-chain optimality in a connected sparse-design class under exchangeable demand and give a counterexample in a larger class. Feng, Caldentey, Xin, Zhong, Wang and Hu [4] study sparse graphs supporting large matchings after random vertex deletion, including several graph families and an operational application. These are substantive structural comparisons, but their design variables and uncertainty models differ from the node-type allocation studied here. We do not claim their graph-design theorems or their empirical validation. The comparison to [3]-[4] is limited to their verified publisher abstracts and bibliographic records; none of the proofs below depends on inaccessible full text.

The entropy reduction, the full-budget result, the weak-premium theorem at fixed baseline, and the earlier single critical slice $\lambda=e$, $B=\zeta d$ were already established in preceding analyses of this problem. They are retained with their proofs or explicitly recovered as special cases, and are not counted as new in the present extension. The novelty claims concern the named extensions above. The bounded literature search does not establish priority against unpublished or unindexed work.

### 1.2. Notation and proof guide

| Symbol | Meaning |
|---|---|
| $\lambda=2\alpha$ | Baseline edge intensity |
| $d=\alpha_f-\alpha$ | Positive flexibility premium, except in explicitly degenerate cases |
| $B=b+c$ | Total flexibility budget; $b\in[0,B]$ is the allocation variable |
| $U=1-\eta$ | Limiting unmatched fraction, which is minimized |
| $r,s$ | Aggregate exposure variables in the exact variational formula |
| $A=c-b$ | Unscaled imbalance in the small-budget analysis |
| $q=e^{-1}$ | Critical exposure in Sections 5-6; in Section 4, $q=e^{-w}$ with $we^w=\lambda$ |
| $\zeta=B/d$, $\tau=(\lambda-e)/d^2$ | Budget ratio and near-critical baseline displacement |

Section 2 establishes the entropy representation and the ordering of all active branches. Section 3 controls both positive-coordinate and boundary phases at large premium. Section 4 uses the optimized quartic coefficient to settle every nearby allocation at small budget. Sections 5-6 derive the singular normal form, justify both ratio endpoints, and count the resulting budget transitions. Sections 7-9 retain the fixed-parameter boundary and weak-premium results. Section 10 separates analytic proofs from numerical diagnostics and states the remaining open scope.

![Exact universal allocation boundary and a reentrant example.](figures/critical_phase_diagram.png)

**Figure 1.** The curves are the exact limiting functions in Sections 5-6. Panel A shows $k=K(Z)$, where $q=e^{-1}$ and $Z=B/(qd)$; balanced allocation is optimal above the curve and one-sided allocation below it. Panel B plots $H(Z)=K(Z)-Z$ and highlights the balanced budget interval for the illustrative fixed displacement $\tau=-1$. Let $Z_-\lt Z_+$ be the two positive roots of $H(Z)=-1/q$ and define $c_\pm=qZ_\pm$. The two transition budgets satisfy $B_\pm=c_\pm d+O(d^2)$, where $c_-\approx0.9497349784$ and $c_+\approx7.9178292532$. Theorem D supplies the exact finite-premium classification for sufficiently small $d$; the figure does not specify a numerical upper bound on that smallness condition. The highlighted interval in Panel B refers to the displayed example only.

## 2. Exact variational structure

The following lemmas record the entropy reduction of [1] and the branch facts used throughout. They are included to make the optimization argument self-contained conditional on the random-graph limit. Write $h(x)=x(1-\log x)$ for $x>0$ and $h(0)=0$, and define

\[
H_p(x)=1-p+p e^{-dx},\qquad \ell_p(x)=\frac{p e^{-dx}}{H_p(x)}.
\]

Set $p=(1-b,b)$, $q_{\mathrm{type}}=(1-c,c)$ and $C_{ij}=\lambda+d(i+j)$ for $i,j\in\{0,1\}$. In the lemmas below the type vector is written $q$; later scalar symbols $q$ are local exposure parameters and are explicitly defined.


### Lemma A1. Symmetric entropy representation

For every permitted finite parameter choice,

\[
U(b)=\max_{u,v\in[0,1]^2}
\left\{\sum_i p_i h(v_i)+\sum_jq_jh(u_j)
-\sum_{i,j}p_iq_jC_{ij}v_i u_j-1\right\}.
\tag{A1}
\]

Zero-weight coordinates can be omitted. At every maximizing pair, all active coordinates satisfy

\[
v_i=\exp\!\left(-\sum_j C_{ij}q_j u_j\right),\qquad
u_j=\exp\!\left(-\sum_i C_{ij}p_i v_i\right).
\tag{A2}
\]

**Proof.** In the formula of [1] put \(u_j=e^{-M_jt_j}\), where \(M_j=\sum_i C_{ij}p_i\). The objective becomes

\[
F(u)=\sum_i p_i e^{-(Cqu)_i}+\sum_jq_jh(u_j)-1.
\]

Its original domain is \(u_j\in[e^{-M_j},1]\). For an active coordinate \(q_j>0\),

\[
\partial_{u_j}F=q_j\left[-\sum_i p_i C_{ij}e^{-(Cqu)_i}-\log u_j\right].
\]

Because \(C\geq0\) and \(u\geq0\), the sum in brackets before \(-\log u_j\) has magnitude at most \(M_j\). Therefore \(F\) increases in coordinate \(u_j\) below \(e^{-M_j}\). If \(M_j=0\), it is maximized at \(u_j=1\). Inactive coordinates do not affect the value. Thus extending the domain to \([0,1]^2\) leaves the maximum unchanged.

For \(x\geq0\), strict concavity gives the elementary identity

\[
e^{-x}=\max_{v\geq0}\{h(v)-xv\},
\]

whose unique optimizer is \(v=e^{-x}\leq1\). Applying it separately to both exponential terms yields (A1). Alternatively extend both \(u\) and \(v\) to nonnegative values: any active coordinate greater than 1 can be lowered to 1 without decreasing the objective, since its entropy derivative is negative there and the interaction coefficients are nonnegative. A maximum therefore exists in the unit cube. Strict conditional concavity yields (A2). This argument also proves that no upper-bound constraint was silently dropped. ∎

### Lemma A2. Reduction to total exposures

Define the total exposures

\[
r=\sum_i p_i v_i,\qquad s=\sum_jq_j u_j.
\]

Then

\[
\boxed{\quad U(b)=\max_{0\leq r,s\leq1}\Phi_b(r,s),\quad}
\tag{A3}
\]

where

\[
\Phi_b(r,s)=h(r)+h(s)-\lambda rs
+r\log H_b(s)+s\log H_c(r)-1.
\tag{A4}
\]

At any global maximum, the active type exposures are recovered as

\[
v_0=\frac r{H_b(s)},\quad v_1=\frac{re^{-ds}}{H_b(s)},\qquad
u_0=\frac s{H_c(r)},\quad u_1=\frac{se^{-dr}}{H_c(r)}.
\tag{A5}
\]

Only coordinates with positive type weights are relevant in (A5).

**Proof.** For fixed nonnegative \(r,s\), the bilinear interaction in (A1) is

\[
\lambda rs+d\left(s\sum_i i p_i v_i+r\sum_j j q_j u_j\right).
\]

Under \(\sum_i p_i v_i=r\), maximizing the left entropy minus the left linear term gives

\[
\max\left\{\sum_i p_i h(v_i)-ds\sum_i i p_i v_i\right\}
=h(r)+r\log H_b(s).
\]

This follows from the unique entropy maximizer proportional to \(e^{-dsi}\); the same identity follows from nonnegativity of relative entropy and remains valid when a type weight is zero. The right group gives \(h(s)+s\log H_c(r)\). This proves equality between the nonnegative-variable maxima of (A1) and (A4), together with (A5).

By Lemma A1 some global maximum of the expanded problem has all active exposures at most 1, hence its totals lie in \([0,1]^2\). Conversely every aggregate pair in that square produces feasible nonnegative type exposures in the expanded problem, so its value cannot exceed the expanded global maximum. Restricting the aggregate variables to the square therefore preserves the value. Any aggregate global maximum reconstructs an expanded global maximum, whose active coordinates must satisfy (A2) and hence lie in \([0,1]\). ∎

This exact representation reduces the type variables, but the outer allocation problem still requires global comparison of its maximizing branches.

### Lemma A3. Interior aggregates and derivatives

If the mean connection rate \(\lambda+dB>0\), every global maximum of (A4) satisfies \(0 < r,s < 1\). If \(\lambda+dB=0\), the graph has no active edges and the maximizing aggregate pair is \((1,1)\).

**Proof.** Conditional optimizers (A2) have strictly positive active coordinates, so \(r,s>0\). If \(\lambda+dB>0\), at least one active type pair has a strictly positive connection rate. Its positive partner exposure makes the corresponding active left and right exposures strictly less than 1. Their type weights are positive, so both weighted totals are less than 1. In the zero-rate case the objective separates as \(h(r)+h(s)-1\), uniquely maximized at \((1,1)\). ∎

For positive \(r,s\), direct differentiation of (A4) gives

\[
\Phi_r=-\log r-\lambda s+\log H_b(s)-ds\ell_c(r),
\quad
\Phi_s=-\log s-\lambda r+\log H_c(r)-dr\ell_b(s),
\tag{A6}
\]

and

\[
\Phi_{rr}=-\frac1r+d^2s\ell_c(r)(1-\ell_c(r)),\qquad
\Phi_{ss}=-\frac1s+d^2r\ell_b(s)(1-\ell_b(s)),
\]
\[
\boxed{\quad\Phi_{rs}=-\lambda-d\ell_b(s)-d\ell_c(r).\quad}
\tag{A7}
\]

The mixed derivative is strictly negative throughout the positive square whenever \(\lambda+dB>0\). The diagonal entries need not be negative everywhere. Consequently neither global joint concavity nor uniqueness may be asserted from (A7).

### Lemma A4. Strict orientation of all global branches

Assume \(d>0\), \(0\leq b < c\), \(b+c\leq1\), and \((b,c)\ne(0,1)\). Then every global maximizer of \(\Phi_b\) satisfies

\[
r>s.
\tag{A8}
\]

For \(b>c\), under the reflected assumptions including \((b,c)\ne(1,0)\), the statement gives \(r < s\). At \(b=c\), the potential is symmetric in \(r,s\), but this lemma does not assert a unique or diagonal maximum.

**Proof.** Let \(g(x)=\log H_b(x)-\log H_c(x)\). Then \(g(0)=0\),

\[
g'(x)=d(\ell_c(x)-\ell_b(x)),\qquad
g''(x)=d^2(\ell_b(x)-\ell_c(x))(1-\ell_b(x)-\ell_c(x)).
\]

For \(x>0\), \(\ell_c>\ell_b\). Also \(\ell_b+\ell_c < 1\): each \(\ell_q\leq q\), with strict decrease from \(q\) when \(0 < q < 1\), and the sole exceptional pair under these assumptions is \((b,c)=(0,1)\). Thus \(g\) is strictly concave and \(g(x)/x\) strictly decreases on \((0,\infty)\).

For \(r < s\),

\[
\Phi_b(r,s)-\Phi_b(s,r)
=rs\left[\frac{g(s)}s-\frac{g(r)}r\right] < 0.
\]

So such a point cannot maximize. At \(r=s=x>0\), (A6) gives

\[
\Phi_r(x,x)-\Phi_s(x,x)=g(x)-xg'(x)>0.
\]

By Lemma A3 the maximum is interior, where both first derivatives vanish. A diagonal point is therefore impossible. ∎

**Necessary exception.** At \((b,c)=(0,1)\), \(g(x)=dx\), so the strict-concavity step fails. That allocation is a homogeneous single-type graph after inactive types are removed; a diagonal or reflected pair of aggregate maxima may occur. It must not be included in (A8).

### Lemma A5. Antitone order of distinct global maximizers

Suppose \(\lambda+dB>0\). Any two distinct global maximizing pairs can be labeled so that

\[
r_1 < r_2\quad\text{and}\quad s_1>s_2.
\tag{A9}
\]

**Proof.** Strict negativity of the mixed derivative gives strict submodularity on every positive rectangle. If \(r_1 < r_2\) and \(s_1 < s_2\), integration of \(\Phi_{rs} < 0\) yields

\[
\Phi(r_1,s_1)+\Phi(r_2,s_2)
 < \Phi(r_1,s_2)+\Phi(r_2,s_1),
\]

contradicting global maximality of both left-hand points. If two distinct global maxima had the same \(r\), then \(\Phi_r\), strictly decreasing in \(s\), could not vanish at both; the argument for equal \(s\) is symmetric. Lemma A3 supplies the interior first-order conditions. ∎

**What is not proved.** Antitone order does not prove there are at most two global branches, that there is a unique branch on an asymmetric split, or that branches cannot exchange global dominance. Any such conclusion requires another argument.

### Lemma A6. Allocation slopes, including branch ties

Keep \(B\) fixed and let \(c=B-b\). On the positive square,

\[
D_b(r,s):=\partial_b\Phi_b(r,s)
=-\frac{r(1-e^{-ds})}{H_b(s)}
+\frac{s(1-e^{-dr})}{H_c(r)}.
\tag{A10}
\]

Using (A5), this is

\[
D_b=(u_0-u_1)-(v_0-v_1).
\tag{A11}
\]

Let \(\mathcal M_b=\arg\max\Phi_b\). The one-sided envelope derivatives at an interior budget split are

\[
U'_+(b)=\max_{(r,s)\in\mathcal M_b}D_b(r,s),\qquad
U'_-(b)=\min_{(r,s)\in\mathcal M_b}D_b(r,s).
\tag{A12}
\]

These follow by the elementary maximum-envelope argument on the compact aggregate square: use active maximizers for the lower directional bound, take convergent maximizing subsequences for the reverse bound, and use uniform continuity of the parameter derivative. The formula remains valid at a branch tie. For \(\eta=1-U\), the signs reverse.

Thus an interior local maximum of \(\eta\) must satisfy

\[
\min_{\mathcal M_b}D_b\leq0\leq\max_{\mathcal M_b}D_b.
\tag{A13}
\]

If the active slope is unique, this reduces to equality of the two type-exposure gaps. It is not legitimate to impose equality separately on every maximizing branch when there is a tie.

For a fixed exposure pair, the allocation dependence is concave:

\[
\partial_b^2\Phi_b(r,s)
=-\frac{r(1-e^{-ds})^2}{H_b(s)^2}
-\frac{s(1-e^{-dr})^2}{H_c(r)^2}\leq0.
\tag{A14}
\]

The maximum of these concave functions is not automatically concave. This is the precise obstruction to a tempting but invalid immediate endpoint-optimality proof.



## 3. Strong-premium global optimality

### 3.1. The precise assertion

Let $h(x)=x(1-\log x)$, $h(0)=0$, $H_p(x)=1-p+p\exp(-dx)$, and

\[
 U_d(b)=\max_{(r,s)\in[0,1]^2}\Phi_{d,b}(r,s),\qquad
 \Phi_{d,b}=h(r)+h(s)-\lambda rs+r\log H_b(s)
          +s\log H_{B-b}(r)-1.
\]

Thus the asymptotic matching fraction is $\eta_d(b)=1-U_d(b)$.

**Theorem S (strong-premium global allocation).** For every fixed $\lambda>0$ and $B$ in $(0,1)$, there exists a finite $d_0(\lambda,B)$ such that, for every $d>d_0$, the unique maximizer of $\eta_d$ over the full interval $[0,B]$ is $b=B/2$. In particular the balanced allocation strictly beats both one-sided allocations throughout the formerly unresolved intermediate-baseline regime as well as the previously known comparison regimes. The result does not assert a threshold uniform as $\lambda$ tends to zero or $B$ tends to one.

The proof does not infer exact minimizers from convergence of objective values alone. It proves strict finite-$d$ allocation slopes at every possible inner maximizing phase, including phases approaching the boundary.

### 3.2. The clipped limiting problem and its complete minimizer set

Put $X=1-b$, $Y=1-B+b$, $\beta=B/2$ and

\[
 \psi_b(r,s)=h(r)+h(s)-\lambda rs+r\log X+s\log Y-1,
 \qquad P(b)=\max_{[0,1]^2}\psi_b.
\]

Both $X$ and $Y$ lie in $[1-B,1]$. Every maximizer of $\psi$ has positive coordinates because $h'(0^+)=+\infty$. For $\lambda>0$ neither coordinate is one at a maximizer: for example $\psi_r(1,s)=-\lambda s+\log X < 0$. Thus the stationary equations are

\[
 r=Xe^{-\lambda s},\qquad s=Ye^{-\lambda r},
 \tag{S1}
\]

and every such maximizer has $r,s\ge m_0:=(1-B)e^{-\lambda}>0$.

For $b < \beta$, $X>Y$, and

\[
 \psi_b(r,s)-\psi_b(s,r)=(r-s)\log(X/Y).
\]

Consequently $r < s$ is impossible at a maximizer. At $r=s$, the difference of the two first derivatives is $\log(X/Y)>0$, so a diagonal maximizer is impossible as well. Hence every global maximizing pair has $r>s$. The allocation slope at every such pair is

\[
 \partial_b\psi_b=-r/X+s/Y=e^{-\lambda r}-e^{-\lambda s} < 0.
 \tag{S2}
\]

The compact maximum-envelope rule gives the right derivative of $P$ as the largest active slope and the left derivative as the smallest active slope. The slopes are strictly negative on every closed subinterval below $\beta$. $P$ is therefore strictly decreasing on $[0,\beta]$ and symmetric about $\beta$. No uniqueness or finiteness of the inner branches is used.

In fact (S1) implies

\[
 r-s=(X-Y)e^{-\lambda s}+Y(e^{-\lambda s}-e^{-\lambda r})
       \ge (B-2b)e^{-\lambda}.
\]

It follows that every active slope is at most $-\lambda e^{-2\lambda}(B-2b)$. Integration gives

\[
 P(b)-P(\beta)\ge\lambda e^{-2\lambda}(\beta-b)^2,
 \qquad 0\le b\le\beta.
 \tag{S3}
\]

At $b=0$, choose $r=1$ and $s=(1-B)e^{-\lambda}$ in $\psi$. This gives

\[
 P(0)\ge (1-B)e^{-\lambda}>0.
 \tag{S4}
\]

For any $\epsilon$ in $(0,1)$, if $r,s\ge\epsilon$ then

\[
 0\le \Phi_{d,b}-\psi_b
 \le \frac{2B}{1-B}e^{-d\epsilon}.
\]

If either coordinate is below $\epsilon$, all the logarithmic and interaction terms are nonpositive and $h$ is increasing on $[0,1]$, so $\Phi\le h(\epsilon)$. Conversely $\Phi\ge\psi$ and $\Phi(0,1)=0$. Therefore

\[
 0\le U_d(b)-\max\{P(b),0\}
 \le h(\epsilon)+\frac{2B}{1-B}e^{-d\epsilon}
 \tag{S5}
\]

uniformly in $b$ in $[0,B]$. Taking, for example, $\epsilon=(\log d)/d$ for $d\ge e$ proves uniform convergence with an explicit $O((\log d)^2/d)$ bound. The bound is an error guarantee, not a sharp rate.

The minimizers of the limiting unmatched fraction are now completely specified. If $P(\beta)\ge0$, the unique minimizer is $\beta$. If $P(\beta) < 0$, there is a unique $b_*$ in $(0,\beta)$ with $P(b_*)=0$, and the limiting minimizer set is the interval $[b_*,B-b_*]$. This plateau is essential and is not discarded. Theorem S will prove that the finite-premium problem selects its center.

For evaluating the sign without a two-variable search, let $t=1-B/2$, $\mu=\lambda t$. Define

\[
 f(\mu)=\max_{x,y\in[0,1]}[h(x)+h(y)-\mu xy].
\]

The stationary equations and the homogeneity identity $h(tx)=th(x)-tx\log t$ give $P(\beta)=tf(\mu)-1$. Extending the aggregate domain from $[0,t]^2$ to $[0,1]^2$ does not change its maximum: the coordinate equations force $r,s\le t$. For $\mu\le e$ the unique maximizer of $f$ is $x=y=q_\mu$, where $q_\mu=\exp(-\mu q_\mu)$, and $f=q_\mu(2+\mu q_\mu)$. For $\mu>e$ the two asymmetric solutions of $x=\exp(-\mu y)$, $y=\exp(-\mu x)$ give the same global maximum $f=x+y+\mu xy$. Their uniqueness up to reflection follows by setting $u=\mu(x-y)/2$ and using the strictly increasing equation $\log\mu=\log(u/\sinh u)+u\coth u$. These homogeneous facts were already proved in the previous weak-premium continuation and are not counted as new results.

Equations (S3)--(S5) also give a fully explicit positive eventual OS-versus-balanced gap. Set

\[
 g_{\lambda,B}=\min\left\{\frac{\lambda B^2e^{-2\lambda}}4,
                       (1-B)e^{-\lambda}\right\}>0.
\]

Then $P(0)-\max(P(\beta),0)\ge g_{\lambda,B}$. Any $\epsilon,d$ for which the right side of (S5) is less than $g_{\lambda,B}$ proves $\eta_d(\beta)>\eta_d(0)$. This comparison alone is weaker than Theorem S.

### 3.3. Uniform orientation and stationary equations at finite premium

For $p$ in $[0,B]$, write

\[
 \ell_p(x)=\frac{p e^{-dx}}{1-p+p e^{-dx}},\qquad
 A_p(x)=\frac{1-e^{-dx}}{1-p+p e^{-dx}}.
\]

At every finite-$d$ global maximum, $r,s$ are in $(0,1)$ and

\[
 r=H_b(s)\exp[-\lambda s-ds\ell_c(r)],\quad
 s=H_c(r)\exp[-\lambda r-dr\ell_b(s)],\quad c=B-b.
 \tag{S6}
\]

For $b < c$ all global maxima have $r>s$. Here is a short proof retaining the full parameter range. Set $g(x)=\log H_b(x)-\log H_c(x)$. Then

\[
 g''(x)=d^2(\ell_b(x)-\ell_c(x))(1-\ell_b(x)-\ell_c(x)) < 0
\]

because $b < c$, $B < 1$ and $\ell_p(x)\le p$. Since $g(0)=0$, $g(x)/x$ strictly decreases. Swapping $r < s$ increases $\Phi$, while at $r=s=x$ its gradient difference is $g(x)-xg'(x)>0$. Thus neither $r < s$ nor $r=s$ can maximize.

The finite-$d$ allocation slope is

\[
 D_d(r,s;b)=-r A_b(s)+s A_c(r).
 \tag{S7}
\]

We next prove $D_d < 0$ in both possible limiting classes of globally maximizing points. This is the step needed for exact finite-premium optimization.

### 3.4. Regular inner phases: slope negativity without a nonsingular Hessian

Fix $m>0$. We show that, for all sufficiently large $d$, every stationary point with $r,s$ in $[m,1]$, $b < c$, and $r>s$ has $D_d < 0$. The threshold may depend on $\lambda,B,m$, and $\lambda$ is strictly positive.

Set $\delta=r-s$, $x=(r+s)/2$, $H=c-b$. Let $G(r,s)=\Phi_r-\Phi_s$, with $b,c$ fixed. At a stationary point $G(r,s)=0$. On the diagonal,

\[
 G(x,x)=g(x)-xg'(x)
       =\int_b^c[A_p(x)-x A'_p(x)]\,dp,
 \qquad A'_p(x)=\frac{d e^{-dx}}{H_p(x)^2}.
 \tag{S8}
\]

Uniformly for $x$ in $[m,1]$ and $p$ in $[0,B]$, $A_p(x)-xA'_p(x)$ converges to $1/(1-p)\ge1$. Hence $G(x,x)\ge H/2$ for all sufficiently large $d$. The first derivatives of $G$ in $r,s$ are bounded by a constant $C$ independent of all sufficiently large $d$ on this same compact square; this follows directly from $H_p\ge1-B$ and boundedness of $d^je^{-dm}$, $j\le2$. The mean value theorem along the line from $(x,x)$ to $(r,s)$ therefore gives

\[
 H\le 2C\delta.
 \tag{S9}
\]

By (S6), the two positive terms in (S7) have ratio with logarithm

\[
 L=\log\frac{sA_c(r)}{rA_b(s)}
   =-\lambda\delta+\log(1-e^{-dr})-\log(1-e^{-ds})
     -d[r\ell_b(s)-s\ell_c(r)].
 \tag{S10}
\]

The logarithmic difference has magnitude at most $de^{-dm}\delta/(1-e^{-dm})$. To bound the last bracket, use

\[
 r\ell_b(s)-s\ell_c(r)
 =\delta\ell_b(s)+s[\ell_b(s)-\ell_b(r)]
                         +s[\ell_b(r)-\ell_c(r)].
\]

The bounds $\ell_p\le Be^{-dm}/(1-B)$, $|\partial_x\ell_p|\le dBe^{-dm}/(1-B)$, and $|\partial_p\ell_p|\le e^{-dm}/(1-B)^2$ show that the bracket is at most $C_1e^{-dm}[(1+d)\delta+H]$ in absolute value. Combining with (S9),

\[
 L\le[-\lambda+C_2(d+d^2)e^{-dm}]\delta < 0
 \tag{S11}
\]

for all sufficiently large $d$. Hence $D_d < 0$. This argument does not assume uniqueness, a finite number of branches, a nonzero Hessian determinant, or a smooth envelope at branch switches. It includes homogeneous critical phases.

### 3.5. Boundary inner phases

Fix $a>0$ and restrict $b$ in $[a,\beta]$. Choose $\epsilon_1$ in $(0,\min(1/2,a/2))$. Suppose a stationary pair has $r\ge1-\epsilon_1$ and $s$ near zero. Equation (S6) gives

\[
 r\le H_b(s)=1-b(1-e^{-ds}).
\]

Thus $e^{-ds}\ge1-\epsilon_1/a>1/2$, and $\ell_b(s)\ge be^{-ds}\ge a/2$. The second equation in (S6) yields the uniform bound

\[
 s\le\exp[-d(1-\epsilon_1)a/2].
 \tag{S12}
\]

In particular $ds\le1$ for all sufficiently large $d$. Divide (S7) by $s$. Since $H_c(r)\ge1-B$, $H_b(s)\le1$ and $(1-e^{-ds})/s\ge d/2$ when $ds\le1$,

\[
 \frac{D_d}{s}
 \le\frac1{1-B}-\frac{(1-\epsilon_1)d}{2} < 0
 \tag{S13}
\]

for sufficiently large $d$. This covers the boundary phases that select a unique finite-premium allocation from the limiting zero plateau.

### 3.6. Exhausting all global inner phases and proving Theorem S

Fix $a$ in $(0,\beta)$. Consider any sequence $d_n$ tending to infinity, $b_n$ in $[a,\beta]$, and global maximizing pairs. Reflect pairs at $b_n=\beta$ if needed so that $r_n\ge s_n$; for $b_n < \beta$ this ordering is mandatory by Section 3. By compactness take a convergent subsequence with $b_n\to b$, $r_n\to r$, $s_n\to s$.

If $r,s>0$, derivatives of $\Phi$ converge uniformly in a neighborhood to those of $\psi$. The limit satisfies (S1), so $r,s\ge m_0$. If $s=0$ and $r>0$, nonpositivity of the interaction and logarithmic terms gives $\limsup\Phi\le h(r)-1$. Since $U_d\ge0$, necessarily $r=1$. The case $r=s=0$ gives $\limsup\Phi\le-1$ and is impossible. These are all cases because $r\ge s$. Therefore, for $m < m_0$ and any $\epsilon_1$ as in Section 3.5, every global maximum, for all sufficiently large $d$ uniformly in $b$ in $[a,\beta]$, either has $r,s\ge m$ or lies in $r\ge1-\epsilon_1$, $s$ near zero.

Sections 3.4 and 3.5 show that every active slope is strictly negative for $b$ in $[a,\beta)$. The compact maximum-envelope derivative formula then shows $U_d$ is strictly decreasing on $[a,\beta)$. For any closed subinterval ending below $\beta$ the active slopes are bounded away from zero, so the usual locally Lipschitz envelope integration justifies strictness. Continuity extends the strict minimum to $\beta$.

It remains to exclude $b$ near zero, where the boundary-phase argument required a positive lower bound on $b$. By strict decrease of $P$ and (S4), $\max(P(0),0)>\max(P(\beta),0)$. By continuity choose $a$ in $(0,\beta)$ small enough that $\max(P(a),0)>\max(P(\beta),0)$. Uniform convergence (S5) then gives $U_d(b)>U_d(\beta)$ for every $b$ in $[0,a]$ once $d$ is sufficiently large. Combining this exclusion with strict decrease on $[a,\beta)$ proves that $\beta$ is the unique global minimizer on $[0,\beta]$. Reflection completes the theorem on $[0,B]$.


## 4. Small-budget classification at arbitrary fixed premium

### Scope and notation

The weak-premium theorem lets the premium tend to zero. Here the budget tends to zero at any fixed finite positive premium, with uniform control of every feasible allocation near the transition.

Put \(\lambda=2\alpha\ge0\), \(d=\alpha_f-\alpha>0\), and write the two allocations as
\[
 b=(B-A)/2,\qquad c=(B+A)/2,\qquad -B\le A\le B.
\]
Thus \(A=0\) is balanced and \(A=\pm B\) are one-sided. Define
\[
 U(B,A;\lambda,d)=\max_{0\le r,s\le1}\Phi(B,A;r,s),
\]
\[
 \Phi=h(r)+h(s)-\lambda rs
 +r\log(1-b+b e^{-ds})+s\log(1-c+c e^{-dr})-1,
 \qquad h(x)=x(1-\log x).
 \tag{SB1}
\]
Maximizing the matching rate is equivalent to minimizing \(U\). The value is even in \(A\).

Let \(w\ge0\) be the unique solution of \(we^w=\lambda\), and put \(q=e^{-w}\); then \(q=e^{-\lambda q}\). For \(z>0\) set
\[
 E=e^{-z},\quad k=1-E,\quad L=1-(1+z)E,\quad
 t(z)=\frac{z}{e^z-1},\quad R(z)=1-t(z).
 \tag{SB2}
\]
Here \(0 < t(z) < 1\), \(R\) increases strictly from zero to one, and \(L=kR>0\).

### Theorem SB-A: all allocations, away from the subcritical threshold

Fix \(\lambda\ge0\) and \(d>0\). For all sufficiently small positive budgets \(B\), the complete minimizing allocation set is as follows.

1. If \(\lambda=0\), it is exactly \(A=\pm B\).
2. If \(0 < \lambda < e\), put \(z=dq\). It is exactly \(A=\pm B\) when
   \[
    R(z)^2 < 1-w,
    \tag{SB3}
   \]
   and exactly \(A=0\) when the inequality is reversed.
3. If \(\lambda\ge e\), it is exactly \(A=0\).

The smallness requirement may depend on \((\lambda,d)\); it is uniform when the fixed parameters range over a compact subset of one of the indicated strict regimes. Item 2 deliberately excludes equality; Theorem SB-B treats its complete nearby phase boundary.

For each fixed \(0 < \lambda < e\), the equation
\[
  R(z_0)^2=1-w
  \quad\Longleftrightarrow\quad
  w=2t(z_0)-t(z_0)^2
  \tag{SB4}
\]
has exactly one positive solution. Define \(d_0=z_0/q\).

### Theorem SB-B: the exact finite-budget boundary and every equality optimizer

For every fixed \(0 < \lambda < e\), there exist \(\epsilon>0\), an open interval \(I\) containing \(d_0\), and a real-analytic function
\[
 d_{\mathrm{crit}}:(-\epsilon,\epsilon)\longrightarrow I,
 \qquad d_{\mathrm{crit}}(0)=d_0,
 \tag{SB5}
\]
such that for every \(0 < B < \epsilon\) and \(d\in I\), the complete minimizing set of (SB1) is
\[
\begin{array}{c|c}
 d < d_{\mathrm{crit}}(B)&\{-B,B\}\\
 d=d_{\mathrm{crit}}(B)&\{-B,0,B\}\\
 d>d_{\mathrm{crit}}(B)&\{0\}.
\end{array}
\tag{SB6}
\]
Every noncanonical allocation \(0 < |A| < B\) is strictly worse throughout this neighborhood, including on the equality curve. In particular this theorem is a global optimization statement over the full feasible allocation interval, not merely a comparison of balanced and one-sided values.

The boundary has an explicit first derivative. In the following expression \(z=z_0\), \(t=t(z_0)\):
\[
 q\,d_{\mathrm{crit}}'(0)
 =-\frac{z^2\{t^2z+3t^2+2tz-t-z\}}
 {4(1-t)(t+z)(t+z-1)(1+2t-t^2)}.
 \tag{SB7}
\]
All denominator factors in (SB7) are positive. Its numerator may change sign; no universal direction of the first budget correction is asserted. The curve and the all-allocation conclusion are jointly real analytic in \(\lambda\) near each fixed \(0 < \lambda < e\), so these local patches form a well-defined small-budget transition surface over every compact subcritical baseline interval.

### 4.1. The homogeneous maximum and localization

At \(B=A=0\), (SB1) is \(h(r)+h(s)-\lambda rs-1\). For \(\lambda>0\), all maximizers are interior. The entropy derivative excludes zero, and if \(r=1,s>0\), the inward derivative improves the value; similarly for \(s=1\). The stationary equations are
\[
 r=e^{-\lambda s},\qquad s=e^{-\lambda r}.
 \tag{SB8}
\]
The diagonal solution is uniquely \((q,q)\). For an asymmetric solution \(r>s\), put \(u=\lambda(r-s)/2>0\). The equations imply
\[
 \lambda r=u(\coth u+1),\quad
 \lambda s=u(\coth u-1),\quad
 \log\lambda=\log(u/\sinh u)+u\coth u.
 \tag{SB9}
\]
The last right-hand side has derivative \(1/u-u/\sinh^2u>0\), limit one at zero, and tends to infinity. Therefore asymmetric stationary points exist precisely when \(\lambda>e\), and then there are exactly two, related by reflection. Their Hessian determinant is positive because
\[
 \lambda^2rs=(u/\sinh u)^2 < 1.
\]
The Hessian is negative definite there. When \(\lambda>e\), the diagonal is a saddle because its antisymmetric Hessian eigenvalue is \((w-1)/q>0\). Thus the two asymmetric points are exactly all homogeneous maxima. For \(0 < \lambda\le e\), the diagonal is the only stationary point and hence the unique maximum. At \(\lambda=0\), the maximum is uniquely \((1,1)\).

As \(B\to0\), the perturbation in (SB1) tends to zero uniformly on the compact square, uniformly for \(|A|\le B\) and \(d\) in a fixed compact interval. Consequently every maximum approaches the appropriate homogeneous maximizing set. This follows directly from the strict gap between the maximizing set and the compact complement of any chosen neighborhood.

For \(\lambda < e\), the diagonal Hessian is negative definite. The analytic implicit-function theorem gives a unique analytic stationary branch near \((q,q)\), as a function of \((B,A,d)\) near \((0,0,d_*)\) for any fixed finite \(d_*>0\). Localization makes this the unique global branch for physical small budgets. If \(\lambda=0\), the baseline point lies at the corner \((1,1)\), but the potential is analytic on a larger positive-coordinate neighborhood; the same implicit branch exists. For physical \(B>0,d>0\), the strict-interiority lemma forces each global maximum into the open square. Localization and uniqueness then identify it with that branch. No unphysical optimizer is being selected by the analytic extension.

### 4.2. The subcritical quadratic coefficient

Assume \(\lambda < e\), and set
\[
 r=q(1+X+Y),\qquad s=q(1+X-Y),\qquad z=dq.
\]
Divide the potential by \(q\) and disregard additive constants. The homogeneous quadratic terms are
\[
 -(1+w)X^2-(1-w)Y^2.
\]
Expanding the two logarithms to total degree two in \((B,A,X,Y)\), the linear displacement terms are
\[
 -B(k+zE)X+A(k-zE)Y,
\]
and the direct quadratic allocation term is \(-k^2(B^2+A^2)/4\). Hence the maximizing first-order displacement is
\[
 X=-\frac{k+zE}{2(1+w)}B+O((|B|+|A|)^2),\qquad
 Y=\frac{k-zE}{2(1-w)}A+O((|B|+|A|)^2).
 \tag{SB10}
\]
The optimized analytic value therefore has expansion
\[
 U(B,A)=C(B)+q\,c_2(w,z)A^2+O((|B|+|A|)^3),
\]
\[
 c_2(w,z)=\frac14\left\{\frac{L^2}{1-w}-k^2\right\}
 =\frac{k^2}{4(1-w)}\{R(z)^2-(1-w)\}.
 \tag{SB11}
\]
The analytic remainder permits differentiation. If \(c_2 < 0\), then \(U_{AA} < 0\) throughout the physical interval for small \(B\), so strict concavity and evenness force precisely the two endpoint minima. If \(c_2>0\), strict convexity and evenness force precisely the balanced minimum. For \(w=0\), \(0 < R(z) < 1\) gives \(c_2 < 0\) for every fixed finite \(z>0\).

Monotonicity and the endpoints of \(R\) prove uniqueness in (SB4). They also show \(\partial_d c_2(w,dq)>0\) at the threshold.

### 4.3. A negative optimized quartic coefficient at every subcritical threshold

This is the step that rules out a thin intervening interval of noncanonical optimizers. Merely using (SB11) would not do so.

Analyticity and the symmetry \(A\mapsto-A\) yield
\[
 U(B,A;d)=G(B,A^2;d)
 \tag{SB12}
\]
for an analytic \(G\) near the origin. Its coefficient of \(A^4\) at \(B=0\) is computed from the optimized potential, not by keeping the exposures fixed.

At \(B=0\), write
\[
 X=xA^2+O(A^4),\qquad Y=yA+O(A^3).
\]
The coefficient of \(A^2\) in \(\Phi/q\) is
\[
 -(1-w)y^2+Ly-k^2/4,
\]
so \(y=L/[2(1-w)]\). The coefficient of \(A^4\) before maximizing in \(x\) is
\[
\begin{aligned}
 Q(x,y)={}&-(1+w)x^2
 +x\{y^2+Ez^2y-kEz/2-k^2/4\}-y^4/6\\
 &-Ez^2(z+3)y^3/6
 +E\{z^2(k-E)+2kz\}y^2/4\\
 &+k^2(k-3Ez)y/12-k^4/32.
\end{aligned}
\tag{SB13}
\]
An equivalent finite coefficient-extraction identity is

\[
 Q(x,y)=[A^4]\bigl[\mathcal H(R)+\mathcal H(S)-wRS
 +R\log(1+\tfrac A2(1-Ee^{-z(S-1)}))
 +S\log(1-\tfrac A2(1-Ee^{-z(R-1)}))\bigr],
\]
where \(R=1+xA^2+yA\), \(S=1+xA^2-yA\), and \(\mathcal H(T)=T(1+w-\log T)\). The notation \([A^4]\) means the fourth Taylor coefficient at zero. Terms of order \(A^3\) in \(Y\) cancel by the first-order stationary equation, so this coefficient correctly gives the optimized quartic after maximizing the strictly concave quadratic in \(x\).

At the threshold, put \(t=z/(e^z-1)\). Then
\[
 w=2t-t^2,\qquad k=\frac z{t+z},\qquad y=\frac{k}{2(1-t)}.
\]
Expanding the finite identity and maximizing in \(x\) gives
\[
 c_4=-\frac{t k^4\,N(t,z)}{192(1-t)^4(1+2t-t^2)},
 \tag{SB14}
\]
\[
\begin{aligned}
 N(t,z)={}&4(1-t)(2t^2-t+1)z^2\\
 &+12t(1-t)(t^2-t+1)z\\
 &+t^2(8-17t+16t^2-6t^3).
\end{aligned}
 \tag{SB15}
\]
The coefficient in \(U\) is \(q c_4\). Every factor in its denominator is positive. Both quadratic polynomials in the first two lines of (SB15) are positive. For \(u=1-t\in(0,1)\), the remaining cubic is
\[
 8-17t+16t^2-6t^3
 =1+u+2u(1-u)+6u^3>0.
\]
Thus \(c_4 < 0\) for **every** subcritical threshold, not just for a numerical range of parameters.

It follows that \(G_{vv}(0,0;d_0)=2q c_4 < 0\). By continuity, \(G\) remains strictly concave in \(v=A^2\) on a full neighborhood. The physical interval is \(0\le v\le B^2\). Consequently its minima occur only at the two endpoints, and every interior \(v\) is strictly above the lesser endpoint value. This proves the all-allocation exclusion needed for Theorem SB-B.

### 4.4. The analytic equality curve

Define
\[
 \Delta(B,d)=U(B,B;d)-U(B,0;d)=G(B,B^2;d)-G(B,0;d).
\]
Since \(G\) is analytic, \(H(B,d)=\Delta(B,d)/B^2\) extends analytically to \(B=0\), with \(H(0,d)=q c_2(w,dq)\). At \((0,d_0)\), \(H=0\) and \(H_d>0\). The analytic implicit-function theorem therefore gives a unique local zero \(d_{\mathrm{crit}}(B)\). Shrinking the neighborhood makes \(H_d>0\) throughout. Thus below the curve the one-sided unmatched value is smaller, above it the balanced value is smaller, and on the curve they coincide. Strict concavity in \(v\) proves the equality list in (SB6).

For completeness, the coefficient of \(BA^2\) in \(U/q\), at the threshold, is
\[
 c_3=\frac{t z^3(t^2z+3t^2+2tz-t-z)}
 {8(1-t)^2(t+z)^3(1+2t-t^2)},
\]
while
\[
 \partial_z c_2=\frac{t z(t+z-1)}{2(1-t)(t+z)^2}.
\]
Since \(H_B=q c_3\) and \(H_d=q^2\partial_zc_2\), the derivative \(d_{\mathrm{crit}}'(0)=-c_3/(q\partial_zc_2)\) gives (SB7). The inequality \(t+z-1>0\) follows from \(t+z=z/(1-e^{-z})>1\).

### 4.5. Supercritical baselines: a strict cusp selects the balanced allocation

Suppose \(\lambda>e\). Let \((r_+,s_-)\), with \(r_+>s_-\), be the unique ordered homogeneous maximizer. For \(0 < A\le B < 1\), the strict orientation lemma in Section 2 says every global maximizer satisfies \(r>s\). Localization therefore puts every such maximizer near \((r_+,s_-)\), uniformly in the entire positive half-interval.

At \(B=A=0\), the allocation derivative evaluated at that ordered point is
\[
 \Phi_A=\frac12\{r_+(1-e^{-ds_-})-s_-(1-e^{-dr_+})\}>0.
 \tag{SB16}
\]
The inequality follows because \((1-e^{-dx})/x\) strictly decreases for \(x>0\). Continuity keeps \(\Phi_A\) strictly positive at every active maximizer, uniformly over \(0 < A\le B\), for small enough \(B\). The maximum value is locally Lipschitz in the allocation, and the elementary maximum-envelope formula gives positive derivatives wherever it is differentiable in the positive half-interval. Absolute continuity then implies strict increase on every nontrivial subinterval, including from zero by continuity. Thus \(U\) is strictly increasing on the positive half-interval, and evenness gives the unique minimum \(A=0\).

### 4.6. The critical baseline: balanced is still uniquely optimal for every fixed premium

Now \(\lambda=e\), \(q=e^{-1}\). This case cannot be justified by inverting the full homogeneous Hessian. Write
\[
 r=q+X+Y,\qquad s=q+X-Y.
\]
The \(X\)-second derivative at the homogeneous maximum is \(-4e < 0\), so maximize out \(X\) by the analytic implicit-function theorem to obtain a local analytic reduced potential \(f(B,A,Y)\). By localization, all global maxima are represented by this reduction for small budgets. Reflection gives \(f(B,-A,-Y)=f(B,A,Y)\).

At zero allocation the homogeneous reduced potential is
\[
 f(0,0,Y)=f(0,0,0)-\frac{Y^4}{24q^3}+O(Y^6).
 \tag{SB17}
\]
The mixed derivative is
\[
 f_{AY}(0,0,0)=1-(1+dq)e^{-dq}=L>0.
 \tag{SB18}
\]
Analyticity, symmetry and (SB17) imply, in a sufficiently small fixed neighborhood,
\[
 f_Y(B,A,Y)=A\{L+o(1)\}
              +Y\,O(B+|A|+Y^2),
 \tag{SB19}
\]
\[
 f_A(B,A,Y)=Y\{L+o(1)\}+O(A).
 \tag{SB20}
\]
The constants and the vanishing terms are uniform there. For clarity, these are honest analytic estimates: subtract \(f_Y(B,A,0)\), which is odd in \(A\), and divide the remainder by \(Y\); its restriction at \(B=A=0\) is \(O(Y^2)\). The second estimate follows by the same division, using oddness of \(f_A(B,A,0)\) in \(A\).

Take any physical \(0 < A\le B\) and any maximizing branch. Strict orientation gives \(Y>0\). It is interior, so \(f_Y=0\). Since \(L>0\), (SB19) and \(|A|\le B\) give
\[
 A\le C(B+Y^2)Y.
 \tag{SB21}
\]
All maximizing \(Y\)'s tend uniformly to zero by localization. Therefore \(A/Y\to0\) uniformly over every physical positive allocation and every active branch as \(B\to0\). Equation (SB20) now implies \(f_A>0\) at all such maximizers. The same envelope argument as above yields strict increase in \(A>0\); the unique optimum is balanced.

This proof covers the possibility of a unique diagonal branch, two broken-symmetry branches, or an internal transition in the balanced inner problem. It requires no assumption of a unique inner branch and does not infer concavity of a maximum envelope.


## 5. The two-parameter singular window

### 5.1. Parameters and statement

Let $q=\exp(-1)$, let $d>0$ be the flexibility premium, and use

\[
B=\zeta d,\qquad \lambda=2\alpha=e+(\kappa-\zeta)d^2,
\qquad b=\tfrac d2(\zeta-a),\quad c=\tfrac d2(\zeta+a),
\qquad 0\leq a\leq\zeta.
\tag{C1.1}
\]

Thus $\kappa=\zeta+\tau$ if the baseline is written $\lambda=e+\tau\,d^2$. Reflection gives the other half of the allocation interval. For every fixed compact interval $I$ contained in $(0,\infty)$ and compact interval $J$ in the real line, the physical constraints hold for all sufficiently small $d$, uniformly for $(\zeta,\kappa)$ in $I\times J$.

Write

\[
U_d(a;\zeta,\kappa)=\max_{0\leq r,s\leq1}
\{h(r)+h(s)-\lambda rs+r\log H_b(s)+s\log H_c(r)-1\},
\tag{C1.2}
\]

where $h(x)=x(1-\log x)$, $H_p(x)=1-p+p \exp(-d\,x)$. Minimizing $U$ maximizes the actual limiting matching rate. The exact formula is inherited, not new.

**Theorem A (entire critical window, including its singular seam).** There is a unique function $\kappa_c(\zeta,d)$ for all positive $\zeta$ locally uniformly and all sufficiently small positive $d$, such that the complete global allocation set is:

* $\kappa>\kappa_c$: only $b=B/2$;
* $\kappa < \kappa_c$: exactly $b=0,B$;
* equality: exactly $b=0,B/2,B$.

For any compact $I\times J$ as above these assertions hold with a common sufficiently small upper bound on $d$. The threshold is continuously differentiable and piecewise real analytic, with

\[
\kappa_c(\zeta,d)=qK(\zeta/q)+O(d).
\tag{C1.3}
\]

The explicit increasing function $K:(0,\infty)\to (-1/2,\infty)$ is the inverse of the function $Z_c$ below:

\[
t(k)=
\begin{cases}
\frac34\bigl(8k+3+\sqrt{16k+9}\bigr),&-\frac12 < k\leq0,\\
\frac34\bigl(4k+3+\sqrt{16k^2+40k+9}\bigr),&k\geq0,
\end{cases}
\quad
Z_c(k)=\sqrt{t(k)}\,[t(k)/3-2k].
\tag{C1.4}
\]

It is equivalently and more stably specified by the following parametric graph:

\[
\begin{array}{ll}
0 < t\leq9/2:&
 k=\dfrac{2t-3-\sqrt{9+6t}}{12},\qquad
 Z=\dfrac{\sqrt t\,[3+\sqrt{9+6t}]}6,\\[5pt]
t\geq9/2:&
 k=\dfrac{t(2t-9)}{6(2t+3)},\qquad
 Z=\dfrac{4t^{3/2}}{2t+3}.
\end{array}
\tag{C1.5}
\]

At the meeting point

\[
Z_0=\frac9{2\sqrt2},\qquad K(Z_0)=0,\quad
K'(Z_0)=\frac1{3\sqrt2},\quad
K''(Z_0-)=\frac2{81},\quad K''(Z_0+)=\frac8{81}.
\tag{C1.6}
\]

Consequently the limiting allocation phase boundary is $C^1$ but not $C^2$. This is not a claim that every individual model value is analytic through a pitchfork.

**Theorem B (one more order).** Let $k=K(\zeta/q)$, set $v_E=q^2 \sqrt{t(k)}$, and set $v_B^2=6q^4 \max(k,0)$. Then, locally uniformly in positive $\zeta$,

\[
\kappa_c(\zeta,d)=qK(\zeta/q)+d\,L(\zeta)+O(d^2),
\tag{C1.7}
\]

where

\[
L(\zeta)=
\frac{-q^4\zeta^2/2+2\zeta v_E(q^3/3+q^2\zeta/2)
 +(q\zeta/4)(v_E^2-v_B^2)}{v_E^2-v_B^2}.
\tag{C1.8}
\]

The value of the formula at the seam is its common continuous value. The physical baseline boundary is therefore

\[
\lambda_c=e+d^2[qK(B/(qd))-B/d]+d^3L(B/d)+O(d^4)
\tag{C1.9}
\]

on the stated bounded positive ratio windows. Formula (C1.9) does **not** assert uniform control when $B/d$ tends to zero or infinity.

### 5.2. Uniform normal form, with fifth-order coefficient

At $d=0$, the homogeneous potential with $\lambda=e$ has the unique global maximizer $(q,q)$. The homogeneous calculation in Section 4.1 applies: the asymmetric stationary equation would be
$1=\log(u/\sinh u)+u\,\coth u$, whose right-hand side is strictly increasing from 1 for $u>0$. Boundary maxima are excluded by entropy derivatives. Uniform convergence on the compact square therefore places all maximizers in a common small neighborhood of $(q,q)$, uniformly on parameter compacts.

Set $r=q+t+x$, $s=q+t-x$. The derivative in $t$ has nonzero slope $-4/q$ at the origin. The analytic implicit function theorem produces its unique locally maximizing solution $t=T(x,d,a,\zeta,\kappa)$. All global maxima lie on this branch. The homogeneous Taylor expansion has a strictly negative reduced quartic coefficient, while the first perturbation is the symmetric term $-\kappa\,d^2\,r\,s$. Hence

\[
\Psi_d(x)-\Psi_d(0)
\leq-cx^4+Cd^2x^2+Cd^3|x|
\tag{C2.1}
\]

on a fixed small neighborhood. Constants can be chosen uniformly on the parameter compact. At a global maximizer the left side is nonnegative, which gives $x=O(d)$. Also $t=O(x^2+d^2)=O(d^2)$.

Put $x=dv$, $t=d^2u$. Direct Taylor expansion gives the $d^4$ coefficient, up to a constant independent of $a,u,v$,

\[
-2u^2/q+uv^2/q^2-v^4/(6q^3)
-2\kappa qu+\kappa v^2+q^2av/2-q^3a^2/4.
\tag{C2.2}
\]

The maximizing common displacement at leading order is

\[
u_0=v^2/(4q)-\kappa q^2/2.
\tag{C2.3}
\]

Subtract from the reduced potential its exact analytic value at $a=v=0$, and divide by $d^4$. Analytic divisibility follows because the coefficients below order four are independent of $a,v$. The resulting function $G_d$ extends analytically through $d=0$, with

\[
G_d(a,v)=F_q(a,v;\kappa)+dR_1(a,v;\zeta)+O(d^2),
\tag{C2.4}
\]

\[
F_q=-q^3a^2/4+\kappa v^2/2-v^4/(24q^3)+q^2av/2,
\tag{C2.5}
\]

\[
R_1=q^4a^2/4-(q^3/3+q^2\zeta/2)av-q\zeta v^2/8.
\tag{C2.6}
\]

The error estimate in (C2.4) holds with any prescribed finite number of derivatives on bounded $a,v,\zeta,\kappa$ sets. This is a statement about the smooth potential, not about unrestricted differentiability of the maximized value at the seam.

For direct checking, before eliminating $u$ the terms of degree two and three are $-q^2\,\kappa\,d^2$ and $q^3\,\zeta\,d^3/2$. Substitution of (C2.3) into the fifth-order coefficient is sufficient: the correction to $u$ cannot affect this order because the derivative of the fourth-order coefficient vanishes at $u_0$.

The exact simultaneous reflection gives $G_d(-a,-v)=G_d(a,v)$. For $a>0$, the exact orientation lemma from Section 2 puts every maximum at $v>0$; for $a=0$, restriction to $v\ge 0$ preserves the maximum.

### 5.3. Complete minimization of the universal polynomial envelope

Use dimensionless variables

\[
k=\kappa/q,\qquad A=a/q,\qquad Z=\zeta/q,\qquad v=q^2z.
\]

Then the limiting maximized value divided by $q^5$ is

\[
F_k(A)=-A^2/4+
\max_{z\geq0}\{kz^2/2-z^4/24+Az/2\}.
\tag{C3.1}
\]

For $A>0$ the maximizing root is unique and satisfies

\[
z^3/6-kz=A/2,\qquad
z>\sqrt{6\max(k,0)}.
\tag{C3.2}
\]

The derivative of the cubic is strictly positive on this branch. For $A=0$, the maximum is at $z=0$ if $k\le 0$, and at $\sqrt{6k}$ if $k>0$. In particular,

\[
F_k(0)=\tfrac32\max(k,0)^2.
\tag{C3.3}
\]

The envelope identities on $A>0$ are

\[
F_k'(A)=(z-A)/2,\qquad
F_k''(A)=-1/2+\frac1{4(z^2/2-k)}.
\tag{C3.4}
\]

The second derivative is strictly decreasing in $A$. If $k\le -1/2$, it is negative for every $A>0$, and $F_k'(0)=0$; hence the value strictly decreases. If $k>-1/2$, it initially strictly increases: for $k>0$ its right derivative at zero is positive; for $-1/2 < k < 0$ its second derivative at zero is positive; and for $k=0$ its leading increase is proportional to $A^(4/3)$. Since its second derivative decreases and its derivative eventually becomes negative, it has exactly one interior maximum and no interior minimum. Thus the only minimizers on $[0,Z]$ can be the endpoints.

At the nonzero endpoint, let $t=z^2$; equation (C3.2) gives $Z=\sqrt{t}(t/3-2k)$. Substituting it into the value gives the following exact factorizations:

\[
F_k(Z)-F_k(0)=
\begin{cases}
-\dfrac{t}{72}\{2t^2-(24k+9)t+72k^2+36k\},&k\leq0,\\[3pt]
-\dfrac{t-6k}{72}\{2t^2-(12k+9)t-18k\},&k\geq0.
\end{cases}
\tag{C3.5}
\]

For $-1/2 < k\le 0$, the quadratic has exactly one positive root; for $k>0$, it has exactly one root above $6k$. These roots are precisely (C1.4). The sign is positive before and negative after the root. This proves the entire limiting diagram, including all ties.

The parameterization (C1.5) follows by solving the equality for $k$. Both $k(t)$ and $Z(t)$ increase strictly on their respective domains; their ranges join at $(k,Z)=(0,9/(2\sqrt{2}))$. Hence the inverse $K$ exists. Differentiation, or implicit differentiation of (C3.5), gives (C1.6). Near the ends,

\[
K(Z)=-\tfrac12+\tfrac1{12}Z^2+O(Z^4)\quad(Z\downarrow0),
\qquad
K(Z)=\tfrac1{24}Z^2-\tfrac12+O(Z^{-2})\quad(Z\to\infty).
\tag{C3.6}
\]

These are limits of the universal diagram only; they do not extend the exact finite-$d$ uniformity beyond compact ratio windows.

### 5.4. Why exact finite-premium optima remain at the endpoints

Uniform value convergence alone would not imply exact endpoint optimality. The following local stability argument supplies the missing step.

Away from $(a,\kappa)=(0,0)$, every limiting oriented maximizing branch is nondegenerate. The implicit function theorem and compactness give a unique exact branch and convergence of its derivatives. For $\kappa>0$, the value has a strictly positive right allocation derivative at $a=0$. For $-q/2 < \kappa < 0$, it is even analytic near $a=0$ with strictly positive second allocation derivative. Those properties persist. At every nonzero endpoint that is limiting-optimal, the allocation derivative is strictly negative. That property also persists.

The only additional work is a neighborhood of $a=\kappa=0$. At that limiting point the reduced quartic has the unique nonnegative maximum $v=0$; a compact value gap therefore places every maximizing magnitude in one common small $v$ neighborhood when $a,\kappa,d$ are sufficiently small. For each fixed small $d$, simultaneous reflection and analyticity decompose the stationarity equation exactly as

\[
\partial_vG_d=v\,P(v^2,a^2)+a\,Q(v^2,a^2),
\tag{C4.1}
\]

where, uniformly nearby, $P_y < 0$, $Q>0$, and $Q_y$ is bounded; at $d=0$, $P=\kappa-v^2/(6q^3)$ and $Q=q^2/2$. For positive sufficiently small $v$,

\[
\partial_v\{\partial_vG_d/v\}
=2vP_y+a(2Q_y-Q/v^2) < 0.
\tag{C4.2}
\]

At positive $a$, the expression divided by $v$ tends to positive infinity at zero and is negative at a common small upper boundary after shrinking the parameter neighborhood. Thus there is exactly one positive stationary point, it is a strict maximum, and it is the exact oriented global maximum by localization.

Moreover $\partial_v G_d>0$ on $0\le v\le 2qa$ when $a>0$ and all three $a,\kappa,d$ are sufficiently small: the positive $aQ$ term dominates $vP$ there. Hence the maximizing root has $v>2qa$. From (C2.4) and simultaneous reflection,

\[
\partial_aG_d=-q^3a/2+q^2v/2+O(d)(a+v)
\tag{C4.3}
\]

uniformly in this neighborhood. It is strictly positive at that root. The exact optimized value is therefore strictly increasing for small positive $a$, even when the balanced inner branch is at its pitchfork. This avoids claiming false $C^2$ envelope convergence at the singular seam.

To finish globally, fix a limiting parameter pair. Its only global minimizing candidates are the endpoints, with strictly larger values on every closed set separated from those endpoints. If its unique minimizer is the one-sided endpoint, the endpoint slope is strictly negative and uniform convergence excludes all other points. If its balanced endpoint is a minimizer, the local arguments above make it the unique minimizer in a common small endpoint neighborhood. At a coexistence parameter both endpoint arguments apply, and compact gaps exclude every interior point. A finite cover of the compact parameter rectangle supplies a uniform small upper bound on $d$. This proves exact endpoint exhaustiveness; it does not assume global concavity of the original envelope.

### 5.5. Existence, regularity, and expansion of the exact threshold

Let $\Delta_d(\zeta,\kappa)=U_d(\zeta)-U_d(0)$, divided by $d^4$. At $d=0$,

\[
\partial_\kappa\Delta_0=(v_E^2-v_B^2)/2>0
\tag{C5.1}
\]

on the limiting equality graph, with a uniform positive lower bound on compact positive $\zeta$ intervals. The one-sided endpoint maximizing branch is analytic and nondegenerate. At the balanced endpoint, the potential is even in $v$, and

\[
\partial_vG_d(0,v)=v\{A_d(\zeta,\kappa)+v^2C_d(v^2)\},
\quad C_d(0) < 0,
\quad A_d=\kappa-q\zeta d/4+O(d^2).
\tag{C5.2}
\]

There is one nonnegative maximizing magnitude: zero if $A_d\le 0$, and the unique positive root if $A_d>0$. Its optimized value is continuously differentiable, analytic on each side, and has the form $\text{positive analytic factor}\, (A_d)_+^2$ above its analytic diagonal value. These facts also follow by solving analytically for $v^2$ from the bracket in (C5.2). They imply uniform $C^1$ convergence in the parameter $\kappa$, including the pitchfork.

Consequently (C5.1) persists in a neighborhood of the equality graph. Opposite endpoint signs on a pair of nearby brackets and strict monotonicity give exactly one root; the $C^1$ implicit function theorem proves (C1.3). Piecewise analyticity follows from the two analytic expressions for the balanced value. The endpoint principle from Section 5.4 converts these comparisons into the exact global allocation classification.

At first order in $d$, the optimized endpoint correction is $R_1(a,v)$ evaluated at the limiting maximizing branch. This remains valid at $\kappa=0$ because its maximizing magnitude tends to zero and its extra optimized value is quadratic in the perturbation of $A_d$. Thus

\[
\Delta_d=\Delta_0+d\{q^4\zeta^2/4-
\zeta v_E(q^3/3+q^2\zeta/2)
-q\zeta(v_E^2-v_B^2)/8\}+O(d^2).
\tag{C5.3}
\]

Division by the positive derivative (C5.1) gives (C1.7)--(C1.8), including a uniform $O(d^2)$ error across the seam. The quadratic positive-part representation of the balanced value has a uniformly Lipschitz first derivative, which is enough for this Taylor remainder; no second-derivative continuity is asserted.

### 5.6. The meeting of allocation coexistence and the balanced pitchfork

The exact balanced inner bifurcation is the analytic graph $A_d(\zeta,\kappa)=0$. Its leading equation is

\[
\kappa_b(\zeta,d)=q\zeta d/4+O(d^2).
\tag{C6.1}
\]

The two analytic equations $A_d=0$ and $\Delta_d$ computed against the diagonal balanced branch have a nonsingular Jacobian in $(\zeta,\kappa)$ at

\[
(\zeta_0,\kappa_0,d)=(9q/(2\sqrt2),0,0).
\tag{C6.2}
\]

Indeed the derivative of $A$ in $\kappa$ is 1, its derivative in $\zeta$ is zero at $d=0$, and the derivative of the endpoint difference in $\zeta$ is $-3q^4/(4\sqrt{2})$. Thus the intersection continues as a unique real-analytic curve. Its first terms, obtained from (C2.6) and (C6.1), are

\[
\zeta_p(d)=\frac{9q}{2\sqrt2}
 +q^2\left(-\frac{81}{4}+\frac{3\sqrt2}{8}\right)d+O(d^2),
\tag{C6.3}
\]

\[
\kappa_p(d)=\frac{9q^2}{8\sqrt2}\,d+O(d^2).
\tag{C6.4}
\]

On one side the balanced optimum has equal exposures; on the other it has two reflected unequal exposure maxima. At the meeting point, the allocation response has a leading $a^(4/3)$ rise. The one-sided second-derivative jump is nonzero at $d=0$, varies continuously on the two analytic branches, and the intersection is transverse by (C6.2). It therefore remains nonzero for every sufficiently small $d$: the exact coexistence boundary is $C^1$ and is not $C^2$ at this intersection. These statements describe an inner degeneracy of the matching variational formula, not a third type of allocation outside the canonical three.


## 6. All ratio limits and the complete near-critical budget sequence

### 6.1. A uniform statement without a ratio restriction

Let $q=\exp(-1)$, let $B,d>0$, and write

\[
\epsilon=B+d,\qquad \theta=B/\epsilon,\qquad \rho=d/\epsilon=1-\theta,
\qquad \lambda=e+\epsilon^2T.
\tag{J1.1}
\]

The allocation coordinate is $y=(c-b)/B$ in $[0,1]$. Thus $y=0$ is balanced and $y=1$ is one-sided.

**Theorem C (all-ratio critical boundary).** There are an $\epsilon_0>0$ and a uniquely defined boundary $\lambda_c(B,d)$ for $0 < B,d$, $B+d < \epsilon_0$, with the following properties. For each finite $M$, after decreasing $\epsilon_0$ if necessary, every physical parameter in the entire band

\[
|\lambda-e|\leq M(B+d)^2
\tag{J1.2}
\]

has precisely these global matching-rate maximizers:

* $\lambda>\lambda_c(B,d)$: balanced only;
* $\lambda < \lambda_c(B,d)$: the two one-sided allocations only;
* equality: precisely the two one-sided allocations and the balanced allocation.

Uniformly over **all** positive ratios $B/d$,

\[
\lambda_c(B,d)=e+H_2(B,d)+H_3(B,d)+O((B+d)^4),
\tag{J1.3}
\]

where the explicit homogeneous terms are

\[
H_2(B,d)=d^2\{qK(B/(qd))-B/d\},\qquad
H_3(B,d)=d^3L(B/d).
\tag{J1.4}
\]

Here $K$ and $L$ are the explicit functions in the Section 5. The formula extends continuously to the axes, with

\[
\begin{aligned}
H_2(0,d)&=-qd^2/2,& H_3(0,d)&=q^2d^3/6,\\
H_2(B,0)&=B^2/(24q),& H_3(B,0)&=B^3/(12q).
\end{aligned}
\tag{J1.5}
\]

At an axis the physical allocation problem itself can be degenerate. The axis values in (J1.5) are limits of the positive-parameter decision boundary, not additional competing allocations at $B=0$ or a nontrivial decision at $d=0$.

The error in (J1.3) means a single finite constant works for all $0 < \theta < 1$ and all sufficiently small $\epsilon$. In particular, $B/d$ may tend to zero or infinity at an arbitrary rate. This is stronger than taking a pointwise limit in the ratio after proving a compact-ratio theorem.

### 6.2. A common smooth potential for the three charts

Use the exact entropy potential from the Section 5. Its global maximizers localize at $(q,q)$ as $\epsilon$ tends to zero, uniformly for $\theta\in [0,1]$ and bounded $T$. With $r=q+t+x,s=q+t-x$, the common displacement can again be eliminated analytically. The same quartic coercivity argument gives $x=O(\epsilon)$ and $t=O(\epsilon^2)$ uniformly. Put $x=\epsilon\,v$ and subtract the exact reduced value at $y=v=0$ before dividing by $\epsilon^4$.

The resulting reduced function is analytic in $\epsilon,\theta,T,y,v$ on a neighborhood of every compact set of bounded rescaled variables. At $\epsilon=0$ it is

\[
G_0(y,v)=
-\frac{q^3\rho^2\theta^2y^2}{4}
+\frac{(T+\theta\rho)v^2}{2}
-\frac{v^4}{24q^3}
+\frac{q^2\rho^2\theta yv}{2}.
\tag{J2.1}
\]

The simultaneous reflection is $(y,v)\to (-y,-v)$. For positive $B,d$ and $y>0$, the exact orientation lemma requires $v>0$; at $y=0$ the nonnegative restriction keeps the full maximum. The maximizing $v$ remains in a common bounded set.

For angles in any closed subinterval of $(0,1)$, set

\[
\zeta=\theta/\rho,\qquad
\kappa=\zeta+T/\rho^2,\qquad d=\epsilon\rho.
\tag{J2.2}
\]

The compact-ratio theorem applies directly. It gives endpoint exhaustiveness, a unique phase boundary, its $C^1$ and piecewise analytic regularity, and its expansion. It remains to justify uniform statements in neighborhoods of $\theta=0$ and $\rho=0$.

### 6.3. The zero-budget chart: exact division by the square of imbalance

Near $\theta=0$, one can equivalently use the previous coordinates $\zeta=B/d$ near zero. At the limiting phase boundary $\kappa=-q/2$, the oriented inner maximum is the **nondegenerate** diagonal point $v=0$. In a fixed neighborhood of this parameter, analytic elimination of the inner maximum gives an even analytic allocation value

\[
W_d(a)=W_d(0)+C_2(\zeta,\kappa,d)a^2
+C_4(\zeta,\kappa,d)a^4+O(a^6).
\tag{J3.1}
\]

The limiting coefficients, as $\zeta,d$ tend to zero, satisfy

\[
C_2(0,\kappa,0)=-q^3/4-q^4/(8\kappa),
\qquad
C_4(0,-q/2,0) < 0.
\tag{J3.2}
\]

For example, expanding the cubic optimizer gives at $\kappa=-q/2$
$C_4=-q/24$. Only its strict negative sign is needed. Also

\[
\partial_\kappa C_2(0,-q/2,0)=q^2/2>0.
\tag{J3.3}
\]

Because of (J3.1), the quotient

\[
\frac{W_d(\zeta)-W_d(0)}{\zeta^2}
\tag{J3.4}
\]

extends analytically to $\zeta=0$. The derivative in (J3.3) makes its zero a unique analytic boundary $\kappa_c(\zeta,d)$ through $(0,0,-q/2)$.

This analytic extension alone is not enough for global allocation classification. The strict sign $C_4 < 0$ implies that $W_d'(a)/a$, as a function of $a^2$, is strictly decreasing on $0\le a\le \zeta$ when $\zeta$ is small. Therefore the value has no interior local minimum: it can increase throughout, decrease throughout, or first increase and then decrease. Its only possible global minima are $a=0,\zeta$, with all ties decided by (J3.4).

For bounded effective detunings outside a small neighborhood of $-q/2$, the same zero-budget chart is complete. At negative detunings bounded away from zero, the sign of $C_2$ is uniformly strict, giving monotonicity in $a^2$. At positive detunings bounded away from zero, the oriented optimizer is uniformly positive and the allocation derivative is positive. In a neighborhood of zero detuning, the exact stationarity decomposition $\partial_v G=vP(v^2,a^2)+aQ(v^2,a^2)$ from Section 5 proves strict positive allocation derivative for all sufficiently small positive $a$. These compact cases cover every bounded detuning interval, including its inner pitchfork.

The analytic boundary has the expansion

\[
\kappa_c(\zeta,d)=qK(\zeta/q)+dL(\zeta)+O(d^2)
\tag{J3.5}
\]

uniformly down to $\zeta=0$. In particular,

\[
\kappa_c(0,d)=-q/2+q^2d/6+O(d^2).
\tag{J3.6}
\]

There is no pole in $L$ at zero: its apparent quotient singularity cancels. To check it explicitly, use the parameter $r\in [0,1/\sqrt{3}]$ for the negative branch:

\[
K=\frac{-1+3r^2}{2(1-r^2)^2},\quad
Z=\frac{\sqrt6\,r}{(1-r^2)^2},\quad \zeta=qZ.
\tag{J3.7}
\]

Then

\[
\frac{L(qZ)}{q^2}
=\frac{8r^4-3\sqrt6r^3-10r^2+15\sqrt6r+2}
{12(1-r^2)^3},
\tag{J3.8}
\]

which tends to $1/6$ at zero.

### 6.4. The zero-premium chart: exact division by premium squared

Near $\rho=0$ it is convenient to use $\epsilon=B$ and $\rho=d/B$; this is a different radial coordinate but is uniformly comparable to $B+d$. Put $\lambda=e+\epsilon^2 T$ and $y=(c-b)/B$. Near the limiting phase boundary

\[
T_0=1/(24q),
\tag{J4.1}
\]

the oriented inner maximum is positive and nondegenerate, with limiting $v_0=\sqrt{6q^3T}$. Consequently the oriented branch and its value are analytic in $\epsilon,\rho,T,y$, including $\rho=0$.

At zero premium the potential is independent of allocation. Its first premium derivative is the common term $-B\,r\,s$, also independent of allocation. Therefore the difference between the branch value at $y$ and at $y=0$ is **exactly analytically divisible by $\rho^2$**, for each small $\epsilon$. The quotient at $\epsilon=\rho=0$ is

\[
D_0(y;T)=q^2v_0y/2-q^3y^2/4.
\tag{J4.2}
\]

Its second derivative in $y$ is $-q^3/2$, uniformly strictly negative. The exact quotient remains strictly concave, proving that only $y=0,1$ can minimize. Its endpoint difference vanishes at (J4.1), and its derivative in $T$ is positive. Thus the phase boundary extends uniquely and analytically through the zero-premium chart.

For positive $T$ bounded away from zero, the same analytic division and strict concavity apply uniformly, not merely near (J4.1). For $T$ near or below zero there may be an inner degeneracy; it must not be passed through an unjustified analytic maximizing branch. Instead write the smooth reduced potential itself as

\[
G_\epsilon(v,y;\rho,T)=G_\epsilon(v,0;\rho,T)
+\rho^2 J_\epsilon(v,y;\rho,T).
\tag{J4.3}
\]

The divisibility statement is still exact before maximization. At $\epsilon=\rho=0$,

\[
J_0(v,y;0,T)=q^2yv/2-q^3y^2/4.
\tag{J4.4}
\]

The nonnegative homogeneous maximizing magnitude is the continuous function $v_0(T)=\sqrt{6q^3 \max(T,0)}$. Compactness and uniqueness of that magnitude give uniform convergence of all oriented maximizing magnitudes to $v_0(T)$ as $\epsilon,\rho$ tend to zero. This includes $T=0$.

Applying the elementary two-sided envelope inequalities to (J4.3) shows that

\[
\rho^{-2}\{W_\epsilon(y)-W_\epsilon(0)\}
\longrightarrow q^2yv_0(T)/2-q^3y^2/4
\tag{J4.5}
\]

uniformly for $y\in [0,1]$ and $T$ in a bounded interval below a sufficiently small positive constant. Choose that constant so that $v_0(T) < q/4$. On $y\le 1/2$, the limiting value exceeds its value at 1 by a common positive margin. On $y\ge 1/2$, the normalized allocation slope at every maximizing magnitude is strictly negative, by (J4.4) and convergence. The exact value is then strictly decreasing on this latter interval, using the envelope inequalities even if the maximizing point is not unique. Thus the one-sided endpoint is the unique minimum, with no hidden interior optimum near the degenerate inner branch.

These arguments cover every bounded $T$ interval in this chart. They are the additional ingredient needed to extend a local phase-boundary continuation into the all-allocation assertion (J1.2).

For the cubic correction use the positive-branch parameter $y_*=\sqrt{t}$ from Section 5 (unrelated to the allocation coordinate in (J4.2)). Then

\[
Z=\frac{4y_*^3}{2y_*^2+3},\qquad
\frac{L(qZ)}{q^2}
=\frac{y_*^2(12y_*^3-2y_*^2+9y_*+6)}{9(2y_*^2+3)}.
\tag{J4.6}
\]

It follows that $L(\zeta)/\zeta^3 \to  1/(12q)$. This is the zero-premium value of $H_3$ in (J1.5).

### 6.5. Gluing and the uniform remainder

The middle chart, the zero-budget chart, and the zero-premium chart cover the compact angular interval $\theta\in [0,1]$. On chart overlaps their phase boundaries are the same unique zero of the same exact endpoint difference, so they agree; there is no choice of competing continuations. Every chart proves the full endpoint restriction, including off-boundary parameters in a bounded rescaled detuning interval.

In the common radial variable $\epsilon=B+d$, write the boundary as

\[
\lambda_c=e+\epsilon^2\{T_2(\theta)+\epsilon T_3(\theta)+O(\epsilon^2)\}.
\tag{J5.1}
\]

The middle chart gives

\[
T_2(\theta)=\rho^2qK(\theta/(q\rho))-\theta\rho,
\qquad T_3(\theta)=\rho^3L(\theta/\rho).
\tag{J5.2}
\]

The two analytic endpoint charts show that both expressions extend to the axes and that the remainder is uniform there. On the middle chart the only loss of analyticity is the already-proved balanced pitchfork seam; its value is a smooth positive analytic factor times a squared positive part. Its first derivative is uniformly Lipschitz, so the same second-order remainder in the normalized boundary holds across it. A finite subcover gives one bound on the remainder in (J5.1). This proves (J1.3), not only a sequence-wise statement.

### 6.6. Strict convexity of the universal allocation boundary

The parameterization (J3.7) gives

\[
K'(Z)=r/\sqrt6,\qquad
K''(Z)=\frac{(1-r^2)^3}{6(1+3r^2)}>0.
\tag{J6.1}
\]

On the positive branch, with $y_*=\sqrt{t}\ge 3/\sqrt{2}$,

\[
K'(Z)=\frac{2y_*^2-3}{12y_*},\qquad
K''(Z)=\frac{(2y_*^2+3)^3}{48y_*^4(2y_*^2+9)}>0.
\tag{J6.2}
\]

The first derivatives agree at the seam. Thus $K$ is globally strictly convex, although its second derivative jumps there.

Let $H(Z)=K(Z)-Z$. It starts at $H(0)=-1/2$ with derivative $-1$ and has exactly one minimum. Solving $K'=1$ on the positive branch gives

\[
y_m=3+\sqrt{42}/2,\quad
Z_m=6+13\sqrt{42}/14,\quad
K(Z_m)=11/4+3\sqrt{42}/7,
\tag{J6.3}
\]

\[
H_m=-13/4-\sqrt{42}/2.
\tag{J6.4}
\]

The limiting phase test for fixed $\tau$ in $\lambda=e+\tau\,d^2$ is

\[
\text{balanced}\quad\Longleftrightarrow\quad \tau/q>H(B/(qd)).
\tag{J6.5}
\]

Consequently the reentrant band is exactly

\[
-13/4-\sqrt{42}/2 < \tau/q < -1/2.
\tag{J6.6}
\]

Within this band the equation $H(Z)=\tau/q$ has exactly two positive roots, selected respectively on its strictly decreasing and strictly increasing branches. As budget grows, the sequence is one-sided, balanced, one-sided. If $\tau/q < H_m$, balanced is never optimal; at equality it is co-optimal at the single budget $qZ_m\,d$. If $\tau/q\ge -1/2$, there is exactly one positive root and the sequence is balanced then one-sided. These root descriptions include rigorous root counts and branch selection; they are not a renaming of the original continuous allocation optimization.

Numerically $qH_m=-2.3876738170608407...$ and $qZ_m=4.4211128230711527...$.

### 6.7. Exact finite-premium reentrance across the entire physical budget interval

The limiting test in (J6.5) can be strengthened to an exact classification. Fix any finite compact range of $\tau$. For sufficiently small positive $d$, define

\[
h_d(\zeta)=\kappa_c(\zeta,d)-\zeta,
\tag{J7.1}
\]

including its analytic zero-budget extension. On any fixed compact positive-budget-ratio interval it is $C^1$ and piecewise analytic. To obtain strict convexity, $C^1$ convergence alone is insufficient. The balanced values on its two pitchfork sides each have analytic continuations, as obtained by solving for the squared inner displacement. The two corresponding endpoint-difference equations have their $\kappa$ derivative bounded below by a positive constant. Analytic implicit-function theorems therefore give two analytic phase-boundary continuations, with uniform convergence of their second derivatives. On the two sides of the moving seam these converge respectively to the strictly positive expressions (J6.1)--(J6.2), divided by $q$; their first derivatives agree at the seam. Near ratio zero the analytic chart has the same strict positivity. Hence $h_d$ is strictly convex on every fixed compact ratio interval for sufficiently small $d$, including through its $C^1$ seam.

Choose a fixed ratio bound large enough that it contains all possible crossings for the prescribed compact $\tau$ range. The zero-premium chart proves one-sided optimality at all larger ratios with sufficiently small $B+d$: in that chart $T=(\lambda-e)/B^2=\tau/\zeta^2$ tends uniformly to zero, while its allocation boundary tends to the strictly positive value $1/(24q)$. In the common radial coordinates the corresponding normalized detuning is $\tau/(1+\zeta)^2$, with the same zero limit. Thus there are no additional large-ratio transitions. For budgets bounded away from zero, say $B\in [\delta,1]$, the fixed-budget argument of Section 9.2 remains uniform when $\lambda-e=O(d^2)$. At $(r,s)=(q,q)$, its normalized allocation slope on $0\le b\le B/4$ is at least $q^3 \delta/2$, and its normalized value difference from the one-sided endpoint on $B/4\le b\le B/2$ is at least $3q^3 \delta^2/16$. The detuning perturbation is common to all allocations; uniform localization preserves these positive gaps. This gives one-sided optimality there and covers the full physical interval $0 < B\le 1$, not only a compact ratio window.

Take the fixed ratio bound just chosen, large enough also to contain a neighborhood of $q Z_m$. On this interval there is a unique minimum of $h_d$ at $\zeta_m(d)$. The separately proved one-sided regimes outside the interval exclude any additional transition for the prescribed detuning range. Define

\[
\tau_m(d)=h_d(\zeta_m(d)),\qquad \tau_0(d)=h_d(0).
\tag{J7.2}
\]

Their expansions are

\[
\tau_0(d)=-q/2+q^2d/6+O(d^2),
\tag{J7.3}
\]

\[
\zeta_m(d)=qZ_m-q^2\left(\frac{439}{2}+\frac{4979\sqrt{42}}{147}\right)d+O(d^2),
\qquad
\tau_m(d)=qH_m+q^2\left(\frac{931}{12}+\frac{2011\sqrt{42}}{168}\right)d+O(d^2).
\tag{J7.4}
\]

The first formula follows by differentiating the exact stationary equation $h_d'(\zeta_m(d))=0$; the second is the value expansion at its limiting minimum. Both use the positive analytic branch, away from the pitchfork seam. In particular $L(q Z_m)=q^2(931/12+2011 \sqrt{42}/168)$.

**Theorem D (exact full-budget reentrance).** For $\lambda=e+\tau\,d^2$, uniformly over every fixed compact $\tau$ range and all sufficiently small $d$, the following exhaustive classification holds on $0 < B\le 1$:

1. $\tau < \tau_m(d)$: one-sided is uniquely optimal up to reflection at every positive budget.
2. $\tau=\tau_m(d)$: one-sided is optimal everywhere; at exactly $B=d\,\zeta_m(d)$ the balanced allocation joins the two endpoints.
3. $\tau_m(d) < \tau < \tau_0(d)$: exactly two budgets $0 < B_-(\tau,d) < B_+(\tau,d) < 1$ exist. Only the endpoints optimize below $B_-$ and above $B_+$; only the balanced allocation optimizes between them; precisely the canonical three optimize at either boundary.
4. $\tau\ge \tau_0(d)$: exactly one positive transition budget $B_+(\tau,d)$ exists. Balanced is uniquely optimal below it; the endpoints are the only optima above it; all three tie at it. At $\tau=\tau_0(d)$ the zero-budget limiting equality produces no second positive threshold.

For fixed $\tau$ away from the two limiting threshold levels and for its simple roots $Z_-,Z_+$ of $H(Z)=\tau/q$, the positive transition budgets satisfy

\[
B_\pm(\tau,d)=qdZ_\pm+O(d^2).
\tag{J7.5}
\]

The equalities and inequalities in Theorem D concern all continuous allocations, not merely a comparison of the two canonical designs. The endpoint-exhaustiveness results from the three charts are indispensable here.


## 7. Near-full budgets and reentrance at fixed finite parameters

### 7.1. Endpoint optimality persists on an open near-full-budget interval

**Theorem NF.** Fix any finite \(\lambda=2\alpha\ge0\) and any finite \(d>0\). There is \(\delta>0\) such that for every \(1-\delta < B\le1\), the complete matching-optimal allocation set is
\[
 \operatorname*{argmax}_{0\le b\le B}\eta(b,B-b)=\{0,B\}.
 \tag{NF1}
\]
No restriction away from the homogeneous bifurcation \(\lambda+d=e\) is needed.

**Proof.**

Write
\[
 U(B,b)=\max_{r,s\in[0,1]}\Phi(B,b;r,s),
\]
\[
 \Phi=h(r)+h(s)-\lambda rs
 +r\log(1-b+b e^{-ds})
 +s\log(1-(B-b)+(B-b)e^{-dr})-1.
 \tag{NF2}
\]
At \((B,b)=(1,0)\), the potential reduces exactly to
\[
 h(r)+h(s)-(\lambda+d)rs-1.
\]
Its global maximizing set \(\mathcal M_0\) is a nonempty compact subset of \((0,1)^2\). Every point satisfies
\[
 r=e^{-(\lambda+d)s},\qquad s=e^{-(\lambda+d)r},
\]
so in particular \(r,s\ge e^{-(\lambda+d)}>0\), whether there is one maximum or two.

Differentiate with respect to the allocation \(b\), keeping \(B\) fixed. At \((1,0)\),
\[
 \partial_b\Phi
 =s(e^{dr}-1)-r(1-e^{-ds}).
 \tag{NF3}
\]
For all \(r,s>0\), this is strictly positive, since
\[
 e^{dr}-1>dr,\qquad 1-e^{-ds} < ds.
\]
There is also the explicit uniform margin on \(\mathcal M_0\)
\[
 \partial_b\Phi
 \ge\frac{d^2}{2}sr^2
 \ge\frac{d^2}{2}e^{-3(\lambda+d)}=:m_0>0.
 \tag{NF4}
\]
The first inequality uses \(e^x-1-x\ge x^2/2\) and \(x-(1-e^{-x})\ge0\).

The potential and its allocation derivative are jointly continuous on the physical compact domain for fixed finite parameters. Indeed all logarithm arguments are at least \(e^{-d}\). Upper semicontinuity of the maximizing correspondence, or the elementary compact-gap argument, now supplies positive \(\delta_0,\epsilon\) such that at every global maximizer for
\[
 1-\delta_0\le B\le1,\qquad 0\le b\le\epsilon,
\]
its allocation derivative is at least \(m_0/2\). Shrink \(\epsilon\) and \(\delta_0\) if necessary so this rectangle is physical and \(\epsilon < B/2\).

For each such \(B\), the maximum envelope is Lipschitz in \(b\). At almost every \(b\), its derivative is an active derivative, hence at least \(m_0/2\). Integration gives
\[
 U(B,b)\ge U(B,0)+(m_0/2)b,
 \qquad 0\le b\le\epsilon.
 \tag{NF5}
\]
This step does not presume that the active inner branch is unique, including at the critical homogeneous intensity.

Proposition FB in Section 8 gives
\[
 U(1,b)>U(1,0),\qquad 0 < b < 1.
\]
Its gap has a positive minimum \(\gamma\) on the compact interval \([\epsilon,1/2]\). Uniform continuity of \(U\) therefore makes
\[
 U(B,b)-U(B,0)>\gamma/2
\]
for \(B\) sufficiently close to one and every \(\epsilon\le b\le B/2\). Combining this with (NF5) rules out all \(0 < b\le B/2\). Reflection rules out the remaining interior half. Both endpoints have equal value by symmetry. This proves (NF1). \(\square\)

The proof separates two necessary mechanisms: all active endpoint slopes have a common positive lower bound, and all splits separated from the endpoints have a compact strict value gap. A pointwise strict full-budget inequality alone would not justify the near-full-budget statement.

### 7.2. The initial slope of the small-budget phase boundary is negative near criticality

For fixed \(0 < \lambda < e\), the small-budget theorem supplies an analytic critical premium \(d_{\mathrm{crit}}(B;\lambda)\), with \(d_{\mathrm{crit}}(0;\lambda)=d_0(\lambda)\). Let \(z>0\) parameterize its zero-budget value by
\[
 t=\frac{z}{e^z-1},\qquad
 w=2t-t^2,\qquad q=e^{-w},\qquad
 \lambda=we^w,\qquad d_0=z/q.
 \tag{R1}
\]
The exact derivative proved in the small-budget calculation is
\[
 q\,\partial_Bd_{\mathrm{crit}}(0;\lambda)
 =-\frac{z^2(t^2z+3t^2+2tz-t-z)}
 {4(1-t)(t+z)(t+z-1)(1+2t-t^2)}.
 \tag{R2}
\]
As \(z\downarrow0\),
\[
 t=1-z/2+z^2/12+O(z^4),\qquad
 w=1-z^2/4+O(z^3),\qquad q\longrightarrow e^{-1}.
\]
The numerator in braces in (R2) tends to two. The product in the denominator is \(2z^2+O(z^3)\). Therefore
\[
 \lim_{\lambda\uparrow e}\partial_Bd_{\mathrm{crit}}(0;\lambda)=-e.
 \tag{R3}
\]
In particular this derivative is strictly negative for every \(\lambda\) in some nonempty open interval immediately below \(e\).

The same parameterization gives the useful matching relation
\[
 d_0(\lambda)\sim\sqrt{2e(e-\lambda)}
 \quad\text{as }\lambda\uparrow e,
 \tag{R4}
\]
because \(e-\lambda=e z^2/2+O(z^3)\) and \(d_0=e z+O(z^3)\). This is an asymptotic description of the zero-budget curve; it does not by itself extend the small-budget theorem uniformly to simultaneous critical scalings.

### 7.3. Three open budget regimes for the same finite model parameters

**Theorem R (allocation reentrance).** There exists a nonempty open set of finite parameter pairs \((\lambda,d)\), with \(0 < \lambda < e\) and \(d>0\), for which there are three disjoint nonempty open budget intervals, in increasing order,
\[
 I_1\subset(0,1),\quad I_2\subset(0,1),\quad I_3\subset(0,1),
 \qquad \sup I_1 < \inf I_2 < \sup I_2 < \inf I_3,
\]
such that the complete optimal allocation sets are
\[
\begin{array}{c|c}
 B\in I_1&\{0,B\}\\
 B\in I_2&\{B/2\}\\
 B\in I_3&\{0,B\}.
\end{array}
 \tag{R5}
\]
One may choose \(I_1=(0,\epsilon_1)\) and \(I_3=(1-\epsilon_3,1)\). Thus for one and the same finite baseline and finite premium, increasing the flexibility budget can change the strict optimum from one-sided to balanced and then back to one-sided.

**Proof.**

Choose any fixed \(\lambda_0 < e\) sufficiently close to \(e\) that (R3) makes the initial phase-curve derivative negative. Analyticity gives \(\eta>0\) on which
\[
 \partial_B d_{\mathrm{crit}}(B;\lambda_0) < 0,
 \qquad 0\le B\le\eta,
\]
and the full small-budget phase theorem applies. Shrink \(\eta\) so all critical premiums remain positive. Choose any \(B_m\in(0,\eta)\) and any premium strictly between the two critical values:
\[
 d_{\mathrm{crit}}(B_m;\lambda_0) < d_* < d_0(\lambda_0).
 \tag{R6}
\]
At sufficiently small positive budgets, continuity gives \(d_* < d_{\mathrm{crit}}(B;\lambda_0)\), so exactly the two one-sided allocations are optimal. At \(B=B_m\), the strict reverse inequality in (R6) makes the balanced allocation uniquely optimal, and the same holds on an open interval around \(B_m\). Both statements classify the full allocation interval by the small-budget theorem.

Theorem NF, applied to the same fixed pair \((\lambda_0,d_*)\), gives an open interval immediately below budget one on which exactly the two one-sided allocations are optimal. Shrink the three budget intervals to make them disjoint and ordered. This proves (R5).

Finally choose an interior point in each of the first two budget intervals. All defining inequalities above are strict, and the small-budget critical surface is jointly analytic in the baseline near \(\lambda_0\). Hence they persist for \((\lambda,d)\) in an open neighborhood of \((\lambda_0,d_*)\). The near-full-budget theorem holds separately for every pair in that neighborhood; alternatively its compactness argument can be made uniform on a smaller compact parameter neighborhood. The reentrance property therefore holds on a nonempty open parameter set. \(\square\)


## 8. Full-budget and degenerate boundaries

**Proposition FB.** If $d>0$ and $\lambda\ge0$, then $\mathcal A(\lambda,d,1)=\{0,1\}$. If $B=0$, the allocation set is $\{0\}$. If $d=0$, every allocation in $[0,B]$ is optimal.

For the nondegenerate full-budget statement put $k=\lambda+d>0$. The two one-sided designs are homogeneous graphs of intensity $k$, so their unmatched fraction is
\[
U(1,0)=\max_{0\le u\le1}\{e^{-ku}+h(u)-1\}.
\tag{FB1}
\]
Choose a maximizing $u_*$. The value at one is $e^{-k}>0$, so $u_*>0$; the coordinate truncation argument in Lemma A1 also gives $u_*\ge e^{-k}$. In the one-sided exposure form preceding the entropy dualization, take both right type exposures equal to $u_*$. For $c=1-b$ this yields
\[
U(b,c)\ge (1-b)e^{-(\lambda+dc)u_*}
       +b e^{-(\lambda+d(c+1))u_*}+h(u_*)-1.
\tag{FB2}
\]
The two exponent rates have $(1-b,b)$-weighted mean $k$. Strict convexity of the exponential gives $U(b,1-b)>U(1,0)$ for $0 < b < 1$. Reflection makes the endpoint values equal. This proves the full optimizer list, including $\lambda=0$.

For a quantitative bound, the difference in the exponential terms equals
\[
e^{-ku_*}\{(1-b)e^{bdu_*}+b e^{-(1-b)du_*}-1\}.
\]
The centered two-point random variable in braces has variance $b(1-b)d^2u_*^2$ and absolute value at most $du_*$. Taylor's integral remainder for the exponential therefore gives
\[
\eta(1,0)-\eta(b,1-b)
\ge \tfrac12 b(1-b)d^2 e^{-(3k+d)}>0.
\tag{FB3}
\]
Indeed $e^{-(k+d)u_*}u_*^2\ge e^{-(3k+d)}$. This bound is conservative and is not a finite-$n$ assertion. The $B=0$ case has a singleton feasible set. When $d=0$, every conditional edge probability is $\lambda/n$, independently of the allocation, proving the remaining degeneracy claim.

For $\lambda=0$, $0 < B < 1$, and arbitrary positive $d$, these boundary arguments do not establish the full optimizer set. The small-budget theorem covers each fixed positive premium near $B=0$, while the unrestricted zero-baseline face remains part of the open problem.


## 9. Retained weak-premium classification at fixed baseline

In the sparse random matching model, let $a=\alpha\ge0$, $d=\alpha_f-\alpha>0$, and $B\in(0,1)$. Write the two allocations as $b$ and $c=B-b$. The weak-premium regime has a global classification over the entire allocation interval:

- If $2a < e$, the only maximizers of the asymptotic matching rate are $b=0,B$ for all sufficiently small $d$, uniformly in $B$. The same classification holds at $2a=e$ for each fixed $B$ as $d\downarrow0$.
- If $2a>e$, for all sufficiently small $d$ there is a unique real-analytic threshold $B_{\mathrm{crit}}(a,d)\in(0,1)$, with
  \[
  B_{\mathrm{crit}}(a,d)=\frac{2(r-s)}{3r-s}+O(d),
  \]
  where $(r,s)$ with $r>s$ is the asymmetric solution of $r=e^{-2as}, s=e^{-2ar}$. Below the threshold $b=B/2$ is the unique maximizer. Above the threshold $b=0,B$ are the only maximizers. At equality precisely these three allocations maximize the matching rate.

### 9.1. Inherited formula and homogeneous optimizers

Use the exact entropy reduction from Section 2, which follows from Ameen–Sentenac–Yu's asymptotic matching-rate formula. Let $h(z)=z(1-\log z)$ with $h(0)=0$, $H_q(z)=1-q+qe^{-dz}$, and $\lambda=2a$. The unmatched fraction is
\[
U_d(b)=\max_{r,s\in[0,1]} \Phi_{d,b}(r,s),\qquad
\Phi_{d,b}=h(r)+h(s)-\lambda rs+r\log H_b(s)+s\log H_c(r)-1 .
\tag{W1}
\]
The allocation problem is minimization of $U_d$. The value is symmetric under $b\leftrightarrow c$.

At $d=0$ and $\lambda>0$, maximizers are interior. The derivative of entropy diverges at zero and the inward derivative at one is strict when the other variable is positive. Stationarity is $r=e^{-\lambda s},s=e^{-\lambda r}$. The diagonal solution is unique. If $r>s$, set $x=\lambda r$, $y=\lambda s$, and $u=(x-y)/2>0$. Since $x/y=e^{x-y}$,
\[
x=u(\coth u+1),\qquad y=u(\coth u-1),\qquad
\log\lambda=\log(u/\sinh u)+u\coth u .
\tag{W2}
\]
The derivative of the right side is $1/u-u/\sinh^2u>0$, its limit at zero is $1$, and it is unbounded. Thus an asymmetric pair exists exactly when $\lambda>e$, and is unique with the specified ordering. The Hessian determinant at any stationary point is $(1-xy)/(rs)$. On the asymmetric solution, $xy=(u/\sinh u)^2 < 1$ and the Hessian is negative definite. If $\lambda>e$, the diagonal solution has $x=y>1$ and is a saddle. The two asymmetric solutions therefore exhaust the global maximizers in this regime. If $0 < \lambda\le e$, the only global maximizer is diagonal, even at the singular case $\lambda=e$. At $\lambda=0$ the unique maximizer is $(1,1)$.

### 9.2. A diagonal baseline, including the singular one

Uniformly on the full box and allocation interval, Taylor expansion gives
\[
\Phi_{d,b}(r,s)=\Phi_{0,b}(r,s)-Bd\,rs+d^2G_b(r,s)+O(d^3),\qquad
G_b(r,s)=\frac{rs}{2}[b(1-b)s+c(1-c)r].
\tag{W3}
\]
This expansion can be differentiated with respect to $b$ with a uniform error bound. In particular,
\[
\partial_b\Phi_{d,b}=d^2rs[(c-\tfrac12)r-(b-\tfrac12)s]+O(d^3).
\tag{W4}
\]

Let $(q,q)$ denote the unique homogeneous maximizer. Uniform convergence in (W3) and compactness imply that all maximizers in (W1) are uniformly close to $(q,q)$ as $d\downarrow0$, across all $b$. For $0\le b\le B/4$ the coefficient in (W4) at $(q,q)$ is at least $q^3B/2$. It remains strictly positive at every maximizer for all sufficiently small $d$, uniformly over that interval. Indeed the positivity holds throughout a common small neighborhood of $(q,q)$. Fix an optimizer at any smaller allocation and evaluate its objective at a larger allocation within the same interval to see that $U_d$ is strictly increasing there.

For $B/4\le b\le B/2$, use an optimizer at $b=0$ as a feasible comparison in (W1). The coefficient of the difference between its objective at $b$ and at $0$ approaches
\[
G_b(q,q)-G_0(q,q)=q^3b(B-b)>0
\]
uniformly on this closed interval. Equation (W3) gives $U_d(b)>U_d(0)$ for all its points when $d$ is sufficiently small. This proves the first classification by reflection, and does not require inversion of the Hessian at $\lambda=e$.

When $\lambda < e$, the Hessian at the unique homogeneous optimum is negative definite. For all $b,c\ge0$ with $b+c\le1$ and all sufficiently small $d$, the maximizing point lies in a common neighborhood on which the Hessian remains uniformly negative. If $\lambda=0$ and $dB>0$, the optimizing point is again interior. In (W1), entropy excludes zero and the derivative at one is strictly negative when the other coordinate is positive, since at least one of the two positive-budget logarithmic contributions has a strictly negative derivative or value there. The maximizing branch therefore satisfies the envelope calculation below throughout $0 < b < B$. It gives strict concavity of $U_d$ uniformly in $B$, and symmetry again gives the unique pair of endpoint minimizers.

### 9.3. An asymmetric baseline

For $\lambda>e$, all maximizers for small $d$ lie in two small disjoint neighborhoods of the reflected homogeneous maximizers, uniformly in $b$. This follows again from compactness and (W3). The Hessian is uniformly negative definite on small convex neighborhoods of both points. The implicit function theorem and compactness of the allocation interval give one smooth critical branch in each neighborhood for small $d$, with the respective orderings of $r,s$ preserved.

For $b < c$ and $B < 1$, the branch with $r>s$ gives the global maximum. To see this directly, put $g(z)=\log H_b(z)-\log H_c(z)$. If $\ell_q(z)=qe^{-dz}/H_q(z)$, then
\[
g''(z)=d^2(\ell_b(z)-\ell_c(z))(1-\ell_b(z)-\ell_c(z)) < 0
\]
for $z>0$, using $b < c$ and $\ell_b+\ell_c < 1$. The latter follows from $\ell_q(z)\le q$, and holds also at $B=1$ unless $(b,c)=(0,1)$. Since $g(0)=0$, $g(z)/z$ strictly decreases. Swapping $r < s$ strictly increases $\Phi_{d,b}$ by (W1), which eliminates the other branch. At $b=c$ both branches give the same value. They also give the same value at $(b,c)=(0,1)$ because the full stationary potential in (W1) is then symmetric in $r,s$. Thus the branch with $r>s$ describes $U_d$ on the closed half interval, uniformly for $B\in[0,1]$.

The envelope is strictly concave on $[0,B/2]$ for small $d$. Write $H$ for the Hessian in $(r,s)$ on this branch. The envelope formula is
\[
U_d''=\partial_b^2\Phi_{d,b}
  -(\nabla_{r,s}\partial_b\Phi_{d,b})^\top H^{-1}
    (\nabla_{r,s}\partial_b\Phi_{d,b}) .
\]
The fixed-coordinate curvature equals $-r[(1-e^{-ds})/H_b(s)]^2-s[(1-e^{-dr})/H_c(r)]^2$, which is uniformly at most $-\kappa d^2$ for some $\kappa>0$. The other term is $O(d^4)$ because the first-order terms of $\partial_b\Phi_{d,b}$ cancel identically, its position gradient is $O(d^2)$, and $H^{-1}$ is bounded. Strict concavity on the half interval and reflection give the three-candidate restriction even at the transition budget.

To compare the two candidates on the half interval, absorb the common $-Bd\,rs$ term into a homogeneous potential with parameter $\lambda+Bd$. Its critical point near $(r,s)$ shifts by $O(d)$ independently of $b$. By the nonsingular Hessian, adding the remaining $d^2G_b+O(d^3)$ terms shifts the point by another $O(d^2)$. The corresponding value at that branch is the same homogeneous value plus $d^2G_b(r,s)+O(d^3)$. Hence
\[
U_d(B/2)-U_d(0)
=\frac{rsB}{4}\left[s-r+\frac B2(3r-s)\right]d^2+O(d^3).
\tag{W5}
\]
For the exact threshold, view the left side as $\Delta(B,d)$. The analytic implicit function theorem on the compact budget interval makes these two branch values real analytic in $(B,d)$ for sufficiently small $|d|$. The same ordered branch represents both values at $B=0$, so $\Delta(0,d)=0$. Its value and first $d$ derivative vanish at $d=0$ for all $B$. Consequently $\Delta(B,d)/(Bd^2)$ extends analytically at $B=0$ and $d=0$, with
\[
\frac{\Delta(B,d)}{Bd^2}\bigg|_{d=0}
=\frac{rs}{4}\left[s-r+\frac B2(3r-s)\right].
\]
The right side has strictly positive slope in $B$, negative value at $0$ and positive value at $1$. These three properties persist uniformly on $[0,1]$ for sufficiently small positive $d$. Thus the quotient has a unique zero in $(0,1)$, analytic in $d$, giving the stated threshold and the complete decision, including its equality case.


### 9.4. Recovery of the earlier critical slice

With $q=e^{-1}$, the previously established slice $\lambda=e$, $B=\zeta d$ corresponds exactly to $\kappa=\zeta$ in Section 5, hence $k=Z$ in the universal phase diagram. Put
\[
w_* = \frac13+\frac{\sqrt2}{2},\qquad
\zeta_* = \frac{q}{24w_*(w_*-1)^2}=9.00849899897125985\ldots.
\tag{W6}
\]
Intersecting $k=Z$ with the positive branch of (C1.5) gives this unique positive crossing. Equivalently, at the one-sided endpoint put $v=\sqrt{6q^3\zeta}\,y$, where $y>1$ obeys $y^3-y=\sqrt{q/(24\zeta)}$. The normalized endpoint-minus-balanced value is $\frac92y^4-3y^2-\frac74$, whose unique zero for $y>1$ is $y^2=w_*$. It changes sign simply as $\zeta$ increases. Thus for each fixed $0 < \zeta < \zeta_*$ balanced is uniquely optimal for sufficiently small $d$; for $\zeta>\zeta_*$ only the two endpoints are optimal. The analytic equality curve near the crossing has precisely the three canonical optimizers. The stronger localization and endpoint-exclusion proofs in Section 5 prove these statements and retain the previous result without counting it as new.


## 10. Reproducibility and mathematical limits

The arguments above are analytic. The accompanying symbolic calculations independently expand the optimized small-budget coefficients, factor the critical endpoint difference, differentiate both sides of the singular seam, verify the fourth- and fifth-order normal form, and check the stationary identities used in Theorem S. High-precision stationary solves check the phase-boundary corrections at selected parameters. These finite computations check algebra and local asymptotics; they do not certify global branch exhaustiveness, uniform quantifiers, or finite-premium optimizer sets. Those statements follow from the localization, ordering, envelope, and compactness arguments in the proofs.

One useful negative check is retained from the earlier analysis. At $\lambda=2$, $d=8$, and $B=0.2$, interval bounds for the exact variational formula give
\[
U(0.09)-2U(0.095)+U(0.10)
\ge 0.00010700972579683053>0.
\tag{N1}
\]
Thus universal concavity even on half the allocation interval is false. The independently replayable secant-majorant interval calculation is supplied separately. It refutes that proof shortcut; it is not a counterexample to canonical allocation optimality. The symbolic and interval runtime assumptions are ordinary computational assumptions, and no theorem-prover verification is claimed.

The uniform critical expansion is valid in the conic band of Theorem C; Theorem D fixes the detuning scale $\lambda=e+\tau d^2$ with bounded $\tau$. Neither result covers arbitrary finite premium. The strong-premium uniqueness threshold in Theorem S is existential and may deteriorate near $\lambda=0$ or $B=1$. Its explicit error bound supplies a computable sufficient condition for the two-design comparison, not an explicit global-uniqueness threshold. The entire unrestricted set $\mathcal A(\lambda,d,B)$, including any possible noncanonical optimum outside the proven regions, remains undetermined.

## References

1. Taha Ameen, Flore Sentenac, and Sophie H. Yu. *Flexibility allocation in random bipartite matching markets: exact matching rates and dominance regimes*. arXiv:2604.02295v2, 2026. [Versioned full text](https://arxiv.org/html/2604.02295v2). Theorems 1 and Corollary 1 provide the exact rate; Theorems 2-5 and Section 3.2 provide the closest allocation comparisons.

2. Daniel Freund, Sébastien Martin, and Jiayu Kamessi Zhao. *Two-Sided Flexibility in Platforms*. arXiv:2404.04709v3, 2026. [Versioned full text](https://arxiv.org/html/2404.04709v3). Section 8 distinguishes the unresolved global question for true matching from the proxy objective. The title and author names follow the versioned source.

3. Antoine Désir, Vineet Goyal, Yehua Wei, and Jiawei Zhang. Sparse Process Flexibility Designs: Is the Long Chain Really Optimal? *Operations Research* 64(2), 416-431, 2016. [doi:10.1287/opre.2016.1482](https://doi.org/10.1287/opre.2016.1482).

4. Yifan Feng, René Caldentey, Linwei Xin, Yuan Zhong, Bing Wang, and Haoyuan Hu. Designing Sparse Graphs for Stochastic Matching with an Application to Middle-Mile Transportation Management. *Management Science* 70(12), 8988-9013, 2024. [doi:10.1287/mnsc.2022.01588](https://doi.org/10.1287/mnsc.2022.01588).
