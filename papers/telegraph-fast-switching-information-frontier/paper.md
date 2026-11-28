# Calibration architecture and sharp recovery limits in Poisson mixtures

## From fast-switching transcription to nonparametric distribution recovery

Research manuscript, 28 November 2026.

## Abstract

Unknown multiplicative capture can prevent recovery of biological kinetics
even when the full signal-count distribution is known. We determine how the
calibration observation architecture changes this obstruction. For stationary
telegraph kinetics with switching scale \(S\), unknown mean and duty cycle,
and a nonparametric capture law, independent Poisson calibration of intensity
\(\kappa\le1\) gives separate minimax squared risks of order
\(\min\{1,S^4/D_3+S^4/(\kappa^3E_3)\}\).
When signal and reference counts share the same capture realization, the risk
is instead \(\min\{1,S^4/(\kappa D_3)\}\). We prove attainable upper bounds
and matching lower bounds valid for all estimators. The paired upper bound
permits arbitrary independent cell-specific capture laws. We establish a general matched-moment theorem: a direction first visible
at order \(k\), with moment separation \(\epsilon\), incurs independent
calibration cost \(\kappa^{-k}\) but paired cost \(\kappa^{-1}\).
Explicit finite-support families attain every fixed \(k\ge2\).
The lower bound exchanges two independent latent factors, preserving the
entire signal law, and controls a bivariate Poisson likelihood series whose
signal-only terms cancel at every order.


The comparison extends to recovery of an entire unknown intrinsic mixing
distribution on a fixed bounded interval, with a fixed positive lower mean.
For expected Wasserstein distance, paired observations have sharp rate
\(\rho(n\kappa)\), where \(\rho(t)\asymp\log\log t/\log t\) at infinity.
Independent calibration has sharp rate
\(\min\{1,\rho(n)+\eta(m,\kappa)\}\), where
\(\eta(m,\kappa)\asymp
 \min\{1,[\log\log m+\log(1/\kappa)]/\log m\}\) for large \(m\).
The exact everywhere-defined functions are given in (N1). Hence with
\(m=n\) and \(\kappa=n^{-a}\), any fixed \(0\lt a<1\) permits consistent
paired recovery while independent calibration is not uniformly consistent.
This result ranges over all bounded mixing laws in the stated class.
Its proof controls growing moment order, rather than extrapolating a
fixed-order theorem with unspecified constants.

We also close the design-uniform stochastic-capture lower bound for every
feasible prescribed three-moment array; give matching finite independent
binomial-calibration risks; and prove the unavoidable calibration precision
\(o(S^{-2})\), or \(o(S^{-1})\) at known duty. These results retain the earlier
deterministic-capture theory in a self-contained appendix. Statements are
uniform rate comparisons in specified independent-capture experiments with
fixed support and mean bounds. The telegraph results additionally use known
degradation units and a supplied switching-scale band. They do not assert optimal constants, arbitrary channel robustness,
or validity under capture-expression dependence.

## Interpretation and proof guide

An observed molecule count combines two kinds of variation: the intrinsic
quantity of interest and the fraction captured by the measurement. A reference
count informs us about capture. In a separate reference population, it samples
a fresh capture realization; in a paired unit, it shares the same realization
as the signal. This distinction is part of the statistical experiment.

The upper-bound mechanism is a population moment identity. A signal
factorial moment of order \(j\) contains the unknown capture moment \(g_j\).
In a pair, a mixed factorial moment with \(j-1\) signal factors and just one
reference factor contains the same \(g_j\). Their ratio identifies the
adjacent intrinsic moment ratio. In a separate population, estimating
\(g_j\) instead uses a reference factorial moment of order \(j\).
This accounts for the different reference-intensity powers in the attainable
bounds. The full likelihood lower bounds establish that a different estimator
cannot uniformly remove the stated penalty.

For an entire unknown distribution, the moment order must grow with sample
size. Theorem N proves the necessary quantitative bounds on that growth. Its
consistency example is especially direct: if \(m=n\) and
\(\kappa=n^{-a}\) with fixed \(a\in(0,1)\), the expected total number of
reference counts grows in both designs, because capture means are bounded
below. Nevertheless, only the paired experiment is uniformly consistent over
the full stated nonparametric class. The independent result is a worst-case
statement over that class, not a claim that every particular distribution is
impossible to estimate.

The proof has two complementary steps. Moment ratios and a bounded inverse
map give the finite-dimensional upper bounds; polynomial approximation and
growing-order estimates give the full-distribution upper bound. For the lower
bounds, exchanging independent intrinsic and capture factors preserves the
entire signal distribution. In the paired likelihood, all signal-only terms
cancel and the first remaining terms need only one reference factor. For
independent calibration the first distinguishable term has the full required
moment order. The resulting bounds cover the whole count distribution.

All comparisons retain their declared model conditions. Paired capture laws
may vary across independent units. The separate calibration populations must
share the same capture law. Capture and intrinsic expression are independent
within each unit, and the fixed support and positive-mean bounds are known.
The results give statistical risk orders under these conditions; they do not
identify finite-sample optimal constants or validate a biological protocol.

## Main contribution and relation to existing work

Paired reference measurements, technical-noise correction, moment inversion,
and the need for an independent error-calibration sample are established
ideas. SCALE [S17] and BASiCS [B15] already model spike-ins and shared technical
variation. Delaigle, Hall and Meister [DHM08] analyze additive repeated
measurements and conditions for known-error first-order performance.
Johannes [J09] proves optimal deconvolution rates with a separate unknown-error
sample. Multiplicative unknown-error deconvolution is studied in [M24].
Our contribution is more specific: sharp, jointly uniform calibration-intensity
exponents in bounded mixed-Poisson inverse problems, constructive estimators
and all-estimator lower bounds over an arbitrary capture nuisance law.
The independent-sample problem and the paired problem are different
experiments; we do not identify independent sampling with discarding pairing
labels from a coupled data set.


For the full-distribution problem, ordinary Poisson demixing already has
logarithmic Wasserstein rates [MKVSH24]; its shrinking-support theorem also
gives the nonsaturated form of the independent calibration penalty
\(\eta\) after rescaling. Our proof separately treats arbitrarily small
\(\kappa\) and bounded-risk saturation. Sharp logarithmic rates for smooth mixing densities are classical
[RR05]. Unknown-error Wasserstein deconvolution [SC26] and nonparametric
paired Poisson random-effect models [SBHJ24] are also prior work. We do not
claim these models, losses, or univariate demixing rates as new. The added
statement in Theorem N is the sharp joint calibration-architecture frontier
for an entire unrestricted bounded intrinsic law under an unknown
multiplicative capture nuisance, including the separation between possible
and impossible consistent recovery as reference intensity vanishes.

The proof uses standard factorial moments, compact moment inversion,
divergence contraction and two-point testing. The distinction between the two
calibration architectures is proved by a product-swap construction:
every pure-signal likelihood coefficient agrees, whereas the first mixed
coefficient can use only one reference count. A double, factorially summable
likelihood series yields the lower bound uniformly even as \(\kappa\) and
known design entries vanish. Theorem G states the transferable conditions
and gives examples beyond beta mixtures.

The new results do not merely assert that two sample sizes must grow. For
unit designs, equal signal and reference population sizes \(n\), and a
fixed moment order \(k\), the ratio of independent to paired risk orders is
\(\kappa^{1-k}\) in the regime where both are below their bounded-risk
saturation levels. In fast-switching transcription, \(k=3\) and
\(\epsilon=S^{-2}\); with known duty, \(k=2\) and \(\epsilon=S^{-1}\).

### Reading guide and notation

Part I proves the calibration architecture results and general transfer
theorem. Part II treats arbitrary stochastic capture with exactly supplied
moments. Part III proves finite-binomial-calibration and error-report
frontiers. Part IV gives the full nonparametric Wasserstein frontier and
its complete growing-order proof. Appendix D retains the original deterministic-capture proofs,
including the beta moments, global inverse stability, entire likelihood
bound, detection theorem and local Fisher result. References to an
“original” lemma mean the corresponding numbered lemma in Appendix D.
The equation prefixes P, G, A, C and N identify the four new parts.

\((x)_j\) denotes a falling factorial. \(F_j\) is an intrinsic raw intensity
moment; \(D_j\) and \(E_j\) are sums of known attenuations raised to power
\(j\). \(B_j\) is a sum of actual random-capture raw moments. These are
different resources and are not interchanged. \(\asymp\) denotes bounds
above and below by fixed strictly positive constants over the stated class.
All reciprocal zero budgets are interpreted as infinity before truncation
by one. Separate scalar risk statements do not claim a full limiting
distribution or an exact multivariate minimax constant.

# Part I. Paired and independent calibration

### 1. Experiments and a concrete theorem

Retain the intrinsic telegraph experiment and fixed boxes from the original
paper. Write \(L_\theta=B/p\), so \(E L_\theta=1\),
\(0\le L_\theta\le p_-^{-1}\), and intrinsic intensity is
\(\Lambda=\mu L_\theta\). Fix \(0<\gamma\lt p_-\). An unknown capture law
\(G\) is any probability law on \([0,1]\) with \(E_G C\ge\gamma\).
Its complete law and its moments are not supplied to the estimator.
All latent draws attached to different experimental units are independent.
The input scale \(0<\kappa\le1\) is known.

**Paired experiment.** With known \(d_i\in[0,1]\), observe \(n\) pairs,
\[
 X_i\mid C_i,L_i\sim{\rm Pois}(d_i\mu C_iL_i),\qquad
 Y_i\mid C_i,L_i\sim{\rm Pois}(d_i\kappa C_i),
\]
conditionally independently. Here \(C_i\sim G\) and \(L_i\sim L_\theta\)
are independent. The counts in a pair share the *same* capture realization.
More generally, each \(C_i\) may have its own unknown law \(G_i\) on
\([0,1]\), with \(E_{G_i}C_i\ge\gamma\); all the paired assertions below
hold uniformly over such arbitrary independent cell-specific laws.
Let \(D_j=\sum_i d_i^j\).

**Unpaired experiment.** Observe independent signal counts with the same
signal law as above and separate calibration counts
\[
 Y_\ell\mid C'_\ell\sim{\rm Pois}(\kappa e_\ell C'_\ell),
\]
where \(e_\ell\in[0,1]\), \(E_j=\sum_\ell e_\ell^j\), and \(C'_\ell\)
are independent fresh draws from the *same unknown* \(G\).
This is a separate calibration population, not the distribution obtained by
arbitrarily permuting paired data. No comparison about discarded labels is made.

All risks take an infimum over all measurable randomized estimators and a
supremum over both \(\theta\in\Theta_S\) and \(G\) in the stated class.
For zero resource the displayed saturated expressions equal one.

**Theorem P.** There are positive constants independent of
\(S,n,m,d,e,\kappa,G\) such that, for sufficiently large \(S\), the separate
risks for \(p\) and \(s/S\) in the paired experiment are each
\[
 \asymp \min\{1,S^4/(\kappa D_3)\}.                 \tag{P1}
\]
In the unpaired experiment they are each
\[
 \asymp \min\{1,S^4/D_3+S^4/(\kappa^3 E_3)\}.      \tag{P2}
\]
If \(p\) is fixed and known, the respective risks for \(s/S\) are
\[
 \asymp\min\{1,S^2/(\kappa D_2)\},\qquad
 \asymp\min\{1,S^2/D_2+S^2/(\kappa^2 E_2)\}.       \tag{P3}
\]
The intrinsic mean remains unknown throughout. The paired supremum may
range over the cell-specific law tuples just described; the unequal-design
two-population unpaired formula uses a common unknown law. Constants depend only on
the original compact boxes and \(\gamma\). In particular, with unit designs
and \(m=n\), rare paired calibration incurs the factor \(\kappa^{-1}\);
independent calibration incurs \(\kappa^{-3}\) for the two unknown kinetic
parameters, and \(\kappa^{-2}\) when duty is known.

The claim concerns minimax orders in two specified designs, not exact
constants, universal Blackwell ordering, arbitrary capture drift between
populations, experimental costs, or empirical biological validity.

### 2. A moment-ratio upper bound

Write \(g_j=E_G C^j\), \(F_j=E\Lambda^j\), \(F_0=1\).
For each fixed integer \(j\ge1\), Jensen gives \(g_j\ge\gamma^j\), while
\(\mu_-^j\le F_j\le R^j\), \(R=\mu_+/p_-\).
In the paired experiment,
\[
 E(X_i)_j=d_i^j g_jF_j,\qquad
 E[(X_i)_{j-1}Y_i]=\kappa d_i^j g_jF_{j-1}.       \tag{P4}
\]
Consequently the ratio of their normalized sums determines
\(r_j=F_j/F_{j-1}\). Crucially, this uses *one* calibration count, regardless
of \(j\); it does not estimate \(g_j\) from \((Y_i)_j\).

For \(D_j>0\), put
\[
 A_j=D_j^{-1}\sum_i(X_i)_j,\qquad
 H_j=(\kappa D_j)^{-1}\sum_i(X_i)_{j-1}Y_i.
\]
Their means are \(a_j=g_jF_j\) and \(b_j=g_jF_{j-1}\).
For every fixed \(j\), uniformly over the class,
\[
 {\rm Var}(A_j)\le K_j/D_j,\qquad
 {\rm Var}(H_j)\le K_j/(\kappa D_j).               \tag{P5}
\]
To prove the second bound, expand
\((X)_{j-1}^2=\sum_{\ell=0}^{j-1}\binom{j-1}{\ell}^2\ell!(X)_{2j-2-\ell}\)
and \(Y^2=(Y)_2+Y\). Conditional independence makes each expectation a
mixed intensity moment, with a factor \(d_i^{a+b}\kappa^b\), where
\(b=1,2\) and \(a+b\ge j\). Since \(d_i,\kappa\le1\) and all latent
intensities before these factors are bounded, each summand is at most
\(K_j\kappa d_i^j\). Independence across units and division proves (P5).
The first bound is the univariate factorial-product identity.

Let \(\underline b_j=\gamma^j\mu_-^{j-1}>0\). Replace \(H_j\) by
\(\max(H_j,\underline b_j/2)\), form \(A_j/H_j^{\rm clip}\), and project
the result onto the known compact interval
\[
 [\mu_-^j/R^{j-1},\,R^j/\mu_-^{j-1}].
\]
The true \(r_j\) belongs to this interval. The denominator map is
1-Lipschitz and its true argument is above its cutoff. The elementary
difference-of-ratios identity therefore gives
\[
 E(\widehat r_j-r_j)^2\le K_j/(\kappa D_j).
\]
Define \(\widehat F_j=\prod_{\ell=1}^j\widehat r_\ell\).
The product map is Lipschitz on these fixed compact intervals, so
\[
 E|\widehat F_j-F_j|^2\le K_j/(\kappa D_j),        \tag{P6}
\]
because \(D_\ell\ge D_j\) for \(\ell\le j\). No independence between the
different empirical moments is needed.

Constrained moment projection onto \(\Theta_S\), followed by original
Lemma 3.2, proves (P1) and the paired part of (P3). Bounded target ranges
give saturation. With \(D_j=0\) use a fixed output.
For cell-specific laws replace \(g_j\) in the expectations by
\(\bar g_j=D_j^{-1}\sum_i d_i^j E C_i^j\).
Both numerator and denominator contain this same weighted moment, and
\(\bar g_j\ge\gamma^j\). The proof and all constants are unchanged.

For unpaired calibration define
\[
 A_j=D_j^{-1}\sum_i(X_i)_j,\qquad
 K_j^{\rm emp}=(\kappa^j E_j)^{-1}\sum_\ell(Y_\ell)_j.
\]
Their means are \(g_jF_j\) and \(g_j\); their variances are bounded by
\(C_j/D_j\) and \(C_j/(\kappa^j E_j)\), respectively. The latter follows
from the factorial-product identity, since every power of
\(\kappa e_\ell C'_\ell\) is at least \(j\).
Clip the second denominator at \(\gamma^j/2\), take the ratio and project
onto \([\mu_-^j,R^j]\). Its mean squared error is at most
\[
 C_j\{D_j^{-1}+(\kappa^j E_j)^{-1}\}.             \tag{P7}
\]
Use \(j\le3\) or \(j\le2\), \(D_j\ge D_k\), \(E_j\ge E_k\) and
\(\kappa^j\ge\kappa^k\) for \(j\le k\), and then apply inverse stability.
This proves the remaining upper bounds.

There is also an exact heterogeneous comparison without a common capture
law. At each index \(i\), take an independent calibration capture
\(C_i'\sim G_i\), independent of \(C_i\), and observe
\(Y_i\mid C_i'\sim{\rm Pois}(\kappa d_i C_i')\).
The signal and calibration sums now contain the same \(\bar g_j\);
(P7) applies with \(E_j=D_j\). Thus the unpaired risks over arbitrary
law tuples \(G_i\) are
\(\asymp\min(1,S^4/(\kappa^3D_3))\), or
\(\asymp\min(1,S^2/(\kappa^2D_2))\) for known duty.
The lower bounds follow from the common-law submodels proved below.
Here the marginal capture law at each signal/calibration index must agree,
whereas in a paired unit the realization itself agrees.

### 3. An exact product-swap and a two-dimensional likelihood lemma

Take the original equal-mean/equal-variance path
\(\theta_h=(\mu_*,p_h,s(p_h))\), with normalized intrinsic variable \(U_h\).
Let \(R_j(h)=EU_h^j\). For two path points \(h_0,h_1\), set
\(\delta=|h_0-h_1|\). The original entire-moment proof gives
\[
 R_0=R_1=1,\quad R_2=1+c_*,\quad
 |R_j(h_0)-R_j(h_1)|
 \le C\delta S^{-2}(1+j)^3K^j.                  \tag{P8}
\]
The path stays within the parameter box and separates both targets by
at least a positive constant times \(\delta\).
Choose \(\gamma\lt q_0\lt p_-\), possible by assumption.

In experiment 0 choose intrinsic \(U=U_{h_0}\) and capture
\(C=q_0 V\), \(V\) an independent copy of \(U_{h_1}\).
In experiment 1 exchange the two intrinsic laws. Both capture laws
belong to the allowed class: \(0\le C\le q_0/p_-<1\), \(EC=q_0\).
The signal intensity is \(\mu_*q_0d\,UV\) in both experiments, so every
signal count marginal and the complete independent signal population
are exactly equal, not merely close.

For a paired unit the two normalized latent intensity vectors are
\[
 (UV,V)\quad\hbox{and}\quad(UV,U).
\]
Their normalized raw mixed moments of orders \(a,b\) are
\[
 R_a(h_0)R_{a+b}(h_1)
 \quad\hbox{and}\quad
 R_a(h_1)R_{a+b}(h_0).                          \tag{P9}
\]
Their difference vanishes for every \(a\) when \(b=0\), and also whenever
\(a+b<3\). By (P8) and bounded normalized supports it is at most
\(C\delta S^{-2}(1+a+b)^3K^{a+b}\).
The binomial transform from raw to moments centered at \((1,1)\)
has the same bound after enlarging \(K\); the two vanishing properties
are preserved.

Here is the needed likelihood argument in full. If \(P,Q\) are mixtures
of two conditionally independent Poisson variables with bounded latent
intensities \((Z_1,Z_2)\), and \(\pi\) is the product Poisson law with
positive reference means \((\lambda_1,\lambda_2)\), then
\[
 \sum_{x,y}\frac{(P(x,y)-Q(x,y))^2}{\pi(x,y)}
 =\sum_{a,b\ge0}
   \frac{(\Delta E[(Z_1-\lambda_1)^a
                         (Z_2-\lambda_2)^b])^2}
        {a!\,b!\lambda_1^a\lambda_2^b}.          \tag{P10}
\]
For fixed intensity vectors \(z,w\), the product Poisson kernel inner
product equals
\(\exp((z_1-\lambda_1)(w_1-\lambda_1)/\lambda_1+
       (z_2-\lambda_2)(w_2-\lambda_2)/\lambda_2)\).
Integrate this against the signed difference of the two bounded mixing
laws. Absolute uniform convergence of both exponential series justifies
termwise integration and proves (P10).

For the swapped submodel take
\(\lambda_1=\mu_*q_0d\), \(\lambda_2=\kappa q_0d\).
There is a fixed \(M\) with \(Z_1+Z_2\le M\) under both models.
In either model
\[
 E Z_1^xZ_2^y
 =\lambda_1^x\lambda_2^y R_x(h_j)R_{x+y}(h_{1-j})
 \ge\lambda_1^x\lambda_2^y,
\]
because \(R_t(h)\ge1\) for integer \(t\ge1\) and \(R_0=1\).
Thus \(Q(x,y)\ge e^{\lambda_1+\lambda_2-M}\pi(x,y)\).
This product-moment proof is essential: Jensen for two arbitrary
coordinates would not establish such a bound.

In (P10), only \(b\ge1\) and \(a+b\ge3\) remain. The squared centered
moment after division contributes
\[
 \lambda_1^a\lambda_2^b
 C\delta^2 S^{-4}(1+a+b)^6K^{2(a+b)}
 \le C\kappa d^3\delta^2S^{-4}
      (1+a+b)^6K_1^{a+b}.
\]
The double exponential series with denominators \(a!b!\) is finite.
Combining with the density lower bound gives
\[
 \chi^2(P_{h_0,d},P_{h_1,d})
 \le C\kappa d^3\delta^2/S^4.                  \tag{P11}
\]
If \(d=0\), both observations are deterministically zero. No division
by a zero reference mean is made.

KL is at most chi-square and adds over independent pairs. Choose
\(\delta=\eta\min(1,S^2/\sqrt{\kappa D_3})\), with \(\eta\) small enough
to stay on the path and make KL at most \(1/8\).
Pinsker and the original two-point risk inequality prove both paired
lower bounds in (P1), including the zero-resource case.

### 4. Unpaired lower bounds and known duty

For the signal-resource lower bound in (P2), restrict to the fixed
capture law \(G=\delta_{q_0}\). The calibration sample then has exactly
the same law at all kinetic alternatives and adds no information.
The original lower bound applies with captures \(q_0d_i\).

For the calibration-resource lower bound, use the swapped construction.
The signal law is identical, and each independent calibration count
is the telegraph mixture with intrinsic normalized \(U_{h_j}\), mean
one, and capture \(q_0\kappa e_\ell\). The same proof as original
Lemma 5.1 gives KL at most
\(Cq_0^3\kappa^3e_\ell^3\delta^2/S^4\).
Summation and the two-point argument prove a lower bound
\(c\min(1,S^4/(\kappa^3 E_3))\).
Together the two separate lower bounds imply (P2), since for \(a,b\ge0\),
\[
 \max\{\min(1,a),\min(1,b)\}
 \ge \tfrac12\min(1,a+b).
\]
The two submodels need not be the same: a minimax supremum bounds both.

For fixed known duty use \(s_h=3S/2+hS\), with the same \(p\) throughout.
The original argument yields moments matching through order one and
\[
 |\Delta R_j|\le C\delta S^{-1}(1+j)^2K^j.
\]
Use the same product swap; both intrinsic and capture variables still
belong to their classes. In (P10), \(b=0\) still cancels identically and
all total degrees below two cancel. Hence the paired bound is
\(C\kappa d^2\delta^2/S^2\). Unpaired calibration is bounded by
\(C\kappa^2e_\ell^2\delta^2/S^2\), and fixed capture gives the signal
bound. This proves all lower bounds in (P3).

### 5. General matched-moment mechanism

The argument has a formulation independent of telegraph kinetics.
Let a compact finite-dimensional family of intrinsic intensities
\(\Lambda_\theta\in[0,R]\) have means bounded below and normalized
variables \(U_\theta=\Lambda_\theta/E\Lambda_\theta\) bounded by a fixed
constant \(L\). Let a bounded scalar target \(\tau(\theta)\) obey
\[
 |\tau(\theta)-\tau(\theta')|
 \le C\epsilon^{-1}
      \|(F_1,\ldots,F_k)(\theta)-(F_1,\ldots,F_k)(\theta')\|_2.
                                                               \tag{G1}
\]
Assume a fixed-length path \(\theta_h\) with common intrinsic mean,
target separation at least \(c|h-h'|\), normalized moments identical
through \(k-1\), and
\[
 |R_j(h)-R_j(h')|
 \le C\epsilon |h-h'|(1+j)^aK^j,\qquad j\ge k,                 \tag{G2}
\]
uniformly in \(0<\epsilon\le\epsilon_0\). Assume a lower capture-mean
bound \(0<\gamma\lt L^{-1}\); use any \(\gamma\lt q_0\lt L^{-1}\).
Continuity of the finite-moment map on the compact parameter space
ensures existence of moment projection; the count sample space is
countable so a deterministic choice of minimizer is measurable.

**Theorem G (paired versus independent calibration).** Under these
conditions, the paired and unpaired minimax risks for \(\tau\), with
arbitrary capture law on \([0,1]\) of mean at least \(\gamma\), satisfy
\[
 R_{\rm pair}\asymp
   \min\{1,(\epsilon^2\kappa D_k)^{-1}\},\qquad
 R_{\rm independent}\asymp
   \min\{1,(\epsilon^2D_k)^{-1}
              +(\epsilon^2\kappa^kE_k)^{-1}\}.                 \tag{G3}
\]
The paired assertion also allows arbitrary cell-specific laws of mean at
least \(\gamma\), by the weighted-moment argument. In the unpaired
equal-design variant with independent \(C_i,C_i'\sim G_i\), it gives
\(\asymp\min\{1,(\epsilon^2\kappa^kD_k)^{-1}\}\).
The compact target diameter and path length are fixed positive
constants, independent of \(\epsilon\). All fixed constants in the
conditions are uniform; otherwise no uniform conclusion is asserted.

**Proof.** The moment-ratio construction through degree \(k\) gives
the upper bounds using (G1). The fixed-capture submodel and the
univariate entire-moment argument give the first unpaired lower
bound. The swapped factors give identical signal laws and calibration
KL bounded by \(C\epsilon^2\delta^2\kappa^kE_k\).
For paired data raw mixed moments are exactly (P9), with total degrees
below \(k\) equal and the whole \(b=0\) axis equal. The centered
double-series argument gives
\(C\epsilon^2\delta^2\kappa D_k\).
The same choice of two path points and bounded-loss argument prove
(G3). Every series is factorially summable as in (P10).
\(\square\)

This is a quantitative comparison of distinct calibration experiments
over an unrestricted nonparametric nuisance law. The algebraic
ratios and product commutativity are elementary, but the all-estimator
lower bound needs cancellation of every signal-only coefficient in a
two-dimensional infinite likelihood expansion. In calibration-dominated equal-size designs, the unsaturated risk-order ratio is \(\kappa^{1-k}\).
No claim is made about all inverse problems or all capture channels.

#### A non-telegraph family attaining every order

For each fixed \(k\ge2\), let
\[
 z_j=1+\frac{j-k/2}{k+1},\quad j=0,\ldots,k,\qquad
 v_j=(-1)^{k-j}{k\choose j},\quad
 M_k=\max_j {k\choose j}.
\]
Put probability
\[
 w_j(\tau)=\frac1{k+1}+\epsilon\tau\,\frac{v_j}{M_k},
 \qquad -1\le\tau\le1,\quad
 0<\epsilon\le\frac1{2(k+1)}
\]
at \(z_j\). All weights are positive; the support lies in \((1/2,3/2)\).
Finite differences give \(\sum_jv_jz_j^\ell=0\) for \(\ell\lt k\) and
\[
 \sum_jv_jz_j^k=\frac{k!}{(k+1)^k}.
\]
The weights sum to one and the mean is one. Moments through \(k-1\)
are fixed. The \(k\)th moment has slope
\(\epsilon k!/(M_k(k+1)^k)>0\) in \(\tau\), so (G1) is exact.
All higher differences are bounded by
\(\epsilon|\tau-\tau'|2^k(3/2)^\ell/M_k\), proving (G2).
Thus both rates in (G3) hold for every \(k\ge2\) in this explicitly
specified finite-support family. This example verifies that the
general exponent comparison is not tied to beta algebra.

# Part II. Arbitrary stochastic capture with exact moment calibration

### 1. Precise experiment and quantifiers

Fix nondegenerate compact intervals
\(0<\mu_-<\mu_+<\infty\) and \(0\lt p_-\lt p_+<1\). Let
\(\Theta_S=[\mu_-,\mu_+]\times[p_-,p_+]\times[S,2S]\).
For each cell \(i\), let

\[
U_i\sim\operatorname{Beta}(sp,s(1-p)),\qquad
C_i\sim\nu_i,\qquad
X_i\mid(U_i,C_i)\sim\operatorname{Pois}(\mu U_i C_i/p).
\]

All cells are independent, \(C_i\in[0,1]\), and within each cell \(C_i\)
is independent of \(U_i\). The capture laws can differ arbitrarily with \(i\),
\(n\), and \(S\). Only \(X_i\) is observed. The exact calibrated moments

\[
c_{ij}=\int_0^1c^j\nu_i(dc),\quad j=1,2,3,\qquad
B_j=\sum_i c_{ij}
\]

are given to the estimator. A prescribed array must be realizable by probability
laws on \([0,1]\). Let \(\mathcal V(c)\) be the set of all independent capture
law tuples realizing the array. This class is assumed nonempty. Supremize risks
over \(\theta\in\Theta_S\) and \(\nu\in\mathcal V(c)\), with the capture law
unobserved and otherwise unknown. Estimators may be randomized. Write the resulting
separate minimax squared risks for \(p\) and \(t=s/S\) as \(R_p(S,c)\)
and \(R_t(S,c)\).

**Theorem A (uniform random-capture recovery).** There are constants
\(0\lt a\lt A<\infty\) and \(S_0\), depending only on the compact kinetic intervals,
such that for every \(S\ge S_0\), every finite \(n\ge1\), and every realizable
calibration array,

\[
a\min\{1,S^4/B_3\}\le R_p(S,c)\le A\min\{1,S^4/B_3\},
\]
\[
a\min\{1,S^4/B_3\}\le R_t(S,c)\le A\min\{1,S^4/B_3\}.
\]

When \(p\) is fixed and known, while \(\mu\) remains unknown, the separate
normalized-switching risk satisfies, uniformly over the known duty cycle,

\[
a\min\{1,S^2/B_2\}\le R_t^{\mathrm{known}\ p}(S,c)
\le A\min\{1,S^2/B_2\}.
\]

Use \(\min\{1,a/0\}=1\). The same moment-discrepancy estimator attains both
unknown-kinetics upper rates. The lower bounds hold even if the full capture
laws are supplied, and even if the realized captures \(C_i\) are additionally
revealed to the estimator. Thus absence of the realized capture has no effect
on the minimax *order* under exact moment calibration. This is not an assertion
of equal Fisher information or equal optimal constants.

### 2. Revealing capture transfers a deterministic conditional bound

We first transfer the conditional deterministic-capture likelihood bound.
Let \(P_{\theta,c}\) be any count kernel and let \(\nu\) be a probability
law common to two parameter points. Set

\[
\widetilde P_\theta(dc,dx)=\nu(dc)P_{\theta,c}(dx),\qquad
P_\theta^\nu(dx)=\int P_{\theta,c}(dx)\nu(dc).
\]

Suppose the conditional laws are mutually absolutely continuous wherever
\(\nu\) is supported. Identical degenerate laws contribute zero divergence.
Then

\[
\chi^2(\widetilde P_\theta,\widetilde P_{\theta'})
=\int\chi^2(P_{\theta,c},P_{\theta',c})\nu(dc),
\tag{A1}
\]
\[
D(\widetilde P_\theta\Vert\widetilde P_{\theta'})
=\int D(P_{\theta,c}\Vert P_{\theta',c})\nu(dc).
\tag{A2}
\]

The Radon--Nikodym derivative of the augmented law is just the conditional
likelihood ratio. Integrating its squared difference from one or its logarithm
proves these formulas. For the marginal experiment, its likelihood ratio is
the conditional expectation of the augmented likelihood ratio given \(X\).
Conditional Jensen, for \((z-1)^2\) or \(z\log z\), yields

\[
\chi^2(P_\theta^\nu,P_{\theta'}^\nu)
\le\int\chi^2(P_{\theta,c},P_{\theta',c})\nu(dc),
\quad
D(P_\theta^\nu\Vert P_{\theta'}^\nu)
\le\int D(P_{\theta,c}\Vert P_{\theta',c})\nu(dc).
\tag{A3}
\]

In particular, a conditional bound \(K c^k\epsilon^2h^2\) transfers to
\(K\mathbb EC^k\epsilon^2h^2\), with exactly the same constant. Summing
independent-cell KL bounds transfers \(\sum c_i^k\) to \(\sum\mathbb EC_i^k\).
No density, lower capture bound, equal-law, or regular-variation condition is
required. At capture zero, both conditional count laws are \(\delta_0\), so
that endpoint causes no division problem.

This transfer is a consequence of elementary experiment domination and
divergence contraction; it should not be represented as a new general
data-processing principle. Its application here is the complete uniform
stochastic-capture theorem obtained by combining it with the existing
all-order beta--Poisson likelihood estimate.

### 3. Full lower-bound proof

Choose an interior mean \(\mu_*\), an interior duty cycle \(p_*\), and
\(s_*=3S/2\). Put

\[
A(p)=(1-p)/p,\qquad c_*=A(p_*)/(s_*+1),\qquad
s(p)=A(p)/c_*-1.
\]

For a fixed sufficiently small interval \(|p-p_*|\le\delta_0\), all points
lie in \(\Theta_S\) for every sufficiently large \(S\). On this interval,

\[
k_0|p-p'|\le |s(p)-s(p')|/S\le K_0|p-p'|,
\tag{A4}
\]

with strictly positive constants independent of \(S\). The intensity mean
and variance are exactly constant along this path. The original manuscript,
Lemma 5.1, proves for **every** deterministic \(c\in[0,1]\), using the full
Poisson--Charlier series rather than a truncation,

\[
\chi^2(P_{p,c},P_{p',c})\le K c^3|p-p'|^2/S^4.
\tag{A5}
\]

For completeness, its moment estimate is as follows. Writing \(Z=U/p\),

\[
\mathbb EZ^j=\prod_{\ell=1}^{j-1}
\left(1+\frac{\ell c_*A(p)}{A(p)+(\ell-1)c_*}\right).
\]

The derivative of factor \(\ell\) is
\(\ell(\ell-1)c_*^2A'(p)/[A(p)+(\ell-1)c_*]^2\), bounded by
\(K\ell^2/S^2\). Each factor is at least one, while the product is at most
\(p_-^{-j}\). The product derivative is consequently at most
\(Kj^3p_-^{-j}/S^2\). Moments one and two have zero derivative. A binomial
centering transform gives, for every \(j\ge3\),

\[
|\Delta M_j|\le K|p-p'|S^{-2}(1+j)^3H^j.
\]

The original mixed-Poisson identity and its likelihood lower bound imply

\[
\chi^2(P_{p,c},P_{p',c})
\le e^R\sum_{j\ge3}\frac{c^j(\Delta M_j)^2}{j!\mu_*^j}
\le Kc^3|p-p'|^2/S^4,
\]

because \(c\le1\) and the factorially damped infinite series converges.

For any **one** tuple \(\nu\in\mathcal V(c)\), use the same tuple at both
points on this path. Equations (A1)--(A3) and KL additivity give both marginal
and augmented product bounds

\[
D(P_p^\nu\Vert P_{p'}^\nu)\le KB_3|p-p'|^2/S^4,
\quad
D(\widetilde P_p^\nu\Vert\widetilde P_{p'}^\nu)
\le KB_3|p-p'|^2/S^4.
\tag{A6}
\]

Choose \(h=|p-p'|=\eta\min\{1,S^2/\sqrt{B_3}\}\), using \(h=\eta\)
if \(B_3=0\), with \(\eta\le\delta_0\) small enough that the last KL is
at most \(1/8\). Total variation is at most \(1/4\). If target values differ
by \(d\), the nearest-target test built from any estimator shows

\[
\max_j\mathbb E_j(\widehat a-a_j)^2
\ge d^2[1-\operatorname{TV}(P_0,P_1)]/8.
\]

Apply this to \(p\), with \(d=h\), and separately to \(s/S\), using (A4).
This proves both unknown-duty lower bounds. The tuple \(\nu\) can be any
feasible one, so the constants are uniform over *every prescribed realizable
moment design*. Even complete knowledge and observation of \(\nu,C\) does
not break the bound. Taking the supremum over an unknown \(\nu\) only
strengthens it.

For known \(p\), hold \(\mu=\mu_*\) and use \(s=3S/2+hS\). The original
section 5.2 proves
\(\chi^2(P_{s,c},P_{s',c})\le Kc^2h^2/S^2\), uniformly in known
\(p\in[p_-,p_+]\). Transfer and sum it to \(KB_2h^2/S^2\); choose
\(h=\eta\min\{1,S/\sqrt{B_2}\}\). The same two-point argument completes
the known-duty bound. Arbitrary independent estimator randomization has a
common law under both hypotheses and cannot change the divergence bound.

### 4. Upper-bound proof for unknown, heterogeneous capture laws

Write \(\Lambda=\mu U/p\), \(F_j(\theta)=\mathbb E\Lambda^j\), and
\(R=\mu_+/p_-\). Independence within a cell gives

\[
\mathbb E(X_i)_j=c_{ij}F_j(\theta).
\]

For \(B_j>0\), the calibrated factorial-moment estimate
\(\widehat F_j=\sum_i(X_i)_j/B_j\) is unbiased. The exact polynomial
identity

\[
(x)_j^2=\sum_{\ell=0}^j\binom j\ell^2\ell!(x)_{2j-\ell}
\]

implies

\[
\mathbb E(X_i)_j^2
=\sum_{\ell=0}^j\binom j\ell^2\ell!c_{i,2j-\ell}F_{2j-\ell}
\le K_jc_{ij}.
\]

Here \(C_i^k\le C_i^j\) for \(k\ge j\), and \(F_k\le R^k\). Thus
\(\operatorname{Var}(\widehat F_j)\le K_j/B_j\). No uncalibrated high
capture moment is needed by the estimator; its bound follows from support.
Since \(B_1\ge B_2\ge B_3\), the expected squared Euclidean error in the
three moment estimates is at most \(K/B_3\).

Choose a closest moment vector \(F(\widehat\theta)\), with
\(\widehat\theta\in\Theta_S\), breaking ties deterministically. Compactness
ensures existence. Countable observations make this estimator measurable.
The discrepancy from the true moment vector is at most twice the estimation
error. Original Lemma 3.2 gives the global inverse bound

\[
|\widehat p-p|+|\widehat s-s|/S
\le KS^2\|F(\widehat\theta)-F(\theta)\|_2.
\]

Squaring and averaging yields \(KS^4/B_3\). Parameter-box confinement gives
a constant risk bound at the same time, yielding the minimum. When \(B_3=0\),
every capture is zero almost surely and any fixed admissible output suffices
for the bounded upper bound. For known duty cycle, use only the first two
moments and the original inverse bound with factor \(KS\), giving
\(K\min\{1,S^2/B_2\}\). This completes Theorem A.

### 5. Calibrated random-capture detection

The correct null in this extension is the *captured* Poisson experiment
\(X_i\mid C_i\sim\operatorname{Pois}(\mu C_i)\), with \(\mu\) unknown,
not the uncaptured \(\operatorname{Pois}(\mu\mathbb EC_i)\) distribution.
It generally is a mixed Poisson law. Under both null and alternative, allow
any capture-law tuple realizing the prescribed moments. Define \(T(S,c)\)
as the infimum, over all randomized tests, of the sum of the worst null and
worst alternative errors.

**Theorem B (detection).** For constants depending only on the kinetic box,

\[
\max\{0,1-K\sqrt{B_2}/S,\tfrac12e^{-KB_2/S^2}\}
\le T(S,c)\le\min\{1,KS^2/B_2\}.
\tag{A7}
\]

Therefore testing is consistent exactly when \(B_2/S^2\to\infty\), whereas
both unknown-kinetics risks tend to zero exactly when \(B_3/S^4\to\infty\).
These equivalences include arbitrary changing arrays and nuisance laws in
the stated independent experiment.

*Upper proof.* Put \(m_i=c_{i1}\), \(D=B_1^2-\sum_i m_i^2\), and assume
\(B_2\ge2\). Then \(B_1\ge2\), \(\sum_i m_i^2\le B_1\), and
\(D\ge B_1^2/2\). Define

\[
V_2=\frac{\sum_i(X_i)_2}{B_2},\qquad
U_2=\frac{\sum_{i\ne j}X_iX_j}{D},\qquad H=V_2-U_2.
\]

Under both models \(\mathbb EU_2=\mu^2\), so \(\mathbb EH=0\) under
the null and
\(\mathbb EH=\mu^2(1-p)/[p(s+1)]\ge a_0/S\) under the alternative,
for fixed \(a_0>0\). Uniformly under either model,
\(\operatorname{Var}X_i\le K m_i\). With \(Z_i=X_i-\mu m_i\),

\[
\sum_{i\ne j}X_iX_j-\mu^2D
=2\mu\sum_i(B_1-m_i)Z_i+\sum_{i\ne j}Z_iZ_j.
\]

The two terms are uncorrelated; their variances are at most \(KB_1^3\)
and \(KB_1^2\), respectively. Hence \(\operatorname{Var}U_2\le K/B_1\).
The moment estimate above gives \(\operatorname{Var}V_2\le K/B_2\), whence
\(\operatorname{Var}H\le K/B_2\). Reject for \(H>a_0/(2S)\). Chebyshev
gives total error at most \(KS^2/B_2\). A constant test has total error one;
select between the two using the known budgets. When \(B_2<2\), the constant
test supplies (A7) after increasing \(K\).

*Lower proof.* Fix one interior \(\mu,p\), take \(s=3S/2\), and fix one
feasible capture-law tuple under both hypotheses. The original all-order
Poisson-mixture estimate gives conditional KL at most \(Kc^2/S^2\) between
the alternative and its same-mean Poisson null. Equations (A2)--(A3) and
independence give joint KL at most \(KB_2/S^2\), even for the revealed-capture
experiment. Pinsker gives the square-root term. If affinity is
\(\mathcal A=\int\sqrt{dP\,dQ}\), Jensen gives
\(\mathcal A\ge e^{-D(P\Vert Q)/2}\), and Cauchy--Schwarz gives
\(\operatorname{TV}(P,Q)\le\sqrt{1-\mathcal A^2}\). Thus
\(1-\operatorname{TV}\ge\mathcal A^2/2\ge\tfrac12e^{-KB_2/S^2}\).
Composite testing is at least as hard as this simple pair. This completes
the proof.

### 6. Exact stochastic-design resource boundaries

The following statements concern the information budgets, hence minimax
rates up to fixed constants. They do not assert exact finite-sample optimal
risks.

**Proposition C (fixed mean and variance).** For a capture variable
\(C\in[0,1]\) with \(\mathbb EC=m\), \(\mathbb EC^2=v\),
\(0\lt m<1\), and \(m^2\le v\le m\), its third raw moment ranges over exactly

\[
\frac{v^2}{m}\le\mathbb EC^3
\le v-\frac{(m-v)^2}{1-m}.
\tag{A8}
\]

For the lower bound, Cauchy--Schwarz applied to \(C^{1/2}\) and
\(C^{3/2}\) gives \(v^2\le m\mathbb EC^3\). It is attained by a law
on \(\{0,v/m\}\) whose probability at \(v/m\) is \(m^2/v\).
For the upper bound, let \(a=(m-v)/(1-m)\in[0,m]\). Since
\((1-C)(C-a)^2\ge0\), expansion gives

\[
\mathbb EC^3\le(1+2a)v-(2a+a^2)m+a^2
=v-\frac{(m-v)^2}{1-m}.
\]

It is attained by the two-point law on \(\{a,1\}\) with probability
\((m-a)/(1-a)\) at one. Both endpoint laws have exactly the prescribed
first two moments. Mixing the endpoint laws retains these moments and
interpolates every third moment between the endpoints. If \(m=0\), capture
is zero surely; if \(m=1\), capture is one surely. These cases give their
obvious endpoint values. The case \(v=m^2\) is deterministic capture;
the case \(v=m\) is Bernoulli capture, and the interval collapses in both.

Summing (A8) over cells gives exact achievable lower and upper bounds for
\(B_3\) at fixed cellwise first and second moments. The endpoints are
simultaneously attained by independent endpoint distributions.

**Proposition D (fixed total expected capture).** If only
\(B=\sum_i\mathbb EC_i\in[0,n]\) is fixed, then, for \(j=2,3\),

\[
B^j/n^{j-1}\le B_j\le B.
\tag{A9}
\]

Two applications of Jensen give the lower bound; it is attained by
\(C_i=B/n\) deterministically for every cell. Since \(C_i^j\le C_i\),
the upper bound follows. It is attained by independent Bernoulli captures
with any success probabilities summing to \(B\). In particular, equal
Bernoulli duty \(B/n\) attains it. For sparse \(B/n\), stochastic on--off
capture changes the unknown-kinetics resource from \(B^3/n^2\) to \(B\),
and the detection resource from \(B^2/n\) to \(B\), even when the on--off
realizations are not recorded. Exact calibration of the corresponding raw
moments is essential to this assertion.

# Part III. Finite calibration order and calibration accuracy

### 1. Model and statements

Fix the original compact ranges \(0<\mu_-<\mu_+<\infty\),
\(0\lt p_-\lt p_+<1\), and \(\Theta_S=[\mu_-,\mu_+]\times[p_-,p_+]\times[S,2S]\).
Write
\[
L_\theta=U/p,\qquad U\sim\operatorname{Beta}(sp,s(1-p)),\qquad
F_j(\theta)=\mathbb E(\mu L_\theta)^j.
\]
Set a fixed \(0\lt a\lt p_-/4\), and let \(\mathcal V_a\) be all probability laws
\(\nu\) on \([0,1]\) with \(\mathbb E_\nu C\ge a\).
The lower restriction is needed for the design-uniform upper constants.
No density, finite-support, variance, or parametric assumption on \(\nu\) is made.

The biological sample, at known attenuations \(d_i\in[0,1]\), is
\[
C_i\stackrel{\rm iid}{\sim}\nu,\quad
L_i\stackrel{\rm iid}{\sim}L_\theta,\quad
X_i\mid(C_i,L_i)\sim\operatorname{Pois}(d_i\mu C_iL_i).
\tag{C1}
\]
The independent calibration sample, at known attenuations \(e_\ell\in[0,1]\), is
\[
C'_\ell\stackrel{\rm iid}{\sim}\nu,\qquad
R_\ell\mid C'_\ell\sim\operatorname{Binomial}(K,e_\ell C'_\ell).
\tag{C2}
\]
All latent draws and conditionally generated observations are independent across samples.
The \(K\) labelled molecules **within one calibration observation** share the same realized
capture \(C'_\ell\); different calibration observations use fresh independent captures.
Only their count \(R_\ell\) is observed. This is an ideal calibration experiment,
not an assertion about an implemented sequencing protocol.

Define \(D_j=\sum_i d_i^j\), \(E_j=\sum_\ell e_\ell^j\).
The nuisance law is unknown. Minimax risks take the supremum over
\((\theta,\nu)\in\Theta_S\times\mathcal V_a\), and the infimum over all measurable
randomized estimators of either \(p\) or \(t=s/S\) based on \((X,R,d,e)\).
When \(p\) is given, take the supremum only over \((\mu,s,\nu)\).
Every reciprocal of a zero budget is interpreted as infinity before truncation.

**Theorem C1 (minimal calibration order and sharp two-sample frontiers).**
There exist \(S_0,c,C>0\), depending only on the fixed parameter ranges and \(a\),
such that for \(S\ge S_0\), all finite biological/calibration sample sizes,
and all known attenuations \(d,e\):

1. With \(K=3\), each of the separate unknown-duty risks satisfies
\[
c\min\{1,S^4(D_3^{-1}+E_3^{-1})\}
\le R_z^{(3)}(S,d,e)
\le C\min\{1,S^4(D_3^{-1}+E_3^{-1})\},
\quad z\in\{p,t\}.
\tag{C3}
\]
A single estimator attains both upper rates simultaneously.

2. With \(K\le2\), each unknown-duty risk is bounded below by a positive
constant independent of both sample sizes and both designs. This holds even
if the common intrinsic mean and the exact first two capture moments are
also revealed.

3. If \(p\) is known, \(K=2\) gives
\[
c\min\{1,S^2(D_2^{-1}+E_2^{-1})\}
\le R_t^{(2),\,{\rm known}\ p}(S,d,e)
\le C\min\{1,S^2(D_2^{-1}+E_2^{-1})\},
\tag{C4}
\]
uniformly over the allowed known duty cycle. With \(K=1\) the risk remains
bounded below by a positive constant, even if the intrinsic mean and the
first capture moment are given.

For fixed positive designs, these are the harmonic two-sample resources:
unknown-duty recovery requires both \(n/S^4\to\infty\) and \(m/S^4\to\infty\);
known-duty recovery requires both \(n/S^2\to\infty\) and \(m/S^2\to\infty\).
An arbitrarily large biological sample cannot replace the missing calibration
resource. The \(K=2\) versus \(K=3\) distinction concerns independent calibration
observations; a paired biological/reference experiment is different.

### 2. Upper bounds without supplied capture moments

Let \(a_j=\mathbb E_\nu C^j\). Jensen implies \(a^j\le a_j\le1\).
For \(j\le K\), put
\[
V_{\ell j}=\frac{(R_\ell)_j}{(K)_j},\qquad
\widehat a_j=\frac{\sum_\ell V_{\ell j}}{E_j}.
\tag{C5}
\]
Here falling factorials are used. Conditional binomial factorial moments give
\(\mathbb E V_{\ell j}=e_\ell^ja_j\). Also \(0\le V_{\ell j}\le1\), so
\[
\operatorname{Var}(\widehat a_j)
\le\frac{\sum_\ell\mathbb EV_{\ell j}}{E_j^2}
=\frac{a_j}{E_j}\le E_j^{-1}.
\tag{C6}
\]
Use \(\widetilde a_j=\operatorname{proj}_{[a^j,1]}(\widehat a_j)\).
Projection cannot increase its distance to the true \(a_j\).

The empirical biological factorial moments are
\[
\widehat G_j=\frac{\sum_i(X_i)_j}{D_j},\qquad
G_j=a_jF_j(\theta).
\tag{C7}
\]
They are unbiased. Their variance obeys \(C/D_j\). To see this directly,
the latent unattenuated intensities are bounded by \(R=\mu_+/p_-\), and the
factorial product identity
\[
(X)_j^2=\sum_{k=0}^j {j\choose k}^2 k!(X)_{2j-k}
\tag{C8}
\]
implies
\[
\mathbb E(X_i)_j^2
=\sum_{k=0}^j {j\choose k}^2 k!\,d_i^{2j-k}
             \mathbb E(\mu C_iL_i)^{2j-k}
\le C_jd_i^j.
\]
The final inequality uses \(d_i\le1\) and the uniform intensity bound.
Summing independent variances proves the claim.

Estimate intrinsic moments by
\(\widehat F_j=\widehat G_j/\widetilde a_j\).
The true intrinsic moments are uniformly bounded and denominators are at least
\(a^j\). Consequently
\[
\mathbb E|\widehat F_j-F_j|^2
\le C(D_j^{-1}+E_j^{-1}).
\tag{C9}
\]
No independence between numerator and denominator is needed for this
inequality, although the experiment supplies it.

For \(K=3\), choose a constrained minimum-distance estimate of \(\theta\)
using the first three moments. A measurable construction is as follows:
take a deterministic countable dense subset of the compact parameter box,
and select the first point with residual at most the infimum plus \(\eta\).
Let \(\eta\downarrow0\), or set \(\eta\) below the square root of the right-hand
side of (C9); this changes only constants. The original inverse stability
lemma gives
\[
|\widehat p-p|+|\widehat s/S-s/S|
\le CS^2\|F(\widehat\theta)-F(\theta)\|_2.
\tag{C10}
\]
Since \(D_j\ge D_3\) and \(E_j\ge E_3\) for \(j\le3\), (C9) proves the
untruncated upper rate in (C3). A fixed admissible estimate gives a constant
risk; choose the better construction using the known budgets.
If a budget is zero use that fixed estimate. For \(K=2\) and known duty,
the first-two-moment inverse stability constant is \(CS\); the identical
argument proves (C4). All these estimates may be clipped to the parameter
box, so arbitrary bad denominator and low-information events cause no
uncontrolled loss.

This proof relies only on two explicitly inherited original-manuscript facts:
the compact moment-inverse bounds (Lemma 3.2) and the original fixed-capture
lower bounds (Theorem 2.1, used below). The new calibration bounds themselves
are proved here.

### 3. Exact exchange principle

Let \(L_0,L_1\) be any two normalized telegraph intensity variables, both with
mean one, and use independent copies. Fix \(q_0=2a\lt p_-/2\).
Consider
\[
(\theta_0,\nu_0),\quad C_0=q_0L'_1,
\qquad
(\theta_1,\nu_1),\quad C_1=q_0L'_0.
\tag{C11}
\]
Each capture lies in \([0,q_0/p_-]\subset[0,1/2]\) and has mean \(q_0\ge a\).
The biological mixing intensities in the two experiments are
\(d_i\mu q_0L_0L'_1\) and \(d_i\mu q_0L_1L'_0\).
Their laws are exactly equal by exchange of independent factors; hence the
**entire joint count laws**, at every sample size and every design, coincide.

This equality is not a finite-moment approximation. It survives any
observation channel that depends only on the product of the two factors.
Only the calibration observations can distinguish the swapped factors.

### 4. Unknown duty: quantitative matched path

Choose an interior \(p_*\), let \(A_*=(1-p_*)/p_*>0\), and put
\[
c_*=\frac{A_*}{3S/2+1}.
\]
For \(A\) in a sufficiently small fixed interval about \(A_*\), set
\[
p(A)=\frac1{1+A},\qquad s(A)=\frac A{c_*}-1.
\tag{C12}
\]
There is a fixed \(h_0>0\) such that for \(|h|\le h_0\), the points \(A_*\)
and \(A_*+h\) lie in the original parameter box for every large \(S\).
Their \(p\) and \(s/S\) separations are each between fixed positive multiples
of \(|h|\). The mean is fixed, and
\[
\mathbb E L_A=1,\qquad \mathbb E L_A^2=1+c_*,
\qquad
\mathbb E L_A^3=(1+c_*)\left(1+\frac{2c_*A}{A+c_*}\right).
\tag{C13}
\]
In particular,
\[
\mathbb E L_{A+h}^3-\mathbb E L_A^3
=\frac{2c_*^2(1+c_*)h}{(A+c_*)(A+h+c_*)}.
\tag{C14}
\]
Thus its absolute value is bounded above and below by constant multiples
of \(|h|/S^2\), including the sign determined by \(h\).

Apply (C11) to this path. The capture first two moments are identical.
The third capture moments differ by \(q_0^3\) times (C14).
For \(K\le2\), every binomial-mixture calibration probability is a polynomial
of degree at most two in \(C\); its distribution is exactly identical under
the two capture laws. Therefore the entire biological and calibration
experiment has identical law at two kinetic targets separated by constants
when \(h=h_0/2\). The elementary midpoint squared-loss identity gives a
positive lower bound even with known \(\mu,a_1,a_2\). This proves the
nonidentifiability part of Theorem C1.

For \(K=3\), the four calibration category probabilities at attenuation \(e\)
are
\[
\begin{aligned}
P_3&=e^3a_3,\\
P_2&=3e^2a_2-3e^3a_3,\\
P_1&=3ea_1-6e^2a_2+3e^3a_3,\\
P_0&=1-3ea_1+3e^2a_2-e^3a_3.
\end{aligned}
\tag{C15}
\]
Only \(a_3\) changes between the swapped experiments. If
\(\Delta a_3=a_{3,0}-a_{3,1}\), the probability differences are
\((-1,3,-3,1)e^3\Delta a_3\), in category order \(0,1,2,3\).
The denominator probabilities satisfy, for either capture law,
\[
P_k={3\choose k}e^k\mathbb E[C^k(1-eC)^{3-k}]
\ge {3\choose k}e^k 2^{-(3-k)}q_0^k,\quad 0\le k\le3.
\tag{C16}
\]
The \(k=0\) interpretation uses \(\mathbb E C^0=1\).
This follows from \(C\le1/2\) and Jensen. For \(e>0\), (C15)-(C16) imply
\[
\chi^2(P_{0,e},P_{1,e})
\le C(\Delta a_3)^2\sum_{k=0}^3 e^{6-k}
\le Ce^3h^2/S^4.
\tag{C17}
\]
For \(e=0\), both laws are point masses and the bound holds with zero.
KL is at most chi-square, and independent calibration observations give
total KL at most \(CE_3h^2/S^4\). The biological laws contribute zero KL.

Choose
\[
|h|=\eta\min\{1,S^2/\sqrt{E_3}\}
\tag{C18}
\]
with sufficiently small fixed \(\eta\), and use \(h=\eta\) if \(E_3=0\).
The total variation is at most \(1/4\) by Pinsker.
Testing the closer of the two possible scalar target values gives, for each
\(z\in\{p,t\}\), risk at least \(c\min(1,S^4/E_3)\).
The argument applies to arbitrary randomized estimators.

For the separate biological lower bound, restrict the nuisance to the
constant \(C=q_0\). The calibration distribution is then independent of the
kinetic parameters, and contributes only parameter-independent randomization.
The original Theorem 2.1 with captures \(q_i=q_0d_i\) gives risk at least
\(c\min(1,S^4/D_3)\). Combining the two bounds uses
\[
\max\{\min(1,x),\min(1,y)\}\ge\tfrac12\min(1,x+y).
\tag{C19}
\]
Together with Section 2 this proves (C3).

### 5. Known duty: quadratic rather than cubic calibration

Fix any known \(p\in[p_-,p_+]\) and \(A=(1-p)/p\). Take
\(s_0=3S/2\), \(s_1=(3/2+h)S\), with \(|h|\le1/4\).
The normalized mean remains one and
\[
\mathbb E L_s^2=1+\frac A{s+1},\qquad
\mathbb E L_{s_1}^2-\mathbb E L_{s_0}^2
=-\frac{ASh}{(s_0+1)(s_1+1)}.
\tag{C20}
\]
Its magnitude is comparable to \(|h|/S\), uniformly over the known \(p\).
The exchange construction (C11) makes the biological laws identical, while
the first capture moments are equal. Therefore \(K=1\) gives identical
calibration laws and a positive constant lower risk.

For \(K=2\), the category probabilities are
\[
P_2=e^2a_2,\quad P_1=2ea_1-2e^2a_2,\quad
P_0=1-2ea_1+e^2a_2.
\]
Their differences are \((1,-2,1)e^2\Delta a_2\). The analogue of (C16)
bounds the category denominators below by constants times \(e^k\).
Thus per-calibration KL is at most \(Ce^2h^2/S^2\).
Choosing \(h=\eta\min(1,S/\sqrt{E_2})\) gives the calibration lower bound.
Constant capture and the known-duty part of the original Theorem 2.1 give
the biological lower bound. Equation (C19) completes (C4).

### 6. Deterministic calibration uncertainty: a sharp accuracy floor

The statistical meaning of exact three-moment identification differs from
robust identification. This section measures the required calibration
accuracy without assigning a noise distribution.

For unknown duty, supply the exact \(a_1,a_2\) and a deterministic report
\(b_3\) with
\[
|b_3-a_3|\le\varepsilon.
\tag{C21}
\]
The report is part of the observation, and minimax risk takes the supremum
over every permissible \((\theta,\nu,b_3)\). Biological observations follow
(C1). Denote the risks by \(R_z^{\rm err}\).

**Theorem C2 (sharp calibration-accuracy requirements).**
Uniformly in the known biological design and \(\varepsilon\ge0\),
\[
R_z^{\rm err}\asymp
\min\{1,S^4(D_3^{-1}+\varepsilon^2)\},
\qquad z\in\{p,t\}.
\tag{C22}
\]
If \(p\) is known, exact \(a_1\) and a report \(b_2\) with
\(|b_2-a_2|\le\varepsilon\) give
\[
R_t^{{\rm err},\,{\rm known}\ p}\asymp
\min\{1,S^2(D_2^{-1}+\varepsilon^2)\}.
\tag{C23}
\]
Constants depend on the fixed ranges and \(a\). The same orders hold for
relative error \(|b_j/a_j-1|\le\varepsilon\), since \(a^j\le a_j\le1\).

**Upper proof.** Clip \(b_j\) to \([a^j,1]\), estimate biological moments as
in Section 2, and divide by exact or reported capture moments.
The intrinsic moment MSE is at most \(C(D_j^{-1}+\varepsilon^2)\).
Apply the original \(CS^2\), or known-duty \(CS\), inverse stability and
truncate the target. This proves both upper bounds.

**Unknown-duty error lower proof.** Use (C11)-(C14). First two reported
capture moments are identical, and choose the *same* report at both
experiments,
\(b_3=(a_{3,0}+a_{3,1})/2\).
By (C14), there is a fixed constant \(K_0\) for which
\(|a_{3,0}-a_{3,1}|\le K_0|h|/S^2\).
Take
\[
|h|=\min\{h_0/2,\,2S^2\varepsilon/K_0\}.
\tag{C24}
\]
Both reports satisfy (C21); all reported information and all biological
count laws are exactly identical. The two scalar targets are separated by
a constant multiple of \(|h|\), so their minimax risk is at least
\(c\min(1,S^4\varepsilon^2)\), with the zero-error case interpreted as zero.
The sample lower bound uses constant capture with its exact moments
reported and follows from the original theorem. Combine by (C19).

**Known-duty error lower proof.** Use (C20), supply the common first moment,
and report the midpoint of the two second moments. Set
\(|h|=\min\{1/4,cS\varepsilon\}\) with a sufficiently small fixed constant.
This yields \(c\min(1,S^2\varepsilon^2)\); the biological lower bound and
(C19) finish the proof.

For relative errors, the same midpoint report obeys
\(|b_j/a_{j,r}-1|\le |\Delta a_j|/(2a^j)\); scale the constant in (C24).
The upper proof similarly converts relative error to absolute error.
Thus the sharp robust requirements are \(\varepsilon=o(S^{-2})\)
for unknown duty and \(\varepsilon=o(S^{-1})\) for known duty, in addition
to diverging biological information budgets. This conclusion holds even
with arbitrarily many biological observations.

### 7. Exact population modulus and transfer beyond Poisson readout

The exchange proof separates a general obstruction from the specific count
model. Let a nonnegative latent family \(L_\theta\) have mean one and
support in \([0,L_*]\), where \(L_*\) is a fixed finite constant. Suppose
there is a path \(\theta(h)\), \(0\le h\le h_0\), with a fixed
\(h_0>0\), whose target separation from \(\theta(0)\) is between
\(c_*h\) and \(C_*h\) for fixed strictly positive constants.
For a capture class on \([0,1]\) with mean at least \(a\), assume that
a fixed \(q_0\) exists with \(a\le q_0\) and \(q_0L_*\le1\).
All these constants must be uniform in the information-strength parameter
\(\gamma>0\). If the first \(r-1\) latent moments are constant on the
path and its \(r\)-th moment differs from the value at zero by at most
\(K\gamma h\), with fixed \(K\), then the nuisance captures
\(C_0=q_0L_{\theta(h)}'\), \(C_1=q_0L_{\theta(0)}'\) produce identical product
laws and matching first \(r-1\) capture moments. Every observation channel
whose conditional law depends only on this product inherits the exact
equality. An \(r\)-th capture moment report with error at most \(\varepsilon\)
therefore leaves worst-case squared target loss at least
\[
c\min\{1,(\varepsilon/\gamma)^2\}.
\tag{C25}
\]
The proof is exactly (C11), the midpoint report, and the two-point loss
identity; it requires no Poisson likelihood argument.
For the unknown-duty telegraph path, \(r=3,\gamma=S^{-2}\).
For known duty, \(r=2,\gamma=S^{-1}\).
This is a reusable lower-bound mechanism. A matching upper bound in another
latent family requires its own stable inverse and cannot be inferred from
(C25) alone.

# Part IV. Nonparametric distribution recovery

### 1. Experiment, target, and the sharp frontier

Fix \(0<\mu_0\lt R<\infty\) and \(0<\gamma<1\). Let
\[
 \mathcal H=\{H:\operatorname{supp}(H)\subset[0,R],\quad
                    \int x\,H(dx)\ge\mu_0\},\qquad
 \mathcal G=\{G:\operatorname{supp}(G)\subset[0,1],\quad
                    \int c\,G(dc)\ge\gamma\}.
\]
No density, smoothness, finite-support, or parametric-family restriction is
imposed on either law. The target is the entire intrinsic distribution \(H\),
measured by expected Wasserstein distance \(E W_1(\widehat H,H)\).

In the paired experiment, \(n\) independent units yield counts with
\[
 X_i\mid(\Lambda_i,C_i)\sim\operatorname{Pois}(C_i\Lambda_i),\qquad
 Y_i\mid(\Lambda_i,C_i)\sim\operatorname{Pois}(\kappa C_i),
 \qquad 0<\kappa\le1,
\]
conditionally independently. Here \(\Lambda_i\sim H\), \(C_i\sim G_i\),
and \(\Lambda_i\) and \(C_i\) are independent. Each \(G_i\in\mathcal G\)
may be different and is unknown. In the independent-calibration experiment,
there are \(n\) signal counts and \(m\) independent reference counts; all
captures are fresh independent draws from one common unknown \(G\in\mathcal G\).
The reference intensity \(\kappa\) and fixed class bounds are supplied.
The unit designs in this section are not the arbitrary attenuations of
Theorem P. Infima range over all measurable randomized distribution estimators.

Define, for \(t\ge0\),
\[
 \rho(t)=\min\left\{1,
     \frac{\log\log(e^e+t)}{\log(e+t)}\right\},\qquad
 \eta(m,\kappa)=\min\left\{1,
     \frac{\log\log(e^e+m)+\log(1/\kappa)}{\log(e+m)}\right\}.
 \tag{N1}
\]
**Theorem N (nonparametric calibration architecture).** There are fixed
strictly positive comparison constants, depending only on
\((\mu_0,R,\gamma)\), such that uniformly for finite sample sizes
\(n,m\ge0\) and \(0<\kappa\le1\),
\[
 \mathcal R_{\rm pair}(n,\kappa)\asymp\rho(n\kappa),\qquad
 \mathcal R_{\rm ind}(n,m,\kappa)
 \asymp\min\{1,\rho(n)+\eta(m,\kappa)\}.
 \tag{N2}
\]
In particular, paired recovery is uniformly consistent if and only if
\(n\kappa\to\infty\). Independent recovery is uniformly consistent if
and only if \(n\to\infty\), \(m\to\infty\), and
\(\log(1/\kappa)=o(\log m)\). At \(m=n\) and
\(\kappa=n^{-a}\), any fixed \(0\lt a<1\) therefore permits consistent
paired recovery while independent recovery has risk bounded away from zero.
This concerns the full nonparametric classes, not just a prescribed finite
collection of moments or a finite-dimensional family.

### 2. Moment approximation of Wasserstein distance

We first prove the polynomial approximation estimate used in the upper bound.
For probability laws \(H_0,H_1\) on \([0,R]\) and every integer \(k\ge2\),
there is a fixed \(A\ge1\) depending only on \(R\) such that
\[
 W_1(H_0,H_1)\le\frac{A}{k}
       +A^k\max_{1\le j\le k}
       \left|\int x^j\,(H_0-H_1)(dx)\right|.
 \tag{N3}
\]
Here the one-dimensional Wasserstein identity is
\(W_1(H_0,H_1)=\int_0^R|H_0([0,x])-H_1([0,x])|dx\), equivalently the
supremum of \(|\int f\,d(H_0-H_1)|\) over 1-Lipschitz \(f\).
The equivalence follows by integration by parts for absolutely continuous
\(f\), choosing its derivative to have the sign of the cumulative difference;
the transportation identity follows by the quantile coupling. These statements
also hold for atoms by the same integral formulas.

For completeness, the needed approximation can be constructed directly.
Normalize \(f(0)=0\), so \(\|f\|_\infty\le R\), and put
\(g(\theta)=f(R(1+\cos\theta)/2)\). This is an even periodic function,
Lipschitz with constant at most \(R/2\) for the circular distance.
For an integer \(r\ge2\), normalize the nonnegative even kernel
\[
 J_r(t)=a_r\left|\frac{\sin(rt/2)}{\sin(t/2)}\right|^4,
 \qquad\int_{-\pi}^{\pi}J_r(t)\,dt=1.
\]
The fourth power is a trigonometric polynomial of degree \(2(r-1)\).
For \(|t|\le\pi\), its unnormalized value is bounded above by
\(\min\{r^4,\pi^4|t|^{-4}\}\). On \(|t|\le1/r\), its value
is bounded below by a positive fixed multiple of \(r^4\), since
\(\sin u\ge2u/\pi\) for \(0\le u\le\pi/2\).
Consequently its integral is between fixed positive multiples of \(r^3\),
and
\[
 \int_{-\pi}^{\pi}|t|J_r(t)\,dt\le A/r.
\]
Indeed, split the unnormalized first-moment integral at \(1/r\): both
pieces are bounded by a constant times \(r^2\), and divide by the
normalizing integral. Thus the convolution \(g*J_r\) approximates \(g\)
uniformly within \(A_R/r\). It remains even and has degree \(2(r-1)\).
Its cosine coefficients are bounded in absolute value by \(2R\), because
the convolution has sup norm at most \(R\).

Taking \(r=\lfloor k/2\rfloor+1\), replace each
\(\cos(j\theta)\) by \(T_j(2x/R-1)\), where \(T_j\) is the Chebyshev
polynomial. This gives a degree-at-most-\(k\) polynomial \(P_k(x)\)
with \(\|P_k-f\|_\infty\le A_R/k\). The recurrence
\(T_{j+1}(z)=2zT_j(z)-T_{j-1}(z)\) bounds the sum of absolute
monomial coefficients of \(T_j(2x/R-1)\) by \(B_R^j\), for a fixed
\(B_R>1\). Summing the at most \(k+1\) cosine terms bounds the coefficient
sum of \(P_k\) by \(A^k\), after increasing \(A\). Integrating \(P_k\)
against \(H_0-H_1\), whose total mass is zero, proves (N3).
No smoothness of \(H_0,H_1\) is used. This is the classical polynomial
approximation mechanism; its inclusion here supplies the uniform constants,
not a claim of a new approximation theorem.

### 3. Uniform moment estimation with one reference count

Write \(F_j=E_H\Lambda^j\), \(F_0=1\), and
\(\overline g_j=n^{-1}\sum_i E_{G_i}C_i^j\). The population identities are
\[
 E\left[\frac1n\sum_i(X_i)_j\right]=\overline g_jF_j,\qquad
 E\left[\frac1{n\kappa}\sum_i(X_i)_{j-1}Y_i\right]
      =\overline g_jF_{j-1}.
 \tag{N4}
\]
Jensen gives \(\overline g_j\ge\gamma^j\) and
\(F_{j-1}\ge\mu_0^{j-1}\). Moment log-convexity, or Cauchy--Schwarz,
gives
\[
 \mu_0\le F_j/F_{j-1}\le R\qquad(j\ge1).
 \tag{N5}
\]
The upper inequality follows from \(\Lambda\le R\). For the lower
one, the ratios of successive positive moments are nondecreasing and the
first is \(F_1\ge\mu_0\).

For clarity, constants are now tracked as functions of the order.
The identity
\[
 (x)_j^2=\sum_{\ell=0}^j\binom j\ell^2\ell!(x)_{2j-\ell}
 \tag{N6}
\]
implies, with \(R_+=\max(1,R)\),
\[
 E(X_i)_j^2\le (j+1)4^j j!R_+^{2j}\le (A j)^j.
 \tag{N7}
\]
For \(j=1\) the next estimate is immediate, and for \(j\ge2\) it follows
from conditional independence and (N6):
\[
 E\{(X_i)_{j-1}^2Y_i^2\}
 \le2\kappa\sum_{\ell=0}^{j-1}
       \binom{j-1}{\ell}^2\ell!R_+^{2j-2}
 \le\kappa(A j)^j.
 \tag{N8}
\]
Indeed, conditionally \(E Y_i^2=\kappa C_i+\kappa^2C_i^2\le2\kappa C_i\),
and all remaining capture powers are at most one. Independence across units
therefore bounds the variances of the two averages in (N4) by
\((A j)^j/n\) and \((A j)^j/(n\kappa)\), uniformly over the complete
tuple of capture laws.

Let these averages be \(A_j\) and \(B_j\), put
\(b_j=\gamma^j\mu_0^{j-1}\), and define
\[
 \widehat r_j=\Pi_{[\mu_0,R]}
          \left(\frac{A_j}{\max(B_j,b_j/2)}\right),\qquad
 \widehat F_j=\prod_{\ell=1}^j\widehat r_\ell.
 \tag{N9}
\]
Denote \(v_j=\overline g_jF_{j-1}\ge b_j\) and
\(u_j=\overline g_jF_j=r_jv_j\). The map \(x\mapsto\max(x,b_j/2)\)
cannot increase the distance from \(v_j\). Direct subtraction hence gives
\[
 |\widehat r_j-r_j|\le\frac2{b_j}
          (|A_j-u_j|+R|B_j-v_j|).
\]
Projection cannot increase the distance from the true \(r_j\).
Since \(b_j^{-2}\) grows at most exponentially in \(j\),
\[
 E|\widehat r_j-r_j|^2\le\frac{(A j)^j}{n\kappa}.
\]
The telescoping difference of two products with all factors bounded by
\(R_+\) is at most \(R_+^{j-1}\sum_{\ell\le j}|\widehat r_\ell-r_\ell|\).
Cauchy--Schwarz and an increase of the fixed constant give
\[
 E|\widehat F_j-F_j|^2\le\frac{(A j)^j}{n\kappa},\qquad
 E\max_{j\le k}|\widehat F_j-F_j|
       \le\frac{(A k)^k}{\sqrt{n\kappa}}.
 \tag{N10}
\]
No independence between different empirical moments was used.

Choose \(\widehat H_k\in\mathcal H\) whose first \(k\) moments minimize
their maximum absolute discrepancy from \((\widehat F_1,\ldots,\widehat F_k)\).
The class is weakly compact and the moment functions are continuous on the
fixed compact interval, so a minimizer exists. The observed sample space is
countable; fixing a minimizer for each sample yields a measurable estimator.
The true moment vector is feasible, so its maximum discrepancy from the
selected vector is at most twice the empirical moment error. Equation (N3)
then yields
\[
 \sup_{H,G_1,\ldots,G_n}EW_1(\widehat H_k,H)
 \le\frac{A}{k}+\frac{(A k)^{A k}}{\sqrt{n\kappa}}.
 \tag{N11}
\]
The deliberately loose factorial factor is sufficient and is uniform for
all integer \(k\ge2\).

### 4. Independent-calibration upper bound

In this experiment \(g_j=E_G C^j\) is common to both populations. Estimate
\(g_jF_j\) by \(n^{-1}\sum_i(X_i)_j\) and \(g_j\) by
\(m^{-1}\kappa^{-j}\sum_\ell(Y_\ell)_j\). For \(n,m\ge1\), (N6) gives
the respective variance bounds
\[
 \frac{(A j)^j}{n},\qquad
 \frac{(A j)^j}{m\kappa^j}.
\]
For the second inequality each term contains \(\kappa^{-\ell}\) with
\(\ell\le j\), bounded by \(\kappa^{-j}\); the capture moments are at
most one. Divide by the capture estimate clipped below at \(\gamma^j/2\),
and project the ratio onto \([0,R^j]\). Exactly the quotient subtraction
used above, now with true ratio at most \(R^j\), shows that each recovered
\(F_j\) has mean squared error at most
\[
 (A j)^j\{n^{-1}+m^{-1}\kappa^{-j}\}.
\]
Project the first \(k\) moments onto \(\mathcal H\) as before. It follows that
\[
 \sup_{H,G}EW_1(\widehat H_k,H)
 \le\frac{A}{k}+(A k)^{A k}
           \left(\frac1{\sqrt n}+\frac1{\sqrt{m\kappa^k}}\right).
 \tag{N12}
\]
If either population is empty, a fixed admissible distribution gives the
bounded-risk upper estimate in (N2).

### 5. Choice of polynomial degree and uniform rate bounds

Write \(T(N,\kappa)=\log(e+N)/[\log\log(e^e+N)+\log(1/\kappa)]\).
Thus \(\rho(N)=\min(1,T(N,1)^{-1})\) and
\(\eta(N,\kappa)=\min(1,T(N,\kappa)^{-1})\).
There is a sufficiently small constant \(c>0\), depending only on the
constant \(A\) in (N11)--(N12), with the following property.

For sufficiently large \(T(N,\kappa)\), take
\(k=\lfloor cT(N,\kappa)\rfloor\ge2\). Since \(k\le c\log(e+N)\),
\(\log(Ak)\le A_1\log\log(e^e+N)\) for a fixed \(A_1\). Therefore
\[
 Ak\log(Ak)+\frac{k}{2}\log(1/\kappa)
       \le\frac14\log N
 \tag{N13}
\]
after reducing \(c\) and fixing a sufficiently large threshold for \(T\).
This also implies \(N\) is large; on this range
\(\log(e+N)\le2\log N\). Hence
\((Ak)^{Ak}/\sqrt{N\kappa^k}\le N^{-1/4}\le A_2/k\).
If \(T\) is bounded by that threshold, a fixed admissible estimate has
risk at most \(R\), which is a constant times \(\min(1,T^{-1})\).

Apply this argument with \(N=n\kappa\), intensity argument 1, to (N11).
It proves the paired upper bound \(A\rho(n\kappa)\).
For (N12), choose \(k\) proportional to
\(\min\{T(n,1),T(m,\kappa)\}\), using a fixed estimate when this
minimum is bounded. The same inequality controls both noise terms and
proves an upper bound by
\(A\max\{\rho(n),\eta(m,\kappa)\}\), equivalent within a factor of
two to the truncated sum in (N2). All constants are independent of
\(n,m,\kappa\). This proves the upper half of the nonparametric frontier.

### 6. Relation to ordinary Poisson demixing

For a known capture distribution concentrated at one, the logarithmic
Wasserstein rate \(\rho(n)\) is an established Poisson-mixture demixing
phenomenon. Miao, Kong, Vinayak, Sun and Han [MKVSH24, Theorems 6.1--6.2
in the checked author preprint] give matching Wasserstein bounds for the
ordinary Poisson experiment. Roueff and Ryden [RR05, Corollary 2] establish
sharp logarithmic density-estimation rates under smoothness assumptions.
Neither the polynomial approximation step nor the ordinary demixing rate
is claimed to be new here. The added conclusion is the sharp joint
dependence on a vanishing reference intensity and an unknown multiplicative
nuisance, and the resulting change in the possibility of recovering an
entire distribution when the same capture realization is shared.

### 7. The lower bounds and integer resolution

Fix constants

\[
0<\mu_0\lt R<\infty,\qquad 0<\gamma<1.
\]

The unknown intrinsic law \(H\) is a probability measure on \([0,R]\)
with mean at least \(\mu_0\). The target is the entire measure \(H\),
and loss is the **unsquared** Wasserstein distance
\(W_1(\widehat H,H)\). All estimators may be measurable randomized
estimators. Constants below may depend on \((\mu_0,R,\gamma)\), but not
on sample sizes or on \(0<\kappa\le1\).

In the paired experiment, observe \(n\) independent units

\[
X_i\mid C_i,L_i\sim\operatorname{Pois}(C_iL_i),\qquad
Y_i\mid C_i,L_i\sim\operatorname{Pois}(\kappa C_i),
\]

conditionally independently, with \(L_i\sim H\) independent of \(C_i\).
The capture laws \(G_i\) may differ arbitrarily with \(i\), subject to
support in \([0,1]\) and \(E C_i\ge\gamma\). Neither their moments nor
their realizations are supplied. The common-law submodel \(G_i=G\)
is sufficient for every paired lower bound below.

In the independent-calibration experiment, observe \(n\) independent
signal counts \(X_i\mid C_i,L_i\sim\operatorname{Pois}(C_iL_i)\)
and \(m\) independent calibration counts
\(Y_\ell\mid C'_\ell\sim\operatorname{Pois}(\kappa C'_\ell)\).
All \(C_i,C'_\ell\) are independent draws from one unknown common law
\(G\) on \([0,1]\), of mean at least \(\gamma\). The two populations
are independent. This common-law condition is part of this experiment;
arbitrary unmatched capture drift between its two populations is not
asserted identifiable.

Write the minimax expected losses as \(\mathcal R_{\rm pair}(n,\kappa)\)
and \(\mathcal R_{\rm ind}(n,m,\kappa)\), taking the supremum over all
admissible intrinsic and nuisance capture laws.

For \(N\ge0\) and \(0<\alpha\le1\), define the integer resolution

\[
K(N,\alpha)=\max\left(\{1\}\cup
 \{k\in\mathbb Z:k\ge2,\;(k/\alpha)^k\le\max(e,N)\}\right).
\tag{N14}
\]

The maximum is finite. In particular it is one when no integer \(k\ge2\)
meets the inequality.

**Theorem N-LB (nonparametric lower bounds).** Uniformly over finite
sample sizes \(n,m\ge0\) and \(0<\kappa\le1\),

\[
\mathcal R_{\rm pair}(n,\kappa)
 \ge \frac{c}{K(n\kappa,1)},
\tag{N15}
\]
\[
\mathcal R_{\rm ind}(n,m,\kappa)
 \ge c\max\left\{\frac1{K(n,1)},\frac1{K(m,\kappa)}\right\}.
\tag{N16}
\]

These are lower bounds in the natural nonparametric class of **all**
bounded intrinsic mixing laws of the stated positive mean. The finite
families introduced below are proof submodels, not restrictions on the
estimation target.

Define

\[
\rho(t)=\min\left\{1,
 \frac{\log\log(e^e+t)}{\log(e+t)}\right\},\qquad t\ge0,
\tag{N17}
\]
\[
\eta(m,\kappa)=\min\left\{1,
 \frac{\log\log(e^e+m)+\log(1/\kappa)}{\log(e+m)}\right\}.
\tag{N18}
\]

Section 13 proves, with universal comparison constants,

\[
\frac1{K(t,1)}\asymp\rho(t),\qquad
\frac1{K(m,\kappa)}\asymp\eta(m,\kappa).
\tag{N19}
\]

Consequently (N15)--(N16) are equivalently lower bounds by
\(c\rho(n\kappa)\) and
\(c\min\{1,\rho(n)+\eta(m,\kappa)\}\), respectively. This equivalence
is uniform even when \(\kappa\) is arbitrarily small as a function of
\(n,m\). It is not just a fixed-\(\kappa\) asymptotic statement.

### 8. A pair of moment-matched laws with exact Wasserstein separation

Choose once and for all

\[
\mu_*=(\mu_0+R)/2,
\]

then a sufficiently small fixed \(\delta>0\) such that

\[
\delta<\frac12,
\qquad \mu_*(1+\delta)\lt R,
\qquad \gamma<\frac1{1+\delta}.
\tag{N20}
\]

These conditions can simultaneously hold because \(\mu_0\lt R\) and
\(\gamma<1\) are strict. Fix
\(\gamma\lt q_0<(1+\delta)^{-1}\).

For each integer \(k\ge2\), put

\[
z_j=1-\delta+\frac{2\delta j}{k},\qquad 0\le j\le k.
\]

Let \(U_k\) have mass \(2^{1-k}\binom{k}{j}\) at \(z_j\) for even
\(j\), and let \(V_k\) have the same mass at \(z_j\) for odd \(j\).
The sum of the even binomial coefficients and the sum of the odd ones
are each \(2^{k-1}\), so these are probability laws. Finite differences
give

\[
E U_k^r=E V_k^r,\qquad 0\le r\lt k.
\tag{N21}
\]

For \(k\ge2\), both means are one. One direct verification is that
\(\sum_j(-1)^j\binom{k}{j}j=0\), while the average of the two laws
is the binomial \(J\sim\operatorname{Bin}(k,1/2)\) transformed by
\(1-\delta+2\delta J/k\), whose mean is one. Both supports lie in
\([1-\delta,1+\delta]\).

The two measures' signed cumulative masses through \(z_j\),
\(0\le j\lt k\), are

\[
2^{1-k}\sum_{r=0}^j(-1)^r\binom{k}{r}
 =2^{1-k}(-1)^j\binom{k-1}{j}.
\tag{N22}
\]

The partial-sum identity follows immediately by applying Pascal's
identity and cancelling adjacent terms. In one dimension, Wasserstein
distance equals the integral of the absolute CDF difference; for measures
on a common ordered finite grid this also follows directly by moving
the cumulative excess mass across each consecutive interval. Thus

\[
W_1(U_k,V_k)
 =\frac{2\delta}{k}\,2^{1-k}
   \sum_{j=0}^{k-1}\binom{k-1}{j}
 =\frac{2\delta}{k}.
\tag{N23}
\]

Let \(H_{0,k}=\mathcal L(\mu_*U_k)\) and
\(H_{1,k}=\mathcal L(\mu_*V_k)\). These are admissible intrinsic laws,
both with mean \(\mu_*>\mu_0\), and

\[
W_1(H_{0,k},H_{1,k})=\frac{2\mu_*\delta}{k}.
\tag{N24}
\]

This construction works for every integer \(k\ge2\), without a parity
restriction on \(k\) itself.

### 9. Poisson-mixture tools, with the denominator justified

For a bounded nonnegative mixing intensity \(Z\), let \(P_Z\) denote
its mixed-Poisson law. If two intensities have common positive mean
\(\lambda\), and \(\pi_\lambda\) is the Poisson law of that mean, then

\[
\sum_{x\ge0}\frac{(P_Z(x)-P_{Z'}(x))^2}{\pi_\lambda(x)}
 =\sum_{r\ge0}
 \frac{\big(E(Z-\lambda)^r-E(Z'-\lambda)^r\big)^2}
      {r!\lambda^r}.
\tag{N25}
\]

The identity follows by integrating
\(E_{\pi_\lambda}h_z h_w
=\exp((z-\lambda)(w-\lambda)/\lambda)\)
against the signed difference of the two mixing laws. Bounded support
justifies termwise integration by uniform absolute convergence.
If \(Z'\le M\), then

\[
P_{Z'}(x)\ge e^{-M}E(Z')^x/x!
\ge e^{-M}\lambda^x/x!
=e^{\lambda-M}\pi_\lambda(x),
\tag{N26}
\]

where Jensen is used for integer \(x\ge1\), and \(x=0\) is immediate.

For two-dimensional mixtures of conditionally independent Poisson
counts, with reference product-Poisson means \((\lambda_1,\lambda_2)\),
the analogous identity is

\[
\sum_{x,y\ge0}\frac{(P(x,y)-Q(x,y))^2}{\pi(x,y)}
 =\sum_{a,b\ge0}
 \frac{\left(\Delta E[(Z_1-\lambda_1)^a
                         (Z_2-\lambda_2)^b]\right)^2}
      {a!b!\lambda_1^a\lambda_2^b}.
\tag{N27}
\]

Its proof is the same, using the product kernel inner product

\[
\exp\left(
\frac{(z_1-\lambda_1)(w_1-\lambda_1)}{\lambda_1}
+\frac{(z_2-\lambda_2)(w_2-\lambda_2)}{\lambda_2}\right).
\]

**A product-Poisson density lower bound is not valid for arbitrary
correlated intensity coordinates merely by multivariate Jensen.**
The bound used below is proved specifically for the product-swap
construction, through its raw mixed-moment factorization.

For every fixed \(u>0\), the exponential tail satisfies, whenever
an integer \(r\ge2u\),

\[
\sum_{j\ge r}\frac{u^j}{j!}
 \le2\frac{u^r}{r!}
 \le2\left(\frac{eu}{r}\right)^r.
\tag{N28}
\]

Indeed consecutive terms have ratio at most \(u/(r+1)\le1/2\), and
\(r!\ge(r/e)^r\). All constants obtained from (N28) below are uniform
in \(k,n,m,\kappa\); their dependence on fixed model constants is harmless.

### 10. Paired lower bound: cancel the entire signal-only axis

For a fixed \(k\), suppress its subscript and take independent
\(U\sim U_k\), \(V\sim V_k\). In world zero, use intrinsic
\(\mu_*U\) and capture \(q_0V\). In world one, use intrinsic
\(\mu_*V\) and capture \(q_0U\). Both nuisance laws lie in \([0,1]\)
and have mean \(q_0>\gamma\), by (N20). Within each world the intrinsic
and capture variables are independent. The signal intensity is
\(\mu_*q_0UV\) in both worlds, hence its complete distribution is
exactly the same.

The two paired intensity vectors can be represented on the same
product probability space as

\[
(Z_1,Z_2)=(\mu_*q_0UV,\kappa q_0V),\qquad
(Z'_1,Z'_2)=(\mu_*q_0UV,\kappa q_0U).
\tag{N29}
\]

Their common means are
\(\lambda_1=\mu_*q_0\), \(\lambda_2=\kappa q_0>0\).
Write \(R_j^U=EU^j\), \(R_j^V=EV^j\). The difference between their
normalized raw mixed moments is

\[
R_a^U R_{a+b}^V-R_a^V R_{a+b}^U.
\tag{N30}
\]

It vanishes for every \(a\) when \(b=0\), and it vanishes for
\(a+b\lt k\) by (N21). Centering at \((1,1)\) is a finite binomial transform,
so the same two vanishing statements hold for centered normalized
moments.

The bounded support gives a particularly simple bound on every
remaining centered moment. Put \(r_0=2\delta+\delta^2\). Since
\(|UV-1|\le r_0\) and \(|U-1|,|V-1|\le\delta\),

\[
\left|\Delta E[(UV-1)^a(V-1)^b]\right|
 \le2r_0^a\delta^b,
\tag{N31}
\]

where in the second world the last factor is \((U-1)^b\).

Now justify the likelihood denominator. Both vectors obey

\[
Z_1+Z_2\le
M:=\mu_*q_0(1+\delta)^2+q_0(1+\delta).
\]

For either world and all integers \(x,y\ge0\),

\[
EZ_1^xZ_2^y
=\lambda_1^x\lambda_2^y R_x^{\rm one}R_{x+y}^{\rm other}
\ge\lambda_1^x\lambda_2^y.
\tag{N32}
\]

The inequality follows because a nonnegative mean-one variable has
integer moment at least one, including the zeroth moment. Thus

\[
Q(x,y)\ge e^{-M}\lambda_1^x\lambda_2^y/(x!y!)
=e^{\lambda_1+\lambda_2-M}\pi(x,y)
\ge e^{-M}\pi(x,y).
\tag{N33}
\]

Combining (N27), (N31), and (N33), only \(b\ge1,a+b\ge k\) contribute:

\[
\chi^2(P,Q)
\le4e^M\sum_{\substack{a,b\ge0\\b\ge1,\;a+b\ge k}}
\frac{(\lambda_1r_0^2)^a(\kappa q_0\delta^2)^b}{a!b!}.
\tag{N34}
\]

Set \(A=\mu_*q_0r_0^2\), \(B=q_0\delta^2\). Summing by total
degree \(t=a+b\) yields

\[
\begin{aligned}
\chi^2(P,Q)
&\le4e^M\sum_{t\ge k}\frac{(A+\kappa B)^t-A^t}{t!}\\
&\le4e^M\kappa B\sum_{t\ge k}
            \frac{t(A+B)^{t-1}}{t!}\\
&=4e^M\kappa B\sum_{r\ge k-1}\frac{(A+B)^r}{r!}.
\end{aligned}
\tag{N35}
\]

The second line is the mean-value inequality for \(x\mapsto x^t\),
using \(0<\kappa\le1\). It is exactly where the common-capture design
produces only a **single** factor of \(\kappa\), regardless of the
matched-moment order.

There are fixed \(A_0,B_0>0\) and an integer \(k_0\) such that,
for every \(k\ge k_0\) and every \(0<\kappa\le1\),

\[
\chi^2(P,Q)\le A_0\kappa(B_0/k)^{k-1}.
\tag{N36}
\]

This follows from (N28) with \(r=k-1\), enlarging fixed constants to
replace \(k-1\) by \(k\). The statement is uniform down to arbitrarily
small positive \(\kappa\); no inverse power of \(\kappa\) is hidden
in the constants or denominator bound.

KL is at most chi-square and adds across independent units, so

\[
D(P^{\otimes n}\Vert Q^{\otimes n})
 \le A_0 n\kappa(B_0/k)^{k-1}.
\tag{N37}
\]

Section 12 selects \(k=L(K(n\kappa,1)+1)\), with one sufficiently large
fixed integer \(L\), such that (N37) is at most \(1/8\). Pinsker then
gives total variation at most \(1/4\). Combining with (N24) and the
metric two-point argument in Section 12 proves (N15).

### 11. Independent-calibration lower bounds

#### 11.1. A signal-sample obstruction

Use \(H_{0,k},H_{1,k}\) as before, but fix the same deterministic capture
law \(G=\delta_{q_0}\) in both worlds. The calibration sample then has
exactly the same law in the two worlds and contributes zero divergence,
whatever \(m\) and \(\kappa\).

Signal intensities are \(\mu_*q_0U_k\) and \(\mu_*q_0V_k\). Their
moments below order \(k\) agree. Their centered normalized moments
differ by at most \(2\delta^j\). From (N25)--(N26),

\[
\chi^2(P_X,Q_X)
 \le C\sum_{j\ge k}\frac{(\mu_*q_0\delta^2)^j}{j!}
 \le A_1(B_1/k)^k,
\tag{N38}
\]

for all \(k\) above a fixed threshold. Thus the total experiment has
KL at most \(A_1n(B_1/k)^k\). Selecting a sufficiently large fixed
multiple of \(K(n,1)+1\) makes this KL at most \(1/8\), and gives

\[
\mathcal R_{\rm ind}\ge c_1/K(n,1).
\tag{N39}
\]

#### 11.2. A calibration-sample obstruction

Use the product-swap worlds from Section 10. The signal laws are
**exactly identical** for every sample size \(n\), so only calibration
counts distinguish the worlds. Their intensities are
\(\kappa q_0V_k\) and \(\kappa q_0U_k\). The common positive reference
mean is \(\lambda=\kappa q_0\). Their centered moments agree below
\(k\) and differ by at most \(2(\kappa q_0)^j\delta^j\).
Equation (N26) gives a denominator bound with constant uniform in
\(\kappa\), since the maximum intensity is at most \(q_0(1+\delta)\).
Consequently

\[
\begin{aligned}
\chi^2(P_Y,Q_Y)
&\le C\sum_{j\ge k}\frac{(\kappa q_0\delta^2)^j}{j!}\\
&\le A_2(B_2\kappa/k)^k.
\end{aligned}
\tag{N40}
\]

The threshold for \(k\) in the last step is fixed, because
\(\kappa\le1\). The total experiment has KL at most
\(A_2m(B_2\kappa/k)^k\). A fixed sufficiently large multiple of
\(K(m,\kappa)+1\) again makes it at most \(1/8\), giving

\[
\mathcal R_{\rm ind}\ge c_2/K(m,\kappa).
\tag{N41}
\]

The two submodels used in Sections 11.1 and 11.2 need not coincide.
Every minimax supremum includes both, so (N39)--(N41) imply (N16)
with \(c=\min(c_1,c_2)\).

### 12. One uniform resolution choice and the metric testing reduction

#### 12.1. Selecting the moment order

Let \(J=K(N,\alpha)\) and \(T=J+1\ge2\). By maximality in (N14),

\[
N\le\max(e,N)<(T/\alpha)^T.
\tag{N42}
\]

This holds also when \(J=1\), because then degree two fails the
resolution inequality. Choose \(k=LT\) for a fixed integer \(L\).
For any fixed \(A,B>0\),

\[
\begin{aligned}
A N(B\alpha/k)^k
&\lt A(T/\alpha)^T(B\alpha/(LT))^{LT}\\
&=A\left[(B/L)^L\alpha^{L-1}T^{1-L}\right]^T\\
&\le A\left[(B/L)^L\right]^T.
\end{aligned}
\tag{N43}
\]

Taking \(L\) sufficiently large makes the last quantity at most
\(1/8\), uniformly over \(N\ge0\), \(0<\alpha\le1\), and \(T\ge2\).
Increase \(L\) once more to ensure \(k\) exceeds every fixed threshold
used in the tail bounds. This proves the order choice for (N38) and
(N40), with \((N,\alpha)=(n,1)\) and \((m,\kappa)\).

For (N37), set \(N=n\kappa\), \(\alpha=1\). If \(L\ge\max(B,2)\),
then \(B/(LT)\le1\) and \(LT-1\ge(L-1)T\), whence

\[
\begin{aligned}
A N(B/k)^{k-1}
&\lt A T^T(B/(LT))^{LT-1}\\
&\le A\left[(B/L)^{L-1}T^{2-L}\right]^T\\
&\le A\left[(B/L)^{L-1}\right]^T.
\end{aligned}
\tag{N44}
\]

Again one sufficiently large fixed \(L\) makes this at most \(1/8\).
These selections are valid without assuming \(N\to\infty\), without
assuming \(\kappa\) bounded below, and without treating a real-valued
resolution as an integer.

#### 12.2. Wasserstein loss, not squared loss

Suppose two target laws have Wasserstein distance \(d\), and their
observation laws are \(P_0,P_1\). Given any distribution estimator,
test by choosing the closer of the two targets, with any fixed tie
rule. On a classification error, triangle inequality forces loss
at least \(d/2\). Therefore

\[
\max_{j=0,1}E_jW_1(\widehat H,H_j)
\ge\frac d4\left(1-\operatorname{TV}(P_0,P_1)\right).
\tag{N45}
\]

Independent randomization cannot increase total variation between
the two experiments, so this also covers randomized estimators.
With KL at most \(1/8\), total variation is at most \(1/4\). Since
\(d=2\mu_*\delta/k\), (N45) gives at least
\(3\mu_*\delta/(8k)\). For \(k=L(J+1)\) and \(J\ge1\), this is at
least \(3\mu_*\delta/(16LJ)\), as required.

#### 12.3. Small resource and zero counts

When \(n\kappa\) is bounded, \(K(n\kappa,1)\) is bounded and the
paired construction uses a fixed finite order. It gives a positive
constant risk lower bound. When \(n=0\), both paired observation laws
are the identical empty experiment and (N45) applies directly.

When \(m=0\), the swapped independent experiment has identical signal
laws for any \(n\), and no calibration observations. Its risk is
bounded below by a fixed positive constant. When \(n=0\), the fixed
capture submodel makes every available calibration observation
independent of the intrinsic alternative. Thus (N16) also covers both
zero-count boundaries.

For arbitrarily tiny positive \(\kappa\), the paired and independent
reference means remain positive, so the identities (N25) and (N27)
are valid. All inverse reference-mean factors cancel against matching
powers in the centered intensity moments before a bound is taken.
No denominator constant deteriorates as \(\kappa\downarrow0\).
At the excluded exact value \(\kappa=0\), the swapped worlds are
identical even with calibration labels, giving the expected constant
nonidentifiability lower bound separately.

### 13. Resolution is uniformly equivalent to the logarithmic rate

Let

\[
\mathcal L=\log\max(e,N)\ge1,
\qquad a=\log(1/\alpha)\ge0,
\qquad D=a+\log(e+\mathcal L).
\]

**Lemma N-Resolution.** There are absolute constants such that

\[
K(N,\alpha)\asymp
 \max\left\{1,\frac{\mathcal L}{D}\right\}.
\tag{N46}
\]

*Lower bound.* Put \(x=\mathcal L/(2D)\). If \(x\ge2\), let
\(j=\lfloor x\rfloor\). Then \(j\ge x/2\), and

\[
j(\log j+a)\le x(\log x+a)
\le x\{\log(e+\mathcal L)+a\}
=\mathcal L/2\le\mathcal L.
\]

Here \(x\le\mathcal L\), so the second inequality is valid.
Thus \(j\) is feasible in (N14), giving \(K\ge\mathcal L/(4D)\).
If \(x<2\), the same bound follows from \(K\ge1\), since
\(\mathcal L/D<4\). Along with \(K\ge1\), this gives

\[
K\ge\tfrac14\max\{1,\mathcal L/D\}.
\]

*Upper bound.* If \(K=1\), it is immediate. If \(K\ge2\), feasibility
gives, with \(h=\mathcal L/K\),

\[
h\ge\log K+a\ge\log2.
\]

Because \(e+Kh\le K(e+h)\),

\[
D=a+\log(e+Kh)
\le a+\log K+\log(e+h)
\le h+\log(e+h)
\le3h.
\]

The last inequality holds for all \(h\ge\log2\): the function
\(2h-\log(e+h)\) is positive at \(\log2\) and strictly increasing.
Thus \(K\le3\mathcal L/D\), proving (N46).

It follows immediately that

\[
\frac1{K(N,\alpha)}\asymp
 \min\left\{1,\frac{a+\log(e+\mathcal L)}{\mathcal L}\right\}.
\tag{N47}
\]

To compare with the smooth logarithms in (N17)--(N18), set

\[
\ell=\log(e+N),\qquad \beta=\log\log(e^e+N),
\qquad c_0=1+\log2.
\]

For all \(N\ge0\),

\[
\mathcal L\le\ell\le c_0\mathcal L.
\tag{N48}
\]

Also \(N\le e^{\mathcal L}\) implies

\[
\max(e,\mathcal L)
\le\log(e^e+N)
\le\max(e,\mathcal L)+\log2
\le e+\mathcal L.
\]

Since \(\beta\ge1\) and \(e+\mathcal L\le2\max(e,\mathcal L)\),

\[
\beta\le\log(e+\mathcal L)\le c_0\beta.
\tag{N49}
\]

Combining (N48)--(N49),

\[
\frac{a+\beta}{\ell}
\le\frac{a+\log(e+\mathcal L)}{\mathcal L}
\le c_0^2\frac{a+\beta}{\ell}.
\tag{N50}
\]

Taking minima with one preserves comparison by fixed constants.
Equations (N47)--(N50) prove (N19), including all small-sample and
tiny-\(\kappa\) regimes. Finally, for \(u,v\in[0,1]\),

\[
\max(u,v)\le\min(1,u+v)\le2\max(u,v),
\]

which gives the stated summed form of the independent rate.

### 14. Scope boundaries and growing-order constants

The lower bounds allow fully unknown nonparametric intrinsic laws,
not just a finite-dimensional parameter or a preset moment order.
They do not require smooth densities, atoms separated uniformly in
sample size, or a parametric capture law. The supports in the proof
become finer as the resolution increases, as is permitted in a
minimax supremum.

The assumptions \(\gamma<1\) and \(\mu_0\lt R\) must remain strict.
At \(\gamma=1\), capture is identically one and the calibration
obstruction disappears; at \(\mu_0=R\), the intrinsic class consists
only of the point mass at \(R\). The constants may deteriorate as
these excluded boundaries are approached.

The matching upper bound above used that
nonnegative intrinsic moments obey

\[
\mu_0\le F_j/F_{j-1}\le R\qquad(j\ge1).
\]

The upper inequality is pointwise bounded support; the lower follows
from log-convexity of moments, hence nondecreasing adjacent ratios,
starting with \(F_1\ge\mu_0\). A paired ratio estimator can therefore
be projected to the same interval \([\mu_0,R]\) at every order.
Using much wider order-dependent intervals and then multiplying
ratios would introduce unnecessary \(\exp(O(k^2))\) constants and
would not suffice to prove the logarithmic upper rate.

No empirical numerical pattern is used to establish these inequalities.

# Appendix D. Retained deterministic-capture theory

The following complete mathematical development supplies the inherited results used above. Its section and equation numbering are retained locally. Its deterministic-capture scope restrictions apply to this appendix; the extensions in Parts I–IV state their own experiments.

### Abstract

Stationary transcript counts in the two-state telegraph model can approach a Poisson law while retaining structurally identifiable kinetic parameters. We determine the sample resources needed to recover those parameters in the fast-switching regime. Cells are independent, their capture probabilities are known and may differ arbitrarily, the intrinsic mean and promoter duty cycle range over fixed positive interior intervals, and the total switching rate belongs to a known scale band $[S,2S]$. Write $Q_j=\sum_i q_i^j$ for the capture design. The separate minimax squared risks for the duty cycle and normalized switching rate are each comparable to $\min\{1,S^4/Q_3\}$. When the duty cycle is known, the switching risk is instead comparable to $\min\{1,S^2/Q_2\}$. Testing the composite Poisson null against the telegraph family has consistency threshold $Q_2/S^2$. Consequently, a broad regime permits detection of non-Poisson transcriptional fluctuations but prevents uniform recovery of its kinetics. The bounds include zero captures and arbitrarily sparse heterogeneous designs. A constrained three-moment estimator attains the recovery rate; the lower bound applies to every measurable randomized estimator and uses exact matching of the first two intensity moments. We also give a fixed-capture efficient Fisher constant, an attaining moment-estimator limit, and exact extrema of the controlling capture budgets. These are ideal-model information limits, not empirical validation of a particular sequencing protocol.

### 1. Question, contribution and existing work

A common transcription model has an inactive and an active promoter state. Transcription occurs only in the active state; transcripts decay independently. The two switching rates and the active transcription rate determine a stationary count distribution. Recovering dynamics from a population snapshot is an inverse problem: a very accurately measured mean, or even clear evidence of overdispersion, need not determine all the kinetic parameters accurately.

Gu et al. [1] study practical identifiability using a chemical-master-equation reference library and profile likelihood. Their numerical analysis includes cell number and capture efficiency. Fox and Munsky [2] develop finite-state-projection Fisher information, including fast-switching examples and experimental design. The Poisson limit and the qualitative loss of kinetic information are therefore established background. Gorin, Vastola and Pachter [3] explain the measurement and generating-function framework. Tang et al. [4] already accommodate capture efficiency in kinetic inference, including cell-specific capture probabilities. We do not claim the observation model or the generic advantage of better capture as new.

Exact telegraph moments and moment inversion are also background. In particular, Grima and Esmenjaud [5] give a three-factorial-moment inverse and study bias from extrinsic variation. Jiao et al. [6] investigate effective telegraph fits to more complex mechanisms. Wang et al. [7] already prove an analytic fast-switching distributional convergence result in their Theorem 1, in addition to aeBIC model selection and qualitative Hessian degeneration. That distribution-approximation theorem is distinct from the uniform all-estimator kinetic risk bounds proved here. Generating-function inference is developed in [8], and distorted Fisher information and experiment design appear in [9]. Chen et al. [10] explicitly restate moment inversion and develop moment-reduced maximum likelihood with numerical comparisons. These comparisons motivate a narrower quantitative question: **which resources are necessary and sufficient, uniformly over all estimators, when switching becomes fast and capture may become sparse?** The exact minimax question below is our formulation of this gap; it is not a named conjecture quoted from those papers.

The contribution is the matching $Q_3/S^4$ and $Q_2/S^2$ information laws, with constructive upper bounds and all-estimator lower bounds. The exact equal-mean/equal-variance path identifies the difficult nuisance direction. A Poisson orthogonal expansion controls the entire likelihood difference, rather than only a finite moment truncation. A local Fisher calculation provides a sharp constant but is not used as a substitute for the uniform minimax lower bounds. Experimental allocation consequences follow from the proved budgets and elementary convexity.

#### 1.1. Scope and interpretation

All cells in the model have the same kinetics and are independent stationary samples. Captures are fixed, known numbers; conditional capture is independent Bernoulli thinning. There is no extrinsic cell-to-cell variation, unknown capture, cell dependence, unmodelled zero inflation, time-series observation or adaptive capture choice. These restrictions are substantive. The parameter $s$ is measured in units of a **known transcript degradation rate**. Absolute time scales cannot be recovered from a stationary law without such calibration.

The scale band $[S,2S]$ and the compact parameter ranges are known to the estimator in the minimax statements. This is a uniform analysis on a fast-switching band, not an adaptation theorem over an unbounded unknown scale. Constants in rate comparisons are not universal experimental sample-size prescriptions. Structural identifiability at every finite $s$ is compatible with poor finite-sample minimax recovery as $s$ increases.

### 2. Model, risks and main results

Fix constants

$$
0<\mu_-<\mu_+<\infty,\qquad 0\lt p_-\lt p_+<1.
\tag{2.1}
$$

For $S\ge1$ let

$$
\Theta_S=[\mu_-,\mu_+]\times[p_-,p_+]\times[S,2S].
\tag{2.2}
$$

Write $\theta=(\mu,p,s)$ and $r=\mu/p$. The intrinsic mean is $\mu$ and the fraction of promoter time spent active is $p$. For a deterministic design $q=(q_1,\ldots,q_n)\in[0,1]^n$, $n\ge1$, the observations are independent and satisfy

$$
B_i\sim\operatorname{Beta}(sp,s(1-p)),\qquad
X_i\mid B_i\sim\operatorname{Pois}(q_i rB_i).
\tag{2.3}
$$

Different cells use independent $B_i$. A cell with $q_i=0$ produces $X_i=0$ surely. Define

$$
Q_j=\sum_{i=1}^n q_i^j,\qquad j=1,2,3,
\quad Q_1\ge Q_2\ge Q_3.
\tag{2.4}
$$

Let $\mathbb P_\theta^q$ denote the joint law. Estimators may be arbitrary measurable functions of the counts, the known design and an independent random seed. Define the separate risks

$$
R_p(S,q)=\inf_{\widehat p}\sup_{\theta\in\Theta_S}
\mathbb E_\theta^q(\widehat p-p)^2,
\quad
R_s(S,q)=\inf_{\widehat t}\sup_{\theta\in\Theta_S}
\mathbb E_\theta^q(\widehat t-s/S)^2.
\tag{2.5}
$$

For fixed known $p\in[p_-,p_+]$, let $R_s^{\mathrm{known}\ p}$ be the latter risk with the supremum restricted to $\mu\in[\mu_-,\mu_+]$ and $s\in[S,2S]$. The mean remains unknown. In expressions of the form $\min(1,a/Q_j)$, the value is defined to be $1$ if $Q_j=0$.

**Theorem 2.1 (uniform recovery frontiers).** There are $0\lt c\lt C<\infty$ and $S_0\ge1$, depending only on (2.1), such that for every $S\ge S_0$, every $n\ge1$ and every known design $q\in[0,1]^n$,

$$
c\min\{1,S^4/Q_3\}\le R_p(S,q)\le C\min\{1,S^4/Q_3\},
\tag{2.6}
$$

$$
c\min\{1,S^4/Q_3\}\le R_s(S,q)\le C\min\{1,S^4/Q_3\}.
\tag{2.7}
$$

The same upper-bound construction attains both rates simultaneously. Uniformly over the fixed known $p\in[p_-,p_+]$,

$$
c\min\{1,S^2/Q_2\}\le R_s^{\mathrm{known}\ p}(S,q)
\le C\min\{1,S^2/Q_2\}.
\tag{2.8}
$$

For testing, the composite null consists of independent $\operatorname{Pois}(q_i\mu)$ observations with $\mu\in[\mu_-,\mu_+]$. The alternative is (2.3) over $\Theta_S$. For randomized tests $0\le\phi\le1$, put

$$
T(S,q)=\inf_\phi\left\{
\sup_{\mu\in[\mu_-,\mu_+]}\mathbb E_{0,\mu}^q\phi+
\sup_{\theta\in\Theta_S}\mathbb E_\theta^q(1-\phi)\right\}.
\tag{2.9}
$$

**Theorem 2.2 (testing frontier).** With constants depending only on (2.1),

$$
\max\{0,1-C\sqrt{Q_2}/S,\tfrac12e^{-CQ_2/S^2}\}\le T(S,q)
\le\min\{1,CS^2/Q_2\}.
\tag{2.10}
$$

Thus along arbitrary designs and scales, $Q_2/S^2\to0$ implies $T\to1$, and $T\to0$ holds if and only if $Q_2/S^2\to\infty$. The exponential lower bound excludes consistent testing on any subsequence with bounded resource ratio. This is a consistency threshold, not an exact formula for testing error in the intermediate regime.

For homogeneous capture $q_i=q>0$, the recovery scales are $nq^3/S^4$ and $nq^2/S^2$. In particular, whenever

$$
S^2/q^2\ll n\ll S^4/q^3,
\tag{2.11}
$$

testing is consistent but both unknown-kinetics risks remain bounded away from zero. The interval is nonempty asymptotically as $S\to\infty$. For example, fixed positive $q$ and $n=\lceil S^3\rceil$ satisfy (2.11).

**Theorem 2.3 (capture-budget extrema).** For fixed $n\ge1$, $B\in[0,n]$ and $q_i\in[0,1]$ with $\sum_iq_i=B$, for each $j=2,3$,

$$
\frac{B^j}{n^{j-1}}\le Q_j\le
\lfloor B\rfloor+(B-\lfloor B\rfloor)^j.
\tag{2.12}
$$

The lower bound is attained by equal capture; the upper bound by unit captures, at most one fractional capture and otherwise zero captures. These are exact budget extrema. Their implications for (2.6)–(2.10) concern the controlling rates, not an exact finite-sample risk optimum or a laboratory monetary-cost model.

### 3. Exact algebra and a stable estimator

#### 3.1. Telegraph representation and factorial moments

The mixture representation in (2.3) is classical [3,5]. For completeness, it can be checked directly. In degradation-time units let the promoter switch from off to on at rate $a=sp$ and back at rate $b=s(1-p)$. Conditional on the stationary promoter history $E_t\in\{0,1\}$, the surviving immigration events form a Poisson variable with random intensity

$$
\Lambda=r\int_0^\infty e^{-u}E_{-u}\,du.
\tag{3.1}
$$

This follows by independent survival thinning of the transcription Poisson process. The normalized intensity $Y=\Lambda/r$ follows drift $-Y$ while off and $1-Y$ while on. If $f$ is the beta density with parameters $(a,b)$, the joint stationary densities $f_0(y)=(1-y)f(y)$ and $f_1(y)=yf(y)$ satisfy both stationary transport-switching equations: the first is

$$
\frac{d}{dy}\{y(1-y)f(y)\}-a(1-y)f(y)+byf(y)=0.
\tag{3.2}
$$

Indeed the derivative equals $[a-(a+b)y]f(y)$, and the second equation is its negative. The boundary flux $y(1-y)f(y)$ vanishes at both ends because $a,b>0$. The two-state chain has a unique stationary law; the intensity dynamics contracts exponentially when driven by the same promoter history. Consequently this stationary joint law is unique and its intensity marginal is beta. Conditional thinning with probability $q$ changes $\operatorname{Pois}(\Lambda)$ into $\operatorname{Pois}(q\Lambda)$, as follows immediately from the Poisson probability generating function.

Use $(x)_j=x(x-1)\cdots(x-j+1)$ for a falling factorial, $(x)_0=1$, and $z^{\overline j}=z(z+1)\cdots(z+j-1)$ for a rising factorial. Write

$$
F_j=\mathbb E\Lambda^j
=r^j\frac{(sp)^{\overline j}}{s^{\overline j}}.
\tag{3.3}
$$

The beta integral gives the ratio in (3.3), and conditioning the Poisson variable gives $\mathbb E(X_i)_j=q_i^jF_j$. In particular, $F_1=\mu$. Let

$$
A=\frac{1-p}{p},\qquad
v=F_2-\mu^2,\quad
w=F_3-3\mu F_2+2\mu^3,
\quad c=\frac v{\mu^2},\quad d=\frac w{2\mu v}.
\tag{3.4}
$$

**Lemma 3.1 (exact moments and inverse).** Throughout $\Theta_S$,

$$
c=\frac A{s+1},\qquad
d=\frac{A-1}{s+2},\qquad
c-d=\frac{A+s+1}{(s+1)(s+2)}>0,
\tag{3.5}
$$

and the first three factorial moments determine the parameters by

$$
s=\frac{1+2d-c}{c-d},\qquad
p=\frac{c-d}{2c-d+cd},\qquad r=\frac\mu p.
\tag{3.6}
$$

**Proof.** Formula (3.3) gives $v=\mu^2A/(s+1)$ and $w=2\mu^3A(A-1)/[(s+1)(s+2)]$. These are the first two identities in (3.5); subtraction gives the third. The equations $A=c(s+1)$ and $A-1=d(s+2)$ give the expression for $s$. Substitution into $p=1/(A+1)$ gives the expression for $p$. All denominators used in the derivation are positive, except that $d$ and $w$ themselves may be negative or zero. In particular, $p=1/2$ causes no singularity. $\square$

The formulas are reproduced here to fix conventions and obtain uniform stability; their existence is not a novelty claim [5].

**Lemma 3.2 (uniform inverse stability).** Let $F(\theta)=(F_1,F_2,F_3)$. For sufficiently large $S$, all $\theta,\theta'\in\Theta_S$ satisfy

$$
|\mu-\mu'|+|p-p'|+|s-s'|/S
\le CS^2\|F(\theta)-F(\theta')\|_2.
\tag{3.7}
$$

If the two points have the same $p$, then

$$
|\mu-\mu'|+|s-s'|/S
\le CS\|(F_1,F_2)(\theta)-(F_1,F_2)(\theta')\|_2.
\tag{3.8}
$$

**Proof.** Uniformly on the parameter box, $c$ and $z=c-d$ lie between positive constant multiples of $S^{-1}$, $|d|\le C/S$, and $\mu$ is bounded above and below. Put $\Delta=\|F(\theta)-F(\theta')\|_2$. The polynomial definition of $w$, the bounded moments and the lower bound on $\mu$ give $|\mu-\mu'|+|c-c'|+|w-w'|\le C\Delta$. Applying the difference-of-ratios identity to $d=w/(2\mu^3c)$ and using $|w|\le C/S^2$ gives $|d-d'|\le CS\Delta$.

To compare the rational inverse globally, use variables $(c,z)$. In these variables the denominator of $p$ is $c(1+c)+z(1-c)$, and $s/S=(1+c-2z)/(Sz)$. For large $S$ we have $c\le1/2$. The line segment joining any two admissible $(c,z)$ remains in a rectangle with $c,z$ between positive constant multiples of $S^{-1}$. The displayed denominators are bounded below there by constant multiples of $S^{-1}$. Direct differentiation shows that both inverse functions have gradient bounded by $CS$ on this rectangle. The mean-value inequality and $|z-z'|\le|c-c'|+|d-d'|$ prove (3.7). If $p$ is fixed, $A$ is fixed and $s=A/c-1$, so $|s-s'|/S=A|c-c'|/(Scc')\le CS\Delta$. This proves (3.8). $\square$

#### 3.2. Heterogeneous moment estimation

When $Q_j>0$ define

$$
\widehat F_j=\frac{\sum_i(X_i)_j}{Q_j}.
\tag{3.9}
$$

**Lemma 3.3 (design-uniform moment variance).** For fixed $j=1,2,3$, the estimator (3.9) is unbiased and satisfies $\operatorname{Var}(\widehat F_j)\le C/Q_j$, uniformly over the designs and $\Theta_S$.

**Proof.** Intensities satisfy $0\le\Lambda\le R:=\mu_+/p_-$. The falling-factorial identity

$$
(x)_j^2=\sum_{\ell=0}^{j}\binom j\ell^2\ell!(x)_{2j-\ell}
\tag{3.10}
$$

follows by counting pairs of ordered selections according to their overlap, and is also a polynomial identity. Thus

$$
\mathbb E(X_i)_j^2
=\sum_{\ell=0}^{j}\binom j\ell^2\ell!q_i^{2j-\ell}F_{2j-\ell}
\le Cq_i^j,
\tag{3.11}
$$

because $q_i\le1$ and $F_k\le R^k$. Independence, followed by division by $Q_j^2$, proves the variance bound. $\square$

Choose a minimizer $\widehat\theta\in\Theta_S$ of $\|F(\theta)-\widehat F\|_2$, with deterministic lexicographic tie breaking. Existence follows from continuity and compactness. The sample space $\mathbb N^n$ is countable, so this chosen estimator is measurable; no continuous selection assumption is required. It satisfies

$$
\|F(\widehat\theta)-F(\theta)\|_2\le2\|\widehat F-F(\theta)\|_2.
\tag{3.12}
$$

Lemmas 3.2–3.3 give expected squared error at most $CS^4/Q_3$ for each target. Since $\widehat p,p$ stay in a fixed interval and $\widehat s/S,s/S\in[1,2]$, the same estimator has bounded loss. These two bounds yield the upper halves of (2.6) and (2.7). If $Q_3=0$, all observations are zero and a fixed point in $\Theta_S$ gives the bounded upper estimate. For known $p$, minimize the two-moment discrepancy on its fixed-$p$ box and use (3.8); this proves the upper half of (2.8), including $Q_2=0$.

The minimization defines a finite-dimensional attainable statistical procedure. It is not a claim of a polynomial-time exact real-arithmetic implementation. There is also a finite-grid construction with the same rate. In coordinates $(\mu,p,s/S)$, the first three moment functions have uniformly bounded first derivatives for $S\ge1$, directly from (3.3) with $j\le3$. Use a rectangular grid containing the box endpoints and with spacing at most $h=\min(1,Q_3^{-1/2})$. A grid point within $Ch$ of the truth has moment error at most $Ch$. Minimizing discrepancy over that finite grid replaces the right side of (3.12) by $2\|\widehat F-F(\theta)\|_2+Ch$. Equations (3.7) and (3.11) still give the stated rate, including the bounded-loss regime. For known $p$, a two-dimensional grid with $h=\min(1,Q_2^{-1/2})$ and (3.8) does the same. All grid computations use the elementary first three moment functions; no integration oracle is needed.

### 4. A likelihood bound from matched intensity moments

This section supplies a complete infinite-series estimate needed for the lower bounds. The argument is a Poisson orthogonal-polynomial method; the method itself is standard in mixture inference. We prove the particular estimates used here.

Let $\Pi_\lambda$ be the Poisson law with positive mean $\lambda$. Define Charlier polynomials by

$$
e^{-\lambda t}(1+t)^x=\sum_{j=0}^\infty C_j(x;\lambda)\frac{t^j}{j!}.
\tag{4.1}
$$

For integer $x\ge0$ the left side is entire in $t$. Taking expectation of two generating functions gives

$$
\mathbb E_{\Pi_\lambda}C_jC_k=\mathbf1_{j=k}j!\lambda^j.
\tag{4.2}
$$

**Lemma 4.1 (Poisson mixture distance identity).** Suppose $U,V$ are nonnegative bounded random intensities with common mean $\lambda>0$, and $P_U,P_V$ are their Poisson mixtures. If $M_j(U)=\mathbb E(U-\lambda)^j$, then

$$
\sum_{x=0}^\infty\frac{(P_U(x)-P_V(x))^2}{\Pi_\lambda(x)}
=\sum_{j=0}^\infty\frac{(M_j(U)-M_j(V))^2}{j!\lambda^j}.
\tag{4.3}
$$

Both series converge. Moreover, if both intensities lie in $[0,L]$, then

$$
P_V(x)\ge e^{\lambda-L}\Pi_\lambda(x)
\quad\hbox{for every }x\ge0.
\tag{4.4}
$$

**Proof.** The likelihood of a fixed intensity $u$ against $\Pi_\lambda$ is $h_u(x)=e^{\lambda-u}(u/\lambda)^x$, with the usual $0^0=1$ convention. Direct summation gives

$$
\mathbb E_{\Pi_\lambda}h_u h_v
=\exp\{(u-\lambda)(v-\lambda)/\lambda\}.
\tag{4.5}
$$

Apply this identity to the signed difference of the two mixing laws. Bounded supports make the exponential series absolutely uniformly convergent in $(u,v)$ and make all the integrals finite. Termwise integration yields the sum of squares in (4.3), proving convergence as well as equality. Equivalently, (4.1)–(4.2) give the convergent $L^2(\Pi_\lambda)$ expansion with coefficient $M_j(U)/(j!\lambda^j)$.

For (4.4), $P_V(x)\ge e^{-L}\mathbb EV^x/x!\ge e^{-L}\lambda^x/x!$, where the second inequality is Jensen for integer $x\ge1$; for $x=0$ it is immediate. Dividing by $\Pi_\lambda(x)$ proves the claim. $\square$

**Lemma 4.2 (moment-order information bound).** Consider two intrinsic mixing laws in $[0,R]$ with the same mean $\mu\in[\mu_-,\mu_+]$. Suppose their centered moments agree for $j\lt k$ and for every $j\ge k$ obey

$$
|\Delta M_j|\le D(1+j)^aK^j\varepsilon|h|,
\tag{4.6}
$$

where $k\ge2$ and $D,a,K$ are fixed. After capture $q\in(0,1]$ the two Poisson mixture laws obey

$$
\chi^2(P_q,P'_q)\le Cq^k\varepsilon^2h^2,
\qquad D_{\rm KL}(P_q\Vert P'_q)\le Cq^k\varepsilon^2h^2.
\tag{4.7}
$$

For $q=0$ both divergences are zero. Independent observations with captures $q_i$ therefore have total KL at most $C Q_k\varepsilon^2h^2$.

**Proof.** Capture changes each centered moment by a factor $q^j$ and the Poisson reference mean to $q\mu$. Lemma 4.1 and (4.4), with $L=qR$, bound chi-square by

$$
e^R\sum_{j\ge k}\frac{q^j(\Delta M_j)^2}{j!\mu^j}
\le Cq^k\varepsilon^2h^2
\sum_{j\ge k}\frac{(1+j)^{2a}(K^2/\mu_-)^j}{j!}.
\tag{4.8}
$$

The final series is finite by the ratio test. The inequality $\log z\le z-1$ gives KL at most chi-square. Independence gives additivity of KL, and summing $q_i^k$ completes the proof. $\square$

No finite truncation of (4.8) is used in an information lower bound.

### 5. Uniform minimax lower bounds

#### 5.1. The difficult direction with unknown duty cycle

Fix an interior mean $\mu_*$ and an interior duty cycle $p_*$. Put $s_*=3S/2$, $A(p)=(1-p)/p$ and

$$
c_* =\frac{A(p_*)}{s_*+1},\qquad
s(p)=\frac{A(p)}{c_*}-1.
\tag{5.1}
$$

There are $\delta_0>0$ and $S_0$ depending only on (2.1) such that for $|p-p_*|\le\delta_0$ and $S\ge S_0$, $(\mu_*,p,s(p))\in\Theta_S$. Indeed $A$ is smooth with derivative $-p^{-2}$ bounded above and away from zero in absolute value on a small interior interval, $c_*\asymp S^{-1}$, and the base rate $3S/2$ has a fixed proportional margin to both band boundaries. Shrinking $\delta_0$ establishes the claim. The same derivative calculation gives

$$
c|p-p'|\le|s(p)-s(p')|/S\le C|p-p'|.
\tag{5.2}
$$

The path holds the mean and intrinsic variance exactly fixed, since $v=\mu_*^2 c_*$. It changes both kinetic targets by a constant multiple of its parameter increment.

**Lemma 5.1 (entire likelihood control along the matched path).** For two points on (5.1), with $h=p-p'$, a cell of capture $q$ satisfies

$$
\chi^2(P_{p,q},P_{p',q})\le Cq^3h^2/S^4.
\tag{5.3}
$$

**Proof.** Set $Z=\Lambda/\mu_*=B/p$ and let $R_j(p)=\mathbb EZ^j$. From (3.3), for $j\ge1$,

$$
R_j(p)=\prod_{\ell=1}^{j-1}
\left(1+\frac{\ell c_* A(p)}{A(p)+(\ell-1)c_*}\right).
\tag{5.4}
$$

Every factor is at least one and $R_j(p)\le p_-^{-j}$. Its derivative factor is

$$
\frac{\ell(\ell-1)c_*^2 A'(p)}{[A(p)+(\ell-1)c_*]^2},
\tag{5.5}
$$

whose absolute value is at most $C\ell^2/S^2$, uniformly for all $\ell\ge1$. The product rule, using each factor at least one, yields $|R'_j(p)|\le Cj^3p_-^{-j}/S^2$. For $j=1,2$ the derivative is exactly zero: $R_1=1$, $R_2=1+c_*$. Centering is a finite binomial transform. Thus the centered intensity moments agree through order two and obey

$$
|\Delta M_j|\le C|h|S^{-2}(1+j)^3
\bigl[\mu_+(1+p_-^{-1})\bigr]^j,
\qquad j\ge3.
\tag{5.6}
$$

Lemma 4.2 with $k=3$ and $\varepsilon=S^{-2}$ proves (5.3). $\square$

Choose two points of this path at distance

$$
|h|=\eta\min\{1,S^2/\sqrt{Q_3}\},
\tag{5.7}
$$

where $\eta>0$ is sufficiently small and at most $\delta_0$. If $Q_3=0$, use $|h|=\eta$. Equations (5.3) and KL additivity make the product KL at most $1/8$ after choosing $\eta$. Pinsker's inequality bounds total variation by $1/4$.

For clarity, the elementary two-point risk reduction is the following. If scalar targets at two parameter points differ by $d$, turn an arbitrary estimator into a test by choosing the closer target value. An error implies squared loss at least $d^2/4$. Taking the average of the two risks gives

$$
\sup_{j=0,1}\mathbb E_j(\widehat a-a_j)^2
\ge\frac{d^2}{8}(1-\operatorname{TV}(P_0,P_1)).
\tag{5.8}
$$

The same argument holds after adding independent randomization: its law is identical at both points, so it cannot increase their total variation. Apply (5.8) first to $p$ and then separately to $s/S$, using (5.2). This proves both lower bounds (2.6) and (2.7), including saturation and the all-zero design.

#### 5.2. Known duty cycle

Fix any $p\in[p_-,p_+]$ and the interior mean $\mu_*$. Use $s=3S/2+hS$ for $|h|$ in a fixed small interval. The corresponding raw normalized moments are

$$
R_j(s)=\prod_{\ell=1}^{j-1}\left(1+\frac{\ell A}{s+\ell}\right).
\tag{5.9}
$$

The derivative of an individual factor with respect to $h$ has absolute value $\ell AS/(s+\ell)^2\le C\ell/S$. As in Lemma 5.1, the centered moment differences therefore vanish through order one and, for $j\ge2$, are at most $C|h|S^{-1}(1+j)^2K^j$. Lemma 4.2 gives per-cell chi-square at most $Cq^2h^2/S^2$ uniformly over the fixed known $p$. Choose $|h|=\eta\min(1,S/\sqrt{Q_2})$, with the zero-budget convention, and apply (5.8) to $s/S$. This proves the lower half of (2.8) and completes Theorem 2.1.

### 6. Detection with an unknown mean

We prove Theorem 2.2. Uniformly under either null or alternative,

$$
\mathbb EX_i=q_i\mu,\qquad \operatorname{Var}(X_i)\le Cq_i.
\tag{6.1}
$$

When $Q_2\ge2$, also $Q_1\ge2$ and

$$
D=Q_1^2-Q_2\ge Q_1^2-Q_1\ge Q_1^2/2>0.
\tag{6.2}
$$

Define

$$
U=\frac{\sum_{i\ne j}X_iX_j}{D},\qquad
H=\frac{\sum_i(X_i)_2}{Q_2}-U.
\tag{6.3}
$$

The pair sum is ordered. Independence gives $\mathbb EU=\mu^2$, so $\mathbb EH=0$ under the null and $\mathbb EH=v$ under the alternative.

**Lemma 6.1 (unknown-mean variance control).** For $Q_2\ge2$, $\operatorname{Var}(H)\le C/Q_2$ uniformly under both hypotheses.

**Proof.** Set $Z_i=X_i-q_i\mu$. The centered numerator of $U$ is

$$
2\mu\sum_i(Q_1-q_i)Z_i+\sum_{i\ne j}Z_iZ_j.
\tag{6.4}
$$

The two terms are uncorrelated: every mixed expectation contains a factor with zero mean. By (6.1), the first has variance at most $CQ_1^3$. Independence gives variance $2\sum_{i\ne j}\mathbb EZ_i^2\mathbb EZ_j^2\le CQ_1^2$ for the second. Divide by $D^2$ and use (6.2) to obtain $\operatorname{Var}(U)\le C/Q_1$. Lemma 3.3 applies to the other term in $H$, including the null where the mixing intensity is constant. The inequality $\operatorname{Var}(Y-Z)\le2\operatorname{Var}(Y)+2\operatorname{Var}(Z)$ finishes the proof. $\square$

Let $A_{\min}=(1-p_+)/p_+$ and $a_0=\mu_-^2A_{\min}/3>0$. On the alternative, $v=\mu^2A/(s+1)\ge a_0/S$ for $S\ge1$. The test $\phi=\mathbf1\{H>a_0/(2S)\}$ and Chebyshev's inequality give the upper bound $CS^2/Q_2$ for the sum of the two uniform errors. If $Q_2<2$, use a constant test, whose risk is one; increasing $C$ covers this case. Choosing the better of this test and the constant test proves the upper half of (2.10).

For the lower half, take a fixed admissible $\mu,p$ and $s=3S/2$ and compare to the Poisson null with the same $\mu$. The alternative intensity is bounded by $R$ and has variance $v\le C/S$. If $M_j$ are its centered moments, then for $j\ge2$,

$$
|M_j|\le (R+\mu_+)^{j-2}\mathbb E(\Lambda-\mu)^2\le CK^j/S.
\tag{6.5}
$$

The null mixing intensity has all positive-order centered moments zero. Lemma 4.1, or Lemma 4.2 with $k=2$, gives $D_{\rm KL}(P_{\theta,q}\Vert\Pi_{q\mu})\le Cq^2/S^2$ for each positive capture. The product KL is at most $CQ_2/S^2$. For every test the sum of errors on this pair is at least one minus total variation; Pinsker proves the square-root lower bound. For completeness, let $\mathcal A=\sum_x\sqrt{P(x)Q(x)}$ be the affinity of the two product laws. Jensen gives $\mathcal A\ge\exp[-D_{\rm KL}(P\Vert Q)/2]$, and Cauchy–Schwarz gives $\operatorname{TV}(P,Q)\le\sqrt{1-\mathcal A^2}$. Consequently $1-\operatorname{TV}\ge\mathcal A^2/2\ge\tfrac12\exp[-D_{\rm KL}(P\Vert Q)]$, which proves the exponential lower bound in (2.10). Zero captures contribute no information. $\square$

### 7. Fixed-capture efficient information and attainable constant

The uniform results above allow arbitrarily vanishing heterogeneous captures. The local statements in this section have a deliberately narrower asymptotic scope: **one fixed homogeneous capture $q>0$, fixed interior $\mu,p$, and $s\to\infty$**. Write $\lambda=q\mu$. The intrinsic scale $r$ is unknown, so the observed mean $\lambda$ is a nuisance parameter. Introduce $c=A/(s+1)$ and use coordinates $(\lambda,c,p)$.

**Theorem 7.1 (efficient Fisher constants).** Let $I_{p,\mathrm{eff}}$ be the per-observation efficient Fisher information for $p$ after eliminating the two nuisance parameters, and let $I_{\log s,\mathrm{eff}}^{\mathrm{known}\ p}$ eliminate the mean when $p$ is known. Then

$$
I_{p,\mathrm{eff}}\sim\frac{2\lambda^3}{3p^4(s+1)^4},
\qquad
I_{\log s,\mathrm{eff}}^{\mathrm{known}\ p}
\sim\frac{\lambda^2(1-p)^2}{2p^2s^2}.
\tag{7.1}
$$

These are nuisance-adjusted local information constants. They are not a claim that a Cramer–Rao bound applies to every estimator uniformly, nor an exact minimax constant at $n/s^4=O(1)$.

#### 7.1. Controlled score limits

Let $m_j(c,p)=\mathbb E(B/p-1)^j$. The likelihood ratio against $\Pi_\lambda$ is

$$
L(x)=\frac{P_{\lambda,c,p}(x)}{\Pi_\lambda(x)}
=\sum_{j=0}^\infty\frac{m_j(c,p)}{j!}C_j(x;\lambda).
\tag{7.2}
$$

Here $m_0=1$, $m_1=0$, $m_2=c$, and

$$
m_3=2c^2\frac{A-1}{A+c},\qquad m_4=3c^2+O(c^3).
\tag{7.3}
$$

In particular, with $g(p)=(1-2p)/(1-p)$,

$$
L=1+\frac c2C_2+
c^2\left\{\frac{g(p)}3C_3+\frac18C_4\right\}+O_{L^2(\Pi_\lambda)}(c^3).
\tag{7.4}
$$

We justify both this expansion and its differentiated versions, rather than formally differentiating an uncontrolled remainder. The raw normalized moments are products of the factors in (5.4), now with variable $c$. For $c$ in a fixed small positive interval and $p$ in a compact interior interval, a derivative of each factor up to three times in $c$ and once in $p$ is bounded by a fixed polynomial in its index $\ell$. The denominator $A+(\ell-1)c$ is bounded below by a positive constant; the undifferentiated product is at most $p_-^{-j}$. The product rule consequently bounds all these derivatives of the $j$th raw moment, and then their binomially centered versions, by

$$
D(1+j)^{24}K^j.
\tag{7.5}
$$

One may obtain the displayed exponent by bounding each differentiated factor by $C(1+\ell)^5$, using at most four differentiated factors and at most $j^4$ product-rule terms; enlarging $K,D$ covers all low indices. Its size is immaterial because of the factorial denominator in the Poisson series.

For a raw moment, the coefficient of $c$ is $\sum_{\ell=1}^{j-1}\ell$, a polynomial in $j$ of degree two. The coefficient of $c^2$ is

$$
\sum_{1\le\ell\lt k\le j-1}\ell k
-A^{-1}\sum_{\ell=1}^{j-1}\ell(\ell-1),
\tag{7.6}
$$

a polynomial in $j$ of degree at most four whose $p$-dependent part has degree at most three. Finite binomial differences annihilate a polynomial of degree below the difference order. Taylor's theorem with (7.5) thus gives: the first-order centered coefficient is supported only at $j=2$; the second-order ones are exactly $m_3=2g(p)c^2+O(c^3)$ and $m_4=3c^2+O(c^3)$; and after differentiation in $p$, only $j=3$ has a second-order coefficient. The finitely many small indices follow either from (3.3) or direct substitution. Squared remainders sum absolutely by (4.2), (7.5) and $\sum_j(1+j)^{48}K^{2j}\lambda^j/j!<\infty$. This proves the stated $L^2$ expansions and permits the derivatives used below.

Since $g'(p)=-(1-p)^{-2}$, the three derivative densities satisfy

$$
\frac{\partial_\lambda P}{\Pi_\lambda}\longrightarrow\frac{C_1}{\lambda},
\qquad
\frac{\partial_cP}{\Pi_\lambda}\longrightarrow\frac{C_2}{2},
\qquad
\frac{\partial_pP}{c^2\Pi_\lambda}\longrightarrow
-\frac{C_3}{3(1-p)^2}
\tag{7.7}
$$

in $L^2(\Pi_\lambda)$. For the first limit, $m_j$ is independent of $\lambda$, $\partial_\lambda C_j=-jC_{j-1}$, and $\partial_\lambda\Pi_\lambda=\Pi_\lambda C_1/\lambda$. Differentiating (7.2) is justified by the same factorially summable bounds, now with one extra polynomial factor in $j$. The nonconstant terms tend to zero in $L^2$.

The Fisher matrix is the Gram matrix of the derivative densities with weight $1/L$. Lemma 4.1 bounds $L$ below by a fixed positive constant. For each integer $x$, $L(x)\to1$. The $L^2$ limits (7.7), Cauchy–Schwarz and dominated convergence on their fixed polynomial limits show that the Gram matrix of the scaled derivative densities converges to

$$
\operatorname{diag}\left(\lambda^{-1},\lambda^2/2,
\frac{2\lambda^3}{3(1-p)^4}\right).
\tag{7.8}
$$

The nuisance block has a positive definite limit. Its Schur complement therefore gives $I_{p,\mathrm{eff}}\sim2\lambda^3c^4/[3(1-p)^4]$, which is the first expression in (7.1). Replacing nuisance $c$ by nuisance $s$ does not change the efficient score for $p$: the two $p$ derivatives differ only by a nuisance-score multiple. When $p$ is known, $\partial_{\log s}c=-cs/(s+1)$. Apply the two-dimensional version of (7.8) and this derivative to obtain the second expression in (7.1). $\square$

#### 7.2. An estimator attaining the leading constant

**Theorem 7.2 (moment estimator at high information).** Fix homogeneous $q>0$ and interior $\mu,p$, set $\lambda=q\mu$, and let $s=s_n\to\infty$ with $n/s_n^4\to\infty$. Form empirical observed factorial moments through order three, apply (3.4)–(3.6) using the empirical first factorial moment $\widehat\lambda$ in place of the unknown observed mean $\lambda$, and use an arbitrary fixed admissible output when the inverse is invalid. Then the invalid event has probability tending to zero and

$$
\frac{\sqrt n}{s_n^2}
\begin{pmatrix}\widehat p-p\\ \log\widehat s-\log s_n\end{pmatrix}
\ \,\Longrightarrow\ \,
Z\begin{pmatrix}1\\-1/[p(1-p)]\end{pmatrix},
\qquad
Z\sim N\left(0,\frac{3p^4}{2\lambda^3}\right).
\tag{7.9}
$$

The leading variance for $p$ is the inverse of the information in (7.1). A constrained moment estimator as in Section 3 has the same limit when the true mean, duty cycle and normalized switching rate remain a fixed positive distance from their respective constraint boundaries.

**Proof.** All observed intensities are uniformly bounded. The triangular array of empirical moment vectors therefore satisfies a multivariate central limit theorem: moments needed for a Lyapunov bound are uniformly finite, and their covariance converges to that of

$$
Y=((X)_1,(X)_2,(X)_3),\qquad X\sim\operatorname{Pois}(\lambda).
\tag{7.10}
$$

The moment means converge by (3.3). To verify the inverse expansion explicitly, write $w=F_3-3\lambda F_2+2\lambda^3$ and $c=F_2/\lambda^2-1$. Algebraically (3.6) becomes

$$
p=\frac{2\lambda^3c^2-w}{4\lambda^3c^2+(c-1)w},
\qquad
s=\frac{2\lambda^3c(1-c)+2w}{2\lambda^3c^2-w}.
\tag{7.11}
$$

At the true moments, both denominators in (7.11) are positive constant multiples of $s_n^{-2}$, while the numerator for $s$ is of order $s_n^{-1}$. On a moment ball of radius $\epsilon s_n^{-2}$ with sufficiently small fixed $\epsilon$, all inverse parameters remain valid, the relevant gradient norms are $O(s_n^2)$, and the Hessian norms for $p$ and $\log s$ are $O(s_n^4)$. These bounds follow from differentiating the explicit ratios and logarithms; $\lambda$ stays away from zero. The empirical moment error is $O_{\mathbb P}(n^{-1/2})=o_{\mathbb P}(s_n^{-2})$, so this ball contains it with probability tending to one.

Dividing the gradient of $p$ with respect to $(F_1,F_2,F_3)$ by $s_n^2$ gives the limit

$$
-\frac{p^2}{2\lambda^3}(3\lambda^2,-3\lambda,1).
\tag{7.12}
$$

This follows either by differentiating (7.11), or from $\partial_pw|_{\lambda,c}\sim-2\lambda^3/(p^2s_n^2)$ and the fact that the other contributions to the gradient have order at most $s_n$. The corresponding scaled $\log s$ gradient is $-1/[p(1-p)]$ times (7.12), since $s+1=A(p)/c$ and the $c$-gradient contribution is only $O(s_n)$.

The Taylor remainder, after multiplying by $\sqrt n/s_n^2$, is $O_{\mathbb P}(s_n^2/\sqrt n)=o_{\mathbb P}(1)$. The linear combination in (7.12), when centered under the limiting Poisson law, is $-p^2C_3/(2\lambda^3)$. Equation (4.2) gives variance $3p^4/(2\lambda^3)$. The multivariate central limit theorem proves (7.9). On the interior event the exact inverse is the unique zero-discrepancy fit, by Lemma 3.1, so the constrained estimator coincides with it. $\square$

We claim convergence in distribution and the leading local variance in (7.9). We do not infer convergence of untruncated mean-squared risks merely from this central limit theorem; Theorem 2.1 supplies the separate finite-sample risk guarantee.

### 8. Capture allocation and practical meaning of the separation

**Proof of Theorem 2.3.** Convexity gives $n^{-1}\sum_iq_i^j\ge(n^{-1}\sum_iq_i)^j$. For the maximum, if two entries $0\lt a\le b<1$ are fractional, transfer $\epsilon=\min(a,1-b)$ from $a$ to $b$. The sum is preserved and $a^j+b^j$ increases, because the derivative of $x^j$ is increasing. At least one of the two entries becomes an endpoint. Repeating finitely many times leaves at most one fractional entry, and the sum constraint forces the values in (2.12). Endpoints $B=0,n$, integer budgets, and $n=1$ are included. $\square$

At fixed equal capture, doubling the number of independent cells doubles $Q_2$ and $Q_3$. Doubling capture, when it remains at most one, multiplies these budgets by four and eight respectively. At a fixed idealized total capture $B$, spreading it equally over $n$ cells gives $Q_2=B^2/n$ and $Q_3=B^3/n^2$. Concentrating the same budget maximizes both controlling information resources. This is an exact consequence of the specified observation and budget models; it is not a recommendation to discard biological replicates or an assertion about overheads, cell diversity, saturation, or actual sequencing costs.

The two thresholds have a simple mathematical cause. Overdispersion is of order $S^{-1}$ and is visible through second factorial moments. When the mean, duty cycle and switching rate are all unknown, a curve of parameter values matches the first two intensity moments exactly. Along that curve the first change is of order $S^{-2}$ in the third moment. Poisson observations attach a cubic capture factor to this third-order direction. Observing overdispersion therefore answers a different statistical question from resolving both switching parameters.

The comparison concerns practical recovery in a correctly specified model. A fitted non-Poisson law need not establish that the true biological mechanism is a two-state promoter; the model-misspecification problems in [5,6] remain outside the theorem. Likewise, captures are treated as known covariates. Uncertainty in them requires a different experiment and can introduce further confounding [3,4].

### 9. Reproducibility and boundaries of validation

The accompanying code checks exact factorial-moment and inverse identities, exact equal-variance parameter paths, the leading Charlier coefficients and gradient limits, and finite capture-budget extrema. A separate high-precision probability calculation evaluates nuisance-adjusted information and likelihood distances for declared parameter grids. These are diagnostics for the derivation; they are not proofs of uniform inequalities, infinite-series estimates or minimax optimality. Every claimed general result is proved above.

The lower bounds cover the full specified estimator and test classes, not only moment estimators or maximum likelihood. The upper bounds establish existence through an explicitly defined compact minimization and have finite-grid approximations. The local sharp constant uses fixed positive homogeneous capture and a high-information regime; it does not silently extend its central limit theorem to arbitrary sparse heterogeneous designs. The main rate theorems, by contrast, do include such designs.

This manuscript supplies classical proofs. Formalization, independent external peer review, biological validation under misspecification and a deployment-ready inference package are separate tasks. Novelty conclusions are confined to the primary sources and searches recorded in the accompanying audit; absence of a matching result in that search is not proof of global priority.

### References

1. J. Gu, N. Laszik, C. E. Miles, J. Allard, T. L. Downing and E. L. Read. *Scalable inference and identifiability of kinetic parameters for transcriptional bursting from single cell data.* Bioinformatics 41(11), btaf581 (2025). [doi:10.1093/bioinformatics/btaf581](https://doi.org/10.1093/bioinformatics/btaf581).
2. Z. R. Fox and B. Munsky. *The finite state projection based Fisher information matrix approach to estimate information and optimize single-cell experiments.* PLoS Computational Biology 15(1), e1006365 (2019). [doi:10.1371/journal.pcbi.1006365](https://doi.org/10.1371/journal.pcbi.1006365).
3. G. Gorin, J. J. Vastola and L. Pachter. *Studying stochastic systems biology of the cell with single-cell genomics data.* Cell Systems 14(10), 822–843.e22 (2023). [doi:10.1016/j.cels.2023.08.004](https://doi.org/10.1016/j.cels.2023.08.004).
4. W. Tang, A. C. S. Jørgensen, S. Marguerat, P. Thomas and V. Shahrezaei. *Modelling capture efficiency of single-cell RNA-sequencing data improves inference of transcriptome-wide burst kinetics.* Bioinformatics 39(7), btad395 (2023). [doi:10.1093/bioinformatics/btad395](https://doi.org/10.1093/bioinformatics/btad395).
5. R. Grima and P. M. Esmenjaud. *Quantifying and correcting bias in transcriptional parameter inference from single-cell data.* Biophysical Journal 123(1), 4–30 (2024). [doi:10.1016/j.bpj.2023.10.021](https://doi.org/10.1016/j.bpj.2023.10.021).
6. F. Jiao et al. *What can we learn when fitting a simple telegraph model to a complex gene expression model?* PLoS Computational Biology 20(5), e1012118 (2024). [doi:10.1371/journal.pcbi.1012118](https://doi.org/10.1371/journal.pcbi.1012118).
7. Y. Wang, Z. Shu, Z. Cao and R. Grima. *From noise to models to numbers: Evaluating negative binomial models and parameter estimations in single-cell RNA-seq.* PLoS Computational Biology 22(3), e1014014 (2026). [doi:10.1371/journal.pcbi.1014014](https://doi.org/10.1371/journal.pcbi.1014014).
8. S. Li, Y. Wang, Z. Shu, R. Grima, Q. Jiang and Z. Cao. *Efficiency, accuracy and robustness of probability generating function based parameter inference method for stochastic biochemical reactions.* PLoS Computational Biology 22(4), e1014160 (2026). [doi:10.1371/journal.pcbi.1014160](https://doi.org/10.1371/journal.pcbi.1014160).
9. H. D. Vo, L. S. Forero-Quintero, L. U. Aguilera and B. Munsky. *Analysis and design of single-cell experiments to harvest fluctuation information while rejecting measurement noise.* Frontiers in Cell and Developmental Biology 11, 1133994 (2023). [doi:10.3389/fcell.2023.1133994](https://doi.org/10.3389/fcell.2023.1133994).

10. L. Chen, Y. Sheng, Z. Xie and F. Jiao. *Systematic comparison and optimization of parameter estimation methods for stochastic gene expression kinetics.* Electronic Research Archive 34(4), 2261–2278 (2026). [doi:10.3934/era.2026102](https://doi.org/10.3934/era.2026102).




# Appendix E. Retained exact beta-product confounding

In the stationary beta–Poisson telegraph experiment, knowledge of the mean capture for each cell cannot replace observations of the realized captures. Two models can share the intrinsic mean and every calibrated capture mean and have identical joint count laws, while their duty cycles and switching rates differ by fixed amounts on the original fast-switching scale. The construction uses capture variation with variance of order $S^{-1}$.

### Exact equivalence

The latent intensity in the preceding model is $rU$, with $U\sim\mathrm{Beta}(a,b)$, $s=a+b$, $p=a/s$ and intrinsic mean $\mu=rp$. For a realized efficiency $C_i\in[0,1]$, the observed count is conditionally Poisson with intensity $C_i r U_i$. Assume independent cells, with $C_i$ independent of $U_i$ in each cell. The data are the counts and the deterministic means of the $C_i$.

Fix $a,b,c>0$, put $q_0=s/(s+c)$, and allow any deterministic multipliers $d_i\in[0,1]$. Consider these two experiments.

- **Random capture.** Kinetics $(s,p,\mu)$ and $C_i=d_iV_i$, where the $V_i$ are independent $\mathrm{Beta}(s,c)$ random variables.
- **Constant capture.** Kinetics $(s',p',\mu)=(s+c,a/(s+c),\mu)$ and $C_i=d_iq_0$.

Both experiments have the same calibrated cell means $d_iq_0$ and the same intrinsic $\mu$. The active intensity multiplier for the second experiment is $r'=\mu/p'=r/q_0$. For every $j\ge0$, if $(x)_j$ denotes the rising factorial,
\[
\mathbb E(U_iV_i)^j
 =\frac{(a)_j}{(s)_j}\frac{(s)_j}{(s+c)_j}
 =\frac{(a)_j}{(s+c)_j}.
\]
These are the moments of $\mathrm{Beta}(a,b+c)$. Both laws have compact support in $[0,1]$, so polynomial approximation gives equality of distributions. The conditional intensity mixtures in both experiments are therefore $d_i r\,\mathrm{Beta}(a,b+c)$, since $d_iq_0r'=d_i r$. This proves equality of every count pmf and all finite independent joint laws, including zero design entries. A calibration giving only these deterministic means supplies no additional distinction.

### Fast-switching scale and risk

Choose $s=tS$, $a=p s$, $b=(1-p)s$ with fixed $1\lt t<2$ and fixed interior $p,\mu$ in the original parameter box. Take $c=\kappa S$ for a sufficiently small fixed $\kappa>0$ so $t+\kappa<2$ and $p'=pt/(t+\kappa)$ is still interior. Denote the normalized switching parameter by $w=s/S$. Then
\[
|p-p'|=\frac{p\kappa}{t+\kappa},
\qquad |w-w'|=\kappa .
\]
Also
\[
\operatorname{Var}(C_i)=d_i^2\frac{sc}{(s+c)^2(s+c+1)}
 \le \frac{\kappa}{t^2 S}.
\]
The constant-capture branch has variance zero. For any fixed upper envelope $K/S$ with $K>0$, choosing $\kappa$ sufficiently small puts both experiments inside that envelope and still separates the kinetic parameters uniformly in $S$.

Take any estimator of a scalar target $z$, including an independent random seed and all calibrated means as inputs. Its output has the same law in both experiments. The average of its two squared risks is
\[
\mathbb E\!\left[(\widehat z-(z_1+z_2)/2)^2\right]+(z_1-z_2)^2/4.
\]
The larger risk is therefore at least $(p-p')^2/4$ for duty-cycle recovery and at least $\kappa^2/4$ for normalized switching recovery. The lower bounds hold for every sample size and remain valid if the common intrinsic mean is known. This two-point experiment also applies when $d_i=1$ for every cell, with positive fixed calibrated mean $q_0$ and arbitrarily large sample size.



## Additional references and scope of comparison

[DHM08] A. Delaigle, P. Hall and A. Meister. *On deconvolution with repeated
measurements.* The Annals of Statistics 36(2), 665–685 (2008).
[doi:10.1214/009053607000000884](https://doi.org/10.1214/009053607000000884).

[J09] J. Johannes. *Deconvolution with unknown error distribution.*
The Annals of Statistics 37(5A), 2301–2323 (2009).
[doi:10.1214/08-AOS652](https://doi.org/10.1214/08-AOS652).

[M24] S. Brenner Miguel, J. Johannes and M. Siebel.
*Multiplicative deconvolution under unknown error distribution.*
Electronic Journal of Statistics (2024).
[doi:10.1214/24-EJS2314](https://doi.org/10.1214/24-EJS2314).
This is prior work on multiplicative inverse problems with an independent
sample of the unknown error, not a new idea claimed in this manuscript.

[S17] Y. Jiang, N. R. Zhang and M. Li.
*SCALE: modeling allele-specific gene expression by single-cell RNA sequencing.*
Genome Biology 18, 74 (2017).
[doi:10.1186/s13059-017-1200-8](https://doi.org/10.1186/s13059-017-1200-8).

[B15] C. A. Vallejos, J. C. Marioni and S. Richardson.
*BASiCS: Bayesian Analysis of Single-Cell Sequencing Data.*
PLOS Computational Biology 11(6), e1004333 (2015).
[doi:10.1371/journal.pcbi.1004333](https://doi.org/10.1371/journal.pcbi.1004333).

[A26] E. Ali. *Sharp minimax rates and adaptive estimation of latent proportions
in bivariate Poisson mixtures.* arXiv:2611.26047 (19 November 2026).
[author preprint](https://arxiv.org/abs/2611.26047).
Its Poisson splitting experiment permits arbitrary dependence between total
intensity and latent composition, and estimates the mean latent composition.
Our targets are intrinsic kinetic parameters and the entire bounded
intrinsic law under independent multiplicative capture and a known-intensity
reference, with reference intensity allowed to vanish. We do not claim
that factorial-moment methods or bivariate Poisson inverse problems are new.

[L26] *Linear Functional Estimation under Multiplicative Measurement Error
with Unknown Error Distribution.* arXiv:2611.12516 (2026).
[preprint identifier](https://arxiv.org/abs/2611.12516).
This recent item was found in the final search. Direct official full-text
access was unavailable in the recorded search, so its exact theorem overlap
has not been excluded. No proof here depends on an unavailable theorem,
and global priority is not certified.

The inspected primary literature establishes several of the ingredients used
here. The bounded comparison supports only the specific mathematical
distinctions stated above; it is not an exhaustive uniqueness certificate.

[MKVSH24] Z. Miao, W. Kong, R. Korlakai Vinayak, W. Sun and F. Han.
*Fisher-Pitman Permutation Tests Based on Nonparametric Poisson Mixtures with
Application to Single Cell Genomics.* Journal of the American Statistical
Association 119(545), 394–406 (2024).
[doi:10.1080/01621459.2022.2120401](https://doi.org/10.1080/01621459.2022.2120401).
The inspected author preprint [arXiv:2106.03022](https://arxiv.org/abs/2106.03022)
states the ordinary Poisson Wasserstein upper and lower bounds in Theorems
6.1 and 6.2, including support bounds varying with sample size. The theorem
numbering refers to that inspected version.

[RR05] F. Roueff and T. Ryden. *Nonparametric estimation of mixing densities
for discrete distributions.* The Annals of Statistics 33(5), 2066–2108 (2005).
[doi:10.1214/009053605000000381](https://doi.org/10.1214/009053605000000381).

[SC26] C. Scricciolo. *Adaptive minimax-optimal Wasserstein deconvolution with
unknown error distributions.* Statistics & Probability Letters 230, 110589
(2026). [doi:10.1016/j.spl.2025.110589](https://doi.org/10.1016/j.spl.2025.110589).
The inspected publisher abstract and preview concern additive ordinary-smooth
error and an auxiliary sample. This bounded comparison does not certify every
theorem of the complete article.

[SBHJ24] P. Sangnawakij, D. Bohning, H. Holling and K. Jansen.
*Nonparametric estimation of the random effects distribution for the risk or
rate ratio in rare events meta-analysis with the arm-based and contrast-based
approaches.* Statistics in Medicine 43(4), 706–730 (2024).
[doi:10.1002/sim.9981](https://doi.org/10.1002/sim.9981).
Its paired count model with random baseline and relative effect is an
important model-level predecessor. The inspected methods concern
nonparametric likelihood and computation, rather than the uniform vanishing
reference-intensity frontier established in Theorem N.

[ZV26] Y. Zhang and S. Volgushev. *Adaptivity of the NPMLE to finitely discrete
mixing distributions in Gaussian/Poisson mixtures.*
[arXiv:2604.12087](https://arxiv.org/abs/2604.12087) (2026).

[K26] T. Kim. *Poisson Empirical Bayes via Gamma-Smoothed Nonparametric Maximum
Likelihood.* [arXiv:2605.03594](https://arxiv.org/abs/2605.03594) (2026).

[CGL24] J. Capitao-Miniconi, E. Gassiat and L. Lehericy.
*Support and distribution inference from noisy data.*
[arXiv:2304.09452v2](https://arxiv.org/abs/2304.09452) (2024).
The inspected Theorems 5–6 concern additive unknown noise and structured
multivariate signals, a different experiment from the independently captured
Poisson reference model here. The last three references were checked for
nearby nonparametric recovery mechanisms; they are not claimed as support for
global priority or as proofs of our calibration-architecture statements.
