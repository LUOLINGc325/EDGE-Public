# Path variation and expected switching in online convex optimization

## Uniform perturbation stability and capped work functions

Research manuscript · 29 November 2026

### Abstract

We determine, up to constants depending only on the fixed affine dimension, the minimax dynamic regret of full-information online convex optimization with a uniform expected budget on actual action changes. On every compact convex Euclidean domain of diameter one, for horizon \(T\ge2\), comparator path length \(0\le P\le T-1\), and expected switch budget \(0\le B\le T-1\), the rate is
\[
\Theta_k\!\left(\min\left\{T,\max\left[\sqrt{T(1+P)},\frac{T(1+P)}{B+1}\right]\right\}\right).
\]
The upper bound applies to all convex one-Lipschitz losses with values in \([0,1]\); the lower bound already uses affine losses, so the same rate holds for the normalized twice-smooth convex subclass. For a fixed indicator penalty \(\lambda\ge0\), a separate direct argument gives the rate \(\Theta_k(\min\{T,\sqrt{T(1+P)(1+\lambda)}\})\). The construction combines a capped convex work function with causal maximal coupling of its uniformly perturbed minimizer laws. The central stability statement bounds the total variation of these laws under a convex Lipschitz increment, including boundary atoms and nonsmooth base potentials. The algorithm is an exact sampling and convex-optimization oracle construction; no polynomial-time implementation or dimension-optimal rate is claimed.

### Context and attribution

Expected indicator-switch budgets in static online convex optimization are studied by Sherman and Koren [SK21] and by Agarwal and collaborators [AKST23, AKST24]. We use the corrected later literature when comparing upper bounds: [AKST23, Appendix A] identifies a dependence error in the earlier perturbation-update argument. The independent random-block lower-bound method and maximal coupling remain established tools. Ordinary path-length dynamic regret has the square-root scale described in [ZLZ18]; that result alone does not restrict actual action changes.

The closest recent direct problem statement is Mhaisen and Iosifidis [MI26, v1]. Their general path guarantee has a two-thirds time exponent, while their square-root guarantee concerns the number of comparator changes. We address the original-domain path-length question with a uniform expected cap on the learner's changes. On compact domains, the normalized smooth loss assumptions of [MI26] fall within the class treated here. Their algorithm also adapts to unknown comparator variation, whereas our theorem supplies the known-P frontier. The accessible version is an arXiv preprint whose metadata says it will appear at NeurIPS 2026; no separately verified proceedings version is used.

Work-function infimal convolution, random linear bias, the inactive-cap identity, and the associated forward-cost potential argument have substantial antecedents. In particular, Andrew et al. [ABLMW13, Algorithm 2 and Appendix E, Lemmas 9 and 11] use these ingredients in the comparison of regret and norm-based movement costs. Functional Steiner points of convex work functions are central in Sellke [Sel20]. Objective-perturbation Jacobian comparisons and regularization limits appear in [CMS11, KST12]. We do not claim any of these ingredients separately as new. The additional statement established here is the uniform-ball action-law total-variation estimate, its causal realization as a bound on actual indicator changes, and the resulting complete path/budget frontier. The fixed-noise example in Section 10 explains why reusing a random bias does not supply that indicator guarantee.

The finite-action hard-cap frontier in Altschuler and Talwar [AT21] is an additional formally published comparison. Its hard cap and finite decision set differ from the continuous-domain expected cap here. Literature comparison is limited to the cited accessible sources; it is not a certification of worldwide priority.

### Conventions

All probability measures below are Borel measures. Total variation between probability laws is \(\operatorname{TV}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|\). We work in the affine hull of the action domain and use its Euclidean coordinates. In particular, the dimension \(k\) is intrinsic, not the dimension of an arbitrary embedding. The adversary fixes the entire loss sequence before the learner samples its random seed. The learner observes each full loss function only after choosing that round's action. The comparator may depend on the fixed loss sequence, but not on the learner's seed. The uniform expected budget must hold separately for every allowed fixed loss sequence.

## 1. Exact model and statement

Work in the affine hull of a non-singleton compact convex set `X`, identified isometrically with `R^k`; let its diameter be one. The losses `f_t : X -> [0,1]` are convex, twice continuously differentiable in the neighborhood-extension sense, with Euclidean gradient norm at most one and Hessian between zero and the identity. They are chosen obliviously. A comparator path `u_1,...,u_T` is deterministic and has `sum_{t=2}^T ||u_t-u_{t-1}|| <= P`.

For `c >= 1`, let `U_c` denote uniform probability on the closed Euclidean ball `B_c` in `R^k`. Boundary spheres have Lebesgue probability zero. Set

\[
\delta_k(c)=1-(1-1/c)^k\le k/c.
\]

For a continuous convex `V : X -> R`, define `Q_c(V)` as the distribution of

\[
a_V(g)\in\arg\min_{x\in X}\{V(x)-\langle g,x\rangle\},\qquad g\sim U_c.
\]

The minimizer is unique for Lebesgue-almost every `g`; a Borel minimizer selection on the null exceptional set has no effect on the distribution.

Define the finite domain width constant

\[
w_X=\mathbb E_{U\sim U_1}\max_{x\in X}\langle U,x\rangle.
\]

It is invariant under translation of `X`, is positive for a non-singleton set, and

\[
0< w_X\le\frac{k}{2(k+1)}\le\frac12.
\tag{1}
\]

**Main theorem.** For every `c >= 1` there is a causal randomized strategy, using only the original past full loss functions, satisfying for every allowed fixed loss sequence and every comparator path:

\[
\mathbb E S_T\le (T-1)\delta_k(c),
\tag{2}
\]

\[
\mathbb E\sum_{t=1}^T[f_t(X_t)-f_t(u_t)]
\le c(P+w_X)+T\delta_k(c).
\tag{3}
\]

The actual actions lie in the original `X`. `S_T` counts the indicators `1{X_t != X_{t-1}}`, not distances and not comparator changes. The strategy needs exact convex optimization and action-law coupling oracles; computational efficiency is not claimed and is outside the stated scope.

## 2. The missing stability lemma

**Lemma 1 (uniform bounded perturbations under a convex increment).** Let `V` be any continuous convex function on compact convex `X`. Let `f` be a convex `C^2` function on `X`, with `||grad f|| <= G` and a finite Hessian bound. For `c > 0` and `c >= G`,

\[
\operatorname{TV}(Q_c(V),Q_c(V+f))
\le 1-(1-G/c)^k.
\tag{4}
\]

No differentiability or strong convexity of `V` is required. In particular, the lemma applies to every capped potential used below and includes singular action distributions supported on faces or vertices.

### 2.1 Strongly convex regularization

First suppose `h=V+indicator_X` is `epsilon`-strongly convex as an extended function, for some positive epsilon. Write

\[
A(g)=\arg\min_{x\in X}\{V(x)-\langle g,x\rangle\},\quad
B(q)=\arg\min_{x\in X}\{V(x)+f(x)-\langle q,x\rangle\}.
\]

Both are unique globally defined Lipschitz maps on `R^k`, with Lipschitz constant at most `1/epsilon`. This follows from the strong monotonicity of the subdifferentials, or equivalently from differentiability of the conjugates. In particular `A=grad h*`.

Define the noise transformation

\[
T(g)=g+\nabla f(A(g)).
\tag{5}
\]

It is globally Lipschitz, because `A` is Lipschitz and `grad f` is Lipschitz on the convex compact set `X`. Optimality gives

\[
B(T(g))=A(g).
\tag{6}
\]

Indeed `g` is a subgradient of `h` at `A(g)`; adding `grad f(A(g))` gives a subgradient of `h+f` there. Strict convexity supplies uniqueness. If `T(g_1)=T(g_2)`, equation (6) implies `A(g_1)=A(g_2)` and then (5) implies `g_1=g_2`. Hence `T` is injective.

At almost every `g`, the Lipschitz gradient `A` is differentiable and `DA(g)` is symmetric positive semidefinite. The ordinary chain rule gives

\[
DT(g)=I+H_f(A(g))DA(g).
\]

For positive semidefinite matrices `H` and `M`, Sylvester's determinant identity yields

\[
\det(I+HM)=\det(I+M^{1/2}HM^{1/2})\ge1.
\]

Consequently

\[
\det DT(g)\ge1\quad\text{for almost every }g.
\tag{7}
\]

This argument is valid even when `A(g)` lies on the boundary of `X`: `A` is the gradient of the conjugate of the extended constrained potential, and may have zero eigenvalues or be locally constant. No density of the action law is assumed.

### 2.2 Volume domination and the common submeasure

Let `nu` be uniform probability on `B_c`, and let `mu=T_#nu`. The injective Lipschitz area formula and (7) imply that for every measurable set `E`,

\[
|T(E)|=\int_E|\det DT(g)|\,dg\ge |E|.
\]

Equivalently, for every measurable `D`,

\[
\mu(D)=\frac{|B_c\cap T^{-1}(D)|}{|B_c|}
\le\frac{|D|}{|B_c|}.
\tag{8}
\]

Thus `mu` has a Lebesgue density bounded by `1/|B_c|`. It follows that its restriction `mu|_{B_c}` is a submeasure of both `mu` and `nu`. The displacement bound

\[
\|T(g)-g\|=\|\nabla f(A(g))\|\le G
\]

implies `T(B_{c-G}) subset B_c`, so

\[
\mu(B_c)\ge\frac{|B_{c-G}|}{|B_c|}=(1-G/c)^k.
\tag{9}
\]

By (6), `B_#mu=A_#nu=Q_c(V)`, whereas `B_#nu=Q_c(V+f)`. The pushforward of the common submeasure `mu|_{B_c}` is a common submeasure of these two action laws, with mass at least (9). This proves (4) for strongly convex `V`.

This is an unconditional action-law argument, with the transformed noise measure kept explicit. It never asserts that a noise shifted by an action-dependent gradient retains a prescribed noise distribution. The source law after transformation is explicitly `mu`, with only the proved domination (8); the actual strategy below couples the exact action laws.

### 2.3 Removing the regularization

Fix `x_0 in X` and let

\[
V_\epsilon(x)=V(x)+\frac\epsilon2\|x-x_0\|^2,\qquad \epsilon\downarrow0.
\]

The constant in (4) is independent of epsilon. Both `V_epsilon -> V` and `V_epsilon+f -> V+f` uniformly on `X`.

For any continuous convex `W` on `X`, the conjugate of `W+indicator_X` is finite and locally (indeed globally after fixing coordinates) Lipschitz, because `X` is bounded. Rademacher's theorem gives differentiability almost everywhere. At every differentiability point its subdifferential, which is the minimizer set of `W(x)-< g,x>`, is a singleton. At such a `g`, uniform convergence of the objectives and compactness show that the corresponding unique regularized minimizers converge to this unique minimizer: every convergent subsequence has to minimize the limiting objective.

Hence the two regularized action laws converge weakly to `Q_c(V)` and `Q_c(V+f)` respectively. Total variation is lower semicontinuous under simultaneous weak convergence on a compact metric space. One direct proof is to write TV as the supremum of `int phi d(mu-nu)` over continuous functions `0 <= phi <= 1`, using regularity of finite Borel measures. Every such integral converges; taking the supremum gives

\[
\operatorname{TV}(\mu,\nu)\le\liminf_n\operatorname{TV}(\mu_n,\nu_n).
\]

Passing to the limit proves Lemma 1 in full generality.

The analytic background is finite-dimensional convex duality, Rademacher differentiability and the injective Lipschitz area formula [Rock70, EG15]. In the area formula, the map is Lipschitz and injective; it is not assumed to be a smooth diffeomorphism. The matrix product in (7) need not be symmetric: only its determinant is compared through Sylvester's identity.

## 3. Capping without altering the perturbed minimum

For a continuous convex function `F` on `X`, define its cap

\[
\mathcal C_cF(x)=\min_{y\in X}\{F(y)+c\|x-y\|\},\quad x\in X.
\tag{10}
\]

The minimum exists. `C_cF` is convex by the standard joint-convexity/projection argument, and is `c`-Lipschitz by the triangle inequality. For every `||g|| <= c`,

\[
\min_{x\in X}\{\mathcal C_cF(x)-\langle g,x\rangle\}
=\min_{y\in X}\{F(y)-\langle g,y\rangle\}.
\tag{11}
\]

To see this, jointly minimize over `x,y` and use

\[
c\|x-y\|-\langle g,x-y\rangle\ge(c-\|g\|)\|x-y\|\ge0.
\]

Equality is attainable at `x=y`. If `||g||< c`, any jointly minimizing pair has `x=y`, so the two minimizer sets coincide. In particular

\[
Q_c(\mathcal C_cF)=Q_c(F).
\tag{12}
\]

Equality in (12) ignores only the noise-ball boundary and the almost-everywhere minimizer exceptional sets, all of which have zero `U_c` probability.

## 4. Algorithm and switch accounting

Initialize `V_0(x)=0` on `X`. After observing the original full function `f_t`, update deterministically

\[
V_t=\mathcal C_c(V_{t-1}+f_t).
\tag{13}
\]

At round `t`, the target action law is

\[
q_t=Q_c(V_{t-1}).
\tag{14}
\]

Sample `X_1` from `q_1`. Thereafter sample `X_t` from a maximal coupling of `q_{t-1}` and `q_t`, conditional on the previous action. Because the loss sequence is oblivious and (13) uses full functions rather than sampled gradients, every target law is a deterministic function of the revealed loss history. Induction proves `Law(X_t)=q_t`.

For completeness, a maximal coupling can be implemented at the measure level. With dominating measure `rho=q_{t-1}+q_t`, let the common measure `nu_t` have density `min(dq_{t-1}/drho,dq_t/drho)`. Given `X_{t-1}=x`, retain the action with probability `dnu_t/dq_{t-1}(x)`. Otherwise sample from the normalized residual `q_t-nu_t`. The two residuals are mutually singular. The resulting mismatch probability is exactly `1-nu_t(X)=TV(q_{t-1},q_t)`. The zero-residual case simply retains the action. All measures are Borel on a compact metric space.

By (12) and Lemma 1,

\[
\operatorname{TV}(q_t,q_{t+1})
=\operatorname{TV}\bigl(Q_c(V_{t-1}),Q_c(V_{t-1}+f_t)\bigr)
\le\delta_k(c).
\]

Summing for `t=1,...,T-1` proves (2). `q_{T+1}` may be used in the proof but need not be sampled after the last round.

## 5. Potential telescope and path comparator

Define

\[
\Phi_c(V)=\mathbb E_{g\sim U_c}\min_{x\in X}\{V(x)-\langle g,x\rangle\}.
\tag{15}
\]

For fixed `g`, let `x` minimize `V-g` and `y` minimize `V+f-g`. The minimizing property of `x` implies

\[
\min(V+f-g)-\min(V-g)\ge f(y).
\]

Taking expectations and using the TV bound for `[0,1]` functions gives

\[
\begin{aligned}
\mathbb E_{Q_c(V)}f
&\le\Phi_c(V+f)-\Phi_c(V)
  +\mathbb E_{Q_c(V)}f-\mathbb E_{Q_c(V+f)}f\\
&\le\Phi_c(V+f)-\Phi_c(V)+\delta_k(c).
\end{aligned}
\tag{16}
\]

The expectation in the first term is over the exact original loss, not a surrogate. By (11), `Phi_c(V_t)=Phi_c(V_{t-1}+f_t)`. Summing (16) yields

\[
\mathbb E\sum_{t=1}^T f_t(X_t)
\le\Phi_c(V_T)-\Phi_c(V_0)+T\delta_k(c).
\tag{17}
\]

Every `V_t` is `c`-Lipschitz, and the choice `y=x` in (10) gives `V_t(x)<=V_{t-1}(x)+f_t(x)`. Therefore the deterministic comparator satisfies

\[
\begin{aligned}
V_1(u_1)&\le f_1(u_1),\\
V_t(u_t)&\le V_{t-1}(u_t)+f_t(u_t)\\
&\le V_{t-1}(u_{t-1})+c\|u_t-u_{t-1}\|+f_t(u_t),\quad t\ge2.
\end{aligned}
\]

It follows that `V_T(u_T)<=sum f_t(u_t)+cP`. Since the perturbation has mean zero,

\[
\Phi_c(V_T)\le V_T(u_T)\le\sum_t f_t(u_t)+cP.
\tag{18}
\]

Also `-Phi_c(0)=c w_X`. Combining (17)-(18) proves (3).

To check (1), symmetry of the uniform ball gives

\[
2w_X=\mathbb E\left[\max_{x\in X}\langle U,x\rangle-\min_{x\in X}\langle U,x\rangle\right]
\le\mathbb E\|U\|=\frac{k}{k+1}.
\]

A diameter-realizing pair has distinct projections on a set of directions of positive volume, so `w_X>0`.

## 6. Every positive expected budget

Let `0< B<=T-1` and set `A=P+w_X`. Choose

\[
c=\max\left\{\sqrt{\frac{kT}{A}},\frac{k(T-1)}{B}\right\}.
\tag{19}
\]

The second term is at least `k>=1`. Then (2) gives `E S_T<=B` and (3) gives the explicit bound

\[
\mathcal R_X(T,P,B)
\le\min\left\{T,\;cA+\frac{kT}{c}\right\}
\le\min\left\{T,\;2\sqrt{kTA}+\frac{k(T-1)A}{B}\right\}.
\tag{20}
\]

The last bound follows by separating which term attains the maximum. It is conservative. The truncation at `T` is valid for the very same strategy because each per-round loss difference is at most one.

At `B=0`, Section 9 proves the exact Chebyshev-center endpoint `R_X(T,P,0)=T r_X`. A constant action already gives the upper bound `T` for all budgets. For `B>=1`, use `1/B<=2/(B+1)`; for `0<=B<1`, the target capped scale is at least `T/2`. Thus (20), with the zero-budget endpoint, gives

\[
\mathcal R_X(T,P,B)
=O_k\!\left(\min\left\{T,\sqrt{T(1+P)}+\frac{T(1+P)}{B+1}\right\}\right).
\tag{21}
\]

Appendix A supplies the matching lower bound in the same model. The maximum in the abstract and the sum in (21) differ by at most a factor of two. Thus the dependence on T, P and B is matched, with constants depending only on the fixed affine dimension and no logarithmic loss in the upper bound.

## 7. Direct indicator-penalty consequence

For any `lambda>=0`, the same strategy has

\[
\mathbb E\left[\sum_t(f_t(X_t)-f_t(u_t))+\lambda S_T\right]
\le cA+\left[T+\lambda(T-1)\right]\delta_k(c).
\tag{22}
\]

Since `A=P+w_X< T`, the choice

\[
c=\sqrt{\frac{k[T+\lambda(T-1)]}{A}}>1
\]

is admissible and yields

\[
\mathcal V_X(T,P,\lambda)
\le\min\left\{T,2\sqrt{kA[T+\lambda(T-1)]}\right\}.
\tag{23}
\]

The `T` alternative is a separate constant-action strategy, which incurs zero switch penalty. This upper bound matches the direct lower rate in Appendix A `min(T,sqrt(T(1+P)(1+lambda)))` up to fixed-dimension constants. This is a direct achievable bound; no Lagrange duality of worst-case constrained and penalized problems is asserted or needed.


## 8. Removing the smoothness restriction

### Corollary 2 (nonsmooth increments)

In Lemma 1, for c > 0, replace the smooth increment by any convex `G`-Lipschitz `f : X -> R` on the compact convex set `X`. Then, for `c >= G`, the same conclusion holds:

\[
\operatorname{TV}(Q_c(V),Q_c(V+f))\le1-(1-G/c)^k.
\]

### Proof

Extend `f` to all of the affine hull by

\[
F(z)=\min_{y\in X}\{f(y)+G\|z-y\|\}.
\]

This is finite, convex, and `G`-Lipschitz. It equals `f` on `X`: the original Lipschitz inequality gives `f(x)<=f(y)+G||x-y||` for `x,y in X`, while choosing `y=x` gives the reverse inequality for the infimum.

Let `rho_epsilon` be a nonnegative smooth probability mollifier supported in the radius-epsilon ball and put `F_epsilon=F*rho_epsilon`. Then `F_epsilon` is globally smooth and convex, remains `G`-Lipschitz, and has uniformly bounded Hessian for each fixed positive epsilon. The bound may depend on epsilon, which is harmless: the smooth stability lemma depends only on `G/c`, not on the Hessian norm. Moreover,

\[
\sup_{x\in X}|F_\epsilon(x)-f(x)|\le G\epsilon.
\]

Apply the smooth lemma to `f_epsilon=F_epsilon|_X`. The same almost-everywhere uniqueness of linearly perturbed minimizers used in the main proof shows `Q_c(V+f_epsilon)` converges weakly to `Q_c(V+f)`. The first law `Q_c(V)` is fixed. Lower semicontinuity of TV proves the claim.

The capped-potential algorithm therefore works for every convex `1`-Lipschitz loss `f_t:X->[0,1]`, without a Hessian assumption. The normalized `C^2` class in Section 1 is included. The rest of the regret and expected-switch proof uses only convexity, the Lipschitz condition and the loss range, so it requires no further changes.

This extension adds a standard smoothing argument to the new TV lemma. The smoothing construction itself is not an originality claim.

## 9. The zero-switch endpoint

Let
\[
r_X=\min_{a\in X}\max_{u\in X}\|u-a\|.
\]
Then for every allowed comparator budget,
\[
\mathcal R_X(T,P,0)=T r_X.
\tag{24}
\]
The minimum exists by compactness. Playing a minimizing center forever gives the upper bound by the one-Lipschitz condition, independently of the comparator path.

For the reverse bound, a zero-expected-switch strategy has no changes almost surely on every fixed loss sequence. Let a be the mean of its first action; compact convexity puts a in X, and its law is chosen before any loss is seen. Choose u maximizing its distance from a. The affine loss with unit gradient in direction a-u, shifted to have its minimum zero on X, has values in [0,1], because the domain diameter is one. Repeating this single loss T times and using the constant comparator u gives expected regret T||a-u||, at least T r_X. The distance is nonzero because X has diameter one. This proves (24), including random initial decisions. This endpoint and the lower bounds in Appendix A are inherited results of the prior analysis; they are included to make the present all-regime statement self-contained.


## 10. Identical marginals can have very different switch counts

Take the valid one-dimensional original domain `X=[-1/2,1/2]` and the repeated smooth loss `f_t(x)=x^2/2`. Fix `T>=2` and `c>=T/2`. All cumulative losses through round `T` are `c`-Lipschitz, so the cap is inactive and

\[
V_{t-1}(x)=\frac{t-1}{2}x^2.
\]

For `g~Unif[-c,c]`, the target action at `t=1` is the endpoint of the sign of `g`. For `t>=2`, it is

\[
a_t(g)=\operatorname{clip}_{[-1/2,1/2]}\!\left(\frac g{t-1}\right).
\]

Its marginal law is

\[
q_t=\frac12\left(1-\frac{t-1}{2c}\right)
\left(\delta_{-1/2}+\delta_{1/2}\right)
+\frac{t-1}{2c}\operatorname{Unif}[-1/2,1/2].
\]

Consequently

\[
\operatorname{TV}(q_t,q_{t+1})=\frac1{2c},
\qquad
\mathbb E S_T^{\mathrm{maximal}}=\frac{T-1}{2c}.
\]

There is a particularly simple maximal-coupling implementation here: every already-interior action is retained forever; at each step, a suitable fraction of the remaining endpoint mass jumps to a uniformly sampled interior point. Each trajectory has at most one switch.

By contrast, if one samples a single `g` once and uses `a_t(g)` throughout, then for `t>=2` an action change occurs exactly when `|g|<(t-1)/2`, up to probability-zero ties. Thus

\[
\mathbb E S_T^{\mathrm{fixed\ noise}}
=\sum_{t=2}^T\frac{t-1}{2c}
=\frac{T(T-1)}{4c}
=\frac T2\mathbb E S_T^{\mathrm{maximal}}.
\]

For `c=T`, the exact coupled implementation has fewer than one-half expected changes, whereas the single-perturbation path has `(T-1)/4` expected changes. They have identical per-round marginals and identical expected hitting losses. This is a concrete distinction between a marginal-stability theorem and an implementation controlling actual action changes.

The example does not refute any norm-movement guarantee for earlier work-function algorithms. It shows precisely why such a guarantee cannot be relabeled as an indicator-switch guarantee, and why causal recoupling is a mathematically necessary part of the claimed construction.

## 11. Scope and exact reproduction

The result is for fixed finite affine dimension, original-domain actions, oblivious full-information losses, known T, P and B (or known penalty), and an expected indicator-switch constraint. It supplies neither an almost-sure switch cap nor a guarantee against adaptive loss sequences. No logarithmic factor is hidden in the displayed upper theorem, but the dimension factors are not asserted optimal. Exact action-law maximal coupling and exact minimization are computational oracles, so the proof is an information-theoretic construction.

The accompanying rational program represents continuous interval potentials as convex C1 piecewise quadratics. It computes their exact endpoint atoms and continuous action densities, applies the exact infimal-convolution cap, and checks TV, expected switch accounting and regret. Its finite sequence checks are diagnostics of boundary and normalization issues, not a proof of the arbitrary-domain result. The general proof is the analytic argument above. No machine-checked formal verification is claimed.

## Appendix A. Self-contained matching lower bounds

The random-sign block method has prior static antecedents [SK21]. The argument below states all path, expected-budget and fixed-penalty quantifiers directly and does not invoke constrained/penalized minimax duality.

### A.1. Model and quantifiers

Let X be a compact convex subset of a finite-dimensional Euclidean space of diameter exactly one. Let T>=2 and P,B in [0,T-1]. The loss class F_X(T) consists of deterministic oblivious sequences of twice continuously differentiable convex functions f_t:X->[0,1], with gradient norm at most one and Hessian at most the identity. All losses used below extend smoothly to the ambient space.

A randomized causal learner chooses X_t from past revealed complete loss functions and its independent random seed before seeing f_t. Write

\[
N_A=\sum_{t=2}^T\mathbf1\{X_t\ne X_{t-1}\},\qquad
R_A(f,u)=\sum_{t=1}^T(f_t(X_t)-f_t(u_t)).
\]

The learner class A_B satisfies the **uniform expected** constraint

\[
\sup_{f\in F_X(T)}E_A N_A(f)\le B.
\]

There is no hard cap on each sample path. The constrained minimax value is

\[
\mathcal R_X(T,P,B)=\inf_{A\in A_B}\sup_{f\in F_X(T)}
\sup_{u:\sum_{t=2}^T\|u_t-u_{t-1}\|\le P}E_A R_A(f,u).
\]

In each construction a finite distribution of loss sequences is sampled before interaction. For each realization f the comparator u(f) is deterministic and independent of the learner seed. Such an average lower-bounds the displayed suprema. Uniform feasibility implies E_D E_A N_A<=B under every such distribution D; no minimax interchange is needed.

Independently define the penalized value, without a budget constraint,

\[
\mathcal V_X(T,P,\lambda)
=\inf_A\sup_{f,u}E_A[R_A(f,u)+\lambda N_A(f)],\qquad\lambda\ge0,
\]

with the same loss and comparator classes.

### A.2. Main statements

For every domain and parameter choice above,

\[
\boxed{\mathcal R_X(T,P,B)\ge\frac1{144}
\min\left\{T,\max\left\{\sqrt{T(1+P)},\frac{T(1+P)}{B+1}\right\}\right\}.}\tag{LB}
\]

At B=0 the stronger bound is

\[
\mathcal R_X(T,P,0)\ge T/2.\tag{LB0}
\]

For every fixed lambda>=0,

\[
\boxed{\mathcal V_X(T,P,\lambda)\ge
\frac18\min\{T,\sqrt{T(1+P)(1+\lambda)}\}.}\tag{PLB}
\]

(PLB) is proved directly, without any constrained/penalized minimax duality claim.

### A.3. A normalized one-dimensional embedding

Compactness supplies a,b in X with ||b-a||=1. Put e=b-a,

\[
z(x)=\langle e,x-a\rangle,\qquad y(x)=z(x)-1/2.
\]

For x in X, z(x)<=||x-a||<=1. Also z(x)=1+< e,x-b>>=1-||x-b||>=0. Thus z(X) lies in [0,1], with z(a)=0 and z(b)=1. Convexity ensures a+se belongs to X for every s in [0,1].

For epsilon in {-1,+1}, use

\[
f_\epsilon(x)=\frac12+\epsilon y(x).
\]

Its range is [0,1], gradient is epsilon e of norm one, and Hessian is zero. Constant losses 1/2 will fill unused rounds. These are admissible under every normalization in the normalized smooth subclass.

### A.4. Exact block adversary

Let m,q,L be positive integers with mqL<=T. Divide the first mqL rounds into m macrosegments, each containing q subblocks of length L. Independently draw fair signs epsilon_{j,k} before play and repeat f_{epsilon_{j,k}} over each subblock. Use constant loss 1/2 on remaining rounds.

In macrosegment j let S_j=sum_k epsilon_{j,k}. The comparator uses a for the whole macrosegment if S_j>=0, and b otherwise. It retains its final point on remaining rounds. Its path length is at most m-1. Put

\[
a_q=E\left|\sum_{k=1}^q\epsilon_k\right|
=2^{-q}\sum_{r=0}^q {q\choose r}|2r-q|.
\]

For **every** randomized causal learner,

\[
\boxed{E R_A\ge\frac{mL}{2}a_q-(L-1)E N_A.}\tag{BL}
\]

Consequently A in A_B satisfies

\[
E R_A\ge\frac{mL}{2}a_q-(L-1)B.\tag{BB}
\]

### Proof

At the first round s of a subblock, X_s is independent of its fresh sign epsilon, including after conditioning on past losses and the learner seed. Therefore E[epsilon y(X_s)]=0. For t in that subblock,

\[
\epsilon y(X_t)\ge\epsilon y(X_s)
-\sum_{r=s+1}^t\mathbf1\{X_r\ne X_{r-1}\}.
\]

If no internal switch occurs the coordinates coincide; otherwise their difference is at most one and the indicator sum is at least one. Summing within the block gives

\[
\sum_{t=s}^{s+L-1}\epsilon y(X_t)
\ge L\epsilon y(X_s)-
\sum_{r=s+1}^{s+L-1}(s+L-r)\mathbf1\{X_r\ne X_{r-1}\}.
\]

The expected centered learner loss is thus at least -(L-1) times its expected number of internal switches. These internal switch sets are disjoint and their sum is no larger than N_A. Boundary switches cannot predict a fresh sign. The comparator centered loss in macrosegment j is exactly -(L/2)|S_j|, while unused rounds cancel. This proves (BL), and uniform expected feasibility proves (BB).

In particular, the proof never treats the event of not switching as independent of the sign. That event may depend on the revealed sign.

### A.5. Elementary Rademacher bound

For all integer q>=1,

\[
a_q\ge\sqrt{q/2}.\tag{K}
\]

Here is a self-contained proof. The recurrence a_{n+1}-a_n=Pr(S_n=0), a_0=0, follows by conditioning on S_n: the average of |s-1| and |s+1| equals |s| except at s=0, where it is one. It gives

\[
a_{2k}=2k c_k,\quad a_{2k+1}=(2k+1)c_k,
\qquad c_k={2k\choose k}4^{-k}.
\]

For k>=1, c_k>=1/(2 sqrt(k)). The base k=1 is equality. The induction follows from

\[
\frac{c_{k+1}}{c_k}=\frac{2k+1}{2k+2}\ge\sqrt{\frac{k}{k+1}},
\]

since (2k+1)^2-4k(k+1)=1. Substituting gives (K) for even q and odd q>=3; q=1 is immediate. This standard Rademacher scale is not claimed as a new inequality.

### A.6. All regimes of the expected budget

Set v=1+P and m=floor(P)+1. Then 1<=m<=T, m-1<=P and m<=v<2m.

#### A.6.1 Budget-independent baseline

Take L=1 and q=floor(T/m)>=T/(2m). The switch term in (BB) is zero, so

\[
\mathcal R_X\ge\frac m2\sqrt{q/2}
\ge\frac14\sqrt{mT}
\ge\frac1{4\sqrt2}\sqrt{Tv}.\tag{BASE}
\]

#### A.6.2 Switch-limited baseline

Define H=T if B=0 and H=min{T,Tm/B} otherwise. We prove

\[
\mathcal R_X\ge H/72.\tag{SW}
\]

Write b=B/m and choose q=max{1,ceil(32b^2)}. Then q>=32b^2 and q<=1+32b^2.

If mq<=T, let L=floor(T/(mq))>=T/(2mq). Since B<=m sqrt(q)/(4 sqrt(2)), (BB), with -(L-1)B relaxed to -LB, gives

\[
\mathcal R_X\ge L\left(\frac{m\sqrt q}{2\sqrt2}-B\right)
\ge\frac{mL\sqrt q}{4\sqrt2}
\ge\frac{T}{8\sqrt2\sqrt q}
\ge\frac{H}{72}.
\]

The final inequality uses sqrt(q)<=sqrt(33)max{1,b} and 8sqrt(66)<72.

If mq>T, put s=T/m>=1. When s<2, (BASE) gives R>=T/(4sqrt(s))>T/(4sqrt(2))>=H/72. When s>=2, s< q<=1+32b^2, hence b^2>(s-1)/32>=s/64. Thus H<=T/b<8sqrt(mT), and (BASE) yields R>=H/32. This includes noninteger budgets and q>T.

#### A.6.3 Conversion to (LB)

Let D=min{T,Tv/(B+1)}. If B<=m, H=T>=D. If B>m, then H=Tm/B>=Tv/[2(B+1)]>=D/2. Thus (SW) gives R>=D/144. Also sqrt(Tv)<=T, and (BASE) gives R>=sqrt(Tv)/144. Therefore

\[
R\ge\frac1{144}\max\{\sqrt{Tv},\min\{T,Tv/(B+1)\}\}
=\frac1{144}\min\{T,\max\{\sqrt{Tv},Tv/(B+1)\}\},
\]

as claimed. Different lower-bound distributions may supply the two terms: each is separately dominated by the supremum over losses. For (LB0), choose m=q=1,L=T in (BB), giving T/2 with a static comparator.

### A.7. Direct penalty bound

Retain m=floor(P)+1. Choose

\[
L=\min\{\lfloor T/m\rfloor,\lfloor\lambda\rfloor+1\},
\qquad q=\lfloor T/(mL)\rfloor.
\]

These integers are positive, mqL<=T and L-1<=lambda. For every causal learner, (BL) gives

\[
E[R_A+\lambda N_A]
\ge\frac{mL}{2}a_q+(\lambda-L+1)E N_A
\ge\frac{mL}{2}a_q.
\]

By q>=T/(2mL), this is at least sqrt(mTL)/4. Moreover L>=min{T/m,1+lambda}/2. Consequently

\[
\mathcal V_X\ge\frac1{4\sqrt2}\min\{T,\sqrt{mT(1+\lambda)}\}
\ge\frac18\min\{T,\sqrt{vT(1+\lambda)}\},
\]

proving (PLB). The distribution may depend on the fixed known lambda. No claim concerning arbitrary time-varying penalties is made.


## Appendix B. Measurability of the causal construction

### B.1. Histories and target laws

Let `X` be compact metric as in the main theorem. The Banach space `C(X)` with the supremum norm is separable. The class of convex, `1`-Lipschitz functions `X -> [0,1]` is a closed, uniformly bounded equicontinuous subset, hence compact metric by Arzela–Ascoli. This class contains the originally allowed smooth losses. Finite loss histories therefore form standard Borel spaces.

The cap map is nonexpansive in the uniform norm:

\[
\|\mathcal C_cF-\mathcal C_cH\|_\infty\le\|F-H\|_\infty.
\]

Consequently each potential `V_t` is a continuous function of its finite history, viewed as a `C(X)`-valued map.

The perturbation law map `V -> Q_c(V)` is continuous from the uniform topology on continuous convex potentials to the weak topology on probability measures on `X`. Indeed if `V_n -> V` uniformly, then for almost every noise `g` the limiting perturbed objective has a unique minimizer. Compactness and uniform convergence force every sequence of perturbed minimizers of `V_n` to converge to it. Integrating any bounded continuous test function and using dominated convergence proves weak continuity.

A joint Borel minimizer selection in `(V,g)` exists by the measurable maximum theorem for a continuous objective on a fixed compact action set. Alternatively, the convex conjugate is jointly continuous in `(V,g)`; on the Borel set where its coordinate difference quotients define its gradient, use that gradient, and on the null exceptional set use a fixed point of `X`. The latter fallback need not be a minimizer because this set has zero probability for every fixed `V` and therefore does not change `Q_c(V)`.

Thus every `q_t=Q_c(V_{t-1})` is a Borel function of the revealed loss history.

### B.2. A maximal-coupling kernel measurable in both laws

For completeness, the required joint measurability need not be left implicit. Fix a sequence of finite Borel partitions `P_n` of `X`, increasing in refinement and generating its Borel sigma-field; such partitions can be obtained from the first `n` sets of a countable topological basis. For a pair of probability measures `(mu,nu)`, let `rho=mu+nu`, and on a cell `A_n(x)` define

\[
r_n(\mu,\nu,x)=
\begin{cases}
\mu(A_n(x))/\rho(A_n(x)),&\rho(A_n(x))>0,\\
0,&\rho(A_n(x))=0.
\end{cases}
\]

These are jointly Borel functions. By the martingale convergence theorem their limits agree with `dmu/drho` for `rho`-almost every `x`. Define `r=limsup_n r_n` everywhere. Since every `r_n` takes values in `[0,1]`, this defines a jointly Borel function with `0<=r<=1`, agreeing with `dmu/drho` for `rho`-almost every `x`. Then `1-r` is a simultaneous version of `dnu/drho`, up to a `rho`-null set for each pair.

Let

\[
\kappa(D)=\int_D\min(r,1-r)\,d\rho,\qquad m=\kappa(X).
\]

This defines a Borel measure-valued function of the pair, and `kappa` is the common part of `mu,nu`. Put `a(x)=min(r,1-r)/r` where `r>0`, and set `a(x)=0` on the `mu`-null set where `r=0`.

When `m<1`, define

\[
K(\mu,\nu,x,dy)=a(x)\delta_x(dy)
+[1-a(x)]\frac{\nu-\kappa}{1-m}(dy).
\tag{B1}
\]

When `m=1`, set `K=delta_x`. This is a jointly Borel probability kernel. Integrating (B1) against `mu` gives `nu`. The residual laws `mu-kappa` and `nu-kappa` are mutually singular, so the mismatch probability is exactly `1-m=TV(mu,nu)`.

Applying this kernel to the Borel pair `(q_{t-1},q_t)` and the previous sampled action gives the desired causal update. Finite iteration of the kernels, or the Ionescu–Tulcea construction, yields a well-defined stochastic process. Every transition depends only on the revealed history and the previous action. For each fixed oblivious loss sequence, induction verifies the asserted exact target marginals and therefore the actual-switch bound.

The joint-kernel construction uses standard finite-measure integration and martingale convergence solely to make the measurability claim explicit. The construction makes the conditional sampling operation explicit without an algorithmic complexity assumption.


## References

- [ABLMW13] Lachlan L. H. Andrew, Siddharth Barman, Katrina Ligett, Minghong Lin, Adam Meyerson, Alan Roytman and Adam Wierman. *A Tale of Two Metrics: Simultaneous Bounds on Competitiveness and Regret*. COLT 2013, PMLR 30:741–763. https://proceedings.mlr.press/v30/Andrew13.html . Algorithm 2 and Appendix E are the principal work-function antecedents used here.
- [AKST23] Naman Agarwal, Satyen Kale, Karan Singh and Abhradeep Thakurta. *Differentially Private and Lazy Online Convex Optimization*. COLT 2023, PMLR 195:4599–4632. https://proceedings.mlr.press/v195/agarwal23d.html . The correction discussed here is in Appendix A.
- [AKST24] Naman Agarwal, Satyen Kale, Karan Singh and Abhradeep Guha Thakurta. *Improved Differentially Private and Lazy Online Convex Optimization: Lower Regret without Smoothness Requirements*. ICML 2024, PMLR 235:343–361. https://proceedings.mlr.press/v235/agarwal24d.html . Theorem 4.5 is the static expected-budget comparison.
- [AT21] Jason Altschuler and Kunal Talwar. *Online Learning over a Finite Action Set with Limited Switching*. Mathematics of Operations Research 46(1):179–203, 2021. https://doi.org/10.1287/moor.2020.1052 . Formal publication metadata and the authors' accessible manuscript are distinguished in the accompanying source record.
- [CMS11] Kamalika Chaudhuri, Claire Monteleoni and Anand D. Sarwate. *Differentially Private Empirical Risk Minimization*. Journal of Machine Learning Research 12:1069–1109, 2011. https://jmlr.org/papers/v12/chaudhuri11a.html . Objective-perturbation density and Jacobian arguments are technical antecedents.
- [KST12] Daniel Kifer, Adam Smith and Abhradeep Thakurta. *Private Convex Empirical Risk Minimization and High-dimensional Regression*. COLT 2012, PMLR 23:25.1–25.40. https://proceedings.mlr.press/v23/kifer12.html . Closed constrained domains and regularization-limit techniques are relevant background.
- [MI26] Naram Mhaisen and George Iosifidis. *Dynamic Regret in Online Convex Optimization with Indicator Switching Costs*. arXiv:2609.30556v1, 2026. https://arxiv.org/abs/2609.30556 . Accessible preprint; the general path-length limitation is stated on page 3.
- [Sel20] Mark Sellke. *Chasing Convex Bodies Optimally*. SODA 2020. https://doi.org/10.1137/1.9781611975994.92 ; accessible author version https://arxiv.org/abs/1905.11968 . Functional Steiner points and work functions are established prior concepts.
- [SK21] Uri Sherman and Tomer Koren. *Lazy OCO: Online Convex Optimization on a Switching Budget*. COLT 2021, PMLR 134:3972–3988. https://proceedings.mlr.press/v134/sherman21a.html . The independent lower-bound construction and maximal-coupling background are used; the corrected later literature governs comparison with claimed upper algorithms.
- [ZLZ18] Lijun Zhang, Shiyin Lu and Zhi-Hua Zhou. *Adaptive Online Learning in Dynamic Environments*. NeurIPS 2018. https://proceedings.neurips.cc/paper_files/paper/2018/hash/10a5ab2db37feedfdeaab192ead4ac0e-Abstract.html . This provides the ordinary path-length dynamic-regret calibration.
- [Rock70] R. Tyrrell Rockafellar. *Convex Analysis*. Princeton University Press, 1970. https://doi.org/10.1515/9781400873173 . Standard convex-conjugacy background; the required facts are stated explicitly in the proof.
- [EG15] Lawrence C. Evans and Ronald F. Gariepy. *Measure Theory and Fine Properties of Functions*, revised edition. CRC Press, 2015. https://doi.org/10.1201/b18333 . Standard Rademacher and injective Lipschitz area-formula background; no nonstandard analytic assertion is delegated to this reference.
