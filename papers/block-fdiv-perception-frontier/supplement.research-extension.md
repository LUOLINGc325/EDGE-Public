---
title: "Block Perception Budgets for Exchangeable Sources"
subtitle: "Exact distortion laws, finite common randomness, and one-bit seed assistance"
date: "27 November 2026"
lang: en
---

## Abstract

We characterize lossy compression under a fixed, unnormalized block f-divergence constraint for every finite-alphabet mixture of iid sources, with an arbitrary Borel mixing measure. With unrestricted independent common and private randomness, the complete set of limiting distributions of the block average distortion is the pushforward of a measure on one-letter couplings: its input-marginal distribution is the source mixing measure, every coupling obeys the communication-rate constraint, and the f-divergence between the input and output mixing measures is at most the prescribed budget. The converse allows arbitrary dependent reconstructions. A finite-grid construction with uniform soft covering and two exact marginal repairs realizes every such law while satisfying the perception budget at every blocklength. For finitely many source components and a prescribed finite common-randomness rate, we prove a separate exact mean-distortion transport formula using a resource-preserving conditional information bound and likelihood-trimmed output cells. The result yields a strict reverse-KL improvement for a nonergodic binary mixture, although finite reverse-KL budgets yield no first-order improvement for a single iid source. Finally, with no common randomness, one deterministic source bit per block reduces the minimum uniform decoder-seed rate under forward KL and reverse power-divergence constraints from the known negative-order Rényi threshold to the support entropy. We give the exact construction and matching converse, and distinguish zero communication rate from absence of messages. Complete iid-budget, iid-output-restriction, finite-block, and expected-prefix-length results are retained with proofs.

**Keywords:** rate-distortion-perception; exchangeable sources; f-divergence; coordination; common randomness; Rényi resolvability.

## Introduction and contribution boundary

A perception constraint on an entire reconstruction block controls distributional behavior that a one-letter marginal constraint does not detect. The distinction becomes sharper for a nonergodic source: changing the probabilities of persistent source components can alter first-order distortion while preserving each component's local statistical form. The operational question is how a fixed block budget, a message-rate constraint, and the available randomness jointly restrict these changes.

The source in our principal result is $P_{\mu,n}=\int p^{\otimes n}\mu(dp)$, where $\mu$ is an arbitrary Borel probability measure on a finite-alphabet probability simplex. The encoder observes the source block, not the hidden parameter $p$. The reconstruction is unrestricted: it need not be iid, exchangeable, or a finite mixture. Common and private random seeds are independent of the source. Rates use fixed message-alphabet cardinality and natural logarithms. The perception quantity is $D_f(P_{\mu,n}\Vert Q_n)$ itself, without division by $n$.

The main contributions and their resource boundaries are as follows.

| Result | Exact scope | New mechanism |
|---|---|---|
| Theorem E1 | Arbitrary Borel mixture; unrestricted common/private randomness; entire limiting distortion law | The fixed block f budget becomes a divergence between mixing measures, jointly with an almost-sure per-coupling information bound |
| Theorem C1 | Finitely many distinct components; prescribed finite common-seed rate; optimal mean distortion | Likelihood trimming transfers both communication and common-randomness resources through nonvanishing conditional cells |
| Proposition E8 | Two binary components; reverse KL; zero rate and an explicit positive-rate interval | Reweighting persistent components strictly improves distortion although the corresponding iid budget is ineffective |
| Theorem S2 | An iid finite source; no common or encoder-private randomness; one source bit and a uniform decoder seed | A rare deterministic source event supplies support coverage without paying the known negative-order Rényi seed rate |

The fixed-output endpoints are established by Saldi, Linder and Yüksel [2,3]. We credit their two-information finite-common-randomness description and provide the bounded-loss finite-alphabet adaptation needed here. Cuff, Permuter and Cover [11] already characterize iid empirical coordination by one-letter couplings and relate distortion regions to coordination regions. Nonergodic source coding and component averaging are classical [12,13]. General-source rate-distortion-perception and resolvability formulations also precede this work [7,8,14]. These are ingredients and antecedents. Our principal claim concerns their exact compatibility with a nonzero, unnormalized whole-block f budget and the complete distribution of the resulting loss, including arbitrary correlated outputs.

The unassisted negative-order Rényi seed threshold is due to Yu and Tan [10, Theorem 9, equation (54)]; neither that threshold nor its entropy interpretation is claimed as new. The additional result compares their pure simulation resource with a different operation: a sender observes the actual source and transmits one deterministic bit. The code achieves forward KL and reverse max-divergence tending to zero with support-entropy seed rate. It does not assert the same one-bit result for all higher-order forward Rényi divergences. A separate logarithmic-message construction supplies uniform two-sided density control for all fixed generators.

Strong realism and finite-randomness endpoint work [4,5,15] remains relevant but uses different limits or resource scopes. In particular, vanishing total variation does not imply vanishing general f-divergence. The general-mixture construction repairs its final output law exactly before applying data processing. Likewise, normalized block criteria [9] are distinct from the fixed budget studied here. No inference of worldwide priority is made from a finite literature search.

### Reading guide and conventions

Part I gives the general exchangeable-source law and its consequences, with labels E1–E49. Part II gives the separate finite-common-randomness mean theorem, with labels C1–C3. Part III proves the uniform-seed assistance results, with labels S1–S14. Part IV gives complete iid and expected-prefix-length proofs, with labels I.1–I.43; its local section numbers and theorem numbers have the prefix IV and I, respectively. References are collected at the end. Each part specifies its resource model explicitly. Zero rate permits $\exp(o(n))$ messages. It never means exactly one possible message unless that condition is stated.

All alphabets are finite and all single-letter losses are bounded and nonnegative. The full-law theorem permits general continuous functions of the block average loss. Arbitrary stationary temporal dependence, continuous alphabets, unbounded losses, efficient implementation, and a complete simultaneous finite common/private seed region are outside the claims. At a distortion-law atom, weak convergence alone does not establish convergence of a bare excess-distortion probability; the stated excess-distortion optimum uses explicit threshold slack.

## Part I. Exchangeable sources and the full distortion-law region

### I.1. Model: the latent parameter is not an observation

Let \(\mathcal A\) have \(m\geq1\) elements and let
\(0\leq d(x,y)\leq d_{\max}\lt \infty\). Write \(\Delta\) for its probability
simplex, with its usual compact topology. Fix any Borel probability measure
\(\mu\) on \(\Delta\). The length-\(n\) source law is

\[
 P_{\mu,n}(x^n)=\int_\Delta p^{\otimes n}(x^n)\,\mu(dp).                 \tag{E1}
\]

Thus one parameter is drawn for the entire block, rather than independently at
each coordinate. Finite mixtures and continuous mixing measures are allowed;
there is no separation, positive-mass, density, or full-support assumption.
This is the usual mixture-of-iid class, equivalently the finite-alphabet
infinitely exchangeable class by the classical representation theorem. We use
the explicit representation (E1), so that representation theorem is not a
dependency of the proof.

The encoder observes only \(X^n\). It does not observe the parameter \(p\).
The code has independent unlimited common/private seeds and at most \(M_n\)
messages. Its distortion random variable is

\[
 Z_n=d_n(X^n,Y^n)=\frac1n\sum_{t=1}^n d(X_t,Y_t),
 \qquad \limsup_n n^{-1}\log M_n\leq R.                              \tag{E2}
\]

All logarithms are natural. A rate of zero permits \(\exp(o(n))\) messages;
it does not mean that the message alphabet has exactly one element.

Let \(f\) be convex and finite on \((0,\infty)\), with \(f(1)=0\), and use
the closed endpoint convention defined in Part IV. Subtracting a
supporting affine function permits the normalization \(f\geq0\). For Borel
probability measures \(\alpha,\beta\), write

\[
 D_f(\alpha\Vert\beta)
 =\int f\!\left(\frac{d\alpha_{\rm ac}}{d\beta}\right)d\beta
   + f_\infty\alpha_{\rm s}(\Delta),                                \tag{E3}
\]

where \(\alpha=\alpha_{\rm ac}+\alpha_{\rm s}\) is the Lebesgue
decomposition relative to \(\beta\). Endpoint products use the closed
perspective convention, including zero times infinity. The operational budget
is the fixed, unnormalized quantity

\[
 \limsup_n D_f(P_{\mu,n}\Vert\mathcal L(Y^n))\leq\delta,
 \qquad 0\leq\delta\lt \infty.                                        \tag{E4}
\]

Let \(\Pi\) be the simplex of distributions on \(\mathcal A^2\). For
\(\pi\in\Pi\), write \(p(\pi)=\pi_X\), \(q(\pi)=\pi_Y\),
\(c(\pi)=\sum_{x,y}d(x,y)\pi(x,y)\), and

\[
 K_R=\{\pi\in\Pi:I_\pi(X;Y)\leq R\}.                              \tag{E5}
\]

Mutual information is continuous on this finite simplex, including its
boundary, so \(K_R\) is compact. For a probability measure \(\Lambda\)
on \(K_R\), pushforward notation such as \(p_\#\Lambda\) means the
distribution of \(p(\pi)\) when \(\pi\sim\Lambda\).

### I.2. Main theorem: an exact region for the entire distortion distribution

#### Theorem E1. Full distortion-law region

A probability law \(\zeta\) on \([0,d_{\max}]\) is the weak limit of
\(\mathcal L(Z_n)\) for a code sequence satisfying (E2)--(E4) if and only if
there exists \(\Lambda\in\mathcal P(K_R)\) such that

\[
 \boxed{
 p_\#\Lambda=\mu,\qquad
 D_f(\mu\Vert q_\#\Lambda)\leq\delta,\qquad
 c_\#\Lambda=\zeta.}                                               \tag{E6}
\]

Every subsequential weak limit of an admissible sequence satisfies (E6).
Conversely, every feasible \(\Lambda\) has a realizing sequence whose output
law is exactly

\[
 Q_n=\int q^{\otimes n}\,\nu(dq),\qquad \nu=q_\#\Lambda,              \tag{E7}
\]

and whose block divergence is at most \(\delta\) for **every** \(n\).
The realizing rate is at most
\(R+2n^{-1/4}+O_m(\log n/n)\). Its distortion laws converge in
Wasserstein-1 distance, hence in particular weakly, to \(c_\#\Lambda\).

Neither the source parameter nor the reconstruction parameter is supplied as
side information. The construction below uses finite grid labels, posterior
sampling based on the observed source block, and lawful encoder/decoder
postprocessing. It is an existence theorem, not a computational-efficiency or
finite-randomness-rate claim.

The feasible set in (E6) is nonempty and compact. Nonemptiness follows by
drawing \(p\sim\mu\) and setting \(\pi=p\otimes p\). Compactness follows
from compactness of \(K_R\), continuity of both marginal maps, and weak lower
semicontinuity of \(f\)-divergence, proved below. Consequently all continuous
objectives on this region attain their minima.

The main new feature is that the divergence is paid on the **mixing measures**,
while each positive-probability local coupling obeys the same message-rate
bound. A single scalar retained mass describes the iid special case; an
arbitrary nonergodic mixture requires a distribution over couplings.

### I.3. Three proof ingredients

#### Lemma E2. Uniform finite-block postselection

For an iid input \(X^n\sim p^{\otimes n}\), any randomized code with at most
\(M\) messages, and any event \(E\) with probability \(a>0\), put
\(\bar\pi_E=n^{-1}\sum_t\mathcal L(X_t,Y_t\mid E)\). Then

\[
 D((\bar\pi_E)_X\Vert p)\leq\frac{\log(1/a)}n,
 \qquad
 I(\bar\pi_E)+D((\bar\pi_E)_X\Vert p)
 \leq\frac{\log M+\log(1/a)}n.                                    \tag{E8}
\]

The event may depend jointly on the source, output, message, and seeds. The
bounds are uniform over \(p\), including points on the boundary of \(\Delta\).

**Proof.** Pool the independent seeds into \(K\). Conditional on the seeds,
the encoder and decoder are deterministic; grouping seeds according to their
finite encoder/decoder tables makes \(K\) finite without changing the block
law. Let \(Q\) denote conditioning on \(E\). Its density relative to
\(p^{\otimes n}P_K\) is at most \(1/a\), and the relative-entropy chain
rule gives

\[
 D(Q_{X^n}\Vert p^{\otimes n})+I_Q(X^n;K)
       +D(Q_K\Vert P_K)\leq\log(1/a).                             \tag{E9}
\]

The deterministic decoder identity remains valid under conditioning, so
\(I_Q(X^n;Y^n)\leq I_Q(X^n;K)+\log M\). Cross entropy against
\(p^{\otimes n}\) is a sum of single-coordinate cross entropies, whereas
conditional entropy is subadditive and concave. Therefore

\[
 n\{I(\bar\pi_E)+D((\bar\pi_E)_X\Vert p)\}
 \leq D(Q_{X^n}\Vert p^{\otimes n})+I_Q(X^n;Y^n)
 \leq\log M+\log(1/a).
\]

The first bound follows separately by product-reference tensorization and
convexity of relative entropy. Symbols with \(p(x)=0\) have zero conditional
probability, so no infinite cross-entropy term has been discarded. This is
the iid postselection lemma in Part IV, restated here with the
uniformity used below. \(\square\)

#### Lemma E3. Weak lower semicontinuity of the measure divergence

On a compact metric space, if \(\alpha_n\Rightarrow\alpha\) and
\(\beta_n\Rightarrow\beta\), then

\[
 D_f(\alpha\Vert\beta)\leq\liminf_n D_f(\alpha_n\Vert\beta_n).        \tag{E10}
\]

**Proof.** We give the standard convex-duality argument to specify its
endpoint scope. If \(f\) is affine, the normalized divergence is zero and the
claim is immediate. Otherwise let \(f^*\) be its convex conjugate. The
closed-perspective definition (E3) has the variational representation

\[
 D_f(\alpha\Vert\beta)
 =\sup_g\left\{\int g\,d\alpha-\int f^*(g)\,d\beta\right\},         \tag{E11}
\]

where one may take bounded continuous \(g\) whose range lies in a compact
subinterval of the interior of the effective domain of \(f^*\), taking the
supremum over all such intervals. Fenchel's inequality proves the upper
bound for each \(g\). For the reverse bound, first use bounded measurable
truncations of a subgradient at the Radon--Nikodym density. Approaching the
upper endpoint of the conjugate domain supplies the singular term
\(f_\infty\alpha_{\rm s}\); truncations approaching its lower endpoint
supply \(f(0)\) on zero-density sets. Monotone truncation of the nonnegative
Fenchel error proves equality, including infinite values. For each fixed
compact subinterval, regularity of the finite measure \(\alpha+\beta\)
allows the bounded measurable test function to be approximated in measure
by continuous functions, clipped to that interval. Both the functions and
their conjugate values are bounded there; dominated convergence along an
almost-everywhere convergent subsequence preserves the two integrals. This
justifies the continuous version of (E11).

For every fixed continuous test function in (E11), both integrals are
continuous under weak convergence. A supremum of continuous functions is
lower semicontinuous, proving (E10). No total-variation continuity of KL or
of a general \(f\)-divergence is being asserted. \(\square\)

#### Lemma E4. A uniform exact-output coding endpoint

For every coupling \(\pi\in\Pi\), write \(p=\pi_X\), \(q=\pi_Y\), and
\(I=I(\pi)\). There is an unlimited-randomness code with

\[
 \log M_n\leq n(I+2n^{-1/4})+\log2,
 \quad \mathcal L(Y^n)=q^{\otimes n},
 \quad\|\mathcal L(X^n,Y^n)-\pi^{\otimes n}\|_{\rm TV}\leq2\tau_n,   \tag{E12}
\]

where the **same** error bound works for every \(\pi\):

\[
 \tau_n=\tfrac12e^{-n^{3/4}/2}+B_m n^{-1/2},
 \qquad B_m=4m^2/e^2.                                               \tag{E13}
\]

An error bound greater than one is simply harmless for the finitely many
small block lengths. The fixed-output endpoint is established prior work;
the uniform estimate here is included because the number of quantized
component branches grows with \(n\).

**Proof.** Generate a shared codebook of
\(M_n=\lceil e^{n(I+2\eta)}\rceil\) iid words from \(q^{\otimes n}\).
The ideal law chooses an index uniformly and sends its word through the
reverse channel \(\pi_{X|Y}^{\otimes n}\). If \(P_C^X\) is the ideal
source marginal conditional on the codebook, truncating likelihood ratios
at \(e^{n(I+\eta)}\), applying Cauchy--Schwarz to the truncated average,
and summing the discarded tail gives

\[
 \mathbb E_C\|P_C^X-p^{\otimes n}\|_{\rm TV}
 \leq\tfrac12 e^{-n\eta/2}
 +\Pr_{\pi^{\otimes n}}\{\imath(X^n;Y^n)>n(I+\eta)\}.              \tag{E14}
\]

For completeness, at a fixed source string the likelihood ratio \(L\)
has mean one. The second moment of \(L\mathbf1_{L\leq T}\) is at most
\(T\). The average of \(M_n\) such variables has mean absolute
deviation at most \(\sqrt{T/M_n}\). The discarded mass contributes twice
its expectation to the \(L^1\) bound and hence once to TV. This proves
(E14) with \(T=e^{n(I+\eta)}\).

Use the ideal posterior as the encoder on the actual source. Averaging over
the codebook, the ideal pair law is exactly \(\pi^{\otimes n}\); the actual
pair law is within the right side of (E14). A maximal-coupling decoder
postprocessing changes the output marginal to exactly \(q^{\otimes n}\),
with disagreement probability no larger than that same bound. The resulting
pair-law distance is at most twice the bound.

On the positive joint support, \(p(x),q(y)\geq\pi(x,y)\), and therefore

\[
 |\imath(x;y)|=\left|\log\frac{\pi(x,y)}{p(x)q(y)}\right|
 \leq-\log\pi(x,y).
\]

Since \(t\log^2t\leq4/e^2\) on \([0,1]\),
\(\operatorname{Var}_\pi\imath\leq\mathbb E\imath^2\leq B_m\).
Chebyshev with \(\eta=n^{-1/4}\) makes the tail in (E14) at most
\(B_m/\sqrt n\). This proves (E12)--(E13) uniformly, including zero
marginal probabilities. \(\square\)

### I.4. Converse for Theorem E1

Introduce the latent variable \(P\sim\mu\) only for analysis. Conditional
on \(P=p\), the actual input is iid with law \(p\), and all code seeds are
still independent of that input. The encoder need not know \(P\).

Let \(\widehat q_n\) be the empirical distribution of \(Y^n\). Partition
\(\Delta\) into Borel cells of diameter at most \(\epsilon_n=n^{-1/4}\)
in total variation. Partition \([0,d_{\max}]\) into intervals of length
at most \(d_{\max}\epsilon_n\). When \(d_{\max}=0\), use one interval.
The product partition has \(N_n\leq C_m(1+n)^{m+1}\) cells; this loose
polynomial bound is sufficient. Choose representatives \((q_j,z_j)\).
Let \(E_{n,j}\) be the event that \((\widehat q_n,Z_n)\) belongs to cell
\(j\), and, for \(\mu\)-almost every \(p\), define

\[
 a_{n,j}(p)=\Pr(E_{n,j}\mid P=p),\qquad
 \pi_{n,j}(p)=\frac1n\sum_t\mathcal L(X_t,Y_t\mid P=p,E_{n,j}).       \tag{E15}
\]

Terms of zero conditional probability are omitted. These are measurable
kernels: the input/output alphabets are finite at each \(n\), and the code
transition probabilities are fixed independently of \(p\). Equivalently,
regular conditional distributions on the compact standard Borel spaces
give the same kernels.

Define a probability measure \(L_n\) on
\(\Delta\times\Delta\times[0,d_{\max}]\times\Pi\) by placing mass
\(\mu(dp)a_{n,j}(p)\) at
\((p,q_j,z_j,\pi_{n,j}(p))\). Its first marginal is exactly \(\mu\).
Its second marginal has the same weak limits as the empirical-output law,
and its third marginal has the same weak limits as \(\mathcal L(Z_n)\).

Put \(\eta_n=n^{-1/4}\). Call a term bad if
\(a_{n,j}(p)\lt e^{-n\eta_n}\). The **total mass**, not merely the number,
of bad terms is bounded uniformly by

\[
 \int\sum_j a_{n,j}(p)\mathbf1_{a_{n,j}(p)\lt e^{-n\eta_n}}\,\mu(dp)
 \leq N_n e^{-n\eta_n}\longrightarrow0.                            \tag{E16}
\]

On all other terms, Lemma E2 gives

\[
 D((\pi_{n,j})_X\Vert p)\leq\eta_n,
 \quad I(\pi_{n,j})\leq n^{-1}\log M_n+\eta_n.                       \tag{E17}
\]

Pinsker's inequality makes the input marginal uniformly close to \(p\).
Every output empirical distribution in cell \(j\) is within
\(\epsilon_n\) of \(q_j\); averaging preserves that bound, so
\(\| (\pi_{n,j})_Y-q_j\|_{\rm TV}\leq\epsilon_n\). The defining
distortion interval similarly gives

\[
 |c(\pi_{n,j})-z_j|\leq d_{\max}\epsilon_n.                         \tag{E18}
\]

Take any subsequence along which \(\mathcal L(Z_n)\) converges, and then
a further weakly convergent subsequence of \(L_n\), using compactness.
Call its limit \(L\). Equations (E16)--(E18), continuity of mutual
information on \(\Pi\), and the rate bound show that \(L\) is supported
on

\[
 p=\pi_X,\qquad q=\pi_Y,\qquad z=c(\pi),\qquad I(\pi)\leq R.        \tag{E19}
\]

To justify the support statement explicitly, for every fixed positive
tolerance the good terms eventually lie inside that tolerance's closed
neighborhood of the set in (E19), and the bad terms have vanishing mass.
Intersecting over a sequence of tolerances proves the claim.

The empirical distribution of a source block drawn from (E1) has a law
\(\mu_n\) that converges weakly to \(\mu\). Indeed, conditional on
\(P=p\), each empirical frequency has expected absolute error at most
\(1/(2\sqrt n)\), uniformly in \(p\); integrating proves the claim.
Let \(\nu_n\) be the empirical-output law. Its limit along the selected
subsequence is the \(q\)-marginal \(\nu\) of \(L\). Data processing
under the empirical-distribution map and Lemma E3 give

\[
 D_f(\mu\Vert\nu)
 \leq\liminf_n D_f(\mu_n\Vert\nu_n)
 \leq\limsup_n D_f(P_{\mu,n}\Vert\mathcal L(Y^n))\leq\delta.         \tag{E20}
\]

Push \(L\) forward by its \(\pi\)-coordinate to obtain \(\Lambda\).
Its properties (E19)--(E20) are precisely (E6). The proof covers every
subsequential distortion law and does not assume exchangeability or iid
structure of the reconstruction. \(\square\)

### I.5. Achievability for every feasible coupling measure

Fix a feasible \(\Lambda\) and put \(\nu=q_\#\Lambda\). The case
\(d_{\max}=0\) is immediate; below assume \(d_{\max}>0\).

#### I.5.1 Quantization and local marginal correction

Choose a Borel map \(T_n:\Delta\to\Delta_n\), where \(\Delta_n\) is a
finite rational grid, such that

\[
 \|T_np-p\|_{\rm TV}\leq\rho_n=n^{-3},
 \qquad |\Delta_n|\leq(1+mn^3)^m.                                 \tag{E21}
\]

One construction rounds the first \(m-1\) coordinates down to multiples
of \(1/(mn^3)\) and gives the remaining mass to the last coordinate.
For each \(\pi\), set \(a=T_np(\pi)\) and \(b=T_nq(\pi)\).
Use a maximal-coupling transition from \(p(\pi)\) to \(a\), and another
from \(q(\pi)\) to \(b\); apply the two transitions independently
conditional on \((X,Y)\sim\pi\). Call the new pair law \(\widetilde\pi\).
Then

\[
 \widetilde\pi_X=a,\quad\widetilde\pi_Y=b,
 \quad I(\widetilde\pi)\leq I(\pi)\leq R,
 \quad |c(\widetilde\pi)-c(\pi)|\leq2d_{\max}\rho_n.                \tag{E22}
\]

The information bound is exact data processing under separate local
channels; it is not an appeal to approximate continuity of mutual
information. The coupling kernels can be chosen Borel: place the minimum
of the two marginal masses on the diagonal, couple residual masses by
their normalized product, and specify arbitrary rows only on null input
symbols.

Partition the original cost \(c(\pi)\) into \(n^3\) intervals of width
\(b_n=d_{\max}n^{-3}\), with the final interval closed at its upper
endpoint. Group the original measure \(\Lambda\) by the finite labels
\(s=(a,b,k)\), where \(k\) is this cost interval. Let \(\gamma_s\) be
the mass of the group. On every positive-mass group average the corrected
couplings to obtain \(\bar\pi_s\). Their marginals are the same \(a,b\),
so convexity of relative entropy against the **fixed** product \(a\otimes b\)
gives

\[
 I(\bar\pi_s)\leq\mathbb E[I(\widetilde\pi)\mid s]\leq R.           \tag{E23}
\]

Moreover, for every original \(\pi\) in group \(s\),

\[
 |c(\bar\pi_s)-c(\pi)|\leq b_n+2d_{\max}\rho_n.                   \tag{E24}
\]

The additional cost label is essential for realizing an entire distortion
law. Averaging all couplings having the same two marginal grid labels
would preserve their mean cost but could destroy the intended mixture
of different distortion levels.

#### I.5.2 A finite-grid code that does not observe the latent parameter

Let
\(w_a=\sum_{s:s_1=a}\gamma_s\) and
\(v_b=\sum_{s:s_2=b}\gamma_s\). These are exactly the grid pushforwards
\(T_{n\#}\mu\) and \(T_{n\#}\nu\). Put

\[
 P_n^{\rm grid}=\sum_a w_a a^{\otimes n},\qquad
 Q_n^{\rm grid}=\sum_b v_b b^{\otimes n}.                           \tag{E25}
\]

For an input \(\widetilde X^n\sim P_n^{\rm grid}\), the encoder samples
the grid label \(A\) from the posterior

\[
 \Pr(A=a\mid\widetilde X^n=x^n)
 =\frac{w_a a^{\otimes n}(x^n)}{P_n^{\rm grid}(x^n)}.                \tag{E26}
\]

On a null input use any distribution. Formula (E26) guarantees the exact
joint law \(\Pr(A=a,\widetilde X^n=x^n)=w_a a^{\otimes n}(x^n)\).
After sampling \(A=a\), sample \((b,k)\) with probabilities
\(\gamma_{a,b,k}/w_a\), independently of the input conditional on \(A\).
Consequently, conditional on the complete label \(s\), the source block
has exactly the iid law \(a^{\otimes n}\).

Apply Lemma E4 to \(\bar\pi_s\). All branch codebooks may be generated
as part of the independent common seed. Transmit the finite label \(s\)
and the branch index. The decoder then knows which endpoint code to use.
The number of possible labels is at most

\[
 S_n\leq |\Delta_n|^2n^3,\qquad \log S_n=O_m(\log n).               \tag{E27}
\]

This code has output law exactly \(Q_n^{\rm grid}\), rate at most
\(R+2n^{-1/4}+(\log2+\log S_n)/n\), and, conditional on label \(s\),
a pair law within \(2\tau_n\) of \(\bar\pi_s^{\otimes n}\).
No union bound over exponentially many codewords or polynomially many
labels is needed: the uniform endpoint error is averaged with the weights
\(\gamma_s\).

Under the iid pair law, boundedness gives

\[
 \mathbb E\left|d_n-c(\bar\pi_s)\right|
 \leq \frac{d_{\max}}{2\sqrt n}.                                   \tag{E28}
\]

The corresponding conditional distortion law of the actual branch is
therefore within
\(d_{\max}/(2\sqrt n)+2d_{\max}\tau_n\) in Wasserstein-1 distance of
the point mass at \(c(\bar\pi_s)\).

#### I.5.3 Repairing both block marginals exactly

The product coupling inequality and (E21) give

\[
 \|P_{\mu,n}-P_n^{\rm grid}\|_{\rm TV}\leq n\rho_n,
 \qquad
 \|Q_{\nu,n}-Q_n^{\rm grid}\|_{\rm TV}\leq n\rho_n,                 \tag{E29}
\]

where \(Q_{\nu,n}=\int q^{\otimes n}\nu(dq)\).
Before running the grid code, the encoder uses a maximal-coupling kernel
to turn its **observed** source \(X^n\sim P_{\mu,n}\) into
\(\widetilde X^n\sim P_n^{\rm grid}\). They disagree with probability
at most \(n\rho_n\). After the grid decoder, an independent private
maximal-coupling kernel turns its reconstruction into a variable with
law exactly \(Q_{\nu,n}\), again with disagreement probability at most
\(n\rho_n\). These operations add no messages and change distortion
laws in Wasserstein-1 distance by at most \(2d_{\max}n\rho_n\).

Combining (E24), (E28), and (E29) proves the explicit bound

\[
 W_1\bigl(\mathcal L(Z_n),c_\#\Lambda\bigr)
 \leq b_n+2d_{\max}\rho_n+2d_{\max}n\rho_n
       +\frac{d_{\max}}{2\sqrt n}+2d_{\max}\tau_n
 \longrightarrow0.                                                \tag{E30}
\]

Finally the same stochastic kernel \(q\mapsto q^{\otimes n}\) sends
\(\mu\) to \(P_{\mu,n}\) and \(\nu\) to the **exact final** output
law. Thus data processing gives, for each \(n\),

\[
 D_f(P_{\mu,n}\Vert Q_{\nu,n})\leq D_f(\mu\Vert\nu)\leq\delta.      \tag{E31}
\]

This proves achievability without using any false continuity assertion for
\(f\)-divergences. All auxiliary random variables are produced using seeds
drawn independently of the actual source. In particular, posterior sampling
in (E26) is a valid stochastic encoder operation, not an oracle providing
the unobserved parameter. \(\square\)

### I.6. Consequences: loss functionals and nonergodic transport

#### Corollary E5. Every continuous loss functional

For every continuous \(\Phi:[0,d_{\max}]\to\mathbb R\), the optimal
value of \(\inf\limsup_n\mathbb E\Phi(Z_n)\), under (E2)--(E4), is

\[
 \min_{\substack{\Lambda\in\mathcal P(K_R)\colon p_\#\Lambda=\mu\\
                   D_f(\mu\Vert q_\#\Lambda)\leq\delta}}
       \int\Phi(c(\pi))\,\Lambda(d\pi).                            \tag{E32}
\]

The converse follows by selecting a weakly convergent subsequence of
distortion laws and applying Theorem E1. The construction realizes an
optimizer and its convergence is strong enough for every continuous
\(\Phi\) on this compact interval. This statement does not require
\(\Phi\) to be convex or monotone.

For the mean, define the ordinary fixed-marginal endpoint

\[
 C_R(p,q)=\min\{\mathbb E_\pi d:\pi_X=p,\pi_Y=q,I(\pi)\leq R\}.     \tag{E33}
\]

Then (E32) has the equivalent optimal-transport form

\[
 \boxed{\min_{\substack{\gamma\in\mathcal P(\Delta^2):\gamma_1=\mu\\
             D_f(\mu\Vert\gamma_2)\leq\delta}}
               \int C_R(p,q)\,\gamma(dp,dq).}                      \tag{E34}
\]

For clarity about measurability, the endpoint value is in fact uniformly
Lipschitz in its two marginals:

\[
 |C_R(p,q)-C_R(p',q')|
 \leq d_{\max}\bigl(\|p-p'\|_{\rm TV}+\|q-q'\|_{\rm TV}\bigr).
                                                                    \tag{E33a}
\]

To prove this, take an optimizer at \((p,q)\) and pass its two coordinates
through separate maximal-coupling channels to the two new marginals.
Mutual information can only decrease, and cost changes by at most the
right side. Reverse the roles of the marginal pairs for the other
inequality. The endpoint feasible fibers are nonempty compact subsets
of the finite coupling simplex, their graph is closed, and (E33a) makes
the minimizing correspondence have a closed graph and compact values.
It therefore has a Borel selector by the standard compact-valued
measurable-selection theorem. Selecting such a coupling for each
\((p,q)\) lifts \(\gamma\) to a feasible \(\Lambda\).
Alternatively (E32) is a complete formulation which avoids any use of a
selector. No information-theoretic assertion depends on choosing a
computable selector.

#### Corollary E6. Finite mixtures give an explicit finite convex program

Suppose \(\mu=\sum_{i=1}^k w_i\delta_{p_i}\), with all \(w_i>0\) and
pairwise distinct \(p_i\). Define

\[
 C_{ij}=C_R(p_i,p_j),\qquad
 C_{i0}=\min_{\pi_X=p_i,\ I(\pi)\leq R}\mathbb E_\pi d.              \tag{E35}
\]

For nonnegative entries \(\gamma_{ij}\), \(1\leq i\leq k\),
\(0\leq j\leq k\), impose row sums \(\sum_j\gamma_{ij}=w_i\) and
write \(v_j=\sum_i\gamma_{ij}\). The exact optimum mean distortion is

\[
 \boxed{
 \min_\gamma\left\{\sum_{i=1}^k\sum_{j=0}^k\gamma_{ij}C_{ij}:
  D_f((w_1,\ldots,w_k,0)\Vert(v_1,\ldots,v_k,v_0))\leq\delta
 \right\}.}                                                       \tag{E36}
\]

Its feasible set is a nonempty compact convex set and its objective is
linear. For any nondecreasing continuous \(\Phi\), the exact optimum
of \(\mathbb E\Phi(Z_n)\) is the same program with coefficient
\(\Phi(C_{ij})\). General nonmonotone losses remain governed by (E32),
not by this minimal-cost table.

**Proof.** In any feasible coupling measure, group its output parameter
according to the atoms \(p_j\), using column zero for all other parameters.
Since the source mixing measure is supported exactly on these atoms, its
measure divergence equals the categorical divergence in (E36). The cost
on each named atom is at least \(C_{ij}\); the cost on the remaining
output parameters is at least \(C_{i0}\). This gives the lower bound.

For the upper bound choose minimizing one-letter couplings for every
positive entry. In column zero choose an ordinary endpoint optimizer,
with whatever output marginal it has. A categorical channel maps named
column \(j\) to \(p_j\), and maps column zero to the mixture of those
ordinary output parameters with weights \(\gamma_{i0}/v_0\). Its first
input law is \((w,0)\), so its image is exactly \(\mu\); its second image
is the chosen output mixing measure. Data processing bounds the latter
divergence by the categorical budget. Theorem E1 realizes these couplings
with the claimed costs and concentrated branch distortions.

An ordinary optimizer's marginal might itself equal a named component.
Then some of the bookkeeping column-zero mass merges into that component,
making the actual divergence only smaller. Thus column zero need not be
literally disjoint output support in the achieving construction; no
unjustified disjointness assumption is present. \(\square\)

#### Corollary E7. A universal stochastically minimal law in the iid case

For \(\mu=\delta_p\), use the iid functions \(D_0(R)\),
\(D_p(R)\), and \(q=q_f(\delta)\). Every subsequential distortion law
of every admissible code stochastically dominates

\[
 Z_*\sim(1-q)\delta_{D_0(R)}+q\delta_{D_p(R)}.                       \tag{E37}
\]

One code sequence attains this same law, and hence minimizes **all**
nondecreasing continuous loss functions simultaneously. The mean law in
the iid treatment in Part IV is its linear-loss specialization.

Indeed the output mixing measure must put at least \(q\) mass at \(p\),
since \(D_f(\delta_p\Vert\nu)=G_f(\nu\{p\})\). Each coupling on that
mass has cost at least \(D_p(R)\), and every other coupling has cost at
least \(D_0(R)\). The same-rate two-branch endpoint construction attains
(E37). In particular, for \(\lambda>0\), the exact exponential loss is

\[
 (1-q)e^{\lambda D_0(R)}+qe^{\lambda D_p(R)}.                         \tag{E38}
\]

Under the convention that upper-tail CVaR averages the worst fraction
\(\alpha\in(0,1]\), its exact optimum is

\[
 D_0(R)+\min\{1,q/\alpha\}\,[D_p(R)-D_0(R)].                        \tag{E39}
\]

This follows from stochastic dominance; Wasserstein-1 convergence in
(E30) also gives convergence of CVaR for fixed \(\alpha\).

An operational excess-distortion quantity with explicit boundary closure is

\[
 \inf_{\text{admissible codes}}
   \lim_{\varepsilon\downarrow0}\limsup_n
      \Pr\{Z_n>D+\varepsilon\}.
\]

For the iid source its exact value is

\[
 \begin{cases}
 1,&D\lt D_0(R),\\
 q,&D_0(R)\leq D\lt D_p(R),\\
 0,&D\geq D_p(R).
 \end{cases}                                                       \tag{E40}
\]

If the two endpoint distortions coincide, the middle interval is empty.
The slack in the definition is essential at equality thresholds; a
central-limit fluctuation at exactly its mean is not silently replaced
by a vanishing excess probability. The lower bound follows by applying
the postselection argument to joint low-distortion and output-type
events. Equivalently, every weak limit has at least \(q\) mass at or
above \(D_p(R)\) and no mass below \(D_0(R)\). Taking any slack smaller
than the positive gap to the applicable endpoint gives the bound;
(E37) attains it.

### I.7. Finite reverse KL has an effect that is impossible in the iid theorem

#### Proposition E8. Exact two-component example and a positive-rate interval

Take Hamming distortion on \(\{0,1\}\), put

\[
 p_1=\operatorname{Bernoulli}(1/8),\quad
 p_2=\operatorname{Bernoulli}(3/8),\quad
 P_n=\tfrac12p_1^{\otimes n}+\tfrac12p_2^{\otimes n},                \tag{E41}
\]

and use the reverse-KL perception constraint
\(\limsup_n D_{\rm KL}(Q_n\Vert P_n)\leq\delta\).
Define

\[
 h(t)=(\tfrac12+t)\log(1+2t)+(\tfrac12-t)\log(1-2t),
 \quad 0\leq t\leq\tfrac12,                                       \tag{E42}
\]

with \(0\log0=0\), and let \(t_\delta\) be the largest \(t\) satisfying
\(h(t)\leq\delta\). Thus \(t_\delta=h^{-1}(\delta)\) when
\(0\leq\delta\lt \log2\), and \(t_\delta=1/2\) when
\(\delta\geq\log2\). The exact rate-zero distortion is

\[
 \boxed{\mathsf D_{\rm rKL}(0,\delta)=\frac{11}{32}-\frac{t_\delta}{16}.}
                                                                         \tag{E43}
\]

In particular every positive finite budget strictly improves on the
perfect-realism value \(11/32\). For

\[
 \delta_* =\tfrac34\log(3/2)+\tfrac14\log(1/2),
\]

the value is \(21/64\), an exact improvement of \(1/64\).
For \(\delta\geq\log2\), the value is \(5/16\). As
\(\delta\downarrow0\), the improvement is
\(\sqrt\delta/(16\sqrt2)+O(\delta^{3/2})\).

For every \(\delta>0\), strict improvement also holds on the explicit
positive-rate interval

\[
 0\leq R\lt t_\delta^2/128.                                           \tag{E44}
\]

The strict comparison remains valid with any prescribed nonnegative
common-randomness rate, provided private encoder/decoder randomness is
unrestricted. This last assertion is a comparison bound, not a finite-
common-randomness full-region theorem.

**Proof at zero rate.** Reverse KL has \(f_0=\infty\); hence in (E36)
every finite budget forces \(v_0=0\). At rate zero all couplings in
(E35) are independent. Their cost matrix is

\[
 (C_{ij})_{i,j=1}^2
 =\frac1{32}\begin{pmatrix}7&13\\13&15\end{pmatrix}.                \tag{E45}
\]

Write \(v=v_1\), so \(v_2=1-v\). The optimal two-by-two transport
cost with row masses \((1/2,1/2)\) is

\[
 L(v)=\begin{cases}
 7/16-3v/16,&0\leq v\leq1/2,\\
 3/8-v/16,&1/2\leq v\leq1.
 \end{cases}                                                       \tag{E46}
\]

To check this directly, the cost coefficient of increasing the diagonal
mass while preserving both marginals is
\((7+15-13-13)/32=-1/8\); maximize feasible diagonal mass. The result
is (E46), which is strictly decreasing in \(v\). The budget is
\(D_{\rm KL}((v,1-v)\Vert(1/2,1/2))\leq\delta\); its largest
feasible \(v\) is \(1/2+t_\delta\). Substitution proves (E43).
The expansion follows from \(h(t)=2t^2+O(t^4)\).

There is also an exact finite-block implementation using **one transmitted
bit and no common randomness**. Given \(X^n\), posterior-sample
\(I\in\{1,2\}\) from its mixture posterior. If \(I=1\), set \(J=1\).
If \(I=2\), set \(J=1\) with probability \(2t\) and \(J=2\)
otherwise. Send \(J\), and use private decoder randomness to generate
\(Y^n\sim p_J^{\otimes n}\). The resulting output is exactly

\[
 Q_n=(\tfrac12+t)p_1^{\otimes n}+(\tfrac12-t)p_2^{\otimes n},        \tag{E47}
\]

its expected distortion is exactly \(11/32-t/16\) for every \(n\),
and categorical data processing gives
\(D_{\rm KL}(Q_n\Vert P_n)\leq h(t)\) for every \(n\).
The encoder has not been given the mixture label.

**Proof of (E44).** For any \(\pi\in K_R\), Pinsker and the unit range
of Hamming loss imply

\[
 c(\pi)\geq c(\pi_X\otimes\pi_Y)-\sqrt{R/2}.                       \tag{E48}
\]

At perfect realism the output mixing law must equal \(\mu\). Minimizing
the independent-coupling term in (E48) is exactly (E46) at \(v=1/2\).
Theorem E1 therefore implies

\[
 \mathsf D_{\rm rKL}(R,0)\geq11/32-\sqrt{R/2}.                     \tag{E49}
\]

The one-bit scheme (E47) is also admissible at every nonnegative
asymptotic rate, so
\(\mathsf D_{\rm rKL}(R,\delta)\leq11/32-t_\delta/16\).
The upper bound is strictly below (E49) when (E44) holds. Restricting
common randomness cannot weaken the lower bound, and the achieving
one-bit scheme uses none. This proves the final assertion. \(\square\)

For a single iid component, every finite reverse-KL budget gave the
perfect-realism first-order distortion in the iid treatment in Part IV. The
new improvement in (E43) comes from changing nonergodic component weights;
it is not a violation of that iid result, not an escape to a source-atypical
component, and not a normalized-KL phenomenon.


## Part II. Finite common randomness and component transport

### II.1. A resource-preserving postselection lemma

Fix finite alphabets, a block source $X^n\sim p^{\otimes n}$ and a source-independent common seed $J$ with at most $l$ values. The encoder may be stochastic, its message $M$ has at most $m$ values, and the stochastic decoder gives the Markov chain

$$X^n-(M,J)-Y^n.$$

Let $E$ be an event determined by $Y^n$, with $a=\Pr(E)>0$. All quantities in this paragraph are under $Q=P(\cdot\mid E)$. Let $T$ be independent uniform on $[n]$, put $(X,Y)=(X_T,Y_T)$ and $V=(M,J,Y^{T-1},T)$. Then $X-V-Y$ and

$$n\{I_Q(X;V)+D(Q_X\Vert p)\}\le \log m+\log(1/a). \qquad (C1)$$

Also, with $\bar q_Y=Q_{Y_T}$,

$$n I_Q(Y;V)\le \log m+\log l+nH(\bar q_Y)-H_Q(Y^n). \qquad (C2)$$

**Proof.** Conditioning on an output event preserves the block Markov chain, since its indicator multiplies only the decoder factor. Consequently $X_t$ is independent of $Y^{t-1}$ conditional on $(M,J)$ under $Q$. Since the conditional density of $(X^n,J)$ relative to $p^{\otimes n}P_J$ is at most $1/a$,

$$D(Q_{X^n}\Vert p^{\otimes n})+I_Q(X^n;J)+D(Q_J\Vert P_J)\le\log(1/a).$$

Writing $A=(M,J)$, conditional entropy subadditivity gives

$$\begin{aligned}
n I_Q(X;V)&=nH(Q_X)-\sum_t H_Q(X_t\mid A)\\
&\le nH(Q_X)-H_Q(X^n\mid A)\\
&=D(Q_{X^n}\Vert p^{\otimes n})-nD(Q_X\Vert p)+I_Q(X^n;A)\\
&\le\log(1/a)+\log m-nD(Q_X\Vert p).
\end{aligned}$$

This proves (C1), without assuming that the selected source coordinates remain iid or that $J$ remains independent. The chain rule gives

$$nI_Q(Y;V)=nH(\bar q_Y)-H_Q(Y^n\mid A)
\le nH(\bar q_Y)-H_Q(Y^n)+\log(ml),$$

proving (C2). Zero source probabilities are removed from its support before evaluating logarithms. $\square$

The nonnegative entropy defect in (C2) includes both total correlation and the information carried by the coordinate index. An output type constraint by itself does not make it small. This is the reason a second, likelihood-based trimming condition is needed below.

### II.2. Likelihood-trimmed typical cells

Let $p_1,\ldots,p_k$ be distinct distributions on a finite alphabet $\mathcal A$, and let $w_i>0$ sum to one. The source law is

$$P_n=\sum_{i=1}^k w_i p_i^{\otimes n}.$$

For an arbitrary code output law $Q_n$, choose $\epsilon_n=n^{-1/4}$ and, for all sufficiently large $n$, disjoint sets

$$E_{j,n}=\{y\in\operatorname{supp}(p_j)^n:\|\widehat p_y-p_j\|_1\le\epsilon_n, Q_n(y)\le e^{n\epsilon_n}p_j^{\otimes n}(y)\}.$$

The finite collection of different marginals has a strictly positive minimum separation, so their type neighborhoods are disjoint eventually. Moreover

$$p_j^{\otimes n}\{Q_n>e^{n\epsilon_n}p_j^{\otimes n}\}\le e^{-n\epsilon_n},$$

by summing $p_j^{\otimes n}\lt e^{-n\epsilon_n}Q_n$ over that event. The law of large numbers gives $P_n(E_{j,n})\to w_j$. Put $E_{0,n}$ equal to the complement, so $P_n(E_{0,n})\to0$.

Introduce the latent source label $I$ by $\Pr(I=i)=w_i$ and $X^n\mid I=i\sim p_i^{\otimes n}$; the encoder need not observe it. Suppose along a subsequence

$$\gamma_{ij,n}=\Pr(I=i,Y^n\in E_{j,n})\longrightarrow\gamma_{ij}>0.$$

Conditional on this event, the output density is at most

$$\frac{e^{n\epsilon_n}p_j^{\otimes n}(y)}{\gamma_{ij,n}},$$

because the numerator of the joint subprobability is bounded by $Q_n(y)$. With $L_j=\max_{x:p_j(x)>0}|\log p_j(x)|$, every word in $E_{j,n}$ has cross entropy at least $n(H(p_j)-L_j\epsilon_n)$. Hence

$$H(Y^n\mid I=i,E_{j,n})\ge n\{H(p_j)-(L_j+1)\epsilon_n\}+\log\gamma_{ij,n}.$$

The conditional average output marginal is within $\epsilon_n$ of $p_j$. Entropy continuity therefore makes the defect in (C2) equal to $o(n)$. Apply (C1) conditionally on $I=i$, where the reference source remains $p_i^{\otimes n}$ and the seed is initially independent. The event probability is $\gamma_{ij,n}/w_i$, which is bounded away from zero. Every limit of the resulting one-letter Markov auxiliaries satisfies

$$X\sim p_i,\quad Y\sim p_j,\quad X-V-Y,\quad I(X;V)\le R,\quad I(Y;V)\le R+C,$$

whenever $\limsup n^{-1}\log m_n\le R$ and $\limsup n^{-1}\log l_n\le C$.

**Compactness detail.** A product-mixture representation $P_{XY}=\sum_v\lambda_v a_v\otimes b_v$ can be reduced to at most $|\mathcal A|^2+2$ components while preserving $P_{XY}$ and the two conditional entropies. Apply ordinary Caratheodory to the $|\mathcal A|^2-1$ independent entries of $a\otimes b$ and the two continuous coordinates $H(a),H(b)$. The finite simplex of reduced distributions is compact, and the Markov condition is closed. This justifies taking limits of growing block auxiliaries.

### II.3. The prescribed-output endpoint for bounded finite-alphabet loss

Define the **established prescribed-output endpoint**

$$D_{ij}(R,C)=\min\{\mathbb E d(X,Y):X\sim p_i,Y\sim p_j,X-V-Y,I(X;V)\le R,I(Y;V)\le R+C\}.$$

The auxiliary may be bounded as above. The two resource inequalities and prescribed-output endpoint are established by Saldi, Linder and Yuksel, IEEE TIT 61(9), 2015, Theorem 1, DOI 10.1109/TIT.2015.2450721. Their stated distortion assumption is a power of a metric. We give the finite-alphabet achievability argument below to justify the use of an arbitrary bounded nonnegative $d$ here; a direct citation alone would not establish this scope. Private randomization at both terminals remains unrestricted. This is an adaptation of the established endpoint, not a new endpoint claimed as an independent contribution. Let $D_{i0}(R)$ be the ordinary Shannon distortion-rate function for input $p_i$ and cost $d$.

**Bounded-loss endpoint proof.** Fix one feasible product-mixture law $p_{XVY}=p_Vp_{X|V}p_{Y|V}$ with $I(X;V)\le R$ and $I(Y;V)\le R+C$. Put $\eta_n=n^{-1/4}$, $m_n=\lceil e^{n(R+2\eta_n)}\rceil$, and $l_n=\lceil e^{nC}\rceil$. Generate an array $\mathcal C=(v^n(m,s))$ of $m_nl_n$ independent $p_V^{\otimes n}$ words. Conditional on this array, the ideal law chooses $(M,J)$ uniformly and independently, then generates $X^n$ and $Y^n$ independently from the two product channels indexed by $v^n(M,J)$.

Let $P_{\mathcal C,s}^X$ be the ideal source marginal given $J=s$, let $P_{\mathcal C}^Y$ be its unconditional output marginal, and set

$$A(\mathcal C)=\frac1{l_n}\sum_s\|P_{\mathcal C,s}^X-p_i^{\otimes n}\|_{\rm TV},\qquad B(\mathcal C)=\|P_{\mathcal C}^Y-p_j^{\otimes n}\|_{\rm TV}.$$

Applying the likelihood-truncation soft-covering bound of Lemma E4 to each input column gives $\mathbb E A(\mathcal C)\to0$, since $\log m_n/n\ge I(X;V)+2\eta_n$. Applying it to the entire output array gives $\mathbb E B(\mathcal C)\to0$, since $\log(m_nl_n)/n\ge I(Y;V)+2\eta_n$. These estimates are also valid at $R=0$ or $C=0$. In the latter case $l_n=1$ exactly. On each finite joint support the information density has finite variance; the Chebyshev remainder is $O(n^{-1/2})$ for this choice of $\eta_n$.

Write $g(v)=\sum_{x,y}p_{X|V}(x|v)p_{Y|V}(y|v)d(x,y)\in[0,d_{\max}]$. The ideal expected block loss is

$$D(\mathcal C)=\frac1{nm_nl_n}\sum_{t,m,s}g(v_t(m,s)).$$

It has mean $c=\mathbb E d(X,Y)$ and variance at most $d_{\max}^2/(4nm_nl_n)$. Consequently the expectation of the nonnegative quantity $A+B+|D-c|$ tends to zero. There exists a deterministic array $\mathcal C_n$ with all three quantities tending to zero; if their expectation vanishes, they vanish almost surely, and otherwise choose an array with sum at most twice its expectation.

Use $J$ as an independent uniform $l_n$-point common seed. On the actual source $X^n\sim p_i^{\otimes n}$ the encoder samples $M$ from the ideal posterior given $(X^n,J)$, specifying arbitrary values on ideal-null inputs. The decoder draws from the product channel $p_{Y|V}^{\otimes n}$ indexed by $(M,J)$. The actual and ideal joint laws differ in TV by at most $A(\mathcal C_n)$, because they have the same conditional kernel given $(X^n,J)$ and their $(X^n,J)$ marginals differ by exactly this amount. Thus the actual output law is within $A+B$ of $p_j^{\otimes n}$, and its expected loss is within $d_{\max}A$ of $D(\mathcal C_n)$.

Finally apply a private decoder maximal-coupling kernel to give the output marginal exactly $p_j^{\otimes n}$. The change in bounded loss is at most $d_{\max}(A+B)$, so the total loss error relative to $c$ is at most

$$|D(\mathcal C_n)-c|+d_{\max}\{2A(\mathcal C_n)+B(\mathcal C_n)\}\longrightarrow0.$$

The message and common-seed rates are at most $R+o(1)$ and $C+o(1)$, respectively. This argument uses boundedness and finite alphabets, with no triangle inequality or symmetry assumption on $d$. Conversely, if the output is exactly $p_j^{\otimes n}$, apply (C1)--(C2) to the full event: the entropy defect in (C2) is zero, and compactness gives the stated two-information lower bound. This closes the bounded-loss endpoint used below. $\square$

### II.4. Exact transport frontier

**Theorem C1 (finite-common-randomness transport).** For a convex f generator with the closed-perspective convention in Part IV, the exact optimum for fixed nonnegative $R,C,\delta$ is

$$\min_{\substack{\gamma_{ij}\ge0\ (1\le i\le k,0\le j\le k)\\\sum_{j=0}^k\gamma_{ij}=w_i\\v_j=\sum_i\gamma_{ij}\\D_f((w_1,\ldots,w_k,0)\Vert(v_1,\ldots,v_k,v_0))\le\delta}}
\left[\sum_{i=1}^k\sum_{j=1}^k\gamma_{ij}D_{ij}(R,C)+\sum_{i=1}^k\gamma_{i0}D_{i0}(R)\right]. \qquad (C3)$$

All alphabets and component counts are fixed as $n\to\infty$. Rate constraints are limsups; $R=0$ permits a constant-size transmitted label. The decoder private randomness is unrestricted. The claim does not cover a finite decoder seed budget.

**Converse.** Apply data processing to the partition in Section II.2, then lower semicontinuity to its $(k+1)$-point divergence. This makes every limiting column vector $v$ feasible in (C3). A nonvanishing $(i,j)$ cell with $j\ge1$ has conditional distortion at least $D_{ij}(R,C)$ by Section II.2. For $j=0$ the iid postselection information inequality gives the ordinary endpoint $D_{i0}(R)$, with no output restriction. Cells with vanishing mass contribute vanishing distortion because $d$ is bounded. Decomposition by the finitely many cells proves the lower bound. The argument may start from a subsequence realizing the liminf, so it proves a liminf converse for every admissible sequence.

**Achievability.** Let $\gamma$ minimize (C3), which exists by compactness and lower semicontinuity. The encoder samples a latent label $\widetilde I$ from the exact posterior $w_i p_i^{\otimes n}(X^n)/P_n(X^n)$ using private randomness. Thus $(\widetilde I,X^n)$ has exactly the desired mixture joint law, although the physical component label was never observed. Given $\widetilde I=i$, independently choose $B=j$ with probability $\gamma_{ij}/w_i$ and transmit $(i,j)$ using a fixed number of additional symbols. On $j\ge1$ use the established exact-output endpoint code, and on $j=0$ use an ordinary rate-distortion code. For all prescribed-output branches $j\ge1$, the construction in Section II.3 uses the same cardinalities $m_n=\lceil e^{n(R+2n^{-1/4})}\rceil$ and $l_n=\lceil e^{nC}\rceil$. The ordinary branches $j=0$ use standard rate-distortion codes at rates $R+o(1)$ with no common seed. Pad the finitely many message alphabets to their maximum and reuse the one uniform $l_n$-point seed for the selected prescribed-output code; ordinary branches ignore it. The total message rate remains $R+o(1)$ and the common-seed rate remains $C+o(1)$. Seed cardinalities are not multiplied across branches, and no divisibility assumption is needed.

The complete output law is

$$Q_n=\sum_{j=1}^k v_j p_j^{\otimes n}+v_0 S_n$$

for some probability law $S_n$ (arbitrary when $v_0=0$). A channel that sends category $j$ to $p_j^{\otimes n}$ and category 0 to $S_n$ turns the categorical reference $(w,0)$ into $P_n$ and $(v,v_0)$ into $Q_n$. Therefore data processing guarantees the block f budget for every $n$. The distortion tends to the objective in (C3); the branch label costs $O(1)/n$ in rate. Small initial blocklengths can use the same exact-output endpoint code with larger finite alphabets, which does not affect the asymptotic rate. This proves the formula under both asymptotic and every-block perception conventions. $\square$

For $k=1$, (C3) reduces to

$$q_f(\delta)D_{11}(R,C)+(1-q_f(\delta))D_{10}(R),$$

because $D_{11}(R,C)\ge D_{10}(R)$. With unlimited common randomness it recovers the iid theorem in Part IV. For finite $C$, it supplies the additional communication/common-randomness frontier without relaxing the entire-block criterion or imposing iid output.


## Part III. One source bit and the cost of a uniform decoder seed

### III.1. Model and the known unassisted benchmark

Let $p$ have full support on an alphabet of size $k$. This means its effective source support; zero-probability symbols have been removed. Put $P_n=p^{\otimes n}$. A deterministic encoder sends $B_n=e_n(X^n)$ with at most $m_n$ values. The decoder uses a source-independent uniform seed on $L_n$ points and a deterministic function of $(B_n,U_n)$. There is no other randomness. The seed rate is $\limsup_n n^{-1}\log L_n$.

For fixed $\beta>1$, define

$$K_\beta(Q\Vert P)=\sum_yQ(y)^\beta P(y)^{1-\beta},\qquad
B_\beta(P,Q)=D_{\rm KL}(P\Vert Q)+\frac{K_\beta(Q\Vert P)-1}{\beta-1}.\tag{S1}$$

This is the f-divergence generated by
$f_\beta(t)=t\log t+(t^{1-\beta}-1)/(\beta-1)$. Its value and derivative at one vanish, it is convex, and both endpoints are infinite. The budget is $\limsup_n B_\beta(P_n,Q_n)\le\delta\lt \infty$. Achieving constructions below make it tend to zero. At $\delta=0$, this is an asymptotic condition, not exact equality of the two distributions for each finite block.

#### Proposition S1. The unassisted uniform-seed threshold

With $m_n=1$ at every blocklength, the minimum seed rate under any finite asymptotic $B_\beta$ budget is

$$J_\beta(p)=\frac1\beta\log\sum_a p(a)^{1-\beta}=H_{1-\beta}(p).\tag{S2}$$

This is the known negative-order Rényi benchmark [10], specialized to (S1). We include its short proof to make the comparison operationally explicit.

**Proof.** A deterministic image of a uniform $L_n$-point seed has every positive mass at least $1/L_n$. Finite forward KL forces all $k^n$ source words to have positive output mass. Hence

$$K_\beta(Q_n\Vert P_n)\ge L_n^{-\beta}\left(\sum_a p(a)^{1-\beta}\right)^n.\tag{S3}$$

A bounded budget implies $\log L_n\ge nJ_\beta(p)-O(1)$. Conversely put $K=k^n$ and choose $L>K$. Begin with integer counts $\lceil(L-K)P_n(y)\rceil$, whose sum is between $L-K$ and $L$. Increase at most $K$ distinct counts by one to make their sum exactly $L$. The resulting uniform-seed image obeys

$$\left(1-\frac KL\right)P_n(y)\le Q_n(y)
\le\left(1-\frac KL\right)P_n(y)+\frac2L.\tag{S4}$$

Consequently $D_{\rm KL}(P_n\Vert Q_n)\le-\log(1-K/L)$, and Minkowski's inequality in $L^\beta(P_n)$ gives

$$K_\beta(Q_n\Vert P_n)^{1/\beta}
\le1-K/L+(2/L)e^{nJ_\beta(p)}.\tag{S5}$$

Take $L_n=\lceil\exp(nJ_\beta(p)+n^{3/4})\rceil$. Jensen's inequality gives $J_\beta(p)\ge\log k$, so both required errors tend to zero. For a uniform source direct uniform simulation is exact. For a nonuniform source, strict convexity of $t^{1-\beta}$ gives $\sum_a p(a)^{1-\beta}>k^\beta$ and therefore $J_\beta(p)>\log k$. $\square$

### III.2. A sharp one-bit assistance theorem

#### Theorem S2. One deterministic source bit removes the negative-order penalty

For every finite source $p$ with support size $k\ge2$, there is a deterministic encoder with $m_n\le2$ and a decoder with a uniform seed of cardinality exactly $L_n=k^n$ such that

$$D_{\rm KL}(P_n\Vert Q_n)\longrightarrow0,\qquad
D_\infty(Q_n\Vert P_n)\longrightarrow0.\tag{S6}$$

The entropy of the transmitted bit tends to zero. The same code sequence makes $B_\beta(P_n,Q_n)\to0$ for every fixed $\beta>1$. Conversely every one-bit code with finite forward KL eventually satisfies $2L_n\ge k^n$. Thus the minimum first-order uniform-seed rate is exactly $\log k$, strictly less than (S2) for nonuniform $p$.

**Proof.** If $p$ is uniform, ignore the bit and simulate $P_n$ exactly. Otherwise choose $0\lt \eta\lt \log k-H(p)$ and define

$$T_n=\{y:-\log P_n(y)\le n(H(p)+\eta)\},\quad
u_n=P_n(T_n),\quad \tau_n=1-u_n.\tag{S7}$$

The bounded iid variables $-\log p(X_t)$ satisfy an exponential concentration bound, so $\tau_n\le e^{-cn}$ for some $c>0$. On $T_n$, $P_n(y)\ge e^{-n(H(p)+\eta)}$ and $|T_n|\le e^{n(H(p)+\eta)}$.

Balanced integer rounding with denominator $L_n=k^n$ gives a distribution $Q_n^0$ on $T_n$ whose distance from $P_n(\cdot\mid T_n)$ in every coordinate is at most $1/L_n$. Specifically take the integer parts of $L_nP_n(y)/u_n$ and add one to distinct entries until the sum is $L_n$. With $\alpha_n=e^{-n(\log k-H(p)-\eta)}$, this yields

$$ (1-\alpha_n)P_n(y)/u_n\le Q_n^0(y)
\le(1+\alpha_n)P_n(y)/u_n\quad(y\in T_n).\tag{S8}$$

Choose $a_*$ minimizing $p(a)$ and put $\epsilon_n=p(a_*)^n$. Send the deterministic bit $B_n=\mathbf1\{X^n=a_*^n\}$. On bit zero the decoder generates $Q_n^0$; on bit one it generates the uniform distribution on all $k^n$ words. Both maps use the same independent $k^n$-point seed. The actual output law is exactly

$$Q_n=(1-\epsilon_n)Q_n^0+\epsilon_n U_{\mathcal A^n}.\tag{S9}$$

This identity uses the true source probability of the rare event, without an extra biased coin. Every source word has probability at least $\epsilon_n$, so the fallback satisfies $\epsilon_n U(y)/P_n(y)\le k^{-n}$. By (S8), the global bound is

$$\frac{Q_n(y)}{P_n(y)}\le\frac{1+\alpha_n}{u_n}+k^{-n}=:b_n\longrightarrow1.\tag{S10}$$

It proves the reverse max-divergence claim. Also $1\le K_\beta(Q_n\Vert P_n)\le b_n^{\beta-1}\to1$ for every fixed $\beta>1$.

On $T_n$, (S8)–(S9) give $P_n/Q_n\le u_n/[(1-\epsilon_n)(1-\alpha_n)]$. On its complement, $Q_n(y)\ge\epsilon_n/k^n$, and therefore $\log(P_n(y)/Q_n(y))\le n(\log k-\log p(a_*))$. Splitting the forward KL sum proves

$$0\le D_{\rm KL}(P_n\Vert Q_n)
\le-\log[(1-\epsilon_n)(1-\alpha_n)]
+n(\log k-\log p(a_*))\tau_n\longrightarrow0.\tag{S11}$$

The typical-set contribution can be negative, which only strengthens this upper bound. The bit has entropy $h(\epsilon_n)\to0$. Every output is a function of at most $2L_n$ message-seed pairs, so finite forward KL requires $2L_n\ge k^n$. This proves the matching converse. Finitely many initial blocks can use arbitrary full-support maps; asymptotic constraints are unchanged. $\square$

The same support lower bound applies to randomized encoders. It also applies if part of the counted seed is shared with the encoder, provided all source-independent decoder-accessible randomness is included in the total cardinality $L_n$. Free uncounted common randomness is not permitted in this statement.

For fair-bit seeds, take $L_n=2^{\lceil n\log_2 k\rceil}$ for nonuniform $p$. Balanced fallback probabilities are between $1/(2k^n)$ and $2/k^n$, so factors of two replace the uniform fallback bounds; the proof and first-order seed rate are unchanged. For uniform $p$ and non-power-of-two $k$, $\lceil n\log_2k+\sqrt n\rceil$ fair bits make the relative rounding error vanish, also at rate $\log k$. When $k=1$, every claim reduces to a deterministic exact simulation.

#### Corollary S3. A generator-level completion principle

Normalize a fixed convex generator so that $f\ge0$ and $f(1)=0$. If

$$\text{for every }s>0\text{ there is }C_s\lt \infty
\text{ such that }f(t)\le C_st^{1+s}\quad(t\ge1),\tag{S12}$$

the same one-bit code satisfies $D_f(P_n\Vert Q_n)\to0$. No restriction is imposed on the singularity at zero.

**Proof.** On $T_n$, (S8)–(S10) give $P_n/Q_n\to1$ uniformly, so continuity of $f$ proves that contribution tends to zero. Globally $P_n/Q_n\ge1/b_n$, whereas on $T_n^c$ it is at most $e^{nC}$ with $C=\log k-\log p(a_*)$. For large $n$, continuity on a compact interval below one and (S12) above one give $Q_n f(P_n/Q_n)\le c_sP_n e^{nsC}$ on the complement. Its sum is at most $c_se^{-n(c-sC)}$. Choose $s\lt c/C$. The uniform-source branch is exact. $\square$

This includes forward KL plus every fixed reverse-power term. It excludes forward chi-square. The exponentially small tail can have an exponentially large forward likelihood ratio, so no claim of two-sided higher-order Rényi convergence follows from (S11).

### III.3. Type assistance for all fixed generators

#### Proposition S4. Logarithmic communication gives two-sided relative control

There is a deterministic encoder with at most $(n+1)^k$ messages and a uniform decoder seed of rate $\log k$ such that

$$\sup_{y\in\mathcal A^n}\left|\frac{Q_n(y)}{P_n(y)}-1\right|\longrightarrow0.\tag{S13}$$

The same code has $D_f(P_n\Vert Q_n)\to0$ for every fixed convex $f$ finite on $(0,\infty)$, regardless of its endpoint singularities.

**Proof.** Send the actual source type. Given type $t$, the source is uniform on a class of size $N_t$. Use $L_n=\lceil k^n e^{n^{3/4}}\rceil$ independent uniform seed points, divided among the type words with counts $\lfloor L_n/N_t\rfloor$ or $\lceil L_n/N_t\rceil$. For a word of type $t$, its true source type probability cancels from the output/source ratio, leaving

$$\frac{Q_n(y)}{P_n(y)}=\frac{N_t\,\mathrm{count}(y)}{L_n},\qquad
\left|\frac{Q_n(y)}{P_n(y)}-1\right|\le\frac{N_t}{L_n}\le\frac{k^n}{L_n}.\tag{S14}$$

This tends to zero uniformly. Continuity of $r\mapsto r f(1/r)$ near one proves the assertion by summing against $P_n$. The source supplies its exact type weights; no estimate of those weights is used. Rounding $L_n$ up to a power of two preserves all bounds. $\square$

The support count $m_nL_n\ge k^n$ is a matching first-order seed lower bound for any $\log m_n=o(n)$ when forward KL is finite. This is a uniform-seed probability-granularity statement. An independent seed with an arbitrary prescribed distribution can generate $P_n$ exactly on $k^n$ outcomes without assistance; allowing that different resource removes the negative-order penalty already at zero messages.

### III.4. Distortion and exact-budget limits

Theorem S2 changes the randomness requirement, not the zero-rate distortion. For every bounded loss its code satisfies $\mathbb E d_n\to\sum_{x,y}p(x)p(y)d(x,y)$. Indeed $\|Q_n^0-P_n\|_{\rm TV}\to0$ by (S8). Replacing the rare-bit branch with an independent draw from $Q_n^0$ changes the joint law by at most $\epsilon_n$; the resulting source and reconstruction are independent. Boundedness proves the statement.

More generally, for a private decoder seed and sublinear message length, bounded $B_\beta$ forces this same first-order joint marginal. Monotonicity of Rényi divergences gives $D_{\rm KL}(Q_n\Vert P_n)=O(1)$. Product-reference tensorization yields $\sum_tD_{\rm KL}((Q_n)_t\Vert p)=O(1)$. The Markov chain $X^n-B_n-Y^n$ and iid input give $\sum_t I(X_t;Y_t)\le I(X^n;Y^n)\le\log m_n=o(n)$. Thus $\sum_tD(\mathcal L(X_t,Y_t)\Vert p\otimes p)=o(n)$, so the average pair marginal tends to $p\otimes p$.

The distinction between asymptotic zero divergence and exact zero divergence is essential. With no messages and a finite uniform seed, an irrational source probability cannot be simulated exactly. For rational probabilities $p(a)=a_a/b$ in lowest common denominator, the gcd of the numerators is one. Exact block simulation then requires a seed denominator divisible by $b^n$, since the gcd of all length-$n$ numerator products is one. These arithmetic constraints do not contradict the asymptotic statements above.

For $p=\operatorname{Bernoulli}(1/4)$ and $\beta=2$, the Shannon entropy is $0.8112781244591328$ bits, the support entropy is one bit, and the known unassisted threshold is $1.207518749639422$ bits per symbol. One deterministic bit per entire block lowers the last rate to one, and equals one only with probability $4^{-n}$. This is a strict asymptotic seed saving of $0.207518749639422\,n+o(n)$ bits, obtained with no common randomness.

## Part IV. Complete iid and expected-prefix-length results

### IV.1. Scope and retained statements

For an iid source the general mixing-measure theorem reduces to a scalar retained-mass law. This part supplies independent full proofs of that law, the iid-output restriction, exact examples, the finite-block converse, simultaneous budgets, and expected-prefix-length allocation. The iid restriction addresses the whole-block conjecture in [1, Section 6.2.1]. These results and proofs are retained from the initial iid treatment; the additional contributions of the present text are specified in the introduction. Unless explicitly changed in Section IV.A, common and private randomness are unrestricted and communication has fixed message cardinality.

### IV.2. Model and notation

Let $\mathcal A$ be a nonempty finite alphabet, let $p$ be a probability mass function on it, and let

$$0\le d(x,y)\le d_{\max}\lt \infty,\qquad x,y\in\mathcal A.$$

Zero-probability source symbols are permitted. Every source-relative logarithm is evaluated on $\operatorname{supp}p$; source strings outside that support have probability zero. Reconstruction symbols remain in $\mathcal A$.

The source is $X^n\sim p^{\otimes n}$. A randomized length-$n$ code sends a message $M$ in a set of cardinality at most $m_n$. Its common and private random seeds are independent of the source and unrestricted in amount. Its output is $Y^n$, with law $Q_n$. Put

$$d_n(x^n,y^n)=\frac1n\sum_{i=1}^n d(x_i,y_i),\qquad r_n=\frac{\log m_n}{n}. \tag{I.1}$$

Logarithms are natural unless bits are explicitly specified. The amount of randomness is not included in $r_n$. For converse arguments, pool all independent seeds into $K$: then $K\perp X^n$, $M=e(X^n,K)$ and $Y^n=h(M,K)$. Revealing a private seed for analysis does not increase the message alphabet. Equivalently, for a fixed finite block one can group seed outcomes according to the deterministic encoder and decoder tables they select; there are finitely many such table pairs. Thus the proof may use a finite $K$ without restricting the observable joint law.

Let $f$ be convex and finite on $(0,\infty)$, with $f(1)=0$, and extended lower-semicontinuously at zero. Write

$$f_0=\lim_{t\downarrow0}f(t),\qquad f_\infty=\lim_{t\to\infty}\frac{f(t)}t.$$

Subtracting a supporting affine function $a(t-1)$ changes no divergence. We may therefore, and do in endpoint arguments, normalize $f\ge0$. Both endpoints are then in $[0,\infty]$. On finite spaces define

$$D_f(P\Vert Q)=\sum_{z:Q(z)>0}Q(z)f\!\left(\frac{P(z)}{Q(z)}\right)
+f_\infty\sum_{z:Q(z)=0}P(z). \tag{I.2}$$

Terms with $P(z)=Q(z)=0$ contribute zero. An infinite endpoint times a zero mass contributes zero in this closed-perspective convention. The divergence direction in (I.2) is fixed throughout.

For finite $R,\delta\ge0$, define

$$\mathsf D_f(R,\delta)=\inf\limsup_{n\to\infty}\mathbb E d_n(X^n,Y^n), \tag{I.3}$$

where the infimum is over code sequences satisfying

$$\limsup_n r_n\le R,\qquad
\limsup_n D_f(p^{\otimes n}\Vert Q_n)\le\delta. \tag{I.4}$$

There is **no division by $n$ in the second constraint**. We also consider the stricter convention requiring that divergence to be at most $\delta$ for every block; the theorem gives the same answer.

For a coupling $\pi$ on $\mathcal A^2$, write $I(\pi)=I_\pi(X;Y)$. The two endpoint functions are

$$D_0(R)=\min_{\pi_X=p,\ I(\pi)\le R}\mathbb E_\pi d(X,Y),\qquad
D_p(R)=\min_{\pi_X=\pi_Y=p,\ I(\pi)\le R}\mathbb E_\pi d(X,Y). \tag{I.5}$$

The constraint sets are nonempty compact sets and the objective and mutual information are continuous, so both minima exist, including at $R=0$. Always $D_p(R)\ge D_0(R)$. These functions are nonincreasing and convex: mix the channels of two feasible couplings with the same input marginal, use convexity of mutual information in the channel, and preserve the output marginal when required. Right continuity at zero also follows directly by compactness. The proofs below do not presume left continuity at a boundary rate.

Define the scalar retention cost by an actual binary divergence:

$$G_f(q)=D_f\bigl((1,0)\Vert(q,1-q)\bigr). \tag{I.6}$$

In particular,

$$G_f(q)=q f(1/q)+(1-q)f_0\quad(0\lt q\lt 1),\qquad
G_f(1)=0,\qquad G_f(0)=f_\infty+f_0. \tag{I.7}$$

Definition (I.6) determines the endpoints even when an informal expression in (I.7) would contain $0\cdot\infty$. Finally put

$$q_f(\delta)=\min\{q\in[0,1]:G_f(q)\le\delta\}. \tag{I.8}$$

### IV.3. Scalar geometry and the main theorem

#### Proposition I.1. Scalar budget geometry

The function $G_f$ is convex, lower-semicontinuous and nonincreasing on $[0,1]$. Its sublevel in (I.8) is the nonempty closed interval $[q_f(\delta),1]$. For arbitrary finite distributions $P,Q$ and $q\in[0,1]$,

$$D_f\bigl(P\Vert qP+(1-q)Q\bigr)\le G_f(q). \tag{I.9}$$

If $G_f(0)\lt \infty$, every pair of distributions on the same finite alphabet satisfies $D_f(P\Vert Q)\le G_f(0)$.

**Proof.** The closed perspective of a convex function is jointly convex and lower-semicontinuous; summing its two terms proves the first two properties. To prove monotonicity, take $q_1\le q_2\lt 1$ and apply a binary channel that keeps symbol 1 and changes symbol 0 to symbol 1 with probability $(q_2-q_1)/(1-q_1)$. It fixes $(1,0)$ and sends $(q_1,1-q_1)$ to $(q_2,1-q_2)$. Data processing proves the claim. The remaining endpoint is immediate from $G_f(1)=0$. Data processing itself follows from Jensen's inequality for each output fiber, with the perspective convention treating zero masses.

For (I.9), introduce a label $B$. Under a first joint law let $B=1$ and $Z\sim P$. Under a second law let $(B,Z)$ have masses $qP$ on $B=1$ and $(1-q)Q$ on $B=0$. The divergence of these labeled laws is exactly (I.6). Forgetting $B$ proves (I.9), including both endpoints. Taking $q=0$ proves the last assertion. No continuity of divergence under total variation is assumed. $\square$

#### Theorem I.2. Exact fixed-length block-budget law

For every model specified in Section IV.2,

$$\boxed{\mathsf D_f(R,\delta)
=q_f(\delta)D_p(R)+\bigl(1-q_f(\delta)\bigr)D_0(R).} \tag{I.10}$$

Every admissible code sequence satisfies the corresponding lower bound on its **liminf** expected distortion. There is a sequence attaining (I.10), with rate at most $R$ in the sense of (I.4), whose block divergence is at most $\delta$ for every $n$.

The mixture in (I.10) uses two codes of the **same allowed asymptotic rate**, selected once per block by independent shared randomness. This is why the two functions are evaluated at $R$ rather than at separately optimized conditional rates. Sections IV.4–IV.6 prove the theorem.

#### Theorem I.3. Exact iid-output restriction

Restrict the reconstruction law to $Q_n=s_n^{\otimes n}$, allowing $s_n$ to depend on $n$. If $0\le\delta\lt G_f(0)$, the optimal distortion in this restricted class is

$$\mathsf D_f^{\mathrm{iid}}(R,\delta)=D_p(R). \tag{I.11}$$

If $G_f(0)\lt \infty$ and $\delta\ge G_f(0)$, it is $D_0(R)$. Consequently, whenever $\delta\lt G_f(0)$, the exact restriction penalty is

$$\mathsf D_f^{\mathrm{iid}}(R,\delta)-\mathsf D_f(R,\delta)
=\bigl(1-q_f(\delta)\bigr)\bigl(D_p(R)-D_0(R)\bigr). \tag{I.12}$$

Thus iid optimality fails strictly whenever both factors in (I.12) are positive. Section IV.7 proves the classification, including sources with zero-probability symbols.

### IV.4. A finite-block postselection converse

Conditioning on an output event generally destroys independence between the source and the random seed. Ignoring this effect would make the converse invalid. The following lemma charges the induced dependence and all source-coordinate dependence to one relative-entropy budget.

#### Lemma I.4. Conditional information bound

For a randomized code with message cardinality at most $m$, let $E$ be **any** event with $a=\Pr(E)>0$, and define the average conditional coordinate coupling

$$\bar\pi_E=\frac1n\sum_{i=1}^n\mathcal L(X_i,Y_i\mid E).$$

Then

$$D((\bar\pi_E)_X\Vert p)\le\frac{\log(1/a)}n, \tag{I.13}$$

$$I(\bar\pi_E)+D((\bar\pi_E)_X\Vert p)
\le\frac{\log m+\log(1/a)}n. \tag{I.14}$$

**Proof.** Denote conditioning on $E$ by $Q$. The density of $Q_{X^n,K}$ relative to $p^{\otimes n}P_K$ is at most $1/a$, because it equals $\Pr(E\mid X^n,K)/a$. Therefore

$$D(Q_{X^n}\Vert p^{\otimes n})+I_Q(X^n;K)+D(Q_K\Vert P_K)
\le\log(1/a). \tag{I.15}$$

Product-reference tensorization and convexity give

$$nD((\bar\pi_E)_X\Vert p)
\le\sum_iD(Q_{X_i}\Vert p)
\le D(Q_{X^n}\Vert p^{\otimes n}),$$

which proves (I.13). The deterministic identity $Y^n=h(M,K)$ remains true after conditioning, even for an event depending on all variables. Hence

$$I_Q(X^n;Y^n)\le I_Q(X^n;K)+H_Q(M\mid K)
\le I_Q(X^n;K)+\log m. \tag{I.16}$$

Subadditivity and concavity of conditional entropy imply

$$H_Q(X^n\mid Y^n)\le\sum_i H_Q(X_i\mid Y_i)
\le nH_{\bar\pi_E}(X\mid Y).$$

Since cross entropy against $p$ is linear in the coordinate marginal,

$$\begin{aligned}
n\{I(\bar\pi_E)+D((\bar\pi_E)_X\Vert p)\}
&=\mathbb E_Q[-\log p^{\otimes n}(X^n)]-nH_{\bar\pi_E}(X\mid Y)\\
&\le D(Q_{X^n}\Vert p^{\otimes n})+I_Q(X^n;Y^n)\\
&\le\log m+\log(1/a),
\end{aligned} \tag{I.17}$$

by (I.15)--(I.16). Zero-probability source symbols never occur under $Q$, so the same calculation applies after restriction to $\operatorname{supp}p$. $\square$

This proof does not put the random coordinate index into the decoder's observation or assume that coordinate marginals agree after selection. Concavity in (I.17) handles their average explicitly.

#### Proof of the converse in Theorem I.2

Let $\epsilon_n=n^{-1/4}$ and let

$$T_n=\{y^n:\|\widehat p_{y^n}-p\|_1\le\epsilon_n\},\qquad
b_n=p^{\otimes n}(T_n),\quad a_n=Q_n(T_n). \tag{I.18}$$

The weak law gives $b_n\to1$. For example, the expectation of each absolute empirical-frequency error is at most $1/(2\sqrt n)$, so Markov's inequality suffices for this choice of $\epsilon_n$. Binary data processing gives

$$D_f\bigl((b_n,1-b_n)\Vert(a_n,1-a_n)\bigr)
\le D_f(p^{\otimes n}\Vert Q_n). \tag{I.19}$$

Take a subsequence realizing the liminf of distortion, and then a further subsequence on which $a_n\to a$. Joint lower semicontinuity of the binary divergence and (I.4) imply

$$G_f(a)\le\delta,\qquad a\ge q_f(\delta). \tag{I.20}$$

If $a>0$, apply Lemma I.4 to $E_n=\{Y^n\in T_n\}$. Equation (I.13) makes the source marginal of $\bar\pi_{E_n}$ tend to $p$. Each output in $E_n$ is typical, so its average output marginal also tends to $p$. Equation (I.14) and the rate constraint give mutual information at most $R+o(1)$. Compactness of the finite coupling simplex shows that every limit of these couplings is feasible for $D_p(R)$. Thus

$$\liminf_n\mathbb E[d_n\mid E_n]\ge D_p(R). \tag{I.21}$$

If $a\lt 1$, the same argument on $E_n^c$ gives

$$\liminf_n\mathbb E[d_n\mid E_n^c]\ge D_0(R), \tag{I.22}$$

without imposing an output marginal. A branch whose probability tends to zero has distortion contribution between zero and its probability times $d_{\max}$, and hence vanishes. Decomposing total expected distortion gives

$$\liminf_n\mathbb E d_n\ge aD_p(R)+(1-a)D_0(R)
\ge q_f(\delta)D_p(R)+(1-q_f(\delta))D_0(R). \tag{I.23}$$

For completeness, the implication from (I.13) to marginal convergence does not require a separate inequality: on the compact source-support simplex, relative entropy is continuous, nonnegative, and zero only at $p$; any nonconvergent subsequence would have a different zero-divergence limit. This also explains why no source full-support assumption is hidden. $\square$

### IV.5. Exact-output achievability, with a quantitative construction

#### Lemma I.5. An established coding endpoint, proved here for finite alphabets

Let $\pi$ be any coupling with $\pi_X=p$, let $s=\pi_Y$, and put $I=I(\pi)$. There are randomized fixed-length codes with

$$\limsup_n\frac{\log m_n}{n}\le I,\qquad
\mathcal L(Y^n)=s^{\otimes n}\ \text{exactly},\qquad
\mathbb E d_n\longrightarrow\mathbb E_\pi d. \tag{I.24}$$

The output-constrained coding theorem is due to prior work [2, 3]. We give a finite-alphabet proof to expose both the approximation and the exact marginal correction used in Theorem I.2.

**Proof.** Choose $\eta>0$ and $m=\lceil e^{n(I+2\eta)}\rceil$. Shared randomness generates a codebook $C=(Y^n(1),\ldots,Y^n(m))$ of independent words from $s^{\otimes n}$. For fixed $C$, define an ideal joint law by choosing $J$ uniformly in $[m]$, putting $Y^n=Y^n(J)$, and drawing $X^n$ from the reverse channel $\pi_{X|Y}^{\otimes n}(\cdot\mid Y^n(J))$. Write $Q_C^X$ for its source marginal.

For $x$ in the source support set

$$L_y(x)=\frac{\pi_{X|Y}^{\otimes n}(x\mid y)}{p^{\otimes n}(x)},\qquad
T=e^{n(I+\eta)}.$$

For a random codeword, $\mathbb E_Y L_Y(x)=1$. Split $L=L\mathbf1_{\{L\le T\}}+L\mathbf1_{\{L>T\}}$. The second moment of the first term is at most $T$ times its mean, hence at most $T$. Cauchy--Schwarz bounds the expected absolute deviation of its average from its mean by $\sqrt{T/m}$. The difference of that mean from 1, together with the expected bad part, contributes twice the bad mass. Summing with weights $p^{\otimes n}(x)$ proves

$$\mathbb E_C\|Q_C^X-p^{\otimes n}\|_{\mathrm{TV}}
\le\frac12\sqrt{\frac{e^{n(I+\eta)}}m}
+\Pr_{\pi^{\otimes n}}\{\imath(X^n;Y^n)>n(I+\eta)\}
=:\tau_n. \tag{I.25}$$

Here $\imath(x^n;y^n)=\log[\pi^{\otimes n}(x^n,y^n)/(p^{\otimes n}(x^n)s^{\otimes n}(y^n))]$ on the joint support.

In the actual code, $X^n\sim p^{\otimes n}$ is independent of $C$. The encoder samples $J$ from the ideal posterior $Q_C(J\mid X^n)$. Where $Q_C^X$ is zero, assign any posterior. Extending the same posterior on those null inputs, actual and ideal laws of $(X^n,J)$ at fixed $C$ differ in total variation exactly by $\|p^{\otimes n}-Q_C^X\|_{\mathrm{TV}}$. Decoding $Y^n(J)$ cannot increase it. Averaging over codebooks, the ideal pair law is exactly $\pi^{\otimes n}$, so the actual pair law is within $\tau_n$ of this target.

Let $s_n$ be the actual output marginal before correction. A finite maximal coupling of $s_n$ and $s^{\otimes n}$ has disagreement probability $\|s_n-s^{\otimes n}\|_{\mathrm{TV}}\le\tau_n$: put mass $\min\{s_n(y),s^{\otimes n}(y)\}$ on each diagonal pair and couple the remaining disjoint residual masses. Its conditional kernel is a decoder postprocessing operation. Applying it yields output marginal exactly $s^{\otimes n}$, changes no transmitted message, and changes average distortion by at most $d_{\max}\tau_n$. Before correction, boundedness already bounds the difference from $\mathbb E_\pi d$ by $d_{\max}\tau_n$. Thus the final distortion differs by at most $2d_{\max}\tau_n$.

On the finite positive joint support, the one-letter information density has finite variance $V$. Take $\eta_n=n^{-1/4}$. Chebyshev's inequality and (I.25) give the explicit estimate

$$\tau_n\le\tfrac12 e^{-n^{3/4}/2}+\frac{V}{\sqrt n},\qquad
\frac{\log m_n}{n}\le I+2n^{-1/4}+\frac{\log2}{n}. \tag{I.26}$$

This proves (I.24). If $I=0$, $\pi=p\otimes s$ and the decoder can instead generate $s^{\otimes n}$ independently with one possible message. The construction is existential and may use enormous shared randomness; no computational efficiency or optimal seed rate is asserted. $\square$

**Why exact correction is necessary.** Small total variation alone does not imply small KL or general f-divergence. In our use of Lemma I.5, exact output repair is performed **before** the block mixture. The perception guarantee then follows from (I.9), not from any unproved divergence continuity claim.

### IV.6. Completing the main theorem

Choose minimizers in (I.5). Lemma I.5 gives one code sequence with exact output $p^{\otimes n}$ and distortion tending to $D_p(R)$, and another with distortion tending to $D_0(R)$; its output can also be taken exactly iid with the marginal of its optimizing coupling. Both have rate at most $R+o(1)$.

An independent common selector chooses the first code with probability $q$. Pad the smaller message alphabet into the larger. The message alphabet of the selected code has size the maximum of the two sizes, because the selector is already known to the decoder. The output law and distortion are

$$q p^{\otimes n}+(1-q)Q_n^0,\qquad
q d_{p,n}+(1-q)d_{0,n}. \tag{I.27}$$

Set $q=q_f(\delta)$. Proposition I.1 gives the exact finite-block perception bound. If $q=1$, use only the first sequence; if $q=0$, use only the second, since $G_f(0)\le\delta$ and the last assertion of Proposition I.1 applies. Thus (I.27) attains (I.10) with no asymptotic overshoot of the perception budget. The rate overhead in (I.26) is allowed by (I.4); it is not a claim of a uniform finite-$n$ optimum. Together with Section IV.4 this proves Theorem I.2. $\square$

Affine or non-strictly convex generators cause no gap in the proof. The sublevel in (I.8) can have flat parts; neither uniqueness of the mixing weight among all optimal codes nor uniqueness of a code is claimed. A divergence that does not distinguish some different distributions can even have $q_f(0)\lt 1$. Accordingly, zero budget is called perfect realism only when the generator identifies equality of distributions.

### IV.7. Iid restriction and divergence direction

#### Proof of Theorem I.3

Suppose $\delta\lt G_f(0)$ and a feasible iid-output sequence has marginal $s_n$. If $s_n$ does not tend to $p$, a subsequence satisfies $\|s_n-p\|_1\ge\gamma>0$. The empirical distribution of iid draws from $s_n$ differs from $s_n$ in expected $\ell_1$ distance at most $|\mathcal A|/(2\sqrt n)$, uniformly over $s_n$. Therefore $s_n^{\otimes n}(T_n)\to0$ on this subsequence, while $p^{\otimes n}(T_n)\to1$. Equations (I.19) and lower semicontinuity imply a liminf divergence at least $G_f(0)>\delta$, a contradiction.

Hence $s_n\to p$. Apply Lemma I.4 to the full event, of probability one. The average pair coupling has source marginal exactly $p$, output marginal $s_n$, and mutual information at most $r_n$. Every limit is feasible for $D_p(R)$, which proves the lower bound in (I.11). Lemma I.5 with output $p^{\otimes n}$ attains it.

If $G_f(0)\lt \infty$ and $\delta\ge G_f(0)$, all output laws obey the perception constraint. Apply Lemma I.5 to an ordinary minimizing coupling in (I.5); its output is exactly iid and its distortion tends to $D_0(R)$. This proves the second case and (I.12). $\square$

#### Corollary I.6. Endpoint classification

If $f_0=\infty$, then $q_f(\delta)=1$ for every finite $\delta$, and (I.10) equals $D_p(R)$. If $f_0\lt \infty$, then $G_f(q)\to0$ as $q\uparrow1$, because $f$ is continuous at 1. Consequently $q_f(\delta)\lt 1$ for every $\delta>0$. If also $D_p(R)>D_0(R)$, every such positive budget strictly improves on the perfect-realism first-order distortion.

The following formulas use the direction $D_f(p^{\otimes n}\Vert Q_n)$; changing the generator changes the divergence, not this convention.

| Divergence | $G_f(q)$ for $0\lt q\lt 1$ | $q_f(\delta)$ |
|:--|:--|:--|
| $D_{\rm KL}(p^{\otimes n}\Vert Q_n)$ | $-\log q$ | $e^{-\delta}$ |
| $D_{\rm KL}(Q_n\Vert p^{\otimes n})$ | $\infty$ | $1$ |
| Total variation | $1-q$ | $(1-\delta)_+$ |
| Squared Hellinger, no factor $1/2$ | $2(1-\sqrt q)$ | $(1-\delta/2)_+^2$ |
| Pearson $\chi^2(p^{\otimes n}\Vert Q_n)$ | $q^{-1}-1$ | $(1+\delta)^{-1}$ |
| Reverse Pearson $\chi^2$ | $\infty$ | $1$ |

Here $u_+=\max\{u,0\}$. These follow by substituting, respectively, $f(t)=t\log t$, $-\log t$, $|t-1|/2$, $(\sqrt t-1)^2$, $(t-1)^2$, and $(t-1)^2/t$ into (I.6). The harmless affine normalization in Section IV.2 may be applied before evaluating endpoint limits.

For Jensen--Shannon divergence with equal weights and natural logarithms,

$$G_{\rm JS}(q)=\log2+\tfrac12\{q\log q-(1+q)\log(1+q)\}. \tag{I.28}$$

It decreases from $\log2$ to zero; (I.8) gives its inverse weight, with zero retained mass for budgets at least $\log2$. Formula (I.28) follows by substituting $f(t)=\tfrac12[t\log(2t/(1+t))+\log(2/(1+t))]$ and collecting terms.

The contrast between the two KL directions is qualitative. A constant source-to-output KL budget allows a nonzero block mode that is asymptotically distinguishable from the source; its weight is exactly controlled by $e^{-\delta}$. A finite reverse-KL budget rules out any such nonvanishing mode in the first-order distortion optimum. Neither assertion applies unchanged to a KL budget that grows linearly with block length.

### IV.8. Strict gaps and an exact finite-randomness counterexample

#### Proposition I.7. Biased Bernoulli sources

Let $p=\Pr(X=1)\in(0,1/2)$ and let $d$ be Hamming distortion. Write $h(u)=-u\log u-(1-u)\log(1-u)$ and use the inverse of $h$ on $[0,1/2]$. For $0\le R\le h(p)$,

$$D_0(R)=h^{-1}(h(p)-R). \tag{I.29}$$

The value $D_p(R)=2a$ is the unique solution with $0\le a\le p(1-p)$ of

$$R=h(p)-(1-p)h\!\left(\frac a{1-p}\right)-p h\!\left(\frac a p\right). \tag{I.30}$$

For every $0\le R\lt h(p)$,

$$D_p(R)>D_0(R). \tag{I.31}$$

Both values are zero for $R\ge h(p)$.

**Proof.** For any binary coupling with error probability $D\le p$, $H(X\mid Y)\le h(D)$, because the error bit determines $X$ given $Y$. This gives the lower bound in (I.29). For $0\le D\le p$, choose $Y\sim\operatorname{Bern}((p-D)/(1-2D))$ and an independent error $Z\sim\operatorname{Bern}(D)$, and put $X=Y\oplus Z$. This has source marginal $p$, distortion $D$, and information $h(p)-h(D)$, proving (I.29).

A coupling with both marginals $p$ has table

$$\begin{pmatrix}1-p-a&a\\a&p-a\end{pmatrix}$$

and distortion $2a$. Its information is the right side of (I.30). It decreases continuously from $h(p)$ to zero as $a$ goes from 0 to $p(1-p)$: in the interior its derivative is $\log[a^2/((p-a)(1-p-a))]\lt 0$. For minimizing distortion no $a>p(1-p)$ is needed, since the independent coupling already gives the smaller distortion $2p(1-p)$ at zero information. This proves (I.30).

If equality held in (I.31), put $D=D_0(R)>0$. The equal-marginal coupling would attain equality in $H(X\mid Y)\le h(D)$, so its error bit would be independent of $Y$. Then $X=Y\oplus Z$ with independent $Z\sim\operatorname{Bern}(D)$ and both $X,Y$ of mean $p$ forces $D(1-2p)=0$, impossible. At $R=0$ the same conclusion also follows directly from $D_p(0)=2p(1-p)>p=D_0(0)$. Lossless transmission handles $R\ge h(p)$. $\square$

Combining (I.12) and (I.31) gives a strictly positive iid penalty at **every** rate $R\lt h(p)$ whenever $q_f(\delta)\lt 1$ and $\delta\lt G_f(0)$. This is a complete interval of nontrivial rates, not only a zero-rate anomaly.

#### Proposition I.8. An exact no-message certificate

Take $p=1/4$, use Hamming distortion, and send no message. Independently of the source, flip a fair selector coin. On one outcome generate an iid $\operatorname{Bern}(1/4)$ word, and on the other output $0^n$. Thus

$$Q_n=\tfrac12p^{\otimes n}+\tfrac12\delta_{0^n}. \tag{I.32}$$

The source is independent of the output, and the one-coordinate output mean is $1/8$. Therefore, for every $n$,

$$\mathbb E d_n=\tfrac14\cdot\tfrac78+\tfrac34\cdot\tfrac18=\tfrac5{16}. \tag{I.33}$$

Also, exactly,

$$\|p^{\otimes n}-Q_n\|_{\rm TV}=\tfrac12\bigl(1-(3/4)^n\bigr)\le\tfrac12,\qquad
D_{\rm KL}(p^{\otimes n}\Vert Q_n)\le\log2. \tag{I.34}$$

Any feasible iid-output sequence under either of these fixed budgets has marginal tending to $1/4$ by Theorem I.3, and its zero-rate limiting distortion is at least $3/8$. The unrestricted optimum is $5/16$ by Theorem I.2. The difference is $1/16$, or one sixth of the iid value.

Sampling a Bernoulli$(1/4)$ symbol as the AND of two independent fair bits uses $2n$ private decoder bits; the selector uses one more. Thus at most $2n+1$ fair private bits suffice, with zero common randomness and one possible transmitted message. A uniform budget of $3n$ private bits covers every positive $n$. This is a counterexample within a finite-randomness specialization of the conjectured model [1], not only within an ideal infinite-randomness limit.

It does not prove that all finite-randomness rate tradeoffs are given by (I.10). The exact general theorem retains the unlimited-randomness assumption.

### IV.9. Finite-block certificates and simultaneous constraints

#### Proposition I.9. A finite-block converse optimization

Fix any set $T\subseteq\mathcal A^n$ all of whose words have type within $\epsilon$ of $p$. Put $b=p^{\otimes n}(T)$, $a=Q_n(T)$, and $r=(\log m)/n$. For $a\in(0,1]$ define $L_p(r,a,\epsilon)$ as the minimum of $\mathbb E_\pi d$ over couplings satisfying

$$D(\pi_X\Vert p)\le\frac{\log(1/a)}n,\quad
I(\pi)+D(\pi_X\Vert p)\le r+\frac{\log(1/a)}n,\quad
\|\pi_Y-p\|_1\le\epsilon. \tag{I.35}$$

Define $L_0(r,a)$ by omitting the last constraint. Set the weighted expression $aL_p$ or $aL_0$ to zero at $a=0$. If the block divergence is at most $\delta$, then

$$\mathbb E d_n\ge\inf_{\substack{a\in[0,1]\\
D_f((b,1-b)\Vert(a,1-a))\le\delta}}
\bigl[aL_p(r,a,\epsilon)+(1-a)L_0(r,1-a)\bigr]. \tag{I.36}$$

**Proof.** Use Lemma I.4 on $\{Y^n\in T\}$ and its complement; the conditional average output type in the first event obeys the last constraint in (I.35). Equation (I.19) gives the restriction on $a$. Omit a null branch. Minimizing over allowed $a$ proves (I.36). The inner problems are convex: $I(\pi)+D(\pi_X\Vert p)=D(\pi\Vert p\otimes\pi_Y)$ is jointly convex in $\pi$ by the log-sum inequality, and the other constraints are convex. The outer one-dimensional optimization need not be called convex. Infeasible inner problems are assigned value $+\infty$. This is a rigorous relaxation for each block, not an assertion that the finite-block operational optimum is attained by the relaxation. $\square$

#### Corollary I.10. Simultaneous f-divergence budgets

Let a finite nonempty family of generators $f_j$ have finite budgets $\delta_j$, all in the orientation $D_{f_j}(p^{\otimes n}\Vert Q_n)$. Put

$$q_* =\max_j q_{f_j}(\delta_j). \tag{I.37}$$

Under all the constraints simultaneously, the optimum is exactly

$$q_*D_p(R)+(1-q_*)D_0(R). \tag{I.38}$$

**Proof.** Every subsequential limit $a$ in the converse must lie in every sublevel $[q_{f_j}(\delta_j),1]$, so $a\ge q_*$. The mixture (I.27) with weight $q_*$ satisfies each finite-block constraint by Proposition I.1. $\square$

A reverse-KL constraint with any finite budget therefore dominates the first-order law even if other, more permissive divergence budgets are also imposed. This conclusion concerns this resource model and orientation, not an arbitrary mixture of normalized or one-letter constraints.


### IV.A. Expected prefix length: the same mass, a different allocation

This appendix changes only the communication resource. A message is now a finite binary word $W_n$, and for each value of the independent random seed known to the coding functions, the possible transmitted words form a prefix-free set. Any original code whose possible words are prefix-free conditional on its common seed also has this property after all private seeds are pooled for the converse. Length zero, with the empty word as the only message, is permitted. The constraint is

$$\limsup_n\frac{\mathbb E\ell(W_n)\log2}{n}\le R. \tag{I.39}$$

Randomness is still independent of the source and unrestricted. The perception and distortion definitions remain (I.2)--(I.4). Denote this optimum by $\mathsf D_{f,\mathrm{vl}}$.

#### Theorem I.11. Exact expected-length allocation

For $q=q_f(\delta)$,

$$\boxed{\mathsf D_{f,\mathrm{vl}}(R,\delta)
=\min_{\substack{r_1,r_0\ge0\\qr_1+(1-q)r_0\le R}}
\{qD_p(r_1)+(1-q)D_0(r_0)\}.} \tag{I.40}$$

At $q=0$ and $q=1$, the formula means $D_0(R)$ and $D_p(R)$, respectively. The active rates can be restricted to $[0,H(p)]$, since no coupling of a source with law $p$ has larger mutual information. Equivalently, (I.40) is the compact optimization over two couplings with source marginal $p$, output marginal $p$ in the first coupling, and weighted mutual information at most $R$.

**Proof.** Let $B$ be any finite-valued function of $Y^n$, let $a_b=\Pr(B=b)$, and let $\bar\pi_b$ be its conditional average coordinate coupling. The first inequality in (I.17), before invoking the message bound, gives

$$\begin{aligned}
n\sum_b a_b\{I(\bar\pi_b)+D((\bar\pi_b)_X\Vert p)\}
&\le\sum_b a_b\{D(P_{X^n|b}\Vert p^{\otimes n})+I(X^n;Y^n\mid B=b)\}\\
&=I(X^n;B)+I(X^n;Y^n\mid B)\\
&=I(X^n;Y^n)\\
&\le I(X^n;W_n\mid K)\le H(W_n\mid K)
\le\mathbb E\ell(W_n)\log2.
\end{aligned} \tag{I.41}$$

The penultimate step uses $X^n\perp K$ and $Y^n=h(W_n,K)$. For the last step apply Kraft's inequality for each fixed seed and the entropy bound for a distribution on a prefix-free set; equivalently compare its message probabilities with the subprobability weights $2^{-\ell(w)}$ using nonnegativity of relative entropy. This is valid whenever the expected length is finite. In particular, there is no additional $H(B)$ loss in (I.41).

Take the binary partition in (I.18). As before, any limit of its first mass is $a\ge q$, every nonvanishing conditional source marginal tends to $p$, and the typical branch has output marginal tending to $p$. Compactness and (I.41) give limit couplings $\pi_1,\pi_0$ with weighted information at most $R$ and the corresponding weighted distortion. Null branches can be filled with arbitrary feasible couplings; their contributions vanish.

If $0\lt q\lt 1$ and $a\ge q$, retain $\widetilde\pi_1=\pi_1$ and set

$$\widetilde\pi_0=\frac{(a-q)\pi_1+(1-a)\pi_0}{1-q}. \tag{I.42}$$

Both source marginals are $p$. Mutual information is convex for a fixed source marginal, so the weighted information with masses $(q,1-q)$ does not exceed that with masses $(a,1-a)$; distortion is exactly preserved. This proves the lower bound in (I.40). For $q=0$, combine both couplings into the ordinary feasible coupling; for $q=1$, necessarily $a=1$ and only the exact-output coupling remains.

Conversely, choose minimizers in (I.40). Lemma I.5 supplies fixed-length component codes at rates $r_1+o(1)$ and $r_0+o(1)$ with their required exact output marginals. Select the branch using shared independent randomness. Conditional on that selector, use a binary fixed-length word of length $\lceil\log_2 m_{b,n}\rceil$; the decoder knows which codebook and length apply. These sets are prefix-free for each seed, and the expected rate tends to the weighted rate in (I.40). Proposition I.1 supplies the exact block perception bound, and the weighted distortion converges to the objective. This achieves the lower bound, including the endpoints. $\square$

#### Corollary I.12. Strict small-rate length advantage

For the biased Bernoulli source of Proposition I.7 and fixed $q=q_f(\delta)\in(0,1)$, as $R\downarrow0$,

$$\mathsf D_f(R,\delta)-\mathsf D_{f,\mathrm{vl}}(R,\delta)
=2\sqrt2\,p(1-p)(\sqrt q-q)\sqrt R+O(R)>0 \tag{I.43}$$

for all sufficiently small positive $R$.

**Proof.** Taylor expansion of (I.29) gives

$$D_0(R)=p-\frac{R}{\log((1-p)/p)}+O(R^2).$$

At the independent coupling $a_0=p(1-p)$, the first derivative of the information in (I.30) vanishes and its second derivative is $[p^2(1-p)^2]^{-1}$. Hence

$$D_p(R)=2p(1-p)-2\sqrt2\,p(1-p)\sqrt R+O(R).$$

The fixed-length expansion follows from (I.10). In (I.40), allocating $r_1=R/q$ and $r_0=0$ achieves a leading decrease $2\sqrt2 p(1-p)\sqrt q\sqrt R$. No allocation can have a larger leading decrease: $r_1\le R/q$, while the ordinary branch decreases by at most $O(R)$ because $r_0\le R/(1-q)$ and $D_0$ has a finite right derivative at zero. The error bounds are uniform over these shrinking rate intervals for fixed $p,q$. Subtracting the two expansions proves (I.43); its coefficient is strictly positive. $\square$

The prefix-length endpoint simulation itself is established coding theory [6]; our achievability already follows from the fixed-output construction in Section IV.5. The additional content here is evaluation of the fixed nonzero block-budget optimum and the proven separation from fixed length. Earlier variable-length RDP work [7] uses a different randomness model, so (I.40) is not asserted for its deterministic decoder constraint.

## Reproduction and scientific scope

The accompanying standard-library Python program `code/reproduce.py` constructs exact rational probabilities and integer decoder tables. Its recorded output is `evidence/reproduction.json`. It compares 2,144 rational two-component transport instances with both vertices of the feasible interval, explicitly enumerates the one-bit decoder for blocklengths 1 through 10, and verifies the conditional resource identities and bounds on four output-selection events of a genuinely stochastic three-symbol code. Type aggregation then evaluates the same one-bit construction without enumerating all source words.

For the Bernoulli$(1/4)$ calculation, the principal set contains words with at most $\lfloor n/3\rfloor$ ones, satisfying the information-threshold requirement in Theorem S2. The decoder uses exactly $n$ fair seed bits. Representative outputs are:

| Blocklength | Forward KL, nats | Reverse chi-square | Reverse max-divergence, nats |
|---:|---:|---:|---:|
| 96 | 3.3763510800 | 0.02597500036 | 0.03017037028 |
| 384 | 0.05481148412 | 0.0001008697719 | 0.0001009967123 |
| 768 | 0.0001024208297 | $9.3902376544\times10^{-8}$ | $9.3902385018\times10^{-8}$ |
| 1536 | $2.3801337184\times10^{-10}$ | $1.0890780929\times10^{-13}$ | $1.0890780929\times10^{-13}$ |

Forward KL is not monotone over the short blocklengths in this example; the program retains those values rather than reporting only a favorable subsequence. Exact normalization and full support are checked with rational arithmetic. Logarithmic values use 90-digit decimal arithmetic. The resource inequalities use a stated floating tolerance of $10^{-11}$. Finite computations diagnose these examples and cannot replace the asymptotic proofs, the continuum of coupling measures, or literature comparison.

The central distinctions in scope remain: Theorem E1 requires unrestricted common/private randomness; Theorem C1 restricts common randomness but gives a finite-mixture mean result; Theorem S2 restricts all randomness to the counted private seed and uses an asymptotic divergence budget. No result in one row silently acquires the assumptions or conclusions of another. The iid counterexample and prefix-length allocation in Part IV are retained as separate consequences under their stated resource assumptions. This manuscript has not undergone external peer review, and the written arguments are not machine-checked proofs.

## References

1. X. Niu, B. Bai, N. Guo, W. Zhang and W. Han. *Rate-Distortion-Perception Trade-Off in Information Theory, Generative Models, and Intelligent Communications*. Entropy **27**(4), 373 (2025). [DOI: 10.3390/e27040373](https://doi.org/10.3390/e27040373). See Section 6.2.1, Conjecture 1; the budget is on the entire block law.

2. N. Saldi, T. Linder and S. Yüksel. *Randomized Quantization and Source Coding With Constrained Output Distribution*. IEEE Transactions on Information Theory **61**(1), 91--106 (2015). [DOI: 10.1109/TIT.2014.2373382](https://doi.org/10.1109/TIT.2014.2373382). Author manuscript: [arXiv:1309.2915v2](https://arxiv.org/abs/1309.2915v2).

3. N. Saldi, T. Linder and S. Yüksel. *Output Constrained Lossy Source Coding With Limited Common Randomness*. IEEE Transactions on Information Theory **61**(9), 4984--4998 (2015). [DOI: 10.1109/TIT.2015.2450721](https://doi.org/10.1109/TIT.2015.2450721). Author manuscript: [arXiv:1411.5767v2](https://arxiv.org/abs/1411.5767v2).

4. A. B. Wagner. *The Rate-Distortion-Perception Tradeoff: The Role of Common Randomness*. [arXiv:2202.04147](https://arxiv.org/abs/2202.04147) (2022). The perfect/near-perfect realism model is the relevant comparison; no publication status is inferred from this preprint citation.

5. Y. Hamdi, A. B. Wagner and D. Gündüz. *Rate-Distortion-Perception Trade-Off With Strong Realism Constraints: Role of Side Information and Common Randomness*. IEEE Transactions on Information Theory **72**(9), 6401--6421 (2026). [DOI: 10.1109/TIT.2026.3702694](https://doi.org/10.1109/TIT.2026.3702694). The compared author version is [arXiv:2507.14825v1](https://arxiv.org/abs/2507.14825v1); version-of-record text is not claimed byte-identical.

6. L. Theis and A. B. Wagner. *A Coding Theorem for the Rate-Distortion-Perception Function*. ICLR 2021 workshop contribution; [arXiv:2104.13662](https://arxiv.org/abs/2104.13662). This is methodological background and is not used as a flagship main-conference benchmark.

7. R. Matsumoto. *Rate-distortion-perception tradeoff of variable-length source coding for general information sources*. IEICE Communications Express **8**(2), 38--42 (2019). [DOI: 10.1587/comex.2018XBL0139](https://doi.org/10.1587/comex.2018XBL0139).

8. R. Nomura. *Optimum Self Random Number Generation Rate and Its Application to Rate Distortion Perception Function*. [arXiv:2311.15220v2](https://arxiv.org/abs/2311.15220v2). Used to check the deterministic-code, general-source formulation; no claim that it studies unrestricted shared randomness.

9. J. Chen, L. Yu, J. Wang, W. Shi, Y. Ge and W. Tong. *On the Rate-Distortion-Perception Function*. IEEE Journal on Selected Areas in Information Theory **3**(4), 664--673 (2022). [DOI: 10.1109/JSAIT.2022.3231820](https://doi.org/10.1109/JSAIT.2022.3231820). Author manuscript: [arXiv:2204.06049v1](https://arxiv.org/abs/2204.06049v1); see Section IV, Definition 4, equation (23), and Theorem 9.

10. L. Yu and V. Y. F. Tan. *Simulation of Random Variables Under Rényi Divergence Measures of All Orders*. IEEE Transactions on Information Theory **65**(6), 3349–3383 (2019). [DOI: 10.1109/TIT.2019.2891363](https://doi.org/10.1109/TIT.2019.2891363). [Author manuscript](https://arxiv.org/pdf/1805.12451); Theorem 9, equation (54), supplies the unassisted negative-order threshold.

11. P. W. Cuff, H. H. Permuter and T. M. Cover. *Coordination Capacity*. IEEE Transactions on Information Theory **56**(9), 4181–4206 (2010). [DOI: 10.1109/TIT.2010.2054651](https://doi.org/10.1109/TIT.2010.2054651). [University-hosted published text](https://www.mit.edu/~medard/Itpaperaward/Coordination%20Capacity.pdf). Theorem 3 and Section VI establish the relevant empirical-coordination and distortion-projection antecedents.

12. R. M. Gray and L. D. Davisson. *Source Coding Theorems Without the Ergodic Assumption*. IEEE Transactions on Information Theory **20**(4), 502–516 (1974). [DOI: 10.1109/TIT.1974.1055248](https://doi.org/10.1109/TIT.1974.1055248). Cited as the classical nonergodic source-coding antecedent, also identified in [13].

13. J. C. Kieffer. *On the Optimum Average Distortion Attainable by Fixed-Rate Coding of a Nonergodic Source*. IEEE Transactions on Information Theory **21**(2), 190–193 (1975). [DOI: 10.1109/TIT.1975.1055348](https://doi.org/10.1109/TIT.1975.1055348). Its introduction and component-integral formulation identify the classical averaging principle; that principle is not claimed as new here.

14. R. Nomura and H. Yagi. *Optimum Achievable Rates in Two Random Number Generation Problems with f-Divergences Using Smooth Rényi Entropy*. Entropy **26**(9), 766 (2024). [DOI: 10.3390/e26090766](https://doi.org/10.3390/e26090766). [Author text](https://arxiv.org/html/2404.11097v2). General-source fixed-f approximation is prior work; its hypotheses and coding operation differ from the joint loss-law problem here.

15. Y. Hamdi, A. B. Wagner and D. Gündüz. *The Rate-Distortion-Perception Trade-off: The Role of Private Randomness*. ISIT 2024. [Author manuscript](https://arxiv.org/html/2404.01111v1). The compared finite-resource theorem uses near-perfect total variation realism; no arbitrary strong-f finite-private-seed endpoint is inferred from it.

