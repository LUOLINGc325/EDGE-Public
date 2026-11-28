---
title: "Hidden observation clocks in Ornstein–Uhlenbeck inference"
subtitle: "Quantitative recovery, spectral information, and dissipation"
author: "Research produced by a collaborative multi-model research system"
date: "27 November 2026"
---

# Abstract

We study stationary Ornstein–Uhlenbeck diffusions observed at independent random times whose realized gaps are discarded. When the gap distribution is unknown, identification of the dynamics does not determine its statistical regularity. We prove an exact classification for a diagonal reversible drift: under a stated compact-support condition on a smooth clock density, the efficient information rank is the dimension of the integer resonance lattice of the drift eigenvalues. This classification is unchanged by knowing any fixed finite list of clock moments exactly. It gives zero information at rationally independent spectra and positive information in resonant directions. A nonreversible planar rotation has zero information for every nonzero frequency, even when its damping is known. We convert these local obstructions into uniform risk lower bounds for a single dependent stationary path.

We also give a quantitative joint inverse for a general bounded, uniformly dissipative matrix drift and an arbitrary unknown clock distribution on a compact positive interval. A short-gap mass condition yields explicit stability constants, without atom-count, separation, or smoothness assumptions. A measurable estimator using Hermite chaos orders proportional to \(\log n\) has squared drift-plus-Wasserstein risk \(O((\log n)^{-2})\). An explicit full-path moment-matching construction proves the matching clock and joint minimax lower bound; it does not establish the optimal drift-only rate. Finally, for a known unshifted exponential clock and unknown damping, a radial localization statistic gives relative dissipation mean squared error \(O(\Omega^{3/2}/n)\) on a frequency band \([\Omega,2\Omega]\). This is an upper bound, with no matching lower bound asserted. Complete proofs of the underlying known-clock identification, finite-moment recovery, finite-clock inverses, and earlier information obstructions are included to keep the observation model and inherited results explicit.

# 1. Observation model and scope

The signal is a centered stationary diffusion
\[
dX_t=-BX_t\,dt+\sqrt{2D}\,dW_t,
\qquad BC+CB^\top=2D,
\]
where \(B\) is stable in the positive-real-part convention and \(D,C\) are positive definite. Independently of the signal, iid gaps \(T_j>0\) generate \(S_j=\sum_{i=1}^jT_i\). The observations are the full ordered states \(Y_j=X_{S_j}\), without either individual gaps or total realized elapsed time. Given a clock law \(F\), this is a stationary Markov chain with kernel \(\int P_tF(dt)\). Pair laws are Gaussian mixtures, rather than generally Gaussian distributions.

For unknown clocks, the transformation \((B,D,T)\mapsto(cB,cD,T/c)\) preserves all observations. Parts Q and S explicitly separate this time-scale ambiguity from harder inverse and information questions. The new quantitative results assume calibrated covariance \(C=I_d\). In Part Q we impose \(\operatorname{tr}A=d\) on the whitened drift. Part S either fixes a spectral scale, studies the trace-normalized slice, or fixes the damping of a rotating family. Claims about absolute physical time require external calibration. Throughout, iid refers to the latent gaps; the observed pairs along a path overlap and are dependent.

The manuscript has five self-contained mathematical parts. Equation and theorem numbers are local to each part, and inherited numbered references occur only in Appendix A.

| Part | Clock information and parameter class | Main conclusion | Boundary |
| --- | --- | --- | --- |
| Q | Arbitrary unknown compact positive clock; bounded, dissipative nonnormal drift; short-gap mass | Explicit joint inverse; sharp clock and joint squared-risk order \((\log n)^{-2}\) | Calibrated covariance and normalized time; no sharp drift-only rate or fast algorithm |
| S | Unknown smooth positive density on a fixed interval, finitely many exact moment values | Exact diagonal spectral-information rank; nonzero rotation has zero information; full-path uniform risk obstruction | Sufficient long-gap endpoint condition; no general efficient-estimator construction |
| R | Known unshifted exponential clock, unknown compact-range damping | Relative dissipation risk at most \(C\Omega^{3/2}/n\) | Upper bound only, known frequency band and covariance |
| Appendix A | Known arbitrary positive clock, fully observed general OU | Nonlattice classification, finite-order obstructions, compact parametric recovery, shifted-Erlang complexity | Inherited results, with original precise assumptions retained |
| Appendix B | Known or unknown finite clock; arbitrary unknown clock at population level | Explicit finite-clock inverses, sharp \(2s-1\) chaos order, full-law recovery up to scale | Inherited results; not counted as new quantitative arbitrary-clock recovery |

## 1.1. What the new results establish together

The identification theory in the appendices determines what the population law contains. Part Q supplies a stable mechanism for recovering a general nonnormal generator and an arbitrary clock jointly: monotone radial order assembles latent column distributions stably; the determinant gives normalized time; and positive short-time mass makes the matrix exponential quantitatively invertible. Polynomial approximation and noisy Hermite moments then give an explicit statistical modulus. The lower bound compares complete dependent paths, not only the selected moment arrays.

Part S explains why the known-clock parametric-rate conclusion cannot simply be recovered by supplying finitely many exact clock moments. The classification is a complete nullspace theorem, not merely an example of a small information value. Each integer eigenvalue resonance produces an observable Hermite contrast orthogonal to every nuisance-clock score. Conversely, weighted Gaussian analytic continuation shows that these resonances exhaust the informative spectral directions. The resulting arithmetic rank formula and the nonreversible rotation result have distinct proofs after a shared tangent-space reduction.

These classes can overlap. For example, take \(d=2\), eigenvalues \(1\pm\sqrt2/10\), \(\alpha=0.8\), \(L=1.2\), \(\tau_0=0.05\), \(\tau_*=0.1\), and \(\tau_1=3\). Then \(L\tau_*\lt \log(3/2)\), the trace is two, and \(\tau_1\lambda_{\min}>\log3\). A smooth density positive on the whole interval can place more than half its mass before \(\tau_*\). Part Q applies with \(p=1/4\), while Part S gives zero information along the trace-preserving spectral direction. Sufficiently small density perturbations preserve the short-gap inequality. Thus constructive consistency and absence of a uniform \(n^{-1}\) drift risk bound coexist in the same observation model. The exact slower drift rate between these bounds is not determined here.

Part R concerns a different boundary: removing a strictly positive minimum gap from a known clock. Localizing by a small difference of successive squared radii reduces variance in a way that an ordinary cross moment does not. Its exact positive-mixture representation supplies monotonicity and a uniform inverse derivative. The resulting \(\Omega^{3/2}\) sample upper bound rules out extending the shifted-shape-one \(\Theta(\Omega^2)\) law unchanged to an unshifted exponential clock. It is not a replacement sharp law without a matching lower bound.

# 2. Relation to established work

Hidden or random observation times and time-scale ambiguity are established topics. The earlier known-clock comparisons are reproduced in Appendix A. Belomestny [B11] studies time-changed multidimensional Lévy processes and uses independent nontrivial components and clock normalization in its identification theory; statistical difficulty depends on the clock's Laplace transform. Guo and Li [GL19] develop spectral inference for scalar subordinate diffusions. Their general equivalence statement constrains subordinator transforms at generator eigenvalues, with an explicit scale characterization for tempered-stable parameters. These results do not directly provide the joint nonnormal OU inverse with arbitrary iid gap laws proved in Part Q. We make no claim to introduce unknown-clock inference itself.

The denoised-moment approach of Wu and Yang [WY20] supplies important prior tools: noisy-moment projection, Wasserstein comparison, finite-atomic identification at order \(2s-1\), and moment-matching lower bounds. Their compact Gaussian location-mixture problem has a \(\log\log n/\log n\) Wasserstein scale. The correlation mixtures here have geometric Mehler coefficients, leading to the displayed \((\log n)^{-1}\) scale. That numerical difference is not by itself the main inverse result: the additional work is the stable assembly of changing matrix orbits and simultaneous generator-clock inversion. The finite-atom \(2s-1\) result in Appendix B is inherited and is not counted again.

Ishwaran [I96, I99] established that identifiable semiparametric mixtures can have zero efficient information and structural rates slower than the parametric rate. In particular, the analytic continuation and nuisance-tangent approach in [I99] is essential prior methodology. Its sufficient theorem uses a scalar natural exponential-family kernel with an invertible sufficient statistic and a mixing law having an interior accumulation point. The rotating OU covariance curve and the multivariate resonance groups in Part S require a different kernel analysis. The new claim is the exact rank formula and its finite-exact-calibration invariance, together with the stated rotation and dependent-path consequences; the general zero-information phenomenon is not new. Trabs [T15] provides a broad score-operator information framework for inverse problems. Belomestny and Panov [BP18] show that an unknown mixing law can still permit parametric-rate estimation of a drift in a normal variance-mean mixture; Part S must therefore remain specific to its models.

The finite literature comparison does not establish global priority. Access and reading limitations are stated in the bibliography. In particular, statements about partially accessible papers are restricted to the passages inspected; no uninspected theorem is assumed absent. All proofs used for the new mathematical conclusions are supplied here. Standard Jackson approximation, Gaussian hypercontractivity, transport duality, analytic uniqueness, and two-point testing are used as established tools rather than separate novelty claims.

# 3. Reading conventions

In Part Q, \(W_1\) uses Euclidean distance for columns, operator norm for matrices, and absolute distance for clocks. In Part S, information is the squared norm after orthogonal projection away from the closed nuisance-score space of the actual pair law. In Part R, risk is relative to \(\sigma=2\omega^2/a\) in the stated even-variable entropy-production convention. Constants may depend on the fixed class parameters, never on \(n\) or the growing frequency band unless explicitly displayed.

This research manuscript has not undergone external journal peer review. The mathematical claims below are stated with their full assumptions; numerical diagnostics are not substitutes for proofs.

# Q. Quantitative recovery with an arbitrary unknown clock

The known-clock results and finite-clock population inverses are given in Appendices A and B. This part develops a quantitative inverse and statistical rate for an arbitrary unknown clock.

## Q.1. Quantitative recovery theorem

We prove a quantitative statistical inverse for an **arbitrary unknown clock law**, jointly with a general nonnormal multivariate drift. It is not restricted to a fixed number of atoms. The joint loss has a matching logarithmic minimax rate; its lower bound is already forced by clock estimation with known drift. The logarithmic upper rate for the drift **alone is not asserted optimal**.

The main theorem assumes calibrated stationary covariance \(C=I_d\). Unknown covariance is not silently treated as known.

Normalize the otherwise unidentifiable physical time scale by \(\operatorname{tr}A=d\). Fix
\[
d\ge1,\qquad 0\lt \alpha\le1\le L,\qquad
0\lt \tau_0\lt \tau_*\le\tau_1\lt \infty,\qquad 0\lt p\le1,
\]
and assume \(L\tau_*\le\log(3/2)\). Define the parameter class \(\mathcal Q\) by
\[
\operatorname{sym}A\succeq\alpha I,\quad
\|A\|_{\rm op}\le L,\quad \operatorname{tr}A=d,\quad
F\in\mathcal P([\tau_0,\tau_1]),\quad F([\tau_0,\tau_*])\ge p. \tag{1}
\]
The stationary process is
\[
dX_t=-A X_t\,dt+\sqrt{A+A^\top}\,dW_t,\qquad X_0\sim N(0,I_d).
\]
The sampling gaps are iid with unknown law \(F\), independent of the process. Only the ordered stationary path \(Y_0,\ldots,Y_n\) is observed.

The clock may be continuous, discrete, singular, mixed, or have arbitrarily many atoms. No atom separation or density bound is imposed. The short-gap mass condition supplies an explicit anti-alias certificate on the bounded drift class. Lattice clocks are permitted here; this does not contradict global lattice nonidentifiability when drift frequencies are unbounded.

For trace-normalized clocks define
\[
\mathfrak d((A,F),(A',F'))=\|A-A'\|_{\rm op}+W_1(F,F'). \tag{2}
\]

**Theorem Q1.** For constants \(0\lt c\le C\lt \infty\) depending only on the class parameters, there exist finite-grid estimators with
\[
\sup_{\mathcal Q}\mathbb E\,\mathfrak d((\widehat A_n,\widehat F_n),(A,F))^2
 \le C[\log(n+2)]^{-2}. \tag{3}
\]
Conversely,
\[
\inf_{\widehat F_n}\sup_{\mathcal Q}\mathbb E\,W_1(\widehat F_n,F)^2
 \ge c[\log(n+2)]^{-2} \tag{4}
\]
for all sufficiently large \(n\). The lower bound holds with \(A=I_d\) known. Thus the rate is sharp for the clock and the joint loss, but no sharp drift-only rate is claimed.

The upper estimator uses chaos orders \(K_n\asymp\log n\), hence pair polynomials of total degree at most \(2K_n\). All inverse and variance constants are displayed below. The finite-grid construction is exhaustive; no polynomial running-time or practical efficiency claim is made.

Absolute physical time, physical drift scale, and entropy production per physical unit time cannot be recovered without an external time calibration.

## Q.2. Quantitative assembly of latent column laws

Put
\[
E_A(t)=e^{-At},\qquad
\mu_{A,F}=\mathcal L(E_A(T)),\qquad
\mu_{A,F}^{(i)}=\mathcal L(E_A(T)e_i).
\]
Matrix Wasserstein distance uses operator norm as its ground metric; column distances use Euclidean norm.

**Lemma Q2.** Under the drift bounds in (1), for any two positive clock laws, even without bounded support,
\[
W_1^{\rm mat}(\mu_{A,F},\mu_{A',F'})
 \le (1+2L/\alpha)\sum_{i=1}^d
       W_1(\mu_{A,F}^{(i)},\mu_{A',F'}^{(i)}). \tag{5}
\]

**Proof.** Let \(x_i(t)=E_A(t)e_i\), \(r_i(t)=\|x_i(t)\|\), and \(H=\operatorname{sym}A\). Then
\[
r_i'(t)=-x_i(t)^\top Hx_i(t)/r_i(t)\le-\alpha r_i(t)\lt 0,
\qquad \|x_i'(t)\|\le Lr_i(t).
\]
Thus \(x_i(t)=b_i(r_i(t))\), where \(b_i:[0,1]\to\mathbb R^d\) is \(L/\alpha\)-Lipschitz. To see the global Lipschitz bound, integrate the speed inequality relative to the strictly decreasing radial derivative. At zero use \(b_i(0)=0\), since the semigroup contracts. The same holds for \(b_i'\), the curve associated with \(A'\).

Let \(\rho_i,\rho_i'\) be the two radius laws, and write
\(\delta_i=W_1(\mu^{(i)},\mu'^{(i)})\). In an optimal column coupling \((X,X')\), let \(R=\|X\|\), \(R'=\|X'\|\). Since norm is 1-Lipschitz,
\[
\mathbb E|R-R'|\le\delta_i,\qquad W_1(\rho_i,\rho_i')\le\delta_i.
\]
Consequently
\[
\int\|b_i(r)-b_i'(r)\|\,\rho_i(dr)
 \le \mathbb E\|X-X'\|+(L/\alpha)\mathbb E|R-R'|
 \le(1+L/\alpha)\delta_i.
\]
Now couple the radii by the common uniform quantile \(U\). By one-dimensional optimal transport,
\[
\int_0^1\|b_i(Q_i(u))-b_i'(Q_i'(u))\|\,du
 \le(1+2L/\alpha)\delta_i. \tag{6}
\]
All column radii are strictly decreasing functions of the same gap. Therefore using the same quantile rank in every column reconstructs the joint matrix law exactly. This remains true at clock atoms, which correspond to shared quantile intervals. Finally
\[
\|M-N\|_{\rm op}\le\|M-N\|_F
 \le\sum_i\|(M-N)e_i\|.
\]
Integrate (6). This proves (5). \(\square\)

Appendix B proves exact assembly at the population level. Inequality (5) strengthens it with a uniform constant and robustness to changing clock laws.

## Q.3. Quantitative joint drift–clock inverse

The trace normalization gives
\[
\det E_A(t)=e^{-dt}.
\]
Every singular value of \(E_A(t)\), for \(t\le\tau_1\), lies in
\([e^{-L\tau_1},1]\).

**Lemma Q3.** Put
\[
D_0=e^{L\tau_1},\qquad
C_0=D_0+\frac{2(1+LD_0)}{p\tau_0}.
\]
Then
\[
\mathfrak d((A,F),(A',F'))
 \le C_0W_1^{\rm mat}(\mu_{A,F},\mu_{A',F'}). \tag{7}
\]

**Proof.** Ordered singular values are individually 1-Lipschitz in operator norm. Since log is \(e^{L\tau_1}\)-Lipschitz on their allowed interval, for \(M=E_A(t)\), \(N=E_{A'}(s)\),
\[
|t-s|=d^{-1}|\log\det M-\log\det N|
 \le D_0\|M-N\|_{\rm op}. \tag{8}
\]
Any matrix coupling therefore induces a clock coupling with this bound.

Telescoping powers in the matrix-exponential series gives
\[
\|e^{-At}-e^{-A't}+t(A-A')\|_{\rm op}
 \le t(e^{Lt}-1)\|A-A'\|_{\rm op}. \tag{9}
\]
Indeed \(\|A^k-A'^k\|\le kL^{k-1}\|A-A'\|\), and summing \(k\ge2\) gives (9). For \(\tau_0\le t\le\tau_*\),
\[
\|e^{-At}-e^{-A't}\|_{\rm op}\ge(t/2)\|A-A'\|
 \ge(\tau_0/2)\|A-A'\|. \tag{10}
\]
Since \(\|dE_{A'}(u)/du\|_{\rm op}\le L\),
\[
\|e^{-At}-e^{-A't}\|
 \le\|M-N\|+L|s-t|
 \le(1+LD_0)\|M-N\|. \tag{11}
\]
Integrate (10)–(11) in any optimal matrix coupling only over the event that the first gap is short. This event has probability at least \(p\); the second coupled gap need not be short. Therefore
\[
\|A-A'\|_{\rm op}
 \le\frac{2(1+LD_0)}{p\tau_0}W_1^{\rm mat}(\mu,\mu').
\]
Adding the clock bound proves (7). \(\square\)

This quantitatively controls a changed generator and changed arbitrary clock simultaneously.

### Optional drift-only extension to unbounded gaps

The drift part does not fundamentally require a finite upper gap bound. For \(t\le\tau_*\) and any \(s>0\),
\[
\min\{1,|t-s|\}
 \le \frac{e^{d\tau_*}}{1-e^{-d}}|e^{-dt}-e^{-ds}|.
\]
This follows from \(1-e^{-dx}\ge(1-e^{-d})\min\{x,1\}\) for \(x\ge0\), and the analogous simpler bound \(e^{dx}-1\ge dx\). For contraction matrices, determinant multilinearity gives
\[
|\det M-\det N|\le d\|M-N\|_{\rm op}.
\]
Also \(\|E_{A'}(t)-E_{A'}(s)\|\le\max\{L,2\}\min\{|t-s|,1\}\). Thus the drift inverse holds with constant
\[
\frac2{p\tau_0}\left[
 1+\max\{L,2\}\frac{d e^{d\tau_*}}{1-e^{-d}}\right].
\]
For unbounded clocks, the law of \(e^{-dT}\) can be recovered in \(W_1\) using the Lipschitz determinant map. Physical-time \(W_1\) recovery needs additional tails; no tail-free claim is made. The main theorem only uses bounded gaps.

## Q.4. A fully quantitative moment-to-Wasserstein inequality

Let \(a_*=1+\sqrt2\), and let \(\nu,\nu'\) be probabilities on the Euclidean unit ball in \(\mathbb R^d\). Define
\[
\varepsilon_K=\max_{1\le|\gamma|\le K}
 \left|\int x^\gamma\,d(\nu-\nu')(x)\right|.
\]

**Lemma Q4.** For \(K\ge2d\),
\[
W_1(\nu,\nu')
 \le J_d/K+B_d(K+1)^d a_*^K\varepsilon_K, \tag{12}
\]
where one may take
\[
C_J=\frac{\pi^4(1+\pi^4)}{32},\qquad
J_d=4d^2C_J,\qquad B_d=2^d\sqrt d.
\]

**Proof.** By Wasserstein duality take a 1-Lipschitz function on the unit ball, normalized to be zero at the origin. Its McShane extension \(f\) to \([-1,1]^d\) is 1-Lipschitz and bounded by \(\sqrt d\). Let
\(g(\theta)=f(\cos\theta_1,\ldots,\cos\theta_d)\), even periodic in each coordinate. Convolve each coordinate with the normalized nonnegative Jackson kernel
\[
J_k(\theta)=c_k
 \left(\frac{\sin(k\theta/2)}{\sin(\theta/2)}\right)^4,
\qquad \int_{-\pi}^{\pi}J_k=1.
\]
It is a trigonometric polynomial of degree \(2(k-1)\). At zero use the continuous value.

On \(|\theta|\le1/k\), the ratio is at least \(2k/\pi\), so the unnormalized integral is at least \(32k^3/\pi^4\). On all of \([-\pi,\pi]\), the ratio is at most \(\min\{k,\pi/|\theta|\}\). Splitting the absolute first moment at \(1/k\) bounds it by \((1+\pi^4)k^2\). Consequently
\[
\int|\theta|J_k(\theta)d\theta\le C_J/k.
\]
The product convolution approximates \(g\) to sup error \(dC_J/k\), because the cosine map is 1-Lipschitz and coordinate errors may be summed.

Its even trigonometric polynomial is an algebraic polynomial \(P\) in \(x_j=\cos\theta_j\), with coordinate degree \(D=2(k-1)\), total degree at most \(dD\). Every tensor-Chebyshev coefficient is at most \(2^d\sqrt d\) in absolute value, by the Fourier coefficient bound and preservation of sup norm. The monomial coefficient 1-norm of \(T_j\) is at most \(a_*^j\): the recurrence gives \(s_j\le2s_{j-1}+s_{j-2}\), \(s_0=s_1=1\). Hence
\[
\|P\|_{\text{monomial coefficient }1}
 \le2^d\sqrt d(D+1)^d a_*^{dD}.
\]
Take \(k=1+\lfloor K/(2d)\rfloor\). Then \(dD\le K\), \(D+1\le K+1\), and \(k\ge K/(2d)\). Approximation in the two integrals costs at most \(2dC_J/k\le J_d/K\); moment error costs at most the coefficient norm times \(\varepsilon_K\). This proves (12). \(\square\)

Jackson approximation, moment comparison, and Wasserstein duality are standard tools, not separate novelty claims.

## Q.5. Observable Hermite features and dependent-path variance

Write \(h_k=\operatorname{He}_k/\sqrt{k!}\) and
\(h_\gamma(y)=\prod_jh_{\gamma_j}(y_j)\). For \(|\gamma|=k\),
\[
G_{i,\gamma}(x,y)
 =\sqrt{\gamma!/k!}\,h_k(x_i)h_\gamma(y). \tag{13}
\]
Conditioning on the gap and expanding the Gaussian exponential generating function gives
\[
\mathbb E G_{i,\gamma}(Y_0,Y_1)
 =\mathbb E[(E_A(T)e_i)^\gamma]. \tag{14}
\]
This identity also appears in Appendix B and holds unchanged for arbitrary \(F\).

Gaussian hypercontractivity for normalized degree-\(k\) chaos yields
\(\|h\|_4\le3^{k/2}\|h\|_2\). Applying it to the two marginal functions, and Cauchy–Schwarz across the dependent pair, gives
\[
\mathbb E G_{i,\gamma}^2\le9^k. \tag{15}
\]
The factor \(\gamma!/k!\le1\) improves this upper bound.

Set
\[
q=e^{-\alpha\tau_0}\lt 1,\qquad H_q=1+\frac2{1-q},\qquad
P_K=d\left[\binom{d+K}{d}-1\right].
\]
The sampled kernel contracts centered Gaussian \(L^2\) by at most \(q\), using its action on each homogeneous chaos. Conditioning on states between two pairs bounds pair-statistic covariance at lag \(\ell\ge1\) by \(q^{\ell-1}\) times the pair variance. Therefore the empirical vector \(\widehat Z_{K,n}\) of all features (13), \(1\le|\gamma|\le K\), satisfies
\[
\sup_{\mathcal Q}
 \mathbb E\|\widehat Z_{K,n}-Z_K(A,F)\|_2^2
 \le H_qP_K9^K/n. \tag{16}
\]
This properly accounts for overlapping pairs; no iid approximation is used.

## Q.6. Explicit estimator and risk certificate

The matrix class is compact, the clock laws live on a compact interval, and the condition \(F([\tau_0,\tau_*])\ge p\) is closed by Portmanteau. Hence \(\mathcal Q\) is compact. Its finite feature map \(Z_K\) is continuous.

Take a deterministic finite \(n^{-1}\)-net in the feature image, with one parameter representative for each point and a fixed ordering. Choose the representative minimizing distance to \(\widehat Z_{K,n}\); break ties by the ordering. This is a measurable finite-valued estimator. It may also be obtained to any prescribed tolerance by finite matrix grids and rational discrete-clock grids preserving the short mass. This is an exhaustive statistical construction.

Nearest-point minimality gives
\[
\|Z_K(\widehat A_n,\widehat F_n)-Z_K(A,F)\|_2
 \le2\|\widehat Z_{K,n}-Z_K(A,F)\|_2+n^{-1}. \tag{17}
\]
Apply (12) to each latent column, then (5) and (7). Put
\[
C_{\rm inv}
 =d(1+2L/\alpha)
 \left[e^{L\tau_1}+\frac{2(1+Le^{L\tau_1})}{p\tau_0}\right].
\]
Minkowski and (16) give the explicit bound
\[
\begin{split}
\sup_{\mathcal Q}
 \left(\mathbb E\,\mathfrak d((\widehat A_n,\widehat F_n),(A,F))^2\right)^{1/2}
 \le C_{\rm inv}\Bigg[
  \frac{J_d}{K}
  +B_d(K+1)^d a_*^K
     \left(2\sqrt{\frac{H_qP_K9^K}{n}}+n^{-1}\right)
 \Bigg].
\end{split} \tag{18}
\]
For all large enough \(n\), choose
\[
K_n=\left\lfloor\frac{\log n}{4\log(3a_*)}\right\rfloor\ge2d. \tag{19}
\]
Then \((3a_*)^{K_n}n^{-1/2}\le n^{-1/4}\). The remaining factor is polynomial in \(\log n\), so (18) is \(O(1/\log n)\). This proves (3). Boundedness of the class allows a constant enlargement for small \(n\).

The number of observable features is exactly \(P_{K_n}\); their maximum pair degree is \(2K_n\). The inverse displays its dependence on damping, drift norm, short-gap probability, and time range. No unknown finite-degree compactness constant is hidden.

### Normalized diffusion and dissipation

In the whitened normalized model,
\[
H=(A+A^\top)/2,\qquad Q=(A-A^\top)/2,\qquad
\bar\sigma(A)=\operatorname{tr}(Q^\top H^{-1}Q).
\]
The diffusion \(H\) and normalized dissipation \(\bar\sigma\) are Lipschitz on the bounded elliptic class. For dissipation this follows from the inverse difference identity and the eigenvalue lower bound \(\alpha\). Their plug-in squared risks are therefore \(O(\log^{-2}n)\). No matching target-specific lower bound is asserted, and the target is per trace-normalized time, not an unidentified absolute physical time.

## Q.7. Matching lower bound for the entire stationary path

Fix \(A=I_d\), known. Choose a nondegenerate interval
\([\tau_a,\tau_b]\subset[\tau_0,\tau_*]\), and set
\[
r_-=e^{-\tau_b},\qquad r_+=e^{-\tau_a},\qquad
0\lt r_-\lt r_+\lt 1.
\]
For \(m=K+1\), let
\(x_j=r_-+(r_+-r_-)j/m\), \(0\le j\le m\). Split normalized binomial weights into parity classes:
\[
\nu_+=2^{-(m-1)}\sum_{j\ {\rm even}}\binom mj\delta_{x_j},
\qquad
\nu_-=2^{-(m-1)}\sum_{j\ {\rm odd}}\binom mj\delta_{x_j}. \tag{20}
\]
The associated clock laws \(F_\pm=\mathcal L(-\log R_\pm)\) are in \(\mathcal Q\), with all their mass short.

Finite differences annihilate polynomials of degree at most \(K\), so
\[
\int r^k\nu_+(dr)=\int r^k\nu_-(dr)\quad(0\le k\le K). \tag{21}
\]
Their exact \(W_1\) distance is
\[
W_1(\nu_+,\nu_-)=\frac{r_+-r_-}{K+1}. \tag{22}
\]
Indeed the CDF difference on \((x_j,x_{j+1})\) is
\[
2^{-(m-1)}\sum_{\ell=0}^j(-1)^\ell\binom m\ell
 =2^{-(m-1)}(-1)^j\binom{m-1}j.
\]
Integrating its absolute value gives one grid spacing, since the normalized binomial row sums to one.

On \([r_-,r_+]\), \(|\log r-\log s|\ge|r-s|/r_+\). One-dimensional quantile transport thus gives
\[
W_1(F_+,F_-)\ge\frac{r_+-r_-}{r_+(K+1)}. \tag{23}
\]

Let \(\pi=N(0,I_d)\). The full stationary pair density for correlation \(r\) has the Mehler expansion
\[
\frac{p_r(x,y)}{\pi(x)\pi(y)}
 =\sum_{\gamma\in\mathbb N_0^d}
      r^{|\gamma|}h_\gamma(x)h_\gamma(y), \tag{24}
\]
with \(L^2(\pi\otimes\pi)\) convergence uniform for \(r\le r_+\lt 1\). Orthogonality and moment matching imply
\[
\begin{split}
\left\|\frac{p_+-p_-}{\pi\otimes\pi}\right\|_{L^2(\pi\otimes\pi)}^2
&\le4\sum_{k>K}\binom{d+k-1}{k}r_+^{2k}\\
&\le4r_+^{K+1}(1-r_+)^{-d}.
\end{split} \tag{25}
\]
For the last step use \(r_+^{2k}\le r_+^{K+1}r_+^k\) when \(k>K\), then the binomial generating function. Cauchy–Schwarz gives
\[
\operatorname{TV}(p_+,p_-)
 \le (1-r_+)^{-d/2}r_+^{(K+1)/2}. \tag{26}
\]
This controls the whole pair distribution, not just the selected statistics.

Both transition kernels preserve the same marginal \(\pi\). Telescoping products of their \(n\)-transition path densities, and integrating each intervening kernel, yields
\[
\operatorname{TV}(P_+^{(n)},P_-^{(n)})
 \le n\int\pi(dx)\operatorname{TV}(K_+(x,\cdot),K_-(x,\cdot))
 =n\operatorname{TV}(p_+,p_-). \tag{27}
\]
Choose \(K\) as the smallest nonnegative integer with
\[
K+1\ge
 \frac{2}{-\log r_+}
 \left[\log(4n)+\frac d2\log\frac1{1-r_+}\right]. \tag{28}
\]
Then path TV is at most \(1/4\), while (23) is bounded below by \(c/\log(n+2)\). The two-point squared-loss bound is
\(\Delta^2(1-\operatorname{TV})/8\), \(\Delta=W_1(F_+,F_-)\).
This proves (4) for every full-path estimator. \(\square\)

## Q.8. What this closes, and what remains

- It supplies a quantitative statistical inverse for an arbitrary unknown clock and a full multivariate nonnormal drift class, rather than the earlier unknown-clock population identification alone.
- It specifies the feature order and constants; the old arbitrary-clock compactness degree is not reused.
- It gives matching minimax clock and joint risk for the actual dependent stationary path.
- It does not claim the optimal drift-only rate, an efficient algorithm, a density-free result without quantitative anti-alias assumptions, or identifiable absolute time.
- The main proof assumes calibrated \(C=I_d\). Unknown positive-definite covariance may be added only after a separate coefficient/whitening error argument.
- The short-gap mass and bounded drift replace a qualitative nonlattice assumption by a quantitative certificate. The class permits clock atoms, including deterministic clocks in the certified range.
- Part S proves a complementary information obstruction for drift under smooth unknown clocks, with its distinct assumptions and exact finite-moment calibration.

## Q.9. Relation to moment methods

The finite-clock identification and sharp finite-atomic degree statements are supplied in Appendix B. The established tools of noisy-moment projection, Wasserstein comparison, and moment-matching lower bounds are discussed in Section 2 and [WY20]. The model-specific argument here couples those tools to a stable matrix-orbit assembly and simultaneous generator-clock inverse. General hidden-time inference also predates this result [B11]. The precise contribution and comparison limits are stated in Section 2 and the bibliography.

## Q.10. Reproducible diagnostic checks

The following checks verify exact algebra and finite numerical examples; they do not replace the analytic proofs.

The script quantitative_recovery_diagnostics.py uses fixed seed 20261127, no external data, and no network. Its full output is quantitative_recovery_diagnostics.json. Running the script with Python completed with exit status 0.

1. **Exact binomial identities.** Python rational arithmetic verified 561 zero-moment identities, covering every degree up to each matching order \(K=0,\ldots,32\). It also verified all 33 exact Wasserstein formulas and the first nonzero moment
   \[
   \int r^{K+1}d(\nu_+-\nu_-)
   =(-1)^{K+1}2^{-K}(K+1)!
      \left(\frac{r_+-r_-}{K+1}\right)^{K+1}.
   \]
   These clock laws match moments of \(e^{-T}\); they are **not** asserted to match any externally calibrated physical-time moments \(\mathbb E T^j\).

2. **Common-quantile assembly.** Forty-eight pairs of nonnormal matrices in dimensions 2, 3, 4, and 5 were combined with clocks having unequal numbers of atoms and unequal masses. Finite optimal transport was solved separately for every column and for the full matrix law. The largest common-rank column cost divided by optimal column cost was 1.00636, below the proved factor 8.14286. The smallest nonnormal commutator norm was 0.28510, so these examples were not accidentally confined to normal matrices. All transport marginal residuals were at most \(3.34\times10^{-16}\).

3. **Joint nonnormal inverse.** Forty admissible pairs, including small drift perturbations, satisfied the joint drift-clock inverse. Six hundred short-time comparisons had
   \[
   \frac{\|e^{-At}-e^{-A't}\|_{\rm op}}
        {t\|A-A'\|_{\rm op}}\ge0.84526,
   \]
   versus the proved lower bound \(1/2\). Separate defective Jordan matrices in dimensions 2, 3, 5, and 8 had minimum ratios from 0.73957 to 0.77767. The explicit constants in (7) are conservative; the diagnostics do not suggest they are sharp.

4. **Full pair-density lower examples.** In dimensions 1, 2, and 4, at matching degrees 2, 4, 8, 16, and 32, 140-digit arithmetic evaluated the exact Mehler inner-product kernel
   \[
   \|p_+-p_-\|_{L^2((\pi\otimes\pi)^{-1})}^2
   =\sum_{j,\ell}w_jw_\ell(1-x_jx_\ell)^{-d}.
   \]
   All fifteen strictly positive values obeyed (25), and the exact clock Wasserstein distances obeyed (23). This checks a discrepancy of the full pair density, not only vanishing finite moments. The full-path comparison remains the analytic telescoping argument (27).

# S. Spectral resonance and information under unknown clocks

The general phenomenon of identifiable semiparametric mixtures with zero efficient information is classical [I99]. This part proves an exact OU resonance classification, its invariance under arbitrary finite exact clock calibrations, and a nonreversible rotation result.

## S.1. Experiment, tangent directions, and quadratic-mean derivatives

Let \(\pi=N(0,I_d)\) and \(\nu=\pi\otimes\pi\). Consider the stationary reversible diffusion with drift
\(A_\lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_d)\), where every \(\lambda_i>0\), diffusion matrix \(D=A_\lambda\), and covariance \(C=I_d\). Independent identically distributed positive gaps have unknown density \(f\). The realized gaps are discarded; the ordered states \(Y_0,\ldots,Y_n\) are observed. The stationary pair density relative to \(\nu\) is
\[
p_{\lambda,f}(x,y)=\int h_\lambda(t;x,y)f(t)\,dt,
\]
where \(h_\lambda(t)\) is the Gaussian pair density with cross covariance \(\operatorname{diag}(e^{-\lambda_i t})\). Every parameter has both pair marginals equal to \(\pi\).

Fix \(0\lt \tau_0\lt \tau_1\lt \infty\). Assume that \(f\) is a smooth probability density, positive on \((\tau_0,\tau_1)\) and zero outside \([\tau_0,\tau_1]\). Retain the sufficient condition
\[
\tau_1\min_i\lambda_i>\log3. \tag{S1}
\]
For any fixed finite integer \(M\ge0\), suppose that the first \(M\) clock moments are provided exactly, in addition to mass. Legal nuisance directions include
\[
\mathcal H_M=\left\{h\in C_c^\infty((\tau_0,\tau_1)):
\int t^j h(t)f(t)\,dt=0,\quad j=0,\ldots,M\right\}.
\]
The path \(f_\delta=f(1+\delta h)\) is positive for sufficiently small \(|\delta|\), is smooth, and preserves these moments exactly. Its observed pair score is
\[
(\mathcal T_f h)(x,y)=\mathbb E[h(T)\mid X=x,Y=y].
\]
Let \(\mathcal N_M\) be the closure of these scores in \(L^2_0(P_{\lambda,f})\). For a drift direction \(v\in\mathbb R^d\), let \(s_v\) be the ordinary pair score with \(f\) fixed and define
\[
\mathcal I_{\rm eff}(v)=\inf_{u\in\mathcal N_M}
\|s_v-u\|_{L^2(P_{\lambda,f})}^2. \tag{S2}
\]
This definition concerns the actual mixed pair experiment. Section S.4 transfers the information obstruction to a dependent stationary path.

The scores exist in quadratic mean. The complete-data density relative to \(dt\,\nu\) is \(f(t)h_\lambda(t;x,y)\). On the compact positive time interval, its Gaussian covariance and first two parameter derivatives are uniformly nondegenerate and bounded in a sufficiently small parameter neighborhood. The first and second derivatives of the square root are polynomials in \((x,y)\) times Gaussian square roots, with uniformly integrable squared envelopes. This proves differentiation in \(L^2\) by Gaussian integration. The factor \(1+\delta h\) has bounded derivatives and stays positive. Marginalization preserves quadratic-mean differentiability; the marginalized score is the conditional expectation of the complete-data score. Equivalently, integrate over each time fibre and differentiate the norm of its square-root density in the fibre Hilbert space.

## S.2. Exact information-rank classification

Define the integer resonance lattice
\[
\mathcal L(\lambda)=\{z\in\mathbb Z^d:z\cdot\lambda=0\}.
\]

**Theorem S1 (spectral information).** Under the stated assumptions, for every finite \(M\) and every direction \(v\),
\[
\mathcal I_{\rm eff}(v)=0
\quad\Longleftrightarrow\quad
z\cdot v=0\ \text{for all }z\in\mathcal L(\lambda). \tag{S3}
\]
Consequently,
\[
\operatorname{rank} I_{\rm eff}
=d-\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
\{\lambda_1,\ldots,\lambda_d\}. \tag{S4}
\]
The information restricted to the normalized slice \(\sum_i\lambda_i=d\) has the same rank. In particular, it is zero in every spectral direction for rationally independent eigenvalues, and is positive definite on the normalized slice when all eigenvalues are commensurable. The conclusion holds even when any fixed finite number of clock moments is known exactly.

Positive information here is not an assertion that an efficient estimator has been constructed. Condition (S1) is retained as a sufficient analytic hypothesis; no necessity statement about long gaps is made.

### S.2.1. Orthogonality imposes a polynomial conditional mean

Take \(g\in L^2_0(P)\) perpendicular to \(\mathcal N_M\) and put
\[
q_g(t)=\int g(x,y)h_\lambda(t;x,y)\,\nu(dx,dy).
\]
Conditional Jensen gives \(q_g\in L^2(F)\). Smooth compactly supported functions satisfying the moment constraints are dense in the orthogonal complement of \(\operatorname{span}\{1,t,\ldots,t^M\}\) in \(L^2(F)\). Indeed, approximate any element of this complement by smooth compactly supported functions. Choose \(M+1\) small smooth bumps around distinct interior times. After positive normalization, their moment matrix tends to a Vandermonde matrix as their supports shrink, and is therefore invertible for fixed sufficiently small supports. Correct the moment errors by a linear combination of these fixed bumps. The coefficients, and hence the correction in \(L^2(F)\), tend to zero. Orthogonality now implies
\[
q_g(t)=P_g(t)\quad F\text{-almost everywhere},\qquad
\deg P_g\le M. \tag{S5}
\]

### S.2.2. Weighted Gaussian bounds and analytic continuation

For a Gaussian pair with singular values of its cross covariance at most \(r\lt 1\), its density \(h\) relative to \(\nu\) obeys
\[
h(x,y)\ge\exp\left[-\frac{r}{2(1-r)}
(|x|^2+|y|^2)\right].
\]
To prove this, diagonalize the cross covariance by separate orthogonal transformations of the two states. Bound each cross product below by minus half the corresponding sum of squares, and use that the determinant prefactor is at least one.

By (S1), choose \(b\in(\tau_0,\tau_1)\) with \(r_b=e^{-b\min_i\lambda_i}\lt 1/3\). Set \(S=|x|^2+|y|^2\) and \(\eta=\mathbb P(T\ge b)>0\). For any \(\beta\) satisfying
\[
\frac{r_b}{2(1-r_b)}\lt \beta\lt 
\frac{1-r_b}{2(1+r_b)}, \tag{S6}
\]
integration over \(T\ge b\) gives \(p\ge\eta e^{-\beta S}\). The interval in (S6) is nonempty exactly when \(r_b\lt 1/3\). A Gaussian integral gives
\[
\int |h_\lambda(t)|^2e^{\beta S}\,d\nu\lt \infty,
\qquad t\ge b,
\]
because the smallest quadratic-form coefficient is
\((1-r_b)/(1+r_b)-2\beta>0\). The same integrability holds in small complex neighborhoods of the real covariance parameters, including multiplication by any fixed polynomial in \((x,y)\). Thus \(h_\lambda(t)\), its parameter derivatives, and their pairings with \(g\) are real analytic for \(t>b\), in the weighted Hilbert space \(L^2(\nu/p)\). Dominated Gaussian integration also gives \(h_\lambda(t)\to1\) there as \(t\to\infty\), so \(q_g(t)\) has a finite limit.

On \((b,\tau_1)\), positivity of \(f\), (S5), and analytic uniqueness imply \(q_g(t)=P_g(t)\). Analytic continuation extends this identity to all \(t>b\). A polynomial with a finite limit at infinity is constant. Its \(F\)-average is \(\mathbb E_Pg=0\), so
\[
q_g(t)=0\quad(t>b). \tag{S7}
\]

Parameter-derivative pairings must also be analytic near every actual interior clock time \(c\). Let \(\Sigma_c\) denote the complete Gaussian pair covariance. Its determinant and inverse depend continuously on time. Integrate over a small interval around \(c\), where \(f>0\); for sufficiently small \(\varepsilon>0\) this gives
\[
p\ge c_\varepsilon h_\lambda(c)e^{-\varepsilon S}
\quad\text{for some }c_\varepsilon>0.
\]
For covariance parameters in a sufficiently small complex neighborhood of those at \(c\), the square modulus of the density or any fixed derivative, divided by this lower bound, is dominated by an integrable Gaussian times a polynomial. This proves local \(L^2(\nu/p)\) analyticity. Overlapping neighborhoods along the connected interval \((\tau_0,\tau_1)\) connect to the large-time region. A parameter-derivative pairing that vanishes for \(t>b\) therefore vanishes on the entire interior support. Boundary points have zero \(F\)-mass.

### S.2.3. Resonance groups characterize the nullspace

Write \(h_k=\operatorname{He}_k/\sqrt{k!}\), \(H_n(x)=\prod_i h_{n_i}(x_i)\), and \(F_n(x,y)=H_n(x)H_n(y)\), for \(n\in\mathbb N_0^d\). Mehler's identity gives, for sufficiently large \(t\),
\[
h_\lambda(t;x,y)=\sum_{n\in\mathbb N_0^d}
e^{-(n\cdot\lambda)t}F_n(x,y). \tag{S8}
\]
This series converges absolutely in \(L^2(\nu/p)\), and may be differentiated in each \(\lambda_i\). For a direct justification, treat the correlations as independent complex variables. The Gaussian formula is analytic and bounded in that Hilbert space on a sufficiently small polydisc about zero, by (S6). Cauchy's coefficient estimate gives \(\|F_n\|_{L^2(\nu/p)}\le C R^{-|n|}\) for some \(R>0\). This proves absolute convergence of both (S8) and its differentiated series, which has the extra factor \(t|n\cdot v|\), at sufficiently large times.

Let \(b_n=\int gF_n\,d\nu\). Since \(n\cdot\lambda\ge\lambda_{\min}|n|\), the exponent set \(\{n\cdot\lambda\}\) is locally finite. Grouping equal exponents in (S7) gives
\[
\sum_c B_c e^{-ct}=0,\qquad
B_c=\sum_{n\cdot\lambda=c}b_n.
\]
Every \(B_c\) is zero. To see this, order the exponents increasingly, divide by the smallest remaining exponential, and let \(t\to\infty\). The higher terms tend to zero by dominated convergence using absolute summability at a fixed large time. Repeat for each exponent.

If \(v\) annihilates \(\mathcal L(\lambda)\), then \(n\cdot v\) has a common value \(v_c\) whenever \(n\cdot\lambda=c\). Consequently,
\[
\int g\,\partial_v h_\lambda(t)\,d\nu
=-t\sum_c v_c B_c e^{-ct}=0
\]
at large times. The local analytic argument in Section S.2.2 extends this to every interior clock time. Integrating against \(f\) yields \(\langle g,s_v\rangle_P=0\). It holds for every \(g\perp\mathcal N_M\), so the Hilbert-space double-orthogonal-complement theorem gives \(s_v\in\mathcal N_M\), and \(\mathcal I_{\rm eff}(v)=0\).

### S.2.4. Each resonance supplies positive information

Conversely, let \(z\in\mathcal L(\lambda)\) satisfy \(z\cdot v\ne0\). Write \(z=n-m\) using its positive and negative integer parts. Their common exponent \(c=n\cdot\lambda=m\cdot\lambda\) is strictly positive. The polynomial statistic
\[
G_z(X,Y)=H_n(X)H_n(Y)-H_m(X)H_m(Y)
\]
has conditional mean zero at every time, hence is centered and orthogonal to every clock score. Its drift-score pairing is
\[
\langle G_z,s_v\rangle_P
=-(z\cdot v)\mathbb E[T e^{-cT}]\ne0. \tag{S9}
\]
Thus Cauchy--Schwarz gives
\[
\mathcal I_{\rm eff}(v)\ge
\frac{(z\cdot v)^2\{\mathbb E[T e^{-cT}]\}^2}
{\mathbb E[G_z^2]}>0. \tag{S10}
\]
Both marginals are Gaussian, so the denominator is finite; for example hypercontractivity gives \(\mathbb E[G_z^2]\le2(9^{|n|}+9^{|m|})\). This proves (S3). The rational linear map \(z\mapsto z\cdot\lambda\) has kernel dimension \(d-\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{\lambda_i\}\), and the real span of its integer kernel has the same dimension. This proves (S4). Finally the information nullspace contains \(\lambda\), which is transverse to \(\sum_i v_i=0\). Intersecting with this hyperplane decreases both ambient and null dimensions by one, and preserves the rank. \(\square\)

**Corollary S2 (two-dimensional rational boundary).** For \(\lambda=(1,\theta)\), information for \(\theta\) is zero at irrational \(\theta\) and strictly positive at positive reduced rationals \(\theta=p/q\). In the rational case a witness is
\[
h_p(X_1)h_p(Y_1)-h_q(X_2)h_q(Y_2),
\]
with score pairing of magnitude \(q\mathbb E[T e^{-pT}]\). The sufficient condition remains \(\tau_1\min(1,\theta)>\log3\). This does not provide a uniform parametric-rate procedure on a neighborhood containing irrational values; Section S.4 excludes such uniformity.

## S.3. Nonreversible rotation and dissipation

In dimension two take \(A=aI+\omega J\), \(D=aI\), \(C=I\), with known \(a>0\), \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), and \(\omega\ne0\). Keep the same clock assumptions and any finite exact clock-moment calibration, replacing (S1) by \(a\tau_1>\log3\).

**Theorem S3 (rotational information obstruction).** The efficient pair information for \(\omega\) is zero even with \(a\) fixed. The dissipation \(\sigma=2\omega^2/a\) has nonzero derivative and the corresponding local information obstruction.

**Proof.** Sections S.2.1--S.2.2 apply to this covariance curve too. In two-dimensional Hermite chaos of degree \(m\), rotations decompose into the \(m+1\) characters \(k=-m,-m+2,\ldots,m\). This follows by complexifying homogeneous polynomials in \(x_1+ix_2\) and \(x_1-ix_2\); Hermite chaos is an equivariant copy of that symmetric-power representation. The Mehler density has an absolutely convergent expansion
\[
h(t,\theta)=\sum_{m\ge0}e^{-am t}\mathcal H_m(\theta),
\]
where each \(\mathcal H_m\) is a polynomial in the two states and a finite trigonometric polynomial in \(\theta\). Pair with any nuisance-orthogonal \(g\) to obtain
\(q_g(t)=\sum_m e^{-am t}P_m(\omega t)=0\) at large times. The coefficient bounds are uniformly geometric, as in Section S.2.3. The constant \(P_0\) is zero. After removing all lower degrees, the remainder bound implies \(P_m(\omega t)\to0\) as \(t\to\infty\). For every angle \(\theta\), since \(\omega\ne0\), there is a sequence \(t_j\to\infty\) with \(\omega t_j=\theta\) modulo \(2\pi\). Hence \(P_m\) is identically zero. All its angular derivatives vanish, and
\[
\int g\,\partial_\omega h(t,\omega t)\,d\nu
=t\sum_m e^{-am t}P_m'(\omega t)=0
\]
at large times. Local analytic continuation and integration against \(f\) give \(\langle g,s_\omega\rangle_P=0\). The same closed-subspace argument proves the claim. The complete-data Gaussian information for \(\omega\), averaged over the initial state, is
\(2t^2e^{-2at}/(1-e^{-2at})\), finite on the positive compact time interval; quadratic-mean differentiability follows as above. The proof and conclusion here do not cover \(\omega=0\). \(\square\)

## S.4. Uniform risk on one dependent stationary path

Use \(H^2(P,Q)=\int(\sqrt p-\sqrt q)^2\). If kernels \(K,L\) have the same stationary law \(\pi\), define the positive operator
\[
(Su)(x)=\int\sqrt{k(x,y)l(x,y)}u(y)\,dy.
\]
Row Cauchy--Schwarz gives \(S1\le1\); column Cauchy--Schwarz and stationarity give \(\pi S\le\pi\) as measures. The affinity of the length-\(n\) stationary paths is \(\pi S^n1\). Telescoping therefore yields
\[
1-\pi S^n1=\sum_{j=0}^{n-1}\pi S^j(1-S1)
\le n\pi(1-S1),
\]
and
\[
H^2(P^{(n)}_{\rm path},Q^{(n)}_{\rm path})
\le n H^2(P_{\rm pair},Q_{\rm pair}). \tag{S11}
\]

**Theorem S4 (failure of a uniform parametric risk bound).** Fix a zero-information direction \(v\) of Theorem S1, or the rotation direction of Theorem S3. Require \(v\) to be admissible in the actual parameter space; on the trace-normalized slice this means \(\sum_i v_i=0\). Take a sufficiently small fixed drift neighborhood containing this direction and the fixed clock neighborhood
\[
\mathcal F_M(f)=\left\{f':\ \tfrac12\le f'/f\le\tfrac32
\text{ on }(\tau_0,\tau_1),\quad
\int t^j f'(t)\,dt=\int t^j f(t)\,dt, j=0,\ldots,M\right\},
\]
where smooth positive densities with the same support suffice. Let the target \(\psi\) depend only on the drift parameters, namely \(\psi(\lambda)\) or \(\psi(\omega)\), and be differentiable with \(\dot\psi(v)\ne0\). For the minimax squared risk \(R_n\) over these fixed neighborhoods, using all \(n\) stationary transitions,
\[
\liminf_{n\to\infty} nR_n=+\infty. \tag{S12}
\]

**Proof.** For each fixed \(D>0\), zero information supplies \(h\in\mathcal H_M\) with \(\|s_v+\mathcal T_fh\|_P\le1/(8D)\). Algebraic sums of legal smooth directions are legal, so closure of their span is enough. Set \(\delta_n=D/\sqrt n\); perturb the drift by \(\delta_n v\) and set \(f_{\delta_n}=f(1+\delta_n h)\). For all sufficiently large \(n\), both alternatives belong to the fixed neighborhoods, have the same stationary marginal, and preserve all calibrated moments exactly. Quadratic-mean differentiability gives
\[
H^2(P_\delta,P_0)
=\frac{\delta^2}{4}\|s_v+\mathcal T_f h\|_P^2+o(\delta^2).
\]
By (S11), the path Hellinger distance and hence its total variation distance are less than \(1/4\) for all sufficiently large \(n\). The target separation is \(\dot\psi(v)D/\sqrt n+o(n^{-1/2})\). Assigning each estimate to the nearer of the two targets gives the two-point squared-risk bound \(\Delta^2(1-\operatorname{TV})/8\). Consequently \(\liminf nR_n\ge c\dot\psi(v)^2D^2\) for an absolute \(c>0\). Since \(D\) is arbitrary while the risk class remains fixed, (S12) follows. Independent estimator randomization adds a common seed and leaves the lower bound unchanged. \(\square\)

This is a uniform minimax conclusion. It does not describe every pointwise estimator, and does not determine an exact slower drift rate. The direction and calibrated moment constraints stay fixed throughout. For rotation, it applies to \(\sigma=2\omega^2/a\) whenever \(\omega\ne0\).

## S.5. Scope and relation to recovery

The known-clock \(n^{-1}\) squared-risk conclusion need not survive an arbitrary unknown clock even if finitely many clock moments are supplied exactly. Theorem S1 specifies the exceptional directions by a resonance lattice; Theorem S3 gives a dissipative nonreversible example. The logarithmic recovery theorem in Part Q supplies a constructive upper bound on a compact class that can overlap this information-obstruction class. Positive short-gap mass and a sufficiently large upper support endpoint are compatible.

The matching logarithmic lower bound of Part Q is for the clock component and joint loss, without imposed physical-time moment calibration. It is not a matching logarithmic drift lower bound with such calibration. No assertion here covers unknown support, noisy observations, hidden state coordinates, state-dependent gaps, or unknown stationary covariance in the new quantitative theorem.

Hermite expansions, analytic uniqueness, nuisance tangent geometry, and two-point testing are established methods. Identifiable models with zero information, and slow estimation of mixing laws, are not new general statistical principles; the specific classifications and coupled inverse bounds must be evaluated against [I96, I99, B11, WY20].

# R. Radial localization without a positive minimum sampling gap

This part proves an upper bound for a known unshifted exponential clock. No matching minimax lower bound or general-Gamma phase diagram is asserted.

## Main theorem

**Theorem R1.** Fix a known clock rate \(\lambda>0\) and a compact damping interval \(0\lt a_-\le a_+\lt \infty\). Let

\[
B_{a,\omega}=aI+\omega J,\quad D=aI,\quad C=I,
\qquad T_j\stackrel{\mathrm{iid}}\sim\operatorname{Exp}(\lambda),
\]

and observe a stationary path \(Y_0,\ldots,Y_n\) with all realized sampling gaps discarded. The frequency belongs to the known band \([\Omega,2\Omega]\); damping \(a\) may be unknown anywhere in the stated compact interval. There are constants \(C,\Omega_0\) depending only on \(\lambda,a_-,a_+\) and measurable estimators \(\widehat a,\widehat\omega,\widehat\sigma=2\widehat\omega^2/\widehat a\) such that for every \(\Omega\ge\Omega_0\) and \(n\ge1\),

\[
\sup_{a\in[a_-,a_+],\;\omega\in[\Omega,2\Omega]}
\mathbb E_{a,\omega}\left|\frac{\widehat\sigma}{2\omega^2/a}-1\right|^2
\le C\frac{\Omega^{3/2}}{n}.
\tag{R1}
\]

Consequently fixed relative accuracy \(\rho>0\) and failure probability \(\delta>0\) require at most \(C\Omega^{3/2}/(\rho^2\delta)\) transitions. This improves the \(O(\Omega^2)\) cross-moment upper bound for the unshifted exponential clock, and proves that the shifted-Erlang \(\Theta(\Omega^2)\) conclusion for shape one cannot simply be extended unchanged to zero minimum gap. **A matching \(\Omega^{3/2}\) lower bound has not been established here.**

The estimator uses a frequency-band-dependent but observable radial localization. It does not use realized gaps, latent short-gap labels, independent pairs, or increasing sampling intensity.

## R.1. A pair statistic and its exact conditional formulas

Write \(Z_j=(Y_{j,1}+iY_{j,2})/\sqrt2\), so stationary \(Z_j\) has standard proper complex Gaussian law, \(\mathbb E|Z_j|^2=1\). Define

\[
R_j=Z_{j+1}\overline Z_j,\qquad
\Delta_j=|Z_{j+1}|^2-|Z_j|^2,\qquad
H_{h,j}=R_j\exp(-|\Delta_j|/h).
\tag{R2}
\]

For a fixed gap \(t\), put \(r=e^{-at}\), \(c=re^{-i\omega t}\) and \(b=\sqrt{1-r^2}\). The sign of the phase follows the manuscript's rotation convention; only the real part will be used. For \(A=|Z_j|^2\), \(B=|Z_{j+1}|^2\), the conditional Gaussian identity is

\[
\mathbb E[\exp(sA+uB)\mid T=t]
=\{1-s-u+b^2su\}^{-1}.
\tag{R3}
\]

Direct Gaussian differentiation, or differentiating the determinant before setting the diagonal arguments, gives

\[
\begin{aligned}
\mathbb E[e^{iv(B-A)}\mid t]&=(1+b^2v^2)^{-1},\\
\mathbb E[R_j e^{iv(B-A)}\mid t]&=c(1+b^2v^2)^{-2},\\
\mathbb E[AB e^{iv(B-A)}\mid t]
&=b^2(1+b^2v^2)^{-2}
 +2r^2(1+b^2v^2)^{-3}.
\end{aligned}
\tag{R4}
\]

The inverse Fourier densities of \((1+b^2v^2)^{-2}\) and \((1+b^2v^2)^{-3}\) are

\[
k_{2,b}(d)=\frac{1+|d|/b}{4b}e^{-|d|/b},\qquad
k_{3,b}(d)=\frac{3+3|d|/b+(|d|/b)^2}{16b}e^{-|d|/b}.
\tag{R5}
\]

Integrating the second identity against \(e^{-|d|/h}\) yields the exact mean

\[
\mathbb E[H_{h,j}\mid t]
=c\,g(b/h),\qquad
g(z)=\frac{1+z/2}{(1+z)^2}
=\frac12\left[\frac1{1+z}+\frac1{(1+z)^2}\right].
\tag{R6}
\]

Both densities in (R5) attain their maxima at zero. Their combination in the last identity of (R4) has maximum

\[
\frac{b^2}{4b}+\frac{6r^2}{16b}
=\frac{2+r^2}{8b}\le\frac{3}{8b}.
\]

Since \(\int_{\mathbb R}e^{-2|d|/h}\,dd=h\),

\[
\mathbb E[|H_{h,j}|^2\mid t]\le\frac{3h}{8\sqrt{1-e^{-2at}}}.
\tag{R7}
\]

For exponential gaps this integrates to

\[
\mathbb E|H_{h,j}|^2
\le\frac{3h}{8}M(a),\qquad
M(a)=\frac{\lambda}{2a}
B\!\left(\frac{\lambda}{2a},\frac12\right)\lt \infty.
\tag{R8}
\]

Equivalently, \(M(a)=\int_0^\infty\lambda e^{-\lambda t}(1-e^{-2at})^{-1/2}\,dt\). Uniformly over the compact damping interval, \(M(a)\le M(a_-)\).

Thus localization reduces the pair second moment by a factor \(h\); it is not merely a transformation of an unlocalized cross-moment with unchanged variance.

## R.2. An exact positive mixture and uniformly stable inversion

Let \(U>0\) have probability density

\[
q(u)=\tfrac12(1+u)e^{-u}.
\]

Given \(U=u\), let \(V>0\) have density

\[
\ell_u(v)=\frac{u}{2\sqrt\pi}v^{-3/2}
\exp[-u^2/(4v)].
\tag{R9}
\]

The Gaussian integral identity gives \(\mathbb E[e^{-zV}\mid U=u]=e^{-u\sqrt z}\) for \(z\ge0\). This identity can be checked by the substitution \(w=u/(2\sqrt v)\) and the standard integral of \(\exp[-w^2-zu^2/(4w^2)]\); alternatively differentiation in \(z\) and its value at zero prove it. Therefore

\[
g(\sqrt z)=\mathbb E e^{-zV}.
\tag{R10}
\]

Set \(h=\Omega^{-1/2}\). Given \(V\), let \(N_\Omega\) be Poisson with mean \(\Omega V\). This auxiliary integer is part of the deterministic mathematical representation of the known expectation; it is not sampled by or observed in the experiment. The probability generating function gives, for every \(t\ge0\),

\[
g\!\left(\sqrt{\Omega(1-e^{-2at})}\right)
=\mathbb E e^{-\Omega V(1-e^{-2at})}
=\mathbb E e^{-2aN_\Omega t}.
\tag{R11}
\]

Fubini is legitimate for the complex mean because the absolute integrand is bounded by the exponential clock density. Combining (R6) and (R11),

\[
\mathbb E_{a,\omega}H_{h,j}
=\lambda\,\mathbb E\frac1{L_a(N_\Omega)+i\omega},
\qquad L_a(k)=\lambda+a+2ak.
\tag{R12}
\]

In particular the known real mean function is

\[
m_\Omega(a,\omega)
=\lambda\,\mathbb E
\frac{L_a(N_\Omega)}{L_a(N_\Omega)^2+\omega^2}.
\tag{R13}
\]

It is continuous and strictly decreasing in \(\omega>0\), with

\[
-\partial_\omega m_\Omega(a,\omega)
=2\lambda\omega\,\mathbb E
\frac{L_a(N_\Omega)}{[L_a(N_\Omega)^2+\omega^2]^2}>0.
\tag{R14}
\]

The derivatives pass through the expectation by their elementary uniform bounds for \(\omega\) away from zero.

For an explicit uniform derivative lower bound, let \(p=\mathbb P(2\le V\le3)>0\). Conditional Chebyshev and \(\mathbb E[N_\Omega\mid V]=\Omega V\), \(\operatorname{Var}(N_\Omega\mid V)=\Omega V\) show, whenever \(\Omega\ge6\),

\[
\mathbb P(\Omega\le N_\Omega\le4\Omega)\ge p/2.
\tag{R15}
\]

Indeed on \(V\in[2,3]\) failure of the displayed event requires deviation of at least \(\Omega\), and its conditional probability is at most \(3/\Omega\). The interval endpoints need no integer assumption.

On this event, uniformly for \(a\in[a_-,a_+]\), \(\Omega\ge1\),

\[
2a_-\Omega\le L_a(N_\Omega)\le K\Omega,
\qquad K=\lambda+9a_+.
\]

Hence for \(\omega\in[\Omega,2\Omega]\),

\[
-\partial_\omega m_\Omega(a,\omega)
\ge c_0\Omega^{-2},\qquad
c_0=\frac{2\lambda a_-p}{(K^2+4)^2}>0.
\tag{R16}
\]

If a fully elementary numerical bound is wanted, restrict (R9) further to \(U\in[1,2]\) and \(V\in[2,3]\). Then

\[
p\ge\frac{3e^{-1}-4e^{-2}}2
\frac{e^{-1/2}}{2\sqrt\pi\,3^{3/2}}>0.
\tag{R17}
\]

The auxiliary law of \(N_\Omega\) is independent of \(a\). Since \(1+2k=(L_a(k)-\lambda)/a\le L_a(k)/a\), differentiation of (R13) also gives

\[
|\partial_a m_\Omega(a,\omega)|
\le\frac\lambda a\mathbb E
\frac{L_a(N_\Omega)}{L_a(N_\Omega)^2+\omega^2}
\le\frac{\lambda}{2a_-\omega}
\le\frac{\lambda}{2a_-\Omega}.
\tag{R18}
\]

No unproved asymptotic Fourier approximation is needed for either (R16) or (R18).

## R.3. Controlling one dependent path

At deterministic time \(t\), the centered OU Markov operator in stationary \(L^2(\pi)\) has norm at most \(e^{-at}\); the rotational part acts unitarily and does not change this bound. Mixing over the exponential gap implies

\[
\|K_{a,\omega}\|_{L^2_0\to L^2_0}
\le\frac\lambda{\lambda+a}
\le q_*:=\frac\lambda{\lambda+a_-}\lt 1.
\tag{R19}
\]

For any square-integrable centered pair statistic \(F(Y_j,Y_{j+1})\), forward and reverse stationary conditional expectations have \(L^2\) norms no greater than \(\|F\|_2\). Conditioning at the intervening endpoints and using (R19) gives

\[
|\operatorname{Cov}(F_0,\overline{F_k})|
\le q_*^{k-1}\mathbb E|F_0|^2,\qquad k\ge1.
\]

Therefore

\[
\mathbb E\left|\frac1n\sum_{j=0}^{n-1}F_j\right|^2
\le\frac{1+2/(1-q_*)}{n}\mathbb E|F_0|^2.
\tag{R20}
\]

This is the manuscript's standard pair-average covariance argument, with the \(h\)-dependent second moment retained. Centering cannot increase variance. By (R8), the real localized average

\[
\widehat m=\frac1n\sum_{j=0}^{n-1}\operatorname{Re}H_{h,j}
\]

satisfies uniformly

\[
\mathbb E|\widehat m-m_\Omega(a,\omega)|^2
\le C_1\frac{h}{n}.
\tag{R21}
\]

## R.4. Known damping estimator

For known \(a\), project \(\widehat m\) onto \([m_\Omega(a,2\Omega),m_\Omega(a,\Omega)]\), then invert the strictly decreasing known function to obtain \(\widehat\omega\in[\Omega,2\Omega]\). Projection is 1-Lipschitz with respect to any point of that interval. The mean value theorem and (R16) give

\[
|\widehat\omega-\omega|
\le c_0^{-1}\Omega^2
|\widehat m-m_\Omega(a,\omega)|.
\]

Since both frequencies lie in the prescribed band,

\[
\left|\frac{\widehat\omega^2}{\omega^2}-1\right|
\le\frac4\Omega|\widehat\omega-\omega|.
\]

Equations (R21) and \(h=\Omega^{-1/2}\) prove (R1) for known damping.

## R.5. Unknown damping on a fixed positive compact interval

Set \(V_j=|Z_j|^2-1\). The radial conditional eigenfunction identity gives

\[
s(a):=\mathbb E[V_jV_{j+1}]
=\mathbb E e^{-2aT}=\frac\lambda{\lambda+2a}.
\tag{R22}
\]

The squared pair statistic has expectation at most nine: by Cauchy-Schwarz and identical stationary marginals,

\[
\mathbb E[V_j^2V_{j+1}^2]
\le\sqrt{\mathbb E V_j^4\mathbb E V_{j+1}^4}=9,
\]

because \(|Z_j|^2\) is unit-mean exponential. Apply (R20), project the empirical radial average onto \([s(a_+),s(a_-)]\), and invert \(s\). Since \(|s'(a)|=2\lambda/(\lambda+2a)^2\) is bounded below on the compact interval, the resulting estimator obeys

\[
\mathbb E|\widehat a-a|^2\le C_2/n,
\qquad \widehat a\in[a_-,a_+].
\tag{R23}
\]

No independence from the localized average is required.

Now project \(\widehat m\) onto the range of \(m_\Omega(\widehat a,\cdot)\) over the known frequency band and invert, giving \(\widehat\omega\). Comparing to the value at the true frequency **with the estimated damping fixed**, (R16)-(R18) give

\[
|\widehat\omega-\omega|
\le c_0^{-1}\Omega^2\left[
|\widehat m-m_\Omega(a,\omega)|
 +\frac{\lambda}{2a_-\Omega}|\widehat a-a|
\right].
\tag{R24}
\]

Define \(\widehat\sigma=2\widehat\omega^2/\widehat a\). Both dampings lie in a positive compact interval and both frequencies lie in \([\Omega,2\Omega]\). Consequently

\[
\left|\frac{\widehat\sigma}{2\omega^2/a}-1\right|
\le C_3\left[\frac{|\widehat\omega-\omega|}{\Omega}
+|\widehat a-a|\right].
\]

Squaring, taking expectations, and applying (R21), (R23), and (R24) yields

\[
\mathbb E\left|\frac{\widehat\sigma}{2\omega^2/a}-1\right|^2
\le C_4\left(\frac{\Omega^2h}{n}+\frac1n\right)
\le C_5\frac{\Omega^{3/2}}n
\]

for \(\Omega\ge1\), which proves the theorem.

## Scope

- Closed: an explicit observable estimator with uniform relative MSE \(O(\Omega^{3/2}/n)\) for unshifted exponential sampling; damping may be unknown on a fixed positive compact interval.
- Closed: exact localization identities, a positive mixed-Poisson representation giving global monotonicity, explicit derivative control, and the dependent-path variance proof.
- Consequence: no unchanged \(\Theta(\Omega^2)\) extension of the shifted-shape-one theorem can hold for this unshifted clock and the same complete-path experiment.
- Open: matching full-data lower bound, optimal rate for general Gamma shapes, an arbitrary clock-class law, unknown clock, unknown stationary covariance, measurement noise, and general multivariate drift. None is implied by this theorem.
The literature comparison in Section 2 and the bibliography has finite scope and does not certify global priority.

# References for Parts Q, S, and R

[I99] Hemant Ishwaran. *Information in semiparametric mixtures of exponential families*. The Annals of Statistics **27**(1), 159–177 (1999). [DOI: 10.1214/aos/1018031106](https://doi.org/10.1214/aos/1018031106). The author-hosted full text was available; the comparison used Condition C1, Lemmas 1–2, Theorem 3, and the tangent-space density proof. The identification theorem proof was not independently audited.

[I96] Hemant Ishwaran. *Identifiability and rates of estimation for scale parameters in location mixture models*. The Annals of Statistics **24**, 1560–1571 (1996). [DOI: 10.1214/aos/1032298284](https://doi.org/10.1214/aos/1032298284). The comparison used the abstract and primary author-PDF passages on pages 1562 and 1571. Full text extraction was incomplete; no claim is made to have checked every theorem or an exact finite-equality calibration result there.

[WY20] Yihong Wu and Pengkun Yang. *Optimal estimation of Gaussian mixtures via denoised method of moments*. The Annals of Statistics **48**(4), 1981–2007 (2020). [DOI: 10.1214/19-AOS1873](https://doi.org/10.1214/19-AOS1873). [Author manuscript](https://arxiv.org/abs/1807.07237). The comparison used the moment-identification and Wasserstein sections, including Lemma 4, Propositions 1–2, and the compact unrestricted-mixture result, Theorem 5, Proposition 8, and Lemma 24 in the accessed version. No claim is made to have audited all its proofs.

[B11] Denis Belomestny. *Statistical inference for time-changed Lévy processes via composite characteristic function estimation*. The Annals of Statistics **39**(4), 2205–2242 (2011). [DOI: 10.1214/11-AOS901](https://doi.org/10.1214/11-AOS901). [Author manuscript](https://arxiv.org/abs/1003.0275). The comparison used Section 2.3 and Sections 4.2–4.5, particularly Theorems 4.7 and 4.9 and Corollary 4.11. Its cited minimax lower theorem concerns Lévy-measure estimation with a known clock; it is not treated as a joint unknown-clock lower theorem.

[GL19] Weiwei Guo and Lingfei Li. *Parametric inference for discretely observed subordinate diffusions*. Statistical Inference for Stochastic Processes **22**, 77–110 (2019). [DOI: 10.1007/s11203-017-9165-5](https://doi.org/10.1007/s11203-017-9165-5). [Author manuscript](https://arxiv.org/abs/1706.05486). The comparison used the spectral setup, Theorem 2.1, and Corollary 2.1 in an accessible later author revision; the proofs and equivalence to the journal revision were not independently audited.

[BP18] Denis Belomestny and Vladimir Panov. *Semiparametric estimation in the normal variance-mean mixture model*. Statistics (2018). [DOI: 10.1080/02331888.2018.1425865](https://doi.org/10.1080/02331888.2018.1425865). [Author manuscript](https://arxiv.org/abs/1705.07578). The comparison used the model and Theorem 2.1; later density-estimation proofs were not audited.

[T15] Mathias Trabs. *Information bounds for inverse problems with application to deconvolution and Lévy models*. Annales de l'Institut Henri Poincaré, Probabilités et Statistiques **51**(4), 1620–1650 (2015). [DOI: 10.1214/14-AIHP627](https://doi.org/10.1214/14-AIHP627). The abstract and introduction were checked for the general score-operator framework. No specific OU theorem or non-overlap claim is inferred from that reading extent.

The numbered references in Appendix A retain their original local numbering and reading-scope notes. None of the bibliographic comparisons is a proof of global novelty or a statement of external peer-review acceptance for this manuscript.

# Appendix A. Known-clock identification and information complexity

The following self-contained part preserves the original known-clock results and proofs. Its Sections 1–8, equation numbers, theorem numbers, abstract, and references are local to Appendix A. Its known-clock assumptions do not govern Parts Q or S.


## Abstract

We study stationary, fully observed Ornstein-Uhlenbeck diffusions sampled at independent positive random intervals whose distribution is known but whose realized values are discarded. In every fixed dimension at least two, the complete stationary pair law identifies all stable strictly elliptic models exactly when the clock support is not contained in an additive lattice through the origin. We strengthen this population classification to infinitesimal identification: on every compact parameter set, some finite collection of pair moments is a bi-Lipschitz embedding and yields uniform squared-error risk of order $n^{-1}$, with a matching lower bound when the set contains a local parameter ball. Nevertheless, a single known smooth clock can have aliases at every prescribed finite polynomial order, with different alias families at different orders. The clock can have any prescribed positive mean and arbitrarily small positive timing variance; its necessary transition-polynomial order on a frequency band has an explicit lower bound of order $\Omega/(\log\Omega)^2$. For any absolutely continuous clock, unbounded rotational frequencies cause complete finite-path laws to coalesce in total variation, precluding uniform recovery and finite honest upper confidence endpoints over the unrestricted class. For each fixed shifted-Erlang clock $t_0+\operatorname{Gamma}(m,\lambda)$ with $t_0>0$, we obtain the matching full-data sample-complexity law $n_*(\Omega)=\Theta(\Omega^{2m})$ for fixed relative accuracy of dissipation on $[\Omega,2\Omega]$. A weighted chi-square bound gives the lower bound; an explicit empirical cross-moment estimator attains it. These results separate full-law identification, finite-order information, regular recovery on bounded classes, and the cost of extending those classes. The minimum-gap condition and known-clock, full-state observation assumptions are retained throughout the corresponding statements.

## 1. Information retained by random sampling

Random sampling and aliasing have a long history. Shapiro and Silverman [1] studied recovery from the covariance sequence of randomly sampled noise. Srivastava and Sengupta [2] distinguished covariance-only and time-informed sampling notions and established limitations under a minimum spacing constraint. These are questions about a specified second-order observation, rather than about the entire distribution of a nonlinear statistic of sampled values.

Unrecorded random intervals have also been treated in diffusion inference. Aït-Sahalia and Mykland [3, Section 4.2] analyze likelihoods with the intervals integrated out. Duffie and Glynn [4, Proposition 4] establish identification from test functions under a known observation intensity; independent Poisson sampling is an important special case. Chorowski and Trabs [5] obtain spectral estimation results for scalar diffusions with recorded random observation times. Guo and Li [6] study identification of subordinate diffusions using spectral structure. We do not claim the first identification theorem without timestamps, the first use of a mixed semigroup, or a new Poisson-resolvent identity.

The physical motivation is to distinguish identification of dynamics from control of its dissipation using limited observables. For constant-noise overdamped diffusions, Di Terlizzi [7, equations (5)-(6)] expresses entropy production using physical-time derivatives of correlation functions and a stationary score. Dropping the realized sampling times changes that information. A sampled-index covariance sequence does not provide the same physical-time derivatives. Our negative statements therefore do not contradict that formula.

The question addressed here is how full-law identification, finite polynomial information, and statistical recovery differ under one observation mechanism. Sections 3-5 establish the exact support classification and strict information obstructions; Section 6 proves finite-moment stable recovery on every compact set in the full multivariate OU class; Section 7 gives matching high-frequency sample complexity for fixed shifted-Erlang clocks. Gaussian kernels, monotone rearrangement, moment uniqueness, inverse-function arguments, spectral-gap estimates, oscillatory integration by parts, and two-point testing are standard tools. The contributions claimed are the model-specific identification and differential-identification theorems, the fixed-clock hierarchy obstruction, and the full-experiment information bounds with matching recovery.

Moment estimation without realized time intervals also has established precedents. Adès, Dion, and MacGibbon [13] prove consistency of a scalar Poisson-sampled OU moment estimator; their stated asymptotic-normality claims are conjectures supported by simulation, rather than theorems used here. Aït-Sahalia and Mykland [14] develop a general theory of estimating equations and small-spacing asymptotic expansions for randomly sampled scalar diffusions. We do not claim a new general method of moments or a new parametric $n^{-1}$ rate. The work needed in Section 6 is to establish, for arbitrary fixed non-origin-lattice clocks and the full multivariate parameter space, that finitely many observable pair moments give a uniformly stable coordinate system. Section 7 fixes the clock and increases the drift frequency, a different asymptotic regime from shrinking the sampling intervals.

The statistical implication from a common limiting experiment and an unbounded target is also classical: the confidence conclusion uses the Gleser-Hwang mechanism [8], in the general form explained by Moss [9]. Our model-specific step is the total-variation convergence of complete sampled OU paths. Recent uniqueness results for dissipative representations [10] concern a given stochastic differential equation and use time increments in their estimation protocol; they do not by themselves invert the random-gap mixture in (2.4). A self-published candidate [11] gives different fixed-covariance dissipation examples for finite-state chains and state-dependent-noise diffusions. It is therefore inappropriate to claim that the broad idea of dissipation ambiguity from correlations originates here. The common constant-noise OU model, prescribed arbitrary finite polynomial degree, and exact clock conditions are essential parts of the present statements.

## 2. Model, observations, and dissipation

### 2.1. Stable elliptic models

Fix a dimension $d\geq1$. Consider the centered stationary diffusion

$$
dX_t=-B X_t\,dt+\sqrt{2D}\,dW_t,                         \tag{2.1}
$$

where $B$ is a real $d\times d$ matrix with all eigenvalues in the open right half-plane and $D=D^\top>0$. Its stationary law is $\pi=N(0,C)$, where

$$
C=2\int_0^\infty e^{-Bt}D e^{-B^\top t}\,dt>0,
\qquad BC+CB^\top=2D.                                 \tag{2.2}
$$

The conditional transition law at physical time $t>0$ is

$$
P_t(x,\cdot)=N\bigl(E_t x,\ C-E_t C E_t^\top\bigr),
\qquad E_t=e^{-Bt}.                                   \tag{2.3}
$$

Equation (2.2) follows by integrating the derivative of $e^{-Bt}De^{-B^\top t}$, or directly by the covariance equation for (2.1); stability makes the integral finite. The stochastic-convolution solution gives (2.3). In particular, its covariance equals $2\int_0^t e^{-Bs}De^{-B^\top s}\,ds$ and is positive definite for every $t>0$.

Let $T_1,T_2,\ldots$ be independent with a known probability distribution $F$ on $(0,\infty)$, independent of the process. Write $S_0=0$, $S_j=\sum_{i=1}^jT_i$, and $Y_j=X_{S_j}$. We observe $Y_0,Y_1,\ldots$, in their original coordinates and order, but not $T_i$ or $S_i$. The process $Y$ is a stationary Markov chain with kernel

$$
K_{B,C}(x,\cdot)=\int_0^\infty P_t(x,\cdot)\,F(dt).     \tag{2.4}
$$

No finite moment of $F$ is needed for Theorem 3.1. A known $F$ includes its absolute time scale. If both the dynamics and the clock scale were unknown, replacing $(B,D,T)$ by $(cB,cD,T/c)$ would leave the observations unchanged.

We distinguish three observations:

1. the entire stationary pair law $\pi(dx)K_{B,C}(x,dy)$;
2. the restrictions of $K_{B,C}$ to polynomials of a specified total degree;
3. a finite random path $(Y_0,\ldots,Y_n)$.

Equality in the second observation does not imply equality in the first. The kernel (2.4) is generally a mixture of Gaussian laws and is not itself Gaussian.

### 2.2. Entropy-production convention

All state variables are even under ordinary time reversal. With the stationary density $p$, define the stationary probability current $j(x)=(-Bx-D\nabla\log p(x))p(x)$ and the entropy-production rate

$$
\sigma(B,D)=\int_{\mathbb R^d}\frac{j(x)^\top D^{-1}j(x)}{p(x)}\,dx.
                                                               \tag{2.5}
$$

This fixes the standard diffusion convention [12]; no reversal of a magnetic field or odd velocity coordinate is included. Put $Q=BC-D=(BC-CB^\top)/2$. Since $\nabla\log p=-C^{-1}x$, the current is $-QC^{-1}xp$, and Gaussian integration gives

$$
\sigma(B,D)=\operatorname{tr}(Q^\top D^{-1}Q C^{-1}).    \tag{2.6}
$$

For the planar rotational family

$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
B_\omega=aI+\omega J,\quad D=aI,\quad C=I,
\quad a>0,                                             \tag{2.7}
$$

the rate is exactly

$$
\sigma_\omega=\frac{2\omega^2}{a}.                     \tag{2.8}
$$

Here $a$ fixes both damping and noise strength. Only the rotational part of the drift varies.

## 3. Exact identification from the full pair law

For a probability law on $(0,\infty)$, let $S=\operatorname{supp}F$ denote its support in $\mathbb R$. It may include zero as a limit point, although $F(\{0\})=0$. Adding or removing that zero does not change any condition below. Call the support **origin-lattice** if $S\subset h\mathbb Z$ for some $h>0$.

### Theorem 3.1. Full-law classification

Fix a known clock law $F$ on $(0,\infty)$ and a dimension $d\geq2$. The map from stable elliptic OU parameters $(B,D)$ to their complete stationary two-point distribution is injective over the whole class if and only if

$$
\text{there is no }h>0\text{ such that }\operatorname{supp}F\subset h\mathbb Z.
                                                               \tag{3.1}
$$

Under (3.1), the pair law determines $C$, $B$, and $D$. If (3.1) fails, there are models with the same $C$ and the same $D$ whose entire stationary sampled-path laws agree, while their entropy-production rates include zero and are unbounded above. In dimension one, every clock law on $(0,\infty)$ identifies the model from the pair law, including a deterministic clock.

The support condition concerns a lattice through the origin. A support contained in $t_0+h\mathbb Z$ with $t_0/h$ irrational need not be origin-lattice. For example, a two-point support $\{1,\sqrt2\}$ satisfies (3.1); $\{1,3/2\}$ does not.

#### Lemma 3.2. Strict radial order after whitening

The common stationary covariance is identified from the marginal of the pair law. Set

$$
A=C^{-1/2}BC^{1/2},\qquad H=\frac{A+A^\top}{2}=C^{-1/2}DC^{-1/2}>0.
                                                               \tag{3.2}
$$

For each nonzero $v$, the function $r_{A,v}(t)=\|e^{-At}v\|$ is continuous, strictly decreasing, and tends to zero. Moreover,

$$
\|e^{-At}\|_2\leq e^{-\lambda_{\min}(H)t},\qquad
0\preceq I-e^{-At}e^{-A^\top t}\preceq I.              \tag{3.3}
$$

**Proof.** Differentiation gives

$$
\frac{d}{dt}\|e^{-At}v\|^2
=-2(e^{-At}v)^\top H(e^{-At}v)\lt 0.                       \tag{3.4}
$$

The vector is nonzero because a matrix exponential is invertible. The same identity bounds the derivative above by $-2\lambda_{\min}(H)\|e^{-At}v\|^2$, giving the norm estimate. The covariance inequality follows from (2.3) in whitened coordinates, or from this contraction estimate. $\square$

#### Lemma 3.3. Extracting an orbit law

The full kernel determines, for each $v$, the distribution

$$
\nu_{A,v}=\mathcal L(e^{-AT}v).                        \tag{3.5}
$$

More precisely, let $Z_R$ have the whitened transition law started at $Rv$. Then

$$
W_2\bigl(\mathcal L(Z_R/R),\nu_{A,v}\bigr)\leq\frac{\sqrt d}{R}.
                                                               \tag{3.6}
$$

In original coordinates the corresponding Euclidean bound is $\sqrt{\operatorname{tr}C}/R$.

**Proof.** Couple $Z_R=R e^{-AT}v+\xi_T$, where conditionally on $T=t$ the noise has covariance $I-e^{-At}e^{-A^\top t}$. The squared transport cost of this coupling is at most $d/R^2$, proving (3.6). The unwhitened covariance is bounded above by $C$, which proves the other bound.

A pair law initially specifies its conditional kernel only for $\pi$-almost every starting point. This is sufficient. For each bounded continuous test function $f$, the map $x\mapsto K_{B,C}f(x)$ is continuous: use the same Gaussian noise to compare two nearby means at each $t$ and then dominated convergence in $F$. Equality almost everywhere under a Gaussian law with full support therefore gives equality everywhere for this test function. Applying this to a countable convergence-determining class gives equality of the canonical kernels at every $x$. The large starting points used in (3.6) are therefore legitimate for population identification. They are not assumed frequent in a finite stationary sample. $\square$

#### Lemma 3.4. Restoring time labels, including atoms

Suppose $A$ and $A'$ satisfy (3.2) and $\nu_{A,v}=\nu_{A',v}$ for a fixed nonzero $v$. Then

$$
e^{-At}v=e^{-A't}v\quad\text{for every }t\in S.          \tag{3.7}
$$

**Proof.** Write $T=F^{-1}(U)$ with $U$ uniform on $(0,1)$ and the generalized quantile. The two real functions $u\mapsto r_{A,v}(F^{-1}(u))$ and $u\mapsto r_{A',v}(F^{-1}(u))$ are nonincreasing and have the same distribution. Nonincreasing rearrangements are unique almost everywhere: for every rational level their strict upper level sets are initial intervals of the same length, so the level sets agree up to null sets; the countable collection of levels determines the functions. Consequently $r_{A,v}(t)=r_{A',v}(t)$ for $F$-almost every $t$. By continuity this equality extends to $S$.

The two radius functions need only coincide on $S$. The continuous strictly decreasing function $r_{A,v}$ has a measurable inverse on its own range. Apply this inverse to the norm of a vector drawn from the common law $\nu_{A,v}$. Since the two radii coincide $F$-almost everywhere, under either model this gives the same variable $T$. Thus the two joint laws of $(T,e^{-AT}v)$ and $(T,e^{-A'T}v)$ agree. Their conditional vector laws at a given $T=t$ are point masses, so the vectors agree for $F$-almost every $t$. Continuity again extends the equality to every support point. This argument includes both atoms and gaps in the support. $\square$

#### Proof of Theorem 3.1

If two models have the same pair law, their stationary covariances agree. Lemmas 3.2-3.4, applied to a finite basis of whitened space, show $e^{-At}=e^{-A't}$ for every $t\in S$. Let $G$ be the subgroup of $\mathbb R$ consisting of finite integer combinations of elements of $S$. Matrix multiplication and inversion give

$$
e^{-Ag}=\prod_{j=1}^k(e^{-At_j})^{n_j}
       =\prod_{j=1}^k(e^{-A't_j})^{n_j}=e^{-A'g},
\qquad g=\sum_{j=1}^kn_jt_j\in G.                     \tag{3.8}
$$

If a subgroup of $\mathbb R$ has positive elements arbitrarily close to zero, integer multiples of those elements approximate every real number, so it is dense. Otherwise its positive elements have a positive infimum $h$. A sequence decreasing to the infimum must eventually be constant, because two distinct sufficiently close members would have a positive difference smaller than the infimum. Thus $h$ belongs to the group, and division with remainder shows that the group is $h\mathbb Z$. The group generated by a nonempty positive support is nontrivial. Condition (3.1) therefore forces $G$ to be dense. Continuity extends (3.8) to every real time, and differentiation at zero gives $A=A'$. Undoing whitening identifies $B$, and (2.2) identifies $D$.

Conversely, if $S\subset h\mathbb Z$, take the planar family

$$
B_q=aI+(2\pi q/h)J,\quad D=aI,\quad C=I,
\qquad q=0,1,2,\ldots.                                \tag{3.9}
$$

At every support time, $e^{-B_qt}=e^{-at}I$, and the covariance in (2.3) is $(1-e^{-2at})I$. Thus the full kernels and every stationary finite path law agree. Equation (2.8) gives $\sigma_q=2(2\pi q/h)^2/a$, including zero and diverging to infinity. For any larger fixed dimension, append independent scalar OU coordinates with the same parameters for every $q$; conditional on each common gap, the complete transition laws still agree.

Finally, in dimension one write $B=b>0$. The marginal gives $C$, and $\mathbb E[Y_1Y_0]/C=\phi(b)$, where $\phi(b)=\mathbb E e^{-bT}$. For $b_1\lt b_2$ and $T>0$ almost surely, $e^{-b_1T}>e^{-b_2T}$ almost surely; hence $\phi$ is strictly decreasing. It identifies $b$, and $D=bC$. $\square$

## 4. A clock that conceals every prescribed finite polynomial order

Let $\mathcal P_N$ be the real polynomials on $\mathbb R^2$ of total degree at most $N$. Equality of kernels on $\mathcal P_N$ means equality of the conditional expectation polynomial at every starting state, not merely equality of stationary one-time moments.

### Theorem 4.1. Smooth-clock finite-order blindness

For every integer $N\geq1$, every $a>0$, every mean $\mu>0$, and every variance tolerance $\varepsilon>0$, there exist $b>0$ and one probability law $F$ such that:

1. $F$ has a $C^\infty$ density strictly positive for every $t>0$, mean exactly $\mu$, variance less than $\varepsilon$, and a finite positive exponential moment;
2. for $B_q=aI+qbJ$, $D=aI$, $C=I$, and every integer $q\geq1$, the restrictions $K_q|_{\mathcal P_N}$ are identical;
3. every joint polynomial moment at any finite collection of sampled indices, with total degree across all indices at most $N$, is identical across $q$;
4. $\sigma_q=2q^2b^2/a$ is unbounded, although the complete pair laws are distinct and identify each model.

The finite-convolution construction below fixes $F$ across the entire $q$ family after $N,a,\mu,\varepsilon$ are chosen. Proposition 4.6 will strengthen the order of quantifiers to one clock for every finite order, with a different family allowed at each order. Neither statement gives one pair of distinct models that agrees at all orders.

#### Lemma 4.2. Exact transform zeros from positive factors

Choose $P>0$ satisfying

$$
NP\lt \mu/2,\qquad NP^2/4\lt \varepsilon/2,
\qquad b=2\pi/P.                                      \tag{4.1}
$$

For $m=1,\ldots,N$, let $U_m$ be independent with density

$$
u_m(t)=\frac{ma}{e^{maP}-1}e^{mat}\,\mathbf1_{(0,P)}(t).
                                                               \tag{4.2}
$$

For any independent positive random variable $G$, the clock $T=G+\sum_{m=1}^NU_m$ has Laplace transform satisfying

$$
\phi(ma+ikb)=0\quad
(1\leq m\leq N,\ k\in\mathbb Z\setminus\{0\}).         \tag{4.3}
$$

**Proof.** The constants in (4.2) normalize positive densities. At $z=ma+ikb$, the $m$th Laplace factor is

$$
\frac{ma}{e^{maP}-1}\int_0^P e^{-ikbt}\,dt=0,
                                                               \tag{4.4}
$$

because $bP=2\pi$ and $k$ is a nonzero integer. Independence multiplies the Laplace factors, so adding $G$ preserves all the zeros. $\square$

#### Lemma 4.3. Smoothness, fixed mean, and small variance

Put $U=\sum_{m=1}^NU_m$ and $\mu_0=\mu-\mathbb EU>\mu/2$. Choose $\lambda>2\mu_0^3/\varepsilon$ and let $G$ have inverse-Gaussian density

$$
g(t)=\sqrt{\frac{\lambda}{2\pi t^3}}
\exp\left[-\frac{\lambda(t-\mu_0)^2}{2\mu_0^2t}\right],\qquad t>0.
                                                               \tag{4.5}
$$

Then $T=U+G$ has all the properties in item 1 of Theorem 4.1.

**Proof.** For completeness, the elementary Gaussian integral gives, for $\beta,\gamma>0$,

$$
\int_0^\infty t^{-3/2}e^{-\beta/t-\gamma t}\,dt
=\sqrt{\pi/\beta}\,e^{-2\sqrt{\beta\gamma}}.            \tag{4.6}
$$

One derivation starts with $\int_0^\infty e^{-x^2-c^2/x^2}\,dx=(\sqrt\pi/2)e^{-2c}$, obtained by differentiating in $c$, substituting $x\mapsto c/x$ in the derivative, and using the value at $c=0$; substituting $t=\beta/x^2$ yields (4.6). Expanding the square in (4.5) and applying (4.6) proves normalization and

$$
\mathbb E e^{-zG}
=\exp\left[\frac{\lambda}{\mu_0}
       \left(1-\sqrt{1+2\mu_0^2z/\lambda}\right)\right]. \tag{4.7}
$$

For real $z$ near zero, derivatives give $\mathbb EG=\mu_0$ and $\operatorname{Var}G=\mu_0^3/\lambda$. Each $U_m$ lies in an interval of length $P$, so $\operatorname{Var}U_m\leq P^2/4$. This elementary bound follows from $\mathbb E[U_m(P-U_m)]\geq0$ and maximizing $x(P-x)$ over $0\leq x\leq P$. Consequently

$$
\mathbb ET=\mu,\qquad
\operatorname{Var}T\leq NP^2/4+\mu_0^3/\lambda\lt \varepsilon.
                                                               \tag{4.8}
$$

Extend $g$ by zero on $(-\infty,0]$. Its factor $e^{-\lambda/(2t)}$ makes it and every derivative tend to zero at the origin. Its derivatives also decay exponentially at positive infinity. Convolution with the compactly supported integrable density of $U$ is therefore $C^\infty$ on $\mathbb R$. For any $t>0$, the set $0\lt u_m\lt P$ and $\sum_m u_m\lt t$ has positive measure; the integrand in the convolution is strictly positive there. The resulting density is positive at that $t$. Finally, (4.7) is finite at $z=-\eta$ for $0\lt \eta\lt \lambda/(2\mu_0^2)$; the bounded summand $U$ preserves this exponential moment. $\square$

#### Lemma 4.4. Polynomial action of the rotational semigroup

Set $z=(x_1+ix_2)/\sqrt2$ and define the complex Hermite polynomials by

$$
\exp(uz+v\bar z-uv)
=\sum_{r,s\geq0}H_{r,s}(z,\bar z)\frac{u^rv^s}{r!s!}.
                                                               \tag{4.9}
$$

They have leading monomials $z^r\bar z^s$ and lower-degree terms, so the polynomials with $r+s\leq N$ form a basis of the complexification of $\mathcal P_N$. For the family in Theorem 4.1,

$$
P_t^{(q)}H_{r,s}
=e^{-[a(r+s)+iqb(r-s)]t}H_{r,s},\qquad
K_qH_{r,s}=\phi(a(r+s)+iqb(r-s))H_{r,s}.               \tag{4.10}
$$

**Proof.** In complex coordinates, $Z_t=e^{-(a+iqb)t}z+\eta_t$, where $\eta_t$ is circular complex Gaussian with $\mathbb E|\eta_t|^2=1-e^{-2at}$. Its generating function gives

$$
\mathbb E\bigl[e^{uZ_t+v\bar Z_t-uv}\mid Z_0=z\bigr]
=\exp\bigl(u e^{-(a+iqb)t}z+v e^{-(a-iqb)t}\bar z-uv e^{-2at}\bigr).
                                                               \tag{4.11}
$$

Comparing coefficients in (4.9) proves the first identity. Averaging over $T$ proves the second. Finite coefficients can be interchanged with the average because Gaussian moments with contracted mean and bounded covariance are uniformly bounded at each fixed starting state. $\square$

An equivalent unnormalized coordinate is $w=x_1+ix_2=\sqrt2z$. If $\widetilde H_{r,s}$ is generated by $\exp(uw+v\bar w-2uv)$, substitution in (4.9) gives

$$
\widetilde H_{r,s}(w,\bar w)
=2^{(r+s)/2}H_{r,s}(w/\sqrt2,\bar w/\sqrt2).
$$

Thus the two normalizations have the same transition multipliers. This accounts for the different Wick coefficients in unnormalized symbolic calculations.

#### Proof of Theorem 4.1

Construct $F$ using Lemmas 4.2-4.3. In (4.10), if $r+s=m\leq N$ and $r\ne s$, then $q(r-s)$ is a nonzero integer and (4.3) makes the multiplier zero. If $r=s$, its multiplier is $\phi(2ra)$, which is independent of $q$. The constant polynomial also has the common multiplier one. Equality on the basis proves equality on $\mathcal P_N$ and preservation of degree.

For a joint moment, first combine factors at repeated indices. Order the remaining indices and condition backward from the last one. Each intervening power of $K_q$ preserves the polynomial degree bound and has the same action on it; multiplication by the next factor adds its degree. Since the total degree over all factors is at most $N$, every stage remains inside $\mathcal P_N$. The common stationary marginal completes the induction. This proves item 3 even when the gaps between sampled indices are arbitrarily large.

Equation (2.8) gives the stated unbounded rates. The density of $F$ is positive on $(0,\infty)$, so its support satisfies (3.1); Theorem 3.1 makes the complete pair laws distinct. $\square$

### 4.5. What the construction does and does not hide

The first conditional mean matrix is zero. Hence every nonzero sampled-lag covariance is zero, for every $q\geq1$. This is an explicit feature of the counterexample. It is not an assertion of independence: the polynomial $H_{1,1}=|z|^2-1$ retains multiplier $\phi(2a)>0$, so radial correlations remain whenever that degree is considered. The theorem imposes no requirement that a first-lag covariance matrix be invertible.

For $N\geq2$, all ordinary multitime moments of total degree at most $N$ agree exactly. The statement does not say that arbitrarily long products, each of degree at most $N$ at its own time, agree; their total degree can exceed $N$. The variance tolerance can be made as small as desired relative to $\mu^2$, but the compatible frequencies are unbounded. A sufficiently large finite degree can identify a fixed bounded frequency band for a fixed non-origin-lattice clock; the required degree need not remain bounded as the band expands, as quantified in Proposition 4.6 and Section 6.

No single full-support clock can erase every finite joint polynomial order across two distinct models in this family. Indeed, each finite-dimensional sampled vector has Gaussian one-time marginals, and Hölder's inequality gives a finite moment-generating function in every real direction: if there are $k$ time blocks, $\mathbb E e^{\sum_j t_j\cdot Y_j}\leq\prod_j(\mathbb E e^{k t_j\cdot Y_j})^{1/k}\lt \infty$. Thus all its joint moments determine its law. Equality at every order would give equal pair laws and contradict Theorem 3.1. This explains why the order of the quantifiers in Theorem 4.1 is essential.

### Proposition 4.6. A single smooth clock with arbitrarily high finite-order aliases

For every $a>0$, prescribed mean $\mu>0$, and variance tolerance $\varepsilon>0$, there is one probability law $F$ on $(0,\infty)$ with a $C^\infty$ density strictly positive at every positive time, mean $\mu$, variance less than $\varepsilon$, and a positive exponential moment, with the following properties.

There are sequences
$$
L_r=2^r,\qquad
b_r=\frac{2\pi\,2^r r(r+1)}{c},\qquad r=1,2,\ldots,
\tag{4.12}
$$
where $c>0$ is fixed in the construction, such that for every $r$, all models
$$
B_{r,q}=aI+qb_rJ,\qquad D=aI,\qquad C=I,
\qquad q=1,2,\ldots,
\tag{4.13}
$$
have the same transition operator on $\mathcal P_{L_r}$. Their joint polynomial moments at any finite collection of sampled indices agree whenever the total degree across those indices is at most $L_r$. Within each $r$ family their entropy-production rates are unbounded, whereas every two distinct frequencies have different complete pair laws.

Consequently, this one fixed $F$ has no finite polynomial degree that identifies the rotational model over all real frequencies. More precisely, let $d_F(\Omega)$ be the least transition-polynomial degree that identifies $\omega$ on $[-\Omega,\Omega]$, with value $+\infty$ if no such degree exists. If
$$
\Omega\ge 2b_r,
\qquad\text{then}\qquad
d_F(\Omega)>2^r.
\tag{4.14}
$$
In particular, writing $X=c\Omega/(4\pi)$, for $X\ge4$,
$$
d_F(\Omega)>
\frac{X}{2(\log_2X+1)(\log_2X+2)}.
\tag{4.15}
$$
The finite-frequency recovery result in Section 6 shows that $d_F(\Omega)$ is nevertheless finite for each finite $\Omega$.

**Proof.**
Choose $c>0$ so that
$$
c\lt \mu/2,\qquad c^2/16\lt \varepsilon/2.
\tag{4.16}
$$
For $r\ge1$, put
$$
P_r=\frac{c}{2^r r(r+1)},\qquad b_r=2\pi/P_r.
$$
For every $1\le m\le L_r$, let $U_{r,m}$ have density
$$
u_{r,m}(t)=
\frac{ma}{e^{maP_r}-1}e^{mat}\mathbf1_{(0,P_r)}(t),
\tag{4.17}
$$
and take all these variables independent. Their nonnegative sum
$$
U=\sum_{r=1}^{\infty}\sum_{m=1}^{L_r}U_{r,m}
\tag{4.18}
$$
exists and is bounded almost surely, since
$$
0\lt U\le\sum_{r\ge1}L_rP_r
=c\sum_{r\ge1}\frac1{r(r+1)}=c.
\tag{4.19}
$$
Partial sums converge in $L^2$ as well as almost surely. Independence and the interval variance bound used in Lemma 4.3 give
$$
\begin{aligned}
\operatorname{Var}U
&=\sum_{r\ge1}\sum_{m=1}^{L_r}\operatorname{Var}U_{r,m}\\
&\le \frac{c^2}{4}
\sum_{r\ge1}\frac{1}{2^r r^2(r+1)^2}
\le \frac{c^2}{16}.
\end{aligned}
\tag{4.20}
$$
For the last inequality, use $r(r+1)\ge2$ and
$\sum_{r\ge1}2^{-r}=1$.

The support of $U$ has infimum zero. Indeed, given $t>0$, choose $R$ so that the deterministic bound on the remaining blocks,
$$
\sum_{r>R}L_rP_r=\frac{c}{R+1},
$$
is less than $t/2$. The finitely many variables in the first $R$ blocks have strictly positive densities immediately to the right of zero. There is therefore positive probability that their sum is less than $t/2$. It follows that
$$
\mathbb P(U\lt t)>0\qquad(t>0).
\tag{4.21}
$$

Set $\mu_0=\mu-\mathbb EU>\mu/2$, and take an independent inverse-Gaussian variable $G$ with mean $\mu_0$ and shape
$\lambda>2\mu_0^3/\varepsilon$, as in Lemma 4.3. Define $T=G+U$.
Then
$$
\mathbb ET=\mu,\qquad
\operatorname{Var}T
\le c^2/16+\mu_0^3/\lambda\lt \varepsilon.
\tag{4.22}
$$
Let $g$ denote the inverse-Gaussian density, extended by zero on the nonpositive half-line. Every derivative of $g$ is continuous and bounded on the real line, as follows from its flat exponential decay at zero and exponential decay at positive infinity. Thus
$$
f(t)=\mathbb E[g(t-U)]
$$
is $C^\infty$, with derivatives obtained by differentiating under the expectation. This argument only uses the distribution of $U$; it does not require $U$ to have a density. Equation (4.21) and positivity of $g$ on $(0,\infty)$ imply $f(t)>0$ for every $t>0$. Finally, boundedness of $U$ and the positive exponential moment of $G$ give a positive exponential moment for $T$.

Fix a block $r$, an integer $1\le m\le L_r$, and a nonzero integer $k$. Separate the single variable $U_{r,m}$ from the sum defining $T$. It is independent of the remaining, almost surely finite sum. Its Laplace factor at $z=ma+ikb_r$ is
$$
\frac{ma}{e^{maP_r}-1}
\int_0^{P_r}e^{-ikb_rt}\,dt=0.
$$
Consequently,
$$
\phi(ma+ikb_r)=0
\quad(1\le m\le L_r,\ k\ne0).
\tag{4.23}
$$
No assertion about convergence of an infinite product of transforms is needed.

Apply Lemma 4.4. Every nonradial Hermite mode of total degree at most $L_r$ has multiplier zero for every $q\ge1$; every radial multiplier is independent of $q$. This proves equality on $\mathcal P_{L_r}$. The same backward-conditioning argument as in Theorem 4.1 proves the stated multitime moment equality. The common values $C=I,D=aI$ give entropy production $2q^2b_r^2/a$. Since $f$ is strictly positive at all positive times, Theorem 3.1 identifies every distinct frequency from its complete pair law.

If $\Omega\ge2b_r$, the two frequencies $b_r$ and $2b_r$ lie in $[-\Omega,\Omega]$ and have equal restrictions to $\mathcal P_{L_r}$, proving (4.14). For $X\ge4$, let $r\ge1$ be the largest integer satisfying
$$
2^r r(r+1)\le X.
$$
Then $r\le\log_2 X$, whereas maximality gives
$X\lt 2^{r+1}(r+1)(r+2)$. Hence
$$
d_F(\Omega)>2^r>
\frac{X}{2(r+1)(r+2)}
\ge
\frac{X}{2(\log_2X+1)(\log_2X+2)}.
$$
This proves (4.15). $\square$

The quantifier order is $\exists F\,\forall N\,\exists\mathcal B_N$, where $\mathcal B_N$ is an unbounded frequency family with a common restriction to $\mathcal P_N$. The family may change with $N$. The proposition does not assert that one pair of distinct models agrees at every polynomial order. Such a claim would contradict the full-law identification theorem and moment determinacy, as explained in Section 4.5.

**Degree convention.**
Here $d_F(\Omega)$ counts the degree of polynomials acted on by the conditional transition operator. Estimating a Hermite multiplier of degree $m$ by its stationary pair correlation uses a pair polynomial of total degree $2m$. These two degrees are distinct. In this rotational family one can also strengthen the pair-only equality: equality on $\mathcal P_{L_r}$ implies equality of all pair raw moments of total degree at most $2L_r+1$. To see this, decompose each factor into orthogonal Gaussian chaoses. Only matching chaos degrees contribute to a pair expectation, and a matching degree greater than $L_r$ requires total degree at least $2L_r+2$. This last observation concerns pair moments; it does not replace the total-degree condition in the multitime assertion.

## 5. Full data still have a uniform statistical obstruction

The next result does not need the special clock of Section 4. Fix any probability density $f$ on $(0,\infty)$ and any $a,b>0$. Keep $B_q=aI+qbJ$, $D=aI$, $C=I$, and $q=1,2,\ldots$. Let $\pi=N(0,I_2)$ and denote by $\mathbb P_q^{(n)}$ the stationary law of $(Y_0,\ldots,Y_n)$, with $n$ transitions. We use $\|P-Q\|_{\mathrm{TV}}=\sup_A|P(A)-Q(A)|$, half the $L^1$ distance for densities.

For $t>0$ and $\theta\in\mathbb R$, let $g_{t,\theta}(x,y)$ be the Gaussian density with mean $e^{-at}R_{-\theta}x$ and covariance $(1-e^{-2at})I_2$, where $R_\theta=e^{\theta J}$. Define

$$
k_\infty(x,y)=\int_0^\infty f(t)\frac1{2\pi}
                    \int_0^{2\pi}g_{t,\theta}(x,y)\,d\theta\,dt.
                                                               \tag{5.1}
$$

This is a Markov density preserving $\pi$. It is a statistical limit kernel; it need not be the random-time kernel of any finite-frequency OU in the parameter class.

### Lemma 5.1. Angular averaging in total variation

For every fixed $x$,

$$
\|K_q(x,\cdot)-K_\infty(x,\cdot)\|_{\mathrm{TV}}\longrightarrow0.
                                                               \tag{5.2}
$$

Consequently, with $\delta_q=\int\|K_q(x,\cdot)-K_\infty(x,\cdot)\|_{\mathrm{TV}}\,\pi(dx)$,

$$
\delta_q\longrightarrow0,\qquad
\|\mathbb P_q^{(n)}-\mathbb P_\infty^{(n)}\|_{\mathrm{TV}}\leq n\delta_q.
                                                               \tag{5.3}
$$

**Proof.** Restrict the $t$ integral to a compact interval $[\eta,L]\subset(0,\infty)$ with omitted $F$ mass as small as desired. For fixed $x,y$, $g_{t,\theta}(x,y)$ is jointly continuous on the compact cylinder and periodic in $\theta$. Its Fejér trigonometric approximants in $\theta$ converge uniformly there. Each approximant is a finite sum of continuous coefficients $c_k(t)$ times $e^{ik\theta}$. At $\theta=qbt$, the nonzero terms integrate to zero in the limit by the Riemann-Lebesgue lemma, since $f(t)c_k(t)$ is integrable. The constant term is precisely the angular average. Thus the truncated densities converge pointwise in $y$ to the truncated version of (5.1).

All truncated densities have the same mass $F([\eta,L])$. Scheffé's lemma, after normalization if this mass is positive, gives convergence in $L^1(dy)$. The omitted parts of each full kernel have mass at most $F((0,\eta)\cup(L,\infty))$. Restoring the tails proves (5.2). Dominated convergence, using a TV distance bounded by one, gives $\delta_q\to0$.

Every fixed $(t,\theta)$ transition preserves $\pi$, because its rotated contracted stationary Gaussian mean and Gaussian noise have total covariance $I_2$. Thus both $K_q$ and $K_\infty$ preserve $\pi$. Replace the $n$ transition kernels in a path law one at a time. At each replacement, the state at that transition has law $\pi$; applying the remaining kernels cannot increase total variation. Summing the $n$ averaged one-step distances proves (5.3). $\square$

### Theorem 5.2. Nonuniform estimation and confidence

The following applies standard two-point and Gleser-Hwang arguments [8,9] to the OU limit established in Lemma 5.1. It is not a new general confidence-set theorem.

For the fixed clock and rotational family above, for every finite $n\geq1$:

**(a)** Any real-valued estimator $\widehat\sigma_n$ based on $(Y_0,\ldots,Y_n)$ satisfies

$$
\sup_{q\geq1}\mathbb E_q|\widehat\sigma_n-\sigma_q|=\infty.
                                                               \tag{5.4}
$$

**(b)** For every $0\lt \rho\lt 1$,

$$
\lim_{q\to\infty}\mathbb P_q\left(
        |\widehat\sigma_n/\sigma_q-1|>\rho\right)=1,
\qquad
\sup_{q\geq1}\mathbb P_q\left(
        |\widehat\sigma_n/\sigma_q-1|>\rho\right)=1.
                                                               \tag{5.5}
$$

**(c)** Let $0\leq\alpha\lt 1$. If a measurable upper endpoint $U_n$ taking values in $\mathbb R\cup\{+\infty\}$ satisfies

$$
\mathbb P_q(U_n\geq\sigma_q)\geq1-\alpha
\quad\text{for every }q\geq1,                          \tag{5.6}
$$

then $\mathbb P_\infty^{(n)}(U_n=+\infty)\geq1-\alpha$. In particular, no endpoint satisfying (5.6) can be finite almost surely under even one member of this family.

These conclusions also hold for randomized estimators and endpoints using an independent auxiliary random seed.

**Proof.** By (5.3),

$$
\|\mathbb P_q^{(n)}-\mathbb P_{2q}^{(n)}\|_{\mathrm{TV}}
\leq n(\delta_q+\delta_{2q})\longrightarrow0,\qquad
\sigma_{2q}=4\sigma_q.                                \tag{5.7}
$$

For any two probability laws $P,Q$ and real parameter values $s,t$, integration against the common part of their densities gives

$$
\mathbb E_P|\widehat s-s|+\mathbb E_Q|\widehat s-t|
\geq |s-t|\bigl(1-\|P-Q\|_{\mathrm{TV}}\bigr).              \tag{5.8}
$$

Apply this with $s=\sigma_q$, $t=4\sigma_q$. Half the right-hand side tends to infinity, proving (a).

For (b), the success event is contained in $\{|\widehat\sigma_n|\ge(1-\rho)\sigma_q\}$. Under the common limiting experiment, the probability of this event tends to zero because the estimator is real-valued and $\sigma_q\to\infty$. Total-variation convergence transfers this bound to $\mathbb P_q^{(n)}$. The failure probability therefore tends to one, proving both statements in (5.5).

For (c), fix a real $M$. For all sufficiently large $q$, $\sigma_q\geq M$ and (5.6) implies $\mathbb P_q(U_n\geq M)\geq1-\alpha$. Total-variation convergence to $\mathbb P_\infty^{(n)}$ gives the same lower bound under that limit law. Letting $M$ increase to infinity yields $\mathbb P_\infty^{(n)}(U_n=+\infty)\geq1-\alpha$.

Each $t>0$ Gaussian transition density is strictly positive, and so are its time mixtures and angular averages. They define path measures equivalent to Lebesgue measure on $(\mathbb R^2)^{n+1}$: the densities are positive and finite almost everywhere, the latter because they integrate to one. The positive Gaussian initial density has the same property. Thus $\mathbb P_\infty^{(n)}$ and every $\mathbb P_q^{(n)}$ are mutually absolutely continuous. If $U_n$ were finite almost surely under any one of them, it would be finite almost surely under the limit law, contradicting $1-\alpha>0$. Independent randomization preserves both total-variation convergence and equivalence after taking products with the seed law. $\square$

Theorem 5.2 is a uniform statement over unrestricted frequencies for each fixed sample size. It does not establish pointwise inconsistency, deny that a fixed model is identifiable, or rule out valid bounds after imposing a known frequency or dissipation cap. It applies to the smooth small-variance clocks of Section 4 as well as to other absolutely continuous clocks.

## 6. Finite polynomial recovery on compact parameter sets

The preceding obstructions use unrestricted parameter classes. We now fix the clock and restrict the parameters to a compact subset of the elliptic OU model. In this setting, a finite collection of stationary pair moments identifies the entire parameter and has a Lipschitz inverse. The differential argument is essential: injectivity and compactness alone would give only a continuous inverse.

### 6.1. Parameters and observable moments

Fix $d\ge2$ and a known clock law $F$ on $(0,\infty)$. Unless otherwise stated, its support is not contained in an origin-lattice. No ordinary moment of $F$ is assumed. It is convenient to use
$$
\Theta_d=
\left\{(B,C)\in\mathbb R^{d\times d}\times\operatorname{Sym}_d:
 C\succ0,\quad BC+CB^\top\succ0\right\},
\qquad
D_\theta=\frac{BC+CB^\top}{2}.
\tag{6.1}
$$
This is an open parameter set of dimension
$p=d^2+d(d+1)/2$. Its members are stable elliptic OU models: the symmetric part of $C^{-1/2}BC^{1/2}$ is positive definite. We equip the parameter space with the product Frobenius norm.

For multi-indices $\alpha,\beta\in\mathbb N_0^d$, define
$$
m_{\alpha,\beta}(\theta)
=\mathbb E_\theta[Y_0^\alpha Y_1^\beta],
\qquad
M_N(\theta)
=\bigl(m_{\alpha,\beta}(\theta):
1\le|\alpha|+|\beta|\le N\bigr).
\tag{6.2}
$$
Thus $N$ denotes the **total degree of a stationary pair polynomial**. The displayed vector contains
$\binom{2d+N}{N}-1$ real entries, including redundant entries; this count does not assert their independence. Odd total-degree entries vanish by central symmetry. A degree can consequently be rounded up to the next even integer without changing any conclusion.

#### Lemma 6.1. Smoothness without clock-moment assumptions

Every map $M_N$ is $C^\infty$ on $\Theta_d$.

**Proof.**
Write $E_\theta(t)=e^{-Bt}$. On any compact subset $K_0$ of $\Theta_d$, there are $M\lt \infty$ and $\gamma>0$ such that
$$
\|E_\theta(t)\|_2\le M e^{-\gamma t},
\qquad
\|D_BE_\theta(t)[H]\|_2
\le M^2 t e^{-\gamma t}\|H\|_2
\quad(t\ge0,\ \theta\in K_0).
\tag{6.3}
$$
The first bound follows by whitening and uniform upper and lower bounds on $C$. The second follows from the Duhamel formula. Higher derivatives are bounded by a constant times
$t^k e^{-\gamma t}$ for each fixed order $k$, using the corresponding ordered integrals. Such functions are bounded over $t\ge0$.

Conditional on $T=t$, the pair is centered Gaussian with covariance
$$
\Gamma_\theta(t)=
\begin{pmatrix}
 C & C E_\theta(t)^\top\\
 E_\theta(t)C & C
\end{pmatrix}.
$$
Each pair moment is a polynomial in the entries of $\Gamma_\theta(t)$, by Gaussian moment expansion. Its parameter derivatives of any prescribed finite order are uniformly bounded on $K_0$, uniformly in $t$. Differentiation therefore passes through the probability integral against $F$. Every parameter has a compact neighborhood inside the open set $\Theta_d$, proving the claim. This argument differentiates polynomial moments, not Gaussian densities with potentially singular small-time limits. $\square$

#### Lemma 6.2. All pair moments separate tangent directions

At every $\theta\in\Theta_d$, if a parameter direction
$\dot\theta=(\dot B,\dot C)$ satisfies
$$
D m_{\alpha,\beta}(\theta)[\dot\theta]=0
\quad\text{for all }\alpha,\beta,
\tag{6.4}
$$
then $\dot\theta=0$.

**Proof.**
The one-time second moments are the entries of $C$, so (6.4) first gives $\dot C=0$. We may calculate the remaining directional derivative along the path
$(B+s\dot B,C)$, whose stationary Gaussian marginal is fixed. For any real polynomials $p,q$, differentiating the pair expectation gives
$$
\int q(x)\,\dot Kp(x)\,\pi_C(dx)=0.
$$
Here $\dot Kp$ is a polynomial: Gaussian conditional moments are polynomials in the starting state, with smooth parameter-dependent coefficients by the same argument as Lemma 6.1. Taking $q=\dot Kp$ shows that $\dot Kp$ vanishes identically.

Whiten with this fixed $C$, and put
$$
A=C^{-1/2}BC^{1/2},\qquad
\dot A=C^{-1/2}\dot B C^{1/2},\qquad
x_t=e^{-At}v,\qquad
V_t=D_Ae^{-At}[\dot A]v,
$$
for a fixed nonzero vector $v$. If $P$ is homogeneous, the highest homogeneous part of $K P(x)$ is
$\int P(e^{-At}x)\,F(dt)$. Consequently, the already established polynomial identity $\dot KP=0$ implies
$$
\int DP(x_t)[V_t]\,F(dt)=0.
$$
This is a statement about a polynomial coefficient; no differentiation of a weak large-state limit is required.

Let $u(t)=\|x_t\|^2$. By strict ellipticity and Lemma 3.2, $u$ is continuous and strictly decreasing from $\|v\|^2$ to zero. Also
$$
V_t=-\int_0^t e^{-A(t-s)}\dot A e^{-As}v\,ds,
\qquad
\|V_t\|\le t e^{-\gamma t}\|\dot A\|\,\|v\|
$$
for some $\gamma>0$. All signed measures used below are therefore finite.

Apply the preceding identity to $P(x)=\|x\|^{2k}$, $k\ge1$. It gives
$$
\int u(t)^{k-1}\,x_t^\top V_t\,F(dt)=0,
\qquad k\ge1.
\tag{6.5}
$$
Push the signed measure $(x_t^\top V_t)F(dt)$ forward under $u$, and regard it as a finite signed measure on $[0,\|v\|^2]$. Equation (6.5) says that all its nonnegative integer moments vanish. Polynomial density in the continuous functions on this compact interval implies that the measure is zero. Since $u$ is one-to-one with a measurable inverse on its image,
$x_t^\top V_t=0$ for $F$-almost every $t$.

Next use $P(x)=x_j\|x\|^{2k}$, $k\ge0$. The radial term in its derivative vanishes by the preceding conclusion, leaving
$$
\int u(t)^k(V_t)_j\,F(dt)=0,
\qquad k\ge0,\quad j=1,\ldots,d.
\tag{6.6}
$$
The same compact moment argument yields $V_t=0$ for $F$-almost every $t$. Continuity extends this to every $t\in S=\operatorname{supp}F$. Applying the argument to a finite basis gives
$D_Ae^{-At}[\dot A]=0$ as a matrix for every $t\in S$.

Differentiate the identities
$E_A(s+t)=E_A(s)E_A(t)$ and
$E_A(-t)=E_A(t)^{-1}$ with respect to $A$. Vanishing of the derivative on $S$ then extends to the additive group generated by $S$, including negative integer combinations. This group is dense because $S$ is not origin-lattice. Continuity in time gives
$D_Ae^{-At}[\dot A]=0$ for every real $t$. Finally,
$$
D_Ae^{-At}[\dot A]=-t\dot A+O(t^2)
\quad\text{as }t\longrightarrow0,
$$
so $\dot A=0$, hence $\dot B=0$. $\square$

#### Theorem 6.3. Finite pair moments give a Lipschitz embedding on every compact class

Let $K$ be any nonempty compact subset of $\Theta_d$. There are a finite integer $N$ and constants $0\lt c_K\le L_K\lt \infty$ such that
$$
c_K\|\theta-\eta\|
\le
\|M_N(\theta)-M_N(\eta)\|
\le
L_K\|\theta-\eta\|,
\qquad \theta,\eta\in K.
\tag{6.7}
$$
The Jacobian $DM_N(\theta)$ has rank $p$ at every $\theta\in K$. The degree and constants may depend on $F$ and $K$.

**Proof.**
All pair moments together separate parameters. Indeed, Gaussian one-time marginals give a finite joint moment-generating function in every real direction by Hölder's inequality. Equality of all pair moments therefore gives equality of the pair laws, and Theorem 3.1 identifies $\theta$.

By Lemma 6.2, at each parameter the differentials of the scalar moments span the $p$-dimensional dual parameter space. A finite selection already spans it. The associated Jacobian minor stays nonzero in a neighborhood of that parameter. Compactness supplies finitely many such neighborhoods, so for one degree $N_0$,
$DM_{N_0}$ has full rank throughout $K$. Its smallest singular value has a positive minimum $\kappa_0$ on $K$.

Choose $\eta_0>0$ so that the closed $\eta_0$-neighborhood $K_{\eta_0}$ is a compact subset of $\Theta_d$. Let
$H_0=\sup_{K_{\eta_0}}\|D^2M_{N_0}\|$.
For some $r>0$, Taylor's formula gives
$$
\|M_{N_0}(\theta)-M_{N_0}(\eta)\|
\ge\frac{\kappa_0}{2}\|\theta-\eta\|
\quad\text{whenever }\theta,\eta\in K,\ \|\theta-\eta\|\le r.
$$
For example, take $r\le\eta_0$ and $r\le\kappa_0/H_0$ when $H_0>0$. The short segment lies in $K_{\eta_0}$. We have not assumed that $K$, or the full parameter domain in $(B,C)$ coordinates, is convex.

The set of remaining pairs
$$
\{(\theta,\eta)\in K^2:\|\theta-\eta\|\ge r\}
$$
is compact. For each such pair some scalar moment differs. The open sets on which each chosen difference is nonzero cover this compact set, so finitely many moments suffice to separate all these pairs. Increase the degree to $N\ge N_0$ to include them. If the set is nonempty, the norm of their difference has a positive minimum $b$. Since $\|\theta-\eta\|\le\operatorname{diam}K$, this gives a lower Lipschitz bound $b/\operatorname{diam}K$ for the remaining pairs. If the set is empty, the local bound already covers all pairs.

For the upper bound, use the bounded derivative of $M_N$ on $K_{\eta_0}$ for short pairs. For pairs separated by at least $r$, boundedness on $K$ gives the bound
$2\sup_K\|M_N\|/r$.
Combining the bounds proves (6.7). Adding coordinates cannot destroy the already established full Jacobian rank. $\square$

In dimension one, the same conclusion holds for every clock on $(0,\infty)$, including deterministic clocks. The degree-two pair moments include $C$ and $C\phi(b)$, and
$\phi'(b)=-\mathbb E[T e^{-bT}]\lt 0$. These two coordinates separate scalar parameters and tangent directions; the compact argument above then applies without a support restriction.

### 6.2. Estimation from one stationary path

#### Lemma 6.4. A uniform variance bound for stationary pair averages

For a compact $K\subset\Theta_d$, set
$$
\gamma=
\min_{\theta\in K}
\lambda_{\min}\!\left(
\frac{C^{-1/2}BC^{1/2}+C^{1/2}B^\top C^{-1/2}}2
\right)>0,
\qquad
r_F=\mathbb E e^{-\gamma T}\lt 1.
\tag{6.8}
$$
For every $\theta\in K$, the sampled kernel contracts centered $L^2(\pi_\theta)$ by at most $r_F$. If $g(Y_i,Y_{i+1})$ is a real or complex square-integrable stationary pair statistic, then
$$
\left|
\operatorname{Cov}_\theta
\bigl(g(Y_0,Y_1),g(Y_k,Y_{k+1})\bigr)
\right|
\le r_F^{\,k-1}\operatorname{Var}_\theta(g(Y_0,Y_1)),
\qquad k\ge1,
$$
where the second factor is conjugated for complex covariance. Hence
$$
\mathbb E_\theta\left|
\frac1n\sum_{i=0}^{n-1}g(Y_i,Y_{i+1})-\mathbb E_\theta g
\right|^2
\le
\frac{\operatorname{Var}_\theta(g)}{n}
\left(1+\frac2{1-r_F}\right).
$$

**Proof.**
In whitened coordinates a deterministic-time OU kernel has mean map
$E=e^{-At}$ and noise covariance $I-EE^\top$.
Its Gaussian exponential generating function shows that its action on the $k$th homogeneous Gaussian chaos is the symmetric tensor action of $E^\top$. Its operator norm on that chaos is at most $\|E\|_2^k$. The orthogonal Hermite-chaos decomposition of Gaussian $L^2$ therefore gives
$$
\|P_t\|_{L^2_0(\pi_\theta)\to L^2_0(\pi_\theta)}
\le e^{-\gamma t}.
$$
This requires neither normality of $B$ nor reversibility. Integrating $P_t$ against $F$ gives the asserted bound for $K_\theta$.

Center $g$, and define the forward and backward conditional means
$$
v(x)=\mathbb E[g(Y_0,Y_1)\mid Y_0=x],
\qquad
u(y)=\mathbb E[g(Y_0,Y_1)\mid Y_1=y].
$$
They have zero mean and $L^2$ norms at most $(\operatorname{Var}g)^{1/2}$.
The Markov property gives the lag-$k$ pair covariance as $\int u\,\overline{K_\theta^{k-1}v}\,d\pi_\theta$. This proves the covariance bound. Summing the variance and the two covariance triangles in the sample average proves the last display. The exponent is $k-1$, because consecutive pair statistics share one state. $\square$

For a fixed finite family of pair polynomials $g_1,\ldots,g_q$, the variances in Lemma 6.4 are uniformly bounded on $K$. For example,
$$
\mathbb E_\theta|Y_0^\alpha Y_1^\beta|^2
\le
\left(\mathbb E_\theta|Y_0^\alpha|^4\right)^{1/2}
\left(\mathbb E_\theta|Y_1^\beta|^4\right)^{1/2},
$$
and Gaussian marginal moments are uniformly bounded because $C$ ranges over a compact set.

#### Theorem 6.5. Uniform estimation and finite honest upper endpoints

Under the assumptions of Theorem 6.3, there is a measurable estimator $\widehat\theta_n$, based on $n$ stationary transitions and taking values in $K$, such that
$$
\sup_{\theta\in K}
\left(\mathbb E_\theta\|\widehat\theta_n-\theta\|^2\right)^{1/2}
\le
c_K^{-1}\left(2\sqrt{V_K/n}+L_K/n\right)
\tag{6.9}
$$
for a finite constant $V_K$. In particular, the uniform mean squared error is $O(n^{-1})$.

The same $O(n^{-1})$ mean squared error upper bound holds for the entropy-production estimator $\sigma(\widehat\theta_n)$. For every $0\lt \alpha\lt 1$, there is an everywhere finite measurable endpoint $U_{n,\alpha}$ satisfying
$$
\inf_{\theta\in K}
\mathbb P_\theta\{U_{n,\alpha}\ge\sigma(\theta)\}
\ge1-\alpha.
\tag{6.10}
$$

**Proof.**
Use the pair monomials in $M_N$, and let $\widehat M_{N,n}$ be their sample-average vector. Lemma 6.4 gives
$$
\sup_{\theta\in K}
\mathbb E_\theta\|\widehat M_{N,n}-M_N(\theta)\|^2
\le V_K/n.
$$
For each $n$, choose a deterministic finite $1/n$-net $K_n\subset K$, with an ordering fixed in advance. Minimize
$\|\widehat M_{N,n}-M_N(\eta)\|$ over $\eta\in K_n$, breaking ties by that ordering. This defines a measurable estimator with no measurable-selection assumption.

A net point lies within $1/n$ of the true parameter. Minimality and (6.7) yield
$$
c_K\|\widehat\theta_n-\theta\|
\le
2\|\widehat M_{N,n}-M_N(\theta)\|+L_K/n.
\tag{6.11}
$$
Taking $L^2$ norms proves (6.9). The entropy-production formula (2.6) is smooth on $\Theta_d$; it is Lipschitz and bounded on $K$. The plug-in mean squared error bound follows. For a possibly nonconvex $K$, a global Lipschitz constant follows by the same short-pair/long-pair argument used in Theorem 6.3, or directly from the matrix-inverse difference identity and the compact eigenvalue bounds.

Set
$$
R_{n,\alpha}
=c_K^{-1}\left(2\sqrt{V_K/(n\alpha)}+L_K/n\right).
$$
Chebyshev's inequality and (6.11) give uniform coverage of the parameter ball with this radius. Define
$$
U_{n,\alpha}
=
\max\{\sigma(\eta):
\eta\in K,\ \|\eta-\widehat\theta_n\|\le R_{n,\alpha}\}.
\tag{6.12}
$$
The maximization set is nonempty, since it contains $\widehat\theta_n$, and is compact. Its maximum is finite. Since $\widehat\theta_n$ takes values in a finite deterministic net, this endpoint is measurable. Whenever the parameter ball covers $\theta$, the endpoint covers $\sigma(\theta)$, proving (6.10). If $L_\sigma$ is a Lipschitz constant of $\sigma$ on $K$, the endpoint also satisfies
$0\le U_{n,\alpha}-\sigma(\theta)\le2L_\sigma R_{n,\alpha}$
on that coverage event. $\square$

All constants and the selected degree are allowed to depend on the fixed clock and compact class. The result provides a uniform statistical rate on each such class, not a common sample-size guarantee over all clocks or all compact sets.

#### Proposition 6.6. Matching lower bounds on classes containing a parameter segment

For every compact $K\subset\Theta_d$, there is $L_{\mathrm{KL}}\lt \infty$ such that
$$
D_{\mathrm{KL}}\!\left(
\mathbb P_\theta^{(n)}\middle\|\mathbb P_\eta^{(n)}
\right)
\le L_{\mathrm{KL}}(n+1)\|\theta-\eta\|^2,
\qquad \theta,\eta\in K.
\tag{6.13}
$$
This bound does not require the non-origin-lattice assumption or a clock moment.

If $K$ contains a nondegenerate parameter segment, the minimax squared parameter risk is bounded below by $c/n$ for all sufficiently large $n$. Thus Theorem 6.5 has the matching $n^{-1}$ order on such classes. A matching entropy-production lower bound follows if a segment in $K$ contains a point at which entropy production has a nonzero directional derivative along the segment. No such lower bound is asserted for an arbitrary compact set, such as a singleton or a finite set.

**Proof.**
On $K$, obtain uniform bounds on $C,D_\theta,B$, positive lower eigenvalue bounds on $C,D_\theta$, and the semigroup bound (6.3). Write
$$
V_\theta(t)=2\int_0^t e^{-Bs}D_\theta e^{-B^\top s}\,ds.
$$
There are constants $v_-,v_+>0$ such that
$$
v_-\min(t,1)I\preceq V_\theta(t)\preceq
v_+\min(t,1)I.
\tag{6.14}
$$
For small $t$, the lower bound follows from
$s_{\min}(e^{-Bs})\ge e^{-\|B\|s}$ and the uniform lower bound on $D_\theta$. For $t\ge1$, use $V_\theta(t)\succeq V_\theta(1)$ and
$V_\theta(t)\preceq C$.

The two-endpoint Duhamel identity gives
$$
\|E_\theta(t)-E_\eta(t)\|
\le M^2t e^{-\gamma t}\|B_\theta-B_\eta\|.
$$
It does not assume that the segment between the two parameters remains in the model domain. Expanding the difference of the two integral formulas for $V$, and using that $D_\theta$ is Lipschitz in $(B,C)$ on a bounded set, gives
$$
\|V_\theta(t)-V_\eta(t)\|
\le L\min(t,1)\|\theta-\eta\|.
\tag{6.15}
$$
The relevant integrals are bounded multiples of
$\int_0^t e^{-2\gamma s}ds$ and
$\int_0^t s e^{-2\gamma s}ds$.

For Gaussian transitions, the covariance part of the conditional relative entropy is
$$
\frac12\{\operatorname{tr}(V_\eta^{-1}V_\theta)-d
-\log\det(V_\eta^{-1}V_\theta)\}.
$$
By (6.14), the eigenvalues of the relative covariance lie in a fixed compact subinterval of $(0,\infty)$. On that interval,
$x-1-\log x$ is bounded above by a constant times $(x-1)^2$. Equation (6.15) therefore bounds this covariance contribution by $L\|\theta-\eta\|^2$, uniformly in $t$.

Averaging the mean contribution over $X\sim N(0,C_\theta)$ gives an upper bound
$$
L\frac{t^2e^{-2\gamma t}}{\min(t,1)}
\|\theta-\eta\|^2.
$$
The time factor is bounded on $(0,\infty)$. The initial Gaussian relative entropy is likewise bounded by $L\|C_\theta-C_\eta\|^2$.

First retain the independent sampling gaps as part of the experiment. The chain rule for relative entropy, stationarity, and the preceding uniform-in-$t$ estimates give (6.13) for this augmented experiment. Discarding the gaps cannot increase relative entropy, proving the stated bound. In particular, no expectation of $T$, $T^2$, or $1/T$ was used.

For a unit-direction segment in $K$, select two interior parameters separated by $h_n=c_0/\sqrt{n+1}$. Choose $c_0$ so that (6.13) and Pinsker's inequality give total variation at most $1/2$. The two-point testing bound for squared loss is at least
$h_n^2(1-\mathrm{TV})/8$, and hence at least a positive multiple of $1/n$. If the target has a nonzero directional derivative, its separation at the chosen points is bounded below by a positive multiple of $h_n$, yielding the same lower order for that target. $\square$

### 6.3. Explicit finite-degree certificates for the rotating family

Return to fixed $a>0$, $C=I,D=aI$, with $B_\omega=aI+\omega J$. This subsection allows **any** known probability law $F$ on $(0,\infty)$, including origin-lattice laws. Let
$$
c_j(\omega)=\phi((2j+1)a+i\omega),\qquad j=0,1,\ldots.
\tag{6.16}
$$
These are the multipliers of $H_{j+1,j}$.

#### Proposition 6.7. Finite-degree recovery on an alias-free compact frequency interval

Define the alias group
$$
\Lambda_F
=\{\delta\in\mathbb R:
e^{-i\delta t}=1\text{ for every }t\in\operatorname{supp}F\}.
\tag{6.17}
$$
For $I=[-\Omega,\Omega]$, $\Omega>0$, the following are equivalent:

1. $I$ contains no two frequencies whose nonzero difference belongs to $\Lambda_F$;
2. the complete pair laws identify every frequency in $I$;
3. for some finite $J$, the vector
$\Psi_J=(c_0,\ldots,c_J)$ is a Lipschitz embedding of $I$.

For a non-origin-lattice clock, $\Lambda_F=\{0\}$, so the conditions hold for every finite $\Omega$. If the additive group generated by the support is $h\mathbb Z$, then
$\Lambda_F=(2\pi/h)\mathbb Z$; the exact condition for the closed interval is
$\Omega\lt \pi/h$.

A finite truncation can be certified as follows. Define the continuous diagonal extensions
$$
q_j(\omega,\eta)=
\begin{cases}
\dfrac{c_j(\omega)-c_j(\eta)}{\omega-\eta},
&\omega\ne\eta,\\[1ex]
c_j'(\omega),&\omega=\eta,
\end{cases}
\qquad
\kappa_I^2=\min_{(\omega,\eta)\in I^2}
\sum_{j=0}^{\infty}|q_j(\omega,\eta)|^2.
\tag{6.18}
$$
Under the equivalent conditions above, $\kappa_I>0$. If
$$
\ell=2J+1\ge\frac1{e^2a^2\kappa_I^2},
\tag{6.19}
$$
then
$$
\frac{\kappa_I}{\sqrt2}|\omega-\eta|
\le\|\Psi_J(\omega)-\Psi_J(\eta)\|
\le\frac{\pi}{\sqrt8\,ea}|\omega-\eta|,
\qquad \omega,\eta\in I.
\tag{6.20}
$$
Here $\ell$ is a **transition-polynomial degree**; the stationary pair correlations implementing $\Psi_J$ have total degree at most $2\ell=4J+2$.

**Proof.**
Every derivative exists despite a possibly heavy-tailed clock, and
$$
|c_j'(\omega)|
\le\mathbb E[T e^{-(2j+1)aT}]
\le\frac1{ea(2j+1)}.
$$
If $c_j(\omega)=c_j(\eta)$ for every $j$, push the finite complex measure
$$
e^{-a t}(e^{-i\omega t}-e^{-i\eta t})\,F(dt)
$$
forward under $x=e^{-2at}$ onto $(0,1)$, then extend it by zero at the endpoints. All its nonnegative integer moments vanish. Polynomial density on $[0,1]$ forces the measure to vanish, and injectivity of the time-to-$x$ map gives equality of the two phases $F$-almost everywhere, hence on the support. Conversely, equality of those phases plainly gives equality of all transition kernels. Thus the multipliers separate frequencies exactly modulo $\Lambda_F$.

The same argument applied to
$t e^{-at}e^{-i\omega t}F(dt)$ shows that the derivatives $c_j'(\omega)$ cannot all vanish at any $\omega$. This finite complex measure cannot be zero because $t e^{-at}>0$ on the clock domain and the push-forward map is one-to-one.

Each divided difference in (6.18) is continuous, including on the diagonal, by its integral representation in terms of $c_j'$. The bound above and
$\sum_{j\ge0}(2j+1)^{-2}=\pi^2/8$ give uniform convergence of the squared series on $I^2$. It is strictly positive off the diagonal by alias-free separation, and strictly positive on the diagonal by derivative separation. Compactness therefore gives $\kappa_I>0$.

For $J\ge0$,
$$
\sum_{j>J}|q_j(\omega,\eta)|^2
\le\frac1{e^2a^2}\sum_{j>J}\frac1{(2j+1)^2}
\le\frac1{2e^2a^2(2J+1)}.
$$
Under (6.19) the omitted squared chord norm is at most $\kappa_I^2/2$, giving the lower bound in (6.20); the full squared-series bound gives its upper bound. This proves the finite embedding and the equivalence.

Finally, the support-generated group is either dense or $h\mathbb Z$. Its continuous characters give the asserted alias groups. In the lattice case a closed interval of width $2\Omega$ contains an alias pair exactly when $2\Omega\ge2\pi/h$. $\square$

The definition of $\kappa_I$ is a conditioning certificate, not a universal numerical constant or a guarantee of an efficient degree-selection algorithm. Proposition 4.6 gives a single smooth clock for which the required degree grows at least as the explicit bound there when the frequency band expands. Conversely, some particular clocks have globally injective finite-degree features: for an exponential clock, $c_0$ is already injective on the real line. Nevertheless, a finite moment vector in this rotating family is bounded, so it cannot have a global Lipschitz inverse with respect to unbounded frequency distance.

For explicit estimation, orthogonality of the normalized complex Hermite polynomials gives
$$
c_j(\omega)=
\frac{\mathbb E_\omega[
H_{j+1,j}(Y_1)\overline{H_{j+1,j}(Y_0)}]}
{(j+1)!\,j!}.
\tag{6.21}
$$
The numerator is a pair polynomial of total degree $4j+2$.
For its normalized sample average, Lemma 6.4 applies with
$r_F=\phi(a)$ and
$$
A_j=\frac{\mathbb E_\pi|H_{j+1,j}|^4}
{[(j+1)!\,j!]^2}\lt \infty.
$$
Its mean squared error is at most
$A_j[1+2/(1-\phi(a))]/n$, uniformly in $\omega$.
For example, $A_0=2$ and $A_1=44$. Equations (6.20)–(6.21) and the finite-grid estimator in Theorem 6.5 therefore give uniform $O(n^{-1})$ frequency and entropy-production mean squared error on an alias-free compact interval.

#### Corollary 6.8. An explicit single-mode certificate when short gaps occur

Suppose $\inf\operatorname{supp}F=0$. Fix $\Omega>0$, and select
$$
0\lt u\lt v\lt w\lt \pi/(2\Omega),\qquad p_0=F([u,v])>0.
$$
Put $b_0=\cos(\Omega w)>0$. If the odd integer $\ell$ satisfies
$$
a\ell\ge
\max\left\{\frac1w,\,
\frac{\log(2w/(b_0u p_0))}{w-v}\right\},
\tag{6.22}
$$
then the single real feature
$s_\ell(\omega)=-\operatorname{Im}\phi(a\ell+i\omega)$
has derivative at least
$$
\eta_\ell=\frac12 b_0u p_0 e^{-a\ell v}>0
\quad\text{throughout }[-\Omega,\Omega].
\tag{6.23}
$$
It alone gives a Lipschitz inverse on this interval. Its transition degree is $\ell$, and its implementing pair statistic has total degree $2\ell$.

**Proof.**
The stated interval with positive mass exists because the support has infimum zero and $T>0$. For $|\omega|\le\Omega$,
$$
\begin{aligned}
s_\ell'(\omega)
&=\int t e^{-a\ell t}\cos(\omega t)\,F(dt)\\
&\ge b_0u p_0e^{-a\ell v}
-\sup_{t>w}t e^{-a\ell t}\\
&\ge b_0u p_0e^{-a\ell v}-w e^{-a\ell w}.
\end{aligned}
$$
The last inequality uses $a\ell w\ge1$; the logarithmic condition makes the final tail term at most half the first term. Integrating the derivative lower bound proves the claim. $\square$

This certificate can be poorly conditioned if the clock puts extremely little mass near zero. It supplies an explicit sufficient degree and inverse constant; it does not claim that the degree is optimal.

### 6.4. Why injectivity alone does not imply stable recovery

#### Proposition 6.9. An identifiable lattice-clock curve with a singular parameterization

Let $F$ be supported on $h\mathbb Z\cap(0,\infty)$, let
$\omega_0=2\pi/h$, and put $H=\operatorname{diag}(1,-1)$.
For fixed $a>0$, consider
$$
B_\varepsilon=aI+\omega_0J+\varepsilon H,\qquad
C=I,\qquad
D_\varepsilon=aI+\varepsilon H.
\tag{6.24}
$$
There is a sufficiently small $\varepsilon_0>0$ such that the compact one-sided curve $0\le\varepsilon\le\varepsilon_0$ is identifiable even from degree-two pair moments, but no finite pair-moment map has a Lipschitz inverse for the parameter $\varepsilon$ at zero.

Over this curve the full-path minimax mean squared error for $\varepsilon$ has order $n^{-1/2}$, whereas that for entropy production has order $n^{-1}$. The diffusion matrix varies in this example; it is not an example within the fixed-noise rotational family.

**Proof.**
Take $\varepsilon_0\lt \min(a,\omega_0)$, and shrink it further below when required. Set $u=\varepsilon^2$ and
$\nu=\sqrt{\omega_0^2-u}$. Since $JH+HJ=0$,
$$
e^{-B_\varepsilon t}
=e^{-at}\left[
\cos(\nu t)I-\frac{\sin(\nu t)}{\nu}
(\omega_0J+\varepsilon H)\right].
$$
At every support time, $\sin(\omega_0t)=0$ and
$\cos(\omega_0t)=1$, so the derivative of this mean matrix with respect to $\varepsilon$ vanishes at zero. Since $C=I$, the derivative of the conditional noise covariance also vanishes. By Lemma 6.1, every fixed finite pair-moment vector consequently differs from its value at zero by $O(\varepsilon^2)$. It cannot have a lower Lipschitz bound proportional to $\varepsilon$.

On the other hand, the degree-two statistic
$$
g(x,y)=\frac{y_2x_1-y_1x_2}{2}
$$
has mean
$$
\beta(u)=
-\mathbb E\left[
e^{-aT}\frac{\omega_0\sin(T\sqrt{\omega_0^2-u})}
{\sqrt{\omega_0^2-u}}\right],
\qquad
\beta(0)=0,\qquad
\beta'(0)=\frac{\mathbb E[T e^{-aT}]}{2\omega_0}>0.
\tag{6.25}
$$
Differentiation is justified by bounded exponential-weighted time powers. By continuity, shrink $\varepsilon_0$ so that $\beta'$ has a positive lower bound on $[0,\varepsilon_0^2]$. Thus $\beta$ identifies $u$, and hence the nonnegative $\varepsilon$. This additional shrinking is necessary; the condition $\varepsilon_0\lt \min(a,\omega_0)$ alone does not ensure monotonicity on the whole interval.

The stationary pair average of $g$ has variance $O(n^{-1})$ uniformly on this compact curve, by Lemma 6.4 with
$\gamma=a-\varepsilon_0$. Project its value onto
$\beta([0,\varepsilon_0^2])$, invert $\beta$, and call the result $\widehat u_n$. It satisfies
$\sup\mathbb E|\widehat u_n-u|^2=O(n^{-1})$.
The square-root estimator then obeys
$$
\mathbb E|\sqrt{\widehat u_n}-\sqrt u|^2
\le\mathbb E|\widehat u_n-u|
=O(n^{-1/2}).
$$

For the matching lower bound, use the vanishing first derivative and the second-order Duhamel estimate
$$
\|e^{-B_\varepsilon t}-e^{-B_0t}\|
\le\frac{\varepsilon^2}{2}t^2e^{-\gamma t}
\quad(t\in\operatorname{supp}F).
\tag{6.26}
$$
The conditional noise covariance is at least
$(1-e^{-2\gamma h})I$, because $T\ge h$. Its difference from the zero-parameter covariance is bounded by a constant times
$\varepsilon^2t^2e^{-2\gamma t}$.
The Gaussian relative-entropy formula therefore gives a uniform-in-time $O(\varepsilon^4)$ bound per transition. For the timestamped path, and hence also after discarding the gaps,
$$
D_{\mathrm{KL}}(\mathbb P_\varepsilon^{(n)}
\|\mathbb P_0^{(n)})\le Cn\varepsilon^4.
$$
The two-point choice $\varepsilon_n=c n^{-1/4}$ gives the matching $n^{-1/2}$ squared-parameter-risk lower bound.

Finally,
$$
\sigma(\varepsilon)
=\frac{2a\omega_0^2}{a^2-\varepsilon^2}.
$$
As a function of $u=\varepsilon^2$, it is Lipschitz with a positive derivative bounded away from zero on the selected compact interval. The estimator of $u$ gives entropy-production mean squared error $O(n^{-1})$. The same two-point sequence has an entropy-production difference of order $n^{-1/2}$, yielding a matching $n^{-1}$ lower bound. $\square$

The non-origin-lattice hypothesis in the full-model differential theorem thus has a substantive role. Compact identifiability by itself does not give a nondegenerate Jacobian or a Lipschitz inverse. The statistical rate can also depend on the target functional, even along the same identifiable model curve.

## 7. Fixed-clock sample complexity at high rotation frequencies

The preceding nonuniformity has a quantitative counterpart for a fixed family of clocks. This section holds the clock fixed and lets the known frequency band move to higher frequencies. The statement concerns the number of observed transitions required for a fixed relative accuracy, not the exact minimax risk at every sample size.

Fix $a,\lambda,t_0>0$ and an integer $m\ge1$. Let
$$
T=t_0+G,\qquad G\sim\operatorname{Gamma}(m,\lambda),
\tag{7.1}
$$
where $\lambda$ is a rate. Consider the planar models $B_\omega=aI+\omega J$, $D=aI$, $C=I$, and $\sigma_\omega=2\omega^2/a$. The clock, $a$, and the positive-frequency band $[\Omega,2\Omega]$ are known; realized gaps remain unobserved. Denote the stationary law of $n+1$ consecutive states by $\mathbb P_\omega^{(n)}$.

### Theorem 7.1. A matching high-frequency sample-complexity law

Fix $0\lt \rho\lt 3/5$ and $0\lt \delta\lt 1/4$. Define $n_*(\Omega;\rho,\delta)$ as the least integer $n\ge1$ for which some real-valued measurable estimator using the complete path satisfies
$$
\sup_{\omega\in[\Omega,2\Omega]}
\mathbb P_\omega\!\left(
\left|\widehat\sigma/\sigma_\omega-1\right|>\rho\right)
\le\delta .
\tag{7.2}
$$
For the fixed clock (7.1), there are positive finite constants $c,C,\Omega_0$, depending only on $a,\lambda,t_0,m,\rho,\delta$, such that
$$
c\Omega^{2m}\le n_*(\Omega;\rho,\delta)
\le C\Omega^{2m}\qquad(\Omega\ge\Omega_0).
\tag{7.3}
$$
The lower bound applies to all full-path estimators, including independent randomization. An explicit estimator based only on the lag-one complex cross moment attains the upper bound.

The strict minimum gap $t_0>0$ is essential to the proof below. No version of (7.3) for an unshifted Gamma clock is asserted.

#### Lemma 7.2. Quantitative angular averaging in chi-square

Let $\mathbb P_\infty^{(n)}$ be the stationary angular-average experiment from Section 5, using the clock (7.1). There is a finite constant $C_m=C_m(a,\lambda,t_0)$ such that, for $\omega>0$,
$$
\chi^2(\mathbb P_\omega^{(1)}
\Vert\mathbb P_\infty^{(1)})\le C_m\omega^{-2m},
\qquad
D_{\mathrm{KL}}(\mathbb P_\omega^{(n)}
\Vert\mathbb P_\infty^{(n)})
\le nC_m\omega^{-2m}.
\tag{7.4}
$$
**Proof.** Put $\nu=\pi\otimes\pi$, $S=|x|^2+|y|^2$, $r=e^{-at}$, and $U_\theta=x\cdot R_\theta y$. The fixed-time transition density divided by $\pi(y)$ is
$$
h(t,\theta;x,y)
=\frac{1}{1-r^2}
\exp\!\left(\frac{2rU_\theta-r^2S}{2(1-r^2)}\right).
\tag{7.5}
$$
The sign chosen for the rotation does not affect the estimates. In the weighted Hilbert space with norm
$\|u\|_\beta^2=\int |u|^2e^{\beta S}\,d\nu$, Gaussian integration gives
$$
\|h(t,\theta)\|_\beta^2
=\{[1+r^2-2\beta(1-r^2)]^2-4r^2\}^{-1}
\tag{7.6}
$$
when $0\le\beta\lt (1-r)/(2(1+r))$. To see this, rotate $y$ and evaluate the two identical two-dimensional Gaussian integrals; their quadratic-form eigenvalues are $(1-r)/(1+r)-2\beta$ and $(1+r)/(1-r)-2\beta$.

Set $r_0=e^{-at_0}\lt 1$, $\kappa=(1-r_0)/(2(1+r_0))$, $\beta=\kappa/4$, and $\beta_1=2\beta$. Equation (7.6) gives the uniform bound
$$
\sup_{t\ge t_0,\theta}\|h(t,\theta)\|_{\beta_1}
\le C_0
:=\{(1-r_0^2)\sqrt{\kappa(1-\kappa)}\}^{-1}.
\tag{7.7}
$$
For every fixed integer $j\ge0$,
$$
B_j:=\sup_{t\ge t_0,\theta}
\|\partial_t^j h(t,\theta)\|_\beta\lt \infty .
\tag{7.8}
$$
For completeness, write $\partial_t^jh=P_jh$, with
$$
P_0=1,\quad
P_1=-ar\left[
\frac{2r}{1-r^2}
+\frac{(1+r^2)U_\theta-rS}{(1-r^2)^2}\right],
\quad
P_{j+1}=-ar\,\partial_rP_j+P_jP_1.
\tag{7.9}
$$
Each $P_j$ is polynomial in $S,U_\theta$, with rational coefficients in $r$ bounded on $[0,r_0]$. Use $|U_\theta|\le S/2$ and
$$
\|S^\ell h\|_\beta
\le\left(\frac{2\ell}{e\beta}\right)^\ell C_0
\quad(\ell\ge1),
\tag{7.10}
$$
which follows by maximizing $s^{2\ell}e^{-\beta s}$. This proves (7.8), justifies Hilbert-space differentiation, and gives a finite explicit recipe for the constants.

Write $H(t,\theta)=h(t,\theta)-\bar h(t)$, where $\bar h$ is its angular average. On zero-mean periodic Hilbert-valued functions define
$$
(\mathcal Au)(\theta)
=\int_0^\theta u(s)\,ds
-\frac1{2\pi}\int_0^{2\pi}\int_0^v u(s)\,ds\,dv .
$$
This is a zero-mean periodic antiderivative, commutes with $\partial_t$, and has sup-norm operator bound $4\pi$. Along $\theta=\omega t$,
$$
\frac{d}{dt}(\mathcal AV)(t,\omega t)
=\partial_t\mathcal AV(t,\omega t)+\omega V(t,\omega t).
$$
Apply this identity $m$ times to $V=fH$, where
$$
f(t)=\frac{\lambda^m}{(m-1)!}
(t-t_0)^{m-1}e^{-\lambda(t-t_0)},\qquad t\ge t_0.
$$
All boundary terms at infinity vanish. At $t_0$, the derivatives of $f$ through order $m-2$ vanish and $f^{(m-1)}(t_0+)=\lambda^m$; for $m=1$ only this last boundary statement is needed. Thus, if $p_\omega,p_\infty$ are the pair densities relative to $\nu$,
$$
\|p_\omega-p_\infty\|_\beta\le M_m\omega^{-m},
\quad
M_m=2(4\pi)^m\left[
\lambda^mB_0+
\sum_{j=0}^m{m\choose j}\|f^{(m-j)}\|_1B_j
\right].
\tag{7.11}
$$
The derivatives are one-sided derivatives on $[t_0,\infty)$; the integration by parts already accounts for endpoint jumps of a zero extension. Leibniz expansion shows $\|f^{(k)}\|_1\le(2\lambda)^k$ for $0\le k\le m$, so $M_m$ is finite.

To control the denominator in chi-square, let
$$
r_1=\frac{2\beta}{1+2\beta},\quad
t_1=\max\{t_0,-a^{-1}\log r_1\},\quad
\eta_m=\mathbb P(T\ge t_1)>0.
$$
For $t\ge t_1$, (7.5) and $U_\theta\ge-S/2$ imply
$h(t,\theta)\ge\exp[-rS/(2(1-r))]\ge e^{-\beta S}$.
Hence $p_\infty\ge\eta_me^{-\beta S}$, and
$$
\int\frac{(p_\omega-p_\infty)^2}{p_\infty}\,d\nu
\le\eta_m^{-1}M_m^2\omega^{-2m}.
$$
This proves the first bound with $C_m=\eta_m^{-1}M_m^2$. The Erlang tail $\eta_m=e^{-\lambda(t_1-t_0)}
\sum_{j=0}^{m-1}[\lambda(t_1-t_0)]^j/j!$ is explicit.
Both kernels preserve $\pi$. The chain rule for relative entropy gives the path divergence as $n$ times the pair divergence, and $D_{\mathrm{KL}}\le\chi^2$ proves the second bound. $\square$

#### Lemma 7.3. Exact covariance of the empirical complex moment

Let $Z_j=(Y_{j,1}+iY_{j,2})/\sqrt2$,
$R_j=Z_{j+1}\overline Z_j$, and $\widehat c_n=n^{-1}\sum_{j=0}^{n-1}R_j$. For any independent positive clock, set
$c_\omega=\mathbb E e^{-(a+i\omega)T}$ and $s=\mathbb E e^{-2aT}\lt 1$. Then
$$
\mathbb E|R_0-c_\omega|^2=1+s-|c_\omega|^2,
\quad
\mathbb E[(R_0-c_\omega)\overline{(R_k-c_\omega)}]
=|c_\omega|^2s^{k-1}\quad(k\ge1).
\tag{7.12}
$$
Consequently,
$$
\mathbb E|\widehat c_n-c_\omega|^2
\le V_s/n,\qquad
V_s=1+s+\frac{2s}{1-s}.
\tag{7.13}
$$
**Proof.** Conditional on the gaps, the complex process is a proper centered Gaussian process with $\mathbb E|Z_j|^2=1$. The fourth-moment formula gives
$\mathbb E|R_0|^2=1+s$.
Alternatively, for the lagged covariance, use the radial polynomial
$V(x)=|z(x)|^2-1$. Forward and reverse stationary conditioning give
$\mathbb E[R_0-c_\omega\mid Y_0]=c_\omega V(Y_0)$ and
$\mathbb E[R_0-c_\omega\mid Y_1]=c_\omega V(Y_1)$.
In the reverse identity the rotation is conjugated, and conjugating $Z_0$ restores the coefficient $c_\omega$.
The sampled kernel satisfies $KV=sV$ and $\mathbb E_\pi V^2=1$.
Markov conditioning yields (7.12).
Summing the covariances gives
$$
\mathbb E|\widehat c_n-c_\omega|^2
=\frac{n(1+s-|c_\omega|^2)
+2|c_\omega|^2\sum_{k=1}^{n-1}(n-k)s^{k-1}}{n^2}.
$$
Use $|c_\omega|^2\le s$ and the geometric series to obtain (7.13). $\square$

#### Proof of Theorem 7.1

For the lower bound, Lemma 7.2 and Pinsker give
$$
\|\mathbb P_\Omega^{(n)}-\mathbb P_{2\Omega}^{(n)}\|_{\mathrm{TV}}
\le(1+2^{-m})\sqrt{\frac{nC_m}{2\Omega^{2m}}}.
\tag{7.14}
$$
This is at most $1/2$ if
$n\le\Omega^{2m}/[2C_m(1+2^{-m})^2]$.
The entropy rates are in ratio four, so their relative-error success intervals are disjoint for $\rho\lt 3/5$.
For the disjoint success events $A,B$, the inequality $P(A)+Q(B)\le1+\|P-Q\|_{\mathrm{TV}}$ forces one failure probability to be at least $1/4$, excluding (7.2) for $\delta\lt 1/4$. Independent randomization preserves the bound by taking a common product with the seed law.

For the upper bound, put $L=\lambda+a$ and $A_m=e^{-at_0}\lambda^m$. The clock transform gives
$$
c_\omega=e^{-(a+i\omega)t_0}
\left(\frac{\lambda}{L+i\omega}\right)^m,\quad
r(\omega):=|c_\omega|
=\frac{A_m}{(L^2+\omega^2)^{m/2}},
\quad
s=e^{-2at_0}\left(\frac{\lambda}{\lambda+2a}\right)^m.
$$
Project $|\widehat c_n|$ onto $[r(2\Omega),r(\Omega)]$, obtaining $\widehat r$, and define
$$
\widehat\sigma_n
=\frac2a\left[
\left(\frac{A_m}{\widehat r}\right)^{2/m}-L^2
\right].
\tag{7.15}
$$
Projection prevents division by zero and cannot increase the distance to $r(\omega)$. Modulus is also 1-Lipschitz. The inversion's absolute derivative on this interval is bounded by
$4(L^2+4\Omega^2)^{m/2+1}/(amA_m)$.
For $\Omega\ge L$, Lemma 7.3 and $\sigma_\omega\ge2\Omega^2/a$ therefore give
$$
\sup_{\omega\in[\Omega,2\Omega]}
\mathbb E_\omega\left|
\frac{\widehat\sigma_n}{\sigma_\omega}-1
\right|^2
\le
\frac{4\,5^{m+2}V_s}{m^2A_m^2}
\frac{\Omega^{2m}}n.
\tag{7.16}
$$
Chebyshev proves (7.2) once $n$ exceeds a fixed multiple of $\Omega^{2m}$. Increasing $\Omega_0$ absorbs the integer rounding. $\square$

The clock has mean $t_0+m/\lambda$ and variance $m/\lambda^2$. For any prescribed $\mu,\varepsilon>0$ and any fixed integer $m$, choose $\lambda$ large enough that $m/\lambda\lt \mu$ and $m/\lambda^2\lt \varepsilon$, then set $t_0=\mu-m/\lambda$. Thus (7.3) also occurs at any fixed prescribed mean and arbitrarily small fixed timing variance. None of these clock parameters changes with $\Omega$.

The polynomial exponent arises from the order at which the clock density starts at its strictly positive minimum gap. The upper estimator uses one complex second-order statistic, but the lower bound controls the entire observation experiment; further statistics cannot improve the exponent for the fixed-accuracy question (7.2). The constants are not claimed sharp, and the result does not cover unknown damping, general drift matrices, sensor noise, timestamped data, or exact local risk at very large $n$. Classical random-sampling transform formulas and covariance aliasing thresholds are not contributions claimed here.

## 8. Consequences and precise scope

The support condition classifies identification from the complete pair law over the full stable strictly elliptic OU class. The differential argument in Section 6 also excludes infinitesimal aliases for a non-origin-lattice clock, allowing finite observable moments to act as stable coordinates on every compact subset. Neither conclusion follows merely by assuming that a scalar second-order Laplace transform is injective on the entire right half-plane.

There is no contradiction between compact recovery and the hierarchy obstruction. For a fixed clock and a fixed compact parameter set, a sufficiently high but finite moment degree works. Proposition 4.6 constructs a single smooth clock for which no one finite degree works over all frequencies, and supplies an explicit degree lower bound as the band expands. Its indistinguishable family changes with the degree; two fixed distinct models cannot agree at every order.

The full-data unbounded-class obstruction is also compatible with regular compact recovery. Its finite-path laws coalesce while the target escapes to infinity. Section 7 resolves one quantitative instance of that loss of uniformity: for a fixed shifted-Erlang clock of integer shape $m$, a frequency band $[\Omega,2\Omega]$ requires $\Theta(\Omega^{2m})$ transitions for fixed relative accuracy and confidence. This lower bound concerns the entire path, although a cross-moment estimator achieves the upper bound. It is not a formula for the exact local risk at every sample size.

The general compact theorem is an existence and statistical-rate theorem. It does not give a universal numerical degree, practical complexity bound for global moment inversion, or uniform constants over all clocks and compact sets. The high-amplitude limit used in the identification proof is not itself a finite-sample algorithm. The explicit planar degree certificate and high-frequency estimator have the additional assumptions stated in their respective results.

All results assume independent identically distributed positive gaps, full state observation without measurement error, stable strictly elliptic dynamics, and a known clock distribution including its absolute time scale. State-dependent or unknown clocks, singular diffusions, hidden spatial coordinates, sensor noise, unknown damping in the high-frequency theorem, noninteger or unshifted Gamma complexity laws, and other time-reversal conventions are not settled here. Classical Gamma aliasing thresholds, general moment estimation, Gaussian formulas, and generic minimax or confidence mechanisms are not counted as contributions.

## References

[1] H. S. Shapiro and R. A. Silverman. *Alias-Free Sampling of Random Noise*. Journal of the Society for Industrial and Applied Mathematics **8**(2), 225-248 (1960). DOI: [10.1137/0108013](https://doi.org/10.1137/0108013). The 1959 technical-report version was consulted for the classical examples; formal-publication metadata were checked separately.

[2] R. Srivastava and D. Sengupta. *Effect of Inter-Sample Spacing Constraint on Spectrum Estimation With Irregular Sampling*. IEEE Transactions on Information Theory **57**(7), 4709-4719 (2011). DOI: [10.1109/TIT.2011.2146510](https://doi.org/10.1109/TIT.2011.2146510). Accessible author manuscript: [arXiv:1004.4686](https://arxiv.org/abs/1004.4686).

[3] Y. Aït-Sahalia and P. A. Mykland. *The Effects of Random and Discrete Sampling when Estimating Continuous-Time Diffusions*. Econometrica **71**(2), 483-549 (2003). DOI: [10.1111/1468-0262.t01-1-00416](https://doi.org/10.1111/1468-0262.t01-1-00416). Accessible author-hosted published text: [random.pdf](https://www.princeton.edu/~yacine/random.pdf).

[4] D. Duffie and P. Glynn. *Estimation of Continuous-Time Markov Processes Sampled at Random Time Intervals*. Econometrica **72**(6), 1773-1808 (2004). DOI: [10.1111/j.1468-0262.2004.00553.x](https://doi.org/10.1111/j.1468-0262.2004.00553.x). Accessible author-hosted text: [DuffieG04.pdf](https://web.stanford.edu/~glynn/papers/2004/DuffieG04.pdf).

[5] J. Chorowski and M. Trabs. *Spectral estimation for diffusions with random sampling times*. Stochastic Processes and their Applications **126**(10), 2976-3008 (2016). DOI: [10.1016/j.spa.2016.03.009](https://doi.org/10.1016/j.spa.2016.03.009). Accessible author manuscript: [arXiv:1503.00466v3](https://arxiv.org/abs/1503.00466v3).

[6] W. Guo and L. Li. *Parametric inference for discretely observed subordinate diffusions*. Statistical Inference for Stochastic Processes **22**, 77-110 (2019). DOI: [10.1007/s11203-017-9165-5](https://doi.org/10.1007/s11203-017-9165-5). The accessible [arXiv manuscript](https://arxiv.org/abs/1706.05486) was inspected; its displayed revision date is later than the journal publication.

[7] I. Di Terlizzi. *Force-Free Kinetic Inference of Entropy Production*. Physical Review Letters **135**, 237101 (2025). DOI: [10.1103/fsph-437v](https://doi.org/10.1103/fsph-437v). The formal open-access text, including equations (5)-(6), was consulted.

[8] L. J. Gleser and J. T. Hwang. *The Nonexistence of 100(1-alpha)% Confidence Sets of Finite Expected Diameter in Errors-in-Variables and Related Models*. The Annals of Statistics **15**(4), 1351-1362 (1987). DOI: [10.1214/aos/1176350597](https://doi.org/10.1214/aos/1176350597). Journal metadata were verified; the generalized mechanism and its proof were read in [9].

[9] J. Moss. *Infinite diameter confidence sets in Hedges' publication bias model*. Journal of the Korean Statistical Society **51**, 946-960 (2022). DOI: [10.1007/s42952-022-00169-1](https://doi.org/10.1007/s42952-022-00169-1). The open-access Theorem 4 and appendix proof were consulted.

[10] A. Zhu, B. W. Soh, G. A. Pavliotis, and Q. Li. *Identifiable learning of dissipative dynamics*. Nature Communications **17**, 9460 (2026). DOI: [10.1038/s41467-026-76255-3](https://doi.org/10.1038/s41467-026-76255-3). Comparison uses the accessible [author manuscript](https://arxiv.org/html/2510.24160v2), especially the representation theorems and Appendix C.2; no equivalence to a later uninspected journal revision is assumed.

[11] Anonymous. *Fixed time-asymmetric correlations with arbitrarily weak dissipation*. Self-published candidate, version 1.0.0-candidate (2026). DOI: [10.5281/zenodo.23721112](https://doi.org/10.5281/zenodo.23721112). The primary record and accessible manuscript claims were inspected. This is not used as a proof dependency or as a peer-reviewed contribution.

[12] L. Da Costa and G. A. Pavliotis. *The entropy production of stationary diffusions*. Journal of Physics A: Mathematical and Theoretical **56**, 365001 (2023). DOI: [10.1088/1751-8121/acdf98](https://doi.org/10.1088/1751-8121/acdf98). The accessible [author manuscript](https://arxiv.org/abs/2212.05125), Section 5.1, contains the OU formulas used as background.


[13] M. Adès, J.-P. Dion, and B. MacGibbon. *Quasi-likelihood estimation for Ornstein-Uhlenbeck diffusion observed at random time points*. Serdica Mathematical Journal **31**(4), 291-308 (2005). [Formal journal text](https://www.math.bas.bg/serdica/2005/2005-291-308.pdf). Sections 3-4 and the discussion immediately after equation (17) were checked; the consistent approximate estimator and conjectural normality statements are distinguished.

[14] Y. Aït-Sahalia and P. A. Mykland. *Estimators of Diffusions with Randomly Spaced Discrete Observations: A General Theory*. The Annals of Statistics **32**(5), 2186-2222 (2004). DOI: [10.1214/009053604000000427](https://doi.org/10.1214/009053604000000427). The [author-hosted formal text](https://www.princeton.edu/~yacine/gmmrandom.pdf), introduction, Sections 2.1-2.2, Assumption 3, and the small-spacing asymptotic regime were consulted.

# Appendix B. Finite-clock recovery and arbitrary-clock population identification

The following part preserves the finite-clock quantitative inverses and arbitrary-clock population results. Its numbered sections, theorems, and equations are local to Appendix B; references to the earlier study mean Appendix A.

## Explicit recovery of Ornstein–Uhlenbeck dynamics with finitely supported hidden clocks

We study a stationary Ornstein–Uhlenbeck process whose independent sampling gaps range over finitely many positive times. The sampled states are observed in order and the individual gaps are latent. If the clock has $s$ known atoms and weights, we recover each labelled transition matrix by Gaussian-chaos moments of orders at most $2s$, independently of the state dimension. The inverse has an explicit global stability bound on a uniformly elliptic bounded drift class. A quantitative short-time composition then gives drift and diffusion recovery for a nonlattice clock. When the clock is unknown with $s$ atoms, the full chaos arrays through order $2s-1$ identify its probabilities and transition matrices, and this order is necessary in the worst case. For an arbitrary unknown gap distribution the complete pair law identifies the clock and generator up to a common scaling on the nonlattice class. The finite-degree result supplements the full-law and compactness-based results for general clocks.

### 1. Observations and theorem

Write $dX_t=-B X_t\,dt+\sqrt{2D}\,dW_t$, with $D$ positive definite and $B$ stable in the positive-real-part convention. The marginal law is $N(0,C)$, with $BC+CB^\top=2D$. Whiten the two observed states by $C^{-1/2}$ and write $A=C^{-1/2}BC^{1/2}$. In these coordinates, the time-$t$ transition is $E(t)=e^{-tA}$, and the symmetric part of $A$ is positive definite. The marginal supplies $C$. For the stated uniform bounds assume $\|A\|_{\mathrm{op}}\le L$ and $(A+A^\top)/2\succeq\alpha I$ with $L\ge\alpha>0$.

Let $t_1\lt \cdots\lt t_s$ be the distinct gaps and let $\pi_j>0$ be their probabilities. The two whitened states are $U,V$. For each coordinate $i$ and multi-index $\nu$ with $|\nu|=k$, use the observable

$$
 M_{i,\nu}=\sqrt{\frac{\prod_l\nu_l!}{k!}}\,\mathbb E\left[h_k(U_i)\prod_l h_{\nu_l}(V_l)\right],
$$

where $h_k$ is the probabilists' Hermite polynomial divided by $\sqrt{k!}$. Its degree in either state is $k$. Use these observables as coefficients to evaluate the expectation of polynomials in the latent column $E(T)e_i$. Define

$$
 r_{ij}=\|E(t_j)e_i\|^2,\quad
 R_{i,k}=\sum_j\pi_j r_{ij}^k,\quad
 Z_{i,k}=\sum_j\pi_jE(t_j)e_i\,r_{ij}^k .
$$

The last two arrays are linear combinations of entries of $M$, of orders $2k$ and $2k+1$ respectively. The same linear combinations apply to every drift.

**Theorem 1.** For a known clock, $R_{i,k}$ for $1\le k\le s$ and $Z_{i,k}$ for $0\le k\le s-1$ determine the transition matrices $E(t_j)$, with time labels. Put $a=\min_j\pi_j$ and choose $0\lt \rho\le1$ with

$$
 \rho\le 2\alpha e^{-2Lt_s}\min_{j\lt s}(t_{j+1}-t_j)
$$

when $s\ge2$, or use $\rho=1$ for $s=1$. Compare experiments with the same clock and possibly different drifts in the stipulated class. Let $\epsilon$ be the maximum absolute difference among the radial scalars and the maximum Euclidean difference among the vector entries. Then

$$
 \max_j\|E(t_j)-E'(t_j)\|_{\mathrm{op}}
 \le \sqrt d\,a^{-1}(2/\rho)^{s-1}
       [1+(s-1)a^{-1}(4/\rho)^{s-1}]\,\epsilon.
 \tag{1}
$$

If integers $m_j$ give $h=\sum_jm_jt_j$ with $0\lt h\le L^{-1}\log(3/2)$, they give an inverse for $A$. For $J=\sum_j|m_j|$ and $R=e^{Lt_s}$,

$$
 \|A-A'\|_{\mathrm{op}}\le \frac{2J R^{J+1}}h\max_j\|E(t_j)-E'(t_j)\|_{\mathrm{op}}.
 \tag{2}
$$

Every nonlattice finite clock admits such integers. If $C$ is known, $D$ is recovered by the Lyapunov identity. If it is unknown, the first marginal supplies its value. The bounds also give stability when the covariance varies in a fixed positive-definite compact class, using the unwhitened pair moments and the marginal to construct the same features.

### 2. Derivation and ordered moment inversion

Condition on $T=t_j$. The joint Gaussian law has the cross-covariance column $E(t_j)e_i$ between $U_i$ and $V$. The product of the Gaussian exponential generating functions of $U_i$ and $V$ has conditional expectation $\exp(z\,w^\top E(t_j)e_i)$, after cancelling both marginal quadratics. Equating the coefficient of $z^k w^\nu$ gives

$$ M_{i,\nu}=\sum_j\pi_j (E(t_j)e_i)^\nu. $$

For each unit vector $u$, $\|E(t)u\|\le1$ and $\|E(t)u\|\ge e^{-Lt}$ in this model. Indeed the first bound follows from differentiating the squared norm and the second from $\|E(t)^{-1}\|\le e^{Lt}$. Its derivative is at most $-2\alpha e^{-2Lt_s}$ for $0\le t\le t_s$. Thus each of the ordered lists $r_{i,j}$ is decreasing with adjacent separation at least $\rho$.

**Lemma 2.** Consider two increasing lists $x_1,\ldots,x_s$ and $y_1,\ldots,y_s$ in $[0,1]$, each with consecutive gaps at least $\rho$. Give their entries the same known probabilities $w_1,\ldots,w_s$ in this order. If the weighted power sums of degrees $1,\ldots,s$ differ by at most $\eta$, then

$$\max_j|x_j-y_j|\le (\min_j w_j)^{-1}(4/\rho)^{s-1}\eta.\tag{3}$$

For the proof let $H$ be the difference of their cumulative distribution functions. It is the sum of signed indicators of the intervals between $x_j$ and $y_j$, with absolute weights $w_j$. Ignore empty intervals. For two intervals with opposite signs, their endpoints are ordered and the right endpoint of the earlier interval is at least $\rho$ away from the left endpoint of the later one. This follows by using the appropriate one of the two ordered lists in which both those endpoints occur. Hence opposite contributions never cancel, and $\int |H|=\sum_jw_j|x_j-y_j|$. Insert one root at the midpoint of each gap between consecutive sign groups. Both endpoints of any sequence of ordered intervals are nondecreasing in the index, so every point where $H$ is nonzero is at least $\rho/2$ from each inserted root. For the resulting monic polynomial, choose an overall sign so that it has the sign of $H$ on that support. Its degree is at most $s-1$, its coefficient one-norm is at most $2^{s-1}$, and its absolute value on the support is at least $(\rho/2)^{s-1}$. The moment identity $\int_0^1 u^k H(u)\,du=(\sum_j w_j y_j^{k+1}-\sum_jw_j x_j^{k+1})/(k+1)$ bounds its integral against $H$ by $2^{s-1}\eta$. This proves (3).

Apply (3) in reverse clock order to determine $r_{ij}$. For exact data one solves the $s$ power-sum equations on the compact ordered region with separation $\rho$. The lemma supplies uniqueness and a quantitative inverse. Approximate data can use nearest feasible moment vectors, found to arbitrary precision by successively finer ordered grids with gap at least $\rho/2$. These grids are dense at all points with gap at least $\rho$ when the order contains two or more atoms. The exact formula below is used on the recovered vector of nodes. For a stability estimate between two true systems keep the Lagrange polynomial $\ell_j(u)=\prod_{l\ne j}(u-r_{il})/(r_{ij}-r_{il})$ fixed at the first system's radii. Its coefficient one-norm is bounded by $(2/\rho)^{s-1}$. The weighted vector moment of $\ell_j$ in the first system is exactly $\pi_j E(t_j)e_i$. In the second, its difference from $\pi_jE'(t_j)e_i$ is at most $(s-1)(2/\rho)^{s-1}\max_l|r_{il}-r_{il}'|$, by the derivative bound on $[0,1]$, the total mass one, and the norm bound on all columns. Dividing by $\pi_j\ge a$, using (3), and summing squared column bounds proves (1).

### 3. Time composition and information near aliasing

The exact matrices commute and $\prod_j E(t_j)^{m_j}=e^{-hA}$. The norm distance of the right side from $I$ is at most $e^{hL}-1\le1/2$. The convergent matrix logarithm series gives $-hA$. It is 2-Lipschitz on this norm ball, by telescoping products in each term. To bound the input product difference between two models, expand it into $J$ factors of norms at most $R$ and telescope. The inverse factor differences are bounded by $R^2$ times the original matrix difference. This proves (2). A nonlattice finite support contains two times with irrational ratio. Their integer span contains arbitrarily small positive elements, by rational approximation. Searching integer pairs with verified inequalities suffices when the times are supplied with convergent enclosures. The method does not require numerical evaluation of a large-time matrix logarithm on a branch cut.

For a direct obstruction to any uniform inverse bound over nonlattice clocks, take the planar drifts $a_0I+bJ_0$ and $a_0I+(b+\omega)J_0$, with $J_0$ the skew generator of rotations and $a_0>0$. Their transition-matrix difference at $t$ has norm $e^{-a_0t}|e^{\mathrm i\omega t}-1|$. The radial features agree exactly. The Euclidean difference of each corresponding vector feature is bounded by $\max_j|e^{\mathrm i\omega t_j}-1|$. Thus (1) can stably retrieve the matrices even when they are nearly temporally aliased, but a drift inverse from these features must have Lipschitz constant at least $|\omega|/\max_j|e^{\mathrm i\omega t_j}-1|$ on any class containing this pair. Choosing distinct nonlattice times approaching a common lattice for a fixed allowable $\omega$ makes this ratio diverge. The estimate in (2) is an explicit certificate, with no matching upper dependence on near resonance asserted.

For any fixed certified clock and compact bounds the feature estimator has squared error $O(1/n)$ in the known-covariance model. Indeed the stationary sampled transition contracts the centered Gaussian $L^2$ space by at most $e^{-\alpha t_1}$, using its action on each chaos and averaging. For a function of a stationary pair, condition on the interposed states to bound its covariances at lag $k\ge1$ by its second moment times the contraction factor to the power $k-1$. Each fixed feature has uniformly bounded second moment by Cauchy–Schwarz and the fixed Gaussian marginals. Thus empirical features have uniformly bounded covariance sums and squared moment error $O(1/n)$. Projecting to the compact true feature image and using (1) and (2) gives the stated risk bound. When $C$ varies over a fixed positive-definite compact class, estimate marginal and unwhitened pair moments jointly and project in that feature space. Whitening is uniformly Lipschitz on the covariance class and the transformed moments are finite linear combinations with Lipschitz coefficients. This gives the same rate. The error constants depend on the clock, dimension, and class bounds.

### 4. Recovery when the finite clock is unknown

**Theorem 3.** Suppose the clock has $s$ distinct positive gaps and all weights are unknown. The arrays $R_{i,k}$ for $0\le k\le2s-1$ and $Z_{i,k}$ for $0\le k\le s-1$ determine the ordered transition matrices and weights. If the clock is nonlattice, these arrays and the state marginal determine the drift, diffusion, and clock distribution up to rescaling $(B,D,t_j)\mapsto(c B,cD,t_j/c)$ for $c>0$.

For a fixed input coordinate, the monic polynomial $P(u)=\prod_j(u-r_{ij})$ is determined by the equations $\sum_j\pi_jr_{ij}^k P(r_{ij})=0$, $0\le k\le s-1$. Its coefficients solve a linear system with the positive definite moment matrix of a measure with exactly $s$ distinct atoms. Its largest power-sum input has degree $2s-1$. The roots of $P$ determine the sorted radii, and the positive weights are then recovered by the first $s$ moments and Vandermonde inversion. The vector moments against the Lagrange polynomials recover the labelled columns as in Section 2. Strict norm decrease labels every column by the same clock ordering, also when some probabilities are equal. This determines each $E(t_j)$ in one and the same coordinate system.

Put $\lambda=\operatorname{tr}(A)/d>0$. The observed quantity $-d^{-1}\log\det E(t_j)=\lambda t_j$ determines all normalized times $u_j$. With normalized drift $A/\lambda$ the matrices are $e^{-u_j(A/\lambda)}$. The ratios of the $u_j$ determine whether their clock is lattice. For a nonlattice clock two normalized drifts giving the same matrices also give the same semigroup on the dense integer span of these times, then everywhere by continuity, and hence have the same derivative at zero. Given a norm bound the recovery is also constructive by the short composition above, now for the normalized times and normalized drift. The stationary covariance and Lyapunov identity give the normalized diffusion. Multiplying the physical drift and diffusion by $c$ and dividing all gaps by $c$ leaves every sampled transition law unchanged. On the lattice class further ambiguity is possible, for example by adding a whole common rotation between all sampled states of a planar isotropic model.

### 5. Sharp degree with an unknown finite clock

The preceding radial certificate uses only the specified scalar and vector arrays. The full polynomial arrays permit a lower order for the unknown clock.

**Theorem 4.** For each $s\ge1$, the marginal and the arrays $M_{i,\nu}$ through $|\nu|=2s-1$ identify the time-ordered transition matrices and the clock weights of every hidden $s$-atom positive clock. In the worst case the order $2s-1$ is necessary, even in the isotropic drift family and, for $s\ge2$, even among nonlattice clocks.

For the upper bound fix a column and put $v_j=E(t_j)e_i$. These points are distinct by strict norm decrease. There is a deterministic list of $(d-1)\binom{s}{2}+1$ possible projection vectors of the form $(1,z,\ldots,z^{d-1})$ with distinct real $z$, one of which separates all $s$ points. For each pair, collision is a zero of a nonzero polynomial of degree at most $d-1$. The upper bound on forbidden $z$ proves the claim. For each direction test the rank of the scalar Hankel matrix obtained from the projected moments. Its rank is $s$ precisely when the projected values are all distinct. For a separating direction, the scalar moments through order $2s-1$ give the $s$ ordered projections and their weights by the positive Hankel system of Section 4. The vector moments against powers of this projection through degree $s-1$ determine the $s$ labelled vectors by Vandermonde inversion. These integrands have vector-polynomial degree at most $s\le2s-1$. Finally sort the recovered vectors by norm, which aligns the physical time labels across columns even when projection orders or mixing weights differ.

For the lower bound choose $2s$ increasing numbers $0\lt x_1\lt \cdots\lt x_{2s}\lt 1$ and write $c_i=1/\prod_{j\ne i}(x_i-x_j)$. The coefficients alternate strictly in sign. The leading-coefficient identity in polynomial interpolation gives $\sum_i c_i x_i^k=0$ for $0\le k\le2s-2$. The positive and negative parts have equal nonzero mass, and their normalized laws are two different probability measures with exactly $s$ atoms and the same first $2s-2$ moments. In any state dimension take the drift $A=I$ and realize each atom by the gap $t_i=-\log x_i$, for which $E(t_i)=x_i I$. The two sampled Gaussian pair laws agree on all chaos correlations through order $2s-2$. They agree even on all pair polynomials of total degree at most $4s-3$, since only equal orders in the two marginal chaoses contribute. Choosing the $x_i$ as reciprocals of distinct primes ensures that each clock with $s\ge2$ is nonlattice. The two clocks remain different even after allowing a common drift–clock scaling because the normalized drift trace is fixed here and their normalized supports are disjoint. This proves sharpness.

### 6. A common-scale ambiguity for fully unknown clock laws

**Theorem 5.** Let the clock be an arbitrary probability law on $(0,\infty)$, independent of the process, with no moment condition. The complete stationary pair law identifies the law of the latent transition matrix $E(T)$. Consequently it identifies the distribution of the normalized gap $\lambda T$, where $\lambda=\operatorname{tr}(A)/d$. On the nonlattice class it also identifies $A/\lambda$. The physical drift, diffusion, and clock law are thus determined up to the common scaling in Theorem 3.

The marginal gives the whitening. For each coordinate column, the full Gaussian-chaos sequence supplies all moments of $E(T)e_i$. This is a probability law in the compact unit ball, so polynomials determine it. Its norm is a strictly decreasing continuous function of the common gap, and therefore determines that gap within the given model. To couple columns whose laws have been found separately, let $z$ be uniform on $(0,1)$ and use the $z$-quantile of each column norm as its radius. The law of a column is supported on the deterministic vector graph over its own radius, so the corresponding column is well defined almost everywhere. This coupling is correct: all the norms are functions of one random gap through strictly decreasing functions, and the same upper-tail probability for that gap gives the same quantile rank in every coordinate. Quantile intervals at atoms are shared and have the atom's probability. Hence the complete pair law determines the joint law of the columns and therefore of $E(T)$.

The measurable function $-d^{-1}\log\det E(T)$ gives the normalized gap. The support graph of normalized time versus matrix determines the continuous curve $u\mapsto e^{-u A/\lambda}$ on its time support, including atoms. Two continuous curves agreeing almost everywhere for the common time law agree on its support. The integer span of that support is dense unless it is contained in a lattice through the origin. Equality extends to the dense span by the semigroup law, including inverses at negative times, then to all times by continuity. Differentiating at zero gives the normalized drift. This proves the stated identifiability, including clock laws with infinitely many atoms or no density.

### 7. Relation to previous work

The full-law result for hidden clocks identifies the mixing law of a contracted orbit and restores times by radial order. Its compactness argument obtains a finite moment degree without an explicit value. The finite-atom result above uses scalar moments of squared norms to extract an ordered radial law and cross-moments to retrieve each direction. It keeps the full-law, smooth-clock finite-order obstructions, and Gaussian high-frequency results of the earlier study, which remain relevant when the support is infinite. The new bound is uniform in the drift for fixed parameters and number of clock atoms, and the two experiments compared in (1) use the same clock. The unknown-clock result only requires equality of the indicated finite polynomial features and the marginal.

In continuous-time system identification, Mu and coauthors use timestamped noisy or noiseless outputs from a driven linear system and derive a sample-density bound for exact identification in the noiseless case. Zeng and coauthors give a regular sampling threshold for systems admitting a Koopman invariant subspace, expressed through spectral aliasing. The integer-composition step here also uses the continuous semigroup and the inverse exponential, and the scalar Hankel step is standard Prony inversion. The distinct observation problem is to obtain all the time-labelled linear transitions from one unlabeled pair experiment by a finite and explicit array. [Mu et al., Automatica 60, Theorem 1](https://doi.org/10.1016/j.automatica.2015.07.009) · [Zeng et al., IEEE Transactions on Automatic Control 69(12), Theorem 1](https://doi.org/10.1109/TAC.2024.3409639)
