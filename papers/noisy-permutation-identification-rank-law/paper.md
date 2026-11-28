---
title: "Reliability Boundaries and Sharp Constants for Identification over Noisy Permutation Channels"
date: "28 November 2026"
lang: en
---

## Abstract

Independent symbol noise followed by a random permutation turns a channel output into a histogram. Identification asks whether one specified message was sent and permits overlapping acceptance tests. We characterize reliable identification in this experiment at a finer scale than its logarithmic capacity exponent. For fixed finite alphabets and a common positive lower bound on channel entries, let
\[
\kappa_n(W)=\prod_{j=1}^{\min(a-1,b-1)}(1+\sqrt n\,\sigma_j(P_aW)),
\qquad P_a=I_a-\mathbf1_a\mathbf1_a^\top/a.
\]
Along arbitrary channel sequences, including changing rank, prescribed message counts \(M_n\ge2\) permit both worst identification errors to vanish if and only if \(\log M_n=o(\kappa_n)\) for private randomized encoders, and if and only if \(M_n=o(\kappa_n)\) for deterministic encoders. No rate of error decay is assumed. The stochastic converse follows from a common finite-dimensional approximation of square-root densities of arbitrary heteroscedastic Gaussian mixtures. Its dimension is proportional to the anisotropic location-box volume, with an accuracy dependence that permits a credited tensor-rank bound to resolve every vanishing-error speed. We give an abstract smooth-kernel extension and a necessary-and-sufficient result for a continuous logistic-noise channel.

For binary input and arbitrary fixed finite output, we also obtain a uniformly sharp deterministic-identification count. Its leading coefficient is a conditional-covariance information length divided by an exact two-error Gaussian testing constant. This remains valid as the two channel rows approach equality. For the binary symmetric channel we remove the positive-entry condition: a single fixed-error scale holds at every noise level, while a complete deterministic reliability criterion distinguishes a vanishing expected number of flips from a positive Poisson limit. The stochastic criterion is again a strict subscale law. Gaussian-regime sharp coefficients, a rare-noise Skellam experiment, and an exact finite-blocklength two-message error formula complete the boundary analysis. The earlier fixed-error spectral theorem, critical Gaussian experiment, and exact odd/even scalar frontier are included with their full proofs. We distinguish these foundations from the new converses and sharp extensions, and retain explicit restrictions on higher-dimensional constants and finite-Poisson packing.

### Plain-language summary

The receiver does not need to reconstruct the entire message. It only needs to answer whether a particular message was sent. This permits different messages to have overlapping acceptance regions and makes private randomness useful. After symbol order is lost, each deterministic input is represented by its symbol counts; noise blurs the distinguishable count patterns.

In the spectral model, both alphabet sizes stay fixed and every channel entry has a common positive lower bound. The spectral product combines the sizes of all input directions that remain distinguishable above the noise scale. For fixed positive error budgets whose sum is less than one, the deterministic message count is proportional to this product. When the product tends to infinity, the privately randomized message count grows exponentially in it; a rank-one channel has only one identifiable message. For prescribed counts of at least two messages, requiring both errors to vanish gives the following precise condition: the deterministic message count divided by the product must tend to zero, while for private randomization its logarithm divided by the product must tend to zero. These conditions are both necessary and sufficient, even when the channel changes rank and errors decrease arbitrarily slowly. They concern this common-positive-entry model; the zero-noise boundary is treated separately.

Two further results make the boundary concrete. For binary input, a one-dimensional information length and a Gaussian testing equation give the exact leading deterministic message count. When the noise itself approaches zero, a separate analysis is required: an expected number of flips tending to zero permits all input counts to be used reliably, whereas a positive Poisson limit does not permit a positive fraction of them. The proofs and examples state precisely where these different regimes apply.

## 1. Main contribution, reading guide, and relation to prior work

The loss of output order leaves many input words statistically indistinguishable: only their compositions matter. With deterministic encoding this produces a geometric packing problem. With private randomized encoding each message can mix many compositions, so a converse must control a convex family of output laws. A cover at fixed statistical resolution determines fixed-error orders, but its accuracy cost need not be small enough to rule out a positive normalized rate when errors vanish arbitrarily slowly. This is the reliability question addressed here.

The paper has five parts. Part I develops the uniform spectral fixed-error framework and its original consequences. Part II retains the exact scalar Gaussian frontier and its weak-channel parity transfer. Part III supplies the new arbitrary-error-speed converse and its complete spectral reliability characterization. Part IV proves sharp binary-input constants using the true conditional histogram covariance. Part V resolves the binary symmetric channel across noise levels that the positive-entry framework excludes.

| Result | Assumptions | Conclusion and role |
|---|---|---|
| Theorem 1 | Fixed alphabets; entries at least \(\eta>0\); arbitrary known \(W_n\) | \(M_{\rm det}^*\asymp\kappa_n\), \(1+\log M_{\rm st}^*\asymp\kappa_n\) at fixed positive errors; foundation |
| Theorems G1–G2 | Scalar Gaussian shifts; specified weak rank-one histogram channels | Exact finite-message odd/even diameter and quantitative parity transfer; foundation |
| Theorem S | Arbitrary mixtures of Gaussians; fixed dimension; bounded positive covariance eigenvalues; expanding anisotropic mean box | Pairwise TV tending to one forces \(\log M=o(V_A)\); common-space approximation independent of component count |
| Theorem R | The same full positive-entry class as Theorem 1 | Both reliable identification scales are characterized by necessary and sufficient strict subscale conditions |
| Theorem F2.1 | Binary input; any fixed finite output; fixed entry floor | Uniform bound \(\left|M_{\rm det}^*-T_n/d_*\right|\le A(1+T_n\tau_n)\), including vanishing contrast |
| Theorems B1–B6 | Binary symmetric channel; every crossover probability, allowed to depend on \(n\) | Uniform fixed-error scale, both reliability criteria, Gaussian sharp constant, Skellam boundary, and exact two-message formula |

For an initial reading, the model and Theorem 1 in Part I establish the notation. Theorem R and the proof chain T–H–P–S explain the main converse. Readers interested in an explicit channel formula can then read Theorem F2.1 and Corollary F7.1; readers interested in noise approaching zero can read Theorems B1–B6. Every part includes its proof, rather than deferring essential arguments to another manuscript. Equation labels with G, F, and B refer to the corresponding parts; the original numerical labels belong to Part I.

### Closest prior results and the net advance

Sarkar and Dey [SD25] study identification over fixed positive noisy permutation channels and explicitly discuss rank-sensitive converse gaps. Their subsequent deterministic-encoding and feedback paper [SD26] is relevant; only its official and author abstracts were available for the comparison reported here. No uninspected full-text claim from it is used. Tang–Polyanskiy [TP23], Feng and coauthors [FLLJ25, FLLJ26, FWLLWJ24], and Watanabe [W22] already provide rank, channel-volume, binary-noise and general-converse ingredients. The fixed-channel rank exponent, Fisher geometry, and the subset lift [AD89] are not new principles of this paper. Part I records the precise earlier combination yielding a logarithmic loss, and the direct spectral cover that removes it.

The formally published noiseless permutation-identification work [SDP25] is a close operational comparison. Its stated soft converse imposes a polynomial error-decay restriction, whereas its strong converse addresses a diverging normalized message rate; it also treats multiple blocks and feedback. Removing that error restriction in the finite-output noiseless model alone is already accessible through approximate-rank and private-coin Equality tools [A09, LMW23]. Our new stochastic converse concerns the much smaller noise-dependent effective volume of arbitrary output mixtures, rather than the raw output alphabet or input-type count. We do not claim the multiple-block or feedback results of [SDP25].

Square-root embeddings and geometric identification arguments have precedents, including [CDBW25]. Gaussian-mixture entropy and polynomial approximation also have close predecessors [JPW23, JG26, HM26]. In particular, [HM26] studies one-dimensional, fixed-variance, finitely atomic mixture secant classes and weighted-Hermite bracketing. The comparison is not a claim to have invented square-root smoothing or polynomial approximation. Theorem S requires one common linear approximation space for arbitrary component counts and heteroscedastic covariances, with dimension controlled by the product of all attenuated box widths. Combining its error dependence with almost-orthogonality gives an operational converse that remains valid through rank changes. The heteroscedastic distance-equivalence direction discussed in [JG26] is a different question and is not claimed solved here.

The sharp binary-input theorem uses \(C(p)=(1-p)C_0+pC_1\), the average conditional covariance at a fixed composition. It must not be replaced by the covariance of an independent categorical draw from the average row. The information length in [FLLJ26] occurs in a transmission problem and does not supply the matching overlapping-test identification constant proved here. Part II's exact scalar constant and parity law are retained foundations; Part IV's contribution is their uniformly valid operational first-order extension to fixed contrast and heterogeneous conditional covariance. Part V similarly credits the existing binary noise scale and elementary Poisson approximation, and identifies its new content in the uniform reliability statements and matching Gaussian-regime coefficient.

All novelty statements are relative to the inspected primary sources and their specified versions. An unavailable complete paper is not evidence of nonexistence of a related result. Theorems and proofs below do not depend on such an inference.

## Part I. Uniform spectral framework

### I. 2. Model and principal theorem

Let $\mathcal X=\{1,\ldots,a\}$ and $\mathcal Y=\{1,\ldots,b\}$, with fixed positive integers $a,b$. Fix $\eta>0$ with $b\eta\le1$, and consider
$$
\mathscr W_{a,b,\eta}
=\{W\in\mathbb R^{a\times b}: W_{xy}\ge\eta,\ W\mathbf1_b=\mathbf1_a\}.
$$
Given $x^n$, generate independent outputs through $W$, then apply an independent uniform random permutation. Uniform input permutation before the product channel gives the same experiment, because simultaneous coordinate permutations commute with independent channel uses. The channel is known to the encoder and decoder. It may be different for every blocklength; $a,b,\eta$ stay fixed.

Message $i$ has an arbitrary probability distribution $Q_i$ on $\mathcal X^n$. Let $P_i$ denote its output law. Its detector is any function $T_i:\mathcal Y^n\to[0,1]$. For $M\ge2$ put
$$
\alpha=\max_i\{1-P_iT_i\},\qquad
\beta=\max_{i\ne j}P_iT_j,\qquad
PT=\sum_yP(y)T(y).
\tag{1}
$$
For one message set the false-acceptance error to zero. A deterministic encoder assigns one input word to each message. Write $M_{\mathrm{st}}^*$ and $M_{\mathrm{det}}^*$ for the maximal message counts at the indicated error constraints. All construction lower bounds use deterministic detectors, although stochastic encoders use private randomness. Logarithms are natural.

Set
$$
P_a=I_a-\mathbf1_a\mathbf1_a^\top/a,\quad
B(W)=P_aW,\quad m=\min(a-1,b-1).
$$
Let $\sigma_1(W)\ge\cdots\ge\sigma_m(W)\ge0$ be the singular values of $B(W)$ after removing the identically zero row-sum and column-sum directions and padding with zeros to length $m$. Equivalently these are the singular values of $v\mapsto W^\top v$ from the zero-sum input subspace $E_a$ to the zero-sum output subspace $E_b$. Define $\kappa_n(W)=\prod_{j=1}^m(1+\sqrt n\,\sigma_j(W))$, with empty product one.

**Theorem 1 (uniform spectral identification law).** For every fixed $\alpha,\beta>0$ with $\alpha+\beta\lt 1$, there are constants $c,C>0$, depending only on $a,b,\eta,\alpha,\beta$, such that for every $n\ge1$ and every $W\in\mathscr W_{a,b,\eta}$,
$$
\begin{aligned}
c\kappa_n(W)&\le1+\log M_{\mathrm{st}}^*(n,\alpha,\beta)\le C\kappa_n(W),\\
c\kappa_n(W)&\le M_{\mathrm{det}}^*(n,\alpha,\beta)\le C\kappa_n(W).
\end{aligned}
\tag{2}
$$
The upper constants require only a positive lower bound on $1-\alpha-\beta$. For arbitrary $W_n\in\mathscr W_{a,b,\eta}$ and stochastic-encoder codes,
$$
\frac{\log M_n}{\kappa_n(W_n)}\longrightarrow\infty
\quad\Longrightarrow\quad
\liminf_{n\to\infty}(\alpha_n+\beta_n)\ge1.
\tag{3}
$$
For deterministic encoders the same implication holds with $M_n/\kappa_n(W_n)$. If $W$ has rank one, every code with $\alpha+\beta\lt 1$ has at most one message.

The additive one in (2) is essential near rank one: an indistinguishable channel has $M_{\mathrm{st}}^*=1$, while $\kappa_n=1$. If $\kappa_n(W_n)\to\infty$, (2) is equivalent eventually to $\log M_{\mathrm{st}}^*=\Theta(\kappa_n)$ and $M_{\mathrm{det}}^*=\Theta(\kappa_n)$ with the same uniformity.

For a fixed positive $W$ of rank $r\ge2$, exactly $d=r-1$ singular values are nonzero, and $\kappa_n(W)=\Theta_W(n^{d/2})$. Thus the original target follows: $\log M_{\mathrm{st}}^*=\Theta_{W,\alpha,\beta}(n^{d/2})$, $M_{\mathrm{det}}^*=\Theta_{W,\alpha,\beta}(n^{d/2})$, and the corresponding strong converses hold. These statements give matching orders, not optimal leading constants. Uniformity is over fixed positive-entry margin $\eta$; channels approaching zero entries are excluded from the converse.

### I. 3. Exact reduction to compositions

Let
$$
\mathcal T_{a,n}=\{t\in\mathbb N_0^a:\textstyle\sum_xt_x=n\}.
$$
After a uniform permutation, the output law is constant on every output-type class. Conditional on its histogram, it is uniform over that class; this conditional distribution does not depend on the message. Consequently replacing each detector by its average over the corresponding type class preserves every acceptance probability. Randomized encoders induce arbitrary mixtures over input types, and every such mixture can be implemented by selecting one fixed representative word of each type using private randomness.

Delete the final output count, put $s=b-1$, and view the reduced output as an element of
$$
\mathcal Z_{b,n}=\{z\in\mathbb N_0^s:\textstyle\sum_jz_j\le n\}\subset\mathbb Z^s.
$$
For a fixed input type $t$, its law $K_{n,t}$ is the sum of $t_x$ independent categorical vectors with probabilities $W_{x1},\ldots,W_{xb}$, with the last category represented by zero. Thus
$$
\mathcal K_n=\{K_{n,t}:t\in\mathcal T_{a,n}\},\qquad
\mathcal Q_n=\operatorname{conv}(\mathcal K_n)
\tag{4}
$$
are exactly the output families for deterministic and randomized encoders. This is an exact reduction, not replacement by independent samples from the average output row. In particular, the covariance retains the input composition.

For probability measures on one space, use
$$
d_{\mathrm{TV}}(P,Q)=\tfrac12\|P-Q\|_1
=\sup_{0\le T\le1}|PT-QT|.
\tag{5}
$$
The stochastic supremum equals the event supremum by taking the positive part of $P-Q$. The same equality implies contraction under deterministic maps and Markov kernels. From (1), every distinct pair of identification messages satisfies
$$
d_{\mathrm{TV}}(P_i,P_j)\ge P_iT_i-P_jT_i\ge1-\alpha-\beta.
\tag{6}
$$
Hence a cover of radius strictly smaller than half this separation bounds the number of messages.

**Lemma 2 (the effective dimension).** The affine hull of the channel rows has dimension $d=r-1$. Deleting the last coordinate preserves that dimension, and $\operatorname{rank}(P_aW)=d$.

**Proof.** Fix a row $w_0$. Every row is in the span of $w_0$ and the differences $w_x-w_0$. Each difference has coordinate sum zero, whereas $w_0$ has sum one. The span is therefore a direct sum of a one-dimensional space and the difference space. Projection onto the first $b-1$ coordinates is injective on the zero-sum subspace: its missing coordinate is the negative sum of the others. The centred matrix $P_aW$ has the same row-difference span, so its rank is also $d$. This proves all assertions. $\square$

### I. 4. A uniform approximation that includes boundary compositions

For $b\ge2$, write $p_x=(W_{x1},\ldots,W_{xs})^\top$ and
$$
C_x=\operatorname{diag}(p_x)-p_xp_x^\top,
\quad
\mu_t=\sum_xt_xp_x,
\quad
\Sigma_t=\sum_xt_xC_x,
\quad
V_t=\Sigma_t/n.
\tag{7}
$$
Use the common entry lower bound $W_{xy}\ge\eta>0$. For any $u\in\mathbb R^s$, weighted Cauchy-Schwarz gives
$$
(p_x^\top u)^2\le(1-W_{xb})\sum_{j=1}^sW_{xj}u_j^2,
$$
so
$$
\eta^2\|u\|_2^2\le u^\top C_xu\le\|u\|_2^2.
$$
Summing over all $n$ coordinates yields
$$
\eta^2 I_s\preceq V_t\preceq I_s
\quad\text{for every }t\in\mathcal T_{a,n}.
\tag{8}
$$
No lower bound on a nonzero input-type frequency was used. The assertion includes a type supported on a single input symbol.

Let $R:\mathbb R^s\to\mathbb Z^s$ be coordinatewise rounding to a nearest integer; fix any convention for half-integer ties. Denote its pushforward of a Gaussian by $G_{n,t}=R_\#N(\mu_t,nV_t)$. We use the following established result, with no claim that it is a new theorem of this paper.

**Known input [DDKT16, Theorem 1].** If a generalized multinomial has mean $\mu$, covariance $\Sigma$, and $\sigma^2=\lambda_{\min}(\Sigma)$, its total-variation distance to $R_\#N(\mu,\Sigma)$ is at most $C b^{7/2}\sigma^{-1/10}$, for a universal constant $C$; here there are $b$ categories and $b-1$ retained coordinates.

**Lemma 3 (uniform normal approximation).** There is $B_{b,\eta}\lt \infty$ such that
$$
\sup_{W\in\mathscr W_{a,b,\eta}}\sup_{t\in\mathcal T_{a,n}}d_{\mathrm{TV}}(K_{n,t},G_{n,t})
\le B_{b,\eta}n^{-1/20}=:\tau_n.
\tag{9}
$$

**Proof.** The reduced count is a generalized multinomial and (8) gives $\sigma\ge\eta\sqrt n$. Substitute this bound into the known input. The resulting constant is $Cb^{7/2}\eta^{-1/10}$. $\square$

We compare all measures on $\mathbb Z^s$, extending $K_{n,t}$ by zero. A rounded Gaussian can assign mass to invalid count vectors, which causes no problem. The eventual covering centers will be genuine $K_{n,t}$, so even the final approximating mixtures are valid channel outputs. In particular, we never compare a continuous Gaussian directly with a discrete law in total variation.

If $b=1$, every output is identical and all assertions are immediate. The following Gaussian arguments therefore assume $b\ge2$. When $a=1$, the same identical-output conclusion holds; the constructions below handle this case directly.

### I. 5. A uniform spectral cover of single-composition laws

**Lemma 4 (Gaussian parameter stability).** Fix $c>0$. If $V,V'\succeq cI_s$, $\|V-V'\|_F\le\delta\le c/2$, and $\|\mu-\mu'\|_2\le\delta\sqrt n$, then
$$
d_{\mathrm{TV}}\bigl(N(\mu,nV),N(\mu',nV')\bigr)
\le L_c\delta,
\qquad L_c=\tfrac12\sqrt{c^{-1}+c^{-2}}.
\tag{10}
$$

**Proof.** In the Gaussian relative-entropy formula set $A=V'^{-1/2}(V-V')V'^{-1/2}$. Its eigenvalues $e_j$ have absolute value at most $1/2$, and $\|A\|_F\le\delta/c$. Since $e-\log(1+e)\le e^2$ on $[-1/2,1/2]$, the covariance contribution to twice the relative entropy is at most $\delta^2/c^2$. The mean contribution is at most $\delta^2/c$. Therefore the relative entropy is at most $\delta^2(c^{-1}+c^{-2})/2$. Pinsker's inequality, $d_{\mathrm{TV}}^2\le D/2$, proves (10). These are standard Gaussian and divergence facts; the displayed calculation fixes the constants and the scale. Rounding both Gaussians uses the same map and cannot increase their distance. $\square$

**Lemma 5 (proper spectral cover).** For every $0\lt \rho\le1/4$, there is $A_{a,b,\eta,\rho}\lt \infty$ such that, for every $n\ge1$ and $W\in\mathscr W_{a,b,\eta}$, a subset $\mathcal A_{n,\rho}\subset\mathcal K_n(W)$ satisfies
$$
|\mathcal A_{n,\rho}|\le A_{a,b,\eta,\rho}\kappa_n(W),\qquad
\sup_{K\in\mathcal K_n(W)}\min_{A\in\mathcal A_{n,\rho}}d_{\mathrm{TV}}(K,A)\le\rho.
\tag{11}
$$
Writing $h=(b-1)b/2$, one may more quantitatively use constants depending only on $a,b,\eta$ such that
$$
|\mathcal A_{n,\rho}|\le A\kappa_n(W)\rho^{-(m+h)},
\qquad n\ge B\rho^{-20}.
\tag{12}
$$

**Proof.** Let $\bar w=a^{-1}\sum_x W_{x\cdot}$ and $p=t/n$. The full mean is
$$
\mu_t^{\mathrm{full}}=n\bar w+nB(W)^\top p.
$$
In orthonormal right singular directions of $B$, its centred coordinates are $n\sigma_j u_j^\top p$, of absolute value at most $n\sigma_j$, because $\|p\|_2\le1$. Thus all means lie in an orthogonal box with half-side lengths $n\sigma_j$. For $m\ge1$, divide each coordinate interval into pieces of length at most $\delta\sqrt n/\sqrt m$. A zero-width interval uses one piece. The number of cells is at most
$$
\prod_{j=1}^m\left(2+\frac{2\sqrt m\sqrt n\,\sigma_j}{\delta}\right)
\le (2+2\sqrt m/\delta)^m\kappa_n(W).
$$
Each cell has Euclidean diameter at most $\delta\sqrt n$. Deleting the last output coordinate is a contraction, so the reduced mean diameter obeys the same bound. If $m=0$, one cell suffices. The singular vectors may change arbitrarily with $W$; the count uses only their orthonormality.

Independently, partition the symmetric-matrix region $\eta^2I_s\preceq V\preceq I_s$ into cells of Frobenius diameter at most $\delta$. Quantizing its $h=s(s+1)/2$ upper-triangular entries with off-diagonal weights included requires at most $(2+C_b/\delta)^h$ cells. This count is independent of $n,W$. From each occupied mean/covariance cell choose one actual input type and retain its actual output law. Arbitrary, unattainable Gaussian parameters are never used as the final centres.

Two types in one joint cell satisfy, by Lemmas 3 and 4 and common-rounding contraction,
$$
d_{\mathrm{TV}}(K_{n,t},K_{n,t'})\le2\tau_n+L_{\eta^2}\delta.
\tag{13}
$$
Take $\delta$ to be a sufficiently small fixed multiple of $\rho$ so that $\delta\le\eta^2/2$ and $L_{\eta^2}\delta\le\rho/2$. For $n\ge B\rho^{-20}$, increase $B$ so that $\tau_n\le\rho/4$. This proves (12). All constants are independent of rank and of the positive singular values.

For the finitely many smaller blocklengths $n\lt n_0(a,b,\eta,\rho)$, take every input type. Their number is at most $(n_0+1)^{a-1}$. Since $\kappa_n(W)\ge1$, increasing $A_{a,b,\eta,\rho}$ once proves (11) for every $n$. This is an exact finite-alphabet argument, not an extrapolation of the CLT. $\square$

Only the mean cover contributes growing spectral factors. Covariance still needs its own fixed-resolution cover; equal means do not determine the output law. Its resolution dependence is retained in (12), and the strong converse will keep the resolution fixed.

### I. 6. Covering arbitrary mixtures without a blocklength logarithm

**Lemma 6 (finite-mixture cover).** Let $A_1,\ldots,A_K$ be probability laws. For $0\lt \rho\le1$ their convex hull has a total-variation cover of radius $\rho/2$ containing at most
$$
\binom{L+K-1}{K-1}\le(3e/\rho)^K,
\qquad L=\lceil K/\rho\rceil,
\tag{14}
$$
points, each itself a convex combination of the $A_j$.

**Proof.** For any probability vector $w$, round $Lw_j$ down and distribute the remaining integer units among coordinates with largest fractional parts. The result $k_j$ has nonnegative integer entries summing to $L$, and $|w_j-k_j/L|\le1/L$. Thus $\|w-k/L\|_1\le K/L\le\rho$. Applying a mixture kernel contracts total variation, giving radius $\rho/2$. The number of nonnegative integer vectors with sum $L$ is the first expression in (14). It is bounded by $\binom{L+K}{K}\le[e(L+K)/K]^K$; since $L\le K/\rho+1$ and $K\ge1$, this is at most $(3e/\rho)^K$. $\square$

Apply Lemma 5 to replace every single-composition law by a representative. For an arbitrary mixture, average these choices with its original weights. Convexity of total variation bounds this first replacement error by $\rho$. Then apply Lemma 6 to the $K$ resulting representative weights. We obtain
$$
N_{\mathrm{TV}}(3\rho/2,\mathcal Q_n)
\le(3e/\rho)^{A_{a,b,\eta,\rho}\kappa_n(W)},
\tag{15}
$$
where $N_{\mathrm{TV}}$ denotes the least size of a cover with centers in the indicated family. Counting ordered strings of $L$ representatives would give $K^L$ and introduce an unnecessary $\log K$. The composition count in (14) is what avoids it.

**Proof of the upper bounds in Theorem 1.** Put $\gamma=1-\alpha-\beta>0$ and take $\rho=\gamma/8$. By (6), two stochastic identification output laws cannot use the same center in (15), since their distance would be at most $3\rho\lt \gamma$. Taking logarithms proves $\log M\le C_{a,b,\eta,\gamma}\kappa_n(W)$. As $\kappa_n\ge1$, the additive one in (2) can be absorbed into the constant. For deterministic encoders use (11) directly: two laws assigned to one center have distance at most $2\rho\lt \gamma$, so $M\le A_{a,b,\eta,\rho}\kappa_n(W)$. Notice that these upper bounds require only a bound on $\alpha+\beta$, and allow either error separately to be zero.

For the strong converse, suppose that the error-sum limit inferior were less than one. There would be a fixed $\gamma>0$ and an infinite subsequence with $\alpha_n+\beta_n\le1-\gamma$. The fixed-$\gamma$ bound just proved is uniform over all $W_n$ in the class and would bound the respective normalized message quantity along that subsequence, contradicting its divergence. The precision $\rho$ is held fixed during this argument; no shrinking-resolution constant is discarded.

Finally, a rank-one stochastic matrix has identical rows. Every encoder then induces the same output law. For two messages (1) would force $1-\alpha\le PT_i\le\beta$, a contradiction. This proves the rank-one assertion. $\square$

### I. 7. Matching uniform constructions

#### 7.1. A spectral transmission grid

**Lemma 7 (uniform maximum-error transmission packing).** For every $0\lt \varepsilon\le1$ there is $c_T=c_T(a,b,\varepsilon)>0$ such that every nonnegative row-stochastic $W$, and every $n\ge1$, admits a deterministic transmission code with maximum error at most $\varepsilon$ and at least $c_T\kappa_n(W)$ messages. Positivity is not required for this lower bound.

**Proof.** If $m=0$, use one message, with zero error and $c_T=1$. Otherwise let $p_0=\mathbf1_a/a$. The input simplex contains $p_0+v$ whenever $v\in E_a$ and $\|v\|_2\le1/a$: every coordinate is nonnegative and their sum is one.

Choose orthonormal singular vectors $v_j\in E_a$, $u_j\in E_b$ with $W^\top v_j=\sigma_j u_j$. Zero singular directions can be completed in the corresponding kernels. Define
$$
L=2a+\frac4{\sqrt\varepsilon},\quad
D=a\sqrt m\,L,\quad
J_j=\left\lfloor\frac{\sqrt n\,\sigma_j}{D}\right\rfloor,\quad
\mathcal G=\prod_{j=1}^m\{0,\ldots,J_j\}.
\tag{16}
$$
For $k\in\mathcal G$ put
$$
p(k)=p_0+\sum_{\sigma_j>0}\frac{Lk_j}{\sqrt n\,\sigma_j}\,v_j.
$$
For a zero singular value, $J_j=k_j=0$ and the term is omitted before division. Every retained coefficient lies between zero and $1/(a\sqrt m)$, so the centred vector has norm at most $1/a$ and $p(k)$ belongs to the simplex. Its ideal full histogram mean is
$$
\bar\mu_k=nW^\top p_0+L\sqrt n\sum_{j=1}^m k_j u_j.
$$
Distinct grid points have ideal mean separation at least $L\sqrt n$.

Round $np(k)$ to an integer composition $t(k)$ by flooring each coordinate and adding the remaining units to the largest fractional parts, with a fixed tie rule. The coordinate sum is exactly $n$, all entries are nonnegative, and $\|t(k)-np(k)\|_1\le a$. Since every stochastic row has Euclidean norm at most one, its actual mean satisfies
$$
\|\mu_k-\bar\mu_k\|_2
=\|W^\top(t(k)-np(k))\|_2\le a.
$$
Thus any two actual means are separated by at least
$$
L\sqrt n-2a\ge(L-2a)\sqrt n=4\sqrt{n/\varepsilon}.
$$
This positive separation also proves that no two grid points round to the same type. Select a fixed input word of each type.

Decode the full output histogram $Z$ to the nearest actual mean, with deterministic tie breaking. Conditional on a word,
$$
\mathbb E\|Z-\mathbb EZ\|_2^2
=\sum_{i=1}^n(1-\|W_{x_i\cdot}\|_2^2)\le n.
$$
If there is more than one codeword, a deviation smaller than $2\sqrt{n/\varepsilon}$ guarantees correct decoding. Markov's inequality gives maximum error at most $\varepsilon/4\le\varepsilon$. For one codeword the error is zero. Only the full covariance trace is used; its inevitable singularity in the all-ones direction is harmless.

For $x\ge0$, $D>0$, and $q=\lfloor x/D\rfloor$, the inequality $1+x\le(1+D)(q+1)$ gives
$$
K=\prod_{j=1}^m(1+J_j)
\ge(1+D)^{-m}\kappa_n(W)=c_T\kappa_n(W).
\tag{17}
$$
This exact integer inequality holds also at zero and at the transition where a direction first supports another grid point. It completes the proof for all $n,W$. $\square$

The disjoint decoding cells are deterministic identification tests: both a miss and any wrong-cell acceptance have probability at most the transmission error. Take $\varepsilon=\min(\alpha,\beta)$ to prove the deterministic lower bound in (2).

#### 7.2. Private subset randomization

**Lemma 8 (finite low-intersection subsets).** Let $0\lt \gamma\lt 1$ and $\gamma K\ge32$. Put $\ell=\lfloor\gamma K/16\rfloor$ and $t=\lceil\gamma\ell\rceil$. There exist $N=2^t$ distinct $\ell$-subsets $S_i\subset[K]$ with
$$
\frac{|S_i\cap S_j|}{|S_i|}\lt \gamma\quad(i\ne j),
\qquad \log N\ge\frac{\log2}{32}\gamma^2K.
\tag{18}
$$

**Proof.** Here $\ell\ge\gamma K/32\ge1$ and $1\le t\le\ell$. For independent uniform $\ell$-subsets $S,T$, a prescribed $t$-subset of $S$ lies in $T$ with probability $(\ell)_t/(K)_t\le(\ell/K)^t$. Hence
$$
\Pr\{|S\cap T|\ge t\}
\le\binom{\ell}{t}(\ell/K)^t
\le(e/16)^t\lt 4^{-t}.
\tag{19}
$$
For $N=2^t$ independent subsets, the union bound over unordered pairs is less than $\binom{2^t}{2}4^{-t}\lt 1/2$. A good family therefore exists. An integer smaller than $\lceil\gamma\ell\rceil$ is strictly smaller than $\gamma\ell$; repeated identical subsets would be bad pairs. Finally $\log N=t\log2\ge(\log2)\gamma^2K/32$. The binomial estimate used here is $\binom{\ell}{t}\le(e\ell/t)^t$, from $t!\ge(t/e)^t$. This is a finite form of the classical subset method [AD89], not a new combinatorial principle. $\square$

**Lemma 9 (subset lifting).** A deterministic transmission code with $K$ messages and maximum error at most $\varepsilon$, together with a subset family having intersection fractions at most $\gamma$, gives a private-randomized identification code with errors at most $(\varepsilon,\gamma+\varepsilon)$ and as many messages as subsets.

**Proof.** To send message $i$, privately choose a uniform member of $S_i$ and send that transmission word. Accept $i$ when the transmission decoder's output belongs to $S_i$. Own-message rejection implies a transmission error. Under another message $j$, acceptance either comes from a chosen member in $S_i\cap S_j$, of probability at most $\gamma$, or from incorrect transmission decoding, of probability at most $\varepsilon$. The codebook is fixed; no randomness is shared with the receiver. $\square$

For the stochastic lower bound in (2), take $\varepsilon=\min(\alpha,\beta)/4$, $\gamma=\beta/2$, and $c_I=(\log2)\gamma^2c_T/32$. If the Lemma 7 code has $\gamma K\ge32$, Lemmas 8 and 9 give $\log M\ge c_I\kappa_n$ with the required errors. If $\gamma K\lt 32$, use one message with zero errors. Since $c_T\kappa_n\le K\lt 32/\gamma$, we have $c_I\kappa_n\lt (\log2)\gamma\lt 1=1+\log M$. The same positive constant handles both regimes. This completes Theorem 1, including bounded spectral size.

### I. 8. Vanishing errors and output-family entropy

**Corollary 10 (vanishing-error achievability).** Let $W_n$ be any sequence of nonnegative row-stochastic matrices of fixed shape, and suppose $\kappa_n(W_n)\to\infty$. For every positive sequence $a_n\to0$, there are private-randomized identification codes with deterministic detectors, both errors tending to zero, and eventually
$$
M_n=\left\lceil\exp\{a_n\kappa_n(W_n)\}\right\rceil.
\tag{20}
$$

**Proof.** Lemma 7 permits $c_T(a,b,\varepsilon)\ge C_0\varepsilon^{m/2}$ for $0\lt \varepsilon\le1$, with $C_0=[1+2a^2\sqrt m+4a\sqrt m]^{-m}$ when $m\ge1$. The hypothesis excludes $m=0$. Put $\nu=m/2+2$, $c_0=(\log2)C_0/32$, and, eventually,
$$
\theta_n=\max\{(2a_n/c_0)^{1/\nu},\ \kappa_n^{-1/(2\nu)}\}\lt 1.
$$
Use transmission error $\varepsilon_n=\theta_n$ and subset fraction $\gamma_n=\theta_n$. The finite subset threshold holds eventually, since
$$
\theta_nK_n\ge C_0\theta_n^{m/2+1}\kappa_n
\ge C_0\kappa_n^{1-(\nu-1)/(2\nu)}\longrightarrow\infty.
$$
The resulting errors are at most $(\theta_n,2\theta_n)$, while its initial message count $N_n$ satisfies $\log N_n\ge c_0\theta_n^\nu\kappa_n\ge2a_n\kappa_n$ and $\log N_n\ge c_0\sqrt{\kappa_n}\to\infty$. Restrict to the required number of messages. If $a_n\kappa_n\ge\log2$, then $\lceil e^{a_n\kappa_n}\rceil\le e^{2a_n\kappa_n}\le N_n$; otherwise the required ceiling is two and $N_n\ge2$ eventually. This proves (20). $\square$

For fixed positive rank-$r$ $W$, the stochastic vanishing-error capacity under $\log\log M/\log n$ normalization is $(r-1)/2$, and the deterministic capacity under $\log M/\log n$ is the same. For the lower bound in the stochastic case choose $a_n=1/\log(n+2)$; for the deterministic case use Lemma 7 with a slowly vanishing error, for example $\varepsilon_n=1/\log(n+2)$, whose constant loses only a power of $\log n$. Theorem 1 supplies both upper bounds. Rank one has no nontrivial identification. These capacity exponents are consequences; the fixed-channel exponent is not counted as a separate novelty.

Equation (20) proves sufficiency. Theorem R in Part III proves that the strict subscale condition is also necessary in the uniformly positive class. A full quantitative optimal coefficient/error tradeoff is not determined.

**Corollary 11 (uniform fixed-resolution metric entropy).** For every fixed $0\lt \epsilon\lt 1/2$, with constants depending only on $a,b,\eta,\epsilon$, uniformly for $n\ge1$ and $W\in\mathscr W_{a,b,\eta}$,
$$
N_{\mathrm{TV}}(\epsilon,\mathcal K_n(W))\asymp\kappa_n(W),
\qquad
1+\log N_{\mathrm{TV}}(\epsilon,\mathcal Q_n(W))\asymp\kappa_n(W).
\tag{21}
$$
Cover centres may be required to belong to the respective family.

**Proof.** Lemma 5 and (15), with a sufficiently small fixed $\rho$, give the upper bounds. For the first lower bound choose a transmission error $\delta\lt (1-2\epsilon)/2$. The Lemma 7 output laws have pairwise TV at least $1-2\delta>2\epsilon$, so a radius-$\epsilon$ ball covers at most one. This gives at least $c\kappa_n$ centres. For the convex-hull lower bound choose fixed positive identification errors with sum below $1-2\epsilon$. Equations (6) and (2) give a $2\epsilon$-separated family with $1+\log M\ge c\kappa_n$. Every cover has at least that many centres. This remains valid with centres outside the family. The additive one handles a one-point family. $\square$

### I. 9. The exact threshold for two reliable messages

An order bound with an unspecified multiplicative constant does not decide whether two messages can have vanishing errors when $\kappa_n$ is bounded. A separate overlap estimate is needed.

**Theorem 12 (uniform two-message error floor).** For every finite $K\ge1$, there is $c=c(a,b,\eta,K)>0$ such that every $n\ge1$, every $W\in\mathscr W_{a,b,\eta}$ with $\kappa_n(W)\le K$, and every identification code with at least two messages satisfy $\alpha+\beta\ge c$. Both encoders and detectors may be randomized.

**Proof.** When $a=1$ or $b=1$, all output laws are identical and $\alpha+\beta\ge1$. Otherwise $\sqrt n\,\sigma_1\le K-1$. Since input probability vectors have pairwise Euclidean distance at most $\sqrt2$, any two Gaussian means, after scaling by $n^{-1/2}$, differ by at most $D_K=\sqrt2(K-1)$. Their covariance matrices are between $\eta^2I_s$ and $I_s$.

Let $g,g'$ be the densities of these two scaled Gaussians, with means $u,u'$. On the unit ball about $u$, both densities are at least
$$
(2\pi)^{-s/2}\exp\left\{-\frac{(1+D_K)^2}{2\eta^2}\right\}.
$$
Indeed, the determinant factors are at least one, and the inverse covariance quadratic forms are bounded by $(1+D_K)^2/\eta^2$. If $v_s$ is the unit-ball volume, the common density mass is therefore at least
$$
c_G=v_s(2\pi)^{-s/2}
\exp\left\{-\frac{(1+D_K)^2}{2\eta^2}\right\}>0.
$$
Thus their TV distance is at most $1-c_G$. Common scaling and rounding, followed by the two CLT errors, give $d_{\mathrm{TV}}(K_{n,t},K_{n,t'})\le1-c_G+2\tau_n$. For all $n\ge N(b,\eta,K)$ choose $\tau_n\le c_G/4$. Joint convexity then gives the same bound $1-c_G/2$ for any two mixtures of type laws:
$$
d_{\mathrm{TV}}\left(\sum_t\pi_tK_{n,t},\sum_u\pi'_uK_{n,u}\right)
\le\sum_{t,u}\pi_t\pi'_u\,d_{\mathrm{TV}}(K_{n,t},K_{n,u})
\le1-c_G/2.
$$
Identification separation (6) forces $\alpha+\beta\ge c_G/2$.

For $n\lt N$, every ordered output word has probability at least $\eta^n$ under every encoder, even after permutation and randomization. Any two output laws therefore share mass at least $(b\eta)^n\ge(b\eta)^N$. Hence $c=\min\{c_G/2,(b\eta)^N\}>0$ works for all blocklengths. The bound is intentionally crude; its point is a uniform strictly positive floor. $\square$

**Corollary 13 (nontrivial reliability threshold).** For $W_n\in\mathscr W_{a,b,\eta}$, codes with at least two messages eventually and both errors tending to zero exist if and only if $\kappa_n(W_n)\to\infty$. When they exist, two-message deterministic encoders and detectors suffice.

**Proof.** If $\kappa_n$ fails to tend to infinity, an infinite subsequence satisfies $\kappa_n\le K$ for some finite $K$. Theorem 12 prevents vanishing error along that subsequence.

Conversely, $\kappa_n\le(1+\sqrt n\,\sigma_1)^m$ implies $\sqrt n\,\sigma_1\to\infty$. Since $\|B\|_F\ge\sigma_1$, some centred row has norm at least $\sigma_1/\sqrt a$. Its distance from the average row is no greater than its largest distance from another row. Choose two rows at distance $\Delta_n\ge\sigma_1/\sqrt a$, and encode by repeating their input symbols $n$ times. Their histogram means are $n\Delta_n$ apart. Nearest-mean decoding and the trace bound in Lemma 7 give maximum transmission error at most $4/(n\Delta_n^2)\le4a/(n\sigma_1^2)\to0$. Its two disjoint cells supply the required identification tests. The chosen pair may vary with the known channel. $\square$

The condition is convergence to infinity, not mere unboundedness. A sequence that repeatedly returns to bounded $\kappa_n$ retains a positive-error subsequence.

### I. 10. Spectral phases and the critical experiment

#### 10.1. Unequal singular-value decay

**Proposition 14 (spectral decay law).** Suppose each nonzero spectral sequence has $\sigma_j(W_n)=n^{-\gamma_j+o(1)}$, with $0\le\gamma_j\lt \infty$. Allow an identically zero sequence as $\gamma_j=\infty$. Then
$$
\lim_{n\to\infty}\frac{\log\kappa_n(W_n)}{\log n}
=\chi:=\sum_{j=1}^m(1/2-\gamma_j)_+.
$$
For fixed positive errors with sum below one,
$$
\frac{\log M_{\mathrm{det}}^*}{\log n}\to\chi,\qquad
\frac{\log(1+\log M_{\mathrm{st}}^*)}{\log n}\to\chi.
$$
If $\chi>0$, there are vanishing-error codes attaining exponent $\chi$ in the deterministic $\log M/\log n$ and stochastic $\log\log M/\log n$ normalizations.

**Proof.** For $\sigma_j=n^{-\gamma_j+o(1)}$, the logarithm of $1+\sqrt n\,\sigma_j$ divided by $\log n$ tends to $(1/2-\gamma_j)_+$, including the boundary $\gamma_j=1/2$. Sum the finitely many terms. Taking logarithms of (2) gives the fixed-error statements, since the uniform constants disappear after division by $\log n$. For $\chi>0$, $\kappa_n\to\infty$; use (20) with $a_n=1/\log(n+2)$ and Lemma 7 with $\varepsilon_n=1/\log(n+2)$. Their logarithmic losses are $o(\log n)$. The upper bound remains Theorem 1. $\square$

When $\chi=0$, $\kappa_n$ may still tend to infinity more slowly than every power of $n$. For example, $\sigma_1=(\log n)/\sqrt n$ gives such a possibility. Thus zero exponent does not imply an inability to communicate two messages. Corollary 13 is the sharper qualitative criterion.

For a concrete uniformly positive family, let $a=b=3$ and
$$
W_n=\frac{\mathbf1_3\mathbf1_3^\top}{3}+\tau_{1,n}P_1+\tau_{2,n}P_2,
\quad
P_1=\begin{pmatrix}1/2&-1/2&0\\-1/2&1/2&0\\0&0&0\end{pmatrix},
\quad
P_2=\begin{pmatrix}1/6&1/6&-1/3\\1/6&1/6&-1/3\\-1/3&-1/3&2/3\end{pmatrix}.
$$
The matrices $P_1,P_2$ are orthogonal rank-one projections onto the zero-sum plane. For $0\le\tau_{j,n}\le1/12$, all channel entries are at least $1/4$, and the two centred singular values are the two $\tau$ values in decreasing order. The unordered product is
$$
\kappa_n=(1+\sqrt n\,\tau_{1,n})(1+\sqrt n\,\tau_{2,n}).
$$
Take $\tau_{j,n}=n^{-\gamma_j}/12$. The following exponents are exact consequences, not numerical fits.

| $(\gamma_1,\gamma_2)$ | $\chi$ | Interpretation |
| --- | ---: | --- |
| $(0,0)$ | $1$ | Both directions contribute their full growth. |
| $(0,1/4)$ | $3/4$ | The second direction grows more slowly. |
| $(0,3/4)$ | $1/2$ | Rank remains three for every $n$, but only one direction contributes a growing factor. |
| $(1/2,1/2)$ | $0$ | $\kappa_n$ is bounded; two-message errors have a positive floor. |

#### 10.2. Critical Gaussian experiment and error-region transfer

Suppose $W_n\in\mathscr W_{a,b,\eta}$ satisfies
$$
q_n=a^{-1}\sum_x(W_n)_{x\cdot}\to q,\qquad
B_n=W_n-\mathbf1_aq_n^\top,\qquad
\sqrt n B_n\to A.
$$
Both the row sums and column sums of $A$ are zero. For $b\ge2$, write a prime for deletion of the last output coordinate, set $s=b-1$, and let $C=C(q)=\operatorname{diag}(q')-q'(q')^\top$. Its eigenvalues lie in $[\eta^2,1]$.

For $p\in\Delta_a$, let $t_n(p)$ be the largest-remainder rounding of $np$, with ties broken by input index. This is a measurable map, it satisfies $\|t_n(p)/n-p\|_2\le\sqrt a/n$, and it fixes every already integral composition: $t_n(t/n)=t$. Define the two experiments on the same parameter space:
$$
E_{n,p}=K_{n,t_n(p)},\qquad
G_p=N((A^\top p)',C),\qquad p\in\Delta_a.
$$

**Theorem 15 (critical experiment comparison; credited application).** There are parameter-independent Markov kernels $H_n$ from valid histograms to $\mathbb R^s$, and $J_n$ in the reverse direction, such that
$$
\sup_p d_{\mathrm{TV}}(H_nE_{n,p},G_p)\le e_n,\qquad
\sup_p d_{\mathrm{TV}}(J_nG_p,E_{n,p})\le e_n,\qquad e_n\to0.
$$
Consequently, for each fixed finite message count, identification codes transfer in both directions with each maximal error increasing by at most $e_n$. This holds for private-randomized encoders and separately for deterministic encoders; detectors may be randomized in both cases.

**Proof.** Let $R$ round coordinates to the nearest integer. Let $\pi_n$ fix valid reduced histograms and send every invalid integer vector to the zero vector, which represents all outputs in the last category. Use
$$
H_n(z)=\mathcal L\left(\frac{z+U-nq_n'}{\sqrt n}\right),
\quad U\sim\operatorname{Unif}([-1/2,1/2)^s),
\qquad
J_n(x)=\pi_n(R(nq_n'+\sqrt n\,x)).
$$
Both kernels know $n,q_n$ but not $p$. The use of the actual $q_n$ matters: mere convergence $q_n\to q$ does not allow replacing it in these kernels by $q$, since $\sqrt n(q_n-q)$ need not tend to zero.

Put $p_n=t_n(p)/n$ and $\mu_n(p)=nq_n'+\sqrt n\,m_n(p)$. The normalized mean and covariance of the count are
$$
m_n(p)=((\sqrt nB_n)^\top p_n)',\qquad
V_n(p)=\sum_xp_{n,x}C((W_n)_{x\cdot}).
$$
Uniformly in $p$,
$$
\|m_n(p)-(A^\top p)'\|_2
\le \|\sqrt nB_n-A\|_{\mathrm{op}}+\sqrt a\,\|A\|_{\mathrm{op}}/n=:r_n\to0.
$$
For probability vectors $v,w$, direct expansion gives
$$
\|C(v)-C(w)\|_F\le
\|v'-w'\|_2+(\|v'\|_2+\|w'\|_2)\|v'-w'\|_2
\le3\|v-w\|_2.
$$
Thus $\sup_p\|V_n(p)-C\|_F\le3(\|q_n-q\|_2+\|B_n\|_{\mathrm{op}})=:v_n\to0$. Each $V_n$ remains between $\eta^2I_s$ and $I_s$. Applying Lemma 4 at scale one gives
$$
\delta_n:=\sup_p d_{\mathrm{TV}}(N(m_n(p),V_n(p)),G_p)\to0;
$$
eventually $\delta_n\le L_{\eta^2}\max(r_n,v_n)$. In this critical regime the covariance becomes independent of $p$, unlike the general fixed-channel experiment.

We next justify the jitter. If $f$ is a smooth density with integrable first derivatives, and $\mathcal A_h f$ is its average on each cell of any shifted cubic grid of side $h$, then
$$
\|\mathcal A_h f-f\|_1\le h\sum_{j=1}^s\|\partial_j f\|_1.
$$
Indeed, on an interval $I$ of length $h$, Jensen's inequality and the fundamental theorem of calculus give
$$
\int_I|f-f_I|
\le h^{-1}\int_I\int_I|f(x)-f(y)|\,dy\,dx
\le h\int_I|f'(z)|\,dz.
$$
Sum over intervals. In higher dimension, telescope the successive coordinate-averaging operators, each an $L^1$ contraction, and apply the one-dimensional bound and Fubini. The constant is independent of grid shift. For a Gaussian density with covariance $V\succeq\eta^2I_s$,
$$
\|\partial_j f\|_1
=\sqrt{2/\pi}\sqrt{(V^{-1})_{jj}}
\le\sqrt{2/\pi}/\eta.
$$
At mesh $h=n^{-1/2}$ its cell-average TV error is therefore at most $j_n=s/(\sqrt{2\pi}\eta\sqrt n)$.

Lemma 3 compares $E_{n,p}$ with the rounded Gaussian $R_\#N(\mu_n(p),nV_n(p))$ at TV cost $\tau_n$, uniformly in $p$. Apply $H_n$, extended to all integer vectors for this comparison only. Rounding followed by independent uniform jitter and normalization gives exactly the cell-average density of $N(m_n(p),V_n(p))$ on the shifted grid centred at $(z-nq_n')/\sqrt n$. Consequently the forward error is at most $\tau_n+j_n+\delta_n$.

For the reverse direction, under $N(m_n(p),V_n(p))$ the vector $nq_n'+\sqrt nX$ has exactly the Gaussian mean and covariance used by Lemma 3. Apply rounding and the same fixed $\pi_n$ to both compared laws. As $\pi_n$ fixes every valid count, contraction gives reverse error at most $\delta_n+\tau_n$. This handles invalid Gaussian counts without a parameter-dependent repair. Take $e_n=\min\{1,\tau_n+j_n+\delta_n\}$.

For the coding statement, a Gaussian message encoder is a probability measure $\nu_i$ on $\Delta_a$. Draw $p$ privately, transmit a fixed word of type $t_n(p)$, and replace its Gaussian test $f_i$ by the count test $z\mapsto\int f_i(x)H_n(z,dx)$. Averaging the uniform TV bound over $\nu_i$ changes every acceptance probability by at most $e_n$. No encoder seed is shared with the detector. Conversely, represent any count encoder by masses $\lambda_i(t)$ on types, use the Gaussian encoder $\sum_t\lambda_i(t)\delta_{t/n}$, and replace a count test $g_i$ by $x\mapsto g_i(J_n(x))$. Because $t_n(t/n)=t$, the reverse TV bound applies to every component. Maxima of errors preserve the same additive bound. A point-mass encoder remains a point mass in both directions, proving the deterministic-encoder version.

The claim can be stated without assuming closed error regions: every feasible error pair in either experiment has a pair in the other bounded coordinatewise by it plus $e_n$, capped at one. Thus an infimum of $u\alpha+v\beta$, for fixed $u,v\ge0$, differs by at most $(u+v)e_n$. No optimum-attainment assertion is needed. If $b=1$, both experiments are the same one-point experiment and the comparison is exact. If $a=1$, the preceding proof applies with $A=0$. $\square$

**Corollary 16 (exact two-message critical error).** Let $E_2$ be the infimum of $\alpha+\beta$ over two-message identification codes, and $E_2^{\mathrm{det}}$ its restriction to deterministic encoders. Set
$$
D=\max_{x,y}\sqrt{(a_x-a_y)^\top C^{-1}(a_x-a_y)},
\qquad a_x=(A_{x\cdot})'.
$$
For $b=1$ set $D=0$. In the critical regime of Theorem 15, for both encoding classes,
$$
E_2(\mathcal E_n)\to2\Phi(-D/2),\qquad
E_2^{\mathrm{det}}(\mathcal E_n)\to2\Phi(-D/2).
$$

**Proof.** For $P=N(u,C)$, $Q=N(v,C)$ and $d=\|C^{-1/2}(u-v)\|_2>0$, the normalized midpoint likelihood statistic
$$
S(x)=\frac{(u-v)^\top C^{-1}(x-(u+v)/2)}{d}
$$
is $N(d/2,1)$ under $P$ and $N(-d/2,1)$ under $Q$. The log likelihood ratio is $dS(x)$. The event $S\ge0$ thus attains TV, giving $d_{\mathrm{TV}}(P,Q)=2\Phi(d/2)-1$. The opposite halfspaces have error probability $\Phi(-d/2)$ in each direction. For $d=0$ the two laws agree and the TV formula is still valid.

For any $p,r\in\Delta_a$, the difference between the Gaussian means is $\sum_{x,y}p_xr_y(a_x-a_y)$. The triangle inequality in the $C^{-1}$ norm bounds its length by $D$. Joint TV convexity bounds the distance between arbitrary two encoder mixtures by $2\Phi(D/2)-1$ as well. Separation (6) therefore implies $\alpha+\beta\ge2\Phi(-D/2)$. Choose a vertex pair attaining $D$ and the two complementary midpoint likelihood halfspaces. Their two miss and two false-acceptance probabilities all equal $\Phi(-D/2)$, so equality is attained with deterministic encoders. If $D=0$, all laws coincide and both tests equal to $1/2$ attain error sum one. Theorem 15 transfers the infima with error at most $2e_n$, proving both limits, including the original permutation-channel experiment. $\square$

These two results describe the critical error mechanism using established Gaussian-experiment ideas. They are not counted as independent general approximation innovations. Their nonzero limiting two-message error is consistent with $\kappa_n(W_n)\to\prod_j(1+\sigma_j(A))\lt \infty$.

### I. 11. Covariance and the precise novelty boundary

#### 11.1. Equal means do not imply close output laws

Consider the strictly positive rank-two channel
$$
W=\begin{pmatrix}
1/8&1/4&5/8\\
5/8&1/4&1/8\\
3/8&1/4&3/8
\end{pmatrix}.
\tag{22}
$$
For even $n$, compare types $t=(n/2,n/2,0)$ and $t'=(0,0,n)$. They have identical output means. In the first two count coordinates,
$$
\Sigma_{t'}-\Sigma_t
=n\begin{pmatrix}1/16&0\\0&0\end{pmatrix}.
\tag{23}
$$
For the first output count the two per-symbol variances are respectively $11/64$ and $15/64$. Applying the central limit theorem to the event
$|Z_1-3n/8|\le\sqrt{11n/64}$ gives
$$
\liminf_{\substack{n\to\infty\\2\mid n}}
d_{\mathrm{TV}}(K_{n,t},K_{n,t'})
\ge2\bigl[\Phi(1)-\Phi(\sqrt{11/15})\bigr]>0.
\tag{24}
$$
Here $\Phi$ is the standard normal distribution function. The varying lattice thresholds do not affect the limit because the limiting normal assigns no mass to the two boundary points. This example rules out replacing all compositions with the same mean by one universal output law with error tending to zero. It explains the covariance part of Lemma 5.

The standard-library exact checker gives TV distances $1/8$ at $n=2$, $31/256$ at $n=4$, and approximately $0.09927023495$ at $n=40$. These are diagnostics of the example, not evidence replacing the uniform proof.

#### 11.2. Comparison with the strongest checked general route

For deterministic acceptance regions, Watanabe's one-shot converse [W22, Corollary 1] bounds $\log\log M$ by a minimax information-spectrum quantity plus $\log\log|\mathcal T_{a,n}|$ and fixed-tolerance terms. A fixed-power testing comparison relates the spectrum term to the rank-sensitive testing auxiliary distribution constructed in [FLLJ26, proof of Theorem 2]. That proof controls the testing term by $(d/2)\log n+O(1)$. Because
$$
|\mathcal T_{a,n}|=\binom{n+a-1}{a-1},
$$
this route gives $\log\log M\le(d/2)\log n+\log\log n+O(1)$, or $\log M=O(n^{d/2}\log n)$, when the error sum is bounded away from one. Thus the rank exponent should not be counted twice as a separate breakthrough. The source comparison is limited to the versions and models specified in the references.

Our direct output-law cover gives (2) and (3) at the smaller scale $n^{d/2}$. Its two useful features are that normalized covariance can be covered at a fixed resolution without increasing the blocklength exponent, and that the simplex of representative weights is counted by compositions rather than ordered samples. Equation (21) shows that the resulting cover entropy has the correct order. The uniform extension replaces a fixed power of $n$ by the full attenuated singular product, with constants that survive rank degeneration. Theorem 12 adds an independent positive-overlap obstruction. This fixed-error spectral framework by itself gives no exact leading constant, new CLT, new subset principle, or new general Gaussian-experiment method. Part IV separately establishes a sharp binary-input coefficient.


The earlier channel-volume and binary noise formulas [FLLJ25, FLLJ26, FWLLWJ24] mean that neither volume scaling nor a binary factor proportional to $(1-2p)\sqrt n$ is new by itself. The claims here concern the simultaneous contribution of all singular directions, their saturation below the noise scale, uniform constants over $W_n$, arbitrary private-randomized identification, and matching convex-hull entropy. The fixed-channel information bounds of [HN25, Section 6.2] and its permutation-mixture approximation are also material near neighbours. Section 10.2 is included to describe the critical error mechanism, with its existing approximation precedents explicitly credited.


## Part II. Exact scalar frontier and weak-channel parity transfer

The optimum diameter for an even number of Gaussian identification messages is attained by alternating two distinct spacings. A strict convexity property of the two-neighbor testing frontier gives the exact spacing and its correction to the equal-spacing law. A quantitative comparison transfers this correction to a class of weak discrete permutation channels with a growing number of messages, retaining the distinction between odd and even codes at the first correction to the linear diameter.

### II. Model and result

Message \(i\) selects a mean \(\mu_i\) of \(N(\mu_i,1)\). Its acceptance test is a measurable function into \([0,1]\). The acceptance probability must be at least \(1-\alpha\) at \(\mu_i\) and at most \(\beta\) at every other message mean, where \(\alpha,\beta>0\) and \(\alpha+\beta\lt 1\). Let \(D_M\) be the infimum of the diameters of feasible \(M\)-message mean sets. Denote the standard Gaussian distribution function by \(\Phi\) and put
\[
G(h,x)=\Phi(h-x)+\Phi(h+x)-1,\quad
c=\Phi^{-1}(1-\alpha/2),\quad
s_*=\Phi^{-1}(1-\alpha)-\Phi^{-1}(\beta).
\]
For \(m\in\mathbb R\), define \(h(m)>0\) and \(d(m)>|m|\) by
\[
G(h(m),m)=1-\alpha,\qquad G(h(m),d(m))=\beta .
\tag{G1}
\]
Set \(d_*=d(0)\).

**Theorem G1.** \(D_2=s_*\). For odd \(M\ge3\), \(D_M=(M-1)d_*\). For even \(M=2k\ge4\),
\[
D_M=(M-1)d(m_M)-m_M,\qquad d'(m_M)=\frac1{M-1}.
\tag{G2}
\]
Here \(m_M>0\) is uniquely defined. Up to translation, the optimizing ordered means have consecutive gaps \(d(m_M)-m_M,d(m_M)+m_M,d(m_M)-m_M,\ldots,d(m_M)-m_M\). As \(M\to\infty\) through even integers,
\[
 D_M=(M-1)d_*-\frac{\tanh(c d_*)}{2c(M-1)}+O_{\alpha,\beta}(M^{-3}).
\tag{G3}
\]

### II. Proof

**Two-neighbor reduction.** Put the target at zero and its two neighbors at \(-l,r\), \(l,r>0\). Maximizing target acceptance over tests with the two false-acceptance constraints has an optimizer, by weak-star compactness. The value as a function of the two bounds is concave and nondecreasing on the open unit square. Thus at \((\beta,\beta)\) it has a finite nonnegative supergradient \((u,v)\). The Neyman–Pearson payoff rule maximizing target acceptance minus the weighted false acceptances is
\[
 \boldsymbol1\{u e^{-l y-l^2/2}+v e^{r y-r^2/2}\lt 1\}.
\]
If both multipliers were zero, a maximizer would accept everywhere. If exactly one were positive, a maximizer would be a half-line. The latter would accept more often at the neighboring mean on the side toward which it extends than at zero. Since \(1-\alpha>\beta\), neither case can occur for a feasible pair. With both positive, strict convexity of the sum of exponentials makes the acceptance set a bounded interval with null boundary probability. If its center is \(m\), shrink its width to obtain target acceptance exactly \(1-\alpha\). Its radius is then \(h(m)\). The means with acceptance exceeding \(\beta\) form \((m-d(m),m+d(m))\) and include zero. Hence the pair is feasible exactly when
\[
l\ge d(m)-m,\qquad r\ge d(m)+m
\tag{G4}
\]
for some \(m\). Such an interval also handles every more distant competing mean on either side. End messages use half-lines, which are feasible exactly when their adjacent gap is at least \(s_*\).

**Convexity of the frontier.** Both \(h\) and \(d\) are even analytic functions of \(m\) by (G1). Implicit differentiation gives
\[
 h'(m)=\tanh(h(m)m),\qquad
 d'(m)=\frac{\tanh(h(m)m)}{\tanh(h(m)d(m))}.
\tag{G5}
\]
For \(m>0\), \(0\lt d'\lt 1\), because \(d>m\). The logarithmic derivative of \(d'\) is positive:
\[
\frac{2(h'm+h)}{\sinh(2hm)}-\frac{2(h'd+hd')}{\sinh(2hd)}>0 .
\]
Indeed \(z/\sinh(2hz)\) is strictly decreasing for \(z>0\), and the remaining comparison uses \(d'\lt 1\) and \(d>m\). At zero \(d''(0)=c/\tanh(c d_*)>0\). By evenness this proves strict convexity everywhere. As \(m\to\infty\), the two equations in (G1) give \(h(m)-m\to\Phi^{-1}(1-\alpha)\), \(d(m)-h(m)\to-\Phi^{-1}(\beta)\), and \(d'(m)\to1\). The same formulas with \(-m\) apply at the other end. Thus \(R(m)=d(m)+m\) maps \(\mathbb R\) increasingly onto \((s_*,\infty)\), while \(L(m)=d(m)-m\) maps it decreasingly onto \((s_*,\infty)\). Writing \(\ell=L\circ R^{-1}\), we get a strictly decreasing and strictly convex involution, since its derivative \((d'-1)/(d'+1)\) is strictly increasing. Equation (G4) is equivalent to \(l\ge\ell(r)\) for \(r>s_*\), and every feasible adjacent pair has both gaps \(>s_*\).

**Solving the path of gaps.** The one-sided Neyman–Pearson rule gives \(D_2=s_*\). For odd \(M\), disjointly pair the gaps; (G4) forces each pair's sum to be at least \(2d_*\), and equally spaced means attain the resulting bound. For \(M=2k\), denote the odd gaps by \(a_1,\ldots,a_k\) and the even gaps by \(b_1,\ldots,b_{k-1}\). The inequalities \(a_j,a_{j+1}\ge\ell(b_j)\) hold. Assign weights \((k-j)/(k(k-1))\) and \(j/(k(k-1))\) to the two incidences of \(b_j\). These weights have respective uniform marginals \(1/k\) over odd gaps and \(1/(k-1)\) over even gaps. Summing and applying Jensen yields \(\bar a\ge\ell(\bar b)\). The optimum is therefore at least \(\inf_b[k\ell(b)+(k-1)b]\), and repeated alternating gaps attain it. Equality in strict convexity and in all positively weighted incidence inequalities forces every optimal even gap to be the same and all odd gaps to be its frontier neighbors. Substituting \(b=R(m)\) gives \((M-1)d(m)-m\), whose strictly increasing derivative changes sign exactly once at the \(m_M\) of (G2). End tests are feasible because both gaps exceed \(s_*\). This proves exact attainment and the described gaps.

Finally even analyticity gives \(m_M=1/((M-1)d''(0))+O((M-1)^{-3})\). Inserting this expression in the Taylor expansion of (G2) proves (G3). \(\square\)

### II. Quantitative transfer to weak discrete permutation channels

Fix a finite output alphabet of size \(b\ge 2\). Let \(w\) have strictly positive coordinates, let \(v\ne 0\) have coordinate sum zero, and fix input scores \(u_x\) with distinct minimum and maximum. For block length \(n\) the row distributions are \(w+\delta_n u_xv\), where \(\delta_n>0\) and \(\delta_n\longrightarrow0\). For sufficiently large \(n\) all rows are uniformly positive. The receiver observes the output histogram. Each deterministic codeword is represented by its input composition \(p\). Retain the first \(q=b-1\) coordinates of the histogram, and use tildes for the corresponding coordinates of \(w,v\). Put
\[
 C=\operatorname{diag}(\widetilde w)-\widetilde w\widetilde w^\top,\qquad
 A=(\max_x u_x-\min_x u_x)\sqrt{\widetilde v^\top C^{-1}\widetilde v}.
\]
The matrix \(C\) is positive definite, since the first \(q\) coordinate indicator vector has positive mass also at zero. Parameterize compositions by the scalar normalized mean
\[
 \mu(p)=\sqrt n\,\delta_n \left(\sum_x p_xu_x-\min_x u_x\right)
              \sqrt{\widetilde v^\top C^{-1}\widetilde v}.
\]
Its available range is \([0,L_n]\) with \(L_n=A\sqrt n\,\delta_n\). Using only the minimum and maximum score symbols gives the whole uniform mesh of step \(L_n/n\) on that interval. Write \(D^{\mathrm{hist}}_{M,n}\) for the smallest diameter in this scalar mean coordinate of a feasible \(M\)-message histogram code, with value infinity when infeasible. Define
\[
 \eta_n=n^{-1/2}(\log(n+1))^{q/2}+\delta_n+L_n/n.
\tag{G6}
\]

**Theorem G2.** There is a constant \(C_0\), depending only on the fixed channel data and \(\alpha,\beta\), such that for all sufficiently large \(n\) and every \(M\ge2\),
\[
 D^{\mathrm{hist}}_{M,n}\ge D_M-C_0M\eta_n .
\tag{G7}
\]
If \(L_n\ge D_M+C_0M\eta_n\), there is a feasible code with deterministic interval or half-line histogram tests and
\[
 D^{\mathrm{hist}}_{M,n}\le D_M+C_0M\eta_n .
\tag{G8}
\]
The lower bound permits randomized tests. For even \(M=M_n\longrightarrow\infty\) with \(M_n^2\eta_n\longrightarrow0\), (G7)–(G8) therefore retain the correction in (G3) whenever the stated range condition holds.

For instance, with \(\delta_n=n^{-\theta}\), \(1/3\lt \theta\lt 1/2\), one can take \(M_n\) even of order \(L_n\) and bounded by any fixed fraction smaller than \(L_n/d_*\). Then
\[
 D^{\mathrm{hist}}_{M_n,n}
 = (M_n-1)d_*-\frac{\tanh(c d_*)}{2c(M_n-1)}+o(M_n^{-1}).
\tag{G9}
\]
In that regime the linear term is also valid to \(o(M_n^{-1})\) for odd \(M_n\), with zero correction. A range formulation permits near-capacity experiments. Fix \(0\lt \zeta\lt 1/6\), let \(M_n\asymp n^\zeta\) be even, and tune \(\delta_n\) so
\[
 L_n=(M_n-1)d_*-\frac{\kappa}{M_n-1}
\]
with fixed \(\kappa\). For all large \(n\), an \(M_n\)-message code exists if \(\kappa\lt \tanh(c d_*)/(2c)\), and is impossible if \(\kappa>\tanh(c d_*)/(2c)\). For odd \(M_n\) the corresponding strict threshold is zero. These claims leave equality at the threshold open.

#### A uniform lattice approximation

Under any composition, the retained histogram \(S\) is a sum of independent vectors in \(\{0,e_1,\ldots,e_q\}\) with each of their category probabilities at least a fixed positive constant \(r\). Write \(m=\mathbb ES\) and \(\Sigma=\operatorname{Cov}(S)\). There are uniform positive constants bounding the eigenvalues of \(\Sigma/n\) above and below. Indeed for each summand with probabilities \(w_k'\), the variance of \(z^\top X\) is \(\sum_{i\lt j}w_i'w_j'(z_i-z_j)^2\) with \(z_0=0\), which bounds it below by \(r^2\|z\|^2\).

We first show that the total variation distance to the normal \(N(m,\Sigma)\) rounded to the nearest integer cubes is at most
\[
 C_1 n^{-1/2}(\log(n+1))^{q/2}.
\tag{G10}
\]
For a summand \(X\), on \([-\pi,\pi]^q\) the squared absolute characteristic function is
\[
 1-2\sum_{i\lt j}w_i'w_j'(1-\cos(t_i-t_j))
 \le \exp(-c_1\|t\|^2),\qquad t_0=0.
\]
The terms with \(i=0\) give the bound uniformly. On a fixed sufficiently small ball about zero, the log centered characteristic function is
\(-\tfrac12t^\top\operatorname{Cov}(X)t+O(\|t\|^3)\), by boundedness of the support. Summing the expansions and applying \(|e^z-1|\le |z|e^{|z|}\) bounds the difference between the centered sum's characteristic function and \(e^{-t^\top\Sigma t/2}\) by
\(C n\|t\|^3e^{-c n\|t\|^2}\) on that ball. On the complement in \([-\pi,\pi]^q\) both characteristic functions are exponentially small in \(n\); for the Gaussian the remaining integration domain outside the cube also has an exponentially small integral. Fourier inversion gives
\[
 \sup_{k\in\mathbb Z^q}\left|\mathbb P(S=k)-\varphi_{m,\Sigma}(k)\right|
 \le C n^{-(q+1)/2},
\]
where \(\varphi_{m,\Sigma}\) is the normal density. The integral of the Gaussian over a unit cube about \(k\) differs from its value at \(k\) by the same order, since the supremum norm of its gradient is \(O(n^{-(q+1)/2})\). Sum over \(\|k-m\|_\infty\le A_1\sqrt{n\log(n+1)}\), which has \(O((n\log(n+1))^{q/2})\) points. A coordinatewise Hoeffding bound and the corresponding Gaussian tail bound make the remaining masses \(O(n^{-2})\) for sufficiently large fixed \(A_1\). This proves (G10).

Jittering the integer histogram by an independent unit cube gives a continuous normal approximation with an additional \(O(n^{-1/2})\) error. To see this, jittering the rounded Gaussian makes its density equal to its cube averages. On a cube the integral of its difference from its mean is bounded by a fixed-dimensional constant times the integral of its gradient norm, by applying the one-coordinate fundamental theorem and Fubini successively. The gradient integral over all space is at most \(\sqrt{\operatorname{tr}(\Sigma^{-1})}\), by Cauchy–Schwarz under the Gaussian. Conversely, rounding a \(q\)-dimensional approximate Gaussian and sending any invalid histogram to a fixed permissible point gives a kernel back to the observed space. This extra deterministic map cannot increase the total variation to the histogram law, which already has permissible support.

The histogram mean is \(n\widetilde w+n\delta_n(\sum_xp_x u_x)\widetilde v\), and its covariance is \(n(C+O(\delta_n))\) uniformly over the composition. After centering and whitening by the fixed baseline, the approximate covariance is \(I+O(\delta_n)\). Replacing it by \(I\) costs \(O(\delta_n)\) in total variation by the Gaussian divergence formula and Pinsker's inequality. With identity covariance, extracting the coordinate in direction \(C^{-1/2}\widetilde v\) and shifting the minimum mean to zero gives precisely the scalar experiment with mean \(\mu(p)\). The orthogonal Gaussian noise is independent and may be restored in a reverse kernel. Thus in either direction there are kernels independent of the composition with error at most \(C[n^{-1/2}(\log(n+1))^{q/2}+\delta_n]\).

#### Moving the testing bounds

On a fixed sufficiently small neighborhood of \((\alpha,\beta)\), the Gaussian diameter \(D_M(\alpha',\beta')\) is Lipschitz with constant \(CM\) uniformly in \(M\). For odd \(M\) this follows directly from the implicit root for \(d_*\), and for \(M=2\) from the quantile expression. For even \(M\ge4\), use the minimum of \((M-1)d(m)-m\). Its minimizer has \(d'(m)\le1/3\). By (G5), strict increase of \(d'\) and its limit one, a fixed compact \(m\)-interval contains the minimizers throughout a parameter neighborhood. The partial derivatives of \(d(m)\) in \(\alpha',\beta'\) are bounded on this compact set by the implicit function theorem, since the derivatives in the radius and displaced mean in (G1) are nonzero there. Comparing the objectives at the two minimizers gives the claimed Lipschitz bound.

Compose each histogram test with the kernel from the scalar experiment. This changes each testing error by at most the uniform approximation error. Therefore a feasible histogram code's diameter is at least the Gaussian diameter for both error bounds relaxed by this amount. The Lipschitz estimate proves (G7).

For (G8), first use the Gaussian optimum for both bounds tightened by \(C_2\eta_n\) with a fixed large \(C_2\). Its diameter differs from \(D_M\) by at most \(C M\eta_n\). Translate its smallest mean to zero and round all of its means to the available mesh. For sufficiently large \(n\) the uniform minimum positive gap of these optima, which is at least the nearby two-point \(s_*\), keeps the rounded means distinct. The range margin ensures that the largest rounded point is available. The displacement of each mean is at most \(L_n/n\), and a unit-variance normal changes by at most \(|\Delta\mu|/\sqrt{2\pi}\) in total variation after a mean shift by \(\Delta\mu\). The Gaussian optimum uses interval tests for interior means and half-lines for the ends, so composition with the forward comparison gives a feasible histogram code with the indicated diameter.

For deterministic tests, apply the fixed centering, whitening and scalar projection directly to the histogram without jitter. Using the same intervals and half-lines, this changes the test relative to its jittered version only if the jittered scalar lies within \(C n^{-1/2}\) of a test boundary. Each test has at most two such boundaries. The uniform normal comparison and the bounded normal density give a cost \(O(\eta_n)\), already covered by sufficiently large \(C_2\). This proves (G8) for deterministic decision rules. The estimates are uniform per detector and competing message.

For the displayed power-law regime with \(M_n\) comparable to \(L_n\), the contribution of \(\delta_n\) to \(M_n^2\eta_n\) is \(O(n\delta_n^3)\), and the lattice contribution is \(O(n^{1/2}\delta_n^2(\log(n+1))^{q/2})\), both tending to zero. The mesh term is smaller. This proves (G9). In the tuned regime \(\delta_n\asymp n^{-1/2+\zeta}\), the same comparison applies, with \(M_n\eta_n=o(M_n^{-1})\). A strict margin from the coefficient in (G3) then implies the range condition in (G8) or contradicts (G7), yielding the asserted feasibility threshold.


## Part III. Arbitrary-error-speed reliability through smooth mixtures

### III. 1. Precise statements

Fix an output dimension $s\ge1$ and constants $0\lt c\le C\lt \infty$. A box with half-widths $A_1,\ldots,A_s\ge0$ may be translated and rotated. Let
\[
 V_A=\prod_{j=1}^s(1+A_j),\qquad
 \mathcal G_A=\left\{\int N(\mu,\Sigma)\,d\nu(\mu,\Sigma):
 \mu\text{ in the box},\ cI\preceq\Sigma\preceq CI\right\}.
\]
The mixing law is arbitrary, and the covariance need not be determined by the mean. No upper bound on the number of mixture components is imposed.

**Theorem S (smooth-mixture reliability).** Suppose $V_{A,n}\to\infty$. Let $P_{1,n},\ldots,P_{M_n,n}\in\mathcal G_{A,n}$ satisfy
\[
 \min_{i\ne j}d_{\rm TV}(P_{i,n},P_{j,n})\ge1-\delta_n,
 \qquad \delta_n\to0.
\]
Then $\log M_n=o(V_{A,n})$. The conclusion is uniform over the boxes, their rotations, their aspect ratios, and the mixing distributions.

More quantitatively, fix an integer $r>s/4$. There are constants $t_0>0$ and $K_r\lt \infty$, depending only on $s,c,C,r$, such that, if
\[
 t=\max\{\delta,V_A^{-1}\}\le t_0,
\]
then every such separated family satisfies
\[
 \log M\le K_r\left[
 V_A t^{1-s/(4r)}\bigl(\log(e/t)\bigr)^{s/2+1}
 +\log(V_A+2)\right].                                      \tag{S1}
\]
The bound is not claimed to give the sharp error exponent.

For the uniformly positive noisy permutation channel, use the definition in Part I
\[
 \kappa_n(W)=\prod_{j=1}^{\min(a-1,b-1)}(1+\sqrt n\,\sigma_j(P_aW)).
\]

**Theorem R (complete vanishing-error scale).** Fix positive integers $a,b$ and $\eta>0$, with $b\eta\le1$, and any sequence of $a\times b$ channels $W_n$ whose entries are at least $\eta$. Let $M_n\ge2$ be prescribed integers. There are identification codes with maximal miss and false-acceptance errors both tending to zero if and only if
\[
 \begin{cases}
 \log M_n=o(\kappa_n(W_n)),&\text{private randomized encoders},\\
 M_n=o(\kappa_n(W_n)),&\text{deterministic encoders}.
 \end{cases}                                                \tag{R1}
\]
The converses allow randomized detectors. Both achievability assertions permit deterministic detectors. These conditions already force $\kappa_n\to\infty$, because $M_n\ge2$. They require no prescribed rate at which errors vanish and allow changing rank and arbitrarily small positive singular values.

For fixed rank-$r_0\ge2$ channels, the conditions reduce respectively to $\log M_n=o(n^{(r_0-1)/2})$ and $M_n=o(n^{(r_0-1)/2})$. Fixed positive errors still allow a positive coefficient of these scales. Thus the vanishing-error condition is a strict refinement of the established fixed-error order and of the logarithmic capacity exponent.

### III. 2. A credited finite-dimensional almost-orthogonality bound

**Lemma T.** Let $u_1,\ldots,u_M$ be real unit vectors in dimension $D\ge1$, with $|\langle u_i,u_j\rangle|\le\rho\le1/8$ for $i\ne j$. There is an absolute constant $K$ such that
\[
 \log M\le K\left[D\rho^2\log(2/\rho)+\log(D+2)\right],        \tag{T1}
\]
where the first summand is zero for $\rho=0$.

**Proof.** For $\rho=0$, orthogonality gives $M\le D$. Otherwise put
$k=\max\{1,\lceil4eD\rho^2\rceil\}$. The symmetric tensor vectors $u_i^{\otimes k}$ lie in a space of dimension
\[
 D_k=\binom{D+k-1}{k}\le\left(\frac{e(D+k)}k\right)^k.
\]
Their Gram matrix has trace $M$ and squared Frobenius norm at most $M+M(M-1)\rho^{2k}$. Cauchy--Schwarz on its nonzero eigenvalues gives
\[
 D_k\ge\frac{M}{1+(M-1)\rho^{2k}}.
\]
Since $k\ge4eD\rho^2$ and $\rho\le1/8$,
\[
 D_k\rho^{2k}
 \le\left(\frac{eD\rho^2}k+e\rho^2\right)^k
 \le(1/4+e/64)^k\le1/2.
\]
Rearranging the rank inequality yields $M\le2D_k$. If $D\rho^2\le1$, then $k\le\lceil4e\rceil$ and $\log(2D_k)\le K\log(D+2)$. Otherwise $k\le(4e+1)D\rho^2$, while $\log(e(D+k)/k)\le K\log(2/\rho)$. These two cases prove (T1). $\square$

This is a standard tensor/rank argument for almost orthogonal vectors, related to the perturbed-identity rank bounds of Alon [A09] and their private-coin equality applications [LMW23]. We give its proof for completeness and do not claim a new finite-alphabet converse principle.

For arbitrary probability densities $p_i$, Cauchy--Schwarz gives
\[
 d_{\rm TV}(p_i,p_j)\le
 \sqrt{1-\left(\int\sqrt{p_ip_j}\right)^2}.
\]
Consequently, TV separation at least $1-\delta$ implies the affinity bound
\[
 0\le\langle\sqrt{p_i},\sqrt{p_j}\rangle\le\sqrt{2\delta}.
                                                               \tag{T2}
\]
The point of the next two lemmas is to place these square roots in a common finite-dimensional space whose dimension scales with $V_A$ and whose accuracy cost is mild enough to survive (T1).

### III. 3. Uniform high-order square-root regularity

**Lemma H.** For every integer $r\ge1$, every Gaussian mixture density $p\in\mathcal G_A$, and every unit direction $e$, one has
\[
 \|\partial_e^r\sqrt p\|_{L^2(\mathbb R^s)}\le B_{r,s,c,C},     \tag{H1}
\]
independently of the box, its size, the mixing weights, the number of components, and their means.

**Proof.** Work in coordinates with $e$ the first coordinate. For a Gaussian component $g_{\mu,\Sigma}$, define
$H_j(x;\mu,\Sigma)=\partial_e^j g_{\mu,\Sigma}(x)/g_{\mu,\Sigma}(x)$.
This is a degree-$j$ polynomial in $\Sigma^{-1/2}(x-\mu)$, with coefficients bounded in absolute value by constants depending only on $j$ and $c$. Thus, for every finite $q\ge1$,
\[
 \sup_{\mu,\Sigma}\int g_{\mu,\Sigma}|H_j|^q\le B_{j,q,s,c}.
                                                               \tag{H2}
\]
The derivative may be interchanged with mixing. For a fixed box the means and admissible covariance matrices lie in a compact set, and Gaussian derivatives have an integrable envelope on any required finite derivative order. Equivalently the statements follow first for finite mixtures and then by dominated convergence on compact mixing support. The derivative-to-density ratio is the conditional expectation of $H_j$ under the component posterior at $x$:
\[
 \frac{\partial_e^j p(x)}{p(x)}=\mathbb E[H_j(X;\mu,\Sigma)\mid X=x].
\]
Jensen followed by integration and (H2) proves
\[
 \int p\left|\frac{\partial_e^j p}{p}\right|^q\le B_{j,q,s,c}.
                                                               \tag{H3}
\]
Repeated differentiation of the function $p^{1/2}$ expresses $\partial_e^r\sqrt p$ as $\sqrt p$ times a finite linear combination of monomials
\[
 \prod_{j=1}^r\left(\frac{\partial_e^j p}{p}\right)^{m_j},
 \qquad \sum_{j=1}^r j m_j=r.
\]
Each squared monomial is integrable against $p$. Indeed, with $m=\sum_jm_j\le r$, generalized Holder bounds its integral by a product of moments of order $2m\le2r$ from (H3), raised to the weights $m_j/m$. The number of monomials and their coefficients depend only on $r$. Squaring their finite sum and applying these estimates proves (H1). Rotations preserve the covariance eigenvalue bounds, so the estimate is uniform over all directions. $\square$

### III. 4. One common polynomial approximation space

**Lemma P.** For every $r\ge1$ and every $0\lt u\le1/4$, there is a finite-dimensional linear subspace $\mathcal L_{A,u}\subset L^2(\mathbb R^s)$, independent of the particular mixture $p$, with orthogonal projection $\Pi$ such that
\[
 \sup_{p\in\mathcal G_A}\|\sqrt p-\Pi\sqrt p\|_2^2\le u,
\quad
 D:=\dim\mathcal L_{A,u}
 \le K_r V_A u^{-s/(2r)}\bigl(\log(e/u)\bigr)^{s/2}.            \tag{P1}
\]

**Proof.** Translate and rotate so that the mean box is $\prod_j[-A_j,A_j]$. Enlarge each side by
\[
 R=\sqrt{2C\log(4s/u)}.
\]
For each component, a union bound and the one-dimensional Gaussian exponential-tail bound show that mass outside this enlarged box is at most $2s\exp(-R^2/(2C))\le u/2$. Mixing preserves that bound. This is the squared $L^2$ mass of $\sqrt p$ outside the box.

Choose a cubic grid of side $h\le1$ and take the smallest grid-aligned rectangular box containing the enlarged mean box. In each grid cube use polynomials of degree at most $r-1$ in each coordinate; set all functions to zero outside the rectangle. The space is the direct sum of these finite polynomial spaces and is the same for every $p$.

For clarity, the approximation estimate used here follows directly from Taylor's formula. On an interval of length $h$, Taylor expansion of a smooth $f$ about its midpoint through degree $r-1$, with integral remainder and Cauchy--Schwarz, gives
\[
 \inf_{q\in\mathcal P_{r-1}}\|f-q\|_{L^2(I)}
 \le C_r h^r\|f^{(r)}\|_{L^2(I)}.
\]
The orthogonal polynomial projection has no larger error. In a cube, tensor these one-coordinate projections. They commute and are contractions. Telescoping their product, applying the one-dimensional estimate to sections and then Fubini, bounds the error by $C_{r,s}h^r\sum_j\|\partial_j^r f\|_2$. Summing squares over cubes and using Cauchy--Schwarz over the $s$ directions gives total interior squared error at most $C_{r,s}h^{2r}\sum_j\|\partial_j^r f\|_2^2$. Apply Lemma H and choose $h=\min\{1,(u/(2B))^{1/(2r)}\}$, with $B$ its resulting uniform constant. The interior error is at most $u/2$, and the exterior error adds at most $u/2$.

The number of cubes is at most
\[
 \prod_j\left(2+\frac{2A_j+2R}{h}\right)
 \le K_s h^{-s}(1+R)^s\prod_j(1+A_j).
\]
Each cube contributes exactly $r^s$ dimensions. Substituting the choices of $h$ and $R$ proves (P1). $\square$

The square-root mixture may have arbitrarily many components; no component counting enters (P1). The available derivative order $r$ can be selected after the fixed dimension $s$ is known. The constants depend on $r$, so the assertion does not claim a uniform-in-order analytic estimate.

### III. 5. Proof of Theorem S

Let $f_i=\sqrt{p_i}$, so $\|f_i\|_2=1$, and apply Lemma P. Put
$v_i=\Pi f_i/\|\Pi f_i\|_2$. Orthogonality, rather than a generic triangle bound, gives
\[
 \langle\Pi f_i,\Pi f_j\rangle
 =\langle f_i,f_j\rangle-\langle(I-\Pi)f_i,(I-\Pi)f_j\rangle.
\]
Since both residual norms are at most $\sqrt u$ and each projected norm is at least $\sqrt{1-u}$, (T2) implies
\[
 |\langle v_i,v_j\rangle|
 \le\frac{\sqrt{2\delta}+u}{1-u}=:\rho.                         \tag{S2}
\]
Choose $u=\sqrt t$ with $t=\max\{\delta,V_A^{-1}\}$. For a sufficiently small absolute $t_0$ one has $u\le1/4$ and $\rho\le4\sqrt t\le1/8$. Lemma T and (P1) therefore yield (S1): the dimension is at most
\[
 K_r V_A t^{-s/(4r)}\bigl(\log(e/t)\bigr)^{s/2},
\]
the factor $\rho^2\log(2/\rho)$ is at most a constant times $t\log(e/t)$, and $t\ge V_A^{-1}$ implies $\log(D+2)\le K_r\log(V_A+2)$. The last assertion follows also when the bound on $D$ is not an integer, by enlarging the constant. As $V_A\to\infty$ and $\delta\to0$, we have $t\to0$. Because $r>s/4$, the first term in (S1), divided by $V_A$, tends to zero, and so does the logarithmic remainder. This proves Theorem S. $\square$

An alternative qualitative proof fixes $u$ first, lets $\delta_n\to0$ and $V_{A,n}\to\infty$, and then lets $u\downarrow0$. Its upper ratio is bounded by a constant times $u^{2-s/(2r)}$ times a power of $\log(e/u)$. This order of limits also shows why the constants may depend arbitrarily on the fixed derivative order.

### III. 6. Transfer to the original noisy permutation experiment

Recall the exact input-type reduction in Part I. Write $K_{n,t}$ for the output histogram law under input type $t$, with mean $\mu_t$ and covariance $nV_t$ after the last output count is deleted. Uniform positivity gives $\eta^2I\preceq V_t\preceq I$. The uniform rounded-normal bound in Part I gives
\[
 \sup_t d_{\rm TV}(K_{n,t},R_\#N(\mu_t,nV_t))\le\tau_n,
 \qquad \tau_n\to0,
                                                               \tag{R2}
\]
uniformly over $W_n$. For example, the stated known multinomial CLT gives $\tau_n=O(n^{-1/20})$. The sharper positive-alphabet Fourier bound in Part II is unnecessary here.

If message $i$ mixes types with weights $\pi_i(t)$, form its continuous Gaussian mixture
$G_i=\sum_t\pi_i(t)N(\mu_t,nV_t)$. Equation (R2), convexity, and common rounding imply
\[
 d_{\rm TV}(R_\#G_i,R_\#G_j)
 \ge1-\alpha_n-\beta_n-2\tau_n.
\]
Since rounding contracts TV, the same lower bound holds for the continuous mixtures themselves. Center all means at $n\bar w$ and divide coordinates by $\sqrt n$. Their covariances now lie between $\eta^2I$ and $I$.

To control their mean box precisely, take the SVD of the reduced map $p\mapsto (B(W_n)^\top p)'$. Its singular values $\sigma'_j$ are at most the corresponding $\sigma_j(B(W_n))$, because deleting a coordinate is a contraction. Every probability vector $p$ has Euclidean norm at most one. The normalized means consequently lie in a box with half-widths $A_j=\sqrt n\,\sigma'_j$ in its nonzero singular directions and zero half-widths in the others. Thus
\[
 V_A=\prod_j(1+A_j)\le\kappa_n(W_n).                           \tag{R3}
\]
For convenience we may enlarge this box, padding its nonzero directions with the corresponding full singular half-widths, to obtain volume exactly $\kappa_n(W_n)$. There are enough reduced directions since $\operatorname{rank}B\le b-1$; zero padded widths contribute one. Lemmas H and P are uniform over rotations, so this enlargement is harmless.

If there are at least two messages with vanishing errors, Theorem 12 forces $\kappa_n\to\infty$. Apply Theorem S to the enlarged box with
$\delta_n=\alpha_n+\beta_n+2\tau_n\to0$ to obtain $\log M_n=o(\kappa_n)$. This is the randomized-encoder necessity in (R1). No approximation kernel has been allowed to depend on the message, and no continuous-versus-discrete TV comparison has been made: the intervening Gaussian comparison used the same rounding map for every message.

For every fixed $R_0>0$ there are $\epsilon_{R_0}>0$ and $K_{R_0}\lt \infty$, depending only on the fixed channel class and $R_0$, such that
\[
 \kappa_n\ge K_{R_0},\quad \log M\ge R_0\kappa_n
 \quad\Longrightarrow\quad \alpha+\beta\ge\epsilon_{R_0}.       \tag{R4}
\]
Indeed, choose a small $t_*$ so the nonlogarithmic ratio in (S1) is below $R_0/3$, then a large $K$ so the logarithmic ratio is also below $R_0/3$ and $\tau_n\lt t_*/8$. The latter follows from large $\kappa_n$, because fixed alphabets give $\kappa_n\le C_{a,b}(1+\sqrt n)^m$. Taking $\alpha+\beta\lt t_*/4$ would contradict (S1). This is a positive error floor at every positive spectral rate, not a claim that the error sum tends to one at every positive rate.

### III. 7. Deterministic-encoder necessity and both sufficiencies

For deterministic encoders each approximating law is one Gaussian. Fix $R>0$. Two normalized means a distance at most $R$ apart, with covariances between $\eta^2I$ and $I$, have a common density mass at least a number $b_R>0$ depending only on $R,s,\eta$. For example, integrate the minimum density over a unit ball about one mean, bounding both inverse covariance quadratic forms there by $(R+1)^2/\eta^2$ and both determinants by one. Therefore their TV distance is at most $1-b_R$. After (R2), two such type laws have TV at most $1-b_R+2\tau_n$. Identification with $\alpha_n+\beta_n\to0$ eventually forbids every such pair.

Partition the normalized mean box into cubes of diameter at most $R$. At most one codeword mean lies in each cell. With a dimensional constant $C_m$, the count is at most
\[
 M_n\le\prod_{j=1}^m\left(1+\frac{C_m\sqrt n\,\sigma_j(W_n)}R\right).
                                                               \tag{R5}
\]
Endpoint cells and zero-width directions use the bound $\lceil x\rceil\le1+x$; a zero-width interval uses one cell. Since $\kappa_n\to\infty$ and $m$ is fixed, the largest $\sqrt n\sigma_j$ tends to infinity. For fixed $R\ge C_m$, each factor in (R5) divided by its factor of $\kappa_n$ is at most one, and the largest-direction ratio tends to $C_m/R$. Hence $\limsup M_n/\kappa_n\le C_m/R$. Letting $R\to\infty$ proves deterministic necessity.

For sufficiency, Lemma 7 supplies, for each $0\lt \epsilon\le1$, at least $C_0\epsilon^{m/2}\kappa_n$ deterministic transmission messages with error at most $\epsilon$, where $C_0>0$ depends only on the fixed alphabet sizes. If $M_n=o(\kappa_n)$, choose
$\epsilon_n=(2M_n/(C_0\kappa_n))^{2/m}$ for all sufficiently large $n$ and restrict that transmission code to $M_n$ words. Here $m\ge1$ necessarily, and $\epsilon_n\to0$. The disjoint transmission cells are deterministic identification tests.

If $\log M_n=o(\kappa_n)$, put $a_n=\log M_n/\kappa_n$. The retained arbitrary-subscale private-randomization construction supplies exactly $\lceil\exp(a_n\kappa_n)\rceil=M_n$ messages with both errors tending to zero and deterministic detectors. Its low-intersection subset lemma and integer thresholds are unchanged. This completes Theorem R. $\square$

### III. 8. A non-Gaussian transfer illustrating the method

The method is not restricted to normal components. Let $k_\theta$ be a measurable family of strictly positive smooth densities on $\mathbb R^s$. Suppose, uniformly in $\theta$ and unit directions, that (i) every directional derivative-to-density ratio of fixed order has all fixed finite moments under $k_\theta$, and (ii) $\Pr_{k_\theta}\{\|Z\|_\infty>R\}\le B e^{-bR^\gamma}$ for fixed $B,b,\gamma>0$. Covariance need not be specified. For arbitrary mixtures of translates $k_\theta(x-\mu)$ with locations in the same box, Lemma H holds in the weak-derivative sense. To justify arbitrary mixing without a compact parameter space, first use its posterior-Jensen proof for finite mixtures. The integral defining any mixture can be approximated in $L^1$ by finite convex mixtures: probability densities form a separable subset of $L^1$, so partition the measurable kernel map into countably many sets of small $L^1$ diameter, choose a representative from each nonempty set, and then truncate the countable convex combination, putting its remaining weight on one representative. Their square roots converge in $L^2$ because $\|\sqrt p-\sqrt q\|_2^2\le\|p-q\|_1$. For each fixed derivative order the uniform $L^2$ derivative bound passes to this limit by weak compactness and distributional integration by parts. The polynomial approximation estimate likewise extends to these Sobolev functions by smooth approximation. No exchange of classical differentiation with an uncontrolled parameter integral is assumed. Lemma P uses $R=O((\log(e/u))^{1/\gamma})$ and gives
\[
 D\le K_r V_A u^{-s/(2r)}(\log(e/u))^{s/\gamma}.
\]
Theorem S follows with the logarithmic power $s/\gamma+1$. Derivative orders and constants are fixed before taking limits; the assumptions are not asserted for arbitrary noise distributions.

As a concrete different channel model, let $Z\in\mathbb R^s$ have independent standard logistic coordinates and observe $Y=x+Z$, where $x$ ranges over a known rectangular box of half-widths $A_{j,n}$, with $V_{A,n}\to\infty$. The one-dimensional density is $k(z)=\tfrac14\operatorname{sech}^2(z/2)$. Its derivative-to-density ratios of every fixed order are bounded polynomials in $\tanh(z/2)$: the base ratio is $-\tanh(z/2)$, and differentiation preserves the polynomial form by $\partial_z\tanh(z/2)=(1-\tanh^2(z/2))/2$. Product densities inherit the moment bounds, and the logistic tail is exponential. Thus every private-randomized identification code with vanishing errors has $\log M_n=o(V_{A,n})$.

Conversely, a grid with fixed spacing $L$ has at least $c_L V_{A,n}$ points, with disjoint nearest-grid cells and transmission error bounded by $\Pr\{\|Z\|_\infty\ge L/2\}$, which tends to zero as $L\to\infty$. Choosing $L$ and the classical subset-intersection fraction to grow/decrease sufficiently slowly yields every prescribed $\log M_n=o(V_{A,n})$. More formally, for each integer $j\ge1$ choose a fixed $L_j$ with transmission error at most $1/j$, and a fixed subset fraction $\gamma_j\le1/j$. The finite subset construction gives a positive constant $c_j$ and a threshold $V_j$ such that $\log N\ge c_j V_A$ whenever $V_A\ge V_j$. For any $a_n=\log M_n/V_{A,n}\to0$, select an increasing diagonal index $j(n)\to\infty$ for which $V_{A,n}\ge V_{j(n)}$ and $a_n\le c_{j(n)}/2$. Include the finite-subset threshold in $V_j$ and increase it so the initial number of messages diverges. Restriction to the desired integer count then works exactly as in the proof of Corollary 10.

This supplies a necessary-and-sufficient reliability scale in a continuous non-Gaussian channel, not an additional theorem about permutation-noise approximations. It illustrates the reusable mechanism while keeping the hypotheses and attribution explicit.

### III. 9. Attribution and limitations

The finite-alphabet almost-orthogonality consequence is not assigned novelty: perturbed-identity rank bounds and private-coin equality protocols already imply sublinear log-message growth as their error vanishes. Square-root/Hellinger geometry and polynomial approximations of Gaussian mixtures also have close existing precedents. The argument here must be compared directly with their precise domains, especially one-dimensional fixed-covariance/finitely-atomic local entropy estimates [HM26], as well as [JPW23, JG26]. The substantive mathematical target is a common approximation space with complexity linear in the anisotropic mean-box volume for arbitrary heteroscedastic mixtures, followed by an operational converse that remains uniform through changing spectral rank.

The normal-approximation transfer requires a fixed positive entry floor. Its extension to arbitrary boundary channels is not claimed in Theorem R. Part V analyzes where this assumption can be removed and where the deterministic criterion changes. Fixed-error multi-dimensional optimal leading coefficients are not determined by Part III. The conclusions have the stated analytic hypotheses; no worldwide priority assertion is made.


## Part IV. Sharp constants for binary input and arbitrary finite output

### IV. 1. Definitions

Fix an output alphabet of size \(b\ge2\), a positive number \(\eta\), and errors \(\alpha,\beta>0\) satisfying \(\alpha+\beta\lt 1\). A binary-input channel has two probability rows \(w_0,w_1\), each coordinate at least \(\eta\). The channel is known at both terminals. It may depend on the blocklength.

Write \(q=b-1\), retain the first \(q\) coordinates, and put
\[
u_i=(w_{i1},\ldots,w_{iq})^\top,\qquad
v=u_1-u_0,
\]
\[
C_i=\operatorname{diag}(u_i)-u_i u_i^\top,\qquad
C(p)=(1-p)C_0+pC_1,\quad 0\le p\le1.
\tag{F1.1}
\]
The covariance in (F1.1) is the **average conditional covariance**, not the categorical covariance at the average row. A deterministic input word with \(k=np\) ones produces a reduced histogram \(S\) with
\[
\mathbb E_p S=n(u_0+pv),\qquad
\operatorname{Cov}_p(S)=nC(p).
\tag{F1.2}
\]
Let \(K_{n,p}\) denote this law, where \(p\in\{0,1/n,\ldots,1\}\). The order of the input word is immaterial after output permutation. Two different messages with the same input composition cannot satisfy \(\alpha+\beta\lt 1\).

For \(v\ne0\), define
\[
h(p)=\sqrt{v^\top C(p)^{-1}v},\qquad
\mathcal L(W)=\int_0^1 h(p)\,dp,
\]
\[
s_n(p)=\sqrt n\int_0^p h(t)\,dt,
\qquad T_n(W)=s_n(1)=\sqrt n\,\mathcal L(W).
\tag{F1.3}
\]
For \(v=0\), set \(\mathcal L(W)=T_n(W)=0\).

Let \(\Phi\) be the standard normal distribution function, set
\[
c_\alpha=\Phi^{-1}(1-\alpha/2),
\]
and let \(d_*(\alpha,\beta)>0\) be the unique solution of
\[
\Phi(c_\alpha-d_*)+\Phi(c_\alpha+d_*)-1=\beta.
\tag{F1.4}
\]
Uniqueness follows because the left side is continuous, strictly decreasing for positive \(d\), equals \(1-\alpha>\beta\) at zero, and tends to zero. On a compact sufficiently small neighborhood of the fixed error pair, \(d_*\) is positive and Lipschitz in both arguments by implicit differentiation.

Define
\[
\tau_n=n^{-1/2}\{\log(n+1)\}^{q/2}.
\tag{F1.5}
\]

### IV. 2. Principal result

**Theorem F2.1 (uniform exact first-order identification law).** There is a finite constant \(A=A(b,\eta,\alpha,\beta)\) such that every positive binary-input channel above and every \(n\ge1\) satisfy
\[
\left|M_{\mathrm{det}}^*(n,\alpha,\beta;W)
       -\frac{T_n(W)}{d_*(\alpha,\beta)}\right|
\le A\{1+T_n(W)\tau_n\}.
\tag{F2.1}
\]
The upper bound holds for randomized detectors. The lower bound is attainable by deterministic detectors on the output histogram. The constant is independent of the channel contrast, its direction, and the blocklength.

Consequently, for every sequence \(W_n\) in the same uniformly positive channel class for which \(T_n(W_n)\to\infty\),
\[
\frac{M_{\mathrm{det}}^*(n,\alpha,\beta;W_n)}{T_n(W_n)}
\longrightarrow\frac1{d_*(\alpha,\beta)}.
\tag{F2.2}
\]
In particular, for every fixed channel with distinct rows,
\[
M_{\mathrm{det}}^*(n,\alpha,\beta;W)
=\frac{\mathcal L(W)}{d_*(\alpha,\beta)}\sqrt n
 +O_{b,\eta,\alpha,\beta}(1+\{\log(n+1)\}^{q/2}).
\tag{F2.3}
\]
The remainder in (F2.1), rather than only the coarser version in (F2.3), is what proves (F2.2) when the contrast vanishes arbitrarily slowly or quickly subject to \(T_n\to\infty\).

If the rows coincide, all output laws coincide and \(M_{\mathrm{det}}^*=1\). Thus the zero-contrast case is included in (F2.1), but not in the ratio statement (F2.2).

Theorem F2.1 is a sharp count-level result, not merely a statement about the coefficient of \(\log n\) in \(\log M\). The testing constant depends jointly on the two identification errors through (F1.4), and the channel constant retains the composition-dependent conditional covariance.

### IV. 3. Uniform local estimates

All unspecified constants in this section depend only on \(b,\eta\), or additionally on an explicitly fixed bounded local-signal radius.

**Lemma F3.1 (covariance and metric regularity).** For all \(p\in[0,1]\),
\[
\eta^2 I_q\preceq C(p)\preceq I_q.
\tag{F3.1}
\]
For \(v\ne0\),
\[
\|v\|\le h(p)\le\eta^{-1}\|v\|,
\quad
\|C_1-C_0\|\le A_0\|v\|,
\quad
\left|\frac{h'(p)}{h(p)}\right|\le A_0\|v\|.
\tag{F3.2}
\]
In particular \(\mathcal L(W)\asymp_{\eta}\|v\|\).

**Proof.** The covariance bound is the same one established for the conditional categorical covariances in Part I. For completeness, with \(u\) a retained probability row and \(z\in\mathbb R^q\),
\[
(u^\top z)^2\le(1-w_b)\sum_j u_j z_j^2,
\]
so \(z^\top C_i z\ge w_b\sum_j u_j z_j^2\ge\eta^2\|z\|^2\). The upper bound follows from \(z^\top C_i z\le\sum_j u_jz_j^2\le\|z\|^2\). Convexity gives (F3.1).

Also
\[
C_1-C_0=\operatorname{diag}(v)-u_0v^\top-vu_0^\top-vv^\top.
\tag{F3.3}
\]
Since \(\|u_0\|\le1\) and \(\|v\|\) is uniformly bounded, (F3.3) implies the middle assertion of (F3.2). Differentiating \(h^2=v^\top C^{-1}v\) gives
\[
2hh'=-v^\top C^{-1}(C_1-C_0)C^{-1}v.
\]
The lower and upper spectral bounds in (F3.1) give the other assertions. The factor \(\|v\|\) in the logarithmic derivative is essential: it prevents a loss of uniformity near identical rows. \(\square\)

**Lemma F3.2 (uniform histogram normal approximation).** If \(R\) rounds each coordinate to a nearest integer, then
\[
\sup_{W,p}d_{\mathrm{TV}}\bigl(K_{n,p},
 R_\#N(n(u_0+pv),nC(p))\bigr)\le A_1\tau_n.
\tag{F3.4}
\]
The supremum runs over all channels in the class and all input compositions. It includes boundary compositions.

**Proof.** This is the quantitative local Fourier estimate already used in Part II, now applied to the whole uniformly positive binary-input class. Here are the details needed for its uniformity. Each summand takes values in \(\{0,e_1,\ldots,e_q\}\) and puts mass at least \(\eta\) on every point. For \(t\in[-\pi,\pi]^q\), with \(t_0=0\), its characteristic function obeys
\[
|\varphi(t)|^2
=1-2\sum_{i\lt j}r_i r_j\{1-\cos(t_i-t_j)\}
\le\exp(-a\|t\|^2),
\tag{F3.5}
\]
using only the terms with \(i=0\), the lower bound on the probabilities, and \(1-\cos x\ge2x^2/\pi^2\) on \([-\pi,\pi]\). On a fixed small neighborhood of zero the centered logarithm has the uniform expansion
\[
\log\varphi_{X-\mathbb EX}(t)
=-\tfrac12t^\top\operatorname{Cov}(X)t+O(\|t\|^3).
\]
After summing, the difference from the characteristic function of the Gaussian with the exact mean and covariance is at most
\(A n\|t\|^3e^{-a'n\|t\|^2}\) on a sufficiently small fixed ball. To see the Gaussian damping, choose the ball so the cubic error in the exponent is at most a fixed fraction of the quadratic lower bound from (F3.1), and use \(|e^z-1|\le|z|e^{|z|}\). On its complement in the integration cube, (F3.5) gives exponentially small terms; the Gaussian Fourier integral outside the cube is also exponentially small. Fourier inversion therefore yields the uniform pointwise estimate
\[
\sup_{z\in\mathbb Z^q}
|K_{n,p}(z)-\phi_{m,nC(p)}(z)|
\le A n^{-(q+1)/2}.
\]
The integral of the Gaussian density over the unit cube centered at \(z\) differs from its value at \(z\) by the same order, by its uniform gradient bound. Sum these estimates over the cube \(\|z-m\|_\infty\le B\sqrt{n\log(n+1)}\). It contains \(O(n^{q/2}\log(n+1)^{q/2})\) points. Coordinatewise Hoeffding bounds and Gaussian tails bound the two remaining masses by \(O(n^{-2})\), for fixed sufficiently large \(B\). This proves (F3.4). Constants depend only on \(q,\eta\). \(\square\)

**Lemma F3.3 (bounded intrinsic neighborhoods).** Fix \(H\lt \infty\). For \(v\ne0\), write
\[
t_{p,r}=\sqrt n\,h(p)(r-p),\qquad
x_{p,r}=s_n(r)-s_n(p).
\tag{F3.6}
\]
If either \(|x_{p,r}|\le H\) or \(|t_{p,r}|\le H\), then
\[
\|C(r)-C(p)\|\le A_H n^{-1/2},
\qquad |x_{p,r}-t_{p,r}|\le A_H n^{-1/2}.
\tag{F3.7}
\]
These estimates are uniform even if \(v\) tends to zero with \(n\).

**Proof.** By (F3.2), both kinds of bounded local signal imply
\(\|v\||r-p|\le A_H n^{-1/2}\). Since \(C(r)-C(p)=(r-p)(C_1-C_0)\), this proves the first claim. The logarithmic derivative estimate in (F3.2) gives
\[
\sup_{u\text{ between }p,r}\left|\frac{h(u)}{h(p)}-1\right|
\le A\|v\||r-p|\le A_H n^{-1/2},
\]
where the exponential bound from integrating \(|(\log h)'|\) was used; the exponent is uniformly bounded. Inserting this into the integral defining \(x_{p,r}\) proves the second claim. \(\square\)

**Lemma F3.4 (local scalar comparison, including arbitrary tests).** In the situation of Lemma F3.3, an arbitrary histogram test can be transferred to a test in the scalar experiment \(N(t,1)\), so that at \(p\) and at any of a fixed finite number of such neighboring compositions \(r\), every acceptance probability changes by at most
\[
A_H(\tau_n+n^{-1/2}).
\tag{F3.8}
\]
The scalar means are \(0\) and \(t_{p,r}\). The same transfer map works for all these compositions.

**Proof.** Fix the central \(p\). Whiten by \(C(p)^{-1/2}\), and let
\(e_p=C(p)^{-1/2}v/h(p)\), a unit vector. Given a scalar observation \(z\), generate an independent standard Gaussian in \(e_p^\perp\), form \(ze_p+Z_\perp\), undo whitening and scaling, add the central mean \(n(u_0+pv)\), and round. For scalar mean \(t_{p,r}\), the generated Gaussian before rounding has precisely the neighboring mean \(n(u_0+rv)\) and covariance \(nC(p)\). The Gaussian KL formula, (F3.1), and (F3.7) bound its TV distance to the Gaussian with covariance \(nC(r)\) by \(A_Hn^{-1/2}\). Combine with (F3.4) and contraction under rounding. Extend the histogram test by any values in \([0,1]\) on invalid count vectors. Applying the test after the described kernel gives (F3.8). The kernel depends on the target \(p\), as a detector may, but not on which composition generated the observation. \(\square\)

### IV. 4. The scalar two-neighbor obstruction

**Lemma F4.1.** Let a measurable \(f:\mathbb R\to[0,1]\) satisfy
\[
\mathbb E_{N(0,1)}f\ge1-a,
\quad \mathbb E_{N(-l,1)}f\le b,
\quad \mathbb E_{N(r,1)}f\le b,
\]
where \(l,r>0\), \(a,b>0\), and \(a+b\lt 1\). Then
\[
l+r\ge2d_*(a,b).
\tag{F4.1}
\]

**Proof.** This is the three-message case of the previously proved scalar theorem; it has the following short proof requiring no even-message optimization. Maximize central acceptance over tests satisfying the two side constraints. Weak-star compactness gives a maximizer. Slater feasibility holds, since the zero test strictly satisfies both side constraints. Equivalently, the optimum as a function of the positive side bounds is a finite concave function on the open square and has a nonnegative supporting supergradient there. Hence nonnegative multipliers \(u,v\) give a Neyman–Pearson optimizer of the form
\[
1\{u e^{-ly-l^2/2}+v e^{ry-r^2/2}\lt 1\}.
\]
Neither both multipliers nor just one can vanish: the resulting test would respectively be the whole line or a half-line whose acceptance at the ignored neighbor is greater than its central acceptance, contradicting \(1-a>b\). With both multipliers positive, the strict convexity of the exponential sum makes the acceptance set a bounded interval, with null-probability boundary. Shrink that interval until central acceptance is exactly \(1-a\).

Write it as \([m-h,m+h]\), and let
\(G(h,x)=\Phi(h-x)+\Phi(h+x)-1\). Then \(G(h,m)=1-a\), so \(h\ge c_a\): for fixed \(h\), \(G(h,x)\) is maximal at \(x=0\). Let \(d>0\) satisfy \(G(h,d)=b\). Increasing \(h\) increases this root, giving \(d\ge d_*(a,b)\). The set of means accepted with probability above \(b\) is \((m-d,m+d)\), and it contains zero. Thus the two competing means must lie on opposite exterior sides: \(-l\le m-d\) and \(r\ge m+d\). Their separation is at least \(2d\ge2d_*(a,b)\). \(\square\)

### IV. 5. Converse for Theorem F2.1

Let \(p_1\lt \cdots\lt p_M\) be the distinct types of a feasible deterministic-encoder code. The tests may be randomized. Put \(x_i=s_n(p_i)\), so the \(x_i\) are ordered in \([0,T_n]\).

We claim that for every interior index \(i\), for all sufficiently large \(n\),
\[
x_{i+1}-x_{i-1}\ge2d_*(\alpha,\beta)-A_2\tau_n.
\tag{F5.1}
\]
If the left side is at least \(2d_*+1\), there is nothing to prove. Otherwise both adjacent compositions are within a fixed bounded intrinsic neighborhood of \(p_i\). Lemma F3.4 transfers its original detector to a scalar test with central acceptance at least \(1-\alpha-e_n\) and the two side acceptances at most \(\beta+e_n\), where \(e_n\le A\tau_n\); here \(n^{-1/2}\le C\tau_n\). For large \(n\), the relaxed error pair remains in a fixed compact neighborhood with sum below one. Lemma F4.1 gives
\[
t_{p_i,p_{i+1}}-t_{p_i,p_{i-1}}
\ge2d_*(\alpha+e_n,\beta+e_n).
\]
Use Lemma F3.3 and local Lipschitz continuity of \(d_*\) to obtain (F5.1).

Apply (F5.1) at indices \(2,4,\ldots\). The paired intrinsic gaps are disjoint. If \(M\) is odd, every gap belongs to one pair; if \(M\) is even, one gap remains unused. In either case
\[
T_n\ge(M-2)\{d_*(\alpha,\beta)-A_3\tau_n\}.
\tag{F5.2}
\]
Choose \(n\) large enough that the braces exceed \(d_*/2\). Expansion of the reciprocal yields
\[
M\le \frac{T_n}{d_*}+A_4(1+T_n\tau_n).
\tag{F5.3}
\]
If \(M\le2\), the same bound follows by enlarging \(A_4\). If \(v=0\), there is only one message. For the finitely many smaller \(n\), use \(M\le n+1\), the exact number of binary input types, and enlarge the constant once. This proves the claimed uniform upper bound.

The key point is that the converse transfers only a target detector and its two immediate neighbors. It therefore has no loss proportional to the total number of tests and no union bound over messages.

### IV. 6. Deterministic achievability

Fix a large constant \(B\) to be specified below. Let \(e_n=A_5\tau_n\), with \(A_5\) sufficiently large. For all sufficiently large \(n\), define tightened errors
\[
\alpha_n'=\alpha-e_n>0,\qquad
\beta_n'=\beta-e_n>0,
\]
and put
\[
d_n=d_*(\alpha_n',\beta_n')+A_6n^{-1/2}.
\tag{F6.1}
\]
Choose ideal compositions \(\widetilde p_j\in[0,1]\) by
\[
s_n(\widetilde p_j)=jd_n,
\qquad 0\le j\le\lfloor T_n/d_n\rfloor.
\tag{F6.2}
\]
Round each composition to a nearest available type \(p_j=k_j/n\). By (F3.2), its intrinsic displacement is at most \(A\|v\|/\sqrt n\le A/\sqrt n\). Thus distinct rounded points have intrinsic spacing at least
\(d_*(\alpha_n',\beta_n')+(A_6-A_7)n^{-1/2}\); for large \(n\) this is positive, so their input types remain distinct.

At target \(p_i\), use the deterministic statistic and test
\[
Z_i(S)=\frac{v^\top C(p_i)^{-1}\{S-n(u_0+p_i v)\}}
               {\sqrt n\,h(p_i)},
\qquad
\mathcal A_i=\{|Z_i(S)|\le c_{\alpha_n'}\}.
\tag{F6.3}
\]
Under a Gaussian with the correct mean and covariance at \(p_j\), this statistic has normal distribution with mean and variance
\[
t_{ij}=\sqrt n\,h(p_i)(p_j-p_i),
\qquad
r_{ij}^2=
\frac{v^\top C(p_i)^{-1}C(p_j)C(p_i)^{-1}v}{h(p_i)^2}.
\tag{F6.4}
\]
The variances are bounded above and below uniformly by positive constants from (F3.1).

The TV approximation (F3.4) transfers the Gaussian slab probability to the actual deterministic histogram test with error \(O(\tau_n+n^{-1/2})\). Here rounding a Gaussian changes \(Z_i\) by at most \(A/\sqrt n\), uniformly in \(v\ne0\), because
\(\|C(p_i)^{-1}v/h(p_i)\|\le A\). A one-dimensional normal with variance bounded below has uniformly bounded density; the mass of the two boundary neighborhoods is therefore \(O(n^{-1/2})\). This directly proves the assertion without adding randomized jitter to the detector.

At the target, \(t_{ii}=0\) and \(r_{ii}=1\), so its rejection probability is at most \(\alpha_n'+A\tau_n\le\alpha\) after choosing \(A_5\) large enough.

For a competitor with \(|t_{ij}|\le B\), Lemma F3.3 gives
\[
r_{ij}^2=1+O_B(n^{-1/2}),
\quad
|t_{ij}|\ge |s_n(p_j)-s_n(p_i)|-A_Bn^{-1/2}.
\]
Choose \(A_6\) above all the fixed mesh and local-coordinate constants. Then the latter separation is at least \(d_*(\alpha_n',\beta_n')\), up to a controlled \(O(n^{-1/2})\) perturbation that is absorbable in the error slack. With unit variance the interval acceptance is a decreasing function of the positive absolute mean and is at most \(\beta_n'\) at that separation. Replacing the variance by \(r_{ij}^2\) and then the Gaussian by the histogram adds \(O_B(\tau_n)\). Increasing \(A_5\), and if necessary adding a fixed multiple of \(n^{-1/2}\) in (F6.1), makes the resulting acceptance at most \(\beta\).

For \(|t_{ij}|>B\), the variance upper bound in (F6.4), together with the bounded radii \(c_{\alpha_n'}\), implies that the Gaussian interval acceptance tends to zero uniformly as \(B\to\infty\). Choose \(B\) once so this acceptance is at most \(\beta/2\). For all sufficiently large \(n\), the histogram approximation adds at most \(\beta/2\). This handles every far competitor. All constants are fixed before taking \(n\) large.

We have obtained a feasible code with
\[
M\ge\lfloor T_n/d_n\rfloor+1
\ge\frac{T_n}{d_*}-A_8(1+T_n\tau_n),
\tag{F6.5}
\]
where the last inequality uses the error-pair Lipschitz property and (F6.1). If the grid contains only one point, that single-message code is always feasible and the same inequality remains valid after enlarging the constant. Finitely many smaller blocklengths are handled as in the converse. This completes the proof of Theorem F2.1.

### IV. 7. Binary-output formula and useful consequences

**Corollary F7.1 (explicit binary-output length).** For a binary-output channel with success probabilities \(a\ne b\), both in a fixed interval \([\eta,1-\eta]\),
\[
\mathcal L(W)
=\frac{2|b-a|}{\sqrt{a(1-a)}+\sqrt{b(1-b)}}.
\tag{F7.1}
\]
Consequently
\[
M_{\mathrm{det}}^*(n,\alpha,\beta;W)
=\frac{2|b-a|\sqrt n}
 {d_*(\alpha,\beta)\{\sqrt{a(1-a)}+\sqrt{b(1-b)}\}}
 +O(1+\mathcal L(W)\sqrt{\log(n+1)}).
\tag{F7.2}
\]
The bound is uniform in \(a,b\) on the indicated compact positive class. For a binary symmetric channel with crossover \(\varepsilon\in[\eta,1/2)\),
\[
\mathcal L(W)=\frac{1-2\varepsilon}{\sqrt{\varepsilon(1-\varepsilon)}}.
\tag{F7.3}
\]

**Proof.** In one retained coordinate, \(C(p)=(1-p)a(1-a)+pb(1-b)\) and \(h(p)=|b-a|/\sqrt{C(p)}\). Direct integration gives
\(\int_0^1((1-p)A+pB)^{-1/2}dp=2/(\sqrt A+\sqrt B)\), including \(A=B\) by continuity. Substitute into Theorem F2.1. \(\square\)

**Corollary F7.2 (exact error-versus-density boundary).** Suppose \(T_n(W_n)\to\infty\), and let target deterministic message counts obey \(M_n/T_n(W_n)\to\rho\in(0,\infty)\). For any fixed positive \((\alpha,\beta)\) with sum below one:

* if \(\rho\lt 1/d_*(\alpha,\beta)\), feasible codes exist for all sufficiently large \(n\);
* if \(\rho>1/d_*(\alpha,\beta)\), no feasible codes exist for all sufficiently large \(n\).

This is a strict-side boundary. It deliberately makes no universal finite-size feasibility claim at exact equality \(\rho=1/d_*\), where integer and remainder effects matter.

**Corollary F7.3 (deterministic vanishing-error criterion at the sharp scale).** For the same uniformly positive binary-input class and a sequence \(T_n\to\infty\), there exist deterministic-encoder codes with \(M_n\ge2\), prescribed message counts \(M_n\), and both errors tending to zero if
\[
M_n=o(T_n).
\tag{F7.4}
\]
Conversely, every deterministic-encoder code sequence with both errors tending to zero satisfies \(M_n=o(T_n)\), provided \(M_n\to\infty\).

**Proof of sufficiency.** For each fixed small error pair \((a_j,b_j)\) tending to zero, Theorem F2.1 gives \(M^*_{\rm det}/T_n\to1/d_*(a_j,b_j)>0\). Because \(M_n/T_n\to0\), a diagonal choice of increasing blocklength thresholds makes the prescribed \(M_n\) feasible with \((a_j,b_j)\), and with \(j\to\infty\). This uses only the fixed-error theorem and does not silently claim uniformity in vanishing errors.

**Proof of necessity.** Fix \(0\lt a,b\) with \(a+b\lt 1\). Eventually the vanishing-error code satisfies this pair, so Theorem F2.1 implies
\(\limsup M_n/T_n\le1/d_*(a,b)\). As \(a,b\downarrow0\), the two-message Neyman–Pearson gap gives \(d_*(a,b)\ge\Phi^{-1}(1-a)-\Phi^{-1}(b)\to\infty\). Hence the limsup is zero. The same conclusion holds if \(T_n\) is assumed diverging without separately assuming \(M_n\to\infty\), since bounded \(M_n\) then automatically has vanishing ratio. The condition \(M_n\to\infty\) only prevents a misleading converse statement outside the diverging-scale regime. \(\square\)

Part I gives the two-message criterion and general subscale sufficiency. Theorem R in Part III gives both complete reliability criteria. This corollary identifies the deterministic condition in the sharp intrinsic coordinate.

**Corollary F7.4 (necessary macroscopic density of optimal designs).** Suppose \(T_n(W_n)\to\infty\). For any feasible code of size \(M_n\), put \(z_{ni}=s_n(p_i)/T_n\in[0,1]\), and let \(F_n\) be the empirical distribution function of these normalized intrinsic positions. Then
\[
\sup_{0\le u\le1}|F_n(u)-u|
\le\frac{|T_n/d_*-M_n|+A(1+T_n\tau_n)}{M_n}.
\tag{F7.5}
\]
In particular, every asymptotically optimal code with \(M_n/T_n\to1/d_*\) becomes uniformly distributed in intrinsic position. For an exactly maximum-size code the discrepancy is \(O(\tau_n+T_n^{-1})\). For a fixed channel, the limiting composition density is \(h(p)/\mathcal L(W)\).

**Proof.** The converse proof applies unchanged to the subcode in any intrinsic interval: all its acceptance constraints remain valid, and its intrinsic diameter is at most the length of that interval. Thus the number of points at or below \(uT_n\) is at most \(uT_n/d_*+A(1+T_n\tau_n)\), and the number strictly above it is at most \((1-u)T_n/d_*+A(1+T_n\tau_n)\). Subtract the latter count from \(M_n\), divide both inequalities by \(M_n\), and compare with \(u\). Theorem F2.1 gives the maximum-code specialization. This is a macroscopic density statement; it does not assert that every individual adjacent gap is equal or remove the earlier even-message alternation. \(\square\)

For binary output, the achievability positions also have an elementary inverse formula. Put \(A=a(1-a)\), \(B=b(1-b)\), \(\Delta=b-a\), and let \(x\in[0,T_n]\) be a desired intrinsic coordinate. If \(A\ne B\), then
\[
p(x)=\frac{\left(\sqrt A+\frac{(B-A)x}{2\sqrt n|\Delta|}\right)^2-A}{B-A}.
\tag{F7.6}
\]
If \(A=B\), use \(p(x)=x\sqrt A/(\sqrt n|\Delta|)\). The integer input type is obtained by rounding \(np(x)\); the proven margin in Section IV.6 accounts for this rounding. No numerical optimization over an entire codebook is needed for this asymptotically optimal family.


## Part V. Binary symmetric channels at every noise scale

### V. 1. Definitions and results

For blocklength \(n\ge1\), a binary input with \(k\) ones produces an output count with law
\[
 P_{n,k,p}={\cal L}\{k+U_{n-k,p}-V_{k,p}\},\qquad 0\le k\le n,
 \tag{B1}
\]
where the two binomials are independent. Write
\[
 \delta=|1-2p|,\qquad v=np(1-p),\qquad
 H_n(p)=1+\frac{n\delta}{\sqrt{1+v}}.
 \tag{B2}
\]
Output reflection reduces \(p>1/2\) to \(1-p\lt 1/2\), so proofs assume \(0\le p\le1/2\) and \(\delta=1-2p\). The mean and variance are
\[
 m_k=np+\delta k,\qquad \operatorname{Var}(P_{n,k,p})=v.
 \tag{B3}
\]
There are \(n+1\) available deterministic input types. Private randomized encoding gives exactly their convex hull. The definitions of the two worst identification errors \(\alpha,\beta\) are as in Part I. Upper bounds allow all \([0,1]\)-valued detectors.

**Theorem B1 (uniform fixed-error scale).** For every fixed \(\alpha,\beta>0\) with \(\alpha+\beta\lt 1\), there are \(0\lt c\lt C\lt \infty\), depending only on these errors, such that for all \(n\ge1\) and every \(p\in[0,1]\),
\[
 c H_n(p)\le M_{\rm det}^*(n,p,\alpha,\beta)\le C H_n(p),
 \qquad
 c H_n(p)\le1+\log M_{\rm st}^*(n,p,\alpha,\beta)\le C H_n(p).
 \tag{B4}
\]
Both upper bounds are uniform whenever \(1-\alpha-\beta\) is bounded away from zero. Thus \(M_n/H_n\to\infty\) for deterministic encoding, or \(\log M_n/H_n\to\infty\) for private randomized encoding, forces \(\liminf(\alpha_n+\beta_n)\ge1\) along arbitrary noise sequences. At \(p=1/2\) there is exactly one identifiable message if \(\alpha+\beta\lt 1\).

**Theorem B2 (complete deterministic reliability criterion).** Let \(n\to\infty\), \(p_n\in[0,1]\), and let integers \(2\le M_n\le n+1\) be prescribed. Deterministic encoders and detectors with \(M_n\) messages and both worst errors tending to zero exist if and only if
\[
 R_n:=\frac{(M_n-1)\sqrt{v_n}}{n\delta_n}\longrightarrow0.
 \tag{B5}
\]
Here \(R_n=+\infty\) if \(\delta_n=0\), and \(R_n=0\) if \(v_n=0\). The converse permits randomized detectors. The sufficiency construction has maximum transmission error, and hence each identification error, at most \(16R_n^2\) whenever \(\delta_n>0\).

This is deliberately different from \(M_n=o(H_n)\). If \(np_n\to0\), all \(n+1\) types can be used with vanishing error. If \(np_n\to\lambda\in(0,\infty)\), vanishing error requires and is permitted by \(M_n=o(n)\). In both cases the fixed-error scale is of order \(n\), but the reliable deterministic saturation behavior changes.

**Theorem B3 (complete private-randomization criterion).** Under the same noise model, let \(M_n\ge2\) be prescribed integers. Private randomized encoders with \(M_n\) identification messages and both worst errors tending to zero exist if and only if
\[
 \log M_n=o(H_n(p_n)).
 \tag{B6}
\]
The converse allows randomized tests, and the construction uses deterministic tests. This theorem uses Theorem S on smooth Gaussian mixtures when \(v_n\to\infty\); the bounded-variance regime is supplied by an established finite-dimensional rank argument.

**Theorem B4 (sharp fixed-error Gaussian-regime coefficient).** Fix \(\alpha,\beta>0\), \(\alpha+\beta\lt 1\). Put
\[
 c_\alpha=\Phi^{-1}(1-\alpha/2),\quad
 \Phi(c_\alpha-d_*)+\Phi(c_\alpha+d_*)-1=\beta,
 \tag{B7}
\]
which has a unique \(d_*=d_*(\alpha,\beta)>0\). If
\[
 v_n\longrightarrow\infty,
 \qquad L_n=\frac{n\delta_n}{\sqrt{v_n}}\longrightarrow\infty,
\]
then
\[
 \frac{M_{\rm det}^*(n,p_n,\alpha,\beta)}{L_n}
 \longrightarrow\frac1{d_*(\alpha,\beta)}.
 \tag{B8}
\]
This holds for arbitrary sequences, including \(p_n\to0\), fixed nonzero noise, and \(p_n\to1/2\), provided the two displayed conditions hold. The result is for identification, not the usual nearest-neighbor transmission constant.

**Theorem B5 (rare-noise local experiment).** Suppose \(p_n\le1/2\), \(\lambda_n=np_n\to\lambda\lt \infty\), and \(k_n/n\to t\in[0,1]\). For any \(r_n=o(n)\), uniformly over the admissible integer offsets \(|j|\le r_n\), the law of \(Y-k_n\) under type \(k_n+j\) is within total variation \(o(1)\) of
\[
 j+Z_{\lambda,t},\qquad
 Z_{\lambda,t}=A-B,\quad
 A\sim\operatorname{Pois}(\lambda(1-t)),\quad
 B\sim\operatorname{Pois}(\lambda t),
 \tag{B9}
\]
with independent \(A,B\). More precisely, the error is at most
\[
 2np_n^2+|\lambda_n-\lambda|
 +2\lambda\left|k_n/n-t\right|+2\lambda_n r_n/n.
 \tag{B10}
\]
At \(\lambda=0\) this is a noiseless integer-shift experiment. For \(\lambda>0\) it is a Skellam shift; at \(t=0\) or \(1\), it becomes a one-sided Poisson shift. It must not be replaced by a Gaussian when \(\lambda\) is bounded. The approximation transfers arbitrary finite-message randomized testing regions with the same error, and gives a common two-way comparison after clipping to the admissible count range in the reverse direction.

**Theorem B6 (exact two-message error sum).** Among all two-message identification codes, including private randomization and randomized tests, the smallest possible sum of the two worst errors is
\[
 E_{2,n}(p)
 =1-d_{\rm TV}(\operatorname{Bin}(n,p),\operatorname{Bin}(n,1-p))
 =2\Pr\{B>n/2\}+\Pr\{B=n/2\},
 \tag{B11}
\]
where \(B\sim\operatorname{Bin}(n,\min(p,1-p))\); the last tie term is zero for odd \(n\). In particular, two reliable messages exist exactly when \(\sqrt n\,\delta_n\to\infty\), equivalently \(H_n(p_n)\to\infty\). If \(\sqrt n\,\delta_n\to a\lt \infty\), then \(E_{2,n}(p_n)\to2\Phi(-a)\).

### V. 2. A one-step identity gives uniform covering without positivity

Let \(0\le k\lt n\), \(p\le1/2\), and let \(S\) be a sum of \(n-1\) independent Bernoulli variables, with \(k\) probabilities \(1-p\) and \(n-1-k\) probabilities \(p\). A common convolution represents the two adjacent rows as
\[
 P_{n,k,p}={\cal L}(S+\operatorname{Bern}(p)),\qquad
 P_{n,k+1,p}={\cal L}(S+\operatorname{Bern}(1-p)).
\]
Consequently, for every integer \(y\),
\[
 P_{n,k+1,p}(y)-P_{n,k,p}(y)
 =\delta\,[\Pr(S=y-1)-\Pr(S=y)].
 \tag{B12}
\]
The probability mass sequence of a sum of Bernoulli variables is unimodal. One elementary justification is that its generating polynomial is a product of linear factors with nonpositive real roots; Newton's inequalities imply log-concavity of its coefficients. Degenerate Bernoulli variables merely shift the sequence. For any unimodal probability mass sequence \(f\), telescoping on either side of a mode gives \(\frac12\sum_y|f(y-1)-f(y)|=\max_y f(y)\). Hence
\[
 d_{\rm TV}(P_{n,k+1,p},P_{n,k,p})=\delta\max_y\Pr(S=y).
 \tag{B13}
\]

For \(w=(n-1)p(1-p)\), Fourier inversion gives a universal upper bound
\[
 \max_y\Pr(S=y)
 \le\frac1{2\pi}\int_{-\pi}^{\pi}
       (1-4p(1-p)\sin^2(u/2))^{(n-1)/2}\,du
 \le\frac{C}{\sqrt{1+w}}.
 \tag{B14}
\]
Indeed \(1-x\le e^{-x}\) and \(\sin(|u|/2)\ge |u|/\pi\) for \(|u|\le\pi\) bound the integrand by \(\exp(-2wu^2/\pi^2)\). The trivial upper bound one covers \(w\le1\). Since \(1+w\ge(1+v)/2\) for \(n\ge2\), and \(n=1\) is immediate, (B13) and telescoping yield
\[
 d_{\rm TV}(P_{n,k,p},P_{n,l,p})
 \le \min\left(1,\frac{C\delta|k-l|}{\sqrt{1+v}}\right).
 \tag{B15}
\]
This estimate has no inverse power of \(p\) and remains valid at \(p=0\) and \(p=1/2\). The identity, unimodality, and Fourier estimate are elementary existing tools; their role is to establish the boundary-uniform constants.

For every fixed \(0\lt \rho\lt 1\), sample counts at a mesh of order \(\rho\sqrt{1+v}/\delta\), using every count when that mesh would be below one. Equation (B15) gives a proper total-variation \(\rho\)-cover of the \(n+1\) laws of size
\[
 K_\rho\le C_\rho H_n(p).
 \tag{B16}
\]
When \(\delta=0\), use one law. The floor/ceiling adjustment is uniform: if the intended mesh is below two, \(n+1\le1+2C n\delta/(\rho\sqrt{1+v})\); otherwise its floor is at least half its value.

If two deterministic identification messages share a cover point, their distance is at most \(2\rho\); every pair of distinct messages has distance at least \(1-\alpha-\beta\). This proves the deterministic upper bound in (B4) by taking \(2\rho\lt 1-\alpha-\beta\).

For arbitrary private mixtures, first replace every component by its cover representative, incurring at most \(\rho\) error. The convex hull of \(K\) laws has a TV cover of radius \(\rho/2\) using at most \((3e/\rho)^K\) laws: quantize mixture weights to denominator \(L=\lceil K/\rho\rceil\) and count integer compositions \(\binom{L+K-1}{K-1}\). Thus the mixture cover radius is \(3\rho/2\), and a fixed \(\rho\lt (1-\alpha-\beta)/3\) proves the stochastic upper bound. The strong-converse conclusions follow by fixing a positive separation along any subsequence where the error sum stays below one.

### V. 3. Uniform constructions

Fix a transmission error target \(0\lt e\lt 1\). If \(\delta>0\), put
\[
 h=\max\left(1,\left\lceil\frac{2\sqrt{v/e}}\delta\right\rceil\right),
 \qquad k_j=jh,\quad 0\le j\le\lfloor n/h\rfloor.
 \tag{B17}
\]
Use nearest-mean decoding, breaking ties deterministically. A decoding error requires \(|Y-m_{k_j}|\ge\delta h/2\), so Chebyshev bounds the maximum error by \(4v/(\delta^2h^2)\le e\). If \(v=0\), all counts are noiseless and \(h=1\). Further,
\[
 h\le1+2\sqrt{v/e}/\delta
 \le C_e\sqrt{1+v}/\delta,
\]
so the number of transmission messages is at least \(c_eH_n(p)\), after reducing \(c_e>0\) to include the single-message case. If \(\delta=0\), use one message. This proves the deterministic lower bound in (B4).

For completeness, the standard subset lift gives an exponential identification family from \(K\) transmission messages. Put \(b=\beta/2\), take \(0\lt \theta\lt b/(8e)\), and choose subsets of size \(s=\lfloor\theta K\rfloor\). For a fixed \(s\)-subset \(A\) and uniform random \(s\)-subset \(B\), let \(r=\lceil bs\rceil\). For all sufficiently large \(K\), a union bound over the \(r\)-subsets of \(A\) gives
\[
 \Pr\{|A\cap B|\ge r\}
 \le\binom sr\left(\frac{s}{K-r+1}\right)^r
 \le(2e\theta/b)^r\le4^{-r}\le e^{-cK}.
\]
Greedy packing therefore gives at least \(\exp(c'K)\) subsets whose pairwise intersection sizes are strictly below \(r\), hence at most \(bs\). Select the transmitted base message uniformly from the chosen subset and accept when the base decoder outputs any member of the queried subset. The miss probability is at most the base transmission error, and the false acceptance is at most that error plus \(\beta/2\). Taking the transmission error at most \(\min(\alpha,\beta/2)\) gives the stochastic lower bound; bounded \(K\) is absorbed by the additive one in (B4). Here the \(e\) inside numerical exponential bounds denotes the base of natural logarithms. This is the Ahlswede–Dueck construction, not a new coding method.

### V. 4. Uniform Gaussian approximation when the total variance diverges

There is a universal constant \(C\) such that, whenever \(v=np(1-p)\ge2\),
\[
 \sup_{0\le k\le n}
 d_{\rm TV}\bigl(P_{n,k,p},R_\#N(m_k,v)\bigr)
 \le C\sqrt{\frac{\log(v+e)}v}=:\tau(v),
 \tag{B18}
\]
where \(R\) rounds to the nearest integer. The assertion is uniform even when \(p\to0\). Clipping rounded values to \(\{0,\ldots,n\}\) does not increase the distance to \(P_{n,k,p}\).

Here is a complete fixed-dimensional proof. The \(n\) Bernoulli parameters are \(p\) or \(1-p\), so the centered characteristic function \(\psi_k(u)\) satisfies
\[
 |\psi_k(u)|=(1-4p(1-p)\sin^2(u/2))^{n/2}
 \le e^{-2vu^2/\pi^2},\qquad |u|\le\pi.
 \tag{B19}
\]
Uniformly over a Bernoulli parameter \(a\in[0,1]\), on a sufficiently small fixed neighborhood of zero,
\[
 \log\mathbb E e^{iu(X-a)}=-a(1-a)u^2/2+O(a(1-a)|u|^3).
\]
To see the uniform factor, differentiate \(\log(1-a+ae^{iu})\) three times. Its third derivative has a factor (a(1-a)), and its denominator is bounded away from zero on that fixed neighborhood. Taylor's formula gives the claimed bound, including \(a=0,1\). Summing and shrinking the neighborhood once yields
\[
 |\psi_k(u)-e^{-vu^2/2}|\le C v|u|^3e^{-cvu^2}.
\]
Outside this neighborhood both characteristic functions are exponentially small in \(v\). Fourier inversion and \(\int v|u|^3e^{-cvu^2}du=O(v^{-1})\) imply
\[
 \sup_{y\in\mathbb Z}|P_{n,k,p}(y)-\varphi_v(y-m_k)|\le C/v.
 \tag{B20}
\]
Replacing the Gaussian density at a lattice point by its integral over the unit cube changes it by at most \(C/v\), because \(\sup|\varphi_v'|\le C/v\). Sum (B20) on the \(O(\sqrt{v\log(v+e)})\) points within \(A\sqrt{v\log(v+e)}\) of the mean. Bernstein's inequality for bounded centered summands, with total variance \(v\), and a Gaussian tail bound make the omitted tails \(O(v^{-2})\) for sufficiently large fixed \(A\). For bounded \(v\ge2\), enlarging \(C\) completes (B18).

Jittering an integer by independent \(U\sim\operatorname{Unif}[-1/2,1/2]\) turns a rounded normal into its cell-average density. The integral of the difference from the normal density is at most a constant times \(\int|\varphi_v'|=O(v^{-1/2})\), by the fundamental theorem of calculus on each unit interval. Thus the same \(O(\tau(v))\) bound compares \(Y+U\) directly to \(N(m_k,v)\).

After the common affine transformation \(z=(y-np)/\sqrt v\), these kernels give a two-way comparison, uniform over every input type and every mixture of them, with the unit-variance Gaussian family having means
\[
 \mu_k=\frac{\delta k}{\sqrt v},\qquad
 0\le k\le n,
 \qquad \text{mesh }g=\frac\delta{\sqrt v},\quad\text{span }L=\frac{n\delta}{\sqrt v}.
 \tag{B21}
\]
The kernels depend on (n,p), which are known, but not on the unknown type or message. Every individual testing probability changes by at most \(C\tau(v)\), uniformly in the number of messages; there is no multiplication of that error by the message count.

### V. 5. The rare-noise limit and why deterministic saturation changes

A direct Bernoulli-to-Poisson coupling gives
\[
 d_{\rm TV}(\operatorname{Bin}(m,p),\operatorname{Pois}(mp))\le2mp^2.
\]
For clarity, one can couple a Poisson-\(p\) variable with its indicator of being nonzero at cost \(\Pr\{\operatorname{Pois}(p)\ge2\}\le p^2/2\), and couple that indicator to \(\operatorname{Bern}(p)\) at cost \(p-(1-e^{-p})\le p^2/2\). Sum over independent coordinates and contract under summation. The displayed factor two is a harmless uniform allowance.

Apply this to the two independent binomials in (B1). Uniformly in \(k\),
\[
 d_{\rm TV}\left({\cal L}(Y-k),
 {\cal L}\bigl(\operatorname{Pois}(np(1-k/n))-
               \operatorname{Pois}(np\,k/n)\bigr)\right)
 \le2np^2.
 \tag{B22}
\]
Two Poisson variables of rates (a,a') can be coupled with failure probability at most (|a-a'|), by adding an independent Poisson variable of the rate difference. The same applies to independent pairs and their difference. For \(k=k_n+j\), comparison of the two rate vectors with \((\lambda(1-t),\lambda t)\) bounds their \(\ell^1\) distance by
\[
 |\lambda_n-\lambda|+2\lambda|k_n/n-t|+2\lambda_n|j|/n.
\]
Combining this with (B22) proves Theorem B5. The approximation is on the same integer space after subtracting \(k_n\). A reverse map clips to the legal count interval before adding or removing the known offset. Since the actual count distribution already has legal support, clipping cannot enlarge the TV error. There is therefore no unverified continuous/discrete TV comparison.

For every fixed \(\lambda>0\), \(t\in[0,1]\), and positive integer \(h\), the laws of \(Z_{\lambda,t}\) and \(h+Z_{\lambda,t}\) have strictly positive overlap. If \(0\lt t\lt 1\), both have full integer support. At \(t=0\), they are a Poisson law and its positive shift, overlapping at \(h\). At \(t=1\), they are a negative Poisson law and its positive shift, overlapping at zero. This elementary observation is the obstruction to a positive density of reliably identifiable counts when the total noise tends to a strictly positive finite value.

### V. 6. Proof of the deterministic reliability theorem

First suppose (B5) holds. Set
\[
 h_n=\left\lfloor\frac n{M_n-1}\right\rfloor\ge\frac n{2(M_n-1)}
\]
and use the \(M_n\) types \(0,h_n,\ldots,(M_n-1)h_n\). Nearest-mean deterministic decoding has error at most
\[
 \frac{4v_n}{\delta_n^2h_n^2}\le16R_n^2\to0.
\]
When \(v_n=0\), all these types are noiseless and their error is exactly zero. The case \(\delta_n=0\) cannot occur infinitely often under (B5). Transmission tests constitute identification tests, proving sufficiency.

For necessity, all messages must eventually have distinct input counts, because identical count laws force \(\alpha_n+\beta_n\ge1\). Sort their counts and choose a nearest pair \(k_n,k_n+h_n\), with
\[
 1\le h_n\le n/(M_n-1).
\]
Suppose (B5) fails. Along a subsequence \(R_n\ge e_0>0\); if \(\delta_n=0\) infinitely often, the conclusion is immediate, so restrict to \(\delta_n>0\). Then
\[
 \frac{\delta_nh_n}{\sqrt{v_n}}\le1/e_0.
 \tag{B23}
\]
If a further subsequence has \(v_n\to\infty\), (B18) and contraction under rounding give
\[
 d_{\rm TV}(P_{n,k_n,p_n},P_{n,k_n+h_n,p_n})
 \le 2\tau(v_n)+2\Phi(1/(2e_0))-1.
\]
Its limit superior is strictly below one. Since every pair of identification messages has TV at least \(1-\alpha_n-\beta_n\), this contradicts vanishing errors.

It remains to consider bounded \(v_n\). Pass to a further subsequence with \(v_n\to\lambda\ge0\). Because \(p_n\le1/2\) and \(n\to\infty\), bounded variance implies \(p_n\to0\), \(\delta_n\to1\), and \(np_n\to\lambda\). The possibility \(\lambda=0\) is excluded by
\[
 R_n\le\sqrt{v_n}/\delta_n\to0,
\]
using \(M_n-1\le n\). Thus \(\lambda>0\). Equation (B23) bounds the integer \(h_n\); pass to a subsequence with \(h_n=h\) and \(k_n/n\to t\in[0,1]\). Theorem B5 now compares the pair, after subtracting \(k_n\), to \(Z_{\lambda,t}\) and \(h+Z_{\lambda,t}\). Their strictly positive overlap proved above again prevents TV from tending to one. This contradiction proves necessity for every noise sequence, including sequences without a variance limit.

### V. 7. A finite-output rank lemma and stochastic reliability

**Lemma B7 (known finite-dimensional almost-orthogonality bound).** For identification distributions \(Q_1,\ldots,Q_M\) on a \(K\)-element alphabet, with errors \(\alpha,\beta\), put \(t=\sqrt\alpha+\sqrt\beta\). If \(K\to\infty\) and \(t\to0\), then \(\log M=o(K)\). More explicitly, for \(t\le1/(4\sqrt e)\), set
\[
 \ell=\max(1,\lceil8eKt^2\rceil),\qquad
 D=\binom{K+\ell-1}{\ell}.
\]
Then \(M\le2D\). This is an application of established tensor/rank bounds for almost-orthogonal vectors [A09] (and may also be understood through private-coin equality communication [LMW23]); it is not a new rank theorem.

**Proof.** For every distinct pair use the test of the first message and Cauchy–Schwarz on its accepting and rejecting parts:
\[
 \sum_y\sqrt{Q_i(y)Q_j(y)}
 \le\sqrt{Q_iT_i\,Q_jT_i}
       +\sqrt{(1-Q_iT_i)(1-Q_jT_i)}
 \le\sqrt\beta+\sqrt\alpha=t.
 \tag{B24}
\]
This also works for fractional tests: split each summand with \(T_i(y)\) and \(1-T_i(y)\). The vectors \((\sqrt{Q_i(y)})_y\) are unit vectors in \(\mathbb R^K\). Their \(\ell\)-fold symmetric tensors lie in dimension \(D\), have norm one, and have pairwise inner product at most \(t^\ell\). The Gram matrix has trace \(M\) and squared Frobenius norm at most \(M+M(M-1)t^{2\ell}\), so Cauchy–Schwarz on its nonzero eigenvalues gives
\[
 D\ge\frac M{1+(M-1)t^{2\ell}}.
\]
Moreover
\[
 D t^{2\ell}
 \le\left[\frac{e(K+\ell)}\ell t^2\right]^\ell
 \le(1/8+et^2)^\ell\le(3/16)^\ell\lt 1/2.
\]
For \(t=0\), the same conclusion follows directly from orthogonality. Rearrangement gives \(M\le2D\). Since \(\ell/K\le8et^2+1/K\), the bound
\[
 \frac{\log M}K
 \le\frac{\log2}K+
 \frac\ell K\log\frac{e(K+\ell)}\ell
\]
converges to zero. This proves the lemma. \(\square\)

Now prove Theorem B3. For sufficiency, (B6) with \(M_n\ge2\) forces \(H_n\to\infty\). For every fixed \(e>0\), Theorem B1 and its subset construction give \(\exp(c_eH_n)\) messages with both errors at most \(e\), for \(H_n\ge A_e\). Apply a standard slow diagonalization to \(e_j=2^{-j}\): choose increasing blocklength thresholds so that \(\log M_n/H_n\le c_{e_j}\) and \(H_n\ge A_{e_j}\) thereafter. Use the largest reached stage and discard surplus messages. Both errors tend to zero. No claimed quantitative error rate is hidden in this diagonal argument.

For necessity, suppose a subsequence has \(\log M_n/H_n\ge c>0\). If it has a further subsequence with \(v_n\) bounded, then \(p_n\to0\), \(\delta_n\to1\), and \(H_n\asymp n\). Apply Lemma B7 to the actual output alphabet of size \(n+1\) to obtain \(\log M_n=o(n)=o(H_n)\), a contradiction.

Otherwise pass to a subsequence with \(v_n\to\infty\). The uniform two-way comparison (B21) transfers the whole private-mixture code to mixtures of \(N(\mu,1)\) with \(0\le\mu\le L_n\), changing each error by at most \(C\tau(v_n)=o(1)\). At least two reliable messages force \(L_n\to\infty\), either by Theorem B6 or by the bounded-diameter Gaussian overlap bound. Apply Theorem S in Part III, with fixed covariance one and mean-box volume \(1+L_n\), to get \(\log M_n=o(1+L_n)\). Since
\[
 H_n=1+L_n\sqrt{v_n/(1+v_n)}\asymp1+L_n,
\]
this again contradicts the selected subsequence. Every sequence has one of these two further subsequences, proving necessity.

The noiseless \(p=0\) specialization of Lemma B7 closes a rate-of-error restriction present in the soft converse stated in [SDP25], but is a consequence of known finite-dimensional rank tools. It should be presented as an application, not as the principal new method.

### V. 8. The exact Gaussian-regime deterministic coefficient

Let \(D_M(\alpha,\beta)\) be the minimum diameter of \(M\) means in a unit-variance Gaussian location experiment with these identification errors. Theorem G1 gives the exact odd/even formula. Only its following consequences are needed here:
\[
 (M-2)d_*(\alpha,\beta)\le D_M(\alpha,\beta)
 \le(M-1)d_*(\alpha,\beta),\qquad M\ge3.
 \tag{B25}
\]
The upper bound uses equally spaced means and centered interval tests of radius \(c_\alpha\) for interior messages, and suitable half-line tests at the endpoints. For the lower bound, every adjacent pair of gaps around an interior message has total at least \(2d_*\); pair disjoint consecutive gaps. The two-neighbor reduction in Theorem G1 proves that inequality for arbitrary randomized tests. The function \(d_*(\alpha,\beta)\) is continuous in a neighborhood of any fixed positive pair with sum less than one, by implicit differentiation of (B7).

A feasible deterministic BSC identification code transfers by the common reverse kernel to a Gaussian code with the same means in \([0,L_n]\) and errors at most \(\alpha+C\tau(v_n),\beta+C\tau(v_n)\). Therefore
\[
 (M_{\rm det}^*-2)d_*(\alpha+C\tau(v_n),\beta+C\tau(v_n))\le L_n.
\]
Dividing by \(L_n\to\infty\) gives the upper limit in (B8).

For achievability, tighten the Gaussian error bounds by \(e_n=C'\tau(v_n)\to0\), choosing (C') large enough. Use an equally spaced Gaussian code of diameter at most \(L_n\) and at least \(L_n/d_*(\alpha-e_n,\beta-e_n)-O(1)\) messages. Move each mean downward to the grid of mesh \(g_n=\delta_n/\sqrt{v_n}\le v_n^{-1/2}\). No mean leaves \([0,L_n]\), and the moved means remain distinct because the Gaussian adjacent spacing is uniformly bounded below while \(g_n\to0\). Changing a unit-normal mean by at most \(g_n\) changes its law by at most \(g_n/\sqrt{2\pi}\) in TV.

To obtain deterministic histogram tests, apply the same intervals or half-lines directly to the standardized histogram, without jitter. The directly tested value and its jittered version differ by at most \(1/(2\sqrt{v_n})\). Each test has at most two boundaries. Its acceptance probability changes by at most the probability of the jittered statistic falling in that boundary neighborhood, bounded by \(C/\sqrt{v_n}+C\tau(v_n)\) using the Gaussian comparison and the bounded standard-normal density. The error margin \(e_n\) covers this and the mesh shift uniformly for every detector and every competing message. Thus the constructed deterministic code is feasible at the original \(\alpha,\beta\), proving the lower limit in (B8).

This reasoning also gives fixed-message comparison at bounded \(L_n\), in terms of the exact Gaussian \(D_M\) and an error-budget perturbation \(O(\tau(v_n))\). It does not decide exact finite-\(n\) feasibility at a threshold tuned within that error bar. The earlier weak-contrast (M^{-1}) parity correction remains a separate, preserved finer result.

### V. 9. Exact two-message testing

For two full binary input words at Hamming distance \(d\), the unpermuted BSC output laws have total variation equal to that of \(d\) independent Bernoulli-\(p\) and Bernoulli-((1-p)) observations: coordinates on which the words agree factor out, and common bit flips align the remaining coordinates. Their TV is nondecreasing in \(d\), by projection from \(d+1\) observations to \(d\). Permutation is a common Markov kernel, so the TV between any two deterministic histogram laws is at most the TV at distance \(n\). Convexity extends this diameter bound to arbitrary private mixtures.

The all-zero and all-one input words attain the bound. Their product likelihood ratio depends only on the output count, so the histogram retains the full TV, namely the distance between \(\operatorname{Bin}(n,p)\) and \(\operatorname{Bin}(n,1-p)\). Every identification pair satisfies \(\alpha+\beta\ge1-d_{\rm TV}\), giving the lower bound in (B11). Midpoint likelihood-ratio tests attain it. For even \(n\), either randomize half at the tie to make both errors equal, or let the two deterministic tests both reject the tie; the latter has miss \(e+t\), false acceptance \(e\), and the same sum \(2e+t\). Thus the minimum error sum in (B11) also has deterministic detecting tests.

If \(\sqrt n\delta_n\to a\lt \infty\), then \(p_n\to1/2\), \(v_n\sim n/4\), and a binomial CLT gives the stated \(2\Phi(-a)\) limit; the tie mass is (O(n^{-1/2})) by (B14). If \(\sqrt n\delta_n\to\infty\), Hoeffding gives \(E_{2,n}\le2\exp(-n\delta_n^2/2)\to0\). Failure of this divergence has a subsequence with bounded \(\sqrt n\delta_n\), then a further finite limit and strictly positive limiting error. This proves the exact reliability criterion. Its equivalence with \(H_n\to\infty\) follows directly from \(v_n=n(1-\delta_n^2)/4\): bounded \(\sqrt n\delta_n\) gives \(H_n=O(1)\), while \(H_n\ge1+n\delta_n/\sqrt{1+n/4}\).

### V. 10. Illustrative regimes and precise novelty limits

The following are consequences, not additional independent research claims.

| Noise regime | Fixed-error deterministic scale and, up to an exponential, private-random scale | Deterministic vanishing-error condition |
|---|---|---|
| \(p_n\to p\in(0,1/2)\) | \(H_n\sim(1-2p)\sqrt n/\sqrt{p(1-p)}\) | \(M_n=o(\sqrt n)\) |
| \(p_n\sim c n^{-\gamma}\), \(0\lt \gamma\lt 1\) | \(H_n\sim n^{(1+\gamma)/2}/\sqrt c\) | \(M_n=o(n^{(1+\gamma)/2})\) |
| \(np_n\to\lambda\in(0,\infty)\) | \(H_n\sim n/\sqrt{1+\lambda}\) | \(M_n=o(n)\) |
| \(np_n\to0\) | \(H_n\sim n\), and \(M_{\rm det}^*=n+1\) eventually for fixed positive errors | every \(M_n\le n+1\) is attainable with errors tending to zero |
| \(\delta_n\to0\), \(\sqrt n\delta_n\to\infty\) | \(H_n\sim2\sqrt n\delta_n\) | \(M_n=o(\sqrt n\delta_n)\) |
| \(\sqrt n\delta_n\to a\lt \infty\) | \(H_n=O(1)\) | even two reliable messages are impossible |

In the second row the sharp Gaussian-regime coefficient is \(M_{\rm det}^*/n^{(1+\gamma)/2}\to1/(d_*\sqrt c)\). In the third row a Skellam local testing problem replaces the Gaussian one; no general exact coefficient for the maximal message count at fixed \(\lambda>0\) is claimed. The full finite-\(\lambda\) lattice packing/testing frontier remains open in Part V.

The binary noise scale, binary weight-to-weight channel, nearby-type quantization, Gaussian approximations, and subset lifting have direct predecessors. These tools and the transmission interpretation must be credited. The assembled statements here are: uniform all-noise identification laws with no fixed positivity margin; the exact deterministic reliability criterion and its \(np\to0\) versus \(np\to\lambda>0\) distinction; the all-noise private-randomization reliability criterion obtained by joining the smooth mixture and discrete rank bounds; and the sharp identification coefficient throughout every diverging-variance/diverging-span BSC sequence. The Poisson approximation itself is a standard coupling, supplied here to make the boundary experiment and the reliability obstruction explicit.


## 12. Scope, reproducibility, and open boundaries

The positive-entry theory fixes both alphabet sizes and the entry floor. It permits arbitrary blocklength dependence, changing rank, vanishing singular values, and unknown input composition. The binary boundary theory permits every crossover probability, including zero and one half, but does not assert a result for all channels whose entries approach zero. Feedback, shared randomness, growing alphabets, and unknown-channel inference are outside the stated models.

The distinction between fixed positive errors and errors tending to zero is essential. A positive coefficient of the fixed-error stochastic spectral scale entails a positive error floor by (R4), but the paper does not prove that the error sum tends to one at every positive coefficient. The fixed-error multidimensional stochastic optimal coefficient remains undetermined. For deterministic encoding the sharp information-length formula is proved only for binary input. Part II resolves the scalar Gaussian parity correction and its stated weak-channel transfer; it does not provide a general second-order expansion for fixed-contrast heterogeneous channels. At a positive finite rare-noise intensity, the local experiment is a Skellam shift and its full lattice packing/testing coefficient remains open. Equality at a feasibility threshold is not inferred from a strict-side asymptotic statement.

The constructions and finite diagnostic programs are reproducible from the accompanying source. The fixed-channel program evaluates the actual finite binomial convolution for each chosen binary-output input composition and computes every queried detector's acceptance under every competing message. Float64 numerical values are diagnostics rather than symbolic proofs or certified enclosures. For \(\alpha=\beta=0.1\), it obtains \(d_*=2.926391379523779\). Sixteen constructions retaining both error tightening and the integer-grid margin satisfy the error budget; four deliberately unguarded constructions violate it. For a BSC with crossover 0.1 at \(n=16384\), one guarded construction has 110 messages with worst errors approximately 0.08805347 and 0.08382752; the leading approximation is 116.64. The count 110 is an attained size, not a claimed finite-blocklength optimum. The violations in the unguarded examples explain why the proof's finite-size margins must be retained. Quadrature and inverse-coordinate checks, and a numerical check of the inherited parity expansion, are reported separately. The universal and asymptotic assertions rest on the proofs above.

### What the main converse changes

For a rank-\(r\) fixed positive channel, knowing only a logarithmic capacity exponent permits message counts of the form \(\exp(c n^{(r-1)/2})\) at every fixed \(c>0\) to share that exponent. Theorem R separates those sequences: both errors can vanish precisely when the coefficient itself tends to zero. In a rank-changing channel the same conclusion holds with the complete spectral product in place of a fixed power of \(n\). The common square-root approximation is what makes the statement independent of the rate of error decay and of the number of privately mixed compositions. The logistic example checks that this mechanism applies beyond the histogram experiment, under explicit smoothness and tail hypotheses.

## References

- **[AD89]** R. Ahlswede and G. Dueck. *Identification via channels*. IEEE Transactions on Information Theory 35(1), 15–29 (1989). DOI: [10.1109/18.42172](https://doi.org/10.1109/18.42172).
- **[DDKT16]** C. Daskalakis, A. De, G. Kamath, and C. Tzamos. *A Size-Free CLT for Poisson Multinomials and its Applications*. STOC 2016; [arXiv:1511.03641v2](https://arxiv.org/abs/1511.03641v2), Theorem 1.
- **[FLLJ25]** L. Feng, G. Lv, X. Li, and Y. Jin. *A New Lower Bound for Noisy Permutation Channels via Divergence Packing*. Entropy 27(11), 1101 (2025). DOI: [10.3390/e27111101](https://doi.org/10.3390/e27111101). Theorem 4, Corollary 1 and Proposition 3.
- **[FLLJ26]** L. Feng, G. Lv, X. Li, and Y. Jin. *Volume-Refined Achievability and Converse Approximations for Noisy Permutation Channels*. [arXiv:2605.25699v2](https://arxiv.org/abs/2605.25699v2), 14 June 2026. Theorem 2 and Corollary 1; preprint.
- **[FWLLWJ24]** L. Feng, B. Wang, G. Lv, X. Li, L. Wang, and Y. Jin. *New Upper Bounds for Noisy Permutation Channels*. [arXiv:2406.15031v1](https://arxiv.org/abs/2406.15031v1), 21 June 2024. Section IV; preprint.
- **[HN25]** Y. Han and J. Niles-Weed. *Approximate independence of permutation mixtures*. [arXiv:2408.09341v3](https://arxiv.org/abs/2408.09341v3), 16 September 2025. Theorem 1.2 and Section 6.2. Audited version is the preprint.
- **[O21]** F. Ouimet. *A precise local limit theorem for the multinomial distribution and some applications*. [arXiv:2001.08512v4](https://arxiv.org/abs/2001.08512v4), 8 April 2021. Theorem 3.2 and its jitter/rounding proof.
- **[SD25]** A. Sarkar and B. K. Dey. *Identification Over Noisy Permutation Channels*. [arXiv:2412.11091v2](https://arxiv.org/abs/2412.11091v2), 17 June 2025. Theorem 2 and Remark 1; preprint.
- **[SD26]** A. Sarkar and B. K. Dey. *Message Identification Over Noisy Permutation Channels: Deterministic Encoding and Feedback*. IEEE ISIT 2026. DOI: [10.1109/ISIT62367.2026.11654043](https://doi.org/10.1109/ISIT62367.2026.11654043). Author and official abstracts inspected; full text unavailable in this audit.
- **[TP23]** J. Tang and Y. Polyanskiy. *Capacity of Noisy Permutation Channels*. IEEE Transactions on Information Theory (2023); [arXiv:2111.00559](https://arxiv.org/abs/2111.00559). Reliable-transmission background.
- **[W22]** S. Watanabe. *Minimax Converse for Identification via Channels*. IEEE Transactions on Information Theory 68(1), 25–34 (2022); [arXiv:2011.14741v2](https://arxiv.org/abs/2011.14741v2), Corollary 1. The comparison here is limited to its deterministic acceptance-region model.

- **[SDP25]** A. Sarkar and B. K. Dey. *Identification Over Permutation Channels*. IEEE Transactions on Information Theory 71(9), 6668–6691 (2025). DOI: [10.1109/TIT.2025.3582862](https://doi.org/10.1109/TIT.2025.3582862). Author-linked full version: [arXiv:2405.09309v3](https://arxiv.org/html/2405.09309v3).
- **[A09]** N. Alon. *Perturbed Identity Matrices Have High Rank: Proof and Applications*. Combinatorics, Probability and Computing 18(1–2), 3–15 (2009). DOI: [10.1017/S0963548307008917](https://doi.org/10.1017/S0963548307008917).
- **[LMW23]** O. Lalonde, N. S. Mande, and R. de Wolf. *Tight Bounds for the Randomized and Quantum Communication Complexities of Equality with Small Error*. FSTTCS 2023, LIPIcs 284, 32:1–32:18. DOI: [10.4230/LIPIcs.FSTTCS.2023.32](https://doi.org/10.4230/LIPIcs.FSTTCS.2023.32).
- **[CDBW25]** P. Colomer, C. Deppe, H. Boche, and A. Winter. *Deterministic Identification Over Channels With Finite Output: A Dimensional Perspective on Superlinear Rates*. IEEE Transactions on Information Theory (2025). DOI: [10.1109/TIT.2025.3531301](https://doi.org/10.1109/TIT.2025.3531301). Inspected full version: [arXiv:2402.09117v4](https://arxiv.org/html/2402.09117v4).
- **[JPW23]** Z. Jia, Y. Polyanskiy, and Y. Wu. *Entropic Characterization of Optimal Rates for Learning Gaussian Mixtures*. COLT 2023, PMLR 195, 4296–4335. [Proceedings](https://proceedings.mlr.press/v195/jia23a.html).
- **[JG26]** J. Jung and C. Gao. *Sharp Inequalities between Total Variation and Hellinger Distances for Gaussian Mixtures*. ICML 2026, PMLR 306, 54901–54927. [Proceedings](https://proceedings.mlr.press/v306/jung26b.html); [arXiv:2602.03202v3](https://arxiv.org/abs/2602.03202v3).
- **[HM26]** S. Hundrieser and T. Manole. *Minimax Optimality of the NPMLE for Gaussian Mixtures in Hellinger Distance*. [arXiv:2610.30109v1](https://arxiv.org/html/2610.30109v1), 21 October 2026; preprint. Theorem 1.4, Proposition 3.2 and the square-root secant approximation.
