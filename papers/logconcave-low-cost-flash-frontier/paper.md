---
title: "Exact Gamma Capacity and Low-Cost Transitions in Positive Additive Channels"
date: "26 November 2026"
lang: en
fontsize: 10pt
geometry: margin=24mm
colorlinks: true
---

# Abstract

We study memoryless positive additive channels under a linear mean-input constraint. For every fixed nonexponential positive log-concave noise density with a finite exponential tail slope, we identify the first nonlinear capacity deficit and its joint frontier with any diverging peak constraint. For Gamma noise of every shape strictly between one and two, we go beyond this asymptotic envelope: a positive beta-kernel deconvolution realizes a clipped-density/exponential-tail output and gives the exact capacity, a unique optimizing probability input, and a scalar budget parametrization valid at every positive budget. The optimal input has an atom at zero, a positive support gap, and an absolutely continuous tail with an integrably divergent edge density; at shape two an additional threshold atom appears. Above shape two, local onset regularity rules out the same output construction, and tightness strengthens this obstruction to a strict dual gap at every finite budget. A single explicit crossover function describes every joint approach of the shape to one from above and the budget to zero, including arbitrary oscillating parameter ratios. Finally, a uniform binary-mixture divergence formula yields necessary and sufficient amplitude conditions for all feasible full-budget binary signaling schedules. It identifies logarithmic overshoot penalties and explicit failures of relative amplitude concentration as a sufficient criterion. Exact capacities above shape two, general multi-level input classification, and uniformity over the entire noise class are not asserted.

# 1. Model, contribution, and context

Let \(N\) have a probability density \(f\), strictly positive on \((0,\infty)\), zero on \(( -\infty,0)\), and log-concave on its support. Suppose the one-sided slopes of \(\log f\) satisfy

\[
\lim_{x\to\infty}(\log f)'_\pm(x)=-r,
\qquad 0\lt r\lt \infty.                                      \tag{1.1}
\]

The value of the density at zero is immaterial. Nondifferentiability in the interior and non-strict log-concavity are allowed. Write

\[
\ell(x)=\log f(x)+rx,\qquad
\Delta(t)=\mathbb E[\ell(N+t)-\ell(N)],\quad t\ge0.       \tag{1.2}
\]

In Sections 2-8 and 11, \(f\) is fixed as the budget tends to zero. Section 10 separately treats a noise parameter changing jointly with the budget. The channel is

\[
Y=X+N,\qquad X\ge0,\quad X\ \text{independent of }N.
\]

For arbitrary Borel input laws, define

\[
C(P;A)=\sup_{0\le X\le A,\ \mathbb EX\le P}I(X;X+N),
\qquad C(P)=C(P;\infty).                              \tag{1.3}
\]

All logarithms are natural, and rates are in nats per channel use. This is not a queueing model or a capacity-per-elapsed-time calculation. A density such as a Gamma density has a scale: expressions involving its logarithm use the same fixed reference measure throughout. Adding a constant to \(\ell\) changes neither \(\Delta\) nor the final assertions.

The zero-cost input and normalized relative-entropy characterization of capacity per unit cost are classical [1]. In this model, the first-order coefficient is \(r\); we provide a direct proof but do not present this coefficient as new. The problem addressed here is the first nonzero deficit from \(rP\), its dependence on a growing peak budget, and the amplitude structure forced by attaining that deficit.

Madiman, Nayar, and Tkocz [2, Section 2.2] treat the same nonnegative mean-constrained additive model as one application of entropy inequalities. Their Theorem 6, explicitly attributed there to Verdu [9], compares positive-noise capacity with the exponential-noise baseline through a relative-entropy term. Their constant-gap Corollary 8 additionally requires a non-increasing density, a condition not satisfied by Gamma shapes above one. These bounds supply important context, but do not state the noise-dependent vanishing deficit proved below. We do not claim an improvement of their general entropy inequalities. Wideband asymptotics [3] and second-order expansions of mutual information in Gaussian-noise settings [4] explain why a first-order energy or cost efficiency may not describe the next scale. Their respective assumptions and asymptotic variables differ from the present positive-noise, linear-cost problem.

An unpublished companion manuscript [5] solves the additive two-stage exponential case at all budgets. Its clipped-density/exponential-tail construction and single-crossing information-radius certificate are direct methodological antecedents. Its fixed unequal-rate and equal-rate low-cost expansions are already known special cases here. The general asymptotic argument uses that certificate without requiring the trial density to be a realizable convolution output. Sections 9-10 resolve this realizability issue for a continuum of noninteger Gamma shapes and determine the joint approach to the exponential endpoint. The shape-two exact solution and the integer multi-stage obstruction in [5] remain antecedents; the noninteger positive inverse and unrestricted joint-limit formula are separate assertions. Section 11 supplies an input-side necessary and sufficient condition for binary signaling, including the finer overshoot scale that relative amplitude concentration misses.

For every shape \(1\lt \alpha\lt 2\) and every positive mean budget, we determine the exact capacity and unique probability input; positive beta-kernel inversion establishes attainability, while a local onset obstruction gives a strict dual gap above shape two. A single explicit function then describes every joint approach to the exponential-noise endpoint from shapes above one and zero budget.

The support theorems of Fahs and Abou-Faycal [6] assume a noise density positive and continuous on the entire real line, and their principal tail comparison separates costs growing strictly faster or slower than the logarithmic inverse tail. A half-line Gamma density with linear cost is outside that direct scope. Bartczak, Nayar, and Zwara [7] give Gamma-noise capacity bounds under a variance constraint, which differs from the nonnegative mean-budget problem. Bouette, Luzzi, and Wang [8] discuss convolution realizability under a covert output-divergence constraint; no result here is claimed to solve that different operational problem. The neuro-spike application [10] was accessible through metadata and abstract only, so no theorem-level improvement over that model is asserted. These comparisons are limited to the materials actually inspected, and do not establish global priority.

# 2. Main results

Except when explicitly stated, exclude the exactly exponential density \(f(x)=r e^{-rx}\). Set

\[
L=L(P)=\log\frac1{rP},\qquad t_0=\frac Lr,
\qquad k(t)=\frac{\Delta(t)}t\quad(t>0).                \tag{2.1}
\]

All asymptotic statements in this section are as \(P\downarrow0\).

**Theorem 1 (unrestricted deficit).** Under (1.1),

\[
\boxed{\ rP-C(P)\sim Pk(t_0)
       =\frac{rP}{L}\Delta(L/r).\ }                    \tag{2.2}
\]

No regular-variation assumption on \(\ell\) or \(\Delta\) is required. If additionally \(\ell(x)=O(\log x)\), then

\[
C(P)=rP-\frac{rP}{L}
  \left[\ell(L/r)-\mathbb E\ell(N)\right]+o(P/L).       \tag{2.3}
\]

The stronger absolute remainder in (2.3) is asserted only under its additional assumption.

**Theorem 2 (joint peak frontier).** Let \(A(P)\to\infty\) be any deterministic peak schedule and put

\[
b(P)=\min\{A(P),L(P)/r\}.
\]

Then

\[
\boxed{\ rP-C(P;A(P))\sim Pk(b).\ }                    \tag{2.4}
\]

For sufficiently small \(P\), the binary law

\[
\Pr(X=b)=P/b,\qquad \Pr(X=0)=1-P/b                     \tag{2.5}
\]

attains (2.4). Its prescription depends only on \(r,P,A\). The conclusion is pointwise for each fixed noise law, not uniform over the entire noise class and not a compound-channel theorem. Neither monotonicity of \(A\) nor convergence of \(A/t_0\) is needed. The unrestricted case is included by taking \(A\equiv\infty\).

Call an admissible input family \(X_P\) **deficit-optimal** if

\[
rP-I(X_P;X_P+N)=(1+o(1))Pk(b).                         \tag{2.6}
\]

This is equivalent to an \(o(Pk(b))\) gap from capacity, and is stronger than first-order optimality. Let \(M_P=\mathbb EX_P\) and \(q_P\) be the output density.

**Theorem 3 (necessary budget and amplitude structure).** Every deficit-optimal family satisfies

\[
M_P/P\to1,\quad
\mathbb E\Delta(X_P)\sim Pk(b),\quad
r(P-M_P)+D(q_P\Vert f)=o(Pk(b)).                       \tag{2.7}
\]

If, in addition, \(\Delta\) is regularly varying at infinity with index \(\rho\in[0,1)\), meaning

\[
\frac{\Delta(ct)}{\Delta(t)}\longrightarrow c^\rho
\quad\text{for every }c>0,
\]

then for every fixed \(\varepsilon>0\),

\[
\boxed{\ \frac1P\mathbb E\!\left[
 X_P\mathbf1_{\{|X_P/b-1|>\varepsilon\}}\right]
 \longrightarrow0.\ }                                \tag{2.8}
\]

Equivalently, the probability measure obtained by weighting the input law by its contribution to the mean cost concentrates at relative amplitude one. This is a necessary condition only. It does not assert ordinary input-probability concentration, a universal transmission probability \(\Pr(X_P>0)\sim P/b\), or the existence or uniqueness of an exact capacity optimizer.

If \(A/t_0\to c\in(0,\infty)\), regular variation gives the concrete comparison

\[
\frac{rP-C(P;A)}{rP-C(P)}\longrightarrow
\begin{cases}
c^{\rho-1},&0\lt c\lt 1,\\
1,&c\ge1.
\end{cases}                                           \tag{2.9}
\]

Thus a fixed fractional peak reduction below \(L/r\) has a calculable leading penalty. Section 7 shows that the restriction \(\rho\lt 1\) in (2.8) is substantive.

# 3. Basic integrability and the exact deficit identity

**Lemma 4.** The function \(\ell\) is concave, nondecreasing, and satisfies \(\ell(x)/x\to0\). The noise has finite moments of every fixed order, finite differential entropy, and \(\mathbb E|\ell(N)|\lt \infty\). The function \(\Delta\) is continuous, nondecreasing, concave, sublinear, and vanishes at zero. For nonexponential \(f\), it is strictly positive at every positive argument; \(k\) is positive, nonincreasing, and tends to zero.

*Proof.* Concavity of \(\log f\) makes its one-sided slopes nonincreasing; their limit is \(-r\). Consequently the slopes of \(\ell\) are nonnegative and decrease to zero. This gives concavity, monotonicity, and sublinearity. For each \(\delta\in(0,r)\),

\[
f(x)\le K_\delta e^{-(r-\delta)x}
\quad\text{for all sufficiently large }x.              \tag{3.1}
\]

A finite concave function cannot tend to \(+\infty\) at the finite left endpoint while remaining finite inside its interval. More explicitly, for fixed \(0\lt a\lt b\), the concave-slope inequality bounds \(\log f(x)\) above for \(0\lt x\lt a\) by the secant slope between \(a\) and \(b\). Together with (3.1), this proves that \(f\) is bounded. On a bounded interval, \(u|\log u|\) is bounded for \(0\le u\le\sup f\). At infinity, \(\log f=-rx+\ell(x)\), sublinearity and (3.1) give entropy integrability. These observations establish the stated moment and logarithmic integrability properties even if \(\ell(x)\to-\infty\) at zero.

For fixed \(t>0\), \(\ell(N+t)\) is integrable, using its lower bound \(\ell(t)\) and an affine upper bound. Averaging concave nondecreasing translated functions gives the same properties for \(\Delta\). Dominated convergence with \(\ell(N+1)-\ell(N)\) gives continuity at zero; interior continuity also follows from concavity. If \(d_t\) is a nonnegative supergradient of \(\ell\) at \(t\),

\[
0\le\mathbb E[\ell(N+t)-\ell(t)]\le d_t\mathbb EN,
\qquad d_t\to0.                                      \tag{3.2}
\]

Thus \(\Delta(t)=\ell(t)-\mathbb E\ell(N)+o(1)=o(t)\). If \(\Delta(t)=0\) for a positive \(t\), positivity of \(f\), continuity, and nonnegative increments imply \(\ell(x+t)=\ell(x)\) for every \(x>0\). A nondecreasing periodic function is constant, so \(f\) must be exactly exponential. Finally, concavity and \(\Delta(0)=0\) imply that \(\Delta(t)/t\) is nonincreasing. \(\square\)

Let

\[
f_x(y)=f(y-x)\mathbf1_{\{y>x\}}.
\]

Direct integration gives

\[
D(f_x\Vert f)=rx-\Delta(x),\qquad
0\le D(f_x\Vert f)\le rx.                              \tag{3.3}
\]

The density ratio on its support obeys

\[
\frac{f_x(y)}{f(y)}
=e^{rx+\ell(y-x)-\ell(y)}\le e^{rx}.                  \tag{3.4}
\]

For any input law \(\mu\) of finite mean \(M\), let \(q_\mu=\mu*f\). The relative-entropy chain rule, whose left side is finite by (3.3), yields

\[
\int D(f_x\Vert f)\,d\mu(x)
=I_\mu(X;Y)+D(q_\mu\Vert f).
\]

For \(M\le P\), therefore,

\[
\boxed{\ rP-I_\mu
=r(P-M)+\mathbb E_\mu\Delta(X)+D(q_\mu\Vert f).\ }    \tag{3.5}
\]

Every term on the right is nonnegative and finite. In particular, \(I_\mu\le rM\) and \(C(P)\le rP\).

For the binary input of amplitude \(t\ge P\) and probability \(p=P/t\), the chi-square divergence gives

\[
\chi^2(f_t\Vert f)
=\int f_t(y)\frac{f_t(y)}{f(y)}\,dy-1
\le e^{rt}-1.
\]

Since \(D(u\Vert v)\le\chi^2(u\Vert v)\), its mixture output \(m=(1-p)f+pf_t\) satisfies

\[
D(m\Vert f)\le p^2\chi^2(f_t\Vert f)
\le p^2(e^{rt}-1).
\]

Inserting this in (3.5) proves

\[
C(P)\ge rP-\frac Pt\Delta(t)
             -\left(\frac Pt\right)^2(e^{rt}-1).       \tag{3.6}
\]

The same bound applies to \(C(P;A)\) whenever \(t\le A\).

# 4. A finite-budget dual certificate

For \(s>0\), define

\[
\begin{split}
F_s&=\int_0^s f(y)\,dy,\\
B_s&=\int_0^s(s-y)f(y)\,dy,\\
\lambda_s&=\frac{\int_0^s f(y)\log(f(y)/f(s))\,dy}{B_s},
\qquad a_s=r-\lambda_s.                               \tag{4.1}
\end{split}
\]

We will show that \(0\lt \lambda_s\lt r\) for all sufficiently large \(s\). At such a threshold set

\[
Z_s=F_s+\frac{f(s)}{\lambda_s},\qquad
q_s(y)=\frac1{Z_s}
\begin{cases}
f(y),&0\lt y\lt s,\\
f(s)e^{-\lambda_s(y-s)},&y\ge s.
\end{cases}                                           \tag{4.2}
\]

**Lemma 5 (dual certificate).** If \(\lambda_s>0\), the density (4.2) satisfies, for every \(x\ge0\),

\[
D(f_x\Vert q_s)
=d_s+\lambda_s x-G_s(x)
\le d_s+\lambda_s x,                                  \tag{4.3}
\]

where \(d_s=D(f\Vert q_s)\), and

\[
0\le d_s\le\log Z_s\le\frac{f(s)}{\lambda_s}.          \tag{4.4}
\]

*Proof.* On the entire positive half-line put

\[
g_s(y)=\log\frac{f(y)}{f(s)}+\lambda_s(y-s).
\]

This is concave, \(g_s(s)=0\), and its definition implies

\[
\int_0^s f(y)g_s(y)\,dy=0.                            \tag{4.5}
\]

On \((0,s)\), either \(g_s\) vanishes identically, or it has a negative part followed by a positive part. To see the ordering, a point with \(g_s(y)>0\) and the point \((s,0)\) force nonnegativity between them by concavity. The weighted mean zero excludes an everywhere nonnegative or everywhere nonpositive nonzero function. Zero intervals cause no difficulty.

For fixed \(x\ge0\), the function

\[
w_x(y)=\frac{f(y-x)}{f(y)}\mathbf1_{\{y>x\}}
\]

is nondecreasing: increments of a concave function are nonincreasing in their base point, so \(\log f(y-x)-\log f(y)\) is nondecreasing in \(y>x\). The zero extension below \(x\) preserves monotonicity. Also \(w_x\le e^{rx}\), ensuring the required integrability. Subtract \(w_x(c)\) in the integral (4.5), with \(c\) any sign-transition point. Both sides of the transition then have a nonnegative product. Hence

\[
G_s(x):=\int_0^s f(y)w_x(y)g_s(y)\,dy
=\begin{cases}
\displaystyle\int_x^s f(y-x)g_s(y)\,dy,&x\lt s,\\
0,&x\ge s
\end{cases}
\ \ge0.                                               \tag{4.6}
\]

The identity

\[
\log q_s(y)=-\log Z_s+\log f(s)
-\lambda_s(y-s)+g_s(y)\mathbf1_{\{y\lt s\}}
\]

implies (4.3) by integrating against \(f_x\); the value at \(x=0\) uses (4.5). All terms are integrable by Lemma 4 and the bounded-ratio bound.

Concavity also gives \(g_s(y)\le0\) for \(y>s\). Indeed, a positive value at such a point would make the secant slope from \(s\) positive, forcing \(g_s(y)\lt 0\) for every \(y\lt s\), contrary to (4.5). Thus \(q_s\ge f/Z_s\) everywhere, giving \(d_s\le\log Z_s\). Nonnegativity of divergence gives \(d_s\ge0\), and \(\log Z_s\le Z_s-1\le f(s)/\lambda_s\). \(\square\)

Average (4.3) over an admissible input and use the relative-entropy chain rule with reference \(q_s\). It follows that

\[
C(P)\le\lambda_sP+d_s\le(r-a_s)P+\log Z_s.
\]

Together with (3.6), this proves the fully finite-budget inequalities

\[
\boxed{\ 
\max\{0,a_sP-d_s\}\le rP-C(P)
\le\frac Pt\Delta(t)+\left(\frac Pt\right)^2(e^{rt}-1),
\ }                                                   \tag{4.7}
\]

for \(t\ge P\) and any threshold with \(\lambda_s>0\). Replacing \(d_s\) by \(\log Z_s\) or \(f(s)/\lambda_s\) gives successively simpler lower bounds. The trial density \(q_s\) is used only as a dual reference; it need not equal \(\mu*f\) for any probability law \(\mu\). This is the point at which the general argument avoids a deconvolution-positivity requirement.

# 5. Threshold asymptotics and proof of Theorem 1

The definitions in (4.1) give the exact identity

\[
a_s=\frac{F_s\ell(s)-\mathbb E[\ell(N)\mathbf1_{\{N\le s\}}]}{B_s}.
                                                               \tag{5.1}
\]

Let \(\mu_N=\mathbb EN\), and write

\[
\begin{split}
e_s&=\mathbb E(N-s)_+,\\
j_s&=\mathbb E[(\ell(N)-\ell(s))\mathbf1_{\{N>s\}}],\\
\epsilon_s&=\mathbb E[\ell(N+s)-\ell(s)].
\end{split}
\]

Then

\[
B_s=s-\mu_N+e_s,\qquad
a_s=\frac{\Delta(s)-\epsilon_s+j_s}{s-\mu_N+e_s}.
                                                               \tag{5.2}
\]

For a supergradient \(v_s\ge0\) of \(\ell\) at \(s\), concavity gives

\[
0\le\epsilon_s\le\mu_Nv_s\to0,\qquad
0\le j_s\le v_se_s\to0.
\]

Since \(\Delta(s)=o(s)\), (5.2) yields the additive estimate

\[
sa_s=\Delta(s)+o(1).                                  \tag{5.3}
\]

For all large \(s\), the numerator in (5.1) is strictly positive: nonconstant \(\ell\) is strictly below \(\ell(s)\) on a set of positive \(f\)-measure. Equation (5.3) gives \(a_s\to0\), so \(0\lt a_s\lt r\) and \(0\lt \lambda_s\lt r\), as promised.

Take \(t=t_0=L/r\) in (3.6). The binary remainder obeys

\[
\left(\frac P{t_0}\right)^2(e^{rt_0}-1)
\le\frac{rP}{L^2}
=o\left(\frac{rP}{L}\Delta(t_0)\right),                \tag{5.4}
\]

because \(\Delta(t_0)\) is bounded away from zero. For the matching dual bound, choose any fixed real \(c\) and set

\[
s_P=\frac{L+2\max\{\ell(2L/r),0\}+3\log L+c}{r}.
                                                               \tag{5.5}
\]

Sublinearity gives \(s_P/t_0\to1\), and eventually \(t_0\le s_P\le2t_0\). Monotonicity of \(\ell\) gives

\[
f(s_P)=e^{-rs_P+\ell(s_P)}
\le rP L^{-3}e^{-c},\qquad d_{s_P}=O(P/L^3).           \tag{5.6}
\]

Concavity and monotonicity of \(\Delta\) imply

\[
\frac{t_0}{s_P}\le
\frac{k(s_P)}{k(t_0)}\le1.                            \tag{5.7}
\]

Now (5.3), positivity of \(\Delta(t_0)\), and (5.6) show that the lower bound in (4.7) is \((1+o(1))Pk(t_0)\). Equation (5.4) supplies the upper bound. This proves (2.2), and also proves directly that \(C(P)/P\to r\).

For (2.3), assume \(\ell(x)=O(\log x)\). Concavity gives \(v_x=O(\log x/x)\), for example by comparison with the secant from a fixed interior point to \(x\). The threshold increment is \(s_P-t_0=O(\log L)\), so

\[
\ell(s_P)-\ell(t_0)=o(1),\qquad
\Delta(t_0)=\ell(t_0)-\mathbb E\ell(N)+o(1).
\]

Equations (5.2)-(5.3) and \(\Delta(s_P)=O(\log L)\) therefore give

\[
t_0a_{s_P}=\ell(t_0)-\mathbb E\ell(N)+o(1).
\]

Both the binary remainder (5.4) and the dual intercept (5.6) are \(o(P/L)\). Substituting in (4.7) establishes (2.3). \(\square\)

# 6. Peak constraints and all deficit-optimal input families

## 6.1. Proof of the joint frontier

For finite \(A>0\), monotonicity of \(k\) and (3.5) show

\[
I_\mu\le rM-\mathbb E\Delta(X)
\le[r-k(A)]M\le[r-k(A)]P.                             \tag{6.1}
\]

The final step is legitimate because \(r-k(A)=D(f_A\Vert f)/A\ge0\). Thus the deficit is at least \(Pk(A)\), and it is also at least the unrestricted deficit. On the region of budgets where \(A\le t_0\), (6.1) gives the desired lower bound \(Pk(b)\) exactly. Where \(A>t_0\), Theorem 1 gives the lower bound \((1+o(1))Pk(b)\). These statements remain valid when the two regions alternate arbitrarily.

For the opposite bound, use (2.5). Since \(b\to\infty\), it is admissible for small \(P\). Its remainder in (3.6) is bounded by

\[
\frac{P^2}{b^2}(e^{rb}-1)
\le\frac{P}{rb^2}
=o\left(P\frac{\Delta(b)}b\right).                    \tag{6.2}
\]

This proves Theorem 2. It also shows directly why the same binary prescription attains the leading deficit for each fixed density in the class. \(\square\)

## 6.2. Excluding excessive amplitudes by output divergence

Under (2.6), \(I\le rM_P\) and \(k(b)\to0\) imply \(M_P/P\to1\). Define a finite cost-weighted measure

\[
\nu_P(B)=\frac1P\mathbb E[X_P\mathbf1_{\{X_P/b\in B\}}],
\qquad \nu_P([0,\infty))=M_P/P.                       \tag{6.3}
\]

We first prove, without regular variation, that for every \(\varepsilon>0\),

\[
\nu_P((1+\varepsilon,\infty))\to0.                    \tag{6.4}
\]

When \(A\le t_0\), the relevant mass is identically zero. When \(A>t_0\), \(b=t_0\). Fix \(\theta\in(0,r)\), and put \(u=(1+\varepsilon/2)t_0\). The entropy variational bound gives

\[
D(q_P\Vert f)\ge
\theta\mathbb E(Y-u)_+
-\log\mathbb E e^{\theta(N-u)_+}.                     \tag{6.5}
\]

This inequality can first be applied to bounded truncations of the nonnegative test function, then passed to the limit. Only a first moment under \(q_P\) is needed; an exponential moment of the input is not assumed. Since \(N\ge0\),

\[
\mathbb E(Y-u)_+\ge\mathbb E(X_P-u)_+
\ge\frac{\varepsilon}{2(1+\varepsilon)}
\mathbb E[X_P\mathbf1_{\{X_P>(1+\varepsilon)t_0\}}].   \tag{6.6}
\]

Choose a sufficiently small \(\delta>0\) such that \(\theta\lt r-\delta\) and \((1+\varepsilon/2)(r-\delta)>r\). The tail envelope (3.1) gives

\[
\begin{split}
\mathbb E e^{\theta(N-u)_+}-1
&=\int_u^\infty f(y)(e^{\theta(y-u)}-1)\,dy\\
&=O(e^{-(r-\delta)u})=o(P).
\end{split}                                           \tag{6.7}
\]

But (3.5) and (2.6) imply \(D(q_P\Vert f)=O(Pk(b))=o(P)\). Equations (6.5)-(6.7) prove (6.4).

## 6.3. Allocation of the leading deficit

If \(A\le t_0\), monotonicity of \(k\) gives \(\mathbb E\Delta(X_P)\ge M_Pk(b)\). On the other region, fix \(\eta>0\). Equation (6.4) and \(M_P/P\to1\) give cost mass \(1-o(1)\) below \((1+\eta)b\). Since \(\Delta\) is nondecreasing,

\[
k((1+\eta)b)\ge\frac{k(b)}{1+\eta}.
\]

Consequently

\[
\liminf\frac{\mathbb E\Delta(X_P)}{Pk(b)}
\ge\frac1{1+\eta}.
\]

Let \(\eta\downarrow0\). The upper bound follows from (3.5) and (2.6), proving \(\mathbb E\Delta(X_P)\sim Pk(b)\). The other two nonnegative terms of (3.5) must sum to \(o(Pk(b))\). This proves (2.7) also for alternating peak regimes.

## 6.4. Cost-weighted concentration under regular variation

Only the lower-amplitude side of (2.8) remains. Fix \(\varepsilon\in(0,1)\), \(\eta>0\), and put

\[
m_P=\nu_P([0,1-\varepsilon]),\qquad
u_P=\nu_P((1+\eta,\infty))=o(1).
\]

Monotonicity of \(k\) gives

\[
\frac{\mathbb E\Delta(X_P)}{Pk(b)}
\ge m_P\frac{k((1-\varepsilon)b)}{k(b)}
+(M_P/P-m_P-u_P)\frac{k((1+\eta)b)}{k(b)}.             \tag{6.8}
\]

Since \(k\) is regularly varying with index \(\rho-1\lt 0\), the two ratios converge to

\[
a=(1-\varepsilon)^{\rho-1}>1,\qquad
d=(1+\eta)^{\rho-1}\lt 1.
\]

Using (2.7) in (6.8) yields

\[
\limsup m_P\le\frac{1-d}{a-d}.
\]

Letting \(\eta\downarrow0\) makes the right side zero. Together with (6.4), this proves (2.8). Replacing the normalizing factor \(P\) by \(M_P\) is equivalent because \(M_P/P\to1\). Finally, (2.9) follows from regular variation and monotonicity by squeezing \(A/t_0\) between fixed constants arbitrarily close to its limit. \(\square\)

# 7. Boundary examples

## 7.1. The regular-variation index one

Let \(r=1\), and define

\[
\phi(x)=\int_0^x\frac{du}{\log(e+u)},\qquad
f(x)=Z^{-1}e^{-x+\phi(x)}.                             \tag{7.1}
\]

The derivative \(\phi'=1/\log(e+x)\) is positive, decreases to zero, and gives a concave \(\phi\). Thus \(f\) satisfies all standing assumptions, and \(Z\) is finite. Elementary differentiation of \(x/\log x\), or l'Hopital's rule, gives \(\phi(x)\sim x/\log x\). By (3.2),

\[
\Delta(t)=\phi(t)-\mathbb E\phi(N)+o(1)
\sim t/\log t.
\]

This is regular variation of index one. Theorem 1 yields \(P-C(P)\sim P/\log L\). For any fixed \(c\in(0,1)\), the binary law of amplitude \(cL\) and probability \(P/(cL)\) has a deficit at most

\[
P\frac{\Delta(cL)}{cL}
+O(P^{2-c}/L^2)
\sim P/\log L.
\]

Its deficit is at least the capacity deficit, so it is deficit-optimal. Nevertheless its entire cost-weighted amplitude is at \(cL\), not \(L\). This disproves an extension of (2.8) to \(\rho=1\).

## 7.2. An exact exponential tail without log-concavity

Let \(\eta\) be any smooth function on \([0,\infty)\), equal to one on \([0,1]\), zero on \([2,\infty)\), and between zero and one elsewhere. For \(H>1\), set

\[
h_H(x)=1+(H-1)\eta(x),\qquad
f_H(x)=Z_H^{-1}e^{-x}h_H(x).                           \tag{7.2}
\]

This density is smooth and positive on the positive half-line, and its logarithmic derivative equals \(-1\) for all \(x>2\). Smoothness across zero of its zero extension is not asserted. For a shift by two,

\[
D((f_H)_2\Vert f_H)=2+\mathbb E\log h_H(N).
\]

Moreover,

\[
\Pr(N\le1)=\frac{H(1-e^{-1})}{Z_H}
\ge\frac{H(1-e^{-1})}{H(1-e^{-2})+e^{-2}}
\ge1-e^{-1}.
\]

Consequently

\[
D((f_H)_2\Vert f_H)\ge2+(1-e^{-1})\log H.              \tag{7.3}
\]

For fixed \(H\), the shift likelihood ratio is at most \(e^2H\), so the binary-mixture divergence is \(O(P^2)\) for input amplitude two. Therefore

\[
\liminf_{P\downarrow0}\frac{C_H(P)}P
\ge1+\frac{1-e^{-1}}2\log H.                          \tag{7.4}
\]

The right side is arbitrarily large although every density has the same exact exponential tail slope one. Thus the tail slope by itself cannot give the first-order conclusion, much less the nonlinear deficit. This counterexample preserves the derivative-based tail assumption (1.1); it does not rely on an oscillatory tail whose derivative limit fails to exist.

# 8. Explicit noise families

## 8.1. Arbitrary fixed Gamma shape greater than one

For \(N\sim\operatorname{Gamma}(\alpha,\text{rate }r)\), with fixed \(\alpha>1\),

\[
\ell(x)=\alpha\log r-\log\Gamma(\alpha)+(\alpha-1)\log x.
\]

Differentiating the Gamma integral gives \(\mathbb E\log N=\psi(\alpha)-\log r\), where \(\psi=\Gamma'/\Gamma\). Theorem 1 therefore gives

\[
\boxed{\ C(P)=rP-
\frac{rP(\alpha-1)}{L}
\left[\log L-\psi(\alpha)\right]+o(P/L).\ }            \tag{8.1}
\]

Here \(\Delta\) is slowly varying, so \(\rho=0\). Theorem 3 applies, and a fixed fractional peak \(A\sim cL/r\), \(c\lt 1\), multiplies the leading deficit by \(1/c\). Formula (8.1) is a fixed-shape statement and is not asserted uniformly as \(\alpha\downarrow1\). The unrestricted joint limit is instead given by Theorem 8.

At \(\alpha=1\), \(\Delta\equiv0\), and the exactly exponential channel instead has

\[
C(P)=\log(1+rP),\qquad rP-C(P)\sim(rP)^2/2.            \tag{8.2}
\]

For completeness, an exponential output with mean \(P+1/r\) maximizes entropy among nonnegative laws of that mean. It is attained by an input having mass \(\lambda/r\) at zero and, with the remaining probability, an exponential of rate \(\lambda=r/(1+rP)\). Multiplying Laplace transforms verifies the output and its mean. The entropy difference proves (8.2). The zero-increment case is therefore correctly excluded from (2.2).

## 8.2. Finite cascades of exponential stages

Let \(N\) be a sum of finitely many independent exponential variables. Write \(r\) for the smallest rate, \(m\) for its multiplicity, and \(r_j>r\) for the other rates. If there is just one stage, use (8.2). Otherwise,

\[
f(x)\sim A_0x^{m-1}e^{-rx},\qquad
A_0=\frac{r^m}{\Gamma(m)}
\prod_{r_j>r}\frac{r_j}{r_j-r}.                        \tag{8.3}
\]

Here is a self-contained verification of the shape and tail facts needed to apply our theorem. Convolution with an exponential of rate \(a\) sends a density \(g\) to

\[
h(x)=ae^{-ax}H(x),\qquad H(x)=\int_0^x e^{au}g(u)\,du.
\]

If \(k_0(u)=e^{au}g(u)\) is log-concave, its primitive \(H\) is log-concave. At a differentiability point, set \(q=(\log k_0)'(x)\). If \(q\le0\), then \(qH\le k_0(x)\). If \(q>0\), the concave tangent bound gives
\(k_0(u)\le k_0(x)e^{-q(x-u)}\) for \(u\lt x\), so again \(qH\le k_0(x)\). Hence
\((k_0/H)'=(k_0'H-k_0^2)/H^2\le0\). The same conclusion follows almost everywhere for a nonsmooth log-concave function, whose logarithm is locally absolutely continuous. Thus \(\log H\) is concave. Induction starting with an exponential proves log-concavity of every finite cascade.

For the tail, split \(N=G+W\), where \(G\) is Gamma with shape \(m\) and rate \(r\), and \(W\) is the sum of the faster stages. Direct conditioning gives

\[
f(x)=\frac{r^m}{\Gamma(m)}x^{m-1}e^{-rx}
\mathbb E\!\left[e^{rW}(1-W/x)^{m-1}
                   \mathbf1_{\{W\lt x\}}\right].
\]

Dominated convergence and \(\mathbb Ee^{rW}=\prod r_j/(r_j-r)\) prove (8.3), also for \(m=1\). Concavity and \(\log f(x)/x\to-r\) give the derivative limit (1.1).

Writing \(h(N)=-\mathbb E\log f(N)\) and \(\mu_N=\mathbb EN\), (2.3) becomes

\[
rP-C(P)=\frac{rP}{L}
\left[(m-1)\log L+\kappa\right]+o(P/L),                \tag{8.4}
\]

\[
\kappa=\log A_0-(m-1)\log r+h(N)-r\mu_N.
\]

If \(m=1\) and the cascade is not a single exponential, \(\ell\) increases to \(\log A_0\), and \(\kappa=\lim\Delta(t)>0\). For \(m\ge2\), \(\kappa\) may be negative; the growing logarithmic term ensures eventual positivity. Two-stage special cases are contained in [5]. The statement is pointwise in fixed rates, and gives no uniform expansion when rates coalesce with the budget.

## 8.3. Sublinear stretched logarithmic corrections

For fixed \(r,c>0\) and \(0\lt \beta\lt 1\), let

\[
f(x)=Z^{-1}\exp[-rx+cx^\beta].
\]

The assumptions hold, and (3.2) gives \(\Delta(t)\sim ct^\beta\). Consequently

\[
rP-C(P)\sim c r^{1-\beta}P L^{\beta-1}.               \tag{8.5}
\]

The concentration index is \(\rho=\beta\), and the peak factor in (2.9) is \(c_0^{\beta-1}\) for a peak ratio \(c_0\in(0,1)\). The constants \(c\) and \(c_0\) have different roles.


# 9. Exact Gamma capacity and the realizability boundary

## 9.1. The exact all-budget theorem

**Theorem 6 (exact Gamma capacity and unique optimizer).**

Let \(1 \lt  \alpha \le  2\), put \(\beta = \alpha - 1\), and let

\[
 f(y)=\frac{y^{\alpha-1}e^{-y}}{\Gamma(\alpha)}\mathbf1_{y>0},
 \qquad N\sim\Gamma(\alpha,1).
\]

Inputs are arbitrary Borel laws on \([0,\infty)\), independent of \(N\), and satisfy \(\mathbb EX \le  P\). Rates are in nats per use. No peak, variance, elapsed-time or queue constraint is imposed.

For \(s>0\) set

\[
 F_s=\int_0^s f(y)\,dy,\quad
 B_s=\int_0^s(s-y)f(y)\,dy,\quad
 H_s=\int_0^s f(y)\log(s/y)\,dy,
\]
\[
 a_s=\frac{\beta H_s}{B_s},\qquad
 \lambda_s=1-a_s,\qquad c_s=a_s-\frac\beta s.
 \tag{G1}
\]

There is a unique \(s_* > \beta\) with \(a_{s_*}=1\). For every \(s>s_*\), \(0\lt \lambda_s\lt 1\) and \(c_s>0\). Define

\[
 Z_s=F_s+\frac{f(s)}{\lambda_s},\qquad p_s=Z_s^{-1},
\]
\[
 q_s(y)=p_s\begin{cases}
 f(y),&0\lt y\lt s,\\
 f(s)e^{-\lambda_s(y-s)},&y\ge s.
 \end{cases} \tag{G2}
\]

The map

\[
 P_s=\int_0^\infty yq_s(y)\,dy-\alpha
 =\frac{f(s)}{\lambda_s^2 Z_s}
       [1-\alpha\lambda_s+s a_s\lambda_s]
 \tag{G3}
\]

is a smooth, strictly decreasing bijection from \((s_*,\infty)\) onto \((0,\infty)\).

For each \(P>0\), let \(s=s(P)\) be its unique inverse. The exact capacity is

\[
 \boxed{C_\alpha(P)=\lambda_sP+d_s},\qquad
 d_s=\log Z_s+a_s(s-\alpha)
           +\beta[\psi(\alpha)-\log s]. \tag{G4}
\]

Equivalently, with the standard Gamma entropy

\[
 h_\alpha=\alpha+\log\Gamma(\alpha)-\beta\psi(\alpha),
\]

\[
 C_\alpha(P)=\log Z_s-h_\alpha-\log f(s)
                   +\lambda_s(\alpha+P-s).
 \tag{G5}
\]

Here \(\psi=\Gamma'/\Gamma\). The maximizing input exists and is unique. Its output is exactly \(q_s\).

For \(1\lt \alpha\lt 2\), put

\[
 h_s(t)=e^{a_st}-(1+t/s)^\beta,\qquad t\ge0,
\]
\[
 u_s(t)=\frac1{\Gamma(2-\alpha)}
 \left[c_s t^{1-\alpha}
       +\int_0^t(t-v)^{1-\alpha}h_s''(v)\,dv\right].
 \tag{G6}
\]

The unique maximizing probability law is

\[
 \boxed{\mu_s=p_s\delta_0+
 p_sf(s)\,e^{-t}u_s(t)\,dt\quad (x=s+t,\ t>0).}
 \tag{G7}
\]

There is no mass in \((0,s]\); the atom at zero and the strictly positive density on \((s,\infty)\) give the complete input law. Its right-edge behavior is

\[
 \frac{d\mu_s}{dx}(s+t)
 \sim\frac{p_sf(s)c_s}{\Gamma(2-\alpha)}t^{1-\alpha}
 \quad(t\downarrow0). \tag{G8}
\]

For \(\alpha=2\), the formula becomes the ordinary measure

\[
 \boxed{\mu_s=p_s\delta_0+p_sf(s)c_s\delta_s
       +p_sf(s)a_s^2e^{-\lambda_st}\,dt\quad(x=s+t,t>0).}
 \tag{G9}
\]

Thus the absolutely continuous tail with an integrably divergent density for \(1\lt \alpha\lt 2\) has an additional boundary atom at shape two. This statement specifies exact optimal support, not merely a sufficient signaling construction.

For rate \(r>0\), rescale the input and output by \(r\): \(C_{\alpha,r}(P)=C_\alpha(rP)\), the physical threshold is \(s(rP)/r\), and the rate-one optimizer is divided by \(r\).

## 9.2. Scalar threshold and signs

Differentiation under the integrals gives

\[
 H_s'=F_s/s,\qquad B_s'=F_s,
\]
\[
 a_s'=\frac{F_s}{B_s}\left(\frac\beta s-a_s\right),
 \qquad\lambda_s'=\frac{F_s}{B_s}c_s. \tag{G10}
\]

For \(0\lt y\lt s\), \(\log(s/y)>(s-y)/s\). Since \(f>0\), this proves \(a_s>\beta/s\), hence \(c_s>0\), \(a_s'\lt 0\) and \(\lambda_s'>0\) for every \(s>0\).

Using \(f(y)\sim y^\beta/\Gamma(\alpha)\) as \(y\downarrow 0\),

\[
 F_s\sim\frac{s^\alpha}{\alpha\Gamma(\alpha)},\quad
 H_s\sim\frac{s^\alpha}{\alpha^2\Gamma(\alpha)},\quad
 B_s\sim\frac{s^{\alpha+1}}{\alpha(\alpha+1)\Gamma(\alpha)},
\]
\[
 a_s\sim\frac{\beta(\alpha+1)}{\alpha s}\longrightarrow\infty.
 \tag{G11}
\]

At infinity, the Gamma logarithmic moment is finite and

\[
 H_s=\log s-\psi(\alpha)+o(1),\quad
 B_s=s-\alpha+o(1),\quad a_s\to0. \tag{G12}
\]

Strict monotonicity and continuity imply exactly one \(a_s=1\) root. Since \(a_s>\beta/s\), this root obeys \(s_*>\beta\). All formulas above are therefore well defined on \(s>s_*\).

## 9.3. Positive deconvolution without an assumed inverse theorem

For \(1\lt \alpha\lt 2\),

\[
 h_s(0)=0,\qquad h_s'(0)=c_s>0,
\]
\[
 h_s''(t)=a_s^2e^{a_st}
       +\frac{\beta(1-\beta)}{s^2}(1+t/s)^{\beta-2}>0.
 \tag{G13}
\]

Consequently \(u_s\) in (G6) is strictly positive and locally integrable. Near zero the integral term is \(O(t^{2-\alpha})\), whereas the first term is a positive constant times \(t^{1-\alpha}\), proving (G8).

For \(\gamma>0\), write \(k_\gamma(t)=t^{\gamma-1}/\Gamma(\gamma)\) on \(t>0\). Euler's beta integral gives

\[
 k_\gamma*k_\eta=k_{\gamma+\eta}. \tag{G14}
\]

This identity follows directly by substituting \(v=tu\) in the convolution; no formal fractional-derivative manipulation is required. Formula (G6) is

\[
 u_s=c_sk_{2-\alpha}+k_{2-\alpha}*h_s''.
\]

Tonelli's theorem applies to these nonnegative functions. Hence

\[
 k_\alpha*u_s=c_sk_2+k_2*h_s''
 =c_st+\int_0^t(t-v)h_s''(v)\,dv=h_s(t). \tag{G15}
\]

Multiplying by \(e^{-t}\) shows that convolving the tail measure in (G7) with the Gamma density gives

\[
 p_sf(s)e^{-t}h_s(t)
 =p_s[f(s)e^{-\lambda_st}-f(s+t)],\qquad t>0.
 \tag{G16}
\]

Below \(s\) the tail contributes zero. Adding \(p_s \delta_0\) proves the pointwise convolution identity

\[
 \mu_s*f=q_s. \tag{G17}
\]

Although (G7) was initially defined as a nonnegative locally finite measure, Tonelli and \(\int f=\int q_s=1\) now give \(\mu_s([0,\infty))=1\). Thus it is a probability measure, without assuming its normalization in advance. The first moment of \(q_s\) is finite, so the nonnegative convolution and Tonelli give \(\mathbb E_\mu X=\mathbb E_qY-\mathbb EN=P_s\lt \infty\).

For \(\alpha=2\), \(k_2(t)=t\), \(h_s(t)=e^{a_st}-1-t/s\), and \(h_s''(t)=a_s^2e^{a_st}\). Define the conjugated inverse measure as \(c_s \delta_0+h_s''(t)dt\). Convolution with \(k_2\) gives \(c_st+\int_0^t(t-v)h_s''(v)dv=h_s(t)\), proving (G9) by exactly the same normalization and moment argument.

The output's unnormalized exponential tail strictly exceeds \(f\) for all \(y>s\), since

\[
 \log\frac{f(s+t)}{f(s)e^{-\lambda_st}}
   =\beta\log(1+t/s)-a_st\lt 0.
\]

Thus \(Z_s>1\) and \(0\lt p_s\lt 1\). The positive tail in (G7) or (G9) makes \(P_s>0\).

## 9.4. Full information-radius certificate and equality

Define on \(y>0\)

\[
 g_s(y)=\log\frac{f(y)}{f(s)}+\lambda_s(y-s)
       =\beta\log(y/s)-a_s(y-s).
 \tag{G18}
\]

By (G1), \(\int_0^s f g_s=0\). The function is strictly concave, tends to negative infinity at zero, vanishes at \(s\), and has negative derivative at \(s\), because \(g_s'(s)=-c_s\lt 0\). Therefore it has exactly one sign change from negative to positive inside \((0,s)\) and is negative for \(y>s\).

For the shifted density \(f_x(y)=f(y-x)\mathbf1_{\{y>x\}}\), put

\[
 G_s(x)=\begin{cases}
 \int_x^s f(y-x)g_s(y)\,dy,&0\lt x\lt s,\\
 0,&x=0\text{ or }x\ge s.
 \end{cases} \tag{G19}
\]

For \(x>0\), the extended likelihood ratio

\[
 w_x(y)=e^x(1-x/y)_+^\beta
\]

is nondecreasing everywhere and strictly increasing on \((x,\infty)\). Subtract its value at the sign-transition point of \(g_s\) from \(w_x\) inside \(\int_0^s f g_s=0\). Products on both sides are nonnegative, and on a positive-measure interval they are strictly positive for every \(0\lt x\lt s\). Consequently

\[
 G_s(x)>0\quad(0\lt x\lt s),\qquad G_s(x)=0\quad(x=0\text{ or }x\ge s).
 \tag{G20}
\]

Direct integration of the piecewise logarithm of \(q_s\) gives

\[
 D(f_x\Vert q_s)=d_s+\lambda_sx-G_s(x),
 \qquad d_s=D(f\Vert q_s). \tag{G21}
\]

All integrals exist: Gamma has finite moments and logarithmic moment, \(g_s\) has only a logarithmic left-end singularity, and \(w_x\le e^x\) on its support. In particular \(0\le D(f_x\Vert q_s)\le d_s+\lambda_s x\).

For any finite-mean input \(\mu\), averaging (G21) and using the relative-entropy chain rule gives

\[
 I_\mu=D(f\Vert q_s)+\lambda_s\mathbb E_\mu X
        -\mathbb E_\mu G_s(X)-D(\mu*f\Vert q_s). \tag{G22}
\]

The left-side averaged divergence is finite by the preceding bound, so this chain rule never subtracts two infinite quantities. For (G7)/(G9), the convolution is \(q_s\) and its support lies in \(\{0\}\cup [s,\infty)\), where \(G_s\) vanishes. Therefore

\[
 I_{\mu_s}=d_s+\lambda_sP_s,
\]

which attains the upper bound in (G22) for the constraint \(\mathbb EX\le P_s\). In fact the complete exact gap identity is

\[
 \boxed{C_\alpha(P_s)-I_\mu
 =\lambda_s(P_s-\mathbb E_\mu X)
 +D(\mu*f\Vert q_s)+\mathbb E_\mu G_s(X).} \tag{G23}
\]

Every term is nonnegative. A maximizer must use the full mean budget, have output \(q_s\), and place no mass in \((0,s)\). The output determines the input uniquely: taking nonnegative Laplace transforms gives

\[
 \mathcal L\mu(z)=\frac{\mathcal Lq_s(z)}{(1+z)^{-\alpha}},
 \qquad z\ge0,
\]

and probability measures on \([0,\infty)\) have unique Laplace transforms. Thus (G7)/(G9) is the unique maximizer.

Finally, using \(\int_0^s f g_s=0\),

\[
 d_s=\log Z_s+\int_s^\infty f(y)g_s(y)\,dy
     =\log Z_s-h_\alpha-\log f(s)+\lambda_s(\alpha-s).
\]

Substituting the Gamma entropy gives (G4)-(G5).

## 9.5. Every positive budget occurs exactly once

The Gamma integration-by-parts identity

\[
 \int_0^s yf(y)\,dy=\alpha F_s-sf(s)
\]

and the elementary first moment of an exponential tail prove (G3).

For a direct strict-monotonicity argument, let \(m_s=\mathbb E_{q_s}Y=\alpha+P_s\), \(T_s=f(s)/(\lambda_s Z_s)\), and \(m_{\mathrm{tail}}=s+1/\lambda_s\). The logarithmic derivative of the unnormalized density in (G2), away from \(y=s\), is

\[
 v_s(y)=\begin{cases}0,&y\lt s,\\
 -c_s-\lambda_s'(y-s),&y>s.
 \end{cases}
\]

The matching values of the two density branches cancel boundary terms. Differentiation under integrals is valid locally in \(s>s_*\), because the tails have uniformly positive exponential decay in a neighborhood of each such \(s\). Thus \(m_s'=\operatorname{Cov}_{q_s}(Y,v_s(Y))\). Conditional on \(Y>s\), \(Y-s\) is exponential of rate \(\lambda_s\). Consequently

\[
 \boxed{P_s'=-T_s\left[
 \left(c_s+\frac{\lambda_s'}{\lambda_s}\right)(m_{\mathrm{tail}}-m_s)
 +\frac{\lambda_s'}{\lambda_s^2}\right]\lt 0.} \tag{G24}
\]

Indeed \(c_s>0\), \(\lambda_s'>0\), and \(m_{\mathrm{tail}}>m_s\) because the head of \(q_s\) has positive probability and lies strictly below \(s\).

As \(s\downarrow  s_*\), \(\lambda_s\downarrow 0\), \(f(s)\) tends to a finite positive number, and \(Z_s\sim f(s)/\lambda_s\). Hence the mean of \(q_s\) diverges like \(1/\lambda_s\), so \(P_s\to \infty\). As \(s\to \infty\), \(\lambda_s \to 1\), \(F_s \to 1\), and the exponential Gamma tail makes both \(f(s)\) and \(s f(s)\) tend to zero. Equation (G3) then gives \(P_s \to 0\). Continuity and (G24) establish the asserted bijection.

The capacity is differentiable with

\[
 C_\alpha'(P)=\lambda_{s(P)}, \tag{G25}
\]

and is strictly concave. One can derive this without differentiating (G4): the exact dual supporting line at each \(P\) has slope \(\lambda_{s(P)}\); as \(P\) varies these slopes are continuous and strictly decreasing. The usual secant squeeze gives (G25), and strict decrease gives strict concavity.

## 9.6. Sharp failure of this exact-output construction above shape two

**Theorem 7 (strict realizability boundary).** Now let \(\alpha>2\) and keep all definitions (G1)-(G2), with \(s>s_*\). The scalar threshold, signs, \(G_s\ge 0\), and dual certificate remain valid; positive deconvolution is the point that fails.

Suppose a probability law \(\mu\) satisfied \(\mu*f=q_s\). For \(y>0\),

\[
 \frac{(\mu*f)(y)}{f(y)}
 =\int_{[0,y)} e^x(1-x/y)^\beta\,d\mu(x).
\]

As \(y\downarrow 0\), the contribution of \((0,y)\) is bounded by \(e^y \mu((0,y)) \to 0\), so the ratio tends to \(\mu(\{0\})\). Since \(q_s/f=p_s\) below \(s\), necessarily \(\mu(\{0\})=p_s\). Subtracting this atom gives zero convolution on \((0,s)\); positivity of the kernel forces \(\mu((0,s))=0\).

For small \(t>0\), the remaining output can therefore be bounded by

\[
 q_s(s+t)-p_sf(s+t)
 =\int_{[s,s+t)} f(s+t-x)\,d\mu(x)
 \le\frac{t^\beta}{\Gamma(\alpha)}\mu([s,s+t])
 \le\frac{t^\beta}{\Gamma(\alpha)}. \tag{G26}
\]

But the defining tail of \(q_s\) gives

\[
 q_s(s+t)-p_sf(s+t)
 =p_sf(s)e^{-t}h_s(t)
 =p_sf(s)c_st+O(t^2). \tag{G27}
\]

Since \(\beta=\alpha-1>1\) and \(c_s>0\), (G26)-(G27) contradict each other. Thus no probability input realizes \(q_s\). 

The associated dual bound is in fact strictly loose at every finite mean budget:

\[
 C_\alpha(P)\lt d_s+\lambda_sP\qquad
 (\alpha>2,\ s>s_*,\ 0\le P\lt \infty). \tag{G28}
\]

If equality held, choose feasible inputs \(\mu_n\) with mutual information tending to the upper bound. The nonnegative gap identity (G22) forces \(D(\mu_n*f\Vert q_s) \to 0\); Pinsker's inequality yields total-variation convergence of their outputs to \(q_s\). The common first-moment bound makes \((\mu_n)\) tight, so a subsequence converges weakly to a probability law \(\mu\), whose mean is at most \(P\) by lower semicontinuity. Convolution with the fixed Gamma law is weakly continuous. Consequently \(\mu*f=q_s\), contradicting the preceding local impossibility. This proves (G28) even without assuming existence of a capacity-achieving input for \(\alpha>2\).

This is an exact boundary for the sharpness and realizability of the clipped-density/exponential-tail certificate. It does **not** identify the actual optimal support or exact capacity for \(\alpha>2\); those questions remain unresolved here.


# 10. A universal joint transition at the exponential endpoint

## 10.1. Statement

**Theorem 8 (all joint paths to shape one and zero budget).** Let \(C_{1+\varepsilon}(p)\) be the capacity of \(Y=X+N\), with \(N\sim\operatorname{Gamma}(1+\varepsilon,1)\), \(X\ge0\), \(\mathbb EX\le p\), and \(0\lt \varepsilon\le1\). Put \(D_\varepsilon(p)=p-C_{1+\varepsilon}(p)\). The budget is dimensionless: for noise rate \(r\), use \(p=rP\). For \(s>0\), define

\[
H_0(s)=\int_0^s\frac{1-e^{-y}}{y}\,dy,
\quad B_0(s)=s-1+e^{-s},\quad A(s)=H_0(s)/B_0(s),
\]
\[
J(s)=e^{-s}\big((s+1)A(s)-1\big).
\]

The function \(J\) decreases continuously and strictly from infinity to zero; write \(S=J^{-1}\). The integrand below tends to zero at the lower endpoint, so the following crossover function is finite:

\[
\Phi(t)=\int_0^t A(S(u))\,du\qquad(t>0).
\]

Along every joint path \(\varepsilon\downarrow0\) and \(p\downarrow0\),

\[
\boxed{\quad D_\varepsilon(p)\sim\varepsilon^2\Phi(p/\varepsilon).\quad}
\tag{C1}
\]

There is no convergence requirement on the ratio \(p/\varepsilon\). The endpoint equivalents are

\[
\Phi(t)\sim\frac{t^2}{2}\quad(t\to\infty),\qquad
\Phi(t)\sim t\frac{\log\log(1/t)}{\log(1/t)}\quad(t\downarrow0).
\tag{C2}
\]

Thus the three regimes are

\[
\begin{aligned}
\varepsilon/p\to0&:\quad D_\varepsilon(p)\sim p^2/2,\\
p/\varepsilon\to t\in(0,\infty)&:\quad
 D_\varepsilon(p)/p^2\to\Phi(t)/t^2,\\
p/\varepsilon\to0&:\quad
 D_\varepsilon(p)\sim\varepsilon p\,
 \frac{\log\log(\varepsilon/p)}{\log(\varepsilon/p)}.
\end{aligned}
\]

The last scale depends on \(\log(\varepsilon/p)\). Substituting a moving shape into the fixed-shape expansion (8.1) does not establish this joint result. Approach to shape one from below is outside the statement.

## 10.2. Exact parametrization used

Set \(\alpha=1+\varepsilon\) and \(f_\varepsilon(y)=e^{-y}y^\varepsilon/\Gamma(1+\varepsilon)\). At thresholds with \(\lambda_\varepsilon(s)>0\), write

\[
F_\varepsilon(s)=\int_0^s f_\varepsilon(y)\,dy,
\quad B_\varepsilon(s)=\int_0^s(s-y)f_\varepsilon(y)\,dy,
\]
\[
H_\varepsilon(s)=\int_0^s f_\varepsilon(y)\log(s/y)\,dy,
\quad a_\varepsilon(s)=\varepsilon H_\varepsilon(s)/B_\varepsilon(s),
\quad\lambda_\varepsilon(s)=1-a_\varepsilon(s),
\]
\[
Z_\varepsilon(s)=F_\varepsilon(s)+f_\varepsilon(s)/\lambda_\varepsilon(s),
\]
\[
p_\varepsilon(s)=\frac{f_\varepsilon(s)}{Z_\varepsilon(s)\lambda_\varepsilon(s)^2}
\left[a_\varepsilon(s)(s+1+\varepsilon)-s a_\varepsilon(s)^2-\varepsilon\right].
\tag{C3}
\]

Theorem 6 proves that \(p_\varepsilon\) is a continuous strictly decreasing bijection onto \((0,\infty)\), and that
\(C'_\alpha(p)=\lambda_\varepsilon(s_\varepsilon(p))\), where \(s_\varepsilon\) is its inverse. In this section only, also write \(a_\varepsilon(p)=a_\varepsilon(s_\varepsilon(p))\) when the argument is a budget. The supporting-line inequality and continuous slopes prove this derivative without differentiating an infinite-dimensional optimum. The bounds \(0\le C_\alpha(p)\le p\) give continuity at zero. Integrating on positive budgets and taking the lower endpoint to zero yields

\[
D_\varepsilon(p)=\int_0^p a_\varepsilon(v)\,dv.
\tag{C4}
\]

As a function of budget, \(a_\varepsilon\) is positive, strictly increasing, and less than one.

## 10.3. Properties of the limiting functions

Integrating a nonnegative double integral gives
\(H_0(s)=\int_0^s e^{-y}\log(s/y)\,dy\). With \(F_0(s)=1-e^{-s}\), differentiation gives

\[
A'(s)=\frac{F_0(s)}{B_0(s)}\left(\frac1s-A(s)\right)\lt 0.
\]

Indeed, \(\log(s/y)>(s-y)/s\) on \(0\lt y\lt s\), so \(A(s)>1/s\). Consequently \(J(s)>0\), and

\[
J'(s)=e^{-s}\big((s+1)A'(s)-sA(s)+1\big)\lt 0.
\]

Taylor expansion at zero gives \(H_0(s)\sim s\), \(B_0(s)\sim s^2/2\), and \(A(s)\sim2/s\), so \(J(s)\sim2/s\). At infinity,

\[
H_0(s)=\log s+\gamma+E_1(s),\quad
A(s)\sim\log s/s,\quad J(s)\sim e^{-s}\log s,
\tag{C5}
\]

where \(\gamma\) is Euler's constant and \(E_1(s)=\int_s^\infty e^{-y}/y\,dy\). These limits establish the asserted range of \(J\). As \(t\to\infty\), one has \(S(t)\sim2/t\) and \(A(S(t))\sim t\). As \(t\downarrow0\),
\(S(t)\sim\log(1/t)\) and
\(A(S(t))\sim\log\log(1/t)/\log(1/t)\).
Integrating the first equivalent gives the large-\(t\) part of (C2). For the other part, \(A(S(t))\) is increasing in \(t\), and for every fixed \(c\in(0,1)\), its value at \(ct\) divided by its value at \(t\) tends to one. Integrating over \([ct,t]\), and then taking \(c\downarrow0\), proves \(\Phi(t)\sim tA(S(t))\). This proves (C2) directly.

## 10.4. Compact transition regime

As \(\varepsilon\downarrow0\), uniformly on each compact threshold interval in \((0,\infty)\), dominated integration gives

\[
a_\varepsilon(s)/\varepsilon\to A(s),\qquad
p_\varepsilon(s)/\varepsilon\to J(s).
\tag{C6}
\]

For the second limit, substitute \(f_\varepsilon(s)\to e^{-s}\), \(\lambda_\varepsilon(s)\to1\), and \(Z_\varepsilon(s)\to1\) in (C3). The root where \(a_\varepsilon=1\) tends to zero, so these compact intervals are eventually admissible. Strict monotonicity gives inverse squeezing, hence for each \(u>0\),

\[
a_\varepsilon(\varepsilon u)/\varepsilon\to A(S(u)).
\]

If \(p/\varepsilon\to t\in(0,\infty)\), monotonicity bounds these integrands on a fixed bounded \(u\)-interval by their values at its upper endpoint. Dominated convergence in (C4) yields \(D_\varepsilon(p)/\varepsilon^2\to\Phi(t)\). The same bound handles the varying upper endpoint. This proves (C1) in the compact transition regime.

## 10.5. Small relative budgets

Suppose \(p/\varepsilon\to0\). Inverse comparison using (C6) at any fixed threshold gives \(s_\varepsilon(p)\to\infty\). The following estimates hold uniformly for \(0\lt \varepsilon\le1\) as \(s\to\infty\). The Gamma densities are bounded at large \(y\) by a fixed multiple of \((1+y)e^{-y}\), and \(\psi(1+\varepsilon)\) is bounded. Integrating the omitted tails gives

\[
H_\varepsilon(s)=\log s-\psi(1+\varepsilon)+O((s+1)e^{-s/2}),
\quad B_\varepsilon(s)=s-1-\varepsilon+O((s+1)e^{-s/2}).
\]

Therefore

\[
a_\varepsilon(s)/\varepsilon\sim\log s/s,
\quad\lambda_\varepsilon(s)\to1,\quad Z_\varepsilon(s)\to1.
\]

The bracket in (C3), divided by \(\varepsilon\), is uniformly asymptotic to \(\log s\): in particular,
\(s a_\varepsilon(s)^2/\varepsilon=O(\log^2s/s)\). Thus

\[
\frac{p_\varepsilon(s)}{\varepsilon}
\sim\frac{e^{-s}s^\varepsilon\log s}{\Gamma(1+\varepsilon)}.
\tag{C7}
\]

Taking logarithms gives
\(\log(\varepsilon/p)=s-\varepsilon\log s-\log\log s+O(1)+o(1)\),
so \(s\sim\log(\varepsilon/p)\). Hence

\[
a_\varepsilon(p)\sim
\varepsilon\frac{\log\log(\varepsilon/p)}{\log(\varepsilon/p)}.
\]

For each fixed \(c\in(0,1)\), the same equivalent at \(cp\) gives
\(a_\varepsilon(cp)/a_\varepsilon(p)\to1\). By (C4) and monotonicity, integration over \([cp,p]\) followed by \(c\downarrow0\) proves
\(D_\varepsilon(p)\sim p a_\varepsilon(p)\).
Together with (C2), this proves (C1) in this regime. The argument retains \(s^\varepsilon\) exactly and remains valid when \(\varepsilon\log s\) is not small.

## 10.6. Large relative budgets

Suppose \(p/\varepsilon\to\infty\) and \(p\downarrow0\). Inverse comparison at any fixed threshold gives \(s_\varepsilon(p)\to0\). Uniformly for \(\alpha=1+\varepsilon\in[1,2]\), scale \(y=su\) and use \(e^{-su}=1+O(s)\) to obtain

\[
\frac{H_\varepsilon(s)}{B_\varepsilon(s)}
=\frac{\alpha+1}{\alpha s}(1+O(s)),\qquad
\frac{F_\varepsilon(s)}{f_\varepsilon(s)}
=\frac{s}{\alpha}(1+O(s)).
\tag{C8}
\]

Since \(\varepsilon\to0\), these estimates give
\(a_\varepsilon(s)\sim2\varepsilon/s\) and
\(\varepsilon/a_\varepsilon(s)\sim s/2\). Rewrite (C3) exactly as

\[
p_\varepsilon(s)=
\frac{a_\varepsilon(s)(\alpha+s\lambda_\varepsilon(s))-\varepsilon}
{\lambda_\varepsilon(s)(1+\lambda_\varepsilon(s)F_\varepsilon(s)/f_\varepsilon(s))}.
\]

The numerator divided by \(a_\varepsilon(s)\) tends to one, as does the last parenthesis. Hence
\(p\sim a_\varepsilon(s)/\lambda_\varepsilon(s)\).
Since \(p\to0\), necessarily \(a_\varepsilon(s)\to0\), \(\lambda_\varepsilon(s)\to1\), and therefore \(a_\varepsilon(p)\sim p\). For fixed \(u\in(0,1]\), apply the same argument at \(up\) to obtain
\(a_\varepsilon(up)/p\to u\). Monotonicity bounds the integrands by
\(a_\varepsilon(p)/p\to1\). Equation (C4) then gives
\(D_\varepsilon(p)/p^2\to\int_0^1u\,du=1/2\).
The large-\(t\) equivalent in (C2) proves (C1) here.

## 10.7. Unrestricted joint paths

For any sequence \((\varepsilon,p)\to(0,0)\), the ratios \(p/\varepsilon\) have a subsequence converging in the compactified interval \([0,\infty]\). Each of the three cases just proved makes
\(D_\varepsilon(p)/(\varepsilon^2\Phi(p/\varepsilon))\) tend to one on that subsequence. If (C1) failed, a sequence bounded away from one would have such a further subsequence, a contradiction. This proves the full joint theorem, including arbitrary oscillating ratios. \(\square\)

# 11. Uniform flash transitions and complete binary amplitude classification

## 11.1. Fixed-noise setting

Retain the assumptions of Section 1: a fixed density \(f>0\) on \((0,\infty)\), zero on the negative half-line, log-concave, with limiting log-density slope \(-r\), \(0\lt r\lt \infty\), excluding the exactly exponential density. Define

\[
\ell(x)=\log f(x)+rx,\qquad
\Delta(t)=\mathbb E[\ell(N+t)-\ell(N)],\qquad
k(t)=\Delta(t)/t.
\]

Lemma 4 establishes that \(\ell\) is nondecreasing and concave, \(m:=\mathbb E\ell(N)\) is finite absolutely, and

\[
\epsilon_t:=\mathbb E[\ell(N+t)-\ell(t)]\longrightarrow0,
\qquad
\Delta(t)=\ell(t)-m+\epsilon_t.
\tag{B1}
\]

The first equality also implies \(\epsilon_t\le v_t\mathbb EN\), where \(v_t\ge0\) is any supergradient of \(\ell\) at \(t\), with \(v_t\to0\). The increment \(\Delta\) is positive and nondecreasing on \((0,\infty)\); \(k\) is positive and nonincreasing, with \(k(t)\to0\).

For a peak schedule \(A(P)\to\infty\), allowing \(A=\infty\), put

\[
L=\log\frac1{rP},\qquad b=\min\{A(P),L/r\}.
\]

Theorems 1-2 prove \(rP-C(P;A)\sim Pk(b)\). The present result supplies a complete, noncircular test for **binary** signaling at arbitrary admissible amplitude; it does not classify all nonatomic or multilevel inputs.

## 11.2. A noise-dependent transition function

For \(u>0\), let

\[
H(u)=\left(1+\frac1u\right)\log(1+u)-1
     =\int_0^1\log(1+su)\,ds,
\qquad H(0)=0.
\tag{B2}
\]

For \(a>0\), define the one-dimensional, noise-only function

\[
\Phi_f(a)=\mathbb E H\!\left(ae^{\ell(N)}\right).
\tag{B3}
\]

This function does not involve an unknown output density, channel capacity, an optimizing input, or an asymptotic limit to be determined. It can be evaluated directly from the known noise law.

**Proposition 9 (properties of the transition function).** The function \(\Phi_f\) is finite, continuous and strictly increasing, with \(\Phi_f(0+)=0\) and \(\Phi_f(a)\to\infty\) as \(a\to\infty\). Set

\[
K_f=\mathbb E e^{\ell(N)}
   =\int_0^\infty e^{rx} f(x)^2\,dx\lt \infty.
\]

Then

\[
\Phi_f(a)\sim\frac{K_fa}{2}\quad(a\downarrow0),
\qquad
\Phi_f(a)=\log a+m-1+o(1)\quad(a\to\infty),
\tag{B4}
\]

and the following bound holds for all \(a>0\):

\[
\left|\Phi_f(a)-\log^+a\right|
\le 1+\mathbb E|\ell(N)|.
\tag{B5}
\]

*Proof.* Formula (B2) gives nonnegativity, strict increase, and \(H(u)\le u/2\). Moreover,

\[
\frac{dH(u)}{d\log u}
=1-\frac{\log(1+u)}u\in(0,1).
\tag{B6}
\]

Thus \(H\) is 1-Lipschitz as a function of \(\log u\). In particular
\(|H(ae^z)-H(a)|\le|z|\), which proves integrability and local dominated continuity of (B3). Strict increase follows pointwise since \(e^{\ell(N)}>0\).

The density is bounded on compact intervals, and its exponential-tail estimate gives \(e^{rx}f(x)^2=e^{-rx+2\ell(x)}\le e^{-rx/2}\) eventually, after enlarging the finite threshold. Hence \(K_f\lt \infty\). Because \(H(u)/u\to1/2\) at zero and \(H(ae^{\ell(N)})/a\le e^{\ell(N)}/2\), dominated convergence proves the first assertion of (B4).

For fixed \(z\), \(H(ae^z)-H(a)\to z\) as \(a\to\infty\); (B6) bounds the difference by \(|z|\). Since \(H(a)-\log a\to-1\), dominated convergence gives the second assertion of (B4). Finally \(|H(a)-\log^+a|\le1\): for \(a\le1\) use \(0\le H(a)\le H(1)\lt 1\); for \(a\ge1\), the difference \(H(a)-\log a\) decreases from \(2\log2-1\) to \(-1\), since its derivative is \(-\log(1+a)/a^2\). Apply (B6) again to obtain (B5). \(\square\)

Adding a constant \(c\) to \(\ell\) replaces \(a\) by \(ae^{-c}\) and \(\Phi_f(a)\) by the identical value. All subsequent formulas are invariant under that change of density normalization.

## 11.3. Uniform finite-budget KL approximation

Let \(t>0\), \(0\lt p\lt 1\), and let the binary input have mass \(p\) at \(t\) and mass \(1-p\) at zero. Write

\[
q=(1-p)f+pf_t,
\quad f_t(y)=f(y-t)\mathbf1_{\{y>t\}},
\quad a=p\exp\{rt-\ell(t)\}=p/f(t).
\tag{B7}
\]

Define

\[
\chi(p)=-\frac{\log(1-p)}p-1,
\qquad
B(p)=1+\frac{1-p}{p}\log(1-p).
\tag{B8}
\]

Both are nonnegative, \(\chi(p)\le p/[2(1-p)]\), and \(B(p)\le p\).

**Theorem 10 (uniform binary transition bound).** For every \(t>0\) and \(0\lt p\lt 1\),

\[
\Phi_f(a)-\epsilon_t-\chi(p)
\le \frac{D(q\Vert f)}p
\le \Phi_f(a)+B(p).
\tag{B9}
\]

Consequently, for \(p\le1/2\),

\[
\boxed{\quad
\left|\frac{D(q\Vert f)}p-\Phi_f(a)\right|
\le\epsilon_t+p.
\quad}
\tag{B10}
\]

The error is uniform over the entire range \(a\in(0,\infty)\). In particular, no condition that \(a\) be bounded or convergent is present.

*Proof.* On \(y>t\), put \(R(y)=f_t(y)/f(y)\); on \(y\le t\), put \(R(y)=0\). Let \(c=p/(1-p)\). Since \(q/f=(1-p)(1+cR)\), direct integration gives

\[
\begin{split}
D(q\Vert f)
&=\log(1-p)+(1-p)\int f\log(1+cR)
  +p\int f_t\log(1+cR)\\
&=\log(1-p)
 +p\,\mathbb E\left[
 \left(1+\frac1{cR(N+t)}\right)
 \log(1+cR(N+t))\right].
\end{split}
\tag{B11}
\]

The second step uses \(f\log(1+cR)=c f_t\log(1+cR)/(cR)\) on the positive support; the integrand is zero on the remaining support. Every term is finite, using the likelihood-ratio bound \(R\le e^{rt}\) from the original Lemma 4. Thus

\[
\frac{D(q\Vert f)}p
=\mathbb E H\!\left(\frac{p}{1-p}\,
 e^{rt+\ell(N)-\ell(N+t)}\right)-\chi(p).
\tag{B12}
\]

For each \(N>0\), the argument of \(H\) in (B12) equals

\[
a e^{\ell(N)}\exp\{h-\delta_t(N)\},
\qquad
h=-\log(1-p)\ge0,
\quad
\delta_t(N)=\ell(N+t)-\ell(t)\ge0.
\]

By monotonicity and (B6),

\[
H(ae^{\ell(N)})-\delta_t(N)
\le H(ae^{\ell(N)}e^{h-\delta_t(N)})
\le H(ae^{\ell(N)})+h.
\]

Average this inequality and use \(h-\chi(p)=B(p)\). This proves (B9). Expanding \(-\log(1-p)\) gives
\(\chi(p)=\sum_{j\ge1}p^j/(j+1)\le p/[2(1-p)]\). The elementary inequalities
\(-p/(1-p)\le\log(1-p)\le-p\) give \(0\le B(p)\le p\). If \(p\le1/2\), then \(\chi(p)\le p\), proving (B10). \(\square\)

With \(p=P/t\), the exact deficit identity in Section 3 now yields

\[
\boxed{\quad
rP-I_{P,t}
=\frac Pt\{\Delta(t)+\Phi_f(a)+E_{P,t}\},
\qquad |E_{P,t}|\le\epsilon_t+P/t
\quad}
\tag{B13}
\]

whenever \(P/t\le1/2\), where

\[
 a=\frac Pt e^{rt-\ell(t)}.
\tag{B14}
\]

This is a finite bound, not merely a formal asymptotic expansion. In the limit \(t\to\infty\), \(P/t\to0\), its additive error inside braces tends to zero uniformly in the degree of overshoot.

## 11.4. Complete binary amplitude classification

For every small \(P\), choose a feasible amplitude \(P\le t(P)\le A(P)\) and use the binary input with probability \(P/t(P)\) at \(t(P)\). Denote its information by \(I_{P,t}\). The following equivalence applies without regular variation and without any limit or monotonicity assumption on \(A(P)\), \(t(P)\), or \(a(P)\).

**Theorem 11 (necessary and sufficient amplitude conditions).** The binary family is deficit-optimal,

\[
rP-I_{P,t}\sim Pk(b),
\tag{B15}
\]

if and only if

\[
\boxed{\qquad
\frac{k(t)}{k(b)}\longrightarrow1,
\qquad
\frac{\Phi_f\bigl((P/t)e^{rt-\ell(t)}\bigr)}{\Delta(t)}
\longrightarrow0.
\qquad}
\tag{B16}
\]

Either side necessarily implies \(t(P)\to\infty\), \(P/t(P)\to0\), and \(\limsup t(P)/b(P)\le1\). The first of these implications is already forced by the first condition on the right.

*Proof: necessity.* If \(t\le T\) along budgets tending to zero, the exact deficit identity gives

\[
rP-I_{P,t}\ge Pk(t)\ge Pk(T)>0\cdot P,
\]

whereas \(Pk(b)=o(P)\). Therefore a deficit-optimal family has \(t\to\infty\), hence \(p=P/t\to0\). It is also first-order optimal: \(I_{P,t}/P\to r\).

Let \(u=rt\). Binary entropy gives

\[
\frac{I_{P,t}}P\le\frac{H_b(p)}P
\le r\frac{L+\log u+1}{u}.
\tag{B17}
\]

For fixed \(\eta>0\), the right-hand expression is decreasing for \(u\ge(1+\eta)L\) when \(L\) is large, and its value at \((1+\eta)L\) converges to \(r/(1+\eta)\lt r\). Thus \(\limsup rt/L\le1\). On the budgets for which \(A\le L/r\), feasibility already gives \(t\le b=A\). On the complementary budgets, \(b=L/r\) and the preceding entropy argument applies. Hence \(\limsup t/b\le1\), including when the peak regimes alternate.

Because \(\Delta\) is nondecreasing and \(k\) is nonincreasing,

\[
\frac{k(t)}{k(b)}\ge\min\{1,b/t\}=1-o(1).
\tag{B18}
\]

On the other hand \(rP-I_{P,t}=Pk(t)+D(q\Vert f)\) and \(D\ge0\), so (B15) forces \(k(t)/k(b)\to1\) and \(D=o(Pk(b))\). Dividing by \(p\) gives \(D/p=o(\Delta(t))\). By (B10), \(D/p=\Phi_f(a)+o(1)\); and \(\Delta(t)\) is eventually bounded below by a positive constant. Hence \(\Phi_f(a)=o(\Delta(t))\).

*Proof: sufficiency.* The first condition in (B16) and \(k(b)\to0\) imply \(t\to\infty\), since \(k\) has a strictly positive lower bound on every bounded interval. Thus \(p\to0\), \(\epsilon_t\to0\), and \(\Delta(t)\) is bounded away from zero. Substitute (B16) into (B13): the first term is \((1+o(1))Pk(b)\) and the remaining terms are \(o(Pk(t))\). This proves (B15). \(\square\)

This is stronger than relative cost concentration. Relative concentration provides only \(t/b\to1\) under strict regular variation; (B16) also gives the exact permitted upper excursion at the smaller boundary scale. No output KL needs to be evaluated to apply (B16).

## 11.5. The bounded and unbounded tail-correction cases

Because \(\Delta\) is positive and nondecreasing, precisely one of the following occurs.

### 11.5.1. Bounded correction

Suppose \(\ell(x)\uparrow\ell_\infty\lt \infty\). Equivalently, \(\Delta(t)\uparrow d\), where

\[
d=\ell_\infty-m>0.
\]

**Corollary 12.** A feasible binary family is deficit-optimal if and only if

\[
\frac{t}{b}\to1,
\qquad
rt-L-\log(rt)\longrightarrow-\infty.
\tag{B19}
\]

Indeed, for \(t\to\infty\), the first condition of (B16) is equivalent to \(t/b\to1\), and the second is equivalent to \(a\to0\), since \(\Delta\to d>0\) and \(\Phi_f(a)\to0\) if and only if \(a\to0\). Finally

\[
\log a=rt-L-\log(rt)-\ell(t).
\tag{B20}
\]

The fixed finite value of \(\ell_\infty\) does not affect divergence to \(-\infty\).

For a sharper boundary limit, take an unrestricted or otherwise feasible amplitude

\[
rt=L+\log L+c+o(1),\qquad c\in\mathbb R\ \text{fixed}.
\tag{B21}
\]

Let \(W=e^{\ell(N)-\ell_\infty}\in(0,1]\) and
\(\Theta_f(z)=\mathbb E H(zW)\). Then (B13) gives

\[
rP-I_{P,t}
=\frac{rP}{L}\{d+\Theta_f(e^c)\}+o(P/L),
\tag{B22}
\]

whereas Theorem 1 gives
\(rP-C(P)=(rP/L)d+o(P/L)\). Thus the positive excess
\((rP/L)\Theta_f(e^c)\) is a genuine leading loss, despite \(rt/L\to1\).

### 11.5.2. Unbounded correction

Suppose \(\Delta(t)\to\infty\). By (B5), (B16) is equivalent to

\[
\frac{k(t)}{k(b)}\to1,
\qquad
\bigl[rt-\log(t/P)-\ell(t)\bigr]_+
=o(\Delta(t)).
\tag{B23}
\]

If \(\Delta\) is regularly varying with index \(\rho\in[0,1)\), its strict ratio separation shows that the first condition in (B23) is equivalent to \(t/b\to1\). The forward direction follows by bounding any sequence with \(t/b\le1-\eta\) or \(t/b\ge1+\eta\) by the corresponding fixed ratio, using monotonicity and regular variation. The reverse direction follows directly from concavity and monotonicity, without regular variation.

More generally, when \(t/(L/r)\to1\) and \(\Delta\to\infty\), if

\[
\frac{\log^+a}{\Delta(L/r)}\longrightarrow\eta\in[0,\infty],
\]

then

\[
\frac{rP-I_{P,t}}{rP-C(P)}\longrightarrow1+\eta.
\tag{B24}
\]

The value \(+\infty\) is allowed. This follows from (B5), (B13), and the elementary squeeze \(\Delta(t)/\Delta(L/r)\to1\) whenever \(t/(L/r)\to1\).

## 11.6. Fixed Gamma shape: the logarithmic overshoot threshold

Let \(N\sim\operatorname{Gamma}(\alpha,\text{rate }r)\), with **fixed** \(\alpha>1\), and put \(\beta=\alpha-1\). Write \(V=rN\sim\operatorname{Gamma}(\alpha,1)\), \(u=rt\), and

\[
z=\frac{e^{u-L}}{u^\alpha},
\qquad
\Phi_\alpha(z)=\mathbb E H(zV^\beta).
\tag{B25}
\]

The expression \(\Phi_f(a)\) in (B13) is exactly \(\Phi_\alpha(z)\). In particular,

\[
\Phi_\alpha(z)\sim
\frac{\Gamma(2\alpha-1)}{2\Gamma(\alpha)}z
\quad(z\downarrow0),
\qquad
\Phi_\alpha(z)=\log z+\beta\psi(\alpha)-1+o(1)
\quad(z\to\infty).
\tag{B26}
\]

Here \(\mathbb E\log V=\psi(\alpha)\), obtained by differentiating the Gamma integral, and \(\mathbb EV^\beta=\Gamma(2\alpha-1)/\Gamma(\alpha)\).

**Corollary 13.** If

\[
rt=L+\kappa\log L+c+o(1)
\tag{B27}
\]

for fixed real \(\kappa,c\), then

\[
\boxed{\quad
\frac{rP-I_{P,t}}{rP-C(P)}
\longrightarrow
1+\frac{(\kappa-\alpha)_+}{\alpha-1}.
\quad}
\tag{B28}
\]

The allowed upper logarithmic coefficient is therefore \(\kappa=\alpha\) for deficit optimality. This is an operational asymptotic classification of binary input laws, not an assertion that the binary law is an exact finite-budget maximizer.

At the boundary \(\kappa=\alpha\), the finer loss is

\[
C(P)-I_{P,t}
=\frac{rP}{L}\Phi_\alpha(e^c)+o(P/L)>0\cdot(P/L)
\quad\text{asymptotically}.
\tag{B29}
\]

For every fixed \(\kappa\lt \alpha\), the same difference is \(o(P/L)\).

*Proof.* Formula (B27) implies \(u/L\to1\) and
\(z=e^cL^{\kappa-\alpha}(1+o(1))\). Also

\[
\Delta(t)
=\beta\{\log u-\psi(\alpha)\}
 +\beta\mathbb E\log(1+V/u)
=\beta\{\log L-\psi(\alpha)\}+o(1),
\tag{B30}
\]

because \(\mathbb EV\lt \infty\). Use (B26), (B13), and the fixed-shape Gamma expansion (8.1). If \(\kappa>\alpha\), the extra term is \((\kappa-\alpha)\log L+O(1)\); if \(\kappa\le\alpha\), it is bounded or vanishing. This proves (B28). At equality, \(\Phi_\alpha(z)\to\Phi_\alpha(e^c)>0\). The replacement of \(rP/u\) by \(rP/L\) in terms of size \(O(\log L)\) has error \(O(P(\log L)^2/L^2)=o(P/L)\), proving (B29). For \(\kappa\lt \alpha\), \(\Phi_\alpha(z)\to0\). \(\square\)

**Nonuniformity warning.** No statement above is uniform as \(\alpha\downarrow1\), and (B28) must not be applied with a varying shape. The unrestricted joint-limit statement is Theorem 8, not this fixed-noise classification.

## 11.7. A closed-form counterexample to sufficiency of relative concentration

Take a sum of independent exponential noises of rates 1 and 2:

\[
f(n)=2(e^{-n}-e^{-2n}),\qquad n>0.
\]

Then \(r=1\), \(\ell(n)=\log2+\log(1-e^{-n})\), and \(\ell_\infty=\log2\). The variable \(W=1-e^{-N}\) has density \(2w\), \(0\lt w\lt 1\). Consequently \(d=\mathbb E[-\log W]=1/2\), and

\[
\begin{split}
\Theta_f(z)
&=2\int_0^1wH(zw)\,dw\\
&=\frac{(1+z)^2\log(1+z)-z-\tfrac32z^2}{z^2}.
\end{split}
\tag{B31}
\]

The second equality follows by the substitution \(y=1+zw\): the integral before subtracting one is
\((2/z^2)\int_1^{1+z} y\log y\,dy\).

If \(t=L+\log L\), the binary law uses exactly all of its mean budget at a relative amplitude \(t/L\to1\), but

\[
\frac{P-I_{P,t}}{P-C(P)}
\longrightarrow
1+2\Theta_f(1)=8\log2-4\simeq1.545177444.
\tag{B32}
\]

Thus the cost-weighted concentration condition, even with exact budget use, does not imply deficit optimality. This example supplies the exact excess factor, not merely a qualitative warning. The underlying two-stage capacity itself is an acknowledged prior special case; the present use is a new boundary diagnostic derived from (B9), and does not constitute another exact-capacity solution.

## 11.8. Index-one amplitude equivalence classes

For the boundary example in Section 7.1

\[
\phi(x)=\int_0^x\frac{du}{\log(e+u)},
\qquad f(x)=Z^{-1}e^{-x+\phi(x)},
\]

one has \(r=1\), \(\Delta(t)\sim t/\log t\), and \(k(t)\sim1/\log t\). In the unrestricted channel, the exact binary conditions become

\[
\frac{\log t}{\log L}\to1,
\qquad
\bigl[t-L-\log t-\ell(t)\bigr]_+
=o(t/\log t).
\tag{B33}
\]

In particular,

\[
t=L\exp\{-\sqrt{\log L}\}
\tag{B34}
\]

is deficit-optimal although \(t/L\to0\). Both assertions follow directly from (B33): \(\log t/\log L\to1\), and the expression inside the positive part tends to \(-\infty\) with order \(L\).

For the simpler family \(t=L^\gamma\) with fixed \(0\lt \gamma\lt 1\), the output-divergence contribution is negligible, but

\[
\frac{P-I_{P,t}}{P-C(P)}\longrightarrow\frac1\gamma.
\tag{B35}
\]

Thus the correct lower-amplitude equivalence at index one is a slowly varying scale condition, not relative concentration. These facts extend the prior fixed-fraction example to a complete binary classification for this density, including vanishing relative amplitudes and a sharp loss for polynomial contraction.


# 12. Verification and remaining scope

The general finite-budget bounds, exact Gamma formulas, and binary-mixture identity can be evaluated without solving an infinite-dimensional capacity optimization. Accompanying programs compare the positive deconvolution with direct convolution, the scalar budget derivative with finite differences, the joint-limit function with the exact capacity, and the mixture identity with direct output integration. These are finite floating-point diagnostics, not interval certificates or substitutes for the written proofs.

The exact-capacity theorem covers \(1\lt \alpha\le2\), all positive mean budgets, and arbitrary nonnegative Borel inputs. Above two, the theorem proves a strict obstruction to this specific clipped-output certificate; it does not determine the true capacity or the complete support of its maximizing inputs. The pointwise general log-concave deficit law remains valid for all fixed Gamma shapes greater than one.

The joint crossover is uniform along every path \((\varepsilon,p)\to(0,0)\) with \(\varepsilon>0\); it concerns Gamma shapes approaching one from above. It does not describe approach from below, moving arbitrary noise laws, or uniformity over the full log-concave class. The classical exactly exponential channel is retained separately.

The necessary and sufficient amplitude criterion concerns binary inputs using the full budget. The all-input statement in Theorem 3 remains a necessary condition. Randomizing among multiple pulse amplitudes can change output divergence, and averaging the binary criterion is not asserted to characterize those laws. Exact finite-budget peak-constrained Gamma capacity, non-log-concave capacity classification, and higher-order general-noise optimization remain open here.

The mathematical arguments are written proofs. No machine-checked formal proof or external peer-review certification accompanies this manuscript. Literature comparison is bounded by the cited accessible versions; the application paper [10] was not available for a theorem-level comparison. No global priority assertion is made.

# References

1. S. Verdu, "On channel capacity per unit cost," *IEEE Transactions on Information Theory*, **36**(5), 1019-1030, 1990. DOI: [10.1109/18.57201](https://doi.org/10.1109/18.57201).
2. M. Madiman, P. Nayar, and T. Tkocz, "Sharp moment-entropy inequalities and capacity bounds for symmetric log-concave distributions," *IEEE Transactions on Information Theory*, **67**(1), 81-94, 2021. DOI: [10.1109/TIT.2020.3032371](https://doi.org/10.1109/TIT.2020.3032371). Author manuscript: [arXiv:1811.00345v4](https://arxiv.org/html/1811.00345v4).
3. S. Verdu, "Spectral efficiency in the wideband regime," *IEEE Transactions on Information Theory*, **48**(6), 1319-1343, 2002. DOI: [10.1109/TIT.2002.1003824](https://doi.org/10.1109/TIT.2002.1003824).
4. V. Prelov and S. Verdu, "Second-order asymptotics of mutual information," DIMACS Technical Report 2002-16, 2002. [Author report abstract](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-16.html). The comparison here is limited to the abstract's stated Gaussian-noise scope.
5. *Exact capacity of additive two-stage exponential noise: Optimal support, quantitative certificates, and singular low-cost limits*. Unpublished companion manuscript, examined version dated 26 November 2026. This is the methodological and shape-two antecedent; no external publication is implied.
6. J. Fahs and I. Abou-Faycal, "On Properties of the Support of Capacity-Achieving Distributions for Additive Noise Channel Models With Input Cost Constraints," *IEEE Transactions on Information Theory*, **64**(2), 1178-1198, 2018. DOI: [10.1109/TIT.2017.2771815](https://doi.org/10.1109/TIT.2017.2771815). Published article: [AUB institutional repository](https://scholarworks.aub.edu.lb/server/api/core/bitstreams/6e8d1eae-fa8e-4249-8c53-7207808c5c8f/content).
7. M. Bartczak, P. Nayar, and S. Zwara, "Sharp Variance-Entropy Comparison for Nonnegative Gaussian Quadratic Forms," *IEEE Transactions on Information Theory*, **67**(12), 7740-7751, 2021. DOI: [10.1109/TIT.2021.3113281](https://doi.org/10.1109/TIT.2021.3113281). Author manuscript: [arXiv:2005.11705](https://arxiv.org/abs/2005.11705).
8. C. Bouette, L. Luzzi, and L. Wang, "Covert Communication Over Additive-Noise Channels," *IEEE Transactions on Information Theory*, **71**(3), 2157-2169, 2025. DOI: [10.1109/TIT.2024.3522151](https://doi.org/10.1109/TIT.2024.3522151). Examined author manuscript: [arXiv:2402.16475v2](https://arxiv.org/html/2402.16475v2).
9. S. Verdu, "The Exponential Distribution in Information Theory," *Problems of Information Transmission*, **32**(1), 86-95, 1996; Russian edition *Problemy Peredachi Informatsii*, **32**(1), 100-111. [Journal archive](https://www.mathnet.ru/eng/ppi324).
10. K. Aghababaiyan, V. Shah-Mansouri, and B. Maham, "Capacity and Error Probability Analysis of Neuro-Spike Communication Exploiting Temporal Modulation," *IEEE Transactions on Communications*, **68**(4), 2078-2089, 2020. DOI: [10.1109/TCOMM.2019.2962805](https://doi.org/10.1109/TCOMM.2019.2962805). Metadata and abstract only were accessible for this comparison.
