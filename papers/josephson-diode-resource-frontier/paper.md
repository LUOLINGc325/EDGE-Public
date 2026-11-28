---
title: Sharp current-resource laws for phase-engineered Josephson diode arrays
subtitle: Analytic manuscript, version 2
date: 28 November 2026
lang: en
---

# Abstract

We study a resource-normalized design question for static Josephson diode arrays. An arbitrary finite number of parallel arms may be assigned arbitrary nonnegative strengths and phase offsets, while the sum of their Josephson energies is fixed. All arms have the same double-junction transparency parameter. We determine the exact logarithmic cost of suppressing the reverse critical current. If the common transparency is strictly below one, the largest possible forward current at reverse-to-forward ratio at most $\delta$ has logarithm asymptotic to $-\kappa/\delta$, where $\kappa=\operatorname{arcosh}(2/\tau-1)$. The upper bound holds for every positive array, and a constructive Fourier design reaches the same exponent. At the exactly balanced endpoint, we prove the sharp asymptotic $\mathcal A_1(\delta)\sim2\delta$ using an exact positive-measure inverse criterion. We provide explicit finite-parameter bounds, elementary coefficient estimates, and a finite-array realization argument. The results concern a fixed classical, static, negligible-inductance model. They do not cover active drive, charging effects, arbitrary networks, or a simultaneous limit in transparency and efficiency.

# 1. Model and question

## 1.1 Fixed resource and the physical kernel

The double-junction arm model and its Fourier inverse design were developed in [B23]. Two positive junction energies $E_1,E_2$ give the minimized arm energy

$$U(\phi)=-(E_1+E_2)u_\tau(\phi),\qquad
u_\tau(\phi)=\sqrt{1-\tau\sin^2(\phi/2)},\qquad
\tau=\frac{4E_1E_2}{(E_1+E_2)^2}.$$

For $0\lt \tau\lt 1$, define the dimensionless arm current

$$f_\tau(\phi)=-u_\tau'(\phi)
=\frac{\tau\sin\phi}{4\sqrt{1-\tau\sin^2(\phi/2)}}.\tag{1.1}$$

With $\bar\Phi=\hbar/(2e)$ and total arm energy $E_\Sigma$, the physical current is $E_\Sigma f_\tau/\bar\Phi$. We normalize $E_\Sigma=1$. A finite array is a probability measure

$$\mu=\sum_{j=1}^m w_j\delta_{\alpha_j},\qquad
m\ge1,\quad w_j\ge0,\quad\sum_jw_j=1,$$

on $\mathbb T=\mathbb R/(2\pi\mathbb Z)$. Its current is

$$g_\mu(x)=\int_{\mathbb T} f_\tau(x-y)\,d\mu(y).\tag{1.2}$$

The common parameter $\tau$ is fixed before optimizing. Arm count, weights and phase offsets are unrestricted. All arms remain on the static energy-minimizing branch. This is a mathematical idealization of the classical limit with negligible loop inductance and charging energy; it does not assert that arbitrarily weak individual arms remain classical in a fabricated device.

At $\tau=1$, the periodic current is

$$f_1(x)=\tfrac12\sin(x/2)\operatorname{sign}(\cos(x/2)),$$

away from its jumps. On $(-\pi,\pi)$ it is $\tfrac12\sin(x/2)$; at $\pi$ modulo $2\pi$ we use the right-continuous value $-1/2$. Thus the cusp is treated by its one-sided current, not by differentiating a nonsmooth energy at the cusp.

## 1.2 The optimization target

For a nonzero array current write

$$A_\mu=\sup_x g_\mu(x),\qquad B_\mu=-\inf_x g_\mu(x).$$

Both are positive since the current has mean zero. At the balanced endpoint, these are suprema and infima of the right-continuous periodic representative; they agree with essential extrema. A pre-jump supremum need not be attained. For $0\lt \delta\lt 1$ set

$$\mathcal A_\tau(\delta)=\sup\{A_\mu: \mu\text{ is a finite probability array},\ A_\mu>0,\ B_\mu\le\delta A_\mu\}.\tag{1.3}$$

The constructive proofs below establish that this set is nonempty for every stated parameter. The conventional rectification efficiency is

$$\eta=\frac{A-B}{A+B},\qquad \delta=\frac{1-\eta}{1+\eta}.$$

This efficiency is a critical-current asymmetry, not thermodynamic efficiency. The optimization asks how much current survives per fixed total energy, rather than maximizing the asymmetry alone.

## 1.3 Relation to prior design results

[S22] studies Josephson diodes built from supercurrent interferometers and gives efficiency optimization and an arm-count geometric bound. [H23] gives an explicit triangular Fourier construction approaching ideal rectification in a different series-arm architecture. [B23] supplies the present double-junction kernel, positive-strength Fourier inverse design, and numerical efficiency optimization. [V25] studies a related transparency-dependent current kernel integrated against prescribed spatial current-density profiles. Those models and constructions are prior work. The contribution sought here is a converse over all positive fixed-resource designs, a matching logarithmic rate, and the sharp balanced-endpoint constant. The precise resource frontier (1.3) is our literature-motivated missing-bound question; we do not attribute it as a named conjecture to those authors. The bounded novelty review is separate from the mathematical proof.

The endpoint inverse criterion in Section 5 is a self-contained current-variable form of the classical planar cosine-transform and curvature-measure criterion, rather than a separate originality claim. The connection to the distributional support-function condition in [HHL14] and the planar zonoid representation in [L97] is made explicit below. Our use of this criterion is to establish the fixed-resource sharp asymptotic and its finite-array realization.

# 2. Main results

**Theorem 2.1 (fixed-imbalance exponent).** Fix $0\lt \tau\lt 1$ and put

$$q=\frac{1-\sqrt{1-\tau}}{1+\sqrt{1-\tau}}\in(0,1),\qquad
\kappa=-\log q=\operatorname{arcosh}(2/\tau-1).$$

Then $0\lt \mathcal A_\tau(\delta)\lt \infty$ for $0\lt \delta\lt 1$, and

$$\lim_{\delta\downarrow0}\delta\log\mathcal A_\tau(\delta)=-\kappa.\tag{2.1}$$

More explicitly, for every $0\lt \delta\lt 1$,

$$\frac{(1-q)^2}{32}\,q^{\lceil1/\delta\rceil+1}
\le\mathcal A_\tau(\delta)
\le\inf_{\substack{N\ge1\text{ integer}\\N\delta\lt 1}}
\frac{(N+1)q^{N+1}}{(1-N\delta)(1-q^2)^{3/2}}.\tag{2.2}$$

The infimum over an empty set is interpreted as $+\infty$; the independent bound $\mathcal A_\tau(\delta)\le\|f_\tau\|_\infty$ always holds. In (2.2), the lower bound is realizable by some finite array, not merely by a continuous distribution of arms.

**Theorem 2.2 (sharp balanced endpoint).** The endpoint optimization is nonempty for every $0\lt \delta\lt 1$. For $0\lt \delta\lt 1/(\sqrt2\pi)$,

$$\frac{2\delta}{(1+\delta)^2+2\pi^2\delta^2}
\le\mathcal A_1(\delta)
\le\frac{2\delta}{1-2\pi^2\delta^2}.\tag{2.3}$$

The lower bound is valid for every $0\lt \delta\lt 1$, and the separate bound $\mathcal A_1(\delta)\le1/2$ always holds. In particular,

$$\lim_{\delta\downarrow0}\frac{\mathcal A_1(\delta)}\delta=2.$$

An exact characterization of all probability-mixture endpoint currents is given in Theorem 5.1. The bounds above hold for the original finite-array supremum.

**Corollary 2.3 (energy and efficiency interpretation).** If every arm has the same energy ratio $r=E_1/E_2\ne1$, then $\kappa=|\log r|$. For a fixed target forward physical current $J>0$, the infimum total energy is

$$E_{\inf}(\delta)=\frac{\bar\Phi J}{\mathcal A_\tau(\delta)},\tag{2.4}$$

where an infimum need not be attained. Consequently

$$\lim_{\delta\downarrow0}\delta\log\frac{E_{\inf}(\delta)}{\bar\Phi J}=\kappa,$$

and equivalently

$$\lim_{\eta\uparrow1}(1-\eta)\log\mathcal A_\tau\!\left(\frac{1-\eta}{1+\eta}\right)=-2\kappa.$$

The equality in (2.4) follows from linear scaling of all arm energies and the definition of a supremum. No additional energy of phase controls is included.

# 3. A general spectral resource theorem

Fourier coefficients of a function use normalized Haar measure,

$$\widehat f_n=\frac1{2\pi}\int_0^{2\pi}f(x)e^{-inx}\,dx,$$

whereas a probability measure uses $\widehat\mu_n=\int e^{-iny}\,d\mu(y)$. With these conventions $\widehat{f*\mu}_n=\widehat f_n\widehat\mu_n$ and $|\widehat\mu_n|\le1$.

**Theorem 3.1 (spectral exponent).** Let $f$ be a continuous real mean-zero periodic function with $\widehat f_n\ne0$ for all positive integers $n$, and suppose

$$\lim_{n\to\infty}\frac{\log|\widehat f_n|}{n}=-\kappa,\qquad 0\lt \kappa\lt \infty.\tag{3.1}$$

Define $\mathcal A_f$ by (1.3), replacing $f_\tau$ with $f$. Then

$$\lim_{\delta\downarrow0}\delta\log\mathcal A_f(\delta)=-\kappa.\tag{3.2}$$

We prove all ingredients, including the positivity constraint and the passage back to finite arrays.

## 3.1 Discrete quadrature and the universal upper bound

**Lemma 3.2 (nonnegative trigonometric bound).** If $T$ is a nonnegative trigonometric polynomial of degree at most $N$, then

$$T(x)\le(N+1)\widehat T_0\quad\text{for every }x.\tag{3.3}$$

*Proof.* Average $T$ at the $N+1$ points $x+2\pi j/(N+1)$, $0\le j\le N$. Every nonconstant Fourier mode has zero average by the geometric-sum identity, so the sum is $(N+1)\widehat T_0$. Each summand is nonnegative and one is $T(x)$. This proves (3.3) without a factorization theorem. $\square$

The hypothesis (3.1) gives absolute convergence of the Fourier series. Its uniformly convergent sum equals $f$: the difference is continuous with all Fourier coefficients zero, and Fejer means converge uniformly to any continuous periodic function. Let

$$\epsilon_N=2\sum_{n>N}|\widehat f_n|.$$

For every probability array, the truncated current $P_N$ satisfies

$$\|g-P_N\|_\infty\le\epsilon_N.$$

If $A=\max g$, $B=-\min g$, then $P_N+B+\epsilon_N\ge0$ and has mean $B+\epsilon_N$. Lemma 3.2 at a maximizer of $g$ gives

$$A\le NB+(N+1)\epsilon_N.\tag{3.4}$$

Thus, whenever $N\delta\lt 1$,

$$\mathcal A_f(\delta)\le\frac{(N+1)\epsilon_N}{1-N\delta}.\tag{3.5}$$

For each $e\in(0,\kappa)$ there is a finite constant $C_e>0$ with

$$\epsilon_N\le C_e e^{-(\kappa-e)N}.$$

Choose $N=\lfloor(1-\sqrt\delta)/\delta\rfloor$ for sufficiently small positive $\delta$. Then $N\ge1$, $\delta N\to1$, and $1-N\delta\ge\sqrt\delta$. The logarithms of $N+1$, $C_e$, and $(1-N\delta)^{-1}$ vanish after multiplication by $\delta$. Therefore (3.5) gives

$$\limsup_{\delta\downarrow0}\delta\log\mathcal A_f(\delta)\le-(\kappa-e).$$

Let $e\downarrow0$.

## 3.2 Positive inverse design and the lower bound

Set $c_{N,n}=1-n/(N+1)$ for $1\le n\le N$. The Fejer polynomial is

$$F_N(x)=1+2\sum_{n=1}^N c_{N,n}\cos(nx)
=\frac1{N+1}\left|\sum_{j=0}^N e^{ijx}\right|^2.$$

It has mean one, maximum $N+1$, and minimum zero. The minimum is achieved at a nontrivial $(N+1)$st root of unity when $N\ge1$. Define

$$Q_N(x)=\sum_{0\lt |n|\le N}\frac{c_{N,|n|}}{\widehat f_n}e^{inx},\qquad
L_N=2\sum_{n=1}^N\frac{c_{N,n}}{|\widehat f_n|},\qquad t_N=\frac1{2L_N}.\tag{3.6}$$

Reality of $f$ implies conjugate symmetry, so $Q_N$ is real. It has mean zero and $\|Q_N\|_\infty\le L_N$. Hence

$$p_N=1+t_NQ_N\ge\tfrac12$$

is a nonnegative density of total mass one relative to normalized Haar measure. Its convolution is exactly

$$f*(p_N\,dx/(2\pi))=t_N(F_N-1).\tag{3.7}$$

This has $A=t_NN$, $B=t_N$, and $B/A=1/N$.

For every $e>0$, (3.1) provides $C_e'>0$ such that

$$L_N\le C_e' N e^{(\kappa+e)N}.$$

Consequently $t_NN\ge c_e e^{-(\kappa+e)N}$ for some $c_e>0$.

Choose $N=\lceil1/\delta\rceil+1$. Then $1/N\lt \delta$. A continuous periodic kernel is uniformly continuous, so replacing the mass of each cell of a sufficiently fine partition by a point in that cell gives a finite probability measure whose convolution differs uniformly by at most any prescribed $s>0$. If

$$s\lt \min\left\{\frac{t_NN}{2},\frac{t_N(N\delta-1)}{1+\delta}\right\},\tag{3.8}$$

then the finite array has $A\ge t_NN/2$ and $B\le\delta A$. This proves nonemptiness and

$$\liminf_{\delta\downarrow0}\delta\log\mathcal A_f(\delta)\ge-(\kappa+e),$$

since $\delta N\to1$. Letting $e\downarrow0$ proves Theorem 3.1. $\square$

# 4. Elementary coefficient estimates for the arm kernel

The parameter change gives

$$\tau=\frac{4q}{(1+q)^2},\qquad
u_\tau(x)=\frac{\sqrt{1+2q\cos x+q^2}}{1+q},\qquad
f_\tau(x)=\frac{q\sin x}{(1+q)\sqrt{1+2q\cos x+q^2}}.\tag{4.1}$$

**Lemma 4.1 (central binomial bounds).** Let $d_k=\binom{2k}{k}/4^k$ for $k\ge0$. Then $d_k>0$, $d_{k+1}/d_k=(2k+1)/(2k+2)\lt 1$, and

$$\frac1{2k+1}\le d_k\le1.$$

*Proof.* The ratio follows by factorial cancellation. The upper bound follows because the central term is one of the positive terms summing to $4^k$. It is also the largest of the $2k+1$ terms in that sum, which gives the lower bound. $\square$

Expanding $(1+q e^{ix})^{-1/2}(1+q e^{-ix})^{-1/2}$ by its absolutely convergent binomial series gives

$$\frac1{\sqrt{1+2q\cos x+q^2}}
=\sum_{m\in\mathbb Z}(-1)^{|m|}a_{|m|}e^{imx},\qquad
a_m=q^m\sum_{k=0}^{\infty}d_{m+k}d_kq^{2k}.\tag{4.2}$$

All rearrangements are justified by absolute convergence, since $d_k\le1$ and $q\lt 1$. The product of the two analytic binomial factors equals the positive real reciprocal square root: the factors are conjugates and their product is positive. Multiplication by $\sin x$ in (4.1) yields, for $n\ge1$,

$$|\widehat f_{\tau,n}|=\frac q{2(1+q)}(a_{n-1}-a_{n+1}).\tag{4.3}$$

Here $a_{n+1}\le q^2a_{n-1}$ by monotonicity of $d_k$, while

$$q^{n-1}d_{n-1}\le a_{n-1}
\le\frac{q^{n-1}d_{n-1}}{\sqrt{1-q^2}},$$

using $\sum_{k\ge0}d_k q^{2k}=(1-q^2)^{-1/2}$. Therefore

$$\frac{1-q}{2}q^n d_{n-1}
\le |\widehat f_{\tau,n}|
\le\frac{q^n d_{n-1}}{2(1+q)\sqrt{1-q^2}}.\tag{4.4}$$

In particular, all positive harmonics are nonzero. The logarithms of the polynomial bounds on $d_{n-1}$, divided by $n$, tend to zero. Thus (4.4) gives

$$\lim_{n\to\infty}n^{-1}\log|\widehat f_{\tau,n}|=\log q.$$

Theorem 3.1 proves (2.1). Moreover, (4.4) gives

$$\epsilon_N\le\frac{q^{N+1}}{(1-q^2)^{3/2}}.\tag{4.5}$$

For the lower construction, Lemma 4.1 and (4.4) imply

$$L_N\le\frac{4(2N-1)}{1-q}\sum_{n=1}^Nq^{-n}
\le\frac{4(2N-1)}{(1-q)^2}q^{-N}.$$

It follows that $t_NN\ge(1-q)^2q^N/16$. Applying (3.8) proves the lower bound in (2.2). The upper bound follows from (3.5) and (4.5). Finally

$$\cosh(-\log q)=\frac{q+q^{-1}}2=\frac2\tau-1,$$

and $q=\min\{r,r^{-1}\}$ when $\tau=4r/(1+r)^2$. These identities prove the stated expressions for $\kappa$. $\square$

# 5. The balanced endpoint: exact inverse criterion and sharp constant

It is convenient to allow a general amplitude $a>0$ and write

$$f_a(x)=a\sin(x/2)\quad(-\pi\lt x\lt \pi),\qquad f_a(\pi)=-a,$$

periodically and right-continuously. The physical normalized endpoint is $a=1/2$. This kernel has one downward jump of size $2a$ in each period, mean zero, $\|f_a\|_\infty=a$, and total variation $4a$. A finite positive mixture is periodic, right-continuous and of bounded variation. Its suprema agree with its essential suprema, including limits from the left at jumps.

For a periodic right-continuous bounded-variation function $g$, $dg$ denotes its signed Stieltjes derivative measure. A jump from the left limit to the right value contributes that difference as an atom. If $g$ has mean zero, let $G$ denote its unique periodic absolutely continuous primitive with $G'=g$ almost everywhere and $\int_0^{2\pi}G=0$. We use ordinary Lebesgue measure $dx$ in the following identities; $dx/(2\pi)$ is the probability Haar measure.

## 5.1 Exact positive-mixture inverse criterion

For orientation, set $h(\theta)=2/\pi-G(2\theta)/(2a)$. For a mixture, this is a positive mixture of $|\cos(\theta-y/2)|$, hence a planar centrally symmetric support function. The classical convexity condition $h''+h\ge0$ in the distributional sense [HHL14, Section 3.1], together with the planar cosine-transform representation [L97, Introduction and Section 2], is the geometric counterpart of (5.2). This attribution does not replace the direct proof, which also fixes normalization, jumps, and the representing measure.

The zero-mean primitive of $f_a$ is

$$F_a(x)=-2a|\cos(x/2)|+4a/\pi.$$

On the smooth arcs one has $f_a'+F_a/4=a/\pi$. Including the downward jump gives the exact measure identity

$$df_a+\tfrac14F_a(x)\,dx=(a/\pi)\,dx-2a\delta_\pi.\tag{5.1}$$

Let $T_\pi\mu$ denote the pushforward of a measure under addition of $\pi$ on the circle.

**Theorem 5.1 (inverse criterion).** For every real, mean-zero, periodic, right-continuous function $g$ of bounded variation, with zero-mean primitive $G$, the following statements are equivalent:

1. There is a Borel probability measure $\mu$ on the circle such that $g=f_a*\mu$ almost everywhere.
2. The finite signed measure

$$\nu=\frac{dx}{2\pi}-\frac{dg+G(x)\,dx/4}{2a}\tag{5.2}$$

is nonnegative.

When they hold, $\mu$ is unique and $\nu=T_\pi\mu$. Equality of currents also holds for their right-continuous representatives.

*Proof of necessity.* Convolve (5.1) with $\mu$. Integration against a finite measure preserves the derivative identity; this can be checked by integrating against a smooth periodic test function and using Fubini. Also $G=F_a*\mu$ since both sides have derivative $g$ and zero mean. The result is

$$dg+G\,dx/4=(a/\pi)\,dx-2aT_\pi\mu,$$

which is precisely (5.2). Convolution of a bounded right-continuous periodic kernel with a finite measure is right-continuous by dominated convergence. The same calculation, or integration over intervals, shows bounded variation.

*Proof of sufficiency and uniqueness.* The measure in (5.2) has total mass one because the total derivative mass and the mean of $G$ vanish. Set $\mu=T_{-\pi}\nu$ and $\widetilde g=f_a*\mu$, $\widetilde G=F_a*\mu$. By (5.1) the difference $h=g-\widetilde g$ and its zero-mean primitive $H=G-\widetilde G$ obey

$$dh+H\,dx/4=0,\qquad H'=h\text{ a.e.}$$

In particular the derivative measure of $h$ is absolutely continuous, so $h$ has an absolutely continuous representative, and then $H''=-H/4$. The equation makes $H$ a classical $C^2$ solution. Its general form is $c\cos(x/2)+d\sin(x/2)$. Both basis solutions change sign after $2\pi$, so periodicity forces $c=d=0$. Hence $h=0$ almost everywhere, and right continuity upgrades equality to every point. Formula (5.2) also fixes $\nu$, and hence fixes $\mu$, proving uniqueness. $\square$

The theorem describes the larger class of all probability mixtures. The optimization in (1.3) continues to use finite arrays. We next prove bounds for that domain, including the required finite realization.

## 5.2 Primitive control and the upper bound

Let $g=f_a*\mu$ for a finite positive array, $A=\sup g>0$ and $b=-\inf g>0$. Put $P=\int_0^{2\pi}g_+$. Since the mean is zero,

$$P=\int_0^{2\pi}g_-\le2\pi b.$$

The difference of any two primitive values is the integral of $g$ along an oriented arc, so the oscillation of $G$ is at most $P$. Its mean is zero; therefore

$$\|G\|_\infty\le P\le2\pi b.\tag{5.3}$$

The positivity in (5.2) now yields

$$dg\le L_b\,dx,\qquad L_b=\frac a\pi+\frac{\pi b}{2}.\tag{5.4}$$

Equivalently, for $y>x$ on the lifted real line, $g(y)-g(x)\le L_b(y-x)$. This includes all downward jumps.

For each $\varepsilon\in(0,A)$ choose a point with $g(x)>A-\varepsilon$. To its left,

$$g(x-s)\ge A-\varepsilon-L_bs\quad\left(0\le s\le\frac{A-\varepsilon}{L_b}\right).$$

This triangular region fits in a single period, since $A\le a$ and $L_b\ge a/\pi$, so $A/L_b\le\pi$. Its area is $(A-\varepsilon)^2/(2L_b)$. Letting $\varepsilon\downarrow0$ gives

$$\frac{A^2}{2L_b}\le P\le2\pi b,
\qquad A^2\le4ab+2\pi^2b^2.\tag{5.5}$$

If $b\le\delta A$ and $0\lt \delta\lt 1/(\sqrt2\pi)$, then

$$A\le\frac{4a\delta}{1-2\pi^2\delta^2}.\tag{5.6}$$

This holds for every finite array. The condition on $\delta$ is needed only for this explicit rearrangement; $A\le a$ remains valid for all $\delta$.

## 5.3 A positive-measure construction with a matching coefficient

For a provisional ratio $d\in(0,1)$ define

$$s=\frac{a/\pi}{1+2\pi^2d^2/(1+d)^2},\qquad
A=\frac{4\pi s d}{(1+d)^2}
=\frac{4ad}{(1+d)^2+2\pi^2d^2},\qquad b=dA,$$

$$\ell=\frac{A+b}{s}=\frac{4\pi d}{1+d}\lt 2\pi.\tag{5.7}$$

Construct a right-continuous periodic current $g_d$ on $[0,2\pi)$ by

$$g_d(x)=\begin{cases}-b+sx,&0\le x\lt \ell,\\-b,&\ell\le x\lt 2\pi.\end{cases}\tag{5.8}$$

It rises from $-b$ to left limit $A$, then jumps down by $A+b$. Since $(A+b)^2=4\pi sb$, its mean is zero. Its suprema are exactly $A$ and $-b$.

Let $G_d$ be its zero-mean primitive. The same elementary primitive bound (5.3) holds for this waveform. Its derivative is $s\,1_{(0,\ell)}dx-(A+b)\delta_\ell$. Moreover

$$s+\pi b/2=a/\pi.$$

Consequently the measure (5.2) has a nonnegative bounded density and one positive atom of mass $(A+b)/(2a)$ at $\ell$. It has total mass one, so Theorem 5.1 supplies a probability measure realizing $g_d$. Explicitly the atom mass is

$$m_d=\frac{2d(1+d)}{(1+d)^2+2\pi^2d^2}\lt 1.\tag{5.9}$$

The strict inequality follows because the denominator minus its numerator is $1+(2\pi^2-1)d^2>0$. The representing measure is the translate by $-\pi$ of

$$m_d\delta_\ell+\rho_d(x)\,dx,\qquad
\rho_d(x)=\frac1{2\pi}-\frac{s1_{(0,\ell)}(x)+G_d(x)/4}{2a}.\tag{5.10}$$

The density is explicitly nonnegative; the construction never uses negative junction strengths. It is bounded and piecewise continuous, with possible jumps at the ramp endpoints.

## 5.4 Finite arrays and the supremum

**Lemma 5.2 (bounded-variation discretization).** Suppose $f$ is a right-continuous periodic function of bounded variation and a measure has the form $\mu=\mu_{\rm at}+\rho(x)dx$, where $\mu_{\rm at}$ has finite support and $\rho\ge0$ is bounded. Keep every atom in place, partition the density into cells of length at most $h$, and put each cell's exact mass at a chosen point of that cell. The resulting finite measure $\mu_h$ has the same total mass and obeys

$$\sup_x|(f*\mu_h)(x)-(f*\mu)(x)|
\le h\|\rho\|_\infty\operatorname{Var}_{\mathbb T}(f).\tag{5.11}$$

*Proof.* The atomic contribution cancels exactly. Within one cell the integral error is at most the cell mass times the oscillation of $f(x-\cdot)$ there. The cell mass is at most $h\|\rho\|_\infty$. The sum of cell oscillations is at most the total variation on the translated circle. The bound is independent of $x$ and includes the one-sided limits at jumps. $\square$

For a requested ratio $\delta$, first choose $0\lt d\lt \delta$ in (5.7). Keep the atom in (5.10) exactly, and discretize only its bounded density. By (5.11), the current is uniformly approximated as closely as needed; here $\operatorname{Var}(f_a)=4a$. If the error is $\varepsilon\lt A$ and

$$\varepsilon\lt \frac{(\delta-d)A}{1+\delta},\tag{5.12}$$

the finite approximation satisfies $A_h\ge A-\varepsilon>0$ and $B_h\le dA+\varepsilon\le\delta A_h$.

For this fixed $d$, send the mesh to zero. The supremum over finite arrays is at least $A(d)$. Then let $d\uparrow\delta$ and use continuity of the expression in (5.7). This proves

$$\mathcal A_a(\delta)\ge\frac{4a\delta}{(1+\delta)^2+2\pi^2\delta^2}\quad(0\lt \delta\lt 1).\tag{5.13}$$

Combining (5.6) and (5.13),

$$\frac{4a\delta}{(1+\delta)^2+2\pi^2\delta^2}
\le\mathcal A_a(\delta)
\le\frac{4a\delta}{1-2\pi^2\delta^2}
\quad\left(0\lt \delta\lt \frac1{\sqrt2\pi}\right).\tag{5.14}$$

Division by $\delta$ and the squeeze theorem give

$$\lim_{\delta\downarrow0}\frac{\mathcal A_a(\delta)}\delta=4a.\tag{5.15}$$

Setting $a=1/2$ proves the sharp balanced-endpoint coefficient $2$. For this physical normalization, the optimal normalized energy cost satisfies $\delta E_{\inf}/(\bar\Phi J)\to1/2$.

No finite array is asserted to attain the continuous construction exactly. The lower bound is for the supremum over the original finite design domain, with the ratio preserved before taking limits. This distinction is essential because replacing a discontinuous kernel by weak measure convergence alone would not justify a uniform current bound.

# 6. Meaning and limits

The fixed-resource converse is essential: a highly asymmetric design may retain a large forward current by consuming increasing total arm energy. Uniformly scaling all arm energies changes the current amplitude, but not its asymmetry or the normalized frontier (1.3). The proof shows that exponentially weak high harmonics impose an exponentially small best forward current after total-energy normalization. Positivity prevents a design from cancelling that cost with negative arm resources. At $\tau=1$, the cusp supplies algebraic Fourier tails. The exact inverse criterion then gives a linear frontier with sharp coefficient two. In particular $\mathcal A_\tau(\delta)/\delta\to0$ for every fixed $\tau\lt 1$, while the balanced value tends to two. This is a fixed-parameter singular endpoint statement, not a proved joint crossover law.

The statements keep $\tau$ fixed while $\delta\downarrow0$. The constants in (2.2) degenerate as $q\uparrow1$. We do not claim a uniform crossover formula when mismatch and rectification target vanish together. The balanced endpoint theorem also does not model smoothing by finite temperature, charging energy, inductance, or noise. Such smoothing can change the high-frequency spectrum and therefore requires a separate analysis.

The model permits arbitrary finite arm count, arbitrarily small positive arm energies, and freely selected phase offsets. It does not charge for flux-control hardware, constrain lithographic granularity, or establish achievable operating power. The result is a rigorous limit within this specified static design class, not a statement about every superconducting diode.

# References

[B23] A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov, *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*, SciPost Physics **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). Final published text: [TU Delft repository](https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf).

[S22] R. Seoane Souto, M. Leijnse, and C. Schrade, *The Josephson diode effect in supercurrent interferometers*, Physical Review Letters **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). Inspected author version: [arXiv:2205.04469v1](https://arxiv.org/html/2205.04469v1).

[H23] R. Haenel and O. Can, *Superconducting diode from flux biased Josephson junction arrays*, [arXiv:2212.02657v1](https://arxiv.org/html/2212.02657v1) (2022 preprint). The inspected version is cited to delimit the prior Fourier construction; publication metadata is recorded separately in the source audit.

[V25] R. A. Hovhannisyan, *Intrinsic nonreciprocity in asymmetric Josephson junctions with non-sinusoidal current-phase relations*, Physical Review Research **7**, 023279 (2025). DOI: [10.1103/v41v-1qjw](https://doi.org/10.1103/v41v-1qjw). Inspected [final published PDF](https://journals.aps.org/prresearch/pdf/10.1103/v41v-1qjw).

[HHL14] E. M. Harrell, A. Henrot, and J. Lamboley, *On the local minimizers of the Mahler volume*, [arXiv:1104.3663v2](https://arxiv.org/pdf/1104.3663v2) (2014 version), Section 3.1. Cited for the classical distributional support-function condition, not for the Josephson optimization problem.

[L97] Y. Lonke, *On zonoids whose polars are zonoids*, [arXiv:math/9707210v1](https://arxiv.org/pdf/math/9707210v1) (1997), Introduction and Section 2. Cited for the classical planar zonoid and cosine-transform background.

# Verification scope

This is an analytic research manuscript. Version-bound review and reproduction evidence are stored alongside it. A written proof, internal independent review, numerical checks, and Lean kernel verification are distinct evidence levels. No external peer review or experimental validation is claimed. The complete Lean proof remains to be implemented.
