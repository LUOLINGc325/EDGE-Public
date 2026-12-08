# Calibration, internal stability, and resource limits in Josephson arrays

## Abstract

Parallel arrays of ordinary series Josephson junctions can synthesize strongly asymmetric equilibrium current–phase relations by interference. We determine the calibration accuracy that is unavoidable when every physical module has an independently bounded, unknown static phase-setting error. At fixed positive temperature, per-module Josephson energy cap, all-phase internal circular-dispersion ceiling, and a nonvanishing forward-current reference, let $\delta$ be the allowed reverse-current ratio to that reference. The largest admissible error radius, optimized over every finite integer module count, every allowed heterogeneous module choice, and every nominal offset, is
$$
\varepsilon_\star(\delta)=\Theta(e^{-\rho_\star/\delta}).
$$
The exponent $\rho_\star>0$ is explicitly determined by the thermal spectrum and the internal-noise constraint. A discrete phase-grid erosion estimate gives a necessary bound independent of the number of modules; a genuine integer array attains the same multiplicative order, with $L=O(\delta^2e^{\rho_\star/\delta})$. The minimum ideal module count and total Josephson coupling energy have matching order $\Theta(\delta^2e^{\rho_\star/\delta})$. A finite exact certificate at $S/(k_BT)=20$ and dispersion and reverse-current ceilings of $1/20$ requires an independent phase-error radius below $7.656\times10^{-10}$ radians, whatever the module count. These are deterministic guarantees under static product-box uncertainty, not predictions for a random noise distribution or switching lifetime. Common phase errors preserve both current extrema exactly. The exact thermal spectrum, baseline capped-resource result, and separately stated current-biased five-junction stability and interwell-barrier results are included with their original physical boundaries. For the current-biased circuit we further classify the complete low-energy escape geometry on an exact finite-mismatch region, obtaining a necessary-and-sufficient Josephson energy margin; this separate result does not change the phase-clamped calibration protocol.

## 1. Question, contribution, and measurement contract

The design problem concerns a quasistatic, phase-clamped conditional Gibbs current. It is not a current-biased switching-current experiment. Throughout the thermal part, $\theta=k_BT>0$, $\bar\Phi=\hbar/(2e)$, the energy cap $S$, the internal circular-dispersion ceiling $\nu$, and the forward-current reference $M>0$ are fixed before any limit is taken. The thermal calculation below gives a threshold $d_\star=\theta A^{-1}(1-\nu)$, where $A=I_1/I_0$, and we assume $0\lt d_\star\lt S$.

An admissible array consists of an integer $L\ge1$, positive junction energies $a_j,b_j$ with $a_j+b_j\le S$ and $|a_j-b_j|\ge d_\star$, and nominal offsets $\alpha_j$. For each constant error vector $e\in[-\varepsilon,\varepsilon]^L$, its current is
$$
Y_e(\phi)=\sum_{j=1}^L g_{a_j,b_j,\theta}(\phi-\alpha_j-e_j).
\tag{C1}
$$
The vector is held fixed during the full phase sweep. The robust specification used for the main theorem is
$$
M\le \max_\phi Y_e(\phi)\le M(1+2\delta^2),\qquad
-\min_\phi Y_e(\phi)\le\delta M
\quad\hbox{for every }e\in[-\varepsilon,\varepsilon]^L,
\tag{C2}
$$
where $0<\delta\le1/2$ and $0<\varepsilon\le\pi/2$. There is no post-error rescaling or retuning. Define $\varepsilon_\star(\delta)$ as the supremum of all radii for which some such finite array exists. The reverse allowance is an absolute current $\delta M$; it must not be replaced silently by a different normalization. A closely related genuine efficiency-ratio contract is treated separately below.

Fourier synthesis with this two-junction architecture and numerical robustness to junction-strength errors are established [BBFA23]. Quantitative phase-noise sensitivity of destructive interference is also established for superoscillations [B17], and residual first-harmonic fluctuations have been identified in a Fourier-engineered superconducting qubit [Z26]. We do not claim the observation that cancellation is fragile. The new assertion quantifies over the entire heterogeneous capped thermal class and every static error vector, proves a count-independent obstruction, and matches it with an integer construction at the same thermal exponent. A design-specific simulation, random-phase average, or sensitivity of a fixed waveform does not establish these quantifiers.

The thermal model assumes classical equilibration of internal island phases, negligible charging/quantum corrections and negligible geometric and mutual inductance. It omits the implementation energy and wiring of the phase reference. Independent error coordinates describe allowable differential inaccuracies; they do not assert that an experiment uses one independent control line per arm. All results remain within this explicit physical model.

## 2. Physical definitions and thermal foundations

This section gives the thermal foundations and the ideal zero-error resource baseline. The baseline five-junction results are given separately in Appendices A and B. Their original scopes are preserved; these baseline results are distinguished from the calibration and global-escape extensions. The new calibration and sharpened count results begin in Section 3.

### 2.1 The conditional thermal module

#### Circuit, observable, and physical assumptions

Set $\theta=k_BT>0$ and $\bar\Phi=\hbar/(2e)$. A module contains two ordinary sinusoidal Josephson junctions in series, with energies $a,b>0$ and an internal island phase $x$. Its externally controlled total phase is $\phi$. Conditional on $\phi$,
$$
H(x;\phi)=-a\cos x-b\cos(\phi-x)
          =-R(\phi)\cos(x-x_0(\phi)),
\qquad R(\phi)=\sqrt{a^2+b^2+2ab\cos\phi}.
$$
This is the ordinary two-series-junction architecture used in double-Fourier Josephson design [BBFA23]. We assume classical internal equilibration at temperature $T$, negligible charging and quantum corrections, negligible geometric and mutual inductance, and an imposed terminal phase. At each finite module count the ingredients are conventional junctions, islands, static flux biases, and an external phase reference. Large capacitance and suitable passive damping can support the classical regime; their hardware cost is not optimized here.

The measured object is the derivative of the conditional equilibrium free energy, which is the quasistatic mean CPR. No transport-current tilt is imposed. An array is obtained by placing finitely many modules in parallel, with offsets $\alpha_j$ set by static loop fluxes. Conditional independence of the internal island variables follows from the assumed ideal phase constraints. The zero-error resource baseline in this section idealizes exact phase setting. Sections 3–6 replace that assumption by bounded static phase errors while retaining negligible parasitics. Neither analysis asserts that exponentially large optimal arrays are practically fabricable.

Write $S_j=a+b$ for a module's energy sum and $d=|a-b|$. For $d>0$ the internal minimum is unique modulo $2\pi$, and its phase-clamped curvature is exactly $R(\phi)\ge d$. This is **internal stability under phase control**, not positive definiteness of a full current-biased array Hessian.

#### Exact phase dispersion and its stability threshold

The normalized conditional Gibbs law is
$$
p(x\mid\phi)=\frac{\exp[(R/\theta)\cos(x-x_0)]}{2\pi I_0(R/\theta)}.
$$
Define its circular dispersion about the potential minimum by
$$
D(\phi)=\mathbb E[1-\cos(x-x_0)]
       =1-A(R/\theta),\qquad A(z)=\frac{I_1(z)}{I_0(z)}.
$$
Here $I_n$ are modified Bessel functions. This bounded angular statistic is a specific equilibrium phase-noise measure. It is not a phase-noise spectral density, a linewidth, an unwrapped phase diffusion coefficient, or a switching probability.

The integral representation of $I_0$ [DLMF] gives
$$
A'(z)=\operatorname{Var}_z(\cos x)>0.
$$
Also $A(0)=0$ and $A(z)\to1$ as $z\to\infty$, the latter by concentration about the cosine maximum. Thus $A$ has an inverse on $(0,1)$. For a required worst-phase ceiling $0<\nu<1$, put
$$
z_\nu=A^{-1}(1-\nu),\qquad d_*=\theta z_\nu.
$$
Because $\min_\phi R=d$, we have the exact equivalence
$$
\boxed{\quad\sup_\phi D(\phi)\le\nu
       \quad\Longleftrightarrow\quad d\ge d_* .\quad}
$$
The noise requirement and the stability gap are therefore calibrated by the same circuit energy. No external smoothing kernel or Gaussian approximation has been substituted.

#### Thermal CPR and its exact spectrum

Up to a phase-independent constant, the free energy and current are
$$
F(\phi)=-\theta\log I_0(R/\theta),\qquad
g(\phi)=\frac{F'(\phi)}{\bar\Phi}
       =\frac{ab\sin\phi}{\bar\Phi R}\,A(R/\theta).
$$
At $R=0$ the final expression has a removable singularity since $A(z)/z\to1/2$. The current is smooth, real, odd, and zero-mean. Denote its normalized Haar Fourier coefficient by
$$
\widehat g_n=\frac1{2\pi}\int_0^{2\pi}g(\phi)e^{-in\phi}\,d\phi.
$$
Let $j_{0,k}$ be the $k$th positive zero of the ordinary Bessel function $J_0$. Define
$$
\cosh\rho_k=\frac{a^2+b^2+\theta^2j_{0,k}^2}{2ab}
 =\frac{S_j^2+d^2+2\theta^2j_{0,k}^2}{S_j^2-d^2}.
$$

**Theorem 2 (exact finite-temperature spectrum).** For every $a,b,\theta>0$,
$$
g(\phi)=\frac{2\theta}{\bar\Phi}
 \sum_{n\ge1}(-1)^{n-1}
 \left(\sum_{k\ge1}e^{-n\rho_k}\right)\sin(n\phi),
\qquad
|\widehat g_n|=\frac{\theta}{\bar\Phi}\sum_{k\ge1}e^{-n\rho_k}.
$$
Every positive harmonic is nonzero, and
$$
\lim_{n\to\infty}-\frac{\log|\widehat g_n|}{n}=\rho_1
 =2\operatorname{asinh}
   \frac{\sqrt{d^2+\theta^2j_{0,1}^2}}{\sqrt{S_j^2-d^2}}.
$$

**Proof.** The standard Bessel product [DLMF], continued from $J_0$ to $I_0$, is
$$
I_0(z)=\prod_{k\ge1}\left(1+\frac{z^2}{j_{0,k}^2}\right).
$$
Taking a logarithmic derivative in $\phi$ gives
$$
F'(\phi)=2ab\theta\sin\phi
 \sum_{k\ge1}\frac1{a^2+b^2+\theta^2j_{0,k}^2+2ab\cos\phi}
 =\theta\sum_{k\ge1}\frac{\sin\phi}{\cosh\rho_k+\cos\phi}.
$$
For $\rho>0$, expanding the elementary Poisson-type kernel gives
$$
\frac{\sin\phi}{\cosh\rho+\cos\phi}
 =2\sum_{n\ge1}(-1)^{n-1}e^{-n\rho}\sin(n\phi).
$$
The positive zeros satisfy $j_{0,k}\sim\pi(k-1/4)$, so $e^{-\rho_k}=O(k^{-2})$. In particular
$$
\sum_{k,n\ge1}e^{-n\rho_k}
 \le\frac{\sum_ke^{-\rho_k}}{1-e^{-\rho_1}}<\infty.
$$
This proves uniform absolute convergence and legitimizes the exchange of sums. The differentiated product converges locally uniformly because its denominators are bounded below by $\theta^2j_{0,k}^2$. The same argument with factors $n^m$ justifies every fixed-order derivative of the Fourier series. Converting each sine coefficient to the normalized complex coefficient gives the claimed factor $\theta/\bar\Phi$.

The first $k$ term gives a lower bound $(\theta/\bar\Phi)e^{-n\rho_1}$. The upper bound
$$
\sum_ke^{-n\rho_k}\le e^{-(n-1)\rho_1}\sum_ke^{-\rho_k}
$$
has the same exponent, proving the limit. Finally use $\cosh\rho-1=2\sinh^2(\rho/2)$ to obtain the displayed expression. $\square$

At positive temperature even a balanced module $d=0$ has $\rho_1=2\operatorname{asinh}(\theta j_{0,1}/S_j)>0$. The zero-temperature balanced cusp is thermally rounded in this conditional Gibbs CPR. Moreover, a balanced module has $D(\pi)=1$, so it fails any all-phase ceiling $\nu<1$. These statements apply to this model and this noise statistic; they do not prohibit all possible Josephson diode mechanisms.

### 2.2 The baseline capped-resource theorem

#### Admissible design class

Fix $\theta>0$, a per-module Josephson energy cap $S>0$, a dispersion ceiling $\nu\in(0,1)$, and a desired positive mean-current peak $M>0$. Assume $0\lt d_*\lt S$. An admissible array consists of an integer $L\ge1$ of modules satisfying
$$
a_j,b_j>0,\qquad a_j+b_j\le S,\qquad |a_j-b_j|\ge d_*.
$$
Their parameters may differ. With arbitrary static offsets, their total CPR is
$$
Y(\phi)=\sum_{j=1}^{L}g_{a_j,b_j,\theta}(\phi-\alpha_j).
$$
For $0<\delta<1$ demand
$$
\max_\phi Y(\phi)=M,\qquad -\min_\phi Y(\phi)\le\delta M.
$$
Thus the usual peak-ratio efficiency is at least $(1-\delta)/(1+\delta)$. The positive peak is fixed exactly; the theorem is not obtained by allowing both peaks to vanish.

Let $L_{\min}(\delta)$ be the least feasible module count, and let $\mathcal E_{\min}(\delta)$ be the infimum of $\sum_j(a_j+b_j)$ over the same designs. The actual junction count is $2L$. Neither budget includes phase-control circuits, reference junctions, inductors, shielding, capacitance, or calibration precision.

Set
$$
a_*=(S+d_*)/2,\quad b_*=(S-d_*)/2,\quad
\rho_k^*=\operatorname{arcosh}
 \frac{S^2+d_*^2+2\theta^2j_{0,k}^2}{S^2-d_*^2},\quad \rho_*:=\rho_1^*.
$$

**Theorem 3 (sharp capped-hardware exponent).** With all four physical parameters fixed before $\delta\downarrow0$,
$$
\boxed{\quad\lim_{\delta\downarrow0}\delta\log L_{\min}(\delta)=\rho_* .\quad}
$$
The same limit holds for $2L_{\min}$, and
$$
\lim_{\delta\downarrow0}\delta\log
 \frac{\mathcal E_{\min}(\delta)}{\bar\Phi M}=\rho_*.
$$
The converse permits heterogeneous modules. An upper construction uses only integer copies of the identical module $(a_*,b_*)$, adjusting its offsets rather than scaling its energy.

#### Converse and a finite certificate

For $u=S_j^2$, $v=d_j^2$, $c=2\theta^2j_{0,k}^2$, the function
$$
Q(u,v)=\frac{u+v+c}{u-v}
$$
has $Q_u=-(2v+c)/(u-v)^2<0$ and $Q_v=(2u+c)/(u-v)^2>0$. Thus every admissible module satisfies $\rho_{j,k}\ge\rho_k^*$. Theorem 2 and the triangle inequality give
$$
|\widehat Y_n|\le L\frac{\theta}{\bar\Phi}\sum_ke^{-n\rho_k^*}.
$$
Let $\phi_0$ be a maximum point of $Y$. For any integer $q\ge2$, its values on a rotated $q$-point grid obey
$$
\sum_{\ell=0}^{q-1}Y(\phi_0+2\pi\ell/q)
 \ge M[1-(q-1)\delta].
$$
Fourier filtering on this grid retains only nonzero multiples of $q$, since $\widehat Y_0=0$. Its absolute value is bounded by $2qL\Gamma_q$, where
$$
\Gamma_q=\frac{\theta}{\bar\Phi}
 \sum_{k\ge1}\frac1{e^{q\rho_k^*}-1}.
$$
We obtain the finite necessary certificate
$$
\boxed{\quad L\ge\frac{M[1-(q-1)\delta]_+}{2q\Gamma_q},\qquad q\ge2 .\quad}
$$
Here $[t]_+=\max(t,0)$. The argument is valid for every feasible heterogeneous array, not merely the eventual construction.

There is a finite constant $C$ independent of $q$ with $\Gamma_q\le Ce^{-q\rho_*}$: extract $e^{-(q-1)\rho_*}$ from the numerator and bound the geometric denominator below by $1-e^{-\rho_*}$. Choose $q=\lfloor1/\delta\rfloor$. Then $1-(q-1)\delta\ge\delta$ and $q\delta\to1$, so the certificate yields
$$
\liminf_{\delta\downarrow0}\delta\log L_{\min}(\delta)\ge\rho_*.
$$

#### An equal-module integer construction

Let $g$ be the current of $(a_*,b_*)$, and write $B_1=\|g'\|_\infty$, $B_2=\|g''\|_\infty$. For
$$
N=\lceil1/\delta\rceil+1,\qquad c_n=1-\frac{n}{N+1},
$$
let $F_N$ be the Fejer polynomial and set $f_N=(F_N-1)/N$. Then $\max f_N=1$, $\min f_N=-1/N$, and its nonzero Haar coefficients are $c_{|n|}/N$ for $1\le|n|\le N$.

Define
$$
D_N=\frac{4M}{N}\sum_{n=1}^N\frac{c_n}{|\widehat g_n|},\qquad
C_N=\frac{2\pi^2}{3}(B_2+NB_1).
$$
Choose an integer
$$
L\ge\max\left\{2D_N,\ \frac{4C_N}{M\delta^2},\ 1\right\}.
$$
For each $v\in[0,2M]$, define a density relative to normalized Haar measure by
$$
p_v(\alpha)=1+\sum_{0<|n|\le N}
 \frac{v c_{|n|}}{LN\widehat g_n}\,e^{in\alpha}.
$$
Conjugate symmetry makes it real, its mean is one, and
$$
\|p_v-1\|_\infty\le D_N/L\le\tfrac12,
\qquad \|p_v'\|_\infty\le N/2.
$$
In particular $1/2\le p_v\le3/2$ and $L(g*p_v)=vf_N$ exactly.

Let $Q_v:[0,1]\to[0,2\pi]$ be the inverse CDF for $p_v(\alpha)d\alpha/(2\pi)$. Differentiating the inverse gives
$$
|Q_v'|\le4\pi,\qquad |Q_v''|\le16\pi^2N.
$$
Use the actual offsets
$$
\alpha_\ell(v)=Q_v((\ell+1/2)/L),\qquad \ell=0,\ldots,L-1.
$$
For $h_\phi(t)=g(\phi-Q_v(t))$, the chain rule yields
$$
\|h_\phi''\|_\infty\le16\pi^2(B_2+NB_1).
$$
Composite midpoint quadrature on $[0,1]$ has average error at most $\|h_\phi''\|_\infty/(24L^2)$. Multiplication by $L$, because the current is a sum of $L$ real modules, gives
$$
\left\|\sum_{\ell=0}^{L-1}g(\phi-\alpha_\ell(v))-vf_N(\phi)\right\|_\infty
 \le C_N/L\le e:=M\delta^2/4.
$$
This bound is uniform in both $v$ and $\phi$.

The inverse CDF depends continuously on $v$ because the densities are uniformly positive. The maximum $m(v)$ of the resulting finite-array CPR is therefore continuous. We have $m(0)\le e\lt M$ and $m(2M)\ge2M-e>M$. An intermediate value $v_*$ gives $m(v_*)=M$ exactly, and $|v_*-M|\le e$. Its reverse ratio satisfies
$$
\frac{-\min Y}{M}\le\frac1N+\frac{\delta^2}{4}\left(1+\frac1N\right)\le\delta.
$$
For the last step use $1/N\le\delta/(1+\delta)$ and $0<\delta<1$. This completes the finite integer construction with exact peak normalization.

Finally $|\widehat g_n|\ge(\theta/\bar\Phi)e^{-n\rho_*}$, so
$$
D_N\le\frac{4M\bar\Phi}{\theta}e^{N\rho_*}.
$$
The other term defining $L$ grows only polynomially in $1/\delta$. Thus $\log L\le N\rho_*+O(\log(1/\delta))$; since $\delta N\to1$, this proves the matching upper exponent. Each admissible module has energy at least $d_*$, whereas the constructed array has energy $SL$. Hence
$$
d_*L_{\min}(\delta)\le\mathcal E_{\min}(\delta)\le SL,
$$
and the energy statement follows. $\square$

#### Explicit constants and a closed finite lower bound

The bound $|g(\phi)|\le b_*/\bar\Phi$ follows directly from $g=\mathbb E[b_*\sin(\phi-x)]/\bar\Phi$. In particular
$$
\frac{\theta}{\bar\Phi}\sum_ke^{-\rho_k^*}=|\widehat g_1|\le b_*/\bar\Phi.
$$
Termwise comparison gives
$$
\Gamma_q\le\frac{b_*}{\bar\Phi}
 \frac{e^{-(q-1)\rho_*}}{1-e^{-q\rho_*}}.
$$
Consequently the completely finite certificate
$$
\boxed{\quad L\ge\frac{\bar\Phi M}{b_*}
 \frac{[1-(q-1)\delta]_+}{2q}
 (1-e^{-q\rho_*})e^{(q-1)\rho_*}\quad}
$$
holds for every integer $q\ge2$. It requires no truncated infinite spectral sum.

The constructive derivative constants also admit elementary bounds:
$$
B_1\le\frac{b_*+b_*^2/\theta}{\bar\Phi},\qquad
B_2\le\frac{b_*+3b_*^2/\theta+2b_*^3/\theta^2}{\bar\Phi}.
$$
Indeed set $X=H_\phi$, $Y=H_{\phi\phi}$, $Z=H_{\phi\phi\phi}$; all lie in $[-b_*,b_*]$. Differentiating Gibbs expectations gives
$$
F''=\mathbb E Y-\operatorname{Var}(X)/\theta,\qquad
F'''=\mathbb E Z-3\operatorname{Cov}(X,Y)/\theta+\kappa_3(X)/\theta^2.
$$
Use $\operatorname{Var}(X),\operatorname{Var}(Y)\le b_*^2$, Cauchy--Schwarz, and
$|\kappa_3(X)|\le\mathbb E|X-\mathbb EX|^3\le2b_*\operatorname{Var}(X)\le2b_*^3$.

### 2.3 The baseline finite count certificate

Take the dimensionless requirements
$$
S/\theta=20,\qquad \bar\Phi M/\theta=1,\qquad
\nu=\delta=1/20.
$$
The requested CPR efficiency is at least $19/21\simeq0.90476$. The all-phase dispersion ceiling is a design specification, not an empirically asserted universal tolerance. With $q=20$, the finite certificate proves
$$
\boxed{L\ge1\,005\,815,\qquad 2L\ge2\,011\,630.}
$$
Here is a reproducible rational proof, implemented using only Python's standard-library `Fraction` for every decisive inequality.

1. Let $z_-=1027/100$ and $z_+=11$. For $x=z^2/4$, use the positive series
   $$
   I_0(z)=\sum_{m\ge0}\frac{x^m}{(m!)^2},\qquad
   I_1(z)=\frac z2\sum_{m\ge0}\frac{x^m}{m!(m+1)!}.
   $$
   Sum through $m=40$. Each omitted tail is bounded by its first omitted term divided by one minus the ratio of the second omitted term to the first; all subsequent ratios decrease. The exact rational comparisons are $20U_1(z_-)<19L_0(z_-)$ and $20L_1(z_+)>19U_0(z_+)$. Hence $10.27\lt d_*/\theta<11<20$, proving feasibility as well as the lower gap bound.

2. Put $j_-=1503/625=2.4048$. The alternating $J_0$ series through $m=15$ is a strict positive lower bound at $j_-$. Its omitted terms decrease. For $0\lt x\le j_-$, the alternating $J_1$ series yields $J_1(x)\ge(x/2)(1-x^2/8)>0$. Thus $J_0'=-J_1<0$ on this whole interval; positivity at its endpoint excludes an earlier zero. Therefore $j_{0,1}>j_-$.

3. With $t_-=1599/500=3.198$, exact arithmetic verifies
   $$
   \frac{t_-+t_-^{-1}}2
   <\frac{400+z_-^2+2j_-^2}{400-z_-^2}<\cosh\rho_*.
   $$
   Since $(t+t^{-1})/2$ strictly increases for $t>1$, it follows that $e^{\rho_*}>t_-$.

4. Also $b_*/\theta<(20-10.27)/2=973/200$. Substitution in the finite certificate gives the strict bound
   $$
   L>\frac{t_-^{19}-t_-^{-1}}{3892}>1\,005\,814.
   $$
   The exact integer ceiling of this rational expression is $1\,005\,815$.

The script `reproduction/certify_million_module_example.py` checks these inequalities and the exact integer division. Its decimal output, approximately $1\,005\,814.511$, is only a display. The proof does not rest on that rounded decimal. `reproduction/exact_million_module_certificate.json` records the exact certificate.

For perspective, ordinary floating-point evaluation of the *same closed bound* at $S/\theta=20$, $\bar\Phi M/\theta=1$, $\delta=0.05$, and $q=20$ gives approximately $0.186$, $13.88$, and $1.012\times10^6$ modules for $\nu=0.2,0.1,0.05$, respectively. These are necessary bounds, not estimates of the optimum; the first is essentially trivial. Only the more conservative $1\,005\,815$ count above is reported as the exact rational certificate.

The design implication is specific: within this capped phase-controlled class, stronger all-phase internal thermal coherence can make an apparently moderate rectification target prohibitively expensive in junction count. Heterogeneous modules cannot evade the bound. This does not prove that an optimal construction is manufacturable, nor that a different architecture, a relaxed phase interval, or a growing per-module cap faces the same number.

## 3. A universal calibration obstruction

### 3.1 Spectral envelope and independent minimization

Write $\rho=\rho_\star$, and put $s_j=|\widehat g_j(1)|>0$ and $S_1=\sum_js_j$. The thermal spectrum and $\rho_{j,k}\ge\rho_\star$ imply
$$
|\widehat g_j(n)|\le s_j e^{-(|n|-1)\rho}\qquad(n\ne0).
\tag{C3}
$$
Indeed each term $e^{-|n|\rho_{j,k}}$ is at most $e^{-(|n|-1)\rho}e^{-\rho_{j,k}}$. Reality gives the negative frequencies. All Fourier series and their fixed-order derivatives converge absolutely and uniformly.

For each module define the continuous lower envelope
$$
h_j(x)=\min_{|t|\le\varepsilon} g_j(x-t).
\tag{C4}
$$
The condition $Y_e(\phi)\ge-\delta M$ for every $e$ and $\phi$ is equivalent to
$$
\sum_jh_j(\phi-\alpha_j)\ge-\delta M\quad\hbox{for every }\phi.
\tag{C5}
$$
For each fixed phase the separate continuous functions attain their minima on compact intervals, so the minimizing constant error vector is allowed by the universal quantifier. Different test phases may use different test vectors; this does not assume time-dependent errors during any one sweep.

As a useful preliminary estimate, normalized Haar integration gives
$$
\int h_j\le-\tfrac12\int|g_j(x+\varepsilon)-g_j(x-\varepsilon)|
\le-\sin\varepsilon\,s_j,
\qquad \sin\varepsilon\,S_1\le\delta M.
\tag{C6}
$$
The first step uses the minimum of two endpoint values and zero mean. The second bounds the absolute first Fourier coefficient by the integral absolute value. This already excludes unlimited error compensation by increasing the total spectral weight. A sharper discrete form is needed for matching multiplicative order.

### 3.2 Discrete erosion lemma

For an integer $q\ge3$, let $z=e^{-q\rho}$, and define
$$
\begin{aligned}
A_q&=\sum_{k\ge1}\big[(kq+1)e^{-kq\rho}+(kq-1)e^{-(kq-2)\rho}\big]\\
&=\frac{q(1+e^{2\rho})z}{(1-z)^2}+\frac{(1-e^{2\rho})z}{1-z},\\
C_q&=\sum_{k\ge1}kq e^{-(kq-1)\rho}
=\frac{qe^\rho z}{(1-z)^2},\\
\kappa_q&=1-A_q-4C_q-\frac{\pi}{q(1-e^{-\rho})^2}.
\end{aligned}
\tag{C7}
$$
Both series are positive. They tend to zero exponentially in $q$, so $\kappa_q\to1$.

**Lemma C1 (discrete erosion).** Suppose a continuous, real-valued, zero-mean, $2\pi$-periodic function $g$ satisfies (C3), with $s=|\widehat g(1)|$, and let $h$ be (C4). For every $t_0$, $t_l=t_0+2\pi l/q$, and $0<\varepsilon\le\pi/2$,
$$
\sum_{l=1}^{q-1}[g(t_l)-h(t_l)]\ge q\kappa_q\sin\varepsilon\,s.
\tag{C8}
$$
No positivity of $\kappa_q$ is needed for this inequality, though it is needed when the inequality is used as a positive obstruction.

**Proof.** The exponential coefficient bound makes the Fourier series and each of its fixed-order derivative series absolutely and uniformly convergent. The series defines a smooth periodic function with the same Fourier coefficients as $g$. Since $g$ is continuous, uniqueness of Fourier coefficients for continuous periodic functions identifies these functions pointwise; equivalently, apply uniform convergence of the Fejér means to their difference. Thus the Fourier identities and pointwise derivative bounds below apply to $g$ itself. Continuity also ensures that the compact-interval minimum defining $h$ is attained.

Set
$$
d_l=g(t_l)-\min\{g(t_l-\varepsilon),g(t_l+\varepsilon)\},\quad
D_l=g(t_l+\varepsilon)-g(t_l-\varepsilon).
$$
The endpoint quantity $d_l$ can be negative. The true interval erosion $g(t_l)-h(t_l)$ is nonnegative and is at least $d_l$. The exact identity
$$
d_l=g(t_l)-\tfrac12[g(t_l-\varepsilon)+g(t_l+\varepsilon)]+\tfrac12|D_l|
\tag{C9}
$$
and finite Fourier filtering give
$$
\frac1q\sum_{l=0}^{q-1}D_le^{-it_l}
=\sum_{n\equiv1\pmod q}2i\sin(n\varepsilon)\widehat g(n)e^{i(n-1)t_0}.
\tag{C10}
$$
The $n=1$ term has modulus $2s\sin\varepsilon$. All remaining indices are $1+kq$ and $1-kq$, $k\ge1$. The elementary inequality $|\sin(n\varepsilon)|\le |n|\sin\varepsilon$, together with (C3), therefore yields
$$
\tfrac12\sum_l|D_l|\ge qs\sin\varepsilon(1-A_q).
\tag{C11}
$$
Only nonzero multiples of $q$ survive in the sum of the first term in (C9). Since $1-\cos(n\varepsilon)\le2|n|\sin\varepsilon$ for $0\le\varepsilon\le\pi/2$, its absolute sum is at most $4qs\sin\varepsilon C_q$. The latter trigonometric bound follows from $\sin^2v\le|\sin v|$ and $|\sin(n\varepsilon/2)|\le |n|\sin(\varepsilon/2)\le |n|\sin\varepsilon$. Also
$$
\|g'\|_\infty\le2s\sum_{n\ge1}ne^{-(n-1)\rho}
=\frac{2s}{(1-e^{-\rho})^2}.
\tag{C12}
$$
The mean value theorem and $\varepsilon\le(\pi/2)\sin\varepsilon$ imply
$d_0\le\pi s\sin\varepsilon/(1-e^{-\rho})^2$. Sum (C9), subtract this upper bound for $d_0$, and replace the remaining endpoint quantities by the larger interval erosions. This gives (C8). $\square$

### 3.3 Finite all-design bounds

**Theorem C2 (calibration and resource certificates).** Suppose the array satisfies the reverse inequality in (C2) for all errors and $\max Y_0\ge M$. Let $q\ge3$ satisfy
$$
a_q:=1-(q-1)\delta>0,\qquad \kappa_q>0.
$$
Then
$$
Ma_q+q\kappa_q\sin\varepsilon\,S_1
\le\frac{2qe^\rho S_1}{e^{q\rho}-1},
\tag{C13}
$$
and consequently
$$
\boxed{\ \sin\varepsilon<\frac{2e^\rho}{\kappa_q(e^{q\rho}-1)}.\ }
\tag{C14}
$$
Let $s_\star=|\widehat g_{a_*,b_*,\theta}(1)|$, the first coefficient of the endpoint module, and set $Z_q=2e^\rho/(e^{q\rho}-1)$. A simultaneous finite necessary count bound is
$$
L\ge\frac{Ma_q}{q s_\star[Z_q-\kappa_q\sin\varepsilon]},
\tag{C15}
$$
where positivity of the denominator is necessary for feasibility.

**Proof.** Every physical module is continuous by Section 2, so it meets the regularity hypothesis of Lemma C1. Choose a nominal maximizing phase $\phi_0$, and sample $\phi_l=\phi_0+2\pi l/q$. At $l=0$, retain $Y_0(\phi_0)\ge M$. At each remaining grid point, (C5) implies
$$
Y_0(\phi_l)\ge-\delta M+\sum_j[g_j(\phi_l-\alpha_j)-h_j(\phi_l-\alpha_j)].
$$
Lemma C1 gives the left side of (C13) as a lower bound for $\sum_lY_0(\phi_l)$. Fourier filtering and (C3) bound the same sum above by
$$
2qS_1\sum_{k\ge1}e^{-(kq-1)\rho}
=\frac{2qe^\rho S_1}{e^{q\rho}-1}.
$$
This proves (C13). The positive term $Ma_q$ gives the strict inequality (C14). The thermal spectrum of Section 2 is monotone in the cap and gap, hence $s_j\le s_\star$ and $S_1\le Ls_\star$. Rearranging (C13) proves (C15). $\square$

The theorem requires no upper forward-current bound, no identical modules, and no limit on $L$. It certifies a bad allowable static error whenever its bound is violated; it does not assert that a typical randomly drawn error is bad.

### 3.4 Uniform asymptotic obstruction

For sufficiently small $\delta$, take $q=\lfloor1/\delta\rfloor\ge3$. Then $a_q\ge\delta>0$ and $\kappa_q\ge1/2$. Since $q\ge1/\delta-1$, (C14) and $\varepsilon\le(\pi/2)\sin\varepsilon$ prove, for a constant depending only on $\rho$,
$$
\varepsilon\le K_u e^{-\rho/\delta}.
\tag{C16}
$$
For example, after also requiring $e^{-q\rho}\le1/2$, one may take $K_u=4\pi e^{2\rho}$. Thus even unlimited additional capped modules cannot support arbitrarily small reverse leakage under a fixed nonzero independent uncertainty radius.

## 4. Integer construction and matching resource order

The construction uses only copies of the admissible endpoint module $a_*=(S+d_\star)/2$, $b_*=(S-d_\star)/2$. Write
$$
A=\theta/\bar\Phi,\quad g=g_{a_*,b_*,\theta},\quad
B_1=\|g'\|_\infty>0,\quad B_2=\|g''\|_\infty.
$$
The thermal spectrum gives $|\widehat g_n|\ge A e^{-n\rho}$, $n\ge1$. The Fejér positive-density construction is the baseline method; the new role of its margins is to make the same integer array uniformly valid for every static error vector.

### 4.1. Integer construction with uniform error margins

For $0<\delta\le1/2$, set

$$
M_0=M(1+\delta^2),\qquad
\delta_0=\frac{\delta(1-\delta)}{1+\delta^2},\qquad
N=\lceil1/\delta_0\rceil+1.
\tag{K5}
$$

For $c_n=1-n/(N+1)$, define the finite, explicitly evaluable quantities

$$
D_N=\frac{4M_0}{N}\sum_{n=1}^N\frac{c_n}{|\widehat g_n|},\qquad
C_N=\frac{2\pi^2}{3}(B_2+NB_1).
\tag{K6}
$$

Choose the actual integer count

$$
L=\left\lceil\max\left\{2D_N,\frac{4C_N}{M_0\delta_0^2},1\right\}\right\rceil
\tag{K7}
$$

and any positive error radius satisfying

$$
\varepsilon\le\frac{M\delta^2}{L B_1}.
\tag{K8}
$$

**Theorem C3.** There are $L$ nominal offsets for $L$ identical, admissible endpoint modules such that every static error vector in (C1) satisfies (C2). The integer count, per-module energies, all-phase thermal-noise specification, forward-current band and reverse-current bound are simultaneous.

#### Proof

We reproduce the needed integer construction to make the dependence on the $\delta$-dependent values $M_0$ and $\delta_0$ explicit. This is the baseline construction with its parameters changed, not a new smoothing or Fourier-inversion claim.

Let $F_N$ be the Fejér polynomial, normalized so that its Haar mean is one. Put

$$
f_N=(F_N-1)/N.
$$

Then $\max f_N=1$, $\min f_N=-1/N$, and its nonzero Fourier coefficients are $c_{|n|}/N$ for $1\le|n|\le N$. For $v\in[0,2M_0]$, take the density relative to normalized Haar measure

$$
p_v(\alpha)=1+\sum_{0<|n|\le N}
\frac{v c_{|n|}}{L N\widehat g_n}e^{in\alpha}.
\tag{K9}
$$

Conjugate symmetry makes this density real. Its Haar mean is one and

$$
\|p_v-1\|_\infty\le D_N/L\le1/2,
\qquad \|p_v'\|_\infty\le N/2.
\tag{K10}
$$

Let $Q_v$ be the inverse CDF for $p_v(\alpha)\,d\alpha/(2\pi)$, and take

$$
\alpha_l(v)=Q_v((l+1/2)/L),\quad 0\le l\lt L.
\tag{K11}
$$

Uniform positivity of $p_v$ gives $|Q_v'|\le4\pi$ and $|Q_v''|\le16\pi^2N$. The composite-midpoint bound applied to $g(\phi-Q_v(t))$ gives, uniformly in both $v$ and $\phi$,

$$
\left\|\sum_lg(\phi-\alpha_l(v))-v f_N(\phi)\right\|_\infty
\le C_N/L\le E_0:=M_0\delta_0^2/4.
\tag{K12}
$$

The inverse CDF and hence the resulting peak $m(v)$ depend continuously on $v$. At $v=0$ the peak is at most $E_0\lt M_0$; at $v=2M_0$ it is at least $2M_0-E_0>M_0$. Thus there is $v_*$ with $m(v_*)=M_0$. Equation (K12) also implies $|v_*-M_0|\le E_0$. Its nominal reverse current is bounded by

$$
-\min Y_0\le\frac{v_*}{N}+E_0
\le M_0\left[\frac1N+\frac{\delta_0^2}{4}\left(1+\frac1N\right)\right]
\le M_0\delta_0.
\tag{K13}
$$

For completeness, $1/N\le\delta_0/(1+\delta_0)$; substitution shows that the difference between $\delta_0$ and the square bracket is at least

$$
\frac{\delta_0^2(3-2\delta_0)}{4(1+\delta_0)}>0.
$$

Fix these offsets. The ordinary mean value theorem gives, for every $e$ in the full product cube,

$$
\|Y_e-Y_0\|_\infty\le L B_1\varepsilon\le M\delta^2.
\tag{K14}
$$

Consequently

$$
M_0-M\delta^2=M\le\max Y_e\le M_0+M\delta^2=M(1+2\delta^2),
$$

and

$$
-\min Y_e\le M_0\delta_0+M\delta^2
=M(\delta-\delta^2)+M\delta^2=\delta M.
$$

Every physical module has $S_j=S$ and $d_j=d_\star$, so it meets the original energy and phase-dispersion specifications. This proves the claim. $\square$

### 4.2 Explicit constants and the module-count order

The coarse baseline estimate $D_N=O(e^{N\rho})$ loses an $N^{-2}$ factor. Retaining the taper $c_n$ and using the preceding lower spectrum bound gives

$$
\begin{aligned}
D_N
&\le\frac{4M_0}{A N(N+1)}
\sum_{n=1}^N(N+1-n)e^{n\rho}\\
&=\frac{4M_0e^{(N+1)\rho}}{A N(N+1)}
\sum_{m=1}^N m e^{-m\rho}\\
&\le\frac{4M_0e^{N\rho}}{A N(N+1)(1-e^{-\rho})^2}.
\end{aligned}
\tag{K15}
$$

For $0<\delta\le1/2$,

$$
\frac25\delta\le\delta_0\le\delta,
\qquad \frac1{\delta_0}
=\frac1\delta+\frac{1+\delta}{1-\delta}
\le\frac1\delta+3,
$$

and hence

$$
\frac1\delta\le N\le\frac1\delta+5,
\qquad M\le M_0\le5M/4.
\tag{K16}
$$

It follows that

$$
2D_N\le K_e\delta^2e^{\rho/\delta},\qquad
K_e=\frac{10M e^{5\rho}}{A(1-e^{-\rho})^2}.
\tag{K17}
$$

Also

$$
C_N\le\frac{\pi^2(B_2+7B_1)}{3\delta},\qquad
\frac{4C_N}{M_0\delta_0^2}\le K_p\delta^{-3},\qquad
K_p=\frac{25\pi^2(B_2+7B_1)}{3M}.
\tag{K18}
$$

Thus the actual integer chosen in (K7) satisfies

$$
L\le K_e\delta^2e^{\rho/\delta}+K_p\delta^{-3}+2.
\tag{K19}
$$

For $x>0$, $x^m e^{-\rho x}\le(m/(e\rho))^m$. Therefore the finite constant

$$
K_L=K_e+K_p\left(\frac5{e\rho}\right)^5
 +2\left(\frac2{e\rho}\right)^2
\tag{K20}
$$

gives the uniform bound

$$
L\le K_L\delta^2e^{\rho/\delta}\qquad(0<\delta\le1/2).
\tag{K21}
$$

Taking

$$
c_\varepsilon=\min\left\{\frac\pi2,\frac{M}{B_1K_L}\right\}>0
\tag{K22}
$$

proves a concrete simultaneous sufficient guarantee:

$$
\boxed{\quad L\le K_L\delta^2e^{\rho/\delta},\qquad
\varepsilon=c_\varepsilon e^{-\rho/\delta}.\quad}
\tag{K23}
$$

All constants depend only on the original fixed physical parameters, not on $\delta$, $L$, or the chosen error vector. They are conservative finite constants; no optimal prefactor is asserted.

## 5. Matching laws and exact normalization

**Theorem C4 (optimal calibration order).** For the contract (C2), with the original physical parameters fixed,
$$
\boxed{\ \varepsilon_\star(\delta)=\Theta(e^{-\rho_\star/\delta})\quad(\delta\downarrow0).\ }
\tag{C17}
$$
Here the constants in $\Theta$ depend only on those fixed physical parameters. The supremum is over every finite integer count, every admissible heterogeneous module tuple and every nominal offset. In particular,
$$
\log\frac1{\varepsilon_\star(\delta)}=\frac{\rho_\star}{\delta}+O(1).
\tag{C18}
$$

**Proof.** Theorem C3 constructs an admissible array at radius $c_\varepsilon e^{-\rho/\delta}$. Theorem C2 and (C16) upper-bound every feasible radius by $K_u e^{-\rho/\delta}$. Both constants are positive and independent of $\delta$. Taking the supremum and logarithms proves the result. No attainment of the supremum is needed. $\square$

**Theorem C5 (sharp module and Josephson-energy order).** In the baseline ideal contract $\max Y=M$, $-\min Y\le\delta M$,
$$
L_{\min}(\delta)=\Theta(\delta^2e^{\rho_\star/\delta}),\qquad
\mathcal E_{\min}(\delta)=\Theta(\delta^2e^{\rho_\star/\delta}).
\tag{C19}
$$
The same count and energy orders hold for the robust contract at the particular feasible radii $c_\varepsilon e^{-\rho_\star/\delta}$ of Theorem C3.

**Proof.** The baseline finite grid certificate has $\Gamma_q\le C_\Gamma e^{-q\rho}$. For $q=\lfloor1/\delta\rfloor$, its peak margin is at least $\delta$, $1/q\ge\delta$, and $q\ge1/\delta-1$, giving
$$
L\ge\frac{M e^{-\rho}}{2C_\Gamma}\delta^2e^{\rho/\delta}.
$$
The lower bound needs only $\max Y\ge M$, so also applies to the zero-error vector of any robust design. For the ideal upper bound, use the baseline inverse-CDF construction with $M_0=M$, $\delta_0=\delta$. Retaining its taper as in (K15) yields $D_N=O(N^{-2}e^{N\rho})$, while the quadrature term is polynomial. Since $N=1/\delta+O(1)$, the stated upper order follows. Theorem C3 gives the robust upper order directly. Every admissible module has energy at least $d_\star$, and each upper construction uses energy $S$ per module; these two bounds give the energy orders. They count Josephson coupling energy, not control circuitry or dissipation. $\square$

**Corollary C6 (uncertainty bits and a ratio contract).** If an accuracy specification is an unknown independent error radius $\varepsilon_b=\pi2^{-b}$, $b$ a nonnegative integer, the least feasible precision satisfies
$$
b_{\min}(\delta)=\frac{\rho_\star}{\delta\log2}+O(1).
\tag{C20}
$$
The same calibration order (C17) holds if (C2) is replaced by
$$
M\le\max Y_e\le(1+\delta)M,\qquad
\frac{-\min Y_e}{\max Y_e}\le\delta
\quad\hbox{for every }e.
\tag{C21}
$$

**Proof.** Feasibility is monotone in the error radius. Bounds (C17) bracket the least integer $b$ within an additive constant of $\rho/(\delta\log2)$, without assuming that $\varepsilon_\star$ is attained. For (C21), Theorem C3 is sufficient because $2\delta^2\le\delta$ and $\max Y_e\ge M$. Conversely (C21) implies the absolute reverse allowance $D M$, where $D=\delta(1+\delta)$. Apply (C16) with $D$. Since
$$
\frac1D=\frac1\delta-\frac1{1+\delta},
$$
the necessary radius is still $O(e^{-\rho/\delta})$, with a changed bounded multiplier. $\square$

The accuracy becomes exponentially small, whereas the number of uncertainty bits per module grows linearly in $1/\delta$. An exactly known discrete phase grid is a different design problem. No lower bound on the number of physical control lines or their energy follows from (C20).

For any prescribed radius $\varepsilon(\delta)$, if $\delta\log(1/\varepsilon(\delta))\to r>\rho$, the construction is eventually feasible; if the limit is $r<\rho$, feasibility is impossible. At $r=\rho$, multiplicative constants matter. We do not claim the optimal constant in (C17), the exact finite Pareto curve, or the minimal count at every feasible radius.

**Proposition C7 (common errors).** If all errors are constrained to a common value $e_j=e$, then $Y_e(\phi)=Y_0(\phi-e)$, so its maximum, minimum and peak-ratio efficiency are exactly unchanged for every real $e$. Thus the independent-box obstruction cannot be transferred to a perfectly correlated common-mode control error. $\square$

## 6. A finite all-design calibration exclusion

Use the same dimensionless parameters as the finite count example
$$
S/\theta=20,\quad \bar\Phi M/\theta=1,\quad
\nu=\delta=1/20,
$$
and retain the absolute reverse allowance $\delta M$ in (C2). The exact baseline certificate proves $d_\star/\theta>10.27$, $j_{0,1}>2.4048$, and $e^\rho>t=1599/500$. Let $q=20$, $z=t^{-20}$, and evaluate the positive series in (C7) at $\log t$. Their closed forms give rational upper bounds $A^+,C^+$. The bound $\pi<22/7$ gives the rational lower bound
$$
\kappa^- =1-A^+-4C^+-\frac{22/7}{20(1-t^{-1})^2}>0.6673433.
$$
Every positive summand defining $A_q,C_q$ decreases with $\rho$; the subtracted derivative term also decreases. Thus $\kappa_q>\kappa^-$. Moreover $e^\rho/(e^{q\rho}-1)$ strictly decreases for $q\ge2$. Theorem C2 therefore yields
$$
\sin\varepsilon\lt u:=\frac{2t}{\kappa^-(t^{20}-1)}.
$$
All quantities here are rational. Since $0\lt u<1$ and $\arcsin u\le u/(1-u)$, exact integer arithmetic proves
$$
\boxed{\quad \varepsilon<\frac{u}{1-u}<7.656\times10^{-10}\ \mathrm{radians}.\quad}
\tag{C22}
$$
The inequality for $\arcsin$ follows by bounding its derivative on $[0,u]$ by $1/(1-u)$. This exclusion applies to every module count and every allowed heterogeneous array. If $\varepsilon=\pi2^{-b}$, then $b\ge32$ is necessary, since already $3\,2^{-31}>u/(1-u)$. It does not establish that 32 bits are sufficient.

The standard-library script `reproduction/certify_calibration_bound.py` independently reconstructs the Bessel-series bounds, the root lower bound, the baseline count $L\ge1,005,815$, and the new calibration certificate. Its 16 decisive assertions use exact fractions. The decimal displays are not used to decide an inequality. The file `reproduction/calibration_exact_certificate.json` records the exact integers. This finite calculation checks the displayed parameter instance; the universal continuum theorem is the written proof, not an extrapolation from numerical samples.

## 7. Interpretation and limitations

At fixed physical module quality, large arrays can compensate the exponentially weak high harmonics when offsets are exact. They cannot make arbitrary independently inaccurate offsets harmless. The converse links the positive peak and uniformly small reverse current to the loss caused by independently shifted modules on a phase grid. The matching construction shows that the exponential precision scale is both necessary and attainable in the specified idealized hardware model. The finite exclusion quantifies the issue even at a fixed target rather than only in a limit.

The result does not refute the finite-design robustness reported in [BBFA23]: that study analyzes a different error parameter and particular constructions. Nor does it predict the random first-harmonic noise or qubit lifetime in [Z26]. Those sources motivate a relevant physical question; the present guarantee has different quantifiers and a different measurement protocol. Generic interference fragility and the Fejer inversion mechanism remain prior knowledge. The new ingredient is the all-design discrete erosion obstruction, with matched thermal calibration order and a finite certificate.

Full inductance, quantum fluctuations, temperature-dependent hardware, correlated error models, stochastic failure probabilities, and switching-time distributions are not covered. The next part uses a current-biased potential and is mathematically independent; no current or noise variable is silently transferred between the two protocols.

## Appendix A. Baseline current-biased five-junction results

### A.1. Full circuit and one current definition

Use two parallel arms with two and three sinusoidal junctions. Each junction in the first arm has energy $E=\bar\Phi A$; each in the second has energy $2E$. The actual Josephson coupling-energy budget is
$$
W=2E+3(2E)=8E.
$$
Neglect geometric inductance and fix the loop flux to align positive saturation phases as specified by the phase drops below. Internal islands are free. Positive capacitances and passive shunts can realize a classical RCSJ circuit without changing this potential.

Let $r=\Theta_*-\Theta$, where $\Theta$ is the terminal phase. Write the two-junction drops as $\pi/2-r/2\pm y$ and the three-junction drops as $\pi/2-r/3+z_j$, with $\sum_jz_j=0$. For the same externally imposed terminal current throughout, $i=I/A$, the full lifted potential, up to a configuration-independent constant, is
$$
\frac{U}{E}=-2\sin(r/2)\cos y
 -2\sum_{j=1}^3\sin(r/3-z_j)+ir.
$$
The sign of the tilt follows from $r=\Theta_*-\Theta$. All path statements below use these lifted coordinates; they do not quotient away terminal winding while keeping a current tilt.

At $y=z=0$, stationary minima satisfy
$$
i=f(r):=\cos(r/2)+2\cos(r/3),\qquad 0\lt r<2\pi.
$$
Since $f'(r)=-\tfrac12\sin(r/2)-\tfrac23\sin(r/3)<0$, this branch maps bijectively to $-2\lt i<3$. Its Hessian second variation is
$$
d^2U=E\left[k(r)\,dr^2+2\sin(r/2)\,dy^2
                  +2\sin(r/3)\sum_jdz_j^2\right],
\qquad k(r)=\tfrac12\sin(r/2)+\tfrac23\sin(r/3).
$$
There are no mixed terms on this branch. All displayed coefficients are positive, with $z$ restricted to its two-dimensional zero-sum plane. The terminal Schur stiffness is $K_\Theta=Ek(r)$ and the antisymmetric internal stiffness is $h_y=2E\sin(r/2)$.

### A.2. Port stiffness does not protect all internal modes

Put $i=-2+\epsilon$ and $r=2\pi-x$, with $\epsilon\downarrow0$. Exact substitution gives
$$
\epsilon=2-\cos(x/2)-\cos(x/3)+\sqrt3\sin(x/3)
 =\frac{x}{\sqrt3}+\frac{13x^2}{72}+O(x^3).
$$
The analytic inverse is
$$
x=\sqrt3\epsilon-\frac{13\sqrt3}{24}\epsilon^2+O(\epsilon^3).
$$
Consequently
$$
K_\Theta\longrightarrow E/\sqrt3>0,\qquad
h_y=\sqrt3E\epsilon[1+O(\epsilon)]\longrightarrow0.
$$
The ratio of the internal and terminal static susceptibilities is therefore unbounded in this single device family along a strictly stable branch.

For an overdamped **linearized** fluctuation-dissipation-consistent process with constant symmetric positive mobility $\mathsf M$, the drift is $-\mathsf MHq$ and the noise covariance is $2\theta\mathsf M$. Substitution into the Lyapunov equation shows that its exact stationary covariance is $C=\theta H^{-1}$; positivity of $H$ gives uniqueness. In these coordinates,
$$
\operatorname{Var}_{\rm lin}(\Theta)=\frac{\theta}{Ek(r)},\qquad
\operatorname{Var}_{\rm lin}(y)=\frac{\theta}{2E\sin(r/2)}.
$$
Thus the first tends to $\sqrt3\theta/E$, while the coefficient of the second grows as $1/\epsilon$. This is a covariance of the linear process, not a normalizable Gibbs law for the full tilted washboard. At fixed nonzero temperature the local approximation fails before its formal divergence becomes a stable-device observable. The barrier calculation below makes its low-temperature validity scale explicit.

### A.3. Exact specified-well minimax barrier

For $-2\lt i<0$, let $m=(r_m,0,0)$ be the preceding minimum. There is another strict minimum $n=(r_n,\pi,0)$ with $2\pi\lt r_n<3\pi$, determined uniquely by
$$
i=g(r_n):=-\cos(r_n/2)+2\cos(r_n/3).
$$
Indeed $g(2\pi)=0$, $g(3\pi)=-2$, and $g'<0$ in between; all junction cosines at $n$ are positive. For $\epsilon=i+2\in(0,2)$ the configurations
$$
s_\pm=(2\pi,\ \pm\arccos(1-\epsilon),\ 0)
$$
are stationary. Their $(r,y)$ Hessian block divided by $E$ is
$$
\begin{pmatrix}1/\sqrt3&-\sin y\\-\sin y&0\end{pmatrix},
$$
with negative determinant; the $z$ block is positive. They are nondegenerate index-one saddles, with common energy $U_s/E=-3\sqrt3+2\pi i$.

Let $\mathcal P_{mn}$ contain all continuous paths in the full lifted configuration space from $m$ to this specified $n$. Define
$$
B_{mn}:=\inf_{\gamma\in\mathcal P_{mn}}\max_t[U(\gamma(t))-U(m)].
$$

**Theorem 4 (exact full-dimensional barrier for the specified wells).**
$$
\boxed{\quad\frac{B_{mn}}E=-3\sqrt3+2\sin(r_m/2)+6\sin(r_m/3)
                                  +i(2\pi-r_m).\quad}
$$

**Proof.** Every path from $r_m<2\pi$ to $r_n>2\pi$ crosses $r=2\pi$. On that entire section the two-junction energy is zero, irrespective of $y$. The three-junction phase sum is $-\pi/2$ modulo $2\pi$. For any three angles with that sum,
$$
\sum_{j=1}^3\cos\theta_j\le3\sqrt3/2.
$$
To verify this global constrained maximum, optimize on the compact two-dimensional torus. Stationarity makes all sines equal, so each angle is $\alpha$ or $\pi-\alpha$ modulo $2\pi$. The all-equal stationary values of the cosine sum are $3\sqrt3/2,0,-3\sqrt3/2$. With mixed choices, the phase constraint forces $\alpha=\pi/2$ modulo $2\pi$, giving zero. Thus every crossing has energy at least $U_s$, proving the lower minimax bound.

For equality, keep $z=0$ and move $r$ from $r_m$ to $2\pi$ at $y=0$. Its derivative $i-f(r)$ is nonnegative, so energy rises to $U_s$. Hold $r=2\pi$ and move $y$ from zero to $\pi$; the energy stays $U_s$. Finally keep $y=\pi$ and move $r$ to $r_n$; the derivative $i-g(r)$ is nonpositive, so energy falls. This continuous path attains the lower bound. It need not be a deterministic dynamical trajectory. The flat section is not a continuum of stationary states. $\square$

This is an exact all-coordinate minimax for the specified pair of wells. It is not a classification of the lowest barrier over every possible exit from $m$. Other exits could cost less. For a requirement that *all* escape barriers exceed a target, this one channel already supplies a necessary condition.

### A.4. Quadratic collapse and a true energy budget

Define $G(x)=2-\cos(x/2)-\cos(x/3)+\sqrt3\sin(x/3)$. The barrier has the useful exact representation
$$
\frac{B_{mn}}E=\int_0^{x(\epsilon)}[\epsilon-G(u)]\,du.
$$
Since $G'(0)=1/\sqrt3>0$, the analytic inverse above and termwise integration give
$$
\frac{B_{mn}}E=\frac{\sqrt3}{2}\epsilon^2
 -\frac{13\sqrt3}{72}\epsilon^3+O(\epsilon^4),
\qquad
\boxed{B_{mn}=\frac{\sqrt3}{16}W\epsilon^2[1+O(\epsilon)].}
$$
The harmonic well approximation requires fluctuations small compared with the nearby saddle displacement, equivalently $\theta/E\ll\epsilon^2$ in this limit. Therefore an actual local Gibbs variance cannot be claimed to diverge at fixed temperature all the way to $\epsilon=0$.

If every escape route must have barrier at least a prescribed $B_{\rm req}>0$, a necessary condition is
$$
\boxed{W\ge\left(\frac{16}{\sqrt3}+o(1)\right)
                 \frac{B_{\rm req}}{\epsilon^2}.}
$$
This compares devices at the same **normalized** distance $\epsilon=(I+2A)/A$ from their own reverse endpoint. Changing $W$ changes $A$; the expression must not be interpreted as a comparison at fixed absolute $I$ while silently holding $\epsilon$ fixed. A target $B_{\rm req}=\Lambda k_BT$ is an energy-margin specification. A measured lifetime also needs damping, prefactors, the competing escape channels, and a measurement protocol.

For $B_{\rm req}=20k_BT$, the exact formula gives the necessary $W/(k_BT)$ of approximately $4.923\times10^3$, $1.911\times10^4$, and $7.520\times10^4$ for $\epsilon=0.2,0.1,0.05$, respectively. These are numerical evaluations of the exact barrier, not a Kramers-rate prediction. The full table and reconstruction code are included in the evidence package.

## Appendix B. Baseline fabrication-mismatch analysis

The following local results retain their original scope. Appendix D separately proves a global first-escape theorem on an exact finite-parameter region.

This appendix concerns the classical, current-biased five-junction circuit: two parallel arms contain respectively two and three sinusoidal Josephson junctions, with negligible geometric loop inductance and the fixed flux offset used in the main text. The two junctions of the first arm have energies $E(1+d)$ and $E(1-d)$, with $|d|<1$; the other three junctions each have energy $2E$. Thus $W=8E$ remains the total Josephson coupling energy. Write $I=A(-2+\epsilon)$, where $E=\bar\Phi A$, $\bar\Phi=\hbar/(2e)$, and $\epsilon>0$.

We prove a local fold law and a controlled perturbation of the matched saddle energy. Neither result identifies the globally least escape barrier when $d\ne0$.

### B.1. Exact potential and stable transverse coordinates

Let $x=2\pi-r$, and let $y$ be half the phase difference between the two junctions in the first arm. The three-junction relative coordinates $z_j$ satisfy $\sum_jz_j=0$. Subtracting a configuration-independent constant, the exact dimensionless potential is

$$
\begin{aligned}
\mathcal V_d(x,y,z;\epsilon)
={}&-2\sin(x/2)\cos y-2d\cos(x/2)\sin y\\
&-2\sum_{j=1}^{3}\sin(2\pi/3-x/3-z_j)
+(2-\epsilon)x+3\sqrt3 .
\end{aligned}
\tag{A1}
$$

For every $x,y,d,\epsilon$, the point $z=0$ is stationary in the zero-sum $z$-plane. Its constrained transverse Hessian is

$$
2\sin(2\pi/3-x/3)\sum_j(dz_j)^2.
\tag{A2}
$$

For $x$ in a fixed sufficiently small neighborhood of zero this form is uniformly positive. Its mixed quadratic terms with $x,y$ vanish, because $\sum_j dz_j=0$. Consequently, the signatures of stationary points near the endpoint are determined by the reduced potential

$$
\begin{aligned}
V_d(x,y;\epsilon)
={}&\mathcal V_d(x,y,0;\epsilon)\\
={}&-2\sin(x/2)\cos y-2d\cos(x/2)\sin y\\
&-6\sin(2\pi/3-x/3)+(2-\epsilon)x+3\sqrt3 .
\end{aligned}
\tag{A3}
$$

All energies below equal $E$ times this dimensionless potential. In particular, no phase-biased free energy or condensation-energy cutoff is substituted for the current-biased potential.

Put $a=1/\sqrt3$, $s=\sin(x/2)$, $c=\cos(x/2)$, and $\alpha=2\pi/3-x/3$. Direct differentiation gives

$$
\begin{aligned}
V_x&=-c\cos y+d s\sin y+2\cos\alpha+2-\epsilon,\\
V_y&=2s\sin y-2dc\cos y,\\
V_{xx}&=\tfrac12s\cos y+\tfrac d2c\sin y+\tfrac23\sin\alpha,\\
V_{xy}&=c\sin y+d s\cos y,\\
V_{yy}&=2s\cos y+2dc\sin y .
\end{aligned}
\tag{A4}
$$

These formulas also fix all signs of the mismatch perturbation. Exchanging the two junctions sends $(d,y)$ to $(-d,-y)$ and leaves the potential unchanged.

### B.2. Controlled local scaling

Taylor expansion of (A3) yields

$$
V_d
=\frac a2x^2-\epsilon x+\frac12xy^2-2dy+\mathcal R(x,y,d),
\tag{A5}
$$

where, on a sufficiently small fixed neighborhood,

$$
|\mathcal R|
\le C\bigl(|x|^3+|x||y|^4+|d||y|^3+|d|x^2|y|\bigr).
\tag{A6}
$$

A pointwise remainder alone is insufficient for a fold calculation. The needed differentiated bounds follow from the following exact rescaling. For $\epsilon>0$, set

$$
d=\lambda\epsilon^{3/2},\qquad
x=\epsilon X,\qquad y=\sqrt\epsilon\,Y.
$$

Then

$$
\epsilon^{-2}V_{\lambda\epsilon^{3/2}}
   (\epsilon X,\sqrt\epsilon\,Y;\epsilon)
=P_\lambda(X,Y)+\epsilon R(X,Y,\lambda,\epsilon),
\tag{A7}
$$

with

$$
P_\lambda(X,Y)=\frac a2X^2-X+\frac12XY^2-2\lambda Y .
\tag{A8}
$$

Here $R$ extends real analytically to $\epsilon=0$ on a neighborhood of every bounded set of $X,Y,\lambda$. In particular, the error in (A7) is $O(\epsilon)$ in every fixed $C^k$ norm on compact sets. To see the analytic extension directly, substitute into (A3): $\sin(\epsilon X/2)$, $\cos(\sqrt\epsilon Y)$, and $\sqrt\epsilon^{-1}\sin(\sqrt\epsilon Y)$ have convergent power series in $\epsilon$; the terms of orders below $\epsilon^2$ cancel identically. The same argument applies to all differentiated expressions. Thus the conclusions below follow from the exact circuit potential, rather than an uncontrolled identification with a normal form.

The limiting stationary equations are

$$
aX-1+\frac12Y^2=0,\qquad XY-2\lambda=0,
$$

or equivalently

$$
Y^3-2Y+4a\lambda=0,\qquad
X=\frac{1-Y^2/2}{a}.
\tag{A9}
$$

The cubic has three distinct real roots precisely when

$$
|\lambda|<\lambda_c,\qquad
\lambda_c=\frac{\sqrt2}{3}.
\tag{A10}
$$

For example, its discriminant is $32-432a^2\lambda^2 =32-144\lambda^2$. At a limiting stationary point,

$$
D^2P_\lambda=
\begin{pmatrix}a&Y\\Y&X\end{pmatrix},
\qquad
\det D^2P_\lambda=1-\frac32Y^2.
\tag{A11}
$$

The central root $Y_m$, characterized by $|Y_m|<\sqrt{2/3}$, is therefore a strict minimum; the two outer roots are index-one saddles. Since their Hessians are invertible, the implicit-function theorem applied to (A7) gives unique nearby stationary points of the exact potential. On every compact subset of $|\lambda|<\lambda_c$,

$$
x_j=\epsilon X_j+O(\epsilon^2),\qquad
y_j=\sqrt\epsilon\,Y_j+O(\epsilon^{3/2}),
\tag{A12}
$$

uniformly in $\lambda$, with the same Hessian signatures. Equation (A2) lifts this statement to the full circuit.

### B.3. Fold location for a fixed small mismatch

**Proposition A1.** For all sufficiently small $d\ne0$, the minimum continuing the matched branch and the saddle favored by the sign of $d$ undergo a nondegenerate local saddle-node at

$$
\boxed{\;
\epsilon_c(d)
=\left(\frac92\right)^{1/3}|d|^{2/3}
+O(|d|^{4/3}) .
\;}
\tag{A13}
$$

Its coordinates satisfy

$$
\begin{aligned}
x_c(d)&=(4\sqrt3)^{1/3}|d|^{2/3}
         +O(|d|^{4/3}),\\
y_c(d)&=\operatorname{sgn}(d)(2/\sqrt3)^{1/3}|d|^{1/3}
         +O(|d|).
\end{aligned}
\tag{A14}
$$

The nearby minimum and saddle exist on the $\epsilon>\epsilon_c(d)$ side.

*Proof.* Let $t=|d|^{1/3}$, $\sigma=\operatorname{sgn}(d)$, and use

$$
d=\sigma t^3,\quad x=t^2X,\quad
y=\sigma tY,\quad\epsilon=t^2C.
$$

After division by $t^4$, the exact potential extends analytically in $t^2$ and has leading part

$$
P(X,Y;C)=\frac a2X^2-CX+\frac12XY^2-2Y .
$$

Stationarity and zero Hessian determinant are equivalent to an analytic system whose $t=0$ limit is

$$
aX-C+\frac12Y^2=0,\qquad XY-2=0,\qquad aX-Y^2=0 .
\tag{A15}
$$

The positive solution is

$$
Y_c=(2a)^{1/3},\qquad
X_c=Y_c^2/a=(4/a)^{1/3},\qquad
C_c=\frac32Y_c^2=\left(\frac92\right)^{1/3}.
$$

The Jacobian of the left side of (A15) with respect to $(X,Y,C)$ is

$$
\begin{pmatrix}
a&Y&-1\\
Y&X&0\\
a&-2Y&0
\end{pmatrix},
$$

whose determinant at this solution is $2Y_c^2+aX_c=3Y_c^2>0$. The implicit-function theorem gives exact solutions
$X(t)=X_c+O(t^2)$, $Y(t)=Y_c+O(t^2)$, $C(t)=C_c+O(t^2)$, establishing (A13)--(A14).

To verify that this degeneracy is a fold, solve $P_X=0$ for the stiff variable $X$. The limiting reduced potential is

$$
p(Y;C)=-\frac{(C-Y^2/2)^2}{2a}-2Y.
$$

At the degenerate stationary point,

$$
p_{YYY}=-3Y_c/a\ne0,\qquad
\partial_C p_Y=Y_c/a\ne0.
$$

Both nondegeneracy conditions persist in the exact rescaled potential for small $t$. Expanding its exact reduced stationarity equation about the perturbed fold $C(t)$ shows two roots for $C>C(t)$ sufficiently close to $C(t)$, one with positive reduced curvature and one with negative reduced curvature. Their continuation gives the stated minimum and saddle. The transverse block (A2) remains positive. $\square$

In particular, the leading condition

$$
|d|<\frac{\sqrt2}{3}\epsilon^{3/2}
\tag{A16}
$$

describes the local three-stationary-point regime, but is not asserted as an exact inequality for finite parameters. The true boundary includes the higher-order correction in (A13).

### B.4. Saddle energy and the matching-tolerance scale

For $0<\lambda<\lambda_c$, let $Y_m\in(0,\sqrt{2/3})$ be the central root of (A9), and let $Y_s\in(\sqrt{2/3},\sqrt2)$ be the positive outer root. This saddle is favored by positive mismatch. For negative $\lambda$, use reflection in $y$; at $\lambda=0$, either symmetric saddle can be used. Define

$$
\Psi_\lambda(Y)
=-\frac{(1-Y^2/2)^2}{2a}-2\lambda Y,
\qquad
B(\lambda)=\Psi_\lambda(Y_s)-\Psi_\lambda(Y_m),
\tag{A17}
$$

with $B(-\lambda)=B(\lambda)$. The limiting reduced potential increases from its minimum to the favored saddle, so $B(\lambda)>0$ for $|\lambda|<\lambda_c$. Equations (A7) and (A12) imply the exact stationary-energy expansion

$$
\boxed{\;
U_s-U_m
=E\epsilon^2 B(\lambda)+O(E\epsilon^3),
\qquad d=\lambda\epsilon^{3/2}.
\;}
\tag{A18}
$$

The remainder is uniform when $\lambda$ stays in a compact subset of the three-root interval. At exact matching,

$$
B(0)=\frac1{2a}=\frac{\sqrt3}{2}.
$$

Along stationary roots the envelope theorem gives, for $0<\lambda<\lambda_c$,

$$
B'(\lambda)=-2\bigl(Y_s(\lambda)-Y_m(\lambda)\bigr)<0.
\tag{A19}
$$

Thus the mismatch strictly lowers the leading favored-saddle energy. Since $Y_s(0)=\sqrt2$ and $Y_m(0)=0$,

$$
B(\lambda)=\frac{\sqrt3}{2}
           -2\sqrt2\,|\lambda|+O(\lambda^2).
\tag{A20}
$$

It follows that

$$
d=o(\epsilon^{3/2})
\quad\Longrightarrow\quad
U_s-U_m\sim\frac{\sqrt3}{2}E\epsilon^2.
\tag{A21}
$$

Conversely, within any compact part of the controlled three-stationary-point regime, preserving this *matched leading coefficient* requires $d/\epsilon^{3/2}\to0$: if that ratio stays bounded away from zero along a subsequence, strict monotonicity in (A19) gives a coefficient strictly below $B(0)$. This necessity concerns the matched coefficient. A fixed nonzero $\lambda$ with $|\lambda|<\lambda_c$ still gives an $\epsilon^2$ energy scale, with the different coefficient $B(\lambda)$. Merely retaining the local minimum requires the weaker leading inequality (A16).

For a fixed nonzero fabrication mismatch $d$, the limit $\epsilon\downarrow0$ is not accessible on this metastable branch: the local well has already disappeared at $\epsilon_c(d)>0$. The final approach to $\epsilon_c(d)$ is a generic fold, not the symmetric matched endpoint. This distinguishes a fabrication tolerance statement from an unjustified universal exponent.

### B.5. Stability and noise scope

For fixed $|\lambda|<\lambda_c$, put
$D=1-\tfrac32Y_m^2>0$. At the minimum, the exact two-dimensional Hessian satisfies

$$
\frac HE=
\begin{pmatrix}
a+O(\epsilon)&\sqrt\epsilon\,Y_m+O(\epsilon^{3/2})\\
\sqrt\epsilon\,Y_m+O(\epsilon^{3/2})&\epsilon X_m+O(\epsilon^2)
\end{pmatrix}.
$$

Hence its terminal Schur stiffness and local harmonic internal variance are

$$
\frac{K_{\mathrm{port}}}{E}
=\frac D{X_m}+O(\epsilon)>0,
\qquad
\operatorname{Var}_{\mathrm{lin}}(y)
=\frac{k_BT}{E}\frac a{\epsilon D}[1+O(\epsilon)] .
\tag{A22}
$$

The finite terminal stiffness can therefore coexist with a soft internal mode in the controlled joint limit, even at nonzero $\lambda$. The covariance formula is exact for the linearized fluctuation-dissipation-consistent process; applying it to a nonlinear metastable well requires a low-noise regime, for example $k_BT/E\ll\epsilon^2$. It is not a global thermal variance of the tilted periodic potential.

Equation (A18) is a local saddle-minus-minimum energy statement. The exact matched two-well minimax in the main text used a flat separating section, which mismatch destroys. This appendix neither extends that global equality to $d\ne0$, nor excludes lower escape routes elsewhere in the circuit, nor derives a switching-time distribution. The fold and fractional powers are familiar bifurcation phenomena; the contribution considered here is their controlled realization and coefficients in this fixed circuit.

## Appendix C. Protocol scope and quadratic-transfer obstruction

### C.1. Definitions of the observables

The full-potential stability problem in [WSE] concerns a finite parallel array with free internal islands, no additional inter-island couplings, and at least two conventional sinusoidal junctions in each arm. Junctions are identical within each arm; lengths and positive amplitudes may differ between arms. Strict stability means a positive-definite Hessian of the full current-biased potential. Its thresholds are suprema over all strictly stable equilibria and all winding sectors, rather than thermal switching-current means. If all positive saturation phases coincide modulo $2\pi$, the static-existence efficiency has the sharp bound $1/5$ [WSE, Sections 3–4]. The attaining two- and three-junction arms have odd-arm amplitude twice the even-arm amplitude. Unrestricted flux choices use the winding-resolved enumeration of [WSE, Section 3]; unequal junctions within an arm are outside this restricted bound. Neither the capped thermal modules nor the mismatched five-junction circuit in this manuscript is assigned that bound.

A distinct externally averaged phase-noise problem begins with an arbitrary zero-mean current-phase relation (CPR), applies a prescribed external phase-averaging kernel independent of that CPR, and minimizes a phase-domain RMS norm at fixed averaged positive peak. RMS is not a junction count, a Josephson energy, or dissipated power. Its Gaussian asymptotic cannot be used by inserting a device-dependent thermal variance into a proof that assumes a fixed kernel.

A separate quadratic-envelope problem concerns a nonperiodic lower envelope
$$
F(q)=\min_{1\le j\le N}\{-f_0+\tfrac12 k_jq^2+c_jq\},\qquad k_j>0,
$$
with a common negative intercept $-f_0$, where $f_0>0$, and extrema of the equilibrium derivative over the entire condensation domain $\{F<0\}$, including all active smooth pieces and their one-sided limits [QE, Sections 1–2]. Its curvature ratio concerns the fixed quadratic branches. It is not a ratio of eigenvalues of a circuit's full Hessian or a terminal Schur complement. The separate two-branch extension in [QE] allows unequal energy offsets and disconnected negative-energy domains; the general many-branch unequal-offset problem remains outside that result.

### C.2. A direct obstruction to a global quadratic identification

**Proposition 1 (no global finite-quadratic identification).** A finite minimum of positive-curvature quadratics on $\mathbb R$ cannot equal a nonconstant periodic Josephson free energy on all of $\mathbb R$.

**Proof.** Each quadratic tends to $+\infty$ as $|q|\to\infty$. Finiteness of the family implies their minimum also tends to $+\infty$. A continuous periodic Josephson free energy is bounded. The two cannot coincide. $\square$

This obstruction does not rule out local Taylor approximations, nor an infinite family of lifted branches. Neither is the finite global object of [QE]. A local approximation would require a controlled domain, derivative errors, and a proof that every current extremum relevant to the original bound remains inside that domain. Those obligations have not been discharged here.

There is a second physical obstruction. In a Josephson-only energy, adding a constant changes neither the phase dynamics nor the CPR. It can nevertheless change $\{F<0\}$ arbitrarily. A condensation-energy zero relative to a normal state is meaningful only if that competing state has actually been included. No such normal-state branch is present in the circuits below. Thus importing the quadratic theorem by shifting the Josephson energy zero is invalid. The quadratic-envelope comparison [QE] supplies a boundary check; no numerical factor from it enters the calibration or escape bounds.

## Appendix D. Complete low-energy escape geometry at finite mismatch

### D.1. Exact contract and configuration space

The two series junctions have energies $E(1+d)$, $E(1-d)$, and the other arm has three junctions of energy $2E$. Here $E>0$, $|d|<1$, and the total Josephson coupling energy is exactly $W=8E$. The flux, negligible geometric inductance, classical phases and current convention are those of the baseline circuit analysis in Appendix A. The dimensionless current is $I/A=-2+\epsilon$, with $E=\bar\Phi A$.

Write $x=2\pi-r$. The physical configuration space is

$$
\mathcal Q=\mathbb R_x\times\mathbb T_y\times\mathbb T^2_z,
$$

where the three reference-junction phases have sum $-\pi/2+x$ modulo $2\pi$. Equivalently, put $\theta_j=-\pi/6+x/3+z_j$, with $\sum_jz_j=0$, and quotient the $z$-plane by $2\pi\{k\in\mathbb Z^3:\sum k_j=0\}$. The terminal coordinate is **not** quotiented in the presence of current tilt. Internal $2\pi$ gauge-equivalent copies do not count as distinct wells.

The potential divided by $E$, with the same additive normalization as Appendix B, is

$$
V_d(x,y,z;\epsilon)=-2\sin(x/2)\cos y-2d\cos(x/2)\sin y
 -2\sum_{j=1}^3\cos\theta_j+(2-\epsilon)x+3\sqrt3.
\tag{E1}
$$

Reflection $d\mapsto-d,y\mapsto-y$ is an exact symmetry, so the proof takes $d>0$. All statements extend with $|d|$. No phase-clamped Gibbs current is substituted for (E1).

For two points $p,q\in\mathcal Q$, let

$$
\Gamma(p,q)=\inf_{\gamma:p\to q}\max_{t\in[0,1]}V_d(\gamma(t))
\tag{E2}
$$

over **all** continuous full-dimensional paths. The conclusions below identify the first sublevel obstruction out of the continued well and a path attaining it. They also give the exact exit barrier for the explicitly specified overdamped gradient dynamics in Section D.6. They do not give a mean escape time or an underdamped switching distribution.

### D.2. Fiber minima and a complete stationary classification on one slab

Define

$$
R_d(x)=\sqrt{\sin^2(x/2)+d^2\cos^2(x/2)},
\quad
H_d(x)=-2R_d(x)-6\cos\bigl((-\pi/2+x)/3\bigr)
 +(2-\epsilon)x+3\sqrt3.
\tag{E3}
$$

For $0\lt x<\pi$, the exact minimum of (E1) over the entire internal torus is $H_d(x)$. It is attained uniquely modulo the internal lattice at

$$
y_d(x)=\operatorname{Arg}\bigl(\sin(x/2)+i d\cos(x/2)\bigr),
\qquad z=0.
\tag{E4}
$$

The same formula and a continuous minimizing section hold on $0\le x<\pi$ when $d>0$; in particular $y_d(0)=\pi/2$.

**Proof of the three-junction claim, including all other stationary branches.** Set $S=-\pi/2+x\in(-\pi/2,\pi/2)$. Extremizing $\sum\cos\theta_j$ on the compact phase-sum torus makes all $\sin\theta_j$ equal. Pick $\alpha\in[-\pi/2,\pi/2]$; every angle is $\alpha$ or $\pi-\alpha$ modulo $2\pi$. Let $k$ be the number with nonnegative cosine. Zero cosines would force $S=\pm\pi/2$, excluded in the open slab.

* $k=3$: $3\alpha\equiv S$, and the specified interval permits only $\alpha=S/3$. The cosine sum is $3\cos(S/3)>0$.
* $k=2$: the sum constraint is $\alpha+\pi\equiv S$, impossible for this range of $S,\alpha$.
* $k=1$: $-\alpha\equiv S$, and the cosine sum is $-\cos S<0$.
* $k=0$: every cosine is negative, so their sum is negative.

Thus the equal-phase point is the unique global maximizer and the only reference-arm stationary branch with positive cosine sum. At the slab endpoints the maximum follows by continuity. The two-junction part is the elementary amplitude identity $-2R_d(x)\cos(y-y_d(x))$. This proves (E3)–(E4).

Two further consequences are crucial for excluding unseen low-energy routes:

1. Any full stationary point in $0\lt x<\pi$ on a nonground reference-arm branch has $V_d>3\sqrt3-2>0$. Indeed its reference energy is positive, $R_d\le1$, and $(2-\epsilon)x>0$ when $\epsilon<1$.
2. On the reference ground branch, the antipodal two-junction stationary phase cannot be a full stationary point if $0<\epsilon<1$: its $x$-derivative is
   $$
   2R_d'(x)+2\cos(2\pi/3-x/3)+2-\epsilon>0.
   \tag{E5}
   $$
   Here $R_d'(x)>0$ for $0\lt x<\pi$, and the remaining expression is greater than $1-\epsilon>0$.

The antipodal phase also has negative $y$-curvature, but (E5) proves the stronger statement needed here: it is not a stationary escape candidate anywhere on this ground-reference slab.

### D.3. Exact finite-mismatch fold and its two stationary roots

Set

$$
F_d(x)=H_d'(x)+\epsilon
=-\frac{(1-d^2)\sin x}{2R_d(x)}
 -\cos(x/3)+\sqrt3\sin(x/3)+2.
\tag{E6}
$$

**Theorem E1 (exact scalar stability region).** For every

$$
0\lt d<1/\sqrt3,
\tag{E7}
$$

The restriction of $F_d$ to $[0,\pi]$ has a unique global minimum at $x_c(d)\in(0,\pi/2)$. Its value $\epsilon_c(d)=F_d(x_c(d))$ lies in $(0,1)$, is strictly increasing in $d$, tends to zero as $d\downarrow0$, and tends to one as $d\uparrow1/\sqrt3$. For

$$
\epsilon_c(d)<\epsilon<1,
\tag{E8}
$$

the equation $F_d(x)=\epsilon$ has exactly two roots in $(0,\pi/2)$, denoted $x_s\lt x_m$, and no additional root in $[\pi/2,\pi)$. They correspond to an index-one full saddle $s=(x_s,y_d(x_s),0)$ and a strict full minimum $m=(x_m,y_d(x_m),0)$.

At $\epsilon=\epsilon_c(d)$, the two roots undergo a nondegenerate fold. Below it, no continued minimum occurs in this slab. For $d\ge1/\sqrt3$ and $\epsilon<1$, this particular continued branch is absent; no claim is made that the entire circuit has no other metastable phase state.

**Proof.** Write $u=d^2,k=1-u,t=\sin^2(x/2)$. Direct exact differentiation gives

$$
R_d''=\frac{k}{4R_d^3}(u\cos x-kt^2),
\quad
R_d'''=-\frac{k\sin x}{16R_d^5}
 (4u^2+3ku+2ukt+k^2t^2)<0\quad(0\lt x<\pi).
\tag{E9}
$$

Consequently

$$
F_d''=-2R_d'''-\frac29\cos(2\pi/3-x/3)>0
\quad(0\lt x<\pi/2).
\tag{E10}
$$

Moreover

$$
F_d(0)=1,\quad F_d'(0)=-\frac{1-d^2}{2d}+\frac1{\sqrt3}<0,
\quad F_d'(\pi/2)>0,
\quad F_d(\pi/2)=2-\frac{1-d^2}{\sqrt{2(1+d^2)}}>1.
\tag{E11}
$$

Strict convexity proves the minimum and root count. On $[\pi/2,\pi)$, (E9) gives $R_d''<0$, and $F_d'=-2R_d''+(2/3)\sin(2\pi/3-x/3)>0$, excluding further roots. The two fiber Hessians at the minimizing section are positive. Their Schur complement is $H_d''=F_d'$, giving the stated full indices.

For $0\lt x<\pi$, $2R_d'(x)<\cos(x/2)$, hence $F_d(x)>F_0(x)>0$. Also $\partial_dR_d'(x)<0$, so $\partial_dF_d(x)>0$. The envelope derivative of the unique minimum is therefore strictly positive. The lower endpoint limit follows by testing $x=d^{2/3}$: elementary sine and square-root expansions give $F_d(d^{2/3})=O(d^{2/3})$, while $\epsilon_c(d)>0$. The upper endpoint limit follows from uniform continuity in $d$ near $1/\sqrt3$ on the compact $x$ interval; at $d=1/\sqrt3$, (E10) and $F_d'(0)=0$ make the minimum equal to $F_d(0)=1$. No continuity at the singular corner $(d,x)=(0,0)$ is assumed. Strict positivity of $F_d''(x_c)$, together with $\partial_\epsilon H_d'=-1$, proves the fold nondegeneracy. $\square$

This is an exact finite-parameter condition, not the replacement of $\epsilon_c(d)$ by its asymptotic leading term.

### D.4. All-path global barrier and exclusion of every lower-energy exit

**Theorem E2 (global first-escape barrier).** Under (E7)–(E8), define

$$
h_s=H_d(x_s),\quad h_m=H_d(x_m),\quad
b(d,\epsilon)=h_s-h_m>0,
\quad q=(0,\pi/2,0).
\tag{E12}
$$

Then:

1. $\Gamma(m,q)=h_s$, over all full-dimensional paths in (E2).
2. The connected component $C$ of $\{V_d\lt h_s\}$ containing $m$ has compact closure and lies in $\{x_s\lt x<\pi\}$. Its only critical point is $m$.
3. Every continuous path from $m$ to any other critical point reaches a value at least $h_s$. The same holds for every continuous curve starting at $m$ whose terminal coordinate is unbounded, and for every loop based at $m$ with nonzero internal phase winding. A full path from $m$ to the distinct lower-energy component containing $q$ attains this threshold exactly. Thus no competing internal mode, phase-state branch, terminal direction, or off-section path gives a smaller first escape threshold from this well.

**Proof.** First, $h_s<0$. At any positive scalar stationary root $x\in(0,\pi/2)$, put

$$
B(x)=-6\sin(2\pi/3-x/3)+2x+3\sqrt3.
$$

Using $\epsilon=B'(x)-2R_d'(x)$,

$$
H_d(x)=-2(R_d-xR_d')+(B-xB').
\tag{E13}
$$

Here $B(0)=0$, $B''>0$, so $(B-xB')'=-xB''<0$, and $B-xB'<0$. Furthermore

$$
R_d^2-xR_dR_d'
=d^2+(1-d^2)\sin(x/2)
\bigl[\sin(x/2)-(x/2)\cos(x/2)\bigr]>0,
\tag{E14}
$$

because $\tan(x/2)>x/2$. Thus both terms in (E13) are negative.

Every path from $m$, whose $x_m>x_s$, to $q$, whose $x=0$, crosses the entire section $x=x_s$. The global fiber bound of Section D.2 gives $V_d\ge h_s$ at that crossing. Conversely, the continuous path $(x,y_d(x),0)$, with $x$ decreasing from $x_m$ to zero, attains energy $H_d(x)$. Theorem E1 gives $H_d'>0$ on $(0,x_s)$ and $H_d'<0$ on $(x_s,x_m)$. Its maximum is exactly $h_s$; also $V_d(q)=H_d(0)\lt h_s$. This proves item 1 and the distinct-component assertion.

At the other bounding section $x=\pi$, Section D.2 and continuity give

$$
V_d(\pi,y,z)\ge H_d(\pi)=(2-\epsilon)\pi-2>\pi-2>0>h_s.
\tag{E15}
$$

Thus $C$ cannot cross either $x=x_s$ or $x=\pi$. Its closure is contained in the compact product $[x_s,\pi]\times\mathbb T\times\mathbb T^2$. Every critical point of $C$ must use the ground reference branch, because all other reference stationary branches have positive energy by Section D.2. It cannot use the antipodal two-junction branch by (E5). The only remaining scalar critical root in $x_s\lt x<\pi$ is $x_m$. Therefore $m$ is the only critical point of $C$.

If a path to another critical point had maximum strictly below $h_s$, its whole image would lie in $C$, contradicting this classification. A continuous curve starting at $m$ with unbounded terminal coordinate must leave the compact slab, again crossing a bounding section. Finally every loop in $C$ is contractible: its compact image has energy bounded strictly below $h_s$; negative Euclidean gradient flow remains in a compact sublevel set and, since its only critical point is the nondegenerate minimum $m$, uniformly carries that image into a small Morse ball around $m$. For detail, choose a strict sublevel containing the compact loop image and a small forward-invariant Morse neighborhood of the minimum. The remaining compact set contains no critical point, so the gradient norm has a positive minimum there. The energy decreases at a uniform positive rate until each trajectory enters that neighborhood; the lower energy bound gives a common finite entry time. Flow to that time gives a continuous homotopy into the neighborhood, and its Morse-ball coordinates contract the loop. This gives a homotopy to a loop in a ball. A loop with nonzero torus winding is not contractible in the full configuration space, and therefore cannot remain in $C$. Any loop based at $m$ whose maximum energy is below $h_s$ would have its entire image in $C$, which is impossible for such a winding. This proves item 3. $\square$

The theorem does not depend on the guessed destination being a particular neighboring well. It first excludes **all** smaller barriers, then constructs an attaining escape to a different low-energy component. This global step extends the specified-well result of Appendix A and the local mismatch analysis of Appendix B.

### D.5. Exact matching and finite energy budgets

For $d=0$ and $0<\epsilon<1$, let $x_m\in(0,\pi/2)$ solve $F_0(x_m)=\epsilon$. The same slab classification holds below energy zero. The limiting saddle section is $x=0$, with two index-one saddles

$$
(0,\pm\arccos(1-\epsilon),0).
$$

The entire section has potential at least zero, and at $z=0$ the potential is identically zero in $y$. The path from $m$ to $x=0,y=0$, then along this flat section to $y=\pi$, then to a sufficiently small negative $x$, attains zero and reaches a different negative-energy component. At its final segment $\partial_xV_0(0,\pi,0)=2-\epsilon>0$, so the energy strictly decreases. Hence the exact matched barrier is

$$
B_{\rm esc}=E b(0,\epsilon)=-E H_0(x_m).
\tag{E16}
$$

This agrees with the old specified-well formula, but now excludes every lower first-escape route in the stated $0<\epsilon<1$ range.

For mismatch satisfying (E7)–(E8), the exact energy barrier is

$$
B_{\rm esc}=E b(d,\epsilon)=\frac W8 b(d,\epsilon).
\tag{E17}
$$

At fixed normalized $d,\epsilon$, the minimum coupling-energy budget for an energy margin $B_{\rm req}>0$ in this model is therefore the exact necessary-and-sufficient condition

$$
W\ge\frac{8B_{\rm req}}{b(d,\epsilon)}.
\tag{E18}
$$

The bias must be adjusted with $E$ so that the normalized $\epsilon$ stays fixed. Equation (E18) is an energy-margin condition, not a lifetime guarantee; capacitance, damping, attempt rates, quantum tunneling and inductive corrections are not optimized here.

### D.6. Optional dynamical interpretation with explicit hypotheses

Let the overdamped deterministic dynamics on $\mathcal Q$ be

$$
\dot q=-M(q)\nabla V_d(q),
$$

where $M$ is $C^1$, symmetric and positive definite, and is uniformly positive definite on each compact set. Use any fixed smooth flat coordinate metric compatible with the internal torus. Let $\mathcal B_m$ be the attracting basin of $m$.

Every trajectory starting in $C$ remains in a compact strict sublevel component: its initial energy is strictly below $h_s$, so it cannot approach either bounding section or the saddle level. Along a trajectory,

$$
\dot V_d=-\nabla V_d^T M\nabla V_d\le0.
$$

On the compact forward-invariant sublevel set, the standard Lyapunov/LaSalle argument makes every limit point critical; Section D.4 gives only $m$. Thus $C\subset\mathcal B_m$. The point $q$ in (E12) is outside $\mathcal B_m$: any trajectory reaching $m$ from it would cross $x=x_s$, requiring energy at least $h_s>V_d(q)$, impossible under energy descent. Therefore the infimum over continuous paths from $m$ to $\mathcal Q\setminus\mathcal B_m$ of maximal excess potential is exactly $b(d,\epsilon)$.

Only compact-set existence is used for trajectories from $C$; no global nonexplosion claim for arbitrary $M$ is needed. This corollary concerns the specified gradient dynamics and its static activation height. No noise convention, stochastic lifetime or inertial dynamics is inferred from it.

### D.7. Sharp mismatch sensitivity and the exact fold coefficient

Inside the open stability region, envelope differentiation gives

$$
\partial_\epsilon b=x_m-x_s>0,
\tag{E19}
$$

and

$$
\partial_d b=-2d\left[
\frac{\cos^2(x_s/2)}{R_d(x_s)}-
\frac{\cos^2(x_m/2)}{R_d(x_m)}\right]<0.
\tag{E20}
$$

The strict sign follows because $\cos^2(x/2)/R_d(x)$ decreases on $(0,\pi)$. Thus the now globally verified energy barrier strictly worsens with fabrication mismatch, at fixed normalized bias.

For fixed $\epsilon\in(0,1)$, uniformly on compact subintervals of that range,

$$
x_s=\frac{2d(1-\epsilon)}{\sqrt{\epsilon(2-\epsilon)}}+O(d^2),
\quad
b(d,\epsilon)=b(0,\epsilon)-2|d|\sqrt{\epsilon(2-\epsilon)}+O(d^2).
\tag{E21}
$$

To prove (E21), substitute $x=2du$ into $F_d(x)=\epsilon$. Its limit is $1-u/\sqrt{1+u^2}=\epsilon$, whose root has nonzero derivative. At this root,
$H_d(x_s)=-2d\sqrt{\epsilon(2-\epsilon)}+O(d^2)$. The minimum continuing $x_m(0)$ and its energy are analytic in $d^2$, yielding the formula. The one-sided cusp reflects selection of the easier of the two formerly symmetric escape channels.

For a fixed $d\in(0,1/\sqrt3)$, put $A_d=F_d''(x_c)>0$ and $\eta=\epsilon-\epsilon_c(d)\downarrow0$. Taylor expansion of the exact scalar equation gives

$$
x_{s,m}=x_c\mp\sqrt{2\eta/A_d}+O(\eta),
\qquad
b(d,\epsilon)=\frac{4\sqrt2}{3\sqrt{A_d}}\eta^{3/2}+O(\eta^2).
\tag{E22}
$$

Indeed $b=\int_{x_s}^{x_m}(\epsilon-F_d(x))\,dx$; substituting the quadratic Taylor term proves the coefficient, while the cubic remainder on an $O(\sqrt\eta)$ interval contributes $O(\eta^2)$. The fold exponent is standard; the exact global barrier, finite mismatch domain and circuit-specific coefficient are the new result here.

Appendix B's controlled scaling $d=\lambda\epsilon^{3/2}$, its cubic roots, and its $E\epsilon^2B(\lambda)+O(E\epsilon^3)$ stationary-energy expansion now describe the **lowest full escape barrier** when the parameters lie in this exact region. No old proof is replaced or silently broadened without the global argument in Sections D.2–D.4.

### D.8. Scientific verification and scope still open

`reproduction/certify_escape_example.py` is an exact rational interval certificate for $d=1/10$, $\epsilon=1/2$. It certifies both roots and an interval for $b$, using rigorously bounded alternating sine/cosine series and integer-square-root enclosures. It is a finite diagnostic supporting implementation, not a substitute for the all-parameter proof.

Still outside scope: $\epsilon\ge1$, arbitrary full bias classification, geometric/mutual inductance, charging and quantum corrections, stochastic switching distributions, and exact heights of each individual winding channel beyond their common lower bound. The manuscript does not need these extensions for the exact first-escape result in (E7)–(E8).

## References and access scope

**[WSE]** [*Winding-resolved stability limits of parallel Josephson arrays*](https://github.com/LUOLINGc325/EDGE-Public/blob/main/papers/josephson-array-stable-envelope/paper.md#winding-resolved-stability-limits-of-parallel-josephson-arrays), Sections 2–4. This reference supplies the contextual identical-within-arm static-existence model and its aligned-subclass bound; it is not an external peer-review or priority certification.

**[QE]** W. Wen, *有限二次自由能下包络的超导二极管效率与刚度资源界* [Superconducting-diode efficiency and stiffness-resource bounds for finite quadratic free-energy envelopes], research manuscript v2, 28 November 2026. Sections 1–2 specify the common negative intercept and the full negative-energy domain; its separate two-branch extension permits arbitrary offsets.

**[BBFA23]** A. M. Bozkurt, J. Brookman, V. Fatemi, A. R. Akhmerov, *Double-Fourier engineering of Josephson energy-phase relationships applied to diodes*, SciPost Physics **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). [Published article](https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf); [author text v4](https://arxiv.org/html/2307.04830v4). Circuit, Fourier-design, and robustness sections inspected.

**[HC22]** R. Haenel, O. Can, *Superconducting diode from flux biased Josephson junction arrays*, [arXiv:2212.02657v1](https://arxiv.org/html/2212.02657v1). Full author text read, with particular attention to equal-phase reductions and circuit dynamics.

**[SLS22]** R. Seoane Souto, M. Leijnse, C. Schrade, *Josephson Diode Effect in Supercurrent Interferometers*, Physical Review Letters **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). [Author manuscript](https://arxiv.org/pdf/2205.04469). Author text including its supplement and official journal metadata inspected; byte identity with the final journal PDF is not asserted.

**[SF24]** G. S. Seleznev, Ya. V. Fominov, *Influence of capacitance and thermal fluctuations on the Josephson diode effect in asymmetric higher-harmonic SQUIDs*, Physical Review B **110**, 104508 (2024). DOI: [10.1103/PhysRevB.110.104508](https://doi.org/10.1103/PhysRevB.110.104508). [Author text v2](https://arxiv.org/html/2407.05670v2). RCSJ, thermal escape, and switching sections inspected; no claim of reauditing every perturbative appendix.

**[H26]** P. Hosur, *Thermodynamic constraints on perfect equilibrium superconducting diodes*, Physical Review B **114**, L020505 (2026). DOI: [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d). [Author text v3](https://arxiv.org/html/2512.21384v3). Full source text and the equilibrium/quadratic/harmonic scope inspected.

**[Y26]** F. Yang, C. Y. Dong, J. A. Robinson, L. Q. Chen, *Superconducting Decoherence and Thermal Quenching of the Josephson Diode Effect in Low-Dimensional Josephson Systems*, [arXiv:2602.16242v3](https://arxiv.org/html/2602.16242v3). Model and self-consistency equations inspected. Its microscopic bilayer model is not identified with the present compact internal Gibbs law.

**[DLMF]** NIST Digital Library of Mathematical Functions, [§10.21, zeros and product 10.21.15](https://dlmf.nist.gov/10.21), and [§10.32, integral representations](https://dlmf.nist.gov/10.32). The Bessel identities are standard inputs, not new results.

**[LEWA91]** S. J. Lewandowski, *Stationary Properties of Superconducting Interferometers*, Acta Physica Polonica A **80**, 841--856 (1991). DOI: [10.12693/APhysPolA.80.841](https://doi.org/10.12693/APhysPolA.80.841). [Open primary PDF](https://przyrbwn.icm.edu.pl/APP/PDF/80/a080z6p09.pdf). The model, phase-state energy and envelope sections are the relevant material for this comparison.

**[LEW91]** S. J. Lewandowski, *dc properties of series-parallel arrays of Josephson junctions in an external magnetic field*, Physical Review B **43**, 7776--7786 (1991). [Official abstract](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.43.7776). Full text unavailable for this comparison; abstract-level overlap is material.

**[LEW92]** S. J. Lewandowski, *Stationary states of superconducting interferometers with series junctions*, Physical Review B **45**, 2319--2326 (1992). [Official abstract](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.45.2319). Full text unavailable for this comparison.

**[AL02]** I. S. Abal'osheva, S. J. Lewandowski, *Dynamics of Josephson multi-junction systems: Stable and metastable states*, Superconductor Science and Technology **15**, 1220--1225 (2002). DOI: [10.1088/0953-2048/15/8/309](https://doi.org/10.1088/0953-2048/15/8/309). Full text unavailable for this comparison.

**[ZBSH96]** I. Zapata, R. Bartussek, F. Sols, P. Hänggi, *Voltage Rectification by a SQUID Ratchet*, Physical Review Letters **77**, 2292--2295 (1996). DOI: [10.1103/PhysRevLett.77.2292](https://doi.org/10.1103/PhysRevLett.77.2292). [Author-institution final PDF](https://www.physik.uni-augsburg.de/theo1/hanggi/Papers/187.pdf). The comparison uses the circuit, thermal-noise and independent-phase numerical checks. They are relevant prior art, not claims of this manuscript.

**[B17]** M. V. Berry, *Suppression of superoscillations by noise*, Journal of Physics A: Mathematical and Theoretical **50**, 025003 (2017). DOI: [10.1088/1751-8113/50/2/025003](https://doi.org/10.1088/1751-8113/50/2/025003). [Author-hosted published PDF](https://michaelberryphysics.wordpress.com/wp-content/uploads/2013/06/berry494.pdf). Independent Gaussian Fourier-phase perturbations of fixed superoscillatory signals; a direct method-neighbor rather than the all-module minimax statement proved here.

**[Z26]** N. K. Zhurbina, S. Singh, L. J. Splitthoff, E. Y. Huang, F. Yilmaz, A. M. Bozkurt, C. K. Andersen, *Coherence limitations of a Fourier-engineered cos(2φ) transmon qubit*, [arXiv:2605.06372v1](https://arxiv.org/abs/2605.06372v1) (7 May 2026). This is an experimental qubit and flux-noise study, not a static-box theorem for conditional thermal CPRs. The exact material inspected and publication status are recorded in the source register.
