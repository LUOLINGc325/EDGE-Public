# Physical resource and fabrication-tolerance limits for phase-averaged Josephson rectification

**29 November 2026.** This manuscript has not undergone external peer review
or Lean verification. Mathematical proofs, exact arithmetic certificates and
floating-point diagnostics have distinct scopes, specified below.

## Abstract

We determine the physical energy required for high rectification in finite
positive Josephson arrays under a common, externally prescribed Gaussian
terminal-phase noise. Each branch consists of two positive junction energies;
the total of these energies is the resource. With noise variance $2t>0$,
delivered forward maximum normalized to one and reverse current bounded below
by $-1/n$, the minimum dimensionless energy satisfies

$$
\mathcal A_{t,T}(n)\sim
 \frac{e^{tn^2}}{n(n+1)b_n(T)}.
$$

Here $T$ is the upper effective transparency and $b_n(T)$ is the
complex Fourier coefficient magnitude of one unit-energy branch. The relative
asymptotic is uniform for every $0< T\leq1$, including caps varying with
$n$. The converse permits arbitrary mixed transparencies and phases; the
matching construction uses at most $2n$ positive branches. Explicit
fixed-cap and nearly equal-junction limits quantify the gap between actual
positive energy and an unconstrained waveform peak budget.

We then allow every branch strength to have an independent, adversarial
multiplicative error of magnitude at most $\varepsilon$, with its two
junction energies scaled together. Requiring a forward maximum at least one
and a reverse current at least $-1/n$ for every error vector, the largest
feasible integer target obeys

$$
N_{\rm rob}(\varepsilon;t,T)\sim
 \sqrt{\log(1/\varepsilon)/t}.
$$

This ceiling holds without an upper limit on arm count or nominal energy,
and finite arrays attain its leading scale. It is an absolute guaranteed
output contract under fixed external noise; it is not a stochastic yield,
a self-consistent thermal calculation or a switching-current statement.

## Waveform foundations and finite certificates

We study real, mean-zero, bounded periodic currents observed through a fixed
Fourier filter, normalize the delivered forward maximum to one, and minimize
the input peak norm subject to a reverse floor. For analytic even injective
kernels, we obtain an attained measure dual, a unique finite-switching
bang-bang optimizer, and the exact relation between reverse-budget response
and peak capacity, including a possible unconstrained plateau. Positive
polynomial approximation gives a uniform explicit finite-dimensional error
bound; a simple dual switching point gives a matching inverse-square
bandwidth loss. For the Poisson kernel we solve the complete first contact
branch over all bounded inputs and identify its finite-noise contact
bifurcation. We transfer the classical fixed-coefficient bandwidth extremum
uniformly to spectrally isolated filters, obtaining a necessary and
sufficient bandwidth-growth law and a sharp small-penalty scale. In the
different regime of fixed target and strong attenuation, an explicit
two-branch highest-coefficient extremum determines the exact capacity
prefactor and the unique limiting output. Finally, independent finite
certificates resolve a prescribed Gaussian design scenario: at phase
standard deviation 0.2 radians and normalized input peak budget four, the
optimal rectification ratio lies in $[16.4,16.6)$.

The coefficient staircase, convex-duality mechanism, positive-polynomial
factorization and Gram representations are classical. The earlier manuscript
already implies the fixed-target strong-attenuation exponent; it is not
counted again. Physical circuit synthesis and total positive branch
strength remain distinct from the waveform peak norm optimized here.

## Model and the two limiting regimes

With $dm=d\phi/(2\pi)$, write


$$
B_K(r)=\inf\{\|J\|_\infty:\langle J\rangle=0,\quad
\max K*J=1,\quad K*J\ge-1/r\},\qquad r\ge1.
$$


The diode efficiency is $\eta=(r-1)/(r+1)$. A degree bound $d$ gives
$B_K^{\le d}(r)$. For the family $\kappa_k=e^{-t|k|^\alpha}$, the
high-target results fix $t$ and let integer $r=n$ grow; the strong-attenuation
results fix $r$ and $\alpha$ and let $t$ grow. These limits are not
interchangeable, and the second is not uniform across varying targets near
an integer. The physically prescribed Gaussian case is $\alpha=2$,
$t=\sigma^2/2$. Larger exponents are mathematical filters and are not
automatically probability convolutions.

## Complete-paper reading map

| Part | Content | Status of the contribution |
|---|---|---|
| I | Original complete manuscript, preserved as the baseline | Historical results; shared RMS and leading logarithmic content is deducted |
| II | F1–F6 finite frontiers, approximation, and exact Poisson branch | Model-specific theorems using explicitly credited classical tools |
| III | Complete bandwidth transfer and sharp degree consequences | The transfer is the candidate increment; the coefficient constant is known |
| IV | Fixed-target strong-attenuation prefactor and shape selection | Exact prefactor and structure are the increment; the exponent was already implied |
| V | Gaussian finite resource certificate | A concrete all-input exclusion and a finite analytic feasible witness |
| VI | Published conceptual waveform and noise-aware Fejér comparisons | Same waveform budget and phase-noise convention, with distinct physical scope |
| VII | Additional sources and versioned reading scope | Primary-source provenance and limitations |
| VIII | Sharp positive-array energy cost and finite constructions | Uniform mixed-cap converse, matching at-most-2n-arm construction and endpoint transition |
| IX | Independent strength errors under a fixed absolute output contract | Universal finite obstruction and matching leading tolerance frontier |
| X | Exact finite checks and relation to physical synthesis | Arithmetic certificates, scope and attribution |

The original manuscript's bibliography numbers are local to Part I. The
equation labels in subsequent parts are likewise local to each part. This
layout preserves the complete earlier proof while making the increment
independently assessable.

## Main distinctions required for interpretation

First, Parts I–VI optimize over bounded equilibrium periodic waveforms.
Their lower bounds apply to smaller realizable classes, while their upper
witnesses do not automatically give a circuit at the same positive-energy
budget. Parts VIII–IX separately specify a positive two-junction branch class
and prove both converse and construction within that same physical class.

Second, fixed external phase jitter is stipulated independently of the
current. It is not a self-consistent fluctuation calculation, a temperature
quenching line, or a switching-current dynamics model.

Third, an optimizer's sampled constraints and floating-point objective do
not prove continuous feasibility or all-input impossibility. Part V uses
rational certificate data, whole-circle derivative bounds, rigorous
absolute-value quadrature and Fourier-tail bounds. Part VI separately
certifies the comparison families. The numerical discovery step can be
replaced without changing the verifier's input or logic.

Fourth, no priority claim is made for general convex duality, bang-bang
control, the Dette–Melas coefficient extremum, Fejér–Riesz factorization,
Toeplitz coefficient-region methods, or standard semidefinite encodings.
The exact search scope and unresolved access limitations accompany the
source ledger.

\newpage

# Part I. Historical complete manuscript

The following original manuscript is included without alteration of its
mathematical text. Its standalone source has SHA-256
`f3354bc23e8eb400f1154bb9de7aeb017baa8e4d9283a5aa88abdd25cabb7598`.
The novelty deductions and continuation above supersede any interpretation
that would count its shared results again.

# Sharp current-capacity costs for phase-averaged Josephson rectification

## Abstract

We study a scalar, equilibrium current–phase relation observed through an independently specified additive phase-jitter distribution. The delivered forward current is fixed, and the reverse-current magnitude is constrained by a prescribed rectification ratio. For Fourier attenuation $e^{-tk^\alpha}$, equally spaced phase samples give lower bounds valid for all input spectra, while inverse-filtered positive trigonometric polynomials give constructive upper bounds. The optimal squared RMS or mean-square slope resource obeys $\log C_s(r)/r^\alpha\to2t$. For $\alpha\ge1$, a uniform two-term comparison resolves activation of the next harmonic between integer ratios. For $\alpha>1$, the exact integer cost is $C_s(n)\sim2n^{2s-4}e^{2tn^\alpha}$. We also obtain a bound on the bare peak current itself, which gives a necessary aggregate current-capacity condition for parallel branches subject to common phase jitter. Its optimum satisfies $\log B(r)/r^\alpha\to t$. For $\alpha>1$, its integer-target cost is $B(n)\sim(\pi/2)n^{-2}e^{tn^\alpha}$. The latter constant is achieved asymptotically by finite, real analytic trigonometric inputs that reshape the dominant harmonic and control the resulting output error. Under input-degree limits $n\le d_n<3n$ and $3n\le d_n<5n$, the corresponding constants are instead $2$ and $\sqrt3$, respectively. The bounds concern extrema of a phase-averaged current at fixed output amplitude and fixed phase coordinate. They do not identify those extrema with dynamical switching currents or establish a particular circuit realization.

**Keywords:** Josephson current–phase relation; superconducting diode; phase averaging; Fourier resource bounds; positive trigonometric polynomials; harmonic activation.

**Reading guide.** A nearly ideal diode needs a current waveform with a large forward peak and a much smaller reverse peak. Phase averaging attenuates the harmonics that shape this asymmetry. Our bounds quantify the bare current needed to compensate for that attenuation while keeping the delivered forward current fixed. The finite inequalities can be evaluated at a specified target; the limiting formulas describe increasingly strong rectification at fixed noise parameters. Additional input harmonics can reduce the leading capacity constant, which makes current capacity and available bandwidth separate resources.

## 1. Model, observable, and normalization

High-efficiency Josephson rectification can be generated by combining harmonics in a current–phase relation (CPR). Supercurrent-interferometer proposals explicitly exploit this interference [1], and flux-biased arrays have been proposed to synthesize Fourier coefficients, including the triangular coefficients of a Fejér profile [2]. Fourier deconvolution has also been used to design terminal energy–phase relations in parallel arrays [7]. The present problem adds a fixed phase-averaging operation and asks how much bare current resource is necessary to retain a specified delivered current and rectification ratio. The finite-harmonic cap, the Fejér profile, and Fourier synthesis are used as known tools. The peak-current results and their aggregate current-capacity implication are stated in Sections 8–9; Sections 3–6 develop the related quadratic problem and the sampling and stability tools.

### 1.1. Input space

Let $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ and write


$$
\langle f\rangle=\frac1{2\pi}\int_0^{2\pi}f(\phi)\,d\phi.
$$


For $s\in\{0,1\}$, let $H_s$ be the real zero-mean periodic Fourier class


$$
J(\phi)=\sum_{k\ge1}\bigl(A_k\cos k\phi+B_k\sin k\phi\bigr),
\qquad
P_s(J)=\frac12\sum_{k\ge1}k^{2s}(A_k^2+B_k^2)<\infty. \tag{1.1}
$$


The series defining $J$ is interpreted in $L^2$. By Parseval, $P_0(J)=\langle J^2\rangle$ is the squared RMS current. For $s=1$, $J$ has a periodic $H^1$ representative and $P_1(J)=\langle |J'|^2\rangle$ is its mean-square slope with respect to phase. These are current resources, not dissipated power or thermodynamic free energy. The zero-mean condition is the equilibrium periodic-energy constraint. In particular, an unrestricted DC-current offset is excluded.

The complex Fourier convention used below is


$$
\widehat J_k=(A_k-iB_k)/2\quad(k\ge1).
$$


A single positive-frequency coefficient contributes $2k^{2s}|\widehat J_k|^2$ to $P_s$. This convention accounts for the factors of two in the sharp constants.

### 1.2. Prescribed phase averaging

Fix $t>0$ and $\alpha >0$. Define $K_{t,\alpha }$ by the multipliers $\kappa _0=1$ and $\kappa _k=\exp (-t|k|^\alpha )$ for nonzero integer $k$. The output is


$$
I(\phi)=K_{t,\alpha}J(\phi)
=\sum_{k\ge1}e^{-tk^\alpha}
\bigl(A_k\cos k\phi+B_k\sin k\phi\bigr). \tag{1.2}
$$


For any nonnegative integer $d$, Cauchy–Schwarz bounds the sum of the absolute amplitudes of the formal $d$th derivative by


$$
\sqrt{2P_s(J)}
\left(\sum_{k\ge1}k^{2d-2s}e^{-2tk^\alpha}\right)^{1/2}<\infty. \tag{1.3}
$$


Thus the output and every derivative converge uniformly. In particular, $I$ is smooth and has mean zero, pointwise extrema, and a Fourier series that may be interchanged with any finite phase average.

For $\alpha =2$, (1.2) is exactly


$$
I(\phi)=\mathbb E[J(\phi+X)],\qquad X\sim N(0,2t), \tag{1.4}
$$


with the phase interpreted modulo $2\pi$. For $\alpha =1$, the same formula uses the wrapped Cauchy distribution, whose density is the Poisson kernel


$$
\frac1{2\pi}\frac{1-e^{-2t}}{1-2e^{-t}\cos x+e^{-2t}}.
$$


These are independent, externally prescribed phase-jitter models. The mathematical bounds hold for the multipliers in (1.2) for all $\alpha >0$; a probability-kernel interpretation is used here only for the two explicit cases just given. Nothing below claims that every $\alpha >2$ and every individual $t$ fails to define a positive kernel, nor that an arbitrary current-biased junction has phase noise independent of its own dynamics.

### 1.3. Fixed-output objective

For a nonzero continuous mean-zero output, let


$$
M=\max_\phi I(\phi)>0,\qquad m=-\min_\phi I(\phi)>0.
$$


Choose the positive orientation so that $M\ge m$. The rectification ratio and efficiency are


$$
r_I=M/m,\qquad \eta_I=\frac{M-m}{M+m}=\frac{r_I-1}{r_I+1}. \tag{1.5}
$$


For a required ratio $r\ge 1$, define


$$
C_s(r)=C_{t,\alpha,s}(r)
=\inf\left\{P_s(J): J\in H_s,\quad
\max_\phi K_{t,\alpha}J(\phi)=1,\quad
K_{t,\alpha}J(\phi)\ge-1/r\ \text{for all }\phi\right\}. \tag{1.6}
$$


The ratio requirement is **at least** $r$; equality of the negative minimum to $-1/r$ is not imposed. The positive maximum is a pointwise equality. All inputs in the class are allowed, not only a chosen truncation or a positive-coefficient family. For a delivered forward current $I_0>0$, the optimal resource is $I_0^2C_s(r)$ by homogeneity. Fixing this output scale is indispensable: multiplying any input by a small constant leaves its efficiency unchanged and makes its resource arbitrarily small.

Phase-biased CPR measurements provide an operational way to define an observable of the form (1.2): the external phase is controlled, a specified jitter law is applied to it, and current is averaged at each nominal phase. Phase-biased impedance methods and direct harmonic CPR measurements have been demonstrated [4,5]. The independence and state-invariance assumptions in (1.4) are additional model assumptions to be checked in any application; these references are not claimed to verify them for the optimizers constructed here.

## 2. The known finite-harmonic mechanism

### Proposition 2.1. Finite-bandwidth cap and equality profile

Let $L$ be a real, nonzero, zero-mean trigonometric polynomial of degree at most $N\ge 1$, and put $M_L=\max  L$, $m_L=-\min  L$. Then


$$
M_L\le Nm_L,\qquad
\eta_L\le\frac{N-1}{N+1}. \tag{2.1}
$$


Equality holds, after translation and positive scaling, for


$$
L(\phi)=m_L[F_N(\phi-\theta)-1],\qquad
F_N(x)=\frac1{N+1}\left|\sum_{j=0}^{N}e^{ijx}\right|^2
=1+2\sum_{k=1}^{N}\left(1-\frac{k}{N+1}\right)\cos kx. \tag{2.2}
$$


Moreover, every equality case has this form.

**Proof.** At a maximum point $\theta$, root-of-unity cancellation gives


$$
0=\sum_{j=0}^{N}L\left(\theta+\frac{2\pi j}{N+1}\right)
\ge M_L-Nm_L.
$$


To classify equality, set $p=1+L/m_L$. It is a nonnegative trigonometric polynomial of mean one. The classical scalar Fejér–Riesz theorem [6] provides


$$
p(x)=\left|\sum_{j=0}^{N}c_je^{ijx}\right|^2,
\qquad \sum_{j=0}^{N}|c_j|^2=1.
$$


If $p(\theta )=N+1$, equality in Cauchy–Schwarz forces $c_j=e^{i\beta}e^{-ij\theta}/\sqrt{N+1}$, which is (2.2). Conversely, $F_N$ has maximum $N+1$ and zeros at the nontrivial $(N+1)$st roots of unity, so (2.2) attains (2.1). ∎

The triangular-coefficient diode profile and its efficiency already appear in Haenel and Can [2, Sec. II.B]. Proposition 2.1 is included to fix normalization and give the short mathematical mechanism used below. It is not the research increment of this paper.

### Proposition 2.2. Why phase averaging alone does not reduce the cap

On the degree-$N$ zero-mean Fourier space, every multiplier in (1.2) is nonzero. Consequently $K_{t,\alpha }$ is invertible on that space and its output class is the entire space. If input resource is unrestricted, the supremal output efficiency remains exactly $(N-1)/(N+1)$.

**Proof.** Given any finite output coefficients, divide the $k$th pair by $\exp (-tk^\alpha )$. This produces a finite admissible input. Apply Proposition 2.1 to the output class. ∎

Thus any claim that smoothing lowers the universal scale-invariant cap, while allowing arbitrary precompensation, would be incorrect. The objective (1.6) charges that precompensation at a fixed delivered current.

### Lemma 2.3. Uniform tail witness

If $I=L+R$, where $L$ has zero mean and degree at most $N$, and $\|R\|_\infty\le d$, then


$$
M_I\le Nm_I+(N+1)d. \tag{2.3}
$$


**Proof.** The extrema satisfy $\max  L\ge M_I-d$ and $-\min  L\le m_I+d$. If $L$ is nonzero, Proposition 2.1 gives the result; if it vanishes, $M_I\le d$ is sufficient. ∎

This witness will also control the effect of arbitrarily many modes above a cutoff. It is not used as a numerical substitute for their exact absence.

## 3. Exact sampling bounds and constructive upper bounds

### Theorem 3.1. Aliased-mode lower bound

For every integer $q\ge 1$ satisfying $q-1< r$, define


$$
S_{q,s}=\sum_{\ell\ge1}(\ell q)^{-2s}e^{-2t(\ell q)^\alpha}.
$$


Then


$$
\boxed{\quad
C_s(r)\ge L_{q,s}(r):=
\frac{(r-q+1)^2}{2q^2r^2S_{q,s}}.
\quad} \tag{3.1}
$$


For $\alpha \ge 1$, the entirely explicit consequence is


$$
C_s(r)\ge
\frac{(r-q+1)^2q^{2s-2}}{2r^2}
e^{2tq^\alpha}\bigl(1-e^{-2tq^\alpha}\bigr). \tag{3.2}
$$


**Proof.** Rotate a feasible output so that $I(0)=1$. Its mean on the $q$ equally spaced phases obeys


$$
Z_q:=\frac1q\sum_{j=0}^{q-1}I(2\pi j/q)
\ge\frac1q\left(1-\frac{q-1}{r}\right)
=\frac{r-q+1}{qr}>0. \tag{3.3}
$$


Uniform absolute Fourier convergence and root-of-unity cancellation give


$$
Z_q=\sum_{\ell\ge1}e^{-t(\ell q)^\alpha}A_{\ell q}. \tag{3.4}
$$


After the rotation, the sine terms vanish in this grid average; they remain part of the input resource. Weighted Cauchy–Schwarz therefore gives


$$
Z_q^2\le
\left(\sum_{\ell\ge1}(\ell q)^{2s}A_{\ell q}^2\right)S_{q,s}
\le2P_s(J)S_{q,s}.
$$


Together with (3.3), this proves (3.1) for every feasible input and hence for the infimum. If $\alpha \ge 1$, then $\ell ^\alpha \ge \ell$ and $\ell ^{-2s}\le 1$, so


$$
S_{q,s}\le
q^{-2s}\sum_{\ell\ge1}e^{-2tq^\alpha\ell}
=\frac{q^{-2s}e^{-2tq^\alpha}}{1-e^{-2tq^\alpha}},
$$


proving (3.2). ∎

The bound is valid for $q=1$, including $r=1$. At a fixed $r$, it can be maximized over all admissible integers. The choice $q=\lfloor r\rfloor$ has numerator $r-q+1\in [1,2)$; the choice $q=\lceil r\rceil$ is also valid away from integers but has a small numerator immediately above an integer. Both choices will matter in Section 5.

### Theorem 3.2. Fejér precompensation upper bound

For any integer $N\ge r$, set


$$
U_{s,N}:=\frac2{N^2}\sum_{k=1}^{N}k^{2s}
\left(1-\frac{k}{N+1}\right)^2e^{2tk^\alpha}.
$$


Then


$$
\boxed{\quad C_s(r)\le U_{s,N}.\quad} \tag{3.5}
$$


**Proof.** The target output $I_N=(F_N-1)/N$ has maximum one and minimum $-1/N\ge -1/r$. Choose the finite input


$$
J_N(\phi)=\frac2N\sum_{k=1}^{N}
\left(1-\frac{k}{N+1}\right)e^{tk^\alpha}\cos k\phi. \tag{3.6}
$$


Its output is exactly $I_N$, and (1.1) gives $P_s(J_N)=U_{s,N}$. ∎

Equations (3.1) and (3.5) show $0< C_s(r)<\infty$ for every finite $r$. The upper expression is the exact cost of the stated construction; it is not asserted to equal the finite-$r$ optimum. If the degree is fixed at $N$ and the output saturates the finite-harmonic efficiency cap with maximum one, Proposition 2.1 forces precisely this output and its translated inverse-filtered input. This restricted uniqueness does not assert optimality over all infinite-spectrum inputs.

### Lemma 3.3. Independent cutoff lower bound

For every integer $1\le N< r$,


$$
C_s(r)\ge
\frac{(1-N/r)^2}
{2(N+1)^2\displaystyle\sum_{k>N}k^{-2s}e^{-2tk^\alpha}}. \tag{3.7}
$$


**Proof.** The output tail satisfies


$$
\|I-I_{\le N}\|_\infty\le
\sqrt{2P_s(J)\sum_{k>N}k^{-2s}e^{-2tk^\alpha}}. \tag{3.8}
$$


Lemma 2.3 and the output constraints force the same tail norm to be at least $(1-N/r)/(N+1)$. Squaring proves (3.7). ∎

The sampling bound is generally sharper. The cutoff argument is retained because it proves that an arbitrarily small but nonzero high-frequency tail cannot be discarded in a saturation argument; Section 6 uses (3.8) quantitatively.

## 4. The sharp logarithmic resource law

### Lemma 4.1. First-alias dominance

For every fixed $t>0$, $\alpha >0$, and $s\in\{0,1\}$,


$$
S_{q,s}=q^{-2s}e^{-2tq^\alpha}(1+o(1)),\qquad q\to\infty. \tag{4.1}
$$


**Proof.** Divide by the first summand. The remaining terms are


$$
\ell^{-2s}\exp\{-2tq^\alpha(\ell^\alpha-1)\},\qquad\ell\ge2.
$$


They converge individually to zero and, for $q\ge 1$, are dominated by the summable sequence $\ell ^{-2s}\exp {-2t(\ell ^\alpha -1)}$. Dominated convergence for series proves (4.1). ∎

### Theorem 4.2. Sharp exponent over all input waveforms

For each fixed $t>0$, $\alpha >0$, and $s\in\{0,1\}$,


$$
\boxed{\displaystyle
\lim_{r\to\infty}\frac{\log C_s(r)}{r^\alpha}=2t.} \tag{4.2}
$$


**Proof.** Put $q=\lfloor r\rfloor$. Then $q/r\to 1$ and $1\le r-q+1<2$. Theorem 3.1 and Lemma 4.1 yield


$$
\log C_s(r)\ge2tq^\alpha+O(\log r),
$$


where the polynomial factors in (3.1) contribute only logarithms. This gives the lower limit $2t$. For the upper limit, use $N=\lceil r\rceil$ in (3.5). Since every coefficient factor is at most one,


$$
U_{s,N}\le2N^{2s-1}e^{2tN^\alpha}.
$$


Now $N/r\to 1$ and $\log  r/r^\alpha \to 0$, proving the matching upper limit. ∎

The theorem has no bandwidth assumption. The lower bound applies to any finite-resource infinite series; the upper bound is an actual finite input. All asymptotic parameters except $r$ are fixed. In particular, (4.2) does not assert a uniform limit as $t\downarrow 0$ or $\alpha \downarrow 0$.

### Corollary 4.3. Efficiency and delivered-current gain

For a target efficiency $\eta$, set $r=(1+\eta )/(1-\eta )$. Gaussian and Poisson averaging give, respectively,


$$
\log C_{t,2,s}(r)\sim\frac{8t}{(1-\eta)^2},\qquad
\log C_{t,1,s}(r)\sim\frac{4t}{1-\eta},\qquad\eta\uparrow1. \tag{4.3}
$$


Let $G_s(r)$ be the supremum of the delivered positive maximum divided by $\sqrt{P_s(J)}$ among inputs whose output ratio is at least $r$. Homogeneity gives


$$
G_s(r)=C_s(r)^{-1/2},\qquad
\lim_{r\to\infty}\frac{\log G_s(r)}{r^\alpha}=-t. \tag{4.4}
$$


**Proof.** Substitute (1.5) in (4.2). Rescaling each nonzero feasible output to maximum one proves the gain identity even if an infimum is not attained. ∎

## 5. Between integer ratios: activation of the next harmonic

The leading exponent suppresses the behavior inside each interval between consecutive integer ratios. The next theorem resolves that behavior by two explicitly comparable scales.

For $r\ge 2$, adopt the endpoint convention


$$
m=\lceil r\rceil-1,\quad \delta=r-m\in(0,1],\quad n=m+1,
$$


so an integer $r$ is represented by $m=r-1, \delta =1$. Put


$$
\mathcal A_s(r)=r^{2s-4}
\left[e^{2tm^\alpha}+\delta^2e^{2tn^\alpha}\right],\quad
\kappa(t)=1-e^{-2t},\quad
H(t)=\frac{1+e^{-2t}}{(1-e^{-2t})^3}. \tag{5.1}
$$


### Theorem 5.1. Uniform two-scale comparison

For $t>0$, $\alpha \ge 1$, $s\in\{0,1\}$, and every real $r\ge 2$,


$$
\boxed{\quad
\frac{\kappa(t)}{16}\mathcal A_s(r)
\le C_s(r)\le64H(t)\mathcal A_s(r).
\quad} \tag{5.2}
$$


The constants are explicit but not optimal.

**Lower bound.** Apply (3.2) with $q=m$ and $q=n$. The respective numerator factors $r-q+1$ are $1+\delta$ and $\delta$. Since $m\ge r/2$, $r\le n\le 2r$, and $s$ is zero or one,


$$
q^{2s-2}/r^2\ge r^{2s-4}/4,
\qquad 1-e^{-2tq^\alpha}\ge\kappa(t).
$$


It follows separately that


$$
C_s(r)\ge\frac{\kappa(t)}8r^{2s-4}e^{2tm^\alpha},\qquad
C_s(r)\ge\frac{\kappa(t)}8r^{2s-4}\delta^2e^{2tn^\alpha}.
$$


The maximum of these bounds is at least half their sum.

**Upper bound.** The nonnegative polynomial


$$
P=(1-\delta)F_m+\delta F_n
$$


has mean one and maximum $r+1$ at zero. Therefore $I=(P-1)/r$ is feasible. Write $I_k=(F_k-1)/k$ and


$$
I=(1-\theta)I_m+\theta I_n,\qquad
\theta=\frac{n\delta}{r},\quad
1-\theta=\frac{m(1-\delta)}r.
$$


Both weights are nonnegative. The Hilbert norm triangle inequality for the two inverse-filtered inputs gives the sharper, directly computable upper certificate


$$
C_s(r)\le
\left[(1-\theta)\sqrt{U_{s,m}}+\theta\sqrt{U_{s,n}}\right]^2. \tag{5.3}
$$


For any integer $k\ge 1$, use $k^\alpha -j^\alpha \ge k-j$, valid for $\alpha \ge 1$ and $1\le j\le k$, to obtain


$$
\begin{aligned}
U_{s,k}
&\le2k^{2s-4}e^{2tk^\alpha}
\sum_{h\ge0}(h+1)^2e^{-2th}\\
&=2H(t)k^{2s-4}e^{2tk^\alpha}. \tag{5.4}
\end{aligned}
$$


Because $m\ge r/2$, $n\ge r$, and $\theta \le 2\delta$, (5.3) and $(a+b)^2\le 2a^2+2b^2$ imply


$$
C_s(r)\le64H(t)r^{2s-4}e^{2tm^\alpha}
+16H(t)r^{2s-4}\delta^2e^{2tn^\alpha},
$$


which proves the upper side of (5.2). ∎

The two terms in (5.1) are equal at


$$
\delta_*(m)=\exp\{-t[(m+1)^\alpha-m^\alpha]\}. \tag{5.5}
$$


For $\delta/\delta_*\to0$, the old harmonic scale dominates; for $\delta/\delta_*\to\infty$, the new-harmonic term dominates. Under Gaussian averaging this width is $\exp {-t(2m+1)}$, while under Poisson averaging it is $\exp (-t)$. The phrase *activation scale* refers to the dominance change in the proven two-term comparison. It does not assert a discontinuity in $C_s$, an exact finite-parameter optimizer, or an exact phase-transition point. The comparison remains valid arbitrarily close to integer ratios.

## 6. Exact leading constant at integer ratios

The alias lower bound and a Fejér upper construction already give the correct exponential and polynomial scales at integer $r=n$, but leave an asymptotic factor of four. Controlling the highest coefficient of an almost extremal nonnegative polynomial closes this gap.

### Lemma 6.1. Highest coefficient near the Fejér maximum

Let $P\ge 0$ be a real trigonometric polynomial of degree at most $n$, with mean one, and suppose


$$
P(0)\ge n+1-d,\qquad 0\le d<1/2.
$$


Then


$$
|\widehat P_n|\ge
\frac{(1-\sqrt{2d})^2}{n+1}. \tag{6.1}
$$


**Proof.** Factor $P=|\sum _{j=0}^n c_je^{ij\phi }|^2$ by Fejér–Riesz and normalize $\sum |c_j|^2=1$. Multiply the coefficient vector by a common phase so that $\sum c_j=\sqrt{P(0)}\ge0$, and let $v=(1,\ldots,1)/\sqrt{n+1}$. Then


$$
\|c-v\|_2^2
=2-2\sqrt{P(0)/(n+1)}
\le\frac{2d}{n+1},
$$


where $1-\sqrt{1-x}\le x$ for $0\le x\le 1$. Each endpoint coefficient therefore has magnitude at least $(1-\sqrt{2d})/\sqrt{n+1}$. Since $\widehat P_n=c_n\overline{c_0}$, their product proves (6.1). ∎

The constant in this finite-deficit estimate is not asserted optimal. Its sharp limiting coefficient as $d\to 0$ is sufficient for the following theorem.

### Theorem 6.2. Exact integer-ratio asymptotic

For fixed $t>0$, $\alpha >1$, and $s\in\{0,1\}$,


$$
\boxed{\quad
C_s(n)\sim2n^{2s-4}e^{2tn^\alpha},
\qquad n\to\infty,\quad n\in\mathbb N.
\quad} \tag{6.2}
$$


This statement is not asserted for $\alpha =1$.

**Upper estimate.** The top-frequency term in $U_{s,n}$ is


$$
b_{s,n}=\frac{2n^{2s-2}}{(n+1)^2}e^{2tn^\alpha}.
$$


For $k< n$, the ratio of the $k$th term to this term is at most
$n^2 \exp {-2t[n^\alpha -(n-1)^\alpha ]}$. Summing gives a bound by $n^3$ times this exponential. Since $n^\alpha -(n-1)^\alpha \sim \alpha n^{\alpha -1}$ and $\alpha >1$, the ratio tends to zero. Hence


$$
U_{s,n}\sim b_{s,n}\sim2n^{2s-4}e^{2tn^\alpha}. \tag{6.3}
$$


**Lower estimate including arbitrary infinite tails.** It is enough to consider feasible inputs with $P_s(J)\le U_{s,n}$; inputs with larger resource already satisfy the desired lower asymptotic by (6.3). Define


$$
T_{n,s}=\sum_{k>n}k^{-2s}e^{-2tk^\alpha},\qquad
\epsilon_n=\sqrt{2U_{s,n}T_{n,s}}.
$$


Convexity of $x\mapsto x^\alpha$ gives


$$
T_{n,s}\le
\frac{(n+1)^{-2s}e^{-2t(n+1)^\alpha}}
{1-e^{-2t[(n+2)^\alpha-(n+1)^\alpha]}}.
$$


Together with (6.3), this implies


$$
\epsilon_n=O\!\left(n^{-2}
e^{-t[(n+1)^\alpha-n^\alpha]}\right). \tag{6.4}
$$


By (3.8), $\|I-I_{\le n}\|_\infty\le\epsilon_n$. Rotate a maximum to zero and form


$$
\widetilde P_n=
\frac{1+nI_{\le n}+n\epsilon_n}{1+n\epsilon_n}.
$$


Since $I\ge -1/n$, this is a nonnegative degree-$n$ trigonometric polynomial of mean one. At zero,


$$
\widetilde P_n(0)\ge\frac{n+1}{1+n\epsilon_n}
=n+1-d_n,\qquad
d_n=\frac{n(n+1)\epsilon_n}{1+n\epsilon_n}\longrightarrow0. \tag{6.5}
$$


Lemma 6.1 gives $|\widehat{\widetilde P_n}_n|\ge(1-o(1))/(n+1)$. Since its highest coefficient is


$$
\widehat{\widetilde P_n}_n
=\frac{n\widehat I_n}{1+n\epsilon_n},
$$


the input's $n$th frequency alone costs


$$
\begin{aligned}
P_s(J)
&\ge2n^{2s}e^{2tn^\alpha}|\widehat I_n|^2\\
&\ge(2-o(1))n^{2s-4}e^{2tn^\alpha}.
\end{aligned}
$$


The error is uniform over the considered inputs because it depends only on $U_{s,n}$ and the fixed parameters. Combining with (6.3) proves (6.2). ∎

The proof shows why an infinite output tail cannot evade the highest-harmonic cost: a tail compatible with the constructive resource upper bound is too small to destroy the almost saturated positive-polynomial structure. This conclusion is stronger than simply observing that the inverse of one chosen finite-bandwidth design is expensive.

## 7. Physical scope and relation to earlier results

### 7.1. What is averaged and what is measured

The observable is a phase-resolved mean current. A nominal phase is externally controlled, an independent additive phase displacement with a fixed distribution is applied, and the current is averaged at that nominal phase. Its two extrema define the ratio in (1.5). This procedure is compatible with phase-biased CPR readout in principle [4,5], but a device-specific measurement model is still needed. In particular, direct harmonic measurements can be sensitive to the phase motion of a reference junction [5]. Such phase motion must be included in the calibration; it is not automatically independent noise of the form (1.4).

The lower bounds require the same jitter law for every admissible input waveform and every nominal phase. If engineering the CPR also changes the phase distribution, the family of kernels must be characterized separately. If noise changes occupation, temperature, a metastable branch, or the instantaneous current law, scalar convolution does not describe those effects. Switching and retrapping measurements likewise require a dynamical model. Generalized RCSJ theory treats the phase as a dynamical variable coupled to dissipation and Langevin current [8]; a prescribed independent convolution is not a replacement for that theory. No equivalence between switching critical currents and the extrema studied here is assumed.

The phase coordinate and its period must remain fixed in a comparison. If a physical control coordinate $\Theta$ has a fixed period $T_\Theta$, set $\phi=2\pi\Theta/T_\Theta$. Gaussian displacement with standard deviation $\sigma_\Theta$ then gives


$$
t=\frac12\left(\frac{2\pi\sigma_\Theta}{T_\Theta}\right)^2. \tag{7.1}
$$


Allowing $T_\Theta$ to increase with the proposed design changes $t$ and is outside a fixed-parameter limit in Theorem 4.2. This distinction matters for series arrays: the Fourier variable in the zero-vortex branch construction of Haenel and Can is the single-junction phase of a selected arm, while the total phase across that arm contains its junction-count factor [2, Eqs. (8)–(10)]. Their synthesis proposal is therefore a useful comparison for harmonic engineering, but is not by itself an implementation of the fixed terminal-phase noise model used here.

### 7.2. What is constrained by the current resources

The zero-mean condition permits a periodic antiderivative of the CPR and excludes a freely added DC current. It is a necessary equilibrium compatibility condition, not a sufficient microscopic realizability theorem. The optimization class deliberately relaxes all device constraints except those explicitly stated. Consequently each lower bound remains necessary for any narrower device family satisfying these assumptions. A constructive upper bound is an upper bound in the mathematical CPR class; implementing that waveform in a particular circuit requires additional work.

The two resources answer different questions. $P_0$ measures the mean-square bare current over phase, and $P_1$ measures its mean-square derivative with respect to the chosen phase coordinate. Neither quantity is identified with dissipative power, junction count, fabrication area, total Josephson energy, or a bound on every individual harmonic. Theorems 4.2–6.2 establish what these explicitly defined current resources must do, and do not infer one of those other budgets without an additional relation.

### 7.3. Difference from the nearest physical constructions and bounds

Seoane Souto, Leijnse, and Schrade show how harmonic interference produces a Josephson diode and how adding interferometer elements can improve its efficiency [1]. Haenel and Can give triangular harmonic amplitudes producing the Fejér profile and the efficiency $(N-1)/(N+1)$ [2]. These are the relevant construction precedents. The present results do not claim that profile, harmonic interference, or approach to unit efficiency as new. They ask what resource every possible waveform must pay after a fixed nonzero attenuation, while retaining a specified output current.

Bozkurt, Brookman, Fatemi, and Akhmerov formulate a double-Fourier design method for a two-terminal parallel array whose arms each contain two series junctions [7]. Their construction already uses discrete Fourier division to obtain branch strengths, regularizes the desired waveform, and studies junction-strength fabrication disorder. Those synthesis and robustness ideas are not claimed here. The distinction is a fixed external convolution and a universal optimum over every bare bounded CPR at a fixed delivered current, rather than optimization of a chosen array's fabrication parameters. In particular, a manufacturing variation of branch strengths is not the common additive phase average in (1.4).

Hosur studies restrictions on perfect equilibrium superconducting diodes and derives finite-harmonic restrictions using Remez-type bounds, with further discussion of Fourier regularity [3, Appendix B]. Our sampling inequality addresses a different quantitative question: its denominator is the known attenuation of all aliased input modes, and it bounds their required norm at a fixed delivered amplitude. The mathematical targets are the all-input inverse-filtering cost, its noninteger activation scale, and its exact integer asymptotic coefficients. These conclusions cannot be obtained by evaluating the expense of one selected waveform alone, because arbitrary infinite spectra are admitted in the lower bounds.

No statement here is a claim of experimental verification or of an exhaustive uniqueness-of-priority search. The results are conditional mathematical bounds for the specified phase-averaged observable, with the cited physical papers delimiting their connection to Josephson rectification.

## 8. Bare peak-current capacity and a measurable necessary condition

The quadratic resources are mathematically useful, but a bound on the largest bare current has a more direct connection to a component current budget. This section changes the resource while retaining the same output observable and normalization.

### 8.1. Definition and a direct finite bound

For real, zero-mean, essentially bounded periodic inputs, define


$$
B(r)=B_{t,\alpha}(r)
=\inf\left\{\|J\|_\infty:
\max_\phi K_{t,\alpha}J(\phi)=1,\quad
K_{t,\alpha}J(\phi)\ge-1/r\ \text{for all }\phi\right\}. \tag{8.1}
$$


Here the input norm is the essential supremum. Every such input belongs to the $s=0$ Fourier class, so the output remains smooth. A physical output maximum $I_0$ requires a bare peak-current norm of at least $I_0B(r)$. For the probability kernels explicitly given in Section 1, averaging is a contraction on bounded functions and hence $B(r)\ge1$. This additional observation is not assumed for every abstract multiplier family.

### Theorem 8.1. Peak-current alias bound

For every integer $q\ge1$ with $q-1< r$,


$$
\boxed{\quad
B(r)\ge
\frac{\pi(r-q+1)}
{4qr\displaystyle\sum_{\ell\ge1}e^{-t(\ell q)^\alpha}}.
\quad} \tag{8.2}
$$


For $\alpha\ge1$,


$$
\boxed{\quad
B(r)\ge\frac{\pi(r-q+1)}{4qr}
\left(e^{tq^\alpha}-1\right).
\quad} \tag{8.3}
$$


**Proof.** If $J$ is real and bounded, each complex Fourier coefficient satisfies


$$
|\widehat J_k|\le\frac2\pi\|J\|_\infty. \tag{8.4}
$$


Choose a phase that makes the coefficient real and nonnegative, and integrate $J$ against the corresponding cosine. The normalized integral of the absolute value of that cosine is $2/\pi$. Thus each real cosine coefficient in any phase origin obeys $|A_k|\le4\|J\|_\infty/\pi$. At an output maximum, the same grid average as (3.3)–(3.4) gives


$$
\frac{r-q+1}{qr}
\le Z_q
\le\frac4\pi\|J\|_\infty
\sum_{\ell\ge1}e^{-t(\ell q)^\alpha}.
$$


This proves (8.2). For $\alpha\ge1$, the sum is at most $(e^{tq^\alpha}-1)^{-1}$, proving (8.3). ∎

The coefficient estimate is valid for all bounded real inputs, including those whose Fourier series does not converge pointwise before filtering. The absolute output convergence justifies the alias identity.

### 8.2. Constructive bound and sharp exponent

The input $J_N$ in (3.6) has positive cosine coefficients. Its essential supremum is therefore its value at zero:


$$
V_N:=\|J_N\|_\infty
=\frac2N\sum_{k=1}^N\left(1-\frac{k}{N+1}\right)e^{tk^\alpha}.
$$


Consequently,


$$
\sqrt{C_0(r)}\le B(r)\le V_{\lceil r\rceil}. \tag{8.5}
$$


The first inequality follows from $P_0(J)\le\|J\|_\infty^2$. The positive coefficients of $V_N$ sum to one before attenuation is inverted, so $V_N\le e^{tN^\alpha}$. Theorem 4.2 and (8.5) therefore imply, for all fixed $t>0$ and $\alpha>0$,


$$
\boxed{\displaystyle
\lim_{r\to\infty}\frac{\log B(r)}{r^\alpha}=t.} \tag{8.6}
$$


At a fixed target, (8.2) and the finite sum $V_N$ give necessary and sufficient mathematical budget certificates without replacing them by their asymptotic limits.

For comparison at exactly zero jitter, define $B_{0,\alpha}(r)$ on real, zero-mean $L^\infty$ equivalence classes with $K_{0,\alpha}$ the identity, using the constraints $\operatorname{ess\,sup}J=1$ and $\operatorname{ess\,inf}J\ge-1/r$. For positive $t$, these essential extrema agree with the pointwise extrema of the continuous output in (8.1). With this zero-jitter convention, $B_{0,\alpha}(r)=1$ for every finite $r\ge1$: the essential supremum constraint gives the lower bound one, while $I_N=(F_N-1)/N$, with $N\ge r$, is a feasible input of norm exactly one. Equation (8.6) concerns each fixed positive $t$, and does not interchange that limit with $t\downarrow0$.

### Theorem 8.2. Noninteger peak-current activation

Use $m,\delta,n$ from Section 5 and let


$$
\mathcal D(r)=r^{-2}\left[e^{tm^\alpha}+\delta e^{tn^\alpha}\right].
$$


For $t>0$, $\alpha\ge1$, and $r\ge2$,


$$
\boxed{\quad
\frac{\pi(1-e^{-t})}{16}\mathcal D(r)
\le B(r)\le\frac4{(1-e^{-t})^2}\mathcal D(r).
\quad} \tag{8.7}
$$


**Proof.** Apply (8.3) with $q=m$ and $q=n$. Since $m\le r$, $n\le2r$, and $e^{tq^\alpha}-1\ge(1-e^{-t})e^{tq^\alpha}$, these two bounds give separately


$$
B(r)\ge\frac{\pi(1-e^{-t})}{4r^2}e^{tm^\alpha},\qquad
B(r)\ge\frac{\pi(1-e^{-t})}{8r^2}\delta e^{tn^\alpha}.
$$


Taking half their sum after weakening the first constant proves the lower bound. For the upper bound, the same geometric estimate as in (5.4), now with a single power of the coefficient, gives


$$
V_k\le\frac{2k^{-2}e^{tk^\alpha}}{(1-e^{-t})^2}.
$$


The mixture used in Section 5 has input norm at most


$$
\frac{m(1-\delta)}rV_m+\frac{n\delta}rV_n
\le\frac2{r(1-e^{-t})^2}
\left[\frac{1-\delta}{m}e^{tm^\alpha}
+\frac\delta n e^{tn^\alpha}\right].
$$


Use $m\ge r/2$ and $n\ge r$ to obtain the upper side of (8.7). ∎

The two terms in $\mathcal D$ have the same crossover width (5.5) as the quadratic resource. The inequalities are uniform arbitrarily close to an integer; their constants do not depend on the fractional part of $r$.

### 8.3. Aggregate branch-current implication

For a parallel-branch CPR sum of the type used in supercurrent-interferometer models [1], absorb the fixed flux-induced phase offsets into the branch functions. Suppose the specified circuit has a zero-mean bare terminal current, in the fixed phase coordinate,


$$
J_{\mathrm{phys}}(\phi)=\sum_{j=1}^{N_b}J_j(\phi),\qquad
|J_j(\phi)|\le b_j\quad\text{for all }\phi,
$$


and the same common terminal phase displacement acts on these fixed branch laws. Then $\|J_{\mathrm{phys}}\|_\infty\le\sum_jb_j$. If its phase-averaged output has positive maximum $I_0$ and ratio at least $r$, a necessary condition is


$$
\boxed{\quad
\frac{\sum_jb_j}{I_0}\ge B(r)
\ge\frac{\pi(r-q+1)}{4qr}
\left(e^{tq^\alpha}-1\right),
\quad q-1< r,\quad\alpha\ge1.
\quad} \tag{8.8}
$$


The branch bounds must be independently valid over the phase range in question. This implication does not infer individual branch capacities from the total current, or count a junction more than once merely because its CPR contains several harmonics. Internal dynamics, independent branch noises, and changes of the phase coordinate require their own models.

For a purely illustrative finite-parameter example, take Gaussian phase jitter of standard deviation $0.1$ radian in the fixed normalized phase coordinate, so $t=0.005$, and target efficiency $\eta=0.98$, so $r=99$. Choosing $q=99$ in (8.8) gives


$$
\frac{\sum_jb_j}{I_0}
\ge\frac\pi{4\cdot99^2}\left(e^{0.005\cdot99^2}-1\right)
>1.5\times10^{17}. \tag{8.9}
$$


This is an evaluation of a finite necessary inequality, not a reported device measurement or an extrapolation of the exact asymptotic constant. A measured jitter distribution and a calibrated phase-biased readout would be needed before assigning this numerical obstruction to a particular circuit. Conversely, a circuit outside the convolution assumptions is not ruled out by (8.9).

## 9. The exact peak-current constant and finite analytic inputs

Inverse-filtering the Fejér profile has peak current $V_n\sim2n^{-2}e^{tn^\alpha}$ when $\alpha>1$. Allowing higher input harmonics improves the constant. These harmonics reshape the bare current but are suppressed so strongly at the output that a controlled positive margin preserves the required ratio.

### Theorem 9.1. Exact integer peak-current asymptotic

For fixed $t>0$ and $\alpha>1$,


$$
\boxed{\quad
B(n)\sim\frac\pi2 n^{-2}e^{tn^\alpha},
\qquad n\to\infty,\quad n\in\mathbb N.
\quad} \tag{9.1}
$$


The same asymptotic upper bound can be achieved with real, zero-mean trigonometric polynomials of degree at most $n^3$. In particular, real analytic inputs suffice. No simultaneous bound on their derivative resource is asserted.

**Lower bound.** The top term in $V_n$ dominates just as in (6.3), with $t$ replacing $2t$, giving


$$
V_n\sim2n^{-2}e^{tn^\alpha}. \tag{9.2}
$$


It is enough to consider feasible inputs with $\|J\|_\infty\le V_n$, since larger norms already exceed the proposed limiting constant. The elementary coefficient bound $|\widehat J_k|\le\|J\|_\infty$ gives


$$
\|I-I_{\le n}\|_\infty
\le2V_n\sum_{k>n}e^{-tk^\alpha}
=:\epsilon_n
=O\!\left(n^{-2}e^{-t[(n+1)^\alpha-n^\alpha]}\right). \tag{9.3}
$$


Here the tail is bounded by its first term times a geometric sum, using increasing gaps of $k^\alpha$. Rotate a maximum to zero and form $(1+nI_{\le n}+n\epsilon_n)/(1+n\epsilon_n)$ exactly as in Section 6. Its deficit from the Fejér maximum is at most $n(n+1)\epsilon_n/(1+n\epsilon_n)=o(1)$. Lemma 6.1 therefore forces


$$
|\widehat I_n|\ge(1-o(1))n^{-2}.
$$


The sharper real-input coefficient inequality (8.4), now applied to this forced harmonic, yields


$$
\|J\|_\infty
\ge\frac\pi2|\widehat J_n|
=\frac\pi2e^{tn^\alpha}|\widehat I_n|
\ge\left(\frac\pi2-o(1)\right)n^{-2}e^{tn^\alpha}. \tag{9.4}
$$


The estimates are uniform over the inputs under consideration.

### Lemma 9.2. Finite analytic reshaping of one cosine

For an integer $p\ge1$, define the real trigonometric polynomial


$$
W_p(x)=\sum_{\substack{1\le h\le p\\h\ \mathrm{odd}}}
(-1)^{(h-1)/2}\frac{p+1-h}{ph}\cos(hx). \tag{9.5}
$$


It has zero mean, first cosine coefficient one, only odd harmonics, and


$$
\|W_p\|_\infty\le\frac\pi4\left(1+\frac1p\right). \tag{9.6}
$$


**Proof.** Direct integration gives the cosine coefficients of $\operatorname{sgn}(\cos x)$: they vanish at even indices, and at an odd index $h$ equal $(4/\pi)(-1)^{(h-1)/2}/h$. With normalized periodic convolution,


$$
W_p=\frac\pi4\frac{p+1}{p}
\left(F_p*\operatorname{sgn}(\cos\cdot)\right).
$$


Since $F_p\ge0$ and has mean one, convolution with it does not increase the essential supremum. Its Fourier multipliers are $1-|h|/(p+1)$ for $|h|\le p$, which gives (9.5), the first coefficient one, and (9.6). The sign function is only an intermediate device in this proof; $W_p$ is a finite real analytic polynomial. ∎

**Upper bound in Theorem 9.1.** Put


$$
\Delta_n=(n+1)^\alpha-n^\alpha,\qquad
\varepsilon_n=e^{-2t\Delta_n},\qquad p=n^2.
$$


First choose a target with a small reverse-current margin:


$$
I_n^*(\phi)=
\frac{(1-\varepsilon_n)F_n(\phi)
+\varepsilon_nF_{n+1}(\phi)-1}{n+\varepsilon_n}.
\tag{9.7}
$$


This target has maximum one, mean zero, and minimum at least $-1/(n+\varepsilon_n)$. Let $J_n^*=K_{t,\alpha}^{-1}I_n^*$, a finite trigonometric polynomial. Its frequency-$n$ cosine coefficient is


$$
A_n=\frac{2e^{tn^\alpha}}{n+\varepsilon_n}
\left(\frac{1-\varepsilon_n}{n+1}
+\frac{2\varepsilon_n}{n+2}\right)
\sim2n^{-2}e^{tn^\alpha}. \tag{9.8}
$$


Replace that one cosine by its finite reshaping:


$$
\widetilde J_n(\phi)=J_n^*(\phi)-A_n\cos(n\phi)
+A_nW_{n^2}(n\phi),\qquad
\widetilde I_n=K_{t,\alpha}\widetilde J_n.
$$


The frequency-$n$ coefficient is preserved. The new modes are odd multiples $3n,5n,\ldots$, and their coefficients in $W_p$ have magnitude at most one. Consequently,


$$
E_n:=\|\widetilde I_n-I_n^*\|_\infty
\le A_n\sum_{j\ge1}e^{-t((2j+1)n)^\alpha}
=O\!\left(n^{-2}e^{-t[(3n)^\alpha-n^\alpha]}\right)
=o(\varepsilon_n/n^2). \tag{9.9}
$$


Let $M_n=\max\widetilde I_n$. Then $1-E_n\le M_n\le1+E_n$, and normalizing by this *actual* maximum is feasible provided


$$
E_n\le\frac{\varepsilon_n}{(n+1)(n+\varepsilon_n)}. \tag{9.10}
$$


Indeed,


$$
\frac{\widetilde I_n}{M_n}
\ge-\frac{1/(n+\varepsilon_n)+E_n}{1-E_n}
\ge-\frac1n,
$$


where the second inequality is equivalent to (9.10). Equation (9.9) ensures it for all sufficiently large $n$, and the normalized maximum is exactly one.

It remains to bound the bare input norm. The sum of the inverse-filtered coefficients below $n$ is at most $2e^{t(n-1)^\alpha}=o(A_n)$. The sole coefficient at $n+1$ is


$$
\frac{2\varepsilon_n}{(n+\varepsilon_n)(n+2)}e^{t(n+1)^\alpha}
=o(A_n),
$$


because $\varepsilon_ne^{t\Delta_n}=e^{-t\Delta_n}\to0$. Applying (9.6) to the dominant replacement gives


$$
\|\widetilde J_n\|_\infty
\le\frac\pi4(1+n^{-2})A_n+o(A_n).
$$


Finally $M_n=1+o(1)$, so division by $M_n$ yields a feasible input of norm at most $(\pi/2+o(1))n^{-2}e^{tn^\alpha}$. Its degree is at most $\max(n+1,n\cdot n^2)=n^3$ for $n\ge2$. This proves Theorem 9.1. ∎

### Proposition 9.3. A finite clipping certificate

The same construction yields a fully finite certificate without a large-$n$ assumption. Choose an integer $N\ge r$, $0<\varepsilon\le1$, and an integer $p\ge1$. Let


$$
A_k=\frac{2e^{tk^\alpha}}{N+\varepsilon}
\left[(1-\varepsilon)\left(1-\frac{k}{N+1}\right)
\mathbf1_{k\le N}
+\varepsilon\left(1-\frac{k}{N+2}\right)\mathbf1_{k\le N+1}\right]
\quad(1\le k\le N+1),
$$


and define the finite error bound


$$
E^+=A_N\sum_{\substack{3\le h\le p\\h\ \mathrm{odd}}}
\frac{p+1-h}{ph}e^{-t(hN)^\alpha}.
$$


If


$$
E^+\le\frac{N+\varepsilon-r}{(r+1)(N+\varepsilon)}, \tag{9.11}
$$


then the polynomial obtained by replacing $A_N\cos(N\phi)$ with $A_NW_p(N\phi)$, followed by normalization by its actual output maximum, is feasible for $r$, and


$$
\boxed{\quad
B(r)\le
\frac{(\pi/4)(1+1/p)A_N+
\displaystyle\sum_{\substack{1\le k\le N+1\\k\ne N}}A_k}
{1-E^+}.
\quad} \tag{9.12}
$$


**Proof.** The unperturbed target is (9.7) with $n,\varepsilon_n$ replaced by $N,\varepsilon$. The finite sum bounds its output error term by term. The inequality
$(1/(N+\varepsilon)+E^+)/(1-E^+)\le1/r$ is exactly (9.11), and its right side is below one, so the denominator is positive. The input triangle inequality and (9.6) give (9.12). ∎

When (9.11) does not hold for a chosen set of parameters, the ordinary Fejér certificate $B(r)\le V_{\lceil r\rceil}$ still applies. The finite certificate makes the feasibility margin and the current budget separately inspectable.

The improvement from $2$ to $\pi/2$ uses input frequencies above $n$. It is not a result under an additional bandwidth-$n$ restriction, nor does it optimize the peak current and the derivative resource simultaneously. Every constructed input has a periodic analytic antiderivative; this mathematical compatibility still does not establish its realization by a specific superconducting circuit.

### 9.4. Two exact capacity constants under an input-bandwidth limit

To distinguish current capacity from the extra harmonics used to reduce it, let

$$
B^{\le d}(r)=\inf\left\{\|J\|_\infty:
J\text{ is a real, zero-mean trigonometric polynomial of degree at most }d,
\quad\max K_{t,\alpha}J=1,\quad K_{t,\alpha}J\ge-1/r\right\}.
\tag{9.13}
$$

The bandwidth in this definition constrains the bare input, in the same fixed phase coordinate as before.

### Theorem 9.4. The first two bandwidth regimes

Fix $t>0$ and $\alpha>1$. For integer sequences $d_n$ satisfying the indicated inequalities for all sufficiently large integers $n$,

$$
\boxed{\quad
B^{\le d_n}(n)\sim
\begin{cases}
2n^{-2}e^{tn^\alpha},& n\le d_n<3n,\\[2mm]
\sqrt3\,n^{-2}e^{tn^\alpha},&3n\le d_n<5n.
\end{cases}
\quad} \tag{9.14}
$$

The error estimates are uniform over the bandwidth choices within either regime. In particular, adding input frequencies below $3n$ cannot improve the first leading constant, whereas allowing the frequency $3n$ changes it to $\sqrt3$. These are bandwidth restrictions on the input spectrum, not statements about the number of physical branches.

**Coefficient estimates at restricted bandwidth.** We first establish elementary inequalities for any real trigonometric polynomial $J$. If its $n$th coefficient vanishes, the inequalities below are immediate. Otherwise translate $J$ so that this complex coefficient is real and nonnegative. Translation preserves its norm and degree. Next average over $n$ equally spaced translations and take the part that changes sign under a half-period of the surviving fundamental:

$$
P_nJ(\phi)=\frac1n\sum_{j=0}^{n-1}J(\phi+2\pi j/n),
\qquad
Q_nJ(\phi)=\frac{P_nJ(\phi)-P_nJ(\phi+\pi/n)}2.
\tag{9.15}
$$

Both maps are contractions in the supremum norm. The first retains only multiples of $n$, and the second retains only odd multiples of $n$. Finally replace $Q_nJ$ by its even part, another norm contraction. This preserves its first cosine coefficient $2|\widehat J_n|$.

If $d<3n$, the resulting polynomial is exactly $2|\widehat J_n|\cos(n\phi)$, so

$$
\|J\|_\infty\ge2|\widehat J_n|\qquad(d<3n).
\tag{9.16}
$$

If $d<5n$, it is of the form
$2|\widehat J_n|\cos(n\phi)+a\cos(3n\phi)$. Evaluating at $\phi=\pi/(6n)$, where the third cosine vanishes, gives

$$
\|J\|_\infty\ge\sqrt3\,|\widehat J_n|\qquad(d<5n).
\tag{9.17}
$$

No claim of novelty is attached to these elementary trigonometric coefficient estimates.

**Lower bounds for the filtered capacity.** The degree-$n$ inverse Fejér input is feasible in both regimes and has norm $V_n$. As in Theorem 9.1, it suffices to consider inputs with $\|J\|_\infty\le V_n$; inputs of larger norm already obey the required lower asymptotic because $V_n\sim2n^{-2}e^{tn^\alpha}$. Equation (9.3), the nonnegative normalized cutoff polynomial, and Lemma 6.1 apply to every such input and give the uniform estimate

$$
|\widehat I_n|\ge(1-o(1))n^{-2},
\qquad
|\widehat J_n|=e^{tn^\alpha}|\widehat I_n|.
\tag{9.18}
$$

The deficit used there depends on $V_n,t,\alpha,n$, not on $d_n$. Combining (9.18) with (9.16) or (9.17) proves the respective lower bound in (9.14).

**Matching upper bounds.** For $n\le d_n<3n$, the degree-$n$ Fejér input already gives the upper constant $2$. For the second regime use the same slack target $I_n^*$, inverse input $J_n^*$, and dominant coefficient $A_n$ from (9.7)–(9.8), but replace the dominant cosine by

$$
H(n\phi),\qquad H(x)=\cos x-\frac16\cos(3x).
$$

The elementary identity

$$
H(x)=\frac32 y-\frac23y^3,\qquad y=\cos x,
\qquad\|H\|_\infty=\frac{\sqrt3}2
\tag{9.19}
$$

follows by checking the endpoints $y=\pm1$ and the stationary points $y=\pm\sqrt3/2$. This one-sixth third-harmonic reshaping is a classical waveform tool, also used in modulation theory [9]; the conclusion here is its sharp consequence for the filtered capacity with a bandwidth constraint.

Specifically, set

$$
J_n^{(3)}=J_n^*-A_n\cos(n\phi)+A_nH(n\phi).
$$

For $n\ge2$, its degree is at most $3n$. Its output differs from $I_n^*$ by exactly one harmonic, of norm

$$
E_n^{(3)}=\frac{A_n}{6}e^{-t(3n)^\alpha}
=O\!\left(n^{-2}e^{-t[(3n)^\alpha-n^\alpha]}\right)
=o(\varepsilon_n/n^2).
\tag{9.20}
$$

Thus (9.10) holds for all sufficiently large $n$. Dividing by the actual maximum $M_n^{(3)}=\max K_{t,\alpha}J_n^{(3)}$, which lies in $[1-E_n^{(3)},1+E_n^{(3)}]$, produces a feasible normalized output with ratio at least $n$. The sum of all the remaining input coefficients is $o(A_n)$, by the same estimates below (9.10). Therefore the normalized input norm is at most

$$
\frac{(\sqrt3/2)A_n+o(A_n)}{1-E_n^{(3)}}
=(\sqrt3+o(1))n^{-2}e^{tn^\alpha}.
$$

This construction is admissible for every $d_n\ge3n$, and completes the proof. ∎

Together with Theorem 9.1, the two regimes distinguish the constants $2$, $\sqrt3$, and $\pi/2$. They quantify an initial capacity benefit from allowing additional bare harmonics while leaving the fixed-output and phase-averaging assumptions unchanged. No exact constants for the higher bandwidth regimes, or simultaneous optimum of bandwidth and derivative resource, are asserted.

## References

[1] R. Seoane Souto, M. Leijnse, and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022). [DOI: 10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). [Full author version, including supplementary sections](https://arxiv.org/html/2205.04469v1).

[2] R. Haenel and O. Can, “Superconducting diode from flux biased Josephson junction arrays,” arXiv:2212.02657v1 (2022). [Author record](https://arxiv.org/abs/2212.02657). [Full author PDF](https://arxiv.org/pdf/2212.02657). The source is identified as a preprint; no journal status is inferred.

[3] P. Hosur, “Thermodynamic constraints on perfect equilibrium superconducting diodes,” *Physical Review B* **114**, L020505 (2026). [DOI: 10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d). [Full author version](https://arxiv.org/html/2512.21384v3).

[4] R. Rifkin and B. S. Deaver, Jr., “Current-phase relation and phase-dependent conductance of superconducting point contacts from rf impedance measurements,” *Physical Review B* **13**, 3894 (1976). [DOI: 10.1103/PhysRevB.13.3894](https://doi.org/10.1103/PhysRevB.13.3894).

[5] S. Messelot, N. Aparicio, E. de Seze, E. Eyraud, J. Coraux, K. Watanabe, T. Taniguchi, and J. Renard, “Direct Measurement of a sin(2φ) Current Phase Relation in a Graphene Superconducting Quantum Interference Device,” *Physical Review Letters* **133**, 106001 (2024). [DOI: 10.1103/PhysRevLett.133.106001](https://doi.org/10.1103/PhysRevLett.133.106001). [Author version](https://arxiv.org/abs/2405.13642).

[6] M. A. Dritschel and J. Rovnyak, “The operator Fejér–Riesz theorem,” arXiv:0903.3639 (2009). [Author version](https://arxiv.org/abs/0903.3639). The scalar factorization used here is classical; this reference provides its statement and context.

[7] A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov, “Double-Fourier engineering of Josephson energy-phase relationships applied to diodes,” *SciPost Physics* **15**, 204 (2023). [DOI: 10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). [Final published version hosted by Delft University of Technology](https://repository.tudelft.nl/file/File_711737d9-648c-4410-b316-9ccd457cd9e9). [Author version](https://arxiv.org/abs/2307.04830).

[8] J. F. Steiner, L. Melischek, and F. von Oppen, “Dynamics of Josephson junctions beyond the tunneling limit,” *Physical Review B* **114**, 254515 (2026). [DOI: 10.1103/xw36-4y9p](https://doi.org/10.1103/xw36-4y9p). Published 17 November 2026.

[9] R. Mandrioli, A. Viatkin, M. Hammami, M. Ricco, and G. Grandi, “A Comprehensive AC Current Ripple Analysis and Performance Enhancement via Discontinuous PWM in Three-Phase Four-Leg Grid-Connected Inverters,” *Energies* **13**, 4352 (2020). [DOI: 10.3390/en13174352](https://doi.org/10.3390/en13174352). Equation (8) records the standard one-sixth third-harmonic waveform tool; it does not concern the Josephson capacity problem studied here.


\newpage

# Part II. Finite-parameter frontiers

# Finite-parameter peak capacity: dual certificates, an exact Poisson branch, and bandwidth loss

## F1. Definitions and the scope of the extension

Write $dm=d\theta/(2\pi)$ on the circle. A real even convolution kernel $K$ has mean one and strictly positive Fourier multipliers $\kappa_k$, $k\ge1$. In F2–F5 assume that its Fourier series extends holomorphically to a nonempty strip and that convolution with it is injective on finite signed measures. The family $\kappa_k=e^{-t k^\alpha}$, $t>0,\alpha\ge1$, has these properties. Positivity or unimodality of the kernel is not assumed in those sections. In F6 the kernel is specifically Poisson, $\kappa_k=\rho^k$, $0<\rho<1$.

For every real $r\ge1$, retain the original capacity


$$
B_K(r)=\inf\{\|J\|_\infty:\ \langle J\rangle=0,\ \max(K*J)=1,\ K*J\ge-1/r\}.
$$


All real measurable essentially bounded inputs are allowed. A bandwidth-limited capacity $B_K^{\le d}(r)$ restricts the input to real trigonometric polynomials of degree at most $d$. These are mathematical current resources in a fixed phase coordinate, not junction counts or a claim of microscopic realizability.

Define the compact convex input set


$$
X=\{j\in L^\infty(m;\mathbb R):\|j\|_\infty\le1,\ \langle j\rangle=0\},
$$


and the fixed-reverse-budget response


$$
G(b)=\max\{(K*j)(0):j\in X,\ K*j\ge-b\},\qquad b>0.
\tag{F1}
$$


The support functional of $X$ is


$$
H(f):=\sup_{j\in X}\langle fj\rangle
=\min_{c\in\mathbb R}\langle|f-c|\rangle.
\tag{F2}
$$


Indeed, $\langle fj\rangle=\langle(f-c)j\rangle\le\langle|f-c|\rangle$. Choose a median $c$ of $f$. Set $j=1$ above the median and $j=-1$ below it, and choose a value in $[-1,1]$ on the median level to make its mean zero. This attains equality. For a nonconstant real analytic $f$, each level is finite, the median is unique, and the maximizing $j$ is $\operatorname{sgn}(f-c)$ almost everywhere. The last uniqueness follows from equality in the pointwise bound wherever $f\ne c$.

The convex duality and bang-bang mechanism are standard tools. In particular, minimal harmonic interpolation and minimal-$L^\infty$ heat controls already have such precedents. The results below specialize these tools to the full-circle output floor and retain the precise scope needed for subsequent exact formulas; they do not claim those general principles as new.

## F2. Attainment, an attained dual, and a finite certificate

**Theorem F2.** For every $b>0$, the maximum in (F1) is attained. Moreover,


$$
G(b)=\min_{\mu\in\mathcal M_+(\mathbb T)}
\left\{b\mu(\mathbb T)+H\bigl(K+K*\mu\bigr)\right\}.
\tag{F3}
$$


Here $\mu$ is an ordinary finite positive Borel measure, while convolution of an input uses the normalized measure $m$. In particular, $K=K*\delta_0$. A minimizing measure exists. The primal maximizer $j_b$ is unique up to null sets, is even, takes only the values $\pm1$ almost everywhere, and has finitely many jumps. Its output has maximum $G(b)$ at zero. A minimizing $\mu$ has finite support contained in $\{\theta:(K*j_b)(\theta)=-b\}$, unless this set is empty, in which case $\mu=0$.

More explicitly, for some finite $s\ge0$, weights $w_i>0$, phases $\theta_i$, and a real median $c$,


$$
g(x)=K(x)+\sum_{i=1}^s w_iK(x-\theta_i)-c,
\qquad j_b(x)=\operatorname{sgn}g(x),
\tag{F4}
$$



$$
\langle j_b\rangle=0,\quad K*j_b\ge-b,\quad
(K*j_b)(\theta_i)=-b,
\quad G(b)=b\sum_iw_i+\langle|g|\rangle.
\tag{F5}
$$


Conversely, any data satisfying (F4)–(F5), including the global floor, give a global optimum over all inputs in $X$. Finite support here has no uniform effective bound in terms of $b$; this theorem alone is not a finite-complexity algorithm.

**Proof.** The unit ball of $L^\infty$ is weak-star compact, and the zero-mean condition is weak-star closed. For a weak-star convergent bounded net, each evaluation of convolution converges. The uniform equicontinuity of the translates of the continuous kernel upgrades this to uniform convergence on the circle, by a finite covering argument. Thus the feasible subset of $X$ is compact and nonempty, and the objective is continuous. A sufficiently small positive multiple of $\cos\theta$ is feasible and has positive objective because $\kappa_1>0$; hence $G(b)>0$.

For $j\in X$, set


$$
L(j,\mu)=(K*j)(0)+\int\bigl((K*j)(y)+b\bigr)d\mu(y).
$$


Its infimum over $\mu\ge0$ equals the objective when the floor holds, and is $-\infty$ otherwise, because a negative floor violation can be multiplied by an arbitrarily large atom. Equip $X$ with $\sigma(L^\infty,L^1)$ and finite measures with $\sigma(\mathcal M,C)$. The Lagrangian is separately continuous and affine. Sion (1958), Corollary 3.5, printed p. 174, permits one compact side; applied with compact variable $X$, it gives


$$
\max_{j\in X}\inf_{\mu\ge0}L(j,\mu)
=\inf_{\mu\ge0}\max_{j\in X}L(j,\mu).
$$


Evenness of $K$, Fubini and (F2) give (F3). This use of the classical minimax theorem is not a new minimax principle. To see dual attainment, write $A=H(K)>0$. The test $\mu=0$ has value $A$, and $H\ge0$. A minimizing sequence may therefore be restricted to $\mu(\mathbb T)\le(A+1)/b$. Positive measures in this bounded set are weak-star compact; convolution with $K$ is uniformly continuous under this convergence. Also $|H(f)-H(h)|\le\|f-h\|_1$, so a convergent subnet attains the infimum.

Let $\mu$ attain it. The analytic function $f=K+K*\mu$ is not constant: otherwise all nonzero Fourier coefficients of $\delta_0+\mu$ would vanish, and uniqueness of Fourier coefficients of finite measures would give $\delta_0+\mu=c_0m$, impossible because its atom at zero has mass at least one. Thus its median level is finite. Equality in the primal-dual inequality forces any primal maximizer to be the unique support maximizer $\operatorname{sgn}(f-c)$. Its zero-mean condition follows from the median choice. Real analyticity makes the zero set finite, so this sign function has finitely many jumps. Nonzero $G(b)$ and injectivity ensure that its analytic output is nonconstant.

The difference between the primal and dual values is the sum of two nonnegative gaps: the support-functional gap and $\int(K*j_b+b)d\mu$. Both vanish. Consequently $\mu$ is supported on the zero set of the nonconstant analytic function $K*j_b+b$, which is finite. Reflection preserves the primal problem; uniqueness therefore makes $j_b$ even. If its output had a larger maximum at another phase, translation would produce a larger feasible objective at zero, a contradiction. The same gap identity proves the converse certificate. ∎

## F3. The exact frontier, including a possible plateau

Let $j_*=\operatorname{sgn}(K-c_*)$ be the unique unconstrained support maximizer, where $c_*$ is the median of $K$. Put


$$
A=\langle|K-c_*|\rangle,\quad
b_*=-\min(K*j_*)>0,\quad r_*=A/b_*\ge1.
\tag{F6}
$$


The inequality $b_*\le A$ follows because $-j_*(\cdot-\theta)\in X$, and every convolution evaluation is bounded above by $A$. The endpoint is the actual reverse amplitude $b_*$, not necessarily $A$. Nonmonotone analytic kernels must not be silently treated as unimodal probability kernels.

**Theorem F3.** Extend $G$ by $G(0)=0$. It is continuous, strictly increasing and strictly concave on $[0,b_*]$, and equals $A$ on $[b_*,\infty)$. On $(0,b_*)$ the floor is active. The ratio $G(b)/b$ is continuous and strictly decreasing from $+\infty$ to $r_*$. Consequently


$$
B_K(r)=A^{-1}\quad(1\le r\le r_*),
\qquad
B_K(r)=G(b_r)^{-1}\quad(r>r_*),
\tag{F7}
$$


where $b_r\in(0,b_*)$ is the unique solution of $G(b_r)=rb_r$. Every optimal input, translated so that a forward maximum occurs at zero, is the unique corresponding bang-bang input divided by its forward amplitude.

**Proof.** Concavity follows by mixing feasible inputs at two budgets, and monotonicity by nesting feasible sets. The unconstrained maximizer is feasible exactly for $b\ge b_*$, proving the plateau. For $0< b< b_*$, a zero dual measure would force the infeasible unconstrained maximizer, so some dual mass is positive and complementarity makes the floor active. Thus optimizers at distinct budgets in $(0,b_*]$ are distinct. If equality held in a concavity inequality between them, their nontrivial convex combination would also be a maximizer at the intermediate budget. On the positive-measure set where two distinct sign functions differ, that combination has absolute value less than one, contradicting Theorem F2. The same argument mixes the zero input with a positive-budget optimizer and proves strict concavity with the endpoint zero. Strict increase before the plateau follows as well.

Compactness and uniform convergence prove $G(b)\to0$ as $b\downarrow0$: any limiting output is nonnegative and has mean zero, hence vanishes. Concavity gives interior continuity, and compactness gives continuity at $b_*$. Strict concavity with zero gives strict decrease of $G(b)/b$.

To prove its divergence at zero without assuming any asymptotic formula, fix an integer $n$. The inverse of the degree-$n$ Fejér output $(F_n-1)/n$ is a finite input with finite norm $V$. Its output, after division by $V$, has forward value $1/V$ and floor $-1/(nV)$. Scaling this input down for $0< b\le1/(nV)$ proves $G(b)\ge nb$. Since $n$ is arbitrary, the ratio diverges.

For the original normalized problem, any input of norm $M$ yields $j=J/M\in X$, a floor $-1/(rM)$, and objective $1/M$ after translation of a maximum. Thus $G(1/(rM))\ge r/(rM)$. If the test budget $b=1/(rM)$ is at least $b_*$, then $G(b)/b=A/b\le r_*< r$, which is impossible. On the remaining active interval, for $r>r_*$, monotonicity of the ratio forces $1/(rM)\le b_r$, or $M\ge1/G(b_r)$. Equality is attained by normalizing $j_{b_r}$ by its actual maximum $G(b_r)$. For smaller $r$, the unconstrained lower bound $M\ge1/A$ is attained by $j_*/A$. Uniqueness follows from the equality case of Theorem F2. ∎

For the Poisson kernel, which is strictly decreasing on $(0,\pi)$, $j_*=\operatorname{sgn}(\cos\theta)$. Its convolution is decreasing on $(0,\pi)$, is half-period antisymmetric, and has opposite extrema. Hence


$$
b_*=A=\frac4\pi\arctan\rho,\qquad r_*=1,
\quad B_\rho(1)=\frac{\pi}{4\arctan\rho}.
\tag{F8}
$$


The same conclusion $r_*=1$ holds for any even kernel strictly decreasing on $(0,\pi)$, by the same arc-derivative and antisymmetry argument. No such monotonicity is asserted here for every $e^{-t k^\alpha}$ with $\alpha>2$.

## F4. Smooth nonattainment and an effective polynomial upper bound

The optimal input in Theorem F3 is nonconstant and is a sign of an analytic function. Its mean is zero, so it has at least one actual sign change. It cannot agree almost everywhere with any continuous function. Thus no continuous input, in particular no finite trigonometric polynomial, attains $B_K(r)$.

Nevertheless the infimum over trigonometric inputs equals $B_K(r)$. More quantitatively, the following bound has entirely explicit constants once an inverse-Fejér comparison is chosen.

**Theorem F4.** Fix $r\ge1$, an integer $R>r$, and let $H$ be the inverse-Fejér input with output $(F_R-1)/R$, forward maximum one at zero, floor $-1/R$, and norm $U=\|H\|_\infty$. Put


$$
\Delta=\frac1r-\frac1R>0,\quad L_2=\|K''\|_1,\quad
N=\lfloor d/2\rfloor+1,\quad E=\frac{\pi^2UL_2}{N^2}.
$$


If $E<1$ and $E\le r\Delta$, then


$$
0< B_K^{\le d}(r)-B_K(r)
\le\frac{UE}{1-E}\left(1+\frac1{r\Delta}\right).
\tag{F9}
$$


In particular the gap is $O_{K,r}(d^{-2})$. A feasible bandwidth below $r$ is impossible by the original finite-harmonic cap, so (F9)'s hypotheses cannot produce an exception to that cap.

**Proof.** Let $F_{N-1}$ be the normalized Fejér kernel and


$$
Q_N=\frac{F_{N-1}^2}{\langle F_{N-1}^2\rangle},\qquad
\langle F_{N-1}^2\rangle=\frac{2N^2+1}{3N}.
$$


It is even, nonnegative, has mean one, and degree $2N-2\le d$. For $|x|\le\pi$,


$$
F_{N-1}(x)\le\min\left(N,\frac{\pi^2}{Nx^2}\right).
$$


Split the integral at $\pi/N$, integrate the two respective estimates, and use $\langle F_{N-1}^2\rangle\ge2N/3$. This gives


$$
\int x^2 Q_N(x)dm(x)\le\frac{2\pi^2}{N^2}.
$$


Taylor's theorem, evenness, and periodicity imply
$\|Q_N*f-f\|_\infty\le\pi^2\|f''\|_\infty/N^2$.

Choose the centered exact optimum $J$, of norm $B=B_K(r)\le U$. Set $\tau=E/(r\Delta)\in[0,1]$, and mix
$J_\tau=(1-\tau)J+\tau H$. Its output has maximum one at zero and is at least $-1/r+\tau\Delta$. Its input norm is at most $(1-\tau)B+\tau U\le U$, and its output second derivative is at most $UL_2$. Convolve the input with $Q_N$. The resulting trigonometric input has no larger norm; its output has maximum $M\in[1-E,1]$, while positivity of $Q_N$ preserves the lower bound $-1/r+\tau\Delta$. Since $\tau\Delta=E/r$, division by $M$ gives a feasible original output. Its norm is at most $[(1-\tau)B+\tau U]/(1-E)$. Subtract $B$, use $B\le U$, and obtain (F9).

For each finite feasible $d$, compactness of a bounded minimizing sequence in the finite-dimensional coefficient space gives attainment of $B_K^{\le d}(r)$. Equality with $B_K(r)$ would contradict continuous nonattainment, so the left inequality is strict. ∎

### F4.1. Finite convex programs with a uniform approximation certificate

The preceding approximation is not conditional on enumerating the unknown switching points. It gives a finite convex optimization route to the entire frontier, with a deterministic error bound. This is an application of the classical Fejér–Riesz semidefinite representation, not a new general semidefinite method.

Let $G_d(b)$ restrict (F1) to degree-$d$ inputs. Then, for every $b>0$,


$$
0\le G(b)-G_d(b)\le\frac{\pi^2\|K''\|_1}{(\lfloor d/2\rfloor+1)^2}.
\tag{F9a}
$$


To prove this, convolve the exact unit-budget optimizer directly with $Q_N$. Positivity preserves the amplitude bound, mean zero, and output floor; the objective loss is at most the Taylor bound used in F4. No ratio renormalization is performed here, so no slack is needed for (F9a). The estimate is uniform over all reverse budgets, including budgets near zero, but is an absolute-error bound, not a relative-error claim in that regime.

For a real trigonometric polynomial $p(\theta)=\sum_{k=-d}^d p_ke^{ik\theta}$, nonnegativity on the whole circle is equivalent to existence of a Hermitian positive semidefinite matrix $Q$ of order $d+1$ such that


$$
p_k=\sum_{j=0}^{d-k}Q_{j,j+k},\qquad 0\le k\le d,
$$


with conjugate symmetry for negative indices. This follows by factorization, with a rank-one Gram matrix for a single factor; the converse is immediate from $v(z)^*Qv(z)\ge0$ (the Fourier sign convention can be reversed with conjugation). Thus $G_d(b)$ is the finite semidefinite program maximizing $(K*j)(0)$, with $\widehat j_0=0$, and three nonnegative polynomials $1-j$, $1+j$, and $K*j+b$.

Similarly, minimize $M$ over a degree-$d$ real zero-mean $J$, with $(K*J)(0)=1$, and Gram representations for $M-J$, $M+J$, and $K*J+1/r$. Its optimum is exactly $B_K^{\le d}(r)$. Although no upper output constraint is written, any optimal solution with actual output maximum greater than one could be translated and divided by that maximum, preserving the floor and degree and strictly reducing $M$, which is impossible. Combining this program with (F9) brackets the all-input optimum using explicit $U,L_2,\Delta$.

Consequently a requested absolute error for $G$ can be achieved with degree $O(\sqrt{\|K''\|_1/\varepsilon})$. This statement is about mathematical truncation size and exact finite programs. It does not claim a new bit-complexity theorem, numerical solver certification, or exact floating-point semidefinite optimization. Actual numerical certificates must still bound coefficient evaluation, solver residuals, and matrix positivity; the analytic approximation error alone does not do so.

## F5. A sharp finite-bandwidth lower bound from a simple switch

Suppose a certificate for the centered normalized optimum at ratio $r$ is


$$
g=K+K*\mu-c,\quad h=\langle|g|\rangle>0,\quad
B_K(r)h=1-\mu(\mathbb T)/r.
\tag{F10}
$$


This is the Theorem F2 certificate scaled back to the normalized problem; complementarity gives the last identity. Let $x_0$ be a simple zero of $g$, set $a=|g'(x_0)|>0$, and choose $\ell>0$ such that
$|g(x_0+x)|\ge(a/2)|x|$ and its sign changes at zero for $|x|\le\ell$.

**Theorem F5.** For $d\ge1/(2\ell)$,


$$
B_K^{\le d}(r)-B_K(r)
\ge\frac{B_K(r)a}{32\pi h}\,d^{-2}.
\tag{F11}
$$


Together with F4, any such simple-switch case has the exact order $\Theta(d^{-2})$. The existence of a simple switching zero is an explicit hypothesis, not inferred merely from analyticity.

**Proof.** For any real degree-$d$ polynomial $p$ with $\|p\|_\infty\le1$, the classical Bernstein inequality gives $\|p'\|_\infty\le d$. Orient the simple zero so that $g$ is negative to its left and positive to its right. For $0\le x\le1/(2d)$, the two opposite-side discrepancies satisfy


$$
[1-p(x_0+x)]+[1+p(x_0-x)]\ge2-2dx\ge1.
$$


Therefore


$$
D(p):=\langle|g|(1-p\operatorname{sgn}g)\rangle
\ge\frac{a}{32\pi d^2}.
$$


For a feasible normalized polynomial $P$, translate its maximum to zero and let $M=\|P\|_\infty$, $p=P/M$. The floor and $\mu\ge0$ give
$\langle gP\rangle=1+\int(K*P)d\mu\ge1-\mu(\mathbb T)/r=B_K(r)h$.
Consequently
$(M-B_K(r))h\ge Mh-\langle gP\rangle=MD(p)\ge B_K(r)D(p)$, proving (F11). ∎

The constant $\ell$ can be made explicit from $\|g''\|_\infty$: Taylor's theorem permits any $\ell\le a/\|g''\|_\infty$, also restricted to a single circle chart. For an analytic zero of higher odd order, the same argument gives a lower order bound with that order plus one, not automatically $d^{-2}$.

## F6. An exact global Poisson branch at finite noise

Fix $0<\rho<1$, and write


$$
K_\rho(x)=\frac{c_\rho}{a_\rho-b_\rho\cos x},\quad
a_\rho=1+\rho^2,\quad b_\rho=2\rho,\quad c_\rho=1-\rho^2,
\quad \gamma=\frac{1+\rho}{1-\rho}.
$$


For $0\le u<\pi/4$, let $a=\pi/2-u$. Define $j_u=+1$ on the two arcs


$$
|x|< a\quad\text{and}\quad |x-\pi|< u
$$


(distances on the circle), and $j_u=-1$ on their complement. The total positive arc length is $2(a+u)=\pi$, so the input has mean zero and norm one. Define


$$
P(u)=\frac4\pi\left[
\arctan\left(\gamma\tan\frac a2\right)
+\arctan\left(\gamma^{-1}\tan\frac u2\right)\right]-1,
\tag{F12}
$$



$$
Q(u)=1-\frac4\pi\left[
\arctan\left(\gamma^{-1}\tan\frac a2\right)
+\arctan\left(\gamma\tan\frac u2\right)\right].
\tag{F13}
$$


These are respectively $(K_\rho*j_u)(0)$ and $-(K_\rho*j_u)(\pi)$, by integration of the Poisson kernel over the two arcs.

There is a unique $z_c\in(0,1)$ solving


$$
z_c\left[a_\rho^2+\frac32b_\rho^2-\frac12b_\rho^2z_c^2\right]
=2a_\rho b_\rho.
\tag{F14}
$$


Indeed the left side is strictly increasing on $[0,1]$, with derivative at least $a_\rho^2$; it is zero at zero and exceeds the right side by $(a_\rho-b_\rho)^2>0$ at one. Let $u_c\in(0,\pi/4)$ be determined by $\cos u_c-\sin u_c=z_c$.

**Theorem F6.** For every $u\in[0,u_c]$, $P(u),Q(u)>0$, and the full-circle output has maximum $P(u)$ at zero and minimum $-Q(u)$ at $\pi$. Put $r(u)=P(u)/Q(u)$. It increases strictly from 1 to $r_c=r(u_c)>1$, and


$$
\boxed{\ B_{\rho}(r(u))=\frac1{P(u)}\quad(0\le u\le u_c).\ }
\tag{F15}
$$


The optimum is global over all real bounded mean-zero inputs; it is not merely an optimum within the two-arc family. The optimal centered input is uniquely $j_u/P(u)$. Each ratio in $[1,r_c]$ has


$$
B_\rho^{\le d}(r)-B_\rho(r)=\Theta_{\rho,r}(d^{-2}).
\tag{F16}
$$


At $u=u_c$, the output minimum at $\pi$ has zero second derivative and a positive quartic leading difference. For $u>u_c$ sufficiently close (in fact for every $u_c< u<\pi/4$), the two-arc output instead has a symmetric pair of minima away from $\pi$. Formula (F15) is not extended past that transition.

**Proof of the global extrema.** Set $s=\sin u$, $v=\cos u$, $z=v-s$, $p=sv=(1-z^2)/2$, and $y=\cos\theta$. Differentiate the two arc integrals. For $0<\theta<\pi$,


$$
I_u'(\theta)=\frac{2b_\rho c_\rho\sin\theta}{\pi}
\left(-\frac{v}{D_a(y)}+\frac{s}{D_b(y)}\right),
$$



$$
D_a(y)=a_\rho^2-2a_\rho b_\rho sy+b_\rho^2(y^2-v^2)>0,
$$



$$
D_b(y)=a_\rho^2+2a_\rho b_\rho vy+b_\rho^2(y^2-s^2)>0.
$$


The numerator after taking the common positive denominator is


$$
sD_a-vD_b=-z\{a_\rho^2+b_\rho^2(y^2+p)\}-2a_\rho b_\rho y.
\tag{F17}
$$


It is negative for $y\ge0$. For $y=-w$, $w\in[0,1]$, it is


$$
T(w)=2a_\rho b_\rho w-z\{a_\rho^2+b_\rho^2(w^2+p)\},
$$


which is strictly increasing in $w$, because $a_\rho>b_\rho$ and $z\le1$. Thus the derivative is negative throughout $(0,\pi)$ precisely when $T(1)\le0$, which is exactly $u\le u_c$. At equality its only zero at the end is simple as a function of $y$, giving the quartic minimum in the phase variable. When $u>u_c$, $T$ has a unique zero in $(0,1)$, giving one minimum in $(\pi/2,\pi)$ and its reflected partner. The output remains nonconstant, so its mean zero and its extrema in the first regime give $P,Q>0$.

**Proof of global optimality.** Define


$$
R_u=\frac{a_\rho b_\rho(v-s)}{a_\rho^2-b_\rho^2sv},
\qquad\lambda_u=\frac{1-R_u}{1+R_u},
\qquad c_u=\frac{c_\rho(1+\lambda_u)a_\rho}{a_\rho^2-b_\rho^2sv}.
\tag{F18}
$$


Here $0< R_u<1$. To check the upper inequality, write it as
$a_\rho b_\rho z< a_\rho^2-b_\rho^2/2+b_\rho^2z^2/2$.
The difference has derivative $b_\rho^2z-a_\rho b_\rho<0$ on $[0,1]$, so its minimum is at one, where it equals $a_\rho(a_\rho-b_\rho)>0$. Hence $0<\lambda_u<1$.

A direct rational identity gives


$$
g_u(x):=K_\rho(x)+\lambda_uK_\rho(x-\pi)-c_u
=\frac{c_ub_\rho^2(\cos x-s)(\cos x+v)}
{a_\rho^2-b_\rho^2\cos^2x}.
\tag{F19}
$$


Its sign is exactly $j_u$. Its median condition follows from $\langle j_u\rangle=0$. The only output-floor contact needed is the atom $\mu=\lambda_u\delta_\pi$. Consequently


$$
\langle|g_u|\rangle=\langle g_uj_u\rangle=P(u)-\lambda_uQ(u),
$$


and the dual value at reverse budget $Q(u)$ is exactly $P(u)$. Theorem F2 proves global optimality.

Finally, direct differentiation of the arc integrals gives


$$
P'(u)=\frac2\pi\{K_\rho(\pi-u)-K_\rho(a)\}<0,
\quad Q'(u)=-\frac2\pi\{K_\rho(u)-K_\rho(\pi-a)\}<0,
$$


and the equality of the two zero levels in (F19) gives $P'/Q'=\lambda_u<1$. Starting from $P(0)=Q(0)$, this proves $P>Q$ for $u>0$, and
$r'(u)=Q'(\lambda_uQ-P)/Q^2>0$. Apply Theorem F3 to obtain (F15) and uniqueness.

At the switch $x=a$, (F19) has nonzero slope of magnitude


$$
\frac{c_ub_\rho^2v(s+v)}{a_\rho^2-b_\rho^2s^2}>0.
$$


This holds also at $u=0$; the additional zero at $\pi$ then does not change sign. Thus F4–F5 give (F16) for the entire stated branch. ∎

### F6.1. Strong-smoothing endpoint check

As $\rho\downarrow0$, (F14) gives $z_c/\rho\to4$, and $u_c\to\pi/4$. The cosine coefficients of $j_u$ are


$$
A_k(u)=\frac4{\pi k}\bigl(\sin(ka)+(-1)^k\sin(ku)\bigr).
\tag{F20}
$$


In particular, $A_1=4z/\pi$, $A_2=4(1-z^2)/\pi$. The odd coefficients of order at least three are $O(z)$ for each fixed order, and their geometric tail is uniformly negligible after multiplication by $\rho^k$. Consequently


$$
P(u_c)\sim\frac{20}{\pi}\rho^2,\qquad
Q(u_c)\sim\frac{12}{\pi}\rho^2,
\qquad r_c\longrightarrow\frac53.
\tag{F21}
$$


This is a check of a different limiting regime from the original fixed-noise, large-target theorem. It does not identify either limit with dynamical switching in a Josephson device.

## F7. What this extension does and does not resolve

The original manuscript and all its correct claims are retained as a byte-bound baseline. This extension adds a finite-parameter certificate theorem, exact qualitative frontier with its proper plateau boundary, a nonattainment/approximation distinction, an explicit globally optimal Poisson branch and its first loss of the single-contact certificate, and matching fixed-parameter bandwidth approximation order on that branch. Its general duality and bang-bang ingredients are attributed to classical convex control and harmonic interpolation. A separate extension treats all bandwidths in the isolated-spectrum high-target limit and expressly attributes the coefficient extremum to Dette–Melas.

The Poisson branch is not the complete frontier for all ratios; no uniform bound on the number of dual atoms has been proved. The exact finite-noise Gaussian frontier, joint noise–target limits, microscopic realizability, endogenous phase fluctuations and dynamical switching remain outside these theorems.


\newpage

# Part III. Complete bandwidth transfer

# Complete bandwidth transfer for the phase-averaged peak-current problem

## 0. Attribution and exact scope

The finite-degree extremum with one prescribed Fourier coefficient is **known**:
Holger Dette and Viatcheslav B. Melas, *A note on some extremal problems for
trigonometric polynomials*, author manuscript dated July 6, 2005, Theorem 4.2,
Lemma 4.1 and Remark 4.4. University-hosted complete author manuscript:
https://eldorado.tu-dortmund.de/server/api/core/bitstreams/4f267e2e-134a-4473-a219-f6fa453b6a9e/content

The coefficient extremum was independently reconstructed here before discovery
of this direct precedent. That circumstance supplies **no** novelty entitlement.
The new candidate is a uniform transfer to the constrained inverse-filtering
problem, including arbitrary growing bandwidth, a necessary-and-sufficient
bandwidth law, a quantitative near-optimal bandwidth cost, and a general
spectral-isolation class. The coefficient extremum itself is attributed to the cited precedent.

The author manuscript has an apparent inversion/normalization inconsistency
between some displayed `c` notation and the coefficient bound wording. To avoid
propagating it, the normalizations below are proved directly and match the
first two existing constants 2 and sqrt(3).

## 1. Classical coefficient extremum, with a self-contained normalization

For an integer q>=2 put


$$
a_q={2\over q}\cot {\pi\over2q},\qquad
 c_q={1\over a_q}={q\over2}\tan {\pi\over2q},\qquad
 K_q=2c_q=q\tan {\pi\over2q}.
$$


There is a real even trigonometric polynomial


$$
H_q(x)=\cos x+\sum_{j=1}^{q-2}b_{q,j}\cos((2j+1)x)
$$


of degree 2q-3 with norm exactly c_q. Every real trigonometric
polynomial P of degree at most 2q-2 has


$$
|A_1(P)|\le a_q\|P\|_\infty
$$


after a phase rotation making its first complex coefficient real. More precisely
for arbitrary complex first coefficient, 2|P_hat(1)|<=a_q ||P||_infty.
Taking the odd-frequency part and then the even part are norm contractions;
they reduce the optimization to the displayed cosine class. This result is
credited to Dette–Melas. The following proof independently fixes its constants.

### Quadrature proof and explicit interpolant

Write x=cos(theta) and an odd algebraic polynomial as p(x)=x Q(x^2),
where deg Q<=q-2. Its first cosine coefficient is


$$
A_1={2\over\pi}\int_0^1Q(y)\sqrt{y\over1-y}\,dy=:\int Q\,d\mu.
$$


If q=2s+1 is odd, use the s Gaussian nodes


$$
y_j=\cos^2\theta_j,\quad\theta_j={(2j-1)\pi\over2q},\quad
 w_j={4\over q}\cos^2\theta_j\quad(1\le j\le s).
$$


The quadrature integrates all Q of degree at most 2s-1=q-2. The node
polynomial is R(y)=V_s(2y-1), where
V_s(cos u)=cos((s+1/2)u)/cos(u/2). This orthogonality can also be
verified by ordinary cosine integrals; the weights follow from their discrete
orthogonality. For ||p||<=1, Q(y_j)<=1/sqrt(y_j), hence


$$
A_1\le{4\over q}\sum_{j=1}^s\cos\theta_j
 ={2\over q}\cot {\pi\over2q}=a_q.
$$


For q=2s+2 even use the Radau nodes y_0=1 and


$$
y_j=\cos^2{j\pi\over q},\quad
 w_0={2\over q},\quad w_j={4\over q}y_j\quad(1\le j\le s).
$$


This is exact through degree 2s=q-2. The interior node polynomial is
R(y)=U_s(2y-1). Its orthogonality is for (1-y)dmu, as required for
endpoint-1 Radau quadrature. Summing the resulting cosine weights gives the
same a_q, including s=0, q=2.


For completeness the quadrature exactness does not need to be imported as a
black box. The function cos(theta)^2 Q(cos(theta)^2) is pi-periodic and has
only frequencies 2k with |k|<=q-1. Its integral over [0,pi] equals its average
on any q equally spaced points, by root-of-unity cancellation. When q is odd
choose the midpoint grid theta_j=(j-1/2)pi/q, j=1,...,q; its central point is
pi/2 and contributes zero, while pairing theta with pi-theta gives the odd-q
weights above. When q is even choose theta_j=j pi/q, j=0,...,q-1; again the
pi/2 point contributes zero, paired interior points give the even-q weights,
and the unpaired theta=0 gives w_0=2/q. The factor 2/q follows from
integral Q dmu=(2/pi) integral_0^pi cos(theta)^2 Q(cos(theta)^2) dtheta.

For attainment let Q_q interpolate f(y)=y^(-1/2) in value and derivative
at all interior nodes; in the even-q case also impose Q_q(1)=1. Then
deg Q_q<=q-2 and p_q(x)=x Q_q(x^2). At all positive contact nodes p_q=1.
The nontrivial global bound is 0<=p_q(x)<=1 for 0<=x<=1; it follows as below.

Use f(y)=pi^(-1) integral_0^infty t^(-1/2)/(y+t) dt. Interpolation is a
finite linear operation, so Q_q is the corresponding integral of the
interpolant of (y+t)^(-1). For odd q this interpolant is


$$
{1-R(y)^2/R(-t)^2\over y+t}.
$$


For even q it is


$$
{1-[(1-y)/(1+t)]R(y)^2/R(-t)^2\over y+t}.
$$


Both formulas are polynomials because their numerators vanish at y=-t;
their interpolation properties follow from the double interior zeros and,
where appropriate, the endpoint zero. On [0,1], |V_s(2y-1)|<=2s+1 and
|U_s(2y-1)|<=s+1. At y=0 these bounds are attained. All roots of R lie
in (0,1), so |R(-t)|>=|R(0)| for t>=0. Thus every integrand is between
0 and (y+t)^(-1), proving 0<=Q_q(y)<=y^(-1/2) for y>0. The integral
converges coefficientwise, since it represents finite combinations of
f and derivatives at positive nodes. Hence ||p_q||=1, and its coefficient
is exactly a_q by the same quadrature. Set H_q(theta)=p_q(cos theta)/a_q.

Uniqueness holds **within the reduced even odd-harmonic subspace**: equality
forces saturation at all the positive quadrature nodes; an interior
saturation has derivative zero, so the Hermite conditions determine Q_q.
No uniqueness of all unrestricted polynomials is asserted; Dette–Melas
explicitly discuss nonuniqueness outside a reduced subspace.

All coefficients of H_q obey |b_{q,j}|<=2c_q<=2, uniformly in q, simply by
integrating a bounded function against cosines. This uniform bound is the
property needed for the filtering argument.

## 2. Arbitrary target frequency and input degree

For integers d>=n>=1 define


$$
q(d,n)=\left\lfloor{d+3n\over2n}\right\rfloor\ge2.
$$


Equivalently, the largest odd integer at most d/n is 2q-3. Average a
real input over n equally spaced shifts, take its half-period antisymmetric
part, and then its even part after phase alignment. These norm contractions
preserve 2|J_hat(n)| and retain only the odd multiples of n up to (2q-3)n.
The classical coefficient theorem therefore yields the **exact** inequality


$$
\|J\|_\infty\ge K_{q(d,n)}|\widehat J_n|.
\tag{C}
$$


It is sharp, attained by a phase translate of H_q(n phi) with appropriate
scaling. In particular q=2 on n<=d<3n; q=3 on 3n<=d<5n; q=4 on
5n<=d<7n. The first constants are 2, sqrt(3), 4(sqrt(2)-1), and
5 tan(pi/10). Inequality (C), including its dependence on d/n, is a
restatement of a known coefficient extremum, not a new discovery.

## 3. A spectral-isolation transfer theorem

Let kappa_k>0 for k>=1, kappa_-k=kappa_k, kappa_0=1, and assume the single
spectral-isolation condition


$$
{\kappa_{n+1}\over\kappa_n}\longrightarrow0.
\tag{SI}
$$


This implies sum_k kappa_k< infty. Define K by these real Fourier multipliers.
No positivity-preserving interpretation is needed for this theorem. We use
three consequences of (SI): as n tends to infinity through positive integers,


$$
R_n^-:=\sum_{k=1}^{n-1}(n+1-k){\kappa_n\over\kappa_k}\longrightarrow0,
\tag{S1}
$$


$$
R_n^+:=\sum_{k>n}{\kappa_k\over\kappa_n}\longrightarrow0,
\tag{S2}
$$


$$
R_n^{\mathrm{odd}}:=\sum_{j\ge1}{\kappa_{(2j+1)n}\over\kappa_{n+1}}
 \longrightarrow0.
\tag{S3}
$$


To prove these consequences put a_k=kappa_(k+1)/kappa_k. Given 0< e<1/2,
choose N such that a_k<=e for k>=N. For S1 split k< N and k>=N.
The first finite sum tends to zero because n kappa_n->0. In the second
sum, writing h=n-k, the ratio kappa_n/kappa_k is at most e^h, so the
limsup of R_n^- is at most sum_(h>=1)(h+1)e^h. This tends to zero as
e decreases to zero. S2 is bounded by e/(1-e) for n>=N and hence tends
to zero. For n>=2 the odd indices (2j+1)n all exceed n+1, so S3 is at
most R_(n+1)^+ and also tends to zero. Thus S1–S3 do not add hidden
regularity conditions beyond (SI). Examples include kappa_n=1/n!,
exp(-n log n), and exp(-t n^alpha) for fixed t>0, alpha>1. No monotonicity
or convexity assumption on the complete finite sequence is required.

For real, zero-mean input J, let B_K(n) be the infimum of its essential
supremum subject to max KJ=1 and KJ>=-1/n everywhere. Let B_K^{<=d}(n)
be the same infimum restricted to degree d. Then there exists a sequence
rho_n->0, depending only on kappa and not on d, such that


$$
\sup_{d\in\mathbb N,\ d\ge n}
 \left|n(n+1)\kappa_n B_K^{\le d}(n)-K_{q(d,n)}\right|
 \le\rho_n.
\tag{T}
$$


Also


$$
n(n+1)\kappa_n B_K(n)\longrightarrow\pi/2.
\tag{U}
$$


For d< n the feasible set is empty, by the classical finite-harmonic ratio cap.
All infima in (T) are finite because the inverse-filtered degree-n Fejer
profile is feasible.

### Proof: a forced coefficient uniformly over the entire input class

Put S_n=1/[n(n+1)kappa_n]. The degree-n inverse Fejer input has norm


$$
V_n=2S_n(1+R_n^-)=2S_n(1+o(1)).
$$


It is enough to consider feasible J with ||J||<=V_n; larger norms
already exceed every claimed leading constant since K_q<=2.
The tail of I=KJ satisfies


$$
\|I-I_{\le n}\|_\infty\le2V_n\sum_{k>n}\kappa_k=:\epsilon_n,
 \qquad n(n+1)\epsilon_n=4(1+R_n^-)R_n^+\to0.
$$


Rotate a maximum to zero. The nonnegative mean-one polynomial


$$
P_n={1+n I_{\le n}+n\epsilon_n\over1+n\epsilon_n}
$$


has P_n(0)>=n+1-delta_n with


$$
\delta_n={n(n+1)\epsilon_n\over1+n\epsilon_n}\to0.
$$


The existing Fejer near-equality lemma (mother manuscript Lemma 6.1)
then gives


$$
|\widehat I_n|\ge{1+n\epsilon_n\over n(n+1)}
 (1-\sqrt{2\delta_n})^2.
\tag{F}
$$


For all sufficiently large n, delta_n<1/2. Combining (F) with (C)
gives the lower side of (T), uniformly in d, since K_q is bounded by 2.
For unrestricted bounded inputs replace (C) by the sharp general real
coefficient bound ||J||>=pi |J_hat(n)|/2, obtaining the lower side of (U).

### Proof: finite input upper construction, uniform in q

The q=2 bandwidth regime uses V_n directly, which has the required constant 2.
For q>=3 define


$$
a_n={\kappa_{n+1}\over\kappa_n},\qquad
 b_n={\sum_{j\ge1}\kappa_{(2j+1)n}\over\kappa_n},\qquad
 \eta_n=\sqrt{a_n b_n}.
$$


By (S2), a_n,b_n->0. By (S3), b_n/a_n->0. Therefore
eta_n->0, eta_n/a_n->0, and b_n/eta_n->0. In particular 0< eta_n<1
eventually. Take the slack target


$$
I_n^*={ (1-\eta_n)F_n+\eta_nF_{n+1}-1\over n+\eta_n}.
$$


It has maximum one, minimum at least -1/(n+eta_n), and mean zero.
Its inverse-filtered frequency-n cosine coefficient is


$$
A_n={2\over(n+\eta_n)\kappa_n}
 \left({1-\eta_n\over n+1}+{2\eta_n\over n+2}\right)
 =2S_n(1+o(1)).
$$


The sum of the magnitudes of all other inverse coefficients is o(S_n):
(S1) controls the lower modes, while the n+1 coefficient relative to
2S_n is O(eta_n/a_n)=o(1). These errors are independent of q.
Replace A_n cos(n phi) by A_n H_q(n phi). The new input has degree at
most max(n+1,(2q-3)n)=(2q-3)n<=d. Its output perturbation E_n obeys


$$
E_n\le2 A_n\sum_{j\ge1}\kappa_{(2j+1)n}
 =O(n^{-2}b_n)=o(\eta_n/n^2),
$$


using the uniform coefficient bound for H_q. Thus for all sufficiently
large n, independently of q,


$$
E_n\le{\eta_n\over(n+1)(n+\eta_n)}.
$$


Normalizing by the actual output maximum M_n in [1-E_n,1+E_n]
gives a feasible input, exactly as in the existing mother-paper margin
argument. Its norm is at most


$$
{c_q A_n+o(S_n)\over1-E_n}=K_qS_n+o(S_n),
$$


uniformly because pi/4< c_q<=1. This proves (T). Taking any finite
q_n->infty in the construction proves the upper side of (U). No infinite
frequency input or physically unproved circuit realization is used.

## 4. Exponential multipliers and an explicit uniform error envelope

For kappa_k=exp(-t k^alpha), fixed t>0 and alpha>1, conditions S1–S3 hold.
For S1 one can use


$$
R_n^-\le n^2 e^{-t[n^\alpha-(n-1)^\alpha]}.
$$


For S2 increasing gaps yield


$$
R_n^+\le{e^{-t[(n+1)^\alpha-n^\alpha]}
 \over1-e^{-t[(n+2)^\alpha-(n+1)^\alpha]}}.
$$


For S3 use the first odd term and a geometric bound with successive gap
at least (5n)^alpha-(3n)^alpha; its ratio to kappa_(n+1) tends to zero.
Consequently the result applies to the mother manuscript's model and is
uniform over **every** sequence d_n>=n, including unbounded d_n/n.

A simpler slack for this family is eta_n=exp(-2t Delta_n), with
Delta_n=(n+1)^alpha-n^alpha, as in the mother paper. Define


$$
S_n={e^{tn^\alpha}\over n(n+1)},\quad
 T_n^+={e^{-t(n+1)^\alpha}\over
 1-e^{-t[(n+2)^\alpha-(n+1)^\alpha]}},
$$


$$
\epsilon_n^+=2V_nT_n^+,\quad
 \delta_n^+={n(n+1)\epsilon_n^+\over1+n\epsilon_n^+},\quad
 L_n=(1-\sqrt{2\delta_n^+})^2
$$


when delta_n^+<1/2. Form the exact nonnegative inverse coefficients A_k
of the slack mixture in the existing Proposition 9.3, let A=A_n and
R=sum_(k!=n) A_k, and put


$$
E_n^+={2A e^{-t(3n)^\alpha}\over
 1-e^{-t[(5n)^\alpha-(3n)^\alpha]}}.
$$


If E_n^+<=eta_n/[(n+1)(n+eta_n)], define


$$
U_n=\max\left\{{V_n\over2S_n},
 {A/(2S_n)+2R/(\pi S_n)\over1-E_n^+}\right\}.
$$


Then every d>=n satisfies the genuinely finite bound


$$
K_{q(d,n)}L_n S_n\le B^{\le d}(n)\le K_{q(d,n)}U_n S_n.
\tag{B}
$$


The same inequalities hold with K=pi/2 for B(n): the lower proof is
unchanged, and the upper proof follows by letting q->infty in feasible
finite constructions. These statements assert a bound on an infimum and do
not assert finite-degree attainment of the unrestricted infimum.

The formulas in (B) give a reproducible condition and error envelope rather
than an unspecified numerical asymptotic. As n->infty,


$$
1-L_n+U_n-1
 =O\left(n^2 e^{-t\Delta_n^-}
       +e^{-t\Delta_n^+/2}\right),
$$


where Delta_n^-=n^alpha-(n-1)^alpha and Delta_n^+=Delta_n. It follows
that a single computable rho_n=2 max(1-L_n,U_n-1) suffices in (T), and
rho_n decays faster than every inverse power of n. The finite bound need
not apply to small n when the explicit inequalities fail.

## 5. Sharp consequences for hardware-independent input bandwidth

These are consequences for the abstract input spectrum in the specified
phase coordinate, not for physical branch count or fabrication cost.

### 5.1. Necessary and sufficient extra-bandwidth growth

For any d_n>=n under (SI),


$$
{B_K^{\le d_n}(n)\over B_K(n)}\longrightarrow1
 \quad\Longleftrightarrow\quad {d_n\over n}\longrightarrow\infty.
$$


Indeed (T) and (U) reduce the ratio to K_(q_n)/(pi/2)+o(1), and
K_q strictly decreases to pi/2. If d_n/n fails to diverge, some subsequence
has bounded integer q and a strictly positive constant penalty. Conversely
q_n->infty makes the penalty vanish. This condition replaces a sufficient
particular degree n^3 by an exact asymptotic characterization.

### 5.2. Fine excess under sufficiently accurate asymptotics

Taylor expansion gives


$$
K_q={\pi\over2}+{\pi^3\over24q^2}+O(q^{-4}),\qquad
 {K_q\over\pi/2}-1={\pi^2\over12q^2}+O(q^{-4}).
$$


Hence if q_n->infty and q_n^2 rho_n->0, then


$$
{B^{\le d_n}(n)\over B(n)}-1
 \sim{\pi^2\over12q_n^2}
 \sim{\pi^2 n^2\over3d_n^2}.
\tag{E}
$$


For fixed exponential parameters, this includes **every polynomially growing**
d_n/n. The rate condition is essential: uniform o(1) alone does not justify
resolving a q_n^-2 excess below that error.

### 5.3. Minimal degree to achieve a prescribed small relative penalty

For exponential multipliers let tau_n>0 with tau_n->0 and rho_n/tau_n->0.
Define


$$
d_{\min}(n,\tau_n)=\min\{d\ge n:
 B^{\le d}(n)\le(1+\tau_n)B(n)\}.
$$


The set is nonempty for all sufficiently large n by the uniform upper
bound, since tau_n dominates rho_n. Using (B) or (T), the monotonicity
of the degree-restricted infima, and the expansion of K_q,


$$
\boxed{\quad
 d_{\min}(n,\tau_n)\sim {\pi\over\sqrt3}\,{n\over\sqrt{\tau_n}}.
 \quad}
\tag{D}
$$


For a proof, fix epsilon>0 and choose q_± as the nearest integers to
(1±epsilon)pi/sqrt(12 tau_n). A candidate d=(2q_+-3)n has asymptotic
penalty at most tau_n/(1+epsilon)^2+o(tau_n), while every degree whose
q(d,n)<=q_- has penalty at least tau_n/(1-epsilon)^2+o(tau_n). These
bracket d_min; then epsilon->0. The arbitrary integer jumps contribute
O(n), negligible relative to n/sqrt(tau_n).

## 6. What this does not establish

1. No originality claim for the coefficient problem or its constants.
2. No exact finite-n optimum, no noninteger target solution, and no alpha=1
   sharp-constant theorem.
3. No uniform low-noise result when t varies with n, unless S1–S3 and the
   stated error conditions are independently checked for that triangular array.
4. No microscopic realization of H_q as an actual Josephson circuit, and no
   identification of input degree with branch count.
\newpage

# Part IV. Fixed-target strong attenuation

# Strong-attenuation exact constants for every fixed target

## 1. Statement and regimes

Fix r>1, alpha>0, and let N=ceil(r)>=2. Thus N-1< r<=N. Set


$$
\delta=r-N+1\in(0,1],\qquad
 p_N(r)=
 \begin{cases}
 \delta/(2N),&\delta\le N/(2N-1),\\[1mm]
 \displaystyle{[\sqrt{r+1}-\sqrt{(N-1)(N-r)/2}]^2\over(N+1)^2},
 &\delta\ge N/(2N-1).
 \end{cases}
\tag{1}
$$


Here the circle has normalized measure $d\phi/(2\pi)$, the input $J$
is real, bounded and has mean zero, and the filter multiplies Fourier
coefficient $k$ by $e^{-t|k|^\alpha}$. The quantity $B_{t,\alpha}(r)$
is the infimum of $\|J\|_\infty$ subject to $\max(KJ)=1$ and
$KJ\ge-1/r$ everywhere. The quantity $B_{t,\alpha}^{(\le d)}(r)$
imposes the additional condition that $J$ is a trigonometric polynomial
of degree at most $d$.

The two formulas agree at their common endpoint. For the model
kappa_k=exp(-t |k|^alpha), fixed r and alpha, as t tends to infinity,


$$
\boxed{\quad B_{t,\alpha}(r)
 \sim{\pi\over2r}p_N(r)e^{tN^\alpha}.\quad}
\tag{2}
$$


The same proof gives a uniform finite-bandwidth refinement. Let


$$
q(d,N)=\left\lfloor{d+3N\over2N}\right\rfloor,
 \qquad K_q=q\tan{\pi\over2q}.
$$


Then


$$
\boxed{\quad
 \sup_{d\in\mathbb N,\ d\ge N}
 \left|e^{-tN^\alpha}B_{t,\alpha}^{\le d}(r)
       -{p_N(r)\over r}K_{q(d,N)}\right|\longrightarrow0.
 \quad}
\tag{3}
$$


For d< N the feasible set is empty. The coefficient constant K_q is **known**
from Dette–Melas, *A note on some extremal problems for trigonometric
polynomials*, Theorem 4.2 and Remark 4.4 (2005 author manuscript; published
version identified separately). It is not claimed as a new coefficient result.
The proposed model increments are the exact r-dependent factor p_N(r)/r,
the structure of the normalized extremal output, and the strong-attenuation
transfer valid for all alpha>0 and uniformly over all input bandwidths.

Equation (2) does not settle the fixed-t, r-to-infinity alpha=1 problem.
The order of limits is different and must be retained in every statement.

## 2. The exact positive-polynomial extremum

Let P be a real nonnegative trigonometric polynomial of degree at most N,
mean one, and P(0)>=r+1. Then


$$
|\widehat P_N|\ge p_N(r).
\tag{4}
$$


This lower bound is attained. After fixing the maximum location at zero,
the attaining polynomial P is unique, and it has maximum r+1 and minimum 0.
Consequently (P-1)/r has exactly maximum 1 and minimum -1/r.

### 2.1. Reduce to two endpoint coefficients

By scalar Fejer–Riesz, write


$$
P(\phi)=\left|\sum_{j=0}^N c_j e^{ij\phi}\right|^2,
 \qquad \sum_{j=0}^N|c_j|^2=1.
$$


Let a=|c_0|, b=|c_N|, p=ab and s=a+b. Then


$$
\widehat P_N=c_N\overline{c_0},\qquad
 2\sqrt p\le s\le\sqrt{1+2p},\qquad0\le p\le1/2.
$$


Triangle inequality and Cauchy–Schwarz on the N-1 interior coefficients give


$$
\sqrt{P(0)}
 \le s+\sqrt{(N-1)(1-s^2+2p)}=:G_p(s).
\tag{5}
$$


Conversely every admissible pair (p,s) attains equality in (5): take
nonnegative a,b with sum s and product p, and all N-1 interior coefficients
equal to sqrt((1-s^2+2p)/(N-1)). Thus maximizing G_p(s) is exact, not a
relaxation.

The unconstrained stationary point has s^2=(1+2p)/N. It lies above the
lower endpoint 2sqrt(p) precisely when


$$
p\le p_*={1\over2(2N-1)}.
$$


Since G_p is strictly concave away from its limiting endpoint,


$$
F_N(p):=\max P(0)=
 \begin{cases}
 N(1+2p),&0\le p\le p_*,\\
 [2\sqrt p+\sqrt{(N-1)(1-2p)}]^2,&p_*\le p\le1/2.
 \end{cases}
\tag{6}
$$


The second branch is strictly increasing from p_* to 1/(N+1), reaches
N+1 at p=1/(N+1), and then decreases. Since the completely uniform
coefficient vector is feasible for every r<=N, the least feasible p lies
in [0,1/(N+1)]. Solving F_N(p)=r+1 on this increasing part gives exactly
(1). The branch threshold is


$$
r_* = N-1+{N\over2N-1}.
$$


The high-branch inverse is the smaller quadratic root. The larger root
belongs to the decreasing side of F_N and does not minimize p.

### 2.2. Low branch: an explicit unit-circle-zero factor

When delta<=N/(2N-1), take


$$
s={\sqrt{r+1}\over N},\qquad
 p={\delta\over2N},\qquad
 a,b={s\pm\sqrt{s^2-4p}\over2}.
$$


The discriminant is nonnegative because


$$
s^2-4p={N-(2N-1)\delta\over N^2}\ge0.
$$


Set


$$
Q(z)=(a+bz)\sum_{j=0}^{N-1}z^j.
\tag{7}
$$


Its coefficients are a, s, ..., s, b. Their squared norm is
Ns^2-2p=(r+1)/N-delta/N=1, and Q(1)=Ns=sqrt(r+1).
All coefficients are nonnegative, so |Q(e^{i phi})|<=Q(1).
The Dirichlet factor has nontrivial Nth roots of unity as zeros since N>=2.
Thus P=|Q|^2 attains both maximum r+1 and minimum zero, and its highest
coefficient is ab=p.

### 2.3. High branch: symmetric endpoints and an interior zero

When delta>=N/(2N-1), put


$$
x=\sqrt{p_N(r)},\qquad
 u=\sqrt{1-2x^2\over N-1},\qquad
 Q(z)=x(1+z^N)+u\sum_{j=1}^{N-1}z^j.
\tag{8}
$$


The coefficient norm is one and Q(1)=2x+(N-1)u=sqrt(r+1).
Furthermore x<=u<=2x. Indeed p ranges from p_* to 1/(N+1);
u/x decreases from 2 to 1 along that interval. Again all coefficients
are positive, so P=|Q|^2 has maximum r+1 at zero.

To show that P has minimum zero, note that the palindromic coefficients
make


$$
R(\theta)=e^{-iN\theta/2}Q(e^{i\theta})
$$


real and continuous. It is positive at theta=0, and at theta=2pi/N
one has R(2pi/N)=u-2x<=0: the endpoint contribution is -2x and the
interior root-of-unity sum contributes u. The intermediate value theorem
gives a zero on (0,2pi/N]. This is a unit-circle zero of Q.
At the branch threshold u=2x, the construction agrees with (7).

### 2.4. Uniqueness of the extremal output

Suppose equality holds in (4). Because F_N(p_N(r))=r+1, every inequality
in (5) and in its one-variable maximization must be an equality. Triangle
equality forces all nonzero c_j to have a common phase; interior
Cauchy–Schwarz forces equal interior magnitudes. Strict concavity fixes s.
In the high branch a=b=x; in the low branch a,b are the two roots shown
above. The only ambiguity is exchanging a and b, which reverses Q's
coefficient vector and leaves |Q(e^{i phi})|^2 unchanged. Hence P is
unique with its distinguished maximum at zero. This is uniqueness of
the positive-polynomial extremum, not of a finite-t inverse-filtering
optimizer. For a maximum at a different specified phase, translate P.

## 3. Uniform tail control for fixed N and arbitrary alpha>0

For fixed integer M>=1, alpha>0 and t tending to infinity,


$$
\sum_{k\ge M}e^{-tk^\alpha}
 =e^{-tM^\alpha}(1+o(1)).
\tag{9}
$$


Divide the remaining terms by the first term. For t>=1 the resulting
series is dominated by the summable series exp(-(k^alpha-M^alpha));
termwise limits vanish. This is dominated convergence for series.
No convexity of k^alpha and no increasing successive gaps are required.
The identical argument applies to the odd-multiple sum beginning at 3N.

## 4. Whole-class lower bound

Let P_r be the extremal polynomial just constructed. Its cosine
coefficients are nonnegative because all coefficients of Q are nonnegative.
The degree-N inverse of (P_r-1)/r is feasible, with norm


$$
V_t={2\over r}\sum_{k=1}^N\widehat P_{r,k}e^{tk^\alpha}
 \sim {2p_N(r)\over r}e^{tN^\alpha}.
\tag{10}
$$


The coefficients are real here. It is enough to analyze all feasible
bounded inputs with norm at most V_t. Their output tail obeys


$$
\|I-I_{\le N}\|_\infty\le
 2V_t\sum_{k>N}e^{-tk^\alpha}=:\epsilon_t\longrightarrow0.
\tag{11}
$$


Rotate a maximum of I to zero. Then


$$
\widetilde P={1+r I_{\le N}+r\epsilon_t\over1+r\epsilon_t}
$$


is nonnegative, has degree at most N and mean one. Also


$$
\widetilde P(0)\ge{r+1\over1+r\epsilon_t}=r_t+1,
 \qquad r_t={r(1-\epsilon_t)\over1+r\epsilon_t}\longrightarrow r.
$$


For sufficiently large t, r_t>N-1. By (4),


$$
|\widehat I_N|\ge{1+r\epsilon_t\over r}p_N(r_t)
 \ge{p_N(r_t)\over r}.
\tag{12}
$$


The explicit function p_N is continuous on (N-1,N], including r=N,
so the right side tends to p_N(r)/r. Its square-root variation at the
integer endpoint causes no problem for this fixed-r limit.

For all bounded real $J$, $\|J\|_\infty\ge(\pi/2)|\widehat J(N)|$.
For degree at most $d$, the stronger classical coefficient bound is
$\|J\|_\infty\ge K_{q(d,N)}|\widehat J(N)|$. Multiplying (12) by
$e^{tN^\alpha}$ therefore proves the lower sides of (2) and (3), with
error uniform in $d$, because $\pi/2< K_q\le2$. Inputs with norm
greater than $V_t$ also satisfy these weakened bounds: by monotonicity
$p_N(r_t)\le p_N(r)$, $K_q\le2$, and the exact sum in (10),
$V_t\ge2p_N(r)e^{tN^\alpha}/r$.

## 5. Upper construction for noninteger r

Assume N-1< r< N. Choose any fixed gamma with


$$
0<\gamma<(3N)^\alpha-N^\alpha
$$


and set eta_t=e^(-gamma t). For sufficiently large t, R_t=r+eta_t< N.
Use the exact positive polynomial P_(R_t), and the target


$$
I_t^*={P_{R_t}-1\over R_t}.
$$


It has maximum one and minimum exactly -1/R_t. Its frequency-N inverse
cosine coefficient is


$$
A_t={2p_N(R_t)\over R_t}e^{tN^\alpha}
 \sim {2p_N(r)\over r}e^{tN^\alpha}.
$$


The remaining inverse coefficients sum to o(e^{tN^alpha}), since there
are only N-1 lower frequencies and all P coefficients have magnitude
at most one (mean-one nonnegative P). This is uniform over R_t near r.

For q>=3 replace A_t cos(N phi) by A_t H_q(N phi), where H_q is the
classical optimal polynomial with first cosine coefficient one and
||H_q||=c_q=K_q/2. Its other cosine coefficients have absolute value
at most 2, uniformly in q. The output perturbation has norm at most


$$
E_t\le 2A_t\sum_{j\ge1}e^{-t((2j+1)N)^\alpha}
 =O(e^{-t[(3N)^\alpha-N^\alpha]})=o(\eta_t).
$$


Eventually E_t<=eta_t/[(r+1)R_t]. Normalizing by the actual output
maximum M_t in [1-E_t,1+E_t] preserves the required lower bound -1/r:


$$
{1/R_t+E_t\over1-E_t}\le{1\over r}.
$$


The normalized input norm is at most


$$
{c_q A_t+o(e^{tN^\alpha})\over1-E_t}
 =K_q{p_N(r)\over r}e^{tN^\alpha}+o(e^{tN^\alpha}),
$$


uniformly in q. Its degree is at most (2q-3)N, so it is feasible for
all d with q=q(d,N). For q=2 no reshaping or slack is needed: the
exact inverse of P_r already has the required constant 2.
Letting q increase in the finite constructions gives the unrestricted
upper constant pi/2, proving (2) and (3) for noninteger r.

## 6. Integer targets and the extra harmonic in the slack target

Now r=N. One cannot take a degree-N positive polynomial with maximum
N+1+eta, so the preceding same-degree slack step would be false.
Use instead the already valid adjacent-Fejer mixture


$$
I_t^*={(1-\eta_t)F_N+\eta_tF_{N+1}-1\over N+\eta_t}.
\tag{13}
$$


Choose a fixed gamma satisfying


$$
(N+1)^\alpha-N^\alpha<\gamma<(3N)^\alpha-N^\alpha,
 \qquad\eta_t=e^{-\gamma t}.
\tag{14}
$$


This interval is nonempty for every N>=2 and every alpha>0. The
frequency-N inverse coefficient is asymptotic to
2e^{tN^alpha}/[N(N+1)], as required because p_N(N)=1/(N+1).
The additional coefficient at N+1 divided by e^{tN^alpha} is
O(eta_t exp(t[(N+1)^alpha-N^alpha]))=o(1). All lower modes are also
negligible. The odd-multiple reshaping output error is o(eta_t) by the
upper inequality in (14), so the same normalization argument is valid.
For q>=3 the degree is max(N+1,(2q-3)N)=(2q-3)N; the extra harmonic
fits the allowed bandwidth. For q=2 again use the original inverse
Fejer polynomial with no slack or reshaping. This proves all statements
at integer targets as well.

## 7. The boundary r=1

The main statement deliberately uses r>1. For r=1 the cutoff N=1
positive-polynomial extremum is P=1+cos(phi), with p_1(1)=1/2. The
same leading unrestricted constant is pi/4 times e^t. A direct upper
construction avoids unnecessary slack: take an optimal odd-harmonic
H_q, filter it, and normalize by its maximum. Odd half-period symmetry
forces equal positive and negative extrema, so it is automatically
feasible for r=1. The higher harmonics vanish relative to the first as
t tends to infinity. The universal coefficient bound and tail cutoff
supply the matching lower constant; finite-band constants are K_q/2.
This boundary case can be included separately if desired.

## 8. Selection of the limiting output and input shapes

The explicit extremal output is not just one possible recovery sequence.
It is the limit selected by every asymptotically optimal sequence.

Fix $r>1$ and $\alpha>0$. Let $J_t$ be any feasible input with
$\|J_t\|_\infty/B_{t,\alpha}(r)$ tending to one. Translate its output
maximum to zero. Then


$$
K_{t,\alpha}J_t\longrightarrow {P_r-1\over r}
 \quad\hbox{uniformly on the circle}.
$$


The same conclusion holds if J_t is asymptotically optimal in any
degree class d_t>=N, with no restriction on how d_t varies with t.

**Proof.** Equations (2)-(3) imply a uniform bound on
exp(-t N^alpha)||J_t||_infty. The output tail above N therefore tends
uniformly to zero by (9). Because every output lies in [-1/r,1], its
first N Fourier coefficients form a bounded finite-dimensional vector.
Every sequence t_j tending to infinity has a further subsequence whose
outputs converge uniformly to a real degree-N polynomial I with mean zero,
I(0)=1 and I>=-1/r. Thus P=1+rI is admissible for (4).

The universal coefficient inequality gives


$$
|\widehat I_{t,N}|\le {2\over\pi}e^{-tN^\alpha}\|J_t\|_\infty
 \longrightarrow {p_N(r)\over r}
$$


as a limsup bound in the unrestricted case. For varying degree d_t,
use instead the classical coefficient inequality divided by K_(q(d_t,N))
and the uniform limit (3); its limsup is again p_N(r)/r. The limiting
P therefore has |P_hat(N)|<=p_N(r). Inequality (4) forces equality.
Uniqueness from Section 2.4 identifies P=P_r for every convergent
subsequence, proving convergence of the entire family.

There is also an input-shape consequence in the unrestricted case. Put


$$
A={\pi p_N(r)\over2r},\qquad
 f_t=e^{-tN^\alpha}J_t.
$$


Then, in the same phase convention,


$$
f_t\longrightarrow A\,\operatorname{sgn}(\cos N\phi)
 \quad\hbox{in }L^p(\mathbb T)\quad\hbox{for every }1\le p<\infty.
$$


Indeed a_t=||f_t||_infty tends to A, while output convergence gives
Re f_hat(t,N) tending to p_N(r)/r. Consequently the nonnegative quantity


$$
D_t=\left\langle
  [a_t-f_t\operatorname{sgn}(\cos N\phi)]|\cos N\phi|
 \right\rangle
 ={2a_t\over\pi}-\operatorname{Re}\widehat f_{t,N}
$$


tends to zero. On |cos(Nphi)|>=zeta, the L1 difference between f_t and
a_t sign(cos(Nphi)) is at most D_t/zeta. On the complementary set it is
at most 2a_t times that set's normalized measure, which tends to zero
as zeta tends to zero. First let t tend to infinity, then zeta tend to
zero. This proves L1 convergence. Uniform boundedness upgrades it to
every finite Lp. No L-infinity convergence is claimed: finite continuous
polynomials cannot converge uniformly to a function with jump points.

The input-shape conclusion also applies to asymptotically optimal
degree-limited families with d_t tending to infinity, because then
K_(q(d_t,N)) tends to pi/2. For a fixed finite bandwidth, only the output
selection statement above is asserted.

## 9. Finite lower and upper diagnostic certificates

For alpha>0 and x>0, monotonicity gives the explicit tail bound


$$
\sum_{k\ge M}e^{-tk^\alpha}
 \le e^{-tM^\alpha}+{t^{-1/\alpha}\over\alpha}
 \Gamma(1/\alpha,tM^\alpha).
\tag{15}
$$


The odd-multiple version is


$$
\sum_{j\ge1}e^{-t((2j+1)N)^\alpha}
 \le e^{-t(3N)^\alpha}+{t^{-1/\alpha}\over2N\alpha}
 \Gamma(1/\alpha,t(3N)^\alpha).
\tag{16}
$$


These follow by a decreasing-series integral comparison and are valid
also when alpha<1. They supply fully finite analytic inequalities; a
floating-point evaluation is still a numerical diagnostic, not a rounded
interval certificate.

Use (15) with M=N+1 in (11) to get epsilon_t^+, and compute
r_t^-=r(1-epsilon_t^+)/(1+r epsilon_t^+). When r_t^->N-1,


$$
B(r)\ge {\pi\over2r}p_N(r_t^-)e^{tN^\alpha}.
$$


For the upper side compute the exact finite inverse coefficients of
the selected slack target, the chosen norm c_q, and the error E_t^+
using (16). If E_t^+<=eta_t/[(r+1)R_t], then


$$
B(r)\le {c_q A_t+\sum_{k\ne N}|A_{t,k}|\over1-E_t^+}.
$$


The corresponding unrestricted infimum bound replaces c_q by pi/4,
which follows by taking q to infinity in a family of feasible finite
polynomials. It does not claim that a finite polynomial achieves that
infimum at the given finite parameters.

## 10. Conditions and limiting regimes

- The two-branch p_N(r), threshold, factors and pi/(2r) prefactor are proved above.
- The low-branch root statement requires N>=2, satisfied because r>1.
- The high-branch unit-circle-zero argument is valid; it does not merely
  establish a complex zero off the unit circle.
- At r=N the same-degree slack construction is impossible; the separate
  N+1 construction and both strict inequalities in (14) are essential.
- For alpha<1, the increasing-gap geometric tail bound from the mother
  paper cannot be used. Equations (9), (15), and (16) repair this.
- A fixed target r and a diverging attenuation t are not interchangeable
  with fixed t and diverging r. No conclusion for the latter alpha=1
  open case is inferred.
- The cited source comparison distinguishes the endpoint-product formula
  from the classical positive-polynomial methods used in its proof.

## 11. Reproducible diagnostics

Run `python analysis/strong_noise/verify_strong_noise.py` from the working
directory. The generated `STRONG_NOISE_DIAGNOSTICS.json` records 1707
passed assertions and zero failed assertions, including:

- Four exact symbolic identities for the branch formulas.
- Sixty-three extremal factors with N=2,...,10, both branch thresholds
  and integer endpoints, including unit-circle zeros.
- Twelve separate multistart constrained numerical optimizations of the
  full nonnegative coefficient vector. The largest absolute discrepancy
  from the analytic endpoint product is 5.52e-10.
- Twelve hundred feasible complex coefficient vectors checking the
  lower bound beyond the positive-coefficient construction.
- Twenty-seven finite upper/lower bound evaluations at alpha=0.5,1,2,
  with integer and noninteger target ratios and four finite bandwidth
  constants for each upper construction.

For example, the analytic envelopes, evaluated at 90 decimal digit
precision, give the following relative bounds after division by the
leading expression in (2):

| r | alpha | t | Lower bound | Upper bound |
|---|---|---|---|---|
| 1.2 | 0.5 | 30 | 0.99982229149 | 1.00005693102 |
| 2 | 0.5 | 80 | 0.99999497824 | 1.000000000000339 |
| 2.9 | 1 | 10 | 0.99970379910 | 1.00015970612 |
| 3 | 1 | 30 | 0.99999937808 | 1.000000000000238 |
| 4.8 | 2 | 1 | 0.99992597331 | 1.00048292637 |

These rounded numbers are diagnostic evaluations of rigorous analytic
inequalities, not outward-rounded numerical certificates. The mathematical
scope remains the proofs above.


\newpage

# Part V. A finite Gaussian resource certificate

# A finite Gaussian resource decision with independent certificates

## G1. Question and normalization

Let the externally imposed common phase error be a wrapped zero-mean Gaussian
with standard deviation $\sigma=1/5$ radians. Its Fourier multiplier is
$\kappa_k=\exp(-\sigma^2 k^2/2)=\exp(-k^2/50)$. The input is any real,
mean-zero, essentially bounded periodic current. We normalize the forward
maximum of its phase-averaged output to one, and allow input peak norm at most
four. Write $R_4$ for the supremal feasible forward/reverse ratio.

The certificate files prove


$$
\frac{82}{5}\le R_4<\frac{83}{5},\qquad
\frac{77}{87}\le\eta_4<\frac{39}{44},
\quad \eta_4=\frac{R_4-1}{R_4+1}.
\tag{G1}
$$


Thus the mathematical optimum efficiency lies between approximately
$88.5057\%$ and $88.6364\%$. These are bounds in a prescribed-noise waveform
model, not a temperature-dependent switching experiment or a claim about
the total critical-current budget of physical junction branches.

The lower endpoint in (G1) has a degree-128 trigonometric-polynomial witness.
The upper endpoint excludes **all** allowed bounded inputs, not just inputs
of degree 128. No optimization solver is trusted in this conclusion.

## G2. A universal dual lower bound

For any positive finite measure $\mu$ on the phase circle and any real $c$,
put


$$
g=K+K*\mu-c,\quad m_\mu=\mu(\mathbb T),\quad h_\mu=\int|g|\,dm.
$$


For a feasible input $J$, translate its output maximum to zero. Since
$\langle J\rangle=0$, evenness of $K$ gives


$$
1-\frac{m_\mu}{r}
\le (K*J)(0)+\int(K*J)\,d\mu
=\int Jg\,dm\le\|J\|_\infty h_\mu.
$$


Whenever $1-m_\mu/r>0$,


$$
B_K(r)\ge\frac{1-m_\mu/r}{h_\mu}.
\tag{G2}
$$


This inequality does not assume that $\mu$ is an optimal measure or that $c$
is an exact median. It is the elementary weak-duality consequence of the
finite-frontier framework. Thus rounded rational weights and an approximate
median remain admissible certificate data.

The supplied measure has the exact form


$$
\mu=\sum_j\frac{w_j}{2}
\left(\delta_{2\pi q_j/4096}+\delta_{-2\pi q_j/4096}\right),
\qquad w_j\in\mathbb Q_{\ge0},\quad q_j\in\mathbb Z.
$$


Its complete weights and indices are in `GAUSSIAN_CANDIDATE.json`. Symmetrizing
the measure is explicit; the floating-point optimizer's asymmetric weights
are not silently treated as a symmetric measure. If $\bar c$ is the rational
centered constant in that file, then $c=1+m_\mu+\bar c$ and


$$
g(x)=\sum_{k\ge1} a_k\cos(kx)-\bar c,\quad
a_k=2e^{-k^2/50}\left[1+\sum_jw_j\cos(2\pi kq_j/4096)\right].
\tag{G3}
$$


## G3. Global bounds from finitely many interval evaluations

Two elementary estimates close the gaps between grid values and entire
functions. They are part of the certificate, rather than assumptions that a
dense-looking plot is sufficient.

**Global extrema.** For a $C^2$ periodic function $f$ sampled at a uniform
grid of spacing $h$, let $M_2\ge\|f''\|_\infty$. At a global maximum or minimum
the first derivative vanishes; a nearest grid point lies at distance at most
$h/2$. Taylor's integral remainder gives


$$
\max f\le\max_{\rm grid}f+M_2h^2/8,\qquad
\min f\ge\min_{\rm grid}f-M_2h^2/8.
\tag{G4}
$$


For $f=\sum_{k=1}^D a_k\cos(kx)$ one may take
$M_2=\sum_{k=1}^D k^2|a_k|$. Applying (G4) to both $f$ and $-f$ bounds its
absolute norm. This estimate needs neither a simple extremum nor a verified
location of the actual maximum.

**Absolute-value quadrature.** Let $g_L$ be a real trigonometric polynomial
of degree at most $L$ and put
$M_1=\sum k|a_k|$, $M_2=\sum k^2|a_k|$. Its midpoint average on a uniform
$m$-cell partition, $h=2\pi/m$, satisfies


$$
\left|\int|g_L|\,dm-\frac1m\sum_{j=0}^{m-1}
|g_L((j+1/2)h)|\right|
\le h^2\left(\frac{M_2}{24}+\frac{LM_1}{4\pi}\right).
\tag{G5}
$$


To prove this, a nonzero trigonometric polynomial of degree $L$ has at most
$2L$ zeros on one circle, counting multiplicity. On a cell whose interior
has no zero, $|g_L|$ has a fixed sign representation and midpoint integral
error at most $M_2h^3/24$. On a cell containing a zero, the Lipschitz estimate
gives error at most $M_1\int_{-h/2}^{h/2}|x|dx=M_1h^2/4$.
There are at most $2L$ such cells. Divide the sum by $2\pi$ and bound the
number of the other cells by $m$, obtaining (G5). A root on a cell boundary
does not cause a zero in either cell interior; the same smooth bound extends
to the boundary. Constant and identically zero polynomials satisfy the
inequality directly.

For the infinite Gaussian series in (G3), its truncation after $L$ has error


$$
\|g-g_L\|_\infty\le
2(1+m_\mu)\frac{e^{-(L+1)^2/50}}{1-e^{-(2L+3)/50}}.
\tag{G6}
$$


Indeed $(L+1+j)^2\ge(L+1)^2+(2L+3)j$ for all integers $j\ge0$.
Adding (G6) to the upper side of (G5) gives a rigorous upper bound for
$h_\mu$, and therefore a rigorous lower bound in (G2).

## G4. The polynomial feasibility certificate

The exact rational numbers $A_1,\ldots,A_{128}$ in the candidate file define
$J(x)=\sum A_k\cos(kx)$, so its mean is exactly zero. Its output is
$I(x)=\sum A_ke^{-k^2/50}\cos(kx)$. Directed intervals evaluate $I(0)$, all
grid values on the grid of size 4096, and the two curvature bounds in (G4).

The verifier checks the strict inequalities


$$
I(0)>0,\qquad
\min_{\rm grid} I-M_{2,I}h^2/8+\frac{I(0)}{82/5}>0,
\qquad
\frac{\max_{\rm grid}|J|+M_{2,J}h^2/8}{I(0)}<4.
\tag{G7}
$$


Let $M=\max I\ge I(0)$. The normalized input $J/M$ has output maximum one,
input norm less than four, and reverse floor at least $-1/(82/5)$.
Normalizing by the **actual** maximum makes the floor less negative. Thus
(G7) proves feasibility without assuming that the origin is the output's
global maximum.

The dual certificate uses $L=48$ and 8192 midpoint cells. It evaluates (G2)
at $r=83/5$ and certifies a lower capacity bound strictly greater than four.
The strict upper endpoint for $R_4$ follows either from the continuous
strict frontier established in F3 or directly from (G2): if $h_{\rm ub}$ is
the certified denominator upper bound and $4h_{\rm ub}<1$, then any feasible
$r$ with budget four obeys
$r\le m_\mu/(1-4h_{\rm ub})<83/5$.

## G5. Arithmetic and reproducibility

`generate_gaussian_candidate.py` uses a sampled linear program only to find
candidate data. The delivered candidate consists solely of finite decimal
rationals, rational targets and integer phase indices. Its verification is
independent of SciPy, HiGHS and the saved optimizer objective.

`verify_gaussian_certificate.py` uses `mpmath.iv` at 60 decimal working
digits. Every arithmetic, exponential, cosine and $\pi$ evaluation is an
interval. The printed decimal enclosures are widened by exact integer
operations on the binary interval endpoints; display rounding is not
treated as a proof. The report binds both JSON input and verifier SHA-256.
The trusted computational base includes Python and the stated interval
implementation. This is not a Lean-checked computation or an independent
external peer review.

The initial degree-128 sampled candidate at $r=16.5$ did **not** certify
all-input impossibility: its derived all-input dual bound was only about
$3.9698$ even before quadrature allowance. That attempt was rejected. The
reported upper endpoint was consequently moved to $16.6$ and separately
certified. The distinction between a finite-bandwidth solver objective and
an all-input bound is substantive and is retained in the research record.

## G6. Comparisons and limits

A fair evaluation must include the original noise-aware inverse-Fejér
construction as well as a published conceptual finite-harmonic family. The
baseline calculations are reported separately with their own scope and
arithmetic evidence. The present certificate does not establish an
equivalence between peak norm and total physical junction strength.

The parameter choice $\sigma=0.2$ and budget four is an explicit mathematical
design scenario, not an experimentally inferred device parameter. A single
certified scenario supports the applicability of the finite-frontier
method; it does not by itself establish a physical circuit realization.


\newpage

# Part VI. Fair complete-family baseline comparisons

# Public waveform and noise-aware Fejér benchmarks at a common peak budget

## 1. Primary source and comparison scope

The public family is the conceptual harmonic waveform in Rubén Seoane
Souto, Martin Leijnse and Constantin Schrade, *The Josephson diode effect
in supercurrent interferometers*, arXiv:2205.04469v1, Supplement II.1,
Eq. (9):


$$
J_M(\phi)=\sum_{k=1}^{M}\frac{\cos[k(\phi-\pi/2)]}{\sqrt{k}}.
\tag{1}
$$


The author manuscript and its bibliographic record were directly read:

- [Author manuscript, including Supplement Eq. (9)](https://arxiv.org/html/2205.04469v1).
- [arXiv bibliographic record](https://arxiv.org/abs/2205.04469), which lists
  the journal reference *Physical Review Letters* **129**, 267702 (2022)
  and DOI 10.1103/PhysRevLett.129.267702.

The manuscript calls this a conceptual example. The physical QPC array
family is separately defined in Supplement Eq. (12) and Table 1. Here M
counts harmonics, not junctions. This report does not optimize the QPC
transmissions or fluxes in that separate device family, and does not claim
to have checked the publisher's final PDF.

We apply an external Gaussian phase convolution with t=0.02=1/50 to
both benchmarks. This additional noise model and the common resource
constraint are part of the present comparison, not a claim about what
the cited paper simulated. The observable is the extrema of the averaged
CPR at a fixed forward output. It is not an identified dynamical switching
current or an established total device resource.

The second comparison family is the manuscript's existing inverse-Fejér
construction, including all adjacent-order continuous mixtures. Its
noise-aware deconvolution is retained. This is a stronger baseline than
the untreated public waveform; neither the Fejér kernel nor this baseline
construction is presented here as a new invention.

## 2. Common normalization and headline results

Translate theta=phi-pi/2, which changes none of the extrema or costs. Put


$$
a_k=\frac{e^{-k^2/50}}{\sqrt{k}},\quad
 I_M(\theta)=\sum_{k=1}^M a_k\cos(k\theta),\quad
 S_M=\sum_{k=1}^M\frac1{\sqrt{k}},\quad
 A_M=\sum_{k=1}^M a_k.
$$


All coefficients are positive, so the triangle inequality, with equality
at theta=0, gives exact identities


$$
\|J_M\|_\infty=S_M,\qquad \max I_M=A_M.
$$


Consequently the cost at delivered forward maximum one and the actual
rectification ratio are


$$
C_M={S_M\over A_M},\qquad
 r_M={A_M\over-\min_{\theta}I_M(\theta)}.
\tag{2}
$$


The comparison imposes C<=4. In particular, it does not compare an
unnormalized input peak against a normalized output waveform.

| Family | Complete parameter range admitted by cost <=4 | Best actual ratio |
|---|---|---|
| Public 1/sqrt(k) waveform | Integers 1<=M<=55 | M=16; 5.58001949383798186658... |
| Inverse-Fejér integer outputs | Integers 1<=n<=14 | n=14; exactly 14 |
| Inverse-Fejér adjacent-order mixtures | All mixtures below the budget, including the fractional n=14 branch | n=14, eta=0.03731351163797408749...; 14.06901959290432667397... |

For the public family, M=16 is uniquely optimal even if the cost constraint
is removed. The rigorous bounds established below are


$$
\sup_{M\ge1}r_M<5.581,
 \qquad
 \sup_{\substack{\text{adjacent inverse-Fej\'er mixtures}\\ C\le4}}r<14.071.
\tag{3}
$$


Both may therefore be used as complete-family comparisons with a
separately certified candidate at r=16.4. They make no assertion about
all QPC circuits, all positive-polynomial constructions, or all physically
realizable inputs.

## 3. Exact public-family budget cutoff

The reciprocal cost A_M/S_M is the weighted average of the strictly
decreasing numbers e^{-k^2/50}, with positive weights 1/sqrt(k). Adding
the next, strictly smaller attenuation decreases this average. Therefore
C_M is strictly increasing in M, without numerical assumptions.

Exact-rational enclosures from the companion script give


$$
\begin{aligned}
 3.999009024392310777806413028784
 &< C_{55}<3.999009024392310777806413028785,\\
 4.038772082091553369262821784273
 &< C_{56}<4.038772082091553369262821784274.
\end{aligned}
$$


This proves that the cost constraint admits precisely M=1,...,55. The
cutoff is not an arbitrary truncation of a parameter search.

At the optimum M=16,


$$
C_{16}=1.983765631402474837616888420219\ldots.
$$


The fact that this family leaves some budget unused is a feature of its
fixed spectral weights. Adding more harmonics can increase the bare peak
while leaving the delivered profile almost unchanged; it does not force
the best ratio to occur at the largest feasible M.

## 4. A uniform bound for every M>=17

The coefficients a_k are strictly positive and decreasing. At theta=pi,


$$
I_M(\pi)=\sum_{k=1}^M(-1)^k a_k.
$$


Every successive odd-even pair is negative. Thus, for every M>=17,


$$
I_M(\pi)\le I_{18}(\pi)<0.
\tag{4}
$$


For M=17, this follows from I_17(pi)=I_18(pi)-a_18. For even M>=18,
append negative pairs; an odd final term makes the sum still smaller.
No assertion about where the global minimum lies is needed. Equation (4)
gives


$$
r_M\le {A_\infty\over -I_{18}(\pi)},
 \qquad A_\infty=\sum_{k=1}^\infty a_k.
\tag{5}
$$


Here the infinite sum has an explicit remainder. For k>=41,


$$
{a_{k+1}\over a_k}
 =e^{-(2k+1)/50}\sqrt{k\over k+1}
 \le e^{-83/50}.
$$


Consequently


$$
A_{40}\le A_\infty
 \le A_{40}+{a_{41}\over1-e^{-83/50}}.
\tag{6}
$$


The interval computation retains this entire tail, obtaining


$$
\begin{aligned}
3.360672661719311777261707900108
&< A_\infty<3.360672661719312260562040458531,\\
{A_\infty\over-I_{18}(\pi)}
&<5.578899602369178281516715864355<5.580.
\end{aligned}
$$


Thus every M>=17 is ruled out as a competitor to M=16 by one finite
certificate and an analytic tail bound, including every M above the
budget cutoff.

## 5. The finite comparison and the M=16 global minimum

For M=1,...,15 the script supplies a negative pointwise witness. Writing
x=cos(theta) gives I_M(theta)=sum a_k T_k(x), where T_k is a Chebyshev
polynomial and x ranges over [-1,1]. The witness points are exact rational
numbers. A negative witness value v_M gives r_M<=A_M/(-v_M), whether or
not it is a stationary point.

Odd M use x=-1. The even-M witnesses are

| M | Rational witness x |
|---|---|
| 2 | -375418/1000000 |
| 4 | -783897/1000000 |
| 6 | -894246/1000000 |
| 8 | -938704/1000000 |
| 10 | -961488/1000000 |
| 12 | -975759/1000000 |
| 14 | -987062/1000000 |

Exact interval evaluation proves r_M<5.580 for every M<=15. All individual
witness values and resulting ratio bounds are retained in the JSON file.

For M=16, the true minimum is enclosed by the rational-polynomial procedure
in Section 8. It gives


$$
\begin{aligned}
3.359265077864141810033444057532
&< A_{16}<3.359265077864141810033444057533,\\
-0.602016728001359100017520815255
&<\min I_{16}<-0.602016728001359100017520815254,\\
5.580019493837981866579631597399
&< r_{16}<5.580019493837981866579631597400.
\end{aligned}
\tag{7}
$$


The rational surrogate has exactly one stationary point on [-1,1]. This
fact is independently checked by exact Sturm sign variations. The original
transcendental-coefficient polynomial is controlled by a uniform error
bound; its minimum is not inferred by silently treating the midpoint
coefficients as exact original coefficients.

Equations (5)-(7) and the small-M witnesses prove that M=16 is the unique
maximizer among all positive integers. A numerical phase estimate for its
negative minimum is theta about 3.08611982. This phase estimate is not used
in the certificate. In particular, substituting theta=pi for the true
minimum would give an incorrect value for r_16.

The manuscript's sentence after Supplement Eq. (11) is also not used:
the unnormalized alternating series sum (-1)^k/sqrt(k) does not tend to
zero. Pairing already makes its limit at most -(1-1/sqrt(2))<0. Our
comparison uses exact finite sums, the actual full-circle minimum, and
the attenuated tail in (6).

## 6. The noise-aware inverse-Fejér integer baseline

Let


$$
F_n(\theta)={1\over n+1}\left|\sum_{j=0}^n e^{ij\theta}\right|^2,
 \qquad I_n={F_n-1\over n}.
$$


The output has maximum one and minimum -1/n, so its ratio is exactly n.
Undoing the specified Gaussian convolution gives positive input cosine
coefficients. Its exact peak cost is therefore


$$
V_n={2\over n}\sum_{k=1}^n
 \left(1-{k\over n+1}\right)e^{k^2/50}.
\tag{8}
$$


These costs strictly increase. For a short proof, write V_n as the
weighted average of the increasing sequence b_k=e^{k^2/50}, with weights


$$
w_{n,k}={2(n+1-k)\over n(n+1)},\qquad 1\le k\le n.
$$


For 1<=m<=n their cumulative weights satisfy


$$
\sum_{k\le m}w_{n+1,k}-\sum_{k\le m}w_{n,k}
 ={2m(m-n-1)\over n(n+1)(n+2)}<0.
$$


Thus the distribution shifts strictly to larger k, and summation by parts
against strictly increasing b_k proves V_(n+1)>V_n.

The certified values are


$$
\begin{aligned}
V_{14}&=3.944589240186358713700471242988\ldots<4,\\
V_{15}&=5.334288169211959667953265427286\ldots>4.
\end{aligned}
$$


The entire integer baseline consequently admits exactly n=1,...,14, and
its best ratio is 14.

## 7. Optimize all adjacent-order continuous Fejér mixtures

Consider every n>=1 and 0<=eta<=1, with


$$
P_{n,\eta}=(1-\eta)F_n+\eta F_{n+1},\qquad
 I_{n,\eta}={P_{n,\eta}-1\over n+\eta}.
\tag{9}
$$


The maximum of P is n+eta+1 at zero, so the output maximum is exactly one.
Its true ratio is


$$
r(n,\eta)={n+\eta\over1-\min P_{n,\eta}}.
\tag{10}
$$


This can exceed the merely guaranteed ratio n+eta. Consecutive Fejér
kernels have no common nontrivial unit-circle zero, so a mixture with
0< eta<1 has a positive minimum.

The inverse-filtered input still has positive cosine coefficients. Its
peak cost is exactly


$$
C(n,\eta)={(1-\eta)nV_n+\eta(n+1)V_{n+1}\over n+\eta}.
\tag{11}
$$


For fixed n this increases strictly from V_n to V_(n+1). Every mixture
with n>=15 therefore exceeds cost four. Every mixture with n<=13 has
degree at most 14 and hence ratio at most 14 by the classical degree cap.
The remaining branch is n=14, where (11) gives precisely


$$
0\le\eta\le\eta_*=
 {14(4-V_{14})\over15V_{15}-14V_{14}-4}
 =0.037313511637974087486302414774\ldots.
\tag{12}
$$


### 7.1. A simple strict bound covering the entire mixed family

At every nontrivial (n+1)st root of unity, F_n=0 and F_(n+1)=1/(n+2).
Thus


$$
\min P_{n,\eta}\le{\eta\over n+2},\qquad
 r(n,\eta)\le {n+\eta\over1-\eta/(n+2)}.
$$


The right side increases with eta. For n=14 and eta<=eta_* this gives


$$
r(14,\eta)\le {14+\eta_*\over1-\eta_*/16}
 <14.070126375654583679714968254020<14.071.
\tag{13}
$$


Together with the other-n arguments, (13) is already an analytic
full-family upper bound at cost four. No search for the actual minimum
is required to establish it.

### 7.2. The actual optimum occurs at the cost boundary

For completeness, the actual ratio in (10) is strictly increasing over
the feasible eta interval. Define


$$
h_\eta(\theta)={1-P_{n,\eta}(\theta)\over n+\eta},
 \qquad r(n,\eta)={1\over\max_\theta h_\eta(\theta)}.
$$


For fixed theta its derivative has the sign of


$$
(n+1)F_n(\theta)-nF_{n+1}(\theta)-1.
\tag{14}
$$


At a point minimizing P_(n,eta), the preceding root-of-unity witness and
positivity imply


$$
F_n(\theta)\le {\eta\over(n+2)(1-\eta)}.
$$


This is strictly below 1/(n+1) whenever eta<(n+2)/(2n+3). Hence (14) is
strictly negative at every active minimum throughout our interval, since
eta_*<16/31. A direct comparison avoids differentiating the minimum:
for eta_2>eta_1 choose a minimizer at eta_2; its h value decreases strictly
with eta and its value at eta_1 is bounded above by the maximum at eta_1.
Therefore max h decreases strictly and the actual ratio increases strictly.

The global mixed-family optimum is consequently n=14, eta=eta_*.
Exact rational-polynomial certification gives


$$
\begin{aligned}
0.002253609859378081032367357604
&<\min P_{14,\eta_*}<0.002253609859378081032367357606,\\
14.069019592904326673974610123912
&< r(14,\eta_*)<14.069019592904326673974610123915.
\end{aligned}
\tag{15}
$$


The nominal guaranteed ratio is only
14.037313511637974087486302414774..., so reporting that value as the best
actual performance would understate this noise-aware baseline.

## 8. Exact arithmetic and the trust boundary

The companion script uses Python's exact integers and `Fraction` arithmetic
for all certified inequalities. It constructs a rational lower/upper
enclosure for each coefficient as follows.

1. For sqrt(k), compute the integer square root of k times 10^180. The
   adjacent multiples of 10^-90 enclose the true square root.
2. For exp(x), x>=0 rational, take the positive Taylor sum through order L.
   If L+2>x, the remaining tail is bounded by

$$
{x^{L+1}/(L+1)!\over1-x/(L+2)}.
$$

   Stop only once this bound is below 10^-100. Reciprocal intervals give
   exp(-x). All coefficients are then rounded outward to a 75-digit grid.
3. For a global minimum, let c_k be the rational midpoint of each
   Chebyshev coefficient interval, and q(x)=sum c_k T_k(x). If epsilon is
   the sum of the interval radii, then the true f satisfies

$$
\sup_{[-1,1]}|f-q|\le\epsilon
$$

   because |T_k(x)|<=1. Therefore their minima differ by at most epsilon.
4. Convert q to an exact polynomial over QQ. Isolate the real roots of q'
   with rational brackets of width at most 10^-34. Construct an exact
   Sturm chain and independently check the sign-variation difference in
   every bracket, over [-1,1], and over the full real line. Every relevant
   critical point is accounted for. Evaluate q at each bracket and at the
   endpoints by rational interval Horner evaluation, then add the uniform
   coefficient perturbation error.

The M=16 surrogate has one real critical point, inside [-1,1]. The mixed
Fejér surrogate has fourteen real critical points, thirteen inside the
domain. The certificate retains their exact brackets, Sturm counts and
variations, original coefficient enclosures, surrogate coefficients, and
the perturbation radius. It does not need the true transcendental
polynomial to have exactly the same roots as its surrogate.

This is a reproducible exact-arithmetic computational certificate. Its
trusted components are Python integer/Fraction arithmetic, integer square
root, SymPy's exact rational polynomial operations and Sturm-chain
construction, and the analytic bounds explained above. It is not a
Lean/kernel-checked proof. No floating coefficient sign, grid-only
minimum, omitted harmonic tail, or assumed reverse-peak phase enters the
certified inequalities.

## 9. Reproduction and artifact binding

Run from the working directory:

```sh
python analysis/benchmark/verify_public_waveform.py
```

The run produces `PUBLIC_WAVEFORM_CERTIFICATE.json` with **90 passed
assertions and zero failed assertions**. The JSON records the SHA-256 of
the precise script that generated it, Python and SymPy versions, and the
exact-arithmetic trust boundary. The surrounding text supplies the
analytic arguments that reduce the infinite parameter families to those
finite certificate checks.

These results support a controlled comparison between specified waveform
families. They do not establish a physical device resource equivalence;
the explicitly defined positive-energy model is treated in Parts VIII–IX.


\newpage

# Part VII. Additional primary sources and reading scope

## S1. A note on some extremal problems for trigonometric polynomials

Holger Dette, Viatcheslav B. Melas.
[Primary source or official record](https://eldorado.tu-dortmund.de/server/api/core/bitstreams/4f267e2e-134a-4473-a219-f6fa453b6a9e/content).
Reading scope: author report, relevant full-text definitions and Theorems 2.1, 3.1, 4.2, 5.1 and surrounding proofs; not all final examples or final published version.
Direct prior solution of the all-degree fixed-single-Fourier-coefficient uniform-norm extremal problem. The pure harmonic staircase must be deducted from novelty; no phase-filtered diode capacity claim is inferred.

## S2. Josephson Diode Effect in Supercurrent Interferometers

Ruben Seoane Souto, Martin Leijnse, Constantin Schrade.
DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702).
[Primary source or official record](https://arxiv.org/html/2205.04469v1).
Reading scope: author v1 main model and efficiency-optimization sections; supplemental II.1 Eqs. (9)-(11), II.2 Eq. (12) and Table I, II.3 bound; no full QD Hamiltonian or AC supplement audit; associated official publication metadata verified, published PDF not obtained.
Its finite junction count bound and realizable device design are different from arbitrary bounded CPR under fixed external convolution.
arXiv official submission record lists only v1 dated 2022-05-09; exact formula is verified in this author manuscript, not final journal supplement.

## S3. About Physical Review Letters

[Primary source or official record](https://journals.aps.org/prl/about).
Reading scope: official scope and acceptance criteria.

## S4. Double-Fourier engineering of Josephson energy-phase relationships applied to diodes

A. Mert Bozkurt, Jasper Brookman, Valla Fatemi, Anton R. Akhmerov.
DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204).
[Primary source or official record](https://arxiv.org/html/2307.04830v4).
Reading scope: author full-text Sections 2-4 and 6; final university-hosted published PDF title page and relevant agreement checked.
Noise comparison is +/-2% junction-strength disorder. It does not establish external common-terminal phase averaging or its capacity optimum.
Eq. (6) common positive-energy offset suppresses changes only in lowest Fourier components; residual alias modes and total positive arm budget require separate accounting for any physical achievability claim.
Finite arm count does not imply finite harmonic degree; LS reference E_J(x_0)=1 is not the normalized input-peak budget; reported disorder varies junction strengths rather than common terminal phase.

## S5. Superconducting diode from flux biased Josephson junction arrays

Rafael Haenel, Oguzhan Can.
[Primary source or official record](https://arxiv.org/pdf/2212.02657).
Reading scope: relevant full text Sections II.A-II.B, III.A-III.B and IV; Eqs. (8)-(14), Table I and terminal-voltage relation directly checked for comparison admissibility.
Finite harmonics are in internal phase phi_1 with n_1/n_k=k, not the common terminal phase; terminal Gaussian averaging requires a factor n_1 in the phase calibration.

## S6. Thermodynamic Constraints on Perfect Equilibrium Superconducting Diodes

Pavan Hosur.
DOI: [10.1103/p9rp-wc9d](https://doi.org/10.1103/p9rp-wc9d).
[Primary source or official record](https://arxiv.org/html/2512.21384v3).
Reading scope: main model/introduction and Appendix B relevant Fourier constraints; not a full proof audit.
Equilibrium regularity and finite-harmonic obstruction; not external-noise inverse-capacity minimization

## S7. Superconducting Decoherence and Thermal Quenching of the Josephson Diode Effect in Low-Dimensional Josephson Systems

F. Yang, C. Y. Dong, Joshua A. Robinson, L. Q. Chen.
DOI: [10.1103/sm15-rsjt](https://doi.org/10.1103/sm15-rsjt).
[Primary source or official record](https://arxiv.org/html/2602.16242v3).
Reading scope: main model, Eqs. (10)-(19), results and selected Supplemental Section SII/SIII passages; not entire microscopic derivation.
Self-consistent phase fluctuations and stronger high-harmonic suppression are prior physical content.
Its temperature-dependent microscopic closure and zero-temperature-normalized efficiency Eq. (19) differ from a fixed external phase convolution and same-condition peak ratio.

## S8. Numerical approximation of bang-bang controls for the heat equation: an optimal design approach

Arnaud Munch, Francisco Periago.
[Primary source or official record](https://www.dmae.upct.es/~fperiago/archivos_investigacion/heat_bang_bang.pdf).
Reading scope: abstract and Introduction pp.1-3, conclusions pp.19-20 and selected numerical interpretation; no full algorithm proof audit.
Existing L-infinity minimum-amplitude heat control duality, sign-adjoint structure and uniqueness; different time-space endpoint control constraints

## S9. On an Extremal Problem Involving Harmonic Functions

E. J. P. Georg Schmidt.
DOI: [10.4153/CMB-1988-010-6](https://doi.org/10.4153/CMB-1988-010-6).
[Primary source or official record](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B2338204310996C8F180144B08974FED/S0008439500001156a.pdf/on-an-extremal-problem-involving-harmonic-functions.pdf).
Reading scope: published full text pp.63-67, problem, Theorem 1 and proof structure; remaining technical boundary proof not completely audited.
Bounded harmonic point-value extremum with normalized interior value already has unique bang-bang boundary data. Does not assert the present full-circle floor bifurcation.

## S10. Minimal Interpolation for Harmonic Functions

Eliyahu Beller, Stephen D. Fisher, Bernard Pinchuk.
DOI: [10.1112/jlms/s2-25.2.297](https://doi.org/10.1112/jlms/s2-25.2.297).
[Primary source or official record](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/jlms/s2-25.2.297).
Reading scope: official abstract and metadata ONLY; publisher PDF inaccessible/redirects to abstract.
Published abstract covers convex finite-point harmonic interpolation minimum norm, including p=infinity. Detailed theorem overlap cannot be certified without full text.

## S11. On some extremal problems for analytic functions with constraints on real or imaginary parts

Juliette Leblond, Dmitry Ponomarev.
DOI: [10.1007/978-3-319-62362-7_8](https://doi.org/10.1007/978-3-319-62362-7_8).
[Primary source or official record](https://www-sop.inria.fr/members/Juliette.Leblond/Papiers/Leblond-Ponomarev_corr.pdf).
Reading scope: author deposit front matter, abstract and Problems 0-2 only.
Adjacent constrained Poisson inversion in a Hilbert setting; not direct L-infinity whole-circle optimum

## S12. Non-Negative Trigonometric Polynomials with Constraints

Stephan Ruscheweyh.
DOI: [10.4171/ZAA/191](https://doi.org/10.4171/ZAA/191).
[Primary source or official record](https://ems.press/content/serial-article-files/34352?nt=1).
Reading scope: published text Sections 1-3 and opening of Section 4; Theorem A, Theorems 1-2 and surrounding proof; not full final applications.
Szász Toeplitz eigenvalue extremal principle and prescribed-zero refinement are classical general frameworks. No exact p_N(r) tradeoff identified in the read sections.

## S13. Interpolation type problems in the class of positive trigonometric polynomials of fixed order

P. Delsarte, Y. Genin, Y. Kamp.
DOI: [10.1007/BF02551820](https://doi.org/10.1007/BF02551820).
[Primary source or official record](https://link.springer.com/article/10.1007/BF02551820).
Reading scope: official abstract, metadata and references ONLY; subscription full text not retrieved.
General feasible-region boundary of coefficient linear combinations in nonnegative trigonometric polynomials, via Toeplitz extreme eigenvalues. This is a method predecessor, not verified direct occurrence of the proposed explicit p_N(r) formula.

## S14. Discrete Transforms, Semidefinite Programming, and Sum-of-Squares Representations of Nonnegative Polynomials

Tae Roh, Lieven Vandenberghe.
DOI: [10.1137/040612646](https://doi.org/10.1137/040612646).
[Primary source or official record](https://www.seas.ucla.edu/~vandenbe/publications/nnp.pdf).
Reading scope: published author-hosted PDF abstract, Introduction and displayed Gram coefficient representation; no full algorithm audit.
General finite semidefinite encoding of nonnegative univariate trigonometric polynomials and applications in signal/control optimization are established; model-specific uniform truncation error remains separately assessable.

## S15. Sion minimax theorem

Maurice Sion, *On general minimax theorems*, Pacific Journal of Mathematics 8(1), 171–176 (1958), DOI [10.2140/pjm.1958.8.171](https://doi.org/10.2140/pjm.1958.8.171). The proof uses Corollary 3.5, printed p.174, permitting one compact side. [Official full text](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf).

## S16. Interval arithmetic implementation

[mpmath 1.3.0 contexts documentation](https://mpmath.org/doc/current/contexts.html), interval arithmetic section. It describes enclosure semantics and also labels interval support experimental. The certificate uses elementary interval arithmetic, exp, cos and pi; its trusted computational base is disclosed. It is not a proof-assistant kernel certificate.


\newpage

# Part VIII. Physical resource costs for positive Josephson arrays under common phase noise

## P.1. The physical class and the quantity optimized

Consider the classical two-junction arm used by Bozkurt, Brookman, Fatemi,
and Akhmerov [P1, Section 2, equations (2)--(5)]. Its two positive Josephson
energies are $E_1,E_2$. Put

$$
E=E_1+E_2,\qquad
 \tau=\frac{4E_1E_2}{(E_1+E_2)^2}\in(0,1],\qquad
 U_\tau(\phi)=\sqrt{1-\tau\sin^2(\phi/2)}.
$$

The effective arm energy is $-E U_\tau$. Its current, in units with
$\Phi_0=\hbar/(2e)$, is $(E/\Phi_0)q_\tau$, where

$$
q_\tau(\phi)=-U_\tau'(\phi)
 =\frac{\tau\sin\phi}{4\sqrt{1-\tau\sin^2(\phi/2)}}.
$$

The classical approximation neglects charging energy. At $\tau=1$,
$q_1$ means the bounded almost-everywhere derivative of
$-|\cos(\phi/2)|$. Its value at the jump does not affect the averaged
current. Every arm with $\tau<1$ has an analytic current law. Conversely,
any prescribed $E>0$ and $0<\tau\le1$ correspond to the positive
junction energies

$$
E_1=\frac E2\bigl(1+\sqrt{1-\tau}\bigr),\qquad
 E_2=\frac E2\bigl(1-\sqrt{1-\tau}\bigr).
$$


A finite positive array has arbitrary terminal phase offsets
$\theta_j$, arm energies $E_j>0$, and effective transparencies
$0<\tau_j\le T$. Its bare dimensionless current is

$$
j(\phi)=\sum_{j=1}^N E_j q_{\tau_j}(\phi-\theta_j).
$$

All arms experience the same independently specified additive terminal
phase error. We take a wrapped Gaussian error of variance $2t$, with
$t>0$ fixed, so the delivered current $I=K_t*j$ has Fourier
multiplier $\kappa_k=e^{-tk^2}$. The terminal phase has the fixed period
$2\pi$; no change of phase coordinate is allowed as the array changes.

Normalize the delivered positive maximum to one. The resource
$M=\sum_j E_j$ then equals the physical total junction energy divided
by $\Phi_0$ times the delivered forward current. It is not the bare
waveform's peak norm. Let

$$
\mathcal A_{t,T}(n)=\inf\left\{\sum_jE_j:
       \max_\phi I(\phi)=1,\quad
       \min_\phi I(\phi)\ge-\frac1n\right\},
       \qquad n\ge1,
$$

where the infimum ranges over all finite arrays in this class, including
arbitrary mixed transparencies below the cap and arbitrary arm counts.
The corresponding rectification efficiency is at least
$(n-1)/(n+1)$.

The theorem below concerns this equilibrium current observable and the
specified external convolution. It makes no statement about dynamical
switching, endogenous phase fluctuations, capacitance, thermal activation,
or a finite fabrication budget for the phase offsets themselves.

## P.2. Inherited Fourier facts and explicit uniform estimates

We use normalized Fourier coefficients
$\widehat f_k=\int_0^{2\pi}f(\phi)e^{-ik\phi}\,d\phi/(2\pi)$, and put
$b_k(\tau)=|\widehat q_{\tau,k}|$ for $k\ge1$. Introduce

$$
\rho=\frac{1-\sqrt{1-\tau}}{1+\sqrt{1-\tau}}\in(0,1],
 \qquad \tau=\frac{4\rho}{(1+\rho)^2}.
$$

The physical kernel, its coefficient sign and monotonicity, its positive
integral representation, and its fixed-parameter asymptotics are prior
ingredients. We reproduce the derivations to fix all normalizations and
to obtain bounds uniform up to both transparency endpoints.

**Lemma P.1.** For every $k\ge1$,

$$
\widehat q_{\tau,k}=i(-1)^k b_k(\tau),\qquad
 b_k(\tau)=\frac{k\rho^k}{\pi(1+\rho)}
  \int_0^1u^{k-3/2}\sqrt{(1-u)(1-\rho^2u)}\,du.       \tag{P1}
$$

The coefficient $b_k$ is positive, continuous, and strictly increasing
on $(0,1]$. The following explicit estimates hold simultaneously for
all $k\ge1$ and $0<\rho\le1$:

$$
\frac{\rho^k}{2\pi k}\le b_k(\tau)
                 \le\frac{\rho^k}{2\sqrt k}.          \tag{P2}
$$

In particular,

$$
b_k(1)=\frac{k}{2\pi(k^2-1/4)}.                       \tag{P3}
$$

For each fixed $0<\tau<1$,

$$
b_k(\tau)\sim
 \frac{\sqrt{1-\rho^2}}{2\sqrt\pi(1+\rho)}
       \frac{\rho^k}{\sqrt k}
 =\frac{(1-\tau)^{1/4}\rho^k}{2\sqrt{\pi k}}.
                                                               \tag{P4}
$$


*Proof.* Write

$$
\sqrt{1-x}=1-\sum_{j\ge1}a_jx^j,\qquad
 a_j=\frac{\Gamma(j-1/2)}{2\sqrt\pi\,\Gamma(j+1)}>0,
 \qquad \sum_{j\ge1}a_j=1.
$$

The coefficient at frequency $k$ of $\sin^{2j}(\phi/2)$ equals
$(-1)^k4^{-j}\binom{2j}{j-k}$ when $j\ge k$, and is zero otherwise.
Thus $(-1)^{k-1}\widehat U_{\tau,k}$ is a power series in $\tau$
whose nonzero coefficients are positive. It starts at degree $k$.
The energy expansion is uniformly absolutely convergent even at
$\tau=1$, which proves the coefficient sign, continuity, and strict
monotonicity. Fourier differentiation gives
$\widehat q_{\tau,k}=-ik\widehat U_{\tau,k}$, also for the Lipschitz
endpoint energy in the weak derivative sense.

For $\rho<1$, expand

$$
U_\tau(\phi)=\frac1{1+\rho}
       \sqrt{1+\rho e^{i\phi}}\sqrt{1+\rho e^{-i\phi}}.
$$

Coefficient multiplication gives

$$
(-1)^{k-1}(1+\rho)\widehat U_{\tau,k}
  =\rho^k\left(a_k-\sum_{m\ge1}a_{k+m}a_m\rho^{2m}\right).
$$

Insert
$a_l=\pi^{-1}\int_0^1u^{l-3/2}(1-u)^{1/2}\,du$. Summing the positive
convergent series under this integral turns the expression in parentheses
into
$\pi^{-1}\int_0^1u^{k-3/2}(1-u)^{1/2}(1-\rho^2u)^{1/2}\,du$.
This proves (P1); continuity supplies $\rho=1$.

For the lower estimate, use
$\sqrt{1-\rho^2u}\ge\sqrt{1-u}$ and $1+\rho\le2$, and evaluate
$\int_0^1u^{k-3/2}(1-u)\,du=(k^2-1/4)^{-1}$. For the upper estimate,
replace $\sqrt{1-\rho^2u}$ by one. The result is

$$
b_k(\tau)\le\frac{k a_k\rho^k}{1+\rho},\qquad
 k a_k=\frac12\,4^{-(k-1)}\binom{2k-2}{k-1}
       \le\frac1{2\sqrt k}.
$$

The last central-binomial bound follows by induction from
$(2m+1)^2(m+2)\le4(m+1)^3$. This proves (P2) without a nonuniform
asymptotic estimate. Formula (P3) follows directly from (P1).

For fixed $\rho<1$, divide the integral in (P1) by
$B(k-1/2,3/2)$. The resulting beta probability measure concentrates
at $u=1$, so the remaining factor tends to $\sqrt{1-\rho^2}$.
The beta integral and the gamma-ratio asymptotic give (P4).
The qualification that $\tau$ is fixed is essential. $\square$

## P.3. A finite positive construction with suppressed aliases

We first recall the finite trigonometric moment theorem. If
$c_{-k}=\overline{c_k}$, $c_0=M\ge0$, and the Toeplitz matrix
$(c_{j-i})_{0\le i,j\le d}$ is positive semidefinite, then a positive
measure with at most $d+1$ atoms has these first $d$ Fourier moments
and total mass $M$. This classical theorem is a realization tool, not
a new theorem of the present work.

For completeness, realize the Toeplitz matrix as the Gram matrix of
vectors $v_0,\ldots,v_d$ in a Hilbert space of dimension at most
$d+1$. The assignment $v_j\mapsto v_{j+1}$, $j< d$, is a
well-defined isometry between two subspaces of the same dimension,
because their Gram matrices agree. Extend it to a unitary $V$ on the
whole space. Then $V^kv_0=v_k$ for $k\le d$. Its finite spectral
decomposition represents $\langle v_0,V^kv_0\rangle$ as a positive
weighted sum of at most $d+1$ unit-modulus powers. Choosing the phase
sign according to the Fourier convention proves the stated moment
representation. Zero weights may be removed.

Set $d=2n-1$. If only the off-diagonal moments $c_n,c_{-n}$ are
nonzero, the Toeplitz matrix consists, after a permutation, of $n$
disjoint two-dimensional blocks. The least eigenvalue of its
off-diagonal part is $-|c_n|$. All other moments are a perturbation
of operator norm at most $2\sum_{k\ne n}|c_k|$, because each power
of the nilpotent shift has norm at most one. It follows that

$$
M=|c_n|+2\sum_{\substack{1\le k\le2n-1\\k\ne n}}|c_k|          \tag{P5}
$$

makes the full Toeplitz matrix positive semidefinite. Hence the moments
are realized by at most $2n$ positive atoms of total mass (P5).

The distinction from adding a positive constant to a Fourier density is
quantitative. The dominant moment here costs $|c_n|$, rather than
$2|c_n|$. Matching moments up to $2n-1$ also places the first
uncontrolled output alias at frequency $2n$. Both facts will be needed
for the sharp physical resource constant.

## P.4. Sharp energy optimum for arbitrary mixed arrays

**Theorem P.2.** For each fixed $t>0$,

$$
\boxed{\displaystyle
 \mathcal A_{t,T}(n)
   =[1+o(1)]\frac{e^{tn^2}}{n(n+1)b_n(T)} }
 \qquad(n\to\infty,\ n\in\mathbb N).                       \tag{P6}
$$

The error $o(1)$ is uniform over all caps $0< T\le1$. The upper
asymptotic is achieved by arrays with at most $2n$ positive arms, all
at transparency $T$. Allowing arbitrary mixed smaller transparencies
and arbitrarily many arms cannot improve the leading constant.

### P.4.1. Upper bound and the whole-circle reverse-current constraint

Let

$$
F_m(\phi)=\frac1{m+1}\left|\sum_{j=0}^m e^{ij\phi}\right|^2,
 \qquad H_m=\frac{F_m-1}{m}.
$$

Then $H_m(0)=\max H_m=1$, $\min H_m\ge-1/m$, and
$\widehat H_{m,k}=(m+1-k)/[m(m+1)]$ for $1\le k\le m$.
For $n\ge2$, let $\rho=\rho(T)$ and choose

$$
\eta=\rho e^{-2tn^2},\qquad
 P=(1-\eta)H_n+\eta H_{n+1}.
$$

This target polynomial has maximum one at zero and the strict margin

$$
\min P\ge-\frac1n+\frac{\eta}{n(n+1)}.                   \tag{P7}
$$

Write $p_k=\widehat P_k$. Prescribe the moments

$$
c_k=\frac{p_k}{\kappa_k\widehat q_{T,k}}\quad(1\le k\le n+1),
 \qquad c_k=0\quad(n+2\le k\le2n-1),
$$

and take $c_0=M$ from (P5). The preceding moment construction yields
at most $2n$ positive arms at transparency $T$. Their output $I$
matches $P$ in every mode $|k|\le2n-1$. Their actual remaining
moments have magnitude at most $M$, so

$$
\|I-P\|_\infty\le e_n:=
       2M\sum_{k\ge2n}\kappa_k b_k(T).                    \tag{P8}
$$

No high mode is set to zero without justification, and (P8) controls
the whole phase circle.

Here are explicit estimates uniform in the cap. From (P2),

$$
\frac{b_n(T)}{b_k(T)}
       \le\frac{\pi k}{\sqrt n}\rho^{n-k},\qquad
 \frac{b_k(T)}{b_n(T)}
       \le\frac{\pi n}{\sqrt k}\rho^{k-n}.
$$

Furthermore,

$$
\frac1{n(n+1)}\le p_n
       \le\frac{1+\eta}{n(n+1)},\quad
 \frac{p_k}{p_n}\le n+1\ (k< n),\quad
 \frac{p_{n+1}}{p_n}\le\eta.
$$

Consequently, with

$$
R_n=2\pi n^{5/2}e^{-t(2n-1)}
       +2\pi\sqrt n\,e^{-2tn^2+t(2n+1)},
 \qquad
 W_n=(1+e^{-2tn^2})(1+2R_n),
$$

we have

$$
\frac{\sum_{k\ne n}|c_k|}{|c_n|}\le R_n,\qquad
 M\kappa_n b_n(T)\le\frac{W_n}{n(n+1)},\qquad W_n\longrightarrow1.
$$

Indeed each lower-mode ratio is bounded by
$2\pi n^{3/2}\rho^{n-k}e^{-t(n^2-k^2)}$, and their sum is at most
the first term of $R_n$. The extra $(n+1)$-mode ratio is at most
the second term: the factor $\rho$ in $\eta$ cancels the possible
adjacent-coefficient factor $\rho^{-1}$.

The tail has the explicit estimate

$$
\sum_{k\ge2n}\frac{\kappa_kb_k(T)}{\kappa_nb_n(T)}
 \le
 \frac{\pi\sqrt{n/2}\,\rho^n e^{-3tn^2}}
      {1-\rho e^{-t(4n+1)}}.
$$

It follows that

$$
\frac{e_n}{\eta/[n(n+1)]}
 \le
 \frac{\sqrt2\pi W_n\sqrt n\,\rho^{n-1}e^{-tn^2}}
      {1-\rho e^{-t(4n+1)}}
 \le
 \frac{\sqrt2\pi W_n\sqrt n\,e^{-tn^2}}
      {1-e^{-t(4n+1)}}\longrightarrow0.                   \tag{P9}
$$

All constants are independent of $T$, including when the cap approaches
zero arbitrarily fast.

Let $a=\max I$, so $1-e_n\le a\le1+e_n$. For sufficiently large
$n$, (P9) implies
$\eta/[n(n+1)]\ge(1+1/n)e_n$ and $e_n<1$. Therefore

$$
\min I\ge-\frac1n+\frac{\eta}{n(n+1)}-e_n
       \ge-\frac{1-e_n}{n}\ge-\frac an.
$$

Dividing every arm energy by $a$ normalizes the maximum to one and
preserves the required reverse-current bound. The resulting resource is
$M/a=[1+o(1)]/[n(n+1)\kappa_nb_n(T)]$, uniformly in the cap.
Every constituent has positive energy, and the stated reconstruction
of $E_1,E_2$ gives the corresponding positive physical junctions.

### P.4.2. Lower bound for all finite mixed-transparency arrays

Monotonicity in Lemma P.1 gives, for every allowed mixed array,

$$
|\widehat I_k|\le M\kappa_kb_k(T).                       \tag{P10}
$$

Set $V_n=[n(n+1)\kappa_nb_n(T)]^{-1}$. Arrays with $M>2V_n$
already satisfy the desired asymptotic lower bound. For the others,
the degree-$n$ truncation satisfies

$$
\|I-I_{\le n}\|_\infty
 \le2M\sum_{k>n}\kappa_kb_k(T)
 \le\overline\epsilon_n,
 \qquad
 \overline\epsilon_n=
 \frac{4\pi\sqrt n\,e^{-t(2n+1)}}
 {n(n+1)\bigl(1-e^{-t(2n+3)}\bigr)}.                     \tag{P11}
$$

This follows by using (P2) and summing the geometric majorant starting
at $n+1$. In particular $n^2\overline\epsilon_n\to0$.

Rotate an output maximum to zero and form

$$
Q=\frac{1+nI_{\le n}+n\overline\epsilon_n}
          {1+n\overline\epsilon_n}.
$$

It is a nonnegative degree-$n$ trigonometric polynomial of mean one,
and

$$
Q(0)\ge\frac{n+1}{1+n\overline\epsilon_n}=n+1-d_n,
 \qquad
 d_n=\frac{n(n+1)\overline\epsilon_n}
          {1+n\overline\epsilon_n}\longrightarrow0.      \tag{P12}
$$

The earlier near-Fejer stability estimate implies
$|\widehat Q_n|\ge(1-\sqrt{2d_n})^2/(n+1)$ once $d_n<1/2$.
To see this directly, factor
$Q=|\sum_{j=0}^n z_je^{ij\phi}|^2$ with $\sum|z_j|^2=1$,
and multiply the vector by a common phase so its coordinate sum is
nonnegative. Its squared distance from
$(1,\ldots,1)/\sqrt{n+1}$ is at most $2d_n/(n+1)$.
Each endpoint coordinate has magnitude at least
$(1-\sqrt{2d_n})/\sqrt{n+1}$; their product is the top Fourier
coefficient. This inherited positive-polynomial argument is stated
explicitly so that infinite output tails are not silently discarded.

Since $\widehat Q_n=n\widehat I_n/(1+n\overline\epsilon_n)$, we obtain

$$
|\widehat I_n|\ge
 \frac{1+n\overline\epsilon_n}{n(n+1)}
       (1-\sqrt{2d_n})^2
 =\frac{1-o(1)}{n(n+1)}.
$$

Combine this with (P10). The error depends on $t,n$, but not on the
cap, arm count, phase locations, or individual transparencies. This
proves the lower bound and completes Theorem P.2. $\square$

## P.5. Fixed-cap costs and the nearly equal-junction boundary layer

**Corollary P.3.** For fixed $0< T<1$,

$$
\mathcal A_{t,T}(n)\sim
 2\sqrt\pi(1-T)^{-1/4}n^{-3/2}
       e^{tn^2}\rho(T)^{-n}.                              \tag{P13}
$$

For the unrestricted effective-transparency cap,

$$
\mathcal A_{t,1}(n)\sim\frac{2\pi}{n}e^{tn^2}.          \tag{P14}
$$

These follow by substituting (P3)--(P4) into (P6). Formula (P13) is
not uniform as $T\uparrow1$.

The uniform coefficient form in Theorem P.2 resolves the transition.
Suppose $\rho_n\to1$ and $n(1-\rho_n)\to\lambda\in[0,\infty)$.
Define the positive function

$$
\mathscr H(\lambda)=e^{-\lambda}
       \int_0^\infty e^{-v}\sqrt{v(v+2\lambda)}\,dv,
 \qquad \mathscr H(0)=1.
$$

Then, with $T_n=4\rho_n/(1+\rho_n)^2$,

$$
b_n(T_n)\sim\frac{\mathscr H(\lambda)}{2\pi n},
 \qquad
 \mathcal A_{t,T_n}(n)
       \sim\frac{2\pi e^{tn^2}}{n\mathscr H(\lambda)}.     \tag{P15}
$$


*Proof.* In (P1) put $u=1-v/n$. On bounded $v$-intervals,
$\rho_n^n\to e^{-\lambda}$,
$(1-v/n)^{n-3/2}\to e^{-v}$, and

$$
n^2(1-u)(1-\rho_n^2u)\longrightarrow v(v+2\lambda).
$$

When $n(1-\rho_n)$ is bounded, the rescaled integrand on
$u\ge1/2$ is bounded by a constant times $e^{-v/2}(1+v)$.
The portion $u<1/2$, after the same polynomial rescaling, is
exponentially small. Dominated convergence gives the coefficient
asymptotic, and (P6) gives the resource asymptotic. $\square$

Equivalently, $\mathscr H(\lambda)=\lambda K_1(\lambda)$ under the
usual integral definition of the modified Bessel function; the displayed
integral is the definition needed here. The crossover occurs when
$n\sqrt{1-T}$ is of order one, because
$1-\rho=2\sqrt{1-T}/(1+\sqrt{1-T})$.

At the cap $T=1$, the upper asymptotic can be realized with every
actual arm strictly below unit transparency. Choose $\rho_n<1$ with
$n(1-\rho_n)\to0$, and apply (P15). Thus no nonsmooth limiting arm
is required in the finite arrays that approach (P14).

The earlier unrestricted bounded-CPR problem has peak-capacity asymptotic
$B_t(n)\sim(\pi/2)n^{-2}e^{tn^2}$. The same terminal phase, output
normalization, and noise convention therefore give

$$
\frac{\mathcal A_{t,T}(n)}{B_t(n)}
  \sim\frac4{\sqrt\pi}(1-T)^{-1/4}\sqrt n\,\rho(T)^{-n}
       \quad(0< T<1\text{ fixed}),
 \qquad
 \frac{\mathcal A_{t,1}(n)}{B_t(n)}\sim4n.                 \tag{P16}
$$

This comparison quantifies an unavoidable gap between total physical
junction energy in the positive-arm architecture and the bare waveform
peak resource. Equality of their leading Gaussian logarithmic exponent
does not identify the two resources.

## P.6. A finite sufficient construction and a finite lower certificate

The proof also supplies statements that do not use asymptotic shorthand.
Choose any $n\ge2$, $T\in(0,1]$, and $0<\eta<1$. Form
$P=(1-\eta)H_n+\eta H_{n+1}$, the moments through $2n-1$, and
the mass $M$ from (P5). Put

$$
e=2M\sum_{k\ge2n}\kappa_kb_k(T).
$$

If $e<1$ and
$\eta/[n(n+1)]\ge(1+1/n)e$, the finite positive array construction
achieves ratio at least $n$ with energy at most $M/(1-e)$.
The coefficient integral (P1) and elementary Gaussian tail bounds make
all terms explicit. This is a sufficient finite construction, not a
claim of finite-$n$ global optimality.

Conversely, suppose a verified construction supplies an upper bound
$U$ on the optimal energy. Let

$$
\epsilon=2U\sum_{k>n}\kappa_kb_k(T),\qquad
 d=\frac{n(n+1)\epsilon}{1+n\epsilon}.
$$

If $d<1/2$, every feasible array of energy at most $U$ has energy
at least

$$
L=\frac{(1+n\epsilon)(1-\sqrt{2d})^2}
           {n(n+1)\kappa_nb_n(T)}.                         \tag{P17}
$$

The argument uses the larger truncation-error allowance $\epsilon$
when constructing the nonnegative polynomial $Q$; it does not
require knowing the actual array's error. If the certificate also checks
$L\le U$, arrays of energy greater than $U$ satisfy the same lower
bound, so $L\le\mathcal A_{t,T}(n)\le U$.

## P.7. Contribution and limitations

The architecture, inverse-Fourier synthesis idea, positive arm energies,
the single-arm Fourier coefficient facts, finite moment representation,
and the Fejer extremal obstruction are inherited ingredients. No new
claim is made for those components in isolation. The result established
here is their sharp combination under a fixed common Gaussian terminal
phase average: optimization over all finite mixed-transparency arrays,
an alias-controlled positive realization with at most $2n$ arms, a
uniform leading energy constant, and the consequences (P13)--(P16).

The mathematical optimum allows unbounded total energy as $n$ grows.
It does not assert that a real device can retain the stated idealized
model at every such scale. The construction controls a deterministic
whole-circle current bound; it does not by itself provide a robustness
margin against independent fabrication errors in the arm energies or
phases. Such errors require a separately specified uncertainty model.

### Reference used for the physical model

[P1] A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov,
“Double-Fourier engineering of Josephson energy-phase relationships applied
to diodes,” *SciPost Physics* **15**, 204 (2023),
DOI [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204).
The physical formulas and the distinction between arm energy and normalized
current were checked against the author version,
[arXiv:2307.04830v4](https://arxiv.org/html/2307.04830v4), Section 2.


\newpage

# Part IX. A fabrication-tolerance ceiling for all positive arrays

## R1. The uncertainty model and its observable

Keep the common terminal phase, Gaussian parameter $t>0$, and physical two-junction arm model of Part VIII. Write $g_\tau=K_tq_\tau$, and fix a transparency ceiling $0< T\leq1$. Energies are measured in units $\bar\Phi I_{\mathrm{ref}}$, where $\bar\Phi=\hbar/(2e)$ and $I_{\mathrm{ref}}>0$ is the required delivered forward current.

A design consists of finitely many strengths $a_j>0$, transparencies $0<\tau_j\leq T$, and phase offsets $\theta_j$. Its allowed manufacturing errors are independent multipliers $1+e_j$, with $|e_j|\leq\varepsilon<1$. The multiplier scales both junction energies in one arm together. It therefore changes that arm's total strength without changing its transparency or its prescribed flux offset. The delivered current is

$$
I_e(\phi)=\sum_j a_j(1+e_j)g_{\tau_j}(\phi-\theta_j).
 \tag{R1}
$$

No probability distribution on the errors is assumed. The assertion must hold for every vector in this entire error box.

For an integer $n\geq2$, call a design *robust at level $n$* if

$$
\max_\phi I_e(\phi)\geq1,\qquad
 \min_\phi I_e(\phi)\geq-\frac1n
 \quad\text{for every }e\in[-\varepsilon,\varepsilon]^J.
 \tag{R2}
$$

Each realization consequently has forward-to-reverse ratio at least $n$. The absolute forward lower bound in (R2) is part of the experiment: it prevents a design from passing by making all currents arbitrarily small. This is a guarantee on phase-clamped current extrema, not on switching dynamics or mean efficiency.

Let $N_{\mathrm{rob}}(\varepsilon;t,T)$ be the supremum of the feasible integer levels, with value zero if none is feasible. The arm count and total positive energy are unrestricted in this definition.

## R2. The exact lower envelope of independent strength errors

Put

$$
I(\phi)=I_{e=0}(\phi),\qquad
 H(\phi)=\sum_j a_j|g_{\tau_j}(\phi-\theta_j)|,\qquad
 C=\sum_j a_jc_{\tau_j},\quad
 c_\tau=\int_{\mathbb T}|g_\tau|\,dm,
 \tag{R3}
$$

where $dm=d\phi/(2\pi)$.

**Proposition R1 (an integrated fabrication obstruction).**
The reverse-current part of (R2) is equivalent to

$$
I(\phi)-\varepsilon H(\phi)\geq-\frac1n
 \quad\text{for every }\phi.
 \tag{R4}
$$

Every robust design must therefore satisfy

$$
\boxed{\ \varepsilon C\leq\frac1n.\ }
 \tag{R5}
$$


**Proof.**
For a fixed phase, the $j$-th term in (R1) is minimized by
$e_j=-\varepsilon\operatorname{sgn}g_{\tau_j}(\phi-\theta_j)$; a zero summand can take any allowed error. Summing gives the exact minimum $I(\phi)-\varepsilon H(\phi)$. The universal quantifiers over the error vector and phase commute. A vector witnessing failure can depend on the phase selected for that witness; no claim is made that a single vector minimizes all phases simultaneously.

Every $g_\tau$ has zero mean. Integrating (R4) therefore gives
$0-\varepsilon C\geq-1/n$, which is (R5). $\square$

The obstruction is specific to the stated independent-box model. A common rescaling of all arms has a different lower envelope and does not imply the same penalty.

## R3. A mixed-transparency estimate in physical units

Use the microscopic coefficient convention
$b_k(\tau)=|\widehat q_\tau(k)|$ from Part VIII. Its positive power-series representation gives the inherited facts

$$
\frac{b_k(\tau)}{\tau}\leq\frac{b_k(T)}{T}
 \quad(0<\tau\leq T),\qquad b_1(\tau)\geq\frac{\tau}{8}.
 \tag{R6}
$$

For clarity, these facts are not additional originality claims. To see the first directly, expand

$$
-\sqrt{1-\tau x}=-1+\sum_{m\geq1}a_m\tau^m x^m,\qquad
 a_m=\frac{\binom{2m}{m}}{4^m(2m-1)}>0,
 \qquad x=\sin^2(\phi/2).
 \tag{R7}
$$

For $m\geq k$, the $k$-th complex Fourier coefficient of $x^m$ has sign $(-1)^k$ and magnitude $4^{-m}\binom{2m}{m-k}$. Differentiating the energy coefficient multiplies its magnitude by $k$. Thus $b_k(\tau)/\tau$ is a power series with nonnegative coefficients. The $m=1$ term gives $b_1(\tau)\geq\tau/8$. Absolute convergence of the energy series, followed by convergence of each Fourier coefficient, justifies the endpoint $\tau=1$.

The elementary Fourier bound $|\widehat g_\tau(1)|\leq\int|g_\tau|\,dm$ now yields

$$
c_\tau\geq e^{-t}b_1(\tau)\geq\frac{e^{-t}\tau}{8}.
$$

Consequently every finite array satisfies, for all $k\geq1$,

$$
\sum_j a_jb_k(\tau_j)
 \leq\frac{b_k(T)}{T}\sum_j a_j\tau_j
 \leq\frac{8e^t b_k(T)}{T}\,C.
 \tag{R8}
$$

There is no positive lower bound on the individual transparencies in this estimate.

## R4. A finite obstruction for every arm count and energy budget

Define the explicitly convergent positive series

$$
S_n(t,T)=\sum_{\ell\geq1}e^{-t(\ell n)^2}b_{\ell n}(T).
 \tag{R9}
$$


**Theorem R2 (finite all-array tolerance bound).**
If a finite positive mixed-transparency array satisfies (R2), then

$$
\boxed{\ \varepsilon\leq\frac{16e^t}{T}\,nS_n(t,T).\ }
 \tag{R10}
$$


**Proof.**
The nominal realization obeys $\max I\geq1$ and $I\geq-1/n$. Choose $\phi_0$ with $I(\phi_0)\geq1$. Of the $n$ points
$\phi_0+2\pi j/n$, one has value at least one and the remaining $n-1$ have value at least $-1/n$. Their average is thus at least $1/n^2$.

Gaussian smoothing makes the Fourier series absolutely convergent, so the equally spaced average retains exactly the multiples of $n$. Using (R8),

$$
\begin{aligned}
 \frac1{n^2}
 &\leq
 2\sum_{\ell\geq1} e^{-t(\ell n)^2}
 \left|\sum_j a_j\widehat q_{\tau_j}(\ell n)
                e^{-i\ell n\theta_j}\right|\\
 &\leq \frac{16e^t}{T}\,C
             \sum_{\ell\geq1}e^{-t(\ell n)^2}b_{\ell n}(T).
\end{aligned}
$$

Combining this with $C\leq1/(n\varepsilon)$ from (R5) proves (R10). $\square$

For each fixed $t>0$ and $T>0$, the first term dominates (R9):

$$
S_n(t,T)\sim e^{-tn^2}b_n(T).
 \tag{R11}
$$

For example, the bounds in Part VIII imply that the ratio of the remaining terms to the first is at most a constant times
$\sqrt n\,e^{-3tn^2}$ for sufficiently large $n$. With

$$
\rho(T)=\frac{1-\sqrt{1-T}}{1+\sqrt{1-T}},
 \qquad a(T)=-\log\rho(T)\geq0,
$$

the fixed-$T$ coefficient formulas therefore give the necessary asymptotic inequality

$$
\log(1/\varepsilon)
 \geq tn^2+a(T)n-O_{t,T}(\log n).
 \tag{R12}
$$

The endpoint $T=1$ has $a(T)=0$. Equation (R12) is an inequality with controlled asymptotic order; it is not a sharp finite-error constant.

## R5. Matching finite designs and the leading tolerance frontier

**Theorem R3 (a matching hardware-tolerance law).**
For every fixed $t>0$ and $0< T\leq1$,

$$
\boxed{\quad
 \frac{N_{\mathrm{rob}}(\varepsilon;t,T)}
 {\sqrt{\log(1/\varepsilon)/t}}\longrightarrow1
 \quad\text{as }\varepsilon\downarrow0.
 \quad}
 \tag{R13}
$$

The lower asymptotic is attained by finite positive arrays with at most
$2(n+1)$ arms for a guaranteed integer level $n$. At $T=1$, every actual arm can have strictly subunit transparency.

**Proof.**
The upper limit follows immediately from (R12), uniformly over all feasible designs and all finite arm counts. It also shows that the feasible set of integers is finite for each sufficiently small positive $\varepsilon$. More generally, (R10) makes it finite for every fixed positive $\varepsilon$.

For the lower limit, use the finite positive construction of Part VIII at nominal level $N=n+1$. Its current $I^{(N)}$ has peak one and floor at least $-1/N$, and its total energy satisfies

$$
M_N\leq\exp\!\bigl(tN^2+O_T(N+\log N)\bigr).
 \tag{R14}
$$

If $T=1$, the strictly subunit sequence from Part VIII gives the same estimate. The elementary bound $\|q_\tau\|_\infty\leq1/2$ and positivity of the wrapped Gaussian imply $\|g_\tau\|_\infty\leq1/2$.

Multiply all strengths by $s_n=1+1/(4n)$. For every allowed error vector the resulting perturbation of current is uniformly at most

$$
D=\frac{\varepsilon s_nM_N}{2}.
$$

If $D\leq1/(4n^2)$, its value at the nominal peak is at least
$s_n-D\geq1$. At every phase its value is at least
$-s_n/(n+1)-D\geq-1/n$, because

$$
\frac1n-\frac{s_n}{n+1}
 =\frac{3}{4n(n+1)}
 \geq\frac1{4n^2}.
 \tag{R15}
$$

Thus

$$
\varepsilon\leq\frac1{2s_nM_Nn^2}
 \tag{R16}
$$

is a sufficient finite condition for (R2).

Fix any $0<\gamma<1$ and set

$$
n=\left\lfloor(1-\gamma)
                  \sqrt{\frac{\log(1/\varepsilon)}t}\right\rfloor.
$$

Equation (R14) gives

$$
\log\!\left(\varepsilon s_nM_{n+1}n^2\right)
 \leq-\log(1/\varepsilon)+t(n+1)^2+O_T(n+\log n)
 \longrightarrow-\infty.
$$

Therefore (R16) holds eventually. Taking the lower limit and then
$\gamma\downarrow0$ proves (R13). $\square$

Define the efficiency index of this absolute guarantee by
$\eta_{\mathrm{guar}}=(N_{\mathrm{rob}}-1)/(N_{\mathrm{rob}}+1)$ when $N_{\mathrm{rob}}\geq2$. It follows that

$$
1-\eta_{\mathrm{guar}}
 \sim2\sqrt{\frac{t}{\log(1/\varepsilon)}}.
 \tag{R17}
$$

This defined index is not an unqualified optimization over every possible notion of robust diode efficiency.

## R6. What the theorem establishes and what remains open

The obstruction in (R10) holds even with unlimited positive energy and unlimited finite arm count. Increasing total strength increases the exact worst-case reverse-current penalty in (R5); it cannot circumvent the tolerance ceiling. The construction proves a matching leading rate within the same uncertainty model, instead of comparing necessary and sufficient conditions from different device classes.

The independent per-arm strength multipliers differ from a common calibration factor, random errors averaged over realizations, phase-offset errors, and independent errors in the two individual junctions of one arm. Those perturbations can change transparencies or require different envelopes. The theorem also keeps the external phase distribution fixed when the circuit changes. It does not assert endogenous thermal-noise self-consistency, an experimental lifetime, or the optimal finite-$\varepsilon$ prefactor.

The use of Fourier synthesis, the single-arm spectrum, classical positive moments, and equally spaced sampling is inherited. The new conclusions are the sharp physical-energy optimum proved in Part VIII and the all-array necessity and matching construction under the explicit fabrication contract (R2). Previously reported numerical sensitivity of selected arrays to strength disorder is not claimed as a new observation.



\newpage

# Part X. Reproducible checks and the relation to earlier results

## X.1. Exact finite resource certificates

The asymptotic results in Parts VIII and IX are analytic theorems. A separate finite calculation checks the sufficient construction and lower certificate in P.6 without relying on floating-point optimization or an unbounded phase grid. The accompanying integer/dyadic verifier uses:

- positive binomial coefficient series for $b_k(T)$, with an explicit geometric remainder;
- an alternating rational enclosure of $e^{-1/2}$, subsequently raised by outward-rounded integer arithmetic;
- Machin's arctangent identity for a rational enclosure of $\pi$ at $T=1$;
- an explicit Gaussian tail majorant, followed by (P17);
- exact rational checks of the scaling margin in (R15).

All yes/no decisions use integers at 1536-bit dyadic precision. Decimal output is a display of those enclosures, not the basis of a certificate decision. At $n=8$, $t=1/2$, the following deliberately outward-rounded intervals result.

| Cap $T$ | Lower bound on $\mathcal A_{t,T}(8)$ | Upper bound | Constructive upper bound divided by $V_8=[72e^{-32}b_8(T)]^{-1}$ |
| --- | ---: | ---: | ---: |
| $5/9$ | $4.8697\times10^{18}$ | $4.9944\times10^{18}$ | $<1.000411$ |
| $80/81$ | $1.5695\times10^{14}$ | $1.6523\times10^{14}$ | $<1.001624$ |
| $1$ | $5.1997\times10^{13}$ | $5.5018\times10^{13}$ | $<1.001938$ |

Each upper certificate uses at most 16 positive arms through the finite moment theorem. The tail-bound-to-margin ratios are respectively below $2.234\times10^{-19}$, $3.473\times10^{-15}$, and $1.266\times10^{-14}$. These enclosures certify scalar inequalities and hence existence via the written moment theorem. They do not certify any particular list of floating-point reconstructed arm positions or energies.

Separate ordinary floating-point unitary-extension implementations check Fourier conventions and construct sample atomic arrays. They are diagnostics. Their low-moment rounding errors must be included if those numerical arrays are used as designs; the analytic alias bound alone does not cover numerical reconstruction error. The rigorous verifier does not use those arrays. Neither type of computation is a replacement for a formalized proof.

The parameters in the table are illustrative mathematical parameters, not values calibrated to a device. In particular, the large normalized energies should not be read as a fabrication recommendation.

## X.2. The precise contribution relative to physical synthesis

The positive double-junction architecture and inverse-Fourier synthesis were introduced in [P1]. That work also examined disorder in arm strengths. The single-arm spectral facts, nonnegative polynomial tools, finite positive moment representations, and the possibility of nearly ideal noiseless Josephson rectification are inherited ingredients.

The results of Part VIII establish a sharper question under a fixed external Gaussian phase average: the minimum *total positive junction energy*, optimized over every finite array and every mixture of transparencies below a given ceiling. They close both sides of that same physical resource problem, retain the real high-frequency aliases, and give the uniform constant and finite arm-count realization in (P6). The quotient in (P16) explicitly prevents an abstract bounded-waveform budget from being mistaken for an attainable physical energy budget.

Part IX treats an additional and different question. Under the stated independent multiplicative error box, (R10) holds for every allowed array, even if its energy and number of arms are arbitrarily large. Equation (R13) then gives a matching leading-order frontier within exactly that error contract. Previously observed numerical sensitivity of particular arrays to disorder is not claimed as a new observation; the all-design obstruction and its matching realization are the assertions proved here.

The precise optimization objectives are literature-motivated extensions. We do not attribute them as verbatim previously published open conjectures, assert a complete global priority search, or infer journal acceptance from the use of a published physical architecture.

## X.3. Further references and scope

[P2] Z. Yang, L. Xie, and P. Stoica, “Vandermonde decomposition of multilevel Toeplitz matrices with application to multidimensional super-resolution,” *IEEE Transactions on Information Theory* **62**(6), 3685–3701 (2016), DOI [10.1109/TIT.2016.2553041](https://doi.org/10.1109/TIT.2016.2553041). The one-dimensional finite positive moment representation, including its full-rank form, is a classical ingredient; see the author version [arXiv:1505.02510v3](https://arxiv.org/abs/1505.02510v3), Section II.B and Remark 1.

[P3] R. Seoane Souto, M. Leijnse, and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022), DOI [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). The interference architecture, harmonic motivation, and efficiency optimization are established context. The present fixed external convolution and the absolute fabrication guarantee are additional assumptions, not conclusions imported from that paper.

The exact positive-integral definition of $\mathscr H$ in (P15) suffices for every statement here. Its Bessel notation is optional and is not asserted as a new special-function identity. Known spectral identities and noiseless resource conclusions are not counted again as new contributions.
