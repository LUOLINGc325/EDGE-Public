---
title: "Binary Information, Global Risk, and a Ternary Alphabet Transition in Gaussian Location Experiments"
author: "Wen"
date: "27 November 2026"
lang: en
---

# Abstract

Local Fisher information and global squared-error risk can favor different fixed observation channels. For Gaussian location observations, we first characterize the exact prior-averaged information optimum among all globally identifiable binary Markov kernels: the centered threshold is optimal for every symmetric unimodal prior and uniquely optimal for a nondegenerate Gaussian prior, with quantitative stability uniform in the prior-to-noise ratio. We then determine a structural obstruction outside this class. Whenever the Gaussian prior standard deviation exceeds the noise standard deviation, every unrestricted information maximizer has infinitely many transitions in both tails, every finite boundary budget is strictly suboptimal, and a sufficiently distant second threshold strictly improves the centered threshold with an explicit asymptotic gain. For repeated use of the centered threshold, the actual posterior Bayes risk has three regimes, including an explicit noncritical endpoint constant; the critical logarithmic regime is related to an existing Gaussian order-statistic asymptotic. Finally, we exhibit one explicit homogeneous ternary kernel, depending only on the known noise scale, whose response is globally injective and whose Fisher information is uniformly bounded below. A constructive estimator and complete Gaussian-tail control show that, for every fixed Gaussian prior, its asymptotic Bayes-risk coefficient is at most $27\sigma^2$. Homogeneous binary channels retain a coefficient of order at least the prior variance, even when the encoder may depend on the sample size. Thus three is the smallest output alphabet supporting a single channel with a universal noise-scale bound on these per-prior asymptotic coefficients. The binary converse uses established binomial-capacity and prior-variational mechanisms; the ternary achievability is proved directly at the raw Gaussian-observation level. The assertion takes the large-sample limit separately for each fixed prior and does not give a prior-uniform finite-sample or real-line minimax bound.

# Reader's guide

Every sensor in this paper uses the same encoding rule. The receiver learns only the output symbol, without a random seed or the identity of a varying quantizer. A binary channel therefore reveals one success probability, whereas a ternary channel reveals a point in a two-dimensional probability simplex. That extra dimension permits a response curve to keep turning while its radius records the absolute location. The construction below makes that idea into a valid randomized encoding of the noisy observation and proves that the resulting estimator has small integrated squared error, including the tails of an unbounded Gaussian prior.

There are two separate objectives. The average information $J$ integrates local sensitivity; the risk $R_n$ measures the actual posterior mean squared error after $n$ repetitions. Sections 2–7 characterize identifiable binary information and its stability. Section 9 studies the unrestricted information maximizers. Section 10 computes the actual risk of a fixed threshold and shows that its information advantage can coexist with an unbounded risk disadvantage. Section 11 proves the binary-to-ternary alphabet distinction. Section 12 supplies the broad-prior variational characterization and periodic structure, and Section 13 states the remaining questions and the limits of the numerical evidence.

| Symbol | Meaning |
| --- | --- |
| $\sigma$ | Known standard deviation of observation noise |
| $\tau$ | Standard deviation of a Gaussian parameter prior |
| $q$ | One fixed, possibly privately randomized encoding kernel |
| $p_q$ | Output probabilities after convolution with Gaussian noise |
| $I_q(\theta)$ | Fisher information at parameter $\theta$ |
| $J_{\tau,\sigma}(q)$ | Prior average of $I_q$ |
| $R_n(q,g)$ | Minimum ordinary squared-error Bayes risk for $n$ outputs |
| $F(\tau)$, $V_K(\tau)$ | Unrestricted and at-most-$K$-boundary information optima at unit noise |
| $\Gamma$ | Supremum of the mean information over deterministic periodic kernels |

# 1. Model, question and relation to prior work

Let $\sigma>0$ be known. Conditional on a real parameter $\theta$, the observation is $X=\theta+\sigma Z$, where $Z$ is standard normal. A binary Markov kernel is a Lebesgue-measurable function $q:\mathbb R\to[0,1]$; conditional on $X=x$, its output $B$ is Bernoulli with success probability $q(x)$. The receiver observes $B$ only. Any private randomization used to generate $B$ is integrated out; an observed random seed, a quantizer index, or a time-varying encoder is additional information and defines a different experiment.

Write $\phi$ and $\Phi$ for the standard normal density and distribution function. Define

$$
\begin{aligned}
p_q(\theta)&=\mathbb E q(\theta+\sigma Z),\\
I_q(\theta)&=\frac{p_q'(\theta)^2}{p_q(\theta)(1-p_q(\theta))},\\
J_{g,\sigma}(q)&=\int_{\mathbb R}g(\theta)I_q(\theta)\,d\theta.
\end{aligned}\tag{1}
$$

For constant zero or one outputs we set $I_q=0$. All other kernels have $0\lt p_q\lt 1$. The experiment is **globally identifiable** if $p_q$ is injective on $\mathbb R$. The main optimization uses this experiment-level condition; it does not require the raw function $q$ to be monotone. The prior $g$ is a probability density. A symmetric unimodal density means an even representative nonincreasing on $[0,\infty)$. For a Gaussian prior of standard deviation $\tau>0$, write $g_\tau(\theta)=\phi(\theta/\tau)/\tau$ and $J_{\tau,\sigma}=J_{g_\tau,\sigma}$. All logarithms are natural.

The centered threshold is $q_0(x)=\boldsymbol 1\{x\ge0\}$. Its information is $\sigma^{-2}w(\theta/\sigma)$, where

$$
w(u)=\frac{\phi(u)^2}{\Phi(u)(1-\Phi(u))},\qquad C_0=\int_{\mathbb R}w(u)\,du. \tag{2}
$$

Barnes, Han and Özgür [BHO18, Section IV] solve the pointwise Gaussian one-bit information problem and ask whether a centered halfspace also maximizes the Gaussian-prior average. We answer that unrestricted question negatively already in dimension one, and prove that global identifiability restores the proposed conclusion. Their pointwise score geometry is an acknowledged prerequisite.

Kar, Chen and Varshney [KCV12, Definition 1] already impose monotonicity of the Bernoulli response on a finite parameter interval to ensure that it can be inverted. Their minimax Cramér–Rao analysis is restricted to antisymmetric kernels. Their Theorem 1 proves threshold dominance under a condition on the noise density, satisfied by Gaussian noise with $\sigma^2\ge1$ when the parameter interval is $(-1,1)$. Monotone-response admissibility and its connection to identifiability are therefore prior concepts. The exact result here instead concerns a prior-averaged objective on all of $\mathbb R$, the entire identifiable binary-kernel class without an antisymmetry assumption, and every Gaussian prior-to-noise scale ratio.

The closest comparison is Kipnis and Duchi [KD22]. They study one-bit location estimation, adaptive efficiency and nonadaptive interval encoders. Their Lemma 11 already implies an integrated $K$-boundary information upper bound, and Theorem 7 restricts the parameter points attaining optimal local efficiency. We do not claim those upper bounds, the threshold profile, or the local efficiency limit as new. Our main claim optimizes a prior average over the entire identifiable binary-kernel class. The matching $K$-boundary construction is a supplementary resource statement.

Vempaty et al. [VHCV14, Section VI] study Bayesian binary quantizer design using a variational equation and a special bounded-parameter noise example. The relaxed response optimization and its stationarity equation do not certify that a deconvolved kernel is admissible or a global maximizer for Gaussian noise. Score-function quantizer design predates these works [VTS06]. Periodic or noncontiguous binary encoders also predate this paper [B12]; the periodic encoder itself is not a new construction. A preceding unpublished manuscript [U26] uses periodic dictionaries and Gaussian heat-flow entropy budgets for a different unknown-scale mean-estimation problem. Those tools are also acknowledged.

Quantitative rearrangement and recovery of threshold structure have substantial prior theory. Mossel and Neeman [MN15, Section 5] control the distance from a set to a halfspace through a Gaussian-smoothed distance, using the separated signs of the deviation. Barchiesi, Brancolini and Julin [BBJ17, Proposition 4] relate a Gaussian barycenter deficit to squared symmetric difference, and Mazari and Ruiz-Balet [MRB22, Proposition 24] give a quantitative bathtub principle. We do not claim the square-root mass-displacement estimate or the threshold-sign principle as new. The specific additional comparison proved in Section 7 sends the prior-averaged Fisher deficit to a predictive score-weighted raw-kernel deficit, and then gives a coefficient uniform in the Gaussian prior-to-noise ratio. Its objective and admissibility class differ from Gaussian noise stability, perimeter and the linear bathtub problem.

The final literature search has a declared access limitation: [LQRC16] was checked through its university abstract and publication metadata, but its full text was not obtained. No worldwide priority certification or external peer review is claimed. Our argument is self-contained for the stated mathematical conclusions; attribution and priority are separate questions.

## 1.1. Actual risk and the output alphabet

The minimum Bayes squared error is a different functional from the prior average of Fisher information. Li, Guo, Chen and Rogers [LGCR15] already study the best asymptotic performance with independent identical one-bit quantizers and a known prior, by comparing with an ideal noiseless probabilistic quantizer. We conservatively place the binary prior-variational obstruction reproduced in Section 11 in that existing line of work; we do not claim its Gaussian coefficient as a separate discovery. Li, Guo, Rogers and Chen [LQRC16] already propose noise-assisted single-threshold designs. Their institutional abstracts and formal metadata were available, but their full texts were not obtained. No novelty claim about dither or the general binary performance-limit mechanism is based on those abstracts.

The finite-sample binary converse in Section 11 uses the capacity geometry of a binomial experiment followed by Gaussian rate distortion. The half-logarithmic capacity growth and nonasymptotic bounds are established in [BZFD24], with precise asymptotic refinements reported in [FBZBD26]. We supply a short direct bound so that the risk comparison does not depend on unavailable proof details. The constant in that elementary bound is not claimed optimal. The essential additional statement is the matching qualitative escape from the prior-scale obstruction using a Gaussian-realizable fixed ternary channel, followed by a proof about its actual global Bayes risk.

This model restriction matters. Kipnis and Duchi [KD22] study adaptive and nonadaptive one-bit estimation, and Lau and Scarlett [LS26] obtain optimal nonadaptive one-bit minimax rates for bounded-mean moment classes using receiver-known realized queries and public randomness. Such protocols may vary queries across samples and use the target range, accuracy, and sample budget. They are different from repeatedly applying one hidden-randomization kernel. Our alphabet theorem neither rules out their binary procedures nor claims that all nonadaptive one-bit methods suffer the homogeneous-channel obstruction.

Other multiple-output identifiability results also have different observation models. Ke, Zhao and Zhang [KZZ24] find a two-threshold condition for identifying system and unknown Gaussian-noise parameters with varying inputs. Kalavasis et al. [KMZZZ26] distinguish identifiability from a quantitative condition of $\alpha$-information preservation used for sample-complexity guarantees in coarse observations. Rasooli [Ras26] reports a two-to-three-output transition for complex linear frequency sketches with unknown gain. These precedents prevent treating a generic geometric or three-output slogan as the contribution here. Section 11 instead gives the exact finite-alphabet Gaussian kernel, its positivity and convolution identity, a uniform Fisher-information bound, and a risk theorem with explicit quantifiers.

For the threshold risk calculation, the critical Gaussian-prior case is connected exactly to the mean variance of Gaussian order statistics. Berthet and Fort [BF20] have already established the corresponding Gaussian empirical Wasserstein rate and its constant. Section 10 credits this critical mechanism and proves the entire phase calculation directly, including the noncritical endpoint constant and the risk-order reversal within the identifiable binary class. For unrestricted average information, the analytic first-variation techniques in Section 9 build on established score and quantizer-design methods [BHO18, VHCV14, VTS06]; the additional structural result is the strict improvement by a remote boundary and its consequences for every finite boundary budget.

# 2. Exact optimality with identifiability

**Theorem 2.1 (Gaussian identifiable optimum).** For every $\sigma>0$, every symmetric unimodal probability density $g$, and every globally identifiable measurable kernel $q:\mathbb R\to[0,1]$,

$$
J_{g,\sigma}(q)\le J_{g,\sigma}(q_0)
=\frac1{\sigma^2}\int_{\mathbb R}g(\theta)w(\theta/\sigma)\,d\theta. \tag{3}
$$

If $g=g_\tau$ for $\tau>0$, equality holds exactly for $q=q_0$ or $q=1-q_0$ almost everywhere. In particular, the statement permits arbitrary private kernel randomization and arbitrary nonmonotone encoding regions, provided the resulting Bernoulli experiment is identifiable.

We prove the theorem with three elementary lemmas. The first is the classical score rearrangement specialized to this channel.

**Lemma 2.2 (Gaussian smoothing and sharp derivative bound).** For any measurable $q:\mathbb R\to[0,1]$ other than an almost-everywhere zero or one kernel, $p_q$ is smooth, $0\lt p_q\lt 1$, and

$$
|p_q'(\theta)|\le \sigma^{-1}\phi(\Phi^{-1}(p_q(\theta))). \tag{4}
$$

Equality with a positive derivative at any fixed $\theta$ forces $q$ to be an upper threshold almost everywhere; equality with a negative derivative forces a lower threshold. This equality assertion concerns an actual nonzero extremal derivative.

*Proof.* Differentiation of the Gaussian convolution gives

$$
p_q'(\theta)=\sigma^{-1}\int zq(\theta+\sigma z)\phi(z)\,dz. \tag{5}
$$

Differentiation is justified locally in $\theta$ by a polynomial times an integrable Gaussian majorant, since $q$ is bounded. Positivity follows from the strictly positive density and the positive measure of both $q$ and $1-q$. For a fixed success mass $p$, let $h(z)=\boldsymbol 1\{z\ge c\}$, with $1-\Phi(c)=p$. For any $v:\mathbb R\to[0,1]$ of the same Gaussian mass,

$$
\int (z-c)(v(z)-h(z))\phi(z)\,dz\le0. \tag{6}
$$

The two terms of the integrand have opposite signs on each side of $c$. The equal-mass condition removes $c$, and integration of $z\phi(z)$ on $[c,\infty)$ gives $\phi(c)=\phi(\Phi^{-1}(p))$. Equality requires $v=h$ almost everywhere away from the singleton $c$. Applying this to $v(z)=q(\theta+\sigma z)$, and then to the lower tail, proves the claims. Constant interior kernels also satisfy the inequality strictly. QED.

**Lemma 2.3 (the Gaussian threshold profile).** The function $w$ is positive, even, smooth and strictly decreasing on $(0,\infty)$; $w(0)=2/\pi$, and $0\lt C_0\lt 4$.

*Proof.* The reciprocal admits the representation

$$
\frac1{w(u)}=
\int_0^\infty\!\int_0^\infty
e^{-(s^2+t^2)/2}\cosh(u(t-s))\,ds\,dt. \tag{7}
$$

Indeed, $\Phi(u)/\phi(u)$ and $(1-\Phi(u))/\phi(u)$ have half-line integral representations with factors $e^{ut}$ and $e^{-us}$; exchanging $s$ and $t$ symmetrizes their product. The integral is finite at each $u$. The $\cosh$ integrand is even and strictly increases with $|u|$ outside the diagonal $s=t$, which has measure zero. This proves the monotonicity; direct substitution gives $w(0)$.

For $u\ge0$ the elementary Mills lower bound

$$
1-\Phi(u)\ge\frac{\phi(u)}{u+1} \tag{8}
$$

follows by differentiating the difference: its derivative is $-u\phi(u)/(u+1)^2$ and its limit at infinity is zero. Since $\Phi(u)\ge1/2$, we have $w(u)\le2(u+1)\phi(u)$. Consequently

$$
C_0\le 2\bigl(1+\sqrt{2/\pi}\bigr)\lt 4. \tag{9}
$$

These inequalities also supply an integrable majorant for subsequent limits. QED.

**Lemma 2.4 (contraction and weighted rearrangement).** Let $a:\mathbb R\to\mathbb R$ be nondecreasing and continuously differentiable with $0\le a'\le1/\sigma$. For every symmetric unimodal probability density $g$,

$$
\frac1\sigma\int g(\theta)a'(\theta)w(a(\theta))\,d\theta
\le \frac1{\sigma^2}\int g(\theta)w(\theta/\sigma)\,d\theta. \tag{10}
$$

*Proof.* The superlevel sets of $g$ are centered intervals $(-r_t,r_t)$, up to endpoints and null sets; $r_t$ is finite for $t>0$ whenever the set is nonempty. Tonelli and the primitive chain rule give, for a finite $r$,

$$
\int_{-r}^r a'(\theta)w(a(\theta))\,d\theta
=\int_{a(-r)}^{a(r)}w(u)\,du
\le\int_{-r/\sigma}^{r/\sigma}w(u)\,du. \tag{11}
$$

The image interval has length at most $2r/\sigma$. A positive even decreasing function has its largest interval integral, at a prescribed length, on the centered interval: translating an off-center interval toward zero increases the integral, and adding length increases it. Integrating (11) over the level $t$ and changing variables proves (10). No inverse derivative or surjectivity of $a$ is required. QED.

*Proof of Theorem 2.1.* A continuous injective function on $\mathbb R$ is strictly monotone. Flip the output if necessary so that $p_q$ increases, and set $a=\Phi^{-1}\circ p_q$. By Lemma 2.2, $a$ is $C^1$ with $0\le a'\le1/\sigma$. Its derivative may vanish and its image may be a proper interval. Then

$$
J_{g,\sigma}(q)=\int g(\theta)a'(\theta)^2w(a(\theta))\,d\theta
\le\frac1\sigma\int g(\theta)a'(\theta)w(a(\theta))\,d\theta. \tag{12}
$$

Lemma 2.4 completes the bound. The centered threshold attains it.

For the Gaussian equality assertion, first suppose $q$ is not an upper threshold almost everywhere. The positive-derivative case of Lemma 2.2 is then strict at every point where $a'>0$. Since $a$ is $C^1$ and nonconstant, $a'>0$ on some open interval. The strictly positive Gaussian prior makes (12) strict. Thus an equality kernel must be a threshold or its complement. For a threshold at $c$, its average is the convolution of the even strictly decreasing functions $g_\tau$ and $\sigma^{-2}w(\cdot/\sigma)$, evaluated at $c$. It is uniquely maximized at $c=0$: apply the strict interval version of (11) to the Gaussian superlevel intervals, all with positive finite radius. This also handles private randomized kernels, because a non-threshold randomized kernel cannot satisfy the bathtub equality. QED.

**Corollary 2.5 (noise and prior scales).** With $r=\tau/\sigma$,

$$
J_{\tau,\sigma}(q_0)=\frac1{\sqrt{2\pi}\tau\sigma}
\int e^{-u^2/(2r^2)}w(u)\,du. \tag{13}
$$

As $r$ tends to infinity, $\tau\sigma J_{\tau,\sigma}(q_0)$ tends to $C_0/\sqrt{2\pi}$. As $r$ tends to zero, $\sigma^2J_{\tau,\sigma}(q_0)$ tends to $2/\pi$. These are exact leading limits. They follow from dominated convergence in (13) and in the equivalent expectation $\sigma^{-2}\mathbb E w(rZ)$, respectively.

# 3. An explicit negative answer without identifiability

Define the fixed deterministic encoder

$$
q_{\rm per}(x)=\boldsymbol 1\{\sin(x/\sigma)>0\}. \tag{14}
$$

Values at its countably many boundaries do not affect the experiment.

**Theorem 3.1 (periodic separation).** For all $\sigma,\tau>0$,

$$
J_{\tau,\sigma}(q_{\rm per})
\ge\frac{8}{e\pi^2\sigma^2}\bigl(1+e^{-2r^2}\bigr)
\ge\frac{8}{e\pi^2\sigma^2}. \tag{15}
$$

If $\tau\ge8\sigma$, this is strictly larger than the average information of every deterministic threshold at any location. Thus a centered halfspace is not always optimal for the unrestricted Gaussian-prior problem. Eight is an explicit sufficient scale ratio, not a claimed exact transition.

*Proof.* Gaussian convolution of the square-wave Fourier series gives absolutely and uniformly convergent series, including its derivative:

$$
\begin{aligned}
p_{\rm per}(\theta)&=\frac12+\frac2\pi\sum_{\substack{k\ge1\\ k\text{ odd}}}\frac{e^{-k^2/2}}k\sin(k\theta/\sigma),\\
p_{\rm per}'(\theta)&=\frac2{\pi\sigma}\sum_{\substack{k\ge1\\ k\text{ odd}}}e^{-k^2/2}\cos(k\theta/\sigma).
\end{aligned}\tag{16}
$$

One may derive this directly by integrating each Fourier coefficient against the periodized Gaussian; the Gaussian factors justify all termwise operations after convolution. For a centered Gaussian parameter,

$$
\mathbb E\cos(j\Theta/\sigma)\cos(k\Theta/\sigma)
=\tfrac12\{e^{-(j-k)^2r^2/2}+e^{-(j+k)^2r^2/2}\}\ge0. \tag{17}
$$

All coefficients in the derivative series are positive. Since $p(1-p)\le1/4$, keeping only the first diagonal term in $\mathbb E(p')^2$ proves (15). Every threshold is globally identifiable, so Theorem 2.1 bounds it by the centered one. Equations (9) and (13) yield $J(q_0)\lt 4/(\sqrt{2\pi}\tau\sigma)\le1/(4\sigma^2)$ for $r\ge8$, because $\sqrt{2\pi}>2$. Meanwhile $8/(e\pi^2)>1/4$ follows, for example, from $e\lt 3$ and $\pi^2\lt 10$. This proves a strict analytic separation without a numerical optimizer. QED.

**Corollary 3.2 (unbounded information ratio).** For the fixed periodic design (14), its information divided by the best threshold information is bounded below by a positive constant times $\tau/\sigma$ as $\tau/\sigma$ tends to infinity. This comparison is about Fisher information; it does not assert a corresponding improvement in estimation risk.

# 4. The optimal order of finite boundary complexity

For an integer $K\ge0$, let $\mathcal Q_K$ be the deterministic $\{0,1\}$-valued functions with at most $K$ finite jump points, constant on each complementary interval. Adjacent intervals with equal values are merged. The class has $K$ transitions, not $K$ transmitted bits and not $K$ arbitrary hidden partitions. Define

$$
V_K(\tau,\sigma)=\sup_{q\in\mathcal Q_K}J_{\tau,\sigma}(q). \tag{18}
$$

**Theorem 4.1 (all-parameter boundary order).** We have $V_0=0$. For every integer $K\ge1$ and every $\sigma,\tau>0$,

$$
\frac1{100\sigma^2}\min\{1,K\sigma/\tau\}
\le V_K(\tau,\sigma)
\le\frac4{\sigma^2}\min\{1,K\sigma/\tau\}. \tag{19}
$$

The constants in (19) are convenient universal constants, not optimal constants. In a broad Gaussian prior, a fixed positive average information fraction requires $K$ of order $\tau/\sigma$, and a separated alternating construction reaches that order. The upper-order statement is already a consequence of [KD22, Lemma 11]; the following alternative proof is included for self-contained coverage and is not claimed as a new information inequality.

**Lemma 4.2 (heat entropy identity).** For a nonconstant finite-jump binary $q$, put $p_s=G_s*q$, where $G_s$ is the centered Gaussian density of variance $s>0$, and define

$$
\begin{aligned}
E(s)&=\int h(p_s(x))\,dx,\\
F(s)&=\int\frac{p_s'(x)^2}{p_s(x)(1-p_s(x))}\,dx,\\
h(v)&=-v\log v-(1-v)\log(1-v).
\end{aligned}\tag{20}
$$

Both integrals are finite, $E$ is differentiable, $E'(s)=F(s)/2$, and $F$ is nonincreasing.

*Proof.* There are finitely many boundaries. The derivative of $p_s$ is a finite signed sum of Gaussian densities at these boundaries. Beyond the extreme boundaries, the vanishing one of $p_s$ and $1-p_s$ is asymptotic, up to positive multiplicative constants, to the Gaussian tail of the nearest extreme boundary: further boundaries have exponentially smaller contributions as $|x|$ tends to infinity. The same observation gives Gaussian bounds times polynomials for $p_s'$, $p_s''$ and their $s$ derivatives, uniformly for $s$ in each compact subinterval of $(0,\infty)$. Thus the entropy, Fisher integrand and needed derivatives are integrable, and $h'(p_s)p_s'$ vanishes at both ends. Applying the heat equation and integration by parts yields

$$
E'(s)=\frac12\int h'(p_s)p_s''
=-\frac12\int h''(p_s)p_s'^2=\frac12F(s). \tag{21}
$$

For monotonicity, $\Psi(u,v)=v^2/u+v^2/(1-u)$ is jointly convex for $0\lt u\lt 1$, as a sum of quadratic perspectives. The convolution semigroup and Jensen imply

$$
\Psi(p_{s+t}(x),p'_{s+t}(x))
\le G_t*\Psi(p_s,p_s')(x). \tag{22}
$$

Integrate using Tonelli to get $F(s+t)\le F(s)$. No probability-density normalization of $p_s$ or $1-p_s$ is assumed; these functions generally are not integrable on $\mathbb R$. QED.

**Lemma 4.3 (entropy budget per transition).** If $q$ has at most $K$ jumps, then

$$
E(s)\le K\sqrt{s}\,C_0,\qquad
F(s)\le\frac{2KC_0}{\sqrt{s}}. \tag{23}
$$

*Proof.* For each fixed Gaussian observation at location $x$, its encoded bit is the exclusive-or of its $K$ threshold indicators, with a possible constant complement. Shannon entropy is at most the joint entropy of those indicators and then at most the sum of their entropies. Integrating over $x$ gives $E(s)\le K\sqrt{s}\,H_0$, where $H_0=\int h(\Phi(u))\,du$. This integral is finite by Gaussian tails. For a single threshold $E(s)=\sqrt{s}\,H_0$ and $F(s)=C_0/\sqrt{s}$; (21) implies $H_0=C_0$. Finally, for $0\lt \epsilon\lt s$, monotonicity gives $E(s)-E(\epsilon)\ge(s-\epsilon)F(s)/2$. Since $E(\epsilon)\ge0$, letting $\epsilon$ decrease to zero proves the second bound. This argument does not need to differentiate an entropy inequality. QED.

*Upper bound in Theorem 4.1.* Lemmas 2.2 and 2.3 give $I_q\le2/(\pi\sigma^2)$, while (23) and $\sup g_\tau=1/(\sqrt{2\pi}\tau)$ give

$$
J_{\tau,\sigma}(q)\le
\min\left\{\frac2{\pi\sigma^2},\frac{2C_0K}{\sqrt{2\pi}\tau\sigma}\right\}.
\tag{24}
$$

Since $C_0\lt 4$ and $\sqrt{2\pi}>2$, this is at most the right side of (19). A stronger constant follows directly from the endpoint inequality in [KD22]; neither upper bound is an independent novelty claim.

**Lemma 4.4 (separated transitions).** Let $m\ge1$ and place transitions $t_j=4\sigma(j-(m+1)/2)$, $j=1,\ldots,m$, with alternating output values. On every interval $|\theta-t_j|\le\sigma/2$,

$$
|p_q'(\theta)|>\frac3{10\sigma},\qquad
I_q(\theta)>\frac9{25\sigma^2}. \tag{25}
$$

*Proof.* The boundary closest to $\theta$ contributes at least $\phi(1/2)/\sigma$ in absolute value. The absolute total of the other contributions is at most $2\sigma^{-1}\sum_{l\ge1}\phi(4l-1/2)$. Since

$$
\frac{\phi(4l-1/2)}{\phi(1/2)}=e^{-8l^2+2l}\le e^{-6l}, \tag{26}
$$

the difference is at least $\sigma^{-1}\phi(1/2)(1-2/(e^6-1))>3/(10\sigma)$. For completeness, $\phi(1/2)>1/3$ follows from $2\pi e^{1/4}\lt 9$: use $\pi\lt 22/7$ and $e^{1/4}\le1/(1-1/4)=4/3$. Also $e>2$ gives $1-2/(e^6-1)>61/63$, so their product is larger than $3/10$. The second inequality follows from $p(1-p)\le1/4$. QED.

*Lower bound in Theorem 4.1.* Set $r=\tau/\sigma$. For $r\ge8$, choose $m=\min\{K,\lfloor r/4\rfloor\}$. Then $m\ge\min\{K,r\}/8$. All the disjoint intervals in Lemma 4.4 lie in $[-\tau,\tau]$, so each has prior density at least $\phi(1)/\tau$. Their total length is $m\sigma$. Hence

$$
J_{\tau,\sigma}(q)\ge
\frac{9\phi(1)}{200\sigma^2}\min\{1,K/r\}
>\frac1{100\sigma^2}\min\{1,K/r\}. \tag{27}
$$

Here $\phi(1)>2/9$ follows from $2\pi e\lt 81/4$, using $e\lt 3$ and $\pi\lt 22/7$. If $0\lt r\lt 8$, use the single threshold and integrate on $|\theta|\le\min\{\sigma,\tau\}$. On that interval $I\ge w(1)/\sigma^2$ and $g_\tau\ge\phi(1)/\tau$. This gives $J\ge\phi(1)w(1)/(4\sigma^2)>1/(100\sigma^2)$, since $w(1)\ge4\phi(1)^2$ and $(2/9)^3>1/100$. This proves (19), including all small-scale and integer-budget cases. QED.

# 5. Ordinary squared-error risk and periodic ambiguity

Now let $X_i=\Theta+\sigma Z_i$, where the $Z_i$ are conditionally independent standard normals and all observations use the same $q_{\rm per}$ from (14). Conditional on $\Theta$, bits are independent. No encoder index or seed is revealed.

**Theorem 5.1 (a sample-size-independent ambiguity bound).** Put $L=2\pi\sigma$ and let $R$ be $\Theta$ modulo $L$, represented in $[-L/2,L/2)$. Let

$$
\begin{aligned}
\rho_\tau(u)&=\sum_{k\in\mathbb Z}\frac1\tau\phi((u+kL)/\tau),\\
\mathcal I(\rho_\tau)&=\int_{-L/2}^{L/2}\frac{\rho_\tau'(u)^2}{\rho_\tau(u)}\,du.
\end{aligned}\tag{28}
$$

For every integer $n\ge1$ and every estimator based on the $n$ bits, including private estimator randomization,

$$
\mathbb E(\widehat\Theta-\Theta)^2
\ge \tau^2-\tau^4\mathcal I(\rho_\tau). \tag{29}
$$

For $r=\tau/\sigma$, set $A(r)=2\sum_{k\ge1}\exp(-r^2k^2/2)$ and $D(r)=2\sum_{k\ge1}k\exp(-r^2k^2/2)$. If $A(r)\lt 1$, then

$$
\mathbb E(\widehat\Theta-\Theta)^2
\ge \tau^2\left(1-\frac{r^2D(r)^2}{1-A(r)}\right). \tag{30}
$$

In particular, for $r\ge5$ the risk is at least $0.99\tau^2$ for every $n$. This is a lower bound through an oracle that reveals $R$, not an assertion that $R$ can be recovered from the bits.

*Proof.* Periodicity gives the Markov chain $\Theta\to R\to(B_1,\ldots,B_n)$. Revealing $R$ can only reduce the optimal squared-error risk. The conditional weights of $\Theta=u+kL$ are proportional to the Gaussian density in (28), so termwise differentiation yields

$$
\begin{aligned}
\mathbb E[\Theta\mid R=u]&=-\tau^2\frac{\rho_\tau'(u)}{\rho_\tau(u)},\\
\mathbb E\operatorname{Var}(\Theta\mid R)&=\tau^2-\tau^4\mathcal I(\rho_\tau).
\end{aligned}\tag{31}
$$

All sums and differentiated sums converge uniformly on the compact period. The conditional expectation has mean zero. Equation (29) follows by the variance decomposition, and estimator randomization cannot improve on the posterior mean.

Computing Fourier coefficients of the periodized Gaussian gives

$$
\rho_\tau(u)=\frac1L\left(1+2\sum_{k\ge1}e^{-r^2k^2/2}\cos(ku/\sigma)\right). \tag{32}
$$

Thus $\rho_\tau\ge(1-A)/L$ and $|\rho_\tau'|\le D/(L\sigma)$. Integrating proves $\mathcal I(\rho_\tau)\le D^2/(\sigma^2(1-A))$, hence (30). For $r\ge5$, put $a=\exp(-r^2/2)$. Then $a\lt 1/3$, and $k^2\ge k$ yields

$$
A\le\frac{2a}{1-a},\quad D\le\frac{2a}{(1-a)^2},\quad
\frac{r^2D^2}{1-A}\le
\frac{4r^2e^{-r^2}}{(1-a)^3(1-3a)}. \tag{33}
$$

For $r\ge5$, $r^2\exp(-r^2)$ decreases and the denominator increases. A conservative entirely analytic bound uses $a\lt 2^{-12}$, $(1-a)^3(1-3a)>1/2$, and $100e^{-25}\lt 100/2^{25}$; the right side of (33) is then below $200/2^{25}\lt 1/100$. This establishes the final assertion. QED.

**Proposition 5.2 (threshold consistency in Bayes risk).** Under the same Gaussian prior, using $q_0$ for every independent observation makes the posterior-mean squared-error risk tend to zero as $n$ tends to infinity.

*Proof.* The conditional strong law makes the infinite bit frequency equal $\Phi(\Theta/\sigma)$ almost surely. Its inverse identifies $\Theta$, so $\Theta$ is measurable with respect to the infinite bit sigma-algebra. Since $\Theta$ is square integrable, conditional-expectation martingale convergence gives $\mathbb E[\Theta\mid B_1,\ldots,B_n]\to\Theta$ in $L^2$. The posterior means therefore have risks tending to zero. We do not use an unclipped inverse empirical frequency, which is infinite on all-zero or all-one finite samples. No optimal risk rate or finite-$n$ MSE optimality is claimed. QED.

# 6. A general location-noise theorem

The Gaussian argument isolates a sufficient condition that can be used for other noise laws. Let $f$ be an everywhere positive, even $C^1$ density on $\mathbb R$, with $f'\in L^1(\mathbb R)$, $f(x)\to0$ at both infinities, and $\log f$ concave. Let $F$ be its strictly increasing distribution function and suppose

$$
\begin{gathered}
\eta(x)=\frac{f(x)^2}{F(x)(1-F(x))},\qquad \eta(0)\lt \infty,\\
\eta\text{ is even and nonincreasing on }[0,\infty).
\end{gathered}\tag{34}
$$

This profile condition is explicit; it is not asserted for every log-concave density. A known scale factor can be incorporated into $f$ itself.

**Lemma 6.1 (location score constraint).** With $X=\theta+Z$, where $Z$ has density $f$ as above, $p(\theta)=\int q(x)f(x-\theta)\,dx$ is $C^1$ for bounded measurable $q$. For a binary kernel $q:\mathbb R\to[0,1]$ and every $\theta$ with $0\lt p(\theta)\lt 1$,

$$
|p'(\theta)|\le f(F^{-1}(p(\theta))). \tag{35}
$$

*Proof.* The location score $s(z)=-f'(z)/f(z)$ is nondecreasing by log-concavity. Its absolute expectation is $\int|f'|\lt \infty$. Under a fixed success probability, placing the output-one mass at the largest values of this score maximizes its expectation. The same sign comparison as (6), with $z$ replaced by $s(z)$, proves this assertion even if the score has flat intervals. The upper-tail integral $\int_c^\infty s(z)f(z)\,dz$ equals $f(c)$, because $f$ vanishes at infinity; symmetry gives $f(c)=f(F^{-1}(p))$. The lower-tail bound is identical. Translation differentiability in $L^1$ of $f$, with derivative $f'$, proves the $C^1$ convolution statement. QED.

**Theorem 6.2 (identifiable optimum for decreasing information profiles).** For every symmetric unimodal probability density $g$ and every globally identifiable measurable binary kernel under the above noise law,

$$
\int g(\theta)\frac{p'(\theta)^2}{p(\theta)(1-p(\theta))}\,d\theta
\le\int g(\theta)\eta(\theta)\,d\theta, \tag{36}
$$

and the centered threshold attains equality. The theorem asserts optimality, with no general-noise uniqueness claim.

*Proof.* After output relabeling $p$ increases. Set $a=F^{-1}\circ p$. Lemma 6.1 gives $0\le a'\le1$, and the information integrand becomes $a'^2\eta(a)$. Replace $a'^2$ by $a'$ and repeat the centered-interval layer-cake proof of Lemma 2.4 with $\sigma=1$ and $w=\eta$. Boundedness by $\eta(0)$ makes the prior integral finite even when $\eta$ itself is not integrable. A centered threshold has $p(\theta)=F(\theta)$, so equality is attained. QED.

**Example 6.3 (logistic noise).** For $F_b(x)=(1+\exp(-x/b))^{-1}$, $b>0$, its density is $f_b=F_b(1-F_b)/b$ and

$$
\eta_b(x)=\frac{F_b(x)(1-F_b(x))}{b^2}
=\frac{1}{4b^2\cosh^2(x/(2b))}. \tag{37}
$$

The assumptions of Theorem 6.2 hold: the density is positive, even and $C^1$, the derivative is integrable, $\log f_b$ is concave, and (37) decreases with $|x|$. Thus the same centered-threshold optimality holds for logistic location noise and every symmetric unimodal prior. Gaussian noise is the earlier exact equality-case example. No claim is made here for nonsymmetric priors, non-log-concave noises, or profiles violating (34).

**Theorem 6.4 (an exact criterion for universal centered-threshold optimality).** Let $f$ satisfy the positivity, symmetry, $C^1$, integrable-derivative, vanishing-tail and log-concavity assumptions at the start of this section, but do not assume (34). The following are equivalent:

1. For every symmetric unimodal probability density $g$, the centered threshold maximizes prior-averaged Fisher information over all globally identifiable measurable binary kernels.
2. The same assertion holds when competitors are restricted to deterministic thresholds and priors to the uniform densities on $[-R,R]$, for every $R>0$.
3. The profile $\eta=f^2/[F(1-F)]$ is nonincreasing on $[0,\infty)$.

Thus the profile hypothesis is an exact characterization for this universal-prior question in the stated noise class, not merely a sufficient condition. It makes no claim that one particular prior already forces the profile condition.

*Proof.* The profile is even and $C^1$, and $\eta(0)$ is finite by the assumptions on $f$. Statement 3 implies statement 1 by Theorem 6.2, and statement 1 implies statement 2 since every threshold response $F(\theta-c)$ is strictly increasing. For the reverse implication, fix $R>0$. The average information of the threshold at $c$ under the uniform prior on $[-R,R]$ is

$$
H_R(c)=\frac1{2R}\int_{-R}^{R}\eta(\theta-c)\,d\theta,
\qquad H_R''(0)=\frac{\eta'(R)}R. \tag{38}
$$

Indeed, the fundamental theorem of calculus gives $H_R'(c)=[\eta(-R-c)-\eta(R-c)]/(2R)$. Differentiation once more, using the oddness of $\eta'$, gives (38). All these differentiations are over compact intervals; no global integrability of $\eta$ or second derivative of $f$ is required. If statement 2 holds, zero is a local maximum of the $C^2$ function $H_R$, so $\eta'(R)\le0$. Since this holds for every $R>0$, statement 3 follows. QED.

**Example 6.5 (smooth log-concavity alone is insufficient).** The local failure of centered thresholds for generalized-Gaussian shapes above two is established in Farias, Moisan and Brossier [FMB13, Section V.B]. The following prior-averaged instance illustrates Theorem 6.4 and is not claimed as a new counterexample family. Let

$$
f_4(x)=c_4 e^{-x^4},\qquad
c_4=\left(\int_{\mathbb R}e^{-t^4}\,dt\right)^{-1}>0. \tag{39}
$$

This positive, even, smooth density has integrable derivative, vanishes at both infinities and has concave logarithm. Nevertheless, for every sufficiently small $R>0$, the centered threshold is a strict local minimum among shifted thresholds for the uniform prior on $[-R,R]$.

*Proof.* The normalization integral is finite and positive. For $x>0$, $|f_4'(x)|=4x^3f_4(x)$; substitution in its integral proves the derivative assumption. Also $(\log f_4)''=-12x^2\le0$. At zero, $f_4(0)=c_4$, $f_4'(0)=f_4''(0)=0$ and $F_4(0)=1/2$. Differentiating the quotient defining $\eta_4$ at zero gives

$$
\eta_4'(0)=0,\qquad \eta_4''(0)=32c_4^4>0. \tag{40}
$$

Continuity of $\eta_4''$ makes $\eta_4'(R)>0$ for all sufficiently small positive $R$. Equation (38) then gives $H_R''(0)>0$, while symmetry gives $H_R'(0)=0$. The second-derivative test proves the assertion. Each competing shifted threshold remains globally identifiable. The failure therefore comes from the information profile, not from aliasing or a loss of identifiability. QED.

# 7. Uniform stability in the original encoding kernel

Exact uniqueness does not quantify how much an almost-optimal kernel may differ from a threshold. We now prove a bound in the original observation space, uniformly over the prior-to-noise scale ratio. Throughout this section, relabel the output of an identifiable kernel so that its response is increasing. This orientation is unique. The kernel itself need not be monotone.

**Lemma 7.1 (a strengthened Gaussian profile comparison).** The function $v=w-\phi$ is positive, even, integrable and strictly decreasing on $(0,\infty)$. Moreover, $R=w/\phi$ is even and nondecreasing in absolute value.

*Proof.* The Gaussian integral identity underlying the argument is a form of the classical special value of Owen's $T$ function [OT]; we give a direct proof. Put $Q=1-\Phi$ and $h=1/w$. Then

$$
h(a)=2\int_0^1\frac{\exp((1-t^2)a^2/2)}{1+t^2}\,dt
=\frac\pi2\,\mathbb E\exp(Va^2/2), \tag{41}
$$

where $T$ has density $4/[\pi(1+t^2)]$ on $[0,1]$ and $V=1-T^2$. To verify the identity, compare $2\pi\Phi(a)Q(a)$ with $2\int_0^1e^{-a^2(1+t^2)/2}/(1+t^2)\,dt$. Both equal $\pi/2$ at zero. For $a\ge0$, both derivatives equal $-2e^{-a^2/2}\int_0^a e^{-y^2/2}\,dy$. Equality follows on the positive half-line and then on the real line by evenness. Multiplication by $e^{a^2}$ gives (41). Differentiation under the finite-interval integral is justified uniformly on compact $a$-intervals.

The bounded mixing variable satisfies

$$
0\le V\le1,\qquad \mathbb EV=2-\frac4\pi,\qquad
w(a)\ge\sqrt{\frac8\pi}\,\phi(a). \tag{42}
$$

Let $\mathbb E_a$ denote expectation tilted by $e^{Va^2/2}$. For $a>0$,

$$
\begin{aligned}
-w'(a)&=a\,w(a)\mathbb E_aV
\ge a\,w(a)\left(2-\frac4\pi\right)
\ge c_*a\phi(a),\\
c_*&=\sqrt{\frac8\pi}\left(2-\frac4\pi\right)>1.
\end{aligned}\tag{43}
$$

The tilted mean is at least the original mean because, for independent copies $V,V'$ and $t\ge0$, the expectation of $(V-V')(e^{tV}-e^{tV'})$ is nonnegative. The last strict constant inequality follows from $3\lt\pi\lt22/7$: the two factors exceed $3/2$ and $2/3$, respectively. Consequently $v'=w'+a\phi\lt0$ for $a>0$, and positivity follows directly from (42). Integrability follows from Lemma 2.3. Finally,
$R(a)=\sqrt{8/\pi}/\mathbb E e^{-(1-V)a^2/2}$ is even and nondecreasing in $|a|$. QED.

**Theorem 7.2 (a predictive-density-weighted kernel deficit).** Let $g$ be any symmetric unimodal prior density, let $\phi_\sigma(x)=\sigma^{-1}\phi(x/\sigma)$, and let $\rho=g*\phi_\sigma$ be the predictive density of the unquantized observation. Define

$$
D_g(q)=\int_{\mathbb R}g(\theta)p_q'(\theta)\,d\theta,\qquad
\Delta_g=J_{g,\sigma}(q_0)-J_{g,\sigma}(q). \tag{44}
$$

For every globally identifiable kernel in the increasing output orientation,

$$
\Delta_g\ge\frac{D_g(q_0)-D_g(q)}{\sigma}
=\frac1\sigma\int_{\mathbb R}|\rho'(x)|\,|q(x)-q_0(x)|\,dx. \tag{45}
$$

This controls the original measurable, possibly randomized encoding kernel, without a Gaussian deconvolution estimate.

*Proof.* Put $a=\Phi^{-1}\circ p_q$. As before, $0\le a'\le1/\sigma$. For a nonnegative profile $f$, abbreviate
$B_q(f)=\sigma^{-1}\int g\,a'f(a)$ and
$B_0(f)=\sigma^{-2}\int g(\theta)f(\theta/\sigma)\,d\theta$.
The centered-interval layer-cake argument of Lemma 2.4 applies to every nonnegative, even, decreasing profile. Apply it to $f=w-\phi$ using Lemma 7.1, to get $B_q(w-\phi)\le B_0(w-\phi)$. Also $J(q)\le B_q(w)$, while $J(q_0)=B_0(w)$ and $B_q(\phi)=D_g(q)/\sigma$. Subtraction gives the first inequality in (45). These finite weighted integrals require neither a positive lower bound on $a'$ nor an inverse map or full response range.

The convolution $\rho$ is even, smooth and strictly decreasing on $(0,\infty)$. Indeed, express $g$ by its centered-interval superlevel sets. Convolution of $\boldsymbol1_{[-r,r]}$ with $\phi_\sigma$ has derivative
$\sigma^{-1}[\phi((x+r)/\sigma)-\phi((x-r)/\sigma)]\lt0$
when $x,r>0$. The interchange of the layer integral and differentiation is valid since
$\int g(\theta)|\phi_\sigma'(x-\theta)|\,d\theta$ is finite. Integrability of $g$ makes the relevant level intervals finite for almost every positive level, and positive total mass makes the decrease strict.

We also have $\rho'\in L^1$ and $\rho(x)\to0$ at both infinities. Fubini yields
$D_g(q)=-\int q(x)\rho'(x)\,dx$ and $D_g(q_0)=\rho(0)$.
On each half-line the sign of $\rho'$ is the opposite of the sign of $x$, whereas $q-q_0$ has that same opposite sign or is zero. Thus
$-\int(q_0-q)\rho'=\int|\rho'||q-q_0|$, proving the identity in (45). All Fubini steps are absolutely integrable because $q$ is bounded and $\|\rho'\|_1\le\|\phi_\sigma'\|_1$. QED.

**Theorem 7.3 (all-scale predictive $L^1$ stability).** Let $\sigma,\tau>0$, let $s=(\sigma^2+\tau^2)^{1/2}$, and let $X$ have the predictive law $N(0,s^2)$. For every globally identifiable measurable binary kernel, use the increasing output orientation and set
$d_s=\mathbb E|q(X)-q_0(X)|$, $J_0=J_{\tau,\sigma}(q_0)$ and
$\delta=(J_0-J_{\tau,\sigma}(q))/J_0$. Then

$$
d_s^2\le\frac{2C_0}{\pi}\,\delta,
\qquad
d_s\le\sqrt{\frac8\pi}\,\sqrt{\delta}. \tag{46}
$$

The same bounds hold for the minimum distance over both output labelings. The constants do not depend on $\tau/\sigma$. The exponent $1/2$ is optimal, as specified in Proposition 7.4; neither displayed constant is asserted best.

*Proof.* Here $\rho$ is the $N(0,s^2)$ density, so $D_0:=D_g(q_0)=1/(s\sqrt{2\pi})$ and
$D_0-D_g(q)=s^{-2}\mathbb E[|X||q(X)-q_0(X)|]$.
Write $e(x)=|q(x)-q_0(x)|\in[0,1]$, $d=\mathbb E e(X)$ and $Z=X/s$. Since
$\mathbb P(|Z|\le t)\le2\phi(0)t$, Tonelli and the bound $e\le1$ give

$$
\begin{aligned}
\mathbb E[|Z|e(sZ)]
&\ge\int_0^{d/[2\phi(0)]}(d-2\phi(0)t)\,dt
=\frac{d^2}{4\phi(0)},\\
\frac{D_0-D_g(q)}{D_0}&\ge\frac\pi2\,d^2.
\end{aligned}\tag{47}
$$

To compare $D_0$ with $J_0$, put $r=\tau/\sigma$ and $b=r/\sqrt{1+r^2}\lt1$. Completing the square in the product of Gaussian densities gives

$$
\frac{\sigma J_0}{D_0}
=\mathbb E_{U\sim N(0,b^2)}R(U)
\le\mathbb E_{Z\sim N(0,1)}R(Z)
=\int_{\mathbb R}w(u)\,du=C_0. \tag{48}
$$

The inequality follows by coupling $U=bZ$ and using the even monotonicity of $R$ from Lemma 7.1. Its integrability follows from $C_0\lt4$. Combining (45), (47) and (48) gives the first bound in (46), and $C_0\lt4$ gives the second, including the zero-deficit case. QED.

**Proposition 7.4 (sharp stability exponent).** For any fixed positive $\sigma,\tau$, no estimate $d_s\le C\delta^\alpha$ with finite $C$ and $\alpha>1/2$ holds over all identifiable kernels, even if one restricts to deterministic thresholds and minimizes distance over output labels.

*Proof.* Take $q_t(x)=\boldsymbol1\{x\ge t\}$ and let
$k(x)=\sigma^{-2}w(x/\sigma)$. Write $J(t)=\int g_\tau(x)k(x-t)\,dx$. The function $J$ is even and twice continuously differentiable: one can differentiate the Gaussian density instead of $k$, whose integrability was proved earlier. Integration by parts once gives
$J''(0)=\int g_\tau''k=-\int g_\tau'k'\lt0$.
For $x>0$, both $g_\tau'$ and $k'$ are strictly negative; for $x\lt0$ both are strictly positive. The integral is finite and the boundary term vanishes because (43) also gives $|w'(u)|\le|u|w(u)$, and the bound in Lemma 2.3 supplies Gaussian tails. Hence, as $t\to0$,

$$
\begin{aligned}
d_s(q_t,q_0)&=\left|\Phi(t/s)-\frac12\right|
=\frac{\phi(0)}s|t|+O(|t|^3),\\
\frac{J_0-J(t)}{J_0}&=-\frac{J''(0)}{2J_0}t^2+o(t^2).
\end{aligned}\tag{49}
$$

The leading coefficients are strictly positive. Dividing the first line by the $\alpha$ power of the second diverges if $\alpha>1/2$. The complementary-label distance tends to one, so minimizing over labels leaves the same example. QED.

The score-weighted estimate (45) holds for every symmetric unimodal prior; the unweighted predictive $L^1$ estimate (46) uses the Gaussian prior. No universal unweighted extension to arbitrary priors or other noises is asserted. These are information-deficit stability statements, not optimal finite-sample squared-error guarantees.

# 8. Scope of the binary information results

The main design theorem concerns a complete fixed-channel class. Its assumption is global injectivity of the Bernoulli response, not a local nonzero derivative, not a monotone encoding rule, and not unbiasedness or efficiency of a chosen estimator. This distinguishes it from threshold-only optimization and from a Cramér–Rao achievability claim.

The periodic construction settles the unrestricted halfspace question but leaves the exact unconstrained optimum unknown. Equation (19) identifies the boundary-count order, not the best constants, exact finite-$K$ optimizers, or a minimax MSE rate. The periodic oracle bound is compatible with successful nonmonotone quantization using heterogeneous projections, side information, publicly known random dithers, multiple frequencies, or adaptive samples: those protocols are outside the fixed common binary experiment in (1).

The binary results above do not determine the first prior-scale ratio where a threshold loses unconstrained optimality. It does not prove that the sign of a sine is the optimal unrestricted encoder, nor does it transfer the identifiable-class result to a vector-valued parameter. A scalar counterexample suffices to reject the general unrestricted halfspace assertion; the exact identifiable optimum proved here is scalar.

The written derivations and finite numerical diagnostics are separate evidence. Numerical integration is used only to illustrate the bounds, not to establish the continuum inequalities. No proof-assistant source or kernel compilation accompanies this version; full formal verification remains separate work.


The next sections extend the study to unrestricted maximizing kernels, actual threshold risk, and a homogeneous ternary channel. Their separate assumptions and quantifiers are stated with each theorem.

# 9. Unrestricted optimizers and infinite boundary complexity

## 9.1. Statements and normalization

We first normalize the observation noise to variance one. Let $\phi$ and $\Phi$ denote the standard Gaussian density and distribution function, put $Q=1-\Phi$, and write $g_\tau(\theta)=\phi(\theta/\tau)/\tau$ for the Gaussian prior density. For a measurable kernel $q:\mathbb R\to[0,1]$, define

$$
p_q=\phi*q,\qquad
I_q=\frac{(p_q')^2}{p_q(1-p_q)},\qquad
J_\tau(q)=\int_{\mathbb R}g_\tau(\theta)I_q(\theta)\,d\theta.
$$

For the two degenerate constant kernels, set $I_q=0$. Let

$$
F(\tau)=\sup_{0\le q\le1}J_\tau(q),\qquad
V_K(\tau)=\sup_{q\in\mathcal Q_K}J_\tau(q),
$$

where $\mathcal Q_K$ is the class of deterministic step kernels with at most $K$ finite transitions, constant on each complementary interval. Values at individual transition points are immaterial. The unrestricted class in $F$ includes private randomization and imposes no injectivity requirement on $p_q$.

**Theorem 9.1 (attainment and local structure).** For every $\tau>0$, the supremum $F(\tau)$ is attained. Every maximizing kernel is deterministic almost everywhere. More precisely, each maximizer agrees almost everywhere with the indicator of the positive-sign set of a nonzero real-analytic function. In particular, it has only finitely many transitions in each bounded interval.

**Theorem 9.2 (strict boundary hierarchy above the noise scale).** For every $\tau>1$ in the unit-noise normalization, the following statements hold.

1. A nonconstant measurable binary kernel that is identically zero or identically one almost everywhere on some right-hand or left-hand half-line cannot maximize $J_\tau$.
2. Every unrestricted maximizer has infinitely many actual transitions tending to $+\infty$ and infinitely many tending to $-\infty$, while retaining the local finiteness of Theorem 9.1.
3. For every integer $K\ge0$, the value $V_K(\tau)$ is attained, and

$$
0=V_0(\tau)\lt V_1(\tau)\lt V_2(\tau)\lt \cdots\lt F(\tau),
\qquad
\lim_{K\to\infty}V_K(\tau)=F(\tau).
$$

Thus no finite deterministic boundary budget attains the unrestricted optimum when the Gaussian prior is wider than the observation noise. Before normalization, the condition is $\tau>\sigma$. The centered threshold remains the exact optimizer in the globally identifiable binary class; Theorem 9.2 concerns the unconstrained class.

**Theorem 9.3 (two-boundary improvement).** Put

$$
q_0(x)=\mathbf1_{[0,\infty)}(x),\qquad
q_T(x)=\mathbf1_{[0,T)}(x).
$$

For every fixed $\tau>1$, as $T\to\infty$,

$$
J_\tau(q_T)-J_\tau(q_0)
\sim
\frac{T}{\sqrt{2\pi}(1+\tau^2)^{3/2}}
\exp\!\left(-\frac{T^2}{2(1+\tau^2)}\right).
\tag{9.1}
$$

In particular, the difference is strictly positive for all sufficiently large $T$. The improvement holds at every prior-to-noise ratio strictly greater than one and uses only two thresholds. It sharpens the sufficient ratio eight for the explicit periodic comparison in Section 3. It does not establish that one is the global transition ratio: unrestricted threshold optimality for $\tau\le1$ is not asserted.

For observation noise standard deviation $\sigma>0$, apply the normalized statement at $\tau/\sigma$ and $T/\sigma$, and multiply the information by $\sigma^{-2}$. Consequently, for every fixed $\tau>\sigma$,

$$
J_{\tau,\sigma}(q_T)-J_{\tau,\sigma}(q_0)
\sim
\frac{T}{\sqrt{2\pi}(\sigma^2+\tau^2)^{3/2}}
\exp\!\left(-\frac{T^2}{2(\sigma^2+\tau^2)}\right).
\tag{9.2}
$$

**Corollary 9.4 (arbitrarily small predictive perturbations).** Let $s^2=\sigma^2+\tau^2$ and

$$
d_T=\mathbb E_{X\sim N(0,s^2)}|q_T(X)-q_0(X)|=Q(T/s).
$$

For every fixed $\tau>\sigma$,

$$
\frac{J_{\tau,\sigma}(q_T)-J_{\tau,\sigma}(q_0)}
{d_T\log(1/d_T)}\longrightarrow\frac2{s^2}.
$$

Thus the centered threshold has strictly better unrestricted competitors in every predictive $L^1$ neighborhood. This is a constructive local-instability statement, not a sharp global continuity bound over all pairs of kernels.

*Proof.* Mills equivalence gives $d_T\sim s\phi(T/s)/T$ and $\log(1/d_T)\sim T^2/(2s^2)$. Substitute these expressions and (9.2). QED.

## 9.2. Score bounds and integrability

The Gaussian score rearrangement from Section 2, with its prior attribution to [BHO18], gives

$$
|p_q'|\le\phi\!\left(\Phi^{-1}(p_q)\right),\qquad
I_q\le w\!\left(\Phi^{-1}(p_q)\right)\le\frac2\pi,
\qquad
w(u)=\frac{\phi(u)^2}{\Phi(u)Q(u)}.
\tag{9.3}
$$

The profile $w$ is even, decreases on the positive half-line, and satisfies

$$
w(u)\le2(1+|u|)\phi(u),\qquad
\frac{w(u)}{\phi(u)}\sim|u|\quad(|u|\to\infty).
\tag{9.4}
$$

The upper bound follows from the Mills inequality used in Section 2. The asymptotic follows from $Q(u)\sim\phi(u)/u$ as $u\to\infty$ and evenness. In particular, $w(\Phi^{-1}(p))\to0$ as $p$ approaches either endpoint of $[0,1]$.

**Lemma 9.5 (score ratios for a fixed nontrivial kernel).** Suppose $q$ is neither zero nor one almost everywhere. There is a finite constant $C_q$ such that, for every $\theta\in\mathbb R$,

$$
\frac{|p_q'(\theta)|}{p_q(\theta)(1-p_q(\theta))}
\le C_q(1+|\theta|),\qquad
\frac{|p_q''(\theta)|}{p_q(\theta)(1-p_q(\theta))}
\le C_q(1+\theta^2).
\tag{9.5}
$$

The same bounds hold uniformly for $q_\epsilon=(1-\epsilon)q+\epsilon r$, where $0\le\epsilon\le1/2$ and $r:\mathbb R\to[0,1]$ is any measurable kernel.

*Proof.* Choose $M>0$ so that

$$
m_1=\int_{-M}^{M}q(x)\,dx>0,
\qquad
m_0=\int_{-M}^{M}(1-q(x))\,dx>0.
$$

The probabilities $p_q(\theta)$ and $1-p_q(\theta)$ are bounded below by $m_1\phi(|\theta|+M)$ and $m_0\phi(|\theta|+M)$, respectively. Therefore the logarithms of their reciprocals are at most $C_q(1+\theta^2)$.

For any measurable $v:\mathbb R\to[0,1]$ with Gaussian mass $h=\int v\phi>0$, Gaussian tail truncation gives

$$
\frac{\int_{\mathbb R}z^2v(z)\phi(z)\,dz}{h}
\le C\{1+\log(1/h)\}.
\tag{9.6}
$$

Indeed, split at $L=\sqrt{2\log(2/h)}$. The central contribution is at most $hL^2$, and the second moment on both tails is
$2[L\phi(L)+Q(L)]\le Ch(1+L^2)$.
Cauchy--Schwarz gives the corresponding first absolute moment bound. Apply these bounds to $v(z)=q(\theta+z)$ and to $1-v(z)$. The identities

$$
p_q'(\theta)=\int zq(\theta+z)\phi(z)\,dz,
\qquad
p_q''(\theta)=\int(z^2-1)q(\theta+z)\phi(z)\,dz
$$

show that each derivative divided by $p_q$ or by $1-p_q$ has the required polynomial bound. Summing those bounds and using
$1/[p(1-p)]=1/p+1/(1-p)$ proves (9.5). For $q_\epsilon$, the two compact masses are at least $m_1/2$ and $m_0/2$, so the same constants can be chosen uniformly in $\epsilon$ and $r$. QED.

## 9.3. Attainment and analytic switching

*Proof of Theorem 9.1.* The feasible set $\{q\in L^\infty(\mathbb R):0\le q\le1\}$ is weak-* compact. Its weak-* topology is metrizable because $L^1(\mathbb R)$ is separable. If $q_n$ converges weak-* to $q$, testing against translated $\phi$ and $\phi'$ yields pointwise convergence of $p_{q_n}$ and $p_{q_n}'$. Where the limiting probability belongs to $(0,1)$, the information integrands converge by their defining formula. Where the limiting probability is zero or one, (9.3) forces the information to tend to zero. The bound $I_q\le2/\pi$ and dominated convergence under $g_\tau$ therefore give $J_\tau(q_n)\to J_\tau(q)$. Thus $F(\tau)$ is attained. It is strictly positive because a threshold has positive information.

Fix a maximizer $q$ and abbreviate $p=p_q$, $v=p(1-p)$ and $g=g_\tau$. It cannot be constant, since constant kernels have zero information. For a feasible direction $h=r-q$, the right directional derivative is

$$
\left.\frac d{d\epsilon}J_\tau(q+\epsilon h)\right|_{0+}
=\int_{\mathbb R}F_q(\theta)(\phi*h)(\theta)\,d\theta
=\int_{\mathbb R}H_q(x)h(x)\,dx,
\tag{9.7}
$$

where

$$
F_q=-2g'\frac{p'}v-2g\frac{p''}v
     +g(1-2p)\frac{(p')^2}{v^2},
\qquad H_q=\phi*F_q.
\tag{9.8}
$$

The uniform version of Lemma 9.5 justifies differentiation under the prior integral. The coefficients of the first derivatives of $(p')^2/[p(1-p)]$ are bounded by $C_q(1+\theta^2)$, while $\phi*h$ and $\phi'*h$ are bounded. The integration by parts producing (9.8) has no boundary term because a Gaussian times a polynomial tends to zero at both infinities. Lemma 9.5 also yields

$$
|F_q(\theta)|\le C_{q,\tau}g_\tau(\theta)(1+\theta^2).
\tag{9.9}
$$

Consequently $H_q$ is integrable and real analytic. More explicitly, its Gaussian convolution extends holomorphically to every bounded complex strip; (9.9) supplies an integrable majorant locally uniformly in the complex argument.

The function $H_q$ is not identically zero. Otherwise injectivity of Gaussian convolution on $L^1$ would imply $F_q=0$. Define $u=2\arcsin\sqrt p$, so $0\lt u\lt \pi$. Direct differentiation gives

$$
F_q=-\frac{2(gu')'}{\sqrt{p(1-p)}}.
\tag{9.10}
$$

Hence $gu'$ is constant. The boundedness of $u$, together with the divergence of $\int 1/g$ on each half-line, forces that constant to be zero. Thus $p$ is constant. Gaussian convolution is injective on bounded functions viewed as tempered distributions, so $q$ is constant, contradicting the positive maximum.

Optimality and (9.7) imply $\int H_q(r-q)\le0$ for every feasible $r$. Taking $r=\mathbf1_{\{H_q>0\}}$ makes the integrand nonnegative and forces $q=1$ almost everywhere on $\{H_q>0\}$ and $q=0$ almost everywhere on $\{H_q\lt 0\}$. The zero set of a nonzero real-analytic function has measure zero and is locally finite. Its sign can therefore change only finitely many times on each bounded interval. This proves Theorem 9.1. QED.

## 9.4. Separation of two distant boundaries

We next prove Theorem 9.3 directly. Let $T\ge2$ and, for the duration of this computation, write

$$
a=\phi(\theta),\quad b=\phi(T-\theta),\quad
A=\Phi(\theta),\quad L=Q(\theta),\quad R=Q(T-\theta).
$$

For $q_T=\mathbf1_{[0,T)}$, we have $p_T=A-R$ and $p_T'=a-b$. On the half-line $\theta\le T/2$, one has $b\le a$ and

$$
0\le I_{q_0}(\theta)-I_{q_T}(\theta)
\le C(1+|\theta|)^2\phi(T-\theta).
\tag{9.11}
$$

To prove the first inequality, put $x=b/a$ and $y=R/A$. The reverse Gaussian hazard $h=\phi/\Phi$ is strictly decreasing: differentiation gives
$h'(u)=-h(u)[u+h(u)]\lt 0$.
For $u\ge0$ the last sign is immediate; for $u\lt 0$, the Mills bound $\Phi(u)\lt \phi(u)/(-u)$ gives $h(u)>-u$. It follows that $b/R\ge a/A$, and hence $x\ge y$. Since $x\le1$,

$$
\frac{I_{q_T}}{I_{q_0}}
=\frac{(1-x)^2}{(1-y)(1+R/L)}\le1.
$$

For the upper bound in (9.11), replace $A-R$ by $A$ in the denominator of $I_{q_T}$. Subtraction then gives

$$
I_{q_0}-I_{q_T}
\le\frac{a^2R}{AL^2}+\frac{2ab}{AL}.
\tag{9.12}
$$

Mills bounds imply $a/(AL)=a/A+a/L\le C(1+|\theta|)$ and $a/L\le C(1+\theta_+)$, where $\theta_+=\max\{\theta,0\}$. Also $T-\theta\ge T/2\ge1$ implies $R\le b/(T-\theta)\le b$. These bounds prove (9.11).

The interval response is invariant under $\theta\mapsto T-\theta$, and its derivative changes sign. Thus, for $\theta\ge T/2$,

$$
0\le w(\theta-T)-I_{q_T}(\theta)
\le C(1+|T-\theta|)^2\phi(\theta).
\tag{9.13}
$$

Define
$J_{\mathrm{shift}}(T)=\int g_\tau(\theta)w(\theta-T)\,d\theta$.
Split the prior integral at $T/2$, apply (9.11)--(9.13), and include the two omitted threshold tails. For every fixed $\tau>1$ this gives

$$
\begin{aligned}
J_\tau(q_T)&=J_\tau(q_0)+J_{\mathrm{shift}}(T)-E_\tau(T),\\
0\le E_\tau(T)&\le C_\tau(1+T)^3e^{-A_\tau T^2},
\qquad A_\tau=\frac{1+\tau^{-2}}8.
\end{aligned}
\tag{9.14}
$$

For completeness, the Gaussian exponents in this estimate can be obtained explicitly. Products $g_\tau(\theta)\phi(\theta)$ integrated over $\theta\ge T/2$ have exponent at least $A_\tau T^2$. For the products $g_\tau(\theta)\phi(T-\theta)$ on $\theta\le T/2$, the unconstrained Gaussian center and variance after completing the square are

$$
\mu_T=\frac{\tau^2T}{1+\tau^2}>T/2,
\qquad v^2=\frac{\tau^2}{1+\tau^2}.
$$

The completed square supplies a factor $\exp[-T^2/(2(1+\tau^2))]$ and a Gaussian left-tail factor at distance $\mu_T-T/2$. Their combined exponent is exactly $A_\tau T^2$. The prefactors in (9.11)--(9.13) and (9.4) have degree at most two. Gaussian tail moment bounds therefore give $C_\tau(1+T)^3e^{-A_\tau T^2}$ for their integrals. The constants need not remain bounded as $\tau\downarrow1$.

Put $s^2=1+\tau^2$. Another completion of the square gives the exact identity

$$
J_{\mathrm{shift}}(T)
=g_s(T)\,\mathbb E\!\left[\frac{w(U_T)}{\phi(U_T)}\right],
\qquad U_T=\frac{T}{s^2}+vZ,
\qquad Z\sim N(0,1).
\tag{9.15}
$$

By (9.4), the expectation divided by $T$ tends to $1/s^2$. The bound $w(u)/\phi(u)\le2(1+|u|)$ justifies dominated convergence after division by $T$. Consequently

$$
J_{\mathrm{shift}}(T)
\sim\frac{T}{\sqrt{2\pi}s^3}e^{-T^2/(2s^2)}.
\tag{9.16}
$$

Finally,

$$
A_\tau-\frac1{2(1+\tau^2)}
=\frac{(\tau^2-1)^2}{8\tau^2(1+\tau^2)}>0.
\tag{9.17}
$$

Thus the error in (9.14) is exponentially smaller than the leading term (9.16). This proves (9.1). Rescaling gives (9.2) and completes the proof of Theorem 9.3. QED.

## 9.5. Tail surgery for an eventually constant binary kernel

Let $q$ be a nonconstant measurable binary kernel and suppose $q=1$ almost everywhere on $[a,\infty)$. For $T>a$, set

$$
q_T=q-\mathbf1_{[T,\infty)}.
$$

This is still an admissible binary kernel. We show that $J_\tau(q_T)>J_\tau(q)$ for all sufficiently large $T$ whenever $\tau>1$. Kernels equal to zero in the right tail are handled by output complementation, which preserves information. Left-tail constants are handled by reflection, which preserves the centered Gaussian prior.

Write $p=p_q$, $d=p'$, $R=Q(T-\theta)$, $b=\phi(T-\theta)$ and $D=d/[p(1-p)]$. Since $p_T=p-R$ and $p_T'=d-b$, denominator comparison gives

$$
[I_q-I_{q_T}]_+\le D^2R+2|D|b.
\tag{9.18}
$$

Indeed, $I_{q_T}\ge(d-b)^2/[p(1-p+R)]$. Subtract this lower bound from $I_q$ and drop the nonpositive term containing $-b^2$. The resulting first term is at most $d^2R/[p(1-p)^2]\le D^2R$, and the cross term is at most $2|D|b$, proving (9.18).

Let $h_T=(T+a)/2$. For sufficiently large $T$, Lemma 9.5 and the bound $R\le b$ on $\theta\le h_T$ imply

$$
[I_q(\theta)-I_{q_T}(\theta)]_+
\le C_q(1+|\theta|)^2\phi(T-\theta)
\qquad(\theta\le h_T).
\tag{9.19}
$$

On $\theta\ge h_T$, the original failure probability and the derivative of the success probability satisfy

$$
r:=1-p\le Q(\theta-a),\qquad
0\lt d\le\phi(\theta-a).
\tag{9.20}
$$

Here $1-q$ is supported in $(-\infty,a]$, and $\theta>a$. In particular,
$d=\int_{x\le a}(\theta-x)(1-q(x))\phi(x-\theta)\,dx$.
Cauchy--Schwarz applied to this integral, together with $p\ge\Phi(\theta-a)\ge1/2$, gives

$$
I_q(\theta)
\le2\int_{\theta-a}^{\infty}u^2\phi(u)\,du
\le C(1+\theta-a)\phi(\theta-a).
\tag{9.21}
$$

Compare $q_T$ with the lower threshold $\mathbf1_{(-\infty,T)}$, whose response is $1-R$ and whose information is $w(\theta-T)$. The kernel $q_T$ removes from this threshold precisely the function $1-q$ on $(-\infty,a]$. The algebra of (9.18), followed by (9.20), yields

$$
[w(\theta-T)-I_{q_T}(\theta)]_+
\le C(1+|T-\theta|)^2\phi(\theta-a)
\qquad(\theta\ge h_T).
\tag{9.22}
$$

In detail, the bound before invoking (9.20) is $D_T^2r+2|D_T|d$, where

$$
|D_T|=\frac{\phi(T-\theta)}{\Phi(T-\theta)Q(T-\theta)}
\le C(1+|T-\theta|).
$$

For sufficiently large $T$, one has $\theta-a\ge1$ on the region in question, so $Q(\theta-a)\le\phi(\theta-a)$. This proves (9.22).

Split the prior integral at $h_T$ and use (9.19), (9.21) and (9.22). The contribution on the right is bounded below by the shifted-threshold contribution minus the two errors in (9.21) and (9.22); the negative contribution on the left is bounded by (9.19). Adding back the omitted left tail of $J_{\mathrm{shift}}(T)$ gives

$$
J_\tau(q_T)-J_\tau(q)
\ge J_{\mathrm{shift}}(T)
-C_{q,\tau}(1+T)^m
 \exp\!\left(-A_\tau T^2+C_{q,\tau}T\right),
\tag{9.23}
$$

where a fixed finite integer $m$ suffices; one may take $m=4$. To verify this estimate, the four error integrals are the Gaussian tail products used in (9.14), with the splitting point shifted by $a/2$ and, in two terms, one Gaussian factor shifted by $a$. Such fixed shifts change the exponent by at most a quantity linear in $T$. Since $\tau>1$, the center of $g_\tau(\theta)\phi(T-\theta)$ remains strictly to the right of $h_T$ for all sufficiently large $T$. The same Gaussian tail moment calculation therefore applies.

By (9.17), every error in (9.23) is exponentially smaller than the positive term in (9.16). In particular,

$$
\liminf_{T\to\infty}
\frac{J_\tau(q_T)-J_\tau(q)}{J_{\mathrm{shift}}(T)}\ge1.
$$

The tail surgery strictly improves $q$ for all sufficiently large $T$. The two degenerate constant kernels are also strictly inferior to a threshold. This proves the first assertion of Theorem 9.2.

## 9.6. Strict boundary budgets and infinite tails

For each finite $K$, compactify the ordered transition parameters to $[-\infty,\infty]^K$ and include both possible initial binary values. Coincident transitions cancel. A transition sent to infinity disappears, while a transition sent to negative infinity can change the initial value. Every parameter limit therefore represents a kernel with at most $K$ finite transitions. The corresponding kernels converge pointwise almost everywhere, so their convolutions and derivatives converge pointwise. Equation (9.3) and dominated convergence imply convergence of $J_\tau$. Thus $V_K(\tau)$ is attained.

For $K\ge1$, a maximizing kernel in $\mathcal Q_K$ is nontrivial because $V_K\ge V_1>0$. Place one new boundary $T$ beyond all of its existing boundaries and apply Section 9.5. The resulting kernel has at most $K+1$ boundaries and strictly greater information when $\tau>1$. Hence $V_{K+1}>V_K$. For $K=0$, strictness follows from positive threshold information.

Every unrestricted maximizer from Theorem 9.1 must have actual sign changes arbitrarily far to the right and to the left. Otherwise its local finiteness would make it constant on one tail, contradicting Section 9.5. Thus no unrestricted maximizer belongs to $\mathcal Q_K$ for any finite $K$. Since $V_K$ is attained, it follows that $V_K\lt F$.

Finally, approximate a deterministic unrestricted maximizer in local $L^1$ by indicators of finite unions of bounded intervals, using larger and larger bounded domains. Gaussian tails control the convolution outside those domains, so the success probabilities and their derivatives converge pointwise. Equation (9.3) again implies convergence of the information integrals. The approximants have finite, possibly growing boundary counts. Because $V_K$ is nondecreasing, its limit must be $F$. This completes the proof of Theorem 9.2. QED.

## 9.7. Relation to prior methods and remaining questions

The Gaussian score rearrangement and pointwise one-bit information bound are attributed to [BHO18]. Score-function quantizer design [VTS06] and Bayesian variational conditions [VHCV14] are also established methods. Weak-* compactness and an analytic first variation are used here to obtain attainment and the local structure of every maximizer; a stationary variational equation alone is not treated as a sufficient condition for global optimality.

The tail-surgery calculation gives an exact two-threshold asymptotic and forces a strict hierarchy for every finite boundary budget when $\tau>\sigma$. Together with attainment, it implies that every unrestricted optimizer has infinitely many transitions in both tails. The local-instability conclusion remains distinct from the stability theorem for globally identifiable binary kernels.

These results do not determine $F(\tau)$, the broad-prior constant $\Gamma$, the optimal transition locations, the rate $F-V_K$, or whether the broad-prior optimum is attained at a finite period. They do not prove unrestricted centered-threshold optimality when $\tau\le\sigma$, and they do not establish a sharp global transition at equality.

# 10. Sharp Bayes-risk phases for a repeated Gaussian threshold

## 10.1. Model and risk theorem

Let $\Theta\sim N(0,\tau^2)$, $\sigma>0$, and conditionally independently observe
$$
 B_i=\mathbf1\{\Theta+\sigma Z_i\ge0\},\qquad Z_i\sim N(0,1),\quad i=1,\dots,n.
$$
Let $R_n(\tau,\sigma)$ be the ordinary squared-error Bayes risk over all estimators based on the bits. Put
$$
 r=\tau/\sigma,\qquad \alpha=r^{-2},\qquad b_n=\Phi^{-1}(1-1/n)\quad(n>2).
$$

**Theorem 10.1 (three phases of actual posterior risk).** For fixed positive $\tau,\sigma$ and $n\to\infty$:

- If $r\lt 1$,
$$
 nR_n\longrightarrow A_{\tau,\sigma}:=
 \sigma^2\int_{\mathbb R}\frac{\phi(u/r)}r
 \frac{\Phi(u)\Phi(-u)}{\phi(u)^2}\,du\lt \infty. \tag{10.1}
$$
- If $r=1$,
$$
 R_n\sim \sigma^2\frac{\log\log n}{n}. \tag{10.2}
$$
- If $r>1$, so $0\lt \alpha\lt 1$,
$$
 R_n\sim
 \frac{2\sigma^2}{r}(2\pi)^{(\alpha-1)/2}
 \frac{\pi\Gamma(\alpha)}{\alpha\sin(\pi\alpha)}
 n^{-\alpha}b_n^{\alpha-3}. \tag{10.3}
$$

Thus the logarithmic factor in the third phase is $(\log n)^{(\alpha-3)/2}$. This is not uniform as $r\to1$. Constants diverging at that boundary are consistent with its different rate.

**Prior-work boundary.** The critical law (10.2) is a Bayes-model identification of an existing Gaussian order-statistic/Wasserstein asymptotic, not a new tail mechanism. Berthet–Fort [BF20], Theorem 1 and Remark 4, give the corresponding one- and two-sample transport rates; their Lemma 8 also develops gamma-based Gaussian endpoint order-statistic asymptotics. The full author preprint was read. The complete prior/noise classification, the noncritical endpoint constant, and the operational comparison must be assessed separately. The exact connection is given in Section 10.5.

## 10.2. Exact transformed-binomial reduction

Set $U=\Theta/\sigma$, $P=\Phi(U)$, $K=\sum_iB_i$, and $t(p)=\Phi^{-1}(p)$. The prior density of $P$ is
$$
 h_r(p)=r^{-1}\exp\{(1-\alpha)t(p)^2/2\},\quad0\lt p\lt 1. \tag{10.4}
$$
It is symmetric and integrates to one. With
$$
 W_{n,k}=\Pr(K=k)\operatorname{Var}(U\mid K=k),
$$
the exact posterior-mean identity is
$$
 R_n=\sigma^2\sum_{k=0}^nW_{n,k}. \tag{10.5}
$$
There is no conditional-unbiasedness or efficiency assumption. Define
$$
 H_r(p)=h_r(p)\frac{p(1-p)}{\phi(t(p))^2}. \tag{10.6}
$$

## 10.3. Uniform interior posterior calculation

We prove the uniform relation
$$
 \lim_{M\to\infty}\sup_{n\ge2M}\sup_{M\le k\le n-M}
 \left|\frac{n^2W_{n,k}}{H_r(k/n)}-1\right|=0. \tag{10.7}
$$
This allows $k/n$ to approach an endpoint, provided the smaller count tends to infinity.

Write $p(s)=e^s/(1+e^s)$ and $F(s)=t(p(s))$. Differentiation gives
$$
 F'(s)=\frac{p(1-p)}{\phi(F(s))},\qquad
 (\log F')'=1-2p+FF'. \tag{10.8}
$$
Mills' inequality gives $|FF'|\le1$: for $F>0$, use $1-p\le\phi(F)/F$, and reflect for $F\lt 0$. Thus
$$
 |(\log F')'|\le2,\qquad
 |(\log h_r(p(s)))'|\le |1-\alpha|. \tag{10.9}
$$

Let $Q_{a,b}$ be Beta with $a=k+1,b=n-k+1$, and take its logit variable $S$. Its density is proportional to $e^{as}/(1+e^s)^{a+b}$. At its mode $s_0=\log(a/b)$, the curvature is $c=ab/(a+b)$. For $z=S-s_0$, the negative log-density difference is
$$
 V(z)=(a+b)\log\frac{b+ae^z}{a+b}-az,\qquad
 V''(z)=\frac{(a+b)ab e^z}{(b+ae^z)^2}.
$$
On $|z|\le1$, $e^{-3}c\le V''(z)\le e^3c$. Convexity and the slopes at $\pm1$ imply
$$
 V(z)\ge c_1c\min\{z^2,|z|\} \tag{10.10}
$$
with universal $c_1>0$. The normalizer is comparable to $c^{-1/2}$, using this lower bound and the quadratic upper bound near zero.

The true posterior is this beta law tilted by $h_r(p(s))$. By (10.9), the tilt relative to its value at $s_0$ is between $e^{-C|z|}$ and $e^{C|z|}$ for fixed $C=|1-\alpha|$. For large $\min(a,b)$, these factors can be absorbed into the tail bound (10.10). For every fixed $j,D$,
$$
 \mathbb E\{|z|^j e^{D|z|}\}\le C_{j,D}c^{-j/2}.
$$
Taylor expansion gives $V(z)=cz^2/2+O(c|z|^3)$ on $|z|\le1$, uniformly in $a,b$. After $z=v/\sqrt c$, the error tends to zero uniformly on fixed $v$ intervals; (10.10) proves uniform integrability. Hence $\sqrt c\,z$ under the tilted law converges in every fixed polynomial moment to a standard normal, uniformly as $\min(a,b)\to\infty$.

The first bound in (10.9) yields
$$
 F(s_0+z)=F(s_0)+F'(s_0)\{z+O(z^2e^{2|z|})\}.
$$
Consequently
$$
 \operatorname{Var}(U\mid K=k)=(1+o(1))F'(s_0)^2/c, \tag{10.11}
$$
uniformly in that range. The exact beta normalization and concentration also give
$$
 \Pr(K=k)=\frac{\mathbb E_{Q_{a,b}}h_r(P)}{n+1}
 =(1+o(1))\frac{h_r(a/(a+b))}{n+1}. \tag{10.12}
$$
Multiplication gives $W_{n,k}=(1+o(1))H_r((k+1)/(n+2))/((n+1)(n+2))$.

Finally, $\log H_r(p(s))$ has uniformly bounded derivative, by (10.8)–(10.9). The logits of $(k+1)/(n+2)$ and $k/n$ differ by $O(1/k+1/(n-k))$. Replacing the former by the latter changes $H_r$ by a factor tending uniformly to one. This proves (10.7).

## 10.4. Endpoint posterior limits

Mills' asymptotics imply, as $p\downarrow0$,
$$
 h_r(p)\sim r^{-1}(2\pi)^{(\alpha-1)/2}
 p^{\alpha-1}[-t(p)]^{\alpha-1},
$$
$$
 H_r(p)\sim r^{-1}(2\pi)^{(\alpha-1)/2}
 p^{\alpha-2}[-t(p)]^{\alpha-3}. \tag{10.13}
$$
Both functions are regularly varying, with indices $\alpha-1$ and $\alpha-2$. Needed power-ratio bounds follow directly by differentiating their logarithms in $\log p$, whose derivatives tend to those indices, then integrating the bounds within any fixed $\varepsilon$ of the limits.

Set $c_n=h_r(1/n)/n$. For every fixed $k\ge0$,
$$
 \Pr(K=k)\sim c_n\frac{\Gamma(k+\alpha)}{k!},\qquad
 b_n^2\operatorname{Var}(U\mid K=k)\to\psi_1(k+\alpha). \tag{10.14}
$$
Here $\psi_1$ is the trigamma function.

Indeed change variables $y=np$ in the exact integral. The density ratio $h_r(y/n)/h_r(1/n)$ tends to $y^{\alpha-1}$, and the scaled binomial likelihood tends to $y^ke^{-y}/k!$. On $y\le np_0$, for fixed small $p_0$, a power-ratio bound with $0\lt \varepsilon\lt \alpha$ dominates the integrand by a fixed multiple of
$$
 (y^{k+\alpha-1-\varepsilon}+y^{k+\alpha-1+\varepsilon})e^{-y/2}.
$$
The part $p\ge p_0$ is exponentially small because $(1-p)^{n-k}\le(1-p_0)^{n-k}$ and the prior integrates to one. Thus $nP\mid K=k$ tends to $\operatorname{Gamma}(k+\alpha,1)$.

For fixed $y>0$, the normal tail ratio yields
$$
 b_n\{t(y/n)+b_n\}\to\log y. \tag{10.15}
$$
This also converges in conditional first and second moments. Here is explicit domination. Mills bounds give $F'(s)\le C(1+|s|)^{-1/2}$. Integration, splitting at zero if needed, gives for every negative anchor $s_0$
$$
 |F(s)-F(s_0)|\le C\frac{|s-s_0|}{\sqrt{1+|s_0|}}. \tag{10.16}
$$
If both arguments are negative, factor a difference of square roots. If $s>0$, use $\sqrt{s}+\sqrt{|s_0|}\le C(s+|s_0|)/\sqrt{|s_0|}$; bounded central ranges are absorbed in $C$.

Take $s_0=\operatorname{logit}(1/n)$. On $p\le p_0$, (10.16) bounds the absolute left side of (10.15) by $C(1+|\log y|)$, because $b_n\asymp\sqrt{\log n}$ and $1-p$ is bounded below. The gamma-type domination has finite logarithmic moments. On $p\ge p_0$, the exponential likelihood factor still dominates polynomial powers of $b_n$ and $U$, since the Gaussian prior has all such moments. Thus the limiting variance is that of log Gamma, namely $\psi_1(k+\alpha)$.

The explicit normalization is
$$
 \frac{c_n}{b_n^2}\sim r^{-1}(2\pi)^{(\alpha-1)/2}
 n^{-\alpha}b_n^{\alpha-3},\qquad
 n^{-2}H_r(1/n)\sim c_n/b_n^2. \tag{10.17}
$$
This uses $\phi(b_n)\sim b_n/n$, which follows from $\Phi(-b_n)=1/n$.

## 10.5. Summation

### Integrable phase $\alpha>1$

By (10.13), $H_r$ is integrable on $(0,1)$. For each fixed $M$, the $k\lt M$ and $n-k\lt M$ terms of $n\sum W_{n,k}$ vanish by (10.14)–(10.17), because $n^{1-\alpha}b_n^{\alpha-3}\to0$. For the rest use (10.7). Endpoint power bounds with exponent $\alpha-2-\varepsilon>-1$ prove the Riemann convergence $n^{-1}\sum H_r(k/n)\to\int H_r$. Let $M\to\infty$ to remove the uniform relative error. Changing variables $p=\Phi(u)$ gives (10.1).

### Critical phase $\alpha=1$

Here $h_1=1$ exactly: $K$ is uniform on $\{0,\dots,n\}$, and $U\mid K=k$ is the inverse-normal transform of Beta$(k+1,n-k+1)$. Also
$$
 H_1(p)\sim \frac1{2p\log(1/p)}. \tag{10.18}
$$
Fixed endpoint counts contribute $O(1/(n\log n))$. For fixed large $M$ and small $\delta$, (10.7) and (10.18) reduce the lower endpoint sum to
$$
 \frac1{2n}\sum_{k=M}^{\lfloor\delta n\rfloor}
 \frac1{k\log(n/k)}
 \sim \frac{\log\log n}{2n}.
$$
The integral of the summand is $\log\log(n/M)-\log\log(1/\delta)$; the sum-integral error is bounded. The upper endpoint gives the same term and the fixed middle region gives $O(1/n)$. Letting $M\to\infty$ and $\delta\downarrow0$ proves (10.2).

For an exact link to prior work, let $N=n+1$ and let $Z_{(j:N)}$ be the $j$th order statistic among $N$ independent standard normals. The uniform transformed prior gives
$$
 R_n(\sigma,\sigma)=\frac{\sigma^2}{N}\sum_{j=1}^N
       \operatorname{Var}(Z_{(j:N)})
   =\frac{\sigma^2}{2}\mathbb E W_2^2(F_N,G_N), \tag{10.18a}
$$
where $F_N,G_N$ are independent standard-normal empirical distributions. Berthet–Fort's two-sample asymptotic therefore already implies the critical rate at the level of its stated result. A caution about literal reuse is needed: their Remark 4's finite-sample identification of the two-sample expectation with twice the empirical-to-normal expectation omits the squared quantile bias. The exact identity is
$$
 \mathbb E W_2^2(F_N,G_N)
 =2\mathbb E W_2^2(F_N,\Phi)
 -2\int_0^1\bigl(\mathbb E F_N^{-1}(u)-\Phi^{-1}(u)\bigr)^2du.
$$
Our proof above establishes (10.2) independently of this finite-sample step. Reference: Philippe Berthet and Jean-Claude Fort, *Exact rate of convergence of the mean Wasserstein distance between the empirical and true Gaussian distribution*, Electronic Journal of Probability 25 (2020), DOI [10.1214/19-EJP410](https://doi.org/10.1214/19-EJP410), [author preprint](https://arxiv.org/pdf/2001.09817).

### Endpoint phase $0\lt \alpha\lt 1$

Set $a_n=c_n/b_n^2$. Every fixed finite endpoint sum converges after normalization by $a_n$, by (10.14). For $M\le k\le n/2$, (10.7) gives $W_{n,k}\le Cn^{-2}H_r(k/n)$ for large fixed $M$. Choose $0\lt \varepsilon\lt 1-\alpha$. The power-ratio bound yields
$$
 \frac{n^{-2}H_r(k/n)}{a_n}\le Ck^{\alpha-2+\varepsilon}
$$
in a fixed endpoint neighborhood. This is summable, with tail tending to zero as $M\to\infty$. The fixed middle range is $O(1/n)=o(a_n)$. Dominated summation and symmetry therefore give
$$
 \frac{R_n}{\sigma^2a_n}\to
 2\sum_{k=0}^{\infty}\frac{\Gamma(k+\alpha)}{k!}\psi_1(k+\alpha).
 \tag{10.19}
$$
The constant has a closed form. Nonnegative-integrand interchange and one integration by parts give
$$
\begin{aligned}
 S(\alpha)
 &:=
 \sum_{k\ge0}\frac{\Gamma(k+\alpha)}{k!}\psi_1(k+\alpha)\\
 &=\Gamma(\alpha)\int_0^\infty
       \frac{t e^{-\alpha t}}{(1-e^{-t})^{\alpha+1}}\,dt\\
 &=\Gamma(\alpha)\int_0^1
       (-\log x)x^{\alpha-1}(1-x)^{-\alpha-1}\,dx\\
 &=\frac{\Gamma(\alpha)}{\alpha}
       \int_0^1 x^{\alpha-1}(1-x)^{-\alpha}\,dx\\
 &=\frac{\Gamma(\alpha)^2\Gamma(1-\alpha)}{\alpha}
 =\frac{\pi\Gamma(\alpha)}{\alpha\sin(\pi\alpha)}. \tag{10.20}
\end{aligned}
$$
For the integration by parts, use $d[(x/(1-x))^\alpha]=\alpha x^{\alpha-1}(1-x)^{-\alpha-1}dx$. Both boundary terms vanish for $0\lt \alpha\lt 1$. Combining (10.17), (10.19), and (10.20) proves (10.3).

## 10.6. Operational reversal within the identifiable binary class

Use the same private randomized encoder at every observation,
$$
 q_a(x)=\Phi(x/a),\qquad a>0. \tag{10.21}
$$
This is equivalent to adding independent Gaussian dither before thresholding, with no dither value disclosed. The response is exactly
$$
 p_a(\theta)=\Phi(\theta/\sqrt{\sigma^2+a^2}),
$$
and is globally injective. Choose $s=\sqrt{\sigma^2+a^2}>\tau$. The theorem at effective noise $s$ proves
$$
 nR_n(q_a)\to A_{\tau,s}\lt \infty. \tag{10.22}
$$
If $\tau=\sigma$, $R_n(q_0)/R_n(q_a)$ diverges at order $\log\log n$. If $\tau>\sigma$, it diverges at order
$$
 n^{1-\alpha}(\log n)^{(\alpha-3)/2}. \tag{10.23}
$$
Yet Theorem 2.1 gives $J(q_a)\lt J(q_0)$, since $q_a$ is not a deterministic threshold. Thus both channels are identifiable and consistent, and the average Fisher and actual squared-error criteria rank them oppositely with an unbounded risk ratio.

Dither itself is **not claimed novel**. The [official institutional abstract of Li–Guo–Rogers–Chen (ICASSP 2016)](https://experts.boisestate.edu/en/publications/asymptotic-optimal-quantizer-design-for-distributed-bayesian-esti/), DOI [10.1109/ICASSP.2016.7472370](https://doi.org/10.1109/ICASSP.2016.7472370), already describes dither plus a single threshold and a near-performance-limit guarantee. Full text was unavailable in this search. The additional comparison is the complete posterior-risk phase classification, the noncritical endpoint constant, and quantified divergence in the stated fixed common-channel model, within the declared literature-access limits. The critical phase and the gamma order-statistic mechanism have the separate Berthet–Fort attribution above.

There is also a stronger qualitative comparison with every fixed deterministic threshold, not just the centered one: when $\tau\ge\sigma$, every fixed threshold has $\liminf nR_n=\infty$. Translating a threshold multiplies $h_r$ by an exponential linear factor in $t(p)$, whose logit derivative is still bounded. The interior calculation on each fixed compact subinterval of $(0,1)$ therefore gives the truncated limit $\int h(p)p(1-p)/\phi(t(p))^2dp$. That integral diverges as the truncation is removed for $\tau\ge\sigma$; one tail already diverges for every nonzero shift. This argument claims divergence only, not the exact shifted-threshold constant.

# 11. A minimal alphabet for noise-scale global Bayes risk

## 11.1. The homogeneous experiment and the alphabet distinction

Let
$$
X_i=\theta+\sigma Z_i,\qquad i=1,\ldots,n,
$$
where the noise scale $\sigma>0$ is known and the $Z_i$ are independent standard normal random variables. A homogeneous $M$-symbol encoder is a measurable Markov kernel
$$
q:\mathbb R\longrightarrow\Delta_{M-1},\qquad
q(x)=\bigl(q_0(x),\ldots,q_{M-1}(x)\bigr).
$$
Conditional on $X_i=x$, the transmitted symbol $Y_i$ has probabilities $q_j(x)$. The same kernel is applied to every observation, with independent private randomization across observations. The decoder receives only the symbols: neither the random seeds nor a quantizer index is transmitted. The decoder may depend on the sample size and the prior.

Write
$$
p_j(\theta)=\mathbb E q_j(\theta+\sigma Z),
\qquad
I_q(\theta)=\sum_{j=0}^{M-1}
\frac{p_j'(\theta)^2}{p_j(\theta)},
$$
omitting categories whose probabilities are identically zero. For a prior density $g$ with finite second moment, define the actual integrated squared-error Bayes risk by
$$
R_n(q,g)
=\inf_{\widehat\theta}
\mathbb E_g\bigl[(\widehat\theta(Y_1,\ldots,Y_n)-\Theta)^2\bigr]
=\mathbb E_g\operatorname{Var}(\Theta\mid Y_1,\ldots,Y_n).
$$
The infimum is attained by the posterior mean. A response is globally identifiable if the map $\theta\mapsto(p_j(\theta))_{j=0}^{M-1}$ is injective.

**Theorem 11.1 (minimal alphabet for a noise-scale Bayes-risk coefficient).** Fix $\sigma>0$.

1. For every integer $n\ge1$, every Gaussian prior $g=N(\mu,\tau^2)$ with $\mu\in\mathbb R$ and $\tau>0$, and every homogeneous binary kernel $q$,
   $$
   R_n(q,g)\ge
   \frac{e^{-2}\tau^2}{\lceil\pi\sqrt n\rceil^2}.
   \tag{11.1}
   $$
   Here $q$ may be chosen using $\mu,\tau,\sigma$, and $n$. If a fixed binary kernel satisfies $R_n(q,g)\to0$, its response is globally injective. For every such fixed kernel,
   $$
   \liminf_{n\to\infty}nR_n(q,g)
   \ge\int_{\mathbb R}\frac{g(\theta)}{I_q(\theta)}\,d\theta
   \ge\frac{6\sqrt3}{\pi}\tau^2.
   \tag{11.2}
   $$
   An infinite integral in (11.2) has its literal meaning. In addition,
   $$
   \liminf_{n\to\infty}nR_n(q,g)\ge\frac{\pi\sigma^2}{2}.
   \tag{11.3}
   $$

2. There is an explicit fixed homogeneous ternary kernel $q_\sigma$, independent of $\mu,\tau$, and $n$, with an injective response and
   $$
   \frac{1}{27\sigma^2}\le I_{q_\sigma}(\theta)
   \le\frac{1}{\sigma^2}
   \qquad\text{for every }\theta\in\mathbb R.
   \tag{11.4}
   $$
   For every fixed Gaussian prior $g=N(\mu,\tau^2)$ with $\mu\in\mathbb R$ and $\tau>0$,
   $$
   \lim_{n\to\infty}nR_n(q_\sigma,g)
   =\int_{\mathbb R}\frac{g(\theta)}{I_{q_\sigma}(\theta)}\,d\theta
   \le27\sigma^2.
   \tag{11.5}
   $$

Consequently, three is the least output alphabet size for which one homogeneous channel can have an asymptotic integrated squared-error coefficient bounded by a universal multiple of $\sigma^2$ for every Gaussian prior. The order of quantifiers matters: the limit in $n$ is taken for each fixed prior, and the resulting coefficients have a common bound. This is neither a bound uniform in $\tau$ at finite $n$ nor an unrestricted real-line minimax statement.

The binary converse in (11.1) is an application of established binomial-channel capacity and Gaussian rate-distortion mechanisms [BZFD24, FBZBD26]. The variational coefficient in (11.2) is conservatively attributed to the existing identical-quantizer performance-limit approach of Li–Guo–Chen–Rogers [LGCR15]; it is included here with a self-contained actual-risk argument, rather than claimed as an independent contribution. The contribution of this section is the explicit Gaussian-realizable ternary kernel, its global Bayes-risk limit, and the resulting minimal-alphabet separation.

## 11.2. A finite-sample binary converse

**Lemma 11.2 (binomial-channel converse).** The bound (11.1) holds without assumptions of smoothness, identifiability, unbiasedness, or finitely many quantizer boundaries.

**Proof.** For a binary channel, write $p_q(\theta)=\Pr(Y_i=1\mid\Theta=\theta)$, and set
$$
P=p_q(\Theta),\qquad K=\sum_{i=1}^nY_i.
$$
The statistic $K$ is sufficient, and conditionally on $P$ it has distribution $\operatorname{Bin}(n,P)$. The ordered output string carries no further information about $P$ beyond $K$.

Introduce the coordinate
$$
t=2\arcsin\sqrt P\in[0,\pi].
$$
Partition $[0,\pi]$ into
$$
N=\lceil\pi\sqrt n\rceil
$$
intervals of common length $\delta=\pi/N$, and let $J$ be the interval index. Let $s_j$ be the midpoint of interval $j$, and put $b_j=\sin^2(s_j/2)$. If $t$ belongs to that interval, then $|t-s_j|\le\delta/2$. The identity
$$
\left|\sin^2(t/2)-\sin^2(s_j/2)\right|
=\left|\sin\bigl((t+s_j)/2\bigr)
       \sin\bigl((t-s_j)/2\bigr)\right|
$$
and the inequality
$$
\sin s_j\ge\sin(\delta/2)\ge\frac{\delta}{\pi}
$$
give
$$
|P-b_j|
\le\frac{\delta}{4}\left(\sin s_j+\frac{\delta}{4}\right).
$$
Since $b_j(1-b_j)=\sin^2(s_j)/4$ and $1+\pi/4\lt 2$,
$$
\frac{(P-b_j)^2}{b_j(1-b_j)}\le\delta^2.
$$
The elementary Bernoulli divergence inequality
$$
D\bigl(\operatorname{Ber}(p)\Vert\operatorname{Ber}(b)\bigr)
\le\frac{(p-b)^2}{b(1-b)}
$$
therefore yields
$$
D\bigl(\operatorname{Ber}(P)^{\otimes n}
       \Vert\operatorname{Ber}(b_j)^{\otimes n}\bigr)
\le n\delta^2\le1.
$$
Applying the relative-entropy reference-distribution identity conditionally on $J$ gives
$$
\operatorname{I}(P;Y^n\mid J)\le1.
$$
Because $J$ is a function of $P$, and $\Theta\to P\to Y^n$ is a Markov chain,
$$
\operatorname{I}(\Theta;Y^n)
=\operatorname{I}(P;Y^n)
\le H(J)+1
\le\log N+1.
\tag{11.6}
$$
Here $\operatorname{I}$ denotes mutual information, to distinguish it from Fisher information.

For a Gaussian prior and any estimator with squared-error risk $D$, translation by the estimator, the maximum-entropy property of the normal distribution at a fixed variance, and Jensen's inequality imply
$$
\begin{aligned}
\operatorname{I}(\Theta;Y^n)
&=h(\Theta)-h(\Theta\mid Y^n)\\
&\ge\frac12\log\frac{\tau^2}{D}.
\end{aligned}
\tag{11.7}
$$
If $D\ge\tau^2$, the resulting lower bound is automatic. Combining (11.6) and (11.7), then minimizing over estimators, proves
$$
R_n(q,g)\ge\tau^2e^{-2(\log N+1)}
=\frac{e^{-2}\tau^2}{\lceil\pi\sqrt n\rceil^2}.
$$
$\square$

This direct proof is included to specify the experiment and constants. Its capacity mechanism is established prior work [BZFD24, FBZBD26], not a separate originality claim.

## 11.3. Binary consistency and the Fisher-length obstruction

**Lemma 11.3 (consistency forces binary identifiability).** For a fixed homogeneous binary kernel and a strictly positive Gaussian prior, $R_n(q,g)\to0$ implies that the response $p_q$ is globally injective.

**Proof.** Gaussian convolution of a bounded measurable kernel is entire on the complex plane: on every compact set of complex shifts, the integrand has an integrable Gaussian majorant. A nonconstant real response $p=p_q$ is therefore analytic and takes values strictly between zero and one.

The martingale convergence theorem for the square-integrable variable $\Theta$ gives
$$
R_n(q,g)\longrightarrow
\mathbb E\operatorname{Var}(\Theta\mid Y_1,Y_2,\ldots).
$$
The infinite output string determines $P=p(\Theta)$ by the strong law of large numbers. Conversely, its conditional law depends on $\Theta$ only through $P$. Conditional independence consequently gives
$$
R_\infty(q,g)
=\mathbb E\operatorname{Var}(\Theta\mid P).
\tag{11.8}
$$

If a nonconstant analytic $p$ is not injective, it cannot be monotone: equality at two points of a monotone function would make it constant on the intervening interval and hence everywhere. A nonmonotone analytic function has two disjoint compact intervals on which its derivative is nonzero and whose images overlap in an open interval. Indeed, choose a strict rise and fall, or a strict fall and rise. A value between the relevant local extrema that avoids the countable set of critical values has two preimages with nonzero derivatives. Inverse neighborhoods at those preimages provide the required intervals.

A strictly positive Gaussian density gives strictly positive push-forward densities on both inverse branches. On a smaller common image interval, these densities are bounded above and below, and the two preimages remain separated. Thus $\operatorname{Var}(\Theta\mid P)$ is positive on a set of positive $P$-probability. A constant response also has positive limiting risk. By (11.8), consistency therefore forces injectivity.
$\square$

An injective continuous binary response is strictly monotone. After relabeling the symbols, assume that $p$ is increasing. Its Fisher length satisfies
$$
\begin{aligned}
\int_{\mathbb R}\sqrt{I_q(\theta)}\,d\theta
&=\int_{\mathbb R}
  \frac{p'(\theta)}{\sqrt{p(\theta)(1-p(\theta))}}\,d\theta\\
&=2\arcsin\sqrt{p(+\infty)}
  -2\arcsin\sqrt{p(-\infty)}\\
&\le\pi.
\end{aligned}
\tag{11.9}
$$
Zeros of $p'$ do not invalidate this substitution. It follows from the fundamental theorem of calculus for the displayed primitive on finite intervals, followed by a monotone limit.

**Lemma 11.4 (localized van Trees lower bound).** For a fixed finite-alphabet Gaussian-convolved kernel and a Gaussian prior density $g$,
$$
\liminf_{n\to\infty}nR_n(q,g)
\ge\int_{\mathbb R}\frac{g(\theta)}{I_q(\theta)}\,d\theta.
\tag{11.10}
$$
The right-hand side may be infinite. In particular, the bound does not assume asymptotic unbiasedness.

**Proof.** Let $a$ be a smooth compactly supported function, and let $S_n$ be the likelihood score of $Y_1,\ldots,Y_n$. Integration by parts gives, for every estimator,
$$
\mathbb E\!\left[
(\widehat\Theta-\Theta)
\left\{
a(\Theta)S_n+a'(\Theta)
+a(\Theta)\frac{g'(\Theta)}{g(\Theta)}
\right\}\right]
=\mathbb E a(\Theta).
\tag{11.11}
$$
The second moment of the expression in braces is
$$
n\int_{\mathbb R}a(\theta)^2I_q(\theta)g(\theta)\,d\theta
+\int_{\mathbb R}
\left(a'(\theta)+a(\theta)\frac{g'(\theta)}{g(\theta)}\right)^2
g(\theta)\,d\theta,
\tag{11.12}
$$
because the conditional score has mean zero. Cauchy–Schwarz, followed by $n\to\infty$, therefore yields
$$
\liminf_{n\to\infty}nR_n(q,g)
\ge
\frac{\left(\int_{\mathbb R}a(\theta)g(\theta)\,d\theta\right)^2}
{\int_{\mathbb R}a(\theta)^2I_q(\theta)g(\theta)\,d\theta}.
\tag{11.13}
$$
The supremum over smooth compactly supported $a$ is
$$
\int_{\mathbb R}\frac{g(\theta)}{I_q(\theta)}\,d\theta.
$$
This is the $L^2$ dual-norm identity; alternatively, approximate the truncated reciprocal $1/I_q$ on compact sets. The same argument gives an infinite supremum when the integral diverges. All integrations by parts occur on compact subsets where the nonzero category probabilities are bounded away from zero. For a nondegenerate binary response, they are also bounded away from one. This proves (11.10).
$\square$

For a consistent binary kernel, Hölder's inequality with exponents $3$ and $3/2$ gives
$$
\left(\int_{\mathbb R}g(\theta)^{1/3}\,d\theta\right)^3
\le
\left(\int_{\mathbb R}\frac{g(\theta)}{I_q(\theta)}\,d\theta\right)
\left(\int_{\mathbb R}\sqrt{I_q(\theta)}\,d\theta\right)^2.
\tag{11.14}
$$
For $g=N(\mu,\tau^2)$,
$$
\left(\int_{\mathbb R}g(\theta)^{1/3}\,d\theta\right)^3
=6\sqrt3\,\pi\tau^2.
$$
Combining this identity with (11.9) and Lemma 11.4 proves (11.2). As stated in Section 11.1, this binary variational coefficient is included within the established identical-quantizer performance-limit approach [LGCR15].

The classical pointwise Gaussian one-bit information bound
$$
I_q(\theta)\le\frac{2}{\pi\sigma^2}
$$
also gives (11.3) through Lemma 11.4; see [KD22] for the one-bit efficiency framework. The Fisher-length and pointwise-information bounds are separate restrictions.

## 11.4. An explicit Gaussian-realizable ternary response

**Lemma 11.5 (a realizable injective ternary response).** There is a fixed measurable ternary kernel whose unit-noise response is injective and satisfies
$$
\frac1{27}\le I(u)\le1
\qquad\text{for every }u\in\mathbb R.
\tag{11.15}
$$
Its output probabilities are bounded away from zero, and their first three derivatives are uniformly bounded.

**Proof.** Work first in units $\sigma=1$. Let $\phi$ and $\Phi$ denote the standard normal density and its entire distribution function. For real $u$, define
$$
r(u)=1+\int_0^{1/2}\Phi(tu)\,dt,\qquad
f(u)=r(u)e^{iu},\qquad
\omega=e^{2\pi i/3}.
\tag{11.16}
$$
Then $1\lt r(u)\lt 3/2$, and $r$ is strictly increasing. Its derivative is
$$
\begin{aligned}
r'(u)
&=\int_0^{1/2}t\phi(tu)\,dt\\
&=\frac{\phi(0)-\phi(u/2)}{u^2},
\qquad u\ne0,
\end{aligned}
\qquad
r'(0)=\frac{\phi(0)}8.
\tag{11.17}
$$
In particular,
$$
r'(u)\ge\frac{c}{1+u^2},
\qquad c=\frac{\phi(1)}8.
\tag{11.18}
$$
For $|u|\le2$, this follows by bounding $\phi(tu)$ below by $\phi(1)$. For $|u|\ge2$, use (11.17) and
$$
\phi(0)-\phi(1)>\frac{\phi(1)}8.
$$
All positive-order derivatives of $r$ are bounded, as follows by differentiating under the compact $t$-integral.

Define the complex-valued raw function
$$
h(x)
=e^{1/2}e^{ix}
\left[
1+\int_0^{1/2}
\Phi\!\left(\frac{t(x-i)}{\sqrt{1-t^2}}\right)\,dt
\right],
\tag{11.19}
$$
and set
$$
q_j(x)=
\frac{1+\frac13\operatorname{Re}\bigl(\omega^{-j}h(x)\bigr)}3,
\qquad j=0,1,2.
\tag{11.20}
$$
These are legitimate probabilities. For real $z$ and $|y|\le1/\sqrt3$, integration along a vertical segment gives
$$
|\Phi(z+iy)|
\le1+\frac{|y|e^{y^2/2}}{\sqrt{2\pi}}
\lt \frac43.
\tag{11.21}
$$
The last inequality follows from $e^{1/3}\lt 2$ and $\pi>3$. Since $e^{1/2}\lt 7/4$, (11.19) implies
$$
|h(x)|\lt \frac{35}{12}\lt 3.
$$
It follows that $q_j(x)>1/108$. Also,
$$
\sum_{j=0}^2\operatorname{Re}\bigl(\omega^{-j}h(x)\bigr)=0,
$$
so $\sum_{j=0}^2q_j(x)=1$. The construction therefore uses a single private categorical draw, with no publicly revealed random quantizer index.

The exact convolution identity is
$$
\mathbb E h(u+Z)=f(u).
\tag{11.22}
$$
To prove it, fix $t\in[0,1/2]$, and put $a=t/\sqrt{1-t^2}$. Completing the Gaussian square and shifting an entire contour by $i$ gives
$$
\begin{aligned}
\mathbb E\!\left[
e^{i(u+Z)}\Phi\bigl(a(u+Z-i)\bigr)
\right]
&=e^{iu-1/2}\mathbb E\Phi\bigl(a(u+Z)\bigr)\\
&=e^{iu-1/2}\Phi(tu).
\end{aligned}
\tag{11.23}
$$
The contour shift is valid because $\Phi$ is bounded on each horizontal strip, whereas the Gaussian factor decays at the vertical ends. The final equality is the Gaussian convolution identity, with $t=0$ included by continuity. Uniform boundedness for $0\le t\le1/2$ justifies integration in $t$. The constant term in (11.19) satisfies the same Fourier multiplier identity. This proves (11.22).

The response probabilities are consequently
$$
p_j(u)=
\frac{1+\frac13\operatorname{Re}\bigl(\omega^{-j}f(u)\bigr)}3,
\qquad
\frac16\lt p_j(u)\lt \frac12.
\tag{11.24}
$$
The complex Fourier component of this probability vector recovers $f$ exactly:
$$
6\sum_{j=0}^2\omega^jp_j(u)=f(u).
\tag{11.25}
$$
Taking the modulus recovers $r(u)$, and strict monotonicity of $r$ then recovers $u$. Thus the response is globally injective, although it makes infinitely many turns in the probability simplex. Its increasing radius approaches different limiting circles at the two ends of the real line.

The three-root identity
$$
\sum_{j=0}^2
\operatorname{Re}\bigl(\omega^{-j}z\bigr)^2
=\frac32|z|^2
$$
gives
$$
\sum_{j=0}^2p_j'(u)^2
=\frac{r'(u)^2+r(u)^2}{54}.
\tag{11.26}
$$
Since $p_j(u)\le1/2$,
$$
I(u)
=\sum_{j=0}^2\frac{p_j'(u)^2}{p_j(u)}
\ge\frac{r'(u)^2+r(u)^2}{27}
\ge\frac1{27}.
\tag{11.27}
$$
The upper bound $I(u)\le1$ follows by data processing of the unit Gaussian score. The output score is $\mathbb E[Z\mid Y,\theta=u]$, whose second moment is at most $\mathbb EZ^2=1$. Finally, the derivatives of $r$ are bounded, and $e^{iu}$ has bounded derivatives of every order; hence the first three derivatives of the $p_j$ are uniformly bounded.
$\square$

For a general known noise scale, use
$$
q_{\sigma,j}(x)=q_j(x/\sigma).
\tag{11.28}
$$
Its response at $\theta$ is the unit-noise response at $u=\theta/\sigma$. Fisher information therefore scales by $\sigma^{-2}$, proving (11.4). This encoder depends only on $\sigma$.

## 11.5. The global Bayes-risk limit

A uniform lower bound on local information does not by itself control global estimation error. We give an explicit decoder and control the entire Gaussian prior.

**Lemma 11.6 (global efficiency for the ternary kernel).** For the kernel in Section 11.4 and every fixed Gaussian prior, the exact integrated-risk limit is (11.5).

**Proof.** Continue in dimensionless units, writing
$$
U=\Theta/\sigma,\qquad U\sim N(m,\nu^2).
$$
Let
$$
m_n=\lceil n^{3/4}\rceil,\qquad N_n=n-m_n,
$$
and, for all sufficiently large $n$, define
$$
T_n=2|m|+\sqrt{32(1+\nu^2)\log(n+1)}.
\tag{11.29}
$$
Use the first $m_n$ outputs to form the empirical probabilities $\widehat p_j$, and set
$$
\widehat r=
\left|6\sum_{j=0}^2\omega^j\widehat p_j\right|.
$$
Clamp $\widehat r$ to $[r(-T_n),r(T_n)]$, and apply $r^{-1}$. This produces a measurable, well-defined pilot estimator
$$
\widetilde U\in[-T_n,T_n].
$$

If $|U|\le T_n/2$, clamping cannot increase the radius error. By (11.18),
$$
|\widetilde U-U|
\le C(1+T_n^2)
\|\widehat p-p(U)\|_2.
\tag{11.30}
$$
Fourth moments of averages of bounded independent centered variables therefore give, uniformly over $|U|\le T_n/2$,
$$
\mathbb E\bigl[(\widetilde U-U)^4\mid U\bigr]
\le\frac{C(1+T_n)^8}{m_n^2},
\tag{11.31}
$$
and
$$
\mathbb E\bigl[|\widetilde U-U|\mid U\bigr]
\le\frac{C(1+T_n)^2}{\sqrt{m_n}}.
\tag{11.32}
$$
These bounds also cover empirical radii outside the valid range. Every constant $C$ here is a numerical constant belonging to the fixed channel; dependence on the fixed prior occurs only through $T_n$.

Let
$$
s_j(u)=\frac{p_j'(u)}{p_j(u)},
\qquad
I(u)=\sum_{j=0}^2p_j(u)s_j(u)^2.
$$
Using the remaining $N_n$ observations, form
$$
U^*
=\widetilde U+
I(\widetilde U)^{-1}
\frac1{N_n}
\sum_{i=m_n+1}^n s_{Y_i}(\widetilde U).
\tag{11.33}
$$
Finally project $U^*$ onto $[-2T_n,2T_n]$, and denote the result by $\widehat U$. The encoder remains homogeneous: the sample split is used only by the decoder.

All $p_j$ are bounded below, their first three derivatives are bounded, and $I$ is bounded below. The scores, $I^{-1}$, and the derivatives used below consequently have global uniform bounds. For a true value $u$ and pilot value $v$, define
$$
b(u,v)
=v-u+
I(v)^{-1}\sum_{j=0}^2p_j(u)s_j(v),
\tag{11.34}
$$
and
$$
W(u,v)
=\frac{\operatorname{Var}_{p(u)}(s_Y(v))}{I(v)^2}.
\tag{11.35}
$$
At $v=u$, $b(u,u)=0$, and the first derivative of $b$ with respect to $v$ vanishes. Indeed,
$$
\sum_{j=0}^2p_j'(u)
=\sum_{j=0}^2p_j''(u)=0,
\qquad
\sum_{j=0}^2p_j(u)s_j'(u)=-I(u).
$$
A second-order Taylor estimate for $|v-u|\le1$, together with bounded scores and bounded $I^{-1}$ for $|v-u|>1$, gives
$$
|b(u,v)|\le C|v-u|^2
\qquad\text{for every }u,v\in\mathbb R.
\tag{11.36}
$$
Similarly, $W$ is bounded and, after increasing $C$,
$$
\left|W(u,v)-I(u)^{-1}\right|
\le C\min\{|v-u|,1\}.
\tag{11.37}
$$
Conditional independence of the pilot and the remaining samples yields the exact identity
$$
\mathbb E\bigl[(U^*-u)^2\mid U=u,\widetilde U=v\bigr]
=b(u,v)^2+\frac{W(u,v)}{N_n}.
\tag{11.38}
$$

For $|u|\le T_n/2$, the final projection cannot increase squared error. Integrating (11.38) over that region and using (11.31)–(11.37) gives
$$
\limsup_{n\to\infty}
n\,\mathbb E\bigl[(\widehat U-U)^2;\ |U|\le T_n/2\bigr]
\le\int_{\mathbb R}\frac{g_U(u)}{I(u)}\,du.
\tag{11.39}
$$
The bias contribution vanishes because
$$
\frac{n(1+T_n)^8}{m_n^2}
=O\!\left(\frac{(\log n)^4}{\sqrt n}\right)
\longrightarrow0.
$$
Also, $n/N_n\to1$, and the integrated discrepancy in $W$ is
$$
O\!\left(\frac{(1+T_n)^2}{\sqrt{m_n}}\right)
\longrightarrow0.
$$

On the complementary event $|U|>T_n/2$, the projected estimator has absolute value at most $2T_n$, so
$$
(\widehat U-U)^2\le(|U|+2T_n)^2.
$$
The Gaussian cutoff in (11.29) ensures
$$
n\,\mathbb E\bigl[(|U|+2T_n)^2;\ |U|>T_n/2\bigr]
\longrightarrow0.
\tag{11.40}
$$
Indeed,
$$
\frac{T_n}{2}-|m|
\ge\sqrt{8(1+\nu^2)\log(n+1)},
$$
so the normal-tail exponent is at least $4\log(n+1)$. The polynomial factors in (11.40) do not change the limit.

Combining the central and tail bounds proves
$$
\limsup_{n\to\infty}nR_n(q,g_U)
\le\int_{\mathbb R}\frac{g_U(u)}{I(u)}\,du
\le27.
\tag{11.41}
$$
The localized van Trees bound of Lemma 11.4, in Section 11.3, applies to this positive finite probability vector and gives the opposite $\liminf$. Thus the integrated-risk limit exists and equals the inverse-information integral. Restoring units multiplies squared errors and inverse dimensionless information by $\sigma^2$, proving (11.5).
$\square$

For comparison, the unquantized Gaussian experiment gives, for every $n$,
$$
R_n(q_\sigma,g)
\ge\left(\tau^{-2}+n\sigma^{-2}\right)^{-1}.
\tag{11.42}
$$
This follows by data processing and the conjugate Gaussian posterior variance. Hence the ternary asymptotic coefficient lies between $\sigma^2$ and $27\sigma^2$. The factor $27$ is not asserted to be sharp.

Theorem 11.1 now follows from Lemmas 11.2–11.6. For any fixed binary kernel, either the risk fails to tend to zero, or the lower bound (11.2) applies. Its coefficient grows with $\tau^2$, excluding a common noise-scale coefficient over all Gaussian priors. The ternary kernel (11.28) achieves the common bound (11.5).

## 11.6. Scope and relation to earlier one-bit results

The ternary encoder is one fixed kernel for each known $\sigma$, and it works for every fixed $\mu\in\mathbb R$ and $\tau>0$. The sample size required for its asymptotic behavior may depend strongly on both prior parameters. Thus the uniformity concerns the limiting coefficients after the separate fixed-prior limits; it does not provide a common finite-sample threshold for all priors.

The finite-sample binary converse permits $q=q_n$ to depend on the horizon and the Gaussian prior. Its essential restriction is that every observation within that experiment uses the same kernel and that no seed or index is revealed. A receiver that observes a time-dependent quantizer index, common randomness, or feedback has a different experiment. The nonadaptive heterogeneous and adaptive one-bit results in [KD22], and the receiver-known query and public-randomness model in [LS26], therefore do not contradict Theorem 11.1.

The construction is a randomized ternary kernel with noncontiguous response structure. It is not a conventional scalar quantizer formed by two thresholds, and it makes no optimality claim about three reconstruction levels in ordinary source coding. Three denotes the output alphabet size, not a number of transmitted bits.

The binary converse is a direct application of established binomial-capacity and Gaussian rate-distortion methods [BZFD24, FBZBD26]. The binary variational performance limit, including the coefficient used in this comparison, is conservatively assigned to the earlier identical-quantizer performance-limit approach [LGCR15]. The local van Trees inequality, the Gaussian score data-processing bound, and the conjugate-posterior lower bound are also established tools. No claim that every technical assumption or exact statement of [LGCR15] coincides with the formulation here is needed: the binary calculation has been supplied in full, and no separate priority is claimed for it.

The result established here combines an explicit Gaussian-realizable ternary response with uniform positive information, a decoder whose integrated squared error controls the full Gaussian prior, and a binary obstruction in the same homogeneous private-randomization experiment. Its scope is precisely that minimal-alphabet separation; it does not assert optimality of the constant $27$, a finite-sample bound uniform over all Gaussian priors, or an unrestricted real-line minimax guarantee.

# 12. Broad-prior variational and periodic structure

When identifiability is not imposed, wide Gaussian priors give a limiting average Fisher information that can be specified by a periodic variational problem. Deterministic periodic quantizers suffice for this variational problem. Its optimum is positive and strictly below the pointwise Gaussian one-bit maximum.

## 12.1. A periodic variational characterization

Let $p_q(\theta)=\mathbb E q(\theta+Z)$, with $Z\sim N(0,1)$ and a measurable binary kernel $0\leq q\leq1$. Write $I_q=p_q'^2/[p_q(1-p_q)]$, with zero information at a constant degenerate output. Define
$$
F(\tau)=\sup_{0\leq q\leq1}\int I_q(\theta)\frac{\phi(\theta/\tau)}\tau\,d\theta,
\qquad
\Gamma=\sup_{L>0}\ \sup_{q\in\{0,1\},\,q\ L\text{-periodic}}\frac1L\int_0^L I_q(\theta)\,d\theta .
$$
**Theorem 12.1.** There is a universal $C$ such that
$$
\Gamma\leq F(\tau)\leq\Gamma+\frac C\tau\quad(\tau>0),\qquad
1-\sqrt{1-e^{-1}}\leq\Gamma\lt \frac2\pi.
\tag{12.1}
$$
At general noise standard deviation $\sigma$, the dimensionless supremum $\sigma^2\sup_q J_{\tau,\sigma}(q)$ is $F(\tau/\sigma)$ by rescaling. The characterization in (12.1) leaves the value of $\Gamma$ and the existence and form of a maximizing period open.

**Proof of Theorem 12.1.**

The Gaussian score rearrangement gives
$$
|p_q'|\leq \phi(\Phi^{-1}(p_q)),\qquad I_q\leq w(\Phi^{-1}(p_q)),\qquad
w(u)=\frac{\phi(u)^2}{\Phi(u)(1-\Phi(u))}.
\tag{12.2}
$$
Here $w$ is even and strictly decreasing on the positive half-line, with $w(0)=2/\pi$. These are the pointwise facts used in the identifiable-kernel result in Section 2. In particular, the pointwise maximum forces the Bernoulli probability to be one half. Mills' inequalities also show that, for $p\leq1/2$, $w(\Phi^{-1}p)\leq 8p(1+\log(1/p))$, with the reflected bound for $p\geq1/2$. Indeed, for $u=-\Phi^{-1}p\geq0$, Lemma 2.3 gives $\phi(u)\leq(1+u)p$, and the Gaussian tail bound gives $u^2\leq2\log(1/p)$. Since $1-p\geq1/2$, these imply $w(\Phi^{-1}p)\leq2(1+u)^2p\leq4(1+u^2)p\leq8p(1+\log(1/p))$. The constant 8 here is separate from the fixed profile integral $C_0$ defined in Section 1.

**Localization near a window.** Suppose two kernels agree almost everywhere on an interval and $\theta$ is at distance $r$ or more from its ends. Comparing the Gaussian integral and its first derivative gives $|p_q-p_{q'}|\leq 2\Phi(-r)$ and $|p_q'-p_{q'}'|\leq 2\phi(r)$ at $\theta$. We claim that there is a universal integrable function $g$ on $[0,\infty)$ with
$$
|I_q(\theta)-I_{q'}(\theta)|\leq g(r).
\tag{12.3}
$$
For large $r$, set $\eta=e^{-r^2/8}$. If the two probabilities lie in $[\eta,1-\eta]$, on the segment between the pairs of probabilities and their bounded derivatives the partial derivatives of $z^2/[p(1-p)]$ are bounded by $C\eta^{-2}$. The tail estimates therefore give an error of order $e^{-r^2/4}$. Otherwise both probabilities lie within $2\eta$ of the same endpoint, since $2\Phi(-r)\leq\eta$ for large $r$. The small-mass bound after (12.2) gives order $(1+r^2)e^{-r^2/8}$. On the remaining bounded range of $r$ use the constant from (12.2). This proves (12.3), uniformly even for nearly degenerate success probabilities.

**Periodic reduction.** The information function is convex in $(p,z)$ for probability $p$ and derivative $z$. It is the sum of the two quadratic perspectives $z^2/p+z^2/(1-p)$, with their closed definitions at the endpoints when $z=0$. Linear convolution and the representation $q=\int_0^1\boldsymbol1\{q>u\}\,du$ then show that the period average for a randomized periodic $q$ cannot exceed $\Gamma$. Pick an arbitrary interval $A$ of length $L$ and periodically repeat the values of a kernel on $A$. Equation (12.3) bounds the total error on $A$ by $C_1=2\int_0^\infty g(r)dr$, since a point's distance to the nearer endpoint has two level branches. Hence
$$
\int_A I_q\leq L\Gamma+C_1\quad\text{for every interval and every kernel}.
\tag{12.4}
$$
The superlevel sets of a centered Gaussian density are intervals. Integrate (12.4) over their levels to get the upper bound in (12.1), since the maximum level is $1/(\sqrt{2\pi}\tau)$ and the integral of the lengths is one. For the reverse bound, average all phase shifts of an arbitrary periodic kernel against the prior. The expectation over the phase is its period average by Fubini. The supremum over phases is at least that average, and taking the supremum over periods proves the lower bound.

**A gap below the pointwise maximum.** Put $B=2/\pi$ and $u=\sqrt{3B/32}$. Differentiating the Gaussian convolution twice gives $|p_q''|\leq\mathbb E|Z^2-1|\leq\sqrt2=L_2$. Let $a=u^2/(16L_2)$, which is less than one quarter, and choose
$$
\gamma=\tfrac12\min\{B/2, B-w(\Phi^{-1}(1/2+a))\}>0.
$$
If $I_q(x)>B-\gamma$, then $|p_q(x)-1/2|\lt a$ by (12.2). Since $p_q(x)$ belongs to $[1/4,3/4]$, the same inequality implies $|p_q'(x)|\geq u$. Over a displacement $d=u/(2L_2)$ to the right, the derivative maintains its sign and magnitude at least $u/2$. Thus $|p_q(x+d)-p_q(x)|\geq u^2/(4L_2)>2a$. The point $x+d$ cannot meet the high-information condition. For a periodic kernel, this translation on the period circle maps the high-information set into its complement and preserves length. The set therefore occupies at most half the period. It follows that every period average is at most $B-\gamma/2$.

For the lower numerical bound, the periodic kernel $q(x)=(1+\cos x)/2$ gives $p_q(x)=(1+e^{-1/2}\cos x)/2$. Its period average is $1-\sqrt{1-e^{-1}}$, by integrating $e^{-1}\sin^2 x/(1-e^{-1}\cos^2 x)$. The convexity argument above bounds this randomized kernel's average by $\Gamma$. This completes (12.1). $\square$

## 12.2. Fixed periods and a stationary relaxation

For unit Gaussian noise, a period-$L$ binary kernel $q$ takes values in $[0,1]$. Write $p_q=\phi*q$ and $I_q=p_q'^2/[p_q(1-p_q)]$, with zero at degenerate output. Theorem 12.1 reduces the global optimum to the supremum of period averages.

**Theorem 12.2 (periodic structure and stationary attainment).** For every fixed period $L>0$ the maximum of $L^{-1}\int_0^L I_q$ is attained. Every maximizing kernel, up to null sets, is deterministic with finitely many transitions per period. For a fixed compact interval of strictly positive periods there is a common finite bound on the number of transitions in any maximizer. Furthermore the supremum over all periods equals the maximum mean local information in a stationary law on deterministic measurable kernels on the line, and such a maximizing stationary law can be chosen ergodic.

**Proof.** For a fixed period the set of kernels is weak-* compact in $L^\infty$ and smoothing gives continuously convergent derivatives on the period circle, by boundedness of the differentiated periodized heat kernel. The pointwise score bound in Section 2 gives $I\le C \min(p,1-p)(1+|\log(\min(p,1-p))|)$ near $p=0,1$. Thus the objective is continuous including at constant zero and one input kernels. A nonconstant periodic kernel has positive information because heat convolution is injective on Fourier modes. A maximizer therefore has $0\lt p\lt 1$, bounded away from both endpoints by compactness.

For $v=p(1-p)$, the first variation in $p$ has density
$$
 F=-2p''/v+(1-2p)(p')^2/v^2.
$$
Integration by parts on the circle and convolution show that the derivative in the encoder has density $H=\phi_L*F$, with $\phi_L$ the periodized Gaussian. This function is analytic. If $H$ vanished identically then Fourier injectivity would give $F=0$, which is the Euler equation for $\int |(2\arcsin\sqrt p)'|^2$. It implies that $2\arcsin\sqrt p$ is affine and, by periodicity, constant. This contradicts positive information. The one-sided variation to any $q'\in[0,1]$ at a maximum shows that $q=1$ on $H>0$ and $q=0$ on $H\lt 0$. The boundary signs can change only at zeros of the nonzero analytic function on the compact period circle, a finite set.

For the uniform statement rescale every period to a fixed unit circle. If $L$ stays in a compact positive range, the Gaussian kernels and all required derivatives there are jointly continuous uniformly, including holomorphic continuation in any fixed complex strip. The value of the maximum varies continuously by compactness of the kernel set and continuity of the objective. It is bounded away from zero, for example by the information of the same nonconstant cosine kernel at each rescaled period. Maximizer marginals are bounded uniformly away from zero and one: otherwise a weak-* convergent subsequence would yield a degenerate marginal at some point, hence a constant degenerate kernel by strict positivity of the convolution, in contradiction to the value bound. Thus the associated functions $F,H$ converge along any such subsequence uniformly on the circle, with $H$ also converging uniformly on a fixed holomorphic strip. The limit is a nonzero analytic derivative at a maximizing kernel. Enclose its finitely many real zeros by disjoint small complex disks with nonzero boundary values. Away from those disks uniform convergence precludes real zeros. Within each disk Rouché's theorem bounds their number by the finite limiting multiplicity. A sequence with unbounded transition counts is therefore impossible.

Finally take the compact space of kernels on $\mathbb R$ with the local weak-* topology, and its stationary probability laws for translations. This space is compact metrizable, by embedding it in a countable product of weak-* compact metrizable unit balls on bounded intervals with compatible restrictions. Translation is a continuous action; Gaussian convolution values and derivatives at a point are continuous by local convergence and uniform Gaussian tails. The local Fisher information is continuous by the same endpoint bound. Its average under a stationary law is therefore a continuous affine functional and attains its maximum. Averaging all translations of a periodic optimizer gives stationary value equal to its period average, so the maximum is at least the periodic supremum $\Gamma$. Conversely the periodization estimate (12.4) bounds the integral of $I_q$ on any interval of length $T$ by $T\Gamma+C$. Take expectation under the stationary law and $T\to\infty$ to obtain the reverse bound.

Choose a maximizing stationary law. For an independent uniform threshold $U$ on $[0,1]$, replacing $q(x)$ by $\mathbf1_{\{q(x)>U\}}$ preserves stationarity. The Fisher perspective inequality shows by Jensen that its mean information is at least the original mean, hence still maximal. This replacement is measurable: local integrals of $\mathbf1_{\{q>u\}}$ are jointly measurable in $(q,u)$, for instance by approximating the local kernels by dyadic conditional expectations and passing to limits at all thresholds except a conditional null set. Ergodic decomposition supplies a maximizing ergodic component, which is deterministic almost surely since the deterministic-kernel set is Borel and invariant. $\square$

The structure theorem does not bound the period of a global periodic optimizer or evaluate $\Gamma$. It gives a finite-jump representation on every bounded period range and attainment in the natural stationary relaxation. The pointwise information and adaptive-estimation comparisons remain [BHO18] and [KD22].

# 13. Numerical evidence, scope and open questions

## 13.1. Reproducible numerical checks

All the continuum results above are analytic statements. The accompanying computations diagnose formulas and illustrate their convergence; they do not replace a proof or provide interval-certified bounds.

For the ternary construction, the reproduction program checks the raw probabilities, their sum, the exact response formula by independent numerical Gaussian convolution, recovery of the complex Fourier component, and the three-root derivative identity. A grid of 4,001 points in $[-100,100]$ has minimum raw probability approximately $0.05931$, minimum response probability approximately $0.16713$, and minimum information approximately $0.04799$, consistent with the analytic bounds. Across nine convolution checks the maximum absolute discrepancy is $1.67\times10^{-16}$. A separate finite check of 609 binomial reference cells has maximum $nD$ below $0.157$, consistent with the elementary upper bound one. None of these finite grids is used to establish global positivity or a global information lower bound.

The tail-surgery diagnostic integrates the paired difference directly, avoiding subtraction of two nearly equal information integrals. Nine parameter pairs were evaluated with 70-digit arithmetic and one was independently repeated at 90 digits over an enlarged integration domain. For $\tau/\sigma=1.1$ and $T/\sigma=20,40,80$, the ratios of the actual gain to the leading expression in Theorem 9.3 are approximately $0.57437$, $0.98034$, and $1.00076$. Constants and the onset of this asymptotic are not uniform as $\tau/\sigma$ decreases to one.

The threshold-risk program integrates the posterior moments for every binomial count, using count symmetry. It covers $\sigma=1$, $r\in\{0.5,1,2\}$ and $n\in\{50,200,1000,5000\}$. The marginal probability sums differ from one by at most $3.83\times10^{-12}$, and the adaptive integrator's reported errors are at most $2.22\times10^{-11}$. At $n=5000$, the actual-risk to first-order-asymptotic ratios are $0.99856$, $1.56847$, and $0.36413$ for those three respective values of $r$. In particular, convergence in the critical and broad-prior regimes is slow; the broad-prior leading constant should not be used as an accurate moderate-sample approximation on the strength of the limit theorem alone.

## 13.2. Exact model and order of limits

The original binary information theorem concerns the entire measurable kernel class subject to global injectivity of the Gaussian-smoothed response. This is stronger than a restriction to raw monotone encoders and different from a condition on a particular estimator. The unrestricted two-boundary improvements in Section 9 lie outside that injective class. Their predictive $L^1$ proximity therefore does not contradict the identifiable-class stability theorem.

There is also an operational consequence for every unrestricted information maximizer. Fix $\tau>\sigma$ and a maximizing binary kernel $q^*$. Theorem 9.3 gives $J_{\tau,\sigma}(q^*)>J_{\tau,\sigma}(q_0)$, whereas Theorem 2.1 bounds the information of every globally identifiable binary kernel by the latter value. Thus $q^*$ is not globally identifiable. Lemma 11.3 and its posterior-martingale argument then imply $\lim_{n\to\infty}R_n(q^*,g_\tau)>0$. This conclusion holds for each maximizing kernel separately; it asserts no common positive lower bound over all such kernels. In this regime, every unrestricted average-information optimizer is inconsistent for ordinary location squared error under repeated homogeneous use.

The alphabet theorem concerns one homogeneous kernel: the same probabilities $q_j(x)$ are used independently on every sample, and private random seeds are not observed. Three refers to the number of output symbols, not three bits. A ternary symbol has a worst-case fixed binary representation using two bits; the result concerns alphabet size rather than a claim of equal binary communication cost. Conventional two-threshold scalar quantizers are a proper subclass of ternary kernels. The constructed kernel has noncontiguous, randomized encoding probabilities.

For each known $\sigma$, the same ternary encoder works for every fixed Gaussian prior $N(\mu,\tau^2)$ and every sample size. The decoder may use that prior and the sample size. The proven uniformity is in the limiting coefficients after $n\to\infty$ separately for each fixed prior. The onset of the limit may depend on $\mu$ and $\tau$. We do not assert a common finite-sample risk bound over all priors, a common onset sample size, or a finite real-line minimax risk. The binary obstruction concerns the prior-scale coefficient; it does not say that every fixed binary kernel must have a slower exponent in $n$ for every Gaussian prior. The explicit slower exponents in Section 10 are claims about a fixed deterministic threshold.

## 13.3. Questions left unresolved

For the unrestricted binary information objective, the exact value of $F(\tau)$, the locations of its optimizing transitions, the convergence rate $F-V_K$, and the first ratio at which a threshold loses global optimality remain open. The result for every $\tau>\sigma$ does not establish optimality for $\tau\le\sigma$, or a sharp transition at equality. The exact broad-prior constant $\Gamma$ and the existence of a globally optimizing period also remain undetermined, although Section 12 characterizes that constant and proves attainment in a stationary relaxation.

The factor 27 in the ternary theorem is explicit and universal, not best possible. Optimizing the asymptotic coefficient, determining quantitative prior-dependent onset bounds, and comparing finite-sample communication costs with heterogeneous or adaptive binary designs are further problems. The scalar results do not imply a corresponding alphabet threshold in higher-dimensional location models.

The source comparison is bounded by the stated retrieval scope. In particular, [LGCR15] and [LQRC16] were read through institutional abstracts and metadata, and the recent [FBZBD26] and [Ras26] comparisons use available primary abstracts rather than complete proof audits. The mathematical conclusions here are proved independently of those inaccessible details, and no worldwide priority certification or external peer review is claimed. No proof-assistant compilation accompanies this version.

# References

- **[BHO18]** L. P. Barnes, Y. Han and A. Özgür. A Geometric Characterization of Fisher Information from Quantized Samples with Applications to Distributed Statistical Estimation. Allerton 2018, pp. 16–23. DOI: [10.1109/ALLERTON.2018.8635899](https://doi.org/10.1109/ALLERTON.2018.8635899). [Author manuscript](https://web.stanford.edu/~aozgur/FisherAllerton.pdf), especially Section IV.
- **[KCV12]** S. Kar, H. Chen and P. K. Varshney. Optimal Identical Binary Quantizer Design for Distributed Estimation. IEEE Transactions on Signal Processing 60(7), 3896–3901 (2012). DOI: [10.1109/TSP.2012.2191777](https://doi.org/10.1109/TSP.2012.2191777). [Author manuscript](https://arxiv.org/pdf/1205.6907), Definition 1 and Theorem 1.
- **[KD22]** A. Kipnis and J. C. Duchi. Mean Estimation From One-Bit Measurements. IEEE Transactions on Information Theory 68(9), 6276–6296 (2022). DOI: [10.1109/TIT.2022.3174409](https://doi.org/10.1109/TIT.2022.3174409). [Author manuscript v4](https://arxiv.org/pdf/1901.03403v4), Theorem 7 and Lemma 11.
- **[VHCV14]** A. Vempaty, H. He, B. Chen and P. K. Varshney. On Quantizer Design for Distributed Bayesian Estimation in Sensor Networks. [arXiv:1407.7152](https://arxiv.org/abs/1407.7152), Section VI.
- **[VTS06]** P. Venkitasubramaniam, L. Tong and A. Swami. Score-Function Quantization for Distributed Estimation. CISS 2006. [Author manuscript](https://www.lehigh.edu/~pav309/papers/VenkTongSwami_Quant_06CISS.pdf).
- **[B12]** P. T. Boufounos. Universal Rate-Efficient Scalar Quantization. IEEE Transactions on Information Theory 58(3), 1861–1872 (2012). DOI: [10.1109/TIT.2011.2173899](https://doi.org/10.1109/TIT.2011.2173899). [Author manuscript](https://www.merl.com/publications/docs/TR2011-083.pdf).
- **[LQRC16]** X. Li, J. Guo, U. Rogers and H. Chen. Asymptotic Optimal Quantizer Design for Distributed Bayesian Estimation. ICASSP 2016, pp. 3711–3715. DOI: [10.1109/ICASSP.2016.7472370](https://doi.org/10.1109/ICASSP.2016.7472370). [University record](https://experts.boisestate.edu/en/publications/asymptotic-optimal-quantizer-design-for-distributed-bayesian-esti/). Full text unavailable in this review.
- **[FMB13]** R. Cabral Farias, E. Moisan and J.-M. Brossier. Optimal Asymmetric Binary Quantization for Estimation Under Symmetrically Distributed Noise. [arXiv:1310.6938](https://arxiv.org/abs/1310.6938), Sections IV–V.
- **[OT]** TensorFlow Probability. Owen's T function: definition and property P2.3. [Official mathematical implementation documentation](https://www.tensorflow.org/probability/api_docs/python/tfp/math/owens_t), accessed 26 November 2026. The special value used in (41) is classical; the proof is supplied here.
- **[MN15]** E. Mossel and J. Neeman. Robust Optimality of Gaussian Noise Stability. Journal of the European Mathematical Society 17(2), 433–482 (2015). DOI: [10.4171/JEMS/507](https://doi.org/10.4171/JEMS/507). [Author manuscript](https://arxiv.org/pdf/1210.4126), Section 5, Proposition 5.1 and Lemma 5.2.
- **[BBJ17]** M. Barchiesi, A. Brancolini and V. Julin. Sharp Dimension Free Quantitative Estimates for the Gaussian Isoperimetric Inequality. Annals of Probability 45(2), 668–697 (2017). DOI: [10.1214/15-AOP1072](https://doi.org/10.1214/15-AOP1072). [Author manuscript](https://arxiv.org/pdf/1409.2106), Proposition 4.
- **[MRB22]** I. Mazari and D. Ruiz-Balet. Quantitative Stability for Eigenvalues of Schrödinger Operator, Quantitative Bathtub Principle, and Application to the Turnpike Property for a Bilinear Optimal Control Problem. SIAM Journal on Mathematical Analysis 54(3), 3848–3883 (2022). DOI: [10.1137/21M1393121](https://doi.org/10.1137/21M1393121). [Author manuscript](https://arxiv.org/pdf/2010.10798), Proposition 24.
- **[U26]** Unknown-scale nonadaptive one-bit mean estimation. Unpublished manuscript, 25 November 2026. Predecessor for periodic dictionaries and Gaussian heat entropy budgets, not for the exact identifiable-channel optimum here.

- **[LGCR15]** Xia Li, Jun Guo, Hao Chen, Uri Rogers. The Performance Limit for Distributed Bayesian Estimation with Identical One-Bit Quantizers. 2015 IEEE Signal Processing and Signal Processing Education Workshop (SP/SPE), pp. 19–24 (2015). [Primary record](https://doi.org/10.1109/DSP-SPE.2015.7369521). Retrieval limited to the primary abstract or indexed metadata; full-text proof details were not used.
- **[BZFD24]** Luca Barletta, Ian Zieder, Antonino Favano, Alex Dytso. Binomial Channel: On the Capacity-Achieving Distribution and Bounds on the Capacity. IEEE International Symposium on Information Theory (ISIT), pp. 711–716 (2024). [Primary record](https://doi.org/10.1109/ISIT57864.2024.10619601). [Author text](https://arxiv.org/pdf/2401.12818).
- **[XB97]** Qun Xie, Andrew R. Barron. Minimax Redundancy for the Class of Memoryless Sources. IEEE Transactions on Information Theory 43(2), pp. 646–657 (1997). [Primary record](https://doi.org/10.1109/18.556120). [Author text](https://www.stat.yale.edu/~arb4/publications_files/MinimaxRedundancyForTheClassOfMemorylessSources.pdf). Retrieval limited to the primary abstract or indexed metadata; full-text proof details were not used.
- **[FBZBD26]** Antonino Favano, Mohammadamin Baniasadi, Ian Zieder, Luca Barletta, Alex Dytso. The Binomial Channel: On Capacity, Optimal Inputs, and Beta-Binomial Approximation. Author preprint (2026). [Primary record](https://arxiv.org/abs/2607.02683). Retrieval limited to the primary abstract or indexed metadata; full-text proof details were not used.
- **[LS26]** Ivan Lau, Jonathan Scarlett. Non-Adaptive 1-Bit Mean Estimation: Minimax Rates and the Sample-Interval Tradeoff. Author preprint (2026). [Primary record](https://arxiv.org/abs/2609.08564). [Author text](https://arxiv.org/pdf/2609.08564).
- **[KV26]** Ritesh Kumar, Shashank Vatedka. One-Bit Distributed Mean Estimation with Unknown Variance. Author preprint (2026). [Primary record](https://arxiv.org/abs/2501.18502). [Author text](https://arxiv.org/html/2501.18502v4).
- **[KMZZZ26]** Alkis Kalavasis, Anay Mehrotra, Manolis Zampetakis, Felix Zhou, Ziyu Zhu. Mean Estimation from Coarse Data: Characterizations and Efficient Algorithms. International Conference on Learning Representations (ICLR) (2026). [Primary record](https://proceedings.iclr.cc/paper_files/paper/2026/hash/947b63838c90f1485188b9c673bc3a14-Abstract-Conference.html). [Author text](https://arxiv.org/html/2602.23341v1).
- **[KZZ24]** Jieming Ke, Yanlong Zhao, Ji-Feng Zhang. Joint identification of system parameter and noise parameters in quantized systems. Systems & Control Letters 193 (2024). [Primary record](https://doi.org/10.1016/j.sysconle.2024.105941). [Author text](https://lsc.amss.ac.cn/~jif/paper/%5BJ171%5D.pdf). Retrieval limited to the primary abstract or indexed metadata; full-text proof details were not used.
- **[R16]** Miklos Rasonyi. On the identification of random variables from quantized observations. Author preprint (2016). [Primary record](https://arxiv.org/abs/1608.04697). [Author text](https://arxiv.org/pdf/1608.04697).
- **[Ras26]** Armon Rasooli. Compressed Single-Tone Frequency Estimation With Unknown Complex Gain: Singular Rates and Global Identifiability. Author preprint (2026). [Primary record](https://arxiv.org/abs/2608.30623). Retrieval limited to the primary abstract or indexed metadata; full-text proof details were not used.
- **[BF20]** Philippe Berthet, Jean-Claude Fort. Exact rate of convergence of the mean Wasserstein distance between the empirical and true Gaussian distribution. Electronic Journal of Probability 25 (2020). [Primary record](https://doi.org/10.1214/19-EJP410). [Author text](https://arxiv.org/pdf/2001.09817).
