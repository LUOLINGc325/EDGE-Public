# Positive Robin resolvents and certified synthesis for delayed feedback

## Abstract

We study the exact stationary quadratic cost of proportional feedback with one fixed delay, for scalar drift $a$, delay $T>0$, and $aT<1$. A positive Dirichlet–Robin resolvent expansion proves operator convexity of the variance and the effort-weighted cost on the entire stability interval. For homogeneous-drift networks with symmetric feedback, this gives strongly convex synthesis with arbitrary positive definite noise covariance, even when the noise and feedback do not commute. Retaining the endpoint poles produces a finite semidefinite hierarchy with an explicit error bound uniform over all stabilizing gains. The bound certifies both the true delayed-system objective and the distance to the optimal feedback. We also prove strict comparative statics for the optimal gain over every admissible delay, obtain sharp large-delay and near-critical-delay asymptotics, and give a noncommuting local perturbation certificate. The stationary variance formula, integrator-network convexity, approximate SDP design, and small-delay expansions have precedents. The claims here concern the exact signed-pole representation and its quantified full-domain consequences, not those prior results. This is an analytical manuscript, without external peer review or completed proof-assistant verification.

## 1. Problem and relation to earlier work

Let $T>0$, $aT<1$, and $r>0$. The state, input and stationary cost are

$$
dx(t)=(ax(t)+u(t))dt+dW(t),\qquad u(t)=-kx(t-T),\qquad
 j_r(k)=\lim_{t\to\infty}\mathbb E[x(t)^2+r u(t)^2].
 \tag{1}
$$

The Brownian motion has unit variance rate. In every stationary formula we use the unique centered stationary solution driven by a two-sided Brownian motion. Equivalently, the displayed limit holds from a continuous adapted initial history on $[-T,0]$ with finite expected squared supremum norm and independent future Brownian increments; exponential stability removes its transient contribution. Thus, when stable,

$$
j_r(k)=(1+rk^2)f(k),\qquad
 f(k)=\int_0^\infty g_k(t)^2dt
 =\frac1{2\pi}\int_{\mathbb R}
       |i\omega-a+ke^{-i\omega T}|^{-2}d\omega ,
 \tag{2}
$$

where $g_k(t)=0$ for $t<0$, $g_k(0)=1$, and
$g_k'=ag_k-kg_k(\,\cdot-T)$ for positive time. The normalization in (2) is the variance convention, or squared $H_2$ norm.

Ballotta et al. [B26, printed p.982, after (16)] state that numerical tests suggest strict convexity of this effort-weighted objective, while their analytical gain results concern asymptotic regimes. This is our exact initial question. Earlier integrator results already establish variance convexity, modal synthesis and symmetric-network design [B23, G19]. The new claim is not the generic idea that convex modal costs can be optimized. It is the signed-pole positive-resolvent representation for all $aT<1$, with its full-domain effort and matrix-order consequences.

For $a=0$, prior convexity results are included as special cases, not re-claimed. General-output trace formulas, convex design, and an approximate SDP with a reported fixed relative-error bound in [G19, Theorem 3.5, Lemma 5.1, Section VI] are relevant precedents. Our finite SDP is exact only for the retained spectrum; its relationship to the original delayed system is controlled by a proved, arbitrarily decreasing tail bound, for all $aT<1$ and $r>0$. Neither arbitrary noise weights alone nor the mere use of an SDP is a novelty claim. We do not infer novelty from a missing phrase such as “operator convex” in earlier papers. The search is bounded by the sources actually checked, and is not a guarantee of global priority.

## 2. Stability and the classical variance formula

Write $\alpha=aT<1$. For every integer $n\ge0$, let $\theta_n$ be the unique root

$$
\theta_n\cot\theta_n=\alpha,\qquad
 n\pi<\theta_n<(n+1)\pi.
 \tag{3}
$$

For $n=0$, the left-end limit is $1$, which exceeds $\alpha$; for $n\ge1$, it is $+\infty$. On each interval the derivative is
$(\sin\theta\cos\theta-\theta)/\sin^2\theta<0$, and the right-end limit is $-\infty$. Put

$$
b_n=\theta_n/T,\quad
 \kappa_n=\frac{b_n}{\sin\theta_n}
          =(-1)^n\sqrt{a^2+b_n^2},\quad
 d_n=T\kappa_n^2-a,\quad c_0=(1-aT)^{-1}.
 \tag{4}
$$

The index orders the positive numbers $b_n$, not the alternating sequence $\kappa_n$.
In particular $R:=\kappa_0>|a|$.

**Proposition 1 (classical physical bridge).** The scalar equation is exponentially stable exactly for $a< k< R$. Its variance is

$$
f(k)=\frac{1+(k/b)\sin(bT)}
                  {2[k\cos(bT)-a]},\qquad b^2=k^2-a^2,
 \tag{5}
$$

interpreted by real hyperbolic functions if $b^2<0$, and by continuity at a removable singularity. If $a<0$,

$$
f(-a)=T/4-1/(4a).
 \tag{6}
$$

These are classical facts [KM92, B26]; we include the argument to fix all signs and normalization.

For stability, the characteristic equation is $s-a+ke^{-sT}=0$. If $k\le a$, its value on the nonnegative real axis changes from nonpositive to positive, so a nonnegative real root exists. If $a<0$ and $|k|\le -a$ with $k>a$, a right-half-plane root is excluded by $|s-a|\ge -a$, with the equality case checked at $s=0$. When $k>|a|$, a nonzero imaginary root has

$$
\omega=\sqrt{k^2-a^2},\quad
 \omega T=\arccos(a/k)+2m\pi,\quad m\ge0 .
$$

The first crossing delay is $T_c(k)=\arccos(a/k)/\sqrt{k^2-a^2}$.
It strictly decreases with $k$, since $\theta-\sin\theta\cos\theta>0$ for $0<\theta<\pi$. The system is stable at small delay: any hypothetical right-half-plane root is bounded by $|s|\le |a|+|k|$ and would limit to $s=a-k<0$ as $T\downarrow0$. At an imaginary crossing,

$$
\operatorname{Re}\frac{ds}{dT}
 =\frac{\omega^2}{(1-aT)^2+\omega^2T^2}>0.
$$

Roots cannot escape into the right half-plane from infinity, by the same bound. The argument principle therefore keeps their count unchanged between crossings and increases it at each crossing. Thus stability holds exactly before $T_c$. Inverting $T=T_c(k)$ gives (3) at $n=0$ and $k=R$. Standard spectral determination for this retarded scalar equation turns the strict root condition into exponential decay. For $T=0$, the condition is simply $k>a$.

To derive (5), let
$C(t)=\int_0^\infty g_k(s)g_k(s+t)ds$ for $t\ge0$.
Exponential decay legitimizes differentiation and integration by parts. On $0< t< T$,

$$
C'(t)=aC(t)-kC(T-t),\quad C'(0+)=-\tfrac12,\quad
 C''(t)=(a^2-k^2)C(t).
 \tag{7}
$$

The derivative at zero follows from $\int g_kg_k'=-1/2$. Therefore
$C(t)=f(k)\cos(bt)-\sin(bt)/(2b)$.
The limit at $t=0$ in the first equation of (7) yields (5). Analytic continuation gives the hyperbolic formula. At $k=-a>0$, taking the limit gives (6). This is also immediate from the numerically stable half-angle expression

$$
f(k)=
 \frac{1+(k-a)h}{2(k-a)[1-(k+a)h]},\qquad
 h=\frac{\tan[(T/2)\sqrt{k^2-a^2}]}{\sqrt{k^2-a^2}},
 \tag{8}
$$

where $h=(T/2)$ at zero and is interpreted using $\tanh$ at negative argument. Throughout the stable interval the half-angle factor is finite: if $z>0$, then $0< T\sqrt z<\theta_0<\pi$, and if $z<0$ it is a hyperbolic tangent. The denominator does not vanish in that interval, as also follows from the stable covariance equation after cancellation. Thus (8) is a useful evaluation formula. Besides the seam $k=-a$, formula (5) can contain an interior $0/0$ at a negative gain when $aT<-1$. For example, if $\rho\coth\rho=-aT>1$, then $k=-\rho/(T\sinh\rho)$ is such a point. Equations (8) and (9) remove this singularity. No direct division by the vanishing denominator of (5) is intended.

## 3. The positive resolvent identity

**Theorem 2.** For every $T>0$, $aT<1$, and $a< k< R$,

$$
\boxed{\displaystyle
 f(k)=\frac{c_0}{2(k-a)}
      +\sum_{n=0}^\infty
          \frac{\kappa_n}{d_n(\kappa_n-k)}.}
 \tag{9}
$$

All summands are strictly positive. The series and its first two derivatives converge uniformly on compact subintervals of $(a,R)$.

### 3.1 A positive Robin problem

Consider $-u''$ on $[0,T]$, with $u(0)=0$ and $u'(T)=au(T)$. Its quadratic form is

$$
q[u]=\int_0^T|u'|^2dt-a|u(T)|^2.
$$

For $a\ge0$, the trace bound $|u(T)|^2\le T\int|u'|^2$ gives
$q[u]\ge(1-aT)\int|u'|^2$; for $a<0$ positivity is immediate.
The interval Poincare inequality then gives coercivity in $L^2$.
The associated self-adjoint operator has compact resolvent, since the interval Sobolev embedding is compact. The regular separated Sturm–Liouville spectral theorem supplies a complete orthonormal eigenbasis [T09, Section 9.2, Theorems 9.6 and 9.10]. Solving the eigenfunction ODE and the two boundary conditions identifies every eigenfunction, with no zero or negative eigenvalue:

$$
\phi_n(t)=\frac{\sin(b_nt)}{\sqrt{N_n}},\qquad
 N_n=\frac T2-\frac{a}{2\kappa_n^2}
     =\frac{d_n}{2\kappa_n^2}>0 .
 \tag{10}
$$

This use of classical Hilbert-space spectral theory is a background dependency, not a novel theorem.

In particular $d_n>0$. The positive poles lie at or above $R$; the negative poles lie below $-|a|\le a$. Moreover $b_n>n\pi/T$ for $n\ge1$, $N_n\to T/2$, and
$\theta_n=(n+\tfrac12)\pi+O(n^{-1})$.
The last estimate follows by inserting $\theta_n=(n+\tfrac12)\pi+\eta_n$ into (3); the equation first forces $\eta_n\to0$, and then $\tan\eta_n=-\alpha/\theta_n$.

### 3.2 Two Green expansions with valid boundary operations

Set $z=k^2-a^2$. Because $a< k< R$ and $R>|a|$, one has $z< b_0^2$.
Define entire functions of $z$ by

$$
S_z(t)=\sum_{m=0}^{\infty}
      \frac{(-z)^m t^{2m+1}}{(2m+1)!},\qquad
 C_z(t)=S_z'(t),\qquad
 \Delta_z=C_z(T)-aS_z(T).
$$

Thus $S_z(t)=\sin(\sqrt z\,t)/\sqrt z$, including real hyperbolic interpretation. Since $z$ is below the spectrum, $\Delta_z\ne0$. The function
$y_z(t)=S_z(t)/\Delta_z$ obeys

$$
-y_z''=zy_z,\quad y_z(0)=0,\quad
 y_z'(T)-ay_z(T)=1 .
$$

Integration by parts against $\phi_n$ gives

$$
\langle y_z,\phi_n\rangle
       =\frac{\phi_n(T)}{b_n^2-z}.
 \tag{11}
$$

The coefficients times the bounded eigenfunctions are $O(n^{-2})$, locally uniformly in $z< b_0^2$. Completeness and uniform convergence identify the pointwise series with $y_z$, including the endpoints. Taking $t=T$,

$$
G(z):=\frac{S_z(T)}{\Delta_z}
    =\sum_{n=0}^{\infty}
         \frac{2b_n^2}{d_n(b_n^2-z)} .
 \tag{12}
$$

At $z=0$, $y_0(t)=c_0t$, so

$$
\sum_{n=0}^{\infty}\frac1{d_n}=Tc_0/2 .
 \tag{13}
$$


It is important not to differentiate an insufficiently convergent endpoint series. Instead subtract $y_0$. Its spectral coefficient difference is

$$
\frac{z\phi_n(T)}{b_n^2(b_n^2-z)}=O(n^{-4}).
$$

After one time derivative the series is $O(n^{-3})$, uniformly on $[0,T]$ and locally in $z$. Endpoint differentiation is consequently valid. At $t=0$, it gives

$$
\frac1{\Delta_z}-c_0
 =z\sum_{n=0}^{\infty}
       \frac{2\kappa_n}{d_n(b_n^2-z)} .
 \tag{14}
$$

Equations (12)–(14) avoid an undetermined entire remainder in a formal partial-fraction expansion.

### 3.3 Algebra and convergence

Temporarily suppose $z\ne0$ and $kC_z(T)\ne a$, and write $b=\sqrt z$ with analytic interpretation. The classical expression (5) can be rewritten as

$$
f(k)=\frac{k+a\cos(bT)+b\sin(bT)}
                    {2b[b\cos(bT)-a\sin(bT)]}
      =\frac a{2z}
         +\frac{k}{2z\Delta_z}
         +\frac{k^2}{2z}G(z).
 \tag{15}
$$

The first equality follows by cross multiplication and
$\cos^2(bT)+\sin^2(bT)=1$; it is an algebraic identity before continuation.
Insert (12) and (14), and use

$$
\frac{k^2b_n^2}{z}-\kappa_n^2
     =\frac{a^2(b_n^2-z)}{z}.
$$

The residual constant is
$a(1-c_0)/(2z)+(a^2/z)\sum_n1/d_n=0$ by (13). Each remaining term is
$\kappa_n/[d_n(\kappa_n-k)]$, proving (9).

Since $|\kappa_n|$ grows linearly and $d_n$ quadratically, the terms in (9), their first derivatives and their second derivatives are respectively
$O(n^{-2}), O(n^{-3}), O(n^{-4})$ on every compact gain interval.
The only internal zero-$z$ point is $k=-a$ when $a<0$. There may also be the internal cancellation of (5) described in Section 2. The covariance is continuous in the stable gain, locally uniformly by exponential decay of the retarded fundamental solution; equivalently one may use (8). Continuity therefore extends the identity at every excluded algebraic point. Positivity follows from the previously established pole locations. This proves Theorem 2.

## 4. Scalar strict convexity and exact curvature

**Theorem 3.** On $(a,R)$,

$$
f''(k)=\frac{c_0}{(k-a)^3}
        +\sum_{n=0}^{\infty}
             \frac{2\kappa_n}{d_n(\kappa_n-k)^3}>0,
 \tag{16}
$$

and

$$
(k^2f(k))''
  =\frac{c_0a^2}{(k-a)^3}
    +\sum_{n=0}^{\infty}
           \frac{2\kappa_n^3}{d_n(\kappa_n-k)^3}>0.
 \tag{17}
$$

Consequently

$$
j_r''(k)\ge
 m_s:=\frac{c_0(1+ra^2)}{(R-a)^3}>0 .
 \tag{18}
$$


Equation (16) follows by the uniform derivative bounds. To obtain (17), differentiate each original rational function $k^2\kappa_n/[d_n(\kappa_n-k)]$. Its second derivative is the displayed term and is $O(n^{-2})$ locally uniformly; no separately divergent affine series is summed. Signs agree in numerator and cubic denominator, even for negative poles. Every term in (16) is positive, and the $n=0$ term in (17) is positive. Retaining the lower-pole term in $j_r''$ yields (18).

As $k\downarrow a$, the lower pole in (9) diverges. As $k\uparrow R$, the $n=0$ pole diverges. Therefore $j_r$ has a unique global minimizer $k_*$ in the open stability interval. For $T=0$, direct evaluation gives

$$
f(k)=\frac1{2(k-a)},\quad
 j_r''(k)=\frac{1+ra^2}{(k-a)^3},\quad
 k_*=a+\sqrt{a^2+r^{-1}}.
 \tag{19}
$$

The zero-delay formula is treated separately rather than by interchanging an infinite spectral limit.

## 5. Operator convexity

For a real symmetric matrix $K$, define $f(K)$ and $j_r(K)$ by the spectral functional calculus. Matrices satisfy $aI\prec K\prec RI$.
Write

$$
L_{-1}(K)=K-aI,\quad \alpha_{-1}=c_0/2,
$$

and, for $n\ge0$,

$$
L_n(K)=\operatorname{sgn}(\kappa_n)(\kappa_nI-K),\quad
 \alpha_n=|\kappa_n|/d_n .
$$

All these matrices and weights are positive. Equation (9) reads

$$
f(K)=\sum_{i=-1}^{\infty}\alpha_iL_i(K)^{-1},
\quad
 j_r(K)=\sum_{i=-1}^{\infty}
        \alpha_i\bigl[L_i(K)^{-1}
                +rK L_i(K)^{-1}K\bigr].
 \tag{20}
$$


**Theorem 4.** Both functions in (20), as well as $K^2f(K)$, are operator convex on this matrix interval, in every finite dimension.

Indeed, $X\mapsto X^{-1}$ is operator convex on positive definite matrices, and $(X,Y)\mapsto Y^\top X^{-1}Y$ is jointly matrix convex. The latter follows directly from its Schur-complement epigraph; these are standard convex-optimization tools [BV04, Section 3.1 and Appendix A.5]

$$
Z\succeq Y^\top X^{-1}Y
 \quad\Longleftrightarrow\quad
 \begin{pmatrix}Z&Y^\top\\Y&X\end{pmatrix}\succeq0 .
$$

Apply these standard facts to the affine maps $K\mapsto L_i(K)$ and $K\mapsto K$. Finite sums preserve the matrix inequality. Uniform convergence on compact spectral intervals permits passage to the limit. Operator convexity means the Loewner-order Jensen inequality even when the two argument matrices do not commute; it is stronger than scalar convexity.

## 6. A physically faithful network consequence

Consider

$$
dX(t)=[aIX(t)-KX(t-T)]dt+B\,d\mathcal W(t),
 \quad K=K^\top,\quad W=BB^\top\succeq0,
 \tag{21}
$$

and the isotropic quadratic state/control cost

$$
\mathcal J(K)=
 \lim_{t\to\infty}
 \mathbb E[\|X(t)\|^2+r\|KX(t-T)\|^2].
$$

Exponential stability of the full system is equivalent to
$aI\prec K\prec RI$, by orthogonal diagonalization and Proposition 1.
Use the stationary solution, or the square-integrable initial-history convention of Section 1. Let $G_K(t)$ be the impulse response, obtained by applying the scalar impulse response to $K$. It is symmetric and commutes with $K$. Its covariance is
$\int_0^\infty G_K(t)W G_K(t)dt$. Cyclic invariance of trace, without any commutation of $W$ and $K$, gives

$$
\boxed{\mathcal J(K)=\operatorname{tr}[Wj_r(K)].}
 \tag{22}
$$

For the control term, stationarity permits replacing $X(t-T)$ by a state with the same covariance, and
$\operatorname{tr}[K^2G_KWG_K]=\operatorname{tr}[WG_KK^2G_K]$.
This proves the stated physical bridge.

Theorem 4 makes (22) convex for every $W\succeq0$.
If $W\succ0$, it is strongly convex in Frobenius norm with modulus

$$
m=\lambda_{\min}(W)m_s.
 \tag{23}
$$

For completeness, the lower-pole contribution to $j_r(K)$ is an affine matrix plus
$\beta(K-aI)^{-1}$, where
$\beta=c_0(1+ra^2)/2$. Along a symmetric direction $H$, its second variation is
$2\beta\operatorname{tr}[WQHQHQ]$, $Q=(K-aI)^{-1}$.
Since $QHQHQ\succeq0$, replacing $W$ by $\lambda_{\min}(W)I$ gives a lower bound. In an orthonormal basis diagonalizing $Q$,
\(\operatorname{tr}(QHQHQ)=\sum_{i,j}q_i^2q_jH_{ij}^2
 \ge(R-a)^{-3}\|H\|_F^2\).
Every other summand is convex, proving (23).

Let $\mathcal C$ be any closed convex set of symmetric matrices, encoding a prescribed sparsity pattern, affine equalities or convex coefficient restrictions. Assume
$\mathcal C\cap\{aI\prec K\prec RI\}\ne\varnothing$.
For $W\succ0$, (22) has a unique minimizer over this set. Existence follows by taking a feasible cost sublevel: the spectral interval is bounded, the two positive endpoint poles exclude either boundary, and $\mathcal C$ is closed. Strong convexity proves uniqueness. With $W$ merely semidefinite, convexity remains valid but existence/coercivity and uniqueness require separate conditions.

This theorem does not cover a general drift matrix failing to commute with $K$, directed feedback, unequal link delays, or arbitrary simultaneous input and state weights. In particular, two noncommuting anisotropic weights generally introduce cross-modal impulse integrals and cannot be inserted into (22). For Laplacian feedback, a neutral or unstable mean mode must be separately controlled or explicitly removed; disagreement performance is not full-state stability.

### 6.1 When structure makes design nontrivial

An unconstrained optimum is $K=k_*I$: scalar minimality implies
$j_r(K)\succeq j_r(k_*)I$, hence
$\mathcal J(K)\ge\operatorname{tr}(W)j_r(k_*)$.
If a sparsity mask permits every diagonal entry to be chosen freely, this same matrix is feasible. Merely imposing that mask then leaves an uncoupled optimum and does not demonstrate a communication benefit.

The constrained theorem is consequential when the actual admissible structure excludes this scalar optimum. One example is fixed local feedback with designable network coupling,

$$
\mathcal C_g=\{gI+w_1L_{12}+w_2L_{23}:w_1,w_2\ge0\},\quad
 L_{ij}=(e_i-e_j)(e_i-e_j)^\top,\quad a< g< R.
 \tag{24}
$$

Here $g$ is fixed by the local controller, not optimized. To obtain a strict coupling benefit, choose $a< g< k_*$. The mean mode has eigenvalue $g$ and is controlled. At zero coupling, the directional derivative along either edge $L_{ij}$ is $j_r'(g)\operatorname{tr}(WL_{ij})<0$ for $W\succ0$; sufficiently small positive coupling remains stable and strictly lowers the cost. Thus the constrained optimum is genuinely different from zero coupling, and $k_*I$ is excluded because its mean eigenvalue would be $k_*\ne g$. If instead $g\ge k_*$, all eigenvalues under nonnegative coupling are at least $g$, and $j_r$ is increasing there; zero coupling is optimal. No coupling benefit is claimed in that case. The set is closed and convex, has the strictly stable point $gI$, and admits the exact certificates below. Other admissible examples include fixed diagonal entries and required coupling constraints. No topology-dependent or heterogeneous delay is introduced by these examples: the single common delay remains fixed.

## 7. A finite SDP hierarchy with exact error certificates

The results in this section are analytical statements over exact real coefficients. They do not assert that floating-point root approximations or an uncertified solver are already rigorous.

For an integer $N\ge1$, retain the lower pole and the poles with indices $0,\ldots,N$:

$$
f_N(k)=\frac{c_0}{2(k-a)}
       +\sum_{n=0}^{N}\frac{\kappa_n}{d_n(\kappa_n-k)},
 \quad j_{r,N}(k)=(1+rk^2)f_N(k).
 \tag{25}
$$

Set

$$
\epsilon_N=
 \frac{(1+rR^2)T}
 {(\pi^2-\tfrac14)N
       (1-R/|\kappa_{N+1}|)}.
 \tag{26}
$$

The denominator is positive because $|\kappa_{N+1}|>R$.

**Theorem 5 (full-interval tail and synthesis).** For every $a< k< R$,

$$
0\le j_r(k)-j_{r,N}(k)\le\epsilon_N.
 \tag{27}
$$

For fixed $a,T,r$, $\epsilon_N=O(N^{-1})$, uniformly on the whole open stability interval, not just on a compact interior subinterval. This uniformity is not asserted across parameters approaching $aT=1$.

For $W\succeq0$ and every stable symmetric $K$, let
$\mathcal J_N(K)=\operatorname{tr}[Wj_{r,N}(K)]$ and
$E_N=\operatorname{tr}(W)\epsilon_N$. Then

$$
0\le\mathcal J(K)-\mathcal J_N(K)\le E_N.
 \tag{28}
$$

For $W\succ0$ and the feasible closed convex set $\mathcal C$ of Section 6, both objectives have unique minimizers, denoted $K_*$ and $K_N$, and

$$
\min\mathcal J_N
 \le\min\mathcal J
 \le\mathcal J(K_N)
 \le\min\mathcal J_N+E_N.
 \tag{29}
$$

If $\widehat K$ is feasible and a genuine optimization certificate gives
$\mathcal J_N(\widehat K)-\min\mathcal J_N\le\eta$, then

$$
0\le\mathcal J(\widehat K)-\mathcal J(K_*)\le\eta+E_N,
 \qquad
 \|\widehat K-K_*\|_F
 \le\sqrt{\frac{2(\eta+E_N)}{m}}.
 \tag{30}
$$

A primal upper bound and a valid dual or other lower bound for the finite problem suffice to supply $\eta$. Strong duality is not assumed without its own hypotheses.

**Proof of the tail bound.** Put $A=aT$. For $n\ge1$,

$$
Td_n=\theta_n^2+A^2-A
  >n^2\pi^2-\tfrac14
  \ge(\pi^2-\tfrac14)n^2.
$$

Since $|k|< R$,

$$
0<\frac{\kappa_n}{d_n(\kappa_n-k)}
 \le\frac1{d_n(1-R/|\kappa_n|)}.
$$

The absolute poles are increasing. Bound the tail factor by its value at $N+1$, use
$\sum_{n=N+1}^\infty n^{-2}\le1/N$, and
$1+rk^2\le1+rR^2$. This proves (27).
Functional calculus yields
$0\preceq j_r(K)-j_{r,N}(K)\preceq\epsilon_N I$;
multiplication under the trace by $W\succeq0$ gives (28).
Every truncated objective retains both diverging endpoint poles and the lower-pole strong convexity modulus (23). Its unique minimizer therefore exists by the same sublevel argument. Inequality (29) follows by evaluating the two objectives at their minimizers. For (30),
\(\mathcal J(\widehat K)\le\mathcal J_N(\widehat K)+E_N
 \le\min\mathcal J_N+\eta+E_N
 \le\mathcal J(K_*)+\eta+E_N\).
The first-order optimality inequality on the convex feasible set, combined with strong convexity, gives
\(\mathcal J(\widehat K)-\mathcal J(K_*)\ge
 (m/2)\|\widehat K-K_*\|_F^2\). This proves the distance bound.

### 7.1 The finite optimization problem and a closed stability band

For each retained index $i=-1,0,\ldots,N$, introduce symmetric matrices $X_i,Y_i$ and impose

$$
\begin{pmatrix}X_i&I\\I&L_i(K)\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}Y_i&K\\K&L_i(K)\end{pmatrix}\succeq0 .
 \tag{31}
$$

The objective is

$$
\sum_{i=-1}^{N}\alpha_i
      \operatorname{tr}[W(X_i+rY_i)].
 \tag{32}
$$

For each stable $K$, the Schur complement gives
$X_i\succeq L_i(K)^{-1}$ and
$Y_i\succeq K L_i(K)^{-1}K$.
Taking these equalities attains (32) at $\mathcal J_N(K)$; all other feasible slack choices have at least that objective. Thus the finite epigraph is exact. If $\mathcal C$ has a finite semidefinite representation, (31)–(32) with that representation is an SDP. For an arbitrary closed convex $\mathcal C$, it is instead a convex optimization problem with these SDP epigraph constraints; no unsupported SDP representation of every convex set is claimed.

Strict stability can be replaced by an explicit closed band without losing either optimum. Choose a known feasible $K_b$, and a finite number $M\ge\mathcal J(K_b)>0$; for example, $\mathcal J_N(K_b)+E_N$ suffices. Write $w_{\min}=\lambda_{\min}(W)>0$, and set

$$
\delta_-=\frac{w_{\min}c_0}{2M},\qquad
 \delta_+=\frac{w_{\min}R}{d_0M}.
 \tag{33}
$$

For any stable $K$ with $\mathcal J_N(K)\le M$, the positive lower pole and the $n=0$ pole separately imply

$$
\lambda_{\min}(K)-a\ge\delta_-,
 \qquad R-\lambda_{\max}(K)\ge\delta_+.
 \tag{34}
$$

Indeed \(\operatorname{tr}[Wj_{r,N}(K)]\ge
w_{\min}\operatorname{tr}[j_{r,N}(K)]\), and each eigenvalue contributes the two lower bounds
$c_0/[2(\lambda-a)]$ and $R/[d_0(R-\lambda)]$.
Both $K_b$ and both minimizers satisfy the sublevel bound, since
$\mathcal J_N(K_N)\le\mathcal J_N(K_b)\le M$ and
$\mathcal J_N(K_*)\le\mathcal J(K_*)\le\mathcal J(K_b)\le M$.
Consequently one can impose the closed LMI band

$$
(a+\delta_-)I\preceq K\preceq(R-\delta_+)I
 \tag{35}
$$

in the finite SDP. It excludes every singular denominator and preserves the comparisons (29)–(30). If root or coefficient values are computed approximately, their verified enclosure errors and the finite-solver certificate errors must be added or propagated explicitly. The analytic value of $\epsilon_N$ alone does not certify a floating-point run.

## 8. Global comparative statics of the scalar optimum

In this section $a,r$ are fixed while $T$ varies over $T>0$, $aT<1$, or $a,T$ are fixed while $r>0$ varies. The optimum is always the unique interior scalar optimum from Theorem 3.

**Theorem 6.** The optimal gain is positive and depends smoothly on the parameters in the interior. With $f_*=f(k_*,T)$,

$$
\frac{\partial k_*}{\partial T}
 =-\frac{k_*[\,r/2+2(1+ra^2)f_*^2\,]}{j_r''(k_*)}<0,
 \tag{36}
$$


$$
\frac{\partial k_*}{\partial r}
 =-\frac{2k_*f_*}{(1+rk_*^2)j_r''(k_*)}<0.
 \tag{37}
$$

The optimal cost strictly increases with delay:

$$
\frac{d}{dT}j_r(k_*,T)
 =(1+rk_*^2)\left[\frac14+(k_*^2-a^2)f_*^2\right]>0 .
 \tag{38}
$$


**Proof.** If $a\ge0$, then $k_*>a\ge0$. If $a<0$, $k=0$ is stable and

$$
f(0,T)=-\frac1{2a},\qquad
 f_k(0,T)=-\frac{e^{aT}}{2a^2}<0.
 \tag{39}
$$

These identities follow by differentiating (8); the stable covariance equation also gives them directly. Since $j_r'(0)=f_k(0)<0$ and $j_r'$ is strictly increasing, its zero is positive.

The functions $S_z(T),C_z(T)$ satisfy
$\partial_T S_z=C_z$,
$\partial_T C_z=-zS_z$, and
$C_z^2+zS_z^2=1$.
Differentiating the regular variance expression gives the exact Riccati identity

$$
f_T=\frac14+(k^2-a^2)f^2 .
 \tag{40}
$$

It extends through the algebraic seams by continuity, and starts at
$f(k,0)=1/[2(k-a)]$.
At a critical point,
$f_k=-2rkf/(1+rk^2)$. Differentiation of
$j_{r,T}=(1+rk^2)f_T$ with respect to $k$, followed by that substitution, gives

$$
j_{r,kT}=k\left[\frac r2+2(1+ra^2)f^2\right].
 \tag{41}
$$

The implicit function theorem, since $j_r''>0$, proves (36). Differentiating
$j_{r,k}=0$ with respect to $r$ gives
$j_{r,kr}=2kf+k^2f_k=2kf/(1+rk^2)$, proving (37).

To justify the strict sign in (38), it remains to show $f_T>0$ at a positive gain. If $k^2-a^2\ge0$, (40) proves it. The remaining possible case is $a=-c<0$, $0< k< c$. Its Riccati equilibrium is
$1/[2\sqrt{c^2-k^2}]$, while
$f(k,0)=1/[2(c+k)]$ is strictly smaller and positive. Uniqueness of the scalar Riccati solution prevents crossing its equilibrium at a finite time; thus $f_T>0$ for every finite delay. The envelope identity now gives (38). There is no claim that $f_T>0$ at every stable gain: for $a<0,k=0$ it is zero, and for $a<0,a< k<0$ it is negative by the same Riccati argument.

The implicit solution extends from $T=0$ with a right derivative. If
$k_0=a+\sqrt{a^2+r^{-1}}$, then (36) reduces to

$$
\left.\frac{dk_*}{dT}\right|_{0+}
 =-(ak_0+r^{-1}).
 \tag{42}
$$

This agrees with the previously known small-delay expansion in [B26]; the new assertion is the sign and exact formula throughout the admissible delay range, not that first-order specialization.

## 9. Sharp endpoints of the delay range

**Theorem 7 (stable open-loop, long delay).** Fix $a=-c<0$, $c>0$, and $r>0$. As $T\to\infty$,

$$
k_*(T)\sim\frac{c}{1+2rc^2}e^{-cT},
 \qquad
 j_r(k_*(T),T)
 =\frac1{2c}
  -\frac{e^{-2cT}}{4c(1+2rc^2)}
  +o(e^{-2cT}).
 \tag{43}
$$


**Proof.** For $|k|< c$, put
$\lambda=\sqrt{c^2-k^2}$ and $q=k/(c+\lambda)$.
Rearranging the hyperbolic half-angle expression gives the exact formula

$$
f(k,T)=
 \frac{1-qe^{-\lambda T}}
      {2\lambda(1+qe^{-\lambda T})}.
 \tag{44}
$$

On $|k|\le c/2$, denominators are uniformly separated from zero. Differentiating up to twice in $k$ produces bounded smooth factors times polynomials in $T$ and $e^{-\lambda T}$, with
$\lambda\ge\sqrt3\,c/2$. Hence $f(\,\cdot,T)$ tends to
$1/(2\sqrt{c^2-k^2})$ in $C^2([-c/2,c/2])$.

For any fixed $\bar k\in(0,c)$, the same argument locally at $\bar k$ shows
$j_r'(\bar k,T)$ tends to the positive derivative of
$(1+rk^2)/(2\sqrt{c^2-k^2})$ at $\bar k$.
Strict convexity and $j_r'(k_*)=0$ imply $0< k_*<\bar k$ eventually. Thus $k_*\to0$ and it eventually lies in $[0,c/2]$. From (39),
$j_r'(0,T)=-e^{-cT}/(2c^2)$.
The mean-value theorem gives a point $\xi_T\in(0,k_*)$ such that

$$
k_*=\frac{e^{-cT}}{2c^2 j_r''(\xi_T,T)},\qquad
 j_r''(\xi_T,T)\longrightarrow
 \frac1{2c^3}+\frac r c
 =\frac{1+2rc^2}{2c^3}.
$$

This proves the first asymptotic. Taylor's formula with the same uniform $C^2$ control, $j_r(0,T)=1/(2c)$, and the just-proved gain asymptotic yields the second. In particular its coefficient is not inferred from a numerical fit.

**Theorem 8 (unstable open-loop, critical delay).** Fix $a>0,r>0$. As $T\uparrow1/a$, let $\varepsilon=1-aT\downarrow0$. Then

$$
R-a\sim\frac32a\varepsilon,\qquad
 k_*-a\sim\frac34a\varepsilon,\qquad
 j_r(k_*,T)\sim
 \frac{4(1+ra^2)}{3a\,\varepsilon^2}.
 \tag{45}
$$


**Proof.** From
$\theta\cot\theta=1-\theta^2/3+O(\theta^4)$,
$\theta_0^2\sim3\varepsilon$.
Together with
$R=\theta_0/(T\sin\theta_0)$, this gives
$R-a\sim(3/2)a\varepsilon$.
Also $c_0=\varepsilon^{-1}$ and
$d_0=TR^2-a\sim2a\varepsilon$.
Let $D=R-a$ and $y=(k-a)/D\in(0,1)$. The two endpoint terms in (9) are

$$
\frac{c_0}{2Dy}
   +\frac{R}{d_0D(1-y)}.
$$

The sum over $n\ge1$ is uniformly bounded as $T\uparrow1/a$, uniformly for $a< k< R$. To see this, restrict $T$ to a closed interval near $1/a$. The bound on $d_n$ used in Theorem 5 is then uniform. The negative $n=1$ pole is separated from $k>0$, and all positive poles with $n\ge2$ stay uniformly above $R$, since their roots exceed $2\pi$ while $\theta_0\to0$. These estimates give a uniform multiple of $\sum_{n\ge1}n^{-2}$; finitely many initial indices cause no singularity.

On every closed interior interval of $y$, it follows that

$$
\varepsilon^2j_r(a+Dy,T)\longrightarrow
 \frac{1+ra^2}{3a}
       \left(\frac1y+\frac1{1-y}\right)
 \tag{46}
$$

uniformly. The positive endpoint terms bound this expression from below by
$A_\varepsilon/y+B_\varepsilon/(1-y)$, with both coefficients tending to the positive constant $(1+ra^2)/(3a)$. The trial point $y=1/2$ has uniformly bounded scaled cost. Therefore the minimizing $y_*$ stays a fixed distance from both endpoints. Uniform convergence on that compact set and the unique minimum of $1/y+1/(1-y)$ imply $y_*\to1/2$, and the minimum tends to $4(1+ra^2)/(3a)$. This proves (45), including the minimizer asymptotic rather than just the value at a trial gain.

## 10. A noncommuting local perturbation certificate

The next result quantifies the accuracy of a local quadratic model without assuming that a perturbation commutes with the current feedback.

Let $K_0$ be stable and symmetric, $E=E^\top$, and

$$
\delta=\min\{\lambda_{\min}(K_0)-a,\,
                    R-\lambda_{\max}(K_0)\}>0,\qquad
 \rho=\|E\|_{\mathrm{op}}/\delta<1 .
$$

Then $K_0+E$ is stable. Define the Bregman remainder

$$
\mathcal B=\mathcal J(K_0+E)-\mathcal J(K_0)
                       -D\mathcal J(K_0)[E].
$$

**Theorem 9.** For $W\succeq0$,

$$
\frac{D^2\mathcal J(K_0)[E,E]}{2(1+\rho)}
 \le\mathcal B\le
 \frac{D^2\mathcal J(K_0)[E,E]}{2(1-\rho)}.
 \tag{47}
$$


**Proof.** For a retained pole $p$ (including $p=a$), its cost term can be written as an affine matrix function plus
$\beta L(K)^{-1}$, where $\beta>0$ and $L(K)$ is the positive signed distance to that pole. This is ordinary polynomial division of
$(1+rk^2)/(k-p)$ or $(1+rk^2)/(p-k)$.
The affine term has zero Bregman remainder and zero second derivative.
Set $X=L(K_0)$, $D=L(K_0+E)-L(K_0)=\pm E$, and $Y=X+D$.
Every pole lies outside $(a,R)$, so $X\succeq\delta I$.
Consequently $-\rho X\preceq D\preceq\rho X$ and

$$
\frac{X^{-1}}{1+\rho}\preceq Y^{-1}
                       \preceq\frac{X^{-1}}{1-\rho}.
$$

The exact resolvent identity is

$$
Y^{-1}-X^{-1}+X^{-1}DX^{-1}
        =X^{-1}DY^{-1}DX^{-1}.
 \tag{48}
$$

Apply congruence by $DX^{-1}$ to the inverse bounds, take the trace against $W\succeq0$, and multiply by $\beta$. The comparison term is
$\beta\operatorname{tr}[WX^{-1}DX^{-1}DX^{-1}]$, exactly half the second variation. This proves (47) for every finite retained sum.

Pass to the full series before separating any infinite affine sums. Values, first derivatives, and second derivatives of the original matrix summands converge locally uniformly. One direct justification uses

$$
L_n(K)^{-1}
 =|\kappa_n|^{-1}
       (I-K/\kappa_n)^{-1}
$$

for large $n$, and the norm-convergent geometric series on a fixed compact spectral ball. Multiplication by
$\alpha_n=|\kappa_n|/d_n=O(n^{-1})$ and by $K$ gives bounds of order $O(n^{-2})$ for the required cost derivatives (the variance derivatives decay faster). These are summable. Thus both the Bregman remainders and the Hessians converge, proving (47).

For a feasible perturbation of a constrained optimum, the linear term
$D\mathcal J(K_0)[E]$ generally cannot be dropped. It vanishes for an unconstrained stationary point, or for a direction on which the actual first variation is zero. Equation (47) certifies only the remainder unless that condition is separately checked.

## 11. Interpretation, scope, and reproducibility

The scalar strict-convexity question posed in [B26] is answered within its stated scalar model. The Robin expansion additionally yields a single exact method for full-domain matrix convexity, arbitrary-accuracy synthesis certificates, and optimal-delay behavior. The sharp critical-delay law quantifies the simultaneous collapse of the stable gain window and divergence of the best attainable cost. The stable-open-loop law quantifies how the best delayed gain vanishes exponentially. These statements do not extend by notation alone to a spatially varying drift matrix or to noncommuting plant and feedback operators.

Our network statement fixes a common scalar drift $aI$, a common delay $T$, symmetric feedback, the state weight $I$, and the control weight $rI$. Noise covariance may be arbitrary positive semidefinite; strict design guarantees use positive definiteness. The meaningful constrained examples exclude the freely feasible scalar optimum as explained in Section 6.1. This work does not optimize a topology-dependent delay, establish physical performance on hardware, or provide a universal solution to distributed control.

The companion diagnostic program evaluates the closed form, partial spectra, scalar optima, and small matrix inequalities in IEEE-754 arithmetic. It checks formulas at finite points; it is not a proof of the theorems, a certified eigensolver, or a certified SDP solution. Original numerical failures and their finite-difference-step correction are retained separately. The proof rests on the analytic arguments above. Formal verification, including the classical stochastic, delay-equation, compact-resolvent, and spectral-calculus dependencies, remains a separate obligation.

## References

[B26] L. Ballotta, J. Arbelaiz, V. Gupta, L. Schenato and M. R. Jovanović. The Role of Communication Delays in the Optimal Control of Spatially Invariant Systems. IEEE Transactions on Automatic Control 71(2), 978–993 (2026). DOI: https://doi.org/10.1109/TAC.2025.3601758 . Author-hosted published PDF: https://viterbi-web.usc.edu/~mihailo/papers/balarbgupschjovTAC26.pdf .

[B23] L. Ballotta, M. R. Jovanović and L. Schenato. Can Decentralized Control Outperform Centralized? The Role of Communication Latency. IEEE Transactions on Control of Network Systems 10(3), 1629–1640 (2023). DOI: https://doi.org/10.1109/TCNS.2023.3237483 . Published PDF: https://www.research.unipd.it/retrieve/c70defed-52bb-4b3e-bd80-bb7d138570bd/10018269.pdf .

[G19] Y. Ghaedsharaf, M. Siami, C. Somarakis and N. Motee. Performance Improvement in Noisy Linear Consensus Networks With Time-Delay. IEEE Transactions on Automatic Control 64(6), 2457–2472 (2019). DOI: https://doi.org/10.1109/TAC.2018.2874675 . Author preprint actually checked: https://arxiv.org/abs/1810.08287v1 .

[KM92] U. Küchler and B. Mensch. Langevins stochastic differential equation extended by a time-delayed term. Stochastics and Stochastics Reports 40(1–2), 23–42 (1992). DOI: https://doi.org/10.1080/17442509208833780 . Publisher abstract/metadata checked; the complete publisher text was not obtained. The required covariance formula was independently derived in Section 2 and checked against [B26].

[T09] G. Teschl. Mathematical Methods in Quantum Mechanics, with Applications to Schrödinger Operators. Graduate Studies in Mathematics 99, American Mathematical Society (2009), author online version dated 12 February 2009. Section 9.2, Theorems 9.6 and 9.10 (printed pp.187–192). https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf .

[BV04] S. Boyd and L. Vandenberghe. Convex Optimization. Cambridge University Press (2004), Section 3.1 (matrix fractional function) and Appendix A.5 (Schur complements). Author-hosted text: https://www.seas.ucla.edu/~vandenbe/cvxbook/bv_cvxbook.pdf .

## Appendix: Chinese undergraduate guide

### 中文导读

这项研究属于电气工程中的延迟反馈控制。设一个受随机扰动的状态满足 $dx=(ax-kx(t-T))dt+dW$。控制器只能看到 $T$ 时间之前的状态：反馈太弱压不住扰动，太强又可能因为信息过时引起振荡。我们研究长期状态波动与控制能耗之和 $j_r(k)=(1+rk^2)f(k)$，其中 $r>0$ 是能耗权重。已有论文给出了方差公式，也提出这一总成本是否在全部稳定增益内严格凸的问题。

核心办法是把看起来复杂的三角函数公式，拆成一组全部为正的分式。分式的极点来自区间上的一个边界特征值问题：左端固定，右端满足 Robin 条件。极点有正有负，但都在允许增益区间外，因而每一项都有确定符号。证明没有直接对不够收敛的端点级数求导，而是先减去零参数解，再证明导数级数一致收敛。这一步排除了形式展开可能遗漏的余项，也处理了原公式内部的可消去奇点。

由此可以证明总成本严格凸，最优增益只有一个。更强的是，相同分解对对称反馈矩阵也保持凸性，即使噪声协方差与反馈矩阵不能同时对角化。保留前若干个极点，就得到有限优化问题；解析尾界说明它与真实延迟系统相差多少，结合求解器的有效误差证书，还能估计所得反馈离真正最优解有多远。这里有限 SDP 精确表示的是截断成本，完整成本由上下界控制，不能把普通浮点计算直接当成严格证书。

另一个结果是：在所有允许的时滞下，最优增益随着时滞增加而严格下降，而最优成本严格上升。开环稳定时，长时滞下最优增益按指数趋向零；开环不稳定时，时滞逼近可稳定上限，稳定增益窗口线性收缩，最优成本按距离上限的平方倒数发散。

适用边界同样关键：这里只处理共同标量漂移、共同固定时滞和对称反馈。如果允许自由选择所有对角反馈，最优解本来就是各节点独立控制；有意义的网络设计需要固定局部控制、必要耦合等真实结构约束。一般非对称网络、不同链路时滞，以及不交换的漂移与反馈不在结论内。有限数值检查用于排错，不能替代本文证明；Lean 全文形式化尚未完成。

阅读路线：先读第1—2节了解模型与稳定区间，第3—4节看谱展开和严格凸性证明；第5—6节介绍矩阵与网络推广，第7节讲计算证书，第8—9节讲时滞变化规律，第10—11节给出扰动界与适用范围。
