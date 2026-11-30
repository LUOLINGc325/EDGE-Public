# Exact pressure-constrained growth frontier for Vlasov–Poisson modes

Research manuscript. 29 November 2026.
Produced by a collaborative multi-model research system.

## Abstract

We determine the largest possible electrostatic normal-mode growth rate in a homogeneous, unmagnetized, collisionless Vlasov–Poisson plasma when only density, mean velocity and total central second moment are prescribed. After fixing the wave number and normalizing the plasma frequency, the problem is to maximize the imaginary part of every root of an inverse-square Cauchy transform over all probability measures of a prescribed variance. A positive reweighting converts the complex root constraint into low-order real moment identities. Two orthogonal projections and an explicit scalar minimization give the exact frontier for every variance. The maximizing distribution is an asymmetric two-stream law for $0< s<5/32$, becomes the equal symmetric two-stream law from $5/32$ to $3/8$, and ceases to exist above $3/8$, where the supremum is $1/\sqrt8$. All equality cases are classified. Strictly positive smooth equilibria with exactly the same moments approach every part of the frontier. For any positive-definite velocity covariance and each prescribed wavevector, the one-dimensional result lifts without loss. The resulting bound is the strongest possible guarantee based only on the stated second-order data; it does not predict the growth rate of an individually specified equilibrium.

We also classify every near-maximizing sequence at fixed positive variance. At and below saturation, the laws approach the finite extremizer set in quadratic transport distance. Above saturation, they converge weakly to the critical symmetric law while exactly $s-3/8$ of the second moment escapes to large velocities; their squared transport distance to that law converges to the same deficit.

## 1. Model, question and main statements

### 1.1 Physical normalization and the admissible class

We consider one mobile species of charge $q$, mass $m$ and density $n_0>0$, with a fixed neutralizing background. There is no magnetic field, collision term or spatial gradient of the equilibrium. The velocity law is a probability measure. For smooth equilibria, longitudinal perturbations proportional to $\exp(i(kx-\omega t))$ satisfy


$$
1=\omega_p^2\int_{\mathbb R}\frac{dF(v)}{(\omega-kv)^2},
\qquad
\omega_p^2=\frac{n_0q^2}{m\varepsilon_0},\qquad
\Im\omega>0.
\tag{1.1}
$$


Here $k\ne0$ is fixed. If $u=\int v\,dF$ and $\sigma^2=\int(v-u)^2\,dF$, put


$$
V=\frac{k(v-u)}{\omega_p},\qquad
z=\frac{\omega-ku}{\omega_p},\qquad
s=\frac{k^2\sigma^2}{\omega_p^2}.
\tag{1.2}
$$


The growth rate is $\gamma=\Im\omega=\omega_p\Im z$. The physical longitudinal pressure is $P=n_0m\sigma^2$; the parameter $s$ is its dimensionless second-moment normalization. It includes relative stream motion, rather than only the internal thermal spread of each stream.

For $s\ge0$, define $\mathcal P_s$ to be the Borel probability measures on $\mathbb R$ such that $\int v\,d\mu=0$ and $\int v^2\,d\mu=s$. Set


$$
D_\mu(z)=1-\int_{\mathbb R}(z-v)^{-2}\,d\mu(v),
\qquad \Im z>0,
\tag{1.3}
$$


and


$$
G(s)=\sup\bigl(\{0\}\cup
\{\Im z:\mu\in\mathcal P_s,\ \Im z>0,\ D_\mu(z)=0\}\bigr).
\tag{1.4}
$$


All integrals in (1.3) exist because $|(z-v)^{-2}|\le(\Im z)^{-2}$. Atomic laws are allowed in (1.4) as the usual cold-stream dispersion problem. Section 5 supplies smooth equilibria with the same sharp supremum, so the physical conclusions do not require a functional-analytic linearization at a singular equilibrium.

For a strictly positive Schwartz density, the usual linearized Vlasov–Poisson equations give (1.1) by integration by parts. More explicitly, writing $F$ also for its smooth density, with electric field $E_1=-ik\phi$ and equilibrium $f_0=n_0F$, a mode has
$g(v)=(q/m)\phi\,k f_0'(v)/(kv-\omega)$.
Poisson's equation is $k^2\phi=(q/\varepsilon_0)\int g\,dv$. Since
$\int k f_0'(v)/(kv-\omega)\,dv
=k^2\int f_0(v)/(kv-\omega)^2\,dv$,
the condition is (1.1). Conversely, a root and any nonzero $\phi$ give this smooth integrable perturbation and a genuine growing mode.

### 1.2 The exact frontier

**Theorem 1 (all-distribution pressure frontier).** The value in (1.4) is finite, and $G(0)=0$. For $s>0$, its square is


$$
G(s)^2=
\begin{cases}
\displaystyle \frac1{(r+1)(3r-1)},&
0< s<\frac5{32},\
\displaystyle s=\frac{16r}{(r+1)(3r-1)^3},\
r>\frac53,\\[6pt]
\displaystyle\frac{\sqrt{1+8s}-1-2s}{2},&
\frac5{32}\le s\le\frac38,\\[6pt]
\displaystyle\frac18,&s>\frac38.
\end{cases}
\tag{1.5}
$$


The parameter $r$ in the first line is unique. For $0< s<5/32$, exactly two centered maximizing laws exist and are related by reflection; both are asymmetric two-atomic laws described in Section 4. For $5/32\le s\le3/8$, the unique maximizing law is
$\tfrac12\delta_{-\sqrt{s}}+\tfrac12\delta_{\sqrt{s}}$.
For $s>3/8$, no law attains $G(s)$. In every maximizing two-atomic law there is exactly one upper-half-plane root, and it is simple.

The decisive claim is global: equation (1.5) bounds every upper-half-plane dispersion root of every positive probability measure with the prescribed second moment. Two streams are derived as the equality structure; they are not assumed in obtaining the upper bound.

**Theorem 2 (smooth sharpness).** For every $s>0$, the same supremum $G(s)$ is obtained when $\mathcal P_s$ is restricted to strictly positive real-analytic Schwartz probability densities. No such density attains the supremum. At $s=0$ this density class is empty, so this assertion is restricted to $s>0$.

**Theorem 3 (prescribed covariance and wavevector).** Fix $d\ge1$, $U\in\mathbb R^d$, a real symmetric positive-definite covariance $\Sigma$, $\omega_p>0$ and a nonzero prescribed $k\in\mathbb R^d$. Over all velocity laws with mean $U$ and covariance $\Sigma$, the supremum of $\Im\omega>0$ satisfying


$$
1=\omega_p^2\int_{\mathbb R^d}(\omega-k\cdot v)^{-2}\,dF(v)
\tag{1.6}
$$


is $\omega_pG(k^\mathsf T\Sigma k/\omega_p^2)$. The same supremum holds over strictly positive Schwartz densities. An attaining law, when one exists, or an approximating sequence may depend on the prescribed $k$; no single law is asserted to maximize all directions or wave numbers. In the attained regime, the one-dimensional equality classification constrains its longitudinal marginal in addition to the stated mean and covariance.

### 1.3 Context and the contribution boundary

Stability of a specified non-Maxwellian distribution is classical [1]. General kinetic growth estimates go back at least to Fowler [2,3]. The accessible Fowler–Morrison report [4] presents a free-energy method depending on the equilibrium shape and its derivatives. The present optimization instead varies the equilibrium over a fixed second-moment class. The original full text of [2], and the body of the scanned chapter [3], were not successfully read; a formula-level exclusion of every possible historical equivalent result is therefore not asserted.

Two-stream parameter analysis and cold-beam growth laws are also established [5,6]. The cube-root law at the cold end and the symmetric cold-beam maximum are calibration limits here, not independent discoveries. The contribution is the all-distribution optimality, the full fixed-wave-number curve and its equality structure, rather than a new solution of a chosen two-stream dispersion polynomial.

Helander and Plunk [7] derive robust bounds for gradient-driven local gyrokinetic instabilities about Maxwellian equilibria, across magnetic geometries and species choices and including free-energy growth. Our narrower electrostatic model permits an exact optimization over equilibrium shape at given pressure. Neither result contains the other. Instantaneous free-energy optimization and sustained normal-mode growth must be distinguished [9]; all spectral growth statements here concern the latter.

Boccelli, Wilhelm, McDonald and Torrilhon [8] select a maximum-entropy distribution using moments of orders zero through four and compare its moment-system stability with Vlasov stability. That distinction motivates asking what less detailed data alone can guarantee. It does not state the exact problem (1.4). We do not solve its fixed fourth-order moment problem, determine its closure error, or identify the source of every discrepant mode.

The qualitative coexistence of stable and unstable distributions under finite moment information is not claimed as a new mechanism. Section 6 uses a Gaussian comparison only to interpret the exact quantitative frontier. The novelty assessment is limited to the inspected primary-source material; no external peer-review or worldwide-priority certification is implied.

## 2. A global certificate from an arbitrary unstable root

### 2.1 Positive reweighting of the dispersion relation

Let $\mu\in\mathcal P_s$ and let $z=x+iy$ be a root with $y>0$. Write $t=y^2$, let $\rho$ be the law of $w=(v-x)/y$, and introduce the finite positive measure


$$
d\nu(w)=\frac{d\rho(w)}{(1+w^2)^2},
\qquad
n_j=\int w^j\,d\nu(w),\quad 0\le j\le6.
\tag{2.1}
$$


These seven moments exist: for $j\le6$, $|w|^j/(1+w^2)^2$ is bounded by a constant times $1+w^2$, and $\rho$ has a finite second moment. Put


$$
a=n_0,\quad b=n_2,\quad c=n_4,\quad d_3=n_3,\quad
m_\rho=\int w\,d\rho=-x/y.
\tag{2.2}
$$


Since $(i-w)^{-2}=(w^2-1+2iw)/(1+w^2)^2$, the real and imaginary parts of the root condition, together with normalization, are


$$
n_1=0,\qquad b-a=t,\qquad a+2b+c=1.
\tag{2.3}
$$


In particular, $a>0$, $b=a+t>0$. The variance of $\rho$ is $s/t$.

**Lemma 2.1 (two positive-square inequalities).** With the preceding definitions,


$$
d_3^2\le b(c-b^2/a)
\tag{2.4}
$$


and, writing $A=a+b$ and $C=b+c$,


$$
\frac{s}{t}\ge
\frac{(d_3-m_\rho A)^2}{a}
+\frac{(C-m_\rho d_3)^2}{b}.
\tag{2.5}
$$


*Proof.* Expand the square of $w^2-(d_3/b)w-b/a$ in $L^2(\nu)$, using (2.3). Its integral is
$c-b^2/a-d_3^2/b\ge0$, which gives (2.4).

For (2.5), take $g(w)=(w-m_\rho)(1+w^2)$. Then
$\int g^2\,d\nu=\operatorname{Var}_\rho(w)=s/t$,
$\int g\,d\nu=d_3-m_\rho A$ and
$\int wg\,d\nu=C-m_\rho d_3$.
The functions $1$ and $w$ are orthogonal, with squared norms $a$ and $b$. Expanding the nonnegative integral of
$[g-(\int g\,d\nu)/a-(\int wg\,d\nu)w/b]^2$
gives exactly (2.5). This also proves the projection inequality without any unmentioned completeness or rank assumption. ∎

### 2.2 Elimination of the third moment and the frequency

**Lemma 2.2 (sharp scalar certificate).** Every root in Section 2.1 determines a real $r=b/a>1$ with


$$
0< t\le \frac{r-1}{(r+1)^2},
\qquad
s\ge S_t(r):=\frac{t}{r}[1+t(r+1)^2]^2.
\tag{2.6}
$$


If equality holds in the variance inequality, the original law has exactly two atoms.

*Proof.* Let $D=d_3^2$ and $D_{\max}=b(c-b^2/a)$. Equation (2.4) gives $0\le D\le D_{\max}$. Completing the square in the real variable $m$ gives


$$
\frac{(d_3-mA)^2}{a}+\frac{(C-md_3)^2}{b}
=F(D)+K(m-m_*)^2,
\tag{2.7}
$$


where


$$
F(D)=\frac{(AC-D)^2}{bA^2+aD},\quad
K=\frac{A^2}{a}+\frac{D}{b}>0,\quad
m_*=\frac{d_3(bA+aC)}{bA^2+aD}.
\tag{2.8}
$$


The denominator is positive. Also


$$
AC-D_{\max}=ab+ac+b^2+\frac{b^3}{a}>0.
\tag{2.9}
$$


Here $c\ge b^2/a>0$ follows from (2.4). For $0\le D\le D_{\max}$,


$$
F'(D)=-
\frac{(AC-D)\{2(bA^2+aD)+a(AC-D)\}}{(bA^2+aD)^2}<0.
\tag{2.10}
$$


Thus (2.5)–(2.8) imply $s/t\ge F(D)\ge F(D_{\max})$.

Set $r=b/a$. Since $b-a=t$, one has $r>1$ and $a=t/(r-1)$. From $c\ge b^2/a$ and $a+2b+c=1$,


$$
a(r+1)^2\le1.
\tag{2.11}
$$


This is the first inequality in (2.6). Direct algebra, using the same normalization, gives


$$
bA^2+aD_{\max}=ab,\qquad
AC-D_{\max}=a[1+t(r+1)^2].
\tag{2.12}
$$


Consequently $F(D_{\max})=[1+t(r+1)^2]^2/r$, proving (2.6).

If $s=S_t(r)$, all the intervening nonnegative deficits vanish. Strict monotonicity (2.10) forces $D=D_{\max}$, so


$$
\int\left(w^2-\frac{d_3}{b}w-r\right)^2\,d\nu(w)=0.
\tag{2.13}
$$


The two roots of this polynomial are real, distinct and of opposite signs because their product is $-r<0$. Since $\rho$ and $\nu$ have identical null sets, both are supported on these roots. Neither can have just one atom: $n_1=0$ and $n_2>0$ exclude that possibility. The affine inverse change of variables therefore gives exactly two atoms for $\mu$. ∎

This is the global step. The argument started with an arbitrary probability measure and an arbitrary complex root, and required only its second moment. No two-stream ansatz, symmetry or higher-moment assumption was used.

## 3. Exact minimization of the scalar certificate

For fixed $t>0$, the admissible parameters in (2.6) form


$$
I_t=\{r>1:t(r+1)^2\le r-1\}.
\tag{3.1}
$$


The function $(r-1)/(r+1)^2$ has derivative $(3-r)/(r+1)^3$, and its unique maximum on $r>1$ is $1/8$ at $r=3$. Hence $I_t$ is nonempty precisely when $0< t\le1/8$. In this range it is the closed interval with endpoints


$$
r_\pm(t)=\frac{1-2t\pm\sqrt{1-8t}}{2t}.
\tag{3.2}
$$


Both endpoints exceed $1$. At $t=1/8$ the interval reduces to $\{3\}$.

**Proposition 3.1 (minimum variance for a given growth).** Let
$S_{\min}(t)=\min_{r\in I_t}S_t(r)$.
The minimizing parameter is unique. It is


$$
r_*(t)=\frac{-1+\sqrt{4+3/t}}3
\quad (0< t\le3/32),
\qquad
r_-(t)\quad(3/32\le t\le1/8).
\tag{3.3}
$$


At $t=3/32$ the two expressions agree and equal $5/3$. The function $S_{\min}$ is continuous and strictly increasing on $(0,1/8]$, with limits $0$ at $0$ and value $3/8$ at $1/8$.

*Proof.* Differentiate the explicit expression in (2.6):


$$
\partial_r S_t(r)=
\frac{t[1+t(r+1)^2]}{r^2}
\bigl[t(r+1)(3r-1)-1\bigr].
\tag{3.4}
$$


The bracket is strictly increasing for $r>1$. Its only possible stationary point on this half-line is the first expression in (3.3). At that point $t=1/[(r+1)(3r-1)]$. The admissibility inequality becomes $r(3r-5)\ge0$, hence $r\ge5/3$, which is equivalent to $t\le3/32$. This yields the first branch.

For $t>3/32$, $r_*(t)< r_-(t)$ and (3.4) is strictly positive throughout the nondegenerate admissible interval. To see the ordering without an endpoint guess, the critical point is below $5/3$, whereas $r_-(t)>5/3$: the function $(r-1)/(r+1)^2$ is strictly increasing on $(1,3)$ and takes the value $3/32$ at $5/3$. Thus the second branch is minimized at the lower endpoint. At $t=1/8$ the interval is a singleton. These observations also prove uniqueness.

Continuity follows from the explicit branches and their agreement at $3/32$. For $0< t_1< t_2\le1/8$, one has $I_{t_2}\subset I_{t_1}$. At every fixed $r>1$, $S_t(r)$ is strictly increasing in $t$. Choosing the minimizer $r_2$ at $t_2$ gives
$S_{\min}(t_2)=S_{t_2}(r_2)>S_{t_1}(r_2)\ge S_{\min}(t_1)$.
The endpoint values follow by substitution, and the zero limit follows from the first branch as $r\to\infty$. ∎

On the interior branch, substituting the critical-point equation into $S_t$ gives


$$
t=\frac1{(r+1)(3r-1)},\qquad
S_{\min}(t)=\frac{16r}{(r+1)(3r-1)^3},
\qquad r\ge5/3.
\tag{3.5}
$$


The second expression is strictly decreasing in $r$: its logarithmic derivative is
$1/[r(r+1)]-9/(3r-1)<0$.
It maps $[5/3,\infty)$ onto $(0,5/32]$. Thus it specifies a unique parameter for every low-variance point in Theorem 1.

On the endpoint branch, $t=(r-1)/(r+1)^2$ and substitution gives $S_{\min}(t)=tr$. If this value is denoted by $s$, the relation becomes


$$
t=(s-t)/(s+t)^2\cdot t,
\quad\text{equivalently}\quad
(s+t)^2=s-t.
\tag{3.6}
$$


Solving the quadratic and retaining $t>0$ gives
$t=(\sqrt{1+8s}-1-2s)/2$.
On this branch $5/32\le s\le3/8$. Equations (3.5)–(3.6), strict monotonicity and (2.6) prove the upper bound in (1.5) whenever $s\le3/8$.

For later reference, after sharpness is established in Section 4, the cold limit is


$$
G(s)\sim \frac{\sqrt3}{2^{4/3}}\,s^{1/3}
\quad\text{as }s\downarrow0.
\tag{3.7}
$$


Indeed, (3.5) gives $t\sim1/(3r^2)$ and $s\sim16/(27r^3)$. This limit agrees with the classical weak-beam scaling [5,6]; its role here is to check the all-distribution frontier.

Finally, for $s=0$, $\int v^2\,d\mu=0$ forces $\mu=\delta_0$. Its dispersion equation is $z^2=1$, with no upper-half-plane root. This proves the stated endpoint value $G(0)=0$.

## 4. Realization and complete equality classification

**Proposition 4.1 (explicit two-stream realization).** For every $t>0$ and $r>1$ satisfying $t(r+1)^2\le r-1$, define


$$
h=\pm\sqrt{\frac{r-1-t(r+1)^2}{tr}},
\quad
w_\pm=\frac{h\pm\sqrt{h^2+4r}}2,
\quad a=\frac{t}{r-1},
\tag{4.1}
$$



$$
\lambda_+=a\frac{-w_-}{w_+-w_-},
\qquad
\lambda_-=a\frac{w_+}{w_+-w_-},
\qquad
p_\pm=\lambda_\pm(1+w_\pm^2)^2.
\tag{4.2}
$$


Put


$$
M=h[1+t(r+1)],\qquad
v_\pm=\sqrt t(w_\pm-M),\qquad
z_*=-\sqrt tM+i\sqrt t.
\tag{4.3}
$$


Then $p_\pm>0$, $p_++p_-=1$, and
$\mu_{t,r,h}=p_+\delta_{v_+}+p_-\delta_{v_-}$
has mean zero, variance $S_t(r)$ and the root $z_*$. This upper-half-plane root is simple and is the only one for this law.

*Proof of moments and dispersion.* The roots in (4.1) satisfy $w_-<0< w_+$ and $w^2=hw+r$. For the measure
$\nu=\lambda_+\delta_{w_+}+\lambda_-\delta_{w_-}$,
one has $n_0=a$, $n_1=0$ and the recurrence $n_{j+2}=h n_{j+1}+r n_j$. Hence


$$
n_2=ra,\quad n_3=hra,\quad n_4=(h^2r+r^2)a.
\tag{4.4}
$$


The definition of $h^2$ gives $n_2-n_0=t$ and $n_4+2n_2+n_0=1$. These are the desired normalization and root moment identities. The weights in (4.2) are positive. The corresponding probability law in $w$ has mean


$$
n_5+2n_3=h\,ra(h^2+2r+2)
=h[1+t(r+1)]=M.
\tag{4.5}
$$


Its second moment is $hM+r$, using the support equation. If $L=1+t(r+1)$, its variance is $r-h^2t(r+1)L$. Multiplying by $r$ and substituting $h^2$ gives the explicit identity


$$
r\,\operatorname{Var}(w)
=r^2-(r+1)[r-1-t(r+1)^2][1+t(r+1)]
=[1+t(r+1)^2]^2.
\tag{4.6}
$$


The centering and scaling (4.3) now give variance $S_t(r)$. Finally, $z_*-v_\pm=\sqrt t(i-w_\pm)$, so


$$
\int(z_*-v)^{-2}\,d\mu_{t,r,h}(v)
=t^{-1}(n_2-n_0+2in_1)=1.
\tag{4.7}
$$


*Proof of simplicity.* Work first with uncentered velocities $u_\pm=\sqrt t\,w_\pm$. Put $p=\sqrt t\,h$, $q=tr$ and $Q(\zeta)=\zeta^2-p\zeta-q$. Their probability mean is $\bar u=p[1+t(r+1)]$. If $A=p-\bar u=-pt(r+1)$, the Cauchy transform is $(\zeta-A)/Q(\zeta)$. Its negative derivative is the inverse-square transform. Thus the dispersion function has denominator $Q^2$ and numerator


$$
\begin{aligned}
N(\zeta)
&=Q(\zeta)^2-\zeta^2+2A\zeta-Ap-q\\
&=(\zeta^2+t)
  (\zeta^2-2p\zeta+p^2-2q-1-t).
\end{aligned}
\tag{4.8}
$$


Expansion verifies the factorization using $h^2$ in (4.1). The second factor has discriminant $4(2q+1+t)>0$, so both its roots are real. At $i\sqrt t$, its value is
$p^2-2q-1-2t-2ip\sqrt t$, which is nonzero: its imaginary part is nonzero if $p\ne0$, and its real part is negative if $p=0$. The denominator has only real zeros. Thus $i\sqrt t$ is the unique simple upper-half-plane root before centering; translating by $-\bar u$ proves the claim. ∎

**Proposition 4.2 (all equality cases below saturation).** For each $0< s\le3/8$, the laws in Theorem 1 are all the maximizing laws.

*Proof.* Proposition 3.1 determines a unique $t$ with $S_{\min}(t)=s$. Proposition 4.1 applied to its minimizing $r$ proves attainability at $\sqrt t$.

Conversely, a root with this growth has
$s\ge S_t(r)\ge S_{\min}(t)=s$.
Thus $r$ is the unique minimizer and equality holds in Lemma 2.2. Equation (2.13) forces support on the roots of $w^2-hw-r=0$, where $h=d_3/b$. The conditions $n_0=a$ and $n_1=0$ uniquely fix $\lambda_\pm$ as in (4.2). The remaining moment identities fix $h^2$ as in (4.1). The original mean fixes the translation (4.3). This proves necessity of the entire construction, not just its support size.

On the interior branch of (3.5),
$h^2=(r+1)(3r-5)>0$ for $r>5/3$.
The two signs give reflected laws. They are distinct: a symmetric centered two-atomic law would require the mean $M$ of its $w$-law to equal the midpoint $(w_++w_-)/2=h/2$, whereas $M=h[1+t(r+1)]$, impossible for nonzero $h$. On the endpoint branch $h=0$, so the weights are $1/2$, the velocities are $\pm\sqrt{tr}=\pm\sqrt s$, and the real part of the root is zero. At $r=5/3$ the two signs coalesce, rather than producing an additional equality family. ∎

## 5. The saturation plateau and smooth exact-moment sharpness

### 5.1 The universal ceiling and why it cannot be exceeded or attained at higher variance

For all real $u$ and $y>0$,


$$
\frac1{8y^2}-\frac{u^2-y^2}{(u^2+y^2)^2}
=\frac{(u^2-3y^2)^2}{8y^2(u^2+y^2)^2}\ge0.
\tag{5.1}
$$


The real part of the dispersion relation gives $1\le1/(8y^2)$, hence $y\le1/\sqrt8$. Equality in the integral forces support on $v=x\pm\sqrt3\,y$. The imaginary part forces equal weights. At $y=1/\sqrt8$, this law has mean $x$ and variance $3/8$. Under the centered condition, $x=0$. This proves universal saturation rigidity and nonattainment for every $s>3/8$.

For fixed $s>3/8$, set $a_0^2=3/8$ and, for $0<\epsilon<1$,


$$
R_\epsilon^2=\frac38+\frac{s-3/8}{\epsilon},\qquad
\mu_\epsilon=\frac{1-\epsilon}{2}
(\delta_{-a_0}+\delta_{a_0})
+\frac{\epsilon}{2}
(\delta_{-R_\epsilon}+\delta_{R_\epsilon}).
\tag{5.2}
$$


This law is centered and has variance exactly $s$. Its inverse-square transform at $i\sqrt t$ is


$$
H_\epsilon(t)=
(1-\epsilon)\frac{a_0^2-t}{(a_0^2+t)^2}
+\epsilon\frac{R_\epsilon^2-t}{(R_\epsilon^2+t)^2}.
\tag{5.3}
$$


On a small closed interval about $t_0=1/8$, $H_\epsilon$ and its derivative converge uniformly to $H_0$. This follows directly from $R_\epsilon\to\infty$ in the second term and its derivative; all denominators stay positive. Direct differentiation gives $H_0(t_0)=1$ and $H_0'(t_0)=-8$. Choose the interval so that $H_0'<-4$. For small $\epsilon$, the values of $H_\epsilon-1$ have opposite signs at its endpoints, and $H_\epsilon'<-2$ throughout the interval. The intermediate value theorem gives a unique $t_\epsilon$ in the interval with $H_\epsilon(t_\epsilon)=1$; it converges to $t_0$. Shrinking the interval, if necessary, keeps $t_\epsilon>0$.

The corresponding root $i\sqrt{t_\epsilon}$ is simple because
$dD_{\mu_\epsilon}(i\sqrt t)/dt=-H_\epsilon'(t)$ is nonzero there. By (5.1) and its equality characterization, $t_\epsilon<1/8$. Therefore $\Im z_\epsilon\to1/\sqrt8$, proving that the last line of (1.5) is a supremum and completing Theorem 1.

The small tail mass in (5.2) carries the excess second moment to unbounded velocities. A common compact velocity support, a relativistic speed bound, or a uniform bound on an absolute velocity moment of order greater than two would exclude this construction; none is assumed here.

### 5.2 A local root-persistence lemma

**Lemma 5.1 (simple roots persist under uniform function and derivative approximation).** Let $D_0$ and $D_\delta$ be complex differentiable on a neighborhood of a closed disk centered at $z_0$, with continuous derivatives. Suppose $D_0(z_0)=0$ and $A=D_0'(z_0)\ne0$. If $D_\delta$ and $D_\delta'$ converge uniformly there to $D_0$ and $D_0'$, then for all sufficiently small $\delta$ there is a simple zero $z_\delta$ near $z_0$, and $z_\delta\to z_0$.

*Proof.* Take a smaller disk of radius $r>0$ such that
$|1-D_0'(z)/A|\le1/4$ throughout it. For small $\delta$,
$|D_\delta'(z)-D_0'(z)|/|A|\le1/4$ and
$|D_\delta(z_0)|/|A|\le r/2$.
The map $T_\delta(z)=z-D_\delta(z)/A$ has derivative of norm at most $1/2$. Integrating its derivative along a line segment in this convex disk gives a Lipschitz constant $1/2$. Also


$$
|T_\delta(z)-z_0|
\le\tfrac12|z-z_0|+|D_\delta(z_0)|/|A|\le r.
\tag{5.4}
$$


The closed disk is complete, so the contraction theorem gives a unique fixed point $z_\delta$, which is a zero of $D_\delta$. The derivative estimate implies
$|D_\delta'(z_\delta)|\ge|A|/2>0$.
Finally,
$|z_\delta-z_0|\le2|D_\delta(z_0)|/|A|\to0$.
This proves existence, simplicity and convergence rather than merely a small residual. ∎

### 5.3 Gaussian regularization with no moment error

Let $V$ have a finite-support centered law $\mu$ of variance $s>0$, and let $Z$ be an independent standard Gaussian. For $0<\delta<\sqrt s$, set


$$
\alpha_\delta=\sqrt{1-\delta^2/s},
\qquad V_\delta=\alpha_\delta V+\delta Z.
\tag{5.5}
$$


Its mean is zero and its variance is exactly $\alpha_\delta^2s+\delta^2=s$. If $\mu=\sum_jp_j\delta_{v_j}$, the density is


$$
f_\delta(v)=
\sum_j\frac{p_j}{\sqrt{2\pi}\delta}
\exp\!\left[-\frac{(v-\alpha_\delta v_j)^2}{2\delta^2}\right].
\tag{5.6}
$$


It is strictly positive, real analytic and Schwartz. For any disk in the upper half-plane with $\Im z\ge\eta>0$, the real-variable mean value estimate gives


$$
|(z-u)^{-2}-(z-v)^{-2}|\le2\eta^{-3}|u-v|.
\tag{5.7}
$$


The analogous estimate for the $z$ derivative has constant $6\eta^{-4}$. The coupling in (5.5) therefore gives uniform convergence of the dispersion functions and their first derivatives, bounded respectively by these constants times


$$
B_\delta=
|1-\alpha_\delta|\,\mathbb E|V|
+\delta\,\mathbb E|Z|\longrightarrow0.
\tag{5.8}
$$


Differentiation under the probability integral is justified by the bounds
$2\eta^{-3}$ and $6\eta^{-4}$ on successive kernel derivatives. If $\mu$ has a simple upper-half-plane root, Lemma 5.1 supplies a nearby simple root for $f_\delta$; a sufficiently small disk remains in the upper half-plane.

For $0< s\le3/8$, apply this to the extremal law of Section 4. For $s>3/8$, first choose the four-stream law (5.2) sufficiently close to the ceiling and then choose $\delta$ sufficiently small. A diagonal sequence has the exact prescribed variance and growth approaching $G(s)$. These densities form a subclass of $\mathcal P_s$, so the reverse supremum inequality is automatic. No density can attain: Sections 4 and 5.1 force an atomic law whenever equality occurs. This proves Theorem 2.

## 6. Covariance lifting and the precise information limit

### 6.1 Realization with an arbitrary positive-definite covariance

For Theorem 3, under any admissible $F$ put
$X=k\cdot(V-U)/\omega_p$ and $z=(\omega-k\cdot U)/\omega_p$.
Then $X$ is centered, with variance $s_k=k^\mathsf T\Sigma k/\omega_p^2>0$, and (1.6) reduces to (1.3). Theorem 1 gives the upper bound.

To prove sharpness, let


$$
e=k/|k|,\qquad a=e^\mathsf T\Sigma e,\qquad
b=\Sigma e/a,\qquad
C=\Sigma-\frac{\Sigma e e^\mathsf T\Sigma}{a}.
\tag{6.1}
$$


One has $e^\mathsf Tb=1$ and $Ce=0$. Cauchy–Schwarz for the inner product induced by $\Sigma$ gives


$$
y^\mathsf TCy
=y^\mathsf T\Sigma y
-\frac{(y^\mathsf T\Sigma e)^2}{e^\mathsf T\Sigma e}
\ge0.
\tag{6.2}
$$


Equality holds only when $y$ is proportional to $e$. Thus $C$ restricted to $e^\perp$ is positive definite. Choose independently a scalar centered variable $W$ of variance $a$ and a centered Gaussian $Y$ on $e^\perp$ with covariance $C$. Such a Gaussian is obtained by choosing an orthonormal basis of $e^\perp$ and a square root of the positive-definite restriction. For $d=1$, this simply means $Y=0$. Define


$$
V=U+bW+Y.
\tag{6.3}
$$


Its covariance is $a\,bb^\mathsf T+C=\Sigma$, and $e\cdot(V-U)=W$. Scaling any scalar law of variance $s_k$ by $\omega_p/|k|$ supplies the desired $W$. Thus any scalar extremizer or approximating sequence lifts to the exact full covariance.

If $W$ has a strictly positive Schwartz density, then so does $V$: the map
$(w,y)\mapsto bw+y$ from $\mathbb R\times e^\perp$ to $\mathbb R^d$ is invertible, with inverse
$v\mapsto(e\cdot v,\ v-b(e\cdot v))$.
A product of Schwartz densities, composed with an invertible linear map and multiplied by its Jacobian factor, remains strictly positive and Schwartz. Theorem 2 proves the density version of Theorem 3.

This construction depends on the chosen $k$. For each prescribed $k\ne0$ and every $\varepsilon>0$, an admissible law can be chosen with a growing-root rate greater than $\omega_pG(s_k)-\varepsilon$. The law or approximating sequence may depend on $k$; no simultaneous realization for all directions or wave numbers is asserted. Also, uniqueness of a longitudinal marginal does not imply uniqueness of the full multidimensional law.

### 6.2 A self-contained Gaussian comparison

**Proposition 6.1 (Gaussian spectral stability in the stated model).** For every $s>0$, the centered Gaussian density $f_s(v)=(2\pi s)^{-1/2}e^{-v^2/(2s)}$ has no upper-half-plane root of (1.3). Consequently $N(U,\Sigma)$ has no growing mode of (1.6) at any nonzero $k$.

*Proof.* Let $K(z)=\int f_s(v)/(z-v)^2\,dv$. Integration by parts, with zero boundary term, gives


$$
K(z)=-\int\frac{f_s'(v)}{z-v}\,dv
=\frac1s\int\frac{v f_s(v)}{z-v}\,dv.
\tag{6.4}
$$


For $z=x+iy$ and $y>0$,


$$
\Im K(z)=-\frac ys\int_{\mathbb R}
\frac{v f_s(v)}{(v-x)^2+y^2}\,dv.
\tag{6.5}
$$


If $x>0$, the integral equals


$$
\int_0^\infty v f_s(v)
\left[
\frac1{(v-x)^2+y^2}
-\frac1{(v+x)^2+y^2}
\right]dv>0;
\tag{6.6}
$$


the sign reverses for $x<0$. Hence $K(z)=1$ requires $x=0$. At $x=0$, (6.4) instead gives


$$
K(iy)=-\frac1s\int_{\mathbb R}
\frac{v^2}{v^2+y^2}f_s(v)\,dv<0,
\tag{6.7}
$$


a contradiction. Every nondegenerate projection of $N(U,\Sigma)$ is Gaussian, so the multidimensional claim follows from the same normalization. ∎

Here stability means absence of the longitudinal electrostatic growing normal modes under study. In particular, an anisotropic Gaussian is not thereby asserted to be stable to electromagnetic modes.

### 6.3 What can and cannot be inferred from pressure

At fixed $n_0,U,\Sigma$ and prescribed $k$, every valid bound using only those data must be at least
$\omega_pG(s_k)$: otherwise Theorem 2 and the exact-covariance lifting produce a smooth counterexample. This is the optimal data-based ceiling.

The same data also admit the stable Gaussian in Proposition 6.1. They therefore do not determine whether the actual equilibrium is unstable or its actual growth rate. This coexistence is an interpretation of the exact bound, not a separate novelty claim.

A closure that predicts a growing normal-mode rate greater than this ceiling cannot represent any kinetic equilibrium consistent with the same data and the stated model. A rate below the ceiling is not thereby certified as a correct closure prediction. Nor does the present theorem assert realization of every intermediate complex frequency or determine a fourth-moment-constrained closure error.

## 7. Rigidity of all near-maximizing sequences

The explicit extremizers also determine the structure of every sequence approaching the frontier. This section uses the exact theorem already proved, rather than asserting a new general compactness principle.

Let $s_c=3/8$, $a_c=\sqrt{3/8}$ and
$\mu_c=\tfrac12\delta_{-a_c}+\tfrac12\delta_{a_c}$.
For $0< s\le s_c$, let $\mathcal E_s$ be the finite set of maximizing laws in Theorem 1. For probability measures with finite second moments, define


$$
W_2(\mu,\nu)^2
=\inf_{\pi\in\Pi(\mu,\nu)}
  \int_{\mathbb R^2}|v-w|^2\,d\pi(v,w),
\tag{7.1}
$$


where $\Pi(\mu,\nu)$ is the set of probability couplings with these marginals. A product coupling shows this infimum is finite.

**Theorem 4 (near-maximizer rigidity and the exact plateau transport defect).** Fix $s>0$. Suppose $\mu_n\in\mathcal P_s$, $D_{\mu_n}(x_n+iy_n)=0$, $y_n>0$ and $y_n\to G(s)$. If $0< s\le3/8$, then


$$
\min_{\nu\in\mathcal E_s}W_2(\mu_n,\nu)\longrightarrow0.
\tag{7.2}
$$


If $s>3/8$, then $\mu_n$ converges weakly to $\mu_c$, $x_n\to0$, and, for every fixed $R>a_c$,


$$
\mu_n(|v|>R)\longrightarrow0,\qquad
\int_{|v|>R}v^2\,d\mu_n(v)\longrightarrow s-\frac38.
\tag{7.3}
$$


Moreover,


$$
W_2(\mu_n,\mu_c)^2\longrightarrow s-\frac38>0.
\tag{7.4}
$$


Thus the high-variance sequence has no subsequence converging in $W_2$, although its weak limit is unique. At $s=3/8$, by contrast, the entire sequence converges to $\mu_c$ in $W_2$.

### 7.1 Localization and passage of the dispersion root to a weak limit

**Lemma 7.1 (frequency localization and retained root).** If $s>0$, $\mu\in\mathcal P_s$ and $D_\mu(x+iy)=0$ with $y\ge\eta>0$, then


$$
|x|\le\frac{\sqrt{2s}}{\eta}+\sqrt2.
\tag{7.5}
$$


Every sequence in Theorem 4 has, after passing to a subsequence, a weak limit $\mu$ and a limit $x$ of the real parts, such that $\mu$ has mean zero, second moment $s'\le s$, and
$D_\mu(x+iG(s))=0$.

*Proof.* Put $R_0=\sqrt{2s}/\eta$. Markov's inequality gives
$\mu(|v|>R_0)\le s/R_0^2=\eta^2/2$.
The dispersion relation implies


$$
1\le\int\frac{d\mu(v)}{(x-v)^2+y^2}.
\tag{7.6}
$$


The region $|v|>R_0$ contributes at most $1/2$. If $|x|>R_0+\sqrt2$, the complementary region contributes strictly less than $1/2$. This contradiction proves (7.5).

Since $G(s)>0$, the roots in Theorem 4 eventually satisfy $y_n\ge\eta=G(s)/2$, and their real parts are bounded. Also
$\mu_n(|v|>R)\le s/R^2$.
This is tightness. Weak sequential compactness of probability measures on the real line, followed by a subsequence of the bounded real parts, supplies a joint limit. Equivalently, the measure extraction follows by diagonal selection of the monotone distribution functions on rational points; the uniform tail bound ensures that the limiting distribution function has total mass one.

For $L>0$, the bounded continuous function $\min(v^2,L)$ has integral at most $s$ in the limit. Monotone convergence gives $\int v^2\,d\mu=s'\le s$. First moments are preserved because


$$
\int_{|v|>R}|v|\,d\mu_n(v)\le s/R.
\tag{7.7}
$$


Indeed, apply weak convergence to the continuous clipping
$c_R(v)=\max(-R,\min(v,R))$, bound both clipping errors by $s/R$, and let $R\to\infty$.

Write $z_n=x_n+iy_n\to z=x+iG(s)$. The segment between $z_n$ and $z$ lies in $\Im\zeta\ge\eta$ for large $n$. Hence


$$
\sup_v |(z_n-v)^{-2}-(z-v)^{-2}|
\le2\eta^{-3}|z_n-z|\longrightarrow0.
\tag{7.8}
$$


The kernel for fixed $z$ is bounded and continuous. Combining weak convergence with (7.8) preserves the complex integral, giving the asserted root. ∎

### 7.2 A finite-target coupling identity

**Lemma 7.2 (second-moment loss equals limiting transport cost to a finite target).** Let
$\nu=\sum_{j=1}^m p_j\delta_{a_j}$ be a probability measure with $m\ge1$, distinct ordered atoms and $p_j>0$. Suppose the probability laws $\mu_n$ converge weakly to $\nu$, their second moments are uniformly bounded, and $\int v^2\,d\mu_n\to M_2$. Then


$$
W_2(\mu_n,\nu)^2
\longrightarrow M_2-\sum_jp_ja_j^2.
\tag{7.9}
$$


*Proof.* Choose a nearest atom $T(v)$, breaking ties by a fixed rule. Define
$e_n=\int|v-T(v)|^2\,d\mu_n$ and


$$
q(v)=\min_j(a_j^2-2a_jv).
\tag{7.10}
$$


Then $|v-T(v)|^2=v^2+q(v)$. If $A=\max_j|a_j|$, the function $q$ is continuous and $2A$-Lipschitz. Clipping at $\pm R$ and using the first-moment tail estimate from a uniform second-moment bound shows
$\int q\,d\mu_n\to\int q\,d\nu=-\sum_jp_ja_j^2$.
Thus $e_n\to M_2-\sum_jp_ja_j^2$.

The masses $p_{n,j}$ of the nearest-atom cells converge to $p_j$: their boundaries are midpoints between adjacent atoms, and none carries $\nu$-mass. Thus $T_\#\mu_n$ converges on this finite set. Match the common mass $\min(p_{n,j},p_j)$ at each atom and distribute the remaining mass from surplus atoms to deficit atoms. Explicitly, if
$m_n=\tfrac12\sum_j|p_{n,j}-p_j|>0$, add the off-diagonal transport
$(p_{n,j}-p_j)_+(p_\ell-p_{n,\ell})_+/m_n$; when $m_n=0$ no correction is needed. This is a coupling with cost


$$
c_n\le(a_m-a_1)^2m_n\longrightarrow0.
\tag{7.11}
$$


Compose it with the deterministic assignment $v\mapsto T(v)$. On a cell of mass $p_{n,j}>0$, use the corresponding normalized transport row; zero rows can be omitted. This constructs a coupling from $\mu_n$ to $\nu$. Cauchy–Schwarz bounds its cost by
$(\sqrt{e_n}+\sqrt{c_n})^2$.
Every coupling to $\nu$ has cost at least the nearest-atom cost $e_n$. Therefore


$$
e_n\le W_2(\mu_n,\nu)^2
\le(\sqrt{e_n}+\sqrt{c_n})^2,
\tag{7.12}
$$


which proves (7.9). No optimal-coupling existence theorem is needed here. ∎

### 7.3 Proof of Theorem 4 and the order of limits

If $0< s\le3/8$, take any joint subsequential limit from Lemma 7.1. If its second moment $s'$ were less than $s$, strict increase of $G$ on $[0,3/8]$ would give
$G(s')< G(s)$, contradicting its retained root. The zero-variance case is excluded by the explicit $\delta_0$ calculation. Thus $s'=s$, and Theorem 1 places the limit in $\mathcal E_s$. Lemma 7.2 gives $W_2$ convergence along the extracted subsequence. If (7.2) failed, a subsequence staying at positive distance from $\mathcal E_s$ would have such a further convergent subsequence, a contradiction.

If $s>3/8$, every joint subsequential limit has a root of height $1/\sqrt8$. Equality in (5.1) forces the law
$\tfrac12\delta_{x-a_c}+\tfrac12\delta_{x+a_c}$.
Its retained mean is zero, so $x=0$ and the law is $\mu_c$. Tightness and (7.5) then give convergence of the whole sequence to this unique joint limit. For fixed $R>a_c$, the boundary points $\pm R$ have no limiting mass. Weak convergence therefore gives
$\int_{|v|\le R}v^2\,d\mu_n\to3/8$
and $\mu_n(|v|>R)\to0$; bounded continuous cutoffs can be used to justify both continuity-set limits. Subtracting the inner second moment from the exact total $s$ proves (7.3). Lemma 7.2 with $M_2=s$ proves (7.4). Any $W_2$-convergent subsequence would also converge weakly to $\mu_c$, contradicting the positive limiting distance in (7.4).

The set-distance conclusion in the asymmetric regime is necessary: alternating between the two reflected exact maximizers gives a maximizing sequence without a single weak limit. The tail statement keeps $R>a_c$ fixed before taking the sequence limit. It is not uniform over cutoffs tending to infinity: in (5.2), a cutoff larger than the outer stream location has zero tail integral. Finally, if the exact condition $\int v^2\,d\mu_n=s$ were replaced by an upper bound, the constant sequence $\mu_c$ would already attain the plateau for every allowed $s>3/8$. The loss mechanism therefore concerns the exact-pressure class. No rate uniform in $s$ or near either transition is asserted.

## 8. Verification, boundaries and references

### 8.1 Direct checks and reproduction

The proof is analytic and does not rely on a fitted curve or a finite numerical optimization. Its algebra can be reproduced in exact rational arithmetic without finding any polynomial roots. Given rational $r>1$ and rational $h$, set
$a=[(r+1)^2+r h^2]^{-1}$ and $t=(r-1)a$, then start $n_0=a,n_1=0$ and iterate $n_{j+2}=h n_{j+1}+r n_j$ up to $n_6$. Equations (2.3), (4.5), (4.6) and the zero quadratic-square deficit become rational identities.

An independent check of the inequalities uses any finitely supported rational probability law $\nu_0$ of mean zero and variance greater than one. Set $Z=\int(1+w^2)^2\,d\nu_0$, $\nu=\nu_0/Z$ and $d\rho=(1+w^2)^2\,d\nu$. Then $t=n_2-n_0>0$; after centering and scaling, this is an exact unstable-root example. Choosing $\nu_0$ with at least three distinct positive-mass support points gives examples outside the two-stream equality class. Substituting its rational moments into (2.4)–(2.12) checks the complete inequality chain on genuinely multi-stream laws, rather than only on equality examples.

Useful exact boundary checks are

| Location | $r$ | $t$ | $s$ | Equality structure |
|---|---:|---:|---:|---|
| Asymmetric interior example | $2$ | $1/15$ | $32/375$ | $h^2=3$ |
| Symmetry transition | $5/3$ | $3/32$ | $5/32$ | $h=0$ |
| Universal saturation | $3$ | $1/8$ | $3/8$ | symmetric equal weights |

Finite checks of these formulas are supplementary diagnostics, not proofs of the quantifiers over all measures or all parameter values.

The accompanying deterministic JavaScript verifier was executed with normalized BigInt rationals: 60 two-stream and 72 multi-stream examples passed 3513 exact assertions, including every step of the certificate and the exact thresholds. Nineteen floating-point extremal laws and twelve plateau examples passed 178 diagnostic assertions; the largest original complex-dispersion residual among the extremal laws was $9.94\times10^{-16}$ or less. The fixed-seed exact-case checksum is recorded with the executable source and full results. These computations are finite checks and are not used to prove any universal statement.

### 8.2 Boundaries of the result

The theorem uses an unmagnetized, homogeneous, nonrelativistic, collisionless electrostatic model with one responding species. It does not treat magnetic confinement geometry, several independent responding species with separately fixed moments, nonlinear saturation, transient amplification, transport, collisions or a particular fusion device. It is a theoretical result in plasma kinetics relevant to the question of what macroscopic information can constrain.

The velocity support is unrestricted. No common bound on higher moments, derivatives, analytic norms or minimum stream width is imposed. The upper bounds remain valid for subclasses, but sharpness need not survive extra restrictions. In particular, the high-variance plateau construction uses an increasingly remote dilute tail.

The exact curve concerns each prescribed wave number. It does not identify a single equilibrium whose spectrum saturates the curve for all wave numbers. In several dimensions, covariance lifting is likewise directional.

The classical mechanisms, common smoothing arguments and Gaussian comparison are stated with their role separated from the exact global optimization. Literature access was bounded: the original full derivations of [1,2,6] were not audited, and the body of [3] was unavailable despite an accessible scan. Claims of global priority would require a broader historical review.

### References

[1] O. Penrose. Electrostatic Instabilities of a Uniform Non-Maxwellian Plasma. *Physics of Fluids* **3**(2), 258–265 (1960). [DOI: 10.1063/1.1706024](https://doi.org/10.1063/1.1706024). Publisher metadata and abstract inspected; the original full derivation was not audited.

[2] T. K. Fowler. Bounds on Plasma Instability Growth Rates. *Physics of Fluids* **7**(2), 249–256 (1964). [DOI: 10.1063/1.1711192](https://doi.org/10.1063/1.1711192). Publisher metadata verified; an indexed abstract was inspected; original full text was not obtained.

[3] T. K. Fowler. Thermodynamics of Unstable Plasmas. In A. Simon and W. B. Thompson, eds., *Advances in Plasma Physics*, vol. **1**, pp. 201–225. Interscience/Wiley (1968). [Institution-hosted scan](https://www-thphys.physics.ox.ac.uk/people/AlexanderSchekochihin/notes/PlasmaClassics/fowler_review68.pdf). The scan was located, but its body was not successfully read. No DOI was verified.

[4] T. K. Fowler and P. J. Morrison. Extremal Bounds on Drift Wave Growth Rates and Transport. Institute for Fusion Studies report IFSR 427 / DOE/ET-53088-427 (March 1990). [Author-institution report](https://web2.ph.utexas.edu/~morrison/90IFSR427_morrison.pdf). Parsed Sections 1–2 and references inspected; some equation transcription is imperfect.

[5] V. Lapuerta and E. Ahedo. General parametric analysis of the linear two-stream instability. *Physics of Plasmas* **9**(5), 1513–1519 (2002). [DOI: 10.1063/1.1464893](https://doi.org/10.1063/1.1464893). The complete seven-page author-uploaded OCR was read for the model, parameter scope and conclusions; equations were not independently typeset from page images.

[6] M. J. Michno and R. Schlickeiser. On the Magnetization of Cosmic Outflows: Plasma Modes and Instabilities of Unmagnetized Plasma Beams. *The Astrophysical Journal* **714**(1), 868–880 (2010). [DOI: 10.1088/0004-637X/714/1/868](https://doi.org/10.1088/0004-637X/714/1/868). Publisher-indexed passages, including equation (50) and the adjoining weak-beam discussion, were inspected by an independent literature reviewer; no complete PDF audit is claimed.

[7] P. Helander and G. G. Plunk. Upper Bounds on Gyrokinetic Instabilities in Magnetized Plasmas. *Physical Review Letters* **127**, 155001 (2021). [DOI: 10.1103/PhysRevLett.127.155001](https://doi.org/10.1103/PhysRevLett.127.155001). Publisher PDF model assumptions, free-energy argument and stated scope inspected.

[8] S. Boccelli, R.-P. Wilhelm, J. G. McDonald and M. Torrilhon. Electrostatic waves in the maximum-entropy fluid model: Longitudinal electron modes. *Physics of Plasmas* **32**(11), 112102 (2025). [DOI: 10.1063/5.0250501](https://doi.org/10.1063/5.0250501). Model definitions and Sections II–V inspected in the institutional publisher-PDF deposit.

[9] L. Podavini, P. Helander, G. G. Plunk and A. Zocco. Energetic bounds on gyrokinetic instabilities. Part 5. Contrasting optimal and normal modes over the geometric landscape. *Journal of Plasma Physics* **91**(3), E79 (2025). [DOI: 10.1017/S0022377825000479](https://doi.org/10.1017/S0022377825000479). Publisher text inspected for the distinction between optimal and normal modes.
