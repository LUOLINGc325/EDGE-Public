---
title: "Forecast queries under intrinsic noise and conditional sampling: a monotone Gaussian comparison theorem"
author: "Research manuscript"
date: "27 November 2026"
lang: en
---

# Abstract

Exact conditional-distribution reports can expose information that is unstable under an arbitrarily small change of prior. Describing noise in one chosen numerical report does not by itself measure this instability: an unrestricted change of reporting scale can amplify the signal. We study two specified implementations of a conditional-law query, one with a total variation sensitivity-to-noise budget and one based only on conditional simulation samples. Both retain the original exact-query information results as separate, explicitly defined experiments.

The main mathematical result compares Gaussian channels after arbitrary finite-dimensional contractive encodings of a real state. For every prior, every signal-to-noise ratio and every square-integrable monotone target, the scalar identity encoding has no greater Bayes squared error than any such vector encoding. In fact its target posterior mean dominates in convex order. Monotonicity is necessary for this universal assertion: every nonmonotone target admits a three-point prior and a scalar contraction reversing the comparison at small positive signal strength. The proof uses a covariance inequality valid under every posterior and a Gaussian precision interpolation; the differentiation identity is an established tool.

For the two-scale forecast discontinuity, a direct conditional-monotonicity estimate then identifies the optimum over all total-variation-Lipschitz vector reports at every finite budget and every mixture perturbation in an explicit interval. A single probability report for the likelihood-ratio event attains it. The resulting critical budget is of order the inverse fourth power of the perturbation, with an exact limiting Bayes-risk curve. A separate binary-mixture theorem applies established adaptive Gaussian composition to bounded payoff-mean queries: under a pathwise budget the same event query is optimal for every decision loss, even when the payoffs are chosen adaptively. The nonlinear comparison and this affine Blackwell comparison have different scopes.

The conditional-sampling analysis describes the information in the full sample rather than only the performance of a chosen moment estimator. It studies the complete risk limit for bounded scale mixtures and the additional calibration coordinate needed when their variance is unknown. Classical local Gaussian experiment methods are explicitly distinguished from the forecasting and calibration conclusions. The work consists of written proofs and finite numerical diagnostics; it does not assert proof-assistant verification or external peer review.

# 0. Scope, inherited results and closest comparisons

## 0.1 Three experiments

| Experiment | Available message | Resource or restriction | What is optimized |
| --- | --- | --- | --- |
| Exact conditional-law query | A measurable functional of the designated conditional distribution | The original fixed-information DAG depth or agent scope | Maximal information and prediction risk |
| Noisy law report | A vector function of a conditional law followed by independent Gaussian noise | Euclidean sensitivity after whitening, measured relative to total variation | All finite-dimensional encoders and all decoders |
| Conditional-sample implementation | A function only of independent conditional simulation samples and public randomness | Number of samples; the encoder cannot also read the private state or exact law | Full-sample Bayes risk and arbitrary sample postprocessing |

An assertion in the third experiment is not automatically a lower bound in the first: the exact private state and exact conditional law would bypass the sampling restriction. Likewise a sensitivity budget is not an average transmit-power constraint. The second expert's exact sum observation is supplied as side information in the two-scale application; it is not silently charged to or estimated from the first expert's samples.

## 0.2 Mathematical preservation

The complete Gaussian query-depth theory is retained as a separate part of this manuscript. Its fixed-information DAG definition, maximal projection-word information, finite recovery, two-expert sharp depth, interval minimax formulas and independent-overlap nonlinear lower bounds have the original hypotheses and conclusions. Two previous supplements are retained as well: the noiseless discontinuity under a symmetric scale perturbation, and the risk limit for a specifically normalized variance report. The new results extend the latter comparison to entire constrained reporting classes and describe a different sampling interface; they do not replace or weaken the former theorems.

The sufficient finite-perturbation bound `η≤1/8` belongs only to the new exact noisy-report optimization. It is not asserted to be sharp. Earlier noiseless and fixed-report results on `η<1/2` keep their original range. The small-budget expansion of the limiting risk curve is not a relative-error expansion on every joint path of the perturbation and budget.

## 0.3 Net contribution and attribution

The central result is the contraction comparison with arbitrary finite-dimensional, possibly nonmonotone encodings, its target-function necessity, and the finite-parameter optimal event report. The use of posterior means, Gaussian noise differentiation, or a fourth-power local scale alone is not the contribution.

Krishnamurthy's *Convex Stochastic Dominance in Bayesian Localization, Filtering and Controlled Sensing POMDPs*, IEEE Transactions on Information Theory 66(5), 3187–3201 (2020), [DOI 10.1109/TIT.2019.2948598](https://doi.org/10.1109/TIT.2019.2948598), is a direct comparison benchmark. It obtains posterior-mean convex dominance and MMSE comparisons from observation-order conditions, including total positivity, single crossing and signed-ratio assumptions. The present proof instead imposes a pointwise Euclidean contraction on a possibly folding vector encoder and uses a posterior-wise covariance inequality. Ordered scalar observation comparisons have substantial prior theory; neither arbitrary-prior comparison nor convex dominance itself is claimed as new.

Gaussian differentiation is inherited from Guo–Shamai–Verdú, *Mutual Information and Minimum Mean-Square Error in Gaussian Channels*, IEEE Transactions on Information Theory 51(4), 1261–1282 (2005), [DOI 10.1109/TIT.2005.844072](https://doi.org/10.1109/TIT.2005.844072), and the subsequent MMSE literature, including Guo–Wu–Shamai–Verdú, *Estimation in Gaussian Noise: Properties of the Minimum Mean-Square Error*, IEEE Transactions on Information Theory 57(4), 2371–2385 (2011), [DOI 10.1109/TIT.2011.2111010](https://doi.org/10.1109/TIT.2011.2111010). The remote-target version required here is proved explicitly. Wu–Verdú's *Functional Properties of Minimum Mean-Square Error and Mutual Information*, IEEE Transactions on Information Theory 58(3), 1289–1301 (2012), [DOI 10.1109/TIT.2011.2174959](https://doi.org/10.1109/TIT.2011.2174959), is a continuity and regularity precedent; only its publicly accessible metadata and abstract were used in the present comparison.

The adaptive affine supplement uses the Gaussian transcript simulation underlying Smith–Thakurta, *Fully Adaptive Composition for Gaussian Differential Privacy* (2022), [arXiv:2210.17520](https://arxiv.org/abs/2210.17520), and related adaptive Gaussian composition work. Its Brownian endpoint argument is provided for completeness and for the bounded-event optimization; it is not counted as an independent new composition technique. This attribution is essential: a long transcript being reducible to one scalar Gaussian observation is already an established phenomenon under an appropriate pathwise precision budget.

The forecast-aggregation context also has direct statistical and noisy-report predecessors. Palley–Soll, *Extracting the Wisdom of Crowds When Information Is Shared*, Management Science 65(5), 2291–2309 (2019), [DOI 10.1287/mnsc.2018.3047](https://doi.org/10.1287/mnsc.2018.3047), includes noisy responses and empirical analysis. Lin–Chen, *Sample Complexity of Forecast Aggregation*, NeurIPS 2023 main conference, [DOI 10.52202/075280-1564](https://doi.org/10.52202/075280-1564), studies learning an aggregator from historical forecast-outcome samples. Our conditional-sample oracle is a within-task experiment and is not their historical-data resource; we do not claim to introduce either noisy forecasting or sample-complexity analysis of aggregation. The original query-DAG framework and linear independent-overlap benchmark remain attributed to Frongillo–Monroe–Neyman–Waggoner, [arXiv:2512.05271](https://arxiv.org/abs/2512.05271).

The local-experiment method in the sampling part is classical. Heinrich–Kahn, *Strong identifiability and optimal minimax rates for finite mixture estimation*, Annals of Statistics 46(6A), 2844–2870 (2018), [DOI 10.1214/17-AOS1641](https://doi.org/10.1214/17-AOS1641), is a relevant singular-mixture benchmark and cautions against assigning one universal rate to all mixture models. The sampling results below identify the particular conditional experiment and its calibration information, rather than claiming that an inverse-fourth-power scale is a new general statistical principle.

These are bounded comparisons with retrieved original papers and author versions. They do not establish worldwide priority. No publication or acceptance claim is inferred from the choice of comparison venue.

## 0.4 Reading and notation

The six parts use their own local section, equation, theorem and reference numbering. A reference within a part is local unless it names another part explicitly. Parts I–III contain the noise-budget and conditional-sampling results. Part IV retains the full Gaussian information-closure theory; Parts V–VI retain the exact-law discontinuity and the fixed-report limit. The symbols for the two limiting risk curves are related by \(\mathcal E(\lambda)=\mathcal R(\lambda^{-1/2})\), with the endpoint conventions stated in the relevant parts. This equality does not identify the underlying resource constraints of the different experiments.

## 0.5 A guide to the comparison

A noisy number has no intrinsic precision until its reporting units are specified. A reporter could otherwise multiply the same answer by a large constant before transmission. The sensitivity budget measures how much a report can change when the underlying conditional distribution changes, relative to the noise added to it. It therefore charges such amplification.

The main comparison asks whether bending a real state into a vector can improve prediction after Gaussian noise, when the bend cannot enlarge any pairwise distance. If the target increases or decreases consistently with the state, the straight scalar encoding is always at least as good. The proof compares the covariance under the same interpolating posterior. A target with a peak or trough behaves differently: a three-point example reverses the inequality.

Conditional sampling makes a different resource choice. The processor can inspect only independent draws from the conditional distribution. It may process them freely afterward, but cannot recover information absent from the full sample. At the critical budget, second and fourth empirical moments have separate roles: the second carries the state-dependent signal, while the fourth calibrates an unknown perturbation variance. This is a statement about that limiting experiment and those statistics, not a minimum number of arbitrary Borel messages.

# Part I. Contractive Gaussian encodings and intrinsic noisy reports

# Contractive Gaussian encodings of monotone targets

## 1. The exact comparison problem

Let Q be real and supported on a Borel subset D of R, let g:D -> R be a measurable target function, and let F:R -> R^d be a deterministic encoder. Write

\[
\operatorname{mmse}(A\mid O)=\inf_a\mathbb E(A-a(O))^2.
\]

The noise vectors below are standard Gaussian, independent of every input. The coding constraint is pointwise sensitivity, not average transmit power:

\[
\|F(q)-F(q')\|_2\le L|q-q'|. \tag{1}
\]

Output translations have no effect on risk. Thus a noise whitening and an output recentering can be applied before evaluating (1).

### Theorem 1 (exact Gaussian comparison)

Suppose E Q^2 < infinity and E g(Q)^2 < infinity. If g is nondecreasing or nonincreasing on D, then, for every finite d, every F satisfying (1), and every t >= 0,

\[
\operatorname{mmse}\bigl(g(Q)\mid \sqrt t\,LQ+Z\bigr)
\le
\operatorname{mmse}\bigl(g(Q)\mid \sqrt t\,F(Q)+Z_d\bigr). \tag{2}
\]

The prior of Q is arbitrary, including discrete and mixed priors. The decoder is unrestricted. Monotonicity is required only on D; g need not have a finite monotone extension across a finite endpoint of D. This matters when a bounded probability coordinate represents an unbounded private observation. This is a comparison for the stated target and loss, not a claim of Blackwell dominance for arbitrary decisions about Q.

The theorem also holds conditional on arbitrary side information U: for almost every u, g_u may be increasing or decreasing, and F_u may satisfy (1) with the same L. Apply (2) under each conditional law of Q given U=u and then integrate. Consequently it remains valid with public independent randomization, even if the finite output dimension depends on the seed. For an actual remote target Y, it suffices that g_u(q)=E[Y|U=u,Q=q] be monotone, because the residual Y-g_U(Q) is orthogonal to every channel-based estimate and has the same irreducible squared risk for both channels.

### Lemma 1.1 (posterior covariance inequality)

For any probability law mu on R with the necessary second moments, monotone g and F satisfying (1) obey

\[
\|\operatorname{Cov}_\mu(g(Q),F(Q))\|_2
\le L\big|\operatorname{Cov}_\mu(g(Q),Q)\big|. \tag{3}
\]

Proof. If Q' is an independent copy under mu, then

\[
\operatorname{Cov}_\mu(g,F)
=\frac12\mathbb E_\mu[(g(Q)-g(Q'))(F(Q)-F(Q'))].
\]

For nondecreasing g, the scalar (g(Q)-g(Q'))(Q-Q') is nonnegative. The triangle inequality and (1) therefore give

\[
\begin{aligned}
\|\operatorname{Cov}_\mu(g,F)\|
&\le\frac L2\mathbb E|g(Q)-g(Q')||Q-Q'|\\
&=L\operatorname{Cov}_\mu(g,Q).
\end{aligned}
\]

Replace g by -g for the nonincreasing case. This proves (3) under every posterior as well as under the initial prior. The fact that it survives arbitrary posterior reweighting is essential. Square-integrability of Q and g and the Lipschitz bound imply integrability of every term. QED.

### Lemma 1.2 (remote Gaussian differentiation)

For bounded scalar A and bounded vector H, and any additional observation V independent of the newly introduced Gaussian noise,

\[
\frac{d}{ds}\operatorname{mmse}(A\mid V,\sqrt s\,H+Z_d)
=-\mathbb E\|\operatorname{Cov}(A,H\mid V,\sqrt s\,H+Z_d)\|_2^2.
\tag{4}
\]

Here A and H may be arbitrarily dependent, and need not coincide. With finitely many independent channels, (4) is the partial derivative in the precision of the indicated channel, the remaining channels being included in V.

Proof. Conditional on V, realize the channel by the process dR_s=H ds+dB_s. The endpoint R_s is sufficient for its path: the likelihood of H=h is exp(h dot R_s-s||h||^2/2), and the Brownian bridge is independent of h. With m_s=E[A|V,R_s] and hbar_s=E[H|V,R_s], apply the quotient version of Ito's formula to the two likelihood integrals. Their common finite-variation terms cancel, giving

\[
dm_s=\operatorname{Cov}(A,H\mid V,R_s)\mathbin{\cdot}
       (dR_s-\bar h_s\,ds).
\]

The vector in parentheses is a continuous martingale with quadratic variation I_d ds: its conditional increment mean is zero by the defining posterior expectation, and subtracting its finite-variation drift does not change quadratic variation. Bounded inputs justify all integrals and conditional expectations. Ito's formula and the martingale property yield

\[
\frac{d}{ds}\mathbb E m_s^2
=\mathbb E\|\operatorname{Cov}(A,H\mid V,R_s)\|^2.
\]

Subtract from E A^2. Since R_s/sqrt(s) has the displayed Gaussian channel law, this is (4). The right derivative at zero follows by bounded convergence of the likelihood integrals. This is the remote-target version of classical Gaussian posterior/MMSE differentiation; the differentiation device itself is not claimed as new. QED.

### Proof of Theorem 1

First assume Q and g(Q) are bounded. The encoder is then bounded after translation. For 0 <= a <= 1, observe

\[
O_a=(\sqrt{at}\,LQ+Z_0,\sqrt{(1-a)t}\,F(Q)+Z_d).
\]

Set r(a)=mmse(g(Q)|O_a). The two partial derivatives in Lemma 1.2 and the chain rule give

\[
r'(a)=-t\,\mathbb E\left[
 L^2\operatorname{Cov}(g(Q),Q\mid O_a)^2
 -\|\operatorname{Cov}(g(Q),F(Q)\mid O_a)\|_2^2\right]\le0.
\tag{5}
\]

The inequality is Lemma 1.1 applied to the posterior given O_a, pointwise. Endpoint continuity follows from bounded likelihood integrals or ordinary total-variation continuity of Gaussian shifts. Integrate (5) to obtain r(1)<=r(0), which is (2).

For unbounded Q and g(Q), condition the prior on

\[
A_M=\{|Q|\le M,\ |g(Q)|\le M\}.
\]

These events increase to full probability. The restriction of g to their supports is still monotone, and the restriction of F is still L-Lipschitz. The bounded result therefore holds for every conditional prior with positive mass. Under either of the two fixed channel kernels, the joint laws of the target and observation converge in total variation to the original law. Their squared target tails are uniformly integrable, since E g(Q)^2 is finite and P(A_M)->1.

For completeness, the risk-continuity fact used here is elementary. For a clipped target A^K in [-K,K], estimators may be clipped to the same interval, so the loss is bounded by 4K^2 and two joint laws differing by epsilon in total variation have optimal risks differing by at most 4K^2 epsilon. Moreover, the distance-to-subspace interpretation in L2 gives

\[
\left|\sqrt{\operatorname{mmse}(A\mid O)}-
\sqrt{\operatorname{mmse}(A^K\mid O)}\right|
\le\|A-A^K\|_2. \tag{6}
\]

First let M tend to infinity at fixed K, then let K tend to infinity. This passes both risks to the desired limit. No exponential moment of Q^2 or F(Q)^2 is required, and no unjustified Gaussian likelihood L2 expansion is used. Conditional and randomized forms follow as stated above. QED.

## 2. Necessity: monotonicity is the complete universal classification

### Theorem 2 (three-point obstruction)

For a real-valued function g:R->R, the following are equivalent.

1. g is nondecreasing or nonincreasing.
2. For every finitely supported prior on Q, every finite d, every 1-Lipschitz F:R->R^d and every t>0, the identity channel has no larger squared-error Bayes risk for g(Q) than the channel with encoder F.

If g is not monotone in either direction, a three-point prior and a scalar 1-Lipschitz encoder already violate the comparison at all sufficiently small positive t.

Proof. Sufficiency is Theorem 1. For necessity, a function that is neither nondecreasing nor nonincreasing has q1< q2< q3 for which g2=g(q2) is strictly above both g1 and g3, or strictly below both. (Otherwise every middle value lies between the two endpoint values, which forces one consistent order on all pairs.) Negating g if necessary, assume a strict peak.

Fix p2 in (0,1). Vary p1 from 0 to 1-p2 and set p3=1-p2-p1. The covariance Cov(g(Q),Q) is continuous in p1. At p1=0 it is p2(1-p2)(g3-g2)(q3-q2)<0; at p1=1-p2 it is p2(1-p2)(g2-g1)(q2-q1)>0. There is therefore an interior choice with Cov(g(Q),Q)=0 and all three probabilities positive.

Let

\[
M=\max_{i< j}\frac{|g_i-g_j|}{q_j-q_i}>0,
\qquad F(q_i)=g_i/M.
\]

Linear interpolation between these values and constant extension outside [q1,q3] give a globally 1-Lipschitz scalar F. Under the selected prior,

\[
\operatorname{Cov}(g(Q),F(Q))=\operatorname{Var}(g(Q))/M>0.
\]

Both channel risks equal Var(g(Q)) at t=0. By (4), their right derivatives there are respectively zero for the identity channel and -Var(g(Q))^2/M^2<0 for F. The strict reverse inequality follows for all sufficiently small t>0. QED.

Example: Q uniform on {-1,0,1}, g(Q)=1{Q=0}, F(Q)=|Q|. Then Cov(g,Q)=0 while Cov(g,F)=-2/9. The identity has zero first-order gain and F has first-order gain 4t/81. This example also explains why Theorem 1 must not be advertised as a target-free Blackwell comparison.

## 3. A posterior-mean convex-order strengthening

### Theorem 3

Under Theorem 1, set

\[
M_{\rm id}=E[g(Q)|\sqrt t\,LQ+Z],\qquad
M_F=E[g(Q)|\sqrt t\,F(Q)+Z_d].
\]

Then M_F is smaller than M_id in convex order. Thus E Phi(M_F)<=E Phi(M_id) for every convex Phi for which the expectations are well defined, with the standard extended-value convention; both posterior means have expectation E g(Q). The assertion also holds conditional on side information as in Theorem 1.

Proof. For bounded g and Q and smooth convex Phi, Ito's formula in Lemma 1.2 gives the partial derivative

\[
\frac{\partial}{\partial s}E\Phi(E[g|V,\sqrt s H+Z])
=\frac12 E[\Phi''(E[g|V,\sqrt s H+Z])\,
          \|\operatorname{Cov}(g,H|V,\sqrt s H+Z)\|^2].
\tag{7}
\]

Use the same two-channel interpolation. At any fixed interpolating posterior, the factor Phi'' of its posterior mean is the same in both partial derivatives and is nonnegative. Lemma 1.1 therefore makes the total derivative nonnegative. This proves the expectation comparison. Smooth convex approximations establish it for Phi(x)=(x-c)_+ for every real c. For the unbounded case use the conditioning truncation from Theorem 1. Under that truncation the joint laws converge in total variation and g is uniformly integrable. The posterior-mean call expectations also converge: for bounded g this follows from total variation and the variational identity E[(E[g|O]-c)_+]=sup_{0<=h(O)<=1}E[(g-c)h(O)]; truncate g in L1 to obtain the general case. Equality of means and all call inequalities characterize convex order. QED.

The result compares posterior means of a monotone target. It does not assert simulation of the full vector experiment from the scalar experiment for arbitrary target functions.

## 4. Intrinsic normalization of the forecast experiment

Retain the existing two-scale family: S_eta is 1-eta or 1+eta equiprobably, X_eta=sqrt(S_eta)G1, Y_eta=sqrt(S_eta)G2 and U_eta=X_eta+Y_eta, where G1,G2 are independent standard Gaussians. Assume 0< eta<1/2. The second expert provides U_eta exactly. Let

\[
\nu_{\eta,-}=N(0,1-\eta),\quad \nu_{\eta,+}=N(0,1+\eta),\quad
K_\eta(x)=\mathcal L(Y_\eta|X_\eta=x).
\]

The first expert's conditional law lies on the binary-mixture segment:

\[
K_\eta(x)=(1-p_\eta(x))\nu_{\eta,-}+p_\eta(x)\nu_{\eta,+},\quad
m_\eta(x)=1-\eta+2\eta p_\eta(x).
\tag{8}
\]

Use d_TV(P,Q)=sup_A |P(A)-Q(A)|. Put

\[
\delta_\eta=d_{\rm TV}(\nu_{\eta,-},\nu_{\eta,+}),\qquad
\kappa_\eta=\delta_\eta/(2\eta).
\]

Then, exactly,

\[
d_{\rm TV}(K_\eta(x),K_\eta(x'))
=\kappa_\eta |m_\eta(x)-m_\eta(x')|. \tag{9}
\]

This follows by factoring the difference of the two mixtures. Unlike a numerical report coordinate, total variation belongs to the probability laws themselves.

Let A_eta be the likelihood-ratio event where the density of nu_eta,+ exceeds that of nu_eta,-. It is

\[
A_\eta=\{|y|>c_\eta\},\qquad
c_\eta^2=\frac{1-\eta^2}{2\eta}\log\frac{1+\eta}{1-\eta}. \tag{10}
\]

The scalar query K -> K(A_eta) is globally TV-1-Lipschitz and its variation along (8) equals the distance in (9). It is a probability forecast and is uniquely elicited by the binary Brier score on 1{Y in A_eta}. No unbounded payoff or arbitrary report amplification is needed.

If Phi denotes the standard Gaussian CDF and phi its density, then

\[
\delta_\eta=2\left[\Phi\left(\frac{c_\eta}{\sqrt{1-\eta}}\right)
                        -\Phi\left(\frac{c_\eta}{\sqrt{1+\eta}}\right)\right],
\qquad \kappa_\eta\longrightarrow\phi(1). \tag{11}
\]

The last limit follows from c_eta->1 and the first-order difference of the two CDF arguments. In particular the calibration factor is explicit and independent of a chosen score's numerical labeling.

### Admissible class

For each eta, choose any finite d and a jointly measurable law report H_eta taking values in R^d. After noise whitening, require

\[
\|H_\eta(K)-H_\eta(K')\|_2
\le\sqrt{B_\eta}\,d_{\rm TV}(K,K') \tag{12}
\]

on the full binary-mixture segment, and receive H_eta(K_eta(X_eta))+Z_d. The theorem permits the larger class requiring (12) only on that segment; a globally TV-Lipschitz reporting rule is consequently covered. The best decoder observes U_eta as well. A public independent seed may select d and H_eta, provided (12) holds for every selected rule outside a seed-null set. Reports are chosen before data; realized-transcript feedback is outside this theorem.

Separate scalar reports H_j with independent noises sigma_j Z_j and TV-Lipschitz constants L_j are covered whenever sum_j L_j^2/sigma_j^2<=B_eta. The aggregate constraint (12) can be less restrictive, so the upper bound addresses a full vector reporting class. Multiplying a report by a factor multiplies its sensitivity-to-noise budget by the square of that factor; it no longer changes the experiment without changing the charged resource.

Let V_eta(B_eta) be the infimum of mean-square prediction risk over this entire class, all finite dimensions, all admissible randomization and all measurable decoders. Set

\[
\lambda_\eta=\eta^4\kappa_\eta^2 B_\eta.
\tag{13}
\]

## 4A. Exact optimum at every finite small mixture and every budget

The following finite-parameter result strengthens the asymptotic optimization statement to an exact optimum throughout an explicit perturbation interval.

### Lemma 4A.1 (finite-mixture conditional monotonicity)

For 0< eta<=1/8 and any fixed u>0, the function

\[
r\longmapsto E[Y_\eta\mid U_\eta=u,|X_\eta|=r]
\]

is strictly decreasing on [0,infinity). It is strictly increasing for u<0 and constant for u=0. Hence the same monotonicity holds when the conditioning variable r is replaced by p_eta(r), m_eta(r), or K_eta(r)(A_eta), since each of those three quantities is strictly increasing in r.

Proof. Up to a common positive factor, the joint radial density of (X_eta,Y_eta) is h(x^2+y^2), where

\[
h(t)=\frac{1}{2(1+\eta)}e^{-t/[2(1+\eta)]}
     +\frac{1}{2(1-\eta)}e^{-t/[2(1-\eta)]}.
\]

Write

\[
\alpha=\frac1{2(1+\eta)},\quad
\Delta=\frac{\eta}{1-\eta^2},\quad
C=\frac{1-\eta}{1+\eta},\quad
l(t)=-(\log h)'(t)=\alpha+\frac{\Delta}{1+Ce^{\Delta t}}.
\]

Then l(t)>=alpha and

\[
0\le-l'(t)=\frac{\Delta^2Ce^{\Delta t}}{(1+Ce^{\Delta t})^2}
\le\frac{\Delta^2}{C}e^{-\Delta t}.
\tag{21}
\]

Fix u>0 and put a=(u-r)^2+r^2, b=(u+r)^2+r^2 and ell=log h(a)-log h(b). For r>=0, b-a=4ur and a,b>=r^2, so ell>=0. Moreover

\[
0\le l(a)-l(b)\le\frac{4ur\Delta^2}{C}e^{-\Delta r^2}.
\]

Differentiating ell and using sup_{z>=0} z exp(-z)=1/e yields

\[
\begin{aligned}
\ell_r
&=2u(l(a)+l(b))-4r(l(a)-l(b))\\
&\ge4u\alpha-\frac{16ur^2\Delta^2}{C}e^{-\Delta r^2}\\
&\ge4u\left(\alpha-\frac{4\Delta}{Ce}\right)>0.
\tag{22}
\end{aligned}
\]

The final strict inequality is uniform on 0< eta<=1/8: alpha>=4/9, Delta<=8/63, C>=7/9 and e>2 imply

\[
\frac{4\Delta}{Ce}<\frac{16}{49}<\frac49\le\alpha.
\]

Given U=u and |X|=r, the two signs of X have odds h(a)/h(b)=exp(ell). Therefore

\[
E[Y_\eta\mid U_\eta=u,|X_\eta|=r]=u-r\tanh(\ell/2). \tag{23}
\]

For r>0, ell>0 and ell_r>0, so the derivative of (23) in r is strictly negative. Its value is continuous at r=0, giving strict decrease on the whole half-line. Reflection proves the case u<0; symmetry gives zero when u=0. The posterior odds for the larger scale, as derived in Part V, are a positive constant times exp(eta r^2/(1-eta^2)); thus p_eta(r) is strictly increasing, as are the stated affine transforms. QED.

### Theorem 4A (finite-parameter single-query optimality)

For every 0< eta<=1/8 and every 0<=B< infinity, the exact optimum of the entire nonlinear vector reporting class (12) is

\[
V_\eta(B)
=\operatorname{mmse}\left(Y_\eta\mid U_\eta,
          \sqrt B\,K_\eta(X_\eta)(A_\eta)+Z\right).
\tag{24}
\]

One scalar, uniquely elicitable event-probability query attains this value. Arbitrarily many finite nonlinear law reports, arbitrary nonlinear decoding and independent public randomization do not improve it at the same sensitivity-to-noise budget.

Proof. Let T=K_eta(X_eta)(A_eta). Since the event A_eta attains total variation between the two mixture endpoints, equation (9) says that T parameterizes the full mixture segment isometrically: |T(K)-T(K')|=d_TV(K,K'). Every report H satisfying (12) therefore factors along that segment as F(T), where F is sqrt(B)-Lipschitz. Extend F beyond the interval by endpoint clamping. Lemma 4A.1 proves that g_u(t)=E[Y_eta|U_eta=u,T=t] is monotone for each u. The conditional remote-target version of Theorem 1 gives (24) as a lower bound on every admissible vector code. The single report H(K)=sqrt(B)K(A_eta) satisfies (12) globally on probability measures and attains equality. Conditioning on a public seed proves the randomized assertion. For B=0 all reports are constant and the risk is 1/2. QED.

The restriction eta<=1/8 is an explicit sufficient region established by (22). This file does not claim that the number 1/8 is optimal or that (24) has been proved for the full earlier range eta<1/2. None of the earlier results on that larger range is withdrawn.

## 5. Exact optimum of the limiting experiment

Let X,Y be independent N(0,1), U=X+Y and Q=(X^2-1)/2. For lambda in [0,infinity), define

\[
\mathcal E(\lambda)=\operatorname{mmse}(Y\mid U,\sqrt\lambda Q+Z),
\quad
\mathcal E(\infty)=\operatorname{mmse}(Y\mid U,|X|).
\tag{14}
\]

The curve in Part VI is R(c)=E(c^{-2}) for positive c, with the endpoints interchanged.

### Theorem 4 (full-class critical law)

For every sequence eta decreasing to zero and every nonnegative B_eta such that lambda_eta converges to lambda in the extended interval [0,infinity],

\[
V_\eta(B_\eta)\longrightarrow\mathcal E(\lambda). \tag{15}
\]

For every such sequence an asymptotically optimal design consists of the single likelihood-ratio-event probability query K_eta(X_eta)(A_eta), transmitted with the full available sensitivity budget. No nonlinear vector of reports and no increase in their finite number improves the limiting risk under (12).

This gives the exact all-SNR optimum of the normalized nonlinear reporting class, including the critical regime. It proves the common scale B_eta of order eta^{-4}; it does not merely exhibit one sufficient report or one lower bound with an unmatched constant.

### Proof

**Step 1: scalarization of the whole reporting class.** Let

\[
q_\eta(x)=(m_\eta(x)-1)/\eta^2.
\]

Parameterize the mixture segment by q in [-1/eta,1/eta], with p=(1+eta q)/2. Subtract the deterministic report at p=1/2. By (9) and (12), the resulting report can be written

\[
\sqrt{\lambda_\eta}\,F_\eta(q_\eta(x)),
\]

where F_eta is 1-Lipschitz into R^d and F_eta(0)=0. Extend F_eta to all R by clamping q to its interval. This preserves its Lipschitz constant, in every dimension. When B_eta=0 the report is constant and its risk is 1/2.

**Step 2: a uniform experiment comparison at bounded lambda.** The already established Bayes formula is

\[
m_\eta(x)=1+\eta\tanh\left[-\frac12\operatorname{arctanh}(\eta)
                    +\frac{\eta x^2}{2(1-\eta^2)}\right].
\]

It implies q_eta(x)->q_0(x)=(x^2-1)/2 and, for 0< eta<=1/2, a uniform bound |q_eta(x)|<=C(1+x^2). More quantitatively, |tanh a-a|<=|a|^3/3 and the elementary expansions of arctanh and 1/(1-eta^2) give

\[
|q_\eta(x)-q_0(x)|\le C\eta^2(1+|x|^6). \tag{16}
\]

The joint density P_eta of (X_eta,Y_eta) converges in total variation to the independent standard Gaussian density P_0. Comparing first the priors under the same channel kernel, then the two Gaussian channel means under P_0, gives

\[
\begin{aligned}
d_{\rm TV}\bigl(\mathcal L_\eta(Y_\eta,U_\eta,
    \sqrt{\lambda_\eta}F_\eta(q_\eta(X_\eta))+Z_d),
\mathcal L_0(Y,U,\sqrt{\lambda_\eta}F_\eta(q_0(X))+Z_d)\bigr)\\
\le d_{\rm TV}(P_\eta,P_0)
 +\frac{\sqrt{\lambda_\eta}}2 E_0|q_\eta(X)-q_0(X)|.
\tag{17}
\end{aligned}
\]

The Gaussian shift bound used in (17) is TV(N(a,I_d),N(b,I_d))<=||a-b||/2; it follows from the exact Gaussian KL and Pinsker, and has no dimension factor. The right side tends to zero whenever lambda_eta is bounded. It is uniform over the reporting functions, their dimensions and public seeds.

The target second-moment tails are uniformly integrable because its normal-mixture variances lie in [1/2,3/2]. Applying (6) and the bounded-target TV bound therefore turns (17) into uniform convergence of the corresponding Bayes risks. This step permits eta-dependent encoders and an arbitrarily growing number of finite channels; pointwise convergence of a single encoder would not suffice.

**Step 3: exact optimization in the Gaussian experiment.** Given U=u and Q=q, put r=sqrt(1+2q). The two possible values of X are +-r and have odds exp(2ur). Hence

\[
g_u(q)=E[Y|U=u,Q=q]=u-r\tanh(ur). \tag{18}
\]

For r>0,

\[
\frac{d}{dq}g_u(q)=-\frac{\tanh(ur)}r-u\operatorname{sech}^2(ur).
\]

Thus g_u is strictly decreasing when u>0, strictly increasing when u<0, and constant when u=0; the boundary derivative at q=-1/2 is -2u. Theorem 1 conditional on U now gives

\[
\operatorname{mmse}(Y|U,\sqrt{\lambda_\eta}F_\eta(Q)+Z_d)
\ge\mathcal E(\lambda_\eta). \tag{19}
\]

Combining (17)-(19) proves the required uniform limiting lower bound for finite lambda. The event query in (10) has exactly unit slope after the scalarization, so F_eta(q)=q on the model segment and attains the matching limiting upper bound. Continuity of E at finite lambda follows from TV continuity of Gaussian kernels, truncation of the square-integrable target, and, at lambda=0, the same Gaussian shift bound with E|Q|< infinity.

**Step 4: diverging precision.** Every report is a noisy function of |X_eta|, so even the unrestricted class is bounded below by mmse(Y_eta|U_eta,|X_eta|). The latter tends to E(infinity), since P_eta->P_0 in TV and deterministic pushforward preserves that convergence, with uniformly integrable target squares. For the event query the equivalent observation is q_eta(X_eta)+lambda_eta^{-1/2}Z. On the common construction with G1,G2,S_eta,Z this converges in probability to Q, while U_eta->U and Y_eta->Y. Insert this observation into the continuous predictor

\[
h(u,z)=u-\sqrt{\max(1+2z,0)}\,
                  \tanh\bigl(u\sqrt{\max(1+2z,0)}\bigr),
\]

clip its output at any fixed level, pass to the limit in risk by target uniform integrability, and finally remove the output clip. This attains the lower bound. No relation between the rates lambda_eta->infinity and eta->0 is needed. QED.

### Corollary 4.1 (curve properties)

E(0)=1/2. For 0< lambda< infinity,

\[
0<\mathcal E(\infty)<\mathcal E(\lambda)<1/2.
\]

The function is strictly decreasing on (0,infinity). Its low-precision right derivative is

\[
\mathcal E'(0+)=-\frac18,
\qquad \mathcal E(\lambda)=\frac12-\frac\lambda8+o(\lambda). \tag{20}
\]

Proof. Gaussian conditioning gives X|U=u ~ N(u/2,1/2), whence Cov(Y,Q|U=u)=-u/4 and E[Cov(Y,Q|U)^2]=E U^2/16=1/8. The remote Gaussian derivative gives (20), justified by the finite Gaussian moments, or by bounded-input truncation followed by dominated convergence of the conditional covariance. For any positive finite precision, the posterior law of Q given U and the noisy message has a strictly positive density on (-1/2,infinity). For u!=0 the function in (18) is strictly monotone, so its posterior covariance with Q is nonzero. The derivative is strictly negative. Exact knowledge of Q strictly dominates a finite-noise observation because g_u is nonconstant and every such posterior remains nondegenerate. Finally,

\[
\mathcal E(\infty)=E[X^2\operatorname{sech}^2(UX)]>0,
\]

and the strict upper bound 1/2 follows, for example, from the nonzero conditional covariance at zero precision. QED.

Equation (20) is a property of the limiting curve. It is not asserted here as a uniform first-order expansion for every joint path eta->0 and lambda_eta->0. Proving that stronger relative-error statement requires a separate uniform differentiation argument; (15) does not by itself supply it.

## 6. What this resolves and what remains outside scope

Without a sensitivity constraint, relabeling or amplifying a conditional-variance report can alter its eta^2 noise threshold. The normalized class (12) charges that amplification in the resource B_eta. Theorem 4 optimizes over the whole allowed nonlinear vector class and produces a matching single probability-query design at every critical signal-to-noise level. The common eta^{-4} resource law and the exact curve are therefore independent of a chosen numerical score label.

Theorem 1 supplies the general reusable mechanism: contractive encoders cannot improve Gaussian-noise estimation of an ordered target. Theorem 2 characterizes exactly when that universal comparison is valid. Theorem 3 records the corresponding posterior-mean order. These results do not depend on Gaussianity of the source prior, and the forecast application uses Gaussianity only to establish the monotonicity of its conditional target regression and to identify the limit experiment.

The constraints are substantive and must be stated with the conclusions. Mere amplitude bounds without sensitivity bounds admit discontinuous threshold queries and do not imply this phase law. Theorem 4 does not treat arbitrary feedback-dependent nonlinear Lipschitz queries, noisy transmission of U, unknown-prior estimation, arbitrary query depth, or a source-channel average-power budget. Existing Gaussian information-closure and noiseless discontinuity results are retained on their original scopes.

## 7. Primary-source positioning checked in this derivation

1. D. Guo, S. Shamai and S. Verdu, *Mutual Information and Minimum Mean-Square Error in Gaussian Channels*, IEEE Transactions on Information Theory 51(4), 1261-1282 (2005), DOI https://doi.org/10.1109/TIT.2005.844072. The I-MMSE/continuous-time Gaussian estimation bridge is established prior work and receives no novelty credit. Author preprint: https://arxiv.org/abs/cs/0412108 .
2. D. Guo, Y. Wu, S. Shamai and S. Verdu, *Estimation in Gaussian Noise: Properties of the Minimum Mean-Square Error*, IEEE Transactions on Information Theory 57(4), DOI https://doi.org/10.1109/TIT.2011.2111010. Full author manuscript inspected at https://arxiv.org/html/1004.3332v1 ; Sections II-B, IV and V supply conditional-MMSE and posterior derivative context. The derivative calculus in Lemma 1.2 is inherited methodology.
3. Y. Wu and S. Verdu, *Functional Properties of Minimum Mean-Square Error and Mutual Information*, IEEE Transactions on Information Theory 58(3) (2012), DOI https://doi.org/10.1109/TIT.2011.2174959. Primary institutional metadata and abstract were located; the complete final source was not inspected in this derivation. Its continuity theory is relevant to Step 2, whose required TV-plus-tail fact is proved directly here.
4. Parts IV–VI use the Frongillo et al. additional-query framework and the Ding conditional-scale references cited there. Those frameworks, Gaussian regression, the two-component likelihood ratio, Pinsker's inequality and basic elicitation of bounded-event probabilities are inherited.

The source comparison is limited to the inspected material and does not establish worldwide priority for Theorems 1–3.


# Part II. Adaptive bounded-mean queries

# Exact comparison of adaptive bounded-mean queries on a binary mixture line

This is an application supplement. The Brownian endpoint sufficiency argument is classical. A particularly direct precedent is Smith–Thakurta, *Fully Adaptive Composition for Gaussian Differential Privacy* (2022), [arXiv:2210.17520](https://arxiv.org/abs/2210.17520): its Gaussian transcript simulation under a pathwise sum-of-squared-precisions budget supplies the same core comparison mechanism, with a binary parameter in its privacy statement. The proof below spells out the real mixing-parameter application and the optimizing bounded event query. Gaussian adaptive composition is not claimed as a new technique. No claim about arbitrary nonlinear or power-constrained feedback encoders is made.

## A1. Experiment and normalization

Let \(\mu_0,\mu_1\) be two known probability measures on a standard Borel space. For \(\theta\in[0,1]\), let
\[
K_\theta=(1-\theta)\mu_0+\theta\mu_1,\qquad
\delta=\sup_A|\mu_1(A)-\mu_0(A)|.
\]
The unknown mixing weight \(\Theta\) may have any joint law with a target \(V\) and side information \(U\). A protocol chooses finitely many bounded Borel payoffs \(f_j\), noise standard deviations \(\sigma_j>0\), and a stopping decision predictably from \(U\), its independent random seed and previous reports. At stage \(j\) it receives
\[
R_j=\int f_j\,dK_\Theta+\sigma_j Z_j,
\]
where the \(Z_j\) are independent standard normals independent of the state and seed. An almost surely finite number of stages is allowed. These are bounded-mean queries: the query returns an expectation, and the noise is applied to that real expectation. The protocol cannot transmit a second uncharged statistic of the private state.

Write \(\operatorname{osc}(f)=\sup f-\inf f\); replacing extrema by essential bounds under \(\mu_0+\mu_1\) gives the same experiment. The resource constraint is the pathwise inequality
\[
\sum_j\frac{\operatorname{osc}(f_j)^2}{\sigma_j^2}\le B,
\tag{A1}
\]
where \(B\ge0\) is deterministic. Thus translating a report has no cost and multiplying both its payoff and noise by the same nonzero number leaves its cost unchanged. The theorem does not replace a pathwise bound by an expected-cost bound.

## A2. Exact universal optimum

**Theorem A (one-event optimality, including adaptive choice).** In the experiment above, the pair
\[
\left(U,\ \Theta+\frac{Z}{\delta\sqrt B}\right)
\tag{A2}
\]
Blackwell-dominates the entire transcript of every admissible protocol whenever \(\delta B>0\). Here Blackwell domination means that a state-independent randomization of (A2), the observed \(U\), and an independent seed generates exactly the same conditional distribution of the transcript for every value of the state. One bounded event-probability query attains (A2). Consequently this one query is optimal for every prior, every target \(V\), and every decision loss for which the Bayes risks are defined. If \(\delta B=0\), every admissible transcript is conditionally independent of the state given \(U\) and the public seed.

**Proof.** The signed measure \(\mu_1-\mu_0\) has total mass zero. For each bounded payoff,
\[
a_j=\int f_j\,d\mu_0,\qquad b_j=\int f_j\,d(\mu_1-\mu_0),\qquad
|b_j|\le\delta\operatorname{osc}(f_j).
\tag{A3}
\]
The inequality follows by translating and scaling the payoff into \([0,1]\), then applying the positive and negative parts of the signed measure. In particular the query has the exact affine form \(a_j+b_j\Theta+\sigma_jZ_j\), and
\[
\sum_j t_j\le T:=\delta^2B,\qquad t_j:=b_j^2/\sigma_j^2.
\tag{A4}
\]

Suppose first \(T>0\). Given the scalar endpoint \(W_T=T\Theta+\sqrt T Z\), generate an independent standard Brownian bridge \(\beta\) on \([0,T]\) and put
\[
W_s=(s/T)W_T+\beta_s.
\tag{A5}
\]
Conditional on \(\Theta=\theta\) and \(U\), this is a Brownian motion with constant drift \(\theta\): its mean is \(s\theta\) and its covariance is \(\min(s,t)\). The bridge randomization in (A5) does not depend on \(\theta\), the target, or the prior.

Run the proposed protocol using this path. After its first \(j-1\) reports, let \(s_{j-1}=\sum_{i< j}t_i\). Its chosen payoff and noise determine \(a_j,b_j,t_j\). If \(b_j\ne0\), generate
\[
R_j=a_j+\frac{\sigma_j^2}{b_j}
       \bigl(W_{s_{j-1}+t_j}-W_{s_{j-1}}\bigr).
\tag{A6}
\]
Conditional on the current history and the state, the increment is normal with mean \(\theta t_j\) and variance \(t_j\). Hence (A6) has precisely mean \(a_j+b_j\theta\) and variance \(\sigma_j^2\). The next Brownian time is determined from information available at the current time, and never exceeds \(T\), by (A4). The independent-increment property at these stopping times follows equivalently by conditioning on the chosen next duration and the Brownian strong Markov property. If \(b_j=0\), generate the independent state-free normal \(a_j+\sigma_jZ_j\). Induction proves the correct finite transcript laws; almost sure finite stopping yields the same assertion for the full transcript. All randomness used by this simulation, apart from the given endpoint, is state-independent. This proves domination.

Choose a positive Hahn set \(A\) for \(\mu_1-\mu_0\). It satisfies \(\mu_1(A)-\mu_0(A)=\delta\). The query \(f=\mathbf1_A\), transmitted with variance \(1/B\), has cost \(B\) and, after subtracting \(\mu_0(A)\) and dividing by \(\delta\), is exactly (A2). This proves attainment. If \(\delta=0\), (A3) gives \(b_j=0\) at each stage. If \(B=0\), (A1) forces zero oscillation for every positive-variance query, again giving only state-free reports. This proves the endpoints. \(\square\)

**Scope distinction.** The theorem permits adaptation of the bounded payoff to earlier noisy reports. It does not say that feedback never helps communication over a Gaussian channel: the encoder here is an affine functional of a single mixture weight and pays (A1). It also does not give Blackwell comparison of arbitrary nonlinear Lipschitz encodings. The latter class is treated separately by a squared-loss comparison with a monotone conditional target.

## A3. Exact two-scale application

For the inherited forecasting example, \(S_\eta=1\pm\eta\) with equal probabilities, \(X_\eta=\sqrt{S_\eta}G_1\), \(Y_\eta=\sqrt{S_\eta}G_2\), and the receiver has exact side information \(U_\eta=X_\eta+Y_\eta\). Given \(X_\eta=x\), the target law is
\[
K_{\eta,x}=(1-p_\eta(x))N(0,1-\eta)+p_\eta(x)N(0,1+\eta).
\]
Here \(p_\eta(x)\) is the posterior probability of the larger scale. Theorem A proves that, at every fixed \(0<\eta<1/2\) and budget \(B\), a single event-probability report is optimal among all adaptive bounded-mean queries, for every loss and all the available side information. In particular its exact squared risk is
\[
\inf_{\widehat y}\mathbb E\left[
\left(Y_\eta-\widehat y\left(U_\eta,
p_\eta(X_\eta)+\frac{Z}{\delta_\eta\sqrt B}\right)\right)^2\right],
\tag{A7}
\]
where \(\delta_\eta=\operatorname{TV}(N(0,1-\eta),N(0,1+\eta))\).

The maximizing event is \(A_\eta=\{z:|z|>a_\eta\}\), where equality of the two normal densities gives
\[
a_\eta^2=\frac{1-\eta^2}{2\eta}\log\frac{1+\eta}{1-\eta}.
\tag{A8}
\]
It is a probability prediction in \([0,1]\), and its truthful mean is uniquely elicitable by the usual squared loss for the event indicator. No unbounded outcome transform is needed. Its event probability is affine in \(p_\eta(x)\); it is not itself a one-bit transmitted answer.

For \(a(z)=(z^2-1)/2\), differentiation of the normal variance density, with an integrable Gaussian majorant, gives
\[
\delta_\eta=\eta\,\mathbb E|a(G)|+o(\eta)
=2\varphi(1)\eta+o(\eta).
\tag{A9}
\]
The last equality follows by integration by parts:
\(\mathbb E[(G^2-1)\mathbf1_{|G|>1}]=2\varphi(1)\), and \(\mathbb E(G^2-1)=0\).
Since \(p_\eta(x)=1/2+\eta a(x)/2+o(\eta)\) on compact \(x\)-sets, centering and rescaling (A2) yields the finite effective channel strength
\[
\lambda_\eta=\frac{\delta_\eta^2\eta^2B}{4}
\sim\varphi(1)^2\eta^4 B.
\tag{A10}
\]
Thus the old arbitrary reporting scale is replaced by a directly observable probability scale and a stated total resource. The all-encoder risk limit, including nonlinear Lipschitz queries, is established in the separate contraction theorem; the present exact adaptive result already establishes that adaptive bounded-mean queries cannot improve (A7).

## A4. Limits of the oracle sampling interface

The exact conditional-mean queries in Theorem A are oracle reports with exogenous transmission noise. A conditional-sample oracle is a different experiment: a fresh sample is drawn from \(K_{\eta,x}\), and any report must be a function of those samples and public randomness. Under that interface, the original state \(x\) is not an additional input to the encoder. Uncharged access to \(x\) or an exact conditional probability would bypass the sample budget. The conditional-sample theorem records this Markov restriction explicitly and cannot be used for direct raw-state messages.


# Part III. Conditional samples and unknown calibration

# Conditional-sample implementation: a universal fourth-order sample budget and a two-coordinate calibration experiment

This part studies a sample-limited implementation of a conditional-law query. Its interface is distinct from the exact-law and fixed-report-noise experiments.

## 1. The interface assumption and the experiment

Let \(B<\infty\), and let \(\nu\) be a probability law on \([-B,B]\) such that
\[
 E_\nu H=0,\qquad v=E_\nu H^2>0.
\]
For \(0<\eta<(2B)^{-1}\), put
\[
 S=1+\eta H,\qquad X=\sqrt S G_1,\qquad Y=\sqrt S G_2,\qquad U=X+Y,
\tag{1.1}
\]
where \(G_1,G_2\) are independent standard normal variables, independent of \(H\). Write \(\phi_s\) for the centered normal density of variance \(s\), and set
\[
 b_{\eta,\nu}(z)=E_\nu\phi_{1+\eta H}(z),\qquad
 q_{\eta,\nu}(z\mid x)
 =\frac{E_\nu[\phi_{1+\eta H}(x)\phi_{1+\eta H}(z)]}{b_{\eta,\nu}(x)}.
\tag{1.2}
\]

The report processor receives \(k=k_\eta\) observations \(Z_1,\ldots,Z_k\) which, conditional on \(X=x\), are independent with density \(q_{\eta,\nu}(\cdot\mid x)\), and which are conditionally independent of the **actual** target \(Y\). Thus every conditional sample resamples its latent scale from the posterior given \(X\). The samples do not all share the actual hidden scale in (1.1).

The processor may send any measurable randomized transcript of these samples. Its independent random seed, a finite number of messages, arbitrary nonlinear scores, changes of numerical units, and arbitrary post-sampling amplification are allowed. The aggregator knows \(U\) exactly. One can even permit feedback of \(U\) to the processor: an entire transcript is still a Markov image of \((U,Z_1,\ldots,Z_k)\).

The processor is **not** also allowed to transmit \(X\), the exact conditional law, or a deterministic function computed from either without going through the samples. The Markov restriction is essential. A processor with direct access to the exact posterior variance can recover \(|X|\) at every \(\eta>0\) and bypass a sample budget. Likewise, samples sharing the original latent scale define another experiment. No lower bound below applies to those different interfaces.

The full-sample prediction risk is
\[
 R_{\eta,k}(\nu)=\inf_f E_{\eta,\nu}\big[(Y-f(U,Z_1,\ldots,Z_k))^2\big].
\tag{1.3}
\]
For a pointwise risk we may give \(\nu\) to \(f\); this strengthens all encoder lower bounds. Later, the same limit is achieved uniformly when only \(v\) is known and the remaining shape of \(\nu\) is unknown.

Define
\[
 a(z)=\frac{z^2-1}{2},\qquad
 b(z)=\frac{z^4-6z^2+3}{8}.
\tag{1.4}
\]
For independent standard normal \(G_1,G_2,N\), let
\[
 \mathcal R(c)=\inf_g E\big[(G_2-g(G_1+G_2,a(G_1)+cN))^2\big],
 \quad 0\le c<\infty,
\tag{1.5}
\]
and set \(\mathcal R(\infty)=1/2\). This is exactly the risk curve in the preceding fixed-report-noise result. Its derivation and the strict inequalities \(\mathcal R(0)<\mathcal R(c)<1/2\) for \(0< c<\infty\) are retained. The results below establish why this curve governs the entire sample-limited report class, rather than just one choice of report scale.

## 2. Statements

### Theorem 2.1. Complete sample-budget phase diagram, uniformly over bounded scale shapes

Fix \(B<\infty\) and \(0< v\le B^2\). Let \(\mathcal V(B,v)\) be all centered probability laws on \([-B,B]\) with second moment \(v\). If \(\eta\downarrow0\) and \(k_\eta\eta^4\to\tau\in[0,\infty]\), then
\[
 \sup_{\nu\in\mathcal V(B,v)}
 \left|R_{\eta,k_\eta}(\nu)-
 \mathcal R\!\left(\sqrt{\frac{2}{\tau v^2}}\right)\right|\longrightarrow0,
\tag{2.1}
\]
with the conventions that the displayed noise is \(\infty\) at \(\tau=0\) and zero at \(\tau=\infty\).

The same limit is the minimax risk when the report and prediction rules know \(B,v,\eta,k\), but do not know \(\nu\in\mathcal V(B,v)\). A single scalar report,
\[
 A_{\eta,2}=\frac{k^{-1}\sum_{j=1}^k Z_j^2-1}{\eta^2v},
\tag{2.2}
\]
is sufficient to attain this minimax limit when \(k\ge1\); for \(k=0\) use the empty report and \(U/2\). No randomized transcript of the full sample, including rescaling and amplification after sampling, has smaller limiting risk.

The conclusion is a fourth-order **sampling** threshold, \(k\asymp\eta^{-4}\). It does not assert that fourth-order singular rates or local asymptotic normality are new statistical principles.

### Theorem 2.2. The whole conditional experiment and unknown calibration

Fix \(M,B<\infty\), and let \(\mathcal V_B\) contain all centered laws on \([-B,B]\), with \(v(\nu)=E_\nu H^2\). Suppose \(k\eta^4\to\tau\in(0,\infty)\). Index the conditional sample experiment by \((x,\nu)\in[-M,M]\times\mathcal V_B\):
\[
 \mathsf E_\eta=
 \{q_{\eta,\nu}(\cdot\mid x)^{\otimes k}:|x|\le M,\nu\in\mathcal V_B\}.
\]
There are parameter-independent Markov kernels in both directions whose worst-case total variation errors tend to zero between \(\mathsf E_\eta\) and the experiment observing
\[
 T_2=v(\nu)a(x)+\sqrt{2/\tau}\,N_2,
 \qquad
 T_4=v(\nu)+\sqrt{8/(3\tau)}\,N_4,
\tag{2.3}
\]
where \(N_2,N_4\) are independent standard normals. Thus this is Le Cam distance convergence on the stated compact \(x\)-sets, not merely convergence of one estimator in distribution.

The natural pair
\[
 V_{\eta,2}=\frac{1}{k\eta^2}\sum_{j=1}^k(Z_j^2-1),
 \qquad
 V_{\eta,4}=\frac{1}{3k\eta^2}\sum_{j=1}^k(Z_j^4-6Z_j^2+3)
\tag{2.4}
\]
is asymptotically sufficient for the full experiment. When \(v\) is known, the second coordinate of (2.3) is ancillary for \(x\); \(V_{\eta,2}\) alone is then asymptotically sufficient, uniformly over all unknown shapes with that fixed \(v\).

When \(v\) is unknown, \(V_{\eta,2}\) is not in general asymptotically sufficient. At \(x=1\), its distributions under two distinct variances \(v_1,v_2\) approach the **same** normal law in total variation. The full sample retains the nonzero testing separation of the \(T_4\) coordinate. Moreover, for a two-point prior on \(v\), the additional calibration coordinate strictly lowers the limiting prediction risk for \(Y\), not just a loss for estimating \(v\); see Proposition 7.2.

### Proposition 2.3. One bit preserves the phase, not the complete optimal risk

For known \(v\), choose any \(q>-1/2\) and transmit
\[
 B_\eta=\mathbf 1\{A_{\eta,2}\le q\}.
\tag{2.5}
\]
If \(k\eta^4\to\tau\in(0,\infty]\), this bit and \(U\) have a limiting risk strictly smaller than \(1/2\), but strictly larger than the complete value in (2.1). If \(k\eta^4\to0\), every transcript, including this one, has limiting risk at least \(1/2\). The bit therefore preserves the onset of a nonvanishing prediction benefit, while it does not preserve all sample information.

## 3. A finite-rank likelihood reduction, with Markov kernels

This lemma is a self-contained use of classical local asymptotic normality and comparison of experiments. Its statistical framework is inherited from Le Cam; the conditional-mixture tangent and its forecasting consequences are the application here.

### Lemma 3.1

For each \(n\), let \(\mu_n\) be a probability law on a standard Borel space, and let \(h_n\) take values in \(\mathbb R^d\), with
\[
 E_{\mu_n}h_n=0,\quad
 E_{\mu_n}h_nh_n^\top\to I>0,\quad
 \sup_n E_{\mu_n}\|h_n\|^4<\infty.
\tag{3.1}
\]
Let an arbitrary index set \(\Xi\) map to a bounded set of vectors \(\theta(\xi)\in\mathbb R^d\). Suppose one-observation densities with respect to \(\mu_n\) have the form
\[
 p_{n,\xi}=1+\delta_{n,\xi},\quad
 \delta_{n,\xi}=\epsilon_n\theta(\xi)^\top h_n+r_{n,\xi},
\tag{3.2}
\]
where they are nonnegative and integrate to one,
\[
 \epsilon_n\to0,\quad
 \sup_\xi\|r_{n,\xi}\|_{L^2(\mu_n)}=o(\epsilon_n),\quad
 \sup_\xi\|\delta_{n,\xi}\|_{L^3(\mu_n)}=O(\epsilon_n).
\tag{3.3}
\]
If \(k_n\epsilon_n^2\to\kappa\in(0,\infty)\), the product experiments are asymptotically equivalent, uniformly over \(\xi\), to observing
\[
 W\sim N(\kappa I\theta(\xi),\kappa I).
\tag{3.4}
\]
The statistic \(D_n=\epsilon_n\sum_{j=1}^{k_n}h_n(Z_j)\) is asymptotically sufficient.

**Proof.** Work under \(P_{n,0}=\mu_n^{\otimes k_n}\), and write \(L_{n,\xi}=\prod_j(1+\delta_{n,\xi}(Z_j))\). The remainder in (3.2) has mean zero. Consequently its sum has variance \(k_n o(\epsilon_n^2)=o(1)\), uniformly over the index. Also
\[
 k_nE\big|\delta_{n,\xi}^2-
 \epsilon_n^2(\theta(\xi)^\top h_n)^2\big|=o(1)
\]
by Cauchy--Schwarz and (3.3). The fourth-moment condition gives
\[
 \epsilon_n^2\sum_jh_n(Z_j)h_n(Z_j)^\top
 \longrightarrow\kappa I
\]
in probability. The chance that any \(|\delta_{n,\xi}(Z_j)|>1/2\) is at most \(8k_nE|\delta_{n,\xi}|^3=O(\epsilon_n)\). On the complementary event, the Taylor remainder of \(\log(1+t)=t-t^2/2+O(|t|^3)\) has expectation \(O(k_n\epsilon_n^3)=o(1)\). It follows that
\[
 \log L_{n,\xi}
 =\theta(\xi)^\top D_n-
 \tfrac12\kappa\theta(\xi)^\top I\theta(\xi)+o_{P_{n,0}}(1),
\tag{3.5}
\]
where the probabilities of the error events tend to zero uniformly in \(\xi\). This last statement is a uniform bound for each parameter, not an assertion requiring a measurable supremum of an infinite likelihood process.

The triangular Lyapunov central limit theorem gives \(D_n\Rightarrow G\sim N(0,\kappa I)\). Furthermore
\[
 \sup_{n,\xi}E_{n,0}L_{n,\xi}^2
 =\sup_{n,\xi}(1+E\delta_{n,\xi}^2)^{k_n}<\infty.
\tag{3.6}
\]

Here is the additional argument needed to obtain comparison of whole experiments. There exist deterministic \(s_n\downarrow0\) such that
\[
 \widetilde D_n=D_n+s_nN,
 \quad N\sim N(0,I_d)\text{ independently},
 \qquad
 \|\mathcal L_0(\widetilde D_n)-\mathcal L(G)\|_{\rm TV}\to0.
\tag{3.7}
\]
Indeed, for fixed \(s>0\), weak convergence implies pointwise convergence of the Gaussian-convolved densities, hence their \(L^1\) convergence by Scheffe's lemma. Choose \(s_n\) tending to zero sufficiently slowly, and use the total variation continuity of nonsingular Gaussian densities. This construction depends only on the reference experiment, not on \(\xi\).

Put \(g_\theta(w)=\exp(\theta^\top w-\kappa\theta^\top I\theta/2)\), and let \(\chi_K\) be a continuous cutoff equal to one on the radius-\(K\) ball and zero outside the radius-\(K+1\) ball. From (3.5), boundedness of \(\theta\), and (3.6),
\[
 \limsup_n\sup_\xi
 E_{n,0}\left|L_{n,\xi}-g_{\theta(\xi)}(\widetilde D_n)
 \chi_K(\widetilde D_n)\right|
 \le C\Pr(\|G\|\ge K-1)^{1/2}.
\tag{3.8}
\]
For clarity, inside a fixed ball the exponential is bounded and uniformly continuous, so (3.5) and \(\widetilde D_n-D_n\to0\) control the error. Outside the ball, Cauchy--Schwarz and (3.6) control \(E[L_{n,\xi}\mathbf1_{\{\|D_n\|>K-1\}}]\). The remaining cutoff-exponential term is bounded and compactly supported for fixed \(K\), so (3.7) transfers it to the Gaussian reference; Gaussian Cauchy--Schwarz then bounds its tail by a constant times the square root of the same tail probability. The Gaussian second moments of \(g_\theta\) are uniformly bounded for bounded \(\theta\), so the constant can be chosen independently of \(K\). No exponential moment of a quartic polynomial is used.

Let \(K_n(w,\cdot)\) be the reference conditional distribution of the **full sample** given \(\widetilde D_n=w\), under \(P_{n,0}\) with its added independent normal. This is a parameter-independent Markov kernel. If \(\ell_{n,\xi}(w)=E_0[L_{n,\xi}\mid\widetilde D_n=w]\), conditional expectation and (3.8) imply
\[
 \sup_\xi E_0|L_{n,\xi}-\ell_{n,\xi}(\widetilde D_n)|\to0.
\tag{3.9}
\]
To see the limit, bound the left side by twice the expectation in (3.8), first take \(n\to\infty\) for fixed \(K\), and then \(K\to\infty\). Equation (3.9) says that applying \(K_n\) to the true law of \(\widetilde D_n\) reconstructs the sample with vanishing total variation error, uniformly over the parameter.

The true law of \(\widetilde D_n\) also approaches \(N(\kappa I\theta,\kappa I)\) in total variation uniformly. To check this, insert the bounded measure with density \(g_\theta\chi_K\) relative to the reference law in (3.7). Its distance to the corresponding measure under \(G\) tends to zero by (3.7); (3.8) controls the first approximation; the omitted tails of the tilted Gaussian tend to zero uniformly in bounded \(\theta\) as \(K\to\infty\). Applying \(K_n\) to the Gaussian law therefore supplies the reverse kernel for (3.4). The forward kernel is the added-normal statistic in (3.7). Since \(D_n\) produces \(\widetilde D_n\) by randomization, the same reconstruction proves asymptotic sufficiency of the unperturbed \(D_n\). \(\square\)

## 4. The conditional Gaussian-mixture tangent

### Lemma 4.1. Uniform expansion

For every fixed \(M,B<\infty\) and each fixed finite \(p\), as \(\eta\downarrow0\),
\[
 \frac{q_{\eta,\nu}(z\mid x)}{\phi(z)}
 =1+\eta^2v(\nu)\{b(z)+a(x)a(z)\}+r_{\eta,x,\nu}(z),
\tag{4.1}
\]
where
\[
 \sup_{|x|\le M,\nu\in\mathcal V_B}
 \|r_{\eta,x,\nu}\|_{L^p(\phi)}\le C_{M,B,p}\eta^3.
\tag{4.2}
\]
Both the remainder and the leading score integrate to zero under \(\phi\).

**Proof.** For \(|h|\le B\), differentiation of the normal scale density gives
\[
 \frac{\phi_{1+\eta h}(z)}{\phi(z)}
 =1+\eta h a(z)+\eta^2h^2b(z)+\rho_{\eta,h}(z).
\tag{4.3}
\]
Taylor's formula with integral remainder, using \(1+\eta h\in[1/2,3/2]\), bounds
\[
 |\rho_{\eta,h}(z)|
 \le C_B\eta^3(1+|z|^6)\exp(C_B\eta z^2).
\tag{4.4}
\]
For each fixed \(p\), choose \(\eta\) small enough that this envelope is in \(L^p(\phi)\) with a bound independent of \(\eta,h\). The analogous expansion at \(x\in[-M,M]\) is uniform pointwise. Taking the expectation of the product of the two expansions, and using \(EH=0\), yields
\[
 \frac{E[\phi_{1+\eta H}(x)\phi_{1+\eta H}(z)]}{\phi(x)\phi(z)}
 =1+\eta^2v\{b(x)+b(z)+a(x)a(z)\}+O_{L^p,M,B}(\eta^3).
\]
The denominator in (1.2), divided by \(\phi(x)\), is \(1+\eta^2vb(x)+O_M(\eta^3)\), uniformly bounded away from zero. Dividing cancels \(b(x)\) and proves (4.1)--(4.2). Since both densities integrate to one and \(E_\phi a=E_\phi b=0\), the remainder is centered exactly. \(\square\)

Gaussian moments, or direct expansion of the displayed polynomials, give
\[
 E_\phi a^2=\tfrac12,\qquad E_\phi b^2=\tfrac38,
 \qquad E_\phi ab=0.
\tag{4.5}
\]
Their fourth moments are finite. Apply Lemma 3.1 with
\[
 \epsilon_\eta=\eta^2,\quad
 h=(a,b),\quad
 \theta(x,\nu)=(v(\nu)a(x),v(\nu)),\quad
 I=\operatorname{diag}(1/2,3/8).
\tag{4.6}
\]
The image of \(\theta\) is bounded for \(|x|\le M\) and \(|H|\le B\), even though the mixing-law class is infinite dimensional. Conditions (3.2)--(3.3) follow from Lemma 4.1 with \(p=2,3\). Transforming the resulting normal observation by \((\tau I)^{-1}\) proves (2.3).

The sufficient central sequence is \(\eta^2\sum_j(a(Z_j),b(Z_j))\); multiplying its two coordinates by the known nonzero factors \(2/(k\eta^4)\) and \(8/(3k\eta^4)\) gives (2.4). Thus the natural empirical second and fourth Hermite moments are asymptotically sufficient. This proves the first part of Theorem 2.2 with explicit forward randomization and reference-conditional reconstruction kernels.

### 4.2. The exact two-scale factorization

When \(\nu=\tfrac12(\delta_{-1}+\delta_1)\), define
\[
 t_\eta(z)=\frac{\phi_{1+\eta}(z)-\phi_{1-\eta}(z)}{
 \phi_{1+\eta}(z)+\phi_{1-\eta}(z)},\qquad r_\eta(z)=t_\eta(z)/\eta.
\]
Then there is the exact identity
\[
 q_\eta(z\mid x)=b_\eta(z)
 \{1+t_\eta(x)t_\eta(z)\}
 =b_\eta(z)\{1+\eta^2r_\eta(x)r_\eta(z)\}.
\tag{4.7}
\]
Here \(E_{b_\eta}r_\eta=0\), \(r_\eta(z)\to a(z)\), and \(E_{b_\eta}r_\eta^2\to1/2\). This supplies an independent direct check of the factor \(2/\tau\) in the limiting noise variance. It also explains why the conditional dependence appears at order \(\eta^2\), although the two latent scales are separated at order \(\eta\).

## 5. Why the unmodified second-moment statistic has a total variation limit

A scalar central limit theorem alone is insufficient to exclude hidden fine-scale information in \(V_{\eta,2}\). The following density argument closes that point.

### Lemma 5.1

If \(k\eta^4\to\tau\in(0,\infty)\), then
\[
 \sup_{|x|\le M,\nu\in\mathcal V_B}
 \left\|\mathcal L(V_{\eta,2}\mid X=x)
 -N(v(\nu)a(x),2/\tau)\right\|_{\rm TV}\to0.
\tag{5.1}
\]

**Proof.** Conditional on \(X=x\), \(Z^2\) is a mixture of \(s\chi_1^2\) laws, with \(s\in[1-\eta B,1+\eta B]\). Its mean \(m_{\eta,\nu}(x)\) and variance \(w_{\eta,\nu}(x)\) satisfy, uniformly on the parameter set,
\[
 m_{\eta,\nu}(x)=1+\eta^2v(\nu)a(x)+O_M(\eta^3),
 \qquad w_{\eta,\nu}(x)\to2.
\tag{5.2}
\]
The first equality follows either from Lemma 4.1 or directly from posterior scale moments; all conditional moments of fixed order are uniformly bounded.

If \(\psi_{\eta,x,\nu}\) is the characteristic function of \(Z^2\), then
\[
 |\psi_{\eta,x,\nu}(t)|
 \le E\left|(1-2itS)^{-1/2}\mid X=x\right|
 \le (1+4s_{\min}^2t^2)^{-1/4},
 \quad s_{\min}=1-\eta B\ge1/2.
\tag{5.3}
\]
The characteristic function of
\(k^{-1/2}\sum_j(Z_j^2-m_{\eta,\nu}(x))\)
therefore has modulus at most \((1+ct^2/k)^{-k/4}\), with a fixed \(c>0\). For \(|t|\le\delta\sqrt k\), this is bounded by \(\exp(-c_\delta t^2)\). Its integral over \(|t|>\delta\sqrt k\) tends to zero exponentially in \(k\): after substituting \(t=s\sqrt k\), split \((1+cs^2)^{-k/4}\) into two factors and bound one by \((1+c\delta^2)^{-k/8}\), leaving an integrable factor. The uniformly bounded third moments and (5.2) give convergence of the characteristic functions to \(e^{-t^2}\), uniformly in the parameter for each fixed \(t\). The preceding bounds imply convergence in Fourier \(L^1\), uniformly.

Fourier inversion gives uniform convergence of the centered densities to the \(N(0,2)\) density. Their second moments are uniformly bounded, so integrating over a compact interval and controlling its complement by tightness upgrades this to density \(L^1\) convergence. Finally,
\[
 V_{\eta,2}
 =\frac{m_{\eta,\nu}(x)-1}{\eta^2}
 +\frac{k^{-1/2}\sum_j(Z_j^2-m_{\eta,\nu}(x))}{\sqrt k\,\eta^2}.
\]
Use (5.2), \(\sqrt k\eta^2\to\sqrt\tau\), and the total variation continuity of normal densities to obtain (5.1). \(\square\)

If \(v\) is known, a reverse kernel from \(V_{\eta,2}\) to the full sample is now explicit in terms of previously constructed kernels: keep its value as the first Gaussian coordinate, generate an independent \(N(v,8/(3\tau))\) second coordinate, and apply the Gaussian-to-sample kernel from Section 3. Equation (5.1) and Theorem 2.2 show that the error tends to zero uniformly over \(|x|\le M\) and all unknown shapes with this variance. The forward kernel is the deterministic sample second moment. This proves the known-\(v\) asymptotic sufficiency assertion without supposing that a weak CLT implies equivalence.

## 6. Bayes and minimax risks, including both endpoints

### 6.1. Finite positive \(\tau\)

The prior density of \((X,Y)\) in (1.1) tends to \(\phi(x)\phi(y)\) in total variation, uniformly over \(\nu\in\mathcal V_B\). One direct justification is to couple \(S\in[1-\eta B,1+\eta B]\), note uniform total variation continuity of the bivariate centered Gaussian density at variance one, and integrate. All these priors have uniformly bounded moments of every fixed order, so the tails needed for squared losses are uniformly integrable.

Fix a cutoff \(M\) on \(|X|\) and a cutoff \(L\) on the target. The parameter-independent kernels in Theorem 2.2 are applied only to the oracle sample and leave \(U\) unchanged. On this truncated parameter set, they transfer every bounded-loss decision rule in both directions, with an error bounded by a fixed loss bound times their total variation error. Replacing the prior by its Gaussian limit contributes another vanishing total variation error. For known \(v\), the independent second Gaussian coordinate in (2.3) carries no information about \((X,Y,U)\) and can be discarded. The remaining observation, divided by \(v\), is precisely \(a(X)+\sqrt{2/(\tau v^2)}N\).

Let \(\eta\to0\) first. Then let \(M\to\infty\) to remove the parameter truncation. For clipped targets, any contribution from \(|X|>M\) is bounded by \(4L^2\Pr(|X|>M)\). Finally let \(L\to\infty\). The square roots of the optimal original-target and clipped-target risks differ by at most the \(L^2\) norm of the clipping residual, since a Bayes risk is squared distance to the closed subspace of measurable predictors. This norm vanishes uniformly over the prior class. Therefore (2.1) holds uniformly.

The same argument proves a minimax statement over unknown shape with known \(v\). The equivalence kernels and the second-moment report depend only on the class parameters, not on \(\nu\). In the Gaussian limit, use the Bayes predictor for (1.5), approximated by bounded continuous predictors if desired. The finite procedure can use the known \(\tau_\eta=k\eta^4\) in place of its limit \(\tau\); continuity of the positive-noise Gaussian kernels and the same truncation argument give the identical limit. Its performance transfers uniformly to the original experiments. Conversely, even a procedure told the full \(\nu\) cannot improve the pointwise Bayes lower bound. These two inequalities match at the same limit and prove the claimed minimax equality. The lower inequality applies to every sample-based transcript by data processing.

### 6.2. Subcritical budget

When \(k\eta^4\to0\), Lemma 4.1 gives, uniformly for \(|x|\le M\),
\[
 \chi^2(q_{\eta,\nu}(\cdot\mid x),\phi)=O_M(\eta^4),
\]
and consequently
\[
 \chi^2(q_{\eta,\nu}(\cdot\mid x)^{\otimes k},\phi^{\otimes k})
 =(1+O_M(\eta^4))^k-1\to0.
\tag{6.1}
\]
The reference sample is independent of \((X,Y,U)\), so it gives no additional predictive information. The same truncation argument gives risk \(1/2\), uniformly over centered bounded mixing laws. The estimator \(U/2\) always has risk exactly \(1/2\), since
\(E(Y-X)^2/4=1/2\). This proves the endpoint and rules out all re-encodings.

### 6.3. Supercritical budget

For known positive \(v\), (5.2) and the uniform fourth-moment bound give
\[
 E[A_{\eta,2}\mid X=x]=a(x)+O_M(\eta),
 \qquad
 \operatorname{Var}(A_{\eta,2}\mid X=x)
 \le\frac{C}{k\eta^4v^2}.
\tag{6.2}
\]
If \(k\eta^4\to\infty\), the statistic therefore recovers \(a(X)\) in probability, uniformly on compact \(x\)-sets. A clipped continuous version of the Gaussian predictor
\[
 m_0(u,r)=u-r\tanh(ur),\qquad r=\sqrt{\max(1+2A_{\eta,2},0)},
\tag{6.3}
\]
attains limiting risk \(\mathcal R(0)\), with clipping and tail removal as above.

For the lower bound, the entire oracle sample is a conditionally independent randomization of \(|X|\). Therefore \((U,|X|)\) is more informative than \((U,Z_1,\ldots,Z_k)\), for every \(\eta,k,\nu\). Its Bayes risk tends uniformly to the Gaussian oracle risk \(\mathcal R(0)\), by total variation of the prior, deterministic pushforward, and target truncation. This proves the matching endpoint.

For completeness, every nondegenerate scale law also makes the posterior second moment strictly increasing in \(x^2\). Writing \(t=x^2\), posterior differentiation gives
\[
 \frac{d}{dt}E[S\mid X^2=t]
 =-\tfrac12\operatorname{Cov}(S,S^{-1}\mid X^2=t)
 =\tfrac12\{E[S\mid t]E[S^{-1}\mid t]-1\}>0.
\tag{6.4}
\]
The last inequality is strict Cauchy--Schwarz for a nondegenerate positive posterior scale. Thus exact conditional-law access still reveals \(|X|\); the sample budget quantifies how many independent oracle draws are needed to realize its limiting prediction value.

If \(v\) is unknown but lies in a fixed \([v_{\min},v_{\max}]\subset(0,B^2]\), the two empirical coordinates in (2.4) recover \(v a(X)\) and \(v\) at a supercritical budget. In particular,
\[
 E[V_{\eta,4}\mid X=x]=E[H^2\mid X=x]=v+O_M(\eta),
 \qquad\operatorname{Var}(V_{\eta,4}\mid X=x)\le C/(k\eta^4),
\]
because \(E[Z^4-6Z^2+3\mid S]=3\eta^2H^2\), and conditional eighth moments of \(Z\) are uniformly bounded. Their ratio, with the denominator truncated below at \(v_{\min}/2\), recovers \(a(X)\). Hence the same supercritical risk \(\mathcal R(0)\) is achieved without prior calibration of \(v\). The subcritical endpoint is also unchanged.

## 7. Unknown variance: information lost by keeping only the sample variance

### Proposition 7.1. Strict deficiency at a fixed observation value

Take \(0< v_1< v_2\le B^2\), and choose, for example, \(\nu_i=\tfrac12(\delta_{-\sqrt{v_i}}+\delta_{\sqrt{v_i}})\). Restrict the conditional parameter to \(x=1\) and \(\nu\in\{\nu_1,\nu_2\}\). By Lemma 5.1, both laws of \(V_{\eta,2}\) converge in total variation to \(N(0,2/\tau)\), so their mutual total variation distance tends to zero. In contrast, the two full-sample laws have limiting separation equal to that of
\(N(v_1,8/(3\tau))\) and \(N(v_2,8/(3\tau))\), which is strictly positive. The equality of limiting separation follows by applying both kernels in Theorem 2.2 to the two-point experiment and using contraction of total variation.

If a parameter-independent reconstruction from the scalar statistic had error at most \(\varepsilon_\eta\) for both parameters, the triangle inequality would bound this nonzero full-sample separation by twice \(\varepsilon_\eta\) plus the vanishing scalar separation. Thus \(\liminf\varepsilon_\eta>0\). A known-variance asymptotic sufficiency statement cannot be extended to unknown variance by simply discarding the fourth-moment coordinate.

### Proposition 7.2. Strict forecast-risk benefit from calibration

Let \(V\) take \(v_1,v_2\) with probabilities strictly between zero and one, independently of independent standard normal \(X,Y\), and let \(U=X+Y\). In the limiting experiment write
\[
 T_2=V a(X)+cN_2,\qquad T_4=V+dN_4,
 \quad c^2=2/\tau,\ d^2=8/(3\tau).
\tag{7.1}
\]
Then
\[
 \operatorname{mmse}(Y\mid U,T_2,T_4)
 <\operatorname{mmse}(Y\mid U,T_2).
\tag{7.2}
\]

**Proof.** For fixed \(v\), the posterior density of \(X\) given \(U=u,T_2=t,V=v\) is proportional to
\[
 \exp\left[-x^2+ux-
 \frac{(t-v(x^2-1)/2)^2}{2c^2}\right].
\tag{7.3}
\]
Let \(m_v(u,t)=E[Y\mid U=u,T_2=t,V=v]\). At \(u=0\) the posterior in (7.3) is symmetric. Differentiation of its exponential family in \(u\), justified by its Gaussian/quartic tails, gives
\[
 \left.\frac{\partial m_v(u,t)}{\partial u}\right|_{u=0}
 =1-E_v[X^2\mid U=0,T_2=t].
\tag{7.4}
\]
Choose a fixed \(t<-v_2\). After removing its constant term, (7.3) at \(u=0\) is
\[
 \exp[-A(v,t)x^2-C(v)x^4],
 \quad A(v,t)=1-\frac{v(t+v/2)}{2c^2},
 \quad C(v)=\frac{v^2}{8c^2}.
\]
Both \(A\) and \(C\) are strictly increasing in \(v\in[v_1,v_2]\):
\(\partial_vA=-(t+v)/(2c^2)>0\) and \(\partial_vC=v/(4c^2)>0\). The likelihood ratio for larger \(v\), as a function of \(x^2\), is strictly decreasing. Equivalently, differentiating its second moment gives a strictly negative sum of \(\operatorname{Var}(X^2)\) and \(\operatorname{Cov}(X^2,X^4)\), with positive coefficients. Thus \(E_vX^2\) is strictly decreasing in \(v\). Equation (7.4) shows that \(m_{v_1}\) and \(m_{v_2}\) differ on a nonempty open set of \((u,t)\).

All relevant joint densities are strictly positive. On that open set, the posterior probabilities of \(V=v_1,v_2\) given \((U,T_2)\) are both positive. The conditional distribution of \(T_4\) is a mixture of two normals with distinct means, and its observation changes those posterior probabilities nontrivially. Since the two corresponding conditional means of \(Y\) differ, \(E[Y\mid U,T_2,T_4]\) is not constant in \(T_4\) there. The projection identity
\[
 \operatorname{mmse}(Y\mid U,T_2)-
 \operatorname{mmse}(Y\mid U,T_2,T_4)
 =E\operatorname{Var}(E[Y\mid U,T_2,T_4]\mid U,T_2)
\]
is therefore strictly positive. \(\square\)

This strict difference also occurs as a limit in the original conditional-sampling model if the realized scale law is \(\nu_1\) or \(\nu_2\) according to the same prior and is unknown to the predictor. Full-sample risk converges by Theorem 2.2 and prior truncation; scalar-second-moment risk converges by the stronger total variation statement in Lemma 5.1. Hence the calibration loss is not an artifact of a weak convergence claim.

For an unknown deterministic variance in a fixed compact interval, the same experiment comparison gives the exact **variational** limit
\[
 \inf_\delta\sup_{v\in[v_{\min},v_{\max}]}
 E_v[(Y-\delta(U,T_2,T_4))^2].
\tag{7.5}
\]
The two-statistic report attains this limiting minimax problem. No closed-form evaluation of (7.5) is asserted here; Proposition 7.2 establishes a strict operational use of calibration for a specified two-point prior.

## 8. The one-bit statement

Let \(c=\sqrt{2/(\tau v^2)}\), with \(c=0\) at \(\tau=\infty\), and let
\(B=\mathbf1\{a(X)+cN\le q\}\). Conditional on \(U=u\), write
\[
 p_c(u)=\Pr(B=1\mid U=u),\qquad
 d_c(u)=E[(Y-u/2)B\mid U=u].
\]
Since \(E[Y\mid U]=U/2\), the two-valued conditional projection gives the exact limiting bit risk
\[
 R_{\rm bit}(c,q)=\frac12-
 E\left[\frac{d_c(U)^2}{p_c(U)(1-p_c(U))}\right].
\tag{8.1}
\]
For finite \(c>0\), \(p_c(u)\in(0,1)\). With \(X\mid U=u\sim N(u/2,1/2)\), put
\(p(x)=\Phi((q-a(x))/c)\). Gaussian integration by parts yields
\[
 d_c(u)=-\operatorname{Cov}(X,p(X)\mid U=u)
 =\frac{1}{2c}E\left[X\phi\left(\frac{q-a(X)}c\right)\Bigm|U=u\right].
\tag{8.2}
\]
The factor multiplying \(X\) is positive and even. Pairing the integrals at \(x\) and \(-x\) shows that (8.2) is strictly positive for \(u>0\) and strictly negative for \(u<0\). Therefore (8.1) is strictly below \(1/2\). When \(c=0\), \(q>-1/2\) makes \(B\) a nontrivial symmetric interval event for \(X\). Its conditional probability is strictly decreasing in \(u>0\), so the same conditional covariance is nonzero and the strict improvement remains.

The bit loses information relative to the complete noisy scalar. Given \(U=u\) and \(|X|=r\), the full noiseless predictor is \(m_0(u,r)=u-r\tanh(ur)\). For \(u>0\), this is strictly decreasing in \(r>0\), while \(a(r)\) is strictly increasing. For \(c>0\), differentiation of the Gaussian observation likelihood gives
\[
 \partial_t E[Y\mid U=u,a(X)+cN=t]
 =c^{-2}\operatorname{Cov}(m_0(u,|X|),a(X)\mid U=u,a(X)+cN=t)<0.
\tag{8.3}
\]
The strict sign follows from the full-support nondegenerate posterior of \(|X|\); for \(u<0\) the sign reverses. Thus the full predictor is nonconstant on each side of the bit threshold, and its conditional variance given the bit is strictly positive. At \(c=0\), use the strictly monotone noiseless predictor directly. The projection identity proves
\[
 \mathcal R(c)< R_{\rm bit}(c,q)<1/2.
\tag{8.4}
\]

For finite positive \(\tau\), conditional total variation convergence in Lemma 5.1 gives convergence of the Bernoulli kernels, hence of the joint law of \((Y,U,B_\eta)\), after prior truncation. At \(\tau=\infty\), consistency in (6.2) gives pointwise convergence of the Bernoulli kernel away from the two threshold points of \(x\), which have prior probability zero. Dominated convergence, prior total variation, and target truncation then transfer (8.1)--(8.4) to the original experiments. This proves Proposition 2.3.

## 9. What is and is not resolved

The preceding fixed-report calculation showed that additive noise of order \(\eta^2\) changes the limiting prediction risk. Its unresolved scaling issue was that the same report can be amplified before noise is added. The present statements charge independent access to the conditional law itself. They optimize over all encodings of a fixed sample budget and remain valid after any sample-based rescaling. They also identify exactly which extra empirical moment becomes relevant when the strength of the latent scale perturbation is not calibrated.

The original Gaussian projection-word theorems and the noiseless near-Gaussian discontinuity are not changed. In particular, an unrestricted exact-law oracle still has the noiseless discontinuity. The sample-only interface is a substantive model assumption in the main theorem and abstract. These results do not impose a sampling requirement on an expert who already knows \(X\) and the exact conditional law analytically.

The critical-budget convergence is uniform on compact \(x\)-sets and becomes a uniform Bayesian/minimax prediction statement through Gaussian-tail truncation. It is not a claim of global Le Cam distance convergence over all \(x\in\mathbb R\) without weighting or truncation. The mixing laws are centered and uniformly bounded. Unbounded latent scales, budgets defined only in expectation, shared-latent rather than conditionally independent replicas, and adaptive access to different conditional experiments are not covered.

## 10. Primary-source comparison and attribution

1. **Frongillo, Monroe, Neyman and Waggoner, _Robust forecast aggregation via additional queries_, arXiv:2512.05271v1.** The full HTML was opened, and its problem setting and DAG-elicitable-query definitions were read. That source gives the query framework and exact conditional-expectation semantics; it is not credited here with a sample-limited conditional-law theorem. The present model adds an explicit oracle-resource restriction, so it must not be described as a consequence valid for all their unrestricted experts. Source: [https://arxiv.org/html/2512.05271v1](https://arxiv.org/html/2512.05271v1).

2. **Michael Nussbaum, _Asymptotic Equivalence of Statistical Experiments_, author-hosted exposition, Sections 1--2.** Full PDF available. It explains why a statistic CLT does not by itself compare complete experiments, and develops the likelihood-ratio and Gaussian-experiment method. Lemma 3.1 uses this classical framework, with its randomization and reconstruction supplied above. Source: [https://pi.math.cornell.edu/~nussbaum/papers/04-1-transl.pdf](https://pi.math.cornell.edu/~nussbaum/papers/04-1-transl.pdf).

3. **A. W. van der Vaart, _Asymptotic Statistics_, Chapter 9, “Limits of Experiments,” pp. 125--137; DOI 10.1017/CBO9780511802256.010.** The publisher's chapter summary was accessed; full chapter access was not obtained for this comparison. It attributes lower bounds for arbitrary procedures to convergence of experiments. The manuscript above gives the needed argument directly, rather than citing an unverified theorem number. Source: [https://www.cambridge.org/core/books/abs/asymptotic-statistics/limits-of-experiments/3DCF37272E376213D53F0CABB3EB9CC5](https://www.cambridge.org/core/books/abs/asymptotic-statistics/limits-of-experiments/3DCF37272E376213D53F0CABB3EB9CC5).

4. **Philippe Heinrich and Jonas Kahn, _Strong identifiability and optimal minimax rates for finite mixture estimation_, Annals of Statistics 46(6A), 2844--2870 (2018); DOI 10.1214/17-AOS1641.** The author's publication page verifies final venue metadata. The available 48-page author preprint, _Optimal rates for finite mixture estimation_, arXiv:1507.04313, was opened, and its abstract and introductory discussion of singular rates were read. It studies estimation of mixing distributions and corrects a prior general rate claim. Singular mixture rates and LAN are established antecedents; the exponent four alone receives no novelty credit here. No equivalence with the fixed-side-information forecast risk theorem above was identified in the inspected material. Sources: [https://ph-heinrich.github.io/](https://ph-heinrich.github.io/) and [https://arxiv.org/pdf/1507.04313](https://arxiv.org/pdf/1507.04313).

5. **Canonne, Ron and Servedio, _Testing Probability Distributions using Conditional Samples_, SIAM Journal on Computing 44(3) (2015); DOI 10.1137/130945508.** The publisher abstract and author-hosted related conference description were accessed. Conditional-sample oracle models predate this work. Their selectable conditioning events for discrete distribution testing differ from the fixed posterior-law sampling experiment in (1.2). No claim to invent conditional sampling is made. Sources: [https://epubs.siam.org/doi/10.1137/130945508](https://epubs.siam.org/doi/10.1137/130945508) and [https://www1.cs.columbia.edu/~rocco/papers/soda14cond.html](https://www1.cs.columbia.edu/~rocco/papers/soda14cond.html).

These source comparisons do not establish worldwide priority. The sample-only Markov restriction and conditional independence of replicas are essential assumptions; the proofs above separately establish the uniform density expansion, whole-experiment kernels, unbounded squared-loss transfer and the strict forecast benefit of calibration.


# Part IV. Gaussian information closure and sharp query depth

# Abstract

Additional questions can reveal information that experts' first forecasts omit. What can an arbitrary nonlinear question reveal if its answer must be determined by the expert's conditional distribution of specified successor reports? We characterize the complete information available to every finite acyclic query protocol in a finite-dimensional Gaussian observation model. At depth $d$, the maximal attainable information is generated by the linear Gaussian coordinates whose vectors are words of at most $d$ orthogonal projections applied to the target. A finite collection of iterated conditional means attains this bound; neither nonlinear elicitable queries, nonlinear aggregation, nor independent ex-ante randomization improves it. A corresponding characterization holds when the number of distinct expert labels along a query's descendants is bounded instead of depth.

This information theorem yields three consequences. First, the optimal error strictly decreases at every depth until it reaches the error of pooled observations, in at most the total observable dimension. Second, two experts can require exactly $2m$ levels to recover a pooled-observable target in dimension $2m$, despite arbitrary nonlinear queries and unrestricted finite query count. Third, in a canonical two-expert family with squared principal-angle cosines in $[a,b]\subset(0,1)$, the exact depth-$2k$ minimax error is $T_k((2-a-b)/(b-a))^{-2}$. We construct a single finite least-favorable Gaussian instance for each bound, so the lower bound survives disclosure of the model and all independent randomization. Odd depths have an exact weighted polynomial variational value. Without a uniform separation from perfect correlation, every fixed finite depth has worst-case normalized error one, although every individual finite-dimensional model is eventually recoverable.

Finally, in the independent overlapping-signal model of Frongillo, Monroe, Neyman and Waggoner, we remove the linearity restriction from the existing polynomial minimax formula, for the order and agent-complexity constraints separately and jointly. Classical Gaussian regression, projection algebra, Chebyshev acceleration, and discrete polynomial approximation are used as established tools. The contribution is the complete nonlinear information bound and its matching forecast-query consequences. The results have written proofs and reproducible finite certificates; they are not externally refereed or proof-assistant-verified results.

# 1. Introduction and contribution boundary

An expert may be able to explain more than a single prediction. Asking what other experts are likely to predict, and then asking further questions about those predictions, creates a hierarchy of information. Such questions are meaningful only if their answers have a prescribed relationship to what an expert actually observes. We study finite directed acyclic graphs of conditional-law queries. At each node the answer is a measurable functional of the expert's conditional law of the specified successor reports. This contains the usual setting in which a strictly proper, uniquely optimizing score elicits a real-valued report. Questions and their scoring rules are fixed before observations; the experts are not successively shown a public transcript.

The immediate source is *Robust forecast aggregation via additional queries* [R1]. That paper defines order and agent complexity, gives a sharp discrete polynomial formulation within its linear aggregation framework for independent overlapping information, and discusses the problem of moving beyond that information model. Its Figure 1(c) already depicts a long alternating chain with two experts. Our question is consequently not whether a long chain can be drawn. It is whether its information can be obtained at smaller depth by any allowed nonlinear questions, and what obstructs shallow recovery when experts' signals are correlated.

The distinction between a formula for one linear strategy and an upper bound on all available information is essential. Gaussian regression makes an optimal predictor linear once its available information is a specified jointly Gaussian vector. It does not, by itself, show that arbitrary nonlinear elicitable reports reveal only that vector. We prove the missing step by conditioning the full joint distribution of successor reports and inducting backward through the query graph. For a target $Y=\langle y,G\rangle$ and expert subspace projections $P_i$, the answer is the projection-word space

$$
W_d=\operatorname{span}\{P_{i_1}\cdots P_{i_\ell}y:1\leq\ell\leq d\}.
$$

Every deterministic depth-$d$ transcript is measurable with respect to its Gaussian coordinates; for randomized transcripts this statement holds conditional on the independent seed. One finite iterated-mean transcript generates all of these coordinates. This is an upper bound plus a matching attainment statement, not a claim that every individual protocol is equally informative.

## 1.1. Results and quantifiers

Section 3 gives this exact information characterization and the corresponding fixed-model minimum mean squared error. Section 4 proves finite recovery, strict improvement before recovery, and the two-expert family with exact necessary depth $2m$. Section 5 proves exact even- and odd-depth errors in that family and an interval minimax theorem. Section 6 settles the full nonlinear minimax problem in the original independent-overlap model.

Two different information assumptions appear and are kept separate. In the general Gaussian fixed-model characterization, the aggregator may know the observation geometry and prior. This makes its lower bound stronger; attaining its optimal projection may require that knowledge. In the two-expert interval problem, a single explicit mean-query rule uses only the depth and interval endpoints. The matching lower bound holds even for an aggregator given the full least-favorable model. Thus the two versions of that interval minimax problem have exactly the same value. No analogous unknown-geometry recovery claim is made for arbitrary Gaussian subspaces.

The query count is any finite number and is not charged. Depth and number of expert labels are different restrictions. The original source minimizes these complexity quantities over witnessing graphs separately; a common witnessing graph is not silently assumed. The independent-overlap result handles the intersection of the two separate constraints by a sandwich argument, while the general Gaussian theorem characterizes each single constraint.

## 1.2. Prior tools and nearest comparisons

Supplementary predictions and the extraction of shared information precede this work. Palley and Soll [R2] develop a pivoting method using individual judgments and predictions of others' judgments, with theoretical and empirical analysis. Huo and Pedroni [R3] give a structural treatment of Gaussian higher-order beliefs in beauty-contest equilibria. We do not claim to introduce additional forecasts, solve their equilibrium problem, or inherit their empirical findings. Our object is the entire information capacity of finite-depth, law-determined queries on fixed Gaussian information structures.

The linear polynomial value in the independent-overlap model, its upper construction, and the use of Gaussian adversarial instances originate in [R1]. Discrete polynomial approximation and approximate inclusion-exclusion have a much older literature, including [R4, R6]. We reproduce the elementary finite certificates we need, but do not claim a new approximate-OR rate. In particular, the exponential degree tradeoffs from that literature are not presented as new theorems of this paper.

The Chebyshev extremal polynomial, spectral interpretation of alternating projections, and condition-number expression in Section 5 are classical. The recent detailed treatment [R5] makes this overlap especially clear. Its consistent polynomial acceleration is an important comparison, not evidence for novelty of our upper-bound formula. The older projection-angle and conjugate-gradient analysis [R9], especially its Section 6, already connects projection products, optimal spectral polynomials and finite-spectrum termination. Here the information theorem turns the spectral extremum into a lower bound against all admissible nonlinear forecast queries and provides a matching fixed Gaussian prior. Elicitation complexity in [R7] concerns the dimensions of reports and indirect elicitation; our complexity parameters instead measure recursive depth and the expert labels used by a query.

Finite-dimensional Gaussian termination also has direct communication precedents. Dutta and Polemarchakis [R8] prove finite convergence to agreement under sequential exchange and revision of conditional means. Their agents condition on previously realized public announcements. In our graph, each agent retains its original private observation and predicts designated successor random variables without observing their realizations. Their rounds and our depth therefore measure different protocols. We do not claim that finite Gaussian communication or the dimension argument is new in itself; the nonlinear fixed-information query characterization and the sharp depth lower bounds are the relevant distinctions.

The literature comparison is limited to the sources and access levels stated in the References of this part and in Section 0.3. It does not establish worldwide priority. In particular, sources available only as abstracts are not treated as fully ruled-out collisions. Contributions are compared with the inspected literature, with classical components explicitly separated.

# 2. Gaussian information and admissible queries

## 2.1. The underlying experiment

**Definition 2.1 (Gaussian information structure).** Let $E$ be a finite-dimensional real Euclidean space and let $G\sim N(0,I_E)$. Fix a target vector $y\in E$, finitely many subspaces $H_1,\ldots,H_n\subseteq E$, and their orthogonal projections $P_1,\ldots,P_n$. The target and the information of expert $i$ are

$$
Y=\langle y,G\rangle,
\qquad
\mathcal F_i=\sigma(P_iG).
\tag{2.1}
$$

We complete all sigma-algebras under the underlying probability measure. Equalities and inclusions of generated information are understood up to null sets. Write

$$
H=H_1+\cdots+H_n,
\qquad y_H=\Pi_Hy,
\qquad r=\dim H.
\tag{2.2}
$$

The pooled-information predictor is $Y_H=\langle y_H,G\rangle$, and its mean squared error is $\|y-y_H\|^2$. The target need not be measurable with respect to the pooled information.

This representation includes singular jointly Gaussian experiments. Indeed, a centered jointly Gaussian vector can be written as a linear image of a standard Gaussian vector on the support of its covariance. Observing a linear image $LG$ generates the same sigma-algebra as observing the orthogonal projection of $G$ onto the row space of $L$: one direction follows from $L=L\Pi_{\operatorname{row}L}$, and the other from a linear inverse on the image of the restriction of $L$ to its row space. Thus no inverse of a possibly singular covariance matrix is assumed. Zero-dimensional expert subspaces and a zero target are allowed.

For a predictor $A$, write $\operatorname{MSE}(A)=\mathbb E[(A-Y)^2]$, allowing the value $+\infty$. When $y_H\ne0$, the normalized excess risk used in the aggregation model of [R1] becomes

$$
\mathcal E(A)
=\frac{\operatorname{MSE}(A)-\|y-y_H\|^2}{\|y_H\|^2}.
\tag{2.3}
$$

When $y_H=0$, there is no information about the target in the pooled observations, and this ratio is undefined. We then state only raw mean squared errors. In the two-expert models of Section 5, $y\in H$ and $\|y\|=1$, so raw mean squared error and normalized excess risk coincide.

## 2.2. Queries as functions of conditional laws

**Definition 2.2 (A law-based query DAG).** A query rule has a finite directed acyclic graph with a unique sink $0$, whose random variable is $Q_0=Y$; every query vertex has a directed path to $0$. The graph consisting only of $0$ is allowed and produces the empty transcript. Each other vertex $v$ is assigned an expert $i(v)$. Its out-neighbors $N(v)$ are the variables against which its report is defined. At vertex $v$, the expert reports a real-valued measurable functional of the joint conditional law

$$
\mathcal L\big((Q_u)_{u\in N(v)}\mid\mathcal F_{i(v)}\big).
\tag{2.4}
$$

More precisely, after choosing a regular conditional probability kernel, the report is the composition of that kernel with a measurable real-valued functional on the space of probability measures on the finite-dimensional successor space. The functional may be nonlinear or discontinuous. Reports need not themselves have finite second moments. The aggregator observes all query reports, but does not observe the sink $Y$ when making its prediction, and may apply any measurable function to the reports.

All graph choices, scoring rules, law functionals, and external randomization are specified before the reports are observed. An exogenous random seed $R$, taking values in a standard Borel space and independent of $G$, may select a rule. The seed is available to the experts and aggregator; conditional on its value, each expert uses the fixed information in (2.1). The protocol, reports, and aggregation rule form a jointly measurable family in the seed and Gaussian observation. Each selected graph is finite almost surely, and any specified complexity bound holds almost surely. These requirements allow conditioning on the seed and applying Fubini's theorem. In a class of unknown models, the seed distribution and protocol family are fixed across that class. An expert does not condition on realized reports announced earlier. In particular, (2.4) describes a conditional law of successor reports, not conditioning on the observed values of those reports.

For a fixed-model lower bound we permit the law functionals and the aggregator to know the entire Gaussian structure. This strengthens the decision maker. Pointwise attainment results below use this model knowledge when choosing the final linear coefficients. The robust interval procedures of Section 5 are different: their graph and coefficients depend only on the specified interval and depth, and work uniformly over the unknown detailed geometry.

The law-based class deliberately contains queries that need not be elicitable. Lower bounds for it therefore apply to its strictly elicitable subclass. The distribution-functional interpretation is consistent with the elicitation framework of [R1, R7]. For completeness, the next definition states the regularity needed when beginning directly with a scoring rule instead of a measurable functional.

**Definition 2.3 (Strict scoring semantics).** At a node, let $O$ denote the expert's private observation and let $Z$ denote the successor vector. Choose a regular conditional kernel $K(O,dz)$. A jointly measurable score $\pi(s,z)$ defines conditional utilities

$$
U(s,O)=\int \pi(s,z)K(O,dz).
\tag{2.5}
$$

Utilities are required to be well defined, without an undefined difference of infinities. A report $q(O)$ is strictly elicited if it is measurable and, on one measurable set of private observations of full probability, is the unique maximizer of $U(\cdot,O)$. Conditional utilities for different hypothetical reports are computed using the same kernel. The report is not allowed to exploit report-dependent choices of conditional-expectation versions on null sets.

This is a statement about a well-defined truthful report at each node. It is not a claim that summing node payments produces a unique Bayes–Nash equilibrium when one expert controls several reports. The latter is a separate mechanism-design problem and is not used here. Strictness also matters. For example, let $E=\mathbb R^2$, $H_1=E$, and $y=e_1$. An order-one score identically equal to zero permits the expert to select $Q=G_2$ among tied reports. Yet $W_1=\operatorname{span}\{e_1\}$, and $G_2$ is not measurable with respect to $\sigma(G_1)$. Thus the information theorem below fails if arbitrary signal-dependent tie selection is admitted. Definitions 2.2 and 2.3 exclude this behavior.

## 2.3. Two distinct complexity axes

**Definition 2.4 (Order and agent scope).** For a witnessing DAG, the order of a query vertex is the length of the longest path from that vertex to $0$. Its agent scope is the set of expert labels at the vertex and at all its query descendants. The order of the graph is the largest query order; its agent complexity is the largest cardinality of a query's agent scope. The empty transcript has order and agent complexity zero.

As in [R1], a given family of query functions can have more than one witnessing DAG. The minimum order and the minimum agent complexity may be attained on different graphs. Our general Gaussian theorems characterize these two axes separately. We do not identify a simultaneous bound on the two separate minima with a common-witness bound. If both restrictions are imposed on one particular DAG, that is an additional, explicitly specified model.

**Definition 2.5 (Projection-word spaces).** For an integer $d\ge0$, put

$$
W_0=\{0\},\qquad
W_d=\operatorname{span}\{P_{i_1}\cdots P_{i_k}y:1\le k\le d\}.
\tag{2.6}
$$

For an integer $a\ge0$, let

$$
V_a=\operatorname{span}\{P_{i_1}\cdots P_{i_k}y:
k\ge1,\ |\{i_1,\ldots,i_k\}|\le a\},
\qquad V_0=\{0\}.
\tag{2.7}
$$

The empty word is used only in proofs and represents $y$, the sink vector. It is excluded from (2.6) and (2.7), since observing the target itself is not an admissible prediction query. The definition of $V_a$ permits arbitrarily long finite words. Because $E$ is finite dimensional, $V_a$ nevertheless has a basis consisting of finitely many such words.

# 3. The maximal information of nonlinear Gaussian queries

## 3.1. Conditional kernels and measurable factorization

**Lemma 3.1 (Joint Gaussian conditional kernel).** Let $P$ be an orthogonal projection on $E$, and let $u_1,\ldots,u_s\in E$. Conditional on $PG$, the vector

$$
Z=(\langle u_1,G\rangle,\ldots,\langle u_s,G\rangle)
$$

is Gaussian with mean

$$
M=(\langle Pu_1,G\rangle,\ldots,\langle Pu_s,G\rangle)
\tag{3.1}
$$

and deterministic covariance

$$
C_{jk}=\langle (I-P)u_j,(I-P)u_k\rangle.
\tag{3.2}
$$

Consequently, for any measurable map $\Phi:\mathbb R^s\to\mathbb R^t$, the conditional law of $\Phi(Z)$ given $PG$ is a measurable function of $M$ alone. Singular covariance matrices are permitted.

*Proof.* Orthogonal Gaussian components $PG$ and $(I-P)G$ are independent. For each $j$,

$$
\langle u_j,G\rangle
=\langle Pu_j,G\rangle+\langle (I-P)u_j,G\rangle.
$$

The second vector is centered Gaussian, independent of $PG$, and has covariance (3.2). A version of the conditional law is therefore $N(M,C)$. The kernel $m\mapsto N(m,C)$ is Borel, also when $C$ is singular, because it is the law of $m+C^{1/2}Z_0$ for an independent standard Gaussian vector $Z_0$. Pushing this kernel forward under $\Phi$ gives the claimed conditional law. The argument concerns the entire joint successor vector, not merely its one-dimensional marginals. $\square$

**Lemma 3.2 (Unique-report factorization).** Suppose a private observation $O$ takes values in a standard Borel space, $W=W(O)$ is a standard Borel-valued measurable statistic, and the joint conditional law of a successor vector is $\kappa(W,dz)$. Let $q(O)$ be a strictly elicited report in the sense of Definition 2.3, using this kernel. Then $q(O)$ is measurable with respect to the completed sigma-algebra generated by $W$.

*Proof.* The conditional utility is

$$
u(s,W)=\int\pi(s,z)\kappa(W,dz),
$$

so two private observations giving the same $W$ give the same utility function of the report $s$. To handle almost-sure statements without imposing continuity on the score, use a regular conditional distribution of $O$ given $W$. On an auxiliary probability space, draw $O$ and $O'$ independently conditional on $W$, each with this distribution. Both draws belong almost surely to the common full-probability set on which the unique-maximizer condition holds. They therefore satisfy

$$
q(O)=q(O')\quad\text{almost surely}.
$$

Put $h(t)=\arctan t$. Conditional independence and boundedness give

$$
\mathbb E[(h(q(O))-h(q(O')))^2\mid W]
=2\operatorname{Var}(h(q(O))\mid W)=0.
$$

It follows that $h(q(O))=\mathbb E[h(q(O))\mid W]$ almost surely. A Borel version of this conditional expectation is a function $g(W)$. Its value lies in $(-\pi/2,\pi/2)$ almost surely, since it is the conditional expectation of a random variable strictly between these endpoints. Thus $q(O)=\tan g(W)$ almost surely, with an arbitrary definition outside that set. No moment condition on $q$, and no continuity or convexity of $\pi$, has been used. $\square$

**Lemma 3.3 (Closure along a query DAG).** Fix a Gaussian structure and a deterministic finite admissible DAG. For each query vertex $v$, there is a finite family of projection words such that $Q_v$ is a measurable function of their scalar Gaussian values. Every word in this family has length at most the order of $v$, starts with $P_{i(v)}$, and uses only expert labels in the agent scope of $v$. For a randomized rule, this conclusion applies conditional on almost every seed.

*Proof.* Assign the singleton family containing the empty word to the sink $0$. Suppose the claim has been proved for every successor of a query vertex $v$. Collect all their word vectors in a single finite list $u_1,\ldots,u_s$. Up to a null set, the joint successor vector is a measurable function $\Phi(Z)$ of $Z=(\langle u_j,G\rangle)_j$. Such null-set replacements do not change its conditional law almost surely.

By Lemma 3.1, conditioning on expert $i(v)$'s information makes this joint law a measurable function of $(\langle P_{i(v)}u_j,G\rangle)_j$. A law-based report is consequently a measurable function of these coordinates. If the node is specified directly by strict scoring semantics, Lemma 3.2 gives the same conclusion. Prefixing each successor word by $i(v)$ increases its length by one and introduces no expert label outside the scope of $v$. Reverse topological induction proves the result at every vertex. The graph is finite, so all almost-sure identities may be imposed on one common set of full probability. $\square$

## 3.2. Exact order and agent information

**Theorem 3.4 (Maximal information at bounded order).** For the fixed Gaussian structure of Definition 2.1 and each $d\ge0$, every deterministic transcript of order at most $d$, including arbitrary nonlinear law-based or strictly elicited queries, is measurable with respect to

$$
\mathcal W_d=\sigma(\langle w,G\rangle:w\in W_d).
\tag{3.3}
$$

Conversely, a finite deterministic DAG of conditional-mean queries of order at most $d$ generates exactly $\mathcal W_d$. Thus (3.3) is the maximal attainable information of a deterministic transcript at this order. For a randomized rule with public seed $R$, the transcript is measurable with respect to $\mathcal W_d\vee\sigma(R)$; conditional on almost every seed, its information about $G$ is contained in $\mathcal W_d$. The minimum raw mean squared error over all such queries, all measurable aggregators, and independent randomization is

$$
e_d=\|y-\Pi_{W_d}y\|^2.
\tag{3.4}
$$

If $y_H\ne0$, the minimum normalized excess risk is

$$
\frac{\|y_H-\Pi_{W_d}y\|^2}{\|y_H\|^2}.
\tag{3.5}
$$

*Proof.* Transcript inclusion follows from Lemma 3.3 and the definition of $W_d$. This applies to any witnessing graph with the claimed order, so it also applies when order complexity is defined as the minimum over witnesses.

For the converse, choose a basis of $W_d$ from its finitely many generating words. A vector $P_{i_1}\cdots P_{i_k}y$ is realized by a chain starting at $Y$, first taking conditional expectation given $\mathcal F_{i_k}$, then given $\mathcal F_{i_{k-1}}$, and so on. Lemma 3.1 gives exactly the scalar random variable associated with that word. The chain has order $k\le d$. Each conditional mean is uniquely elicited by a quadratic score against the preceding scalar report; all these particular reports have finite variance. Taking the finite union of the chains, with one common sink, realizes a word basis and hence generates $\mathcal W_d$.

Let $m=\Pi_{W_d}y$, $M=\langle m,G\rangle$, and $Z=\langle y-m,G\rangle$. The centered Gaussian $Z$ is independent of the complete vector of linear coordinates in $\mathcal W_d$, since $y-m\perp W_d$. Therefore, for any square-integrable $\mathcal W_d$-measurable predictor $A$,

$$
\mathbb E[(Y-A)^2]
=\|y-m\|^2+\mathbb E[(M-A)^2].
\tag{3.6}
$$

A predictor with finite risk is square integrable because $Y$ is; one with infinite risk cannot improve the lower bound. A linear combination of the realized word-basis reports gives $M$, so equality is attained in (3.6).

For the randomized information inclusion, choose a finite Gaussian coordinate vector generating $\mathcal W_d$ and condition jointly on that vector and $R$. Apply a bounded injective transform to each real report and use a regular conditional distribution of $G$ given the coordinate vector. For almost every fixed seed, Lemma 3.3 says that the transformed report agrees almost surely with its conditional expectation given those coordinates. Joint measurability and Fubini give the same equality jointly in $(R,G)$. Inverting the transform proves measurability with respect to $\mathcal W_d\vee\sigma(R)$. A random finite transcript can be represented in the standard Borel disjoint union of its finite transcript spaces, or padded with zeros after its seed-dependent finite length; the same coordinatewise argument applies. Since $R$ is independent of $G$, the residual $Z$ is independent of $\mathcal W_d\vee\sigma(R)$. Hence (3.6) and the optimum remain unchanged. Equivalently, condition on the seed, apply the fixed-structure risk bound, and integrate. Finally, $W_d\subseteq H$, and Pythagoras separates $\|y-m\|^2$ into $\|y-y_H\|^2+\|y_H-m\|^2$, proving (3.5). $\square$

**Theorem 3.5 (Maximal information at bounded agent scope).** For the same fixed structure and each $a\ge0$, the maximal information obtainable by a deterministic transcript with agent complexity at most $a$, allowing unrestricted finite depth, is

$$
\mathcal V_a=\sigma(\langle v,G\rangle:v\in V_a).
\tag{3.7}
$$

A finite deterministic conditional-mean DAG attains this information. Every randomized transcript is measurable with respect to $\mathcal V_a\vee\sigma(R)$, and its information about $G$, conditional on almost every seed, is contained in $\mathcal V_a$. The optimal raw mean squared error, also allowing independent randomization, is $\|y-\Pi_{V_a}y\|^2$, with the corresponding normalized excess risk obtained by replacing $W_d$ with $V_a$ in (3.5).

*Proof.* In a deterministic witness of agent complexity at most $a$, every word supplied by Lemma 3.3 uses at most $a$ distinct labels. Its transcript is therefore $\mathcal V_a$-measurable. Although the generating family in (2.7) may be infinite, finite dimensionality gives a basis made from finitely many generating words. Realize each basis word by its conditional-mean chain. Every query in a chain has scope contained in the labels of that word, hence scope at most $a$. The union of the chains has the same property; the aggregator can combine their reports without adding a query vertex whose scope includes their union. This finite DAG generates $\mathcal V_a$. The joint-measurability argument for independent seeds in Theorem 3.4 applies verbatim to a finite coordinate basis of $V_a$, giving the randomized inclusion. The independent Gaussian residual argument of (3.6), including the seed, proves the error formula. $\square$

Neither theorem states that nonlinear reports are linear random variables. They may be arbitrary measurable functions of a vector of word coordinates. The conclusion is that these nonlinear transformations create no additional information beyond that vector. Nor do the theorems identify the two word spaces: noncommuting projections make long words with few distinct expert labels fundamentally different from short words, as the next section shows.

# 4. Finite recovery and separation of the complexity axes

Finite-dimensional Gaussian termination and projection-space arguments have substantial precedents. Dutta and Polemarchakis [R8] prove finite termination of a two-expert Gaussian dialogue in which experts condition on realized previous announcements. Projection products, Krylov spaces, and finite spectral termination also appear in [R9]. The protocol here keeps each expert's private information fixed. The following algebra describes the maximal information of all admissible nonlinear DAGs established in Section 3; finite-dimensional Gaussian termination by itself is not claimed as a new phenomenon.

## 4.1. Recovery of the pooled predictor

**Theorem 4.1 (Finite recovery).** The spaces $W_d$ are increasing and satisfy

$$
W_{d+1}
=W_d+W_1+\sum_{i=1}^nP_iW_d.
\tag{4.1}
$$

If $W_d=W_{d+1}$, then $W_j=W_d$ for every $j\ge d$. For $r=\dim H$,

$$
\Pi_{W_r}y=y_H.
\tag{4.2}
$$

Consequently a finite conditional-mean DAG of order at most $r$, with coefficients allowed to depend on the fixed Gaussian structure, attains the pooled-information mean squared error $\|y-y_H\|^2$.

*Proof.* Every word of length at most $d+1$ either has length one or is obtained by prefixing a word of length at most $d$ with one projection. Conversely all terms on the right of (4.1) are in $W_{d+1}$. This proves the recurrence and monotonicity.

If two successive spaces coincide, the recurrence makes $W_d$ invariant under every $P_i$ and includes $W_1$ in it. Applying the recurrence again proves permanent stabilization. All spaces lie in $H$. If stabilization has not occurred earlier, each step from $W_0=\{0\}$ strictly increases dimension. By step $r$, either an earlier equality has already stabilized the sequence or the space has dimension $r$ and equals $H$. Thus $W_r$ is invariant under every projection and contains $W_1$.

Put $m=\Pi_{W_r}y$ and $z=y-m$. For every expert,

$$
P_iz=P_iy-P_im\in W_r.
$$

Since $z\perp W_r$ and $P_i$ is an orthogonal projection,

$$
\|P_iz\|^2=\langle z,P_iz\rangle=0.
$$

Therefore $z$ is orthogonal to every $H_i$, hence to $H$. As $m\in W_r\subseteq H$, the identity $y=m+z$ is the orthogonal decomposition relative to $H$, proving (4.2). Theorem 3.4 supplies the finite query implementation. If $r=0$, both $H$ and $W_0$ are zero and the assertion holds without any queries. $\square$

**Corollary 4.2 (No intermediate plateau).** Let $e_d$ be the pointwise optimal raw mean squared error in (3.4). For every $d\ge0$,

$$
e_d=e_{d+1}
\quad\Longleftrightarrow\quad
e_d=\|y-y_H\|^2.
\tag{4.3}
$$

Thus the optimal error strictly decreases at every order until the pooled-information optimum is reached.

*Proof.* Orthogonal projections onto nested subspaces give

$$
e_d-e_{d+1}
=\|\Pi_{W_{d+1}}y-\Pi_{W_d}y\|^2.
$$

If the errors are equal, put $m=\Pi_{W_d}y$ and $z=y-m$. The equality implies $z\perp W_{d+1}$. Both $P_iy\in W_1$ and $P_im\in P_iW_d$ lie in $W_{d+1}$. Hence $P_iz\in W_{d+1}$ and $\|P_iz\|^2=\langle z,P_iz\rangle=0$. Thus $z\perp H$, while $m\in H$, so $m=y_H$ and the error is the pooled optimum. Conversely, no predictor based on the experts' observations can improve on that optimum, so equality holds at all later orders once it is attained. $\square$

The corollary describes the best attainable information at each order, rather than the trajectory of one particular iterative scheme. It also handles $y_H=0$: every order then has raw error $\|y\|^2$, while the normalized excess risk remains undefined.

## 4.2. A sharp two-expert construction

**Definition 4.3 (Canonical two-expert model).** Let $m\ge1$, let $e_1,f_1,\ldots,e_m,f_m$ be an orthonormal basis of $E=\mathbb R^{2m}$, and choose

$$
0<\lambda_j<1,\qquad
c_j=\sqrt{\lambda_j},\qquad
s_j=\sqrt{1-\lambda_j},\qquad
h_j=c_je_j+s_jf_j.
$$

Choose weights $w_j>0$ with $\sum_jw_j=1$, and set

$$
H_1=\operatorname{span}\{e_j\}_{j=1}^m,\qquad
H_2=\operatorname{span}\{h_j\}_{j=1}^m,\qquad
y=\sum_{j=1}^m\sqrt{w_j}\,f_j.
\tag{4.4}
$$

The squared cosines of the principal angles are $\lambda_j$. In particular $P_1y=0$, $H_1\cap H_2=\{0\}$, $H_1+H_2=E$, and $\|y\|=1$. Repeated values of $\lambda_j$ are allowed unless distinctness is stated.

**Lemma 4.4 (Canonical word basis).** Define

$$
\begin{aligned}
u_\ell&=P_2(P_1P_2)^\ell y
       =\sum_j\sqrt{w_j}\,s_j\lambda_j^\ell h_j,\\
v_\ell&=P_1u_\ell
       =\sum_j\sqrt{w_j}\,s_jc_j\lambda_j^\ell e_j.
\end{aligned}
\tag{4.5}
$$

Every nonzero projection word reduces to one of these vectors. Consequently

$$
W_d=
\operatorname{span}\{u_0,\ldots,u_{\lceil d/2\rceil-1},
v_0,\ldots,v_{\lfloor d/2\rfloor-1}\},
\tag{4.6}
$$

where a list with upper index $-1$ is empty. If the $\lambda_j$ are pairwise distinct, then

$$
\dim W_d=\min(d,2m).
\tag{4.7}
$$

*Proof.* Adjacent equal projections can be deleted using $P_i^2=P_i$. A reduced word ending on the right with $P_1$ annihilates $y$. Every other reduced word alternates and ends on the right with $P_2$. Such a word is $u_\ell$ at odd length $2\ell+1$ or $v_\ell$ at even length $2\ell+2$. The formulas follow from

$$
P_1h_j=c_je_j,\qquad P_2e_j=c_jh_j,\qquad
P_2y=\sum_j\sqrt{w_j}\,s_jh_j.
$$

This proves (4.6). If the nodes are distinct, the first $p\le m$ vectors $u_\ell$ are linearly independent: a dependence would give a polynomial of degree at most $p-1$ vanishing at all $m$ nodes after dividing by the nonzero factors $\sqrt{w_j}s_j$. The same argument applies to the first $p\le m$ vectors $v_\ell$, whose nonzero factors are $\sqrt{w_j}s_jc_j$. The odd vectors lie in $H_2$ and the even vectors in $H_1$, whose intersection is zero. Their dimensions therefore add to

$$
\min(\lceil d/2\rceil,m)+\min(\lfloor d/2\rfloor,m)
=\min(d,2m).
$$

$\square$

For later use, let $\mathcal P_k$ denote the real polynomials of degree at most $k$ for $k\ge0$, and set $\mathcal P_{-1}=\{0\}$.

**Theorem 4.5 (Two experts with exact recovery order $2m$).** In the canonical model with pairwise distinct nodes, the minimum order allowing exact prediction of $Y$ is $2m$, even with arbitrarily many nonlinear admissible queries and an arbitrary nonlinear aggregator. Agent complexity two suffices at this instance, whereas agent complexity one does not.

*Proof.* By Lemma 4.4, $W_{2m}=E$, so Theorem 3.4 gives exact prediction at order $2m$. It remains to exclude the possibility that the particular target belongs to $W_{2m-1}$, despite that space being smaller than $E$.

Suppose that it did. Expressing a vector in $W_{2m-1}$ through its odd and even words gives polynomials $B\in\mathcal P_{m-1}$ and $A\in\mathcal P_{m-2}$. Its $f_j$ and $e_j$ coordinates are respectively

$$
\sqrt{w_j}(1-\lambda_j)B(\lambda_j),
\qquad
\sqrt{w_j}s_jc_j\big(A(\lambda_j)+B(\lambda_j)\big).
$$

Equality with $y$ would require

$$
(1-\lambda_j)B(\lambda_j)=1,\qquad
A(\lambda_j)+B(\lambda_j)=0
\quad (1\le j\le m).
\tag{4.8}
$$

The polynomial $A+B$, of degree at most $m-1$, vanishes at $m$ distinct nodes, hence is zero. Thus $B=-A\in\mathcal P_{m-2}$. The polynomial $(1-t)B(t)-1$, of degree at most $m-1$, also vanishes at all $m$ nodes, so would be identically zero. Its value at $t=1$ is $-1$, a contradiction. The convention $\mathcal P_{-1}=\{0\}$ covers $m=1$. Nestedness excludes every smaller order, and the nonlinear impossibility follows from Theorem 3.4.

All words use only the two expert labels, so Theorem 3.5 allows exact recovery with agent scope two and sufficiently large finite depth. With scope one, powers of a single projection reduce to that projection. Hence $V_1=\operatorname{span}\{P_1y,P_2y\}=\operatorname{span}\{u_0\}$. The vector $u_0$ has nonzero $e_j$ coordinates, while $y$ has none, so $y\notin V_1$. Exact prediction is impossible at scope one. $\square$

The result supplies arbitrarily large separation between the number of distinct experts involved in one query and its required order. Its use of principal angles and projection words is classical linear algebra [R9]. The information theorem is what excludes all nonlinear shortcuts to a shallower query representation.

# 5. Exact two-expert error frontiers

## 5.1. Pointwise polynomial formulas at every order

**Definition 5.1 (Spectral law and residual polynomials).** For a canonical model, define the probability measure

$$
\nu=\sum_{j=1}^m w_j\delta_{\lambda_j}.
\tag{5.1}
$$

For $k\ge0$, let

$$
\mathcal Q_k=\{q\in\mathcal P_k:q(1)=1\}.
\tag{5.2}
$$

Let $e_d(\nu)$ be the minimum mean squared error over all order-$d$ admissible query rules and all measurable aggregators when the fixed model is known. The notation is justified by the formulas below, which show that this value depends on the model only through $\nu$.

**Proposition 5.2 (Exact even and odd errors).** For every canonical model and $k\ge0$,

$$
\begin{aligned}
e_{2k}(\nu)&=\min_{q\in\mathcal Q_k}\int q(t)^2\,d\nu(t),\\
e_{2k+1}(\nu)&=\min_{q\in\mathcal Q_k}\int t\,q(t)^2\,d\nu(t).
\end{aligned}
\tag{5.3}
$$

These are values for all admissible nonlinear queries, not only for linear chains. The minima are attained. At $k=0$, they read $e_0=1$ and $e_1=\int t\,d\nu(t)$.

*Proof.* Theorem 3.4 reduces the optimal error to Euclidean projection onto the complete word space, even when the allowed query outputs and aggregator are nonlinear. At order $2k$, Lemma 4.4 shows that an arbitrary vector in this space is described by two polynomials $B,A\in\mathcal P_{k-1}$, giving the coefficients of the odd and even words. Its $e_j$ coordinate is $\sqrt{w_j}s_jc_j(A(\lambda_j)+B(\lambda_j))$, and its $f_j$ coordinate is $\sqrt{w_j}(1-\lambda_j)B(\lambda_j)$. Its squared distance from $y$ is therefore

$$
\sum_jw_j\left[
\{1-(1-\lambda_j)B(\lambda_j)\}^2+
\lambda_j(1-\lambda_j)\{A(\lambda_j)+B(\lambda_j)\}^2
\right].
\tag{5.4}
$$

For every $B$, choosing $A=-B$ is allowed and minimizes the second term pointwise. The substitution

$$
q(t)=1-(1-t)B(t)
\tag{5.5}
$$

is a bijection between $B\in\mathcal P_{k-1}$ and $q\in\mathcal Q_k$. Indeed, $1-q$ vanishes at $t=1$, so its quotient by $1-t$ is a polynomial of degree at most $k-1$. This proves the even formula, including $k=0$ under the convention $\mathcal P_{-1}=\{0\}$.

At order $2k+1$, the odd polynomial can have degree $k$, while $A\in\mathcal P_{k-1}$. In each two-dimensional block use the orthonormal basis

$$
h_j=c_je_j+s_jf_j,\qquad
h_j^\perp=-s_je_j+c_jf_j.
$$

The residual coordinates in this basis are

$$
\sqrt{w_j}s_j\{1-B(\lambda_j)-\lambda_jA(\lambda_j)\},
\qquad
\sqrt{w_j}c_j\{1+(1-\lambda_j)A(\lambda_j)\}.
$$

Thus its squared norm is

$$
\sum_jw_j\left[
(1-\lambda_j)\{1-B(\lambda_j)-\lambda_jA(\lambda_j)\}^2+
\lambda_j\{1+(1-\lambda_j)A(\lambda_j)\}^2
\right].
\tag{5.6}
$$

For any $A$, the legal choice $B(t)=1-tA(t)\in\mathcal P_k$ makes the first term zero at every node. The second term has the required form under the bijection $q(t)=1+(1-t)A(t)$ between $\mathcal P_{k-1}$ and $\mathcal Q_k$. For $k=0$, $A=0$, $B=1$, and the predictor is the first conditional mean $P_2y$, with error $\int t\,d\nu$.

Finally, evaluation at the finitely many spectral nodes maps each polynomial affine space to a finite-dimensional closed affine subspace. Weighted least squares on that subspace attains its minimum. This remains true when nodes repeat or the word representation is linearly dependent. $\square$

The spectral least-squares form is familiar from projection and Krylov approximation [R9]. Its role here is stronger than a performance calculation for one chosen iteration: Theorem 3.4 identifies it with the optimum over the full nonlinear query class.

## 5.2. A uniform rule when only an angle interval is known

**Definition 5.3 (Interval uncertainty).** Fix $0< a< b<1$. Let $\mathscr C(a,b)$ contain every finite canonical model with nodes in $[a,b]$, arbitrary positive weights summing to one, and arbitrary dimension. The aggregator knows $a,b$, the two expert labels, the canonical model promise, and the normalization $\|y\|=1$. It need not know the dimension, the individual angles, or the weights. Experts know the prior needed to evaluate the requested conditional laws.

A universal protocol for this class specifies the same DAG, conditional-law functionals, and final aggregation rule across the class. Its independent ex ante randomization also has the same distribution across the class. Write

$$
\mathfrak m_d(a,b)
=\inf_{\mathcal A:\,\operatorname{order}\le d}
  \sup_{\theta\in\mathscr C(a,b)}
  \mathbb E_\theta[(\mathcal A-Y)^2].
\tag{5.7}
$$

The infimum allows arbitrary nonlinear admissible queries and arbitrary measurable aggregators. The upper bounds below use a single alternating chain of conditional-mean queries and coefficients depending only on $a,b,d$. The lower bounds use a fixed finite Gaussian instance at which even a model-aware rule has the stated error.

**Theorem 5.4 (Sharp even-order interval frontier).** For every $k\ge0$, put

$$
\zeta=\frac{2-a-b}{b-a}>1.
$$

Then

$$
\mathfrak m_{2k}(a,b)=\frac{1}{T_k(\zeta)^2},
\tag{5.8}
$$

where $T_k$ is the Chebyshev polynomial of the first kind. A single linear combination of $2k$ alternating conditional-mean queries attains this bound uniformly. For $k\ge1$, a fixed canonical Gaussian model with $m=k+1$ achieves the lower bound against every admissible nonlinear rule. Revealing this least-favorable instance to the aggregator does not lower its order-$2k$ optimal error.

*Proof.* Recall the classical identities $T_k(\cos t)=\cos(kt)$ and $T_k(\cosh t)=\cosh(kt)$. They follow, for example, from $T_0=1$, $T_1=x$, and $T_{k+1}=2xT_k-T_{k-1}$. In particular, $|T_k|\le1$ on $[-1,1]$ and $T_k(\zeta)>0$.

For $k\ge1$, define

$$
x(t)=\frac{2t-a-b}{b-a},\qquad
q_*(t)=\frac{T_k(x(t))}{T_k(\zeta)},\qquad
\eta=\frac{1}{T_k(\zeta)}.
\tag{5.9}
$$

Then $q_*\in\mathcal Q_k$ and $\sup_{[a,b]}|q_*|\le\eta$. Form $B=(1-q_*)/(1-t)$ and $A=-B$. These are polynomials of degree at most $k-1$, with coefficients determined solely by $a,b,k$. Ask the alternating chain whose scalar outputs have vectors $u_0,v_0,\ldots,u_{k-1},v_{k-1}$, and combine them using these coefficients. Formula (5.4) gives error $\int q_*^2\,d\nu\le\eta^2$ for every model in the class. This proves a universal upper bound without estimating any model-specific angle or weight.

We next construct one fixed least-favorable spectral law. Order the $k+1$ extrema of $T_k(x(t))$ as

$$
\lambda_j=\frac{a+b}{2}-\frac{b-a}{2}\cos\frac{j\pi}{k},
\qquad 0\le j\le k.
\tag{5.10}
$$

These distinct nodes lie in $[a,b]$, and $T_k(x(\lambda_j))=(-1)^{k-j}$. Let

$$
\ell_j=\prod_{\substack{0\le h\le k\\h\ne j}}
\frac{1-\lambda_h}{\lambda_j-\lambda_h}
\tag{5.11}
$$

be the Lagrange evaluation coefficient at the exterior point $1$. Since all $1-\lambda_h$ are positive, $\operatorname{sign}\ell_j=(-1)^{k-j}$. Interpolation of the degree-$k$ polynomial $T_k(x(t))$ at $1$ gives

$$
T_k(\zeta)
=\sum_{j=0}^k\ell_j(-1)^{k-j}
=\sum_{j=0}^k|\ell_j|.
\tag{5.12}
$$

Set $w_j=\eta|\ell_j|$ and $\nu_*=\sum_{j=0}^kw_j\delta_{\lambda_j}$. The weights are strictly positive and sum to one. At every support node,

$$
q_*(\lambda_j)=\eta\,\operatorname{sign}\ell_j.
$$

For any $q\in\mathcal Q_k$, its difference $h=q-q_*$ has degree at most $k$ and satisfies $h(1)=0$. Hence

$$
\sum_jw_jq_*(\lambda_j)h(\lambda_j)
=\eta^2\sum_j\ell_jh(\lambda_j)
=\eta^2h(1)=0.
$$

Expanding squares yields the exact certificate

$$
\int q(t)^2\,d\nu_*(t)
=\eta^2+\int(q(t)-q_*(t))^2\,d\nu_*(t).
\tag{5.13}
$$

Thus $e_{2k}(\nu_*)=\eta^2$ by Proposition 5.2. That proposition already optimizes over all nonlinear query rules and aggregators for this fixed known instance. The instance is therefore a lower-bound witness for every universal protocol, including independent randomization. This matches the upper bound.

At $k=0$, the empty transcript has best error $1$, $T_0=1$, and any one-block canonical instance provides the lower bound. Formula (5.10), which divides by $k$, is not used in this case. $\square$

The normalized Chebyshev polynomial and its alternation certificate are classical approximation tools. Related angle-dependent polynomial acceleration is studied in [R5, R9]. The new connection asserted here is that the same spectral extremal value is an information lower bound for every admissible nonlinear query scheme, with a finite Gaussian saddle instance, rather than merely the bound for a selected polynomial algorithm.

Writing

$$
\kappa=\frac{1-a}{1-b}>1,\qquad
\rho=\frac{\sqrt\kappa-1}{\sqrt\kappa+1}\in(0,1),
$$

one has $\zeta=(\kappa+1)/(\kappa-1)=(\rho+\rho^{-1})/2$, and (5.8) equivalently becomes

$$
\mathfrak m_{2k}(a,b)
=\frac{4\rho^{2k}}{(1+\rho^{2k})^2}.
\tag{5.14}
$$

This condition-number expression is likewise inherited from the Chebyshev calculation.

## 5.3. The odd-order frontier and finite saddle measures

**Lemma 5.5 (Finite saddle measure for a weighted polynomial problem).** Let $\omega:[a,b]\to(0,\infty)$ be continuous and $k\ge0$. Define

$$
J_\omega=\min_{q\in\mathcal Q_k}
\max_{t\in[a,b]}\omega(t)q(t)^2.
\tag{5.15}
$$

The minimum exists. There are at most $k+1$ nodes $t_j\in[a,b]$, positive weights $\alpha_j$ summing to one, and a minimizing $q_*$, such that

$$
\sum_j\alpha_j\omega(t_j)q(t_j)^2
=J_\omega+
\sum_j\alpha_j\omega(t_j)(q(t_j)-q_*(t_j))^2
\quad(q\in\mathcal Q_k).
\tag{5.16}
$$

In particular,

$$
\sup_{\nu\ {\rm finite\ probability\ on}\ [a,b]}
\min_{q\in\mathcal Q_k}\int\omega(t)q(t)^2\,d\nu(t)
=J_\omega.
\tag{5.17}
$$

*Proof.* For $k=0$, the only polynomial is $q=1$, and a point where $\omega$ is maximal gives the assertion with one node. Suppose $k\ge1$. Parametrize

$$
q_c(t)=1+(1-t)\sum_{\ell=0}^{k-1}c_\ell t^\ell,\qquad c\in\mathbb R^k.
$$

The objective $F(c)=\max_{[a,b]}\omega q_c^2$ is continuous and convex. A minimizing sequence may be chosen with $F(c)$ bounded, since $q=1$ is feasible. As $\omega$ has a positive minimum, the polynomials are uniformly bounded on the interval. Their values at any fixed $k+1$ distinct interval points determine their coefficients by an invertible Vandermonde matrix. The coefficients, and hence the $c$'s, are therefore bounded. A convergent subsequence proves existence of a minimizer $c_*$, with polynomial $q_*$.

Let $K=\{t:\omega(t)q_*(t)^2=F(c_*)\}$ be the nonempty compact active set. Put

$$
z(t)=\omega(t)q_*(t)(1-t)(1,t,\ldots,t^{k-1})\in\mathbb R^k.
$$

We claim $0\in\operatorname{conv}\{z(t):t\in K\}$. Otherwise, strict separation from this compact convex set gives a vector $v$ and $\delta>0$ with $\langle v,z(t)\rangle\ge\delta$ on $K$. By continuity, the inner product is at least $\delta/2$ on an open neighborhood $U$ of $K$ within $[a,b]$. If the compact complement is nonempty, the original objective there is at most $F(c_*)-\gamma$ for some $\gamma>0$. The exact quadratic expansion of $\omega q_{c_*-sv}^2$ has first-order term $-2s\langle v,z(t)\rangle$, and its second-order coefficient is uniformly bounded on the interval. For sufficiently small $s>0$, the objective is consequently strictly below $F(c_*)$ on $U$; when the complement is nonempty, its fixed gap $\gamma$, continuity, and the same uniform expansion keep it strictly below $F(c_*)$ on the complement. This contradicts optimality.

Carathéodory's theorem in $\mathbb R^k$ now gives at most $k+1$ active nodes and nonnegative weights summing to one such that $\sum_j\alpha_jz(t_j)=0$. Delete zero weights and combine duplicate nodes. Every variation $h=q-q_*$ with $q\in\mathcal Q_k$ is of the form $(1-t)p(t)$, $p\in\mathcal P_{k-1}$, so

$$
\sum_j\alpha_j\omega(t_j)q_*(t_j)h(t_j)=0.
$$

Each active node also satisfies $\omega(t_j)q_*(t_j)^2=J_\omega$. Expanding the square proves (5.16). The resulting finite probability measure gives the lower bound $J_\omega$ in (5.17). For every other probability measure, the single polynomial $q_*$ has integral at most $J_\omega$, which proves the reverse inequality. This argument uses finite-dimensional convex separation and Carathéodory's theorem, without an interchange over an unbounded coefficient set. $\square$

**Theorem 5.6 (Exact odd-order interval frontier).** For every $k\ge0$,

$$
\mathfrak m_{2k+1}(a,b)
=\min_{q\in\mathcal Q_k}\max_{t\in[a,b]}tq(t)^2.
\tag{5.18}
$$

A universal alternating conditional-mean protocol attains the right-hand side. A fixed least-favorable canonical Gaussian instance with at most $k+1$ blocks attains the matching lower bound against all nonlinear admissible rules. In particular, $\mathfrak m_1(a,b)=b$.

*Proof.* Apply Lemma 5.5 with $\omega(t)=t$, which is continuous and strictly positive on $[a,b]$. Choose a minimizing $q_*$ in (5.18), set

$$
A(t)=\frac{q_*(t)-1}{1-t}\in\mathcal P_{k-1},
\qquad B(t)=1-tA(t)\in\mathcal P_k,
$$

and use the odd and even word coefficients in (5.6). These coefficients depend only on the public interval and $k$. The first term of (5.6) vanishes identically, so the same protocol has error $\int t q_*^2\,d\nu$ at every instance, at most the right-hand side of (5.18). This proves the universal upper bound with a chain of length $2k+1$.

Let $\nu_*=\sum_j\alpha_j\delta_{t_j}$ be the finite measure supplied by Lemma 5.5. Proposition 5.2 and identity (5.16) show that its pointwise optimal error over all nonlinear query rules is exactly the right-hand side of (5.18). Realize these nodes and weights as a canonical Gaussian structure. They lie strictly between zero and one, so all its target information is pooled-observable. This fixed instance proves the lower bound, even if it is disclosed to the aggregator. At $k=0$, the sole residual polynomial is $1$; the maximum is $b$ and a one-block instance with node $b$ attains it. $\square$

**Corollary 5.7 (Simple parity bounds).** For every $k\ge0$,

$$
a\,\mathfrak m_{2k}(a,b)
\le\mathfrak m_{2k+1}(a,b)
\le b\,\mathfrak m_{2k}(a,b).
\tag{5.19}
$$

*Proof.* For every polynomial $q$,

$$
a\max_{[a,b]}q^2
\le\max_{[a,b]}tq^2
\le b\max_{[a,b]}q^2.
$$

Take minima over $\mathcal Q_k$, using Theorems 5.4 and 5.6. $\square$

The odd frontier is an exact finite-degree weighted extremal problem. An elementary closed formula for its optimizer is not asserted. In particular, the ordinary unweighted Chebyshev polynomial from (5.9) is not presumed to solve (5.18).

## 5.4. Unrestricted correlation has no uniform finite-order gain

**Theorem 5.8 (Worst-case risk one at every finite order).** Let $\mathscr C_*$ be the class of all finite canonical two-expert models with nodes strictly between zero and one, without a common bound away from one. For every fixed integer $d\ge0$,

$$
\inf_{\mathcal A:\,\operatorname{order}\le d}
\sup_{\theta\in\mathscr C_*}
\mathbb E_\theta[(\mathcal A-Y)^2]=1.
\tag{5.20}
$$

The same value holds when the infimum ranges over universal finite protocols with no fixed depth specified in advance. It also holds for independent ex ante randomization over almost surely finite depths, provided that the distribution of the random protocol is fixed across the unknown model class.

*Proof.* The zero predictor has error $1$ at every canonical instance, proving all upper bounds. For $d=0$, independent constant predictions cannot reduce this error. For $d\ge1$, put $k=\lceil d/2\rceil$, fix any $a\in(0,1)$, and let $b$ increase to $1$ with $b>a$. The fixed least-favorable instance from Theorem 5.4 gives every order-$d$ rule error at least

$$
\mathfrak m_{2k}(a,b)
=T_k\!\left(\frac{2-a-b}{b-a}\right)^{-2},
$$

because an order-$d$ rule is also an admissible order-$2k$ rule. The displayed lower bound tends to $T_k(1)^{-2}=1$. Every instance in this limiting sequence is finite dimensional, has $b<1$, and has its entire target measurable from the pooled information. Thus the argument does not obtain a lower bound by hiding a nonzero target component from all experts. Taking the supremum proves (5.20).

Every deterministic universal finite DAG has some finite order, so allowing an arbitrary finite order when choosing the protocol does not change the infimum of these worst-case values. To include an almost surely finite randomized depth, fix $\varepsilon>0$. Since the protocol distribution is independent of the unknown instance, there is a finite $D$ such that its selected depth is at most $D$ with probability at least $1-\varepsilon$. Use the same fixed hard instance associated with $k=\lceil D/2\rceil$ and interval $[a,b]$. Conditional on every seed in this event, its risk is at least the order-$2k$ lower bound; on the complement risk is nonnegative. The unconditional risk is at least $(1-\varepsilon)\mathfrak m_{2k}(a,b)$. Let $b$ tend to one and then $\varepsilon$ to zero. The case $D=0$ uses the error-one bound directly. This proves the randomized assertion. $\square$

For each fixed known canonical instance, Theorem 3.5 still allows a finite protocol with agent scope two to recover the target. Its required depth and coefficients may depend on that instance. Theorem 5.8 concerns one protocol selected before the unknown model is specified, over an unbounded family of finite models. It does not permit the protocol's depth distribution to depend on the unknown prior. These quantifiers are different: a two-expert pointwise recovery result does not give one universal finite two-expert recovery protocol.

Finally, the data-dependent updating in Gaussian dialogue results such as [R8] is not covered by Theorem 5.8. There an expert conditions on realized earlier announcements. Here experts retain the fixed sigma-algebras $\mathcal F_i$ and report conditional laws of specified successor variables. Our impossibility result is for this fixed-information DAG model and makes no lower-bound claim for the broader class of adaptive public-announcement protocols.

# 6. Independent overlapping signals: all nonlinear queries

This section returns to the independent partial-information model of [R1]. The polynomial value and the matching linear construction in Theorem 6.4 are already in that source's linear framework. The addition here is a lower bound for the entire conditional-law query class, simultaneously valid for arbitrary measurable aggregation and independent ex-ante randomization. A finite exact certificate makes that extension directly checkable.

## 6.1. Model and the existing upper construction

**Definition 6.1 (Independent overlap and normalized risk).** Fix an integer $n\geq1$. For every nonempty subset $T\subseteq[n]$, let $X_T$ be an independent, centered, square-integrable real random variable. Set

$$
Y=\sum_{\varnothing\ne T\subseteq[n]}X_T,\qquad
V=\operatorname{Var}(Y)=\sum_T\operatorname{Var}(X_T)>0.
$$

Expert $i$ observes every $X_T$ with $i\in T$, and knows the prior. The aggregator does not need to know that prior. A query protocol and aggregation rule are selected ex ante. Its risk is $\mathbb E[(\widehat Y-Y)^2]/V$, with the expectation also over any independent protocol seed. Define the intersection forecasts

$$
Z_S=\sum_{T\supseteq S}X_T\quad(\varnothing\ne S\subseteq[n]),
\qquad Z_\varnothing=Y.
$$

For an integer $d\geq0$, let $\mathcal S_d=\{S:1\leq|S|\leq\min(d,n)\}$. Its size is finite. The order-constrained class, the agent-constrained class, and the intersection of their separate complexity constraints will be denoted by $\mathcal C_d^{\rm ord}$, $\mathcal C_d^{\rm ag}$ and $\mathcal C_d^{\rm both}$. At $d=0$ the transcript is empty. At positive budgets each class includes iterated conditional means satisfying its required graph restriction. As in Sections 2–3, randomization means a data-independent choice of a legal finite protocol; it does not grant adaptive observation-dependent querying.

**Lemma 6.2 (Intersection means and symmetric upper bound; existing construction).** Conditional expectation by expert $i$ sends $Z_S$ to $Z_{S\cup\{i\}}$. Every $Z_S$ is therefore obtainable by a chain of $|S|$ distinct experts. For any coefficients $(b_S)_{S\in\mathcal S_d}$, the estimator $\widehat Y=\sum_S b_SZ_S$ has normalized risk at most

$$
\max_{\varnothing\ne T\subseteq[n]}
\left(1-\sum_{S\in\mathcal S_d:S\subseteq T}b_S\right)^2.
\tag{6.1}
$$

The minimum of the square root of (6.1) is

$$
\epsilon(n,d)=
\min_{\deg q\leq d,\ q(0)=1}\max_{1\leq j\leq n}|q(j)|.
\tag{6.2}
$$

The construction has a common witnessing graph with both complexities at most $d$. For $d\geq n$, interpret the value as zero.

*Proof.* The variables in $Z_S$ with $i\in T$ are observed by expert $i$; all others are independent of that expert's observation and have mean zero. This proves the conditional-mean identity. Starting with $Y$ and conditioning successively by the distinct elements of $S$ realizes $Z_S$. Square loss strictly elicits each of these conditional means because all relevant variables are in $L^2$.

The coefficient of $X_T$ in $\widehat Y$ is $\sum_{S\subseteq T}b_S$. Independence and centering make the error variance the sum of component variances times squared residual coefficients, proving (6.1). For the optimization, average an arbitrary coefficient vector over all permutations of $[n]$. The resulting coefficient depends only on $|S|$, and convexity of the maximum of absolute affine functions shows that averaging cannot increase the objective. Writing its common size-$k$ coefficient as $b_k$, the residual at a set of size $j$ is

$$
q(j)=1-\sum_{k=1}^{\min(d,n)}b_k\binom{j}{k}.
$$

The polynomials $\binom{t}{k}$ form a basis of polynomials of degree at most $d$ that vanish at zero, when $d\leq n$. This proves (6.2). The minimum exists: when $d< n$, polynomial coefficients of degree at most $d$ are controlled by values at any $d+1$ distinct grid points; for $d\geq n$ the polynomial $\prod_{j=1}^n(1-t/j)$ gives zero. Finally, taking all the finite mean chains together preserves both complexity bounds. $\square$

## 6.2. A fixed Gaussian adversary for arbitrary nonlinear rules

**Lemma 6.3 (Finite active-set Gaussian certificate).** Let $A$ have rows indexed by nonempty $T\subseteq[n]$ and columns indexed by $S\in\mathcal S_d$, with $A_{T,S}=\mathbf 1_{S\subseteq T}$. Let $b^*$ minimize $\|\mathbf 1-Ab\|_\infty$, write $r=\mathbf 1-Ab^*$ and $\epsilon=\|r\|_\infty$. There exist $v_T\geq0$ with $\sum_Tv_T=1$, supported where $|r_T|=\epsilon$, such that

$$
\sum_Tv_Tr_TA_{T,S}=0\quad\text{for every }S\in\mathcal S_d.
\tag{6.3}
$$

For independent $X_T\sim N(0,v_T)$, the residual $\Xi=\sum_Tr_TX_T$ is independent of the entire vector $(Z_S)_{S\in\mathcal S_d}$, has variance $\epsilon^2$, and satisfies

$$
Y=\sum_Sb^*_SZ_S+\Xi.
\tag{6.4}
$$

*Proof.* A minimum exists because the finite-dimensional image of $A$ is a closed subspace, and a minimizing sequence of images can be restricted to a bounded closed set. If $\epsilon=0$, take any probability weights: all $r_T$ vanish and the conclusions follow. Suppose $\epsilon>0$. Consider the finite family of vectors $r_TA_T$ for the active rows $|r_T|=\epsilon$. If their convex hull excluded zero, strict separation would give a direction $h$ with $r_TA_Th>0$ at every active row. For sufficiently small $\delta>0$, all those absolute residuals decrease under $b^*+\delta h$; all inactive residuals remain below the old maximum by their finite positive slack. This contradicts optimality. Therefore zero lies in that convex hull, giving (6.3).

Equation (6.4) follows by coefficient comparison. All its variables are jointly Gaussian, allowing zero component variances. Their covariance is

$$
\operatorname{Cov}(\Xi,Z_S)=\sum_Tv_Tr_TA_{T,S}=0.
$$

A jointly Gaussian scalar uncorrelated with a Gaussian vector is independent of it: their joint characteristic function has no mixed term and factors, including in the singular case. The support condition gives $\operatorname{Var}(\Xi)=\sum_Tv_Tr_T^2=\epsilon^2$. $\square$

**Theorem 6.4 (Full nonlinear minimax value).** For every $n\geq1$ and integer $d\geq0$, the minimax normalized risk over all independent-overlap priors in Definition 6.1 is $\epsilon(n,d)^2$, for each of $\mathcal C_d^{\rm ord}$, $\mathcal C_d^{\rm ag}$ and $\mathcal C_d^{\rm both}$. The same lower bound holds if the aggregator is told the entire least-favorable Gaussian prior. Independent ex-ante randomization does not improve the value. For $0\leq d< n$, one prior fixed before the protocol seed attains the lower bound against every allowed rule.

*Proof.* Lemma 6.2 supplies one prior-independent linear upper rule with a common witness satisfying both bounds, so it upper-bounds all three minimax values. For the lower bound use the Gaussian instance in Lemma 6.3, with $\sum_Tv_T=1$. Realize it by independent standard coordinates $G_T$ and $X_T=\sqrt{v_T}G_T$. Expert $i$ has the coordinate subspace with indices $T$ containing $i$. Uninformative zero-variance coordinates can be removed; alternatively revealing independent zero-coefficient coordinates has no effect on the argument. These coordinate projections commute. A nonempty projection word applied to the target coefficient vector depends only on its set $S$ of distinct labels, and its corresponding Gaussian coordinate is exactly $Z_S$.

If the order is at most $d$, every contributing word has at most $d$ distinct labels. If the agent complexity is at most $d$, the word may be longer but again uses at most $d$ distinct labels. The Gaussian information theorem therefore bounds every transcript in either class by $\sigma(Z_S:S\in\mathcal S_d)$. Equation (6.4) makes its conditional target mean $\sum_Sb^*_SZ_S$ and leaves the independent innovation $\Xi$ of variance $\epsilon^2$. For any measurable estimator with finite risk,

$$
\mathbb E[(Y-\widehat Y)^2]
=\epsilon^2+\mathbb E\left[\left(\sum_Sb^*_SZ_S-\widehat Y\right)^2\right]
\geq\epsilon^2.
\tag{6.5}
$$

For infinite risk the inequality holds directly. A data-independent random seed is independent of $\Xi$ and the Gaussian vector. Conditional on each seed the same information inclusion applies; equivalently, the estimator is measurable with respect to the displayed vector and the seed. Thus (6.5) still holds using the same prior. There is no exchange of an infimum and supremum here.

The intersection class is a subset of either single-axis class and contains the common-witness upper construction. This establishes its value without equating separate witnessing-graph minima. When $d\geq n$, the common-witness upper rule recovers $Y$, and zero is also the universal lower bound. When $d=0$, the transcript is empty and the zero prediction has risk one; the same conclusion follows by viewing $A$ as an empty-column matrix. $\square$

**Corollary 6.5 (Boundary priors and basic endpoints).** We have $\epsilon(n,0)=1$, $\epsilon(n,d)>0$ for $d< n$, and $\epsilon(n,d)=0$ for $d\geq n$. Requiring every component variance to be strictly positive leaves the minimax supremum unchanged, although the supremum need not be attained by a strictly positive variance vector.

*Proof.* The endpoint statements follow from constants and the fact that a nonzero polynomial of degree below $n$ cannot vanish at all $n$ positive grid points while taking value one at zero. For the strict-variance statement replace a least-favorable vector $v$ by $v^{(\eta)}=(1-\eta)v+\eta u$, where $u$ is uniform on the nonempty subsets and $0<\eta<1$. Its optimal Gaussian information risk is a least-squares residual and obeys

$$
\min_b\sum_Tv_T^{(\eta)}(1-(Ab)_T)^2
\geq(1-\eta)\min_b\sum_Tv_T(1-(Ab)_T)^2
=(1-\eta)\epsilon(n,d)^2.
$$

The information theorem makes this a lower bound for all allowed queries. Let $\eta\downarrow0$ and combine with the unchanged upper bound. $\square$

## 6.3. Exact certificates with only $d+1$ active layers

The following classical finite polynomial duality is included with proof to supply an explicit, reproducible least-favorable prior. Its role is certification; it is not an independent novelty claim.

**Proposition 6.6 (Lagrange certificate).** Suppose $0\leq d< n$. For a subset $J\subseteq\{1,\ldots,n\}$ of size $d+1$, define

$$
L_j^J(t)=\prod_{i\in J\setminus\{j\}}\frac{t-i}{j-i},\qquad
M_J=\sum_{j\in J}|L_j^J(0)|.
$$

Then

$$
\frac1{\epsilon(n,d)}=\min_{|J|=d+1}M_J.
\tag{6.6}
$$

For any minimizing $J$, the polynomial $q^*$ determined by

$$
q^*(j)=\epsilon(n,d)\operatorname{sign}L_j^J(0),\quad j\in J
\tag{6.7}
$$

satisfies $q^*(0)=1$ and $|q^*(t)|\leq\epsilon(n,d)$ at every integer $1\leq t\leq n$. It is the unique minimizing polynomial. Set

$$
w_j=\epsilon(n,d)|L_j^J(0)|,\qquad
v_T=\begin{cases}w_j/\binom nj,&|T|=j\in J,\\0,&|T|\notin J.\end{cases}
\tag{6.8}
$$

These component variances sum to one and are a least-favorable Gaussian prior for Theorem 6.4.

*Proof.* Let $\mathcal P_d$ be the polynomials of degree at most $d$ and give it the norm $\|p\|=\max_{1\leq t\leq n}|p(t)|$. Evaluation at zero has norm

$$
M=\max_{\|p\|\leq1}p(0)=1/\epsilon(n,d).
$$

The maximum exists because this unit ball is compact in a finite-dimensional coefficient space. The equality with $1/\epsilon$ follows by rescaling either extremizer, using $\epsilon>0$. Finite linear programming duality gives

$$
M=\min\left\{\sum_{j=1}^n|\alpha_j|:
p(0)=\sum_{j=1}^n\alpha_jp(j)\text{ for every }p\in\mathcal P_d\right\}.
\tag{6.9}
$$

For completeness, write each $\alpha_j=\alpha_j^+-\alpha_j^-$ and impose the $d+1$ moment equations for $1,t,\ldots,t^d$. This is the usual finite primal/dual pair with a feasible, bounded primal and a feasible dual supplied by any Lagrange interpolation set; finite LP strong duality applies. An optimal extreme point of the split-variable dual has at most $d+1$ positive variables, since its equality-constraint rank is $d+1$. No optimum uses both signs at a node, since reducing both would strictly reduce its objective. Its set of nodes has exactly $d+1$ elements: a representation on at most $d$ nodes is impossible by taking the polynomial that vanishes at those nodes and is nonzero at zero. The moment equations then uniquely force the coefficients to be $L_j^J(0)$. Conversely, every $J$ gives a feasible representation. This proves (6.6).

Let $p$ attain the primal maximum $M$. At any minimizing $J$,

$$
M=p(0)=\sum_{j\in J}L_j^J(0)p(j)\leq\sum_{j\in J}|L_j^J(0)|=M.
$$

Every term saturates, since all interpolation coefficients are nonzero. Thus $p(j)=\operatorname{sign}L_j^J(0)$, so $q^*=p/M$ is (6.7), is feasible at every grid point, and is uniquely determined by $d+1$ values. This also proves uniqueness of the original minimizer.

The weights in (6.8) are positive on their active layers and sum to $\epsilon M_J=1$. Write the symmetric coefficients from Lemma 6.2 that give residual $q^*(|T|)$. For any fixed $S\in\mathcal S_d$ with $1\leq k=|S|\leq d$, uniformity within each layer gives

$$
\sum_{T\supseteq S}v_Tq^*(|T|)
=\frac{\epsilon^2}{\binom nk}\sum_{j\in J}L_j^J(0)\binom jk
=\frac{\epsilon^2}{\binom nk}\binom0k=0.
$$

The middle equality is interpolation at zero of the degree-$k$ polynomial $\binom tk$. Thus the normal equations (6.3) hold and every occupied layer has residual magnitude $\epsilon$. Lemma 6.3 completes the certificate. $\square$

**Corollary 6.7 (An exact high-order endpoint).** For every $n\geq1$,

$$
\epsilon(n,n-1)=\frac1{2^n-1}.
\tag{6.10}
$$

The least-favorable layer weights in Proposition 6.6 are $w_j=\binom nj/(2^n-1)$, so the individual nonempty subsets have equal component variance $1/(2^n-1)$.

*Proof.* Here $J=\{1,\ldots,n\}$ is the only interpolation set, and direct cancellation gives $L_j^J(0)=(-1)^{j-1}\binom nj$. Sum the absolute values and apply (6.6) and (6.8). $\square$

This endpoint is a consequence of established finite polynomial approximation, not a new asymptotic rate. Proposition 6.6 is also an exact finite algorithm: enumerate the interpolation sets, compute their rational $L_j^J(0)$, choose a minimum, and verify the interpolated polynomial at all grid points. Its exponential enumeration cost is acceptable for small diagnostic examples; no polynomial-time claim is made.

# 7. Interpretation, reproducibility and unresolved scope

## 7.1. What the impossibility says

The distinction between the number of experts and the depth of their questions is structural. In the independent-overlap model, experts condition by commuting coordinate projections; repeats of a label add nothing, and words depend only on their sets of labels. That is why one discrete polynomial controls both complexity axes. For correlated Gaussian observations, projections generally do not commute. Alternating the same two labels can add a genuinely new Gaussian coordinate at each step, up to the observable dimension. Section 4 establishes a necessity statement, using the maximal information theorem to exclude all alternative nonlinear questions of smaller order.

The absence of a dimension-free finite-depth guarantee does not mean that experts' observations are useless, or that the target is unobservable. Every hard instance in Section 5 has target variance one and pooled-observation error zero. Nor does it mean that a single fixed instance fails to improve. Each fixed known instance strictly improves until it is solved. The supremum over increasingly difficult correlated geometries is what removes a uniform improvement at every prescribed finite depth.

An additional quantifier matters for an agent budget alone. Two labels suffice to recover each fixed two-expert model with a suitably chosen finite protocol. If instead the dimension and geometry are unknown and one fixed finite protocol must cover the entire class, that protocol has some finite maximum depth. Section 5 then applies, and its worst-case risk is at least one; the optimal worst-case value over such protocols is one. Thus the fixed-model agent-capacity theorem does not provide a universal finite, unknown-model recovery rule for an unbounded-dimensional family.

## 7.2. A concrete spectral example

For the canonical family with squared cosines in $[1/4,3/4]$, the exterior Chebyshev argument equals two. The exact worst-case even-depth normalized risks are therefore as follows. These values hold for all admissible nonlinear queries, while a prior-independent iterated-mean rule attains each one.

| Maximum depth | $k$ | $T_k(2)$ | Exact worst-case risk |
|---:|---:|---:|---:|
| 0 | 0 | 1 | $1$ |
| 2 | 1 | 2 | $1/4$ |
| 4 | 2 | 7 | $1/49$ |
| 6 | 3 | 26 | $1/676$ |
| 8 | 4 | 97 | $1/9409$ |
| 10 | 5 | 362 | $1/131044$ |

The restriction on the squared cosines is substantive. It excludes nearly coincident private-information directions. It is a promise about the canonical geometric model, not a consequence of having two experts. No claim is made that one can estimate or certify this promise from a single transcript.

## 7.3. Reproducible finite checks

The accompanying standard-library script `code/baseline_certificates.py` performs exact rational arithmetic. It enumerates the Lagrange certificates in Proposition 6.6 for all $1\leq n\leq9$ and $0\leq d< n$, giving 45 cases. It checks every grid value, normalization, active-layer normal equation, and high-order endpoint. It separately constructs rational orthogonal-projection models of dimensions two, four, six and eight and checks 28 depth/model pairs. For these pairs it compares the rank and residual computed directly from projection-word spaces with the even/odd polynomial least-squares formula, checks strict improvement and the first exact-recovery depth. Finally, it verifies four exact least-favorable Chebyshev spectral distributions in $[1/4,3/4]$, for $k=0,1,2,3$.

The file `results/baseline_certificates_rerun.json` contains the rational coefficients, weights and residuals, plus the executed script hash and Python version. These are finite diagnostics of the derived formulas. They do not establish a universal statement about all Gaussian distributions, prove the measurable-factorization lemma, or replace the written proof and independent review. No theorem in this manuscript is claimed to have been checked by a proof-assistant kernel.

## 7.4. Boundaries and subsequent questions

The results apply to finite-dimensional Gaussian observations for the complete information theorem and to independent centered square-integrable components for the upper bound in Section 6. They do not characterize general correlated non-Gaussian priors. The scoring semantics are truthful, nodewise and law-determined, with a common regular conditional kernel and a unique optimal report. They do not assert a joint strategic equilibrium when one expert controls several linked reports. Nonunique scores with unconstrained private tie-breaking invalidate the information conclusion, as explained in Section 2.

The protocols are finite and selected ex ante, though an independent random seed may choose among them. Depth-constrained seeds must obey the same depth bound almost surely. Observation-dependent graph changes, communication that updates experts' information, finite-bit reports, noisy answers, learning an unknown geometry from repeated targets, and the cost of the number of queries are outside the model. These restrictions are part of the theorem, not implementation details.

Useful next questions are therefore precise: characterize a non-Gaussian class in which joint conditional laws admit an analogous finite sufficient statistic; determine how transcript-adaptive private-information updates change the two-expert lower bound; or charge both query count and depth in a fixed geometric family. None is claimed solved here.

# References

**[R1]** Rafael Frongillo, Mary Monroe, Eric Neyman and Bo Waggoner. *Robust forecast aggregation via additional queries*. arXiv:2512.05271v1, 2025. [Official full text](https://arxiv.org/html/2512.05271v1). The source of the query-complexity framework, linear independent-overlap polynomial value and correlated-information research direction.

**[R2]** Asa B. Palley and Jack B. Soll. *Extracting the Wisdom of Crowds When Information Is Shared*. Management Science 65(5), 2291–2309, 2019. [DOI: 10.1287/mnsc.2018.3047](https://doi.org/10.1287/mnsc.2018.3047). [Author manuscript](https://www.asapalley.com/uploads/4/7/5/0/47502723/palley_soll_2019_extracting_the_wisdom_of_crowds.pdf).

**[R3]** Zhen Huo and Marcelo Pedroni. *A Single-Judge Solution to Beauty Contests*. American Economic Review 110(2), 526–568, 2020. [DOI: 10.1257/aer.20170519](https://doi.org/10.1257/aer.20170519). [Author final manuscript](https://zhenhuo.weebly.com/uploads/2/6/4/8/26480716/hp_final.pdf).

**[R4]** Nathan Linial and Noam Nisan. *Approximate Inclusion-Exclusion*. Proceedings of STOC, 260–270, 1990. [DOI: 10.1145/100216.100250](https://doi.org/10.1145/100216.100250). [IBM official record](https://research.ibm.com/publications/approximate-inclusion-exclusion--1). Only official metadata and abstract, plus attribution in later full texts, were accessible for this comparison.

**[R5]** Dengyu Zheng and Shixiang Chen. *Polynomial Acceleration of Alternating Projections: Chebyshev Acceleration, Convergence Rates, and Retractions*. arXiv:2610.06150v1, 2026. [Official full text](https://arxiv.org/html/2610.06150v1).

**[R6]** Alexander A. Sherstov. *Approximate Inclusion-Exclusion for Arbitrary Symmetric Functions*. Computational Complexity 18, 219–247, 2009. [DOI: 10.1007/s00037-009-0274-4](https://doi.org/10.1007/s00037-009-0274-4). [Author full text](https://web.cs.ucla.edu/~sherstov/pdf/incl-excl.pdf).

**[R7]** Rafael Frongillo and Ian A. Kash. *Elicitation Complexity of Statistical Properties*. Biometrika 108(4), 857–879, 2021. [DOI: 10.1093/biomet/asaa093](https://doi.org/10.1093/biomet/asaa093). [Author manuscript](https://arxiv.org/abs/1506.07212).

**[R8]** Jayasri Dutta and Herakles Polemarchakis. *Convergence to agreement and the role of public information*. Mathematics and Financial Economics 8, 399–404, 2014. [DOI: 10.1007/s11579-014-0132-2](https://doi.org/10.1007/s11579-014-0132-2). [Author-hosted full text](https://www.polemarchakis.org/a81-api.pdf).

**[R9]** Andrew V. Knyazev, Abram Jujunashvili and Merico E. Argentati. *Angles between infinite dimensional subspaces with applications to the Rayleigh–Ritz and alternating projectors methods*. Journal of Functional Analysis 259, 1323–1345, 2010. [DOI: 10.1016/j.jfa.2010.05.018](https://doi.org/10.1016/j.jfa.2010.05.018). [Author manuscript](https://arxiv.org/abs/0705.1023).


# Part V. Exact-law discontinuity under a scale perturbation

# Discontinuity of depth-one forecast information at a Gaussian law

Use the fixed-information query model of Part IV. A depth-one query is a measurable function of the expert's conditional law of the target. An elicited real moment can be implemented by squared error on the corresponding outcome transform. Query designs are chosen before observations, and an independent seed is allowed.

## Theorem

For \(0\le \eta<1/2\), let \(S_\eta=1-\eta\) or \(1+\eta\), with equal probabilities, independent of a standard bivariate Gaussian \((G_1,G_2)\). Set \(X=\sqrt{S_\eta}G_1\), \(Y=\sqrt{S_\eta}G_2\), and let the target be \(Y\). One expert observes \(X\) and the other observes \(U=X+Y\). This keeps their observation maps, the target map, and \(\operatorname{Cov}((X,Y)^\top)=I_2\) fixed. The prior tends in total variation to the Gaussian prior as \(\eta\downarrow0\).

At \(\eta=0\), the optimal depth-one mean squared error is \(1/2\). For every \(0<\eta<1/2\), the maximal depth-one information is exactly \(\sigma(U,|X|)\) up to completions. The corresponding optimal error tends to a constant strictly below \(1/2\) as \(\eta\downarrow0\). A uniform positive advantage already follows from a binary report by the first expert, with a full-precision mean report by the second.

## Proof

All priors have unit coordinate variances, zero means, and zero cross covariance, since \(\mathbb E S_\eta=1\). Dominated convergence of the mixture densities gives total variation convergence. For any \(\eta\), the conditional law of \(Y\) given \(X\) depends on \(X\) only through \(|X|\). Its variance is
\[
 m_\eta(x)=\mathbb E[S_\eta\mid X=x].
\]
For \(\eta>0\), the posterior odds of the larger scale are
\[
 \sqrt{\frac{1-\eta}{1+\eta}}\,
         \exp\!\left(\frac{\eta x^2}{1-\eta^2}\right).
\]
Thus \(m_\eta(x)\) is strictly increasing in \(|x|\) and determines it. A first-expert report eliciting the mean of \(Y^2\), with quadratic loss on that outcome transform, is admissible and uniquely identifies this value. All moments used in the score are finite. The second expert can report \(U/2\), since exchangeability gives \(\mathbb E[Y\mid U]=U/2\). Its conditional distribution is measurable with respect to \(U\). Depth one therefore yields exactly the listed field, and the same upper limit holds conditional on an independent seed. At \(\eta=0\), the first conditional law is constant by independence. The only maximal coordinate is \(U\) and the Gaussian optimal risk is \(1/2\).

For each \(\eta\), the squared risk of \(U/2\) is \(1/2\) by the fixed covariance. Consider the event \(U\ge2,\ |X|\le1/2\). Conditional on \(U,|X|\), on that event the predictor \(U-\mathbb E[X\mid U,|X|]\) exceeds \(U/2\) by at least \(1/2\). Consequently the risk improvement from the enlarged information is at least one quarter times the probability of the event. Uniformly in \(0<\eta<1/2\), the event contains \(\{S_\eta=1+\eta,\ 0\le G_1\le1/3,\ G_2\ge2\}\), giving the strictly positive lower bound
\[
 \frac18\Pr(0\le G_1\le1/3)\Pr(G_2\ge2).
\]
The same argument works if the first expert reports the bit \(\mathbf 1_{\{|X|<1/2\}}\). This is admissible because \(m_\eta\) is strictly increasing. It may be obtained by the two-action score that compares the conditional mean of \(Y^2\) to \(m_\eta(1/2)\). The report is unique almost surely, and an everywhere-defined law functional can fix a value at the null equality set. The score and threshold may depend on the known prior. Under the Gaussian law this binary report cannot be obtained from the first expert's conditional law of \(Y\).

To identify the one-sided limit, let \(f_\eta(x,y)\) be the bivariate prior density and for \(r>0\) put \(w_\pm(u,r)=f_\eta(\pm r,u\mp r)\). The density of \((U,|X|)\) is \(w_++w_-\). The conditional variance of \(Y\) is the variance of \(X\) given these coordinates, and hence the attained risk is
\[
 \int_0^\infty\!\int_{\mathbb R}
      4r^2\,\frac{w_+(u,r)w_-(u,r)}{w_+(u,r)+w_-(u,r)}\,du\,dr.
\]
Its integrand is bounded by \(r^2(w_++w_-)\) and by an integrable Gaussian bound independent of \(\eta\in[0,1/2]\), after the affine changes of \(u\) in the two terms. Dominated convergence applies. At \(\eta=0\) the weights have ratio \(e^{2ur}\), yielding the augmented Gaussian predictor \(u-r\tanh(ur)\). This limit is the risk with the hypothetical Gaussian information \((U,|X|)\). The same event bound shows it is strictly below the actual Gaussian depth-one risk. No report noise, estimation of the prior, or uniform margin in the elicitation score is assumed.

## Boundary and reproduction

Conditional scale dependence is classical for elliptical non-Gaussian distributions. The calculation here uses an elementary two-scale likelihood ratio to identify the information jump, a sharp field at depth one, and a mean squared risk discontinuity under unchanged covariance and observation geometry. The independent-overlap additional-query framework and the Gaussian projection-word theorem in Part IV retain their stated scopes. It is the difference in conditional laws that matters for this counterexample. [Frongillo, Monroe, Neyman and Waggoner](https://arxiv.org/abs/2512.05271) · [Ding, conditional multivariate \(t\) distribution](https://doi.org/10.1080/00031305.2016.1164756)

From the accompanying package directory, run **python3 -B code/oracle_discontinuity.py** with SciPy available. It checks the posterior variance monotonicity at several scales and evaluates the explicitly proved risk integral, including the limiting augmented Gaussian value.


# Part VI. The fixed variance-report noise limit

# Observation noise at the forecast discontinuity

Let \(S_\eta=1\pm\eta\) with equal probabilities, \(X_\eta=\sqrt{S_\eta}G_1\), \(Y_\eta=\sqrt{S_\eta}G_2\), and \(U_\eta=X_\eta+Y_\eta\), with independent standard Gaussian \(G_1,G_2\). The first expert observes \(X_\eta\) and sends its conditional second-moment report \(m_\eta(X_\eta)=\mathbb E[Y_\eta^2\mid X_\eta]\) on its fixed natural scale. In transmission independent Gaussian noise \(\sigma_\eta Z\) is added. The second expert sends its conditional mean \(U_\eta/2\) exactly. Write \(R(\eta,\sigma_\eta)\) for the optimal squared-error risk from these two observations.

If \(\eta\downarrow0\) and \(\sigma_\eta/\eta^2\to c\in[0,\infty]\), then
\[
 R(\eta,\sigma_\eta)\longrightarrow \mathcal R(c).
\]
For \(0\le c<\infty\), \(\mathcal R(c)\) is the optimal risk for \(Y_0=G_2\) given \(U_0=G_1+G_2\) and \((G_1^2-1)/2+cZ\). At \(c=\infty\), \(\mathcal R(\infty)=1/2\). In particular \(\mathcal R(0)<\mathcal R(c)<1/2\) whenever \(0< c<\infty\).

## Proof

Bayes' formula for the two Gaussian variances gives
\[
 m_\eta(x)=1+\eta\tanh\left(\frac14\log\frac{1-\eta}{1+\eta}
                      +\frac{\eta x^2}{2(1-\eta^2)}\right).
\]
Thus \(r_\eta(x)=(m_\eta(x)-1)/\eta^2\) converges to \(r_0(x)=(x^2-1)/2\) locally uniformly. For \(0<\eta<1/2\), the inequality \(|\tanh a|\le |a|\) bounds \(|r_\eta(x)|\) by \(C(1+x^2)\).

For \(c\in(0,\infty)\) rescale and recenter the noisy report to \(r_\eta(X_\eta)+(\sigma_\eta/\eta^2)Z\), which generates the same information. The prior densities of \((X_\eta,Y_\eta)\) converge in total variation to the independent Gaussian pair. For each fixed \(x\) the Gaussian observation kernels with means \(r_\eta(x)\) and standard deviations \(\sigma_\eta/\eta^2\) converge in total variation to the Gaussian with mean \(r_0(x)\) and standard deviation \(c\). Integrating their total variation under the fixed limiting prior and using bounded convergence proves total variation for the joint laws including the report, hence for the law with \(U_\eta\) in place of \(X_\eta\). For \(c=\infty\), divide the centered report by \(\sigma_\eta\) and apply the same argument to kernels with unit standard deviations and pointwise vanishing means. The limiting report is independent and adds zero prediction information.

Convergence in these joint total variation claims implies convergence of squared-error Bayes risks. For a target clipped at level \(M\), one can restrict predictors to \([-M,M]\), and the losses are uniformly bounded by \(4M^2\), hence their infima are close. The square roots of the optimal risks of the original and clipped target differ by at most the norm of the clipping residual, by the triangle inequality and the distance-to-subspace characterization of prediction. The latter norm tends to zero uniformly over the priors because the Gaussian mixture variances stay in a compact subset of \((0,\infty)\).

For \(c=0\), write \(r=|G_1|\). Under the Gaussian law the exact predictor given \((U_0,r)\) is \(U_0-r\tanh(U_0r)\), since the signs have conditional odds \(e^{2U_0r}\). On the common construction \((G_1,G_2,Z,S_\eta)\), the pairs \((U_\eta,r_\eta(X_\eta)+(\sigma_\eta/\eta^2)Z)\) converge in probability to \((U_0,r_0(G_1))\). In the exact predictor replace \(r\) by \(\sqrt{\max(1+2z,0)}\) where \(z\) is the rescaled observation. This is continuous in both coordinates. Clip the resulting forecast at \(M\), apply bounded convergence and uniform target integrability to its risk, and then let \(M\) increase. This gives a limiting upper bound \(\mathcal R(0)\). For the lower bound, exact knowledge of \((U_\eta,|X_\eta|)\) dominates the noisy report because the added \(Z\) is independent. The law of \((Y_\eta,U_\eta,|X_\eta|)\) converges in total variation by deterministic pushforward under the original prior convergence. The same truncation argument gives a lower bound \(\mathcal R(0)\).

For finite \(c>0\), conditional on \(U_0=u\) the hidden \(G_1\) has mean \(u/2\) and variance \(1/2\). Therefore
\[
 \operatorname{Cov}\big(Y_0,r_0(G_1)+cZ\mid U_0=u\big)=-u/4.
\]
With \(u\ne0\) this rules out a constant posterior mean in the noisy observation. Orthogonal projection of the target gives strict improvement over \(\mathcal R(\infty)=1/2\). Strict loss relative to \(\mathcal R(0)\) follows from the same projection identity in the Markov chain from the full \((U_0,|G_1|)\) to its noisy report. For each \(u\ne0\), the full predictor \(u-r\tanh(ur)\) is a nonconstant continuous function of \(r>0\). The posterior distribution of \(r\) given \(u\) and any finite noisy report has a strictly positive density on that whole interval, by the Gaussian kernel. Consequently the conditional variance of the full predictor remains strictly positive. This proves the strict inequalities.

The scale threshold addresses additive noise in the displayed variance report. Alternate scores, amplification before transmission, and rate-constrained encodings define other experiments. The preceding noiseless construction provides the model and its discontinuity. Conditional scale effects and the additional-query framework are separately established. [Ding](https://doi.org/10.1080/00031305.2016.1164756) [Frongillo et al.](https://arxiv.org/abs/2512.05271)

# Computational reproduction

The accompanying package contains three finite diagnostic scripts. Run them from the package directory:

```sh
python3 code/verify_math.py --output results/diagnostics.json
python3 code/baseline_certificates.py --output results/baseline_certificates_rerun.json
python3 code/oracle_discontinuity.py > results/oracle_discontinuity_rerun.json
```

The first script checks exact rational covariance inequalities, the nonmonotone obstruction, Hermite constants and selected Gaussian quadratures. The latter two reproduce the retained projection, polynomial and scale-mixture calculations. The full statements are established by the written proofs; finite diagnostics do not prove their universal quantifiers. The baseline script uses Python's standard library; the other two use NumPy and SciPy as specified in the reproduction guide.
