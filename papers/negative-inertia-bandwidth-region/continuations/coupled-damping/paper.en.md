# Negative effective inertia with coupled viscous damping: sharp extinction boundaries, frequency envelopes, and the complete bandwidth region

4 December 2026

## Abstract

We study the Hermitian effective inertia of a finite positive-energy mechanical system with fixed static and high-frequency mass matrices. Internal stiffness and viscous damping are arbitrary real symmetric positive-definite matrices and need not commute. The damping constraint is the mass-normalized matrix inequality $C\succeq\Lambda K^{1/2}$. For a stiffness condition-number cap $\kappa$, we prove that a band with at least $k$ negative directions exists in some finite realization exactly when
$$
\Lambda\frac{2\kappa^{1/4}}{\sqrt\kappa+1}<1-a_k^{-1/2},
$$
where $a_k$ is the $k$th largest normalized static-mass eigenvalue. Equality belongs to the universally excluded region. With the absolute stiffness interval fixed, we obtain an exact pointwise matrix envelope and reduce feasibility of a prescribed phase-sector index to an explicit convex quadratic test.

When stiffness contrast and internal dimension are unrestricted, the closure of the entire vector of logarithmic negative-index bandwidths is independent of the prescribed positive damping floor. It is precisely the decreasing nonnegative vectors whose every bottom tail is bounded by the corresponding tail of $(\log a_i)$. Sufficiency retains the endpoints exactly, assigns all desired negative sets, and places unused phase budget on a positive-real cut. An explicit two-coordinate constraint construction then approximates every finite independent-oscillator response under the matrix floor, with global convergence of all negative-index sets. Its factor-two dimension overhead is minimal for flat constraint-compression targets. The proof uses established phase sum rules, strong-loss projection, spectral-shift synthesis, and classical Kantorovich and secant bounds; the claims concern their exact system-level consequences for the stated class.

At a fixed frequency, scalar endpoint, stiffness interval, and damping floor, we also determine the complete compact scalar-response closure as an explicit intersection of disks and half-planes. Every point is approached by real-port systems with at most three internal coordinates. For a fixed thickness in a separately specified homogeneous layer, this gives the exact positive infimum of actual transmitted power as a compact planar optimization, further reducible to finitely many one-dimensional boundary maximizations. The approximation permits unbounded damping along a sequence; neither finite attainment nor simultaneous broadband saturation is asserted. A negative-margin transmission certificate and scale and high-frequency obstructions explain additional limits of using constitutive sign bandwidth as isolation performance. All statements concern the declared generalized-coordinate and continuum models, without asserting spatial network synthesis or all-frequency homogenization of a manufactured material.

## 1. Problem, results, and scope

Negative effective inertia is a property of a frequency-dependent constitutive response. Fixing its endpoints gives an integral phase budget, but does not by itself answer three different design questions: whether a negative direction can occur under damping and stiffness constraints; how negative directions can be distributed over frequency; and what the constitutive sign implies for transmission through a finite specimen. We answer these questions in explicit, distinct mathematical classes.

The distinction between independent modal damping and general coupled damping is central. A lower bound on $C$ by $\Lambda\sqrt K$ becomes an independent relative-damping floor when $K$ and $C$ commute. In a noncommuting system it is a matrix inequality, not a lower bound on the damping ratio of every complex mode of the quadratic pencil. Large dissipation on an auxiliary direction can constrain motion to a direction with much smaller projected relative damping. The high-loss projection mechanism is established [R3]. Here its exact endpoint preservation and global sign-set approximation are used to solve bandwidth and stiffness-constrained feasibility problems.

### 1.1 Four principal conclusions

Let $A\succeq I_d$ be the exact normalized static endpoint, with eigenvalues $a_1\ge\cdots\ge a_d\ge1$, and let $T_k$ measure the logarithmic frequencies with at least $k$ strictly negative inertia directions.

**A sharp extinction boundary at fixed contrast.** For every finite system satisfying $C\succeq\Lambda\sqrt K$ and $\operatorname{cond}K\le\kappa$,
$$
T_k=0
\quad\hbox{universally if and only if}\quad
\Lambda\frac{2\kappa^{1/4}}{\sqrt\kappa+1}\ge1-a_k^{-1/2}.
\tag{1.1}
$$
If the inequality is reversed, a finite system with the same endpoint and contrast cap has an open band with $k$ negative directions. This is Theorem C9. Its proof combines a resolvent envelope valid for complex test vectors with a sharp two-coordinate realization. The Rayleigh damping parameter and the Kantorovich constant used in the proof are classical [R4,R5].

**An exact frequency test at a fixed stiffness interval.** When $mI\preceq K\preceq MI$, the sharp lower envelope of the Hermitian response at a prescribed frequency has the one-dimensional expression in Q1. More generally, for every $\lambda\ge0$, feasibility of
$$
n_-\bigl(\operatorname{Re}F(\omega)+\lambda\operatorname{Im}F(\omega)\bigr)\ge k
$$
is equivalent to a strict scalar quadratic inequality at a clamped minimizer, with $a=a_k$. Theorems Q2–Q3 include equality exclusion, repeated endpoint eigenvalues, and finite realizing systems. Pointwise sharpness permits the realizing system to depend on the selected frequency; it does not assert simultaneous saturation of the envelope by one broadband design.

**The complete bandwidth-vector closure without a contrast cap.** For any prescribed $\Lambda>0$, over all finite internal dimensions and all stiffness scales and contrasts,
$$
\overline{\{(T_1,\ldots,T_d)\}}
=\left\{t_1\ge\cdots\ge t_d\ge0:
\sum_{j=r+1}^d t_j\le\sum_{i=r+1}^d\log a_i
\quad(0\le r< d)\right\}.
\tag{1.2}
$$
Theorem V1 characterizes all components together, rather than only their sum or one selected component. Every approximating system has the exact endpoint $A$, strictly positive stiffness and damping, and the prescribed floor. No finite strictly damped system attains a positive single-index capacity. The realization may require increasing dimension, stiffness contrast, and coupling damping.

**An exact pointwise finite-layer power optimum.** Fix a scalar endpoint $a$, a stiffness interval $[m,M]$, the floor $\Lambda$, an observation frequency $\omega$, and thickness $\ell$ in the layer model of Section 8. Theorems S1–S3 characterize the full scalar resolvent closure $\mathcal R_\omega$ by explicit disks and half-planes. With $\Omega=\omega^2$, $X=\omega\ell/c_\infty$, and the layer denominator $D_X$ defined in (S4.2),
$$
\inf\mathscr T
=\left[\max_{h\in\mathcal R_\omega}
\left|D_X\bigl(a+(a-1)\Omega h\bigr)\right|^2\right]^{-1}>0.
\tag{1.3}
$$
The infimum is approached with at most three real internal coordinates, or two when $m=M$. The compact optimization reduces to finitely many boundary-arc or line-segment maximizations. The result allows no upper bound on $\|C\|$; a boundary optimizer need not be attained at finite damping. All parameters and the observation frequency remain fixed, so this is an actual pointwise power optimum and not a simultaneous broadband saturation theorem.

The fixed-contrast extinction boundary and the fixed-interval pointwise test do not determine the full integrated bandwidth region under a fixed finite stiffness constraint. Equation (1.2) concerns a larger resource class.

### 1.2 Notation and claim map

| Symbol | Meaning |
|---|---|
| $d,N$ | Host and internal coordinate dimensions |
| $K,C,V$ | Mass-normalized internal stiffness, viscous damping, and real host coupling |
| $A=I+V^TV$, $a_i$, $b_i=\log a_i$ | Exact static endpoint, descending eigenvalues, and logarithmic endpoint budgets |
| $F(\omega)$, $R=\operatorname{Herm}F$, $J=\operatorname{Im}F$ | Frequency response and its Hermitian real and imaginary parts |
| $Q=K-\omega^2I-i\omega C$, $H=I+\omega^2Q^{-1}$ | Internal pencil and response, with $F=I+V^THV$ |
| $n_-(B)$ | Number of strictly negative eigenvalues of a Hermitian matrix $B$ |
| $E_k(F)$, $T_k(F)$ | Negative-index set and its $d\omega/\omega$ measure |
| $\Lambda,\kappa,m,M$ | Matrix damping floor, stiffness condition-number cap, and absolute stiffness bounds |
| $\eta(K,C)$ | Complex-vector Rayleigh damping coefficient in (C30) |
| $\lambda,n_\lambda(F)$ | Nonnegative phase-sector slope and the corresponding Hermitian-pencil negative index |
| $\ell,c_\infty,\mathscr T$ | Layer thickness, exterior wave speed, and power transmission in Section 8 |
| $\Omega=\omega^2$, $a$, $z$ | Squared observation frequency, scalar endpoint, and real unit port in Section 8.4 |
| $\mathcal A_\omega,\mathcal R_\omega,\mathcal F_\omega$ | Actual scalar resolvent values, their compact closure, and the corresponding constitutive-response closure |
| $X=\omega\ell/c_\infty$, $D_X(F)$ | Dimensionless layer thickness and entire transmission denominator |
| $d_-=m-\Omega,\ d_+=M-\Omega$ | Local stiffness offsets in the planar description S3 |

For any complex matrix $B$, $\operatorname{Herm}B=(B+B^*)/2$ and $\operatorname{Im}B=(B-B^*)/(2i)$. The responses here are complex symmetric, so these are their entrywise real and imaginary parts. The symbol $\succeq$ denotes Loewner order. All logarithms are natural.

| Claim | Conclusion | Class and essential limitation |
|---|---|---|
| C1–C2 | Passivity, exact continuous-phase budget, uniform negative-set support | All finite positive $K,C$; no commutation assumption |
| C3–C4 | Two-coordinate compression and exact-endpoint density, including global symmetric-difference convergence | Any fixed finite independent target; at most twice its coordinates |
| C6 | Sharp stiffness cost for a projected relative damping | A constraint projection, not every transfer-equivalent realization |
| C8–C9 | Resolvent envelope and exact extinction/nonempty-band classification | All finite coupled systems under the stated floor and contrast cap |
| Q1–Q3 | Pointwise sharp envelope and exact phase-index feasibility | Fixed absolute stiffness interval and selected frequency |
| V1–V6 | Full bandwidth-vector closure and every single-index capacity | Internal dimension and stiffness contrast unrestricted |
| V7 | Sharp factor-two dimension overhead | Flat targets realized by constraint compression |
| P1–P2 | Finite-layer transmission bound and negative-margin certificate | Scalar homogeneous layer with the same positive modulus and exterior media |
| P3–P4 | Scale obstruction and divergent all-frequency power-threshold objective | The specified viscous constitutive continuum model |
| S1–S3 | Complete scalar-response closure, explicit planar geometry, and approximation with at most three coordinates | Fixed frequency, endpoint, stiffness interval, and floor; no damping-norm cap |
| S4–S5 | Exact positive pointwise power infimum and finite boundary optimization | Fixed thickness in the declared scalar layer; closure optimum, not a broadband design |

The label groups identify mathematical claims; equation labels within each group are separate. All proofs needed for the stated results appear below.

## 2. Mechanical model and observables

Let $u\in\mathbb R^d$, $q\in\mathbb R^N$, let $V\in\mathbb R^{N\times d}$, and let $K,C$ be real symmetric positive-definite $N\times N$ matrices. Set

$$
\mathcal T=\tfrac12(\|\dot u\|^2+\|\dot q\|^2),\qquad
\mathcal V=\tfrac12(q-Vu)^TK(q-Vu),\qquad
\mathcal R=\tfrac12(\dot q-V\dot u)^TC(\dot q-V\dot u).
\tag{C1}
$$

Both the internal stiffness and the viscous dissipation are positive. The host can have translational zero modes; internal relative displacements have strictly positive stiffness. No commutativity of $K$ and $C$ is imposed. For a complex Laplace variable $s$, elimination of $q$ gives

$$
\mathcal F(s)
=I+V^T(K+sC)(s^2I+K+sC)^{-1}V
=A-s^2V^T(s^2I+K+sC)^{-1}V,\qquad A=I+V^TV.
\tag{C2}
$$

Indeed the internal equation is
$(s^2I+K+sC)q=(K+sC)Vu$. Substituting it in the host equation gives the effective mass in (C2). The factors $K+sC$ and $s^2I+K+sC$ commute because they differ by a scalar matrix; no separate commutation of $K$ and $C$ is used.

Under the $e^{-i\omega t}$ convention,

$$
F(\omega)=\mathcal F(-i\omega)
=A+\omega^2V^TQ(\omega)^{-1}V,\qquad
Q(\omega)=K-\omega^2I-i\omega C.
\tag{C3}
$$

The endpoint matrices are exactly $F(0)=A$ and $F(\infty)=I$.
Write $R(\omega)=\operatorname{Herm}F(\omega)$, and define the strict-negative-index observables

$$
E_k(F)=\{\omega>0:n_-(R(\omega))\ge k\},\qquad
T_k(F)=\int_{E_k(F)}d\log\omega.
\tag{C4}
$$

Fix any $\Lambda>0$. The coupled class considered here satisfies

$$
C\succeq\Lambda K^{1/2}.
\tag{C5}
$$

This is a precise Loewner inequality in internal mass-normalized coordinates. For a scalar oscillator, the relative parameter is the viscous coefficient divided by the square root of stiffness; it is twice the usual isolated-oscillator damping ratio. When $K$ and $C$ commute, it reduces to a lower bound $\Lambda$ on the relative damping of every independent mode. When they do not commute, it is not a lower bound on the damping ratios of the complex eigenmodes of the quadratic pencil. The distinction is essential.

All matrices used below are finite and strictly positive definite. An unbounded parameter is used only to construct approximating sequences of admissible finite models. No infinite damper is an admissible model or an asserted attained maximizer.

The admissible class is exactly the finite-dimensional energy and Rayleigh-dissipation model (C1), with arbitrary real $V$ and positive-definite $K,C$. Positive quadratic forms provide an abstract passive mechanical realization in generalized coordinates. No restriction on a spatial spring graph, locality, manufacturable geometry, or homogenization scale is imposed, and no theorem below supplies such a spatial construction. A general Rayleigh dissipation function is also distinct from the special proportional relation $C=\alpha K+\beta I$.

For a nonidentity internal mass matrix $M_0\succ0$, the coordinate convention is essential. Define
$$
\widetilde K=M_0^{-1/2}KM_0^{-1/2},\qquad
\widetilde C=M_0^{-1/2}CM_0^{-1/2}.
$$
All stated constraints apply to these normalized matrices. In physical coordinates the floor is
$$
C\succeq\Lambda M_0^{1/2}
\sqrt{M_0^{-1/2}KM_0^{-1/2}}\,M_0^{1/2}.
\tag{2.1}
$$
Stiffness intervals and condition numbers refer to $\widetilde K$, equivalently to the generalized $(K,M_0)$ spectrum. The invariant Rayleigh quotient is $z^*Cz/\sqrt{(z^*Kz)(z^*M_0z)}$. Using a raw-coordinate square-root constraint without this normalization would describe a different class.

## 3. Passivity, the phase budget, and global frequency support

### Proposition C1. Positive-real realization and exact phase budget

For every model (C1), $\operatorname{Herm}(s\mathcal F(s))\succ0$ for $\operatorname{Re}s>0$. The denominator and $\det\mathcal F$ have no poles or zeros on the imaginary axis, except that the notation at zero is interpreted by continuity; both are regular there. On the active host space $\mathcal E=(\ker V)^\perp$, define the continuous total phase $\Phi$ as below. Then

$$
\int_0^\infty \Phi(\omega)\,d\log\omega
=\frac\pi2\log\det A.
\tag{C6}
$$

If $A\ne I$, every finite model satisfies

$$
\sum_{j=1}^d T_j(F)<\log\det A,\qquad
T_k(F)<\frac{\log\det A}{k}.
\tag{C7}
$$

#### Proof

Write $T(s)=K+sC$. For $\operatorname{Re}s>0$, $T(s)$ is invertible because its Hermitian part is $K+(\operatorname{Re}s)C\succ0$. The denominator is also invertible: the Hermitian part of

$$
s^{-1}(s^2I+sC+K)=sI+C+s^{-1}K
$$

is positive definite. Define

$$
H(s)=sT(s)(s^2I+T(s))^{-1}
=\bigl(s^{-1}I+sT(s)^{-1}\bigr)^{-1}.
\tag{C8}
$$

The exact congruence identity

$$
\operatorname{Herm}\bigl(sT(s)^{-1}\bigr)
=T(s)^{-*}\bigl((\operatorname{Re}s)K+|s|^2C\bigr)T(s)^{-1}\succ0
\tag{C9}
$$

and $\operatorname{Re}(1/s)>0$ show that the inverse in (C8) has strictly positive Hermitian part. Hence

$$
\operatorname{Herm}(s\mathcal F(s))
=(\operatorname{Re}s)I+V^T\operatorname{Herm}H(s)V\succ0.
$$

In particular $\mathcal F(s)$ is nonsingular in the open right half-plane.

For $\omega>0$, $Q(\omega)$ is nonsingular since its imaginary part is $-\omega C\prec0$. Its inverse obeys

$$
\operatorname{Im}Q(\omega)^{-1}
=\omega Q(\omega)^{-*}C Q(\omega)^{-1}.
$$

Therefore

$$
J(\omega):=\operatorname{Im}F(\omega)
=\omega^3V^TQ(\omega)^{-*}C Q(\omega)^{-1}V
\tag{C10}
$$

is strictly positive on $\mathcal E$, with kernel exactly $\ker V$. The inactive host space carries the identity response. Thus $F(\omega)$ is nonsingular at every $\omega>0$. Conjugation covers the opposite imaginary half-axis; $\mathcal F(0)=A\succ0$.

The right half-plane is simply connected, so take the analytic logarithm
$L(s)=\log\det\mathcal F(s)$ that is real on the positive real axis. This reality follows because $K+sC\succ0$ for real $s>0$, and
$(K+sC)(s^2I+K+sC)^{-1}\succ0$.
The expansions are

$$
L(0)=\log\det A,\quad L(s)=\log\det A+O(s^2)\ (s\to0),\quad
L(s)=O(s^{-1})\ (s\to\infty)
$$

uniformly in the closed right half-plane for each fixed finite model. Integrate $L(s)/s$ around the first-quadrant annulus. The positive-real-axis contribution is real; the outer arc vanishes, and the clockwise inner arc tends to $-i\pi\log\det A/2$. Taking imaginary parts gives

$$
-\int_0^\infty\operatorname{Im}L(i\omega)\,d\log\omega
=\frac\pi2\log\det A.
$$

On $\mathcal E$, diagonalize the real symmetric matrix
$J^{-1/2}RJ^{-1/2}$, with eigenvalues $\mu_1,\ldots,\mu_q$, $q=\operatorname{rank}V$. Define

$$
\phi_j=\operatorname{Arg}(\mu_j+i)\in(0,\pi),\qquad
\Phi=\sum_{j=1}^q\phi_j.
$$

This continuous total argument tends to zero as $\omega\downarrow0$, so it is the branch $-\operatorname{Im}L(i\omega)$. Each negative eigenvalue contributes more than $\pi/2$, and each remaining active eigenvalue contributes a positive angle. Thus
$n_-(R)<(2/\pi)\Phi$ when $q>0$. Integration proves (C7); a strictly positive continuous phase deficit on some compact interval makes the inequality strict. This is a minimum-phase contour sum rule of the established passive-function type [R1,R2], with noncommuting $K,C$ justified explicitly here. $\square$

### Proposition C2. Uniform frequency support independent of damping magnitude

Let $m=\lambda_{\min}(K)$, $M=\lambda_{\max}(K)$, and $\alpha=\|A\|$. For every $C\succ0$,

$$
E_k(F)\subseteq[\sqrt m,\sqrt{\alpha M}].
\tag{C11}
$$

Consequently increasing a coupling damper with $K,V$ fixed cannot make negative-inertia measure escape to zero or infinite frequency.

#### Proof

If $\omega^2\le m$, then $K-\omega^2I\succeq0$ and

$$
\operatorname{Herm}Q^{-1}
=Q^{-*}(K-\omega^2I)Q^{-1}\succeq0.
$$

Equation (C3) gives $R\succeq A\succ0$. If $\omega^2>M$, write
$D=\omega^2I-K\succ0$ and $Z=\omega D^{-1/2}CD^{-1/2}$. Then

$$
\operatorname{Herm}Q^{-1}
=-D^{-1/2}(I+Z^2)^{-1}D^{-1/2}
\succeq-D^{-1}.
$$

It follows that

$$
R\succeq A-\omega^2V^TD^{-1}V
=I-V^TK(\omega^2I-K)^{-1}V
\succeq\left(1-\frac{(\alpha-1)M}{\omega^2-M}\right)I.
$$

This is positive for $\omega^2>\alpha M$. Endpoints in (C11) are harmless. $\square$

## 4. Finite synthesis under an arbitrary matrix damping floor

### Proposition C3. Exact projected parameters and finite positive approximation

Fix a scalar target resonance $p>0$, a target relative damping $\varepsilon>0$, and a prescribed floor $\Lambda>\varepsilon$. Put

$$
r=\frac{\varepsilon}{\Lambda},\qquad
\ell=\frac{1-\sqrt{1-r^2}}r,\qquad
h=\frac{1+\sqrt{1-r^2}}r,\qquad S=\ell+h=\frac2r.
\tag{C12}
$$

Then $0<\ell<1< h$, $\ell h=1$. Define the orthonormal vectors

$$
z=\begin{pmatrix}\sqrt{h/S}\\ \sqrt{\ell/S}\end{pmatrix},
\qquad
w=\begin{pmatrix}-\sqrt{\ell/S}\\ \sqrt{h/S}\end{pmatrix}
\tag{C13}
$$

and, for every finite $t>0$, define

$$
K=p\begin{pmatrix}\ell^2&0\\0&h^2\end{pmatrix},\qquad
C_t=\Lambda K^{1/2}+tww^T.
\tag{C14}
$$

Both $K$ and $C_t$ are strictly positive definite, and $C_t\succeq\Lambda K^{1/2}$. The projected parameters are exactly

$$
z^TKz=p,\qquad z^TC_tz=\varepsilon\sqrt p,\qquad \|z\|=1.
\tag{C15}
$$

For the scalar response

$$
g_t(\omega)=1+\omega^2z^T(K-\omega^2I-i\omega C_t)^{-1}z,
$$

one has, uniformly on every compact subset of $(0,\infty)$,

$$
g_t(\omega)\longrightarrow
\frac{p-i\varepsilon\sqrt p\,\omega}
     {p-\omega^2-i\varepsilon\sqrt p\,\omega}
\qquad (t\to\infty).
\tag{C16}
$$

The convergence rate is $O(t^{-1})$ for fixed target parameters and a fixed compact frequency interval.

#### Proof and explicit constants

The identities in (C15) follow from

$$
\frac{h\ell^2+\ell h^2}{S}=1,\qquad
\Lambda\frac{h\ell+\ell h}{S}=\frac{2\Lambda}{S}=\varepsilon,
$$

and $z^Tw=0$.
In the orthonormal basis $(z,w)$, the matrix $Q_t$ has entries

$$
Q_t'=
\begin{pmatrix}a(\omega)&b(\omega)\\ b(\omega)&d_t(\omega)\end{pmatrix},
\tag{C17}
$$

where

$$
\begin{aligned}
a(\omega)&=p-\omega^2-i\omega\varepsilon\sqrt p,\\
b(\omega)&=(h-\ell)\left(p-i\omega\Lambda\sqrt p/S\right),\\
d_t(\omega)&=p(S^2-3)-\omega^2
-i\omega\left(\Lambda\sqrt p(S-2/S)+t\right).
\end{aligned}
\tag{C18}
$$

For $\omega\in[\omega_-,\omega_+]$ with $0<\omega_-<\omega_+<\infty$,
let $m_a=\min|a(\omega)|>0$ and $B=\max|b(\omega)|<\infty$. Since
$|d_t(\omega)|\ge\omega_-t$, the Schur complement gives

$$
z^TQ_t^{-1}z=\left(a-\frac{b^2}{d_t}\right)^{-1}.
\tag{C19}
$$

If $t\ge2B^2/(\omega_-m_a)$, then

$$
\sup_{\omega\in[\omega_-,\omega_+]}
\left|\left(a-\frac{b^2}{d_t}\right)^{-1}-a^{-1}\right|
\le \frac{2B^2}{\omega_-m_a^2t}.
\tag{C20}
$$

Multiplication by $\omega_+^2$ proves (C16), including its stated rate. This is an explicit two-coordinate application of the established high-loss projection mechanism [R3, Proposition 21 in the cited preprint], with a nonzero positive baseline dissipation retained. $\square$

If $\varepsilon\ge\Lambda$, the target itself is a one-coordinate admissible block, $K=p$, $C=\varepsilon\sqrt p$. A dormant second coordinate may be added if a uniform dimension convention is desired, but is unnecessary.

### Theorem C4. Fixed-endpoint density with at most a factor-two coordinate cost

Let

$$
F_*(\omega)
=I+\sum_{j=1}^M
\frac{p_j-i\varepsilon_j\sqrt{p_j}\,\omega}
     {p_j-\omega^2-i\varepsilon_j\sqrt{p_j}\,\omega}
v_jv_j^T
\tag{C21}
$$

be any finite independent-mode response with $p_j,\varepsilon_j>0$ and $v_j\in\mathbb R^d$. Fix any $\Lambda>0$. There is a sequence of finite coupled models $F_t$, each with at most $2M$ internal coordinates, such that

1. $K_t,C_t\succ0$ and $C_t\succeq\Lambda K_t^{1/2}$;
2. both endpoint matrices agree with those of $F_*$ exactly;
3. $F_t\to F_*$ uniformly on compact subsets of $(0,\infty)$;
4. for every $k=1,\ldots,d$,

$$
\int_0^\infty
\left|\mathbf1_{E_k(F_t)}-\mathbf1_{E_k(F_*)}\right|d\log\omega
\longrightarrow0,
\quad\text{and hence }T_k(F_t)\to T_k(F_*).
\tag{C22}
$$

#### Proof

For every $j$ with $\varepsilon_j<\Lambda$, use the two-coordinate block in Proposition C3, with host coupling $V_j=z_jv_j^T$. For the other targets, use their single-coordinate blocks. Take their orthogonal direct sum internally and stack the host-coupling matrices. The total stiffness $K$ is fixed along the sequence. The resulting $C_t$ is block diagonal and satisfies the floor; functional calculus makes $\sqrt K$ block diagonal too.

Since $V_j^TV_j=v_jv_j^T$, the endpoint is exactly
$A=I+\sum_jv_jv_j^T$ for every $t$. Each block contributes
$g_{j,t}v_jv_j^T$, proving compact uniform convergence by finite summation.

Proposition C2 places all negative sets in a common finite interval bounded away from zero, independent of $t$. The target has the same property within that interval: every $p_j=z_j^TK_jz_j$ lies between the smallest and largest eigenvalues of the assembled $K$, while its coupling endpoint is the same $A$.

The matrix $R_*(\omega)=\operatorname{Herm}F_*(\omega)$ has rational entries with real coefficients in $\omega$ and no real poles. Its determinant is a nonzero rational function since it tends to $\det A>0$ at zero. Its positive threshold zeros are therefore finite. At every other frequency, compact uniform convergence and continuity of eigenvalues preserve the negative index for all sufficiently large $t$. Bounded convergence on the common finite logarithmic interval proves (C22). This argument explicitly excludes loss of sign-measure through frequencies escaping to zero or infinity. $\square$

### 4.1 Sharp stiffness-contrast cost for the projection

### Proposition C6. Exact projection cost

Let $K\succ0$, let $\kappa=\lambda_{\max}(K)/\lambda_{\min}(K)\ge1$, and suppose $C\succeq\Lambda K^{1/2}$. For every complex unit vector $z\in\mathbb C^N$,

$$
\frac{z^*Cz}{\sqrt{z^*Kz}}
\ge \Lambda\,\frac{2\kappa^{1/4}}{\sqrt\kappa+1}.
\tag{C24}
$$

The constant is sharp. Accordingly, if a one-dimensional constrained projection has stiffness $p=z^*Kz$ and damping $\varepsilon\sqrt p=z^*Cz$, with $0<\varepsilon<\Lambda$, then necessarily

$$
\boxed{\kappa\ge
\left(\frac{\Lambda}{\varepsilon}
+\sqrt{\frac{\Lambda^2}{\varepsilon^2}-1}\right)^4.}
\tag{C25}
$$

The two-coordinate construction (C12)–(C15) achieves equality for every finite $t>0$.

#### Proof

Put $D=K^{1/2}$, with spectral endpoints $m,M>0$. For a unit $z$, write
$\mu=z^*Dz$, $\nu=z^*D^2z$. The scalar polynomial
$(x-m)(M-x)\ge0$ on the spectrum gives
$\nu\le(m+M)\mu-mM$. Therefore

$$
\frac{\nu}{\mu^2}
\le\frac{m+M}{\mu}-\frac{mM}{\mu^2}
\le\frac{(m+M)^2}{4mM},
$$

where the last maximum occurs at $\mu=2mM/(m+M)$.
The damping floor gives $z^*Cz\ge\Lambda\mu$; rearranging proves (C24).
The inequality is the familiar sharp Kantorovich-type reverse quadratic-mean estimate, a classical operator inequality [R5].

Equality occurs when $D$ has only the endpoint eigenvalues $m,M$ on the support of $z$, with squared weights $M/(m+M)$ and $m/(m+M)$, and when $(C-\Lambda D)z=0$. Those are precisely the weights and damping kernel in (C13)–(C14).

Writing $x=\kappa^{1/4}\ge1$, inequality
$\varepsilon/\Lambda\ge2x/(x^2+1)$ is equivalent to
$x\ge\Lambda/\varepsilon+\sqrt{(\Lambda/\varepsilon)^2-1}$, proving (C25). $\square$

The lower bound (C25) is for the specified constraint-projection realization mechanism. It is not asserted as a lower bound for every possible approximate transfer-function realization. The synthesis also uses an unbounded coupling damper as accuracy tends to zero. Thus the result quantifies a resource cost of this mechanism, without a claim of low manufacturing cost.

## 5. The exact damping-versus-contrast extinction boundary

The bandwidth closure in Section 7 permits unbounded stiffness contrast. The next result identifies exactly which contrast-dependent condition restores extinction in the entire finite coupled class. It is not restricted to the particular projected construction.

For $K,C\succ0$, define the energy Rayleigh damping coefficient

$$
\eta(K,C)=\inf_{\substack{z\in\mathbb C^N\\\|z\|=1}}
\frac{z^*Cz}{\sqrt{z^*Kz}}.
\tag{C30}
$$

The parameter (C30) is established damping theory: it is the quantity $\mu$ in [R4, Eq. (9) of the cited preprint], under $A_0=K$ and $D=C$. Its definition is not a new contribution. This definition uses complex vectors. All quotients are positive real numbers. The complex domain is required by the resolvent proof and is covered by the spectral Kantorovich estimate; it must not silently be replaced by an unproved real-vector reduction.

### Proposition C8. A sharp compression-stable scalar envelope

If $\eta(K,C)\ge\delta$ with $0<\delta<1$, then for every $\omega>0$,

$$
\operatorname{Herm}\left[I+\omega^2
(K-\omega^2I-i\omega C)^{-1}\right]\succeq-c_\delta I,
\qquad
c_\delta=\frac{(1-\delta)^2}{\delta(2-\delta)}.
\tag{C31}
$$

If $\eta(K,C)\ge1$, the left side is positive semidefinite.
Consequently every host response satisfies

$$
R(\omega)\succeq I-c_\delta(A-I)
\tag{C32}
$$

in the first case, and $R(\omega)\succeq I$ in the second.

#### Proof

Write $Q=K-\omega^2I-i\omega C$ and $H=I+\omega^2Q^{-1}$.
For any nonzero $z\in\mathbb C^N$, put

$$
p=\frac{z^*Kz}{\|z\|^2}>0,\qquad
\gamma=\frac{z^*Cz}{\|z\|^2}>0.
$$

The hypothesis gives $\gamma^2\ge\delta^2p$.
Cauchy–Schwarz yields

$$
\|Qz\|^2\ge
\frac{|z^*Qz|^2}{\|z\|^2}
=\|z\|^2\bigl((p-\omega^2)^2+\omega^2\gamma^2\bigr).
\tag{C33}
$$

For $x=Qz$, the exact congruence identity is

$$
x^*\bigl(\operatorname{Herm}H+c_\delta I\bigr)x
=(1+c_\delta)\|Qz\|^2+\omega^2z^*(K-\omega^2I)z.
$$

Using (C33), $\gamma^2\ge\delta^2p$, and
$1+c_\delta=1/[\delta(2-\delta)]$, the right side is at least

$$
\frac{\|z\|^2}{\delta(2-\delta)}
\bigl[p-(1-\delta)\omega^2\bigr]^2\ge0.
\tag{C34}
$$

Every $x$ is of the form $Qz$, so (C31) follows. If
$\gamma^2\ge p$, take $c=0$ in the same argument: the lower bound becomes
$\|z\|^2[p^2+\omega^2(\gamma^2-p)]\ge0$.
Finally $F=I+V^THV$, so congruence gives (C32). $\square$

For use in the sharpness argument, the real scalar kernel is
$$
q_\delta(y)=\operatorname{Re}\frac{1-i\delta\sqrt y}{1-y-i\delta\sqrt y}
=\frac{1+(\delta^2-1)y}{(1-y)^2+\delta^2y}.
\tag{5.1}
$$
For $0<\delta<1$, direct subtraction yields
$$
q_\delta(y)+c_\delta
=\frac{[(1-\delta)y-1]^2}
{\delta(2-\delta)[(1-y)^2+\delta^2y]}.
\tag{5.2}
$$
Hence its minimum is $-c_\delta$, at $y=(1-\delta)^{-1}$. For $\delta\ge1$, the scalar real kernel is positive.

### Theorem C9. Exact universal nonempty-band/zero-band classification

Fix $A\succeq I_d$, with eigenvalues $a_1\ge\cdots\ge a_d\ge1$.
Fix a stiffness condition-number cap $\kappa\ge1$ and a matrix damping floor $\Lambda>0$. Let the admissible finite class have exact endpoint $A$ and satisfy

$$
\operatorname{cond}K\le\kappa,\qquad C\succeq\Lambda K^{1/2}.
$$

Put

$$
g_\kappa=\frac{2\kappa^{1/4}}{\sqrt\kappa+1},\qquad
\delta_{\mathrm{eff}}=\Lambda g_\kappa.
\tag{C35}
$$

Then, for every $1\le k\le d$,

$$
\boxed{
\begin{array}{ll}
T_k=0\ \text{for every admissible model},
&\delta_{\mathrm{eff}}\ge1-a_k^{-1/2},\\[2mm]
T_k>0\ \text{for some admissible finite model},
&\delta_{\mathrm{eff}}<1-a_k^{-1/2}.
\end{array}}
\tag{C36}
$$

The classification includes equality, inactive host directions, every finite internal dimension, and noncommuting damping.
For $0<\delta_{\mathrm{eff}}<1$, the envelope constant
$-c_{\delta_{\mathrm{eff}}}$ in (C31), based only on this floor and contrast cap, is sharp as an infimum over admissible systems at any prescribed positive frequency.

#### Proof of universal extinction

The proof of Proposition C6 applies unchanged to complex unit vectors because it uses only the real spectral probability weights $|z_j|^2$ in an orthonormal eigenbasis of $K^{1/2}$. Moreover $g_\kappa$ is decreasing for $\kappa\ge1$. Therefore every admissible model has
$\eta(K,C)\ge\Lambda g_\kappa=\delta_{\mathrm{eff}}$.

If $\delta_{\mathrm{eff}}\ge1$, Proposition C8 gives $R\succeq I$.
Otherwise,

$$
R\succeq I-c_{\delta_{\mathrm{eff}}}(A-I).
$$

When $a_k>1$, the condition
$\delta_{\mathrm{eff}}\ge1-a_k^{-1/2}$ is exactly
$c_{\delta_{\mathrm{eff}}}(a_k-1)\le1$.
The comparison matrix then has at most $k-1$ strictly negative eigenvalues. The same is true for $R$, by monotonicity of ordered Hermitian eigenvalues. If $a_k=1$, there are fewer than $k$ active host directions, so $T_k=0$ directly.

#### Proof of the positive-band converse

Suppose $\delta_{\mathrm{eff}}<1-a_k^{-1/2}$. Thus $a_k>1$ and
$\delta_{\mathrm{eff}}<1$.
If $\kappa=1$, use a single common resonance $p>0$ on every active host eigendirection with relative damping $\Lambda=\delta_{\mathrm{eff}}$. The scalar kernel reaches $-c_{\delta_{\mathrm{eff}}}$ at
$\omega^2=p/(1-\delta_{\mathrm{eff}})$, so the top $k$ host eigenvalues are strictly negative there and on a neighborhood.

If $\kappa>1$, put
$\ell=\kappa^{-1/4}$, $h=\kappa^{1/4}$, $S=\ell+h$, and use (C13)–(C14) with the prescribed $\Lambda$. Its effective damping is exactly
$2\Lambda/S=\Lambda g_\kappa=\delta_{\mathrm{eff}}$, and its stiffness condition number is exactly $\kappa$. For each active eigendirection $e_i$ of $A$, use one copy of this same $2\times2$ stiffness/damping block with host coupling
$\sqrt{a_i-1}\,z e_i^T$. All blocks use the same $p$, so their direct sum still has condition number exactly $\kappa$. The endpoint is exactly $A$.

As $t\to\infty$, the real part of the host response in direction $e_i$ converges to

$$
1+(a_i-1)q_{\delta_{\mathrm{eff}}}(\omega^2/p).
$$

At the common scalar minimizing frequency, the first $k$ values are strictly negative, because
$c_{\delta_{\mathrm{eff}}}(a_k-1)>1$.
For all sufficiently large finite $t$, the first $k$ values remain strictly negative there. Continuity in $\omega$ gives an open frequency interval, and therefore $T_k>0$.

For sharpness of the internal envelope at an arbitrary prescribed $\omega_0>0$, choose
$p=(1-\delta_{\mathrm{eff}})\omega_0^2$.
The same two-coordinate construction approaches the scalar minimum at $\omega_0$. No matrix inequality with a strictly larger lower-envelope constant can hold on the whole class. $\square$

### Exact rational finite counterexample to monotonic sign suppression by added damping

Take one host direction with $A=4$, and use

$$
K=\begin{pmatrix}1/16&0\\0&16\end{pmatrix},\qquad
D=K^{1/2}=\begin{pmatrix}1/4&0\\0&4\end{pmatrix},
$$

$$
z=\frac1{\sqrt{17}}\binom41,\qquad
w=\frac1{\sqrt{17}}\binom{-1}4,\qquad
V=\sqrt3\,z,\qquad C_t=D+tww^T.
\tag{C37}
$$

Thus $\Lambda=1$, $\kappa=256$, $\delta_{\mathrm{eff}}=8/17<1/2=\delta_c(4)$, and all finite $C_t$ are positive definite with $C_t\succeq D$. At $t=0$, the model has independent relative damping one; every scalar real kernel is positive, so $R_0(\omega)>1$ at every frequency.

At the finite value $t=1000$ and rational frequency $\omega=7/5$, direct rational arithmetic gives

$$
\operatorname{Re}F_{1000}(7/5)
=-\frac{9304148944852991}{78782431469677009}<0.
\tag{C38}
$$

The endpoint remains exactly four, and $C_{1000}-C_0=1000ww^T\succeq0$.
Thus positive semidefinite addition of damping can create an open negative-inertia band in this positive-energy model, even while preserving a matrix floor which, in the commuting subclass at this endpoint, forbids all negative response. The determinant and all arithmetic in (C38) are finite; no limiting argument is needed for this particular counterexample.

This example does not say that increasing damping always increases negative bandwidth, nor does it compare actual complex-modal damping ratios. It shows that Loewner ordering of the damping matrices alone does not order the sign of the effective inertial response.

## 6. Frequency-resolved envelope and exact phase-sector feasibility

### Theorem Q1. A global sharp pointwise matrix envelope

Fix $0< m\le M<\infty$, $\Lambda>0$, and $\omega>0$. Consider every finite pair of real symmetric matrices with

$$
mI\preceq K\preceq MI,\qquad C\succeq\Lambda\sqrt K,
$$

and put $Q=K-\omega^2I-i\omega C$, $H=I+\omega^2Q^{-1}$. Define

$$
L(p)=\frac{p+\sqrt{mM}}{\sqrt m+\sqrt M},\qquad
g(p)=\Lambda L(p),\qquad m\le p\le M.
\tag{Q1}
$$

The scalar function $L$ is the straight chord through the two spectral endpoint values of the square root. It obeys $\sqrt K\succeq L(K)$, by spectral calculus. This is the concave square-root instance of the classical secant, or Edmundson–Madansky, bound, with the classical two-endpoint extremizer [R6]; neither the chord nor its weights is a new optimization principle. If $m=M$, the only allowed value is $p=m$ and $L(m)=\sqrt m$.

Define

$$
h_*(\omega)=
\begin{cases}
1,&\omega^2\le m,\\[1mm]
\displaystyle\min_{m\le p\le\min(M,\omega^2)}
\left[1+\frac{\omega^2(p-\omega^2)}
{(p-\omega^2)^2+\omega^2g(p)^2}\right],&\omega^2>m.
\end{cases}
\tag{Q2}
$$

Then

$$
\boxed{\operatorname{Herm}H\succeq h_*(\omega)I.}
\tag{Q3}
$$

The constant is the exact infimum over all permitted finite dimensions and matrices. For $\omega^2>m$ it is strictly below one, and is approached by systems with at most two internal coordinates. For $\omega^2\le m$, it is approached by increasing an isotropic damper. A minimizing endpoint $p=m$ or $p=M$ can be realized directly by a single scalar coordinate whenever that endpoint supplies the minimum.

For a host endpoint $A=I+V^TV$, (Q3) yields

$$
\boxed{R(\omega)\succeq I+h_*(\omega)(A-I).}
\tag{Q4}
$$

The entire matrix lower bound is sharp in the sense of a simultaneous limiting realization: for any fixed $A$ and the prescribed frequency, finite admissible systems with the exact same endpoint can approach the right-hand matrix. This is pointwise sharpness at the selected frequency, not one model attaining the envelope at every frequency simultaneously.

#### Proof of the universal bound

For arbitrary $x\ne0$ write $x=Qz$ and put

$$
p=\frac{z^*Kz}{\|z\|^2}\in[m,M],\qquad
\gamma=\frac{z^*Cz}{\|z\|^2}\ge g(p).
$$

The inequality for $\gamma$ follows from the chord inequality, including for complex vectors. The exact Rayleigh identity and Cauchy--Schwarz estimate are

$$
\frac{x^*\operatorname{Herm}Hx}{\|x\|^2}
=1+\frac{\omega^2(p-\omega^2)\|z\|^2}{\|Qz\|^2},\qquad
\|Qz\|^2\ge\|z\|^2[(p-\omega^2)^2+\omega^2\gamma^2].
\tag{Q5}
$$

If $p\ge\omega^2$, the Rayleigh quotient is at least one. If $p<\omega^2$, its numerator correction is negative, so increasing the denominator makes the quotient *larger*. Thus (Q5) and $\gamma\ge g(p)$ give the scalar lower bound inside (Q2). When $\omega^2>m$, the value at $p=m$ is strictly below one. Taking the minimum proves (Q3) in all cases. Congruence by $V$ proves (Q4).

#### Sharp two-coordinate construction

Suppose first $m< M$ and let $p\in[m,M]$. Set

$$
K=\begin{pmatrix}m&0\\0&M\end{pmatrix},\quad
z=\begin{pmatrix}\sqrt{(M-p)/(M-m)}\\\sqrt{(p-m)/(M-m)}\end{pmatrix},\quad
w=\begin{pmatrix}-z_2\\z_1\end{pmatrix},\quad
C_t=\Lambda\sqrt K+tww^T.
\tag{Q6}
$$

Then $\|z\|=1$, $z^TKz=p$ and

$$
z^TC_tz=\Lambda\left[\frac{M-p}{M-m}\sqrt m+
\frac{p-m}{M-m}\sqrt M\right]=g(p).
$$

In the orthonormal basis $(z,w)$, the upper-left pencil entry is $a=p-\omega^2-i\omega g(p)$; the off-diagonal entry $b$ is independent of $t$; and the lower-right entry has the form $d_0-i\omega t$, with negative imaginary part. Thus $z^TQ_t^{-1}z=[a-b^2/(d_0-i\omega t)]^{-1}$. Since $g(p)>0$, $a$ is bounded away from zero on every fixed positive compact frequency interval, while $|d_0-i\omega t|\ge\omega t$. The inverse difference is $O(t^{-1})$, exactly as estimated in (C20). Consequently

$$
1+\omega^2z^TQ_t^{-1}z
\longrightarrow
1+\frac{\omega^2}{p-\omega^2-i\omega g(p)}.
\tag{Q7}
$$

Its real part is exactly the scalar expression in (Q2). A minimizer exists because the scalar expression is continuous on the displayed compact interval. If $\omega^2>m$, the minimum is below one, so a minimizer has $p<\omega^2$. When $m=M$, the corresponding scalar coordinate gives (Q7) without an auxiliary coordinate. For $\omega^2\le m$, choose any allowed $K$ and $C_t=(t+\Lambda\sqrt M)I$; then $H\to I$.

Finally use the same selected scalar block on each active eigendirection of $A$, with host coupling $\sqrt{a_i-1}\,z e_i^T$. Every block uses the same $m,M,p$, so the stiffness bounds and damping floor are maintained globally, and the endpoint remains exactly $A$. This gives simultaneous matrix sharpness of (Q4). $\square$

### Theorem Q2. Exact frequency-by-frequency phase-index feasibility

Fix $\lambda\ge0$, and define the sector count

$$
n_\lambda(F)=n_-\bigl(\operatorname{Re}F+\lambda\operatorname{Im}F\bigr).
$$

For $\lambda=0$ this is the original negative-inertia index. In the scalar case, if $r\ge1$ and $\lambda=(r^2-1)/(2r)$, the inequality $n_\lambda=1$ is equivalent to the bulk attenuation/phase ratio $\operatorname{Im}\sqrt F/\operatorname{Re}\sqrt F>r$. For matrix responses this is a specified Hermitian-pencil index; it is not automatically a count of propagating waves in an unspecified multidimensional continuum.

For a scalar endpoint parameter $a>1$, put

$$
G_a(p;\omega,\lambda)
=a(p-\omega^2)^2+a\omega^2g(p)^2
+(a-1)\omega^2[p-\omega^2+\lambda\omega g(p)].
\tag{Q8}
$$

Let the exact host endpoint have eigenvalues $a_1\ge\cdots\ge a_d\ge1$. In the full finite class with $mI\preceq K\preceq MI$ and $C\succeq\Lambda\sqrt K$,

$$
\boxed{\quad
\exists F:\ n_\lambda(F(\omega))\ge k
\quad\Longleftrightarrow\quad
a_k>1\ \text{and}\ \min_{p\in[m,M]}G_{a_k}(p;\omega,\lambda)<0.
\quad}\tag{Q9}
$$

The inequality is strict. Equality of the minimum to zero is in the universally excluded region for a strictly negative index. Every feasible point in (Q9) is realized by a sufficiently large *finite* coupling damper, so it persists on an open frequency neighborhood.

#### Proof of the universal exclusion

For $x=Qz$, define $p,\gamma$ as in (Q5). Put
$H_\lambda=\operatorname{Herm}H+\lambda\operatorname{Im}H$.
The exact congruence identity is

$$
x^*[aI+(a-1)\omega^2(\operatorname{Herm}Q^{-1}
+\lambda\operatorname{Im}Q^{-1})]x
=a\|Qz\|^2+(a-1)\omega^2
[p-\omega^2+\lambda\omega\gamma]\|z\|^2.
\tag{Q10}
$$

Since $a>0$, the Cauchy--Schwarz estimate in (Q5) gives a lower bound equal to

$$
\|z\|^2\{a(p-\omega^2)^2+a\omega^2\gamma^2
+(a-1)\omega^2[p-\omega^2+\lambda\omega\gamma]\}.
$$

The expression in braces is increasing in $\gamma>0$ because
$2a\omega^2\gamma+(a-1)\lambda\omega^3>0$. Therefore it is at least $G_a(p;\omega,\lambda)$. If the minimum of $G_a$ is nonnegative, then

$$
H_\lambda\succeq-\frac1{a-1}I.
\tag{Q11}
$$

Take $a=a_k>1$. The host sector matrix is
$I+V^TH_\lambda V$, hence is at least
$I-(A-I)/(a_k-1)$, which has at most $k-1$ strictly negative eigenvalues. Thus (Q9)'s left side is impossible. If $a_k=1$, the rank of $V$ is less than $k$; the inactive space carries identity and also excludes it.

#### Proof of finite feasibility

Suppose the minimum in (Q9) is negative, and choose a corresponding $p$. The projected scalar response (Q7), with endpoint $a_k$, has

$$
\operatorname{Re}f_{a_k}+\lambda\operatorname{Im}f_{a_k}
=\frac{G_{a_k}(p;\omega,\lambda)}
{(p-\omega^2)^2+\omega^2g(p)^2}<0.
$$

The internal scalar sector coefficient is then negative. For every $a_i\ge a_k$, the same coefficient multiplied by $a_i-1$, with the same constant one added, is also strictly negative. Place the Q6 construction on all active eigendirections, with the endpoint couplings already used in Q1. Compact uniform convergence preserves these $k$ strict inequalities for all sufficiently large finite $t$. The case $m=M$ uses independent scalar blocks. This proves the converse. $\square$

### Corollary Q3. A closed algebraic decision rule

The minimization in (Q9) is a strictly convex quadratic in $p$. It has an explicit solution, so no search over modal number, geometry, or a nonconvex matrix design is needed to decide pointwise feasibility.

Write

$$
s=\sqrt{mM},\qquad c=\sqrt m+\sqrt M,
$$

and, with $a>1$, define

$$
\begin{aligned}
A_q&=a\left(1+\frac{\omega^2\Lambda^2}{c^2}\right)>0,\\
B_q&=-(a+1)\omega^2
+\frac{2a\omega^2\Lambda^2s}{c^2}
+\frac{(a-1)\lambda\omega^3\Lambda}{c},\\
C_q&=\omega^4+\frac{a\omega^2\Lambda^2s^2}{c^2}
+\frac{(a-1)\lambda\omega^3\Lambda s}{c}.
\end{aligned}
\tag{Q12}
$$

Then $G_a(p)=A_qp^2+B_qp+C_q$. Let

$$
p_*=\min\left\{M,\max\left\{m,-\frac{B_q}{2A_q}\right\}\right\}.
\tag{Q13}
$$

The exact criterion is simply $A_qp_*^2+B_qp_*+C_q<0$, evaluated with $a=a_k$. This includes both stiffness-endpoint optima, interior optima, the degenerate interval $m=M$, and equality at the boundary. The criterion concerns possible phase-index occurrence, not the integral capacity of one realization under a fixed stiffness interval.

### 6.1 Relation to the contrast-only boundary

If only the ratio $M/m\le\kappa$ is fixed and the absolute stiffness scale is free, the energy-Rayleigh theorem C8/C9 yields the exact extinction criterion

$$
\Lambda\frac{2\kappa^{1/4}}{\sqrt\kappa+1}
\ge1-a_k^{-1/2}.
$$

Q1--Q3 retain the absolute interval and a selected observation frequency, thereby providing a more informative decision rule. They do not purport to compute the entire $T$-vector attainable region under a fixed finite contrast cap. The unrestricted-contrast closure in V1 has a different resource class.

## 7. The complete anisotropic bandwidth region

### Theorem V1. Complete closure theorem

Let $A\succeq I_d$ have eigenvalues $a_1\ge\cdots\ge a_d\ge1$, and put $b_i=\log a_i$. Fix any $\Lambda>0$. Let $\mathcal T_\Lambda(A)$ be the set of vectors $T(F)=(T_1(F),\ldots,T_d(F))$ realized by finite systems

$$
F(\omega)=A+\omega^2V^T(K-\omega^2I-i\omega C)^{-1}V,
\quad V^TV=A-I,\quad K\succ0,\quad C\succeq\Lambda\sqrt K.
$$

The ambient topology for the following closure is ordinary Euclidean topology on $\mathbb R^d$; internal dimension is not fixed. Then

$$
\boxed{\quad\overline{\mathcal T_\Lambda(A)}
=\mathcal P(b):=\left\{t_1\ge\cdots\ge t_d\ge0:
\sum_{j=r+1}^dt_j\le\sum_{i=r+1}^db_i\quad(0\le r< d)\right\}.\quad}
\tag{V1}
$$

Every point of the right-hand side is approached by a sequence of finite strictly dissipative, positive-energy systems with the *same exact endpoint matrix* $A$ and the same prescribed floor $\Lambda$. This is a closure theorem, not a general finite-attainment theorem; in particular, positive single-index capacities are not attained. The phase inequality is strict for any compression with nontrivial endpoint, in every fixed finite realization.

#### Necessity: all compressed phase budgets

For each $r$, choose a $d\times(d-r)$ isometry $P_r$ spanning the eigenvectors for $a_{r+1},\ldots,a_d$. The compressed response $P_r^TFP_r$ is again a coupled mechanical response, with $V$ replaced by $VP_r$, the same $K,C$, and endpoint $P_r^TAP_r$. The variational characterization of the negative index gives

$$
(n_-(R)-r)_+\le n_-(P_r^TRP_r).
$$

Indeed a negative subspace of dimension $n_-(R)$ intersects the range of $P_r$ in dimension at least $n_-(R)-r$. Integrating, and applying the phase budget of C1 to this compression,

$$
\sum_{j=r+1}^dT_j
=\int_0^\infty(n_-(R(\omega))-r)_+\,d\log\omega
\le\sum_{i=r+1}^d\log a_i.
\tag{V2}
$$

If that compressed endpoint is not the identity, its phase deficit makes the last inequality strict. If it is the identity, $VP_r=0$, the compression is identically the identity, and the corresponding tail is zero. This also handles inactive host directions and $A=I$. The set defined by the displayed inequalities is closed, so the inequalities persist on the closure.

### Lemma V2. A finite interval-allocation lemma

Let $t_1\ge\cdots\ge t_d\ge0$ and $b_1\ge\cdots\ge b_d\ge0$. There exist finite unions of bounded intervals $E_1,\ldots,E_d$ on the real line such that

$$
|E_i|\le b_i,\qquad
\left|\left\{x:\sum_i\mathbf1_{E_i}(x)\ge j\right\}\right|=t_j
\quad(1\le j\le d)
\tag{V3}
$$

if and only if the tail inequalities in (V1) hold.

This is a continuous interval formulation of a finite capacitated-flow/degree-allocation fact. The finite maximum-flow minimum-cut theorem and the elementary hypersimplex decomposition used below are classical ingredients, not new combinatorial principles.

#### Necessity

Remove any $r$ sets. At a point covered by $n$ original sets, at least $(n-r)_+$ of the remaining sets cover it. Integrating and choosing the $r$ largest budgets proves the tail inequalities.

#### Sufficiency and all cut conditions

Put $t_{d+1}=0$ and $h_j=t_j-t_{j+1}\ge0$. Construct a finite network with source, $d$ coordinate nodes, $d$ level nodes, and sink. Source-to-coordinate capacities are $b_i$. Every coordinate-to-level-$j$ edge has capacity $h_j$. The level-$j$-to-sink edge has capacity $j h_j$. The desired total flow is

$$
D=\sum_jj h_j=\sum_jt_j.
$$

Consider any cut. Let $I$ be the coordinate nodes on the source side, $J$ the level nodes on the source side, and $m=|I|$. Its capacity minus $D$ is

$$
\sum_{i\notin I}b_i-\sum_{j\notin J}(j-m)h_j.
\tag{V4}
$$

The latter sum is at most

$$
\sum_{j=m+1}^d(j-m)h_j=\sum_{q=m+1}^dt_q.
$$

The former sum is at least the sum of the $d-m$ smallest $b_i$, which is at least this last expression by assumption. Every cut therefore has capacity at least $D$, and maximum flow supplies numbers $x_{ij}$ with

$$
0\le x_{ij}\le h_j,\qquad
\sum_i x_{ij}=jh_j,\qquad
\ell_i:=\sum_jx_{ij}\le b_i.
\tag{V5}
$$

For $h_j>0$, the vector $(x_{ij}/h_j)_i$ lies in $[0,1]^d$ and its coordinate sum is the integer $j$. It is a finite convex combination of the zero-one vectors with exactly $j$ ones. Here is an elementary justification: if the vector is not already zero-one, at least two coordinates are strictly between zero and one; move those two in opposite directions to the boundary in both directions, write the original as a convex combination of the resulting endpoints, and iterate on the number of fractional coordinates. Each endpoint has fewer fractional coordinates, so the finite recursion terminates.

Take disjoint level intervals of lengths $h_j$. Partition the level-$j$ interval according to this finite convex combination, and on a piece corresponding to a $j$-element subset include that piece in exactly those $E_i$. Then every interior point of that level interval has coverage exactly $j$, and $|E_i|=\ell_i$. There are finitely many pieces. Endpoints have measure zero. Summing $h_j$ over $j\ge q$ gives $t_q$, establishing (V3).

### Lemma V3. Exact-endpoint scalar synthesis with unused budget

Let $a>1$, $b=\log a$, and let $E$ be a finite union of bounded intervals in logarithmic frequency with total length $\ell$. Suppose $2\theta\ell< b$ for some $1/2<\theta<1$. There is a scalar positive Stieltjes target $H$, with $H(0)=a$ and $H(\infty)=1$, whose boundary real part is negative exactly on $e^{2E}$, apart from finitely many cut endpoints. It has no other negative boundary intervals.

Merge adjacent components of $E$, and express the corresponding squared-frequency cuts as disjoint intervals $[\alpha_j,\beta_j]\subset(0,\infty)$. Choose a further bounded cut $[\alpha_0,\beta_0]$ disjoint from all these cuts and an exponent $\theta_0\in(0,1/2)$, such that

$$
\theta_0\log(\beta_0/\alpha_0)=b-2\theta\ell.
$$

The additional cut can be placed beyond all the other cuts, and its ratio then chosen to satisfy this identity. Define

$$
H(z)=\exp\left(\theta\sum_j\int_{\alpha_j}^{\beta_j}\frac{dp}{p-z}
+\theta_0\int_{\alpha_0}^{\beta_0}\frac{dp}{p-z}\right).
\tag{V6}
$$

For $\operatorname{Im}z>0$, the imaginary part of the exponent is the Poisson integral of a function with values in $[0,\max(\theta,\theta_0)]$. Hence it lies strictly between zero and $\pi$ when the budget is nonzero. Thus $H$ is a Herglotz function. It is positive on the negative real axis, tends to one at infinity, and has the stated value at zero. The boundary phase is $\pi\theta$ on the designated cuts, $\pi\theta_0$ on the additional cut, and zero elsewhere. This proves the claimed sign pattern. The additional cut carries unused endpoint budget without introducing a negative-real region.

For completeness the positive Cauchy representation is

$$
H(z)=1+\int_\mathcal I\frac{\rho(p)}{p-z}\,dp,
\qquad \rho(p)=\pi^{-1}\operatorname{Im}H(p+i0)\ge0,
\qquad \int_\mathcal I\frac{\rho(p)}p\,dp=a-1.
\tag{V7}
$$

Here $\mathcal I$ is the finite union of all cuts. A contour around the cuts proves (V7): the jump is $2i\operatorname{Im}H$, the large circle vanishes after subtracting one, and each lower endpoint has singularity of order $\theta$ or $\theta_0$, both strictly less than one. Upper endpoint values vanish with a positive power. Every small-circle contribution therefore vanishes. The cuts are separated after adjacent components have been merged. The density is smooth on their interiors and integrable at all endpoints. When $\ell=0$, use only the additional cut. When $a=1$, use the constant response $H=1$, with no residue and no negative set.

This is the classical exponential spectral-shift construction [R7], used with a prescribed sign pattern and a low-phase budget cut. Its role here is a finite-model realization argument for the entire vector region, not a claim to invent inverse spectral-shift theory.

### Lemma V4. Finite positive modal approximation of the whole sign pattern

Every target in V3 can be approximated by finite independent mechanically consistent oscillator responses with exact endpoint $a$, common relative damping tending to zero, and negative sets converging in $d\log\omega$ measure to the designated set. The simultaneous approximation for finitely many coordinates preserves the complete negative-index vector, not just a lower bound on one band.

Let $d\nu(r)=2\rho(r^2)\,dr/r$, a positive finite measure of total mass $a-1$, supported in one fixed compact interval $[r_-,r_+]\subset(0,\infty)$. For $0<\delta<1$ set

$$
f_\delta(\omega)=a+\omega^2\int
\frac{d\nu(r)}{r^2-\omega^2-i\delta r\omega}.
\tag{V8}
$$

This includes the correct viscous numerator, because it equals
$1+\int(r^2-i\delta r\omega)/(r^2-\omega^2-i\delta r\omega)\,d\nu(r)$.

On every compact frequency set avoiding the finitely many cut endpoints, $f_\delta\to H(\omega^2+i0)$ uniformly. One explicit proof factors the denominator with

$$
z_\pm=\omega\left(\pm\sqrt{1-\delta^2/4}+i\delta/2\right),\qquad
\frac1{r^2-\omega^2-i\delta r\omega}
=\frac1{2\omega\sqrt{1-\delta^2/4}}
\left(\frac1{r-z_+}-\frac1{r-z_-}\right).
\tag{V9}
$$

The negative pole stays uniformly away from the positive support. To justify the positive-pole boundary limit without an external approximation assertion, take a compact interval strictly inside one cut and a slightly larger interval on which the density $q(r)=2\rho(r^2)/r$ is smooth. Apply a smooth cutoff equal to one on the smaller interval. For its local Cauchy transform at $x+iy$, subtract $q(x)$. The constant part is an explicit difference of logarithms with its standard upper boundary value. In the remaining difference between the values at $x+iy$ and at $x+i0$, the numerator is bounded by a uniform constant times $|r-x|$, and the change of denominators contributes at most
$$
C y\int_{|r-x|\le L}\frac{dr}{\sqrt{(r-x)^2+y^2}}
\le C' y(1+|\log y|).
$$
The part outside the local cutoff is integrable and separated from $x$, so its change is $O(y)$. These estimates are uniform on the smaller interval. The upper boundary transform is continuous there, and hence the additional $O(\delta^2)$ horizontal displacement in $z_+$ also tends uniformly to zero. Away from all cuts, the denominator remains separated from the finite spectral measure and dominated convergence is uniform. A finite cover proves the assertion on every compact set avoiding the cut endpoints. This argument accommodates the integrable power singularities at remote endpoints; it does not assume the global density is bounded.

For a fixed $\delta>0$, the mechanical kernel is continuous jointly in $r\in[r_-,r_+]$ and $\omega$ in any fixed positive compact interval. Partition $[r_-,r_+]$ into finitely many cells, choose a node in each cell, and put the *exact positive mass* of that cell at its node. Uniform continuity bounds the response error by total mass times the kernel oscillation. Consequently the discrete measure can approximate $f_\delta$ uniformly to any chosen accuracy while keeping the total residue exactly $a-1$. No boundedness of the endpoint-singular density is needed for this step. Omit zero-mass cells.

Choose $\delta_n\downarrow0$, and for each $n$ choose such a finite quadrature with error at most $1/n$ on the compact frequency interval containing all possible negative sets. This interval can be chosen independently of $n$: each pole square lies in $[r_-^2,r_+^2]$, so C2 gives support in $[r_-,\sqrt a\,r_+]$. The target negative set is inside this interval. The discrete responses converge to the target boundary value at every point except the finite endpoint set. Its real part is strictly positive or strictly negative at every other point. The sign indicators therefore converge almost everywhere, and bounded convergence on this fixed finite-log-measure interval gives convergence of the negative sets in symmetric difference.

For finitely many diagonal coordinates, use common $\delta_n$ and choose all quadratures to accuracy $1/n$. Outside the finite union of all cut endpoints, each diagonal sign converges, hence every negative-index indicator converges. A shared support bound uses the smallest pole and largest $a_i$ and pole. This proves convergence of every component $T_j$.

### V5. Sufficiency in V1 and the order of the limits

Fix $t\in\mathcal P(b)$ and $0<\varepsilon<1$. Apply V2 to budgets $(1-\varepsilon)b_i$ and target $(1-\varepsilon)t$. It produces finite interval sets $E_i$ with lengths $\ell_i\le(1-\varepsilon)b_i$. Choose

$$
2\theta=1+\varepsilon/2,
$$

so that $\theta\in(1/2,1)$ and $2\theta(1-\varepsilon)<1$. V3 realizes each designated sign pattern with endpoint $a_i$, using a low-phase additional cut for unused budget. V4 gives finite independent-mode approximations, with *exact* endpoint $\operatorname{diag}(a_i)$, whose full bandwidth vectors tend to $(1-\varepsilon)t$.

Now apply the two-coordinate synthesis theorem C4 separately to each finite approximation. At fixed target modal number and fixed positive damping, it produces finite coupled systems satisfying the prescribed $C\succeq\Lambda\sqrt K$, keeps the endpoint exact, and makes the *whole* bandwidth vector as close to that finite target as desired. Use its global symmetric-difference result, not just compact-frequency convergence. Finally conjugate the host coordinates by an orthogonal eigenbasis of $A$. This restores $A$ exactly and leaves the indices unchanged.

There is no exchange of uncontrolled limits: first fix $\varepsilon$; then fix a sufficiently accurate finite weak-loss quadrature; then take its finite coupling damper sufficiently large; finally let $\varepsilon$ tend to zero along a diagonal sequence. Each selected model is finite, positive-energy and strictly damped. This proves the reverse containment in (V1). The zero vector is also attained exactly: use independent scalar blocks with relative damping at least $\max\{\Lambda,1\}$, for which the kernel in (5.1) is positive. If $A=I$, use the identity response. $\square$

### Corollary V6. Single-index capacities and finite nonattainment

It follows from V1 that

$$
\boxed{\quad
\sup T_k=\min_{0\le r< k}\frac{\sum_{i=r+1}^db_i}{k-r}.
\quad}\tag{V10}
$$

Necessity follows because $t_{r+1},\ldots,t_k\ge t_k$. Conversely, for any $L$ below the displayed minimum, the vector with its first $k$ entries equal to $L$ and its remaining entries zero satisfies every tail inequality; V1 approximates it. The formula also holds if the minimum is zero, which occurs when $\operatorname{rank}(A-I)< k$. For isotropic $A=aI_d$ the minimum is $(d/k)\log a$. Whenever this capacity is positive, a fixed finite strictly damped realization cannot attain it: a minimizing tail with positive endpoint budget has the strict phase deficit in (V2).

### Theorem V7. Sharp coordinate overhead for flat constraint targets

The factor-two construction C3 is dimension-optimal for the following explicit class of constraint syntheses. Let $Z$ be an $n\times d$ real isometry, $K\succ0$, $C_0\succeq\Lambda\sqrt K$, and suppose the constrained effective matrices satisfy

$$
Z^TKZ=pI_d,\qquad Z^TC_0Z\prec\Lambda\sqrt p\,I_d.
\tag{V11}
$$

Then $n\ge2d$. In particular, realizing a flat $d$-dimensional target of relative damping $\varepsilon<\Lambda$ through this constraint-compression mechanism requires at least $d$ ancillary coordinates, and the direct sum of C3 blocks attains that number.

To prove this, complete $Z$ to an orthogonal basis $(Z,W)$, and write $B=W^TKZ$. If $n<2d$, this $(n-d)\times d$ matrix has a nonzero kernel vector $x$. Then

$$
KZx=Z(Z^TKZ)x+W Bx=pZx.
$$

Functional calculus gives $\sqrt KZx=\sqrt pZx$. Hence

$$
x^TZ^TC_0Zx\ge\Lambda\sqrt p\|x\|^2,
$$

contradicting (V11). The construction has $n=2d$, $Z^TKZ=pI_d$, and $Z^TC_0Z=\varepsilon\sqrt pI_d$. This lower bound concerns the stated constraint-compression mechanism and a flat target. It is *not* asserted to lower-bound the dimension of every possible transfer-equivalent finite network or of every nondegenerate multimode target.

## 8. Propagation and transmission in a declared scalar layer model

The constitutive index $n_-(R)$ by itself is not a scattering observable. To make a connection precise, consider a scalar displacement field in a one-dimensional homogeneous layer of thickness $\ell>0$. Its positive, real, frequency-independent elastic modulus $\mathcal K$ equals that of both exterior half-spaces. The exterior density is $\rho_\infty>0$, and the layer density is $\rho_\infty F(\omega)$. Put $c_\infty=\sqrt{\mathcal K/\rho_\infty}$. The time convention remains $e^{-i\omega t}$.

For the scaling and high-frequency statements below, the constitutive response is the finite independent mechanical specialization
$$
F(\omega)=1+\sum_{j=1}^N s_j
\frac{p_j-i\gamma_j\omega}{p_j-\omega^2-i\gamma_j\omega},
\qquad s_j,p_j,\gamma_j>0,\qquad \sum_j s_j=a-1,\quad a>1.
\tag{P1}
$$
Thus $F(0)=a$, $F(\infty)=1$, and
$$
\operatorname{Im}F(\omega)
=\sum_j\frac{s_j\gamma_j\omega^3}
{(p_j-\omega^2)^2+\gamma_j^2\omega^2}>0.
\tag{P2}
$$
The same strictly positive imaginary part holds for any active scalar coupled response by C1. Proposition P1 and Corollary P2 only use the constitutive value at the observation frequency, so they also apply to that scalar coupled class.

Inside the layer,
$$
u''+k_0^2F(\omega)u=0,\qquad k_0=\omega/c_\infty.
\tag{P3}
$$
Write the principal square root as $n=\sqrt F=u_n+iv_n$, with $u_n,v_n>0$. The bulk wavenumber is
$$
k=k_0n=\beta+i\alpha,\qquad
\beta=k_0u_n,\quad \alpha=k_0v_n.
\tag{P4}
$$
This is an exact declared continuum model; no assertion that an unspecified manufactured structure has this constitutive law at all frequencies is needed or made.

### 8.1 The transfer formula and a sharp attenuation bound

Set $x=k_0\ell$. In the state $(u,u'/(ik_0))$, propagation across the layer has matrix
$$
\begin{pmatrix}
\cos(nx)&i\,n^{-1}\sin(nx)\\
i\,n\sin(nx)&\cos(nx)
\end{pmatrix}.
$$
Displacement and traction continuity equate this state on both sides because the elastic moduli coincide. If the incident amplitude at the left face is one, the left state is $(1+r,1-r)$, and the right state is $(\mathfrak t,\mathfrak t)$. Inverting the matrix and adding the two resulting scalar equations eliminates $r$, giving
$$
\mathfrak t(\omega)
=\left[\cos(nx)-\frac i2(n+n^{-1})\sin(nx)\right]^{-1}.
\tag{P5}
$$
The exterior media coincide, so the power transmission is $\mathscr T=|\mathfrak t|^2$. Transfer matrices and power normalization are established scattering tools [R10,R11]; the displayed derivation specifies the convention used here.

**Proposition P1.** For $x\ge0$ and $n=u_n+iv_n\ne0$, with $u_n,v_n\ge0$, the amplitude (P5) satisfies
$$
\mathscr T\le\operatorname{sech}^2(v_nx).
\tag{P6}
$$
If $u_n,v_n,x>0$, the inequality is strict. The constant is sharp in the closure of passive constitutive values at a chosen frequency: $n=i$, or $F=-1$, gives equality. This closure statement does not assert a frequency-independent mechanical response $F\equiv-1$ with the prescribed endpoints.

**Proof.** Put
$$
b=\tfrac12(n+n^{-1})=b_r+ib_i,\qquad
U=u_nx,\quad W=v_nx,\qquad
D=\cos(nx)-ib\sin(nx).
$$
Direct expansion gives
$$
\begin{aligned}
|D|^2-\cosh^2W
={}&|b|^2\sinh^2W+(|b|^2-1)\sin^2U\\
&+b_r\sinh(2W)+b_i\sin(2U).
\end{aligned}
\tag{P7}
$$
Let $\mathcal N=u_n^2+v_n^2>0$. Then
$$
b_r=\tfrac{u_n}{2}(1+\mathcal N^{-1}),\qquad
b_i=\tfrac{v_n}{2}(1-\mathcal N^{-1}),
\tag{P8}
$$
so $b_rv_n\ge|b_i|u_n$. Consequently
$$
b_r\sinh(2W)+b_i\sin(2U)
\ge2x(b_rv_n-|b_i|u_n)\ge0.
\tag{P9}
$$
If $|b|\ge1$, the first two terms in (P7) are nonnegative separately. If $|b|<1$, then
$$
\begin{aligned}
|b|^2\sinh^2W-(1-|b|^2)\sin^2U
&\ge x^2\bigl[|b|^2\mathcal N-u_n^2\bigr]\\
&=\tfrac{x^2}{4}(\mathcal N-1)^2\ge0.
\end{aligned}
\tag{P10}
$$
Thus $|D|\ge\cosh W$, proving (P6). If $u_n,v_n>0$, then $1+\mathcal N^{-1}>|1-\mathcal N^{-1}|$, and (P9) is strict when $x>0$. At $n=i$, $b=0$ and $D=\cosh x$. The formula at $n=0$ has a continuous limit, for which the inequality also remains valid. $\square$

**Corollary P2.** If $\operatorname{Re}F(\omega)\le-\eta_0$ for $\eta_0>0$, then
$$
\mathscr T(\omega)\le
\operatorname{sech}^2\left(\frac{\omega\ell\sqrt{\eta_0}}{c_\infty}\right).
\tag{P11}
$$
Indeed $v_n^2-u_n^2=-\operatorname{Re}F\ge\eta_0$, so $v_n\ge\sqrt{\eta_0}$, and P1 applies. Hence a negative-margin interval above $\omega_{\min}>0$ guarantees $\mathscr T\le\tau$, $0<\tau<1$, provided
$$
\frac{\omega_{\min}\ell\sqrt{\eta_0}}{c_\infty}
\ge\operatorname{arcosh}(\tau^{-1/2}).
\tag{P12}
$$
This is a sufficient transmission certificate in the stated layer model. It is not an absorption certificate or an exact optimal-transmission formula at every prescribed margin.

### 8.2 The same sign bandwidth can be almost transparent

**Proposition P3.** Fix a finite response (P1) with nonempty negative-real set. For each $\varepsilon>0$, replace
$$
p_j\longmapsto\varepsilon^2p_j,\qquad
\gamma_j\longmapsto\varepsilon\gamma_j.
\tag{P13}
$$
This preserves the endpoint $a$, every relative damping $\gamma_j/\sqrt{p_j}$, and the logarithmic negative-real bandwidth. For any fixed thickness $\ell>0$,
$$
\mathscr T_\varepsilon(\varepsilon\omega)\longrightarrow1
\tag{P14}
$$
uniformly on the closure of the original negative-real set.

**Proof.** The scaled response satisfies $F_\varepsilon(\varepsilon\omega)=F(\omega)$ exactly. Its negative set is therefore multiplied by $\varepsilon$, while $d\omega/\omega$ is invariant. By C2, the original negative set has compact closure in $(0,\infty)$. On this closure, $n$ and $n^{-1}$ are bounded: $F$ is continuous, and its imaginary part is strictly positive. The dimensionless thickness changes from $x$ to $\varepsilon x$. A uniform Taylor expansion of the denominator in (P5) gives $D_\varepsilon=1+O(\varepsilon)$, proving (P14). $\square$

Thus a logarithmic sign bandwidth, even with a fixed negative constitutive margin on the corresponding scaled frequencies, gives no nonzero isolation guarantee without an absolute frequency-thickness resource.

### 8.3 The all-frequency logarithmic power-threshold objective

**Proposition P4.** For a finite response (P1), let
$$
B=\sum_j s_j\gamma_j>0.
\tag{P15}
$$
Then
$$
\lim_{\omega\to\infty}\mathscr T(\omega)
=\exp(-B\ell/c_\infty).
\tag{P16}
$$
For any fixed $a>1$, common relative damping $\delta>0$, thickness $\ell>0$, and power threshold $0<\tau<1$, a finite one-coordinate response with these values can satisfy
$$
\int_0^\infty\mathbf1_{\{\mathscr T(\omega)<\tau\}}
\frac{d\omega}{\omega}=+\infty.
\tag{P17}
$$

**Proof.** Expanding the mechanically consistent numerator and denominator in (P1) gives
$$
F(\omega)=1+\frac{iB}{\omega}+O(\omega^{-2}),\qquad
n(\omega)=1+\frac{iB}{2\omega}+O(\omega^{-2}).
\tag{P18}
$$
With $r=(n-1)/(n+1)=O(\omega^{-1})$, factor (P5) as
$$
\mathfrak t
=\frac{4n\,e^{inx}}{(n+1)^2-(n-1)^2e^{2inx}}
=\frac{(1-r^2)e^{inx}}{1-r^2e^{2inx}}.
\tag{P19}
$$
The ratio multiplying $e^{inx}$ tends to one: $r^2\to0$ and $|e^{2inx}|\le1$. Also $v_nx\to B\ell/(2c_\infty)$. Taking absolute values and squaring gives (P16).

To prove (P17), choose $N=1$, $s_1=a-1$, $\gamma_1=\delta\sqrt{p_1}$, and a finite positive $p_1$ such that
$$
(a-1)\delta\sqrt{p_1}\,\ell/c_\infty>-\log\tau.
\tag{P20}
$$
The limit in (P16) is then strictly below $\tau$; hence every sufficiently large frequency belongs to the power-threshold set. Such a ray has infinite logarithmic measure. $\square$

Here $\operatorname{Re}F\to1$, so the high-frequency suppression is not a negative-inertia band. It arises from the retained viscous numerator, which produces a nonzero wavefront attenuation in this continuum model. Fixed constitutive endpoints, relative damping, and thickness alone therefore do not give a finite all-frequency logarithmic transmission-threshold capacity. A finite prescribed frequency window or a differently normalized objective is needed before an optimal finite performance value can be inferred. Additional constraints must be assessed against the objective: merely bounding $B$ does not remove an infinite ray whenever the requested threshold remains above an admissible high-frequency baseline.

The measure in (P17) is $d\omega/\omega$. It does not contradict inverse-square-weighted causal scattering identities [R10,R11], for which a constant high-frequency loss contributes a finite tail integral. Nor does (P17) assert that the assumed effective continuum law remains valid at all frequencies in a real microstructure.

### 8.4 Exact scalar response geometry and fixed-thickness power optimization

#### Scope and notation

Fix

$$
0\lt  m\le M\lt \infty,\qquad \Lambda>0,\qquad \omega>0,
\qquad a\ge1,
$$

and write $\Omega=\omega^2$. Allow every finite internal dimension $N$, real symmetric matrices $K,C$ and a real unit port $z$ satisfying

$$
mI\preceq K\preceq MI,\qquad C\succeq\Lambda K^{1/2},
\qquad z\in\mathbb R^N,\quad z^Tz=1.
\tag{S0.1}
$$

Here $K^{1/2}$ is the positive definite square root. Define

$$
Q=K-\Omega I-i\omega C,
\qquad h=z^TQ^{-1}z,
\qquad F=a+(a-1)\Omega h.
\tag{S0.2}
$$

The matrix $Q$ is invertible: if $Qv=0$, the imaginary part of $v^*Qv$ is $-\omega v^*Cv$, strictly negative for nonzero $v$. Formula (S0.2) is the scalar-port constitutive response of the mechanically consistent coupled relative-velocity model, with fixed static endpoint $a$ and high-frequency endpoint $1$.

Let $\mathcal A_\omega$ be the set of all complex numbers $h$ in (S0.2) over this class. All closures below are in the ordinary complex plane, at the stated **fixed frequency** and fixed parameters. Put

$$
g(p)=\Lambda\frac{p+\sqrt{mM}}{\sqrt m+\sqrt M},
\qquad m\le p\le M,
\tag{S0.3}
$$

and define the radial set

$$
\mathcal R_\omega=
\left\{\frac{\beta}{p-\Omega-i\omega\gamma}:
m\le p\le M,\quad\gamma\ge g(p),\quad0\le\beta\le1\right\}.
\tag{S0.4}
$$

Zero is included by $\beta=0$; no infinite damping is an actual member of a finite realization.

#### S1. Necessary enclosure and compactness

**Theorem S1.** Every admissible scalar response belongs to $\mathcal R_\omega$. The set $\mathcal R_\omega$ is compact, lies in the closed upper half-plane, and its only real point is zero.

**Proof.** For an admissible realization set

$$
v=Q^{-1}z,\qquad \tau=v^*v>0,\qquad
p=\frac{v^*Kv}{\tau},\qquad
\gamma=\frac{v^*Cv}{\tau}.
\tag{S1.1}
$$

These expectations are real even though $v$ may be complex. The spectral bounds give $p \in [m,M]$. The scalar square-root chord inequality

$$
\sqrt t\ge\frac{t+\sqrt{mM}}{\sqrt m+\sqrt M},
\quad m\le t\le M,
\tag{S1.2}
$$

holds because

$$
(\sqrt t-\sqrt m)(\sqrt M-\sqrt t)\ge0.
$$

Functional calculus and (S0.1) therefore give

$$
\gamma\ge\Lambda\frac{v^*K^{1/2}v}{\tau}
\ge g(p).
\tag{S1.3}
$$

Since the port is real, $z^*=z^T$ and

$$
v^*Qv=v^*z=\overline h.
$$

Thus

$$
h=\tau(p-\Omega+i\omega\gamma).
\tag{S1.4}
$$

Cauchy--Schwarz gives $|h|^2=|z^*v|^2\le \tau$. Consequently

$$
0<\beta:=\tau\bigl[(p-\Omega)^2+\omega^2\gamma^2\bigr]\le1,
\qquad
h=\frac{\beta}{p-\Omega-i\omega\gamma},
\tag{S1.5}
$$

which proves the enclosure. This argument does not interchange a numerical range with inversion and does not assume that $K$ and $C$ commute.

For compactness, replace $\gamma$ by $q=1/\gamma$. Consider the compact parameter set

$$
\mathcal P=\{(p,q,\beta):m\le p\le M,
\quad0\le q\le 1/g(p),\quad0\le\beta\le1\}.
$$

The map

$$
(p,q,\beta)\longmapsto
\frac{\beta q}{q(p-\Omega)-i\omega}
\tag{S1.6}
$$

is continuous on $\mathcal P$ because $\omega>0$. Its image is exactly $\mathcal R_\omega$: at $q=0$ the image is zero, already present at $\beta=0$. Hence $\mathcal R_\omega$ is compact. Every nonzero image has positive imaginary part because $\gamma\ge \Lambda \sqrt{m}>0$. $\square$

#### S2. Exact closure and a three-coordinate realization bound

**Theorem S2.** The necessary enclosure in S1 is exact:

$$
\boxed{\overline{\mathcal A_\omega}=\mathcal R_\omega.}
\tag{S2.1}
$$

Every point of this closure can be approximated by admissible real-port realizations with at most **three** internal coordinates. If $m=M$, two suffice. The set $\mathcal R_\omega$ is convex.

**Proof.** Since $\mathcal R_\omega$ is closed and contains $\mathcal A_\omega$, S1 proves $\overline{\mathcal A_\omega}\subseteq\mathcal R_\omega$.

For the reverse inclusion first suppose $m< M$. Fix $p \in [m,M]$ and $\gamma\ge g(p)$. Set

$$
\theta=\frac{M-p}{M-m},\qquad
K_0=\begin{pmatrix}m&0\\0&M\end{pmatrix},\qquad
z_0=\binom{\sqrt\theta}{\sqrt{1-\theta}},\qquad
w_0=\binom{-\sqrt{1-\theta}}{\sqrt\theta}.
\tag{S2.2}
$$

Both port vectors are real and orthonormal, and

$$
z_0^TK_0z_0=p,\qquad
\Lambda z_0^TK_0^{1/2}z_0=g(p).
\tag{S2.3}
$$

For every finite $t>0$ define

$$
C_t=\Lambda K_0^{1/2}
+(\gamma-g(p))z_0z_0^T+t w_0w_0^T.
\tag{S2.4}
$$

Both added terms are positive semidefinite, so the required floor holds exactly. In the basis $(z_0,w_0)$, the upper-left entry of
$Q_t=K_0-\Omega I-i \omega C_t$ equals

$$
q_{11}=p-\Omega-i\omega\gamma.
$$

Its off-diagonal entries are independent of $t$, while
$q_{22}=d_0-i \omega t$ for a fixed complex $d_0$. The lower-right entry is nonzero, and Schur complementation gives

$$
z_0^TQ_t^{-1}z_0
=\frac1{q_{11}-q_{12}^2/q_{22}}
\longrightarrow\frac1{p-\Omega-i\omega\gamma}.
\tag{S2.5}
$$

The square $q_{12}^2$, rather than a modulus square, is correct because $Q_t$ is complex symmetric; it is bounded and divided by an entry of modulus tending to infinity. The limit denominator is nonzero since $\gamma>0$.

Now fix $\beta \in [0,1]$. Add a scalar block with stiffness $m$ and damping $H\ge \Lambda \sqrt{m}$, and choose the combined real unit port

$$
z_{\beta}=\binom{\sqrt\beta\,z_0}{\sqrt{1-\beta}}.
\tag{S2.6}
$$

The response of the block direct sum is

$$
\beta z_0^TQ_t^{-1}z_0
+\frac{1-\beta}{m-\Omega-i\omega H}.
\tag{S2.7}
$$

Letting $t,H$ tend to infinity proves that every point in (S0.4) lies in the closure using at most three coordinates. The block square root is the direct sum of square roots, so the damping floor and stiffness interval remain valid in every finite approximant. The endpoint $a$ also remains exact because the combined port is unit length.

If $m=M$, every desired endpoint has $p=m$ and $g(p)=\Lambda \sqrt{m}$. A single scalar block with damping $\gamma$ gives the endpoint resolvent exactly, and a second strongly damped scalar block supplies the radial factor as in (S2.7). This proves the two-coordinate assertion.

Finally, the actual set $\mathcal A_\omega$ is convex: a convex combination of two actual scalar responses is realized by their block direct sum with port weights $\sqrt{\beta}$ and $\sqrt{1-\beta}$. All conditions in (S0.1) are preserved. The closure of a convex set is convex; (S2.1) therefore proves convexity of $\mathcal R_\omega$. This reasoning does not assume convexity of the radial parameterization. $\square$

**Attainment qualification.** The result is a closure theorem. It does not assert that every boundary point has a finite-damping realization. For an interior $p$, reaching the chord value $g(p)$ with a scalar resolvent endpoint generally uses the limit of the perpendicular damper in (S2.4). There is no upper bound on $\|C\|$ in (S0.1), and the approximating sequences may require it to diverge.

#### S3. An explicit intersection of disks and half-planes

The closure can be written without the three auxiliary parameters in (S0.4). Write $h=x+iy$ and define

$$
d_-=m-\Omega,\quad d_+=M-\Omega,\quad s=\sqrt{mM},
\quad\alpha=\frac{\Lambda}{\sqrt m+\sqrt M},
$$

$$
U(x,y)=\frac{y/(\omega\alpha)-x}{\Omega+s},
\qquad \rho=x^2+y^2.
\tag{S3.1}
$$

Let $D_0$ denote the closed disk

$$
(\Omega+s)(x^2+y^2)+x-\frac{y}{\omega\alpha}\le0.
\tag{S3.2}
$$

It is a disk because its positive quadratic coefficient is $\Omega+s>0$.

**Theorem S3.** The exact closure $\mathcal R_\omega$ consists of the points with $y\ge 0$ satisfying the following inequalities:

1. If $m\le \Omega\le M$,

$$
\begin{cases}
(x,y)\in D_0,\\
(m-\Omega)y\le\omega\Lambda\sqrt m\,x,\\
(M-\Omega)y\ge\omega\Lambda\sqrt M\,x.
\end{cases}
\tag{S3.3}
$$

2. If $\Omega< m$,

$$
\begin{cases}
(x,y)\in D_0,\\
(m-\Omega)(x^2+y^2)\le x,\\
(M-\Omega)y\ge\omega\Lambda\sqrt M\,x.
\end{cases}
\tag{S3.4}
$$

3. If $\Omega>M$,

$$
\begin{cases}
(x,y)\in D_0,\\
(M-\Omega)(x^2+y^2)\ge x,\\
(m-\Omega)y\le\omega\Lambda\sqrt m\,x.
\end{cases}
\tag{S3.5}
$$

The condition $y\ge 0$ is redundant but is kept to display passivity. The formulas include $m=M$ and the frequency endpoints. In the fully degenerate case $m=M=\Omega$, they reduce to

$$
\mathcal R_\omega=
\left\{iy:0\le y\le\frac1{\omega\Lambda\sqrt m}\right\}.
\tag{S3.6}
$$

**Proof.** For $h\ne 0$, the radial representation is equivalent to the existence of a real $\tau$ such that

$$
\rho\le\tau\le U(x,y),\qquad d_-\tau\le x\le d_+\tau.
\tag{S3.7}
$$

Necessity follows from (S1.4), $\rho\le \tau$, and

$$
y=\omega\tau\gamma
\ge\omega\alpha\tau(p+s)
=\omega\alpha\bigl[x+(\Omega+s)\tau\bigr].
$$

Conversely, if (S3.7) holds for a nonzero point, then $\tau\ge \rho>0$. Define

$$
p=\Omega+x/\tau,\quad\gamma=y/(\omega\tau),
\quad\beta=\rho/\tau\in(0,1].
$$

The inequalities imply $p \in [m,M]$, $\gamma\ge g(p)>0$, and direct substitution gives $h=\beta/(p-\Omega-i \omega \gamma)$. Zero is already a member of $\mathcal R_\omega$.

It remains to eliminate $\tau$.

When $d_-<0< d_+$, if $x\ge 0$ the lower stiffness inequality is automatic and the upper one requires $\tau\ge x/d_+$; if $x\le 0$ the upper inequality is automatic and the lower one requires $\tau\ge x/d_-$. Thus existence in (S3.7) is equivalent to

$$
\rho\le U,\qquad d_- U\le x\le d_+ U.
\tag{S3.8}
$$

The first condition is (S3.2). Substituting $U$ into the other two, using
$m+s=\sqrt{m}(\sqrt{m}+\sqrt{M})$ and its $M$ counterpart, gives the two half-planes in (S3.3). At $d_-=0$ the lower condition is simply $x\ge 0$; at $d_+=0$ the upper condition is $x\le 0$, precisely as in (S3.3). If both vanish, $x=0$ and (S3.2) gives (S3.6).

When $0< d_-\le d_+$, (S3.7) is

$$
\max\{\rho,x/d_+\}\le\min\{U,x/d_-\}.
\tag{S3.9}
$$

The conditions $\rho\le U$, $d_- \rho\le x$, and $x\le d_+ U$ are necessary. They are sufficient as well: $d_- \rho\le x$ implies $x\ge 0$, and then $x/d_+\le x/d_-$ because $d_-\le d_+$. These three conditions are exactly (S3.4).

When $d_-\le d_+<0$, the analogous interval is

$$
\max\{\rho,x/d_-\}\le\min\{U,x/d_+\}.
\tag{S3.10}
$$

The conditions $\rho\le U$, $d_+ \rho\ge x$, and $d_- U\le x$ are necessary. They also suffice: $d_+ \rho\ge x$ implies $x\le 0$, which yields $x/d_-\le x/d_+$. These give (S3.5). This completes the elimination. $\square$

Consequently the closure is a closed disk intersected with two half-planes when the observation frequency lies between the stiffness endpoints, and an intersection of two closed disks and one half-plane outside that interval. At coincident or endpoint parameters some constraints are redundant or degenerate to lines. This provides a separate geometric proof of convexity and an explicit finite description of the boundary.

#### S4. Exact fixed-thickness pointwise transmission optimum

Fix the one-dimensional homogeneous-layer model with frequency-independent positive real modulus equal to the exterior modulus, exterior wave speed $c_\infty>0$, and layer thickness $\ell\ge 0$. At the fixed observation frequency let

$$
X=\omega\ell/c_\infty,
\qquad\mathcal F_\omega=a+(a-1)\Omega\mathcal R_\omega.
\tag{S4.1}
$$

For complex $F$, define the entire function

$$
\begin{aligned}
D_X(F)
={}&\sum_{j=0}^\infty
\frac{(-1)^jX^{2j}F^j}{(2j)!}\\
&-\frac{i(F+1)}2
\sum_{j=0}^\infty
\frac{(-1)^jX^{2j+1}F^j}{(2j+1)!}.
\end{aligned}
\tag{S4.2}
$$

For $F\ne 0$ this equals

$$
D_X(F)=\cos(X\sqrt F)
-\frac{i(F+1)}{2\sqrt F}\sin(X\sqrt F),
\tag{S4.3}
$$

independently of the choice of square root. The series explicitly supplies the removable extension at zero. The actual power transmission is $\mathscr T(F)=|D_X(F)|^{-2}$.

**Theorem S4.** The exact infimum of pointwise transmitted power over all finite realizations satisfying (S0.1), at the fixed endpoint, frequency and thickness, is

$$
\boxed{
\inf_{N,K,C,z}\mathscr T(F)
=\left[\max_{h\in\mathcal R_\omega}
\left|D_X\bigl(a+(a-1)\Omega h\bigr)\right|^2\right]^{-1}
>0.
}
\tag{S4.4}
$$

The infimum can be approached using at most three internal coordinates, or at most two when $m=M$.

**Proof.** If $\ell=0$, then $X=0$ and $D_X(F)=1$, so every transmitted power is one and (S4.4) is immediate. If $a=1$, then $F=1$ for every realization and $D_X(1)=\exp(-iX)$, so again every power is one. These two degenerate cases require no optimization. For the remaining proof assume $\ell>0$ and $a>1$.

The compact set $\mathcal F_\omega$ lies in the closed upper half-plane; its only real point is $a>0$. The denominator in (S4.3) cannot vanish for any $\operatorname{Im}F\ge 0$. One proof uses the homogeneous scattering problem: a zero denominator would give a nontrivial solution with purely outgoing exterior waves and no incoming wave. Multiplying

$$
u''+k_0^2Fu=0
$$

by $\overline u$ and integrating over the layer gives, after taking imaginary parts,

$$
k_0\bigl(|u(0)|^2+|u(\ell)|^2\bigr)
+k_0^2\Im F\int_0^\ell|u|^2\,dx=0.
\tag{S4.5}
$$

Here the outgoing boundary conditions are $u'(0)=-ik_0u(0)$ and $u'(\ell)=ik_0u(\ell)$. Both terms are nonnegative, so the boundary values and derivatives vanish and uniqueness of the second-order equation forces the solution to be zero, a contradiction. Thus $\mathscr T$ is continuous and positive on the compact set.

Its minimum there is the reciprocal of the finite positive maximum displayed in (S4.4). By S2, the actual scalar responses are dense in that compact set, so the infimum over actual finite devices equals the minimum over the closure. The constructive dimension bound in S2 supplies the asserted approximating devices. $\square$

This theorem converts an optimization over arbitrary internal dimension and noncommuting matrices into an exact scalar compact-set problem. It does not assert an elementary closed formula for the maximizing point of a transcendental function, nor that an extremizer has finite damping.

#### S5. Finite one-dimensional boundary optimization and quantifier limits

**Corollary S5.** If $\mathcal R_\omega$ has nonempty planar interior, the maximum in (S4.4) can be restricted to its boundary. That boundary consists of finitely many circular arcs and line segments with endpoints determined by the disk/half-plane intersections in S3. The exact optimum therefore reduces to finitely many maximizations of explicit continuous functions on compact one-dimensional intervals. If the closure is a line segment, optimize on that segment directly.

**Proof.** The function

$$
h\longmapsto D_X(a+(a-1)\Omega h)
$$

is entire. The maximum-modulus principle places its maximum on the boundary of the compact convex region when the interior is nonempty; if the function were constant, the same boundary restriction would still give the same value. The boundary description follows from S3. Parameterize each surviving circular arc by angle and each segment linearly. The image functions are continuous on their compact parameter intervals, and there are only finitely many boundary pieces after redundant/coincident constraints are removed. $\square$

The exact finite-dimensional reduction rests on the declared resource class and on fixed-frequency quantifiers:

- $m$, $M$, $\Lambda$, $a$, $\omega$, and layer thickness are fixed throughout each optimization.
- The result permits arbitrary finite internal dimension but **does not** bound the norm of the damping matrix. Its three-coordinate approximation may use unbounded damping along a sequence.
- All ports and matrices in the realization are real; complex vectors occur only in the resolvent energy identity.
- The theorem optimizes a **single observation frequency**. Choosing an optimal point of $\mathcal R_\omega$ independently at every frequency does not produce one device attaining a broadband optimum. A simultaneous multi-frequency attainable set is a separate problem.
- The physical target is actual power transmission of the stated homogeneous one-dimensional layer. No claim is made for arbitrary microstructure, variable modulus, finite-element lattices, multiple layers, oblique incidence, or absorption.
- The pointwise positive optimum does not contradict the earlier unrestricted logarithmic transmission-bandwidth counterexample. In particular, the fixed-frequency limit of very large damping and the high-frequency limit of a fixed device are different operations.

## 9. Relation to established results and remaining mathematical boundaries

### 9.1 Which ingredients are classical

The continuous-phase contour identity is part of passive-function sum-rule theory [R1,R2]. Such identities supply endpoint budgets; obtaining the complete region (V1) additionally requires all compressed budgets and a realization of every admissible vector. The exponential construction of a positive spectral response from a phase profile is classical spectral-shift theory [R7]. Positive Lorentz superposition and approximation are also established [R8]. The argument in V3–V5 uses these tools with the mechanical viscous numerator, exact endpoint masses, common relative damping at the approximation stage, and convergence of the whole negative-index vector.

Strong-loss projection is not new. Figotin and Welters give a Schur-factorized forced-admittance expansion with an inverse-loss remainder and a compressed limiting response away from the corresponding asymptotic resonances [R3, Proposition 21, Eqs. (124)–(125) in the cited preprint]. C3 is an explicit instance with a strictly positive baseline damping floor. The system-level statements developed from it are the arbitrary-floor finite-target synthesis, global sign-set convergence, and the exact resource-constrained conclusions.

The coefficient $\eta$ in C8 is the established $\mu$ of Jacob, Tretter, Trunk, and Vogt [R4, Eq. (9) of the cited preprint]. Their Proposition 7.4, under its self-adjoint normalized-damping assumption, gives a real-spectrum conclusion for $\mu\ge2$ and spectral enclosures for $0<\mu<2$. These concern the spectrum of the damped generator. C8 concerns the Hermitian effective-inertia response; C9 also includes a fixed host endpoint and a converse within the same stiffness-contrast class. The definition of $\eta$ and the earlier pencil-spectrum bounds are not claimed as contributions here.

The sharp coefficient $2\kappa^{1/4}/(\sqrt\kappa+1)$ is the classical Kantorovich/antieigenvalue constant applied to $K^{1/2}$ [R5]. The square-root chord and its two-endpoint weights are classical secant bounds [R6]. Q3 is elementary minimization of a convex quadratic. The result being asserted is the resulting exact finite-system envelope and feasibility criterion under the mechanical response and endpoint constraints, not a new general inequality or optimization algorithm.

The inverse-resolvent change of variables used in S1 is a standard numerical-range device: the identity expressing a numerical range of an inverse through a quotient involving the original operator appears explicitly in [R15, proof of Theorem 2]. The Cauchy–Schwarz estimate, endpoint moment bounds, Schur complementation, and maximum-modulus principle in S1–S5 are established tools. The conclusions proved here are the necessary-and-sufficient closure under the stated stiffness and damping constraints, its real-port realization with at most three coordinates, and the ensuing exact power optimization in the equal-modulus layer. No novelty claim is attached to the underlying identities or to the maximum-modulus principle itself.

### 9.2 Nearby mechanical and scattering questions

Classical damping theory already cautions that a square-root matrix comparison does not supply every scalar overdamping implication in a noncommuting system. Guo, Higham, and Tisseur explicitly discuss failure of a square-root sufficient criterion for hyperbolicity, citing earlier vibrating-system examples [R9]. Our finite example (C37)–(C38) concerns a different observable, the sign of the effective inertia. The exact observable, coordinate convention, and resource class matter in such a comparison.

Gondolo and Guevara Vasquez characterize and synthesize networks with fixed proportional Rayleigh coefficients [R12]. Their relation $C=\alpha K+\beta M$ is more specialized than the arbitrary positive quadratic Rayleigh function used here. Conversely, the present abstract generalized-coordinate realization does not provide their type of spatial network synthesis under graph and physical-component restrictions.

Matrix-valued oscillator representations have also been used to bound physical electromagnetic scattering operators [R13]. Constitutive negative-index measure is a different objective from scattering power. For acoustic layers, established transfer-matrix and causal-integral work includes thickness, impedances, constitutive assumptions, and the integration weight [R10,R11]. Recent acoustic sum rules directly relate integrated extinction to static mass and stiffness [R14]. P1–P4 make a limited connection for the stated scalar continuum and show why replacing its power observable by constitutive sign measure, or changing the integration weight, is not innocuous.

These comparisons identify the claim boundaries relative to the cited results. They are not an assertion of exhaustive priority over all literature. In particular, the equation and proposition numbering quoted for [R4] refers to the accessible preprint; the final journal article has a different title and was not assumed identical in all discussion and references.

### 9.3 Mathematical questions not resolved by the present theorems

The exact scalar power reduction in S4–S5 is also a fixed-frequency result. Optimizing the compact region independently at each frequency does not construct one device realizing those values simultaneously. Adding a uniform upper bound on the damping norm changes the admissible closure and requires a separate analysis. The complete vector region under a fixed finite stiffness interval or contrast cap remains undetermined here. C9 gives an exact nonempty-band boundary, while Q1–Q3 decide a selected-frequency event; pointwise feasible choices may compete when one finite system must cover many frequencies. Likewise, V1 does not quantify optimal dimension, maximum damping, or stiffness contrast at a prescribed distance from its boundary.

The dimension statement V7 is intentionally confined to flat constraint-compression targets. A lower bound for every transfer-equivalent approximate realization would require a separate argument. Manufacturing constraints, locality, geometry, and homogenization accuracy would further restrict the model. The finite-layer results depend on the specified exterior media and equal positive elastic moduli and do not constitute a general multidimensional scattering optimum.

## Bibliography

**[R1]** M. Gustafsson and D. Sjöberg, “Sum rules and physical bounds on passive metamaterials,” *New Journal of Physics* **12**, 043046 (2010). [DOI: 10.1088/1367-2630/12/4/043046](https://doi.org/10.1088/1367-2630/12/4/043046). [Author manuscript](https://lucris.lub.lu.se/ws/portalfiles/portal/6219945/1545311.pdf).

**[R2]** A. Bernland, A. Luger, and M. Gustafsson, “Sum rules and constraints on passive systems,” *Journal of Physics A: Mathematical and Theoretical* **44**, 145205 (2011). [DOI: 10.1088/1751-8113/44/14/145205](https://doi.org/10.1088/1751-8113/44/14/145205). [2010 author report](https://lucris.lub.lu.se/ws/portalfiles/portal/6129287/1581317.pdf).

**[R3]** A. Figotin and A. Welters, “Dissipative properties of systems composed of high-loss and lossless components,” *Journal of Mathematical Physics* **53**, 123508 (2012). [DOI: 10.1063/1.4761819](https://doi.org/10.1063/1.4761819). [Author preprint, arXiv:1201.4122](https://arxiv.org/pdf/1201.4122). The cited Proposition 21 and equation numbers refer to the inspected preprint, version 3.

**[R4]** B. Jacob, C. Tretter, C. Trunk, and H. Vogt, “Systems with strong damping and their spectra,” *Mathematical Methods in the Applied Sciences* **41**(16), 6546–6573 (2018). [DOI: 10.1002/mma.5166](https://doi.org/10.1002/mma.5166). [Earlier-title preprint, arXiv:1703.07447](https://arxiv.org/pdf/1703.07447); [institutional preprint bearing the final title](https://imacm.uni-wuppertal.de/fileadmin/imacm/preprints/2017/imacm_17_11.pdf). Equation (9) and Proposition 7.4 in the text refer to the cited arXiv preprint.

**[R5]** C. R. Rao, “Antieigenvalues and antisingularvalues of a matrix and applications to problems in statistics,” *Research Letters in the Information and Mathematical Sciences* **8**, 53–76 (2005). [Institutional full text](https://mro.massey.ac.nz/server/api/core/bitstreams/fe0d6b2c-7ac4-4a56-a584-e2d06b3c0893/content), especially §2.1, Eqs. (2.2)–(2.3).

**[R6]** M. Egozcue, L. Fuentes García, W.-K. Wong, and R. Zitikis, “The smallest upper bound for the pth absolute central moment of a class of random variables,” *The Mathematical Scientist* **37**(2), 125–131 (2012). [Author full text](https://caminos.udc.es/gmni/pdf/2012/The%20smallest%20upper%20bound.pdf), Eq. (2.2) and the two-endpoint equality distribution. The historical bound is attributed there to Edmundson and Madansky.

**[R7]** A. Poltoratski, “The Krein spectral shift and rank one perturbations of spectra,” *Algebra i Analiz* **10**(5), 143–183 (1998); English translation, *St. Petersburg Mathematical Journal* **10**(5), 833–859 (1999). [Author preprint, arXiv:math/9601206](https://arxiv.org/abs/math/9601206).

**[R8]** C. A. Dirdal and J. Skaar, “Superpositions of Lorentzians as the class of causal functions,” *Physical Review A* **88**, 033834 (2013). [DOI: 10.1103/PhysRevA.88.033834](https://doi.org/10.1103/PhysRevA.88.033834). [Author preprint](https://arxiv.org/pdf/1307.7540).

**[R9]** C.-H. Guo, N. J. Higham, and F. Tisseur, “Detecting and solving hyperbolic quadratic eigenvalue problems,” *SIAM Journal on Matrix Analysis and Applications* **30**(4), 1593–1613 (2009). [DOI: 10.1137/070704058](https://doi.org/10.1137/070704058). [Author full text](https://eprints.maths.manchester.ac.uk/1216/1/ght09.pdf), particularly the discussion on p. 1594.

**[R10]** A. N. Norris, “Integral identities for reflection, transmission, and scattering coefficients,” *Journal of the Acoustical Society of America* **144**(4), 2109–2115 (2018). [DOI: 10.1121/1.5058681](https://doi.org/10.1121/1.5058681). [Author full text](https://coewww.rutgers.edu/~norris/papers/2018_JASA_Int_identities_transmission.pdf).

**[R11]** Y. Meng, V. Romero-García, G. Gabard, J.-P. Groby, C. Bricault, S. Goudé, and P. Sheng, “Fundamental constraints on broadband passive acoustic treatments in unidimensional scattering problems,” *Proceedings of the Royal Society A* **478**, 20220287 (2022). [DOI: 10.1098/rspa.2022.0287](https://doi.org/10.1098/rspa.2022.0287). [Institutional full text](https://riunet.upv.es/server/api/core/bitstreams/9eef03bc-a9e1-43ac-a5c0-b552d9bd4594/content).

**[R12]** A. Gondolo and F. Guevara Vasquez, “Characterization and synthesis of Rayleigh damped elastodynamic networks,” *Networks and Heterogeneous Media* **9**(2), 299–314 (2014). [DOI: 10.3934/nhm.2014.9.299](https://doi.org/10.3934/nhm.2014.9.299). [Author full text](https://www.math.utah.edu/~fguevara/pubs/Gondolo_2014_CSR.pdf).

**[R13]** L. Zhang, F. Monticone, and O. D. Miller, “All electromagnetic scattering bodies are matrix-valued oscillators,” *Nature Communications* **14**, 7724 (2023). [DOI: 10.1038/s41467-023-43221-2](https://doi.org/10.1038/s41467-023-43221-2). [Author-hosted published text](https://millergroup.yale.edu/sites/default/files/files/2023_11-Zhang.pdf).

**[R14]** S. Qu, Z. Yu, E. Dong, M. Yang, and N. X. Fang, “Acoustic Analogy of Quantum Baldin Sum Rule for Optimal Causal Scattering,” *Physical Review Letters* **136**, 226902 (2026). [DOI: 10.1103/dbs8-g68w](https://doi.org/10.1103/dbs8-g68w). [Publisher full text](https://journals.aps.org/prl/pdf/10.1103/dbs8-g68w).


**[R15]** M.-T. Chien, “Numerical Range of Moore–Penrose Inverse Matrices,” *Mathematics* **8**(5), 830 (2020). [DOI: 10.3390/math8050830](https://doi.org/10.3390/math8050830). [Publisher full text](https://www.mdpi.com/2227-7390/8/5/830), proof of Theorem 2.
