# The sharp dissipation cost of information mixing in arbitrary linear incompressible flows

**Research manuscript · 29 November 2026**  
Prepared by a collaborative research system. This manuscript has not undergone external peer review; no Lean verification is asserted.

## Abstract

We study isotropically diffusing tracers in spatially linear incompressible flows with arbitrary time-dependent velocity gradients. The cost is the time integral of the squared Frobenius norm of the symmetric velocity gradient. We prove that every admissible flow admits a fixed-frame diagonal replacement with the same complete covariance-eigenvalue path and no greater cost. The cost saved is exactly the energy of the symmetric gradient connecting distinct covariance eigenspaces. Thus rotations and noncommuting strain schedules cannot improve any objective depending only on that spectral path. For conditional-entropy gain at a fixed horizon, we establish existence of an optimal control and an exact probability-density variational representation. A Bernoulli projection identity coupled with an entropy bound yields explicit all-budget bounds and the sharp high-budget law

$$
\Delta_d^*(K)=\sqrt{c_dK}-\frac d4\log K+O_d(1),
\qquad c_d=\frac{\lfloor d^2/4\rfloor}{d}.
$$

Constant strains with two balanced groups attain both displayed terms. The inverse minimum-cost law is
$K_{\min}(z)=z^2/c_d+(d/c_d)z\log z+O_d(z)$.
The results include genuinely three-dimensional control, with no fixed shear matrix assumption. A uniform error bound relates the objective to normalized broad-Gaussian endpoint information, while a zero-cost rotational example shows the necessity of isotropic diffusion. We do not determine the optimal bounded remainder or every finite-budget optimizer.

## 1. Problem and relation to existing work

Diffusion and incompressible stirring act together to increase the conditional spread of a tracer. In a linear flow, the conditional law is Gaussian, and its covariance determinant gives a natural entropy-based objective. Cocconi, Shi and Vilfan [1] optimize this objective for planar flows whose velocity gradient has the form $\omega(t)M$, with $M$ fixed. Their final discussion identifies independently controlled matrix entries and genuinely three-dimensional flows as directions for further work. Our question is whether general time-dependent matrix controls can outperform commuting stretch schedules, and what information gain is possible at a given strain cost.

Tang and Golestanian [6] already analyze the entropy difference from free diffusion for constant local velocity gradients, including the strain and rotation contributions and their short-time orders. These mechanisms and the constant-matrix Gaussian propagator are prior results, not new claims of this work.

Recent isospectral-control studies [2,3] treat noiseless covariance transport between positive-definite endpoints; their spectral constraints concern the control matrix. Here additive isotropic diffusion is present continuously, the initial conditional covariance is zero, and we reproduce the entire spectrum of the evolving covariance. These distinctions are essential. The underlying Gaussian identities, matrix perturbation facts, and entropy variational identity are established tools; our contributions are the noisy spectral-path cost characterization and the matching all-control information-cost bounds.

Fix an integer $d\ge2$ and a horizon $T>0$. A control is a real matrix-valued function

$$
A\in L^1([0,T];\mathbb R^{d\times d}),\qquad
\operatorname{tr}A(t)=0\text{ a.e.},\qquad
S(t):=\frac{A(t)+A(t)^\mathsf T}{2}\in L^2.
\tag{1.1}
$$

The skew part need only be integrable. The physical velocity is $v(x,t)=A(t)x$. Let $Q$ denote the normalized conditional covariance:

$$
Q'=AQ+QA^\mathsf T+I_d,\qquad Q(0)=0.
\tag{1.2}
$$

For tracer diffusivity $D>0$, the physical conditional covariance is $2DQ$. We define

$$
E(A)=\int_0^T\|S(t)\|_F^2\,dt,\quad K(A)=TE(A),\quad
\Delta(A)=\frac12\log\frac{\det Q(T)}{T^d}.
\tag{1.3}
$$

The cost is explicitly normalized here. With the standard Newtonian-fluid convention, the integrated viscous dissipation per unit volume is $\mathcal E=2\eta E$, where $\eta$ is dynamic viscosity; hence $K=\mathcal E T/(2\eta)$. No numerical prefactor from a differently normalized shear parameter is imported. The objective is conditional entropy relative to the no-flow diffusion baseline; an improper uniform distribution on all of $\mathbb R^d$ is not used as a probability law.

Write $\Delta_d^*(K)$ for the supremum of (1.3) over (1.1) with $K(A)\le K$. The value is independent of $T$: the substitution $r=t/T$, $\widehat A(r)=TA(Tr)$ and $\widehat Q(r)=Q(Tr)/T$ sends the problem to $T=1$ and preserves both $K$ and $\Delta$.

All results concern the whole-space linear advection-diffusion model. They do not give a bounded-container mixing theorem, a nonlinear-flow optimum, or a hardware protocol satisfying additional boundary, peak-speed or actuator constraints. Dimensions above three describe the associated linear-diffusion mathematics.

## 2. Covariance spectral paths and their exact cost

### Lemma 2.1. Well-posedness, positivity and eigenvalue regularity

For every control (1.1), equation (1.2) has a unique absolutely continuous symmetric solution. It is positive definite for every $t>0$. Its ordered eigenvalues $\lambda_1\le\cdots\le\lambda_d$ are absolutely continuous on $[0,T]$ and positive on $(0,T]$.

**Proof.** Let $\Phi(t,s)$ be the fundamental matrix of $x'=A(t)x$. The Volterra series converges because its $n$th term is bounded by $(\int_s^t\|A\|)^n/n!$; the same estimate proves uniqueness. Solving the inverse equation and differentiating the product proves invertibility. Direct differentiation gives

$$
Q(t)=\int_0^t\Phi(t,s)\Phi(t,s)^\mathsf T\,ds.
\tag{2.1}
$$

For nonzero $x$, the integrand $|\Phi(t,s)^\mathsf T x|^2$ is positive, proving positivity. The integral equation and integrability of $A$ give absolute continuity. For symmetric matrices the ordered-eigenvalue bound $|\lambda_i(B)-\lambda_i(C)|\le\|B-C\|_{\mathrm{op}}$ follows from the min-max characterization. Applying it to disjoint time intervals proves absolute continuity of each eigenvalue. $\square$

### Lemma 2.2. The derivative inside a repeated eigenspace

Suppose a symmetric matrix path $Q$ and all its ordered eigenvalues are differentiable at an interior time $t$. For an eigenvalue $\lambda$ of $Q(t)$, the derivatives belonging to its repeated block are the eigenvalues, with multiplicity, of $P_\lambda Q'(t)P_\lambda$ restricted to that eigenspace.

**Proof.** Write $Q(t+h)=Q(t)+hB+o(h)$. For every $h>0$ choose orthonormal eigenvectors for the eigenvalues in the isolated $\lambda$ cluster. Along a sequence $h\downarrow0$, compactness gives simultaneous limits that are an orthonormal basis of the $\lambda$ eigenspace. Project the eigenvector equation onto that space, subtract $\lambda$ times the projected vector, divide by $h$, and take the limit. The limiting vectors are eigenvectors of $P_\lambda BP_\lambda$ with the corresponding eigenvalue derivatives. They form a full basis, which proves the multiset assertion. No differentiable choice of eigenvectors is required. $\square$

For a symmetric $Q$, let

$$
\mathcal P_Q(S)=\sum_{\lambda\in\operatorname{spec}(Q)}P_\lambda S P_\lambda
\tag{2.2}
$$

be the orthogonal projection, for the Frobenius inner product, onto the matrices preserving each eigenspace of $Q$.

### Theorem 2.3. Spectral replacement and the exact loss identity

For almost every $t>0$, define

$$
a_i(t)=\frac{\lambda_i'(t)-1}{2\lambda_i(t)}.
\tag{2.3}
$$

Values on the remaining null set can be chosen to be zero. Then $a\in L^2([0,T];\mathbb R^d)$, $\sum_i a_i=0$ a.e., and the diagonal control $\widetilde A=\operatorname{diag}(a_1,\ldots,a_d)$ has covariance $\widetilde Q(t)=\operatorname{diag}(\lambda_1(t),\ldots,\lambda_d(t))$ at every time. Moreover,

$$
E(A)-E(\widetilde A)
=\int_0^T\|S-\mathcal P_Q(S)\|_F^2\,dt\ge0.
\tag{2.4}
$$

Equality holds exactly when $[S(t),Q(t)]=0$ almost everywhere.

**Proof.** At a time where the conclusions of Lemma 2.2 apply, compress (1.2) to an eigenspace of eigenvalue $\lambda$:

$$
P_\lambda Q'P_\lambda=2\lambda P_\lambda S P_\lambda+P_\lambda.
\tag{2.5}
$$

Thus the numbers $a_i$ within that block are the eigenvalues of the symmetric compression $P_\lambda SP_\lambda$. Summing traces and squares over all blocks gives

$$
\sum_i a_i=\operatorname{tr}S=0,\qquad
\sum_i a_i^2=\|\mathcal P_Q(S)\|_F^2\le\|S\|_F^2.
\tag{2.6}
$$

Measurability follows directly from (2.3), and the inequality proves square integrability even near the zero-covariance initial time. Each $\lambda_i$ satisfies $\lambda_i'=2a_i\lambda_i+1$ a.e. and $\lambda_i(0)=0$. Uniqueness of this scalar linear equation proves the covariance identity on the closed interval. The orthogonal-projection Pythagorean identity gives (2.4). A symmetric matrix preserves the eigenspaces of $Q$ exactly when it commutes with $Q$, giving the equality condition. $\square$

### Corollary 2.4. Realizability and the minimum cost of a prescribed spectrum

Let ordered functions $\lambda_i$ be absolutely continuous on $[0,T]$, zero at zero and strictly positive for $t>0$. They are the covariance-eigenvalue path of an admissible control if and only if the functions in (2.3) belong to $L^2$ and sum to zero almost everywhere. When realizable, the exact minimum strain cost is

$$
E_{\mathrm{path}}=\frac14\int_0^T\sum_{i=1}^d
\left(\frac{\lambda_i'-1}{\lambda_i}\right)^2dt.
\tag{2.7}
$$

**Proof.** Necessity and the lower bound are Theorem 2.3. For sufficiency, use its diagonal construction and scalar uniqueness, which also attain (2.7). $\square$

The theorem does not require an optimal flow to have fixed laboratory axes. If $R(t)$ is an absolutely continuous orthogonal path with $R'\in L^1$, then
$A=R\operatorname{diag}(a)R^\mathsf T+R'R^\mathsf T$
rotates the diagonal covariance while preserving the cost. The skew term has zero symmetric part. Thus a fixed-frame representative exists, while co-rotating representatives remain equally efficient. The criterion in (2.4) concerns symmetric strain relative to the current covariance, not arbitrary matrix commutation at different times.

## 3. Scalar formulation, attainment and an exact dual problem

By time rescaling, take $T=1$. Let

$$
\mathcal H=\{a\in L^2([0,1];\mathbb R^d):\sum_i a_i(t)=0\text{ a.e.}\},
\qquad U_i(t)=\int_0^t a_i(s)\,ds.
\tag{3.1}
$$

For diagonal controls, scalar variation of constants gives

$$
q_i(1)=e^{2U_i(1)}\int_0^1e^{-2U_i(t)}dt.
$$

Since $\sum_iU_i(t)=0$, Theorem 2.3 implies the exact reduction

$$
2\Delta_d^*(K)=
\sup_{a\in\mathcal H,\ \|a\|_2^2\le K}
\sum_{i=1}^d\log\int_0^1e^{-2U_i(t)}dt.
\tag{3.2}
$$

### Proposition 3.1. Existence and use of the budget

The supremum in (3.2) is attained. $\Delta_d^*(0)=0$; for $K>0$ every maximizing primitive is nonconstant and uses the full budget. The value is continuous and strictly increasing on $[0,\infty)$.

**Proof.** A bounded sequence in the closed ball of the Hilbert space $\mathcal H$ has a weakly convergent subsequence. Its primitives are uniformly bounded and satisfy
$|U(t)-U(s)|\le\sqrt K\,|t-s|^{1/2}$.
Weak convergence gives pointwise convergence of the primitives, since integration against an interval indicator is a continuous linear functional. Equicontinuity then gives uniform convergence. The objective in (3.2) is continuous under that convergence, and the weak limit remains in the ball.

Jensen's inequality gives a nonnegative objective because the sum of the primitives is zero. A nonzero constant trace-free diagonal control has strictly positive objective. For a fixed nonconstant primitive $U$, put $g(r)=\frac12\sum_i\log\int e^{-2rU_i}$. Then $g(0)=g'(0)=0$ and
$g''(r)=2\sum_i\operatorname{Var}_{p_{i,r}}(U_i)>0$,
where $p_{i,r}$ is proportional to $e^{-2rU_i}$. Hence scaling up any nonconstant optimizer strictly increases the objective. This proves full-budget use and strict growth. Finally write $a=\sqrt K b$, $\|b\|_2\le1$. The primitives of $b$ are uniformly bounded by one, so the objective varies uniformly continuously with $\sqrt K$ on bounded intervals; taking a supremum preserves continuity. $\square$

Let $P=I_d-\mathbf1\mathbf1^\mathsf T/d$ be the orthogonal projection onto the zero-sum subspace. For a probability density $p_i$ on $[0,1]$, define its survival function and relative entropy by

$$
F_i(s)=\int_s^1p_i(t)dt,\qquad
D(p_i\|1)=\int_0^1p_i\log p_i,
\qquad V(p)=\int_0^1\|PF(s)\|^2ds.
\tag{3.3}
$$

All logarithms are natural. The convention $0\log0=0$ is used. In the next supremum each density has finite relative entropy; this class includes the bounded, strictly positive Gibbs density of every admissible primitive.

### Theorem 3.2. Exact density variational representation

For every $K\ge0$,

$$
2\Delta_d^*(K)=\sup_{p_1,\ldots,p_d}
\left\{2\sqrt{KV(p)}-\sum_{i=1}^d D(p_i\|1)\right\}.
\tag{3.4}
$$

**Proof.** For bounded $f$, nonnegativity of the relative entropy of $p$ with respect to $e^f/\int e^f$ gives
$\log\int e^f=\sup_p\{\int fp-D(p\|1)\}$,
with equality at that Gibbs density. Apply this with $f=-2U_i$. Fubini, justified by $a\in L^1$ and $0\le F_i\le1$, gives

$$
-2\sum_i\int_0^1 U_i(t)p_i(t)dt
=-2\int_0^1a(s)\cdot F(s)ds
=-2\langle a,PF\rangle.
\tag{3.5}
$$

Both optimizations are suprema over a Cartesian product, so their order can be exchanged without a minimax theorem. Cauchy-Schwarz gives
$\sup_{a\in\mathcal H,\|a\|^2\le K}-2\langle a,PF\rangle=2\sqrt{KV}$,
attained at $a=-\sqrt{K/V}\,PF$ when $V>0$; the value is zero if $V=0$. This proves (3.4). $\square$

## 4. Universal upper bounds, including the logarithmic loss

Set

$$
c_d=\frac{\lfloor d^2/4\rfloor}{d},\qquad
\alpha_d=\frac{d-1}{d},\qquad
C_d=\frac d2\log\frac{4\sqrt{c_d}}{\alpha_d}.
\tag{4.1}
$$

### Lemma 4.1. Bernoulli projection and a dispersion deficit

For the densities in (3.3), let
$J_i=\int_0^1F_i(s)(1-F_i(s))ds$.
Then

$$
0\le V(p)\le c_d-\alpha_d\sum_iJ_i.
\tag{4.2}
$$

**Proof.** Fix $s$ and take independent Bernoulli variables $B_i$ with means $F_i(s)$. Since $P^2=P$,

$$
\mathbb E\|PB\|^2
=\|PF\|^2+\operatorname{tr}\!\left(P\operatorname{diag}(F_i(1-F_i))\right)
=\|PF\|^2+\alpha_d\sum_iF_i(1-F_i).
\tag{4.3}
$$

For every binary vector with $k$ ones,
$\|PB\|^2=k(d-k)/d\le c_d$.
Integrating (4.3) proves (4.2). This finite identity, not an assumption about independence of the control coordinates, is where the balanced integer factor enters. $\square$

### Lemma 4.2. Entropy versus survival-function dispersion

For every finite-entropy density $p$ on $[0,1]$, its differential entropy $h(p)=-\int p\log p$ satisfies

$$
h(p)\le\log(4eJ),\qquad
J=\int_0^1F(s)(1-F(s))ds>0.
\tag{4.4}
$$

**Proof.** Let $X,X'$ be independent with density $p$. The indicator-integral formula for absolute distance gives
$\mathbb E|X-X'|=2\int F(1-F)=2J$.
A density cannot be a point mass, so $J>0$. A median $m$ minimizes $\mathbb E|X-y|$ over $y\in\mathbb R$; averaging the inequality at $y=X'$ gives $b:=\mathbb E|X-m|\le2J$. Comparison by relative entropy with the normalized Laplace density $(2b)^{-1}e^{-|x-m|/b}$ on $\mathbb R$ gives $h(p)\le\log(2b)+1\le\log(4eJ)$. Extending $p$ by zero outside the interval makes that comparison legitimate. $\square$

### Theorem 4.3. All-budget bounds

For every $d\ge2$ and $K>0$,

$$
0\le\Delta_d^*(K)\le
\min\left\{\sqrt{c_dK},\ \sqrt{c_dK}-\frac d4\log K+C_d\right\}.
\tag{4.5}
$$

**Proof.** Formula (3.4), $D(p_i\|1)\ge0$ and $V\le c_d$ give the first upper bound. To retain the loss forced by nonzero widths of the densities, put $J=\sum_iJ_i$ and use the tangent bound for the square root:

$$
2\sqrt{KV}\le2\sqrt{c_dK}-\frac{\alpha_d\sqrt K}{\sqrt{c_d}}J.
$$

Write $b=\alpha_d\sqrt K/\sqrt{c_d}$. Lemma 4.2 bounds the expression in braces in (3.4) by

$$
2\sqrt{c_dK}+\sum_i\{\log(4eJ_i)-bJ_i\}
\le2\sqrt{c_dK}+d\log(4/b),
$$

because the maximum of $\log(4ex)-bx$ over $x>0$ occurs at $x=1/b$. Divide by two. This gives (4.5) with the stated constant, without assuming that every positive $J_i$ is realizable. Relaxing those constraints only enlarges the upper bound. $\square$

## 5. Matching construction and sharp inverse cost

Let $k=\lfloor d/2\rfloor$ and $\ell=d-k$. At $T=1$, choose a constant diagonal control having $k$ entries $r$ and $\ell$ entries $-s$, where

$$
r=\sqrt{\frac{K\ell}{kd}},\qquad
s=\sqrt{\frac{Kk}{\ell d}}.
\tag{5.1}
$$

It has trace zero and squared Frobenius norm $K$. Define $L_d(0)=0$ and, for $K>0$,

$$
L_d(K)=\frac k2\log\frac{\sinh r}{r}
+\frac\ell2\log\frac{\sinh s}{s}.
\tag{5.2}
$$

### Theorem 5.1. Achievable bound and the two-term optimum

For every $K\ge0$, $\Delta_d^*(K)\ge L_d(K)$. Moreover, for fixed $d\ge2$,

$$
\Delta_d^*(K)=\sqrt{c_dK}-\frac d4\log K+O_d(1)
\quad(K\to\infty).
\tag{5.3}
$$

**Proof.** For a constant scalar drift $a\ne0$, the solution of $q'=2aq+1$, $q(0)=0$ satisfies $q(1)=e^a\sinh(a)/a$. The exponential prefactors cancel in the determinant because the drift is trace free. This gives exactly (5.2), proving attainability. Since

$$
\log\frac{\sinh x}{x}=x-\log(2x)+\log(1-e^{-2x}),\qquad x>0,
\tag{5.4}
$$

and $(kr+\ell s)/2=\sqrt{c_dK}$, (5.2) becomes

$$
L_d(K)=\sqrt{c_dK}-\frac d4\log K+B_d+R_d(K),
\tag{5.5}
$$

where

$$
B_d=-\frac k2\log\!\left(2\sqrt{\frac\ell{kd}}\right)
-\frac\ell2\log\!\left(2\sqrt{\frac{k}{\ell d}}\right),
\quad
R_d(K)=\frac k2\log(1-e^{-2r})+\frac\ell2\log(1-e^{-2s})\to0.
$$

Combining (5.5) with (4.5) proves (5.3). In particular, the upper and lower bounds have a bounded gap at large budget. Neither the optimal bounded remainder nor the finite-budget optimality of the constant construction follows. $\square$

### Theorem 5.2. Minimum budget for a target gain

Define
$K_{\min,d}(z)=\inf\{K\ge0:\Delta_d^*(K)\ge z\}$ for $z\ge0$.
This is an attained minimum, and

$$
K_{\min,d}(z)=\frac{z^2}{c_d}+\frac d{c_d}z\log z+O_d(z)
\quad(z\to\infty).
\tag{5.6}
$$

**Proof.** Proposition 3.1, the positive constant-control lower bound and (5.3) show that $\Delta_d^*$ is continuous, strictly increasing and unbounded, starting at zero. Its inverse is therefore well-defined and attained by a maximizing control. Put $y=\sqrt K$. Formula (5.3) reads $z=\sqrt{c_d}\,y-(d/2)\log y+O_d(1)$. First $y\sim z/\sqrt{c_d}$, then substitution in the logarithm gives
$y=z/\sqrt{c_d}+[d/(2\sqrt{c_d})]\log z+O_d(1)$.
Squaring yields (5.6), since $(\log z)^2=O(z)$. $\square$

For actual three-dimensional flow, $c_3=2/3$; an embedded planar flow with a passive third coordinate instead has $c_2=1/2$. Thus the ratio of the leading minimum budgets for the unrestricted three-dimensional and the embedded planar models is $c_2/c_3=3/4$. This is a comparison within the stated kinematic model and objective, not a measured saving for a bounded mixer.

## 6. Operational meaning and a sharp model boundary

### Proposition 6.1. A uniform broad-Gaussian information bridge

Let the initial tracer position be the genuine probability law $X_0\sim N(0,L^2I_d)$, independent of the Brownian noise, where $L>0$. Let $I_L(A)=I(X_0;X_T)$ and let $\Delta_L(A)=I_L(0)-I_L(A)$ be the reduction of endpoint mutual information relative to pure diffusion. For any admissible control of budget at most $K$,

$$
|\Delta_L(A)-\Delta(A)|
\le \frac d2\log\left(1+\frac{2DT}{L^2}e^{2\sqrt K}\right)
\le \frac{dDT}{L^2}e^{2\sqrt K}.
\tag{6.1}
$$

Consequently the conditional-entropy objective is the uniform broad-Gaussian limit of this mutual-information reduction on every fixed-budget class. The corresponding optimal values obey the same error bound.

**Proof.** Write $\Phi=\Phi(T,0)$ and

$$
R=\Phi^{-1}Q(T)\Phi^{-\mathsf T}
=\int_0^T\Phi(s,0)^{-1}\Phi(s,0)^{-\mathsf T}\,ds.
\tag{6.2}
$$

Liouville's identity gives $\det\Phi(t,0)=\exp\int_0^t\operatorname{tr}A=1$. It follows either by differentiating the determinant using the invertibility from Lemma 2.1, or by first using the adjugate identity and then the scalar integral equation. For any nonzero solution $x'=Ax$,

$$
\left|\frac{d}{dt}\log|x(t)|\right|
=\frac{|x(t)^\mathsf TS(t)x(t)|}{|x(t)|^2}
\le\|S(t)\|_{\mathrm{op}}.
$$

Integration, followed by Cauchy-Schwarz, bounds both $\|\Phi(s,0)\|_{\mathrm{op}}$ and $\|\Phi(s,0)^{-1}\|_{\mathrm{op}}$ by $e^{\sqrt K}$. Therefore

$$
0\prec R\preceq T e^{2\sqrt K}I_d.
\tag{6.3}
$$

The output covariance is $L^2\Phi\Phi^\mathsf T+2DQ(T)$ and the conditional covariance is $2DQ(T)$. The Gaussian entropy formula and $\det\Phi=1$ give, with $\varepsilon=2D/L^2$,

$$
I_L(A)=\frac d2\log\frac{L^2}{2D}
-\frac12\log\det Q(T)
+\frac12\log\det(I_d+\varepsilon R).
\tag{6.4}
$$

At zero flow, $Q(T)=R=TI_d$. Subtracting (6.4) from its zero-flow value yields

$$
\Delta_L(A)-\Delta(A)
=\frac d2\log(1+\varepsilon T)
-\frac12\log\det(I_d+\varepsilon R).
\tag{6.5}
$$

By (6.3), each of the two nonnegative terms on the right belongs to the interval from zero to the first bound in (6.1). Their difference has absolute value at most that bound; $\log(1+x)\le x$ proves the second inequality. Taking suprema over the same control class preserves a uniform additive error. $\square$

This bridge is a normalization and error estimate, not a replacement for finite-source optimization. The order of limits matters. At fixed $L,D,T$, $\Delta_L(A)\le I_L(0)$ because mutual information is nonnegative, whereas $\Delta_d^*(K)$ is unbounded. Thus the high-budget law (5.3) is not a fixed-finite-cloud erasure law. In a joint limit, a sufficient condition for a vanishing absolute approximation error is $e^{2\sqrt K}/L^2\to0$ with $d,D,T$ fixed. No such coupling is required when the broad-source limit is taken first at each fixed budget.

### Proposition 6.2. Isotropy cannot be discarded

Replace $I_d$ in (1.2) by a fixed anisotropic noise matrix $B$. In dimension two, take $T=1$,

$$
B=\begin{pmatrix}1&0\\0&4\end{pmatrix},\qquad
A=\pi\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{6.6}
$$

Then $S=0$ and $E(A)=0$, but $Q(1)=\tfrac52 I_2$. Against the same-noise zero-flow baseline, the determinant gain is

$$
\frac12\log\frac{\det Q(1)}{\det B}
=\log\frac54>0.
\tag{6.7}
$$

A fixed-frame diagonal drift at zero strain cost must vanish almost everywhere, and hence has $Q(1)=B$. It cannot reproduce this covariance spectrum.

**Proof.** The fundamental matrix is rotation through angle $\pi(t-s)$. In (2.1), with the integrand replaced by $\Phi(1,s)B\Phi(1,s)^\mathsf T$, the squared sine and cosine each integrate to $1/2$, while their product integrates to zero. This gives $Q(1)=\tfrac52I_2$ and (6.7). For a diagonal real drift its symmetric part is the drift itself, so zero integrated squared norm forces the drift to vanish a.e. $\square$

This example changes an assumption of the model and does not contradict Theorem 2.3. It identifies why the additive identity in the compressed equation (2.5) is indispensable.

## 7. What is and is not determined

The spectral-path theorem is exact, including repeated eigenvalues, low regularity and the zero-covariance initial endpoint. The all-budget bounds are rigorous inequalities, and the two high-budget terms and two inverse-cost terms are sharp. The constant strain is an explicit achieving family for those terms, not a claim about every finite-budget optimizer.

Rotations are allowed throughout. The result is that they provide no advantage for the spectral-path objective beyond an appropriate diagonal representative; it does not deny the usefulness of rotation when boundaries, anisotropic noise, prescribed orientations or different observables are imposed. Persistent isotropic diffusion, spatial linearity and the strain-only cost are central assumptions.

The mathematical results are supported by finite exact and numerical checks in the associated reproducibility package. Those checks are diagnostic and do not replace the proofs. No statement here has yet been verified in the Lean kernel.

## References and access scope

1. L. Cocconi, Y. Shi and A. Vilfan. *Information-Optimal Mixing at Low Reynolds Number*. Physical Review Letters **135**, 037101 (2025). DOI: [10.1103/cl9m-cmhb](https://doi.org/10.1103/cl9m-cmhb). Full final article and [arXiv:2502.03567v2](https://arxiv.org/abs/2502.03567v2) consulted.
2. R. Sabbagh, A. Eldesoukey, M. Abdelgalil and T. T. Georgiou. *On the Isospectral Nature of Minimum-Shear Covariance Control*. IEEE Control Systems Letters **10**, 1171–1176 (2026). DOI: [10.1109/LCSYS.2026.3706320](https://doi.org/10.1109/LCSYS.2026.3706320). Full primary preprint [arXiv:2604.07608v1](https://arxiv.org/abs/2604.07608v1) consulted; journal metadata verified.
3. R. Sabbagh and T. T. Georgiou. *Isospectral Steering*. [arXiv:2604.23895v1](https://arxiv.org/abs/2604.23895v1), 2026. Full primary preprint consulted.
4. Y. Shi. *Quantification and optimization of mixing efficiency in active microfluidic systems*. PhD dissertation, University of Göttingen (2026). DOI: [10.53846/goediss-11826](https://doi.org/10.53846/goediss-11826). Institutional metadata identified; full text not obtained in the present search. Its possible overlap has not been excluded.
5. D. D'Alessandro, M. Dahleh and I. Mezić. *Control of mixing in fluid flow: a maximum entropy approach*. IEEE Transactions on Automatic Control **44**(10), 1852–1863 (1999). DOI: [10.1109/9.793724](https://doi.org/10.1109/9.793724). Metadata and abstract consulted; full text not obtained.

6. E. Tang and R. Golestanian. *Quantifying configurational information for a stochastic particle in a flow-field*. New Journal of Physics **22**, 083060 (2020). DOI: [10.1088/1367-2630/aba76b](https://doi.org/10.1088/1367-2630/aba76b). Full primary preprint [arXiv:1911.00693v2](https://arxiv.org/abs/1911.00693v2) consulted.

The source search is finite and has the explicitly listed full-text limitations. It is not a certification of worldwide priority.
