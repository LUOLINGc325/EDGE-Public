---
title: "Capacity of stable-noise channels: sharp high-power asymptotics and exact Cauchy support transitions"
date: "27 November 2026"
lang: en
---

# Abstract

We study real additive symmetric stable-noise channels under an average second-moment input constraint, with optimization over all Borel input laws. For each fixed stability index $0 < \alpha < 2$ and noise characteristic function $e^{-|\xi|^\alpha}$, we determine the exact high-power constant and the first vanishing correction: capacity equals $\frac12\log(2\pi ep)-h(Z_\alpha)$ plus $K_\alpha p^{-\alpha/2}(\log p)^{1-\alpha/2}$ with a smaller remainder, where $K_\alpha=2\Gamma(1+\alpha)\sin(\pi\alpha/2)\alpha^{-\alpha/2}/[\pi(2-\alpha)]$. Gaussian inputs attain this expansion. A semiconcave reference potential gives a converse for every admissible input, and stable entropy dissipation gives the matching lower bound and the singular entropy-production coefficient. Every asymptotically optimal normalized input converges to a standard Gaussian in quadratic Wasserstein distance. For Cauchy noise, we also determine the exact antipodal interval, the complete three-point phase, and the local birth of a four-point phase. An analytic reduction together with exact interval certificates proves that an optimizer with at most three support points exists exactly when $0\le p\le p_2$, where $0.77174284 < p_2 < 0.77174285$. These finite-power results and the stable-family asymptotic describe complementary regimes; they do not give an exact capacity formula at every power.

**Keywords:** channel capacity; symmetric stable noise; Cauchy channel; average power; entropy dissipation; support transition; heavy tails.

# 1. Organization and combined conclusions

Part I establishes the sharp high-power expansion for every fixed $0 < \alpha < 2$. It also proves the singular small-time entropy law, a finite-power Cauchy upper bound, and Gaussian limits of all near-capacity normalized inputs. Part II gives complete analytic proofs of the first Cauchy support phase and its first transition, together with a finite critical-point certificate. Part III extends the exact finite-power analysis through the second threshold and proves that no optimizer with at most three atoms can occur beyond it. The low-power and high-power results use the same average second-moment budget; no peak constraint is imposed.

The notation $C_\alpha(p)$ is used in Part I. In Parts II and III, $C(p)=C_1(p)$. The first threshold is denoted by $p_*$ in Part II and by $p_1=p_*$ in Part III. All rates are in nats per channel use. Equation numbers beginning with S refer to Part I, unprefixed equation numbers to Part II, and numbers beginning with T to Part III. The corresponding part is specified for theorem references across parts.

# Part I. Sharp high-power behavior of symmetric stable channels

## S.1. Model, main results, and relation to prior work

Fix $0 < \alpha < 2$ throughout. Let $Z_\alpha$ be the real symmetric stable random variable normalized by

$$\mathbb E e^{i\xi Z_\alpha}=e^{-|\xi|^\alpha}.$$

For independent input and noise, define

$$C_\alpha(p)=\sup_{\mathbb E X^2\le p}I(X;X+Z_\alpha),\qquad p>0.\tag{S.1}$$

The input ranges over all real Borel probability laws. It need not have a density, finite support, zero mean, or symmetry. All logarithms are natural. The parameter $p$ is input power in units of squared noise scale; the stable noise itself has no finite second moment. For noise $\sigma Z_\alpha$, with $\sigma>0$, replacing $p$ by $P/\sigma^2$ gives the result under the original input budget $P$.

Write

$$c_\alpha=\frac{\Gamma(1+\alpha)\sin(\pi\alpha/2)}\pi,
\quad \beta_\alpha=1-\frac\alpha2,
\quad A_\alpha=\frac{2^{2-\alpha/2}c_\alpha}{\alpha(2-\alpha)},
\quad K_\alpha=\frac{2c_\alpha\alpha^{-\alpha/2}}{2-\alpha}.\tag{S.2}$$

Here $c_\alpha$ is the one-sided density-tail and Lévy-kernel coefficient, $A_\alpha$ is the stable-time correction coefficient, and $K_\alpha$ is the input-power correction coefficient. These constants have different roles.

**Theorem S.1 (sharp high-power capacity).** For every fixed $0 < \alpha < 2$,

$$C_\alpha(p)=\frac12\log(2\pi ep)-h(Z_\alpha)
+K_\alpha p^{-\alpha/2}(\log p)^{\beta_\alpha}
+o\!\left(p^{-\alpha/2}(\log p)^{\beta_\alpha}\right),\qquad p\to\infty.\tag{S.3}$$

The mutual information of $X\sim N(0,p)$ has the same expansion. In particular, its gap to capacity is $o(p^{-\alpha/2}(\log p)^{\beta_\alpha})$.

For $\alpha=1$, $Z_1$ is standard Cauchy and $h(Z_1)=\log(4\pi)$. Thus

$$C_1(p)=\frac12\log\frac{ep}{8\pi}
+\frac2\pi\sqrt{\frac{\log p}{p}}
+o\!\left(\sqrt{\frac{\log p}{p}}\right).\tag{S.4}$$

**Theorem S.2 (small-time entropy and entropy production).** Let $G\sim N(0,1)$ be independent of $Z_\alpha$, and put

$$H_\alpha(s)=h(G+s^{1/\alpha}Z_\alpha),\qquad h_G=\tfrac12\log(2\pi e).$$

Then $H_\alpha$ is continuously differentiable and concave on $(0,\infty)$, continuous at zero with value $h_G$, and

$$H_\alpha(s)-h_G\sim A_\alpha s[\log(1/s)]^{\beta_\alpha},
\qquad H_\alpha'(s)\sim A_\alpha[\log(1/s)]^{\beta_\alpha},\qquad s\downarrow0.\tag{S.5}$$

In particular, the initial entropy derivative is infinite. A bound requiring finite initial stable Fisher information cannot supply this asymptotic.

**Theorem S.3 (all near-optimal inputs become Gaussian).** Suppose $p_j\to\infty$, $\mathbb E X_j^2\le p_j$, and

$$C_\alpha(p_j)-I(X_j;X_j+Z_\alpha)\longrightarrow0.$$

Then

$$W_2\!\left(\mathcal L(X_j/\sqrt{p_j}),N(0,1)\right)\longrightarrow0,
\qquad \frac{\mathbb E X_j^2}{p_j}\longrightarrow1.\tag{S.6}$$

The normalized noisy output converges to a standard Gaussian in total variation. Section S.8 gives a finite relative-entropy bound against an explicit heavy-tailed reference law. It does not assert relative-entropy or $W_2$ convergence of the noisy output to a Gaussian: at every positive noise scale that output has infinite second moment.

The leading logarithmic growth and the usefulness of Gaussian signaling under stable noise have antecedents. Pang and Zhang [PZ25, Section II-B] derive high-power Cauchy bounds with a remaining bounded gap. Egan [E21] studies multivariate symmetric stable-noise channels, including power constraints and Gaussian signaling, under their stated range $1 < \alpha < 2$. We distinguish these results from the exact offset and vanishing correction in (S.3). General stable-channel support theory [FA18a] and stable entropy identities [J13, FA18b] also precede the present analysis. The contribution here is the exact singular coefficient, its attainment by Gaussian inputs, and a converse uniform over every allowed input law. We use established stable-density and fractional-generator facts [K17]; we do not claim those facts or the extension of de Bruijn identities to stable laws as new.

All asymptotic statements fix $\alpha$. No uniform remainder is asserted as $\alpha$ approaches zero or two. We make no claim that a finite-support optimal input exists for every index; neither such existence nor any finite-discreteness theorem is needed in the arguments below.

## S.2. Stable preliminaries and entropy normalization

Let $k_s$ be the density of $S_s=s^{1/\alpha}Z_\alpha$. We use the classical facts

$$k_s(y)=s^{-1/\alpha}k_1(y/s^{1/\alpha}),\qquad
k_1(y)\sim c_\alpha|y|^{-1-\alpha}\quad(|y|\to\infty),\tag{S.7}$$

and, for a constant $B_\alpha < \infty$,

$$k_1(y)\le B_\alpha\min\{1,|y|^{-1-\alpha}\},\qquad
k_s(y)\le B_\alpha s|y|^{-1-\alpha}\quad(y\ne0).\tag{S.8}$$

Kwaśnicki [K17, Section 2.6, equations (8), (10), and (11) in the author version] provides the Fourier normalization, exact tail, and global estimates. The one-dimensional singular-integral coefficient in that source is

$$\frac{2^\alpha\Gamma((1+\alpha)/2)}{\sqrt\pi\,|\Gamma(-\alpha/2)|}=c_\alpha.$$

The entropy $h(Z_\alpha)$ is finite. Boundedness of the density controls the positive part of $k_1\log k_1$. The two-sided tail equivalence controls the negative part by an integrable multiple of $|y|^{-1-\alpha}\log|y|$ outside a compact set; on compact sets $-u\log u$ is bounded above.

The negative stable generator acts on smooth rapidly decreasing functions as

$$\mathcal L_\alpha f(x)=c_\alpha\int_0^\infty
\frac{f(x+v)+f(x-v)-2f(x)}{v^{1+\alpha}}\,dv,\tag{S.9}$$

and has Fourier multiplier $-|\xi|^\alpha$. The normalization can be checked directly from

$$\begin{aligned}
\int_0^\infty\frac{1-\cos v}{v^{1+\alpha}}\,dv
&=\frac1{\Gamma(1+\alpha)}\int_0^\infty\frac{t^{\alpha-1}}{1+t^2}\,dt\\
&=\frac\pi{2\Gamma(1+\alpha)\sin(\pi\alpha/2)}
=\frac1{2c_\alpha}.
\end{aligned}\tag{S.10}$$

The first equality follows by the gamma-integral representation of $v^{-1-\alpha}$ and Tonelli, and the second is the beta integral. We will justify the entropy use of (S.9) for the specific Gaussian-smoothed densities, rather than require an unspecified general regularity hypothesis.

Define the normalized output-entropy maximum

$$\mathcal H_\alpha(s)=\sup_{\mathbb E U^2\le1}h(U+S_s).\tag{S.11}$$

For $s=p^{-\alpha/2}$, scaling gives

$$C_\alpha(p)=\tfrac12\log p-h(Z_\alpha)+\mathcal H_\alpha(s).\tag{S.12}$$

The next section establishes finite output entropies and thereby also justifies (S.12) for the entire Borel comparison class.

## S.3. An entropy envelope for arbitrary inputs

For $R\ge\sqrt2$, introduce the even potential

$$V_R(y)=
\begin{cases}
y^2/2,&|y|\le R,\\
R^2/2+2\log(|y|/R),&|y|>R.
\end{cases}\tag{S.13}$$

Its normalizing constant and reference density are

$$Z_R=\int_{-R}^R e^{-y^2/2}\,dy+2Re^{-R^2/2},
\qquad r_R(y)=Z_R^{-1}e^{-V_R(y)}.\tag{S.14}$$

**Lemma S.4 (global semiconcavity).** There exists an odd measurable selection $a_R$ with $|a_R(z)|\le R$ such that, for every $x,z\in\mathbb R$,

$$V_R(z+x)\le V_R(z)+a_R(z)x+\tfrac12x^2.\tag{S.15}$$

For every symmetric random variable $N$ with a finite logarithmic moment,

$$\mathbb E V_R(x+N)\le\mathbb E V_R(N)+\tfrac12x^2.\tag{S.16}$$

**Proof.** The function $W_R(y)=V_R(y)-y^2/2$ is concave. Its second derivative is zero inside $(-R,R)$ and equals $-1-2/y^2$ outside. At either junction its first derivative jumps downward because $R^2\ge2$. Define $a_R(z)=z$ for $|z| < R$, $a_R(z)=2/z$ for $|z|>R$, and $a_R(\pm R)=\pm R$. Then $a_R(z)-z$ is a supergradient of $W_R$ at every $z$, including the two junctions. The supergradient inequality gives (S.15). The selection is odd and bounded, so $\mathbb E a_R(N)=0$ for every symmetric $N$, regardless of whether $\mathbb E|N|$ exists. Integrating (S.15) proves (S.16). $\square$

Set

$$M_\alpha(s,R)=\mathbb E V_R(S_s),\qquad
\Delta_\alpha(s,R)=\log\frac{Z_R}{\sqrt{2\pi}}+M_\alpha(s,R).\tag{S.17}$$

**Proposition S.5 (finite-scale all-input bound).** For independent $U$ and $S_s$, with $\mathbb E U^2\le1$, let $Q$ be their output law. All the following quantities are finite, and

$$h(Q)+D(Q\Vert r_R)
\le\log Z_R+M_\alpha(s,R)+\tfrac12\mathbb E U^2.\tag{S.18}$$

In particular,

$$h_G\le\mathcal H_\alpha(s)\le h_G+\Delta_\alpha(s,R).\tag{S.19}$$

**Proof.** The stable logarithmic moment is finite by (S.7). Apply (S.16) conditionally on $U$ to bound $\mathbb E V_R(U+S_s)$ by $M_\alpha(s,R)+\frac12\mathbb E U^2$. The output density $q$ is bounded by $\|k_s\|_\infty$, and its cross entropy against $r_R$ is finite. These statements imply that $h(q)$ is finite: boundedness controls $\int q\log_+q$, while the pointwise bound $q\log(r_R/q)\le r_R/e$ controls its possible positive entropy part after the finite cross-entropy term is added. The relative-entropy identity

$$h(q)+D(q\Vert r_R)=\log Z_R+\mathbb E V_R(U+S_s)$$

is therefore legitimate and proves (S.18). Both $h(q)$ and $h(k_s)$ are finite, so the additive-channel identity $I(U;U+S_s)=h(q)-h(k_s)$ holds. This also proves finiteness in (S.12). Finally, taking $U=G$ gives $h(G+S_s)\ge h(G+S_s\mid S_s)=h_G$; equivalently the difference is a nonnegative finite mutual information. $\square$

This converse uses neither a moment of the noise of order one or two nor any regularity assumption on the input law.

## S.4. The sharp asymptotic converse

**Lemma S.6 (stable tail contribution).** If $s\downarrow0$ and $R=R(s)\to\infty$, then

$$M_\alpha(s,R)=\frac{2c_\alpha}{\alpha(2-\alpha)}sR^{2-\alpha}(1+o(1)).\tag{S.20}$$

**Proof.** Put $\rho=s^{1/\alpha}$ and $T=R/\rho$. By symmetry, the central quadratic term, the tail plateau, and the tail logarithm in (S.13) contribute respectively

$$\rho^2\int_0^T z^2k_1(z)\,dz,
\qquad R^2\int_T^\infty k_1(z)\,dz,
\qquad4\int_T^\infty\log(z/T)k_1(z)\,dz.\tag{S.21}$$

The density-tail equivalence in (S.7) gives these three expressions as

$$\frac{c_\alpha}{2-\alpha}sR^{2-\alpha}(1+o(1)),
\qquad\frac{c_\alpha}{\alpha}sR^{2-\alpha}(1+o(1)),
\qquad\frac{4c_\alpha}{\alpha^2}sR^{-\alpha}(1+o(1)).\tag{S.22}$$

For the first two claims, split the integral at a fixed sufficiently large constant and bound the relative error in (S.7) above that constant. The fixed central contribution to the first integral is $O(\rho^2)=o(sR^{2-\alpha})$. For the third, substitute $z=Tv$ and use (S.8) as a dominating function; $\int_1^\infty\log v\,v^{-1-\alpha}dv=1/\alpha^2$. The third term is lower order than the first two because $R\to\infty$. Summation proves (S.20). $\square$

For $L_s=\log(1/s)\ge1$, choose

$$R(s)=\sqrt{2L_s+2\log L_s}.\tag{S.23}$$

The inequality $V_R(y)\le y^2/2$ and (S.14) imply

$$0\le\log\frac{Z_R}{\sqrt{2\pi}}
\le\frac{2R}{\sqrt{2\pi}}e^{-R^2/2}
=O(sL_s^{-1/2})
=o(sL_s^{\beta_\alpha}).\tag{S.24}$$

Since $R(s)\sim\sqrt{2L_s}$, Lemma S.6 yields

$$\Delta_\alpha(s,R(s))=A_\alpha sL_s^{\beta_\alpha}(1+o(1)).\tag{S.25}$$

Proposition S.5 consequently gives

$$\limsup_{s\downarrow0}
\frac{\mathcal H_\alpha(s)-h_G}{sL_s^{\beta_\alpha}}\le A_\alpha.\tag{S.26}$$

The radius in (S.23) balances the Gaussian core against the stable tail. Its additional logarithmic term makes the normalizing-constant contribution negligible at the desired order.

## S.5. Gaussian smoothing and the entropy-dissipation identity

Let $q_s=\phi*k_s$, where $\phi$ is the standard Gaussian density. We first give the regularity details needed for the matching lower bound.

**Lemma S.7 (a global Gaussian–stable density estimate).** For any fixed $0 < \theta < 1$ and every $y\ne0$,

$$q_s(y)\le\phi((1-\theta)y)
+\frac{B_\alpha s}{\theta^{1+\alpha}|y|^{1+\alpha}}.\tag{S.27}$$

Moreover $H_\alpha(s)\to h_G$ as $s\downarrow0$.

**Proof.** In $q_s(y)=\int\phi(y-z)k_s(z)dz$, split at $|z|=\theta|y|$. On the inner part the Gaussian factor is at most $\phi((1-\theta)y)$; on the outer part use (S.8), then integrate the Gaussian factor. This gives (S.27).

We have $q_s\le\|\phi\|_\infty < 1$, and Fourier inversion gives uniform convergence $q_s\to\phi$. For $0 < s\le1$, use (S.27) with $\theta=1/2$. Outside a fixed compact set its upper bound is less than $e^{-1}$ and has polynomial tail $O(|y|^{-1-\alpha})$. Monotonicity of $-u\log u$ on $(0,e^{-1})$ then bounds the entropy integrands by an integrable multiple of $(1+\log(1+|y|))(1+|y|)^{-1-\alpha}$. On compact sets uniform convergence suffices. Dominated convergence proves entropy continuity. This proof does not use the asymptotic converse. $\square$

**Lemma S.8 (entropy dissipation).** The function $H_\alpha$ is continuously differentiable for $s>0$, and

$$H_\alpha'(s)=\frac{c_\alpha}{2}\iint_{\mathbb R^2}
\frac{(q_s(x)-q_s(y))(\log q_s(x)-\log q_s(y))}
{|x-y|^{1+\alpha}}\,dx\,dy.\tag{S.28}$$

The double integral is finite and nonnegative.

**Proof.** Fix a compact time interval $J=[s_0,s_1]\subset(0,\infty)$. The stable scaling and tail bounds, convolved with a Gaussian, give constants $0 < b_J < B_J < \infty$ such that

$$b_J(1+|x|)^{-1-\alpha}\le q_s(x)\le B_J(1+|x|)^{-1-\alpha},\qquad s\in J.\tag{S.29}$$

For the lower tail bound, restrict the Gaussian convolution variable to $[-1,1]$ and use the uniform tail equivalence obtained from scaling. On the remaining compact set use continuity and strict positivity of Gaussian convolution. The upper bound follows by splitting the convolution at half the magnitude of $x$. The same split applied to $q_s^{(j)}=k_s*\phi^{(j)}$ yields

$$|q_s^{(j)}(x)|\le B'_J(1+|x|)^{-1-\alpha},\qquad j=1,2.\tag{S.30}$$

The generator (S.9) applied to $\phi$ is bounded in absolute value by a constant times $(1+|x|)^{-1-\alpha}$. For large $|x|$, split the symmetric jump integral at $1$ and $|x|/2$: use the Gaussian second derivative below one, Gaussian decay between one and $|x|/2$, and the integrability of the translated Gaussian beyond $|x|/2$. On bounded $x$ use the bounded second derivative and the integrable far-jump kernel. Fourier inversion now gives

$$\partial_s q_s=k_s*(\mathcal L_\alpha\phi)=\mathcal L_\alpha q_s.$$

Convolution of two functions bounded by $(1+|x|)^{-1-\alpha}$ is bounded by a constant times that same function. Thus $|\partial_s q_s(x)|\le B''_J(1+|x|)^{-1-\alpha}$. Together with (S.29), this justifies differentiation of entropy, with a dominating function proportional to $(1+\log(1+|x|))(1+|x|)^{-1-\alpha}$. The derivative is continuous by the same argument, and

$$H_\alpha'(s)=-\int(\mathcal L_\alpha q_s)(x)\log q_s(x)\,dx.$$

Truncate the whole-line jump kernel to $|x-y|>\varepsilon$. Fubini is valid because the jump kernel is integrable away from the diagonal and the densities have finite logarithmic moments. Symmetrization gives (S.28) with this truncated domain. To remove the cutoff, write the truncated generator with symmetric differences. For jumps smaller than one use (S.30); for larger jumps use convolution of polynomial tails. Uniformly in $0 < \varepsilon < 1$ this generator is bounded by a constant times $(1+|x|)^{-1-\alpha}$. The preceding logarithmic majorant therefore permits dominated convergence on the single-integral side. Monotone convergence applies to the nonnegative double-integral side. This proves (S.28), including its finiteness. $\square$

The identity is a standard symmetric-generator entropy identity. The preceding argument supplies its exact applicability here, where the derivative diverges at the initial Gaussian law.

## S.6. A matching central-to-tail lower bound

**Lemma S.9 (sharp singular entropy-production lower bound).**

$$\liminf_{s\downarrow0}
\frac{H_\alpha'(s)}{L_s^{\beta_\alpha}}\ge A_\alpha.\tag{S.31}$$

**Proof.** Fix $M>0$, $0 < \theta < 1$, and $0 < \eta < 1$. Put

$$a=\frac{(1-\theta)^2}{2},\qquad
m_M=\frac12\min_{|x|\le M}\phi(x)>0.$$

For sufficiently small $s$, $q_s(x)\ge m_M$ on $[-M,M]$. By (S.27), for $|y|\ge1$ there is a constant $B_\theta$ independent of $s$ such that

$$q_s(y)\le B_\theta\exp[-\min\{ay^2,L_s\}].$$

It follows that

$$\log\frac{q_s(x)}{q_s(y)}\ge\min\{ay^2,L_s\}-D,
\qquad D=\max\{0,\log(B_\theta/m_M)\}.\tag{S.32}$$

Choose a fixed $T>M+1$ large enough that $aT^2>D$ and the Gaussian term in (S.27) is at most $\eta m_M/2$ for $|y|\ge T$. For sufficiently small $s$ the other term is also at most $\eta m_M/2$. Hence $q_s(y)\le\eta q_s(x)$ on the rectangle $|x|\le M$, $|y|\ge T$.

Restrict (S.28) to this rectangle and its transpose. They are disjoint, and their equal contributions cancel the factor $1/2$. Also

$$|x-y|^{-1-\alpha}\ge(1+M/T)^{-1-\alpha}|y|^{-1-\alpha}.$$

For $L_s\ge aT^2$, the logarithmic lower bound is nonnegative. Thus

$$H_\alpha'(s)\ge c_\alpha(1-\eta)(1+M/T)^{-1-\alpha}
\Pr(|G+S_s|\le M)J_s,\tag{S.33}$$

where

$$J_s=\int_{|y|\ge T}\frac{\min\{ay^2,L_s\}-D}{|y|^{1+\alpha}}\,dy.$$

Split the integral at $\sqrt{L_s/a}$. Exact integration gives

$$J_s=\frac{4a^{\alpha/2}}{\alpha(2-\alpha)}L_s^{\beta_\alpha}
-\frac{2a}{2-\alpha}T^{2-\alpha}-\frac{2D}{\alpha}T^{-\alpha}.\tag{S.34}$$

Since $G+S_s\Rightarrow G$, divide (S.33) by $L_s^{\beta_\alpha}$ and take $s\downarrow0$. For each fixed $M,\theta,\eta$, arbitrarily large fixed $T$ are admissible. Send $T\to\infty$, then $\eta\downarrow0$, then $M\to\infty$, and finally $\theta\downarrow0$. The result is

$$\frac{4c_\alpha2^{-\alpha/2}}{\alpha(2-\alpha)}=A_\alpha.$$

All truncation parameters remain fixed during the small-time limit. No uniform estimate on a moving central interval is required. $\square$

Given $\varepsilon>0$, Lemma S.9 bounds $H_\alpha'(r)$ below by $(A_\alpha-\varepsilon)[\log(1/r)]^{\beta_\alpha}$ for every sufficiently small $r$. Integrate from $b$ to $s$, send $b\downarrow0$ using Lemma S.7, and use $\log(1/r)\ge\log(1/s)$ on $0 < r\le s$. This gives

$$\liminf_{s\downarrow0}
\frac{H_\alpha(s)-h_G}{sL_s^{\beta_\alpha}}\ge A_\alpha.\tag{S.35}$$

The ordering $H_\alpha(s)\le\mathcal H_\alpha(s)$, together with (S.26), proves

$$H_\alpha(s)-h_G\sim\mathcal H_\alpha(s)-h_G
\sim A_\alpha sL_s^{\beta_\alpha}.\tag{S.36}$$

Substitution into (S.12) and the identity

$$A_\alpha(\alpha/2)^{\beta_\alpha}=K_\alpha$$

prove Theorem S.1 and the entropy part of Theorem S.2.

To obtain the entropy-production equivalence, use independent stable increments. For $u,v>0$,

$$\begin{aligned}
H_\alpha(s+u+v)-H_\alpha(s+u)
&=I(S_v;G+S_s+S_u+S_v)\\
&\le I(S_v;G+S_s+S_v)\\
&=H_\alpha(s+v)-H_\alpha(s).
\end{aligned}\tag{S.37}$$

The inequality is data processing through addition of the independent increment $S_u$. Entropy continuity makes these decreasing increments equivalent to concavity of $H_\alpha$. Since $H_\alpha(0)=h_G$, concavity gives

$$H_\alpha'(s)\le\frac{H_\alpha(s)-h_G}{s}.$$

Combine (S.36) with Lemma S.9 to complete Theorem S.2. $\square$

## S.7. An explicit finite-power Cauchy converse

For $\alpha=1$, write $t=s=p^{-1/2}$. Here the potential expectation can be estimated without any asymptotic approximation. Direct integration gives

$$\begin{aligned}
M_1(t,R)
={}&\frac t\pi\{R-t\arctan(R/t)\}
+\frac{R^2}\pi\arctan(t/R)\\
&+\frac{4t}\pi\int_R^\infty\frac{\log(y/R)}{t^2+y^2}\,dy.
\end{aligned}\tag{S.38}$$

Using $\arctan(t/R)\le t/R$, $t^2+y^2\ge y^2$ in the last term, and $\int_R^\infty\log(y/R)y^{-2}dy=1/R$, we obtain

$$M_1(t,R)\le\frac{2tR}\pi+\frac{4t}{\pi R}.\tag{S.39}$$

Consequently, for every $p>0$ and $R\ge\sqrt2$,

$$\boxed{
C_1(p)\le\frac12\log\frac{ep}{8\pi}
+\log\frac{Z_R}{\sqrt{2\pi}}
+\frac{2R}{\pi\sqrt p}+\frac{4}{\pi R\sqrt p}.
}\tag{S.40}$$

One may minimize the displayed right side over $R\ge\sqrt2$. The bound is valid at every positive power, although it is designed for the high-power regime and need not be sharp at small power. Equation (S.4) is the separate sharp asymptotic statement; (S.40) is not asserted to be an exact finite-power capacity formula.

## S.8. Quantitative output control and the Gaussian input limit

The heavy-tailed reference $r_R$ is useful beyond the converse. Let $p>0$, $s=p^{-\alpha/2}$, and $U=X/\sqrt p$. If $\mathbb E U^2\le1$, set

$$\delta=C_\alpha(p)-I(X;X+Z_\alpha)
=\mathcal H_\alpha(s)-h(U+S_s)\ge0,$$

and let $Q=\mathcal L(U+S_s)$. Define

$$E_\alpha(s,R)=\Delta_\alpha(s,R)-[H_\alpha(s)-h_G].\tag{S.41}$$

Proposition S.5 applied to Gaussian input implies $E_\alpha(s,R)\ge0$.

**Proposition S.10 (finite relative-entropy stability bound).**

$$D(Q\Vert r_R)+\frac{1-\mathbb E U^2}{2}
\le\delta+E_\alpha(s,R)
\le\delta+\Delta_\alpha(s,R).\tag{S.42}$$

With $R=R(s)$ from (S.23),

$$E_\alpha(s,R(s))=o(sL_s^{\beta_\alpha}).\tag{S.43}$$

**Proof.** Rearrange (S.18), substitute $h(Q)=\mathcal H_\alpha(s)-\delta$, and use $\mathcal H_\alpha(s)\ge H_\alpha(s)$. This proves the first inequality. The second uses $H_\alpha(s)\ge h_G$. Equation (S.43) follows from (S.25) and (S.36). $\square$

The total-variation convention here is $\|P-Q\|_{\mathrm{TV}}=\sup_A|P(A)-Q(A)|$. Pinsker's inequality gives

$$\|Q-r_R\|_{\mathrm{TV}}
\le\sqrt{\frac{\delta+E_\alpha(s,R)}2}.\tag{S.44}$$

Since $e^{-V_R}\ge e^{-y^2/2}$, the density $r_R$ is a mixture containing the standard Gaussian with weight $\sqrt{2\pi}/Z_R$. Hence

$$\|r_R-\phi\|_{\mathrm{TV}}\le1-\frac{\sqrt{2\pi}}{Z_R}.\tag{S.45}$$

For the sequence in Theorem S.3, choose $R=R(s_j)$. Equations (S.24), (S.43)–(S.45), and $\delta_j\to0$ prove total-variation convergence of the normalized output to $N(0,1)$. Its characteristic function is

$$\widehat Q_j(\xi)=\mathbb E e^{i\xi U_j}e^{-s_j|\xi|^\alpha}.$$

The second factor tends to one at every fixed $\xi$, so $U_j\Rightarrow G$. Lower semicontinuity of the second moment and the input budget imply

$$1\le\liminf_j\mathbb E U_j^2\le\limsup_j\mathbb E U_j^2\le1.$$

Thus the input second moments converge to the Gaussian second moment. Weak convergence together with convergence of second moments is equivalent to $W_2$ convergence. In this one-dimensional setting the equivalence also follows by truncating $x^2$, obtaining uniform integrability, and applying the quantile coupling. This proves Theorem S.3. $\square$

The reference-law distinction is essential. At any $s>0$, an output $U+S_s$ with a finite-second-moment input has infinite second moment: any fixed bounded set of input values with positive probability already supplies a stable lower tail for the convolution. Its differential entropy is finite by Proposition S.5. Therefore $D(\mathcal L(U+S_s)\Vert N(0,1))=\infty$. The finite bound (S.42) is against $r_R$, while the quadratic Wasserstein conclusion concerns the input alone.

## S.9. Scope and scientific interpretation

The asymptotic correction comes from the region where a Gaussian core and a polynomial noise tail compete. Its radius grows as $\sqrt{2\log(1/s)}$. The converse controls all inputs through a globally semiconcave potential; the lower bound extracts the same coefficient from interactions between central mass and both sides of the tail. This resolves the constant ambiguity in a leading-order capacity comparison and identifies the first vanishing term.

Gaussian input is asymptotically optimal to the stated precision. It need not be exactly optimal at a fixed positive power, and no claim is made about its finite-power support structure. The Gaussian limit of every near-optimal normalized input is compatible with finite discrete optimizers whenever an applicable support theorem establishes them: a sequence of discrete laws can converge in $W_2$ to a Gaussian.

The current result fixes the stability index before taking high power. Although $K_\alpha\to1$ as $\alpha\uparrow2$, in agreement with the variance-two Gaussian channel's first inverse-power correction, that coefficient limit does not justify exchanging the two limits. All displayed capacity formulas concern the memoryless information capacity in (S.1).

## References for Sections S.1–S.9

- **[K17]** Mateusz Kwaśnicki. *Ten equivalent definitions of the fractional Laplace operator*. Fractional Calculus and Applied Analysis **20**(1), 7–51 (2017). DOI: [10.1515/fca-2017-0002](https://doi.org/10.1515/fca-2017-0002). Author version: [arXiv:1507.07356v2](https://arxiv.org/abs/1507.07356v2). The exact source locations cited above refer to this author version.
- **[J13]** Oliver Johnson. *A de Bruijn identity for symmetric stable laws*. [arXiv:1310.2045](https://arxiv.org/abs/1310.2045) (2013), especially Sections 4–6 and Theorems 5.1 and 5.3.
- **[FA18b]** Jihad Fahs and Ibrahim Abou-Faycal. *Information Measures, Inequalities and Performance Bounds for Parameter Estimation in Impulsive Noise Environments*. IEEE Transactions on Information Theory **64**(3), 1825–1844 (2018). DOI: [10.1109/TIT.2017.2785379](https://doi.org/10.1109/TIT.2017.2785379). Author version: [arXiv:1609.00832v2](https://arxiv.org/abs/1609.00832v2).
- **[FA18a]** Jihad Fahs and Ibrahim Abou-Faycal. *On Properties of the Support of Capacity-Achieving Distributions for Additive Noise Channel Models With Input Cost Constraints*. IEEE Transactions on Information Theory **64**(2), 1178–1198 (2018). DOI: [10.1109/TIT.2017.2771815](https://doi.org/10.1109/TIT.2017.2771815).
- **[PZ25]** Shuqin Pang and Wenyi Zhang. *Information Rates of Channels With Additive White Cauchy Noise*. IEEE Communications Letters **29**(1), 115–119 (2025). DOI: [10.1109/LCOMM.2024.3502753](https://doi.org/10.1109/LCOMM.2024.3502753). Author version: [arXiv:2411.11385v1](https://arxiv.org/html/2411.11385v1).
- **[E21]** Malcolm Egan. *Isotropic and Non-Isotropic Signaling in Multivariate $\alpha$-Stable Noise*. Frontiers in Communications and Networks **2** (2021). DOI: [10.3389/frcmn.2021.718945](https://doi.org/10.3389/frcmn.2021.718945). This comparison uses the original paper's stated index range and power-constraint results; it does not treat its constant-gap estimates as an exact vanishing correction.

# Part II. The first Cauchy support transition

## 1. Problem, contribution, and prior work

Consider the memoryless channel $Y=X+Z$, with $X$ independent of $Z$ and

$$
 Z\sim\operatorname{Cauchy}(0,\sigma),\qquad \sigma>0,
 \qquad \mathbb E X^2\le P.
$$

The scale-normalized power is $p=P/\sigma^2$. Scaling input and output by $\sigma$ preserves mutual information, so we work with $\sigma=1$ until Section 7. Write

$$
 c_x(y)=\frac{1}{\pi(1+(y-x)^2)},\qquad
 q_F(y)=\int c_x(y)\,dF(x),\qquad
 C(p)=\sup_{F:\int x^2dF\le p}I(F).
 \tag{1.1}
$$

Here $F$ ranges over all Borel probability measures on $\mathbb R$. It need not be symmetric, finitely supported, or absolutely continuous. All logarithms are natural, and rates are in nats per channel use. The noise scale, rather than a noise variance, is the normalization; the Cauchy variance does not exist.

The average-power Cauchy capacity is distinct from Cauchy capacity under a logarithmic input constraint. Verdú [V23, item 105] records the average-energy problem as unresolved beyond capacity per unit energy. Pang and Zhang [PZ25, Section II-C] calculate the antipodal mutual information

$$
 B(p)=\log\frac{2\sqrt{1+p}}{1+\sqrt{1+p}}
 \tag{1.2}
$$

and establish its first-order optimality as $p\downarrow0$. That formula is prior work. Fahs and Abou-Faycal [FA18a, Theorem 9] give boundedness and finite-discreteness results for the appropriate stable-noise and analytic-cost class; their discussion of squared cost uses numerical optimization of support points and probabilities. Finite discreteness is also prior work. The contribution of Part II is the exact maximal interval on which (1.2) is capacity, together with the first globally optimal support transition and its local capacity expansion. Part III completes the three-point phase and excludes a later return of optimizers with at most three points.

The analysis uses classical relative-entropy duality, the Poisson logarithm identity, and the analytic implicit function theorem. Closed-form calculations for two Cauchy mixtures are developed by Nielsen [N22]; broader spectral-factor and residue methods for rational-density integrals appear in Trinh [T22, Chapter 5]. We do not claim those integration principles as new. Section 6 puts them into a finite critical-point capacity certificate and uses the explicit structure to support the transition analysis. The precise numerical constants illustrate analytic theorems; numerical optimization is not their proof.

Exact support transitions are an established research theme. Stapmanns et al. [S25] analyze a uniform-noise channel with a nonnegative peak-amplitude constraint and an additional cost constraint, obtaining discrete or continuous support according to the cost regime. Our channel has heavy-tailed Cauchy noise, no peak constraint, and only a second-moment budget. Part II determines the complete first support phase and the local birth of the second phase. Part III completes the latter and treats the next transition. These results concern the stated Cauchy model.

### 1.1. Main results

Define, for $s\ge1$,

$$
 f(s)=\log\frac{8s(s+1)}{(s^2+3)^2}-\frac{s-1}{2s^2}.
 \tag{1.3}
$$

**Theorem 1 (sharp antipodal interval).** There is exactly one root $s_*>1$ of $f(s)=0$. Let $p_*=s_*^2-1$. For every $p\in[0,p_*]$,

$$
 C(p)=B(p).
 \tag{1.4}
$$

For $0 < p\le p_*$ the unique optimizer is $F_p=(\delta_{-\sqrt p}+\delta_{\sqrt p})/2$. At $p=0$ it is $\delta_0$. For every $p>p_*$, $F_p$ is strictly suboptimal. In particular, for positive power an input with at most two support points can attain capacity if and only if $p\le p_*$.

**Theorem 2 (the first global three-point branch).** There exist $\varepsilon>0$ and a real-analytic function $u$ on an open interval containing $p_*$, with $u(p_*)=0$ and $u'(p_*)>0$, such that, for every $p\in(p_*,p_*+\varepsilon)$, the unique capacity-achieving law is

$$
 F_{p,u(p)}=u(p)\delta_0+
 \frac{1-u(p)}2\left(\delta_{-\sqrt{p/(1-u(p))}}
 +\delta_{\sqrt{p/(1-u(p))}}\right).
 \tag{1.5}
$$

With positive constants $h_*$ and $\kappa$ defined in Section 5,

$$
 u(p)=-\frac{f_p(p_*)}{h_*}(p-p_*)+O((p-p_*)^2),
 \qquad
 C(p)=B(p)+\kappa(p-p_*)^2+O((p-p_*)^3),
 \quad
 \kappa=\frac{f_p(p_*)^2}{2h_*}>0.
 \tag{1.6}
$$

Here $f_p(p)=\frac{d}{dp}f(\sqrt{1+p})$. Capacity is $C^1$ but not $C^2$ at $p_*$. No numerical value of $\varepsilon$ is asserted.

**Theorem 3 (finite critical-point certificate).** Let $F$ be an $m$-point law with distinct real support, positive probabilities, and positive second moment $p$. For each proposed multiplier $\lambda>0$, an explicitly specified real polynomial of degree $4m-1$ reduces the global capacity inequality for $F$ to its finitely many real roots. The resulting inequalities hold if and only if the corresponding continuum inequality holds. They imply that $F$ uniquely achieves $C(p)$. Conversely, every such finite capacity-achieving law admits a positive multiplier and therefore a certificate of this form. This is an exact mathematical reduction, not a claim of unconditional finite-precision decidability of transcendental equalities.

## 2. Analytic foundations and the unrestricted comparison class

### 2.1. A classical logarithmic integral

**Lemma 2.1 (Poisson logarithm identity).** For every $a,x\in\mathbb R$ and $b>0$,

$$
 \int_{\mathbb R}c_x(y)\log((y-a)^2+b^2)\,dy
 =\log((x-a)^2+(1+b)^2).
 \tag{2.1}
$$

**Proof.** The standard Cauchy characteristic-function formula, obtained by Fourier inversion or residues, is $e^{-b|\omega|}$ for scale $b$. It implies the convolution law $c_{0,1}*c_{0,b}=c_{0,1+b}$. Differentiate the integral in (2.1) with respect to $b$ on a compact subinterval of $(0,\infty)$. Its derivative is the convolution of $c_x$ with $2b/((y-a)^2+b^2)$, and hence equals

$$
 \frac{2(1+b)}{(x-a)^2+(1+b)^2}.
$$

This is the derivative of the claimed right side. The two expressions therefore differ by a constant independent of $b$. Subtract $2\log b$ and let $b\to\infty$. The integral tends to zero by dominated convergence, using the integrable majorant $\log(1+(y-a)^2)c_x(y)$ for $b\ge1$; the right side does too. The constant is zero. $\square$

In particular,

$$
 h(c_x)=\log(4\pi),\qquad
 D(c_x\Vert c_a)=\log\left(1+\frac{(x-a)^2}{4}\right).
 \tag{2.2}
$$

### 2.2. Finite reference laws control all Borel inputs

For a finite candidate law $G$ write $q=q_G$ and $d_q(x)=D(c_x\Vert q)$.

**Lemma 2.2 (integrable entropy identity).** If $G$ has at least one positive atom of mass $w$ at $a$, then

$$
 0\le d_q(x)\le -\log w+
 \log\left(1+\frac{(x-a)^2}{4}\right)
 \le -\log w+\frac{(x-a)^2}{4}.
 \tag{2.3}
$$

For every Borel probability law $F$ with finite second moment,

$$
 I(F)+D(q_F\Vert q)=\int d_q(x)\,dF(x) < \infty.
 \tag{2.4}
$$

**Proof.** Since $q\ge wc_a$, (2.3) follows from (2.2) by integration of the pointwise log-density comparison. Thus the relative entropy of the joint law $F(dx)c_x(y)dy$ with respect to $F(dx)q(y)dy$ is finite. The relative-entropy chain rule for its output marginal gives (2.4). This argument does not require a density or a finite alphabet for $F$, and does not exchange infinite differential entropies. $\square$

**Proposition 2.3 (global certificate and uniqueness).** Suppose the finite probability law $G$ has second moment $p$, mutual information $C_0$, and, for some $\lambda\ge0$,

$$
 d_{q_G}(x)\le C_0+\lambda(x^2-p)
 \quad\text{for every }x\in\mathbb R.
 \tag{2.5}
$$

Then $C(p)=C_0$, and $G$ is the unique optimizer among all feasible Borel laws.

**Proof.** Integrate (2.5) against any feasible $F$ and apply (2.4). This gives $I(F)+D(q_F\Vert q_G)\le C_0$. Equality in capacity forces $D(q_F\Vert q_G)=0$. The Cauchy characteristic function $e^{-|\omega|}$ is nowhere zero, so equality of the convolution densities implies equality of the characteristic functions of $F$ and $G$, and hence $F=G$. $\square$

**Lemma 2.4 (finite capacity, concavity, and finite-candidate necessity).** The function $C$ is finite, nondecreasing, and concave on $[0,\infty)$, with $C(0)=0$ and $C(p)\le p/4$. If a finite law of second moment $p>0$ achieves $C(p)$, it satisfies (2.5) for some finite $\lambda>0$.

**Proof.** Use the reference $c_0$ in (2.4) and (2.2) to obtain $I(F)\le\mathbb E\log(1+X^2/4)\le p/4$. Mutual information is concave in the input law: for a mixture of two inputs it equals the corresponding mixture of their mutual informations plus the nonnegative Jensen-Shannon divergence of their output laws. Mixing nearly optimal feasible laws proves concavity of $C$; monotonicity follows from inclusion of the feasible sets. The displayed upper bound also proves continuity at zero.

At each $p>0$ a finite concave function has a finite supergradient $\lambda$. Monotonicity gives $\lambda\ge0$. For a finite optimizer $G$ and any fixed real $x$, let $G_\epsilon=(1-\epsilon)G+\epsilon\delta_x$. Its moment is $(1-\epsilon)p+\epsilon x^2$. The supergradient inequality bounds its mutual information by $C(p)+\lambda\epsilon(x^2-p)$. Meanwhile (2.4) yields the exact identity

$$
 I(G_\epsilon)=(1-\epsilon)I(G)+\epsilon d_{q_G}(x)
 -D((1-\epsilon)q_G+\epsilon c_x\Vert q_G).
 \tag{2.6}
$$

The ratio $c_x/q_G$ is bounded for this fixed $x$: dominate $q_G$ below by any one of its positive Cauchy components. The last divergence is at most the corresponding chi-square divergence, which is $O(\epsilon^2)$. Divide by $\epsilon$ and let $\epsilon\downarrow0$ to obtain (2.5). A finite Cauchy mixture has $d_{q_G}(x)=\log(x^2/4)+o(1)$ as $|x|\to\infty$, as follows either from (2.1) or Section 6. Thus $\lambda=0$ is impossible. $\square$

## 3. The exact antipodal certificate

Fix $p>0$ and set

$$
 s=\sqrt{1+p},\quad b=(s+1)^2,\quad
 N_p(t)=t^2+(8-2p)t+(p+4)^2,\quad
 \lambda_p=\frac{1}{2s^2(s+1)}=B'(p).
 \tag{3.1}
$$

The antipodal output density is

$$
 q_p(y)=\frac{y^2+1+p}
 {\pi((y-\sqrt p)^2+1)((y+\sqrt p)^2+1)}.
 \tag{3.2}
$$

**Lemma 3.1 (binary information density).** For $t=x^2\ge0$,

$$
 d_p(t):=D(c_x\Vert q_p)=
 \log\frac{N_p(t)}{4(t+b)}.
 \tag{3.3}
$$

Moreover $d_p(p)=B(p)$ and $d_p'(p)=\lambda_p$.

**Proof.** Apply (2.1) to the two denominator quadratics and the numerator quadratic in (3.2), and subtract $\log(4\pi)$. The product of the two resulting denominator terms is $N_p(x^2)$. Substitution and differentiation give the last identities. The mutual information value agrees with the prior formula (1.2). $\square$

Define the certificate gap, with the sign convention that nonnegative is valid,

$$
 g_p(t)=B(p)+\lambda_p(t-p)-d_p(t).
 \tag{3.4}
$$

It satisfies $g_p(p)=g_p'(p)=0$. Define

$$
 \begin{aligned}
 \beta(s)&=10+2s-2s^2-2s^3,\\
 \chi(s)&=9+18s+22s^2-12s^3-15s^4-6s^5,\\
 Q_s(t)&=t^2+\beta(s)t+\chi(s),\\
 V(s)&=s^4+2s^3+s^2-4s-2.
 \end{aligned}
 \tag{3.5}
$$

**Lemma 3.2 (factorization and contact geometry).** Direct polynomial multiplication gives

$$
 g_p'(t)=\frac{(t-p)Q_s(t)}
 {2s^2(s+1)N_p(t)(t+b)},\qquad
 Q_s(p)=-8sV(s),\qquad g_p(0)=f(s).
 \tag{3.6}
$$

On $1\le s\le47/40$, $\beta(s)>0$ and $Q_s(p)>0$. Thus $Q_s$ is strictly increasing for $t\ge0$, and

$$
 \min_{t\ge0}g_p(t)=\min\{g_p(0),g_p(p)\}
 =\min\{f(s),0\}.
 \tag{3.7}
$$

**Proof.** All denominators in (3.6) are positive; in particular $N_p(t)$ is the product of two positive quadratics in $x$ when $t=x^2$. Since $\beta'(s)=2-4s-6s^2 < 0$ for $s\ge1$,

$$
 \beta(s)\ge\beta(47/40)=\frac{203017}{32000}>0.
$$

Also $V'(s)=4s^3+6s^2+2s-4>0$ for $s\ge1$, and

$$
 V(s)\le V(47/40)=-\frac{432079}{2560000} < 0.
$$

If $\chi(s)\ge0$, the sign of $g_p'$ is nonpositive up to $p$ and positive after $p$. If $\chi(s) < 0$, $Q_s$ has exactly one nonnegative root $r\in(0,p)$; the signs of $g_p'$ on $(0,r),(r,p),(p,\infty)$ are respectively positive, negative, positive. The global minimum is therefore at $0$ or $p$. This proves (3.7). $\square$

## 4. The threshold and failure at every higher power

### 4.1. Uniqueness and rigorous location of the threshold

Let

$$
 R(s)=4s^4+9s^3-2s^2-9s-6.
 \tag{4.1}
$$

**Lemma 4.1 (the unique positive transition).** The function $f$ in (1.3) has exactly one zero $s_*>1$. It is strictly positive on $(1,s_*)$ and strictly negative on $(s_*,\infty)$. Furthermore,

$$
 \frac{1467}{1250} < s_* < \frac{11737}{10000} < \frac{47}{40}.
 \tag{4.2}
$$

**Proof.** Differentiation gives

$$
 f'(s)=-\frac{(s-1)R(s)}{2s^3(s+1)(s^2+3)}.
 \tag{4.3}
$$

Here $R(1)=-4$, and $R'(s)=16s^3+27s^2-4s-9>0$ for $s\ge1$. The latter follows, for example, by grouping $16s^3-4s\ge12s$ and $27s^2-9\ge18$. Thus $R$ has one root larger than one. Since $f(1)=0$ and $f(s)\to-\infty$, $f$ first increases and then decreases through exactly one further zero. Its derivative at that zero is strictly negative.

For completeness, the signs at the rational endpoints in (4.2) require no numerical assumption. For rational $z>1$, put $r=(z-1)/(z+1)$. Then

$$
 2\sum_{j=0}^{n-1}\frac{r^{2j+1}}{2j+1}
 \le\log z\le
 2\sum_{j=0}^{n-1}\frac{r^{2j+1}}{2j+1}
 +\frac{2r^{2n+1}}{(2n+1)(1-r^2)}.
 \tag{4.4}
$$

This follows by integrating the geometric series for $(1-r^2)^{-1}$. At each endpoint take $z=8s(s+1)/(s^2+3)^2$ and $n=4$. Rational arithmetic in (4.4), after subtracting $(s-1)/(2s^2)$, gives

$$
 f(1467/1250)>10^{-6},\qquad
 f(11737/10000) < -5\cdot10^{-7}.
 \tag{4.5}
$$

These coarser rational inequalities are strict. The supplied exact-arithmetic calculation records their full rational bounds. Monotonicity and uniqueness finish the bracket. $\square$

**Proof of Theorem 1 on the closed interval.** For $0 < p\le p_*$, (4.2) places $s$ in the range of Lemma 3.2 and $f(s)\ge0$. Consequently $g_p\ge0$ on the entire half-line. Proposition 2.3 gives capacity and uniqueness over all feasible Borel laws. At $p=0$, the moment constraint forces $X=0$ almost surely. $\square$

### 4.2. A feasible direction, rather than just a failed inequality

For $p>0$ and $0\le u < 1$ define

$$
 F_{p,u}=u\delta_0+\frac{1-u}{2}
 \left(\delta_{-\sqrt{p/(1-u)}}+
 \delta_{\sqrt{p/(1-u)}}\right),\qquad J(p,u)=I(F_{p,u}).
 \tag{4.6}
$$

Every such law has second moment exactly $p$.

**Lemma 4.2 (onset direction).** For every fixed $p>0$,

$$
 J_u(p,0)=-f(\sqrt{1+p}).
 \tag{4.7}
$$

**Proof.** Differentiating the mutual information of a smooth finite-mixture path gives the integral of its input-law variation against the current $d_q$. For (4.6), the changes of the masses contribute $d_p(0)-d_p(p)$. The outward motion of the two atoms contributes $p\,d_p'(p)$. The sum equals $-f(\sqrt{1+p})$ by (3.4). To justify differentiation, restrict $p$ and the atom locations to a compact neighborhood of their fixed values. The output density is uniformly comparable to $(1+y^2)^{-1}$, its first three parameter derivatives are bounded in magnitude by a constant times $(1+y^2)^{-1}$, and its logarithm is bounded by a constant plus $\log(1+y^2)$. These are integrable bounds for each required differentiation. $\square$

**Completion of Theorem 1.** If $p>p_*$, Lemmas 4.1 and 4.2 give $J_u(p,0)>0$. Hence some sufficiently small positive $u$ gives $J(p,u)>B(p)$, proving strict suboptimality at every such power.

To justify the assertion about arbitrary two-point laws, observe first that mutual information is strictly concave in the input law: the Jensen-Shannon term in Lemma 2.4 vanishes only for equal outputs, and Cauchy convolution is injective. Any optimizer is therefore unique. Reflection preserves both the cost and mutual information, so an optimizer must be symmetric. A symmetric nondegenerate law on at most two points is antipodal. It must use the full budget, since $B$ is strictly increasing. A one-point law has zero information and cannot be optimal at positive power, where an antipodal law achieves a positive value. The already proved classification applies. $\square$

## 5. Analytic birth of a globally optimal central atom

### 5.1. Exact ternary information density

For independent parameters $u,v$ near $(0,p_*)$, set

$$
 G_{u,v}=u\delta_0+\frac{1-u}{2}(\delta_{-\sqrt v}+\delta_{\sqrt v}),
 \quad
 A=2+v-3uv,\quad L=(1+v)(1+uv).
 \tag{5.1}
$$

The output numerator, after putting it over the product of its three Cauchy denominators, is $y^4+Ay^2+L$. Let $r_1^2 < r_2^2$ be the roots of

$$
 \xi^2-A\xi+L=0.
 \tag{5.2}
$$

At $(u,v)=(0,p_*)$ these roots are $1$ and $1+p_*$. They remain distinct and positive in an open parameter neighborhood. Their positive square roots $r_1,r_2$ and the quantities $k_i=(1+r_i)^2$ are real analytic there. For physical parameters $u\ge0$, $u < 1$, Lemma 2.1 gives

$$
 d(u,v;t)=\log\frac{(t+4)\{t^2+(8-2v)t+(v+4)^2\}}
 {4(t+k_1)(t+k_2)}.
 \tag{5.3}
$$

This expression also defines a real-analytic continuation to the full neighborhood. The denominator factor $t+4$ cancels at $u=0$, giving (3.3).

Define

$$
 \begin{aligned}
 E(u,v)&=d(u,v;v)-d(u,v;0)-v\,d_t(u,v;v),\\
 H(p,u)&=E\left(u,\frac{p}{1-u}\right).
 \end{aligned}
 \tag{5.4}
$$

**Lemma 5.1 (the stationary branch equation).** In the above neighborhood, the analytic extension of $J$ satisfies

$$
 J_u(p,u)=-H(p,u),\quad
 H(p,0)=f(\sqrt{1+p}),\quad H(p_*,0)=0.
 \tag{5.5}
$$

**Proof.** The physical mutual information is $u\,d(u,v;0)+(1-u)d(u,v;v)$, so (5.3) makes it analytic. The path variation used in Lemma 4.2 applies at each physical point, with $v=p/(1-u)$ and $v_u=v/(1-u)$. It gives $J_u=d(u,v;0)-d(u,v;v)+v\,d_t(u,v;v)=-H$. Both sides have analytic extensions, so the identity holds on their common neighborhood. At $u=0$ the equality with $f$ follows from (3.3)-(3.4). $\square$

### 5.2. The nondegenerate second variation

Set $s=s_*$ for the next formulas, and write

$$
 \begin{aligned}
 f_p(p_*)&=-\frac{(s-1)R(s)}{4s^4(s+1)(s^2+3)} < 0,\\
 T(s)&=2s^7+6s^6-2s^5-11s^4-19s^3+11s^2+15s+6,\\
 h_*&=\frac{(s-1)^2T(s)}{4s^4(s+1)(s^2+3)}.
 \end{aligned}
 \tag{5.6}
$$

**Lemma 5.2 (strict branch curvature).** One has $H_u(p_*,0)=h_*>0$.

**Proof.** Differentiating (5.3)-(5.4) first with independent $u,v$ gives

$$
 E_u(0,v)=\frac{(s-1)^3(s+3)(s^2+s+2)}
 {2s(s+1)(s^2+3)},\qquad s=\sqrt{1+v}.
 \tag{5.7}
$$

Since $v_u=p$ at $u=0$ and $E_v(0,p)=f_p(p)$, the chain rule gives $H_u=E_u+p f_p$, which simplifies to (5.6). These are identities of rational functions after the indicated substitution.

Strict positivity has a useful proof that avoids a delicate polynomial sign test. Fix $p=p_*$, let $q_u=q_{F_{p_*,u}}$, $q_*=q_0$, and $\dot q=\partial_uq_u|_0$. The entropy second-variation formula and the path derivatives $a'(0)=a/2$, $a''(0)=3a/4$ for $a(u)=\sqrt{p_*/(1-u)}$ give

$$
 J_{uu}(p_*,0)=p_*^2d_{p_*}''(p_*)
 -\int_{\mathbb R}\frac{\dot q(y)^2}{q_*(y)}\,dy.
 \tag{5.8}
$$

For clarity, the terms from the two moving atoms sum to
$-p_*\lambda_{p_*}/2+(p_*/4)d_{xx}(\sqrt{p_*})$.
The relation $d_{xx}(\sqrt p)=2\lambda_p+4p\,d_p''(p)$ makes this equal to $p_*^2d_{p_*}''(p_*)$. This accounts for the mass as well as location derivatives. The domination in Lemma 4.2 justifies the second variation and the integral is finite. By (3.6), $g_{p_*}''(p_*)>0$. Hence

$$
 h_*=-J_{uu}(p_*,0)=
 \int_{\mathbb R}\frac{\dot q(y)^2}{q_*(y)}\,dy
 +p_*^2g_{p_*}''(p_*)>0.
 \tag{5.9}
$$

This proves both the nondegeneracy and its sign. $\square$

The analytic implicit function theorem now gives a unique local analytic solution $u(p)$ of $H(p,u(p))=0$ with $u(p_*)=0$, and

$$
 u'(p_*)=-\frac{f_p(p_*)}{h_*}>0.
 \tag{5.10}
$$

After decreasing the neighborhood if necessary, $0 < u(p) < 1$ whenever $p>p_*$ in that neighborhood. Put $v(p)=p/(1-u(p))$ and

$$
 \lambda(p)=d_t(u(p),v(p);v(p)),\qquad
 C_0(p)=d(u(p),v(p);0)+\lambda(p)p.
 \tag{5.11}
$$

Continuity gives $\lambda(p)>0$. The equation $H=0$ implies that $C_0(p)$ is the actual mutual information of the candidate, since it equates the two support information densities after subtracting their cost terms.

### 5.3. A stationary constellation is globally optimal here

**Lemma 5.3 (persistence of the full half-line certificate).** For all $p>p_*$ sufficiently close to $p_*$,

$$
 G(p,t):=C_0(p)+\lambda(p)(t-p)-d(u(p),v(p);t)\ge0
 \quad\text{for every }t\ge0.
 \tag{5.12}
$$

**Proof.** At $p=p_*$, $G(p_*,t)=g_{p_*}(t)$. Lemma 3.2 and $f(s_*)=0$ show that its only zeros on $[0,\infty)$ are $0$ and $p_*$. Moreover $g_{p_*}''(p_*)>0$. To verify the remaining endpoint sign, $\chi$ is strictly decreasing on $[1,\infty)$: $\chi'(1)=-64$, and $\chi''(s)=44-72s-180s^2-120s^3 < 0$. The exact value

$$
 \chi(1467/1250)=
 -\frac{74889427270356}{95367431640625} < 0
 \tag{5.13}
$$

and (4.2) imply $\chi(s_*) < 0$. Formula (3.6) therefore gives $g_{p_*}'(0)>0$.

We divide the half-line into four regions. Choose disjoint fixed small neighborhoods of $0$ and $p_*$. In the first, continuity preserves a positive lower bound for $G_t$. The exact identity $G(p,0)=0$ then gives $G(p,t)\ge0$. In the second, continuity preserves a positive lower bound for $G_{tt}$, while $v(p)$ remains inside the neighborhood and

$$
 G(p,v(p))=G_t(p,v(p))=0.
$$

Taylor's theorem, or integration of $G_{tt}$ on the segment joining $t$ to $v(p)$, gives a positive quadratic lower bound there.

On the remaining part of any fixed compact interval, the base gap has a strictly positive minimum. Uniform continuity preserves half this minimum for nearby parameters. Finally, (5.3), whose coefficients remain in a compact set and whose denominator factors remain positive, gives uniformly as $t\to\infty$

$$
 d(u(p),v(p);t)=\log(t/4)+O(t^{-1}).
 \tag{5.14}
$$

For example, divide numerator and denominator by their leading powers of $t$; each residual polynomial is uniformly $1+O(t^{-1})$, bounded away from zero for one common sufficiently large $t$. Also $\lambda(p)\ge\lambda_{p_*}/2$ and $C_0(p)-\lambda(p)p$ stays bounded. Thus a common tail satisfies $G(p,t)\ge (\lambda_{p_*}/2)t-\log t-M>0$. Intersect the finitely many parameter neighborhoods used in these four arguments. This proves (5.12) over the entire half-line, with no restriction on possible competing support locations. $\square$

Proposition 2.3 applied to (5.12) proves the global optimality and uniqueness assertion in Theorem 2. In particular, the argument establishes more than stationary optimality within the three-point family.

### 5.4. Capacity expansion and differentiability

From (5.5), analyticity, and Lemma 5.2, with $\Delta=p-p_*$,

$$
 J(p,u)=B(p)-f_p(p_*)\Delta u-\frac{h_*}{2}u^2
 +O((|\Delta|+|u|)^3).
 \tag{5.15}
$$

Substituting (5.10) proves (1.6). The capacity on the left is exactly $B$, while on the right it is the analytic branch just constructed. The values and first derivatives agree at $p_*$. The difference between the right and left second derivatives is $2\kappa>0$, proving the final assertion of Theorem 2.

Numerical evaluation, provided as a diagnostic and not a definition, gives

| Quantity | Approximate value |
|---|---:|
| $p_*$ | $0.37748830089423817318$ |
| $f_p(p_*)$ | $-0.00678678447296$ |
| $h_*$ | $0.00189237844716945382$ |
| $u'(p_*)$ | $3.58637802238384495$ |
| $\kappa$ | $0.01216998733824234060$ |

## 6. An exact finite certificate for any finite constellation

Let

$$
 F=\sum_{j=1}^m w_j\delta_{a_j},\qquad
 w_j>0,\quad\sum_jw_j=1,
$$

with pairwise distinct $a_j\in\mathbb R$. Define

$$
 W(y)=\prod_{j=1}^m((y-a_j)^2+1),\qquad
 R_F(y)=\sum_{j=1}^m w_j\prod_{k\ne j}((y-a_k)^2+1).
 \tag{6.1}
$$

The polynomial $R_F$ is monic of degree $2m-2$ and strictly positive on the real line. Its upper-half-plane roots, counted with multiplicity, are $b_\ell+ic_\ell$, $c_\ell>0$, $1\le\ell\le m-1$. Conjugate pairing gives

$$
 R_F(y)=\prod_{\ell=1}^{m-1}((y-b_\ell)^2+c_\ell^2),
 \qquad q_F(y)=\frac{R_F(y)}{\pi W(y)}.
 \tag{6.2}
$$

Empty products and sums have their usual values when $m=1$.

**Lemma 6.1 (rational-mixture information density).** One has

$$
 d_F(x)=\sum_{j=1}^m\log((x-a_j)^2+4)
 -\sum_{\ell=1}^{m-1}\log((x-b_\ell)^2+(1+c_\ell)^2)-\log4.
 \tag{6.3}
$$

**Proof.** Apply Lemma 2.1 term by term to the finite product factorization (6.2). Repeated nonreal roots are simply repeated factors. No real zero or singular logarithm occurs. $\square$

Let $p=\sum_jw_ja_j^2$, $C_F=\sum_jw_jd_F(a_j)$, and fix $\lambda>0$. Set

$$
 g_{F,\lambda}(x)=C_F+\lambda(x^2-p)-d_F(x),
 \tag{6.4}
$$

and introduce the positive polynomial

$$
 D_F(x)=\prod_{j=1}^m((x-a_j)^2+4)
 \prod_{\ell=1}^{m-1}((x-b_\ell)^2+(1+c_\ell)^2).
 \tag{6.5}
$$

**Proposition 6.2 (all critical points suffice).** The expression

$$
 \begin{aligned}
 P_{F,\lambda}(x)=D_F(x)\bigg[2\lambda x
 &-\sum_{j=1}^m\frac{2(x-a_j)}{(x-a_j)^2+4}\\
 &+\sum_{\ell=1}^{m-1}
 \frac{2(x-b_\ell)}{(x-b_\ell)^2+(1+c_\ell)^2}\bigg]
 \end{aligned}
 \tag{6.6}
$$

is a real polynomial of degree exactly $4m-1$, with leading coefficient $2\lambda$. Moreover,

$$
 g_{F,\lambda}\ge0\text{ on }\mathbb R
 \quad\Longleftrightarrow\quad
 g_{F,\lambda}(r)\ge0
 \text{ for every real root }r\text{ of }P_{F,\lambda}.
 \tag{6.7}
$$

**Proof.** Every denominator in (6.6) divides $D_F$. Its degree is $4m-2$, so the cost term has degree $4m-1$ and all logarithmic derivative terms have degree at most $4m-3$. Since $D_F>0$, the real roots in (6.6) are exactly the stationary points of $g_{F,\lambda}$. Equation (6.3) gives $d_F(x)=\log(x^2/4)+o(1)$ at infinity. Thus $g_{F,\lambda}(x)\to+\infty$ as $|x|\to\infty$. Its global minimum is attained at a stationary point, proving (6.7). $\square$

**Proof of Theorem 3.** If the finite inequalities hold, Proposition 6.2 gives the full inequality (2.5), and Proposition 2.3 proves unique capacity attainment. Conversely, Lemma 2.4 supplies a positive multiplier for every finite optimizer of positive moment, and Proposition 6.2 reduces its inequality to the stated real roots. $\square$

The certificate separates support search from global verification. It does not give a universal bound on the size of an optimal constellation, a formula for capacity at all powers, or a guaranteed finite-precision procedure for every exact zero comparison. Algebraic root isolation can assist when the parameters are algebraic; strict logarithmic inequalities can be certified by directed bounds. Active equality cases still require exact identities or a separate rigorous argument. A floating-point list of approximate roots is diagnostic unless completeness, error bounds, and the required signs are certified.

## 7. Scaling, scope, and reproducibility

For noise scale $\sigma>0$, the first transition is at $P_*=\sigma^2p_*$. On $0\le P\le P_*$,

$$
 C_\sigma(P)=\log\frac{2\sqrt{\sigma^2+P}}
 {\sigma+\sqrt{\sigma^2+P}},
$$

with the unique input $\pm\sqrt P$ of equal probabilities for $P>0$. Immediately above $P_*$ the unique input has central mass $u(P/\sigma^2)$ and outer locations $\pm\sqrt{P/(1-u(P/\sigma^2))}$. Capacity in bits is obtained by dividing every rate by $\log2$.

The supplied computation checks rational endpoint inequalities, symbolic identities, and independent numerical evaluations. Its exact part uses rational arithmetic for (4.4)-(4.5) and the polynomial signs, and symbolic subtraction for algebraic identities. High-precision integration independently checks (5.9). Three selected positive offsets from $p_*$ are examined through the complete candidate critical polynomial rather than a sampling grid; these computations remain diagnostics and do not certify a numerical value of the neighborhood in Theorem 2. Negative controls at powers above $p_*$ detect the failed antipodal center inequality and an actual feasible improvement.

Theorems 1-3 are mathematical statements under the scalar, real, independent, memoryless Cauchy model and the average second-moment constraint. They do not concern peak constraints, logarithmic costs, vector receivers, practical coding guarantees, or arbitrary impulsive-noise distributions. Part III determines the entire three-point phase and the local four-point branch, and excludes all subsequent optima with at most three support points. The complete four-point phase, later thresholds, and an exact capacity formula at every finite power remain unresolved. No proof-assistant verification is claimed.

## References for Part II

[PZ25] S. Pang and W. Zhang. Information Rates of Channels With Additive White Cauchy Noise. *IEEE Communications Letters* **29**(1), 115-119, 2025. DOI: [10.1109/LCOMM.2024.3502753](https://doi.org/10.1109/LCOMM.2024.3502753). Author manuscript: [arXiv:2411.11385v1](https://arxiv.org/html/2411.11385v1).

[FA18a] J. Fahs and I. Abou-Faycal. On Properties of the Support of Capacity-Achieving Distributions for Additive Noise Channel Models With Input Cost Constraints. *IEEE Transactions on Information Theory* **64**(2), 1178-1198, 2018. DOI: [10.1109/TIT.2017.2771815](https://doi.org/10.1109/TIT.2017.2771815). Author manuscript: [arXiv:1602.00878](https://arxiv.org/abs/1602.00878).

[V23] S. Verdú. The Cauchy Distribution in Information Theory. *Entropy* **25**(2), 346, 2023. DOI: [10.3390/e25020346](https://doi.org/10.3390/e25020346).

[N22] F. Nielsen. The analytic dually flat space of the mixture family of two prescribed distinct Cauchy distributions. In *Geometry and Statistics*, Chapter 6, 2022. DOI: [10.1016/bs.host.2022.02.002](https://doi.org/10.1016/bs.host.2022.02.002). Author manuscript: [arXiv:2104.13801](https://arxiv.org/abs/2104.13801).

[T22] Y. T. Trinh. *Option pricing and CVA calculations using the Monte Carlo-Tree (MC-Tree) method*. PhD thesis, University College Cork, 2022. Chapter 5, especially Theorem 5.2.1 and Section 5.6. Institutional record: [hdl.handle.net/10468/13565](https://hdl.handle.net/10468/13565). The present literature check verified the institutional metadata and relevant available theorem and section extracts; this citation does not claim a complete examination of the thesis.

[S25] J. Stapmanns et al. *Phase Transitions of the Additive Uniform Noise Channel with Peak Amplitude and Cost Constraint*. Author manuscript, [arXiv:2510.12427v1](https://arxiv.org/html/2510.12427v1), 2025. The author record reports that part of the work was presented at ISIT 2025; this citation refers specifically to the arXiv manuscript.

# Part III. The complete three-point phase and global exclusion of reentry

## T.1. Results and notation

We use the normalized average-power Cauchy channel of Part II: the noise
scale is one, the input is an arbitrary real Borel probability law, and
the constraint is $\mathbb E X^2\le p$. The function $C(p)$ denotes
capacity in nats. Write $p_1$ for the first support threshold $p_*$ of
Part II Theorem 1. Thus

$$
p_1=0.377488300894238\ldots.
\tag{T.1}
$$

For a symmetric input, its information density is even in the input
amplitude; we write it as a function $d(t)$ of the squared amplitude
$t=x^2\ge0$. A gap with nonnegative sign is a valid capacity certificate.
The comparison class throughout this part remains all feasible Borel
input laws.

**Theorem T.1 (the complete ternary phase).** There is a threshold $p_2$
with the certified enclosure

$$
0.77174284 < p_2 < 0.77174285
\tag{T.2}
$$

such that for every $p\in(p_1,p_2]$, the unique capacity-achieving law is

$$
F_p=U(p)\delta_0+
\frac{1-U(p)}2
\left(\delta_{-\sqrt{v(p)}}+\delta_{\sqrt{v(p)}}\right),
\qquad v(p)=\frac{p}{1-U(p)}.
\tag{T.3}
$$

Here $0 < U(p) < 1$, and $U$ is real analytic on this interval, including
analytic extensions at its endpoints. It is the continuation of the
branch in Part II Theorem 2. Equations (T.8)--(T.9) below specify it by
an exact scalar stationary equation and give its capacity value.

**Theorem T.2 (the second global support transition).** For $p>p_2$
sufficiently close to $p_2$, the unique capacity-achieving law has four
atoms, arranged as two symmetric pairs. The inner squared radius grows
linearly from zero. If $B_3(p)$ is the analytic continuation of the
ternary information rate through $p_2$, there are constants $a,b>0$ such
that

$$
\begin{aligned}
w(p)&=\frac ab(p-p_2)+O((p-p_2)^2),\\
C(p)-B_3(p)&=\frac{a^2}{2b}(p-p_2)^2+O((p-p_2)^3),
\qquad p>p_2.
\end{aligned}
\tag{T.4}
$$

Capacity is $C^1$ but not $C^2$ at $p_2$. The theorem asserts the
existence of a positive four-atom neighborhood, without assigning a
numerical width to that neighborhood.

**Theorem T.3 (global classification of support cardinality at most
three).** A capacity-achieving law supported on at most three points
exists if and only if $0\le p\le p_2$. In particular, no ternary
optimizer reappears at any larger power.

The proofs combine analytic inequalities with finite exact integer
interval certificates. The programs verify their stated interval
inequalities; the analytic arguments below explain why these
inequalities imply global statements about all Borel competitors.

## T.2. A real radical formula through spectral-root collisions

For $0\le u < 1$ and $v>0$, consider

$$
F_{u,v}=u\delta_0+
\frac{1-u}{2}(\delta_{-\sqrt v}+\delta_{\sqrt v}),
\qquad
A=2+v-3uv,\qquad L=(1+v)(1+uv).
\tag{T.5}
$$

The numerator of its output density, when placed over the product of
its three Cauchy denominators, is $y^4+Ay^2+L$. It is strictly positive
on the real line. Factor it as
$(y^2+r_1^2)(y^2+r_2^2)$, choosing the square roots $r_1,r_2$ with
positive real parts. They are either both positive real numbers or a
conjugate pair. Repeated roots are allowed. Their product and sum are

$$
\ell=\sqrt L,
\qquad r=r_1+r_2=\sqrt{A+2\ell}>0.
\tag{T.6}
$$

For $k_i=(1+r_i)^2$, define

$$
\begin{aligned}
K&=k_1+k_2=2+2r+A,\qquad
M=k_1k_2=(1+r+\ell)^2,\\
N(t)&=t^2+(8-2v)t+(v+4)^2,\\
W(t)&=t^2+Kt+M.
\end{aligned}
\tag{T.7}
$$

Both $N(t)$ and $W(t)$ are positive for $t\ge0$. The first is the
product of the two positive shifted Cauchy factors associated with
$\pm\sqrt v$. For the second, either both $k_i$ are positive real, or
$W(t)=|t+k_1|^2$ with nonreal $k_1$. Applying the Poisson logarithm
identity of Part II Lemma 2.1 to the upper-half-plane numerator roots
gives

$$
d(u,v;t)=\log\frac{(t+4)N(t)}{4W(t)}.
\tag{T.8}
$$

This expression remains real analytic when the two original roots
coalesce and become complex conjugates. In particular, it extends the
local positive-discriminant formula used in Part II Section 5.

At $t=v$, one has $N(v)=16(v+1)$ and $N'(v)=8$. With
$v=p/(1-u)$, put

$$
\begin{aligned}
\lambda(p,u)
&=\frac1{v+4}+\frac1{2(v+1)}-\frac{2v+K}{W(v)},\\
H(p,u)
&=\log\frac{4(v+1)M}{(v+4)W(v)}-v\lambda(p,u),\\
g_0(p,u)
&=\lambda(p,u)-\frac14-\frac{8-2v}{(v+4)^2}+\frac KM.
\end{aligned}
\tag{T.9}
$$

The identity $J_u=-H$ from Part II Lemma 5.1 continues to hold, where
$J(p,u)=I(F_{u,p/(1-u)})$. Also $g_0$ is the right derivative at zero
of the gap

$$
G(t)=d(u,v;0)+\lambda t-d(u,v;t).
\tag{T.10}
$$

At any root $H(p,u)=0$,

$$
G(0)=G(v)=G'(v)=0,
\qquad I(F_{u,v})=d(u,v;0)+\lambda p.
\tag{T.11}
$$

Thus a nonnegative gap of this form certifies its actual mutual
information as capacity, rather than merely supplying a stationary
point within the ternary family.

## T.3. A quartic sign certificate on the whole half-line

Set $D(t)=(t+4)N(t)W(t)>0$. For $\lambda>0$, polynomial division of
the derivative in (T.10) gives

$$
G'(t)=\frac{\lambda(t-v)Q(t)}{D(t)},
\qquad Q(t)=t^4+a_3t^3+a_2t^2+a_1t+a_0,
\tag{T.12}
$$

where

$$
\begin{aligned}
a_3={}&K-v+12-\lambda^{-1},\\
a_2={}&-Kv+12K+M+12v+48-(2K+v)\lambda^{-1},\\
a_1={}&12Kv+48K-Mv+12M+16v^2+80v+64\\
&+(-12K-3M+48)\lambda^{-1},\\
a_0={}&-\frac{D(0)g_0}{\lambda v}.
\end{aligned}
\tag{T.13}
$$

These are exact polynomial identities; their validity does not rely on
a root-separation approximation for the output numerator.

**Lemma T.4 (ternary globality).** Suppose $H(p,u)=0$, $\lambda>0$
and $a_3,a_2>0$. If either $g_0>0$, or $g_0=0$ and $a_1 < 0$, then
$G(t)\ge0$ for every $t\ge0$, with equality only at $0$ and $v$.
The ternary candidate is the unique global capacity optimizer.

**Proof.** If $g_0>0$, then $a_0 < 0$. The coefficient signs of $Q$
have exactly one change, regardless of the sign of $a_1$. Descartes'
rule, together with $Q(0) < 0$ and its positive leading coefficient,
therefore gives exactly one positive root $\rho$. The sign is negative
on $(0,\rho)$ and positive on $(\rho,\infty)$. If $g_0=0$ and
$a_1 < 0$, apply the same argument to
$Q(t)/t=t^3+a_3t^2+a_2t+a_1$; the same sign conclusion holds for
positive $t$.

Necessarily $\rho < v$. Otherwise (T.12) would give $G'(t)>0$ on
$(0,v)$, contradicting $G(0)=G(v)=0$. Hence the signs of $G'$ on
$(0,\rho)$, $(\rho,v)$ and $(v,\infty)$ are respectively positive,
negative and positive. Its only zero minima are $0$ and $v$.
Part II Proposition 2.3 proves capacity and uniqueness over all
feasible Borel inputs. $\square$

If instead $g_0 < 0$, the gap is negative at sufficiently small positive
$t$. Such a stationary ternary law violates the necessary global dual
inequality. Its multiplier cannot be changed to repair this defect:
the nonzero support contacts force $\lambda=d_t(v)$.

## T.4. Certified continuation of the entire ternary phase

### T.4.1. Exact arithmetic and the two finite covers

The program `reproduction/verify_second_transition.py` represents each
interval endpoint as an integer divided by $10^{28}$ and rounds every
arithmetic operation outwards. Square roots use integer square root.
For $x>1$, put $z=(x-1)/(x+1)$. It encloses $\log x$ by the atanh
series through $z^{35}/35$, with positive remainder bounded by

$$
\frac{2z^{37}}{37(1-z^2)}.
\tag{T.14}
$$

Automatic differentiation propagates interval derivatives by the
exact chain rule. Double-precision bisection proposes rational weight
brackets only; it does not certify a sign or accept a box. The program
uses Python assertions for its exact checks and must be run without
the `-O` option.

The first cover uses the power nodes

$$
\frac1{10^5}\{37748,37753,\ldots,75998,76000\},
\tag{T.15}
$$

giving 7,651 consecutive cells. Each is paired with a rational weight
interval $[u_L,u_R]\subset[0,1)$. The first cell straddles $p_1$, as
verified by opposite exact signs of $H(p,0)$ at its endpoints. Its
lower weight endpoint is zero. In all later cells, the program
certifies

$$
H(p_L,u_L) < 0,
\qquad H(p_R,u_R)>0,
\qquad H_p < 0
\quad\text{throughout the box}.
\tag{T.16}
$$

For the derivative sign, the code evaluates the derivative of the
expression in the independent outer-radius variable $v$ at fixed $u$;
the conversion $H_p=H_v/(1-u)$ preserves its sign. In the first cell,
the known sign $H(p,0) < 0$ for $p>p_1$ replaces the lower-endpoint
inequality. Consequently, for every $p\in(p_1,0.76]$ the intermediate
value theorem supplies an interior root. On every entire box the
certificate also proves

$$
\lambda>0,\qquad a_3>0,\qquad a_2>0,\qquad g_0>0.
\tag{T.17}
$$

Every root is therefore a unique global optimizer by Lemma T.4.
The node-specific brackets, whose signs are independently checked,
belong to their two adjacent boxes.

The second cover uses the 400 cells with nodes
$\{76000,76005,\ldots,78000\}/10^5$. In every box it proves opposite
endpoint signs as in (T.16), together with

$$
H_p < 0,\quad H_u>0,\quad
\lambda>0,\quad a_3>0,\quad a_2>0,\quad a_1 < 0.
\tag{T.18}
$$

The shared node brackets and $H_u>0$ glue the roots into a single
analytic branch $U(p)$ on $[0.76,0.78]$. Its node bracket at $0.76$
also belongs to the final first-cover box, so it agrees there with
the global optimizer already constructed. Along this branch,

$$
\frac{d}{dp}g_0(p,U(p))
=(g_0)_p-(g_0)_u\frac{H_p}{H_u}.
\tag{T.19}
$$

The upper bound for (T.19) is strictly negative in every second-cover
box. Refined, exactly verified weight brackets at the two rational
powers in (T.2) give the gap-slope enclosures

$$
\begin{aligned}
g_0(0.77174284,U(0.77174284))
&\in10^{-28}[165879686170980788,\,275385998911497915],\\
g_0(0.77174285,U(0.77174285))
&\in10^{-28}[-596509190009650408,\,-487002876366766514].
\end{aligned}
\tag{T.20}
$$

The refined brackets are verified to lie in the corresponding
second-cover boxes. Strict monotonicity and (T.20) prove that
$g_0(p,U(p))$ has exactly one zero $p_2$ in (T.2). Lemma T.4 proves
ternary optimality through that endpoint. The same stationary branch
has $g_0 < 0$ for every $p\in(p_2,0.78]$.

### T.4.2. Analytic gluing on the first cover

Existence and uniqueness of an optimal root alone do not imply
analyticity. Here the required nondegeneracy follows from the
certified contact curvature.

Freeze an optimal pair $(p,u)$ in the first cover, set $v=p/(1-u)$,
and let $q$ be its output. Along a variation in $u$ at fixed $p$,
$v_u=v/(1-u)$. The frozen-output entropy identity gives

$$
J_{uu}(p,u)
=-\frac{v^2}{1-u}G''(v)
-\int_{\mathbb R}\frac{\dot q(y)^2}{q(y)}\,dy.
\tag{T.21}
$$

The terms containing the second derivative of $v$ and the varying
outer mass cancel because the moment remains $p$ and $G'(v)=0$.
Uniform Cauchy-tail bounds justify the derivatives and the finite
integral, as in Part II Lemma 4.2. The quartic geometry proves

$$
G''(v)=\frac{\lambda Q(v)}{D(v)}>0.
\tag{T.22}
$$

Thus $H_u=-J_{uu}>0$ at every such root. The analytic implicit
function theorem gives a local analytic branch around each power;
global uniqueness patches these into one analytic $U(p)$. It agrees
with Part II Theorem 2 at $p_1$. The same reasoning applies at $p_2$,
where (T.22) remains strict. This proves Theorem T.1 without assuming
that the first interval cover explicitly checked $H_u$ throughout
each whole box.

## T.5. Birth of a globally optimal four-atom phase

Write $u_2=U(p_2)$, $v_2=p_2/(1-u_2)$, and let $G_2$ be the gap at
the second threshold. There $g_0=0$, $a_0=0$, $a_1 < 0$ and the unique
positive root $\rho$ of the remaining cubic is smaller than $v_2$.
Consequently $G_2$ has only the contacts $0,v_2$, and

$$
\begin{aligned}
G_2'(0)&=G_2'(v_2)=0,\\
G_2''(0)&=-\frac{\lambda v_2a_1}{D(0)}>0,\\
G_2''(v_2)&=\frac{\lambda Q(v_2)}{D(v_2)}>0.
\end{aligned}
\tag{T.23}
$$

Introduce the symmetric four-atom family

$$
F_{p,u,w}=
\frac u2(\delta_{-\sqrt w}+\delta_{\sqrt w})
+\frac{1-u}{2}(\delta_{-\sqrt v}+\delta_{\sqrt v}),
\qquad v=\frac{p-uw}{1-u},
\tag{T.24}
$$

and write $J(p,u,w)$ for its mutual information. At $w=0$, the inner
pair collapses to the central atom of the ternary law.

### T.5.1. Analyticity through the collapsed pair

The symmetric-pair output density at squared radius $w$ is

$$
k_w(y)=\frac{y^2+1+w}
{\pi\{(y^2+1+w)^2-4wy^2\}}.
\tag{T.25}
$$

On a sufficiently small complex parameter polydisc about
$(p_2,u_2,0)$, the ratio of the extended mixture output to the frozen
positive output is uniformly close to one for all real $y$.
Indeed, its rational coefficients vary continuously after
compactifying the real line, including the common leading tail
asymptote. The logarithm of the ratio therefore has a convergent
power series. The entropy integrals are dominated by a constant
times $(1+\log(1+y^2))/(1+y^2)$, proving that $J$ extends real
analytically in $(p,u,w)$.

The information density is also real analytic in $t$ near $t=0$:
the Cauchy shift kernel is analytic in the input amplitude near
zero, uniformly dominated against the output logarithm, and its
integral is even by symmetry. This justifies differentiation in the
squared radius at zero. On compact nonnegative $t$ intervals, all
required derivatives depend continuously on the parameters.

### T.5.2. Strict negative definiteness at the transition

The fixed-power first variations are

$$
\begin{aligned}
J_u&=d(w)-d(v)+(v-w)d_t(v),\\
J_w&=u\{d_t(w)-d_t(v)\}.
\end{aligned}
\tag{T.26}
$$

They follow by differentiating entropy, or equivalently by taking
the input-law first variation against the frozen-output information
density. At $(p_2,u_2,0)$, both vanish by the contact identities.

For a fixed-power direction $(\delta u,\delta w)$, the outer-radius
variation is

$$
\delta v=\frac{v_2\delta u-u_2\delta w}{1-u_2}.
\tag{T.27}
$$

The second variation of $J$ is

$$
\delta^2J
=-u_2G_2''(0)(\delta w)^2
-(1-u_2)G_2''(v_2)(\delta v)^2
-\int_{\mathbb R}\frac{\dot q(y)^2}{q_2(y)}\,dy.
\tag{T.28}
$$

To derive it, write the mutual information along the path as the
expected frozen-output information density minus $D(q\Vert q_2)$.
The cost is fixed, while $G_2$ and $G_2'$ vanish at both support
radii. Differentiating the expectation twice leaves precisely the
two curvature terms in (T.28). The divergence has the displayed
Fisher second variation. The uniform tail bounds justify all
interchanges. Since both curvatures, $u_2$ and $1-u_2$ are positive,
and the linear map $(\delta u,\delta w)\mapsto(\delta w,\delta v)$
is injective, this Hessian is strictly negative definite.

First solve $J_u=0$ locally as $u=\widetilde U(p,w)$ by the analytic
implicit function theorem. At $w=0$ this is the ternary branch $U(p)$.
For the reduced objective

$$
j(p,w)=J(p,\widetilde U(p,w),w),
\tag{T.29}
$$

the Schur complement of the negative-definite Hessian gives
$j_{ww}(p_2,0) < 0$. On the ternary branch,

$$
j_w(p,0)=-U(p)g_0(p,U(p)),
\qquad
j_{pw}(p_2,0)=-u_2\frac{d}{dp}g_0(p_2,U(p_2))>0.
\tag{T.30}
$$

The strict sign is supplied by (T.19). Applying the implicit function
theorem to $j_w=0$ gives an analytic solution $w(p)$, with

$$
w(p_2)=0,
\qquad w'(p_2)=-\frac{j_{pw}(p_2,0)}{j_{ww}(p_2,0)}>0.
\tag{T.31}
$$

For $p>p_2$ close enough, $0 < w(p) < v(p)$ and $0 < u(p) < 1$.
Thus the candidate has four distinct atoms with positive masses.

### T.5.3. The full half-line certificate

Set $\lambda=d_t(v)$, which remains positive. The two equations
in (T.26) equate the cost-adjusted information densities at $w$ and
$v$, and equate their derivatives. Normalize the gap to vanish at
$w$; it then satisfies

$$
G(w)=G(v)=G'(w)=G'(v)=0.
\tag{T.32}
$$

The positive base second curvatures in (T.23) persist on fixed
neighborhoods of $0$ and $v_2$. Integrating these second derivative
bounds from the moving contacts proves nonnegativity throughout
both neighborhoods, including the endpoint $0$ of the half-line.
On the complement in a fixed compact interval, the base gap has a
strictly positive minimum, which persists by uniform continuity.

For the tail, the finite outputs are uniformly bounded below by a
positive multiple of the centered Cauchy density. Hence the
information densities satisfy a common upper bound
$\log(1+t/4)+K$, while $\lambda$ stays bounded away from zero.
The gap is therefore positive beyond one common finite cutoff.
Intersecting the neighborhoods used in these arguments proves
$G(t)\ge0$ for every $t\ge0$. Part II Proposition 2.3 now gives
global capacity and uniqueness over every feasible Borel input.

## T.6. Capacity regularity at the second threshold

Define

$$
a=j_{pw}(p_2,0)>0,
\qquad b=-j_{ww}(p_2,0)>0,
\qquad B_3(p)=j(p,0).
\tag{T.33}
$$

With $\Delta=p-p_2$, analyticity gives

$$
j(p,w)-j(p,0)
=a\Delta w-\frac b2w^2+O((|\Delta|+|w|)^3).
\tag{T.34}
$$

Equation (T.31) gives $w(p)=(a/b)\Delta+O(\Delta^2)$, and
substitution proves (T.4). On the left of $p_2$, Theorem T.1 gives
$C(p)=B_3(p)$ exactly. On the right, Section T.5 gives the analytic
four-atom branch. The two one-sided branches have equal values and
first derivatives, and their second derivatives differ by
$a^2/b>0$. This proves Theorem T.2.

## T.7. Exclusion of ternary optimizers at every larger power

The proof has three ranges: uniqueness of every possible stationary
root near $p_2$, a compact exact exclusion, and an analytic
high-power cutoff. It does not assume that a distant ternary
optimizer belongs to the branch $U(p)$.

### T.7.1. Reduction of an arbitrary three-point optimizer

Part II proves strict concavity of mutual information in the input
law, using injectivity of Cauchy convolution. Hence any optimizer
is unique, and reflection invariance forces it to be symmetric.

The capacity function is strictly increasing. By Part II Lemma 2.4
it is finite, nondecreasing and concave. A Gaussian input of variance
$p$ gives

$$
C(p)\ge\frac12\log(2\pi e p)-\log(4\pi)
=\frac12\log\frac{ep}{8\pi}.
\tag{T.35}
$$

Indeed, entropy concavity applied to the mixture of translates of
the Gaussian density gives $h(X+Z)\ge h(X)$. The entropies are
finite: the reference-density bound of Part II Lemma 2.2 gives
finite mutual information and $h(X+Z)=h(Z)+I(X;X+Z)$. Thus $C$ is
unbounded. If a finite nondecreasing concave function had equal
values at $a < b$, concavity would bound every subsequent secant
slope above by zero; monotonicity would then make the function
constant on $[b,\infty)$, a contradiction. Therefore $C$ is strictly
increasing and every optimizer uses its full second-moment budget.

For $p>p_1$, any optimizer with at most three support points must
consequently have the form

$$
F=u\delta_0+\frac{1-u}{2}
(\delta_{-\sqrt v}+\delta_{\sqrt v}),
\qquad 0 < u < 1,
\qquad v=\frac{p}{1-u}>0.
\tag{T.36}
$$

The one- and two-point alternatives are excluded by Part II
Theorem 1. The finite-candidate necessity result in Part II
Lemma 2.4 supplies a multiplier $\lambda>0$. Equality of the gap
at $0$ and $v$, and stationarity at the nonzero outer support,
force

$$
H(p,u)=0,
\qquad\lambda=d_t(v)>0,
\qquad g_0(p,u)=\lambda-d_t(0)\ge0.
\tag{T.37}
$$

The last inequality is the right derivative condition at the
boundary $t=0$ for a nonnegative gap that vanishes there. These
conditions are necessary for every possible ternary optimizer.

### T.7.2. Two analytic cutoffs

First, no law supported on three points can be optimal for $p\ge100$.
Its mutual information is at most its input entropy, hence at most
$\log3$. But (T.35), $e>8/3$ and $\pi < 22/7$ give

$$
\frac{ep}{8\pi}>\frac{350}{33}>9,
\qquad p\ge100.
\tag{T.38}
$$

The Gaussian achievable rate is therefore strictly greater than
$\log3$. The constants admit elementary checks: the first four
terms of the exponential series sum to $8/3$, and polynomial
division gives

$$
\frac{22}{7}-\pi
=\int_0^1\frac{x^4(1-x)^4}{1+x^2}\,dx>0.
\tag{T.39}
$$

Second, for $p\ge19/25$ any ternary optimizer must have $u < 49/50$.
Put $\delta=1-u$. If $0 < \delta\le1/50$, its input entropy satisfies

$$
\begin{aligned}
H(F)&=h_2(\delta)+\delta\log2\\
&\le\delta\{1+\log(2/\delta)\}\\
&\le\frac{1+\log100}{50}
 < \frac3{25} < \frac18.
\end{aligned}
\tag{T.40}
$$

Here $-(1-\delta)\log(1-\delta)\le\delta$, and the middle
function is increasing on this interval. The bound $\log100 < 5$
follows from $e>8/3$ and $(8/3)^5>100$.

The antipodal achievable rate at $p=19/25$ exceeds $1/8$. In fact
$\sqrt{1+p}>33/25$, so the ratio inside the binary rate of
Part II equation (1.2) exceeds $33/29>17/15$. For $0 < x < 2$, the
exponential series and $n!\ge2^{n-1}$ give

$$
e^x < 1+\frac{x}{1-x/2}.
\tag{T.41}
$$

At $x=1/8$ its right side is $17/15$. Thus $B(19/25)>1/8$,
and monotonicity of $B$ proves this lower bound for all
$p\ge19/25$. Equation (T.40) excludes $u\ge49/50$.

### T.7.3. Stable formulas and exact interval enclosures

The program `reproduction/exclude_reentry.py` uses only Python 3
standard-library arithmetic. Every accepted inequality is computed
with floor/ceiling-rounded integers of denominator $S=10^{32}$.
No floating-point arithmetic selects or accepts a box. Recursive
splits use rational midpoints and cover their parent exactly. An
unresolved box at the depth cap raises an error.

To avoid excessive interval dependency at large outer radii, the
program evaluates equivalent positive formulas. Set
$z=uv=v-p$ and $\ell=\sqrt{(1+v)(1+z)}$. Then

$$
\begin{aligned}
r^2&=4+p+\frac{2p(1+z)}{\ell+1+z},\\
\delta_v&=\frac{(p-2)v+p-1}{v+\ell}=v-\ell,\\
K&=r^2+2r+2-2\ell,\qquad M=(1+r+\ell)^2,\\
W(v)&=\delta_v^2+v(r^2+2r+2)
+2\ell(1+r)+(1+r)^2,\\
2v+K&=2\delta_v+r^2+2r+2.
\end{aligned}
\tag{T.42}
$$

These identities follow from $\ell^2=(1+z)(1+z+p)$. For example,
$\ell-1-z=p(1+z)/(\ell+1+z)$. They do not alter any of the
quantities in (T.9).

Square roots use integer square root. Each logarithmic endpoint is
reduced by an exact power of two to a rational $x\in[1,2]$. For
$r=(x-1)/(x+1)\in[0,1/3]$, the program sums 36 atanh terms through
$r^{71}/71$ and bounds the positive remaining tail by

$$
\frac{2r^{73}}{73(1-r^2)}.
\tag{T.43}
$$

The same calculation bounds $\log2$. The exact integer
power-of-two exponent combines these bounds with the correct sign,
including logarithms below one.

Automatic differentiation encloses the partial derivatives on each
whole box by the chain rule. When a natural interval is inconclusive,
the program uses the mean-value enclosure

$$
H(p,u)\in H(p_c,u_c)
+H_p(\mathcal B)(p-p_c)
+H_u(\mathcal B)(u-u_c),
\qquad (p,u)\in\mathcal B,
\tag{T.44}
$$

where $(p_c,u_c)$ is the rational center and derivative intervals
enclose the entire rectangle $\mathcal B$. The same construction is
used for $g_0$ and $\lambda$. Integrating the gradient along the
segment from the center proves (T.44). No unbounded Taylor remainder
or sampled derivative is substituted for the interval derivative.

### T.7.4. Uniqueness of every stationary ternary point near $p_2$

Running `reproduction/exclude_reentry.py --monotonicity` certifies
$H_u>0$ throughout

$$
\mathcal B_1=[19/25,39/50]\times[0,49/50]
=[0.76,0.78]\times[0,0.98].
\tag{T.45}
$$

The completed cover has 16,429 accepted boxes and maximum depth 17.
The smallest certified lower derivative bound is

$$
H_u\ge\frac{7478514924999759076890990}{10^{32}}>0.
\tag{T.46}
$$

Section T.4 already supplies a root $U(p)$ on this power interval
and proves that $g_0(p,U(p))$ strictly decreases through its unique
zero $p_2$. Positivity of $H_u$ on the entire weight interval now
shows that every ternary stationary point with $u < 0.98$ is this
same root. For $p_2 < p\le0.78$, it violates $g_0\ge0$.
The entropy cutoff excludes all remaining weights.

### T.7.5. The compact exclusion through power 100

Running `reproduction/exclude_reentry.py` certifies that no point of

$$
\mathcal B_2=[39/50,100]\times[0,49/50]
\tag{T.47}
$$

satisfies all three necessary conditions (T.37). The initial power
nodes are $39/50,1,2,4,8,16,32,64,100$. A rectangle is accepted
only after proving, on that entire rectangle, at least one of

$$
H>0,\qquad H < 0,\qquad g_0 < 0,\qquad\lambda\le0.
\tag{T.48}
$$

The final cover has 2,570 accepted rectangles, 2,562 splits and
maximum depth 19. The minimum strict acceptance margin is

$$
\frac{27120279119145470429355091}{10^{32}}>0.
\tag{T.49}
$$

The accepted rectangles comprise 573 mean-value $g_0 < 0$ cases,
1,629 mean-value $H < 0$ cases, 251 natural-interval $g_0 < 0$ cases,
and 117 natural-interval $H < 0$ cases. These are exhaustive exact
rectangle certificates, not sampled point evaluations.

Sections T.7.1--T.7.5 exclude every possible ternary optimizer for
all $p>p_2$. Part II Theorem 1 and Theorem T.1 construct optimizers
with at most three points for every $p\le p_2$, including the
single atom at zero power. This proves Theorem T.3.

## T.8. Reproduction and limitations

The three exact computations can be rerun with the standard Python 3
interpreter:

```bash
python reproduction/verify_second_transition.py
python reproduction/exclude_reentry.py --monotonicity
python reproduction/exclude_reentry.py
```

The first command checks 8,051 boxes in total, split as 7,651 and
400 in Section T.4. Its two strict endpoint signs are (T.20).
The second and third commands certify the covers and bounds
in Sections T.7.4 and T.7.5. Exact endpoints, arithmetic precision,
acceptance counts and failure conditions are specified by the
programs. Runtime measurements are diagnostic only.

The finite computations establish the listed real inequalities;
the dual certificate, symmetry and full-power reductions are the
analytic steps connecting them to channel capacity. The proof is
not a Lean or other proof-assistant verification. No numerical
width for the four-atom neighborhood, third threshold, complete
four-point phase, or exact all-finite-power capacity formula is
claimed. The exclusion of three-point reentry does not assert
monotonicity of optimal support cardinality at every later
transition.

## T.A. A reusable central-atom splitting criterion

The mechanism in Section T.5 extends to an arbitrary finite
symmetric Cauchy constellation. The following conditional result
identifies the hypotheses that turn a stationary constellation
into a global support transition.

**Theorem T.A.1 (central splitting criterion).** Let an analytic
stationary family of symmetric finite inputs, defined near
$p_0>0$, be

$$
\begin{aligned}
F_p&=a_0(p)\delta_0+
\sum_{j=1}^k\frac{a_j(p)}2
(\delta_{-\sqrt{t_j(p)}}+\delta_{\sqrt{t_j(p)}}),\\
\sum_{j=0}^k a_j(p)&=1,
\qquad \sum_{j=1}^k a_j(p)t_j(p)=p.
\end{aligned}
\tag{T.A.1}
$$

Suppose all weights are positive, $0 < t_1 < \cdots < t_k$, and its gap

$$
G_p(t)=I(F_p)+\lambda(p)(t-p)-d_{F_p}(t)
\tag{T.A.2}
$$

satisfies $G_p(0)=G_p(t_j)=G_p'(t_j)=0$. Assume the following at
$p_0$:

1. $\lambda(p_0)>0$, the gap is nonnegative for all $t\ge0$, and
   its only zeros are $0,t_1(p_0),\ldots,t_k(p_0)$.
2. $G_{p_0}'(0)=0$ and $G_{p_0}''(0)>0$.
3. $G_{p_0}''(t_j(p_0))>0$ for each $j$.
4. For $\gamma(p)=G_p'(0)$, one has $\gamma'(p_0) < 0$.

Then $F_p$ is the unique global optimizer immediately to the left
of $p_0$. Immediately to its right, the unique global optimizer
has exactly $2k+2$ atoms: the central mass splits into a symmetric
pair with squared radius $w(p)>0$, while the other weights and
squared radii vary analytically. For some $A,B>0$,

$$
\begin{aligned}
w(p)&=\frac AB(p-p_0)+O((p-p_0)^2),\\
C(p)-I(F_p)&=\frac{A^2}{2B}(p-p_0)^2+O((p-p_0)^3),
\qquad p>p_0.
\end{aligned}
\tag{T.A.3}
$$

Capacity is $C^1$ but not $C^2$ at $p_0$. The conclusion is local
in power and imposes no restriction on more distant transitions.

**Proof.** Use the outer weights $a_1,\ldots,a_k$, the first
$k-1$ outer squared radii and the new inner squared radius $w$ as
coordinates. The remaining weight is $a_0=1-\sum_{j=1}^k a_j$;
solve the moment equation for the last outer radius:

$$
t_k=\frac{p-a_0w-\sum_{j=1}^{k-1}a_jt_j}{a_k}.
\tag{T.A.4}
$$

Positive base weights give a nonsingular coordinate neighborhood.
Let $\theta$ denote the $2k-1$ coordinates other than $w$, and
write the mutual information as $J(p,\theta,w)$. Formula (T.25)
and the uniform rational-density tail bounds of Section T.5.1
show that $J$ is real analytic through $w=0$. More explicitly,
on a small parameter neighborhood the output ratio to the frozen
positive output is uniformly close to one after compactifying
the real line. Its logarithm has a convergent power series
dominated in the entropy integral by a constant times
$(1+\log(1+y^2))/(1+y^2)$. The information density has the
required analytic squared-radius derivatives at zero as well.

Freeze the base output $q_0$ and write $G_0=G_{p_0}$. At fixed
power, the entropy decomposition is

$$
J(p_0,\theta,w)
=C(p_0)-\sum_{j=0}^k a_jG_0(t_j)-D(q\Vert q_0),
\qquad t_0=w.
\tag{T.A.5}
$$

At the base point all the gap values and first derivatives at
these radii vanish. The second variation is therefore

$$
\delta^2J
=-\sum_{j=0}^k a_jG_0''(t_j)(\delta t_j)^2
-\int_{\mathbb R}\frac{(\delta q(y))^2}{q_0(y)}\,dy.
\tag{T.A.6}
$$

The same tail bounds justify differentiation and the integrals.
This form is strictly negative for every nonzero tangent
direction. If a radius moves, the first sum is strictly negative.
If every radius is fixed, a nonzero direction changes weights.
Its output variation cannot vanish: injectivity of Cauchy
convolution on finite signed measures, and the distinct input
support points, make the component densities linearly independent.
Thus the last integral is strictly positive. The full Hessian in
$(\theta,w)$ is negative definite.

The analytic implicit function theorem first solves $J_\theta=0$
as $\theta=\Theta(p,w)$. At $w=0$, local uniqueness makes it agree
with the stated stationary family. For
$j(p,w)=J(p,\Theta(p,w),w)$, the negative Schur complement gives
$j_{ww}(p_0,0) < 0$. Moving the inner squared radius at fixed
weights and total moment gives

$$
j_w(p,0)
=a_0(p)\{d_t(0)-d_t(t_k)\}
=-a_0(p)\gamma(p).
\tag{T.A.7}
$$

The derivatives of $\Theta$ contribute zero because
$J_\theta=0$. Define

$$
A=j_{pw}(p_0,0)=-a_0(p_0)\gamma'(p_0)>0,
\qquad B=-j_{ww}(p_0,0)>0.
\tag{T.A.8}
$$

Solving $j_w=0$ gives an analytic $w(p)$ with $w(p_0)=0$ and
$w'(p_0)=A/B>0$. Immediately to the right, all weights remain
positive and $0 < w(p) < t_1(p) < \cdots < t_k(p)$, giving exactly
$2k+2$ atoms.

Stationarity in the weights equates the cost-adjusted information
densities at every support radius. Stationarity in the radii
equates their derivative to the common multiplier. Thus the new
gap vanishes with zero first derivative at each moving radius;
its multiplier remains positive. On fixed disjoint neighborhoods
of the old radii, positive second gap derivatives persist.
Integration from the new double contacts proves nonnegativity,
including the part of the origin neighborhood lying in $t\ge0$.
The complement in a compact interval has a positive base minimum.
For the tail, a uniformly positive component bounds the output
below by a constant multiple of a fixed Cauchy density. The
information density is at most $\log(1+t/4)+K$, and the positive
multiplier dominates it linearly. These bounds prove the global
certificate on the entire half-line. Part II Proposition 2.3
gives global optimality and uniqueness.

On the old branch immediately to the left, $\gamma(p)>0$. The
gap starts at zero with a positive slope at the origin, and its
positive second derivative persists on a small fixed origin
neighborhood. It is consequently nonnegative there. The other
contact, compact-complement and tail arguments are unchanged,
so this branch is globally optimal on that side.

Finally the reduced Taylor expansion is

$$
j(p,w)-j(p,0)
=A(p-p_0)w-\frac B2w^2
+O((|p-p_0|+|w|)^3).
\tag{T.A.9}
$$

Substituting $w(p)=A(p-p_0)/B+O((p-p_0)^2)$ proves (T.A.3).
The analytic one-sided capacity branches agree to first order
and have second derivatives differing by $A^2/B>0$. $\square$

For Theorem T.2, take $k=1$, $a_0=u$, $a_1=1-u$, $t_1=v$ and
$p_0=p_2$. The quartic certificate verifies the exclusive
contacts, positive multiplier and positive contact curvatures;
the 400 terminal boxes verify $\gamma'(p_2) < 0$. Thus the
general criterion gives the same local four-atom phase and
capacity regularity proved directly in Sections T.5--T.6.
