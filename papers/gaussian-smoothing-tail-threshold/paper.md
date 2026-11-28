# Tail-moment thresholds for spectral-gap creation under Gaussian smoothing

**Research manuscript · 25 November 2026 · written proof with formalization deferred.**

## Abstract

Does a finite exponential moment force an Ornstein–Uhlenbeck evolution to enter a Poincaré class at some finite time? We give a negative answer, including for even, strictly positive smooth initial densities with variance at most one and finite Gaussian relative Fisher information. For every continuous nondecreasing function \(\Psi=o(r^2)\), a single such density has all linear exponential moments and a finite \(\exp\Psi\) moment, yet none of its finite-variance Gaussian convolutions has a Poincaré inequality. We then characterize the tail gauges that give a universal eventual-smoothing guarantee: for continuous nondecreasing finite \(\Psi\geq0\), the guarantee holds exactly when \(\liminf_{r\to\infty}\Psi(r)/r^2>0\). The sufficient direction is an application of the established Gaussian-mixture theorem of Chen–Chewi–Niles-Weed. For the opposite direction, we construct sparse smooth islands and a positive background that preserves gauges that have intermittent superquadratic growth. For each fixed noise variance \(s>0\) and a fixed budget on the moment of \(e^{|x|^\alpha}\), \(0<\alpha<2\), we also determine the exact first term of the worst-case weak-Poincaré rate: its logarithm divided by \((\log(1/r))^{2/\alpha}\) tends to \(1/(8s)\). An explicit dimension-free upper bound matches regular one-dimensional lower witnesses. The proof uses classical bottleneck and mixture-overlap tools; the proposed contributions are the simultaneous noise-scale obstruction, the universal tail-gauge boundary, and the sharp moment-budget minimax calibration.

## 1. Problem, conventions, and contribution

Let \(\gamma_s=N(0,s)\) on \(\mathbb R\), with \(\gamma_0=\delta_0\), and let \(\phi_s\) denote its density when \(s>0\). Write \(\gamma_s^{(d)}=N(0,sI_d)\), with \(\gamma_0^{(d)}=\delta_0\), and \(\gamma^{(d)}=\gamma_1^{(d)}\). We use the **Poincaré constant** convention

\[
C_P(\mu)=\inf\left\{C\geq0:\ \operatorname{Var}_{\mu}(f)
\leq C\int |f'|^2\,d\mu\quad(f\in C_c^\infty(\mathbb R))\right\},
\tag{1.1}
\]

with value \(+\infty\) if no finite constant exists. In dimension \(d\), replace the test class by \(C_c^\infty(\mathbb R^d)\) and the energy by \(\int\|\nabla f\|^2d\mu\); we use the same notation. Thus absence of a spectral gap means \(C_P=\infty\). The convention in Brigati–Dolbeault–Simonov [BDS26, §3.2.2] denotes the gap by \(C_P\), the reciprocal of our constant. Their finite-entry question is unchanged by this convention.

For \(X\sim\mu\) and an independent standard Gaussian \(Z\), set

\[
\mathsf U_t\mu=\mathcal L(e^{-t}X+\sqrt{1-e^{-2t}}Z),\qquad t\geq0.
\tag{1.2}
\]

In dimension \(d\), (1.2) uses an independent \(Z\sim\gamma^{(d)}\) and the same scalar coefficients.

The open question in [BDS26, §3.2.2] asks whether \(\mu=v^2\gamma^{(d)}\), \(v\in H^1(\gamma^{(d)})\), and a moment \(\int e^{\theta\|x\|}d\mu<\infty\) for some \(\theta>0\) ensure finite entry into a Poincaré class. The counterexample below meets stronger assumptions. It does not resolve the other stability questions in that review.

Call a density **regular normalized** if it is even, strictly positive and \(C^\infty\), integrates to one, and satisfies

\[
\int x^2p(x)\,dx\leq1,\qquad
\sqrt{p/\phi_1}\in H^1(\gamma_1),\qquad
\int e^{\theta|x|}p(x)\,dx<\infty\quad\text{for every }\theta>0.
\tag{1.3}
\]

Here \(H^1(\gamma_1)\) is the completion of \(C_c^\infty\) under the squared norm \(\int(v^2+|v'|^2)d\gamma_1\). For a continuous nondecreasing finite \(\Psi:[0,\infty)\to[0,\infty)\), let \(\mathcal R_\Psi\) be the regular normalized densities with finite \(\int e^{\Psi(|x|)}p(x)dx\). Define the universal property

\[
\mathcal E(\Psi):\quad
\text{for every }p\in\mathcal R_\Psi\text{ there exists finite }s>0
\text{ with }C_P((p\,dx)*\gamma_s)<\infty.
\tag{1.4}
\]

We abbreviate the Poincaré inequality as PI and the logarithmic Sobolev inequality as LSI; \(T_2\) denotes the quadratic transportation-cost inequality.

The noise level in (1.4) may depend on the entire density. No uniform bound over the class is asserted.

### Theorem 1. All-scale obstruction under any subquadratic gauge

For every continuous nondecreasing \(\Psi\geq0\) satisfying \(\Psi(r)=o(r^2)\), there exists \(p\in\mathcal R_\Psi\) such that

\[
 C_P((p\,dx)*\gamma_s)=\infty\qquad\text{for every finite }s\geq0.
\tag{1.5}
\]

The density is fixed before the smoothing variance is chosen. It can be obtained by contracting an explicitly specified countable mixture of unit-variance Gaussians.

### Theorem 2. Exact universal tail-gauge classification

For every continuous nondecreasing finite \(\Psi:[0,\infty)\to[0,\infty)\),

\[
\boxed{\quad\mathcal E(\Psi)\quad\Longleftrightarrow\quad
\liminf_{r\to\infty}\frac{\Psi(r)}{r^2}>0.\quad}
\tag{1.6}
\]

If the liminf is zero, the counterexample can be chosen to satisfy the simultaneous conclusion (1.5), including \(s=0\). If the liminf is positive (possibly infinite), sufficiently large smoothing also gives a log-Sobolev inequality, by [CCNW21]. The positive implication does not require the smoothness, symmetry, or Fisher assumptions in (1.3).

Theorem 2 extends Theorem 1 from a vanishing quadratic ratio to every allowed monotone gauge. Its negative implication is a statement about guarantees for an entire moment class. It does **not** say that a quadratic exponential moment is necessary for each individual law to have a Poincaré inequality.

### Corollary 3. Failure of finite-time Ornstein–Uhlenbeck entry

There is a centered \(\mu=v^2\gamma_1\), with \(v\in H^1(\gamma_1)\), variance at most one and all linear exponential moments, for which

\[
C_P(\mathsf U_t\mu)=\infty\qquad\text{for every finite }t\geq0.
\tag{1.7}
\]

The same assertion holds in each dimension \(d\geq1\), with second moment at most \(d\). Moreover, a single one-dimensional counterexample can have \(\int e^{c|x|^\beta}d\mu<\infty\) simultaneously for every \(0<\beta<2\) and every \(c>0\).

### Relation to prior work

[CCNW21, Theorem 2] proves eventual PI/LSI under a pairwise quadratic exponential moment. Its two-peak example already uses a low-density transition region to bound a Poincaré constant from below. We use that basic mechanism without claiming it as new. [WW16] gives further sufficient conditions for convolution inequalities; [Sch19] studies mixture inequalities.

Among the sources examined here, a closest construction is [BJPR25, Corollary 1 and §4]: sparse subGaussian mixing laws show failure of \(T_2\) and LSI at a prescribed noise scale. Its valley estimates are a strong methodological precedent. Failure of \(T_2\) or LSI alone does not prove PI failure. A fixed subGaussian mixing law also acquires PI/LSI at sufficiently large noise by [CCNW21], whereas (1.5) uses one law that fails at every finite noise variance. The change of quantifiers and the tail class matter.

[BP25, Theorem 1.1] obtains failure of lower bounds for the Hessian of the negative log-density at every positive time under arbitrary prescribed tail integrability. This curvature property is compatible with PI/LSI, even under a quadratic exponential moment; it is not the assertion (1.5). The compact-bump background in §5 handles general gauges without assuming that Gaussian convolution preserves their integrability.

The recent preprint [GMRR26] concerns Poincaré assumptions in reverse-diffusion error analysis. Its official abstract was retrievable, but primary full-text requests failed in this review; no theorem-level non-overlap claim is made for it. This is an explicit limitation of the novelty assessment.

The source inventory and the separately recorded novelty review delimit the search. These comparisons support a proposed contribution, not a claim of exhaustive worldwide priority or external peer review.

## 2. Three elementary tools

### Lemma 4. Smooth island tests

Fix a function \(g\in C_c^\infty(\mathbb R)\) such that \(0\leq g\leq1\), \(g=1\) on \([3/4,5/4]\), \(\operatorname{supp}g\subset[1/2,3/2]\), and \(|g'|\leq L_g\) for some \(0<L_g<\infty\). Such a function is obtained by multiplying a smooth increasing cutoff from \(1/2\) to \(3/4\) by a smooth decreasing cutoff from \(5/4\) to \(3/2\). In particular, its derivative is supported in those two transition intervals.

Let \(q\) be an even probability density. Put \(f_a(x)=g(x/a)\) and

\[
G_a=[a/2,3a/4]\cup[5a/4,3a/2],\qquad a>0.
\]

If \(m\geq0\), \(K>0\), \(b>0\), \(\int_{3a/4}^{5a/4}q\,dx\geq m\), and \(\sup_{G_a}q\leq K e^{-b a^2}\), then

\[
\operatorname{Var}_q(f_a)\geq\frac m2,\qquad
\int |f_a'|^2q\,dx\leq\frac{L_g^2K}{2a}e^{-b a^2}.
\tag{2.1}
\]

Consequently \(C_P(q\,dx)\geq ma e^{b a^2}/(L_g^2K)\).

**Proof.** A random variable with density \(q\) lies in \(( -\infty,0]\) with probability \(1/2\); there \(f_a=0\). On the plateau, \(f_a=1\). For independent copies \(X,Y\), the identity \(\operatorname{Var}(f_a(X))=\tfrac12\mathbb E(f_a(X)-f_a(Y))^2\) gives the first bound from the two opposite plateau/negative-half-line events. The derivative is bounded by \(L_g/a\), is supported in \(G_a\), and \(|G_a|=a/2\). Integration gives the second bound. All tests already belong to the class in (1.1). ∎

### Lemma 5. Mixture Fisher bounds and Gaussian Sobolev membership

Suppose \(p>0\) is a smooth probability density with finite ordinary Fisher information \(I(p)=\int p'^2/p\) and finite second moment. Then

\[
I(p\mid\gamma_1):=\int\left(\frac{p'}p+x\right)^2p\,dx
\leq2I(p)+2\int x^2p(x)dx<\infty,
\quad
\int\left|\left(\sqrt{p/\phi_1}\right)'\right|^2d\gamma_1
=\frac14 I(p\mid\gamma_1).
\tag{2.2}
\]

For a differentiable mixture \(p=\sum_j\alpha_jp_j\), \(\alpha_j\geq0\), \(\sum\alpha_j=1\), one has \(I(p)\leq\sum_j\alpha_j I(p_j)\) whenever the derivatives are justified and the right side is finite. In particular every locally finite smooth mixture of translates of a fixed finite-Fisher density satisfies that bound. A mixture of \(N(m,1)\) with finite mixing second moment satisfies the sharper bound

\[
I(p\mid\gamma_1)\leq\mathbb E m^2.
\tag{2.3}
\]

**Proof.** At points where a component is positive, put \(r_j=\alpha_jp_j/p\). Jensen's inequality for the posterior weights gives \((p'/p)^2\leq\sum_jr_j(p_j'/p_j)^2\), followed by integration and Tonelli. At zeros of a nonnegative smooth component its derivative is zero; zero terms make no contribution. The same argument applies to relative scores. For \(N(m,1)\), the relative score \(p_j'/p_j+x\) equals \(m\), proving (2.3). Formula (2.2) follows by differentiating \(v=\sqrt{p/\phi_1}\) and applying \((u+w)^2\leq2u^2+2w^2\).

For completeness, finite integrals here imply membership in the completion definition of \(H^1\), not merely existence of a pointwise derivative. Choose smooth compact cutoffs \(\chi_R\), equal to one on \([-R,R]\), zero outside \([-2R,2R]\), with \(|\chi_R'|\leq C/R\). Then \(\chi_Rv\to v\) in \(L^2(\gamma_1)\), and \((\chi_Rv)'\to v'\) in that space by the integrable tail of \(v'^2\) and the bound \(\int|\chi_R'v|^2d\gamma_1\leq C^2/R^2\). Thus \(v\in H^1(\gamma_1)\). ∎

### Lemma 6. Scaling and Ornstein–Uhlenbeck identities

For the pushforward \(D_c\mu=\mathcal L(cX)\), \(c>0\),

\[
C_P(D_c\mu)=c^2 C_P(\mu),\qquad
(D_c\mu)*\gamma_s=D_c(\mu*\gamma_{s/c^2}),
\qquad
\mathsf U_t\mu=D_{e^{-t}}(\mu*\gamma_{e^{2t}-1}).
\tag{2.4}
\]

These are valid for infinite Poincaré constants. If a smooth density has finite ordinary Fisher information and second moment, contracting it by \(0<c\leq1\) preserves Gaussian \(H^1\), symmetry, strict positivity, smoothness, and every nondecreasing radial moment condition that was finite before contraction.

**Proof.** In (1.1), the bijection \(f\mapsto[x\mapsto f(cx)]\) on \(C_c^\infty\) multiplies Dirichlet energy by \(c^2\), giving both inequalities for the optimal constants. The distributional identities follow from Gaussian scaling and independence. For \(p_c(x)=c^{-1}p(x/c)\), \(I(p_c)=c^{-2}I(p)\) and \(\int x^2p_c=c^2\int x^2p\). Apply Lemma 5. The moment claim follows from \(\Psi(c|x|)\leq\Psi(|x|)\). ∎

## 3. Explicit Gaussian-mixture construction: proof of Theorem 1

Let \(a_n=4^n\), \(n\geq1\), and define

\[
h_n=2\Psi(2a_n)+a_n^{3/2},\qquad w_n=e^{-h_n},\qquad
A=1+2\sum_{n\geq1}w_n,
\quad
\nu=A^{-1}\left(\delta_0+\sum_{n\geq1}w_n(\delta_{a_n}+\delta_{-a_n})\right).
\tag{3.1}
\]

We have \(1\leq A<\infty\), \(h_n/a_n^2\to0\), and \(h_n\geq a_n^{3/2}\). Therefore \(\sum w_na_n^k<\infty\) for every fixed \(k\geq0\) and \(\sum w_ne^{\theta a_n}<\infty\) for every \(\theta>0\). Let \(Y=M+Z\), with \(M\sim\nu\), \(Z\sim\gamma_1\) independent, and denote its density by \(p_0\).

**Regularity and moments.** The density \(p_0\) is even and strictly positive. For each derivative order, the translated derivatives of \(\phi_1\) have a common finite supremum. Summable mixing weights therefore permit uniform termwise differentiation at every order. This proves smoothness and the derivative justification needed in Lemma 5. Its ordinary Fisher information is at most one, and (2.3) also applies.

For \(u,v\geq0\), monotonicity and nonnegativity give

\[
\Psi(u+v)\leq\Psi(2u)+\Psi(2v).
\tag{3.2}
\]

Since \(\Psi=o(r^2)\), \(\mathbb E e^{\Psi(2|Z|)}<\infty\): outside a bounded interval, bound \(\Psi(2|z|)\) by \(z^2/4\). Conditioning on \(M\) and using (3.2) yields

\[
\mathbb E e^{\Psi(|Y|)}
\leq\mathbb E e^{\Psi(2|Z|)}\,\mathbb E e^{\Psi(2|M|)}<\infty,
\tag{3.3}
\]

because \(w_ne^{\Psi(2a_n)}\leq e^{-a_n^{3/2}}\). Similarly, \(\mathbb E e^{\theta|Y|}<\infty\) for every \(\theta>0\), using \(|Y|\leq|M|+|Z|\).

**The same law fails at every finite variance.** Fix any \(\tau>0\) and let \(q_\tau\) be the density of \(\nu*\gamma_\tau\). For \(x\in G_{a_n}\), its distance from every point of \(\{0,\pm a_j:j\geq1\}\) is at least \(a_n/4\). Indeed, earlier positive centers are at most \(a_n/4\), the current center is \(a_n\), later centers are at least \(4a_n\), and all nonpositive centers are farther away. Consequently the **entire** mixture, including all remote terms, satisfies

\[
q_\tau(x)\leq(2\pi\tau)^{-1/2}
\exp\{-a_n^2/(32\tau)\}\qquad(x\in G_{a_n}).
\tag{3.4}
\]

The \(+a_n\) component alone contributes at least

\[
\int_{3a_n/4}^{5a_n/4}q_\tau(x)dx
\geq\frac{w_n}{A}\Pr\{|\sqrt\tau Z|\leq a_n/4\}
\geq\frac{w_n}{2A}
\tag{3.5}
\]

for all sufficiently large \(n\), where this lower cutoff on \(n\) may depend on the fixed \(\tau\). Lemma 4 gives

\[
C_P(q_\tau dx)\geq
\frac{a_n\sqrt{2\pi\tau}}{2AL_g^2}
\exp\{a_n^2/(32\tau)-h_n\}\longrightarrow\infty.
\tag{3.6}
\]

The convergence follows from \(h_n/a_n^2\to0\). There was no choice of \(\nu\) depending on \(\tau\). Thus (3.6) proves \(C_P(q_\tau dx)=\infty\) for every finite \(\tau>0\). In particular \(p_0*\gamma_s=q_{1+s}\) fails for every \(s\geq0\).

Finally let \(V=\mathbb E Y^2=1+\mathbb E M^2\) and set \(c=\min(1,V^{-1/2})>0\). The density of \(cY\) belongs to \(\mathcal R_\Psi\) by Lemmas 5–6 and (3.3), and its variance is at most one. The same scaling lemma transfers failure at every finite \(s\), including zero. This proves Theorem 1. ∎

## 4. The positive implication in Theorem 2

We explicitly credit the sufficient smoothing theorem to [CCNW21, Theorem 2]. In the notation used here, if \(\sigma^2>0\) and a probability law \(\mu\) on \(\mathbb R^d\) satisfies

\[
\iint\exp\{\|x-y\|^2/\sigma^2\}\,d\mu(x)d\mu(y)\leq K<\infty,
\tag{4.1}
\]

then, for \(s>\sigma^2\),

\[
C_P(\mu*\gamma_s^{(d)})\leq
s\left[\frac{s}{s-\sigma^2}+K^{\sigma^2/(s-\sigma^2)}\right]<\infty,
\tag{4.2}
\]

and its log-Sobolev constant is finite as well. This is a cited theorem, not an independently new estimate or an unproved assertion of this manuscript.

If \(\liminf\Psi(r)/r^2>0\), choose \(a>0\) and \(R<\infty\) with \(\Psi(r)\geq ar^2\) for \(r\geq R\). For any law with finite \(e^{\Psi(|x|)}\) moment, \(M_a=\int e^{a|x|^2}d\mu<\infty\). Take \(\sigma^2=2/a\). The elementary inequality \(\|x-y\|^2\leq2\|x\|^2+2\|y\|^2\) gives (4.1) with \(K=M_a^2\). Applying (4.2) proves \(\mathcal E(\Psi)\) and the stated LSI supplement. No uniform value of \(M_a\), and hence no uniform bound in (4.2), is claimed for all of \(\mathcal R_\Psi\). ∎

## 5. General gauges with zero liminf: proof of necessity

Assume now only that \(\Psi\) is continuous, nondecreasing, finite and nonnegative, and that \(\liminf\Psi(r)/r^2=0\). It may grow faster than a quadratic on long intervals. In this case convolving an atomic construction with a fixed Gaussian can destroy its \(e^\Psi\) moment. We construct the smooth initial law using compact bumps instead.

### Lemma 7. A positive background adapted to any finite monotone gauge

Fix the even normalized bump

\[
\rho(u)=C_\rho\exp\{-1/(1-u^2)\}\,\mathbf1_{\{|u|<1\}}.
\tag{5.1}
\]

It is \(C_c^\infty\), nonnegative, positive on \((-1,1)\), and has finite ordinary Fisher information. Indeed, on that interval \(|(\log\rho)'|^2=4u^2/(1-u^2)^4\), and the exponential factor makes its integral finite at both endpoints; every derivative vanishes there. Let

\[
b_k=\exp\{-2\Psi(|k|+2)-(|k|+2)^4\},\qquad
H(x)=\sum_{k\in\mathbb Z} b_k\rho(x-k),\qquad B=\sum_{k\in\mathbb Z}b_k.
\tag{5.2}
\]

Then \(0<B<\infty\), \(H\) is even, smooth and strictly positive, \(H/B\) has Fisher information at most \(I(\rho)\), and

\[
\int e^{\Psi(|x|)}H(x)dx<\infty,\qquad
\int e^{\lambda x^2}H(x)dx<\infty\quad(\lambda>0).
\tag{5.3}
\]

Moreover,

\[
H(x)\leq3\|\rho\|_\infty e^{-(|x|+1)^4},
\tag{5.4}
\]

and for every \(s>0\) there is finite \(D_s\) with

\[
(H*\phi_s)(x)\leq D_s e^{-x^2/(4s)}.
\tag{5.5}
\]

**Proof.** The sum is locally finite. A nearest integer to any \(x\) is less than one away, proving positivity. On the support of \(\rho(x-k)\), \(|x|\leq|k|+1\); hence the first integral in (5.3) is at most \(\sum_k e^{-\Psi(|k|+2)-(|k|+2)^4}\). For the quadratic moments, use \(x^2\leq2k^2+2\), leaving a summable quartic decay. The mixture Fisher claim follows from Lemma 5.

At most three summands can be nonzero at a point, and each relevant index satisfies \(|k|+2\geq|x|+1\). Dropping the nonpositive \(-2\Psi\) factor gives (5.4). Finally \((x-y)^2\geq x^2/2-y^2\) implies (5.5) with

\[
D_s=(2\pi s)^{-1/2}\int e^{y^2/(2s)}H(y)dy<\infty.
\]

This constant depends on \(s\); no uniform-in-noise assertion is needed. ∎

**Nonempty moment classes.** Lemma 7 has no zero-liminf assumption. For every allowed \(\Psi\), normalizing \(H/B\) and then contracting it using Lemma 6 gives a member of \(\mathcal R_\Psi\). Thus (1.6) is not a classification of empty classes.

### Construction and integrability

Choose successively real centers \(a_n\) such that

\[
a_1\geq8,\qquad a_n\geq4a_{n-1}\ (n\geq2),\qquad a_n\geq4^n,
\qquad\frac{\Psi(2a_n)}{a_n^2}\leq\frac1n.
\tag{5.6}
\]

Such choices exist arbitrarily far out: apply the zero-liminf assumption to \(r=2a\) with \(\Psi(r)/r^2\leq1/(4n)\). Again let \(h_n=2\Psi(2a_n)+a_n^{3/2}\) and \(w_n=e^{-h_n}\). Then

\[
\frac{h_n}{a_n^2}\leq\frac2n+\frac1{\sqrt{a_n}}\longrightarrow0,
\qquad h_n\geq a_n^{3/2}.
\tag{5.7}
\]

Define

\[
A=B+2\sum_{n\geq1}w_n,\qquad
p_0(x)=A^{-1}\left[H(x)+\sum_{n\geq1}w_n\{\rho(x-a_n)+\rho(x+a_n)\}\right].
\tag{5.8}
\]

The sum of island densities is locally finite. Thus \(p_0\) is smooth, even, positive and normalized. On the \(a_n\) island, \(|x|\leq a_n+1\leq2a_n\), so its contribution to the \(e^\Psi\) integral is bounded by \(w_ne^{\Psi(2a_n)}\). This is summable by (5.7). All linear exponential moments and the second moment are finite, since \(w_n\leq e^{-a_n^{3/2}}\), the centers grow at least geometrically, and the bumps have radius one. The background has the stronger moments (5.3).

Every component in (5.8) is a translate of \(\rho\). The local finite-mixture estimate of Lemma 5, followed by Tonelli over component indices, gives \(I(p_0)\leq I(\rho)<\infty\). Thus \(p_0\) also has Gaussian \(H^1\) regularity before normalization of its variance.

### All-scale valley estimate

Write \(q_s=p_0*\gamma_s\), including \(q_0=p_0\). The lacunarity in (5.6) gives distance at least \(a_n/4\) from \(G_{a_n}\) to every island center. After allowing the radius-one support of \(\rho\), the distance is at least \(a_n/8\), since \(a_n\geq8\). For \(s>0\), each convolved island therefore has density at most

\[
(2\pi s)^{-1/2}e^{-a_n^2/(128s)}\quad\text{on }G_{a_n}.
\]

Its normalized weights sum to at most one. The background contribution, by (5.5) and \(x\geq a_n/2\), is at most \((D_s/A)e^{-a_n^2/(16s)}\). Consequently

\[
\sup_{G_{a_n}}q_s\leq K_s e^{-c_s a_n^2},\qquad
c_s=\frac1{128s},\quad
K_s=(2\pi s)^{-1/2}+D_s/A<\infty
\quad(s>0).
\tag{5.9}
\]

At \(s=0\), all island bumps vanish on \(G_{a_n}\). Equation (5.4) gives (5.9) with \(c_0=1\) and \(K_0=3\|\rho\|_\infty/A\), because \((a_n/2+1)^4\geq a_n^2\) for \(a_n\geq8\). This treats the otherwise singular zero-noise endpoint separately.

For any fixed \(s\geq0\), the \(+a_n\) island puts mass at least \(w_n/(2A)\) in the plateau for all sufficiently large \(n\). To see this, its offset from \(a_n\) is distributed as \(U+\sqrt sZ\), where \(U\) has density \(\rho\), and \(\Pr(|U+\sqrt sZ|\leq a_n/4)\to1\). Lemma 4 and (5.9) yield

\[
C_P(q_s dx)\geq\frac{a_n}{2AL_g^2K_s}
\exp\{c_s a_n^2-h_n\}\longrightarrow\infty.
\tag{5.10}
\]

For each fixed finite \(s\), (5.7) gives this divergence along the same sequence of islands. In particular the law (5.8) is selected independently of \(s\).

Let \(V=\int x^2p_0(x)dx\), which is positive and finite, and contract by \(c=\min(1,V^{-1/2})\). Lemma 6 preserves the \(e^\Psi\) moment, all properties of (1.3), and all-scale failure. This proves the negative direction of (1.6). Nonnegativity of \(\Psi\) ensures its liminf is either zero or positive, so §4 and §5 exhaust the alternatives. Theorem 2 follows. ∎

## 6. Corollaries and consistency checks

**Ornstein–Uhlenbeck flow.** Take the density from Theorem 1, for instance for \(\Psi(r)=r\). For each finite \(t\), the variance \(e^{2t}-1\) in (2.4) is finite, and the scaling factor is positive. Thus (1.5) and Lemma 6 prove (1.7), including \(t=0\). This directly gives the negative answer to the finite-entry question with \(v\in H^1\) and an exponential moment.

For dimension \(d>1\), take \(\mu_d=\mu\otimes\gamma^{(d-1)}\). It is centered, has second moment at most \(d\), and has all radial linear exponential moments by \(\|x\|\leq|x_1|+\|x_{2:d}\|\). Its square root relative to \(\gamma^{(d)}\) is \(v(x_1)\), and product cutoffs show Gaussian \(H^1\) membership. The OU law preserves the product form. To transfer the failed one-dimensional inequalities using the compact-test convention, multiply any one-dimensional test by smooth cutoffs \(\chi_R(x_{2:d})\to1\) with gradient bounded by \(C/R\). Variances converge to the marginal variance, and the extra Dirichlet energy tends to zero by dominated convergence. A finite product Poincaré constant would then imply a finite marginal one, a contradiction.

**All strict power tails in one example.** Take \(\Psi_*(r)=r^2/\log(e+r)\). It is continuous, nonnegative, nondecreasing and \(o(r^2)\): its derivative for \(r>0\) has numerator \(2r\log(e+r)-r^2/(e+r)>0\). For every \(0<\beta<2\) and \(c>0\), \(cr^\beta\leq\Psi_*(r)\) for sufficiently large \(r\), since \(\log(e+r)/r^{2-\beta}\to0\). Theorem 1 for this single gauge proves the final assertion of Corollary 3.

**Why weak convergence to equilibrium is compatible with (1.7).** Using independent \(X\sim\mu\) and \(Z\sim\gamma_1\) on a common probability space, \(e^{-t}X+\sqrt{1-e^{-2t}}Z\to Z\) in \(L^2\), because the two coefficients converge and \(X,Z\) have finite second moments. Thus the laws converge to the Gaussian even though every finite-time law has infinite Poincaré constant. The bad tests depend on the time: as noise grows, farther islands are needed. This also explains why numerical inspection of a bounded window or a fixed finite mixture cannot certify the all-scale assertion.

**A second diagnostic, not a second new mechanism.** For a positive even density \(q\), the classical one-dimensional Hardy–Muckenhoupt criterion tests finiteness of

\[
B_+(q)=\sup_{x>0}\left(\int_x^\infty q(y)dy\right)
\left(\int_0^x\frac{dy}{q(y)}\right),
\tag{6.1}
\]

and the analogous left quantity; finiteness is equivalent to a Poincaré inequality. A precise source is [BJ14, Theorem 5.1], with their spectral-gap convention inverted. In either construction, set \(x=3a_n/4\). The tail is at least \(w_n/(2A)\) for large \(n\), and (3.4) or (5.9) gives

\[
\int_0^xq^{-1}\geq\int_{a_n/2}^{3a_n/4}q^{-1}
\geq\frac{a_n}{4K}e^{b a_n^2}.
\tag{6.2}
\]

Hence (6.1) diverges by exactly the same exponential comparison. This cross-check changes the verification interface, but shares the valley estimate with the main proof. Theorem 1 and the negative part of Theorem 2 are proved directly by Lemma 4 and do not depend on invoking the capacity criterion.

## 7. Exact worst-case weak-Poincaré asymptotics under a moment budget

The preceding results concern whether a spectral gap ever exists. A quantitative substitute remains possible if a small oscillation error is allowed. For a probability law \(q\) on \(\mathbb R^d\), define, for \(r>0\),

\[
\beta_q(r)=\inf\left\{b\geq0:\ \operatorname{Var}_q(f)
\leq b\int\|\nabla f\|^2dq+r\operatorname{Osc}(f)^2
\text{ for every }f\in C_c^\infty(\mathbb R^d)\right\},
\quad \operatorname{Osc}(f)=\sup f-\inf f.
\tag{7.1}
\]

The infimum is \(+\infty\) if the admissible set is empty. This is the usual weak Poincaré formulation, with the optimal pointwise rate function. Classical weak inequalities and convolution estimates are discussed in [CZ16, CCG26]. The following sharp worst-case statement uses a **uniform numerical moment budget**, not just finiteness of a moment.

### Theorem 8. Sharp logarithmic minimax law

Fix \(0<\alpha<2\), \(M>1\) and \(s>0\). Let \(\mathcal C_{\alpha,M}\) be the class of all regular normalized one-dimensional densities from (1.3) satisfying \(\int e^{|x|^\alpha}p(x)dx\leq M\), and set

\[
\mathcal B_{\alpha,M,s}(r)=
\sup_{p\in\mathcal C_{\alpha,M}}\beta_{(p\,dx)*\gamma_s}(r).
\tag{7.2}
\]

Then \(0<\mathcal B_{\alpha,M,s}(r)<\infty\) for every sufficiently small \(r>0\), and

\[
\boxed{\quad
\lim_{r\downarrow0}
\frac{\log\mathcal B_{\alpha,M,s}(r)}{(\log(1/r))^{2/\alpha}}
=\frac1{8s}.\quad}
\tag{7.3}
\]

The upper estimate underlying (7.3) is dimension-free and needs no symmetry, density, Fisher or variance assumption on the mixing law. In any dimension, if \(\int e^{\|x\|^\alpha}d\mu(x)\leq M\), then for \(0<r<1/2\),

\[
\beta_{\mu*\gamma_s^{(d)}}(r)
\leq s\left[1+\frac{6}{\kappa_s(R+R_0)}\right],\qquad
R=(\log(M/r))^{1/\alpha},\quad R_0=(\log(2M))^{1/\alpha},
\tag{7.4}
\]

where \(\kappa_s(D)=2\Phi(-D/(2\sqrt s))\) and \(\Phi\) is the standard normal distribution function.

The law attaining a lower comparison in this supremum may depend on \(r\). This differs deliberately from Theorems 1–2, which produce one fixed law for all finite smoothing scales. Equation (7.3) gives a sharp first term on a logarithmic scale; it is not a multiplicative asymptotic for \(\mathcal B\), is not uniform as \(\alpha\uparrow2\) or \(s\downarrow0\), and does not include the critical quadratic case.

### Lemma 9. A central-mass bound for Gaussian mixtures

Write \(B_R=\{x:\|x\|\leq R\}\) for the closed ball, with \(R\geq0\). Suppose a probability measure \(\nu\) is supported on \(B_R\) in \(\mathbb R^d\), \(R_0\geq0\), and \(\nu(B_{R_0})=a>0\). For \(s>0\),

\[
C_P(\nu*\gamma_s^{(d)})
\leq s\left[1+\frac{2(1+a^{-1})}{\kappa_s(R+R_0)}\right].
\tag{7.5}
\]

The use of a common part of two component laws is classical. An explicit overlap-based component comparison appears in [KV24, Appendix C, Lemma 7], following decomposition arguments of Madras–Randall. We give the short argument needed here and do not claim the overlap technique as new.

**Proof.** Write \(P_m=N(m,sI_d)\), \(g(m)=\int f\,dP_m\), and \(V_m=\operatorname{Var}_{P_m}(f)\), for \(f\in C_c^\infty\). If two component densities have common mass \(\kappa=\int\min(dP_m,dP_z)>0\), normalize their common part to a probability law \(H\), and put \(h=\int f\,dH\). Jensen gives

\[
|g(m)-h|^2\leq\kappa^{-1}V_m,\qquad
|g(z)-h|^2\leq\kappa^{-1}V_z,
\quad
|g(m)-g(z)|^2\leq\frac2\kappa(V_m+V_z).
\tag{7.6}
\]

The common mass of equal-covariance Gaussians at separation \(D\) is \(\kappa_s(D)\). Indeed, their densities cross on the perpendicular bisector, and projecting onto the line of their means gives two equal one-dimensional normal tail probabilities. For coincident means the formula gives one. In particular, for \(m\in B_R\) and \(z\in B_{R_0}\), the overlap is at least \(\kappa_s(R+R_0)\).

Let \(\nu_A\) be \(\nu\) conditioned on \(B_{R_0}\). For independent \(m\sim\nu\), \(z\sim\nu_A\),

\[
\operatorname{Var}_{\nu}(g)\leq
\mathbb E_{\nu\otimes\nu_A}|g(m)-g(z)|^2
\leq\frac{2(1+a^{-1})}{\kappa_s(R+R_0)}\int V_m\,d\nu(m).
\tag{7.7}
\]

The first inequality follows by expanding the expectation into the two variances and the squared difference of the means. The second uses (7.6) and \(\int V_zd\nu_A\leq a^{-1}\int V_zd\nu\). The conditional variance identity and the Gaussian Poincaré inequality \(V_m\leq s\int\|\nabla f\|^2dP_m\) prove (7.5). Boundedness of \(f\) justifies the parameter integrals, and nonnegativity justifies the energy interchange. ∎

### Uniform upper bound and its leading constant

Let \(R,R_0\) be as in (7.4). Markov's inequality gives \(\delta=\mu(\|x\|>R)\leq r\) and \(\mu(B_{R_0})\geq1/2\). Since \(R\geq R_0\), the law \(\nu=\mu(\cdot\mid B_R)\) has central mass \(a\geq1/2\). Lemma 9 gives a Poincaré constant at most the right side of (7.4) for \(q_R=\nu*\gamma_s^{(d)}\).

For \(\delta>0\), write \(q=\mu*\gamma_s^{(d)}=(1-\delta)q_R+\delta q_T\); the case \(\delta=0\) follows directly from the Poincaré inequality of \(q_R\). Set \(c=\int f\,dq_R\), which lies between \(\inf f\) and \(\sup f\). Then

\[
\begin{aligned}
\operatorname{Var}_{q}(f)
&\leq\int(f-c)^2dq\\
&\leq (1-\delta)C_P(q_R)\int\|\nabla f\|^2dq_R
 +\delta\operatorname{Osc}(f)^2\\
&\leq C_P(q_R)\int\|\nabla f\|^2dq+r\operatorname{Osc}(f)^2.
\end{aligned}
\tag{7.8}
\]

This proves (7.4) for all the stated mixing laws, hence uniformly over \(\mathcal C_{\alpha,M}\).

An elementary normal-tail bound is enough to identify the leading constant. Integrating the standard normal density on \([u,u+(1+u)^{-1}]\), for \(u\geq0\), gives

\[
\Phi(-u)\geq\frac{e^{-3/2}}{\sqrt{2\pi}(1+u)}e^{-u^2/2},
\tag{7.9}
\]

because \((u+(1+u)^{-1})^2/2\leq u^2/2+3/2\). Thus (7.4) implies

\[
\log\mathcal B_{\alpha,M,s}(r)
\leq\frac{(R+R_0)^2}{8s}+O_s(\log(2+R)).
\tag{7.10}
\]

If \(\mathcal B=0\) at a particular \(r\), interpret this upper logarithmic inequality in the extended sense; the lower construction below makes \(\mathcal B>0\) eventually. With \(L=\log(1/r)\), \(R/L^{1/\alpha}\to1\), while \(R_0\) is fixed. The limsup in (7.3) is therefore at most \(1/(8s)\).

### Matching regular lower examples

Fix \(\varepsilon\in(0,1)\), a transition parameter \(\vartheta\in(0,1/4)\), and an initial standard deviation \(\sigma\in(0,1)\) small enough that

\[
A_\sigma=\mathbb E e^{|\sigma Z|^\alpha}<M.
\tag{7.11}
\]

Such \(\sigma\) exist arbitrarily close to zero by dominated convergence, since \(\alpha<2\). For sufficiently small \(r\), put

\[
w=8r,\quad L=\log(1/r),\quad R=((1-\varepsilon)L)^{1/\alpha},\qquad
\nu_r=(1-2w)\delta_0+w\delta_R+w\delta_{-R},\qquad
p_r\,dx=\nu_r*\gamma_{\sigma^2}.
\tag{7.12}
\]

We verify the **entire moment budget**, not merely a tail value at the island centers. For every \(\eta>0\) there is \(C_{\alpha,\eta}<\infty\) such that

\[
|u+v|^\alpha\leq(1+\eta)|u|^\alpha+C_{\alpha,\eta}|v|^\alpha.
\tag{7.13}
\]

For \(\alpha\leq1\) use subadditivity with \(C_{\alpha,\eta}=1\); for \(1<\alpha<2\), weighted convexity gives (7.13), for example with \(C_{\alpha,\eta}=(1-(1+\eta)^{-1/(\alpha-1)})^{1-\alpha}\). Choose \(\eta\) so small that \((1+\eta)(1-\varepsilon)<1\). The finite constant \(B_{\sigma,\eta}=\mathbb E e^{C_{\alpha,\eta}|\sigma Z|^\alpha}\) gives

\[
\int e^{|x|^\alpha}p_r(x)dx
\leq A_\sigma+2w B_{\sigma,\eta}e^{(1+\eta)R^\alpha}
=A_\sigma+16B_{\sigma,\eta}r^{1-(1+\eta)(1-\varepsilon)}<M
\tag{7.14}
\]

for all sufficiently small \(r\). The density is an even, strictly positive smooth three-Gaussian mixture. It has all linear exponential moments, ordinary Fisher information at most \(\sigma^{-2}\), Gaussian \(H^1\) by Lemma 5, and variance \(\sigma^2+2wR^2\leq1\) eventually. The central weight is nonnegative for \(r<1/16\). Thus \(p_r\in\mathcal C_{\alpha,M}\); no rescaling, which would change the smoothing variance, is used here.

The smoothed density is \(q_r=\nu_r*\gamma_\tau\), where \(\tau=s+\sigma^2\). Choose a fixed smooth \(g_{\vartheta}\in[0,1]\), supported on \([1/2-\vartheta,3/2+\vartheta]\), equal to one on \([1/2+\vartheta,3/2-\vartheta]\), with derivative bounded by finite \(L_{\vartheta}>0\) and supported on the two intervening transition intervals. Use \(f_R(x)=g_{\vartheta}(x/R)\). The transition set has total length \(4\vartheta R\) and distance at least \((1/2-\vartheta)R\) from all three centers \(0,\pm R\). Therefore, with

\[
b_{\vartheta,\sigma}=\frac{(1/2-\vartheta)^2}{2(s+\sigma^2)},
\]

\[
\int|f_R'|^2q_r\leq
\frac{4\vartheta L_{\vartheta}^2}{R\sqrt{2\pi\tau}}
e^{-b_{\vartheta,\sigma}R^2}.
\tag{7.15}
\]

The \(+R\) component contributes at least \(w/2\) to the plateau eventually. Evenness and the negative half-line then give \(\operatorname{Var}_{q_r}(f_R)\geq w/4=2r\), by the same elementary argument as Lemma 4. Since \(\operatorname{Osc}(f_R)=1\), the error term in (7.1) consumes at most \(r\). Every admissible weak-Poincaré coefficient must consequently satisfy

\[
\beta_{q_r}(r)\geq
\frac{rR\sqrt{2\pi\tau}}{4\vartheta L_{\vartheta}^2}
e^{b_{\vartheta,\sigma}R^2}.
\tag{7.16}
\]

In particular the supremum in (7.2) is eventually positive. As \(2/\alpha>1\), the term \(\log r=-L\) in the logarithm of (7.16) is negligible after division by \(L^{2/\alpha}\). Thus

\[
\liminf_{r\downarrow0}
\frac{\log\mathcal B_{\alpha,M,s}(r)}{L^{2/\alpha}}
\geq b_{\vartheta,\sigma}(1-\varepsilon)^{2/\alpha}.
\tag{7.17}
\]

For each fixed admissible \(\sigma,\varepsilon,\vartheta\), all constraints hold below a possibly parameter-dependent threshold on \(r\). After taking the liminf, let \(\varepsilon\downarrow0\), \(\vartheta\downarrow0\), and then \(\sigma\downarrow0\) through the values allowed in (7.11). The right side approaches \(1/(8s)\). Together with (7.10), this proves Theorem 8. ∎

### Quantitative contribution and its boundary

Weak Poincaré inequalities, truncation to a high-probability set, Gaussian component overlap, and two-peak bottlenecks are established tools. In particular, [CCNW21, Remark 3] gives an exponential lower barrier for separated Gaussian peaks. The two-Gaussian upper bound in [CM10, Corollary 4.7] also contains the squared-separation-over-variance exponential scale; that corollary is an upper bound, not a matching lower-barrier assertion. The constant arising from a squared separation divided by eight times the variance is not itself a new Gaussian fact. [CCG26, §2] gives general local and convolution weak-inequality tools, and [CZ16] develops Lyapunov criteria for convolution measures.

Input-cost optimization using a common central atom and rare remote atoms also appears in [PW15, §2, Theorem 4 and Corollary 6] for Gaussian total-variation contraction. Their optimized functional is channel contraction, whereas (7.3) concerns the output law’s weak-Poincaré coefficient over the regular moment class. Budget optimization and rare-atom constructions are therefore also precedents, not new mechanisms claimed here.

The proposed supplementary contribution is their sharp calibration for the **entire fixed moment-budget class**: the dimension-free explicit bound (7.4), the exact logarithmic worst-case constant (7.3), and lower witnesses obeying every regularity and normalization constraint in (1.3). The theorem does not claim a matching asymptotic for each individual distribution: (7.4) is an individual upper bound, while the matching lower asymptotic concerns the supremum over the class. It supplies quantitative information beyond the qualitative absence of a spectral gap without claiming a new general overlap or bottleneck method.


## 8. Scope, reproducibility, and formalization boundary

The constructions are existence proofs with all coefficients explicit in Theorem 1. Theorem 2 chooses centers recursively from the zero-liminf assumption; it is not a complexity claim for computing centers from a black-box gauge. Continuity can potentially be weakened, but that is outside the stated result. The positive smoothing theorem is imported with its exact assumptions and credited in §4; a future complete Lean formalization must either locate an equivalent checked library theorem or prove the required specialization and dependencies, rather than assume it as a new axiom.

The supplied calculation of the normalized exponent in (3.6) for \(\Psi_*\) illustrates when selected scales exhibit a positive asymptotic coefficient. It does not approximate the infinite mixture, certify an infinite Poincaré constant numerically, or replace any proof. Infinite support, all finite noise variances, Gaussian \(H^1\), and the zero-noise endpoint are all handled analytically above.

The paper makes no quantitative mixing-time claim for a general sampling algorithm, no assertion that a quadratic exponential moment is necessary for each PI law, and no claim about finite-dimensional log-concavity being equivalent to a spectral gap. The proposed application is narrower: tail moments below a quadratic lower envelope cannot by themselves justify eventual Poincaré regularization under Gaussian smoothing.

This delivery contains written mathematics and research-gap handoff notes. Under the current project policy, formalization tasks may be prepared only after all written and academic-value gates have passed for the same frozen manuscript. No Lean source has been implemented or compiled for this project. Internal mathematical and value review records are separate, version-bound artifacts; they are not external peer review or journal acceptance.

## References

- **[BDS26]** Giovanni Brigati, Jean Dolbeault, Nikita Simonov. *Logarithmic Sobolev Inequalities: A Review on Stability and Instability Results*. La Matematica **5**, article 5 (2026). [doi:10.1007/s44007-025-00180-y](https://doi.org/10.1007/s44007-025-00180-y). Open problem: §3.2.2.
- **[CCNW21]** Hong-Bin Chen, Sinho Chewi, Jonathan Niles-Weed. *Dimension-free log-Sobolev inequalities for mixture distributions*. Journal of Functional Analysis **281**(11), 109236 (2021). [doi:10.1016/j.jfa.2021.109236](https://doi.org/10.1016/j.jfa.2021.109236); [author manuscript, arXiv:2102.11476v2](https://arxiv.org/pdf/2102.11476v2). Theorem 2 and §4.1, Remark 3.
- **[BJPR25]** Adam Block, Zeyu Jia, Yury Polyanskiy, Alexander Rakhlin. *Rate of convergence of the smoothed empirical Wasserstein distance*. [arXiv:2205.02128v4](https://arxiv.org/abs/2205.02128v4) (2025 revision). Corollary 1 and §4.
- **[BP25]** Giovanni Brigati, Francesco Pedrotti. *Heat flow, log-concavity, and Lipschitz transport maps*. Electronic Communications in Probability **30**, paper 71 (2025). [doi:10.1214/25-ECP717](https://doi.org/10.1214/25-ECP717). Theorem 1.1.
- **[WW16]** Feng-Yu Wang, Jian Wang. *Functional Inequalities for Convolution Probability Measures*. Annales de l'Institut Henri Poincaré, Probabilités et Statistiques **52**, 898–914 (2016). [doi:10.1214/14-AIHP659](https://doi.org/10.1214/14-AIHP659); [author manuscript](https://arxiv.org/abs/1308.1713).
- **[Sch19]** André Schlichting. *Poincaré and log–Sobolev inequalities for mixtures*. Entropy **21**(1), 89 (2019). [doi:10.3390/e21010089](https://doi.org/10.3390/e21010089).
- **[BJ14]** Michel Bonnefont, Aldéric Joulin. *Intertwining relations for one-dimensional diffusions and application to functional inequalities*. Potential Analysis **41**, 1005–1031 (2014). [doi:10.1007/s11118-014-9408-7](https://doi.org/10.1007/s11118-014-9408-7). Theorem 5.1 records the classical Hardy–Muckenhoupt criterion.

- **[GMRR26]** George Giapitzakis, Ankur Moitra, Andrej Risteski, Dhruv Rohatgi. *Error accumulation in reverse diffusion with an imperfect score: beyond path-space analyses*. [arXiv:2611.23617](https://arxiv.org/abs/2611.23617), submitted 17 November 2026. Official abstract only in the technical evidence used here; primary full-text access unavailable.
- **[CZ16]** Li-Juan Cheng, Shao-Qin Zhang. *Weak Poincaré Inequality for Convolution Probability Measures*. [arXiv:1407.4910](https://arxiv.org/abs/1407.4910), author revision available from the University of Luxembourg repository (2016).
- **[CCG26]** Patrick Cattiaux, Paula Cordero-Encinar, Arnaud Guillin. *Weak functional inequalities for perturbed measures*. [arXiv:2603.07790v1](https://arxiv.org/html/2603.07790v1), §2 and Appendix A.
- **[KV24]** Frederic Koehler, Thuy-Duong Vuong. *Sampling Multimodal Distributions with the Vanilla Score: Benefits of Data-Based Initialization*. ICLR 2024. [Official proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/file/d37637226cc79e71e87acf5c675981d3-Paper-Conference.pdf), Appendix C, Lemma 7.
- **[CM10]** Djalil Chafaï, Florent Malrieu. *On fine properties of mixtures with respect to concentration of measure and Sobolev type inequalities*. Annales de l’Institut Henri Poincaré, Probabilités et Statistiques **46**(1), 72–96 (2010). [doi:10.1214/08-AIHP309](https://doi.org/10.1214/08-AIHP309), Corollary 4.7.
- **[PW15]** Yury Polyanskiy, Yihong Wu. *Dissipation of information in channels with input constraints*. [arXiv:1405.3629v3](https://arxiv.org/pdf/1405.3629v3) (2015), §2, Theorem 4 and Corollary 6.
