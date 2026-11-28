# Rank selection, invariant residual planes, and singular crossover in Gaussian Sinkhorn dynamics

## Abstract

We study the Wasserstein gradient flow of the Sinkhorn divergence between centered Gaussian measures and its actual fixed-step pushforward discretization. The transport cost is squared Euclidean distance plus \(\epsilon\mathrm{KL}\), with \(c=\epsilon/4>0\). For arbitrary finite dimension, target covariance \(B\succeq0\), and factor width \(1\le r\le d\), we compute the entire critical factor Hessian and obtain almost-everywhere convergence to the rank-constrained PCA optimum, including repeated and zero target eigenvalues. This gives three different regimes: insufficient rank has a positive approximation bias, exactly matched rank converges exponentially, and excess rank produces algebraic collapse. If \(k=\operatorname{rank}B\lt r\), the residual \((r-k)\)-plane is determined exactly by \(\operatorname{ran}A_0\cap\ker B\). A Schur-complement identity keeps this plane invariant and yields matrix-valued memory and universal loss constants without a commutation assumption.

For full-rank initial covariance and targets \(B_{\eta,D}=\operatorname{diag}(\Lambda,\eta D)\), we prove the joint long-time, near-singular crossover uniformly over bounded positive semidefinite matrix cones, including rotating, repeated and zero spectra. The first correction transports the complete noncommuting initial memory. An explicit step bound independent of the smallest target eigenvalue gives global convergence of the actual fixed-step scheme. Its leading singular profile agrees with the flow, but its first correction is larger: a universal \(\eta\log(1/\eta)\) term replaces the continuous \(\eta\) scale in the rescaled covariance. We give its matrix coefficient and the corresponding loss corrections. The analysis distinguishes population dynamics, numerical discretization, and the fixed-marginal Sinkhorn solver.

## 1. Problem, results, and relation to existing work

### 1.1 The population objective

For probability measures with finite second moment, let

\[
\operatorname{OT}_{\epsilon}(\mu,\nu)
=\inf_{\pi\in\Pi(\mu,\nu)}\left\{\int\|x-y\|^2\,d\pi
  +\epsilon\operatorname{KL}(\pi\mid\mu\otimes\nu)\right\},
\]

\[
S_{\epsilon}(\mu,\nu)=\operatorname{OT}_{\epsilon}(\mu,\nu)
-\tfrac12\operatorname{OT}_{\epsilon}(\mu,\mu)
-\tfrac12\operatorname{OT}_{\epsilon}(\nu,\nu).
\]

We abbreviate the centered Gaussian divergence by \(S_{\epsilon}(A,B)\), and write \(W_2^2(A,B)\) for the corresponding squared Wasserstein distance. The covariance is parameterized as \(A=YY^T\), with a real \(d\times r\) factor. All assertions concern this exact population objective and exact matrix operations. Sampling, inexact inner transport solvers and stochastic gradients are outside the stated results.

Hardion and Lacombe [HL] established Gaussian closure, global convergence from positive definite covariance, the covariance critical points, and quantitative commuting-case behavior. Reshetova, Bai, Wu and Özgür [RBWO, Theorem 2] identified the static rank-constrained PCA optimum. We use these formulas and distinguish them from the dynamic, noncommuting and discretization results developed here. The general avoidance of strict saddles [LPP+], and convergence tools for analytic objectives [AMA], are also existing mathematical ingredients.

### 1.2 The rank and discretization conclusions

Fix \(B\succeq0\), write \(k=\operatorname{rank}B\), and let \(\beta_1\ge\cdots\ge\beta_d\ge0\) be its eigenvalues. The complete Hessian in Section 2 identifies every stable, neutral and unstable factor direction. For Lebesgue-almost every initial factor of width \(r\), the flow selects a covariance retaining the largest \(\min(r,k)\) target eigenvalues. Ties permit the appropriate subspace of the tied eigenspace. The exceptional-set assertion is in factor space; it is not an assertion about every rank-deficient covariance.

| Factor rank | Generic limiting covariance | Long-time behavior |
|---|---|---|
| \(r\lt k\) | A largest-\(r\) spectral truncation of \(B\) | Exponential convergence to a positive minimum loss \(\sum_{j>r}\phi(\beta_j^2)\) |
| \(r=k\) | \(B\) | Exponential convergence, including singular ambient targets |
| \(r>k\) | \(B\) | Algebraic collapse on the fixed plane \(\operatorname{ran}A_0\cap\ker B\), of dimension \(p=r-k\) |

Here \(\phi\) is defined in (R1). In the last row, for every rank-\(r\) trajectory converging to \(B\), let \(\Pi_0\) be the orthogonal projector onto that initial plane. Then

\[
t(A(t)-B)\longrightarrow\frac c2\Pi_0,\qquad
tW_2^2(A(t),B)\longrightarrow\frac{pc}{2},\qquad
t^2S_\epsilon(A(t),B)\longrightarrow\frac{pc}{16}.
\]

Thus the target's ambient nullity alone does not determine the loss exponent or coefficient. Exactly matched rank removes the algebraic tail; excess factor rank determines its multiplicity. The residual plane and its next-order memory retain information about the initialization.

For the true pushforward update

\[
A_{n+1}=(I-hG_B(A_n))A_n(I-hG_B(A_n)),
\]

Section 5 gives an explicit positive step interval, depending on an initial energy bound and upper spectral scales but not on \(\lambda_{\min}^+(B)\). Every positive definite initial covariance converges to \(B\) for each allowed fixed step. Rectangular factors generically select the same PCA optimum when a common step is fixed on a common energy sublevel. The full-rank singular-target precision has the expansion

\[
C_n^{-1}=\frac{2hn}{c}I+\frac{3h}{2c}\log n\,I+H_h
 +O(\log n/n).
\]

The logarithm comes from the discrete update itself, rather than a choice of asymptotic time origin.

### 1.3 A uniform bridge between singular and positive targets

For this part, \(A_0\succ0\), \(\Lambda\succ0\), \(c>0\), the dimensions, and \(L\lt \infty\) are fixed; the fast block may be absent. For every \(0\lt \delta\lt S\lt \infty\), all limits are uniform in \(s\in[\delta,S]\) and \(0\preceq D\preceq LI\). Define

\[
Z_D(s)=\left(\frac2c\int_0^s e^{-2Du/c}\,du\right)^{-1}.
\]

The continuous slow block satisfies

\[
\frac{C_{\eta,D}(s/\eta)}{\eta}
=Z_D(s)-\eta Z_D(s)e^{-Ds/c}H e^{-Ds/c}Z_D(s)+o(\eta),
\]

where one memory matrix \(H\) belongs to the zero-target baseline and is independent of \(D\). In particular the leading-profile error is \(O(\eta)\). The scalar spectral profile is \(x/(1-e^{-8xs/\epsilon})\), with value \(\epsilon/(8s)\) at zero.

For a common allowed fixed step \(h>0\) and \(n_\eta(s)=\lfloor s/(\eta h)\rfloor\), the discrete counterpart instead satisfies

\[
\frac{\eta^{-1}C_{\eta,D,n_\eta(s)}-Z_D(s)}{\eta\log(1/\eta)}
\longrightarrow-\frac{3h}{2c}Z_D(s)e^{-2Ds/c}Z_D(s).
\]

This coefficient is negative definite when the slow block is nonempty. The \(O(\eta\log(1/\eta))\) scale is therefore sharp at fixed nonzero step. Sections 4 and 6 prove the corresponding simultaneous expansions of both losses, with no positive lower bound on the spectrum of \(D\).

### 1.4 Technical comparison and proof guide

The closest population-flow work [HL] leaves the noncommuting quantitative regime to numerical exploration and treats its pushforward scheme through finite-horizon small-step approximation. Our analysis addresses the infinite horizon at fixed step and the joint singular limit, and complements the static PCA statement of [RBWO] with a dynamic selection and rank-dependent decay classification. The general theorem of [LPP+] supplies the null exceptional set after the problem-specific Hessian and all critical points have been identified; it does not supply that identification, the residual-plane law, or the singular crossover.

Chizat, Delalande and Vaškevičius [CDV] give explicit convergence estimates for the fixed-marginal Sinkhorn solver, including a Gaussian sharpness analysis. That solver optimizes transport potentials while this paper evolves a Gaussian marginal or its generator factor. The results concern distinct algorithms. The relevant comparison is the need for parameter-sensitive estimates and justified limit transitions; we do not claim to improve their solver theorem or its broader classes of marginals.

The proof has three concrete mechanisms. First, the complete factor Hessian resolves the rank-constrained critical geometry. Second, an exact Schur-complement precision identity separates an invariant residual plane from exponentially contracting fast blocks. Third, the near-singular inverse equation has an integrable error in continuous time, whereas the discrete recurrence retains a harmonic term. Its accumulation produces the logarithmic bias. These mechanisms explain why pointwise convergence, scalar calculations, and finite-time numerical consistency alone would not establish the stated joint limits.

The notation is local to each detailed section. The self matrix is denoted by \(g\), or equivalently \(F\) in Sections 4 and 6; the target matrix is \(M_B\), or equivalently \(T(\cdot,B)\). A one-argument \(V(A)\) denotes the resolvent \((\sqrt{A^2+c^2I}+cI)^{-1}\); the two-argument \(V(A,B)=-G_B(A)\) in the crossover sections is a velocity matrix. Every block decomposition is restated before it is used. Unsubscripted matrix norms in spectral bounds, inverse bounds and scalar barriers are operator norms. Factor-space gradients, Hessian operator bounds between Frobenius spaces, and fast-coordinate quadratic estimates use the explicitly displayed Frobenius norm. In big-O statements at fixed dimension, either matrix norm gives an equivalent estimate after changing unspecified constants; this equivalence does not change the explicit spectral constants K and J in the step bound.


## 2. Factor geometry and selection at every rank

### 2.1. Normalization and analytic factor objective

Fix c=epsilon/4>0, B in S_+^d, and 1<=r<=d. Write A=YY^T with Y in R^{d x r}. Put

\[
 \phi(x)=\sqrt{c^2+x}-c-c\log\frac{\sqrt{c^2+x}+c}{2c},\qquad x\ge0,
\]

\[
 f_B(Y)=\operatorname{tr}\phi(A^2)+\operatorname{tr}\phi(B^2)
       -2\operatorname{tr}\phi(B^{1/2}AB^{1/2}).                 \tag{R1}
\]

This is the centered Gaussian Sinkhorn divergence with squared Euclidean transport cost and epsilon KL. Its covariance formula and Gaussian gradient flow are existing results; our claims concern the dynamics and critical Hessian below. Define

\[
 g(A)=A(\sqrt{A^2+c^2I}+cI)^{-1},\quad
 T(A,B)=B^{1/2}(\sqrt{B^{1/2}AB^{1/2}+c^2I}+cI)^{-1}B^{1/2},
\]

\[
 G(A)=2(g(A)-T(A,B)),\qquad \nabla f_B(Y)=G(A)Y.             \tag{R2}
\]

The factor flow is Y'=-G(YY^T)Y. Its covariance solves A'=-G(A)A-AG(A). The displayed matrix T satisfies TAT+2cT=B. To verify the displayed formula, let X=B^{1/2}AB^{1/2} and H=(sqrt(X+c^2I)+cI)^{-1}; then HXH+2cH=I on all of R^d, including ker X.

The objective is real analytic on the entire factor space: all square-root arguments have spectrum at least c^2, even at rank-deficient factors. Since 0<=g(A)<=I and 0<=T<=B/(2c),

\[
 \|G(A)\|\le 2+\|B\|/c=:K.                                \tag{R3}
\]

Consequently the flow is complete in both time directions, its fixed-time maps are C^1 diffeomorphisms, and rank(Y(t)) is constant for every finite time. For coercivity, phi(a^2)>=a/2-c follows because the derivative a/(sqrt(a^2+c^2)+c) is at least 1/2 for a>=2c, while the asserted lower bound is nonpositive before 2c. Also phi(x)<=sqrt(x), so Cauchy--Schwarz for the fidelity trace gives

\[
 f_B(Y)\ge\tfrac12\operatorname{tr}A-dc-2\sqrt{\operatorname{tr}A\operatorname{tr}B}
 \ge\tfrac14\|Y\|_F^2-4\operatorname{tr}B-dc.              \tag{R4}
\]

Every forward orbit is bounded, since f_B decreases with derivative -||grad f_B||_F^2. The analytic gradient inequality gives convergence of every factor orbit to a single critical factor. The standard bounded analytic-gradient-flow convergence theorem is used here, not claimed as a new result. One can prove this application by choosing an accumulation point Y_*, applying |f-f(Y_*)|^{1-theta}<=C||grad f|| in its analytic neighborhood, and integrating -d(f-f(Y_*))^theta/dt >=(theta/C)||Y'||. Choosing a sufficiently late entry with sufficiently small energy difference prevents exit from that neighborhood and yields finite remaining length. Thus Y(t)->Y_*.

### 2.2. Critical factors and a complete Hessian formula

Let beta_1>=...>=beta_d>=0 be the eigenvalues of B, with k positive ones. At a critical factor, G(A)Y=0 and hence T A=g(A)A. Transposition gives AT=g(A)A, so T commutes with A. On ran A, T=g(A), and the Riccati identity implies B=A there; on ker A, B=2cT. Therefore A commutes with B and is a spectral truncation of B. This recovers the previously known covariance critical-point classification.

Choose an orthonormal eigenbasis of B and a right factor gauge so that a critical factor of rank q<=min(r,k) is

\[
 Y_*=[\,\operatorname{diag}(\sqrt{\beta_i}:i\in I)\;0\,]
\]

on the selected rows I, with every other row zero. Thus |I|=q and each beta_i>0 for i in I. Let R_i=sqrt(beta_i^2+c^2). In the Euclidean Frobenius metric, the entire Hessian spectrum, with multiplicities supplied by the listed independent coordinates, is:

| Coordinates | Hessian eigenvalue |
|---|---|
| Selected radial coordinate (i,i), i in I | 2 beta_i/R_i |
| Weighted horizontal combination for selected pair i< j | 2(beta_i+beta_j)/(R_i+R_j) |
| Weighted gauge combination for selected pair i< j | 0 |
| Unselected row j not in I, selected column i in I | 2(beta_i-beta_j)/(R_i+c) |
| Selected row i in I, unused factor column alpha>q | 0 |
| Unselected row j not in I, unused column alpha>q | -beta_j/c |

The number of entries, including both modes for each selected pair, is q^2+(d-q)q+d(r-q)=dr, so no coordinates are omitted. Repeated eigenvalues are allowed: a zero in the fourth row is an actual rotational tangent within an equal-eigenvalue eigenspace, not a missing instability.

**Proof of the Hessian.** Write H=YZ^T+ZY^T. Differentiating (R2) gives

\[
 D\nabla f_B(Y)[Z]=G(A)Z+DG(A)[H]Y.                         \tag{R5}
\]

Within the selected block A=B, the covariance derivative of g-T is H_ij/(R_i+R_j). The factor quadratic form there is

\[
 \sum_i\frac{2\beta_i}{R_i}Z_{ii}^2+
 \sum_{i\lt j}\frac{2}{R_i+R_j}
 (\sqrt{\beta_j}Z_{ij}+\sqrt{\beta_i}Z_{ji})^2.
\]

For the pair (Z_ij,Z_ji), the horizontal eigenvector is proportional to (sqrt(beta_j),sqrt(beta_i)), while the gauge eigenvector is proportional to (sqrt(beta_i),-sqrt(beta_j)). Diagonalizing each two-by-two form gives the first three rows. In an unselected row j and selected column i, the divided differences are

\[
 Dg(A)[H]_{ji}=\frac{H_{ji}}{R_i+c},\qquad
 DT(A,B)[H]_{ji}=-\frac{\beta_i\beta_j}{2c(R_i+c)^2}H_{ji}.
\]

Here G(A)_{jj}=-beta_j/c. Since H_ji=sqrt(beta_i)Z_ji, substitution in (R5) gives

\[
 -\frac{\beta_j}{c}+\frac{2\beta_i}{R_i+c}
 +\frac{\beta_i^2\beta_j}{c(R_i+c)^2}
 =\frac{2(\beta_i-\beta_j)}{R_i+c}.
\]

For an unused column, H=0, and (R5) is simply G(A)Z. This proves the last two rows and the whole table. An independent check on the fourth row is obtained by rotating a selected factor column toward an unselected eigenvector: the cross term in (R1) changes by -2[phi(beta_i^2+beta_i(beta_j-beta_i)sin^2 theta)-phi(beta_i^2)], giving the same second derivative after normalizing the factor tangent.

### 2.3. Selection theorem, including ties

Let M_r(B) be the set of covariance matrices that retain the largest min(r,k) eigenvalues of B. At a tied cutoff, retain any required-dimensional subspace of that eigenspace. This is the static PCA minimizer set already identified in the Gaussian Sinkhorn GAN literature.

**Theorem R1 (generic dynamic selection).** For every fixed c>0, B>=0 and 1<=r<=d, for Lebesgue-almost every Y_0 in R^{d x r}, the factor flow converges to a factor Y_infty with Y_infty Y_infty^T in M_r(B). The exceptional set has Lebesgue measure zero in the stated factor space. No claim is made that every rank-r initialization succeeds. At each nonoptimal critical factor there is a strictly negative eigenvalue of the Hessian given explicitly by the preceding table.

**Proof.** If q< min(r,k), there are an unused column and an omitted positive beta_j, giving curvature -beta_j/c<0. If q=r< k and the selected eigenvalues are not a largest-r choice, some omitted beta_j exceeds a selected beta_i, giving 2(beta_i-beta_j)/(R_i+c)<0. All other critical factors are in the PCA set. Coercivity gives a global minimizer; every global minimizer is critical and cannot have a negative Hessian direction. Hence at least one largest-r truncation is a minimizer. All largest-r choices have the same value, namely

\[
 \min f_B=\sum_{j>r}\phi(\beta_j^2),                         \tag{R6}
\]

where terms with j>k vanish, so they all minimize. This proves the asserted landscape without counting the known PCA optimum as novel.

Fix the time-one flow map. It is a C^1 diffeomorphism by (R3). At a critical point its derivative is exp(-Hess f), which has an eigenvalue greater than one precisely when the Hessian has a negative direction. The center-stable-manifold measure-zero theorem, including nonisolated unstable fixed points, therefore excludes convergence to every nonoptimal critical factor outside a null set. Apply the standard countable-cover argument from Lee--Panageas--Piliouras--Simchowitz--Jordan--Recht, Theorem 2 of arXiv:1710.07406: neighborhoods of strict saddles have local center-stable manifolds of codimension at least one; take a countable subcover and all inverse iterates of these null submanifolds. Each convergent orbit tending to such a point eventually remains in one neighborhood. The preimages remain null because the map is locally a diffeomorphism. Factor convergence was proved above, so all other initial factors converge to M_r(B). The set of rank-deficient Y_0 itself is algebraic and null. Ties cause continua of critical points but do not invalidate the countable-cover argument. QED.

#### 2.3.1. Underparameterized and exactly matched rank

When r<=k, every minimizing factor has rank r. Its zero Hessian modes are exactly tangent to the compact smooth manifold of minimizing factors: right orthogonal gauge modes and, at a cutoff tie, rotations within the cutoff eigenspace. The Hessian table has no other zeros. Consequently this manifold is normally attracting.

Let mu_* be the smallest strictly positive number in the Hessian table at a minimizing factor. This number is independent of the choice within tied eigenspaces. For every 0< rho< mu_*, each convergent minimizing orbit has constants C,T with

\[
 \|Y(t)-Y_\infty\|_F+\|A(t)-A_\infty\|_F\le Ce^{-\rho t},
 \qquad f_B(Y(t))-\min f_B\le Ce^{-2\rho t}.                 \tag{R7}
\]

To justify the rate, use a tubular neighborhood of the compact minimizing manifold and write the factor as its nearest point plus a normal displacement. The normal equation has linear part minus the positive normal Hessian and an O(dist^2) remainder; the tangential velocity is O(dist^2). The squared normal norm thus has derivative at most -2rho times itself after choosing the neighborhood small enough. Integrating the tangential velocity gives a limiting point and preserves the same exponential rate. This also treats repeated eigenvalues without a fabricated spectral gap at the cutoff. For a strict cutoff gap, the orientation modes are exactly 2(beta_i-beta_j)/(R_i+c), i<=r< j; they display the actual gap dependence.

When r< k, (R6) is a strictly positive model-capacity bias, despite convergence to the global model optimum. When r=k, A_infty=B and convergence is exponential even if B is singular in ambient dimension d. Thus ambient target singularity alone does not force algebraic loss decay.

### 2.4. Overparameterization and the invariant null-space plane

Fix `c>0`, let `B=diag(Lambda,0_m)` have rank `k`, and let `Y(t)` be a solution of the factor gradient flow with `rank Y(0)=r>k` and `A(t)=Y(t)Y(t)^T -> B`. Set `p=r-k`, so `1<=p<=m`. Write

\[
 A=\begin{pmatrix}R&X\\X^T&C\end{pmatrix},\qquad
 V(A)=\big(\sqrt{A^2+c^2I}+cI\big)^{-1},\qquad g(A)=AV(A),
\]
\[
 T(A,B)=B^{1/2}\big(\sqrt{B^{1/2}AB^{1/2}+c^2I}+cI\big)^{-1}B^{1/2},
 \qquad G=2(g-T).
\]

The equations are `Y'=-GY` and `A'=-GA-AG`. Factor convergence and boundedness follow from the analytic-gradient argument above. The generic-selection theorem ensures the assumed convergence to `B` for Lebesgue-almost every initial factor in the stated factor space. The statements below condition only on this convergence and on initial rank `r`.

The exact conclusions are:

1. `R(t)>0` for every finite `t>=0`, including the initial time.
2. The Schur complement `Q=C-X^T R^{-1}X` is positive semidefinite of rank `p`. Its range is independent of time.
3. Embedded into `ker B`, that range is exactly

   \[
   \mathcal S_0=\operatorname{ran}A(0)\cap\ker B.
   \tag{S1}
   \]

4. There is an exact cancellation, valid without inverting `A`:

   \[
   \boxed{Q'=-4Q[V(A)]_{22}Q.}
   \tag{R11}
   \]

5. In any fixed orthonormal frame `U_0` for the range of `Q(0)`, the positive definite matrix `Z=U_0^T Q U_0` satisfies

   \[
   \boxed{(Z^{-1})'=4U_0^T[V(A)]_{22}U_0.}
   \tag{S3}
   \]

The case `k=0` is included by omitting the empty upper block: `Q=A`, `p=r`, and the fixed plane is `ran A(0)`.

#### 2.4.1. Why the initial upper block is already positive definite

Put `S=Y^T Y`. Functional calculus gives

\[
 g(YY^T)Y=Yg(Y^T Y).
\]

Thus the factor equation is also

\[
 Y'=2T(A,B)Y-2Yg(S).
 \tag{S4}
\]

The target support forces `T=diag(T_+,0_m)`. Along the given trajectory, solve the linear matrix equations

\[
 P_+'=2T_+P_+,\quad P_+(0)=I_k,
 \qquad W'=-2Wg(S),\quad W(0)=I_r.
\]

Both fundamental matrices are invertible at every finite time. Differentiation and uniqueness for the resulting linear matrix equation give

\[
 Y(t)=\operatorname{diag}(P_+(t),I_m)\,Y(0)W(t).
 \tag{S5}
\]

If `F` denotes the first `k` rows of `Y`, then `F(t)=P_+(t)F(0)W(t)`, so `rank F(t)=rank F(0)`. Since `F(t)F(t)^T=R(t)->Lambda>0`, that common rank must be `k`. Therefore `R(t)>0` for all finite times, not merely for sufficiently large times.

Equation (S5) also shows directly that

\[
 \operatorname{ran}Y(t)\cap\ker B
 =\operatorname{ran}Y(0)\cap\ker B.
 \tag{S6}
\]

Indeed, the invertible left multiplier in (S5) acts as the identity on `ker B`, and its inverse has the same property. The invertible right multiplier changes no column space. The projection of `ran Y(0)` onto `ran B` is surjective because `rank F(0)=k`; hence the fixed intersection in (S6) has dimension `r-k=p`.

Set `L=X^T R^{-1}`. The congruence

\[
 A=
 \begin{pmatrix}I&0\\L&I\end{pmatrix}
 \begin{pmatrix}R&0\\0&Q\end{pmatrix}
 \begin{pmatrix}I&L^T\\0&I\end{pmatrix}
\]

shows `Q>=0`, `rank Q=r-k`, and

\[
 \left\{\binom0v:v\in\operatorname{ran}Q\right\}
 =\operatorname{ran}A\cap\ker B.
\]

This proves the exact initial-plane description (S1).

#### 2.4.2. Exact Schur-complement evolution

For a direct derivation that never uses `A^{-1}`, put `K=(-L,I_m)`. Then

\[
 KA=(0,Q),\qquad AK^T=\binom0Q,\qquad Q=KAK^T.
\]

The terms containing `K'=(-L',0)` vanish when differentiating `KAK^T`. Consequently

\[
 Q'=KA'K^T=-HQ-QH^T,\qquad H=G_{22}-LG_{12}.
 \tag{R9}
\]

Both the second block row and the second block column of `T` vanish. Since `g(A)=AV(A)`, block multiplication gives

\[
 g(A)_{12}=RV_{12}+XV_{22},\qquad
 g(A)_{22}=X^TV_{12}+CV_{22},
\]
\[
 g(A)_{22}-Lg(A)_{12}
 =(C-X^TR^{-1}X)V_{22}=QV_{22}.
\]

Therefore

\[
 \boxed{H=2Q[V(A)]_{22}.}
 \tag{R10}
\]

Because `V_{22}` is symmetric, (R9) becomes precisely (R11).

This identity independently verifies exact projector preservation. If `Pi` is the orthogonal range projector of `Q`, differentiation of `(I-Pi)Q=0` and restriction to the positive range give

\[
 \Pi'\Pi=-(I-\Pi)H\Pi=0,
\]

because `H=2QV_{22}`. Transposing and using `Pi Pi' Pi=0` yields

\[
 \boxed{\Pi'=0,\qquad\Pi(t)=\Pi(0)=:\Pi_0.}
 \tag{R12}
\]

Thus the surviving range projector is exactly constant.

#### 2.4.3. Restricted precision and unconditional two-sided slow bounds

Choose once and for all an `m x p` matrix `U_0` with orthonormal columns spanning `ran Q(0)`. By the previous section,

\[
 Q(t)=U_0Z(t)U_0^T,\qquad Z(t)>0.
\]

Equation (R11) gives

\[
 Z'=-4Z\big(U_0^TV_{22}U_0\big)Z,
\]

and ordinary differentiation of this `p x p` inverse gives (S3). No inverse or pseudoinverse is taken on the zero eigenspace of `Q`.

Let `M=sup_{t>=0}||A(t)||_op< infinity`, and define

\[
 v_M=\frac1{\sqrt{M^2+c^2}+c}>0.
\]

Spectral calculus yields `v_M I <= V(A(t)) <= I/(2c)`. Compression to the fixed orthonormal frame and integration of (S3) give the exact bounds

\[
 \boxed{
 Z(0)^{-1}+4v_MtI_p
 \preceq Z(t)^{-1}
 \preceq Z(0)^{-1}+\frac{2t}{c}I_p.}
 \tag{S8}
\]

In particular, all `p` positive eigenvalues of `Q` are bounded above and below by positive constants times `(1+t)^{-1}`. This conclusion precedes any asymptotic expansion, so the subsequent inverse expansion has no circular assumption about the smallest positive eigenvalue.

#### 2.4.4. Fast variables and the integrable precision correction

For `k>0`, write the fast coordinates as `x=(R-Lambda,X)`. The manifold `R=Lambda,X=0` is exactly invariant for every sufficiently small symmetric `C`, and the fast linearization at `B` has strictly negative eigenvalues. Its smallest decay rate is

\[
 \rho_f=\min_{1\le i\le k}
 \frac{2\lambda_i}{\sqrt{\lambda_i^2+c^2}+c}>0.
\]

For every `0< gamma< rho_f`, analyticity and the exact absence of forcing at `x=0` give

\[
 x'=L_fx+N_f(x,C),\qquad
 \|N_f(x,C)\|\le K(\|x\|+\|C\|)\|x\|,
\]

where `L_f` is self-adjoint and `L_f<=-rho_f I` in the Frobenius coordinates. Since `A(t)->B`, a direct Gronwall estimate gives

\[
 \|R-\Lambda\|+\|X\|=O(e^{-\gamma t}).
 \tag{R8}
\]

This derivation uses positive semidefiniteness and convergence, and does not require invertibility of `A`. Therefore

\[
 C-Q=X^TR^{-1}X=O(e^{-2\gamma t}).
\]

Conjugation by `diag(I_k,-I_m)` changes the sign of `X` and leaves the `22` block of `V(A)` unchanged. At `X=0`, that block is `V(C)` independently of `R`. Analytic Taylor expansion, uniform for `R` near `Lambda` and `C` near zero, consequently gives

\[
 V(A)_{22}=V(C)+O(\|X\|^2)=V(Q)+O(e^{-2\gamma t}).
\]

Because `Q=U_0 ZU_0^T`, compression of `V(Q)` to the fixed frame is exactly `V(Z)`. Equation (S3) therefore implies

\[
 \begin{aligned}
 (Z^{-1})'
 &=4V(Z)+O(e^{-2\gamma t})\\
 &=\frac2cI_p-\frac1{2c^3}Z^2
   +\frac1{4c^5}Z^4+O(\|Z\|^6)+O(e^{-2\gamma t}).
 \end{aligned}
 \tag{S9}
\]

For `k=0`, all fast coordinates are absent, `V(A)=V(Q)`, and the exponential error in (S9) is zero.

The bounds (S8) imply `Z=O(t^{-1})`. Thus `(Z^{-1})'-2I_p/c=O(t^{-2})+O(e^{-2gamma t})` is integrable. The finite symmetric memory matrix is explicitly

\[
 \boxed{
 H=Z(0)^{-1}
 +\int_0^\infty
 \left(4U_0^T[V(A(s))]_{22}U_0-\frac2cI_p\right)\,ds.}
 \tag{S10}
\]

The exact spectral upper bound on `V(A)` makes the integrand negative semidefinite at every time. Therefore

\[
 H\preceq Z(0)^{-1}.
\]

This is a one-sided bound; `H` itself need not be positive. The plane is determined by the initial intersection (S1), while the memory integral retains the entire transient range and cross-block motion.

#### 2.4.5. Covariance expansion and loss limits

The tail of (S10) first gives

\[
 Z(t)^{-1}=\frac{2t}{c}I_p+H+O(t^{-1}),
\]

and inversion gives

\[
 Q(t)=\frac{c}{2t}\Pi_0-
 \frac{c^2}{4t^2}U_0HU_0^T+O(t^{-3}),
 \qquad \Pi_0=U_0U_0^T.
 \tag{R14}
\]

The next terms follow from the same exact restricted precision equation. Substituting

\[
 Z^2=\frac{c^2}{4t^2}I_p-\frac{c^3}{4t^3}H+O(t^{-4})
\]

into (S9) and integrating its tail yields

\[
 Z(t)^{-1}=\frac{2t}{c}I_p+H+
 \frac{I_p}{8ct}-\frac{H}{16t^2}+O(t^{-3}).
\]

Consequently

\[
 Q(t)=\frac{c}{2t}\Pi_0-
 \frac{c^2}{4t^2}U_0HU_0^T+
 \frac1{t^3}U_0\left(\frac{c^3}{8}H^2-\frac{c}{32}I_p\right)U_0^T
 +O(t^{-4}).
 \tag{S12}
\]

The sign of the precision tail is fixed by

\[
 Z(t)^{-1}-\frac{2t}{c}I_p-H
 =-\int_t^\infty\left((Z(s)^{-1})'-\frac2cI_p\right)\,ds.
\]

Let `widehat U_0=(0,U_0)^T` and `widehat Pi_0=widehat U_0 widehat U_0^T`. Since the upper and cross blocks decay exponentially and `C-Q` does also,

\[
 t(A(t)-B)\longrightarrow\frac c2\widehat\Pi_0,\qquad
 \operatorname{ran}\widehat\Pi_0=\operatorname{ran}A(0)\cap\ker B.
\]

The standard Gaussian Wasserstein formula is `tr C` plus a smooth quadratic range-block error. The Sinkhorn divergence is `tr phi(C^2)` plus exponentially small range and cross-block errors, with `phi(x)=x/(4c)+O(x^2)`. Hence

\[
 t(A(t)-B)\longrightarrow\frac c2\widehat\Pi_0,\qquad
 tW_2^2(\mathcal N(0,A(t)),\mathcal N(0,B))\longrightarrow\frac{pc}{2},
 \qquad
 t^2S_\epsilon(\mathcal N(0,A(t)),\mathcal N(0,B))\longrightarrow\frac{pc}{16}.
 \tag{R13}
\]

Changing the initial orthonormal frame to `U_0 O`, with `O` orthogonal, conjugates `H` by `O^T H O`. Therefore the supported ambient memory operator `widehat U_0 H widehat U_0^T` is independent of the frame. None of these statements assumes simultaneous diagonalization of `A(0)` and `B`.

All constants here may depend on the fixed trajectory, target, `c`, and dimension. These fixed-target asymptotics do not assert parameter-uniform crossover.

### 2.5. Fixed-step factor gradient descent

The true pushforward scheme is exactly factor gradient descent,

\[
 Y_{n+1}=(I-hG(A_n))Y_n,\quad A_n=Y_nY_n^T.                \tag{R15}
\]

For a fixed energy bound E_0>min f_B define R^2=4E_0+16 tr B+4dc, J=1/c+||B||^2/(4c^3), K=2+||B||/c and L=K+8JR^2. For 0< h< min(1/(2K),1/L), every Y_0 with f_B(Y_0)< E_0 stays in this open sublevel, decreases f by at least h||grad f||^2/2, preserves its rank, and converges to a critical factor. These claims follow from the coercivity bound, ||DG||<=J and the Hessian bound K+2J||Y||^2 on the ball 2R; see Section 5 for the full descent and analytic-convergence proof.

The map Y->Y-h grad f_B(Y) has invertible derivative on the invariant sublevel because ||h Hess f||<1 there. Every nonoptimal critical point has an expanding eigenvalue 1-h lambda>1 by the Hessian table. The same local-diffeomorphism and center-stable measure-zero theorem therefore applies on this invariant open set. Hence almost every initialization in this fixed sublevel converges to a member of M_r(B). It is essential that h is fixed on the sublevel when making the measure statement: no inference is made from a family of exceptional sets for steps individually chosen as a function of Y_0. The admissible interval depends on an upper energy and upper spectral scale, never on the smallest positive eigenvalue of B.

For r<=k, the local linear contraction factors normal to the optimum manifold are precisely 1-h lambda for the positive Hessian eigenvalues lambda in the table.


## 3. Sharp full-rank asymptotics without commutation

### 3.1. Exact matrix flow and the one imported qualitative result

Let `A(0)=A0>0`, let `B>=0`, and put

\[
R(A)=(A^2+c^2I)^{1/2},\qquad
V(A)=(R(A)+cI)^{-1},\qquad g(A)=A V(A),
\]
\[
M_B(A)=B^{1/2}\big((B^{1/2}AB^{1/2}+c^2I)^{1/2}+cI\big)^{-1}B^{1/2},
\qquad G_B(A)=2(g(A)-M_B(A)).
\]

The covariance equation is

\[
\dot A=-G_B(A)A-AG_B(A)
       =-4A g(A)+2(M_B(A)A+AM_B(A)).                 \tag{F1}
\]

These formulas are the Gaussian formula and covariance equation of Hardion--Lacombe, *The Wasserstein gradient flow of the Sinkhorn divergence between Gaussian distributions*, arXiv:2602.10726v3 (2026), Proposition 2.1 and Theorem 4.1, in the notation `c=epsilon/4`. Their Proposition 4.5, equation (4.6), checks the factor four in the scalar reduction. Source: [source](https://arxiv.org/pdf/2602.10726). The qualitative result imported below is their Theorem 4.1: the solution is global, bounded, positive definite at every finite time, and `A(t)->B` for every `A0>0`. Gaussian invariance, qualitative convergence, and the commuting scalar equation are not claimed as new.

All matrix functions in (F1) are real analytic on a neighborhood of any fixed bounded set of positive semidefinite matrices. The strictly positive `c^2 I` under each square root is essential here. The maps also satisfy the Riccati identities

\[
g(A)A g(A)+2c g(A)=A,\qquad
M_B(A)A M_B(A)+2cM_B(A)=B.                         \tag{F2}
\]

The second identity follows by conjugating the scalar identity
`x/(sqrt(x+c^2)+c)^2+2c/(sqrt(x+c^2)+c)=1` with `B^{1/2}`. It holds without an inverse of `A` or `B`, so singular targets cause no problem.

### 3.2. Full linearized spectrum, including the zero directions

Choose an orthogonal eigenbasis of `B`, with eigenvalues `b_i>=0`. Set

\[
r_i=\sqrt{b_i^2+c^2},\quad T=g(B),\quad R=\sqrt{B^2+c^2I}.
\]

At `A=B`, both `g` and `M_B` equal `T`, and `BT+cI=R`. Differentiate (F2) in a symmetric direction `H`. If `U=Dg(B)[H]` and `W=DM_B(B)[H]`, then

\[
RU+UR=H-THT,\qquad RW+WR=-THT.
\]

Consequently

\[
R(U-W)+(U-W)R=H,\qquad
(DG_B(B)[H])_{ij}=\frac{2H_{ij}}{r_i+r_j}.        \tag{F3}
\]

Since `G_B(B)=0`, differentiating (F1) gives

\[
(DF_B(B)[H])_{ij}=-\rho_{ij}H_{ij},\qquad
\rho_{ij}=\frac{2(b_i+b_j)}{r_i+r_j}.             \tag{F4}
\]

This is the complete covariance linearization on real symmetric matrices, including repeated eigenvalues. No choice inside a repeated eigenspace changes the spectrum. Exactly the entries with `b_i=b_j=0` have zero eigenvalue. The Euclidean Hessian of the covariance Sinkhorn functional is instead strictly positive:

\[
\nabla_A S_\epsilon(A,B)=g(A)-M_B(A),\qquad
\nabla_A^2S_\epsilon(B,B)[H]=\mathcal L_R^{-1}H,
\quad\mathcal L_R X=RX+XR.                       \tag{F5}
\]

Thus the zero covariance-flow rates arise from the degenerate Wasserstein metric, not from a zero Euclidean Hessian of the loss.

#### 3.2.1. Positive definite target

If `B>0`, let

\[
\rho_* =\min_{i,j}\rho_{ij}
=\frac{2\lambda_{\min}(B)}{\sqrt{\lambda_{\min}(B)^2+c^2}}>0.
\]

The equality holds because each `rho_ij` is a weighted average of `2b_i/r_i` and `2b_j/r_j`, with weights `r_i,r_j`. Writing `E=A-B`, analyticity gives

\[
\dot E=LE+N(E),\quad \langle E,LE\rangle_F\le-\rho_*\|E\|_F^2,
\quad \|N(E)\|_F\le K\|E\|_F^2
\]

near zero. Qualitative convergence first gives, for any chosen `mu` with `rho_*/2< mu< rho_*`, a time `T` after which `||E(t)||<=C exp(-mu(t-T))`. Variation of constants then yields

\[
\|E(t)\|_F\le e^{-\rho_*(t-T)}\|E(T)\|_F
+K\int_T^t e^{-\rho_*(t-s)}C^2e^{-2\mu(s-T)}\,ds
\le C' e^{-\rho_*(t-T)}.
\]

Absorbing the compact interval `[0,T]` into the constant proves

\[
\boxed{\|A(t)-B\|_F\le C(A_0,B,c)e^{-\rho_*t}.}  \tag{F6}
\]

The exponent is sharp in general: choose a commuting initial covariance equal to `B` except for a nonzero small perturbation along an eigenvector with eigenvalue `lambda_min(B)`. The scalar one-dimensional stable equation has nonzero asymptotic amplitude at rate `rho_*` (integrate the equation for the logarithm of its nonzero scalar error, whose nonlinear correction is integrable). Both squared Wasserstein distance and Sinkhorn divergence are bounded by `C e^{-2rho_*t}` because they have quadratic Taylor bounds at positive definite `B`. The mean, if not centered, evolves independently as `m(t)-m_B=e^{-2t}(m_0-m_B)`.

### 3.3. An exact invariant slow manifold and exponential fast variables

Suppose `B=diag(Lambda,0_m)` with `Lambda>0` of size `k`, and `m>0`. The case `k=0` is allowed. Write

\[
A=\begin{pmatrix}P&Q\\Q^T&C\end{pmatrix},\qquad
x=\begin{pmatrix}P-\Lambda&Q\\Q^T&0\end{pmatrix}.
\]

For every sufficiently small symmetric `C`, not just along the actual solution,

\[
F_B(\operatorname{diag}(\Lambda,C))
=\operatorname{diag}\big(0,-4(C^2+c^2I)^{1/2}+4cI\big).   \tag{F7}
\]

Therefore the set `P=Lambda,Q=0` is an **exact** invariant manifold, with no forcing of its fast coordinates by `C`. This is stronger than a formal center-manifold expansion and avoids an unproved normal-form replacement.

Project (F1) to the coordinates of `x`. The derivative there at `(x,C)=(0,0)` is the diagonal, self-adjoint restriction `L_f` of (F4). All its eigenvalues are negative. Let

\[
\rho_f=\min\{\rho_{ij}: b_i+b_j>0\}
=\min_{b_i>0}\frac{2b_i}{\sqrt{b_i^2+c^2}+c}.
\]

By (F7) and the mean-value formula in the `x` variables, analyticity gives

\[
\dot x=L_f x+N_f(x,C),\qquad
\|N_f(x,C)\|_F\le K(\|x\|_F+\|C\|_F)\|x\|_F.    \tag{F8}
\]

For every `0< gamma< rho_f`, qualitative convergence ensures that the coefficient multiplying `||x||` in the remainder is at most `rho_f-gamma` after some time. Taking the Frobenius inner product with `x` and applying Gronwall proves

\[
\|P(t)-\Lambda\|_F+\|Q(t)\|_F\le C_\gamma e^{-\gamma t}.  \tag{F9}
\]

This estimate does not require any lower bound on a nonzero eigenvalue of `C`, any commutation assumption, or any assertion that all eigenspaces of `A(t)` have already aligned. When `k=0` the fast variables are absent and (F9) is omitted.

### 3.4. Exact precision-block cancellation and two-sided slow bounds

Put `K=A^{-1}` and let `Y=K_KK` be its lower-right block. Inverting (F1) gives

\[
\dot K=KG_B+G_BK
=4V(A)-2(KM_B+M_BK).                              \tag{F10}
\]

Because `B=diag(Lambda,0)`, the last `m` rows and columns of `M_B(A)` vanish for every `A`. Thus the lower-right block of both `KM_B` and `M_BK` vanishes, and

\[
\boxed{\dot Y=4[V(A)]_{KK}.}                      \tag{F11}
\]

This is an exact identity, not a leading-order approximation. If `||A(t)||op<=L` (the imported global boundedness), spectral calculus yields

\[
\frac1{\sqrt{L^2+c^2}+c}I\preceq V(A(t))\preceq\frac1{2c}I.
\]

Taking principal blocks and integrating gives

\[
Y(0)+\frac{4t}{\sqrt{L^2+c^2}+c}I
\preceq Y(t)\preceq Y(0)+\frac{2t}{c}I.             \tag{F12}
\]

In particular `Y` is positive definite and has two-sided linear growth. For `k>0`, block inversion gives

\[
C=Y^{-1}+Q^TP^{-1}Q.                              \tag{F13}
\]

Since `P->Lambda>0`, (F9) makes the second term exponentially small. For `k=0`, simply `C=A=Y^{-1}`. Hence

\[
\|C(t)\|=O(t^{-1}),\qquad
\lambda_{\min}(C(t))\ge\lambda_{\min}(Y(t)^{-1})\ge\frac{a}{1+t}
\]

for some `a>0`. There is no use of an invalid additive-perturbation lower bound for the slow equation.

### 3.5. Finite noncommutative memory and next-order covariance law

Let `J=diag(I_k,-I_m)`. Functional calculus gives `V(JAJ)=JV(A)J`; consequently the `KK` block of `V(A)` is even in `Q`. At `Q=0` it equals `V(C)` independently of `P`. Taylor's theorem on a compact neighborhood of `(Lambda,0,0)` therefore gives

\[
[V(A)]_{KK}=V(C)+O(\|Q\|_F^2).                    \tag{F14}
\]

The scalar analytic expansion, applied spectrally to small symmetric `C`, is

\[
4V(C)=\frac2c I-\frac1{2c^3}C^2+\frac1{4c^5}C^4+O(\|C\|^6).
\]

Combining this with (F9), (F11), (F12), and (F13) gives, for some `a_e>0`,

\[
\dot Y=\frac2cI-\frac1{2c^3}Y^{-2}+O(t^{-4})+O(e^{-a_e t}).  \tag{F15}
\]

In particular `Y'-2I/c=O(t^-2)`, an integrable matrix-valued function. Define the finite symmetric memory matrix

\[
H=\lim_{t\to\infty}\left(Y(t)-\frac{2t}{c}I\right)
=Y(0)+\int_0^\infty\left(4[V(A(u))]_{KK}-\frac2cI\right)\,du. \tag{F16}
\]

The integral converges in every matrix norm. Since its integrand is negative semidefinite, `H<=Y(0)` in Loewner order; `H` itself need not be positive. It depends on the entire transient trajectory, including the noncommuting range/cross motion.

Equation (F15) first yields `Y=(2t/c)I+H+O(t^-1)`, so

\[
Y^{-2}=\frac{c^2}{4t^2}I-\frac{c^3}{4t^3}H+O(t^{-4}).
\]

Integrating the tail of (F15) now yields

\[
\boxed{Y(t)=\frac{2t}{c}I+H+\frac{I}{8ct}-\frac{H}{16t^2}+O(t^{-3}).} \tag{F17}
\]

Here the sign is fixed by
`Y(t)-2tI/c-H=-integral_t^infinity(Y'(u)-2I/c)du`.
Inverting the first three terms of (F17), then using (F13), gives

\[
\boxed{
C(t)=\frac{c}{2t}I-\frac{c^2}{4t^2}H
+\frac1{t^3}\left(\frac{c^3}{8}H^2-\frac{c}{32}I\right)+O(t^{-4}).} \tag{F18}
\]

No simultaneous diagonalization of `A0` and `B` is used. The products in the asymptotic formula involve only the single symmetric matrix `H`; commutativity is not imposed on finite-time `C(t)`.

#### 3.5.1. Exact memory when the entire target is zero

For `B=0`, the covariance eigenvectors stay fixed and (F1) reduces to the scalar equation `a'=-4(sqrt(a^2+c^2)-c)`. Define

\[
\Psi(a)=\frac{\sqrt{a^2+c^2}+c}{a}-\operatorname{arsinh}(a/c).
\]

Direct differentiation gives `Psi(a(t))=4t+Psi(a(0))`. Since
`Psi(a)=2c/a-a/(2c)+O(a^3)`, spectral functional calculus identifies

\[
H=\frac1{2c}\Psi(A_0).                            \tag{F19}
\]

This supplies an exact scalar/matrix check of all constants in (F17)--(F18) and shows that memory is not in general a positive time shift.

### 3.6. Loss asymptotics and their next corrections

For centered Gaussians with target `diag(Lambda,0)`, the exact Wasserstein formula is

\[
W_2^2(A,B)=\operatorname{tr}C+
\operatorname{tr}\left(P+\Lambda-2(\Lambda^{1/2}P\Lambda^{1/2})^{1/2}\right).
\]

The second term is `O(||P-Lambda||_F^2)` by the smooth quadratic expansion at `P=Lambda`, so it is exponentially small. In particular

\[
\boxed{
W_2^2(A(t),B)=\frac{mc}{2t}-\frac{c^2\operatorname{tr}H}{4t^2}
+\frac{c^3\operatorname{tr}(H^2)/8-mc/32}{t^3}+O(t^{-4}).} \tag{F20}
\]

At `A=diag(Lambda,C)`, additivity across orthogonal blocks gives

\[
S_\epsilon(A,B)=\operatorname{tr}\left[
\sqrt{C^2+c^2I}-cI
-c\log\left(\frac{\sqrt{C^2+c^2I}+cI}{2c}\right)\right].     \tag{F21}
\]

The expression has derivative `g(C)` and equals zero at `C=0`. Thus

\[
S_\epsilon(\operatorname{diag}(\Lambda,C),B)
=\frac{\operatorname{tr}C^2}{4c}-\frac{\operatorname{tr}C^4}{32c^3}+O(\|C\|^6).
\]

The general `A` differs by an exponentially small amount in the loss: the covariance formula is smooth on a neighborhood of the limiting positive semidefinite point, and (F9) applies. Substitution of (F18) yields

\[
\boxed{
S_\epsilon(A(t),B)=\frac{mc}{16t^2}
-\frac{c^2\operatorname{tr}H}{16t^3}
+\frac{3c^3\operatorname{tr}(H^2)/64-5mc/512}{t^4}
+O(t^{-5}).}                                      \tag{F22}
\]

Consequently the three fixed-degenerate limits hold:

\[
tC(t)\longrightarrow\frac\epsilon8 I_m,\qquad
tW_2^2(A(t),B)\longrightarrow\frac{m\epsilon}8,\qquad
t^2S_\epsilon(A(t),B)\longrightarrow\frac{m\epsilon}{64}.
\]

All constants in the big-O terms may depend on the fixed `A0`, `B`, `c`, and dimension. These are fixed-target statements; parameter-uniform crossover does not follow from them and requires a separate argument. A noncentered mean adds only an `exp(-4t)` term to both losses and does not alter any displayed algebraic coefficient.

### 3.7. Scope of the fixed-target result

The proof above closes the fixed-target problem, modulo the explicitly credited qualitative global theorem. It proves the full covariance linearization, a sharp positive-definite exponential rate, exponential stability of the noncommuting fast blocks, an exact precision-block identity, a finite trajectory-dependent memory matrix, and explicit next-order covariance and loss laws. The zero target, repeated target eigenvalues, and an arbitrary positive definite noncommuting initial covariance are included.


## 4. Uniform continuous crossover and transported memory

### 4.1. Normalization and exact vector field

Put \(c=\epsilon/4>0\). For positive semidefinite matrices \(A,B\), define

\[
 F(A)=A\bigl(\sqrt{A^2+c^2I}+cI\bigr)^{-1},\qquad
 T(A,B)=B^{1/2}\bigl(\sqrt{B^{1/2}AB^{1/2}+c^2I}+cI\bigr)^{-1}B^{1/2}.
\]

The covariance vector field in the squared-Euclidean-cost, \(\epsilon\,
\mathrm{KL}\) normalization is

\[
 \mathcal F(A,B)=2\{T(A,B)A+AT(A,B)-2AF(A)\}.                 \tag{C1.1}
\]

This is the covariance ODE in Hardion--Lacombe, arXiv:2602.10726v3,
Proposition 2.1 and Theorem 4.1, with their gradient matrix
\(G=2(F-T)\). The inspected arXiv v3 is the 35-page manuscript dated November 18, 2026. Their global result is used only to
assert that a positive definite initial covariance stays positive definite
at finite times and converges to its positive semidefinite target.

Two exact identities will be useful:

\[
 TAT+2cT=B,\qquad FAF+2cF=A,                               \tag{C1.2}
\]

and

\[
 0\preceq T(A,B)\preceq B/(2c),\qquad
 0\preceq F(A)\preceq A/(2c).                             \tag{C1.3}
\]

The last inequality follows by spectral calculus, not by an invalid
commutation of \(A\) and \(B\).

Fix an orthogonal splitting \(\mathbb R^d=\mathbb R^k\oplus\mathbb R^m\),
\(\Lambda\succ0\), and \(A_0\succ0\). The case \(k=0\) is allowed;
every expression involving the fast block is then omitted. Let

\[
 B_{\eta,D}=\operatorname{diag}(\Lambda,\eta D),\quad
 0\preceq D\preceq LI_m,\quad \eta\ge0,
\qquad
 A_{\eta,D}(t)=
 \begin{pmatrix}R(t)&Y(t)\\Y(t)^T&C(t)\end{pmatrix}.
                                                               \tag{C1.4}
\]

Here \(L\lt \infty\) is fixed. Thus the theorem below is uniform over an
entire compact matrix cone, including changing eigenspaces, eigenvalue
collisions, and zero eigenvalues. It does not require \(D\) to commute
with the initial slow block or with any other \(D\) under consideration.

### 4.2. Main theorem

Define

\[
 V_D(s)=\frac2c\int_0^s e^{-2Du/c}\,du,\qquad
 Z_D(s)=V_D(s)^{-1}=h_s(D),                                \tag{C2.1}
\]

where \(h_s(x)=x/(1-e^{-2xs/c})\) for \(x>0\), and
\(h_s(0)=c/(2s)\). For every \(0\lt \delta\lt S\lt \infty\), there are constants
\(K,\eta_0>0\), depending on the fixed data and \(L,\delta,S\), such that

\[
 \sup_{0\preceq D\preceq LI}\sup_{\delta\le s\le S}
 \left\|\eta^{-1}C_{\eta,D}(s/\eta)-Z_D(s)\right\|\le K\eta
 \quad(0\lt \eta\le\eta_0).                                  \tag{C2.2}
\]

There is one symmetric matrix, depending on \(A_0,\Lambda,c\) but **not**
on \(D\),

\[
 H=\lim_{t\to\infty}\left(C_{0}(t)^{-1}-\frac{2t}{c}I_m\right),
                                                               \tag{C2.3}
\]

and the stronger expansion holds uniformly over the same \(D,s\) set:

\[
 C_{\eta,D}(s/\eta)=\eta Z_D(s)+\eta^2 M_D(s)+o(\eta^2),
 \qquad
 M_D(s)=-Z_D(s)e^{-Ds/c}H e^{-Ds/c}Z_D(s).                  \tag{C2.4}
\]

No commutation of \(H\) and \(D\) is assumed. The two exponential factors
in (C2.4) are essential. In particular, the first memory correction generally
retains off-diagonal information in a basis diagonalizing \(D\), although
the leading profile is spectral.

Let \(\mathsf S_c(A,B)\) denote the centered Gaussian Sinkhorn divergence
and \(\mathsf W(A,B)\) the squared Gaussian Wasserstein distance. Write

\[
 \Psi_D(s)=\frac1{4c}\|Z_D(s)-D\|_F^2,
 \quad
 \Omega_D(s)=\operatorname{tr}
 \{Z_D(s)+D-2(D^{1/2}Z_D(s)D^{1/2})^{1/2}\}.
                                                               \tag{C2.5}
\]

Then, again uniformly over the same compact set,

\[
 \mathsf S_c(A_{\eta,D}(s/\eta),B_{\eta,D})
 =\eta^2\Psi_D(s)
 +\frac{\eta^3}{2c}\operatorname{tr}[(Z_D(s)-D)M_D(s)]
 +o(\eta^3),                                                \tag{C2.6}
\]

and

\[
 \mathsf W(A_{\eta,D}(s/\eta),B_{\eta,D})
 =\eta\Omega_D(s)
 +\eta^2\operatorname{tr}[(I-\sqrt{D}\,Z_D(s)^{-1/2})M_D(s)]
 +o(\eta^2).                                                \tag{C2.7}
\]

These formulas also hold when \(D\) is singular. Its square root is the
ordinary positive semidefinite square root. The product in (C2.7) is
symmetric because \(D\) and \(Z_D(s)\) commute.

### 4.3. Analyticity and exact fast-block attraction

Set \(B_0=\operatorname{diag}(\Lambda,0)\). We first work in a fixed
small neighborhood of \((A,B)=(B_0,B_0)\). The maps \(F,T\), and hence
\(\mathcal F\), are real analytic there even though \(B_0\) is singular.
For \(F\) this follows directly from the analytic square root at
\(B_0^2+c^2I\succ0\). For \(T\), use the implicit equation (C1.2).
Diagonalize \(B_0\), put \(b_i\ge0\),
\(r_i=\sqrt{b_i^2+c^2}\), and \(q_i=b_i/(r_i+c)\). At the base point
the derivative of \(TAT+2cT-B\) in \(T\) sends a symmetric perturbation
\(K\) to the matrix with entries \((r_i+r_j)K_{ij}\). It is invertible.
The analytic implicit-function theorem therefore gives the required
extension. The extension agrees with the positive solution on the
positive-semidefinite domain by (C1.2) and the displayed square-root formula.

Differentiating (C1.2) in \(A\) with fixed \(B=B_0\) gives

\[
 (D_AT)_{ij}[H]=-\frac{q_iq_j}{r_i+r_j}H_{ij},\qquad
 (D F)_{ij}[H]=\frac{1-q_iq_j}{r_i+r_j}H_{ij}.
\]

Since \(F(B_0)=T(B_0,B_0)\), the linearized covariance field is

\[
 (D_A\mathcal F)_{ij}[H]
 =-\frac{2(b_i+b_j)}{r_i+r_j}H_{ij}.                        \tag{C3.1}
\]

Every component outside the slow-slow block has a strictly negative
coefficient. This derivative is self-adjoint for the Frobenius inner
product. Let the fast variable be

\[
 U=\begin{pmatrix}R-\Lambda&Y\\Y^T&0\end{pmatrix}.
\]

For every small \(C,E\), the set
\(A=\operatorname{diag}(\Lambda,C)\),
\(B=\operatorname{diag}(\Lambda,E)\) is exactly invariant, with the
upper block fixed at \(\Lambda\). This follows by applying the matrix
functions blockwise. Consequently the fast field vanishes at \(U=0\),
and Taylor's formula in \(U\), (C3.1), and continuity of its derivative give
constants \(r,\gamma>0\) such that

\[
 \frac12\frac d{dt}\|U\|_F^2\le-\gamma\|U\|_F^2             \tag{C3.2}
\]

whenever \(\|U\|_F\le r\), \(\|C\|\le r\), and \(\|E\|\le r\).
The constants do not depend on \(D\) or \(\eta\) in the specified set.
In particular, there is no slow-block forcing term in (C3.2).

Write the slow equation as

\[
 C'=\mathcal F(C,E)+\Delta,
 \qquad E=\eta D.                                         \tag{C3.3}
\]

The difference \(\Delta\) satisfies \(\|\Delta\|\le K\|Y\|^2\).
To see this without suppressing a potentially linear term, observe first
that for \(Y=0\) the lower field is \(\mathcal F(C,E)\) for every
upper block \(R\). Conjugation by \(\operatorname{diag}(I_k,-I_m)\)
replaces \(Y\) by \(-Y\) and leaves the lower block unchanged. The
analytic lower field is therefore even in \(Y\), so Taylor's formula
has no linear term. This also shows uniformity for nearby \(R,C,E\).

### 4.4. Entry from arbitrary positive definite initial data

The known global convergence at target \(B_0\) gives
\(A_{0}(t)\to B_0\). Choose a sufficiently large but finite \(T\) so
that \(U_0(T)\) and \(C_0(T)\) are as small as needed below. On the fixed
interval \([0,T]\), all baseline covariances are positive definite, and
the vector field is smooth on a compact neighborhood of the baseline
trajectory and of \(B_0\). Ordinary continuous dependence, uniformly for
\(0\preceq D\preceq LI\), gives

\[
 \sup_{0\le t\le T}\|A_{\eta,D}(t)-A_0(t)\|\le K_T\eta.
                                                               \tag{C4.1}
\]

The finite-time parameter dependence does not require differentiating a singular square root of the target. For \(A\succ0\), the Riccati identity gives the alternative exact formula

\[
 T(A,B)=A^{-1/2}\left[\sqrt{A^{1/2}BA^{1/2}+c^2I}-cI\right]A^{-1/2}.
\]

It is smooth in both parameters near the compact positive definite baseline path. This justifies the ordinary finite-time dependence used in (C4.1), including singular \(B_0\).

Hence, after reducing \(\eta_0\), all trajectories enter the same local
neighborhood at \(T\); \(R(T)\) stays uniformly positive definite and
\(C(T)^{-1}\) is uniformly bounded.

Let \(u(t)=\lambda_{\max}(C(t))\). At a unit top eigenvector, the
standard extremal-eigenvalue derivative formula and (C1.3) give, as long
as the trajectory is local,

\[
 D^+u\le a\eta u-bu^2+f e^{-2\gamma(t-T)},                 \tag{C4.2}
\]

where one can take \(a=2L/c\),
\(b=4/(\sqrt{r^2+c^2}+c)\), and \(f=K\|U(T)\|_F^2\).
Indeed the self term contributes exactly
\(-4(\sqrt{u^2+c^2}-c)\), whereas the target term is at most
\(2\eta Lu/c\).

Choose \(T\) so that \(u(T)\lt r/2\), \(\|U(T)\|_F\lt r/2\), and
\(f\lt br^2/4\); then choose \(\eta_0\) so that \(a\eta_0r\lt br^2/4\).
At the first putative exit through \(u=r\), (C4.2) has strictly negative
right-hand side. An exit through \(\|U\|_F=r\) is excluded by (C3.2).
This continuation argument proves that the local estimates hold for all
\(t\ge T\), uniformly in \(\eta,D\). In particular

\[
 \|U(t)\|_F\le K e^{-\gamma(t-T)}.                         \tag{C4.3}
\]

A scalar supersolution of (C4.2) gives

\[
 0\prec C(t)\preceq K\left(\eta+\frac1{1+t-T}\right)I.
                                                               \tag{C4.4}
\]

For completeness, take \(w(\tau)=K\eta+K/(1+\tau)\), with
\(\tau=t-T\). Since \(e^{-2\gamma\tau}\le K_\gamma/(1+\tau)^2\),
choosing \(K\) large makes the coefficients of \(\eta^2\),
\(\eta/(1+\tau)\), and \((1+\tau)^{-2}\) in
\(a\eta w-bw^2+fe^{-2\gamma\tau}\) respectively nonpositive,
nonpositive, and at most \(-K\). Also \(w(0)\ge u(T)\). The scalar
comparison principle proves (C4.4). The supersolution need not remain
inside the local neighborhood; that neighborhood was already secured by
the separate first-exit argument.

### 4.5. A uniform lower bound: the Schur complement prevents inverse blowup

An additive estimate in (C3.3) alone does not control \(C^{-1}\). We use
positive definiteness of the full covariance instead. Write (C1.1) as

\[
 A'=VA+AV,\qquad V=2(T(A,B)-F(A)),
\]

and set

\[
 Q=C-Y^TR^{-1}Y\succ0,\qquad
 W=V_{22}-Y^TR^{-1}V_{12}.
\]

Differentiating the Schur complement, with no approximation, gives

\[
 Q'=WQ+QW^T.                                               \tag{C5.1}
\]

The local block-diagonal invariance gives \(\|V_{12}\|\le K\|Y\|\).
Also \(R^{-1}\) is uniformly bounded. If \(v\) is a unit eigenvector
for \(q=\lambda_{\min}(Q)\), then (C1.3), \(T_{22}\succeq0\), and
\(C=Q+Y^TR^{-1}Y\) imply

\[
 v^TWv\ge -\frac1c v^TCv-K\|Y\|^2
 \ge-\frac qc-K\|Y\|^2.
\]

Consequently the lower extremal derivative of \(q\) satisfies

\[
 D_-q\ge-\frac2c q^2-K e^{-2\gamma(t-T)}q.                 \tag{C5.2}
\]

Equivalently, the upper derivative of \(q^{-1}\) is bounded by
\(2/c+K e^{-2\gamma(t-T)}q^{-1}\). Gronwall's inequality and the
integrability of the exponential yield

\[
 C(t)^{-1}\preceq Q(t)^{-1}\preceq K(1+t-T)I.               \tag{C5.3}
\]

The initial lower bound for \(Q(T)\) is uniform by (C4.1). The proof
does not lose a factor depending on the smallest eigenvalue of \(D\).
In conjunction with (C4.4), for \(T\le t\le S/\eta\) it gives

\[
 \|C^{-1}\|\,\|C\|\le K_S.                               \tag{C5.4}
\]

### 4.6. Exact inverse equation and the singular initial layer

Put \(P=C^{-1}\) and \(g(X)=(\sqrt{X+c^2I}+cI)^{-1}\), so
\(F(C)=Cg(C^2)\). Inverting (C3.3) and using the exact relation
\(T(C,E)=E/(2c)-T(C,E)CT(C,E)/(2c)\), we obtain

\[
 P'=\frac2c I-\frac\eta c(PD+DP)+\mathcal E_{\eta,D}(t),   \tag{C6.1}
\]

where, with \(T_s=T(C,E)\),

\[
 \mathcal E_{\eta,D}
 =4g(C^2)-\frac2cI
 +\frac1c(PT_sCT_s+T_sCT_sP)-P\Delta P.                    \tag{C6.2}
\]

For \(T\le t\le S/\eta\), (C4.3)--(C5.4) imply

\[
 \|\mathcal E_{\eta,D}(t)\|
 \le K_S\left[
 \eta^2+(1+t-T)^{-2}+(1+t-T)^2e^{-2\gamma(t-T)}\right].     \tag{C6.3}
\]

Every contribution has been accounted for: the self-function error is
\(O(\|C\|^2)\), the target correction is
\(O(\eta^2\|P\|\|C\|)\), and the noncommuting fast coupling is
\(O(\|P\|^2\|Y\|^2)\). In particular,

\[
 \sup_D\int_T^{S/\eta}\|\mathcal E_{\eta,D}(t)\|\,dt\le K_S.
                                                               \tag{C6.4}
\]

Variation of constants in the **linear** inverse equation gives

\[
 \begin{aligned}
 P(t)={}&e^{-\eta D(t-T)/c}P(T)e^{-\eta D(t-T)/c}\\
 &+\frac2c\int_T^t e^{-2\eta D(t-u)/c}\,du\\
 &+\int_T^t e^{-\eta D(t-u)/c}\mathcal E_{\eta,D}(u)
              e^{-\eta D(t-u)/c}\,du.                       \tag{C6.5}
 \end{aligned}
\]

Since these exponential matrices are contractions, setting \(t=s/\eta\)
and multiplying by \(\eta\) yields

\[
 \|\eta P(s/\eta)-V_D(s)\|\le K_S\eta.                    \tag{C6.6}
\]

The omitted source integral on \([0,T]\) is also bounded by
\(2T\eta/c\); no unproved condition at an infinite initial covariance
is being imposed. The rescaled inverse starts from a quantity of order
\(\eta\), and (C6.5) proves its limiting zero initial condition. This is
the rigorous resolution of the singular initial layer.

For \(s\in[\delta,S]\), all eigenvalues of \(V_D(s)\) are bounded
below by
\(2\delta e^{-2LS/c}/c>0\). Inverting (C6.6) gives (C2.2).

### 4.7. A common memory matrix and its transport through the crossover

At \(\eta=0\), (C6.1)--(C6.3) show that

\[
 H=P_0(T)-\frac{2T}cI+\int_T^\infty\mathcal E_0(u)\,du
                                                               \tag{C7.1}
\]

is well-defined and equals the limit (C2.3). It is independent of the
chosen sufficiently large entry time \(T\). Moreover the lower-right
block of \(A_0(t)^{-1}\), which is \(Q_0(t)^{-1}\), gives the same
memory matrix: the resolvent identity bounds
\(\|Q^{-1}-C^{-1}\|\) by
\(K(1+t)^2\|Y\|^2\), which tends to zero exponentially.

Subtract \(\eta^{-1}V_D(s)\) from (C6.5). For every fixed upper time
\(M\), finite-time continuity gives uniformly in bounded \(D\)

\[
 P_{\eta,D}(T)\to P_0(T),\qquad
 \sup_{T\le u\le M}\|\mathcal E_{\eta,D}(u)-\mathcal E_0(u)\|\to0.
\]

On \([T,M]\), the exponential factors converge uniformly for
\(D\in[0,LI]\), \(s\in[\delta,S]\), to \(e^{-Ds/c}\). On the remaining
tail, (C6.3) gives a uniform bound

\[
 \int_M^{S/\eta}\|\mathcal E_{\eta,D}(u)\|\,du
 \le K_S\eta+\frac{K_S}{1+M-T}
 +K_S\int_{M-T}^\infty(1+v)^2e^{-2\gamma v}\,dv.
\]

First let \(\eta\downarrow0\), then \(M\to\infty\). The source integral
omitted on \([0,T]\) converges to
\((2T/c)e^{-2Ds/c}\). Therefore

\[
 P_{\eta,D}(s/\eta)-\eta^{-1}V_D(s)
 \longrightarrow e^{-Ds/c}H e^{-Ds/c}                      \tag{C7.2}
\]

uniformly in \(D,s\). Expanding the inverse of
\(V_D(s)+\eta e^{-Ds/c}H e^{-Ds/c}+o(\eta)\) proves (C2.4).

This argument supplies both a quantitative \(O(\eta)\) leading-profile
error and a uniform first memory coefficient. It does **not** assert an
unproved quantitative rate for the remainder in (C7.2).

### 4.8. Losses, including zero and colliding eigenvalues

The centered Gaussian Sinkhorn loss is analytic in a neighborhood of
\((B_0,B_0)\). One way to see this without taking singular square roots
of \(A\) or \(B\) is to use its covariance gradient
\(\nabla_A\mathsf S_c=F(A)-T(A,B)\), which is analytic there, together
with \(\mathsf S_c(B,B)=0\) and integration along the segment from
\(B\) to \(A\). Since the loss splits over orthogonal blocks,

\[
 \mathsf S_c(\operatorname{diag}(\Lambda,C),
             \operatorname{diag}(\Lambda,E))=\mathsf S_c(C,E).
\]

Analyticity, (C4.3), and compactness imply that replacing the actual
covariance by \(\operatorname{diag}(\Lambda,C)\) changes the loss by
\(O(e^{-\gamma(t-T)})\). At the slow origin, either the explicit trace
formula or integration of the analytic gradient gives

\[
 \mathsf S_c(C,E)=\frac1{4c}\operatorname{tr}(C-E)^2
 +O((\|C\|+\|E\|)^4).                                   \tag{C8.1}
\]

There is no cubic term. For example, writing
\(\psi(x)=-2\sqrt{x+c^2}+2c\log(\sqrt{x+c^2}+c)\), one has
\(\psi'(x)=-(\sqrt{x+c^2}+c)^{-1}\), so the Gaussian trace formula is
the debiasing of a function of the product \(CE\); its first term is
\(-\operatorname{tr}(CE)/(2c)\) and its next term has total degree four.
Substituting (C2.4) into (C8.1) proves (C2.6).

For Wasserstein distance use the exact formula

\[
 \mathsf W(A,B)=\operatorname{tr}(A+B)
 -2\operatorname{tr}(B^{1/2}AB^{1/2})^{1/2}.                \tag{C8.2}
\]

Weyl's eigenvalue inequality and \(|\sqrt x-\sqrt y|\le\sqrt{|x-y|}\)
show that replacing \(A\) by its block-diagonal counterpart changes
(C8.2) by at most \(K(\|U\|+\|U\|^{1/2})\). This remains exponentially
small, uniformly in \(\eta,D\), and is negligible after division by
any fixed power of \(\eta\) at \(t=s/\eta\), \(s\ge\delta\).

It remains to expand \(\mathsf W(C,\eta D)=\eta\mathsf W(C/\eta,D)\).
For \(Z\succ0\), the differential with respect to \(Z\) is

\[
 D_Z\mathsf W(Z,D)[M]
 =\operatorname{tr}[(I-\mathcal T(Z,D))M],\qquad
 \mathcal T(Z,D)=Z^{-1/2}(Z^{1/2}DZ^{1/2})^{1/2}Z^{-1/2}.   \tag{C8.3}
\]

For positive definite \(D\), differentiate the trace square root.
For singular \(D\), the same calculation restricted to its range gives
the identical formula; alternatively pass to \(D+\rho I\) and use
continuity. On compact sets with \(Z\succeq aI\succ0\), the matrix
\(\mathcal T(Z,D)\) is jointly continuous even at singular \(D\).
To make uniformity explicit, for every sufficiently small symmetric increment \(M\), the segment \(Z+uM\), \(0\le u\le1\), stays uniformly positive definite. The fundamental theorem of calculus writes the remainder as

\[
 -\int_0^1\operatorname{tr}\{[\mathcal T(Z+uM,D)-\mathcal T(Z,D)]M\}\,du.
\]

Uniform continuity of \(\mathcal T\) on that compact set makes this remainder \(o(\|M\|)\) uniformly in \(D\), including its changing rank. Thus the first-order remainder is uniform over our compact \(D,s\) set.
Because \(Z_D(s)\) commutes with \(D\),
\(\mathcal T(Z_D(s),D)=\sqrt D\,Z_D(s)^{-1/2}\). Equations
(C2.4), (C8.2), and (C8.3) prove (C2.7).

### 4.9. Scope of the uniform limit

The proof assumes the established full-positive-initial-covariance global
convergence theorem only at \(B_0\), and ordinary well-posedness for the
nearby targets. Uniform large-time entry is then proved from finite-time
continuity plus an explicit local invariant neighborhood; it is not
inferred from an unjustified uniform version of pointwise convergence.

The fixed data \(A_0\succ0,\Lambda\succ0,c>0\), dimension, and bound
\(L\) remain fixed. No claim at \(s=0\), no simultaneous vanishing
regularization, and no unrestricted degenerate initial covariance is
made in this component. Numerical experiments would only check the
scaling and algebra; they are not used to prove any uniform limit.


## 5. Global fixed-step convergence and logarithmic memory

### 5.1. The actual pushforward algorithm

Consider the covariance iteration

\[
T_n=I-hG_B(A_n),\qquad A_{n+1}=T_nA_nT_n,       \tag{D1}
\]

with one fixed positive step `h`. This is the explicit pushforward scheme, not an additive covariance Euler step. Writing `A_n=Y_nY_n^T`, it is exactly Euclidean gradient descent

\[
Y_{n+1}=Y_n-h\nabla f_B(Y_n),\qquad
f_B(Y)=S_\epsilon(YY^T,B),\qquad
\nabla f_B(Y)=G_B(YY^T)Y.                        \tag{D2}
\]

For the full-rank claim take a square nonsingular factor `Y0=A0^(1/2)`. The descent and boundedness statements themselves also apply to rectangular factors.

Define

\[
\phi(x)=\sqrt{x+c^2}-c-c\log\frac{\sqrt{x+c^2}+c}{2c},\quad x\ge0.
\]

The exact centered covariance loss is

\[
S_\epsilon(A,B)=\operatorname{tr}\phi(A^2)+\operatorname{tr}\phi(B^2)
-2\operatorname{tr}\phi(B^{1/2}AB^{1/2}).          \tag{D3}
\]

This is an algebraic rewriting of the known Gaussian Sinkhorn formula. It is real analytic as a function of `Y` on the entire finite-dimensional factor space, since every square root in that expression has the strictly positive spectral margin `c^2`.

### 5.2. Explicit step size, independent of the smallest target eigenvalue

Put

\[
K=2+\frac{\|B\|_{op}}c,\qquad
J=\frac1c+\frac{\|B\|_{op}^2}{4c^3},
\]
\[
R^2=4f_B(Y_0)+16\operatorname{tr}B+4dc,\qquad
L=K+8JR^2,
\qquad
0\lt h\le h_*:=\min\left\{\frac1{2K},\frac1L\right\}.         \tag{D4}
\]

Then every iterate satisfies

\[
f_B(Y_{n+1})\le f_B(Y_n)-\frac h2\|\nabla f_B(Y_n)\|_F^2,
\quad\|Y_n\|_F\le R,\quad T_n\succeq\tfrac12 I.             \tag{D5}
\]

Here no inverse or smallest positive eigenvalue of `B` occurs in `h_*`.

**Proof of the bounds.** Spectral calculus gives `||g(A)||op<=1` and `0<=M_B(A)<=B/(2c)`, hence `||G_B(A)||op<=K`. The scalar derivative of `g(x)=x/(sqrt(x^2+c^2)+c)` has absolute value at most `1/(2c)`. Divided differences therefore give `||Dg(A)||F->F<=1/(2c)`. For `q(x)=1/(sqrt(x+c^2)+c)`, `|q'(x)|<=1/(8c^3)` on `x>=0`. The two outer congruences by `B^(1/2)` give `||DM_B(A)||F->F<=||B||op^2/(8c^3)`. Thus `||DG_B(A)||F->F<=J`.

Differentiating (D2) gives the factor-space Hessian estimate

\[
\|D\nabla f_B(Y)[Z]\|_F
\le (K+2J\|Y\|_F^2)\|Z\|_F.                    \tag{D6}
\]

The elementary inequalities `phi(a^2)>=a/2-c` and `0<=phi(x)<=sqrt(x)` imply

\[
f_B(Y)\ge\tfrac12\operatorname{tr}A-dc
-2\sqrt{\operatorname{tr}A\operatorname{tr}B}
\ge\tfrac14\operatorname{tr}A-4\operatorname{tr}B-dc.        \tag{D7}
\]

For the first inequality, use `log(1+u)<=u` with `u=(sqrt(a^2+c^2)-c)/(2c)`; the cross term is bounded using the nuclear-norm Cauchy--Schwarz inequality. The second inequality uses `2sqrt(ab)<=a/4+4b`.

Assume inductively that `f_B(Y_n)<=f_B(Y0)`, hence `||Y_n||<=R` by (D7). The prospective gradient step has length at most `hKR<=R/2`; its whole segment lies inside the radius-`2R` ball, on which (D6) is bounded by `L`. The descent lemma gives
`f_B(Y_n-h grad f_B(Y_n))<=f_B(Y_n)-h(1-hL/2)||grad f_B(Y_n)||^2`, proving the induction and (D5). The bound on `T_n` follows from `hK<=1/2`. In particular positive definiteness of `A_n` is preserved at every finite iteration.

### 5.3. Global convergence for every full-rank initial covariance

The factor sequence in (D2) converges to a critical point `Y_infinity`.

For completeness, the analytic-gradient argument can be stated without a potentially invalid neighborhood-trapping step. By (D5) the sequence is bounded, the values decrease to a finite `f_infinity`, and `grad f_B(Y_n)->0`. The set of accumulation points is compact, all its points are critical, and `f_B=f_infinity` on it. The local Lojasiewicz gradient inequality, followed by a finite cover of that compact set, gives constants `a>0`, `theta<1` and a neighborhood of the accumulation set such that

\[
\|\nabla f_B(Y)\|_F\ge a|f_B(Y)-f_\infty|^\theta           \tag{D8}
\]

when the energy difference is sufficiently small. If different neighborhoods have different exponents, take their maximum and shrink the common energy bound below one. Every sufficiently late iterate lies in this neighborhood: otherwise boundedness would produce an accumulation point outside it. Set `d_n=f_B(Y_n)-f_infinity`. If `d_n=0`, the descent inequality makes all subsequent gradients zero. Otherwise concavity of `x^(1-theta)` and (D5)--(D8) give

\[
d_n^{1-\theta}-d_{n+1}^{1-\theta}
\ge\frac{a(1-\theta)}2\|Y_{n+1}-Y_n\|_F.                  \tag{D9}
\]

Summation gives finite length, so `Y_n` converges. The Lojasiewicz gradient inequality is the standard imported analytic-function theorem; this finite-cover application is included to verify the algorithm's hypotheses. A primary reference is Absil--Mahony--Andrews, *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*, SIAM J. Optim. 16(2), 531--547, DOI [source](https://doi.org/10.1137/040605266). The author's page [source](https://sites.uclouvain.be/absil/2005.901) records an erratum to Proposition 3.3 concerning large steps leaving a local neighborhood. The argument (D8)--(D9) does not invoke that proposition or assume its disputed trapping conclusion. The gradient inequality itself is the credited ingredient.

The covariance limit `A_infinity=Y_infinity Y_infinity^T` satisfies `G_B(A_infinity)A_infinity=0`. The Gaussian critical-point classification of Hardion--Lacombe, Lemma 4.4, also follows here directly from the Riccati identities. Namely, `G_B(A)A=0` gives `M_B(A)A=g(A)A`; transposing gives `AM_B(A)=Ag(A)`, and `A` commutes with `g(A)`. Hence `A` commutes with `M_B(A)`. The identity `B=M_B(A)AM_B(A)+2cM_B(A)` shows that `A` commutes with `B` as well. In a common eigenbasis, a positive eigenvalue `a_i` forces `m_i=g(a_i)`, and the scalar Riccati identity then gives `b_i=a_i`. If `a_i=0`, it gives `m_i=b_i/(2c)`. Thus the covariance is a spectral truncation of `B`: every limiting eigenvalue is either `b_i` or zero. Repeated target eigenvalues permit any subspace of their eigenspace and do not affect the argument.

Suppose some positive target eigenvalue `b_i` is omitted. At that limit, `G_B(A_infinity)` has eigenvalue `-b_i/c` on each omitted positive direction and zero on all other directions. Therefore

\[
\det(I-hG_B(A_\infty))>1.
\]

Continuity implies `det(T_n)>=1+eta` for all sufficiently large `n`, for some `eta>0`. But (D1) gives

\[
\det A_{n+1}=\det(T_n)^2\det A_n.
\]

Since every finite `A_n` is positive definite, the determinants would eventually grow geometrically, contradicting boundedness. Hence no positive target direction is omitted, and

\[
\boxed{A_n\longrightarrow B\quad\text{for every }A_0>0\text{ and }0\lt h\le h_*.} \tag{D10}
\]

This establishes a fixed-step, infinite-horizon theorem. A finite-time consistency result as `h->0` alone would not establish (D10).

### 5.4. Linearized discrete spectrum and fast variables

At `A=B`, differentiating (D1) gives

\[
(DT_h(B)[H])_{ij}=(1-h\rho_{ij})H_{ij},\qquad
\rho_{ij}=\frac{2(b_i+b_j)}{\sqrt{b_i^2+c^2}+\sqrt{b_j^2+c^2}}. \tag{D11}
\]

Under (D4), `h<=1/4` and `0<=rho_ij<2`, so every positive mode has multiplier strictly between zero and one.

For `B>0`, set `q_*=1-h rho_*`. The usual quadratic-remainder estimate first gives `||A_n-B||<=C q^n` for any `q_*< q<1`. Choose additionally `q^2< q_*` and use the discrete variation-of-constants sum; the remainder is then summable after division by `q_*^n`. This yields the sharp general bound

\[
\|A_n-B\|_F\le C q_*^n,\qquad
S_\epsilon(A_n,B)+W_2^2(A_n,B)\le C q_*^{2n}.              \tag{D12}
\]

For `B=diag(Lambda,0_m)` with `m>0`, the exact slow manifold remains `P=Lambda,Q=0`. On it the lower block follows

\[
\mathcal T_h(C)=C(I-2h g(C))^2.                            \tag{D13}
\]

The map on the fast coordinates `x=(P-Lambda,Q)` has no forcing when `x=0`. Analyticity and (D11), together with (D10), therefore give

\[
\|P_n-\Lambda\|_F+\|Q_n\|_F\le C q^n                    \tag{D14}
\]

for any fixed `q` strictly between the largest fast multiplier and one. When `k=0` these variables are absent. Conjugating with `diag(I,-I)` shows that the `KK` block of the map is even in `Q`; at `Q=0` it is (D13), independently of `P`. Hence

\[
C_{n+1}=\mathcal T_h(C_n)+E_n,\qquad \|E_n\|_F\le Cq^{2n}. \tag{D15}
\]

### 5.5. Rigorous inversion of the slow equation

An additive exponentially small error cannot simply be inverted without controlling the smallest eigenvalue. The needed control follows from convergence itself. Since `A_n->B` and `G_B(B)=0`, for each `delta>0` there is a constant `a_delta>0` such that

\[
\lambda_{\min}(A_n)\ge a_\delta e^{-\delta n}.              \tag{D16}
\]

Indeed, eventually `lambda_min(T_n)>=exp(-delta/2)`, and
`lambda_min(A_{n+1})>=lambda_min(T_n)^2 lambda_min(A_n)`; multiply the inequality. Principal-block interlacing gives the same lower bound for `C_n`. Also `(I-2h g(C_n))^2` tends to `I`, so the least eigenvalue of `mathcal T_h(C_n)` has a lower bound of the same type.

Choose `delta>0` small compared with `-log q`. The resolvent identity then implies

\[
C_{n+1}^{-1}=\mathcal T_h(C_n)^{-1}+O(e^{-a n})             \tag{D17}
\]

for some `a>0`: the two inverse norms grow at most subexponentially, whereas `E_n` decays exponentially. This proves rather than assumes that the fast perturbation remains harmless after inversion.

Set `Z_n=C_n^{-1}`. The analytic scalar expansion at zero,

\[
\frac{p}{\big(1-2h g(1/p)\big)^2}
=p+\frac{2h}c+\frac{3h^2}{c^2p}+O(p^{-2}),\qquad p\to\infty,
\]

applies spectrally to `Z_n`. Its remainder is bounded in operator norm by `C||Z_n^{-1}||op^2` because `C_n->0`. Thus

\[
Z_{n+1}-Z_n=\alpha I+\beta Z_n^{-1}+O(\|Z_n^{-1}\|^2)+O(e^{-an}),
\quad \alpha=\frac{2h}c,\quad\beta=\frac{3h^2}{c^2}.       \tag{D18}
\]

First, `Z_n^{-1}=C_n->0`, so the increments tend to `alpha I`; Cesaro summation gives `Z_n/n->alpha I`. Hence `Z_n^{-1}=O(n^-1)`, and summing (D18) gives `Z_n=alpha n I+O(log n)`. Consequently

\[
Z_n^{-1}=\frac1{\alpha n}I+O(\log n/n^2).
\]

Substitute this into (D18). After subtracting `(beta/alpha)log n I`, the increments are `O(log n/n^2)`, an absolutely summable matrix sequence. Therefore a finite symmetric matrix `H_h` exists and

\[
\boxed{Z_n=\frac{2hn}c I+\frac{3h}{2c}\log n\,I+H_h
+O(\log n/n).}                                            \tag{D19}
\]

The Schur precision block `(A_n^{-1})_KK` has the same renormalized limit: the difference from `C_n^{-1}` is a product of two subexponentially bounded inverses and the exponentially small matrix `Q_n^TP_n^{-1}Q_n`.

Inverting (D19) gives the noncommuting discrete covariance law

\[
\boxed{
C_n=\frac{c}{2hn}I
-\frac{c^2}{4h^2n^2}\left(\frac{3h}{2c}\log n\,I+H_h\right)
+O(\log^2 n/n^3).}                                      \tag{D20}
\]

The logarithm is a genuinely discrete effect; it is absent from the continuous precision expansion in (F17). It is not an arbitrary fitted delay. Its universal coefficient follows from the `3x^2` coefficient of `(1-x)^-2` in the actual pushforward scheme.

### 5.6. Loss laws, physical time, and scope

Let `t_n=hn`. Equations (D14), (D20), and the exact loss identities from Section 3 imply

\[
t_n C_n\to\frac c2 I_m,\quad
t_n W_2^2(A_n,B)\to\frac{mc}2,\quad
t_n^2 S_\epsilon(A_n,B)\to\frac{mc}{16}.                   \tag{D21}
\]

More explicitly, with `L_n=(3h/(2c))log n I+H_h`,

\[
W_2^2(A_n,B)=\frac{mc}{2t_n}-\frac{c^2\operatorname{tr}L_n}{4t_n^2}
+O(\log^2 n/n^3),
\]
\[
S_\epsilon(A_n,B)=\frac{mc}{16t_n^2}-\frac{c^2\operatorname{tr}L_n}{16t_n^3}
+O(\log^2 n/n^4).                                       \tag{D22}
\]

For a noncentered mean the pushforward rule is `m_{n+1}-m_B=(1-2h)(m_n-m_B)`, which contributes only an exponentially small squared error under (D4).

The constants depend on the fixed problem and fixed step. The same positive step interval can be chosen for all targets `B_eta=diag(Lambda,eta D)` with `eta` in a fixed compact interval: `||B_eta||`, `tr B_eta`, and the fixed-initial loss are uniformly bounded, so (D4) can use their suprema. This does **not by itself** establish the joint `eta->0,n~1/eta` crossover limit; that requires uniform slow estimates and must not be inferred merely from (D19) for each fixed target.

No arbitrary-step convergence claim is made. The bound (D4) is sufficient and conservative, not claimed to be the largest admissible step. The proof concerns this particular pushforward algorithm, includes all noncommuting positive definite initial covariances and all semidefinite targets, and preserves the exact continuous leading constants at fixed step.


## 6. Uniform fixed-step crossover and its sharp logarithmic bias

### 6.1. Statement

Fix \(c=\epsilon/4>0\), \(A_0\succ0\), \(\Lambda\succ0\), dimensions
\(k,m\), and \(L\lt \infty\). Take one **fixed** positive step \(h\) satisfying
the sufficient global bound of Section 5 simultaneously
for all targets \(B_{\eta,D}=\operatorname{diag}(\Lambda,\eta D)\),
\(0\le\eta\le\eta_*\), \(0\preceq D\preceq LI\). Such a common step
exists because that bound depends only on bounded quantities, including
the fixed-initial loss and the largest target eigenvalue, and has no
inverse-small-eigenvalue factor.

The actual pushforward scheme is

\[
 A_{n+1}=(I+hV(A_n,B))A_n(I+hV(A_n,B)),\qquad
 V(A,B)=2(T(A,B)-F(A)).                                    \tag{X1.1}
\]

Let \(C_{\eta,D,n}\) be its slow covariance block, set
\(n_\eta(s)=\lfloor s/(\eta h)\rfloor\), and retain

\[
 V_D(s)=\frac2c\int_0^s e^{-2Du/c}\,du,\qquad
 Z_D(s)=V_D(s)^{-1}.
\]

For each fixed \(0\lt \delta\lt S\lt \infty\), uniformly over
\(0\preceq D\preceq LI\) and \(s\in[\delta,S]\),

\[
 \frac{C_{\eta,D,n_\eta(s)}}\eta
 =Z_D(s)+O\bigl(\eta\log(1/\eta)\bigr).                  \tag{X1.2}
\]

More precisely, the normalized error has an explicit nonzero limit:

\[
 \boxed{
 \frac{\eta^{-1}C_{\eta,D,n_\eta(s)}-Z_D(s)}
 {\eta\log(1/\eta)}
 \longrightarrow
 M^{\log}_{h,D}(s)
 :=-\frac{3h}{2c}Z_D(s)e^{-2Ds/c}Z_D(s).
 }                                                        \tag{X1.3}
\]

This includes \(D=0\), repeated eigenvalues, and arbitrary
\(\eta\)-dependent choices of \(D\) in the bounded positive cone.
The limit (X1.3) shows that the logarithm in the error bound is sharp for
this fixed-step algorithm. It cannot be replaced, uniformly, by
\(O(\eta)\) at a nonzero fixed \(h\).

With \(\Psi_D,\Omega_D\) defined in (C2.5), the loss
profiles and their logarithmic corrections are

\[
 \frac{\eta^{-2}\mathsf S_c(A_{n_\eta(s)},B_{\eta,D})-
              \Psi_D(s)}{\eta\log(1/\eta)}
 \longrightarrow
 \frac1{2c}\operatorname{tr}[(Z_D(s)-D)M^{\log}_{h,D}(s)],  \tag{X1.4}
\]

\[
 \frac{\eta^{-1}\mathsf W(A_{n_\eta(s)},B_{\eta,D})-
              \Omega_D(s)}{\eta\log(1/\eta)}
 \longrightarrow
 \operatorname{tr}[(I-\sqrt D\,Z_D(s)^{-1/2})M^{\log}_{h,D}(s)].
                                                               \tag{X1.5}
\]

All limits above are uniform on the specified \(D,s\) set. The constants
may depend on the fixed \(h\); no claim of uniformity as \(h\to0\) is
needed. The continuum and discrete leading profiles agree, but their first
correction scales differ: continuous initial-condition memory has order
\(\eta\), whereas fixed-step discretization has order
\(\eta\log(1/\eta)\) in the scaled covariance.

### 6.2. Uniform local entry and stable fast blocks

The global theorem gives \(A_{0,n}\to B_0\) for the baseline target
\(B_0=\operatorname{diag}(\Lambda,0)\), and every iterate is positive
definite. The map in (X1.1) is analytic near \((B_0,B_0)\). In the
notation \(b_i,r_i\) from Section 4, its derivative at the fixed
point has multipliers

\[
 1-h\frac{2(b_i+b_j)}{r_i+r_j}.                            \tag{X2.1}
\]

The permitted steps put every fast multiplier strictly between zero and
one. The slow manifold \(R=\Lambda,Y=0\) is exactly invariant for every
small \(E=\eta D\). Consequently there are a local radius and
\(\rho\in(0,1)\), independent of small \(\eta,D\), for which

\[
 \|U_{n+1}\|_F\le\rho\|U_n\|_F                           \tag{X2.2}
\]

whenever the fast variable \(U\) and slow block \(C\) are local. This
is the mean-value theorem in \(U\), using the self-adjoint diagonal
linearization and the exact vanishing of the fast field at \(U=0\).

On \(Y=0\) the slow map is

\[
 \Phi_E(C)=(I+2h[T(C,E)-F(C)])C(I+2h[T(C,E)-F(C)]).
                                                               \tag{X2.3}
\]

Reflection symmetry in \(Y\), as in the continuous proof, implies

\[
 C_{n+1}=\Phi_E(C_n)+\Delta_n,
 \qquad \|\Delta_n\|\le K\|Y_n\|^2.                      \tag{X2.4}
\]

For finitely many iterations, continuous dependence on \(\eta D\) is
uniform over the compact cone. Choose a large finite baseline entry
index \(N\), then reduce \(\eta_0\), so every perturbed trajectory
enters the same local neighborhood at \(N\). A scalar barrier below
keeps it there. Thus

\[
 \|U_n\|_F\le K\rho^{n-N},\qquad n\ge N.                 \tag{X2.5}
\]

### 6.3. Uniform slow upper bound

Write \(u=\|C\|\), \(e=\|E\|\),
\(N_C=I-2hF(C)\), and \(Q_C=2hT(C,E)\). In a sufficiently small
neighborhood, \(N_C\) is positive definite, commutes with \(C\), and
has norm at most one. The function
\(a\mapsto a(1-2hF(a))^2\) is increasing near zero. Its expansion
there is

\[
 a(1-2hF(a))^2=a-\frac{2h}{c}a^2+O(a^3).
\]

Hence \(\|N_CC N_C\|\le u-bu^2\) for a fixed \(b>0\). The cross
terms in \((N_C+Q_C)C(N_C+Q_C)\) have norm at most \(Keu\), and
the last term at most \(Ke^2u\). With \(e\le L\eta\), (X2.4) gives

\[
 u_{n+1}\le u_n+a\eta u_n-bu_n^2+f\rho^{2(n-N)}.          \tag{X3.1}
\]

The local radius can be chosen so that the quadratic map on the right
is increasing in \(u\) on the radius interval. Make the initial fast
size, hence \(f\), sufficiently small, and then \(\eta_0\) sufficiently
small. At the endpoint of that interval the right side is strictly
less than the endpoint. Together with (X2.2), this proves the promised
invariant-neighborhood barrier.

The discrete supersolution \(w_j=K\eta+K/(j+j_0)\), \(j=n-N\), gives

\[
 0\prec C_n\preceq K\left(\eta+\frac1{1+n-N}\right)I.
                                                               \tag{X3.2}
\]

Here is a choice avoiding any comparison outside the local interval.
First choose \(K\) large enough that \(aK-bK^2\lt 0\) and
\(bK^2>K\). Choose a fixed large integer \(j_0\) so that
\(K/j_0\lt r/4\), where \(r\) is the local scalar radius. Rechoose the
finite entry index \(N\) so that \(u_N\lt K/j_0\) and the fast size is
small enough to give
\(f\sup_{j\ge0}(j+j_0)^2\rho^{2j}\le bK^2-K\).
Then reduce \(\eta_0\) so that \(K\eta_0\lt r/4\). These choices are
compatible because the baseline full covariance converges and its fast
block tends to zero. Now every \(w_j\) lies inside the local interval,
\(w_0\ge u_N\), and
\(w_{j+1}-w_j=-K/[(j+j_0)(j+j_0+1)]\) is no smaller than
\(a\eta w_j-bw_j^2+f\rho^{2j}\). The coefficients of \(\eta^2\)
and \(\eta/(j+j_0)\) are nonpositive and that of
\((j+j_0)^{-2}\) is at most \(-K\). The scalar comparison therefore
uses only the interval where the right side of (X3.1) is increasing.
Absorbing the fixed \(j_0\) into constants proves (X3.2).

### 6.4. Preliminary polynomial inverse control

We cannot invert the exponentially small additive error without a
lower-eigenvalue estimate. Near \((B_0,B_0)\), analyticity and
\(V(B_0,B_0)=0\) yield

\[
 \|V(A_n,B_{\eta,D})\|
 \le K(\|U_n\|+\|C_n\|+\eta).
\]

The least eigenvalue under a congruence satisfies
\(\lambda_{\min}(LAL)\ge\lambda_{\min}(L)^2
\lambda_{\min}(A)\) for symmetric positive definite \(L\).
Apply this with \(L=I+hV\), use (X2.5), (X3.2), and multiply over
iterations. For \(n\le S/(\eta h)\), this proves, with a finite
exponent \(p\) independent of \(\eta,D\),

\[
 \|A_n^{-1}\|\le K_S(1+n)^p,
 \qquad \|C_n^{-1}\|\le K_S(1+n)^p.                       \tag{X4.1}
\]

More explicitly, the product is bounded by the exponential of
\(K\sum_{j=N}^{n-1}(\eta+(1+j-N)^{-1}+\rho^{j-N})\),
which is at most \(K_S(1+n)^p\) on the stated horizon. Finite-entry
lower eigenvalues are uniform by finite-time continuity. The inverse of
\(\Phi_E(C_n)\) has the same polynomial bound, because its two
congruence factors are uniformly bounded away from singularity locally.

The resolvent identity in (X2.4) therefore gives

\[
 P_{n+1}=\Phi_E(C_n)^{-1}+\Xi_n,
 \qquad P_n=C_n^{-1},\qquad
 \|\Xi_n\|\le K_S(1+n)^{2p}\rho^{2(n-N)}.                 \tag{X4.2}
\]

This error is summable uniformly in \(\eta,D\) on the growing horizon.
The rough polynomial estimate is only an intermediate bound; it will be
improved to the sharp linear scale before any limit is taken.

### 6.5. An inverse-map decomposition with a controlled noncommuting remainder

Put

\[
 \alpha=\frac{2h}{c},\quad \beta=\frac{3h^2}{c^2},\qquad
 J_E=I-\frac hcE.
\]

For small \(E\succeq0\), \(0\preceq J_E\preceq I\). The exact
slow inverse map admits the decomposition

\[
 P_{n+1}=J_EP_nJ_E+\alpha I+\beta C_n+\mathcal R_n,        \tag{X5.1}
\]

with

\[
 \|\mathcal R_n\|
 \le K\bigl(u_n^2+e u_n\|P_n\|+e^2\|P_n\|\bigr)
       +\|\Xi_n\|.                                      \tag{X5.2}
\]

Here \(e=\|E\|\); the constants may depend on \(h,c\).

**Derivation without assuming commutation.** In (X2.3), write its
congruence factor as \(N_C+Q_C\). The exact Riccati identity implies

\[
 Q_C=\frac hc E+O(e^2u),\qquad
 N_C^{-1}=I+O(u).
\]

The inverse of \(N_C+Q_C\) has a convergent Neumann expansion about
\(N_C\), uniform locally. To first target order,

\[
 (N_C+Q_C)^{-1}=N_C^{-1}-N_C^{-1}Q_CN_C^{-1}+O(e^2).
\]

The zero-target inverse is a spectral function of \(C\), so direct
scalar expansion gives

\[
 N_C^{-1}P N_C^{-1}=P+\alpha I+\beta C+O(u^2).             \tag{X5.3}
\]

Insert the Neumann expansion on both sides of \(P\). Its first target
term equals \(-(h/c)(EP+PE)\) up to an error bounded by
\(K(eup+e^2p)\), with \(p=\|P\|\). To verify this bound, replacing
each \(N_C^{-1}\) by \(I\) costs \(O(eup)\); replacing \(Q_C\) by
\(hE/c\) costs \(O(e^2up)\); and replacing (X5.3) by \(P\) costs
\(O(e)\), which is absorbed because \(up\ge1\). The terms with at
least two \(Q_C\)'s are \(O(e^2p)\). Finally, replacing
\(P-(h/c)(EP+PE)\) by \(J_EPJ_E\) adds a term of size at most
\(Ke^2p\). This proves (X5.1)--(X5.2), including the noncommuting terms.

### 6.6. Linear inverse bound and summability of the remainder

Taking operator norms in (X5.1), using \(\|J_EPJ_E\|\le\|P\|\),
(X3.2), and (X4.2), gives

\[
 p_{n+1}\le[1+K(\eta u_n+\eta^2)]p_n+K+\|\Xi_n\|.
                                                               \tag{X6.1}
\]

Up to \(S/(\eta h)\),

\[
 \sum_{n=N}^{\lfloor S/(\eta h)\rfloor}
 (\eta u_n+\eta^2)
 \le K_S[\eta\log(1/\eta)+\eta]\le K_S.
\]

The discrete Gronwall inequality and the uniform summability of
\(\Xi_n\) therefore improve (X4.1) to

\[
 \boxed{\|P_n\|\le K_S(1+n).}                            \tag{X6.2}
\]

Substitute this bound back into (X5.2). After increasing constants and
absorbing the finite initial segment, it gives

\[
 \|\mathcal R_n\|
 \le K_S\bigl((1+n)^{-2}+\eta+\eta^2n\bigr)
       +K_S(1+n)^{2p}\rho^{2(n-N)}.
\]

Consequently

\[
 \sup_D\sum_{n=N}^{\lfloor S/(\eta h)\rfloor}
 \|\mathcal R_n\|\le K_S.                                \tag{X6.3}
\]

The term \(\beta C_n\) has deliberately been kept out of the remainder:
its sum is of logarithmic size and is exactly the source of the leading
discretization bias.

### 6.7. Leading profile

Iterating (X5.1), with \(J=I-h\eta D/c\), yields

\[
 \begin{aligned}
 P_n={}&J^{n-N}P_NJ^{n-N}
 +\alpha\sum_{j=0}^{n-N-1}J^{2j}\\
 &+\beta\sum_{j=N}^{n-1}J^{n-1-j}C_jJ^{n-1-j}
 +\sum_{j=N}^{n-1}J^{n-1-j}\mathcal R_jJ^{n-1-j}.          \tag{X7.1}
 \end{aligned}
\]

Uniformly for \(n\le S/(\eta h)\), elementary spectral calculus gives

\[
 \alpha\sum_{j=0}^{n-N-1}J^{2j}
 =\eta^{-1}V_D(\eta hn)+O(1).                             \tag{X7.2}
\]

For a direct error bound, compare \((1-h\eta d/c)^{2j}\) with
\(e^{-2h\eta dj/c}\), uniformly in \(d\in[0,L]\). On this horizon
their difference is \(O(\eta)\); summing after multiplication by the
fixed \(\alpha\) gives \(O(1)\). The exponential sum differs from
its integral by \(O(1)\), uniformly also at \(d=0\). Omitting the
fixed \(N\) terms costs only \(O(1)\).

By (X3.2), the third term in (X7.1) is \(O(\log(1/\eta))\). The initial
term and the final term are \(O(1)\), by finite entry and (X6.3).
It follows that

\[
 P_{n_\eta(s)}=\eta^{-1}V_D(s)+O(\log(1/\eta)).           \tag{X7.3}
\]

Replacing \(\eta hn_\eta(s)\) by \(s\) costs \(O(1)\) in precision,
because their difference is at most \(\eta h\). Uniform positivity of
\(V_D(s)\) on \(s\ge\delta\) permits inversion and proves (X1.2).

### 6.8. The logarithmic coefficient

We prove the matrix harmonic-sum limit

\[
 \frac1{\log(1/\eta)}
 \sum_{j=N}^{n_\eta(s)-1}J^{n_\eta(s)-1-j}C_jJ^{n_\eta(s)-1-j}
 \longrightarrow\frac1\alpha e^{-2Ds/c}.                 \tag{X8.1}
\]

First, (X7.1) applied at an intermediate index \(j\), together with
(X3.2), (X6.3), and \(\|J^{2\ell}-I\|\le K\eta\ell\), gives

\[
 P_j=\alpha jI+O(1+\log(1+j)+\eta j^2),
 \qquad N\le j\le S/(\eta h),                            \tag{X8.2}
\]

with uniform constants. Choose a sufficiently large fixed \(N_1\) and
a sufficiently small fixed \(a>0\). For
\(N_1\le j\le a/\eta\), the relative error in (X8.2) is smaller than
one half. Inverting there gives

\[
 C_j=\frac1{\alpha j}I
 +O\left(\frac{1+\log j}{j^2}+\eta\right).                \tag{X8.3}
\]

The errors in (X8.3) have a uniformly bounded sum on that interval. The
finite initial segment also has a bounded sum. For the remaining late
segment, (X3.2) gives

\[
 \sum_{j> a/\eta}^{\lfloor S/(\eta h)\rfloor}\|C_j\|
 \le K_{S,h,a},                                           \tag{X8.4}
\]

independently of \(\eta\). Thus, after division by \(\log(1/\eta)\),
only the leading harmonic term in (X8.3) matters.

Take \(a\lt \delta/(2h)\), so the early interval lies before
\(n_\eta(s)\). Uniformly on that interval,

\[
 \|J^{2(n_\eta(s)-1-j)}-e^{-2Ds/c}\|\le K(a+\eta).
\]

Also \(\sum_{j=N_1}^{\lfloor a/\eta\rfloor}j^{-1}/
\log(1/\eta)\to1\). These facts prove (X8.1) by first taking
\(\eta\downarrow0\) and then \(a\downarrow0\), with all estimates
uniform in \(D,s\).

Equations (X6.3), (X7.1), (X7.2), and (X8.1) now yield

\[
 \frac{P_{n_\eta(s)}-\eta^{-1}V_D(s)}{\log(1/\eta)}
 \longrightarrow\frac\beta\alpha e^{-2Ds/c}
 =\frac{3h}{2c}e^{-2Ds/c}.                               \tag{X8.5}
\]

Invert \(\eta P=V_D+\eta\log(1/\eta)(3h/(2c))e^{-2Ds/c}
+o(\eta\log(1/\eta))\). This proves (X1.3).

### 6.9. Loss expansions and sharpness

The fast blocks in (X2.5) give errors smaller than every power of \(\eta\)
at the selected index. For Sinkhorn loss use the analytic slow expansion

\[
 \mathsf S_c(C,\eta D)=\frac1{4c}\|C-\eta D\|_F^2
 +O((\|C\|+\eta\|D\|)^4).
\]

For Wasserstein loss use homogeneity and the differential (C8.3). Its derivative is jointly continuous for \(Z\) uniformly
positive definite and \(D\) in a compact positive cone, even at zero
eigenvalues. Substitution of (X1.3) proves (X1.4)--(X1.5) with uniform
remainders.

For example, at \(D=0\),

\[
 Z_0(s)=\frac c{2s}I,
 \qquad
 M^{\log}_{h,0}(s)=-\frac{3hc}{8s^2}I\ne0.
\]

Thus the \(\eta\log(1/\eta)\) scale is attained already by the zero
slow target; it is not an upper-bound artifact. For finite positive
\(D\), the matrix \(e^{-2Ds/c}\) is positive definite and \(Z_D(s)\)
is invertible, so the covariance coefficient in (X1.3) is negative
definite whenever \(m>0\). The fixed-step algorithm systematically
differs from the continuum at this first logarithmic order even though
their leading collapse and crossover profiles coincide.


## 7. Reproducible finite-dimensional diagnostics

The proofs above do not use numerical convergence as evidence for a universal claim. The accompanying Python scripts provide separate floating-point diagnostics using NumPy and SciPy, with fixed initial matrices, seeds, solver tolerances, and raw outputs. These computations test normalization, matrix orientation, asymptotic scales, and the distinction between the continuous and discrete correction terms. Tiny computed divergences can have cancellation error and are not interpreted as negative mathematical losses.

### 7.1 Hessian and rank regimes

Central finite differences of the exact factor gradient were compared with the entire Hessian table at five critical configurations. These include a nonoptimal rank-deficient factor with unused columns, a tied positive spectrum, zero target eigenvalues, a global minimizer, and the all-zero target. Independent random orthogonal transformations were applied on both sides of the factor. The largest error between sorted numerical and predicted eigenvalues was \(7.1\times10^{-10}\), with a difference step of \(2\times10^{-5}\).

For \(c=1\), \(B=\operatorname{diag}(2,0.8,0,0)\), and fixed noncommuting random factors, integration to \(t=1000\) gives:

| Factor width | Observed endpoint or scaled loss | Theoretical limit |
|---|---:|---:|
| \(r=1\) | \(S=0.1493225667\) | \(\phi(0.8^2)=0.1493225667\) |
| \(r=2\) | Covariance error \(1.44\times10^{-10}\) | Exact target with exponential convergence |
| \(r=3\) | \(t^2S=0.06233509\) | \(1/16=0.0625\) |
| \(r=4\) | \(t^2S=0.12460459\) | \(2/16=0.125\) |

For \(r=3\), the difference between the initial and final Schur range projectors was \(7.4\times10^{-14}\). The non-axis-aligned initial projector was retained. This is a useful orientation check on the exact invariant-plane identity, not a numerical proof of it. A logarithmic plot of the four loss curves accompanies the raw data; values near machine precision are floored only for display.

### 7.2 Noncommuting crossover with zero and repeated slow eigenvalues

A four-dimensional example uses one positive fast eigenvalue and a rotated slow target with spectrum \(\{0,0.55,0.55\}\). The same noncommuting initial covariance is used for five values of \(\eta\), at three slow times. At \(s=1\), the continuous scaled-profile error divided by \(\eta\) and its difference from the predicted memory coefficient are:

| \(\eta\) | Profile error divided by \(\eta\) | Memory coefficient error |
|---|---:|---:|
| \(1/8\) | 0.599621 | 0.069609 |
| \(1/16\) | 0.630007 | 0.038679 |
| \(1/32\) | 0.647582 | 0.021022 |
| \(1/64\) | 0.657304 | 0.011291 |
| \(1/128\) | 0.662553 | 0.006028 |

The predicted coefficient norm is approximately 0.668455. The baseline memory was estimated at two long times. Repeating the smallest-\(\eta\) integration with stricter tolerances after imposing a maximum time step of one changed the three sampled covariance blocks by at most \(3.1\times10^{-16}\). The diagnostic note retains a summary of the earlier dense-output discrepancy and explains why the calculation was rerun; the exported raw datasets contain the corrected run.

The discrete computation uses the full matrix pushforward at every iteration, with \(h=0.001\), checked against the explicit sufficient step bound for every tested target. The largest run has 256,000 iterations. At these finite \(\eta\), the literal logarithmically normalized discrete coefficient is still materially affected by the order-\(\eta\) initial memory. It is reported without suppressing that effect. A separate comparison subtracting the continuous covariance at the same physical time has a direction cosine with the predicted logarithmic coefficient increasing from 0.98323 to 0.99751. This centered diagnostic is a different quantity and is not substituted for the limit statement in Section 6.

### 7.3 Files and reproduction

The scripts are `code/check_rank_dynamics.py`, `code/check_crossover.py`, and `research/check_fixed_target.py`. Their output records include the finite initial matrices, numerical settings and software-dependent floating-point results. Run each script with Python 3, NumPy, SciPy, and Matplotlib installed. No fitted coefficient is used in the analytical statements. The tests cover selected finite instances and cannot establish uniformity over an infinite matrix cone, almost-everywhere assertions, or infinite-time convergence.

## 8. Scope and limitations

All theorems have fixed finite dimension and fixed positive regularization. Constants may depend on the initial covariance, the positive fast spectrum, the compact slow-target bound, the slow-time window and, in the discrete statements, the fixed step. The uniform crossover excludes \(s=0\); the singular initial layer is resolved through the precision equation rather than by asserting convergence at that endpoint. There is no joint \(\epsilon\downarrow0\) claim or uniformity over arbitrary ill-conditioned initial covariances.

The all-rank selection theorem is generic in the explicitly stated factor-space Lebesgue measure. Exceptional invariant initializations exist; unconditional convergence of every deficient-rank initialization is not claimed. The full-rank covariance statement is unconditional within the stated positive step interval. The exact residual-plane and matrix-memory conclusions for deficient initial rank are continuous-time results. The full-rank discrete asymptotics do not by themselves prove an identical low-rank discrete plane law.

The step interval is sufficient and conservative. We do not assert that it is maximal, or give a uniform global iteration count for escaping arbitrarily nearby saddles. The local rates and uniform singular scaling describe the specified regimes. No statement is made here about empirical GAN training, general non-Gaussian measures, changing model width, or inexact computation of the gradient.

The comparisons use the publicly available versions cited below. They establish the precise differences discussed in Section 1; they do not establish an exhaustive historical priority claim. All calculations and proofs in this manuscript are written mathematical arguments. The supplied computations are floating-point diagnostics.

## References

**[HL]** Mathis Hardion and Théo Lacombe. *The Wasserstein gradient flow of the Sinkhorn divergence between Gaussian distributions*. arXiv:2602.10726, version 3, submitted revision 17 November 2026; manuscript dated 18 November 2026. [Abstract and version record](https://arxiv.org/abs/2602.10726), [full text](https://arxiv.org/pdf/2602.10726). The inspected source is the 35-page v3; cited for Gaussian formulas, qualitative flow convergence and critical covariance classification, commuting rates, and the finite-horizon discretization statement.

**[RBWO]** Daria Reshetova, Yikun Bai, Xiugang Wu, and Ayfer Özgür. *Understanding Entropic Regularization in GANs*. Journal of Machine Learning Research **25**(218):1–32, 2024. [Publisher record](https://jmlr.org/papers/v25/21-1295.html), [full text](https://jmlr.org/papers/volume25/21-1295/21-1295.pdf). Theorem 2 identifies the static rank-constrained PCA optimum. The paper also studies sample complexity; that separate statistical contribution is not reproduced or superseded here.

**[LPP+]** Jason D. Lee, Ioannis Panageas, Georgios Piliouras, Max Simchowitz, Michael I. Jordan, and Benjamin Recht. *First-order methods almost always avoid strict saddle points*. Mathematical Programming **176**:311–337, 2019. [DOI:10.1007/s10107-019-01374-3](https://doi.org/10.1007/s10107-019-01374-3). The publisher's metadata and abstract were inspected; the full argument used here is Theorem 2 and its proof in the [author preprint arXiv:1710.07406](https://arxiv.org/pdf/1710.07406), whose title omits “strict.” The theorem allows nonisolated unstable fixed points and requires a continuously differentiable self-map with everywhere nonsingular derivative on the relevant manifold.

**[AMA]** P.-A. Absil, Robert Mahony, and Benjamin Andrews. *Convergence of the Iterates of Descent Methods for Analytic Cost Functions*. SIAM Journal on Optimization **16**(2):531–547, 2005. [DOI:10.1137/040605266](https://doi.org/10.1137/040605266). The [author's page and erratum](https://sites.uclouvain.be/absil/2005.901) document a missing neighborhood-control condition in Proposition 3.3 as originally published. Section 5 instead proves the required finite-length conclusion on a compact accumulation set and does not invoke that proposition.

**[CDV]** Lénaïc Chizat, Alex Delalande, and Tomas Vaškevičius. *Sharper exponential convergence rates for Sinkhorn's algorithm in continuous settings*. Mathematical Programming **215**:809–858, 2026; first published online 1 July 2025. [DOI:10.1007/s10107-025-02242-z](https://doi.org/10.1007/s10107-025-02242-z). The publisher provides full text, including Theorem 6.1 on Gaussian lower bounds. Its fixed-marginal potential iteration is distinct from the population pushforward scheme studied here.
