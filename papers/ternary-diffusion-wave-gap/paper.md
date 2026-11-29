---
title: "Binary diffusion design and an unbounded wave–stationary threshold gap"
subtitle: "Three-species reaction systems with freely variable spatial scale"
author: "Produced by a collaborative research system"
date: "29 November 2026"
lang: en
---

## Abstract

How much diffusivity contrast is needed to destabilize a stable reacting
mixture depends on whether oscillatory modes are allowed. We prove that, for
every real three-dimensional reaction Jacobian and every finite contrast
budget, the largest spectral abscissa obtainable by positive diagonal
diffusion is attained using at most two diffusivities, provided the spatial
scale is free. The result covers the entire complex spectrum. Its main step
excludes a three-valued optimal Hopf point through an identity between a
restricted Hurwitz Hessian and the square of the difference of two directed
cycle products. We then give an explicit mass-action family for which the
globally optimized first-instability threshold is asymptotic to
$7.2761225525\ldots L$, while the globally optimized zero-eigenvalue threshold
is $4L^2-8+5/L+O(L^{-2})$. Both thresholds have exact one-variable variational
formulas and unique optimizing scales. Their ratio is unbounded even with
three species; every prescribed separation factor persists on a nonempty
open set of real reaction Jacobians. A rational counterexample shows that the binary theorem fails
if the wave number is held fixed. All assertions are linear stability results;
nonlinear pattern selection and higher-dimensional extensions are outside
the claims. The manuscript has not undergone external peer review and is not
claimed to have a completed proof-assistant formalization.

## 1. Question, scope, and relation to previous work

For a homogeneous equilibrium of a reaction–diffusion system, a Fourier mode
with squared wave number $q$ is governed by

$$
M(q,d)=J-q\operatorname{diag}(d_1,d_2,d_3),\qquad q\ge0,\quad d_i>0. \tag{1}
$$

We write $\alpha(M)=\max\{\operatorname{Re}\lambda:\lambda\in\sigma(M)\}$.
A matrix is Hurwitz when $\alpha(M)\lt 0$. Diffusion contrast is
$\kappa(d)=\max_i d_i/\min_i d_i$. Multiplying all diffusivities by a positive
constant can be absorbed into $q$. Thus the damping vector
$z=q d$ and its contrast are the natural design variables for nonzero modes.
This scale invariance is essential throughout the paper.

The stationary diffusive threshold studied by Haas and Goldstein [HG21]
measures a zero-real-eigenvalue onset. Their three-species numerical
optimization found binary optimal diffusivities; their broader work addresses
statistics and species-number effects in random systems. Wave instabilities
and their occurrence before stationary instabilities along selected diffusion
paths were already studied by Hata, Nakao and Mikhailov [HNM14]. General
existence criteria appear in Villar-Sepúlveda and Champneys [VC23], while
Piskovsky [P25] gives complete three-species tests for a prescribed diffusion
vector. These are antecedents, not claims made anew here.

The question here is a global optimization over all positive diffusion
vectors with a ratio budget. A real-axis vertex principle follows from
classical interval-matrix theory [R93]; multi-affine biochemical vertex
results are also available [BCCZ22]. They do not alone control a complex
conjugate pair. Additive diagonal stability over an unbounded orthant [C78,
WL01] and multiplicative Schur diagonal stability [F00] concern different
parameter sets. The claimed increment is the full-spectrum, finite-ratio,
free-scale theorem, together with an exact family showing that optimization
over all designs does not make stationary and wave thresholds comparable by
a universal factor.

We use “stationary threshold” exclusively for the existence of a zero
eigenvalue, and “first-instability threshold” for first contact with the
closed right half-plane. A neutral mode need not be strictly growing.
Neither notion by itself proves that a stable nonlinear spatial pattern
exists. All kinetic and diffusion parameters below are dimensionless after
choosing reference concentration, time, and length scales.

## 2. Main results

**Theorem 1 (full-spectrum binary design).** For every real $3\times3$ matrix
$J$ and every $R\ge1$,

$$
\max_{\substack{q\ge0\\d\in[1,R]^3}}
\alpha(J-q\operatorname{diag}d)
=
\max_{v\in\{1,R\}^3}\ \max_{q\ge0}
\alpha(J-q\operatorname{diag}v). \tag{2}
$$

Both maxima exist. No stability assumption on $J$ is needed. The two uniform
vertices contribute only the common $q=0$ value $\alpha(J)$; the other six
vertices give the nontrivial one-variable design searches.

**Theorem 2 (least contrast at first loss of stability).** Let $J$ be a real
Hurwitz $3\times3$ matrix and define, with $\inf\varnothing=+\infty$,

$$
R_*(J)=\inf\{\kappa(z):z\in(0,\infty)^3,
                 \ \alpha(J-\operatorname{diag}z)\ge0\}. \tag{3}
$$

If finite, $R_*(J)>1$, the infimum is attained, and an attaining vector has
exactly two distinct entries. Its matrix has spectral abscissa zero. The
infimum obtained by replacing $\ge0$ with $>0$ is the same; it is not asserted
to be attained in the strictly unstable set. For every $R>R_*(J)$, an exactly
$R$-contrast binary vector gives strict instability.

For the second result, consider the rational matrix family

$$
J_L=\begin{pmatrix}
1&-L&5L\\
L&1&0\\
-1&0&-L
\end{pmatrix},\qquad L\ge3. \tag{4}
$$

“Rational” means that its entries are rational whenever $L$ is rational.
The family is diagonally similar to one with opposite off-diagonal pairs
$\pm L$ and $\pm\sqrt{5L}$; the similarity commutes with every diagonal
diffusion matrix. We use (4) to avoid radicals in reproduction certificates.

Define

$$
R_{\rm all}(L)=R_*(J_L),\qquad
R_{\rm stat}(L)=\inf\{\kappa(z):z>0,
                         \det(\operatorname{diag}z-J_L)=0\}. \tag{5}
$$

**Theorem 3 (exact thresholds and their unbounded separation).** For every
$L\ge3$, $J_L$ is Hurwitz, and

$$
R_{\rm all}(L)=\min_{x>2}
\left\{\frac{2(x^2+1)[L(x-1)+1]}{2x^2-5x+2}-1\right\}, \tag{6}
$$

$$
R_{\rm stat}(L)=\min_{0\lt t\lt 1}
\left\{\frac{L^2-4}{t}+\frac{L^2}{1-t}+\frac5{L+t}\right\}. \tag{7}
$$

Each minimum is attained at a unique point. The first is a wave onset with
diffusion direction $(1,1,R_{\rm all})$; the second has damping
$(R_{\rm stat}t_L,t_L,t_L)$, where $t_L$ minimizes (7). In particular,

$$
R_{\rm all}(L)\lt 8L\lt R_{\rm stat}(L). \tag{8}
$$

Let $x_*>2$ be the unique root on that interval of

$$
p(x)=2x^4-10x^3+9x^2-3=0,
\qquad
c_* = \frac{2(x_*^2+1)(x_*-1)}{2x_*^2-5x_*+2}. \tag{9}
$$

Then

$$
\begin{aligned}
x_*&=3.8603873137\ldots, & c_*&=7.2761225525\ldots,\\
R_{\rm all}(L)&=c_*L+O(1), &
R_{\rm stat}(L)&=4L^2-8+5/L+O(L^{-2}),\\
\frac{R_{\rm stat}(L)}{R_{\rm all}(L)}
&\sim\frac4{c_*}L\longrightarrow\infty.
\end{aligned} \tag{10}
$$

The exact definition (9), rather than its decimal approximation, determines
the constant. A useful finite-$L$ enclosure is

$$
c_*L\le R_{\rm all}(L)\le c_*L+
\frac{5x_*}{2x_*^2-5x_*+2}. \tag{11}
$$

The family has an explicit mass-action realization at a positive equilibrium
(Section 7). This is a local kinetic realization, not an assertion of a
particular experimental chemistry or microscopic thermodynamic mechanism.

![Thresholds computed from the exact scalar formulas. Dashed curves show the leading asymptotic laws; numerical values illustrate the analytic results.](figures/threshold_gap.png)

## 3. Three algebraic ingredients

### 3.1 Cubic Hurwitz conditions and diagonal damping

For a real $3\times3$ matrix $M$ with diagonal entries $-b_1,-b_2,-b_3$, put

$$
\begin{gathered}
s=b_1+b_2+b_3,\qquad p_{ij}=M_{ij}M_{ji},\\
U=M_{12}M_{23}M_{31},\quad V=M_{13}M_{32}M_{21},\quad T=U+V.
\end{gathered}
$$

Expanding $\det(\lambda I-M)=\lambda^3+s\lambda^2+B\lambda+C$ gives

$$
\begin{aligned}
B&=b_1b_2+b_1b_3+b_2b_3-p_{12}-p_{13}-p_{23},\\
C&=b_1b_2b_3-b_1p_{23}-b_2p_{13}-b_3p_{12}-T,\\
H:=sB-C
&=(b_1+b_2)(b_1+b_3)(b_2+b_3)\\
&\quad-p_{12}(b_1+b_2)-p_{13}(b_1+b_3)
       -p_{23}(b_2+b_3)+T.
\end{aligned} \tag{12}
$$

The classical cubic Routh–Hurwitz criterion is $s,B,C,H>0$. Equivalently it
is enough to require $s,C,H>0$, since $B=(H+C)/s$. If $s,B,C>0$ and $H=0$,
the polynomial factors as $(\lambda+s)(\lambda^2+B)$, giving a simple
imaginary pair and a negative real root. In a neighborhood where $s,B,C$
remain positive, $\alpha(M)\le0$ is equivalent to $H\ge0$. For example, a
cubic with positive coefficients has no nonnegative real root; when $H\lt 0$
its unstable roots are a complex conjugate pair. These standard criteria
also underlie the prescribed-diffusivity tests in [P25].

Differentiating (12) with respect to the diagonal damping gives

$$
\partial_iH=s^2-b_i^2-\sum_{j\ne i}p_{ij},
\qquad \sum_i\partial_iH=2(s^2+B), \tag{13}
$$

$$
\tfrac12\nabla^2 H=
\begin{pmatrix}s-b_1&s&s\\s&s-b_2&s\\s&s&s-b_3\end{pmatrix}. \tag{14}
$$

These formulas impose no sign restriction on the individual $b_i$.

### 3.2 The classical real-axis vertex fact

**Lemma 4.** Let $J$ be any real $n\times n$ matrix, $a\le b$, and
$z\in[a,b]^n$. If $J-\operatorname{diag}z$ has a real eigenvalue $\ell$,
then some $v\in\{a,b\}^n$ makes $J-\operatorname{diag}v$ have a real
eigenvalue at least $\ell$.

**Proof.** For fixed real $\ell$,
$f(z)=\det(\ell I-J+\operatorname{diag}z)$ is affine in each coordinate.
Repeated linear interpolation writes its value as a convex combination of
the vertex values. Since $f(z)=0$, at least one vertex satisfies $f(v)\le0$.
The monic real polynomial $u\mapsto\det(uI-J+\operatorname{diag}v)$ tends to
$+\infty$ as $u\to+\infty$. The intermediate value theorem gives a root
$u\ge\ell$. The degenerate box $a=b$ is immediate. $\square$

This proof is included to make the paper self-contained. The real-axis
vertex content is classical [R93, BCCZ22] and is not counted as a new theorem.
It does not imply a statement about the rightmost complex eigenvalue at a
fixed spatial scale.

### 3.3 The Hopf saddle identity

**Lemma 5.** Suppose the quantities in (12) satisfy $H=0$ and

$$
\nabla H=(r c,0,-c),\qquad r>1,\quad c>0.
$$

Let

$$
K=(s-b_2)\big[(1+r)^2s-b_1-r^2b_3\big]-(1+r)^2s^2. \tag{15}
$$

Then

$$
(U-V)^2+c^2K+\frac{c^3(r-1)(r+1)^2}{2}=0,
\qquad
K\le-\frac{c(r-1)(r+1)^2}{2}\lt 0. \tag{16}
$$

**Proof.** Solve the three linear equations (13) for the pair products:

$$
\begin{aligned}
p_{12}&=b_1b_2+b_3s-(r+1)c/2,\\
p_{13}&=b_1b_3+b_2s-(r-1)c/2,\\
p_{23}&=b_2b_3+b_1s+(r+1)c/2.
\end{aligned} \tag{17}
$$

Equation $H=0$ gives

$$
T=p_{12}(b_1+b_2)+p_{13}(b_1+b_3)+p_{23}(b_2+b_3)
 -(b_1+b_2)(b_1+b_3)(b_2+b_3). \tag{18}
$$

Substitute (17)–(18) and $s=b_1+b_2+b_3$ into $T^2-4p_{12}p_{13}p_{23}$.
Collecting the terms in $c$ yields

$$
T^2-4p_{12}p_{13}p_{23}
=-c^2\{(s-b_2)[(1+r)^2s-b_1-r^2b_3]-(1+r)^2s^2\}
 -\tfrac12 c^3(r-1)(r+1)^2.
$$

All terms independent of $c$ and linear in $c$ cancel. This is a polynomial
identity, so it remains valid when some off-diagonal entries or pair products
vanish. For the actual real matrix, $UV=p_{12}p_{13}p_{23}$ and $U+V=T$;
therefore the left side is $(U-V)^2\ge0$. Dividing by $c^2$ proves (16).
$\square$

The matrix of half the Hessian (14) restricted to the independent directions
$e_2$ and $w=(1,0,r)$ is

$$
\begin{pmatrix}
s-b_2&(1+r)s\\
(1+r)s&(1+r)^2s-b_1-r^2b_3
\end{pmatrix}. \tag{19}
$$

Its determinant is exactly $K$. Hence (16) excludes a local minimum on that
two-dimensional affine surface. A symbolic script checks the displayed
identities exactly; the proof itself is the substitution (17)–(18) and the
real-cycle relation, not a floating-point fit.

## 4. Proof of the universal binary theorem

### 4.1 Attainment and marginality

Assume $J$ is Hurwitz and (3) is finite. Choose one feasible finite contrast
upper bound $R_0$. Write any relevant damping as $z=t d$, where
$t=\min_i z_i>0$, $\min_i d_i=1$, and $d_i\in[1,R_0]$.

For every such $d$, the numerical-range estimate gives

$$
\alpha(J-t\operatorname{diag}d)
\le \lambda_{\max}\big((J+J^{\mathsf T})/2\big)-t. \tag{20}
$$

Indeed, take a complex unit right eigenvector, multiply the eigenvalue
equation by its conjugate transpose, and take real parts. Thus feasible $t$
are bounded above. At the other end, Hurwitz stability is open, and
$t\operatorname{diag}d\to0$ uniformly on the compact shape set as $t\downarrow0$.
Consequently all sufficiently small $t$ are stable, so feasible $t$ are
bounded away from zero. This uses continuity of polynomial roots, hence of
the spectral abscissa. It does not use a smallest-singular-value bound,
which would only exclude a zero eigenvalue and would miss a nonzero
imaginary eigenvalue.

A minimizing sequence for (3) therefore lies in a compact set after passing
to a tail. A convergent subsequence yields an attaining $z$, by continuity.
Contrast one is impossible because $J-tI$ is Hurwitz for every $t>0$.
Thus $r:=R_*(J)>1$.

At any contrast minimizer, $\alpha(J-\operatorname{diag}z)=0$. Otherwise,
adding the positive number $\alpha(J-\operatorname{diag}z)$ to every damping
entry shifts the spectrum left to marginality and strictly decreases
$(\max z_i+\alpha)/(\min z_i+\alpha)$. This contradicts minimality.
The same argument shows that every damping vector of contrast exactly $r$
has spectral abscissa at most zero.

### 4.2 Stationary and oscillatory boundary points

If a minimizing matrix has a zero eigenvalue, Lemma 4 with the box
$[\min z_i,\max z_i]^3$ supplies a binary vertex with a nonnegative real
eigenvalue and contrast at most $r$. It cannot be uniform, since scalar
damping is stable. Minimality makes it an attaining binary witness. This
argument also covers multiple or defective zero eigenvalues.

Otherwise a real three-dimensional marginal matrix must have spectrum
$\{-s,+i\omega,-i\omega\}$ with $\omega>0$. Here
$s=-\operatorname{tr}(J)+\sum_i z_i>0$. All three eigenvalues are distinct;
there is no missing Jordan degeneracy or zero-frequency endpoint.

Suppose its damping is genuinely three-valued. Relabel coordinates so that
$z=(t,u,rt)$ with $0\lt t\lt u\lt rt$. In a neighborhood of this point, the vectors
$(a,b,ra)$ with $0\lt a\lt b\lt ra$ all have contrast $r$, hence spectral abscissa
at most zero. Their cubic coefficients $s,B,C$ stay positive. Section 3.1
then implies that $H\ge0$ on this local affine surface, with $H=0$ at the
point. The first-order conditions are

$$
\partial_2H=0,\qquad \partial_1H+r\partial_3H=0.
$$

Since (13) gives $\sum_i\partial_iH=2(s^2+B)>0$, they force

$$
\nabla H=(rc,0,-c),\qquad c=\frac{2(s^2+B)}{r-1}>0. \tag{21}
$$

The half-Hessian determinant on the surface is (15). Lemma 5 makes it
negative, contradicting the necessary positive-semidefinite Hessian at a
local minimum. Therefore a three-valued Hopf minimizer is impossible.
This proves the attained binary statement in Theorem 2 without assuming a
generic crossing or negative individual diagonal entries of $J$.

### 4.3 Strict instability and exact contrast extension

Write a binary marginal vector as
$z=t[\mathbf1+(r-1)\mathbf1_S]$, where $S$ is nonempty and proper. For any
$R>r$, put $u=t(r-1)/(R-1)$. Then

$$
u[\mathbf1+(R-1)\mathbf1_S]=z-(t-u)\mathbf1. \tag{22}
$$

All new damping entries are positive, the contrast is exactly $R$, and the
spectrum shifts right by $t-u>0$. Thus strict instability occurs at every
larger contrast and its infimum is $r$. Strict instability at $r$ itself
would contradict the marginality argument. Theorem 2 follows.

### 4.4 From the threshold theorem to the growth envelope

For fixed $R$, continuity and (20) make the maxima in (2) exist: uniformly in
the diffusion box, the spectral abscissa tends to $-\infty$ as $q\to\infty$,
while $q=0$ supplies a finite common value. For $R=1$, (2) is immediate.
Let $R>1$, and denote the right side of (2) by $m$. It is at least
$\alpha(J)$. If some choice on the left had value larger than $m$, choose
a real $a$ strictly between the two values. Then $J-aI$ is Hurwitz and the
same interior damping destabilizes it. Its finite minimum contrast is at
most $R$. Theorem 2 supplies a binary marginal vector at contrast $r\le R$.
If $r\lt R$, use (22) to extend it to exactly $R$, shifting its spectrum right;
if $r=R$, use it directly. The resulting endpoint diffusion direction makes
the original $J$ have spectral abscissa at least $a>m$, a contradiction.
This proves Theorem 1.

## 5. Globally optimized stationary threshold of the family

For (4), direct expansion yields

$$
\det(\lambda I-J_L)
=\lambda^3+(L-2)\lambda^2+(L^2+3L+1)\lambda+L(L^2-4), \tag{23}
$$

and $H=(L-2)(L+1)$. Thus $J_L$ is Hurwitz for $L>2$. For positive damping,
the zero-root determinant is

$$
C(z)=(L+z_3)[(z_1-1)(z_2-1)+L^2]+5L(z_2-1). \tag{24}
$$

We prove the exact global reduction (7), rather than merely optimizing a
selected ray. First suppose $z_2\ge1$ and $C(z)=0$. Equality at $z_2=1$ is
impossible. For $z_2>1$, (24) forces $z_1\lt 1$ and
$(1-z_1)(z_2-1)>L^2$. If $\kappa(z)=R$, then $z_2\le Rz_1$, and completing
the square gives

$$
(1-z_1)(z_2-1)\le (1-z_1)(Rz_1-1)
\le\frac{(R-1)^2}{4R}. \tag{25}
$$

Hence $R>(L+\sqrt{L^2+1})^2>4L^2$. This branch cannot minimize: the explicit
construction below at $t=1/2$ has contrast less than $4L^2$.

Now let $z_2\lt 1$ and $C(z)=0$. Then

$$
L^2=(1-z_2)\left[z_1-1+\frac{5L}{L+z_3}\right]. \tag{26}
$$

The bracket is positive. Put $t=\min_i z_i\in(0,1)$ and $R=\kappa(z)$.
Using $z_1\le Rt$, $z_2\ge t$, and $z_3\ge t$ in (26) gives

$$
L^2\le(1-t)\left[Rt-1+\frac{5L}{L+t}\right].
$$

Rearrangement yields

$$
R\ge F_L(t):=
\frac{L^2-4}{t}+\frac{L^2}{1-t}+\frac5{L+t}. \tag{27}
$$

Conversely every $t\in(0,1)$, with $R=F_L(t)$ and $z=(Rt,t,t)$, makes (24)
zero by substitution. For $L\ge3$, $R>1$, so this vector really has contrast
$R$. The function tends to infinity at both endpoints, and

$$
F_L''(t)=\frac{2(L^2-4)}{t^3}+
          \frac{2L^2}{(1-t)^3}+\frac{10}{(L+t)^3}>0. \tag{28}
$$

Thus its minimizer $t_L$ is unique. This proves (7).

The first two terms of (27) attain their minimum at

$$
t_0=\frac{\sqrt{L^2-4}}{L+\sqrt{L^2-4}},
\qquad \min\left[\frac{L^2-4}{t}+\frac{L^2}{1-t}\right]
=(L+\sqrt{L^2-4})^2. \tag{29}
$$

The remaining term is positive, and evaluation at $1/2$ gives the convenient
bracket

$$
(L+\sqrt{L^2-4})^2
\lt R_{\rm stat}(L)
\le4L^2-8+\frac5{L+1/2}. \tag{30}
$$

For the asymptotic expansion, $F_L'(t_0)\lt 0$ and
$F_L'(1/2)=16-5/(L+1/2)^2>0$. Thus $t_0\lt t_L\lt 1/2$.
Equation (28) is bounded below by a positive constant times $L^2$, uniformly
on $(0,1)$ for $L\ge3$. The mean value theorem applied between $t_0$ and
$t_L$, with $|F_L'(t_0)|=5/(L+t_0)^2=O(L^{-2})$, gives

$$
t_L-t_0=O(L^{-4}),\qquad
t_L=\tfrac12-\frac1{2L^2}+O(L^{-4}). \tag{31}
$$

The change in the first two terms of (27) between $t_0$ and $t_L$ is
$O(L^{-6})$, by Taylor's theorem on a fixed neighborhood of $1/2$.
Expanding (29) and $5/(L+t_L)$ therefore gives the stationary expansion in
(10). This reasoning controls the optimizer; it does not mistake evaluation
at $t=1/2$ for the exact optimum.

## 6. Globally optimized wave threshold of the family

For $M=J_L-q\operatorname{diag}d$, put
$b_1=qd_1-1$, $b_2=qd_2-1$, and $b_3=L+qd_3$. Its Hurwitz determinant is

$$
H=(b_1+b_2)(b_1+b_3)(b_2+b_3)
       +L^2(b_1+b_2)+5L(b_1+b_3). \tag{32}
$$

The trace coefficient $s=L-2+q\sum_i d_i$ is always positive. By Theorem 2,
a first instability has a binary witness. Uniform diffusion is stable.
The five nonuniform directions other than $(1,1,R)$ have $H(q)>0$ for all
$q\ge0$, all $R\ge1$, and all $L\ge3$. Here is an explicit coefficient
certificate, writing $H=h_0+h_1q+h_2q^2+h_3q^3$ and
$h_0=(L-2)(L+1)>0$.

| Direction $d$ | $h_1$ |
|:---|:---|
| $(1,R,1)$ | $R(2L^2-4L+3)+2L^2+2L+7$ |
| $(R,1,1)$ | $R(2L^2+L+3)+2L^2-3L+7$ |
| $(1,R,R)$ | $R(2L^2-3L+7)+2L^2+L+3$ |
| $(R,1,R)$ | $R(2L^2+2L+7)+2L^2-4L+3$ |
| $(R,R,1)$ | $R(4L^2-3L+6)+L+4$ |

For the first two rows, $h_2=(R+1)[(L-1)R+3L-7]$ and
$h_3=2(R+1)^2$. For the next two, $h_2=(R+1)[(3L-7)R+L-1]$ and
$h_3=2R(R+1)^2$. For the last,
$h_2=2(R+1)[(2L-3)R-1]$ and $h_3=2R(R+1)^2$.
Every displayed coefficient is strictly positive in the stated range.
These five rays may eventually lose stability through $C=0$, but cannot
have an earlier Hopf boundary.

It remains to analyze $d=(1,1,R)$. In this direction (24) is positive for
all $q\ge0$: for $q\ge1$ the first term is strictly positive and the
second is nonnegative; for $0\le q\lt 1$ it exceeds
$L(L^2-5)>0$. Thus $H=0$ is a genuine Hopf boundary. At $q=1/2$ and $R=8L$,

$$
B=L^2+\tfrac14,\quad
C=5L(L^2-\tfrac14),\quad
H=-L^2+\tfrac52 L-\tfrac14\lt 0. \tag{33}
$$

This is strict wave instability for $L\ge3$. Continuity and stability at
$R=1$ imply a wave threshold strictly below $8L$. Meanwhile (30) gives
$R_{\rm stat}>8L$: indeed $\sqrt{L^2-4}>L-1$ for $L\ge3$, and
$(2L-1)^2>8L$ there. Therefore the globally first instability must be on
the high-third-diffusivity wave branch. This uses both the universal binary
theorem and the exclusion of every competing branch.

For $q\ge1$, (32) is positive on the remaining branch. For $0\lt q\lt 1$, set

$$
x=\frac{L-1+(R+1)q}{L}.
$$

Then

$$
\frac{H}{L^2}=5x-2(1-q)(x^2+1),
\qquad H=0\ \Longleftrightarrow\
q=\frac{2x^2-5x+2}{2(x^2+1)}. \tag{34}
$$

We have $x>1-1/L>1/2$. Positivity of $q$ in (34) forces $x>2$.
Conversely every $x>2$ produces $0\lt q\lt 1$ and the positive contrast in (6).
This proves the exact formula (6), including that no scale escapes to zero
or infinity in its minimum.

For uniqueness and asymptotics, define $D(x)=2x^2-5x+2$ and

$$
a(x)=\frac{2(x^2+1)(x-1)}{D(x)},\qquad
b(x)=\frac{5x}{D(x)}.
$$

The objective in (6) is $L a(x)+b(x)$. It diverges at both endpoints of
$(2,\infty)$, and

$$
a'(x)=\frac{2p(x)}{D(x)^2},\qquad
b'(x)=-\frac{10(x^2-1)}{D(x)^2}. \tag{35}
$$

Since $p'(x)=2x(4x-3)(x-3)$, $p$ is negative on $(2,3]$ and strictly
increasing from $p(3)=-30$ to infinity on $(3,\infty)$. Thus its unique
zero $x_*>2$ minimizes $a$, proving (9). The derivative of the finite-$L$
objective has the sign of

$$
P_L(x)=L p(x)-5(x^2-1),\qquad
P_L'(x)=2x\{L(4x-3)(x-3)-5\}. \tag{36}
$$

It is negative on $(2,3]$, continues decreasing until a single point
greater than three, then strictly increases to infinity. Hence it has a
unique zero $x_L>x_*$, the unique minimum in (6). The positivity of $b$
and evaluation at $x_*$ give (11), so $R_{\rm all}/L\to c_*$.
The roots $x_L$ stay bounded, for example below five for $L\ge3$.
Equation (36), divided by $L$, then shows $x_L\to x_*$, and (34) yields

$$
q_L\longrightarrow q_*=
1-\frac{5x_*}{2(x_*^2+1)}=0.3931197273\ldots. \tag{37}
$$

Combining this with Section 5 completes Theorem 3. The stationary cost is
quadratic because suppressing the strong two-species rotational coupling
requires a different diffusion design. The wave design instead makes the
third species fast and loses damping of a complex pair at a linear contrast
cost. The exact global optimization, not this interpretation alone, proves
the unbounded separation.

![Dispersion curves for the two optimal designs at L = 10. The wave and stationary curves touch zero at different contrast budgets; the dashed curve is strictly unstable.](figures/dispersion_example.png)

### 6.1 Robust separation under kinetic perturbations

The divergence in Theorem 3 persists under small perturbations of the reaction Jacobian at each prescribed separation factor. The following corollary is a continuity consequence of the family construction, rather than a separate mechanism for diffusion-driven instability.

For a general real Hurwitz matrix $J\in\mathbb R^{3\times3}$, extend the notation by

$$
R_{\rm all}(J)=R_*(J),\qquad
R_{\rm stat}(J)=\inf\{\kappa(z):z\in(0,\infty)^3,
                    \det(\operatorname{diag}z-J)=0\},
$$

with $\inf\varnothing=+\infty$.

**Corollary 6 (open sets with arbitrarily large threshold gaps).** For every real $G>1$, there is a nonempty open set $U\subset\mathbb R^{3\times3}$ such that every $J\in U$ is Hurwitz and

$$
1\lt R_{\rm all}(J)\lt \infty,\qquad
R_{\rm stat}(J)\lt \infty,\qquad
R_{\rm stat}(J)>G R_{\rm all}(J).
$$

More specifically, one may take a sufficiently small open neighborhood of $J_L$, with $L=2G+2$, for which

$$
1\lt R_{\rm all}(J)\lt 8L,\qquad
8GL\le R_{\rm stat}(J)\le4L^2.
$$

**Proof.** Fix $G>1$, and set $L=2G+2$, $A=8L$, and $B=GA$. The stationary lower bound from Section 5 gives

$$
R_{\rm stat}(J_L)>(2L-1)^2>B,
\qquad (2L-1)^2-8GL=8G+9>0.
$$

We first prove that all zero eigenvalues at contrast at most $B$ remain excluded in a neighborhood of $J_L$. Every positive damping vector of such contrast has the representation $z=td$, where

$$
t=\min_i z_i>0,\qquad
d\in D_B:=\{d\in[1,B]^3:\min_i d_i=1\}.
$$

The set $D_B$ is compact. Choose $\varepsilon>0$ so that every real matrix within operator norm $\varepsilon$ of $J_L$ is Hurwitz. Put $\tau=\varepsilon/(4B)$. If $\|J-J_L\|_2\lt \varepsilon/4$ and $0\le t\le\tau$, then

$$
\|J-t\operatorname{diag}d-J_L\|_2
\le\|J-J_L\|_2+tB\lt \varepsilon.
$$

Thus these small-scale matrices are Hurwitz uniformly in $d$. Write $\operatorname{sym}J=(J+J^{\mathsf T})/2$. On the same neighborhood, the numerical-range bound gives

$$
\alpha(J-t\operatorname{diag}d)
\le\lambda_{\max}(\operatorname{sym}J_L)
       +\varepsilon/4-t.
$$

Choose $T>\max\{\tau,\lambda_{\max}(\operatorname{sym}J_L)+\varepsilon/4\}$. The matrices are then Hurwitz for every $t\ge T$. On the remaining compact set $[\tau,T]\times D_B$, the determinant

$$
\det(t\operatorname{diag}d-J_L)
$$

never vanishes, since $B\lt R_{\rm stat}(J_L)$. Its absolute value therefore has a positive minimum. By uniform continuity, after shrinking the neighborhood of $J_L$, this absolute value remains bounded away from zero for all $(t,d)$ in that compact set and all $J$ in the neighborhood. Combining the three scale ranges excludes every positive zero-root damping with contrast at most $B$. Consequently,

$$
R_{\rm stat}(J)\ge B.
$$

This conclusion is deliberately non-strict: exclusion of a set of attained contrasts alone would not justify a strict inequality for its infimum.

Next use the fixed wave witness $z_A=(1/2,1/2,4L)$. At $J_L$, its characteristic coefficients satisfy

$$
s=5L-1>0,\quad B_{\rm char}=L^2+\tfrac14>0,\quad
C=5L(L^2-\tfrac14)>0,\quad
H=-L^2+\tfrac52L-\tfrac14\lt 0.
$$

Here $B_{\rm char}$ denotes the coefficient of $\lambda$ in the monic cubic characteristic polynomial, to distinguish it from the contrast budget $B$. The strict signs give a complex-conjugate unstable pair and persist under sufficiently small perturbations of $J$. Hence
$\delta(J):=\alpha(J-\operatorname{diag}z_A)>0$ there. Adding $\delta(J)$ to every entry of $z_A$ shifts the entire spectrum left by exactly $\delta(J)$ and gives a marginal vector of contrast

$$
\frac{4L+\delta(J)}{1/2+\delta(J)}\lt 8L=A.
$$

It follows that $R_{\rm all}(J)\lt A$. Theorem 2 supplies $R_{\rm all}(J)>1$ on the Hurwitz neighborhood.

Finally, finiteness of the stationary threshold must also persist; it does not follow from the preceding exclusion argument. At the fixed positive vector $z_S=(2L^2,1/2,1/2)$,

$$
\det(-J_L)=L(L^2-4)>0,\qquad
\det(\operatorname{diag}z_S-J_L)=\tfrac14-2L\lt 0.
$$

Both strict signs persist on a smaller neighborhood. For each such $J$, the intermediate value theorem applied to

$$
q\longmapsto\det\bigl(q\operatorname{diag}(4L^2,1,1)-J\bigr),
\qquad 0\le q\le\tfrac12,
$$

produces a zero at some $q\in(0,1/2)$. Its damping is positive and has contrast $4L^2$, so $R_{\rm stat}(J)\le4L^2\lt \infty$.

The intersection of the finitely many open neighborhoods used above is a nonempty open set $U$ containing $J_L$. For every $J\in U$,

$$
R_{\rm stat}(J)\ge B=GA>G R_{\rm all}(J),
$$

which proves the claim. $\square$

The quantifiers are $\forall G>1\,\exists U\ne\varnothing\,\forall J\in U$. The proof gives no radius uniform in $G$ or $L$, and makes no assertion about the fraction of kinetic parameter space occupied by $U$. Nor does it assert that one fixed ten-reaction topology realizes every matrix in $U$. The explicit ten-reaction realization remains the statement about the family $J_L$. The result concerns linear onset with freely variable spatial scale; it does not imply near-equal diffusivities, nonlinear pattern stability, or a single optimizing wave branch throughout the neighborhood.

## 7. An explicit mass-action realization

Let $u=(u_1,u_2,u_3)$ denote dimensionless concentrations and define

$$
\begin{aligned}
f_1(u)&=u_1^2-Lu_1u_2+5Lu_1u_3-(1+4L)u_1,\\
f_2(u)&=Lu_1u_2+u_2^2-(L+1)u_2,\\
f_3(u)&=-u_1u_3-Lu_3^2+(L+1)u_3.
\end{aligned} \tag{38}
$$

Equivalently $f_i(u)=u_i\sum_j(J_L)_{ij}(u_j-1)$, so $f(\mathbf1)=0$
and $Df(\mathbf1)=J_L$. The nonnegative orthant is invariant for local
classical ODE solutions, because every $f_i$ vanishes on $u_i=0$.
The equilibrium is strictly positive and locally asymptotically stable for
the reaction-only ODE. The following reactions give exactly (38), under the
mass-action convention that the displayed rate is the rate constant times
the reactant concentration monomial.

| Reaction | Rate constant |
|:---|---:|
| $2X_1\to3X_1$ | $1$ |
| $X_1+X_2\to X_2$ | $L$ |
| $X_1+X_3\to2X_1+X_3$ | $5L$ |
| $X_1\to\varnothing$ | $1+4L$ |
| $X_1+X_2\to X_1+2X_2$ | $L$ |
| $2X_2\to3X_2$ | $1$ |
| $X_2\to\varnothing$ | $L+1$ |
| $X_1+X_3\to X_1$ | $1$ |
| $2X_3\to X_3$ | $L$ |
| $X_3\to2X_3$ | $L+1$ |

All rates are positive. The reactant molecularity is at most two; some
product complexes have molecularity three. Consequently this should not be
described as a binary-complex network. The construction is not asserted to
be detailed-balanced, globally bounded, or a validated elementary chemical
mechanism. Adding independent diagonal diffusion to (38) gives precisely
the linear problem (1) near $u=\mathbf1$. Only that local linear claim is
needed for Theorem 3.

## 8. Why the spatial-scale assumption cannot be dropped

Consider the rational Hurwitz matrix

$$
J=\begin{pmatrix}
-499/1000&1&-16/81\\
4&-999/1000&1\\
-81/4&-10&-999/1000
\end{pmatrix}. \tag{39}
$$

Fix $q=1$ and the diffusion box $[1/1000,1001/1000]^3$. At all eight
endpoint vertices, the three cubic coefficients and $H$ are strictly
positive; the least vertex value of $H$ is $49/324$. For the original
matrix, $H=1323889919/10125000000>0$, and its three coefficients are
positive as well. However, the strictly interior vector

$$
d=(501/1000,2/1000,2/1000)
$$

has positive cubic coefficients and

$$
H(J-\operatorname{diag}d)
=-12990594919/40500000000\lt 0. \tag{40}
$$

It therefore has an unstable complex pair, despite stability of every
fixed-$q$ corner. It has no nonnegative real eigenvalue, consistently with
Lemma 4. The complete rational coefficient table is in the reproduction
output. This is a counterexample to a fixed-scale spectral vertex principle,
not to Theorem 1: the binary witness supplied there may use another $q$.

## 9. Interpretation, limitations, and reproducibility

Theorem 1 turns the optimization over three positive diffusion coefficients
and a free spatial scale into six scalar searches and a baseline value.
It applies to nonnormal real Jacobians and includes both stationary and
oscillatory spectra. It does not assert pointwise vertex optimality at a
given $q$, nor does it apply unchanged to a prescribed discrete Laplacian
spectrum, a bounded wave-number interval, a fixed total diffusion budget,
cross diffusion, or four or more species.

The actual first-instability cost in this family also diverges with $L$.
The ratio separation does not show that nearly equal diffusivities, or a
particular experimentally accessible small contrast, suffice for instability.

Theorem 3 shows a precise limitation of stationary thresholds as measures
of *all* linear instability: even after allowing every positive diffusion
design, their overestimate can be arbitrarily large in a fixed three-species
kinetic construction. This does not contradict the stationary question in
[HG21], nor is it a new discovery that wave onset may precede stationary
onset along a selected path [HNM14]. The stronger claim is the exact global
cost comparison (6)–(10).

The positive-real-eigenvalue version of the stationary problem has the same
infimum as (5). A real positive eigenvalue can be shifted to zero by adding
its value to all damping entries, reducing contrast; conversely subtracting
a sufficiently small common damping at a zero root creates a positive real
eigenvalue with a contrast tending down to the boundary. Neither statement
identifies strict growth with neutral onset at the exact boundary.

All proofs above are analytic. The accompanying scripts verify the cycle
identity, characteristic coefficients, five-ray positivity certificates,
stationary substitutions, mass-action Jacobian, and fixed-scale example
with exact symbolic or rational arithmetic. Numerical minimization and
plots illustrate the exact formulas and are explicitly not proofs of
universal optimality. Separate unsuccessful four-dimensional searches are
retained as exploratory records, not as evidence of a higher-dimensional
theorem. The novelty audit records the sources actually read and the
remaining access limits; it does not certify worldwide priority.

## References

[HG21] P. A. Haas and R. E. Goldstein. *Turing's Diffusive Threshold in Random
Reaction-Diffusion Systems*. Physical Review Letters **126**, 238101 (2021).
Published 9 June 2021. DOI:
[10.1103/PhysRevLett.126.238101](https://doi.org/10.1103/PhysRevLett.126.238101).
[Author manuscript and supplement](https://publications.mpi-cbg.de/Haas_2020_7974.pdf).
The inspected stationary optimization is in the main text and Supplement
Section II.A; its numerical binary observation is not a full-spectrum proof.

[R93] J. Rohn. *Interval Matrices: Singularity and Real Eigenvalues*. SIAM Journal on
Matrix Analysis and Applications **14**(1), 82–91 (1993).
DOI: [10.1137/0614007](https://doi.org/10.1137/0614007).
[Author-hosted original](https://www.cs.cas.cz/~rohn/publist/61.pdf), especially
Theorem 3.4. This is credited for the classical real-axis vertex boundary.

[BCCZ22] F. Blanchini, P. Colaneri, G. Giordano and I. Zorzan. *Vertex results
for the robust analysis of uncertain biochemical systems*. Journal of
Mathematical Biology **85**, 35 (2022).
DOI: [10.1007/s00285-022-01799-z](https://doi.org/10.1007/s00285-022-01799-z).
The inspected text separates multi-affine determinant vertex results from
the additional zero-exclusion requirements for full robust stability.

[C78] G. W. Cross. *Three types of matrix stability*. Linear Algebra and its
Applications **20**, 253–263 (1978).
DOI: [10.1016/0024-3795(78)90021-6](https://doi.org/10.1016/0024-3795(78)90021-6).
Metadata and abstract were accessible; the complete original was not read
in this study. The additive-stability comparison also uses the accessible
primary text [WL01], not an assertion about unread details of [C78].

[WL01] L. Wang and M. Y. Li. *Diffusion-driven instability in reaction–diffusion
systems*. Journal of Mathematical Analysis and Applications **254**(1),
138–153 (2001). DOI:
[10.1006/jmaa.2000.7220](https://doi.org/10.1006/jmaa.2000.7220).
[Author-hosted original](https://sites.ualberta.ca/~myli/research/ps_files/diff.pdf),
Theorems 3.2 and 3.6–3.9, addresses additive diagonal stability over the
unbounded nonnegative orthant.

[F00] R. Fleming, G. Grossman, T. Lenker, S. Narayan and S.-C. Ong.
*Classes of Schur D-stable matrices*. Linear Algebra and its Applications
**306**, 15–24 (2000). DOI:
[10.1016/S0024-3795(99)00232-3](https://doi.org/10.1016/S0024-3795(99)00232-3).
Theorem 2.7 concerns multiplicative diagonal uncertainty and the unit disk,
not the additive finite-ratio cone in Theorem 1. The original paper was read
through an author-uploaded copy; direct publisher access was restricted.

[HNM14] S. Hata, H. Nakao and A. S. Mikhailov. *Sufficient conditions for wave
instability in three-component reaction–diffusion systems*. Progress of
Theoretical and Experimental Physics **2014**, 013A01.
DOI: [10.1093/ptep/ptt102](https://doi.org/10.1093/ptep/ptt102).
[Inspected author preprint](https://arxiv.org/abs/1302.0683).
The full preprint and official metadata were checked; the final publisher
text was not completely accessible. Selected-path wave-before-stationary
ordering is credited to this work.

[VC23] E. Villar-Sepúlveda and A. R. Champneys. *General conditions for Turing
and wave instabilities in reaction-diffusion systems*. Journal of Mathematical
Biology **86**, 39 (2023). DOI:
[10.1007/s00285-023-01870-3](https://doi.org/10.1007/s00285-023-01870-3).
The inspected open-access original includes existence criteria using
unstable principal subsystems; these do not give the global contrast costs
computed here.

[P25] V. Piskovsky. *Turing instabilities for three interacting species*.
Applied Mathematics Letters **159**, 109269 (2025).
DOI: [10.1016/j.aml.2024.109269](https://doi.org/10.1016/j.aml.2024.109269).
[Inspected preprint](https://arxiv.org/html/2405.14682v1).
The preprint's full theorem and proof were read; published metadata and
available indexed text were checked. Its complete final-version examples
were not independently inspected. The credited contribution is the
prescribed-diffusivity necessary-and-sufficient instability test.
