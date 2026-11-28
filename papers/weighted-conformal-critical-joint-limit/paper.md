# Sharp FDR envelopes for weighted conformal BH in rare-weight limits

## Abstract

Weighted conformal p-values are marginally valid under a known covariate shift,
but their common calibration data can change the false discovery rate of the
Benjamini--Hochberg procedure. In the critical rare-weight Poisson experiment,
we prove a sharp envelope over every score placement for any weight
marginal \(\rho\) with finite first and third weighted moments. With
\(K=\int b\,d\rho\), \(V=\int b^2\,d\rho\), \(W=\int b^3\,d\rho\),
and \(s\) deterministic origin alternatives, the actual FDR satisfies
\[
 \sup_{\nu:\,\nu_b=\rho}\operatorname{FDR}_s(\beta,q;\nu)
 =q+\beta^2V C_{s+1}(q)+O_{q,K,V,W}(\beta^3).
\]
Here \(C_{s+1}\) is an explicit Borel--Tanner tail maximum. We give
explicit cubic error bounds independent of the number of rare classes,
all score locations and tie patterns, and \(s\). The result includes
unbounded weights and infinite activity. Its proof combines a compound
Poisson boundary contraction with exact cancellation of cross-group
quadratic terms under the random calibration transport. A concentrated
score configuration gives the matching lower bound and a sharp
second-order nominal-level correction in the limit experiment.

For the original single-atom critical experiment, an exact finite-burst
identity and a Poisson covariance contraction give a sharp expansion of
the actual FDR optimized over every atom location:
\[
 \max_{\ell\ge0}\Psi(a,\beta,\ell;q)
 =q+a\beta^2c_{\lceil(1-q)^{-1}\rceil}(q)
       +O_a\!\left(\beta^3(1-q)^{5/2}\right),\qquad 1/2\le q<1.
\]
The bound is uniform in the threshold boundary layers and all band
scales. Along every joint path \(\beta\downarrow0\), \(q\uparrow1\),
the maximal excess divided by \(a\beta^2(1-q)^{5/2}\) converges to
\(4/(3\sqrt{2\pi})\), with no relative-rate restriction. We identify
the boundary penalty and necessary localization of every near-optimal
sequence. The fixed-level optimization also holds for every \(q\in(0,1)\).
At fixed positive rarity, a separate local high-level theorem retains all
timing effects through one integrable functional.

At finite test count, an all-order duplicate-point transition gives the
complete sign and maximizer structure of the Simes band curvatures and
an exact optimization over strictly interior rare windows. Its limiting
coefficient is \(\Gamma(q)=\sum_{j\ge2}c_j(q)^+\): it equals
\((1-q)/2\) for \(q\le\log2\), is strictly larger for \(q>\log2\),
and is asymptotic to \(1-q\) as \(q\uparrow1\). A complete limit-order
argument transfers this coefficient to finite experiments. The
high-level inequality contradicts the unrestricted constant in the
accessible text of Lim's conjecture, within its stated window regime.
The general process construction needs only \(K<\infty\); the cubic
envelope additionally needs \(W<\infty\). Neither the moment envelope
nor its nominal correction is a new finite-sample guarantee. The
coefficient crossover for growing signals is distinct from a uniform
relative approximation of their actual FDR.

## Overview

Importance weights correct a change in the population from which test
observations are drawn. Each resulting p-value can be valid on its own,
while the shared calibration sample still makes the collection behave
differently under BH. This paper quantifies that difference in a specified
limit where a small proportion of observations carries large weights.

The main result identifies the largest leading FDR increase over every
placement of the scores, for a fixed weight distribution. Its size is the
second weighted moment multiplied by an explicit BH coefficient. The
proof allows different weights to share exactly the same score, and also
allows infinitely many rare classes. A third weighted moment controls the
explicit approximation error. Concentrating the scores at a specified
threshold band attains the leading bound.

A separate theorem describes the critical behavior of a single rare
class as the nominal level approaches one. It controls the actual global
maximum even when the weight scale and the distance to level one approach
zero at unrelated rates. Further results describe finite Simes curvature
and the effect of deterministic origin signals. These conclusions concern
the stated limit experiments and limit orders; their nominal correction
assumes the required moment information.

## Reading guide and notation

The false discovery proportion is the number of rejected true nulls divided
by the total number of rejections, and is zero when there are no rejections.
Its expectation is FDR. Under the global null this is the probability of
at least one rejection. The BH procedure is the **step-up** procedure: it
uses the largest feasible rejection index, even if earlier indices fail.

We write \(n\) for calibration size, \(m\) for test count, \(B\) for the
largest weight, \(q\in(0,1)\) for the nominal level, and
\(\epsilon=1-q\). The distinction between \(\kappa=B/n\) and
\(\beta=mB/n\) is essential. The symbol \(B(z)\), always with a
function argument, denotes the Borel probability generating function.
The finite curvature is \(D_k\); the limiting curvature is \(c_j\).
Part B uses \(D_j^{\rm path}\) for a path deficit, to distinguish it
from finite curvature. The window constant is \(\Gamma(q)\); the local
timing functional in Part H is \(\Theta(a,\beta,x)\).
In Part L, \(\rho\) is the weight marginal, \(\nu\) its joint score-weight
placement, and \(K,V,W\) are its first three weighted moments.

| Part | Object and regime | Precise conclusion |
|---|---|---|
| A--D | Single or finitely many rare atoms; \(m,n,B\to\infty\), \(mB/n\to\beta\) | Full-grid Poisson limit, certified inflation, exact curvature, and a separate bottom-atom large-\(\beta\) limit |
| E--F | Finite \(m\), then \(\kappa\to0\), then \(m\to\infty\) | All-band finite curvature and sharp first coefficient within the strictly interior window family |
| G | \(\beta\to0\), \(q\uparrow1\), moving band; fixed right gap | A simultaneous expansion of the original limit-process FDR with no relative-rate restriction |
| H | Fixed \(a,\beta,x\), \(q\uparrow1\), \((1-q)j\) in a positive compact interval | The full local timing profile, including all multiband calibration realizations |
| I | Integrable rare spectra; then fixed origin signals or a coefficient-level signal crossover | Mean-preserving transport, finite-experiment realization, exact true-FDR response and optimal perturbation band |
| J | Single atom; all locations, \(\beta\to0\), \(q\uparrow1\) at arbitrary relative rates | Sharp global FDR maximum, complete boundary penalty, and localization of near-optimal atoms |
| K | Single atom and origin signals; every fixed \(q\in(0,1)\) | Global optimization of the actual non-null FDR with an absolute error uniform in signal count |
| L | Arbitrary weight marginal with finite first and third moments; every score placement, fixed \(q\) | Sharp moment envelope with explicit cubic error, arbitrary ties and infinite activity, plus a sharp nominal debit in the limit model |

Within a part, equation labels are local to that part or to its named lemma.
Theorem and equation references preserve this convention throughout.

## Proof guide

The general envelope is stated in Theorems L1 and L3. Part I constructs
the limiting random environment and connects it to finite weighted-conformal
experiments. Parts I and K supply the true-FDR insertion formula and its
two-band response. In Part L, the boundary contraction controls each group
of tied scores. Conditioning on earlier calibration groups then cancels
the cross-group quadratic terms while retaining the random shift of each
group. An explicit third-moment remainder and a coupling that preserves
ties complete the passage to arbitrary spectra. The matching configuration
makes the upper coefficient sharp.

Parts G, H and J address the finer single-atom critical scale. The exact
finite-burst identity controls rare calibration events without losing the
factor \(1-q\). A boundary comparison and separate estimates for early
and late threshold bands justify global optimization of the actual
probability. Parts E and F study the different finite-test window regime;
their finite curvature identities and limit order are kept separate from
the critical rare-weight envelope.

The non-null band-response, optimization and signal-count limit results
use deterministic alternative points at the origin. The more general Palm
identity in Theorem I3 allows any finite alternative point configuration
that is conditionally independent of the null process given calibration,
including random alternatives. In these non-null results the functional
is expected false discovery proportion. The parameter \(\beta\)
sets the rare-weight scale in the limiting experiment; the finite-sample
rare-class frequencies and the order of subsequent limits are specified
in the relevant model definitions.

## Relation to existing work

The randomized weighted p-value and weighted conformalized selection are
due to Jin and Candès [JC]. Their author version's Theorem 2.5 and its
technical Theorem A.3 assume weights bounded by a fixed constant; the
growing-test branch also assumes a positive limiting rejection threshold.
Our rare extreme-weight regime is outside those hypotheses. We analyze
ordinary BH and do not claim to introduce a new generally valid selection
procedure or to improve their finite-sample control theorem for WCS.

Bates et al. [BCLRS] prove positive dependence of ordinary conformal
p-values and derive finite-sample FDR control. The issue studied here is
the additional dependence created by rare importance weights, for which
marginal validity alone does not identify the rejection risk. Earlier exact
FDP and least-favorable-configuration work [RV, FZ] makes such calculations
and the use of origin alternatives established subjects. The Borel--Tanner
law [HB] and its connections with multiple-testing counts [YZ] are also
established. Our added claims concern the particular weighted-calibration
transport, exact curvature and perturbation formulas, their sharp band
optimization, and the stated uniform or crossover limits. Poisson mapping,
the Mecke identity [LP], Lagrange inversion, and branching-process tools
are standard ingredients.

The accessible copy of Lim [L] supplies the fixed-m window construction,
duplicate second-difference representation, total-curvature budget and
first-interior-band formula. We reprove the needed window expansion and
finite-experiment transfer in Part E. Part F adds the transition at every
band and multiplicity, exact finite optimization, and the complete
many-test window constant. Its positive-curvature classification resolves
the condition stated as open in that accessible copy. Its high-level
counterexample concerns that copy's unrestricted Conjecture 20. Official
arXiv indexed metadata confirms the title, author and abstract; canonical
PDF byte identity with the inspected mirror has not been verified. The
attribution is limited accordingly. The earlier single-atom joint regime
is not represented as a question explicitly posed verbatim by Lim.

Recent work of Pournaderi [P] concerns weighted conformal empirical-process
limits, estimated weights and efficiency. Its indexed abstract and the
introduction of an identified full-text mirror were inspected. Its
Gaussian and stable empirical-process regimes for a fixed weighting law
are distinct from the triangular rare-weight extreme process and the
unbounded BH rejection grid here. We do not claim a first general weighted
conformal process theory. Pournaderi's earlier training-conditional work
[P2], inspected at the indexed abstract level, already uses a variance
proxy and an inflated nominal level for weighted prediction coverage.
Moment-sensitive error analysis and level adjustment are therefore
established ideas. The specific additional claim in Part L is the sharp
coefficient and matching least-favorable score placement for the full BH
FDR functional in the stated rare-weight limit, with a uniform error
that handles heterogeneous weights and score collisions.
Bai and Jin's OptCS [BJ] addresses adaptive score
construction and data reuse with FDR control, a different inferential
objective. The result here is a structural and quantitative account of
rare-weight BH distortion in the precisely specified experiments.

## Part A. The original single-atom experiment

### A. Triangular model and main result

Fix \(a>0\), \(\ell\ge0\) and a nominal testing level \(q\in(0,1)\). For each \(n,m\), the calibration distribution \(P\) has heavy class mass \(a/n\), with deterministic score \(\ell/m\) and weight \(B\). Its remaining light class has weight \(1\) and a uniform score on \([0,1]\). These are valid for all sufficiently large \(n,m\). The test distribution \(Q\) is the size-biased law \(dQ/dP=w/E_Pw\). Draw \(n\) calibration observations from \(P\) and \(m\) test observations from \(Q\), with all draws independent. All tests are null. Assume \(m,n,B\to\infty\) and \(mB/n\to\beta\in(0,\infty)\). In particular \(B/n\to0\) and \(n/m\to\infty\).

For test score \(v\) and weight \(w\), let \(S\) be the total calibration weight and \(S_{<}(v),S_{=}(v)\) the strict-lower and equal-score calibration weights. With independent \(U\) uniform on \([0,1]\), the randomized oracle \(p\)-value is
\[
p=\frac{S_{<}(v)+U[S_{=}(v)+w]}{S+w}.
\]
Benjamini–Hochberg rejects at least one test precisely when some \(1\le k\le m\) has at least \(k\) values at most \(qk/m\). Under the global null this event has probability equal to the false discovery rate.

**Theorem A1.** Let \(N\) have Poisson law of mean \(a\). Conditional on \(N=r\), let \(\mathcal P_r\) be a Poisson point process on the nonnegative scaled \(p\)-value axis with cumulative intensity
\[
H_r(t)=\min(t,\ell)+\frac{a}{r+1}\min\{(t-\ell)_+,\beta(r+1)\}
                  +(t-\ell-\beta r)_+.
\tag{A.1}
\]
Then
\[
\operatorname{FDR}_{n,m,B}
\longrightarrow
\Psi(a,\beta,\ell;q):=\mathbb E_N\,\Pr\{\exists k\ge1:\mathcal P_N[0,qk]\ge k\mid N\}.
\tag{A.2}
\]
The expectation of \(H_N(t)\) equals \(t\) for every \(t\ge0\). The number of thresholds in (A.2) can be truncated at explicit exponential cost, and the untruncated probability has a finite recursion conditional on \(N=r\).

**Theorem A2.** For fixed \(a,q,\ell\), as \(\beta\downarrow0\),
\[
\begin{array}{ll}
0\le\ell\lt q:&
\Psi=q-\tfrac12(1-q)a\beta^2+O(\beta^3),\\[2mm]
q\le\ell<2q:&
\Psi=q+(1-q)a(e^{-q}-1/2)\beta^2+O(\beta^3).
\end{array}
\tag{A.3}
\]
In the second case, at \(q=\log2\), the first nonzero correction is \(+(1-q)a\beta^3/12+O(\beta^4)\). In particular placement between the first two thresholds is anti-conservative for all sufficiently small positive \(\beta\) whenever \(q<\log2\).

A finite exact certificate also proves \(\Psi(2,1,1;1/2)>0.524\). This is a lower bound on (A.2), hence eventually a strict inflation of the actual triangular sequence.

### A. Conditional convergence at fixed thresholds

Let \(N_n\) be the heavy calibration count. Its law is binomial with parameters \(n,a/n\), and converges to Poisson of mean \(a\). Given \(N_n=r\), put \(L=n-r\) and let \(C_L(v)\) denote the number of light calibration scores below \(v\). Almost surely their scores are distinct and avoid the atom, apart from possible score values with probability zero. Given \(r\), the \(L\) light calibration scores are independent uniforms. For each fixed \(y\ge0\),
\[
\frac{m}{n} C_L(y/m)\ \longrightarrow\ y
\quad\text{in probability given }r.
\tag{A.4}
\]
Its mean converges to \(y\) and its variance is at most \(ym/n\), tending to zero. The test heavy mass is
\[
q_{\mathrm h}=\frac{a B/n}{1+a(B-1)/n},
\qquad m q_{\mathrm h}\to a\beta .
\]

For a heavy test, the scaled \(p\)-value is uniform on an interval whose left endpoint is \(mC_L(\ell/m)/(L+B(r+1))\) and whose width is \(mB(r+1)/(L+B(r+1))\). These converge respectively to \(\ell\) and \(\beta(r+1)>0\) by (A.4) and the scaling. Thus the heavy contribution to \(m\Pr(p\le t/m\mid\text{calibration})\) tends to \(a/(r+1)\,\min((t-\ell)_+,\beta(r+1))\).

For a light test write its uniform score as \(v=y/m\). Its scaled \(p\)-value equals
\[
\frac{m}{L+Br+1}\,[C_L(y/m)+U+Br\,\mathbf1_{\{y>\ell\}}].
\tag{A.5}
\]
Fixing \(y\ne\ell\), this converges in probability, uniformly in the auxiliary \(U\in[0,1]\), to \(y+\beta r\,\mathbf1_{\{y>\ell\}}\). Equation (A.5) is nondecreasing in \(y\) for every \(U\). By bracketing the inverse threshold with two fixed \(y\)'s, the Lebesgue measure in the \(y\)-variable sent to \([0,t]\) therefore tends to
\(\min(t,\ell)+(t-\ell-\beta r)_+\). For clarity, the first term uses \(y\in[0,\ell]\) and brackets \(y=t\) inside that interval. The second uses \(y>\ell\) and brackets \(y=t-\beta r\) there. At either interval endpoint a one-sided bracket gives the same conclusion. This also works when \(r=0\) or \(\ell=0\). The original light score has density \(1/m\) in \(y\in[0,m]\). Multiplying by \(m\) and by the light test mass, which tends to one, yields the light contribution in (A.1).

Consequently, given \(N_n=r\), the conditional distribution functions at any finite set of scaled thresholds, multiplied by \(m\), converge in probability to the values of \(H_r\). Conditional on the entire calibration sample the \(m\) tests are independent with the same law. Counts in finitely many disjoint threshold intervals are multinomial. Their conditional probability generating function converges in probability to that of independent Poisson counts with the corresponding increments of \(H_r\). This follows by raising \(1+\sum_i\pi_i(z_i-1)\) to the power \(m\), with \(m\pi_i\) converging. On \(0\le z_i\le1\) these functions are uniformly bounded, giving the same limit after expectation. The resulting finite-dimensional distribution convergence yields the crossing event for a fixed number of thresholds. Mixing over \(r\) is justified by the binomial-to-Poisson convergence and tightness of the heavy count.

The mean identity follows from the Poisson identity
\[
\frac{a}{r+1}\Pr(N=r)=\Pr(N=r+1)
\]
and \(\min(x,\beta r)+(x-\beta r)_+=x\) for \(x=(t-\ell)_+\). Thus the randomization preserves the mean intensity even though it changes crossing behavior.

### A. A uniform bound beyond a finite prefix

We control all remaining thresholds uniformly in the triangular sequence. First consider the limit process. Formula (A.1) gives \(H_r(t)\le t+a\beta\) for every \(r,t\). For any \(\theta\in(q,1)\), if \(q+a\beta/(K+1)\le\theta\), then at \(k>K\) the count mean is at most \(\theta k\). The Poisson Chernoff bound gives
\[
\Pr\{\exists k>K:\mathcal P_r[0,qk]\ge k\}\le
\frac{(\theta e^{1-\theta})^{K+1}}{1-\theta e^{1-\theta}} .
\tag{A.6}
\]
This is independent of \(r\).

For the finite model fix \(R\) and restrict to the calibration event \(N_n\le R\). Choose \(v_*>1\) such that \(v_* q<1\). At any BH threshold \(t=qk/m\), a light score satisfying \(p\le t\) must have \(C_L(v)\le (S+1)t\), by dropping the nonnegative heavy and auxiliary terms in the numerator. If \(C_L(v_*t)>(S+1)t\), then every such light score has \(v\lt v_*t\), so the conditional light probability is at most \(v_*t\). Given \(N_n=r\le R\), \(C_L(v_*t)\) is binomial with mean \(Lv_*t\) and \(S+1=L+Br+1\). Uniformly over this finite set of \(r\)'s, \((S+1)/L\to1\). Therefore the probability of the exceptional calibration event is at most \(\exp(-c\,nt)\) with a fixed \(c>0\) and all sufficiently large \(n\). This follows from the binomial lower-tail Chernoff bound at a fixed relative deviation. Because \(n/m\to\infty\), it is in particular bounded by \(\exp(-c'k)\), for a fixed \(c'>0\).

The total heavy test probability satisfies \(m q_{\mathrm h}\le C\) eventually for some constant \(C\). Outside the exceptional event at a given threshold, the conditional test count is binomial with mean at most \(v_* qk+C\). For \(k>K\) and \(K\) large enough, this is at most \(\theta' k\) for a fixed \(v_*q<\theta'<1\). Its upper tail at \(k\) is at most \((\theta'e^{1-\theta'})^k\). Summing both exponential bounds over \(k>K\), and adding \(\Pr(N_n>R)\), bounds the probability of any crossing past \(K\). For fixed \(R\) the tail vanishes when \(K\to\infty\) after taking a limit superior in \(n,m,B\). Then \(R\to\infty\) removes the remaining probability. This proves (A.2) from finite-dimensional convergence.

### A. Exact evaluation of the mixture

Conditional on \(N=r\), let \(K=\lceil(\ell+\beta(r+1))/q\rceil\). The increments at all indices after \(K\) are independent Poisson with mean \(q\). Let \(M=\sup_{j\ge0}\sum_{i=1}^j(X_i-1)\), \(X_i\) independent Poisson of mean \(q\). This is finite almost surely by the strong law. Its probability generating function is
\[
G(z)=\mathbb E z^M=\frac{(1-q)(z-1)}{z-\exp(q(z-1))}.
\tag{A.7}
\]
To verify this, split off the first increment: \(M\) has the law of \(\max(0,X_1-1+M')\) for an independent copy \(M'\). Multiplying the generating equation by \(z\) gives
\[
(z-e^{q(z-1)})G(z)=(z-1)\Pr(X_1+M'=0).
\]
The limit at \(z=1\) identifies the last probability as \(1-q\). Formula (A.7) determines each probability by Taylor coefficients, and in particular
\[
g_0=(1-q)e^q,\qquad g_1=g_0(e^q-q-1)
\tag{A.8}
\]
for \(g_i=\Pr(M=i)\).

For \(k=1,\ldots,K\), convolve the distribution of the surviving count at \(k-1\) with the Poisson law of mean \(H_r(qk)-H_r(q(k-1))\), retaining only counts smaller than \(k\). If \(V_{r,K}(j)\) is the resulting probability of count \(j\lt K\) and no prefix crossing, the probability of no crossing at all is
\[
\sum_{j\lt K}V_{r,K}(j)\Pr(M\lt K-j).
\]
This gives an exact finite recursion conditional on \(r\). For approximate evaluation of the unconditional mixture one can truncate \(r\) at \(R\) and the threshold grid at any prefix length. The total omitted crossing probability is at most \(\Pr(\operatorname{Pois}(a)>R)\) plus (A.6).

For the explicit example, a rational certificate truncates to \(N\le14\) and \(k\le36\) at \((a,\beta,\ell,q)=(2,1,1,1/2)\). All interval means are rational. The prefix recursion can be performed with mass at each step multiplied by the exponential of the cumulative mean. This leaves only rational sums of products of \(\lambda^j/j!\). The final conditional noncrossing probability is recovered by multiplication by \(e^{-H_r(qK)}\), which is bounded above by the reciprocal of a finite positive Taylor sum for \(e^{H_r(qK)}\). Upper bounding \(e^a\) by the finite Taylor sum plus a geometric bound on its positive tail similarly lower bounds the retained Poisson weights. The companion program verifies a strict lower bound \(524/1000\), without using a floating-point approximation for the comparison.

### A. The sign at small positive \(\beta\)

Let \(k_0\) be the smallest positive integer for which \(q k_0>\ell\). For \(r\) with \(\beta(r+1)\lt qk_0-\ell\), all thresholds before \(k_0\) are exactly homogeneous, and those at and after \(k_0\) have cumulative mean \(qk+\delta\), where \(\delta=\beta(a-r)\). Only the increment at \(k_0\) is changed, from Poisson mean \(q\) to mean \(q+\delta\). All later increments have mean \(q\). The omitted calibration counts have Poisson tails smaller than any power of \(\beta\). Even replacing the conditional formula by its exponential-polynomial continuation on the omitted counts changes expectations by smaller than any power: for small \(\beta\), use the exponential moment of \(N\) to bound \(\mathbb E[(1+|N|\beta)e^{\beta N}\mathbf1_{\{N>C/\beta\}}]\).

If \(0\le\ell\lt q\), then \(k_0=1\). No rejection requires the first count to be zero followed by \(M<1\). Thus its conditional probability is \(e^{-q-\delta}g_0=(1-q)e^{-\delta}\). Averaging and using \(\mathbb E e^{-\delta}=\exp(a(e^\beta-1-\beta))\) gives the first formula in (A.3).

If \(q\le\ell<2q\), then \(k_0=2\). No rejection requires the first count to be zero, the second count to be zero or one, and the tail to stay below its respective deficit. The conditional probability is
\[
e^{-q}e^{-(q+\delta)}[g_0+g_1+(q+\delta)g_0]
=(1-q)e^{-\delta}(1+\delta e^{-q})
\]
by (A.8). Using \(\mathbb E[\delta e^{-\delta}]=a\beta(1-e^\beta)\exp(a(e^\beta-1-\beta))\) and expanding yields the second formula in (A.3). At \(e^{-q}=1/2\), the quadratic coefficient vanishes, and the no-rejection bracket has cubic coefficient \(-a/12\). This gives the positive cubic correction for false discoveries. The dependence on placement comes from the exact deficit distribution after the affected threshold.

## Part B. Finitely many rare atoms

### B. Model and results

Fix a nominal level \(q\in(0,1)\), an integer \(H\geq1\), scores \(0\leq\ell_1<\cdots<\ell_H<\infty\), and masses \(a_1,\ldots,a_H>0\). Put \(a_\bullet=\sum_i a_i\). For each \(n,m,B\), a calibration observation has weight \(B\) and score \(\ell_i/m\) with probability \(a_i/n\). The remaining class has weight one and a uniform score on \([0,1]\). Test observations have the size-biased version of the calibration law, with Radon–Nikodym derivative \(w/\mathbb E_Pw\). All draws are independent and all tests are null. For each test, form the randomized weighted conformal p-value
\[
p=\frac{S_{<}(v)+U[S_{=}(v)+w]}{S+w},
\]
where \(S\) is the total calibration weight, \(S_{\triangleleft}(v)\) is the indicated strict-lower or equal-score weight, and \(U\) is an independent uniform variable. The Benjamini–Hochberg false discovery rate equals the probability of at least one rejection in this experiment.

Let \(n,m,B\to\infty\) with \(mB/n\to\beta\in(0,\infty)\). Let \(N_1,\ldots,N_H\) be independent Poisson variables with means \(a_i\). Conditional on \(N_i=r_i\), put \(R_i=\sum_{h\leq i} r_h\), \(R_0=0\), and \(s_i=\ell_i+\beta R_{i-1}\). Denote a conditional Poisson process by \(P_{\mathbf r}\), with cumulative intensity
\[
H_{\mathbf r}(t)= t-\sum_{i=1}^H\min\{(t-s_i)_+,\beta r_i\}
   +\sum_{i=1}^H\frac{a_i}{r_i+1}\min\{(t-s_i)_+,\beta(r_i+1)\}.
\tag{B.1}
\]

**Theorem B1.** The false discovery rate converges to
\[
\Psi(\mathbf a,\beta,\boldsymbol\ell;q)
 =\mathbb E_{\mathbf N}\Pr\{\exists k\geq1:P_{\mathbf N}[0,qk]\geq k\mid\mathbf N\}.
\tag{B.2}
\]
Moreover, \(\mathbb EH_{\mathbf N}(t)=t\) for \(t\geq0\).

To state the small-\(\beta\) result, use an independent homogeneous reference process with increment counts \(X_1,X_2,\ldots\), independent Poisson variables with mean \(q\). Write \(S_k^0=\sum_{h\leq k}X_h\), \(A=\{S^0_k\lt k\text{ for all }k\geq1\}\), and \(D_j^{\rm path}=\min_{k\geq j}(k-S^0_k)\). The minimum exists almost surely because \(q<1\). Define
\[
c_j(q)=\tfrac12\{\Pr(A,D_j^{\rm path}=2)-\Pr(A,D_j^{\rm path}=1)\},\qquad
j_i=\min\{j\geq1:qj>\ell_i\}.
\tag{B.3}
\]

**Theorem B2.** With the locations and masses fixed, and after the limit in Theorem B1,
\[
\Psi(\mathbf a,\beta,\boldsymbol\ell;q)
  =q+\beta^2\sum_{i=1}^H a_i c_{j_i}(q)+O(\beta^3)
  \qquad(\beta\downarrow0).
\tag{B.4}
\]
The coefficients admit the finite formula in (B.7) below. The first two are
\[
c_1(q)=-(1-q)/2,\qquad
c_2(q)=(1-q)(e^{-q}-1/2).
\]
For every fixed \(q\in(0,1)\), \(c_j(q)>0\) for all sufficiently large \(j\). More precisely, if \(b_n=\Pr(\operatorname{Pois}(qn)=n)\) then \(c_{n+1}(q)\sim L(q)b_n/n\) for an explicit \(L(q)>0\). In particular, the maximum coefficient for a fixed total rare mass \(a_\bullet\) over all finite configurations with fixed locations is
\(a_\bullet\max_{j\geq1}c_j(q)>0\). It is attained by placing all that mass in one maximizing grid cell, and the search over cells can be stopped by an explicit exponential bound.

The maximization concerns the coefficient for each fixed configuration. The conclusions in (B.4) do not assume a uniform remainder over growing numbers of atoms or moving locations.

### B. Proof of the joint limit

The vector of calibration heavy counts converges from a multinomial array to the independent Poisson vector. Conditional on a fixed count vector, the remaining \(n-R_H\) calibration scores are independent uniforms. If \(C_L(v)\) counts these light scores below \(v\), then
\[
mC_L(y/m)/n\longrightarrow y
\]
in probability on each bounded interval of \(y\), uniformly by the pointwise binomial variance bound \(O(m/n)\), monotonicity and a finite mesh. Here \(n/m\to\infty\). The normalized total calibration weight \(S/n\to1\), and the additional single test weight satisfies \(B/n\to0\).

For a light test of score \(y/m\), the limiting scaled p-value away from the finitely many boundaries is \(y+\beta\sum_{\ell_i\lt y}r_i\). Its contribution to the scaled cumulative intensity is therefore Lebesgue measure outside the disjoint skipped intervals \([s_i,s_i+\beta r_i]\). More formally, the light map has nonnegative increments beyond \(y\). For a fixed finite p-value threshold \(t\), only bounded \(y\) are needed with probability tending to one, by the convergence at any fixed \(y>t+1\) and monotonicity. The conditional cumulative light mass times \(m\) then converges by uniform convergence on that bounded interval and integration of the indicator of the piecewise-linear limiting map. The threshold equality set for this map has Lebesgue measure zero. The heavy test class \(i\) has probability asymptotic to \(a_i\beta/m\) after the size bias. Its scaled p-value tends to a uniform draw from \([s_i,s_i+\beta(r_i+1)]\), as follows directly from the equal-score calibration count. Summing these contributions gives (B.1), allowing overlaps among the heavy test intervals.

Conditionally on the calibration observations, the test p-values are independent identically distributed. Their probabilities in disjoint bounded scaled intervals, multiplied by \(m\), converge to the corresponding increments of \(H_{\mathbf r}\) for a fixed \(\mathbf r\). The conditional multinomial generating function converges to that of independent Poisson counts. This proves convergence of the crossing event through every fixed prefix of the grid, first conditional on \(\mathbf r\) and then averaged over the tight count distribution.

To pass to the full grid, choose \(v_0>1\) with \(qv_0<1\) and restrict the number of heavy calibration observations to at most a fixed \(R\). Write \(t=qk/m\). If \(C_L(v_0t)>(S+1)t\), any light test with p-value at most \(t\) has score below \(v_0t\). The complement of this calibration event has probability at most \(\exp(-c nt)\), uniformly for total heavy count at most \(R\) and all large \(n\). This is the binomial lower-tail bound, since \((S+1)/(n-R_H)\to1\) uniformly on that restriction, whereas \(v_0>1\). Consequently the complement probability is \(O(\exp(-c'k))\). On the calibration event, the conditional mean count of all test p-values at most \(t\) is at most \(qv_0 k+C\), where \(C\) bounds \(ma_\bullet B/n\). The binomial upper-tail bound gives \(O(\exp(-c''k))\) for \(k\) large, with no restriction on \(k\leq m\). The sum over remaining thresholds goes to zero uniformly as the prefix grows. The heavy calibration count restriction can be removed by tightness. In the limiting model, \(H_{\mathbf r}(qk)\leq qk+\beta a_\bullet\) gives the same geometric tail by a Poisson bound. This proves (B.2).

For the mean intensity in (B.1), condition on \(R_{i-1}\). Under the Poisson law with mean \(a_i\), the identity \(a_i\Pr(N_i=r)/(r+1)=\Pr(N_i=r+1)\) makes the expected heavy intensity contribution equal the expected light mass removed at location \(i\). Their sums cancel.

### B. The coefficient from Poisson increments

At all thresholds, on the event
\[
\beta(1+N_1+\cdots+N_H)<\min_i(qj_i-\ell_i),
\]
every heavy interval and light gap caused by atom \(i\) lies between the grid point at or below its score and the next grid point. Thus the conditional intensities have increments \(q+\Delta_j\) at the affected grid points, with
\(\Delta_j=\beta\sum_{i:j_i=j}(a_i-N_i)\), and \(q\) at all other grid points. The \(\Delta_j\)'s are centered and independent across affected grid points; their variances are \(\beta^2\sum_{i:j_i=j}a_i\). One can further require \(\beta(1+\sum_i N_i)\leq q/4\) and take \(\beta a_\bullet\leq q/4\). The discarded event then has probability and polynomial moments smaller than any power of \(\beta\), by a Poisson exponential moment.

Crossing probability as a function of the finitely many perturbed rates is analytic near the vector of constant rates. Indeed, through the last affected grid point the no-crossing count can take only a finite set of paths. Each path probability is a polynomial in the rates multiplied by an exponential, times its fixed subsequent survival probability. Taylor's theorem, independence and the finite third moments of the count variables therefore give the quadratic term \(\frac12\sum_j\mathbb E\Delta_j^2\) times the corresponding second rate derivative. The error from the good event is \(O(\beta^3\mathbb E(1+\sum N_i)^3)\); the omitted event has negligible effect on the full second-order expansion.

For a bounded function of independent Poisson increments, differentiating one rate gives the expectation of the change upon adding a point to that increment. The second derivative uses the second forward difference, by differentiating the Poisson mass function twice. The derivative is valid also for the full crossing indicator since the other increments can first be integrated out. If the unperturbed process already crosses, the second difference is zero. Otherwise adding one or two points at \(j\) crosses exactly if the future deficit \(D_j^{\rm path}\) is at most one or two, respectively. Thus the second derivative at the homogeneous rates equals \(\Pr(A,D_j^{\rm path}=2)-\Pr(A,D_j^{\rm path}=1)\), proving (B.4) once \(\Pr(A)=1-q\).

For the latter identity and to evaluate (B.3), let \(M=\sup_{k\geq0}\sum_{h=1}^k(X_h-1)\) and \(Y=X+M\), with \(X\) an independent Poisson(\(q\)) variable. The law of \(M\) satisfies \(M\stackrel{d}{=}\max(0,Y-1)\). For \(0\lt z<1\), its generating function is
\[
G(z)=\mathbb E z^M=\frac{(1-q)(z-1)}{z-e^{q(z-1)}}.
\tag{B.5}
\]
Indeed \((z-e^{q(z-1)})G(z)=(z-1)\Pr(Y=0)\), and the limit at \(z=1\) gives \(\Pr(Y=0)=1-q\). The event \(A\) requires \(X_1=0\) and no positive subsequent maximum, and hence has probability \(e^{-q}G(0)=1-q\). The distribution of \(Y\) is given by the coefficients of \(e^{q(z-1)}G(z)\).

Fix \(j=n+1\) with \(n\geq1\). For \(1\leq l\leq n\), the prefix survival with deficit \(l\) has probability
\[
\Pr\{S_k^0\lt k\ \text{for }k\leq n,\ S_n^0=n-l\}
=\frac{l}{n}\Pr\{\operatorname{Pois}(qn)=n-l\}.
\tag{B.6}
\]
To see this cycle identity, condition on the total count. An arrival sequence has integer deficit increments at most one and sum \(l\). Extend it periodically with a net increment \(l\) per period. For each integer height the final visit in the bi-infinite path is a good start, since afterwards the path stays strictly above it. Any later dip below would have to return to the level on its way to infinity, because increments upward are at most one. Conversely a cyclic start having strictly positive subsequent partial sums throughout a period is a final visit, by repeated periods with positive drift. The last visits repeat up to translation by \(n\) when the height increases by \(l\), so exactly \(l\) starts within one period are good. Conditional exchangeability of the Poisson increments proves (B.6).

After a surviving prefix of deficit \(l\), the minimum future deficit commencing at \(j=n+1\) is \(l+1-X_{n+1}-M'\), where \(M'\) is the independent maximum of the increments at later times. It follows that for \(h=1,2\),
\[
\Pr(A,D_{n+1}^{\rm path}=h)=
\sum_{l=1}^n \frac{l}{n}
    \Pr\{\operatorname{Pois}(qn)=n-l\}
    \Pr(Y=l+1-h).
\tag{B.7}
\]
For \(j=1\), a surviving path has deficit one at its first step. For \(j=2\), (B.5) gives \(\Pr(Y=1)=(1-q)(e^q-1)\) and \(\Pr(Y=0)=1-q\), which in (B.7) produces the stated value \(c_2\).

### B. Positive late coefficients and finite maximization

Let \(b_n=\Pr(\operatorname{Pois}(qn)=n)\). Factoring \(b_n/n\) in (B.7) gives factors
\[
l q^{-l}\prod_{v=0}^{l-1}(1-v/n)
\]
multiplying \(\Pr(Y=l+1-h)\). They are bounded above by \(l q^{-l}\) and converge to it for fixed \(l\). There exists \(z>1/q\) with \(e^{q(z-1)}\lt z\), since \(\log(1/q)>1-q\) and the inequality is strict at \(z=1/q\). The process \(z^{\sum_{i=1}^k(X_i-1)}\) is a nonnegative supermartingale; optional sampling at a bounded first passage shows \(\Pr(M\geq m)\leq z^{-m}\). Thus \(\mathbb E[(Y+1)q^{-Y}]<\infty\). Dominated convergence in (B.7) yields
\[
L(q)=\lim_{n\to\infty}\frac{n\,c_{n+1}(q)}{b_n}
=\tfrac12\left[q^{-1}\mathbb E((Y+1)q^{-Y})-\mathbb E(Yq^{-Y})\right]>0.
\tag{B.8}
\]
The sign holds for every fixed \(q<1\). Stirling's formula gives
\(b_n/n\sim (2\pi)^{-1/2} n^{-3/2}(q e^{1-q})^n\).

For an explicit stopping rule for the maximum search, set \(\lambda=q e^{1-q}<1\). The event \(A,D_j^{\rm path}\in\{1,2\}\) implies \(S^0_k\geq k-2\) for some \(k\geq j\). The exponential Markov bound with parameter \(\log(1/q)\) gives
\[
|c_j(q)|\leq \frac{q^{-2}\lambda^j}{2(1-\lambda)}.
\tag{B.9}
\]
Evaluate successive coefficients by (B.5) and (B.7) until reaching a positive value, which is guaranteed by (B.8). Once the bound (B.9) is smaller than that positive value, later coefficients cannot maximize. Formula (B.4) then shows that spreading a fixed total rare mass among fixed cells cannot improve on putting it in the maximizing cell.

## Part C. The exact Borel curvature and its maximizing band

For the critical limit of the weighted conformal BH experiment, the known expansion at fixed rare-atom locations is
\[
\Psi=q+\beta^2\sum_i a_i c_{j_i}(q)+O(\beta^3),\qquad j_i=\min\{j\ge1:qj>\ell_i\},\quad 0\lt q<1.
\]
The coefficients use the strict survival event for iid \(\operatorname{Pois}(q)\) increments. We compute their complete sign and maximization structure at all bands.

Let \(T\) be the total progeny of a Poisson(\(q\)) Galton–Watson tree, including its root, with distribution \(\Pr(T=k)=e^{-qk}(qk)^{k-1}/k!\). Put \(\epsilon=1-q\). Then for every integer \(j\ge1\),
\[
c_j(q)=\frac{\epsilon}{q}\sum_{k\ge j}
\left(\epsilon-\frac1k\right)\Pr(T=k).
\tag{C.1}
\]
In particular the maximizing band is \(j=\lceil1/\epsilon\rceil\), except that \(j=1/\epsilon\) and \(j+1\) tie when \(1/\epsilon\) is integer. There is at most one zero in the sequence and a unique transition from negative to positive coefficients, allowing that single zero. At high nominal level,
\[
\max_j c_j(1-\epsilon)\sim\frac{4}{3\sqrt{2\pi}}\,\epsilon^{5/2},
\qquad \epsilon \min\{j:c_j(1-\epsilon)>0\}\longrightarrow \frac13 .
\tag{C.2}
\]
Hence the best location for the small-\(\beta\) coefficient is known without an unbounded band search, at every nominal level. The asymptotic here takes the small-\(\beta\) coefficient first.

**Proof.** Write \(B(z)=E z^T\); recursion gives \(B=z e^{q(B-1)}\). For the homogeneous queue in the critical limit, let \(Y=X+M\) where \(M=\sup_{k\ge0}\sum_{h=1}^k(X_h-1)\), \(X\) is an independent \(\operatorname{Pois}(q)\) variable. Its probability generating function is
\[
J(u)=e^{q(u-1)}\frac{(1-q)(u-1)}{u-e^{q(u-1)}} .
\]
For \(n=j-1\ge1\) the ballot identity for a surviving prefix with deficit \(l\ge1\) gives \(p_{n,l}=(l/n)\Pr(\operatorname{Pois}(qn)=n-l)\). A fresh increment and remaining running maximum give deficit \(l+1-Y\). Therefore \(2c_{n+1}=\sum_l p_{n,l}[\Pr(Y=l-1)-\Pr(Y=l)]\). The same base for \(n=0\) is \(2c_1=-(1-q)\). Lagrange inversion, or the total-progeny cyclic lemma, gives \(p_{n,l}=[z^n]B(z)^l\), with \(p_{n,l}=0\) for \(l>n\). Summing coefficients and using \(J(0)=1-q\) yields
\[
\sum_{n\ge0}c_{n+1}z^n =\frac12(B-1)J(B)
=\frac{1-q}{2}\frac{(B-1)^2}{z-1}.
\]
Thus \(c_{n+1}=(1-q)\{\Pr(T_1+T_2>n)-2\Pr(T>n)\}/2\) for independent copies. Lagrange inversion gives \(\Pr(T_1+T_2=k)=2(k-1)/(qk)\,\Pr(T=k)\), including at \(k=1\). This proves (C.1). The increment \(c_{j+1}-c_j\) has the opposite sign of \(\epsilon-1/j\); it is zero exactly at the integer tie. The sequence starts negative, is strictly positive for \(j>1/\epsilon\) by (C.1), and then decreases strictly to zero. These facts prove the maximizer and sign claims.

For any fixed \(s>0\) and integer \(j\) with \(\epsilon j\to s\), Stirling's formula gives
\[
\epsilon^{-5/2} c_j(1-\epsilon)
\longrightarrow \frac1{\sqrt{2\pi}}
 \int_s^\infty (1-x^{-1})x^{-3/2} dx
=\frac{2}{\sqrt{2\pi s}}\left(1-\frac1{3s}\right).
\]
Indeed \(p_k=(1+O(1/k))(q e^{1-q})^k/(q\sqrt{2\pi} k^{3/2})\); the geometric factor converges to one for \(\epsilon k\) in compact subsets of \((0,\infty)\), while the Riemann sum dominates its tail by an integrable \(C x^{-3/2}\). At maximizing bands \(s=1\), this is (C.2)'s first assertion. Signs for \(s\) just below and just above \(1/3\) and strict increase up to the maximizing bands prove its second.

## Part D. A bottom atom at large critical ratio

The original theorem fixes \(\beta\in(0,\infty)\) in the joint \(m,n,B\) limit. This note subsequently takes \(\beta\to\infty\) with fixed \(a,q\) and with the atom at the bottom (\(\ell=0\)). Put \(x=q(a+1)\) and \(N\sim\operatorname{Pois}(a)\). If \(x\le1\), then
\[
\lim_{\beta\to\infty}\Psi(a,\beta,0;q)=q.
\]
If \(x>1\) is not an integer and \(k=\lfloor x\rfloor\), the limit is
\[
\Pr(N\le k-1)+q\Pr(N\ge k+1)\lt q.
\]
If \(x=k\ge2\) is an integer, the limit is
\[
\Pr(N\le k-1)+q\Pr(N\ge k+1)-\frac{q}{2k}\Pr(N=k-1)\lt q.
\]
The limit order here is after the finite-\(\beta\) point-process theorem. It is not an assertion about arbitrary simultaneous divergences of \(mB/n\).

For fixed \(N=r\ge1\), the intensity up to location \(\beta r\) is the initial homogeneous rate \(a/(r+1)\). The cumulative intensity divided by location reaches its nontrivial peak \((a+1)/(r+1)\) at location \(\beta(r+1)\). Indeed the ratio is \(a/(r+1)\) before \(\beta r\), increases on \((\beta r,\beta(r+1)]\) as \(1+a/(r+1)-\beta r/t\), and is \(1+\beta(a-r)/t\) afterwards. Thus the overall supremum is the maximum of one and \((a+1)/(r+1)\).

If \(x\lt r+1\), the mean at every grid point \(qj\) is at most \(\theta j\) for a fixed \(\theta<1\), uniformly in \(\beta\). The tail Chernoff argument of the Part A applies uniformly. Every fixed prefix converges to the homogeneous experiment with per-index increment mean \(q a/(r+1)<1\), whose crossing probability equals that mean by equations (A.7)–(A.8) with the mean in place of \(q\). If \(x>r+1\), at the nearest grid point to \(\beta(r+1)\) the count mean exceeds its threshold index by a positive multiple of \(\beta\). The Poisson variance is order \(\beta\), so crossing tends to certainty.

Suppose \(x=r+1\), with \(r\ge1\). Put \(j_*=\beta(r+1)/q\). The deterministic deficit at the grid is \(j-H_r(qj)\). On the region \(qj\ge\beta r\), it increases linearly with the distance from \(j_*\) on either side, with slopes in magnitude \(q r/(r+1)\) and \(1-q\). On the region \(qj<\beta r\), the initial homogeneous process has mean \(\lambda=q a/(r+1)<1\) per index. Its crossing beyond any fixed small prefix is bounded exponentially in the prefix length.

After the initial homogeneous region, restrict first to \(j\le C\beta\) for a fixed \(C\) larger than the peak location divided by \(\beta\). The centered Poisson process has variance \(O(\beta)\) at the end of this range. The martingale maximal inequality bounds the probability of centered deviations of order \(\beta^{2/3}\) by \(O(\beta^{-1/3})\). Outside the window \(|j-j_*|\le\beta^{2/3}\), the deterministic deficit is at least a fixed positive multiple of that window width. Hence those outside-window indices do not contribute in the limit. For \(j>C\beta\) choose \(C\) larger if necessary and use \(H_r(qj)\le qj+a\beta\) and a uniform Chernoff bound.

Within the window the centered fluctuations differ from their value at the grid point nearest \(j_*\) by \(o_{\Pr}(\sqrt{\beta})\). This follows by applying the maximal inequality to the forward and backward Poisson increments over a window whose total intensity is \(O(\beta^{2/3})\). The deterministic deficit is nonnegative and is bounded at the nearest grid point. The centered fluctuation at that point, divided by \(\sqrt{\beta}\), converges to a centered normal of positive variance by the Poisson central limit theorem. The crossing chance in the window therefore tends to one half. This event is asymptotically independent of crossings on any fixed initial prefix: conditional on that prefix, the remaining count at the peak is independent and its mean grows linearly in \(\beta\), while the fixed prefix contributes only a bounded-in-probability shift. Taking the prefix length to infinity using the exponential tail, the total conditional crossing probability is \(\lambda+(1-\lambda)/2\).

For \(r=0\), the initial homogeneous rate is \(1+a\), and the limiting crossing probability is \(\min(1,x)\). For \(x<1\), the uniform tail argument applies, because the cumulative intensity divided by location never exceeds \(1+a\). For \(x\ge1\), any fixed prefix of the eventual initial process dominates a homogeneous process of per-index mean \(\lambda<1\) as \(\beta\to\infty\); sending the prefix length to infinity and \(\lambda\uparrow1\) gives crossing probability one.

These conditional limits are bounded by one and can be averaged over \(N\). The identities \(a\Pr(N=r)/(r+1)=\Pr(N=r+1)\) give the three formulas. At integer \(x=k\ge2\), the exceptional component \(r=k-1\) has initial \(\lambda=1-q/k\), and the half-crossing adjustment subtracts \(q\Pr(N=k-1)/(2k)\) from the value on the larger-\(x\) side. For the strict comparison, writing \(p_j=\Pr(N=j)\) and \(S=\Pr(N\le k-1)\) gives
\[
(a-k+1)S\le k p_k-(k-1)p_0
\]
by summing \(a p_j=(j+1)p_{j+1}\). When \(x>k\), this implies \((1-q)S\lt q p_k\). At integral \(x=k\ge2\) the strict inequality follows from the term \((k-1)p_0>0\). Therefore the stated large-\(\beta\) limits with \(x>1\) lie below \(q\).

## Part E. The rare-window model and legitimate limit order

The construction and first-order coefficient in this part are inherited from [L] and are reproved here.

### E. Simes' finite-dimensional polynomial

Fix \(m\ge2\) and \(0\lt q<1\). Write \(t_j=qj/m\), \(t_0=0\). For
\(m\) independent p-values with common CDF \(F\), Simes rejects if, for some
\(1\le j\le m\), at least \(j\) values are at most \(t_j\). It depends
only on \(x_j=F(t_j)\).

Set \(\pi_1=x_1\), \(\pi_i=x_i-x_{i-1}\) for \(2\le i\le m\), and
\(\pi_{m+1}=1-x_m\). Its rejection probability is the polynomial

\[
\psi_m(x)=
\sum_{\substack{c_1+\cdots+c_{m+1}=m\\
                 \exists j\le m:\ \sum_{i\le j}c_i\ge j}}
\frac{m!}{\prod_i c_i!}\prod_i\pi_i^{c_i}.
\tag{W1}
\]

On valid CDF vectors it is in \([0,1]\); it has degree at most \(m\) on
all of \(\mathbb R^m\). The classical independent-uniform Simes identity
gives \(\psi_m(\mathbf t)=q\). Let
\(H_m=\nabla^2\psi_m(\mathbf t)\). For inner-band index
\(1\le k\le m-1\), define

\[
d_k(j)=t_j-\mathbf1\{j\ge k+1\},\qquad
D_k=d_k^{\mathsf T}H_md_k.
\tag{W2}
\]

No classification of the numbers \(D_k\) is needed in the construction or
expansion below.

### E. Admissible windows and an equivalent length constraint

Choose finitely many positive-length windows
\(J_h=(a_h,a_h+\ell_h)\), \(h=1,\ldots,H\), ordered by their left
endpoints, with

\[
[a_h,a_h+\ell_h]\subset(t_{k_h},t_{k_h+1}),
\quad1\le k_h\le m-1,
\quad a_h+\ell_h\lt a_{h+1}.
\tag{W3}
\]

Thus their closures lie strictly inside their bands and successive windows
have a positive gap. The source's phrase “disjoint open intervals” alone permits
touching endpoints; it is not enough to infer distinct heavy score locations.
Condition (W3) supplies the needed strict separation. It does not change any
supremum over window lengths, because windows can be shrunk by an arbitrarily
small amount, or one centered window can be used for each occupied band.

Put

\[
L=\sum_h\ell_h,\qquad
\Omega=\frac{L}{1-L},\qquad
\Xi=1+\Omega=\frac1{1-L},
\]
\[
\omega_h=\Xi\ell_h,\qquad
g_h=\Xi a_h-\sum_{h'\lt h}\omega_{h'}.
\tag{W4}
\]

These are legitimate parameters. The total length satisfies
\(L<(m-1)q/m<1\). The first score is positive,
\(g_{h+1}-g_h=\Xi(a_{h+1}-a_h-\ell_h)>0\), and
\(g_H=\Xi(a_H+\ell_H)-\Omega<1\). In particular
\(0\lt g_1<\cdots\lt g_H<1\) and \(\sum_h\omega_h=\Omega\).

If \(x_k\) is the combined length of windows in band
\((t_k,t_{k+1})\), then

\[
0\le x_k\lt q/m,\qquad L=\sum_{k=1}^{m-1}x_k.
\tag{W5}
\]

Conversely every nonzero vector satisfying (W5) is realized by one centered
window in each band with positive length. Every vector in the closed box
\([0,q/m]^{m-1}\) is a limit of such vectors. Statements about that closed
box are therefore about an approximable supremum, not an assertion that a
strict window can include a grid endpoint.

### E. Original finite weighted-conformal experiment

Fix the windows above and then fix \(\kappa>0\). Define

\[
\lambda_h=\omega_h/\kappa,\qquad
\Lambda=\sum_h\lambda_h=\Omega/\kappa.
\tag{W6}
\]

For an integer \(n>\Lambda\) with \(\kappa n\ge1\), let a calibration
observation have one of the following types:

- Light, with probability \(1-\Lambda/n\): weight one and a uniform score
  on \([0,1]\).
- Heavy type \(h\), with probability \(\lambda_h/n\): weight
  \(\kappa n\) and score \(g_h\).

The \(n\) calibration observations are independent. Each of the \(m\) tests
is drawn independently from the size-biased law
\(dQ_n/dP_n=w/\mathbb E_{P_n}w\), independently of the calibration data.
Its light probability and heavy-type probabilities are respectively

\[
\pi_{L,n}=\frac{1-\Lambda/n}{\Xi_n},\qquad
\pi_{h,n}=\frac{\omega_h}{\Xi_n},\qquad
\Xi_n=1+\Omega-\Lambda/n.
\tag{W7}
\]

The weight ratio is \(B=\kappa n\). This is an actual weighted-conformal
model with a distribution allowed to depend on \(n\). To represent it as a
selection problem, use a covariate carrying the type and light score, let
\(Y\) equal that score deterministically, set \(V(x,y)=y\), and take the
selection threshold \(c(x)=Y(x)\). Every test is then null. Equivalently,
all tests may be inliers from \(Q_n\) in the outlier-detection interpretation.

For a test score \(v\), test weight \(w\), and an independent
\(U\sim\operatorname{Unif}(0,1)\), use the randomized p-value

\[
p=\frac{\sum_{i=1}^n w_i\mathbf1\{v_i\lt v\}
       +U\{w+\sum_{i=1}^n w_i\mathbf1\{v_i=v\}\}}
       {w+\sum_{i=1}^n w_i}.
\tag{W8}
\]

Given the calibration sample, these test p-values are iid. If their conditional
CDF is \(F_{n,D}\), the all-null false discovery rate is exactly

\[
\operatorname{FDR}_{n,m,\kappa}(J)
=\mathbb E\psi_m\big(F_{n,D}(t_1),\ldots,F_{n,D}(t_m)\big).
\tag{W9}
\]

For completeness, each individual p-value is marginally uniform. Conditional
on the unordered calibration-plus-one-test multiset, the distinguished test
index has probability proportional to its weight. A score tie group is
therefore chosen with probability equal to its total weight divided by the
overall weight. Formula (W8) then distributes uniformly over the corresponding
weighted rank interval. The tie intervals partition \([0,1]\), proving the
claim and hence \(\mathbb EF_{n,D}(t)=t\).

### E. The fixed-parameter Poisson limit

Let \(N_h\) be independent Poisson variables with means \(\lambda_h\), and
write

\[
K_h=\kappa N_h,\qquad K=\sum_hK_h,\qquad
K_{\lt h}=\sum_{h'\lt h}K_{h'}.
\]

Conditional on \(N=(N_1,\ldots,N_H)\), a light test has score-to-p-value map

\[
f_N(u)=\frac{u+\sum_{h:g_h\lt u}K_h}{1+K},\qquad0\le u\le1.
\tag{W10}
\]

A heavy test of type \(h\) is uniform on an interval with endpoints
\(\alpha_h\) and \(\alpha_h+\beta_h\), where

\[
\alpha_h=\frac{g_h+K_{\lt h}}{1+K+\kappa},\qquad
\beta_h=\frac{K_h+\kappa}{1+K+\kappa}>0.
\tag{W11}
\]

The limiting test CDF and all-null FDR are

\[
F_N(t)=\frac1\Xi\operatorname{Leb}\{u\in[0,1]:f_N(u)\le t\}
 +\sum_h\frac{\omega_h}{\Xi}
 \operatorname{clip}_{[0,1]}\frac{t-\alpha_h}{\beta_h},
\tag{W12}
\]
\[
\Phi_{m,J}(\kappa)=\mathbb E\psi_m(F_N(t_1),\ldots,F_N(t_m)).
\tag{W13}
\]

For every fixed \((m,q,J,\kappa)\),

\[
\lim_{n\to\infty}\operatorname{FDR}_{n,m,\kappa}(J)
=\Phi_{m,J}(\kappa).
\tag{W14}
\]

Here is a direct verification. The heavy calibration count vector is
multinomial with cell probabilities \(\lambda_h/n\). Couple each calibration
trial to independent Poisson counts of these means. The one-trial total
variation error is at most \((\Lambda/n)^2\), so the count vector can be
coupled to \(N\) with error at most \(\Lambda^2/n\). Conditional on matching
counts, the remaining light scores form a sample of size
\(L_n=n-\sum_hN_h\) from the uniform distribution. They can be taken from
one infinite uniform sequence.

Let \(C_{L_n}(u)\) count these light scores below \(u\). Almost surely,
\(L_n/n\to1\) and \(\sup_u|C_{L_n}(u)/n-u|\to0\). For a light test,
formula (W8) is

\[
\frac{C_{L_n}(u)+n\sum_{h:g_h\lt u}K_h+U}{L_n+nK+1},
\]

which converges to (W10). For a heavy test of type \(h\), it is

\[
\frac{C_{L_n}(g_h)+nK_{\lt h}+nU(K_h+\kappa)}{L_n+nK+n\kappa},
\]

which converges to (W11). The type probabilities converge to
\(1/\Xi\) and \(\omega_h/\Xi\). The map (W10) is strictly increasing;
its uniform input therefore has no point masses, even though the map has
jumps. The heavy conditional laws are also continuous. Thus every fixed
\(t_j\) is a continuity point of (W12), and the conditional CDF vectors
converge in probability. Applying the bounded polynomial (W1) proves (W14).
The same argument with a single threshold proves \(\mathbb EF_N(t)=t\).

The claim is not a fixed-population assertion: \(P_n\) has heavy probabilities
\(\lambda_h/n\) and weights \(\kappa n\).

### E. Grid stability and the exactly affine CDF perturbation

Now let \(\kappa\downarrow0\), holding \((m,q,J)\) fixed. By (W6),
\(\mathbb EK_h=\omega_h\). Put \(\Delta_h=K_h-\omega_h\).

When \(K_h=\omega_h\) and \(\kappa=0\), both the heavy interval in
(W11) and the light-map gap

\[
\left[\frac{g_h+K_{\lt h}}{1+K},
       \frac{g_h+K_{\lt h}+K_h}{1+K}\right]
\tag{W15}
\]

equal \([a_h,a_h+\ell_h]\). There are finitely many intervals, each a
positive distance from every grid threshold. Continuity of their endpoints
therefore supplies \(\delta>0\) and \(\kappa_0>0\) such that on

\[
G_\kappa=\{\max_h|\Delta_h|\le\delta\},\qquad0<\kappa\le\kappa_0,
\]

all of (W11) and (W15) remain inside their designated bands. Decrease
\(\delta\) so that \(\delta<\min_h\omega_h\). Poisson Chernoff bounds give
\(\Pr(G_\kappa^c)\le2H e^{-\gamma/\kappa}\) for some \(\gamma>0\),
since both rate functions

\[
(\omega_h+\delta)\log(1+\delta/\omega_h)-\delta,
\qquad
(\omega_h-\delta)\log(1-\delta/\omega_h)+\delta
\]

are strictly positive. These constants depend on the fixed windows, including
their distance from the band edges.

On \(G_\kappa\), a heavy cell contributes its full mass \(\ell_h\) at
threshold \(t_j\) exactly when \(k_h\lt j\). The light inverse has no grid
threshold in a jump gap, so its corresponding score is
\(t_j(1+K)-\sum_{k_h\lt j}K_h\). Substitution in (W12), followed by the
identities in (W4), gives the exact relation

\[
F_N(t_j)-t_j
=(1-L)\sum_h\Delta_h
 \{t_j-\mathbf1\{k_h\lt j\}\},
\]
\[
\mathbf F_N-\mathbf t=(1-L)\sum_h\Delta_h d_{k_h}.
\tag{W16}
\]

It is exact on the stable-grid event, rather than merely a derivative
approximation. Both the heavy interval and the light gap must be controlled;
checking only one of them would not establish (W16).

### E. First-order coefficient and an O(kappa squared) remainder

For the independent centered variables \(\Delta_h\),

\[
\mathbb E\Delta_h=0,\qquad
\mathbb E\Delta_h^2=\kappa\omega_h,\qquad
\mathbb E\Delta_h^3=\kappa^2\omega_h,
\]
\[
\mathbb E\Delta_h^4=3\kappa^2\omega_h^2+\kappa^3\omega_h.
\tag{W17}
\]

More generally a centered moment of integer order \(r\ge2\) is
\(O(\kappa^{\lceil r/2\rceil})\) at fixed \(\omega_h\). Indeed its
cumulants of order \(a\ge2\) are \(\omega_h\kappa^{a-1}\), and moment
partitions contain no singleton blocks. Independence then implies that each
mixed monomial of total degree at least three either has zero expectation or
expectation \(O(\kappa^2)\).

Apply the finite polynomial (W1) to the affine vector in (W16). Its linear
expectation is zero. Independence eliminates mixed quadratic terms, leaving

\[
\frac12(1-L)^2\kappa\sum_h\omega_h
    d_{k_h}^{\mathsf T}H_md_{k_h}
=\frac12\kappa(1-L)\sum_h\ell_hD_{k_h}.
\tag{W18}
\]

The finitely many terms of degree at least three contribute \(O(\kappa^2)\)
by the signed moment calculation. Merely bounding an absolute third moment
would give a weaker remainder, so the cancellation is relevant.

To remove the restriction to \(G_\kappa\), compare the actual bounded
rejection probability with the polynomial in \(\Delta\). On its complement,
the first is bounded by one. Every fixed polynomial monomial has an
exponentially small truncated expectation by Cauchy–Schwarz, the exponential
probability bound, and a bounded moment of twice its degree. Thus changing
the expectations on the exceptional set costs \(O(e^{-\gamma' /\kappa})\)
for some \(\gamma'>0\). We obtain

\[
\Phi_{m,J}(\kappa)
=q+\kappa A_m(J)+O_{m,q,J}(\kappa^2),
\qquad
A_m(J)=\frac12(1-L)\sum_h\ell_hD_{k_h}.
\tag{W19}
\]

The constants are not uniform as the windows approach a threshold, as their
number or \(m\) grows, or as \(q\) varies. No such uniformity is used below.
The proof of (W19) uses only the Simes polynomial and elementary Poisson
moments. It does not use the new finite-m curvature formula, its signs, the
knapsack optimization, or the limit \(\Gamma(q)\), so invoking (W19) in their
proofs introduces no circularity.

By (W5), continuity, and one-window-per-band realization, (W19) also proves the
exact identification of the window-family supremum:

\[
\sup_J A_m(J)
=\max_{0\le x_k\le q/m}
\frac12\left(1-\sum_kx_k\right)\sum_kx_kD_k.
\tag{W20}
\]

This is a supremum of coefficients. It does not exchange the window supremum
with a uniform-in-window remainder or a finite-\(\kappa\) supremum.

### E. Finite-n transfer: the exact quantifiers

For every fixed \((m,q,J)\) and every \(\varepsilon>0\), there is a
\(\kappa_0>0\) such that for every \(0<\kappa\le\kappa_0\), there is
an integer \(n_0=n_0(m,q,J,\kappa,\varepsilon)\) with, for every
\(n\ge n_0\),

\[
\left|\operatorname{FDR}_{n,m,\kappa}(J)
       -q-\kappa A_m(J)\right|\le\varepsilon\kappa.
\tag{W21}
\]

Proof: first use (W19) to make its remainder at most
\(\varepsilon\kappa/2\), then at that fixed \(\kappa\) use (W14) to
make the finite-\(n\) error at most \(\varepsilon\kappa/2\). Increase
\(n_0\) to ensure \(n>\Lambda\) and \(\kappa n\ge1\).

An explicit partial quantitative bound is available for the heavy-count
coupling alone:

\[
\Pr\{N^{(n)}\ne N\}\le\frac{\Lambda^2}{n}
=\frac{\Omega^2}{\kappa^2 n}.
\tag{W22}
\]

Making this particular upper bound \(o(\kappa)\) is ensured by
\(n\kappa^3\to\infty\), with the fixed-window constant \(\Omega\).
This is not asserted necessary for the actual coupling error. That scaling by
itself is not a proved bound for all
other empirical-CDF and grid-stability errors. Neither (W14) nor (W21)
asserts a universal rate or a theorem along every sequence
\(B_n/n\to0\). Only the displayed pointwise transfer is inherited and
needed.

For windows chosen separately at each \(m\), the precise iterated expression
is

\[
\lim_{m\to\infty}\lim_{\kappa\downarrow0}\lim_{n\to\infty}
\frac{\operatorname{FDR}_{n,m,\kappa}(J_m)-q}{qm\kappa}
=\lim_{m\to\infty}\frac{A_m(J_m)}{qm},
\tag{W23}
\]

whenever the right limit exists. The innermost limit freezes
\((m,q,J_m,\kappa)\); the next freezes \((m,q,J_m)\). Strict-window
approximations are chosen before taking these limits.

### E. A diagonal of actual finite experiments in the linear regime

The iterated limits also produce finite examples with
\(mB/n\to0\), without assuming unproved uniform convergence.

Fix \(q\), let \(m_l\to\infty\), and choose an admissible, strictly
separated window configuration \(J_l\) for each \(m_l\). Suppose
\(A_{m_l}(J_l)/(qm_l)\to C\). Let \(\epsilon_l\downarrow0\).
For each \(l\), the fixed-configuration expansion permits a choice
\(\kappa_l>0\) so small that

\[
m_l\kappa_l\le1/l,\qquad
|\Phi_{m_l,J_l}(\kappa_l)-q-\kappa_l A_{m_l}(J_l)|
\le\epsilon_l qm_l\kappa_l.
\]

At that fixed positive \(\kappa_l\), choose \(n_l\) sufficiently large
that the model probabilities and weights are valid and

\[
|\operatorname{FDR}_{n_l,m_l,\kappa_l}(J_l)
  -\Phi_{m_l,J_l}(\kappa_l)|
\le\epsilon_l qm_l\kappa_l.
\]

One may additionally impose \(n_l\ge l/\kappa_l\), so
\(B_l=\kappa_ln_l\ge l\). Then

\[
\frac{B_l}{n_l}=\kappa_l\to0,\qquad
\frac{m_lB_l}{n_l}\to0,\qquad
\frac{\operatorname{FDR}_{n_l,m_l,\kappa_l}(J_l)-q}
     {qm_lB_l/n_l}\longrightarrow C.
\tag{W24}
\]

This is an existence construction: \(n_l\) may grow as quickly as needed.
It proves the relevant lower bound or counterexample among original finite
weighted-conformal experiments. It is not a convergence-rate result and says
nothing about arbitrary predetermined joint sequences.

In particular, if the new curvature analysis constructs window coefficients
with a limit exceeding \((1-q)/2\) for a fixed \(q>\log2\), (W24)
transfers that strict excess to a valid linear-regime sequence. The source's
global-null conjecture, if interpreted as an upper constant for every such
configuration and every level, then fails already for these windows. The
transfer does not require a new upper bound for general score laws, nor an
extension of (W19) to windows crossing thresholds.

## Part F. Finite curvature and the sharp window coefficient

### F. Exact transitions for duplicated points

Fix an integer \(m\geq2\) and \(0\lt q<1\). Put \(t_j=qj/m\),
\(t_0=0\). Band \(j\leq m\) is \((t_{j-1},t_j)\), and band
\(m+1\) is \((q,1)\). For \(1\leq r\leq m\), let \(a_r(j)\)
be the rejection probability of Simes' global test on \(m-r\) independent
uniform p-values and \(r\) identical fixed p-values in band \(j\).
The particular point in that band does not matter. Set \(a_0(j)=q\).

**Theorem F1 (all-order duplicate transition).** If \(j\geq r\),

\[
a_r(j)-a_r(j+1)
=\frac rj(1-q){m-r\choose j-r}
 t_j^{j-r}(1-t_j)^{m-j-1}.                 \tag{F1}
\]

If \(j\lt r\), the difference is zero. The formula includes \(j=m\):
its exponent \(-1\) is legitimate because \(q<1\). Also
\(a_r(m+1)=q(m-r)/m\).

**Proof.** Moving all fixed points from band \(j\) to band \(j+1\)
changes only the count at threshold \(t_j\). For rejection to be lost,
every other threshold must fail. Let \(b\) be the number of background
uniform points at most \(t_j\). The threshold that is lost requires
\(b+r\geq j\). If \(j\lt m\), failure at threshold \(j+1\) requires
\(b+r\lt j+1\); if \(j=m\), the bound \(b\leq m-r\) does the same job.
Thus necessarily \(b=j-r\). If \(j\lt r\), threshold \(r\) rejects in
both configurations, proving the zero case.

Condition on \(b=j-r\). The lower \(j-r\) uniform points, after
rescaling by \(t_j\), are independent uniforms. To avoid all earlier
thresholds their order statistics must exceed \(i/j\),
\(1\leq i\leq j-r\). By the classical uniform Simes identity
\(\Pr\{U_{(i)}>ic,1\leq i\leq n\}=1-nc\), valid when
\(0\leq nc\leq1\), this event has probability \(r/j\).
There are \(m-j\) upper points. Conditional on being above \(t_j\),
their rescaled order statistics must exceed
\(qi/[m(1-t_j)]\), for \(1\leq i\leq m-j\). Their survival
probability is
\(1-(m-j)q/[m(1-t_j)]=(1-q)/(1-t_j)\).
The upper and lower conditional samples are independent. Multiplying
these probabilities by the binomial probability of \(b=j-r\)
gives (F1), also when either sample is empty. Finally, points above \(q\)
cannot be rejected; applying the same uniform identity to \(m-r\)
uniforms at level \(q(m-r)/m\) proves the terminal value. \(\square\)

The uniform Simes identity is an established input, not a new claim.
It is the exact independent-uniform case of Simes (1986),
DOI 10.1093/biomet/73.3.751; the equivalent linear order-statistic
identity is also used in Lim's Appendix D.

### F. Every finite-m curvature, its sign, and its maximizer

Let \(\psi(F_1,\ldots,F_m)\) be the Simes rejection probability of
\(m\) iid p-values whose CDF at \(t_i\) is \(F_i\). It is a polynomial
in the interval masses. For a point \(u\) in band \(k+1\), define
\(d_k(i)=t_i-\mathbf1\{u\leq t_i\}\) and
\(D_k=d_k^T\nabla^2\psi(t)d_k\), \(0\leq k\leq m\).
Expanding the iid mixture \((1-z)\operatorname{Unif}+z\delta_u\)
at \(z=0\) gives

\[
D_{j-1}=m(m-1)\{a_2(j)-2a_1(j)+q\}.                 \tag{F2}
\]

The sign of \(d_k\) does not affect its quadratic form. In particular,
\(D_0=-m(m-1)(1-q)\) and \(D_m=0\).

Put \(\theta_m=1-q+q/m\). Define, for \(1\leq j\leq m\),

\[
W_{m,j}=\frac{2m^2(1-q)}q\frac1j{m-1\choose j-1}
t_j^{j-1}(1-t_j)^{m-j-1}>0.
\]

**Theorem F2 (complete finite-m classification).**

\[
D_{j-1}-D_j=W_{m,j}(\theta_m-1/j),\qquad
D_k=\sum_{j=k+1}^m W_{m,j}(\theta_m-1/j).           \tag{F3}
\]

The sequence \(D_0,\ldots,D_m\) first increases and then decreases.
If \(1/\theta_m\) is not an integer, its unique maximum is at
\(k=\lfloor1/\theta_m\rfloor\). If \(J=1/\theta_m\) is an
integer, exactly \(k=J-1,J\) maximize it. It has a negative prefix,
possibly a single zero before its maximum, and a strictly positive suffix
through \(D_{m-1}\), followed by \(D_m=0\). In particular,

\[
\{D_k>0\text{ for every }1\leq k\leq m-1\}
\quad\Longleftrightarrow\quad D_1>0.                \tag{F4}
\]

For \(m\leq5\), (F4) holds for every \(q\in(0,1)\). For \(m\geq6\),
it holds exactly when

\[
q\lt q_m:=m(1-2^{-1/(m-2)}).                            \tag{F5}
\]

At \(q=q_m\), only \(D_1\) among the interior curvatures is zero.
For \(q>q_m\), the interior sequence has a nonempty negative prefix
followed by a positive suffix, allowing one zero between them.

**Proof.** Substitute (F1), with \(r=1,2\), in the difference of
(F2). For \(j\geq2\), use
\({m-2\choose j-2}/{m-1\choose j-1}=(j-1)/(m-1)\)
and \(t_j=qj/m\); after factoring, the remaining factor is
\(1-q+q/m-1/j\). At \(j=1\) the \(r=2\) transition is zero
and the same formula follows directly. This proves the first formula in
(F3); summing to \(D_m=0\) proves the second.

Since \(1/m<\theta_m<1\), the factor \(\theta_m-1/j\)
changes sign at precisely the stated reciprocal. All prefactors are
strictly positive. The claimed monotonicity and possible single tie follow.
After the maximum, every backward tail sum in (F3) is strictly positive.
The increasing part can cross zero at most once. This proves (F4).
The first transition gives, including \(m=2\),

\[
D_1=m(m-1)(1-q)\{2(1-q/m)^{m-2}-1\}.              \tag{F6}
\]

For \(m=2\) the braces equal one. For \(3\leq m\leq5\),
\((1-1/m)^{m-2}>1/2\). For \(m\geq6\), the strictly decreasing
function of \(q\) in the braces vanishes at (F5), with \(q_m<1\).
One way to check the last assertion uniformly is that
\((1-1/m)^{m-2}\) is decreasing in real \(m\geq3\):
with \(x=1/m\), its derivative has sign
\(\log(1-x)+x(1-2x)/(1-x)<0\), using
\(\log(1-x)<-x\). At \(m=6\) it is \((5/6)^4<1/2\).
The sign statements now follow. \(\square\)

Equation (F6), the duplicate representation (F2), and the budget identity
\(\sum_{k=1}^{m-1}D_k=m(m-1)(1-q)\) were already given in Lim's
accessible Appendix D. The all-order transition (F1), the complete
adjacent formula (F3), and its full sign/optimizer classification are the
new assertions used here. In particular this settles the positive-curvature
condition stated as open in that accessible text, without treating its
known failure for high \(q\) as a new discovery.

### F. Exact optimization in the strictly interior window family

Consider the rare-window Poisson experiment described and justified in
Part E. Each window is contained strictly
inside one band, and closed windows may be required to be separated by
positive gaps. If \(x_k\) is the total window length in interior band
\(k+1\), \(c=q/m\), and \(L=\sum_kx_k\), its first coefficient
in \(\kappa=B/n\downarrow0\), at fixed \(m\) and fixed windows, is

\[
\frac12(1-L)\sum_{k=1}^{m-1}x_kD_k.                  \tag{F7}
\]

The length constraints are \(0\leq x_k\lt c\); all points in the closed
box \([0,c]^{m-1}\) can be approached by admissible windows. A top-band
window has curvature zero and a bottom-band window has negative curvature.
Removing either weakly improves every positive objective. Define

\[
\Lambda_m(q):=\max_{0\leq x_k\leq c}
  \frac12\left(1-\sum_kx_k\right)\sum_kx_kD_k .        \tag{F8}
\]

This maximum over the closure equals the supremum over the actual window
family. It is positive, since \(D_{m-1}>0\). Windows of zero length are
simply omitted; positive lengths smaller than \(c\) can be placed
strictly inside their bands. Thus (F8) is an arbitrarily approximable supremum, without
assuming the expansion applies to windows that touch a threshold.

**Theorem F3 (finite exact optimizer).** Sort the positive curvatures as
\(d_1\geq\cdots\geq d_p>0\), and put \(S_h=\sum_{i=1}^hd_i\),
\(S_0=0\). For \(h=0,\ldots,p-1\), set

\[
L_h=\operatorname{clip}_{[hc,(h+1)c]}
\frac{1+hc-cS_h/d_{h+1}}2,
\quad
f_h(L)=\frac12(1-L)\{cS_h+d_{h+1}(L-hc)\}.
\]

Then \(\Lambda_m(q)=\max_{0\leq h\lt p}f_h(L_h)\).
An optimizer assigns full length \(c\) to its \(h\) largest
curvatures, a remaining length \(L_h-hc\) to the next, and zero to
the rest. Ties allow equivalent allocations.

**Proof.** Since \((m-1)c<1\), any negative-curvature length can be
removed to increase both factors of a positive objective. Zero-curvature
length can be removed as well. At fixed \(L\), exchanging length from
a smaller to a larger curvature cannot reduce the second factor. This is
the fractional-knapsack solution: on \([hc,(h+1)c]\) the maximum
weighted sum is \(cS_h+d_{h+1}(L-hc)\). Its product with \((1-L)/2\)
is the strictly concave quadratic \(f_h\). Its stationary point is
the displayed value, and clipping treats both endpoints, including all
capacities filled at \(L=pc\). Maximizing over the finitely many
segments proves the result. \(\square\)

### F. The exact many-test window constant

Let \(T\) have the Borel law
\(p_j(q)=e^{-qj}(qj)^{j-1}/j!\), and write \(\epsilon=1-q\).
The preceding joint-limit work established the curvature

\[
c_j(q)=\frac{\epsilon}{q}\sum_{v\geq j}
 (\epsilon-1/v)p_v(q),\qquad j\geq1.                 \tag{F9}
\]

**Theorem F4 (sharp window constant and high-level obstruction).** At
every fixed \(q\in(0,1)\),

\[
\lim_{m\to\infty}\frac{\Lambda_m(q)}{qm}
=\Gamma(q):=\sum_{j\geq2}c_j(q)^+.                  \tag{F10}
\]

Here \(z^+=\max(z,0)\). The series is absolutely convergent. Moreover,

\[
\Gamma(q)=\frac{1-q}{2}\quad(0\lt q\leq\log2),\qquad
\Gamma(q)>\frac{1-q}{2}\quad(\log2\lt q<1),             \tag{F11}
\]

and \(\Gamma(q)/(1-q)\to1\) as \(q\uparrow1\).
In particular, the unconditional value \((1-q)/2\) proposed for all
global-null configurations in the accessible text's Conjecture 20 cannot
hold for every \(q\), already within its strictly interior window family.
This counterexample uses the source's iterated linear-regime limits. It
does not assert an upper bound for arbitrary score laws.

**Proof: finite-to-Poisson curvature.** Fix \(j\) and \(r=1,2\).
The first finitely many band counts of the \(m-r\) uniform background
converge to independent Poisson(\(q\)) increments. A forced count \(r\)
starting at band \(j\) gives the corresponding Poisson crossing event.
For a uniform tail estimate, put \(\lambda=qe^{1-q}<1\). Exponential
Markov inequality with exponent \(\log(1/q)\) gives

\[
\Pr\{\operatorname{Bin}(m-r,qk/m)\geq k-r\}
\leq q^{-r}\lambda^k,
\quad 1\leq k\leq m.                                \tag{F12}
\]

It follows by a union bound that moving the forced points from band \(j\)
to above \(q\) changes rejection by at most
\(q^{-r}\lambda^j/(1-\lambda)\). Thus

\[
\frac{|D_{j-1}|}{m^2}
\leq \frac{q^{-2}+2q^{-1}}{1-\lambda}\lambda^j,       \tag{F13}
\]

where we used (F2) minus its zero terminal value. The same estimate
allows the crossing limit to extend from a finite grid to the entire grid.
More directly, for each fixed \(j\),
\(W_{m,j}/(2m^2)\to(\epsilon/q)p_j(q)\).
The bound (F13) applied to \(D_{j-1}-D_j\) gives a summable
geometric bound on all adjacent differences. Dominated convergence in
the tail sum (F3) therefore gives
\(D_{j-1}/(2m^2)\to(\epsilon/q)\sum_{v\geq j}
(\epsilon-1/v)p_v(q)=c_j(q)\), without differentiating a limit.

By capacity alone,
\(\Lambda_m/(qm)\leq\sum_{k=1}^{m-1}D_k^+/(2m^2)\).
Dominated convergence using (F13) makes this upper bound tend to
\(\Gamma(q)\). Conversely, choose any fixed finite set of bands with
positive limiting curvature and fill their capacities in the closure.
Their total length is \(O(1/m)\); the factor \(1-L\) tends to one.
The lower limit is therefore at least the sum of the corresponding
\(c_j^+\). Increasing the finite set proves (F10).

**Proof: the level transition.** Summing (F9) absolutely and using
\(\mathbb ET=1/\epsilon\) gives

\[
\sum_{j\geq1}c_j
=\frac{\epsilon}{q}\sum_{v\geq1}(\epsilon v-1)p_v=0.
\]

The prior exact curvature classification, also immediate from (F9), says
the sequence starts negative, increases to one maximum and then decreases
through positive values to zero, with at most one zero before the maximum.
Since \(c_1=-\epsilon/2\) and
\(c_2=\epsilon(e^{-q}-1/2)\), all \(c_j,j\geq2\) are nonnegative
exactly when \(q\leq\log2\). Thus \(\Gamma\) equals the total
magnitude of all negative coefficients, proving (F11). More explicitly,

\[
\Gamma(q)\geq- c_1(q)-c_2(q)
=\epsilon(1-e^{-q})>\epsilon/2\quad(q>\log2).        \tag{F14}
\]

This exhibits the obstruction without numerical optimization.

**Proof: near-unit level.** Applying positive parts termwise in (F9),

\[
\Gamma(q)=\sum_j(-c_j)^+
\leq\frac{\epsilon}{q}\sum_{v\geq1}(1-\epsilon v)^+p_v
\leq\epsilon/q.                                     \tag{F15}
\]

For every fixed \(j\), as \(q\uparrow1\),
\(c_j/\epsilon\to-\sum_{v\geq j}p_v(1)/v\).
To justify this, the \(\epsilon\)-part is bounded by \(\epsilon\)
and \(p_v(q)/v\leq C v^{-5/2}\) for \(q\geq1/2\).
Therefore for every fixed \(J\),

\[
\liminf\frac{\Gamma(q)}\epsilon
\geq\sum_{j=1}^J\sum_{v\geq j}\frac{p_v(1)}v.
\]

The critical Poisson branching process becomes extinct almost surely,
so \(\sum_vp_v(1)=1\). Letting \(J\to\infty\), Tonelli makes the
right side tend to one. Together with (F15) this proves the last claim.
\(\square\)

### F. Exact scope of the counterexample

The comparison constant is in units of \(qmB/n\), not \(B/n\).
For each fixed \(q>\log2\), (F14) and (F10) imply that for all
sufficiently large fixed \(m\) there are strictly interior, positively
separated windows whose coefficient divided by \(qm\) exceeds
\((1-q)/2\). Choose their lengths slightly smaller than the maximizing
closure lengths, so the strict inequality survives. First let
\(\kappa=B/n\downarrow0\) in their fixed-m Poisson model. At each
fixed positive \(\kappa\), the original finite conformal experiment
converges as \(n\to\infty\), with \(B=\kappa n\). Consequently
one can choose \(n\) sufficiently large after \(\kappa\) is chosen
to keep the error below any prescribed fraction of \(\kappa\).
Finally let \(m\to\infty\), or choose a diagonal after these
existence choices. There is no assertion of a universal convergence rate
or of commuting these limits. This already supplies a valid family of
global-null finite experiments contradicting a universal upper constant
\((1-q)/2\) at all levels.

The formal statement proved here remains meaningful independently of the
source's identity: (F1)--(F15) are exact assertions about the defined
Simes and rare-window experiments. The source attribution is expressly to
the accessible copy matching arXiv metadata; canonical PDF byte identity
has not been verified. No claim to resolving every global-null upper-bound
question or the paper's different non-null square-root constant is made.

## Part G. Exact burst response and a simultaneous critical expansion

### G. Definitions and the precise new claim

Write \(q=1-\epsilon\), and let \(N\sim \operatorname{Poisson}(a)\) for a fixed \(a\gt 0\). The single-atom
limit process in the Part A has, conditional on \(N=r\), cumulative
intensity

\[
 H_r(t)=\min(t,\ell)+\frac{a}{r+1}
 \min\{(t-\ell)_+,\beta(r+1)\}+(t-\ell-\beta r)_+.
\]

Its all-null BH rejection probability, averaged over \(N\), is denoted
\(\Psi(a,\beta,\ell;q)\). Define

\[
 p_k(q)=e^{-qk}(qk)^{k-1}/k!,\qquad
 c_j(q)=\frac{\epsilon}{q}\sum_{k\geq j}
             (\epsilon-k^{-1})p_k(q).
\]

The formula for \(c_j\) and its sequential high-\(q\) limit are the conclusions of Part C. The following theorem controls the original probability in a
simultaneous limit, rather than taking its small-\(\beta\) derivative first.

**Theorem U (simultaneous limit away from the right cell boundary).** Fix
\(a\gt 0\), \(\gamma \in (0,1/2)\), and \(0\lt s_-\lt s_+\lt \infty\). There are positive constants
\(C,\beta_0\) depending only on these fixed parameters such that, whenever

\[
 1/2\leq q<1,\quad 0<\beta\leq\beta_0,\quad j\geq2,
 \quad s_-\leq\epsilon j\leq s_+,
 \quad\ell=q(j-1)+x,\quad 0\leq x\leq q-\gamma,
\]

we have

\[
 \left|\Psi(a,\beta,\ell;q)-q-a\beta^2c_j(q)\right|
 \leq C\beta^3\epsilon j^{-3/2}.                         \tag{U1}
\]

Consequently, along **every** joint path \(\epsilon\to 0\), \(\beta\to 0\), and
\(\epsilon j\to s \in (0,\infty)\), subject to the displayed location condition,

\[
 \frac{\Psi(a,\beta,\ell;1-\epsilon)-(1-\epsilon)}
      {a\beta^2\epsilon^{5/2}}
 \longrightarrow
 h(s):=\frac{2}{\sqrt{2\pi s}}\left(1-\frac1{3s}\right). \tag{U2}
\]

The convergence is uniform when \(\epsilon j\) stays in a compact subinterval
of \((0,\infty)\) and \(x\) satisfies the displayed condition. There is no
restriction on the relative rates of \(\beta\) and \(\epsilon\). In particular,
\(\epsilon\) may tend to zero faster than every power of \(\beta\).

The restriction is a fixed positive distance from the **next** grid point.
It includes \(x=0\), an atom exactly at the preceding grid point, but it does
not include the boundary layer \(q-x=O(\beta)\). That boundary layer must be
analyzed separately before maximizing over all possible locations.

The main new tool is an exact response identity for an arbitrary finite burst
of nonhomogeneous Poisson increments. It allows the rare large values of \(N\)
to be controlled at the correct \(\epsilon j^{-3/2}\) scale.

### G. Homogeneous queue facts, including a uniform atom bound

Let \(X_i\) be iid \(\operatorname{Poisson}(q)\), and

\[
 M=\sup_{k\geq0}\sum_{i=1}^k(X_i-1),\qquad g_m=\Pr(M=m).
\]

Its generating function is

\[
 G(u)=\frac{\epsilon(u-1)}{u-e^{q(u-1)}},\qquad
 g_0=\epsilon e^q.                                      \tag{Q1}
\]

Besides the original queue argument for (Q1), the following positivity
representation gives a useful bound. Put

\[
 a_h=e^q-\sum_{v=0}^h\frac{q^v}{v!},\quad h\geq1.
\]

Then \(a_h\ge 0\), \(\sum_{h\ge 1} a_h=1-\epsilon e^q\lt 1\), and

\[
 G(u)=\frac{g_0}{1-\sum_{h\geq1}a_hu^h}.
\]

Coefficient comparison yields \(g_m=\sum_{h=1}^m a_h g_{m-h}\). Induction gives

\[
 0\leq g_m\leq g_0\leq e\epsilon\quad(m\geq0),\qquad
 \Pr(M\lt d)\leq e\epsilon d\quad(d\in\mathbb Z_{\geq1}). \tag{Q2}
\]

The threshold \(d\) in (Q2) is an integer queue deficit. Indeed,
\(\Pr(M\lt d)=\sum_{m=0}^{d-1}g_m\), so the bound follows by summing
exactly \(d\) atoms. For a real threshold \(d>0\), the same argument
gives the valid bound \(e\epsilon\lceil d\rceil\).

Let \(B(z)\) be the pgf of the total progeny of a Poisson(\(q\)) Galton–Watson
tree. Thus

\[
 B(z)=z e^{q(B(z)-1)},\qquad B(1)=1.
\]

For \(n\ge 1\), a homogeneous prefix which stays strictly below the BH boundary
and ends at deficit \(l\) has probability

\[
 p_{n,l}=\frac ln\Pr\{\operatorname{Poisson}(qn)=n-l\}
        =[z^n]B(z)^l,\quad1\leq l\leq n.                \tag{Q3}
\]

This is the previously established cyclic-ballot identity. We will also
use its Laurent-series extension: for every integer \(v\) and \(n\ge 1\),

\[
 [z^n]B(z)^v=
 \begin{cases}
 \dfrac vn e^{-qn}(qn)^{n-v}/(n-v)!,&n-v\geq0,\\
 0,&n-v<0,
 \end{cases}                                           \tag{Q4}
\]

where the expression is zero when \(v=0\). Formula (Q4) follows from the
Lagrange–Bürmann coefficient identity applied to the Laurent monomial \(u^v\);
alternatively it follows by formal differentiation of \(B^v\) and direct
coefficient extraction. Negative powers of \(B\) have a finite principal part,
so the Laurent use is legitimate. For \(q\ge 1/2\), the maximum point mass of a
Poisson(\(qn\)) variable is at most \(C n^{-1/2}\). Therefore

\[
 |[z^n]B(z)^v|\leq C |v|n^{-3/2}                         \tag{Q5}
\]

uniformly in all integers \(v\), all \(n\ge 1\), and \(q \in [1/2,1)\).

### G. Exact one-increment response and its entire continuation

Let \(F_j(\delta)\) be the crossing probability when only increment \(j\) is
changed from \(\operatorname{Poisson}(q)\) to \(\operatorname{Poisson}(q+\delta)\), initially for \(q+\delta\ge 0\).
Write \(S_j=1-F_j\). The surviving prefix identity and the independent future
maximum give

\[
 \sum_{n\geq0}S_{n+1}(\delta)z^n
   =\frac{\epsilon e^{\delta(B(z)-1)}}{1-z}.              \tag{R1}
\]

Indeed, the generating function of the first changed increment plus the
subsequent maximum is \(e^{\delta(u-1)}e^{q(u-1)}G(u)\). Summing its cumulative
probabilities against \(B(z)^l\) divides by \(1-B(z)\). The functional equation
for \(B\) then reduces this expression to (R1), including \(n=0\).

Define \(S_j^*(\delta)\) for **all real** \(\delta\) by the coefficient on the right
of (R1), and \(F_j^*=1-S_j^*\). This is an auxiliary entire function, not a
probability when \(q+\delta\lt 0\). The coefficients of \(B\) are nonnegative and sum
to one, so

\[
 |S_j^*(\delta)|\leq\epsilon e^{2|\delta|}.              \tag{R2}
\]

Lagrange inversion applied to \(e^{\delta B}\) yields the exact tail expression

\[
 F_j^*(\delta)-q
  =\epsilon\delta\sum_{k\geq j}
       \frac{e^{-qk-\delta}(qk+\delta)^{k-1}}{k!}.        \tag{R3}
\]

For positive \(\delta\), this is the tail of a Poisson-compound-Borel variable.
For arbitrary real \(\delta\), both sides are analytic continuations of that
identity; the series converges absolutely on every bounded \(\delta\) set.
The exponent \(k-1\) is always an integer, and at \(k=1\) its value is one even
if the base is zero.

In particular,

\[
 (F_j^*)'(0)=\epsilon\sum_{k\geq j}p_k(q),\qquad
 \frac12(F_j^*)''(0)=c_j(q).                            \tag{R4}
\]

There is no \(1/q\) in the first derivative. The factor in the second
derivative follows from
\[
 \left.\frac{d}{d\delta}
  \{e^{-\delta}(1+\delta/(qk))^{k-1}\}\right|_{\delta=0}
 =-1+\frac{k-1}{qk}=\frac{\epsilon-k^{-1}}q.
\]
As a separate endpoint check, \(j=1\) gives
\(F_1^*(\delta)=1-\epsilon e^{-\delta}\), so \((F_1^*)'(0)=\epsilon\) and
\((F_1^*)''(0)/2=-\epsilon/2\), in agreement with (R4).

For a centered Poisson perturbation \(\delta=\beta(a-N)\), (R1) also gives the
exact coefficient-level expectation

\[
 \sum_{n\geq0}\mathbb E[S_{n+1}^*(\beta(a-N))]z^n
 =\frac{\epsilon}{1-z}
   \exp\{a(e^{\beta(1-B(z))}-1-\beta(1-B(z)))\}.         \tag{R5}
\]

Equation (R5) is an all-order response formula. Passing to the original
atom process still requires controlling bursts crossing more than one cell;
the next section supplies that control.

### G. An exact finite-burst formula

Following a homogeneous prefix of length \(n=j-1\), let the next \(K\ge 1\)
increments be independent Poisson variables \(Z_h\) with arbitrary nonnegative
means \(\lambda_h\). All increments after this burst again have mean \(q\). Put

\[
 \delta=\sum_{h=1}^K\lambda_h-Kq,\quad
 C=\sum_{h=1}^K Z_h,\quad A=C-K+1,
 \quad D=\max_{1\leq h\leq K}\left(\sum_{i=1}^h Z_i-h+1\right).
\]

The integer \(R=D-A\) lies between zero and \(K-1\). The future maximum seen at
the start of the burst is

\[
 W=\max(D,A+M),
\]

where \(M\) is independent of the burst. For a fixed burst realization,

\[
 \mathbb E[u^W\mid Z_1,\ldots,Z_K]
 =u^A G(u)+\sum_{m=0}^{R}g_m(u^D-u^{A+m}).              \tag{B1}
\]

This follows by splitting at \(M\le R\); the difference vanishes at equality.
The conditional probability of permanent survival after a prefix deficit
\(l\) is \(\Pr(W\le l)\). Summing over the ballot prefix therefore gives the exact
Laurent-series identity

\[
 \begin{split}
 \sum_{n\geq0}S^{\rm burst}_{n+1}z^n
 ={}&\frac{\epsilon z^{1-K}e^{\delta(B(z)-1)}}{1-z}\\
 &-\mathbb E\sum_{m=0}^{R}g_m
                \sum_{v=A+m}^{D-1} B(z)^v .            \tag{B2}
 \end{split}
\]

It is an identity of Laurent series; the negative principal parts cancel.
For the positive coefficients used below, no principal part is retained.
To verify the first term, use \(C\sim \operatorname{Poisson}(Kq+\delta)\), hence
\(\mathbb E u^A=u^{1-K}e^{(Kq+\delta)(u-1)}\), then apply the functional equation for
\(B\). For the second, \((u^D-u^{A+m})/(1-u)\) is the negative finite sum of
the displayed monomials.

For \(n\ge 1\), (Q2) and (Q5) show that the absolute value of the correction
coefficient in (B2) is at most

\[
 C\epsilon n^{-3/2}K^2(K+|\delta|).                     \tag{B3}
\]

There are at most \(K^2\) monomials; each exponent has absolute value at most
\(C+K\), and \(\mathbb E C=Kq+\delta\le K+|\delta|\). In particular, the burst is compared
with the analytic one-increment response at index \(j+K-1\), with an explicit
factor \(\epsilon n^{-3/2}\). When \(K=1\), the correction is empty and the usual
one-increment identity is recovered exactly.

**Comparison bound.** For every \(q\ge 1/2\), \(j\ge 2\), and every such finite burst,

\[
 |S_j^{\rm burst}-S_j^*(\delta)|
 \leq C\epsilon j^{-3/2}
 \{K^2(K+|\delta|)+|\delta|K e^{3|\delta|}\}.           \tag{B4}
\]

There is no compact-regime or relative-size requirement in (B4). To prove
it, observe for every real \(\delta\) and \(k\ge 1\) that

\[
 \left|e^{-\delta}(1+\delta/(qk))^{k-1}\right|
 \leq e^{|\delta|}(1+|\delta|/(qk))^{k-1}
 \leq e^{3|\delta|}.
\]

Since \(p_k(q)\le C k^{-3/2}\), (R3) shows that moving the starting index of
the tail from \(j\) to \(j+K-1\) costs at most
\(C \epsilon |\delta|K j^{-3/2}e^{3|\delta|}\). Combine this with (B3), using
\(n=j-1\ge j/2\). The right side is a uniform bound, not an asymptotic equivalent.

### G. A uniform Taylor bound for the analytic response

In the regime of Theorem U, let \(\delta=\beta(a-N)\). Then

\[
 \left|\mathbb E F_j^*(\delta)-q-a\beta^2c_j(q)\right|
 \leq C\beta^3\epsilon j^{-3/2}.                        \tag{T1}
\]

Here is a bound on the entire random perturbation, including values for
which the auxiliary one-increment Poisson rate would be negative.
For \(k\ge j\) and \(|u|\le qj/2\), write the summand in (R3) as

\[
 p_k(q)f_k(u),\qquad
 f_k(u)=u\exp L_k(u),\quad
 L_k(u)=-u+(k-1)\log(1+u/(qk)).
\]

Direct differentiation gives

\[
 L_k'(u)=\frac{\epsilon k-1-u}{qk+u},\quad
 L_k''(u)=-\frac{k-1}{(qk+u)^2},\quad
 L_k'''(u)=\frac{2(k-1)}{(qk+u)^3}.
\]

Consequently

\[
 |f_k'''(u)|\leq C(1+|u|)^4e^{5|u|}(\epsilon^2+k^{-1}).
\]

Stirling's inequality gives \(p_k(q)\le C k^{-3/2}\), uniformly for \(q\ge 1/2\).
After summation, the third derivative of \(F_j^*\) is bounded by

\[
 C\epsilon(1+|u|)^4e^{5|u|}
      (\epsilon^2j^{-1/2}+j^{-3/2})
 \leq C\epsilon j^{-3/2}(1+|u|)^4e^{5|u|}.              \tag{T2}
\]

The last inequality uses the fixed compact regime. Taylor's theorem applies
on \(|\delta|\le qj/2\). On the complementary event, \(|\delta|\ge 1/2\) and
\(j\le 4|\delta|\). Bound \(F_j^*-q\) by (R2), its first derivative at zero by
\(C \epsilon j^{-1/2}\), and its second derivative by
\(C \epsilon j^{-3/2}\) from (R4) in the compact regime. The absolute Taylor
remainder there is at most

\[
 C\epsilon j^{-3/2}|\delta|^3e^{2|\delta|}.             \tag{T3}
\]

The Poisson law has every exponential moment. For \(\beta\) in a fixed bounded
interval, expectations of the polynomial/exponential factors in (T2) and
(T3), multiplied by \(|\delta|^3\), are \(O(\beta^3)\). Finally
\(\mathbb E \delta=0\) and \(\mathbb E \delta^2=a \beta^2\). Equations (R4), (T2), and (T3) prove
(T1). No probability error independent of \(\epsilon\) has been introduced.

### G. Returning to the actual atom process

For \(\ell=q(j-1)+x\), the original conditional intensity agrees with \(t\) at all
grid points through \(q(j-1)\), and returns to \(t+\delta\) after its final
disturbed point. It is precisely a finite burst of length

\[
 K=\left\lceil\frac{x+\beta(N+1)}q\right\rceil\geq1,
 \qquad\delta=\beta(a-N),                              \tag{A1}
\]

with nonnegative increment means and total mean \(Kq+\delta\). If \(K=1\), its
survival probability is exactly \(S_j^*(\delta)\). If \(K\ge 2\), then

\[
 N+1>\gamma/\beta.
\]

Moreover \(K\le C(1+\beta N)\) and \(|\delta|\le \beta(a+N)\). Applying (B4) only on
\(K\ge 2\) gives, for every fixed positive integer \(L\),

\[
 |\Psi-\mathbb E F_j^*(\delta)|
 \leq C_L\beta^L\epsilon j^{-3/2}.                     \tag{A2}
\]

For completeness, the needed tail estimate is elementary. For sufficiently
small \(\beta\), \(N+1\gt \gamma/\beta\) implies \(N\gt \gamma/(2\beta)\). Bound its indicator
by \((2 \beta N/\gamma)^L\). The polynomial factors in (B4) are bounded by
\(C(1+\beta N)^4\), and the exponential by \(C e^{3 \beta N}\). The resulting
Poisson expectation is bounded uniformly for \(\beta\le \beta_0\), giving (A2).

This estimate is the crucial distinction from simply discarding a rare
calibration event. It retains the \(\epsilon j^{-3/2}\) factor even if
\(\epsilon\) is extremely small. Combining (A2), with \(L=3\), and (T1) proves
(U1).

### G. Uniform high-nominal-level profile

Stirling's formula gives

\[
 p_k(q)=\frac{(qe^{1-q})^k}{q\sqrt{2\pi}k^{3/2}}
              (1+O(k^{-1})).
\]

If \(\epsilon j\to s\gt 0\), put \(y=\epsilon k\) in the exact series for \(c_j\).
On compact positive \(y\) intervals,
\((qe^{1-q})^k\to 1\) because \(\log(qe^{1-q})=-\epsilon^2/2+O(\epsilon^3)\).
The remaining integrand is bounded by a constant multiple of
\((1+y^{-1})y^{-3/2}\), integrable on every interval \([s_-/2,\infty)\).
The Riemann sums therefore converge uniformly for \(\epsilon j\) in compact
subintervals of \((0,\infty)\):

\[
 \epsilon^{-5/2}c_j(1-\epsilon)
 \longrightarrow\frac1{\sqrt{2\pi}}
       \int_s^\infty(1-y^{-1})y^{-3/2}\,dy
 =h(s).                                                 \tag{G.H1}
\]

The normalized error in (U1) is at most
\(C \beta(\epsilon j)^{-3/2}\), hence tends to zero uniformly on the same sets.
This proves (U2). The profile changes sign at \(s=1/3\) and has its unique
maximum at \(s=1\), where \(h(1)=4/(3 \sqrt{2\pi})\). These are statements about
the simultaneous **interior-cell** profile; they are not a claim of global
location optimality until the missing boundary layers and off-scale
locations have been controlled.

## Part H. Fixed-rarity high-level response

### H. The local timing functional

Fix \(a\gt 0\), \(\beta\gt 0\), and a phase \(x \in [0,1)\). Let \(N\sim \operatorname{Poisson}(a)\) and
\(\delta_r=\beta(a-r)\). Define the local cumulative intensity, measured from the
grid point immediately preceding the atom,

\[
 L_r(u)=\min(u,x)+\frac{a}{r+1}
      \min\{(u-x)_+,\beta(r+1)\}+(u-x-\beta r)_+.
\]

Choose the integer

\[
 K_r=1+\lceil2(x+\beta(r+1))\rceil.
\]

This deliberately includes harmless trailing homogeneous increments. For
all \(q\ge 1/2\), \(q K_r\gt x+\beta(r+1)\), so the burst is entirely contained in its
first \(K_r\) increments. At the critical value \(q=1\), draw independent

\[
 Z_h\mid N=r\sim\operatorname{Poisson}(L_r(h)-L_r(h-1)),
 \qquad 1\leq h\leq K_r.
\]

Put

\[
 C=\sum_hZ_h,\quad A=C-K_N+1,\quad
 D=\max_{1\leq h\leq K_N}(\sum_{i\leq h}Z_i-h+1),
 \quad R=D-A.
\]

As before, \(0\le R\le K_N-1\). Define the nonnegative coefficients

\[
 \bar g_m=[u^m]\frac{u-1}{u-e^{u-1}}.
\]

These are the limits of \(g_m(q)/(1-q)\) as \(q\) increases to one. In particular
\(0\le \bar g_m\le e\). Set

\[
 J=\sum_{m=0}^{R}\bar g_m\sum_{v=A+m}^{D-1}v
\]

with an empty inner sum interpreted as zero, and define

\[
 \Theta(a,\beta,x)
 =\frac{2a\beta^2-a\beta^3}{3}
       +\mathbb E[\delta_N(K_N-1)]-\mathbb E J.          \tag{H1}
\]

All expectations in (H1) converge absolutely. Indeed \(K_N\le C(1+N)\),
\(|\delta_N|\le C(1+N)\), and conditional on \(N\), \(C\) is Poisson with mean
\(K_N+\delta_N=O(1+N)\). Also \(|J|\le e K_N^2(C+K_N)\). These variables have all
the polynomial moments used below; \(\delta_N\) also has all exponential
moments. Formula (H1) is a convergent, explicit local timing functional.

### H. Fixed-beta high-level theorem

**Theorem H.** Suppose \(q=1-\epsilon\) increases to one, \(j\ge 2\) is integer,
\(s_\epsilon=\epsilon j\) stays in a compact subinterval of \((0,\infty)\), and
\(\ell=q(j-1)+x\), with \(a,\beta,x\) fixed as above. In the original all-null
single-heavy-atom Poisson experiment,

\[
 \Psi(a,\beta,\ell;1-\epsilon)-(1-\epsilon)
 =\frac{\epsilon^{5/2}}{\sqrt{2\pi}}
       \left\{\frac{2a\beta^2}{\sqrt{s_\epsilon}}
                    -\frac{\Theta(a,\beta,x)}{s_\epsilon^{3/2}}\right\}
       +o(\epsilon^{5/2}).                             \tag{H2}
\]

The remainder is uniform for \(s_\epsilon\) in any fixed compact subinterval
of \((0,\infty)\). In particular, if \(\epsilon j\to s\gt 0\), replacing
\(s_\epsilon\) by \(s\) gives the corresponding limiting coefficient. Unlike a
curvature expansion, \(\beta\) is held at an
arbitrary positive value. Every multi-cell calibration realization is
included in \(\Theta\); it is not discarded. The formula is a local-band
profile, with phase \(x\) fixed, rather than a global extremal theorem.

#### Proof: the centered one-increment response

For any centered random \(\delta\) satisfying, for example,
\(\mathbb E[(1+|\delta|)^9 \exp(8|\delta|)]\lt \infty\), write \(\sigma^2=\mathbb E \delta^2\) and
\(\mu_3=\mathbb E \delta^3\). The exact formula (R3) in the Part G reads

\[
 \mathbb E(F_j^*(\delta)-q)
   =\epsilon\sum_{k\geq j}p_k(q)\,\mathbb E f_k(\delta),
 \quad f_k(d)=d e^{-d}(1+d/(qk))^{k-1}.
\]

A uniform two-parameter Taylor expansion gives

\[
 \mathbb E f_k(\delta)
 =\frac{\epsilon\sigma^2}{q}
   -\frac{\sigma^2/q+\mu_3/(2q^2)}k
   +O(\epsilon^2+\epsilon/k+k^{-2}).                   \tag{H3}
\]

Here constants depend only on fixed moments of \(\delta\), and the bound holds
for \(q\) near one and all \(k\ge 1\). To justify it, on \(|d|\le qk/2\) expand

\[
 -d+(k-1)\log(1+d/(qk))
 =\frac{\epsilon d}{q}
       -\frac{d/q+d^2/(2q^2)}k
       +O((d^2+|d|^3)/k^2).
\]

Expand its exponential to first order in \(\epsilon\) and \(1/k\); the error is
bounded by a fixed polynomial in \(|d|\) times \(e^{C|d|}\) and
\(\epsilon^2+\epsilon/k+k^{-2}\). The missing event \(|d|\gt qk/2\) obeys the same
expectation bound: for every real \(d\), \(|f_k(d)|\le |d|e^{3|d|}\), and its
indicator can be bounded by \(4d^2/(q^2k^2)\). The analogous bounds for the
subtracted polynomial terms use a few more finite moments. Centering removes
the leading \(\mathbb E \delta\) term. This proves (H3), including unbounded \(\delta\).

The Borel-tail Riemann sums satisfy

\[
 \epsilon^{-1/2}\sum_{k\geq j}p_k(q)
       \longrightarrow\frac2{\sqrt{2\pi s}},\qquad
 \epsilon^{-3/2}\sum_{k\geq j}p_k(q)/k
       \longrightarrow\frac2{3\sqrt{2\pi}s^{3/2}}.
\]

The summed error in (H3), including the factor \(\epsilon\), is
\(O(\epsilon^{7/2})\) on compact positive \(\epsilon j\) intervals. Therefore

\[
 \frac{\mathbb E(F_j^*(\delta)-q)}{\epsilon^{5/2}}
 \longrightarrow\frac1{\sqrt{2\pi}}
  \left\{\frac{2\sigma^2}{\sqrt{s}}
              -\frac{2\sigma^2+\mu_3}{3s^{3/2}}\right\}. \tag{H4}
\]

For \(\delta=\beta(a-N)\), \(\sigma^2=a \beta^2\) and \(\mu_3=-a \beta^3\).

#### Proof: the finite burst changes only the timing coefficient

For the original process at level \(q\), use the fixed length \(K_N\) specified
above and increment means \(L_N(qh)-L_N(q(h-1))\). They are nonnegative, their
sum is \(qK_N+\delta_N\), and they converge to the critical increment means in the local timing functional subsection of this part. The exact burst identity (B2) gives

\[
 F_j^{\rm burst}
  =F_{j+K_N-1}^*(\delta_N)
    +\sum_{m=0}^{R_q}g_m(q)
             \sum_{v=A_q+m}^{D_q-1}[z^{j-1}]B_q(z)^v,
\]

where the expectation over the burst counts and \(N\) is understood. The
subscript \(q\) means those counts have the current noncritical rates.

For each fixed \(K,\delta\), the exact tail formula gives

\[
 \frac{F_{j+K-1}^*(\delta)-F_j^*(\delta)}
      {\epsilon j^{-3/2}}
 \longrightarrow-\frac{\delta(K-1)}{\sqrt{2\pi}}.
\]

The absolute value of this ratio is bounded by
\(C |\delta|K e^{3|\delta|}\), uniformly in \(j\), as shown in the proof of (B4).
Dominated convergence therefore also holds after averaging over \(N\).

For each fixed integer \(v\), the generalized Lagrange formula (Q4) and
Stirling's formula give

\[
 j^{3/2}[z^{j-1}]B_q(z)^v\longrightarrow v/\sqrt{2\pi}.
\]

Moreover \(g_m(q)/\epsilon\to \bar g_m\). The absolute coefficient ratio is
bounded by \(C|v|\) and \(g_m(q)/\epsilon\le e\). To make dominated convergence
explicit, each slope of \(L_N\) is at most \(1+a\), so every burst mean is at
most \(1+a\). Couple all conditional counts by independent unit-rate Poisson
processes, evaluated at their respective means. As \(q\to 1\) each of the
finitely many counts for a fixed \(N\) converges almost surely. Their sum is
dominated by \(C^+\), conditionally Poisson with mean \((1+a)K_N\). The bound
\(C K_N^2(C^++K_N)\) is integrable over \(N\) and this coupling. Hence the
expected burst correction, divided by
\(\epsilon j^{-3/2}\), tends to \(\mathbb E J/\sqrt{2\pi}\).

Since \(\epsilon j^{-3/2}=\epsilon^{5/2}(\epsilon j)^{-3/2}\), combining these
two corrections with (H4) proves exactly (H1)–(H2).

### H. The small-beta expansion of the timing functional

For each fixed \(x\lt 1\), every fixed positive integer \(L\) satisfies

\[
 \Theta(a,\beta,x)
   =\frac{2a\beta^2-a\beta^3}{3}+O_L(\beta^L)
       \qquad(\beta\downarrow0).                      \tag{H5}
\]

This is not a claim that \(\Theta\) equals the displayed polynomial. The
multi-cell contribution is generally nonzero; it is smaller than every
fixed power when \(x\) remains a fixed distance before the next grid point.

To prove (H5) without manipulating the deliberately long \(K_N\), use the
minimal burst length in (A1) of the Part G. For \(q\) sufficiently close
to one its right gap is at least \((1-x)/2\). Its comparison with the analytic
one-increment response is (A2), with any fixed power \(L\), and that bound
retains \(\epsilon j^{-3/2}\). Divide by \(\epsilon^{5/2}\), take the high-level
limit at a fixed positive \(s\), and compare (H2) with (H4). This yields (H5).

For sufficiently small fixed positive \(\beta\), \(\Theta\gt 0\). The limiting
fixed-phase profile in (H2), as a function of the positive scale \(s\), has a
unique maximum at

\[
 s_{\rm loc}=\frac{3\Theta(a,\beta,x)}{2a\beta^2}
            =1-\frac\beta2+O_L(\beta^L),                \tag{H6}
\]

where the final remainder is valid for every fixed \(L\) by choosing a
sufficiently high power in (H5). Equation (H6) describes the optimizer of
this limiting **fixed-phase local profile** only. It is not a statement
that the finite-\(q\) global optimizer, the threshold boundary layer, or other
band scales have been resolved.

## Part I. Integrable spectra and true FDR with signals

### I. A process model allowing infinitely many rare weight classes

Let \(\nu\) be a sigma-finite measure on
\(E=[0,\infty)\times(0,\infty)\), with coordinates \((\ell,b)\), satisfying only

\[
K:=\int_E b\,\nu(d\ell,db)<\infty.
\tag{I.1.1}
\]

There is no finite-total-mass assumption on \(\nu\), no finite number of score
locations, and no positive lower bound on the weights \(b\). In particular,
infinitely active spectra are allowed. Let \(N\) be a Poisson random measure
with intensity \(\nu\), and write

\[
S=\int b\,dN,\quad
C_N(y)=\int_{\ell\lt y}b\,dN,\quad
J_N(y)=\int_{\ell=y}b\,dN.
\tag{I.1.2}
\]

Since \(\mathbb ES=K\), \(S<\infty\) almost surely. Define the increasing light
score transport and its cumulative image measure by

\[
T_N(y)=y+C_N(y),\qquad
A_N(t)=\operatorname{Leb}\{y\geq0:T_N(y)\leq t\}.
\tag{I.1.3}
\]

Conditional on \(N\), independently generate (i) a unit-rate Poisson process
of light scores \(y\), transported to \(T_N(y)\), and (ii) a Poisson random
measure of heavy test marks \((\ell,b,u)\in E\times[0,1]\) with intensity
\(b\nu(d\ell,db)du\), transported to

\[
Z_N(\ell,b,u)=\ell+C_N(\ell)+u\{J_N(\ell)+b\}.
\tag{I.1.4}
\]

The heavy test process has a finite Poisson number of points with mean \(K\).
Both processes together form a conditional Poisson process with cumulative
intensity

\[
H_N(t)=A_N(t)+
\int_E\frac{b}{J_N(\ell)+b}
\min\{(t-\ell-C_N(\ell))_+,J_N(\ell)+b\}\,\nu(d\ell,db).
\tag{I.1.5}
\]

**Theorem I1 (integrable-spectrum transport).** Under (I.1.1), \(H_N\) is
continuous and nondecreasing, \(H_N(0)=0\), and

\[
(t-S)_+\leq H_N(t)\leq t+K,
\qquad \mathbb EH_N(t)=t\quad(t\geq0).
\tag{I.1.6}
\]

Thus \(H_N(t)/t\to1\) almost surely, although the conditional process need not
be homogeneous. A finite spectrum
\(\nu=\sum_i a_i\delta_{(\ell_i,\beta)}\) reduces exactly to the previous
finite-atom formula, including tied scores when (I.1.5) is used instead of
separately ordering equal-score classes.

**Proof.** The map \(T_N\) is increasing with slope at least one in the metric
sense. Its inverse mass \(A_N\) is continuous and 1-Lipschitz, and
\((t-S)_+\leq A_N(t)\leq t\). Each integrand in (I.1.5) is continuous in \(t\)
and is bounded by \(b\). Dominated convergence using (I.1.1) proves continuity
of the heavy term and its bound by \(K\).

The total light length removed by a calibration jump at score \(\ell\) is

\[
g_N(\ell;t)=
\min\{(t-\ell-C_N(\ell))_+,J_N(\ell)\}.
\]

The corresponding jump gaps are disjoint. Consequently

\[
t-A_N(t)=\sum_{\ell:J_N(\ell)>0}g_N(\ell;t)
=\int_E\frac{b}{J_N(\ell)}g_N(\ell;t)\,N(d\ell,db),
\tag{I.1.7}
\]

where the integrand is zero if the denominator is zero. For finitely many
jumps this is the elementary decomposition of the complement of the range
of an increasing piecewise translation. For countably many jumps, truncate
to finitely many jumps whose omitted total mass tends to zero. The transports
then converge uniformly, their inverse masses differ by at most the omitted
mass, and (I.1.7) follows. This also deals with infinitely many jumps at one
location: their total is the single jump \(J_N(\ell)\).

Apply the Poisson Campbell--Mecke identity [LP, Theorem 4.1] to the nonnegative integral in
(I.1.7). Inserting a point of size \(b\) at \(\ell\) leaves the strict prefix
\(C_N(\ell)\) unchanged and replaces \(J_N(\ell)\) by \(J_N(\ell)+b\).
Therefore

\[
\begin{aligned}
\mathbb E[t-A_N(t)]
&=\int_E\mathbb E\left[
\frac{b}{J_N(\ell)+b}
\min\{(t-\ell-C_N(\ell))_+,J_N(\ell)+b\}\right]d\nu\\
&=\mathbb E[H_N(t)-A_N(t)].
\end{aligned}
\]

Tonelli applies without extra moments because all terms are nonnegative;
(I.1.1) makes them finite. This proves the mean identity and (I.1.6). The
conditional Poisson assertion follows from the mapping theorem [LP, Theorem 5.1], or directly
from independent counts of the preimages of disjoint sets. The continuity
just proved also shows that the conditional image process has no fixed
atoms. \(\square\)

#### An explicit finite weighted-conformal realization

The infinite-spectrum construction is not solely an abstract Cox process.
For an integer \(r\to\infty\), put

\[
\nu_r=\mathbf1_{\{\ell\leq r,\;1/r\leq b\leq r\}}\nu,
\quad a_r=\nu_r(E),\quad K_r=\int b\,d\nu_r,
\quad m_r=r^3,\quad n_r=r^8.
\tag{I.1.8}
\]

Then \(a_r\leq rK\). A calibration observation is light with probability
\(1-a_r/n_r\), light weight one and a uniform score on \([0,1]\). Its heavy
part has measure \(\nu_r/n_r\); a heavy mark \((\ell,b)\) has score
\(\ell/m_r\) and weight \(n_rb/m_r\). Take independent null tests from the
size-biased calibration law and use the original randomized weighted
conformal p-value. The heavy weights lie between \(r^4\) and \(r^6\).

**Theorem I2 (original-experiment realization).** For every spectrum satisfying
(I.1.1), the scaled null p-value point process in (I.1.8) converges in distribution
on every bounded interval to the process of Theorem I1. For any fixed
\(q\in(0,1)\), the global-null BH FDR converges to its full, unbounded-grid
crossing probability. The same holds for the actual FDR after replacing any
fixed number \(s\geq1\) of the null tests by independent deterministic
score-minus-one, weight-one alternatives; their scaled p-values converge to
zero and the limiting false discovery proportion is \((R-s)/R\).

**Proof.** The heavy calibration observations are a binomial point process
with parameter \(a_r/n_r\). They can be coupled to a Poisson random measure of
intensity \(\nu_r\) with probability of disagreement bounded by a constant
times \(a_r^2/n_r\), which tends to zero. Couple these Poisson measures to
\(N\) by restriction. The omitted total weighted mass converges to zero in
\(L^1\), since \(K_r\uparrow K\). Thus the prefix weighted transports converge
uniformly, and all equal-location and strict-prefix weighted masses converge.

If \(L_r\) is the number of light calibration scores, then
\(L_r/n_r\to1\). On each fixed bounded \(y\)-interval,
\(m_r C_{L_r}(y/m_r)/n_r\to y\) uniformly in probability. This follows from
the pointwise binomial variance bound \(O(m_r/n_r)\), monotonicity, and a
finite mesh. Write \(S_r=\int b\,dN_r\), where \(N_r\) is the truncated heavy calibration point measure; on the coupling event it equals the Poisson restriction to the truncated spectrum. For the actual finite experiment, the same symbol denotes the sum of the marks of its heavy calibration observations. The normalized calibration sum satisfies

\[
S_{\rm cal}/n_r=L_r/n_r+S_r/m_r\longrightarrow1,
\]

and the maximum single heavy test weight divided by \(n_r\) is at most
\(r/m_r\to0\). Heavy test mass, multiplied by \(m_r\), is the measure
\(b\nu_r/\{1-a_r/n_r+K_r/m_r\}\), converging in total variation to \(b\nu\).
The scaled heavy p-value intervals converge to (I.1.4). Dominated convergence
against the finite measure \(b\nu\), with its omitted tails removed first,
therefore proves convergence of heavy cumulative intensities. The light
transport convergence proves convergence to \(A_N(t)\), including its flat
parts. Conditional generating functions of the independent tests now give
the joint Poisson limits at all finitely many thresholds.

It remains to justify the unbounded BH grid. In the limit,
\(H_N(qk)\leq qk+K\). If there are at most \(s\) alternatives, a rejection at
index \(k\) requires at least \(k-s\) null points. For any \(q<\theta<1\), all
\(k\) satisfying \((\theta-q)k\geq K+\theta s\) obey

\[
\Pr\{\text{a rejection index }k\}
\leq (\theta e^{1-\theta})^{k-s}.
\tag{I.1.9}
\]

For finite experiments, restrict the actual total scaled heavy calibration
weight \(S_r\) to at most \(M\), and the light count to \(L_r\geq n_r/2\).
The complementary probabilities are at most \(K/M\) and
\(2a_r/n_r=o(1)\), respectively: the binomial calibration model itself has
\(\mathbb ES_r=K_r\leq K\) and \(\mathbb E(n_r-L_r)=a_r\), so these
bounds do not require a Poisson approximation. On the restriction,

\[
\frac{S_{\rm cal}+1}{L_r}
=1+\frac{n_rS_r/m_r+1}{L_r}
\leq1+\frac{2M}{m_r}+\frac2{n_r}.
\tag{I.1.10}
\]

Choose \(1\lt v<1/q\). For every possible finite BH index
\(1\leq k\leq m_r\), \(vqk/m_r\leq vq<1\); thus all calibration
CDF arguments below lie inside the light-score support, with no omitted
upper-support case. Conditional on the heavy marks and their count, the
\(L_r\) light calibration scores are independent uniform variables. For
fixed \(M\) and all sufficiently large \(r\), (I.1.10) and the binomial
lower-tail bound imply that

\[
\Pr\!\left\{C_{L_r}(vqk/m_r)\leq
(S_{\rm cal}+1)qk/m_r\mid L_r,\text{heavy marks}\right\}
\leq e^{-c n_rk/m_r},
\tag{I.1.11}
\]

with \(c>0\) independent of \(k,r\). The sum of (I.1.11) over any suffix
of \(1,\ldots,m_r\) tends to zero because \(n_r/m_r\to\infty\).
Outside the event in (I.1.11), any light test with p-value at most
\(qk/m_r\) has raw score below \(vqk/m_r\): its numerator is at least
the light calibration count below its raw score. Its contribution to the
conditional null mean count is therefore at most \(vqk\). The contribution
of all heavy tests is at most
\(K_r/(1-a_r/n_r+K_r/m_r)\leq2K\) for large \(r\).
Choose \(vq<\theta<1\). Once
\((\theta-vq)k\geq2K+\theta s\), a binomial upper-tail bound is
\((\theta e^{1-\theta})^{k-s}\). Summing this geometric bound, letting
the prefix grow, and then letting \(M\to\infty\) proves the required
uniform tail control.
Together with finite-dimensional convergence this proves convergence of the
last rejection index and of the bounded false discovery proportion.

For each score-minus-one alternative, the p-value is
\(U/(S_{\rm cal}+1)\), so its scaled value tends to zero since
\(m_r/n_r\to0\). There are exactly \(s\) such alternatives. In the limiting
experiment they are always rejected; the null point process is unchanged
because \(s\) is fixed. \(\square\)

This realization is deliberately explicit. It proves existence of an original
finite experiment for every integrable spectrum; it does not claim a uniform
finite-sample rate over all measures satisfying only (I.1.1).

### I. An exact FDR identity with arbitrary finite alternative configurations

Let \(Z\) contain the conditional null Poisson process and any finite
alternative point configuration on \([0,\infty)\), conditionally independent of it given the
environment. Random alternatives are allowed under this conditional
independence. Define the BH last rejection index

\[
R(Z)=\max\{k\geq1:Z([0,qk])\geq k\},
\]

with value zero if the set is empty, and put
\(R^+=R(Z+\delta_0)\). It is finite almost surely and positive. The null false
discovery proportion uses the actual number of null points below \(qR\),
divided by \(R\), with value zero at \(R=0\).

**Theorem I3 (non-null Palm response).**

\[
\operatorname{FDR}
=\mathbb E\frac{H_N(qR^+)}{R^+}
=q+\mathbb E\frac{H_N(qR^+)-qR^+}{R^+}.
\tag{I.2.1}
\]

In particular, the identity \(\mathbb EH_N(t)=t\) at every deterministic
threshold does not cancel the FDR error at the random BH threshold. If at
least \(s\) alternative points are at the origin, then

\[
\operatorname{FDR}\leq\min\{1,q+K/(s+1)\}.
\tag{I.2.2}
\]

**Proof.** First condition on the environment and the entire alternative
configuration. Its number \(A\) is then a finite integer. The bound (I.1.9)
with \(s=A\) makes the tail probabilities summable and proves that \(R\)
is finite almost surely under this conditional law. The same argument
applies after inserting one extra point. No deterministic uniform bound
on \(A\), or moment condition on \(A\), is required. For a fixed base
configuration, write \(R_x=R(Z+\delta_x)\). Clearly \(R_x\leq R^+\). If
\(x\leq qR^+\), the threshold \(R^+\) remains feasible after moving the extra
zero to \(x\), hence \(R_x=R^+\) and the inserted point is rejected. If
\(x>qR^+\), it cannot be rejected since \(R_x\leq R^+\). Thus exactly

\[
\frac{\mathbf1\{x\leq qR_x\}}{R_x}
=\frac{\mathbf1\{x\leq qR^+\}}{R^+}.
\]

Apply Campbell--Mecke [LP, Theorem 4.1] to the sum over rejected null points, conditional on
the environment and alternatives, and then Tonelli. Integrating the right
side against \(dH_N(x)\) proves (I.2.1). There are exactly \(R\) total points
below its rejection threshold: if there were more, their count would itself
be a larger feasible rejection index. Therefore this sum is precisely the
FDP used above. If a truncation is desired, multiply both conditional
identities by \(\mathbf1\{A\leq L\}\) before integrating over the
environment and alternatives, then let \(L\uparrow\infty\). Tonelli and
monotone convergence apply to the nonnegative expressions; their common
limit is bounded by one because the left side is an FDP expectation.
The second equality in (I.2.1) is legitimate since the first ratio is
integrable. Finally \(R^+\geq s+1\) and (I.1.6) imply (I.2.2). \(\square\)

The inequality (I.2.2) is a uniform bound, not asserted sharp for conformal
spectra. Its identity (I.2.1), including non-null alternatives, is the useful
exact structural statement.

### I. Exact response to a perturbation in one BH band

For the next theorem the conditional null intensity is homogeneous except
on the interval \(((j-1)q,jq]\), whose Poisson mean is \(q+\delta\), with
\(\delta>-q\). Thus
\(H(qk)=qk+\delta\mathbf1_{\{k\geq j\}}\). Add \(s\geq0\) origin
alternatives and set \(t=s+1\), \(\epsilon=1-q\). Let \(F_{s,j}(\delta)\)
be the resulting true FDR (for \(s=0\), the crossing probability).

**Theorem I4 (exact non-null band response).**

\[
F_{s,j}(\delta)=q+
\epsilon\delta\sum_{k\geq\max(j,t)}
\frac1k e^{-qk-\delta}\frac{(qk+\delta)^{k-t}}{(k-t)!}.
\tag{I.3.1}
\]

The series and all its fixed-order derivatives converge uniformly on compact
subsets of \(\delta>-q\). For \(T_t\), the total progeny of \(t\) independent
Poisson(\(q\)) Galton--Watson trees, including their roots,

\[
\Pr(T_t=k)=\frac{t}{k}e^{-qk}\frac{(qk)^{k-t}}{(k-t)!},\qquad k\geq t,
\tag{I.3.2}
\]

and

\[
F_{s,j}(\delta)=q+
\frac{\epsilon}{t}\Pr(T_t\geq j)\delta+
c_j^{(s)}(q)\delta^2+O(\delta^3),
\tag{I.3.3}
\]

where

\[
c_j^{(s)}(q)=\frac{\epsilon}{qt}
\sum_{k\geq\max(j,t)}\left(\epsilon-\frac{t}{k}\right)\Pr(T_t=k).
\tag{I.3.4}
\]

**Proof.** With \(t\) origins, a last rejection at \(k\geq\max(j,t)\)
requires exactly \(k-t\) null points before \(qk\). More points would force
a larger feasible rejection index. Conversely, if exactly that many points
are present, the index is the last one precisely when all subsequent
independent Poisson(\(q\)) increments remain strictly below their indices.
Their strict survival probability is \(1-q\). To verify this last fact
without a queue-theory assumption, denote that probability by \(\eta\)
and consider the homogeneous process with one forced origin. Its last
rejection index is positive and finite by the strong law. Exact contact
at \(k\), followed by independent strict survival, gives mass
\(\eta\Pr\{\operatorname{Pois}(qk)=k-1\}\). Formula (I.3.2) for one
root, derived by Lagrange inversion below, and the branching mean
\(\mathbb ET_1=1/(1-q)\), show that these masses sum to
\(\eta/(1-q)\). They must sum to one, so \(\eta=1-q\). Hence

\[
\Pr_\delta(R_t=k)=\epsilon\Pr\{\operatorname{Pois}(qk+\delta)=k-t\}
\quad(k\geq\max(j,t)).
\tag{I.3.5}
\]

Applying (I.2.1) gives (I.3.1). Uniformly on compact \(\delta\)-sets, Stirling's
bound makes its terms and fixed-order derivatives bounded by a polynomial
in \(k\) times \((qe^{1-q})^k\); this proves the differentiations. Formula
(I.3.2) is the classical Borel--Tanner distribution [HB]; it follows here
directly by Lagrange inversion from the one-root generating function
\(B(z)=ze^{q(B(z)-1)}\), since \(\mathbb Ez^{T_t}=B(z)^t\). The constant
term of the series in (I.3.1) is \(\Pr(T_t\geq j)/t\). Differentiating its
Poisson mass once gives factor
\((k-t)/(qk)-1=(\epsilon-t/k)/q\), proving (I.3.3)--(I.3.4). \(\square\)

For the original rare-heavy-atom model with fixed \(q,s,a,\ell\), let
\(j=\min\{k\geq1:qk>\ell\}\). On the event that the rare interval remains
inside this band, the intensity perturbation is
\(\delta=\beta(a-N)\), with \(N\sim\operatorname{Pois}(a)\).
For fixed parameters this gives

\[
\operatorname{FDR}_s
=q+a\beta^2c_j^{(s)}(q)+O(\beta^3).
\tag{I.3.6}
\]

To verify the remainder, restrict first to \(N\leq\beta^{-1/2}\).
The distance \(qj-\ell\) is fixed and strictly positive, so for all small
\(\beta\) both the calibration gap and heavy-test interval end before
\(qj\). Their left endpoint is no smaller than \(\ell\), including
when \(\ell=q(j-1)\). Consequently all BH-grid intensities coincide with
the one-band perturbation model on this event. Also
\(|\delta|\leq\beta a+\sqrt\beta\), so the third-order Taylor bound
following (I.3.1) has one fixed constant. Its expected remainder is bounded
by \(C\beta^3\mathbb E|a-N|^3\). A Poisson upper-tail bound shows that
\(\Pr(N>\beta^{-1/2})\), and every fixed polynomial moment on this
event, are smaller than every fixed power of \(\beta\). Since an FDP is
between zero and one, removing the restriction costs \(o(\beta^3)\).
Finally \(\mathbb E\delta=0\) and
\(\mathbb E\delta^2=a\beta^2\), which proves (I.3.6).

This extends to finitely many distinct heavy score classes with relative
weights \(b_i>0\) and strengths \(\beta b_i\): the quadratic coefficient is
\(\sum_i a_i b_i^2c_{j_i}^{(s)}(q)\). Here is the multivariate
justification. Restrict the sum of their independent calibration counts to
at most \(\beta^{-1/2}\). All prefix shifts and all interval lengths then
vanish uniformly, so each original score's two interval endpoints stay in
its prescribed BH band for small \(\beta\). Aggregate the centered
increments of classes in each band into
\(\delta_g=\beta\sum_{i:j_i=g}b_i(a_i-N_i)\). Conditional on them,
only finitely many independent grid increments have changed from mean
\(q\) to mean \(q+\delta_g\). Relative to the homogeneous increments
\(X_g\sim\operatorname{Pois}(q)\), their density is
\(\prod_g e^{-\delta_g}(1+\delta_g/q)^{X_g}\).
On a fixed neighborhood of zero its derivatives through order three are
dominated in expectation by a fixed exponential times a polynomial of the
finitely many \(X_g\). Multiplication by the bounded FDP and integration
therefore justify a multivariate Taylor expansion with bounded third
derivatives. Different bands have independent centered shocks, so all
mixed quadratic expectations vanish; each diagonal variance is
\(\beta^2\sum_{i:j_i=g}a_i b_i^2\). The same Poisson truncation bound
controls its remainder by \(O(\beta^3)\). This is a fixed-parameter result;
it does not claim uniform remainders across bands or a varying number of
alternatives.

### I. The exact worst band with sparse non-null signals

**Theorem I5 (all-band non-null maximization).** For every integer \(s\geq0\),
\(t=s+1\), and \(q\in(0,1)\):

1. \(c_j^{(s)}=-\epsilon/[t(t+1)]\) for \(1\leq j\leq t\).
2. After that initial plateau the sequence has one change from negative to
   positive, with at most one zero.
3. Its unique maximizing band is \(j=\lceil t/\epsilon\rceil\), except that
   \(j=t/\epsilon\) and \(j+1\) tie if \(t/\epsilon\) is an integer.
4. The exact maximum is

\[
C_t(q):=\max_j c_j^{(s)}(q)
=\frac{\epsilon}{qt}\mathbb E
\left(\epsilon-\frac{t}{T_t}\right)_+>0.
\tag{I.4.1}
\]

For a fixed finite rare-noise variance budget
\(V=\sum_i a_i b_i^2\), the largest fixed-configuration quadratic FDR
coefficient is \(VC_t(q)\); it is attained by concentrating the budget in
any maximizing band.

**Proof.** Integrating the progeny generating function gives

\[
\mathbb E\frac1{T_t}
=\int_0^1\frac{B(z)^t}{z}\,dz
=\int_0^1u^t(1/u-q)\,du
=\frac1t-\frac{q}{t+1}.
\tag{I.4.2}
\]

Here \(z=u e^{q(1-u)}\), and \(dz/z=(1/u-q)du\). Substituting in (I.3.4)
proves the initial value. For \(j\geq t\),

\[
c_{j+1}^{(s)}-c_j^{(s)}
=-\frac{\epsilon}{qt}\left(\epsilon-\frac tj\right)\Pr(T_t=j).
\tag{I.4.3}
\]

The probability is strictly positive. Hence the sequence increases while
\(j\lt t/\epsilon\), has the stated possible tie, and thereafter decreases
strictly to zero. It is strictly positive for every integer
\(j>t/\epsilon\), because all terms in its tail are positive. These facts
prove the sign and maximum claims, including (I.4.1). The variance-budget
consequence follows from the linear coefficient in (I.3.6). \(\square\)

### I. High nominal levels and the signal-count crossover

The following statements concern the exact coefficient (I.3.4). They do not
by themselves exchange the small-\(\beta\) and high-\(q\) limits in (I.3.6).

**Theorem I6 (complete high-level signal-count regimes).** Put
\(\epsilon=1-q\downarrow0\), and let \(t=t(\epsilon)\geq1\) be an integer.

If \(t\epsilon\to\kappa\in[0,\infty)\), then

\[
\frac{C_t(1-\epsilon)}{\epsilon^{5/2}/\sqrt t}
\longrightarrow
\mathcal C(\kappa):=\frac1{\sqrt{2\pi}}
\int_1^\infty(1-x^{-1})x^{-3/2}
\exp\left[-\frac\kappa2\frac{(x-1)^2}{x}\right]dx.
\tag{I.5.1}
\]

In particular \(\mathcal C(0)=4/(3\sqrt{2\pi})\). If instead
\(t\epsilon\to\infty\), then

\[
C_t(1-\epsilon)\sim
\frac{\epsilon^{3/2}}{\sqrt{2\pi q}\,t^{3/2}}.
\tag{I.5.2}
\]

For fixed \(t\), if \(\epsilon j\to u\in(0,\infty)\),

\[
\epsilon^{-5/2}c_j^{(s)}(1-\epsilon)
\longrightarrow\frac{2}{\sqrt{2\pi u}}
\left(1-\frac{t}{3u}\right),
\tag{I.5.3}
\]

and the first positive band satisfies
\(\epsilon\min\{j:c_j^{(s)}(1-\epsilon)>0\}\to t/3\).

**Proof of (I.5.1).** Set \(x=\epsilon k/t\) in the positive-part sum (I.4.1),
so \(x\geq1\). Uniformly on compact subsets of \([1,\infty)\), Stirling's
formula in (I.3.2) gives

\[
\Pr(T_t=k)
=\frac{t}{\sqrt{2\pi}k^{3/2}}(1+o(1))
\exp\left[-\frac{t\epsilon}{2}\frac{(x-1)^2}{x}\right].
\tag{I.5.4}
\]

Indeed, putting \(r=t/k\leq\epsilon\), the exponential part is
\(k[\epsilon-r+(1-r)\log\{(1-\epsilon)/(1-r)\}]\); its quadratic term is
\(-k(\epsilon-r)^2/2\), and the remainder is \(O(k\epsilon^3)\) on compact
\(x\)-ranges when \(t\epsilon\) is bounded. The prefactor is
\(t/[k\sqrt{2\pi(k-t)}]\), asymptotic to the one in (I.5.4).

The Poisson mass bound obtained by dropping its nonpositive relative-entropy
exponent gives \(\Pr(T_t=k)\leq C t k^{-3/2}\) for all \(k\geq t/\epsilon\)
and small \(\epsilon\). Thus the scaled summands are dominated by an
integrable constant times \((1-x^{-1})x^{-3/2}\), including the infinite
tail. The mesh is \(\epsilon/t\to0\), and the Riemann sum in (I.4.1) therefore
converges to (I.5.1). The lower endpoint has zero integrand, so integer rounding
of the maximizing band has no effect.

**Proof of (I.5.2).** Write \(T_t\) as the sum of \(t\) independent one-root
total progenies. For one root,
\(\mathbb ET_1=1/\epsilon\),
\(\operatorname{Var}(T_1)=q/\epsilon^3\), and
\(\mathbb ET_1^3=(1+2q)/\epsilon^5\). These follow by differentiating the
generating equation. The Lyapunov ratio is at most
\(C/\sqrt{t\epsilon}\), because \(q\to1\). Hence

\[
Z_t=\frac{T_t-t/\epsilon}{\sqrt{tq/\epsilon^3}}
\Longrightarrow N(0,1),\qquad \mathbb EZ_t^2=1.
\]

The last identity provides uniform integrability of \((Z_t)_+\). Put
\(d=\sqrt{q/(t\epsilon)}\to0\). Then

\[
\mathbb E\left(1-\frac{t/\epsilon}{T_t}\right)_+
=d\,\mathbb E\frac{(Z_t)_+}{1+d(Z_t)_+}
\sim\frac d{\sqrt{2\pi}}.
\]

Substituting into (I.4.1) proves (I.5.2).

For fixed \(t\), the same Stirling--Riemann-sum argument on
\(\epsilon k\in[u,\infty)\) yields (I.5.3). Its limiting function changes
sign only at \(u=t/3\). Applying the exact monotonicity (I.4.3) to points on
either side of \(t/3\) gives the first-positive-band limit. \(\square\)

For \(0<\kappa<\infty\), the normalized progeny
\(X=\epsilon T_t/t\) also converges to the inverse-Gaussian law of mean one
and shape \(\kappa\), with density
\(\sqrt{\kappa/(2\pi x^3)}\exp[-\kappa(x-1)^2/(2x)]\). This identifies the
same crossover. For completeness, put
\(B(e^{-\lambda\epsilon/t})=1-d_\epsilon\) for \(\lambda\geq0\).
The generating equation gives
\(-\log(1-d_\epsilon)-(1-\epsilon)d_\epsilon
=\lambda\epsilon/t\).
Since the left side is at least \(\epsilon d_\epsilon\),
\(d_\epsilon/\epsilon\) is bounded when \(t\epsilon\to\kappa>0\).
Taylor expansion now yields
\(d_\epsilon/\epsilon\to\sqrt{1+2\lambda/\kappa}-1\). Thus

\[
\mathbb E e^{-\lambda X}
=B(e^{-\lambda\epsilon/t})^t
\longrightarrow
\exp\{\kappa(1-\sqrt{1+2\lambda/\kappa})\}.
\]

The expression on the right is the Laplace transform of the stated
density, as follows by the elementary Gaussian integral, and is continuous
at zero. The Laplace-transform continuity theorem proves the assertion.
The proof of (I.5.1) above does not require importing this distributional
limit.

## Part J. Sharp optimization over every atom location

### J. Definitions and main results

Fix \(a>0\), let \(N\sim\operatorname{Poisson}(a)\), and put
\(\epsilon=1-q\). Conditional on \(N=r\), the cumulative intensity is
\[
 H_r(t)=\min(t,\ell)+\frac{a}{r+1}
 \min\{(t-\ell)_+,\beta(r+1)\}+(t-\ell-\beta r)_+.
\]
Write \(\Psi(a,\beta,\ell;q)\) for the averaged probability of some
crossing \(N_{\rm PPP}([0,qk])\ge k\), \(k\ge1\). Thus \(\Psi\) is the
original all-null FDR. Set
\[
 p_k(q)=e^{-qk}(qk)^{k-1}/k!,\qquad
 c_j(q)=\frac{\epsilon}{q}\sum_{k\ge j}
                     (\epsilon-k^{-1})p_k(q).
\]
For every \(\ell\ge0\), choose
\[
 j=\lfloor\ell/q\rfloor+1,\qquad
 u=\frac{qj-\ell}{\beta}\in(0,q/\beta].                 \tag{J1}
\]
The redundant representation with \(u=0\) is also allowed. Define
\[
 f_u(r)=-\min(u,r)+\frac{a\min(u,r+1)}{r+1},\qquad g(r)=a-r,
\]
\[
 V_a(u)=\mathbb E f_u(N)^2,\quad
 C_a(u)=\mathbb E[f_u(N)g(N)],\quad D_a(u)=C_a(u)-V_a(u). \tag{J2}
\]
A symbol \(C\) without arguments denotes a bound constant.

**Theorem J1 (all-location uniform expansion).** There are
\(\beta_0,C>0\), depending only on \(a\), such that for every
\(q\in[1/2,1)\), \(0<\beta\le\beta_0\), and \(\ell\ge0\),
\[
 \left|\Psi-q-\beta^2b_j(q,u)\right|
 \le C\beta^3\epsilon\bigl(j^{-3/2}+\epsilon^2j^{-1/2}\bigr), \tag{J3}
\]
where
\[
 \begin{split}
 b_j(q,u)
 &=a c_{j+1}(q)+\epsilon p_j(q)
       \left\{\frac{j-1}{qj}V_a(u)-C_a(u)\right\}\\
 &=(a-V_a(u))c_{j+1}(q)+V_a(u)c_j(q)
                         -\epsilon p_j(q)D_a(u).
 \end{split}                                           \tag{J4}
\]
This includes \(j=1\), all threshold boundary layers, all bands outside
\(j\asymp1/\epsilon\), and every relative rate of \(\beta,\epsilon\).

Let
\[
 j_*(q)=\lceil1/\epsilon\rceil,\qquad c_*(q)=c_{j_*(q)}(q).
\]
The prior formula \(c_j-c_{j+1}=\epsilon p_j(\epsilon-j^{-1})/q\)
shows that \(c_*\) is the maximum over integer bands. When
\(1/\epsilon\) is integer, the next band is tied.

**Theorem J2 (sharp global expansion, uniform up to criticality).**
After decreasing \(\beta_0\) if necessary, for all
\(q\in[1/2,1)\), \(0<\beta\le\beta_0\),
\[
 \boxed{\left|\sup_{\ell\ge0}\Psi(a,\beta,\ell;q)
                -q-a\beta^2c_*(q)\right|
          \le C\beta^3(1-q)^{5/2}.}                    \tag{J5}
\]
The supremum is attained and is strictly greater than \(q\).
Consequently, along every joint path \(\beta\downarrow0\),
\(\epsilon\downarrow0\),
\[
 \boxed{\frac{\max_{\ell\ge0}\Psi(a,\beta,\ell;1-\epsilon)
                            -(1-\epsilon)}
                  {a\beta^2\epsilon^{5/2}}
          \longrightarrow\frac4{3\sqrt{2\pi}}.}       \tag{J6}
\]
There is no condition relating the limiting rates.

**Theorem J3 (complete boundary profile and near-optimal locations).**
Let \(s=\epsilon j\) stay in a compact subinterval of \((0,\infty)\), and
put
\[
 h(s)=\frac2{\sqrt{2\pi s}}\left(1-\frac1{3s}\right).
\]
Uniformly over that compact interval and every allowed phase,
\[
 \frac{\Psi-q}{\beta^2\epsilon^{5/2}}
 =a h(s)-\frac{D_a(u)}{\sqrt{2\pi}s^{3/2}}+o(1)        \tag{J7}
\]
as \((\beta,\epsilon)\to(0,0)\). Here \(D_a(0)=0\),
\(D_a(u)>0\) for every finite \(u>0\), and \(D_a(u)\to0\) as
\(u\to\infty\). Any sequence satisfying
\[
 \Psi(a,\beta,\ell;q)
 =\max_{\lambda\ge0}\Psi(a,\beta,\lambda;q)
                       +o(\beta^2\epsilon^{5/2})       \tag{J8}
\]
must obey
\[
 \epsilon j\longrightarrow1,\qquad D_a(u)\longrightarrow0. \tag{J9}
\]
Thus a finite, nonzero limiting boundary coordinate has a strict
leading-order loss. A near-optimal sequence can approach \(u=0\), escape
to \(u=\infty\), or alternate between these possibilities; no unique
finite-parameter maximizing phase is asserted.

**Corollary J4 (every fixed nominal level).** For every fixed
\(q\in(0,1)\), including levels below \(1/2\),
\[
 \sup_{\ell\ge0}\Psi(a,\beta,\ell;q)
       =q+a\beta^2\max_{j\ge1}c_j(q)+O_{a,q}(\beta^3)
       \qquad(\beta\downarrow0).                       \tag{J10}
\]
This is optimization of the actual probability over all locations,
followed by a small-\(\beta\) expansion. It is stronger than optimizing
coefficients obtained only for fixed location configurations.

### J. Boundary covariance lemma

Put \(v_r=\min(1,u/r)\), \(r\ge1\), assigning any value to \(v_0\).
Then \(f_u(r)=a v_{r+1}-r v_r\). The Poisson shift identity gives
\[
 \mathbb E f_u(N)=0,\qquad
 C_a(u)=a\mathbb E v_{N+1}=\mathbb E\min(N,u)\le a,    \tag{J11}
\]
\[
 V_a(u)=a\mathbb E v_{N+1}^2
             +a^2\mathbb E(v_{N+2}-v_{N+1})^2.         \tag{J12}
\]
Indeed, the square expansion uses
\(\mathbb E[Nv_Nv_{N+1}]=a\mathbb E[v_{N+1}v_{N+2}]\) and
\(\mathbb E[N^2v_N^2]=a\mathbb E v_{N+1}^2+a^2\mathbb E v_{N+2}^2\).
Writing \(\pi_r=e^{-a}a^r/r!\), a second shift gives
\[
 D_a(u)=\sum_{r\ge1}\pi_r
 \{r v_r(1-v_r)-r(r-1)(v_r-v_{r-1})^2\}.              \tag{J13}
\]
For \(u=k+\theta\), integer \(k\ge0\), \(0\le\theta<1\), the braces equal
\[
 \begin{cases}
 0,&r\le k,\\
 \theta(1-\theta),&r=k+1,\\
 u(1-u/(r-1)),&r\ge k+2.
 \end{cases}                                         \tag{J14}
\]
The term involving \(v_0\) has coefficient zero. Every displayed term
is nonnegative, and for \(u>0\) the last line is strictly positive.
Consequently
\[
 0\le V_a(u)\le C_a(u)\le a,\qquad D_a(u)>0\quad(u>0). \tag{J15}
\]
At \(u=0\), \(f_u=0\). As \(u\to\infty\), \(f_u(N)\to a-N\),
dominated by \(a+N\), so \(V_a,C_a\to a\). Dominated convergence also
proves continuity of \(D_a\) on \([0,\infty)\).

Finally \((j-1)/(qj)-1=(\epsilon-j^{-1})/q\), which proves the second
line of (J4) and hence
\[
 b_j(q,u)\le a\max\{c_j(q),c_{j+1}(q)\}.              \tag{J16}
\]

### J. Exact two-increment response

Let \(F_j^{(2)}(d_1,d_2)\) be the crossing probability when increments
\(j,j+1\) have means \(q+d_1,q+d_2\), initially nonnegative. Let
\(d=d_1+d_2\), and let \(F_j^*(d)\) be the entire one-increment response
from Part G. Then
\[
 F_j^{(2)}(d_1,d_2)
 =F_{j+1}^*(d)+\epsilon p_j(q)d_1e^{-d}
                          (1+d_1/(qj))^{j-1}.         \tag{J17}
\]
The right side defines an auxiliary entire function for all real
\(d_1,d_2\); invalid negative means are never treated as probabilities.

To derive (J17), apply the finite-burst identity with \(K=2\).
Its path variables are
\(A=Z_1+Z_2-1\) and \(D=\max(Z_1,Z_1+Z_2-1)\).
The correction is nonempty only for \(Z_2=0\), when it equals
\(g_0 B^{Z_1-1}\). Since \(g_0=\epsilon e^q\) and
\(B=z e^{q(B-1)}\), the survival generating function reduces to
\[
 \frac{\epsilon z^{-1}e^{d(B-1)}}{1-z}
              -\epsilon e^{-d_2}z^{-1}e^{d_1(B-1)}.
\]
Coefficient extraction by Lagrange inversion gives (J17), including
\(j=1\). Analytic continuation proves the stated auxiliary identity.

For the atom at (J1), the first actual excess is exactly
\[
 d_1=\beta f_u(N),\qquad
 d_2=\beta(g(N)-f_u(N)),\qquad d=\beta g(N).           \tag{J18}
\]
This follows by evaluating \(H_N\) at \(qj=\ell+\beta u\).
When the disturbance ends within two increments, (J17) is its actual
conditional response. It also covers realizations ending in one
increment, since then \(f_u(N)=g(N)\) and \(d_2=0\).

### J. Uniform control of the tail crossing more than two cells

Write \(x=q-\beta u\in[0,q]\), with the upper endpoint only for the
redundant representation \(u=0\). The actual burst length is
\[
 K_N=\left\lceil\frac{x+\beta(N+1)}q\right\rceil,\qquad
 K_N\le C(1+\beta N),\quad
 |d|+|d_1|\le C\beta(a+N).                             \tag{J19}
\]
It exceeds two only if
\[
 N+1>u+q/\beta\ge1/(2\beta).                          \tag{J20}
\]
This is uniform over every phase.

For \(j\ge2\), the finite-burst comparison (B4) of Part G bounds
the difference between the actual burst response and \(F_j^*(d)\) by
\[
 C\epsilon j^{-3/2}
 \{K_N^2(K_N+|d|)+|d|K_Ne^{3|d|}\}.                   \tag{J21}
\]
The exact tail identity
\[
 F_j^*(d)-q=\epsilon d\sum_{k\ge j}
 p_k(q)e^{-d}(1+d/(qk))^{k-1}                         \tag{J22}
\]
and \(|e^{-d}(1+d/(qk))^{k-1}|\le e^{3|d|}\) bound the change
from \(j\) to \(j+1\) by
\(C\epsilon j^{-3/2}|d|e^{3|d|}\). The second term in (J17) is bounded
by \(C\epsilon j^{-3/2}|d_1|e^{|d|+2|d_1|}\).
Together these give an \(\epsilon j^{-3/2}\) factor times a fixed
polynomial in \(1+\beta N\) and \(e^{C\beta(a+N)}\).

For \(j=1\), a separate argument preserves \(\epsilon\). Given a burst,
survival requires \(D=0\) and \(M\le-A\), where
\(A=C_{\rm count}-K_N+1\). The uniform homogeneous-queue bound
\(\Pr(M=m)\le e\epsilon\) therefore gives
\[
 S_1^{\rm burst}\le e\epsilon K_N.                    \tag{J23}
\]
By (J17) and \(|S_2^*(d)|\le\epsilon e^{2|d|}\), the auxiliary
two-increment survival function has absolute value at most
\(\epsilon e^{2|d|}+\epsilon p_1|d_1|e^{|d|}\).
Their difference has the same polynomial/exponential domination,
multiplied by \(\epsilon\).

For small enough \(\beta\), (J20) implies \(N>1/(4\beta)\).
For every fixed integer \(L>0\),
\({\bf1}_{\{N>1/(4\beta)\}}\le(4\beta N)^L\).
Poisson exponential moments now imply
\[
 \left|\Psi-\mathbb E F_j^{(2)}
       (\beta f_u(N),\beta(g(N)-f_u(N)))\right|
       \le C_L\beta^L\epsilon j^{-3/2}.               \tag{J24}
\]
The estimate is uniform for all \(j\ge1\) and all phases. In particular,
a probability error independent of \(\epsilon\) is never introduced.

### J. Taylor expansion without a band-scale restriction

For \(m\ge2\), we first claim
\[
 \left|\mathbb E F_m^*(\beta(a-N))-q-a\beta^2c_m(q)\right|
 \le C\beta^3\epsilon(\epsilon^2m^{-1/2}+m^{-3/2}).     \tag{J25}
\]
This is Part G's Taylor argument before restricting
\(\epsilon m\) to a compact set. The details needed for all bands follow.

For \(|t|\le qm/2\), write the summands of (J22) as
\(p_k(q)f_k(t)\), where
\[
 f_k(t)=t e^{L_k(t)},\quad
 L_k(t)=-t+(k-1)\log(1+t/(qk)).
\]
Their exact derivatives are
\[
 L'_k=\frac{\epsilon k-1-t}{qk+t},\quad
 L''_k=-\frac{k-1}{(qk+t)^2},\quad
 L'''_k=\frac{2(k-1)}{(qk+t)^3}.
\]
Thus
\[
 |f'''_k(t)|\le C(1+|t|)^4e^{5|t|}
                           (\epsilon^2+k^{-1}),
\]
and \(p_k(q)\le Ck^{-3/2}\) gives
\[
 |(F_m^*)'''(t)|
 \le C\epsilon(\epsilon^2m^{-1/2}+m^{-3/2})
                         (1+|t|)^4e^{5|t|}.           \tag{J26}
\]
If \(|d|>qm/2\), then \(m\le4|d|\) and \(|d|\ge1/2\). Use
\[
 |F_m^*(d)-q|\le C\epsilon e^{2|d|},\quad
 |(F_m^*)'(0)|\le C\epsilon m^{-1/2},\quad
 |c_m|\le C\epsilon(\epsilon m^{-1/2}+m^{-3/2}).
\]
These bound the Taylor remainder by
\(C\epsilon m^{-3/2}|d|^3e^{2|d|}\). For the only additional term
relative to the compact-band proof, observe explicitly that
\(\epsilon^2m^{-1/2}d^2
 \le4\epsilon^2m^{-3/2}|d|^3\).
Averaging these bounds, using \(\mathbb E d=0\),
\(\mathbb E d^2=a\beta^2\), and the exponential moments of \(N\),
proves (J25).

For the second term of (J17), let \(f=f_u(N)\), \(g=a-N\), and set
\[
 T(t)=t f e^{-tg}(1+tf/(qj))^{j-1}.
\]
Then \(T'(0)=f\) and
\(T''(0)=2f\{-g+(j-1)f/(qj)\}\). Direct polynomial differentiation gives
\[
 |T'''(t)|\le
 C(1+t(|f|+|g|))(|f|+|g|)^3e^{t(|g|+2|f|)}
 \quad(0\le t\le\beta).                              \tag{J27}
\]
Indeed, the absolute \(r\)-th derivative of the integer power is at
most \((2|f|)^r e^{2t|f|}\) if \(r\le j-1\), and zero otherwise.
This includes \(j=1\) and zero bases. Since \(|f|,|g|\le a+N\), its
expectation is bounded uniformly in every phase and band. Using
\(\mathbb E f=0\) yields
\[
 \epsilon p_j\mathbb E T(\beta)
 =\beta^2\epsilon p_j
   \{(j-1)V_a(u)/(qj)-C_a(u)\}
       +O(\beta^3\epsilon j^{-3/2}).                  \tag{J28}
\]
Combining (J25) for \(m=j+1\), (J28), and (J24) for \(L=3\)
proves Theorem J1.

### J. Removing the small-band obstruction to global optimization

There are absolute \(\eta,\kappa>0\) such that
\[
 \max(c_j(q),c_{j+1}(q))
 \le-\kappa\epsilon j^{-3/2}\quad(\epsilon j\le\eta).  \tag{J29}
\]
Stirling's inequalities give \(p_k(q)\le Ck^{-3/2}\).
Moreover \(\log(qe^{1-q})\ge-\epsilon^2\) for \(\epsilon\le1/2\).
If \(\epsilon m\le1\), then for \(m\le k\le2m\) they also give
\(p_k(q)\ge c k^{-3/2}\), with absolute \(c>0\). Consequently
\[
 \sum_{k\ge m}p_k\le C m^{-1/2},\qquad
 \sum_{k\ge m}p_k/k\ge c' m^{-3/2},
\]
and hence
\[
 c_m(q)\le(\epsilon/q)m^{-3/2}(C\epsilon m-c').
\]
Choosing a sufficiently small bound on \(\epsilon m\) and applying it
to both \(m=j\) and \(m=j+1\le2j\) proves (J29).

Equations (J16), (J3), and (J29), after decreasing \(\beta_0\), imply
\[
 \Psi-q\le-\tfrac12a\kappa\beta^2\epsilon j^{-3/2}<0
                    \quad(\epsilon j\le\eta).        \tag{J30}
\]
The remainder is a factor \(O(\beta)\) smaller because
\(\epsilon^2j\le\epsilon\eta\). This includes \(j=1\) and growing
\(j\) with \(\epsilon j\to0\).

For every remaining band \(j>\eta/\epsilon\),
\[
 C\beta^3\epsilon(j^{-3/2}+\epsilon^2j^{-1/2})
                  \le C_\eta\beta^3\epsilon^{5/2}.   \tag{J31}
\]
Together with (J16), this proves
\[
 \Psi\le q+a\beta^2c_*(q)+C\beta^3\epsilon^{5/2}.      \tag{J32}
\]
It also holds in (J30), since \(c_*(q)>0\).

For the matching lower bound choose
\(\ell=q(j_*(q)-1)\), exactly the preceding grid point. Theorem U of
Part G applies with gap \(1/4\), because \(q\ge1/2\) and
\(1\le\epsilon j_*\le3/2\). It gives
\[
 \Psi\ge q+a\beta^2c_*(q)-C\beta^3\epsilon^{5/2}.      \tag{J33}
\]
This proves (J5).

### J. Attainment, critical limit, and localization

There is an absolute \(c_0>0\) such that
\(c_*(q)\ge c_0\epsilon^{5/2}\) for \(q\in[1/2,1)\). Restrict its
nonnegative sum to integer \(2/\epsilon\le k\le3/\epsilon\):
\(\epsilon-k^{-1}\ge\epsilon/2\), \(p_k\ge c k^{-3/2}\), and there
are order \(1/\epsilon\) terms. Thus (J33) exceeds \(q\) uniformly
for sufficiently small \(\beta\).

The function \(\ell\mapsto\Psi\) is continuous. Finite-prefix crossing
probabilities are continuous in the finitely many intensity values;
averaging over \(N\) preserves that property. Since \(H_r(t)\le t+a\beta\),
\[
 \Pr(\text{some crossing with }k\ge K)
 \le\sum_{k\ge K}
       \Pr\{\operatorname{Poisson}(qk+a\beta)\ge k\}
 \longrightarrow0
\]
uniformly in \(\ell,r\), for fixed \(q<1,\beta\). A fixed Chernoff
tilt with \(q(e^\theta-1)-\theta<0\) proves the last convergence.
Thus the infinite-prefix limit is uniform. Also \(\Psi\to q\) as
\(\ell\to\infty\), by (J3) and the coefficient bounds, or by comparison
of the common prefix with the homogeneous process. Continuity, this
limit, and a value above \(q\) imply attainment of the supremum.

The previously proved uniform Borel-tail Riemann limit is
\[
 \epsilon^{-5/2}c_j(1-\epsilon)\longrightarrow h(s)
                       \quad(\epsilon j\to s>0).     \tag{J34}
\]
Since \(\epsilon j_*\to1\), (J5) and (J34) prove (J6).

To obtain (J7), use (J4), \(0\le V_a,D_a\le a\), and
\[
 \frac{\epsilon p_j(q)}{\epsilon^{5/2}}
       \longrightarrow\frac1{\sqrt{2\pi}s^{3/2}},
 \qquad
 \frac{c_j-c_{j+1}}{\epsilon^{5/2}}=O(\epsilon)        \tag{J35}
\]
uniformly on positive compact \(s\)-intervals. The normalized remainder
in (J3) is \(O(\beta)\) there. Equations (J34)–(J35) give the claimed
uniform profile even when \(u\) varies without a limit.

A near-optimal sequence cannot have small \(\epsilon j\), by (J30).
For large \(s=\epsilon j\), use \(c_j(q)\le C\epsilon^2j^{-1/2}\)
in (J3) and (J16) to obtain
\[
 \frac{\Psi-q}{\beta^2\epsilon^{5/2}}
 \le C_a s^{-1/2}
          +C_a\beta(s^{-3/2}+\epsilon s^{-1/2}).       \tag{J36}
\]
Thus sufficiently large \(s\) is also separated from the positive
global optimum. All near-optimal sequences eventually lie in a fixed
positive compact scale interval. The function \(h\) has its unique
maximum at \(s=1\). Equation (J7), \(D_a\ge0\), and (J6) force
\(\epsilon j\to1\) and \(D_a(u)\to0\), proving (J9). Continuity and
strict positivity of \(D_a\) imply eventual avoidance of every compact
subinterval of \(u\in(0,\infty)\).

### J. Proof of the all-level corollary

Fix any \(q\in(0,1)\); no criticality-uniform constant is claimed in
this section. All steps comparing true bursts with two-increment
responses remain valid with constants depending on \(q\):
the coefficient bound becomes \(C_q|v|n^{-3/2}\), the exponential
bound becomes \(e^{(1+1/q)|d|}\), and the tail threshold is
\(N+1>q/\beta\). These give an error \(O_{a,q,L}(\beta^L)\)
uniform over every band and phase, including \(j=1\).

A particularly simple bound controls the one-increment Taylor remainder
uniformly over all bands. In the algebra of absolutely summable
coefficient series, \(B\) has norm one, and \(B-1\) has norm two.
The coefficient formula
\[
 S_m^*(d)=\epsilon[z^{m-1}]
                 \frac{e^{d(B-1)}}{1-z}
\]
therefore gives
\[
 \sup_{m\ge1}|(S_m^*)'''(d)|
                  \le8\epsilon e^{2|d|}.             \tag{J37}
\]
Indeed, extraction after multiplication by \(1/(1-z)\) is a partial
coefficient sum, bounded by the absolute coefficient norm; the latter
is at most \(\|(B-1)^3\|_1\|e^{d(B-1)}\|_1\).
This argument also rigorously justifies the differentiation.
After averaging \(d=\beta(a-N)\), the Taylor error is
\(O_a(\beta^3)\), uniformly in \(m\). For the second term in (J17),
the proof of (J27) works with \(2|f|\) replaced by \(|f|/q\);
also \(p_j\le1\). Thus its Taylor error is
\(O_{a,q}(\beta^3)\), uniformly over \(j,u\). We have proved
\[
 \Psi=q+\beta^2b_j(q,u)+O_{a,q}(\beta^3)
\]
uniformly over all locations. Equation (J16) proves the upper bound
in (J10).

For the lower bound choose the fixed integer \(j_*(q)\) and
\(\ell=q(j_*(q)-1)\), so \(u=q/\beta\). On \(N+1\le q/\beta\),
\(f_u(N)=g(N)\). On its complement, \(|f_u|,|g|\le a+N\),
and Poisson tails show
\(V_a(u)=a+O_{a,q,L}(\beta^L)\),
\(C_a(u)=a+O_{a,q,L}(\beta^L)\) for every \(L\).
Equation (J4) gives \(b_{j_*}=a c_*+O_{a,q,L}(\beta^L)\).
This proves the matching lower bound and Corollary J4.

## Part K. Sharp optimization of non-null FDR at every fixed level

Fix \(s\geq0\) origin alternatives, write \(t=s+1\), and use the original
single-heavy-atom null Poisson experiment. Let
\(\operatorname{FDR}_s(a,\beta,\ell;q)\) be the expected false discovery
proportion, not the probability of a rejection. The Palm identity and
single-band response are proved in Part I. Write \(c_j^{(s)}(q)\) for
its curvature and \(C_t(q)=\max_jc_j^{(s)}(q)>0\).

### K. Exact two-band FDR response

Change consecutive null means at bands \(j,j+1\) to \(q+d_1,q+d_2\),
and put \(d=d_1+d_2\). Let \(F_{s,j}(d_1,d_2)\) denote its true FDR
with \(s\) origin alternatives. For nonnegative changed means and
\(j\geq t\), the exact identity is
\[
 F_{s,j}(d_1,d_2)
 =F_{s,j+1}^{*}(d)
 +\frac{\epsilon}{t}d_1e^{-d}p_j^{(t)}(q)
       \left(1+\frac{d_1}{qj}\right)^{j-t},
 \quad
 p_j^{(t)}(q)=\frac tj e^{-qj}\frac{(qj)^{j-t}}{(j-t)!}. \tag{K1}
\]
Here \(F_{s,h}^*(d)\) denotes the analytic one-band response, and
\(\epsilon=1-q\). If \(j\lt t\), the correction vanishes and the response
is \(F_{s,j+1}^*(d)\).

**Proof.** In the Palm configuration there are \(t\) origin points.
Its last rejection index is \(R_t\geq t\). The exact Palm formula gives
\[
 F_{s,j}-q=
 \mathbb E\left[\frac{d_1}{R_t}\mathbf1_{\{R_t\geq j\}}
              +\frac{d_2}{R_t}\mathbf1_{\{R_t\geq j+1\}}\right].
\]
For \(k\geq\max(j+1,t)\), the probability of \(R_t=k\) is
\(\epsilon\Pr\{\operatorname{Pois}(qk+d)=k-t\}\):
exactly that many null points are present and all later homogeneous
increments must survive strictly. At \(k=j\geq t\), the first future
increment has mean \(q+d_2\); strict survival of this future has
probability \(\epsilon e^{-d_2}\). Thus
\[
 \Pr(R_t=j)
 =\epsilon e^{-d_2}\Pr\{\operatorname{Pois}(qj+d_1)=j-t\}.
\]
Splitting the Palm expectation at \(j\) yields (K1). For \(j\lt t\),
\(R_t\) can never equal \(j\), and both perturbations are included at
every feasible index. This also proves the formula at \(j=t-1\).
The right side has the usual entire continuation, used only as algebra
if a changed mean is negative. \(\square\)

### K. Boundary contraction and sharp optimization at every fixed level

Let \(f_u,V_a,C_a\) be as in the boundary covariance lemma in Part J. Substituting
\(d_1=\beta f_u(N)\), \(d_2=\beta(a-N-f_u(N))\) in (K1), the quadratic
coefficient for \(j\geq t\) is
\[
 b_j^{(s)}(u;q)
 =a c_{j+1}^{(s)}(q)
  +\frac{\epsilon}{t}p_j^{(t)}(q)
       \left\{\frac{j-t}{qj}V_a(u)-C_a(u)\right\}.      \tag{K2}
\]
For \(j\lt t\), it is \(a c_t^{(s)}(q)\). The exact adjacent difference is
\[
 c_j^{(s)}-c_{j+1}^{(s)}
 =\frac{\epsilon}{t}p_j^{(t)}
       \left(\frac{j-t}{qj}-1\right).
\]
Consequently (K2) can be written as
\[
 b_j^{(s)}
 =(a-V_a)c_{j+1}^{(s)}+V_a c_j^{(s)}
  -\frac{\epsilon}{t}p_j^{(t)}(C_a-V_a)
 \leq a\max\{c_j^{(s)},c_{j+1}^{(s)}\}.               \tag{K3}
\]
This uses the nonnegative weights and remainder in the boundary covariance lemma in Part J; no
assumption of independent adjacent perturbations has been made.

**Theorem K1 (actual FDR optimized over every location).** For every
fixed \(a>0\), \(0\lt q<1\), and integer \(s\geq0\),
\[
 \sup_{\ell\geq0}\operatorname{FDR}_s(a,\beta,\ell;q)
 =q+a\beta^2 C_{s+1}(q)+O_{a,q,s}(\beta^3)
 \quad(\beta\downarrow0).                            \tag{K4}
\]
In fact the constants in this fixed-level error can be chosen independently
of \(s\). The coefficient \(C_{s+1}(q)\) and its maximizing band
\(\lceil(s+1)/(1-q)\rceil\), with its stated integer tie, are those of
Part I. This theorem places the supremum outside the expansion of the actual FDR and permits the atom location to depend arbitrarily on \(\beta\),
including threshold boundary layers and diverging bands.

**Proof.** For any location let
\(j=\min\{k\geq1:qk>\ell\}\) and \(u=(qj-\ell)/\beta\).
Then \(0\lt u\leq q/\beta\). The first cumulative perturbation is exactly
\(\beta f_u(N)\). On an event \(N\leq q/(16\beta)\), with
\(\beta\leq q/[16(a+1)]\), the entire disturbed interval has length
less than \(q\), hence it lies within the first two grid cells starting
at \(j\). Also
\[
 |f_u(N)|\leq a+N,\qquad
 |a-N-f_u(N)|\leq2(a+N);
\]
therefore the two changed rates along the line from the homogeneous rates
to their proposed values are bounded below by \(q/2\).

For a bounded function of independent Poisson increments, a derivative in
one mean is the expectation of its forward difference. A mixed derivative
of total order three has absolute value at most \(2^3\), uniformly in
the increment indices, in the unaffected increments and in the number
of origin alternatives. Apply this identity to the bounded false
discovery proportion, after averaging all unaffected increments. The
multivariate Taylor remainder is at most
\(C\beta^3(a+N)^3\), uniformly in \(j,u,s\), on the displayed event.
Its expectation is \(O_a(\beta^3)\).

The complementary Poisson tail and every fixed polynomial moment
there are smaller than every power of \(\beta\), at fixed \(a,q\).
The true FDP is bounded by one. First- and second-order derivative
coefficients have the same uniform forward-difference bounds.
Thus removing the truncation restores the exact centering and covariance
with an \(O_{a,q}(\beta^3)\) error, uniformly over every location and \(s\).
We have proved
\[
 \operatorname{FDR}_s(a,\beta,\ell;q)
 =q+\beta^2 b_j^{(s)}(u;q)+O_{a,q}(\beta^3).           \tag{K5}
\]
The upper bound in (K4) follows from (K3), including \(j\lt t\).

For the lower bound, put the atom at the midpoint of a maximizing band:
\(\ell=q(j_*-1/2)\). On the same type of high-probability count event,
its disturbance is confined to that single band. The one-band density
Taylor expansion has the same uniform remainder and gives
\(q+a\beta^2 c_{j_*}^{(s)}+O_{a,q}(\beta^3)\).
This proves (K4). \(\square\)

The absolute error in (K4) alone is not a relative approximation when
\(s\) grows so quickly that \(C_{s+1}(q)\) becomes small. Nor does it by
itself justify exchanging \(\beta\downarrow0\) and \(q\uparrow1\).
The stronger all-null high-level global theorem controls precisely that
vanishing scale. A simultaneous true-FDR theorem with growing signals
would require a correspondingly sharper uniform remainder.

## Part L. A sharp envelope over every heterogeneous score placement

### L. Model, budgets, and the result

Fix finitely many rare classes with intensities \(a_i>0\), relative weights
\(b_i>0\), and arbitrary nonnegative scores \(\ell_i\). The physical rare
weight scale is \(\beta b_i\). Calibration counts are independent
\(N_i\sim\operatorname{Pois}(a_i)\). Define the deterministic budgets

\[
 K=\sum_i a_i b_i,\qquad
 V=\sum_i a_i b_i^2,\qquad
 W=\sum_i a_i b_i^3,
\tag{L.1}
\]

and the random total calibration mass \(S=\sum_i b_iN_i\). Exact score
ties use the actual weighted-conformal tie rule: their calibration weights
are pooled. They are not ordered artificially. Conditional on calibration,
null scaled p-values form the Poisson process obtained by the rare-weight
transport in the Part I. Its cumulative intensity obeys
\((x-\beta S)_+\le H_N(x)\le x+\beta K\).

Add \(s\ge0\) deterministic alternative points at zero. Let
\(\Psi_s(\beta,q;\boldsymbol\ell)\) be the true FDR of the full step-up
rule on the infinite grid \(q,2q,\ldots\). In particular, \(\Psi_0\) is
the full crossing probability, not a finite-grid approximation. Set
\(t=s+1\), \(\epsilon=1-q\), and let \(T_t\) be the total progeny of
\(t\) independent Poisson(\(q\)) Galton--Watson trees. Write

\[
 p_{t,k}=\Pr(T_t=k)
 =\frac tk e^{-qk}\frac{(qk)^{k-t}}{(k-t)!},\quad k\ge t,
\]
\[
 c_j^{(s)}(q)=\frac{\epsilon}{qt}
 \sum_{k\ge\max(j,t)}\left(\epsilon-\frac tk\right)p_{t,k},
 \qquad C_t(q)=\max_{j\ge1}c_j^{(s)}(q).
\tag{L.2}
\]

The previously derived exact maximizer is
\(j_* = \lceil t/\epsilon\rceil\), with \(j_*+1\) tied when
\(t/\epsilon\) is an integer. Equivalently,

\[
 C_t(q)=\frac{\epsilon}{qt}
       \mathbb E\left(\epsilon-\frac t{T_t}\right)_+>0.
\tag{L.3}
\]

Define

\[
 M_3=8K^3+6KV+W=\mathbb E(K+S)^3,
 \qquad M_1=4K^3+7KV+W.
\tag{L.4}
\]

**Theorem L1 (heterogeneous weights, clusters, and exact ties).** For every
\(q\in(0,1)\), \(s\ge0\), and \(\beta>0\),

\[
\begin{split}
 q+\beta^2VC_t(q)-\beta^3\left(\frac43M_3+\frac8qM_1\right)
 &\le \sup_{\ell_i\ge0}\Psi_s(\beta,q;\boldsymbol\ell)\\
 &\le q+\beta^2VC_t(q)
       +\beta^3\left(\frac43M_3+\frac{16}qM_1\right).
\end{split}
\tag{L.5}
\]

The same upper bound holds for each individual score configuration. The
lower bound is achieved as a bound on the actual FDR of the concrete
configuration \(\ell_i=q(j_*-1)\) for every class. Thus, for fixed \(q\),

\[
 \sup_{\boldsymbol\ell}\Psi_s
 =q+\beta^2VC_t(q)+O_{q,K,V,W}(\beta^3).
\tag{L.6}
\]

The remainder constant is independent of the number of classes, their
positions, every \(\beta\)-scale cluster, all tie patterns, and \(s\).
For equal weights \(b_i=1\), it gives the all-null result with
\(A=\sum_i a_i\), \(V=A\), and \(C_1=c_*\).

“Actual” in this statement means the full unbounded-grid FDR in the
weighted-conformal Poisson limit. A new finite-sample approximation rate
is not asserted. Although (L.5) is an absolute bound for all \(s\), it is
not a relative-error theorem when \(s\) or \(q\) varies so that
\(C_t(q)\) tends to zero.

### L. A bounded-functional Poisson Taylor lemma

Let \(X_k\) be independent Poisson variables of means \(q\), and let
\(\Phi\) be any measurable function of the whole sequence with
\(\|\Phi\|_\infty\le1\). Put
\(D_k\Phi(x)=\Phi(x+e_k)-\Phi(x)\). For an absolutely summable real
sequence \(d=(d_k)\) such that \(q+d_k\ge0\), let \(F(d)\) be the
expectation of \(\Phi\) under independent means \(q+d_k\). Define

\[
 L(d)=\mathbb E_0\sum_k d_kD_k\Phi,
 \qquad Q(d,e)=\frac12\mathbb E_0\sum_{k,l}d_ke_lD_kD_l\Phi.
\tag{L.7}
\]

Then

\[
 F(d)=F(0)+L(d)+Q(d,d)+R(d),\qquad
 |R(d)|\le\frac43\|d\|_1^3,
\tag{L.8}
\]
\[
 |Q(d,e)|\le2\|d\|_1\|e\|_1.
\tag{L.9}
\]

**Proof.** For finite support, the Poisson differentiation identity along
the segment of means \(q+u d_k\), \(0\le u\le1\), gives

\[
 \frac{d^r}{du^r}F(ud)
 =\mathbb E_{ud}\left(\sum_kd_kD_k\right)^r\Phi.
\]

All these means are nonnegative, including if some coordinates of \(d\)
are negative. At endpoints the identity follows by continuity of the
entire Poisson expectation. Since \(\|D_k\|\le2\), the third derivative
is bounded by \(8\|d\|_1^3\). Taylor's integral remainder proves (L.8).
The same operator norm gives (L.9). For general \(d\in\ell^1\), truncate
its coordinates. The product Poisson laws can be coupled coordinate by
coordinate so that the probability of any changed count is at most the
sum of the omitted absolute mean differences. Thus their expectations
of bounded \(\Phi\) converge. The linear and bilinear series converge
absolutely by their norm bounds, proving the assertion. \(\square\)

No exponential moment, lower bound on the perturbed means, or finite
number of affected grid cells is required by this lemma. Nonnegative
interpolation between the actual two mean vectors is the relevant fact.

For the FDR functional used here, let
\(R_s=\max\{k\ge1:s+\sum_{h\le k}X_h\ge k\}\), with value zero when
the feasible set is empty. Use
\(\Phi_s=(R_s-s)/(R_s\vee1)\). The last feasible index has exactly
\(R_s\) points below its threshold, so this is the actual FDP. It belongs
to \([0,1]\), and the homogeneous expectation is \(F_s(0)=q\). The
latter follows directly from the null-Poisson insertion identity:
after adding one zero, the null contribution is
\(\mathbb E[qR_{s+1}/R_{s+1}]=q\). Finiteness of every rejection index
follows from the Poisson strong law, since \(q<1\); a summable mean
perturbation changes only finitely many counts under a Poisson coupling.

### L. Compound Poisson boundary contraction

Consider one exact-score group, and for this section let \(K,V,W,S\)
refer to that group. For \(u\ge0\), put

\[
 v_u(x)=\min(1,u/x)\quad(x>0),\qquad v_u(0)=1,
\]
\[
 f_u=\sum_i a_i b_i v_u(S+b_i)-S v_u(S),\qquad
 \Delta=K-S.
\tag{L.10}
\]

At \(u=0\), this definition gives \(f_0=0\). For negative \(u\),
define \(f_u=0\), as appropriate before the group's transported start.
Let
\(U(u)=\mathbb Ef_u^2\) and \(C(u)=\mathbb E[f_u\Delta]\).

**Lemma L2 (compound contraction).**

\[
 \mathbb Ef_u=0,\qquad
 0\le U(u)\le C(u)
   =\sum_i a_i b_i^2\mathbb Ev_u(S+b_i)\le V.
\tag{L.11}
\]

**Proof.** The elementary Poisson shift identity gives, for integrable
\(h\),

\[
 \mathbb E[f_u h(N)]
 =\sum_i a_i b_i\mathbb E\!\left[
 v_u(S+b_i)\{h(N)-h(N+e_i)\}\right].
\tag{L.12}
\]

Taking \(h=1\) and \(h=K-S\) proves centering and the stated formula
for \(C\). Expanding the square of (L.10) and applying the shift identity
once and twice yields

\[
\begin{split}
 U={}&\sum_i a_i b_i^2\mathbb Ev_u(S+b_i)^2\\
 &+\sum_{i,j}a_i a_j b_i b_j\mathbb E[
  \{v_u(S+b_i+b_j)-v_u(S+b_i)\}
  \{v_u(S+b_i+b_j)-v_u(S+b_j)\}].
\end{split}
\tag{L.13}
\]

The double sum includes \(i=j\); its double shift corresponds to
\(N_i(N_i-1)\), not \(N_i^2\).
List the individual calibration particles in a realized group as
\(w_1,\ldots,w_n\), so \(S=\sum_lw_l\), and put
\(d_l=v_u(S-w_l)-v_u(S)\). Shifting (L.13) back to these particles gives

\[
 C-U=\mathbb E\left[
 v_u(S)(1-v_u(S))\sum_lw_l^2
 -\sum_{l\ne m}w_lw_m d_l d_m\right].
\tag{L.14}
\]

The expression inside the expectation is nonnegative for every realized
particle configuration. Indeed, it is zero if \(S\le u\). If \(S>u\),
set \(x=u/S\in[0,1)\) and \(p_l=w_l/S\). If there is one particle,
the double sum is empty and the claim is immediate. Otherwise every
\(p_l<1\), \(\sum_lp_l=1\), and

\[
 d_l=\min\left(1-x,\frac{xp_l}{1-p_l}\right),
 \qquad d_l^2\le\frac{x(1-x)p_l}{1-p_l}.
\tag{L.15}
\]

Weighted Cauchy--Schwarz now gives

\[
\begin{split}
 \sum_{l\ne m}p_lp_m d_ld_m
 &=\left(\sum_lp_ld_l\right)^2-\sum_lp_l^2d_l^2\\
 &\le\sum_lp_l(1-p_l)d_l^2
 \le x(1-x)\sum_lp_l^2.
\end{split}
\tag{L.16}
\]

Multiplication by \(S^2\) proves pointwise nonnegativity in (L.14).
Finally \(0\le v_u\le1\) proves \(C\le V\). \(\square\)

This is a property of the truncation \(v_u(x)=\min(1,u/x)\). No
contraction is asserted for an arbitrary bounded function of \(S\).

### L. The quadratic response of one score group at any boundary phase

Place one compound group at a deterministic score \(L\ge0\). Its
cumulative excess over homogeneous intensity is

\[
 D_N(x)=\beta f_{(x-L)/\beta}(N).
\tag{L.17}
\]

Its grid mean perturbations \(d_k=D_N(qk)-D_N(q(k-1))\) satisfy

\[
 \|d\|_1\le\beta(K+S),\qquad \mathbb Ed_k=0.
\tag{L.18}
\]

The bound follows from the signed intensity decomposition: a negative
unit-density calibration gap of length \(\beta S\), plus heavy test
intervals of total positive mass \(\beta K\). It also remains true if
some of those intervals overlap.

Let
\(j=\lfloor L/q\rfloor+1\) and \(u=(qj-L)/\beta\in(0,q/\beta]\).
Form the two-increment vector

\[
 \widetilde d_j=\beta f_u,\qquad
 \widetilde d_{j+1}=\beta(\Delta-f_u),
 \qquad\widetilde d_k=0\ (k\ne j,j+1).
\tag{L.19}
\]

It matches the first disturbed cumulative grid value and the final total
excess. It is used only inside the quadratic form \(Q\); if one of its
mean coordinates is negative on an exceptional realization, it is not
treated as a probability law.

The following exact local two-band identity identifies its Hessian.
For small deterministic \(d_1,d_2\), put \(d=d_1+d_2\). Let
\(F_{s,j}^{(1)}(d)\) be the single-increment FDR. Then

\[
 F_{s,j}^{(2)}(d_1,d_2)
 =F_{s,j+1}^{(1)}(d)+
 \frac{\epsilon}{t}p_{t,j}\,d_1e^{-d}
       \left(1+\frac{d_1}{qj}\right)^{j-t}
 \quad(j\ge t).
\tag{L.20}
\]

If \(j\lt t\), the second term is omitted. For completeness, the insertion
identity expresses the FDR as
\(q+\mathbb E[D(qR_t)/R_t]\). At \(R_t=k\ge\max(j+1,t)\), exact
contact followed by homogeneous strict survival gives mass
\(\epsilon\Pr\{\operatorname{Pois}(qk+d)=k-t\}\).
At \(k=j\ge t\), the next increment must be zero; its changed mean
multiplies future strict survival by \(e^{-d_2}\), giving mass
\(\epsilon e^{-d_2}\Pr\{\operatorname{Pois}(qj+d_1)=j-t\}\).
These two contributions prove (L.20). The strict homogeneous survival
probability is \(\epsilon\): summing last-exit masses with one forced
origin gives \(1=\eta\sum_{k\ge1}\Pr\{\operatorname{Pois}(qk)=k-1\}
=\eta\mathbb ET_1=\eta/\epsilon\).

The corresponding one-band formula is

\[
 F_{s,j}^{(1)}(d)=q+
 \epsilon d\sum_{k\ge\max(j,t)}\frac1k
 e^{-qk-d}\frac{(qk+d)^{k-t}}{(k-t)!}.
\tag{L.21}
\]

Its quadratic coefficient is (L.2). The Borel--Tanner probability in (L.2)
follows by Lagrange inversion of \(B=z e^{q(B-1)}\); it is an established
distribution, not a new tool. The exponentially convergent series locally
justifies differentiating (L.21).

Since \(\mathbb E\Delta^2=V\), \(\mathbb Ef_u^2=U\), and
\(\mathbb E(f_u\Delta)=C\), (L.20) gives exactly

\[
\begin{split}
 \beta^{-2}\mathbb EQ(\widetilde d,\widetilde d)
 &=V c_{j+1}^{(s)}+
   \frac{\epsilon}{t}p_{t,j}
       \left\{\frac{j-t}{qj}U-C\right\}\\
 &=(V-U)c_{j+1}^{(s)}+U c_j^{(s)}
        -\frac{\epsilon}{t}p_{t,j}(C-U)
 \le VC_t(q).
\end{split}
\tag{L.22}
\]

For \(j\lt t\), use \(p_{t,j}=0\) and the initial plateau
\(c_j^{(s)}=c_{j+1}^{(s)}\); no negative power from (L.20) is used.
The second equality uses
\(c_j^{(s)}-c_{j+1}^{(s)}
=\epsilon p_{t,j}(\epsilon-t/j)/(qt)\).
That difference also proves the maximizer in (L.3): the sequence increases
until \(t/\epsilon\), has the stated possible tie, and then decreases
through positive values to zero.

#### A third-moment bound on compression beyond the next grid cell

The total variation of the group's signed intensity after \(q(j+1)\)
is at most \(\beta T\), where

\[
 T=(S-q/\beta)_+
   +\sum_i a_i b_i\left(1-\frac{q}{\beta(S+b_i)}\right)_+.
\tag{L.23}
\]

Dropping \(u\ge0\) gives this upper bound. It does not require bounded
weights. Elementary truncation inequalities give

\[
 T\le\frac\beta q(S^2+KS+V),\qquad
 \|d-\widetilde d\|_1\le2\beta T,
 \qquad\|\widetilde d\|_1\le3\beta(K+S).
\tag{L.24}
\]

For the second inequality, the compressed next increment absorbs the
sum of all later signed increments, so its absolute change is at most
their total variation. The later changes contribute that total variation
once more. Equations (L.9), (L.18), and (L.24) imply

\[
 \left|\mathbb EQ(d,d)-\mathbb EQ(\widetilde d,\widetilde d)\right|
 \le16\beta^2\mathbb E[(K+S)T]
 \le\frac{16\beta^3}{q}M_1,
\tag{L.25}
\]

because
\(\mathbb E[(K+S)(S^2+KS+V)]=4K^3+7KV+W\).
This estimate is uniform in every score and boundary phase.

### L. Random prefix transport makes cross-group quadratic terms vanish

Partition the classes by exact score, then order these distinct-score
groups as \(L_1<\cdots\lt L_G\). Let \(S_g,K_g,V_g,W_g\) be each group's
random calibration mass and budgets, and
\(P_g=\sum_{h\lt g}S_h\). Its transported start is
\(\widehat L_g=L_g+\beta P_g\).
The full cumulative intensity excess decomposes exactly as

\[
 H_N(x)-x
 =\beta\sum_{g=1}^G
 f^{(g)}_{(x-L_g)/\beta-P_g}(N_g).
\tag{L.26}
\]

Indeed, the light calibration gaps occur consecutively at these starts
and are disjoint, while every group's heavy intervals have its own tied
calibration mass \(S_g\) in their widths. Formula (L.26) remains valid
when heavy test intervals overlap each other or later calibration gaps.

Let \(d^{(g)}\) denote the grid increments of the \(g\)-th summand,
including its factor \(\beta\), and let
\(\mathcal F_{g-1}=\sigma(N_h:h\lt g)\). Lemma L2 implies the coordinatewise
martingale-difference property

\[
 \mathbb E[d_k^{(g)}\mid\mathcal F_{g-1}]=0.
\tag{L.27}
\]

It follows for every \(g\lt h\) and every two grid coordinates \(k,l\) that

\[
 \mathbb E[d_k^{(g)}d_l^{(h)}]=0,
 \qquad
 \mathbb E Q\left(\sum_gd^{(g)},\sum_gd^{(g)}\right)
 =\sum_g\mathbb EQ(d^{(g)},d^{(g)}).
\tag{L.28}
\]

The infinite coordinate sums are legitimate: their absolute expectations
are bounded by a constant times
\(\beta^2\mathbb E(K+S)^2<\infty\), using (L.18).
Conditional on \(\mathcal F_{g-1}\), the diagonal term is exactly that
of a single compound group at the independent random position
\(\widehat L_g\). Hence (L.22)--(L.25) apply even if that position crosses
one or several thresholds. No separation between original scores has
been used.

Summing over groups, and using
\(\sum_gK_g^3\le K^3\), \(\sum_gK_gV_g\le KV\), and
\(\sum_gW_g=W\), gives

\[
 \mathbb EQ(d,d)\le\beta^2VC_t(q)+\frac{16\beta^3}{q}M_1.
\tag{L.29}
\]

Also \(\mathbb EL(d)=0\) and
\(\|d\|_1\le\beta(K+S)\). Taylor's bound (L.8) now proves the upper
bound in (L.5).

There is a useful stronger structural statement before the optimizer is
inserted. Let \(\Psi_s^{(g)}(\widehat L_g)\) be the actual single-group
FDR at that random transported position, averaging over its own independent
calibration counts. Then

\[
 \left|\Psi_s-q-
    \sum_g\mathbb E\{\Psi_s^{(g)}(\widehat L_g)-q\}\right|
 \le\frac83\beta^3M_3.
\tag{L.30}
\]

This follows by applying (L.8) to the full process and each group and using
(L.28); pointwise \(\sum_g(K_g+S_g)^3\le(K+S)^3\).
Thus second-order decoupling survives arbitrary clustering precisely
because the random prefix shift is retained, rather than discarded.

### L. A matching score configuration

Place every class at the single score \(L=q(j_*-1)\), with the correct
compound tie rule. Compare its actual increment vector \(d\) to
\(d^*\), which has the single entry
\(d^*_{j_*}=\beta\Delta\). This is only a comparison of quadratic
forms; \(q+\beta\Delta\) need not be a nonnegative mean on every
calibration realization. Since the score is a lower grid endpoint, the
tail after the first disturbed cell has the same bound (L.23). Now
\(\|d^*\|_1\le\beta(K+S)\), so the smaller norm sum yields

\[
 \left|\mathbb EQ(d,d)-\mathbb EQ(d^*,d^*)\right|
 \le\frac{8\beta^3}{q}M_1.
\]

The exact one-band Hessian gives
\(\mathbb EQ(d^*,d^*)=\beta^2\mathbb E\Delta^2 c_{j_*}^{(s)}
=\beta^2VC_t(q)\). Combining this with (L.8) proves the lower bound in
(L.5), and finishes the finite-spectrum proof. \(\square\)

### L. Extension to integrable infinite spectra, with ties handled explicitly

Let \(\rho\) be a sigma-finite measure on \((0,\infty)\), with

\[
 K=\int b\,d\rho<\infty,\qquad
 W=\int b^3\,d\rho<\infty,
 \qquad V=\int b^2\,d\rho\le\sqrt{KW}.
\tag{L.31}
\]

A score placement is any sigma-finite joint measure \(\nu(d\ell,db)\)
on \([0,\infty)\times(0,\infty)\) with weight marginal \(\rho\).
Use the integrable-spectrum transport, with calibration Poisson random
measure of intensity \(\nu\), calibration weights \(\beta b\), and
heavy test intensity \(\beta b\nu\). It is well defined by \(K<\infty\).
Write \(\Psi_s(\beta,q;\nu)\) for its full-grid FDR with \(s\) origins.

**Theorem L3 (infinite-spectrum envelope).** The two inequalities (L.5) remain
valid with the supremum over every such score placement \(\nu\), and
with the budgets in (L.31). In particular, infinite activity, countably many
score atoms, a diffuse score component, and unbounded weights are allowed.
The matching placement is \(\nu=\delta_{q(j_*-1)}\otimes\rho\).

**Proof.** The following approximation is a coupling argument for the
actual transport, not an assertion of continuity under arbitrary weak
convergence of spectra.

First truncate a given joint spectrum to
\(E_r=\{\ell\le r,1/r\le b\le r\}\). Its intensity mass is at most
\(rK\), and all three weighted moments increase to those in (L.31).
Couple its calibration measure \(N_r\) by restriction of \(N\).
The omitted weighted calibration mass \(S-S_r\) tends to zero almost
surely. Couple the heavy test marks by restriction of the common Poisson
measure of intensity \(\beta b\nu\); its total number is finite almost
surely, so every sampled heavy test mark is eventually retained. On each
bounded interval there are also only finitely many untransported light
Poisson points. Their image errors are at most \(\beta(S-S_r)\).
For a retained heavy test mark, its strict-prefix mass and tied-score mass
have total omitted weight at most \(S-S_r\), so its image error obeys the
same bound. Thus the coupled finite-activity processes converge on every
bounded interval, apart from endpoints that carry zero limiting mass.

Next fix \(r\). Approximate the finite measure \(\nu_r\) by pushing
\((\ell,b)\) to
\((\lfloor n\ell\rfloor/n,\lfloor nb\rfloor/n)\), for \(n>2r\).
This gives finitely many marks with positive weights and hence a finite
spectrum covered by Theorem L1. Couple calibration by mapping the same
finite Poisson sample. For heavy tests, use a single finite Poisson sample
on \(E_r\times[0,\beta r]\times[0,1]\) with intensity
\(\nu_r(d\ell,db)\,dz\,du\). The original selection is \(z\le\beta b\);
the approximating selection is \(z\le\beta\lfloor nb\rfloor/n\).
Selection stabilizes almost surely for every point in this finite sample,
because \(z=\beta b\) has probability zero.

For any two points in the finite calibration/heavy-test sample, equal
original scores remain equal under the common quantization. Unequal
original scores eventually lie in different grid cells. Consequently all
true ties are retained and all artificial ties disappear eventually in
this coupled sample. Order comparisons with finitely many light points
on a bounded interval likewise stabilize almost surely: a continuous
light score is almost surely unequal to every sampled calibration score.
The weights converge, so all transported positions converge. This verifies
the required finite-activity approximation even though an uncontrolled
merging of deterministic score locations would not be valid.

In both approximation steps the limiting null intensity is continuous.
Hence it has no point at any deterministic BH threshold almost surely,
and finite-grid rejection/FDP functionals converge. To remove the grid
cutoff, uniformly in these approximations,
\(H_N(qk)\le qk+\beta K\). With \(s\) origins a feasible index \(k\)
requires at least \(k-s\) null points. For any \(q<\theta<1\) and all
sufficiently large \(k\), its probability is at most
\((\theta e^{1-\theta})^{k-s}\). This is summable and proves convergence
of the full FDR. The constants in (L.5) depend only on the three weighted
moments, which converge under the two approximations. Passing to the limit
therefore proves the pointwise upper bound for \(\nu\).

Apply the same approximation to
\(\delta_{q(j_*-1)}\otimes\rho\). Every approximating class is at this
one score (keep the score fixed rather than quantizing it), so the matching
lower bound passes to the limit too. Taking the supremum proves the
theorem. \(\square\)

The condition \(W<\infty\) is used for the uniform cubic remainder.
The earlier process construction needs only \(K<\infty\); no assertion
of an \(O(\beta^3)\) envelope for every first-moment spectrum is made.

### L. A sharp second-order nominal-level correction in the limit experiment

Fix a target \(q_0\in(0,1)\), a weight marginal satisfying (L.31), and the
all-null model. Put \(c_*(q)=C_1(q)\). On a fixed compact neighborhood
of \(q_0\), \(c_*\) is Lipschitz. Indeed, its maximizer lies in a fixed
finite set of bands there, and each band's Borel series and its first
derivative converge uniformly by an exponential tail bound. A maximum of
finitely many such functions is locally Lipschitz.

Choose \(M\) strictly larger than the upper-error constant in (L.5), taken
uniformly over a small positive compact neighborhood of \(q_0\), and set

\[
 q_\beta=q_0-\beta^2V c_*(q_0)-M\beta^3.
\tag{L.32}
\]

For all sufficiently small \(\beta\), every allowed score placement
satisfies

\[
 \Psi_0(\beta,q_\beta;\nu)\le q_0.
\tag{L.33}
\]

To see this, insert \(q_\beta\) into the upper bound (L.5). The difference
\(\beta^2V\{c_*(q_\beta)-c_*(q_0)\}\) is \(O(\beta^4)\), while
the strictly excess negative cubic term absorbs the bounded cubic
remainder. Conversely, for any \(d\lt Vc_*(q_0)\), a proposed nominal level
\(\widetilde q_\beta=q_0-d\beta^2+o(\beta^2)\) fails on the matching
placement: the lower bound in (L.5) gives
\(\sup_\nu\Psi_0=q_0+\{Vc_*(q_0)-d\}\beta^2+o(\beta^2)>q_0\).
Thus \(Vc_*(q_0)\) is the sharp second-order nominal debit in this limit
model.

This corollary presupposes the given weight marginal or its required
moments. It provides neither an estimator for unknown moments nor a new
finite-sample weighted-conformal procedure, and does not replace a
finite-sample FDR guarantee.

## Scope, reproducibility and remaining questions

Parts A--D retain the previously established critical experiment, exact
counterexample, finite-atom expansion, Borel maximizer, and large-rarity
bottom-atom limit. The substantive additions are Parts F--L; Part E supplies
a complete model and transfer proof for the finite-curvature consequences.
None of these statements silently identifies the following different
limits: fixed-m Poisson calibration, simultaneous large test count and
calibration size, small rarity after the Poisson limit, and a high-level
coefficient limit with a growing number of signals.

The finite-m curvature classification is exact at all levels. The sharp
constant \(\Gamma(q)\) is optimal within the strictly interior window
family. A matching upper constant for every finite-sample score law in
that linear-\(\kappa\) regime is not established.
Part G's fixed-gap theorem is extended in Part J to every atom location,
including threshold boundary layers and all band scales. Part J optimizes
the actual all-null probability in the single-atom model, with a uniform
vanishing-scale error; it is not an exact optimizer formula at arbitrary
fixed positive rarity or for arbitrary multi-atom spectra. Part H
optimizes only its fixed-phase limiting profile, when its timing coefficient
is positive. Part I's finite-experiment realization has fixed signal count
in its first limit; its subsequent signal-count theorem is a coefficient
crossover, not a uniform finite-sample theorem for a predetermined growing
signal sequence. The upper bound \(q+K/(s+1)\) is not asserted sharp.
Part K proves global single-atom optimization of the actual non-null FDR
at each fixed nominal level. Its absolute error is uniform in signal
count, but is not a relative error on a vanishing curvature scale and
does not assert the simultaneous high-level, growing-signal theorem.
Part L provides a different sharp statement: its supremum covers all score
placements of a fixed weight marginal in the critical Poisson experiment,
including arbitrary collisions and infinite activity, when \(K,W<\infty\).
Its explicit absolute cubic bound is independent of signal count but
does not have the \((1-q)^{5/2}\) factor of the single-atom theorem.
The alternatives remain deterministic origin points. This does not settle
the general non-null switching mechanism of [L], does not replace the
fixed-m linear-window problem, and supplies no finite-sample error rate
for an arbitrary prescribed triangular sequence. The nominal correction
assumes the specified moment information.

Finite rational calculations compare the duplicate transition and curvature
classification with two independent enumeration methods. Floating-point
checks compare the single-band and finite-burst identities with independent
prefix dynamic programs, and compare the non-null response with a last-
rejection recursion. The retained original certificate proves
\(\Psi(2,1,1;1/2)>524/1000\) with rational bounds on exponentials.
The universal theorems depend on the displayed proofs; numerical checks
are diagnostics and do not replace them.

## References and accessible material

- **[BH]** Y. Benjamini and Y. Hochberg (1995). Controlling the false
  discovery rate: a practical and powerful approach to multiple testing.
  *Journal of the Royal Statistical Society, Series B* 57(1), 289--300.
  [DOI](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x).
- **[S]** R. J. Simes (1986). An improved Bonferroni procedure for multiple
  tests of significance. *Biometrika* 73(3), 751--754.
  [DOI](https://doi.org/10.1093/biomet/73.3.751). The publisher's abstract
  states exact independent-uniform level; this classical identity is the
  input used in the duplicate-point proof.
- **[JC]** Y. Jin and E. J. Candès (2026). Model-free selective inference
  under covariate shift via weighted conformal p-values. *Biometrika*
  113(1), asaf066. [DOI](https://doi.org/10.1093/biomet/asaf066).
  The official [author version](https://arxiv.org/pdf/2307.09291), visibly
  labelled v2, 26 September 2023, was inspected at equation (4), Theorem
  2.5 and Theorem A.3. Published metadata was separately verified; theorem
  numbering here refers to that author version, not the final supplement.
- **[BCLRS]** S. Bates, E. Candès, L. Lei, Y. Romano and M. Sesia (2023).
  Testing for outliers with conformal p-values. *The Annals of Statistics*
  51(1), 149--178. [DOI](https://doi.org/10.1214/22-AOS2244).
  Published metadata and the official [author version](https://arxiv.org/pdf/2104.08279)
  were checked, including its Theorem 2 and Corollary 1. The comparison
  concerns ordinary conformal positive dependence and BH control.
- **[L]** R. Lim (2026). Almost Controlled: The FDR of Benjamini--Hochberg
  on Weighted Conformal p-Values. [arXiv:2611.21509](https://arxiv.org/abs/2611.21509).
  Official indexed metadata and abstract, plus the
  [identified full-text mirror](https://arxiv.cnoctave.top/pdf/2611.21509),
  were inspected. Relevant locators are Proposition 19, Conjecture 20,
  and Appendix D, especially Lemmas 44, 48, 50, 51, Theorem 46 and the
  positive-curvature condition. Canonical PDF byte identity remains
  unverified. Precise text-dependent attributions are to this accessible
  copy; the proofs here do not assume a conjecture is true.
- **[RV]** E. Roquain and F. Villers (2011). Exact calculations for false
  discovery proportion with application to least favorable configurations.
  *The Annals of Statistics* 39(1), 584--612.
  [DOI](https://doi.org/10.1214/10-AOS847);
  [author version](https://arxiv.org/abs/1002.2845).
- **[FZ]** J. A. Ferreira and A. H. Zwinderman (2006). On the
  Benjamini--Hochberg method. *The Annals of Statistics* 34(4), 1827--1849.
  [DOI](https://doi.org/10.1214/009053606000000425);
  [author version](https://arxiv.org/abs/math/0611265).
- **[HB]** F. A. Haight and M. A. Breuer (1960). The Borel--Tanner
  distribution. *Biometrika* 47(1--2), 143--150.
  [DOI](https://doi.org/10.1093/biomet/47.1-2.143). Bibliographic metadata
  was checked; full text was not used as proof. The progeny formula is
  derived directly in Part I.
- **[YZ]** C. Yu and D. Zelterman. Distributions associated with
  simultaneous multiple hypothesis testing.
  [Author preprint](https://arxiv.org/abs/1802.09018).
  Its displayed first-failure stopping rule differs from the last-feasible
  step-up rule studied here. The work provides prior connections between
  multiple-testing counts and Borel--Tanner distributions, and is not
  treated as an identical formula for our FDR response.
- **[LP]** G. Last and M. Penrose. *Lectures on the Poisson Process*.
  Cambridge University Press.
  [DOI](https://doi.org/10.1017/9781316104477);
  [author-hosted version](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf).
  The Mecke equation and Poisson mapping theorem are standard inputs.
- **[P]** M. Pournaderi (2026). Weighted conformal prediction under
  covariate shift: process limits, estimated weights and efficiency.
  [arXiv:2611.20052](https://arxiv.org/abs/2611.20052).
  The official indexed abstract and the introduction (pages 1--3) of an
  [identified full-text mirror](https://borowiecki.dev/pdf/2611.20052)
  were inspected. The mirror contains 73 pages; canonical byte identity
  and the complete proofs of its process-limit theorems were not verified.
- **[BJ]** T. Bai and Y. Jin (2026). Optimized conformal selection:
  powerful selective inference after data-dependent score construction.
  *Journal of the Royal Statistical Society, Series B*.
  [DOI](https://doi.org/10.1093/jrsssb/qkag139).
  Published metadata and indexed description were checked; no theorem-level
  equivalence claim is based on unavailable text.
- **[P2]** M. Pournaderi (2026). Sharp training-conditional coverage for
  conformal prediction under covariate shift.
  [arXiv:2609.33456](https://arxiv.org/abs/2609.33456).
  Official indexed metadata and the author abstract were inspected.
  The comparison concerns variance-sensitive training-conditional
  prediction coverage and level inflation; full proofs were not examined.
