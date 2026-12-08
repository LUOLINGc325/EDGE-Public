# Finite useful-current certificates and phase-control limits for positive Josephson arrays

Research manuscript · 4 December 2026

## Abstract

High diode efficiency alone does not specify how much current a positive Josephson array can deliver per unit of total Josephson energy, or how accurately its phases must be implemented. For a fixed common transparency, we give finite, continuous-phase certificates for both useful-current optimization and independent arm-phase errors. At transparency $19/20$ and zero external phase averaging, an explicit 66-arm positive array attains at least $85.11\%$ of the optimum over all positive source measures at efficiency at least $92\%$. A separate 71-arm array has efficiency at least $1921/2079$, strictly higher than the rigorously reconstructed published 78-position Fourier-design reference, and more than 28 times its forward current per unit of total positive energy. The reference has 77 positive arms; all comparisons retain the same microscopic kernel and energy convention.

The finite exclusion theorem quantifies over every positive source, with no limit on arm count. At the same transparency and efficiency target $92\%$, no array can guarantee the ratio for every independent static phase-offset vector of radius $5\times10^{-6}$ radians, even without external phase averaging. At Gaussian heat time $10^{-3}$, a 62-arm array is certified over a nonzero time interval and a smaller phase box with nonzero useful output. All numerical conclusions use rational positive weights, complete Fourier tails, continuum interpolation bounds and integer outward interval arithmetic.

For a fixed Gaussian-time interval inside $(0,\infty)$, the largest independent phase-error radius compatible with a fixed fraction of the same-budget optimum is, up to constants,
$$
 \epsilon_*\asymp
 \frac{b_{n+1}(t)+n^2\tau b_n(t)}{L_I},
 \qquad r_n=1/n+\tau.
$$
Combining this new control limit with the inherited calibration theorem yields the joint order condition
$$
 \frac{n^3}{\sqrt N}+\frac{L_I\epsilon}{b_n(t_+)}
 \lesssim \rho_n(t_+)+n^2\tau
$$
in the sense of sufficient and necessary inequalities with different fixed constants. This is an order description of two requirements, not an exact compensation curve. The model concerns static externally averaged current–phase responses and worst-case independent implementation offsets; common offsets, correlated errors and switching dynamics require separate analysis.

## Scientific question and contribution

Supercurrent-interferometer diodes use nonsinusoidal current–phase relations and flux-controlled relative phases [D1]. Double-Fourier engineering constructs positive-arm energy–phase responses in the common-transparency class, with a published high-efficiency finite example at transparency $0.95$ [D2,D3]. These results motivate a distinct resource question: after fixing total positive Josephson energy, how much usable forward current remains, and how much unobserved phase-setting error can every admissible design tolerate?

The finite optimization target is the maximum forward peak subject to the same upper bound on the reverse-to-forward peak ratio. The resource is the sum of the positive branch-energy weights. Multiplying this normalized current by $2eW/\hbar$ gives the physical current in the stated classical branch model. The resource is not dissipated power or chip area, and the model does not impose a minimum weight per arm.

The source-supported parameters are the common transparency $19/20$ and the reported high-efficiency reference. The time window and error boxes below are explicit theoretical specifications derived and checked in this article. No measured Gaussian phase variance or measured independent static phase-error distribution is inferred from [D1]–[D4]. Experimental phase control and departures between externally applied and internal phase provide motivation [D4], but they do not validate the independent-box quantifier.

The contribution has three connected parts.

1. **A finite same-resource design decision.** Positive primal arrays and finite nonnegative dual certificates bound the optimum over all positive measures. At the published common transparency, the resulting designs have certified nonzero output and a quantified fraction of the global same-class optimum. A stricter-efficiency design also gives a rigorously fair improvement over the reconstructed published Fourier reference.
2. **An all-design phase-control limit.** A sum of separately legal attacks at root-of-unity test phases gives a necessary condition for every positive array. A finite-difference version works beyond the range where its Taylor version certifies an exclusion. This limit cannot be removed by adding arms, rescaling the total budget, or learning the common averaging parameter more accurately.
3. **A matching statistical and implementation statement.** In the fixed-positive-Gaussian asymptotic regime, the new deterministic control bound matches a positive finite-arm construction. Coupling its strict margin to the inherited one-sided calibration construction preserves the same relaxed optimum and the full Fourier tail.

Linear programming, weak duality, interval arithmetic, bounded-variable concentration and Fourier tail estimates are established tools. They are used transparently rather than presented as new methods. The preceding cumulative manuscript already proves the fixed-Gaussian finite-tolerance sample law, positive atomic realization and valuation/design separation. Those results are retained as inputs, not relabeled as new. The additive display in the abstract is equivalent, within fixed constants, to imposing its two component bounds; it does not assert an additional statistical interaction.

## Reading map and interpretation of the certificates

The finite-design part first states the exact optimization and its primal/dual verification, then lists the physical benchmarks and phase exclusions. The phase-control part proves the general finite exclusion theorem, its matching Gaussian scale and the joint calibration result. The finite-calibration part gives a completely specified, conservative data-based rule for accepting a certified noise-time window. The retained cumulative manuscript supplies all earlier theorems used in these proofs.

The finite upper and lower bounds concern the same positive-source class. The numerical optimizer is only a candidate generator; the written inequalities and the separate integer verifier provide the certificates. The displayed decimals are deliberately outward-rounded summaries of exact interval endpoints. The attached rational array and dual data are part of the reproducible specification.

The comparison with [D2,D3] is to their identified common-transparency Fourier construction. It is not a claim to dominate every method in that paper or heterogeneous-transparency arrays. At efficiency threshold $92\%$, the 66-arm comparison uses a common target rather than equality of achieved efficiencies. The separate 71-arm comparison proves both a strictly higher efficiency and more than 28 times the normalized forward current. Neither comparison changes the energy normalization or discards weak arms from the budget.

The numerical phase exclusions are finite theorems. They do not extrapolate a large-$n$ formula to $n=10$ or $24$, and they do not predict that every device with random errors will fail. The robust contract requires success for every allowed independent fixed error vector. A common phase shift merely translates the response and is an explicit boundary where that obstruction is inapplicable.

## References for the new results

[D1] R. Seoane Souto, M. Leijnse and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702). Technical reading used the authors' [arXiv:2205.04469](https://arxiv.org/abs/2205.04469) manuscript; final publication metadata were checked separately.

[D2] A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov, “Double-Fourier engineering of Josephson energy-phase relationships applied to diodes,” *SciPost Physics* **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). The final published institutional PDF was read for the model, Fourier construction and finite diode examples.

[D3] Author code and data accompanying [D2], Zenodo version 1, DOI: [10.5281/zenodo.7707544](https://doi.org/10.5281/zenodo.7707544). The archive checksum and the mathematical recipe were checked. The reference certificate reconstructs that recipe with independent exact-interval code rather than treating plotted or floating values as proof.

[D4] L. Banszerus et al., “Hybrid Josephson Rhombus: A Superconducting Element with Tailored Current-Phase Relation,” *Physical Review X* **15**, 011021 (2025). DOI: [10.1103/PhysRevX.15.011021](https://doi.org/10.1103/PhysRevX.15.011021). Used for the effective branch model and the physical context of flux-controlled phase, not as a measurement of the uncertainty model assumed here.

The bibliography distinguishes final journal sources, author manuscripts and abstract-level comparisons. The related-work comparison is limited to the stated sources.

---

# Finite positive-array design and phase-error certificates

This section gives finite mathematical certificates for the stated physical
kernel and positive-energy source class. The numerical intervals are rigorous
model calculations; they are not intervals estimated from experiments.

## 1. Model and finite objectives

Fix one physical transparency `0 < sigma < 1`, total positive arm weight `W`,
and external Gaussian averaging time `t >= 0`. Write

$$
 F_\sigma(x)=\sqrt{1-\sigma\sin^2(x/2)},\qquad
 J_\sigma(x)=-F_\sigma'(x),\qquad K_t=T_tJ_\sigma.
$$

The output of a positive measure `mu` of mass `W` is
`f(theta)=int K_t(theta-psi) dmu(psi)`. For a finite array, each atom is one
arm, with a positive energy weight. Physical current equals the reduced
current here multiplied by `2e/hbar`. These are static externally averaged
current-phase responses; they are not switching currents.

The retained cumulative sections establish physical Fourier coefficients, positive atomic
realization, fixed-positive-noise asymptotics, Gaussian calibration rates,
full tails and finite-tolerance rates. Those results are inputs here.
Convex optimization, linear-program duality, Fourier tail bounds and interval
arithmetic are established methods, not claims of methodological novelty.
The finite conclusions proved here are:

1. turn the all-positive-source finite-parameter task into independently
   checkable lower and upper certificates at a published fixed-transparency
   operating point; and
2. evaluate the independent phase-error obstruction of Theorem PC.1,
   with explicit finite rational inequalities that cover every
   positive source and every finite arm count.

The choice `t=0` is valid for the finite `C^2` certificates because
`0< sigma<1` makes this physical kernel smooth. It is outside the strictly
positive, fixed-noise regime of the earlier large-order asymptotic theorem;
no such asymptotic is substituted into a zero-noise numerical calculation.

## 2. Exact anchored linear formulation of the nominal optimum

Let `r > 0`, `K` real, continuous and mean zero. Define `A_K(r;W)` as the
supremum of the set consisting of zero together with all attainable positive
peaks satisfying `-min f <= r max f`, over positive measures of mass `W`.
This definition also covers kernels for which no nonzero output is feasible.
The following linear formulation is exact:

$$
 A_K(r;W)=\max_{\mu\ge0,\,\mu(\mathbb T)=W}
 \left\{\int K(-\psi)d\mu(\psi):
 \int [K(\theta-\psi)+rK(-\psi)]d\mu(\psi)\ge0
 \quad\hbox{for every }\theta\right\}.                 \tag{FD.1}
$$

The zero-response measure may be admitted with value zero. Every positive
objective in (FD.1) gives a genuinely feasible output, because
`max f >= f(0) > 0` and `min f >= -r f(0) >= -r max f`. Conversely, rotate
any genuinely feasible source so a maximum occurs at zero. Rotation preserves
positive weights and total mass, and its objective is the original peak.
Thus no constraint `f(theta) <= f(0)` is needed. Compactness of measures with
fixed mass and continuity of convolution ensure attainment when the maximum
is positive.

This equivalence is for one known kernel. For a noise interval, a common
anchored phase gives a sufficient robust formulation, but it need not equal
the full robust problem in which the maximizing phase can depend on noise.
No such equality is used here.

## 3. Finite dual certificates covering all positive sources

Choose arbitrary finitely many output phases `theta_j` and nonnegative
numbers `lambda_j`. Define

$$
 H(\psi)=\bigl(1+r\sum_j\lambda_j\bigr)K(-\psi)
              +\sum_j\lambda_jK(\theta_j-\psi).
$$

If `H(psi) <= C` for every source phase, then

$$
                         A_K(r;W)\le WC.                  \tag{FD.2}
$$

Indeed, after the admissible rotation of an arbitrary feasible source,
integrating `H` gives its peak plus a nonnegative weighted sum of the
constraints in (FD.1). Integrating its upper bound gives `WC`. This is a
weak-duality certificate; it does not trust a solver's optimality claim,
and its conclusion allows arbitrary source measures and arbitrary arm count.

When a twice differentiable periodic function `h` has `||h''||_infty <= B`,
its values between consecutive mesh points of gap `Delta` differ from the
linear interpolant by at most `B Delta^2/8`. It follows that

$$
 \sup h\le\max_{\rm grid}h+B\Delta^2/8,\quad
 \inf h\ge\min_{\rm grid}h-B\Delta^2/8.                   \tag{FD.3}
$$

The verifier evaluates the finite sum with outward intervals, adds a rigorous
complete Fourier tail, and applies (FD.3). This supplies the all-source part
of a finite positive-array primal/dual enclosure.

## 4. Positive primal certificates and implementation margins

Given explicit positive rational arm weights summing to one and source phases
that are rational multiples of `2pi`, evaluate `f(0)`, a lower bound `mlo` for
`inf f`, and the curvature bound with all tails. If

$$
                 f(0)>0,\qquad mlo+r f(0)>0,               \tag{FD.4}
$$

the finite array is feasible for every phase, and its peak is at least
`f(0)`. A numerical grid alone is not used to establish (FD.4).

If its all-phase margin is `s>0` and `L=||K'||_infty`, then arbitrary
independent phase-offset errors of magnitude at most `epsilon` preserve
feasibility whenever

$$
 (1+r)WL\epsilon\le s,
 \qquad WL\epsilon< f(0).                                 \tag{FD.5}
$$

This follows from the uniform output perturbation bound
`||f_error-f||_infty <= WL epsilon`, and the same bound for the difference
of the two maxima. Weight errors, phase errors and statistical uncertainty
are distinct specifications. An adversarial phase-box guarantee is not the
same as an average performance under randomly sampled fabrication errors.

For a known noise-time interval around `t0`, a fixed explicit source can be
similarly certified using its own Fourier bound for the heat derivative
`d f_t / dt = f_t''`, valid throughout the declared interval. This note has
not claimed that a nominal `t=0` certificate is robust to an unspecified
noise distribution.

## 5. Independent phase-error obstruction

We apply Theorem PC.1, specifically (PC.11) and (PC.12). To specify exactly
which finite quantities are evaluated, put
`q=n+1`, `r=1/n+tau`, `L=||K'||_infty`, `Q>=||K''||_infty`,
`B_q=sum_{ell>=1}|Khat(ell q)|`, and let `U` be any valid upper bound for
the nominal peak divided by total source weight. Define

$$
 G_q=\inf_x\sum_{j=0}^{q-1}|K'(x+2\pi j/q)|,
 \qquad D_q=G_q-(1+nr)L.
$$

If a source succeeds for every independent arm phase-error vector in the
box `[-epsilon,epsilon]^N`, then every `0< h<=epsilon` satisfies

$$
 h\left[D_q-\frac{nQh}{2}\right]
          \le 2qB_q+n\tau U.                             \tag{FD.6}
$$

This is (PC.11). At each nonzero grid phase choose a different allowed error vector that
reduces every arm according to the sign of the local derivative. Taylor's
theorem decreases that response by at least
`h int |K'| dmu - W Q h^2/2`, while the new positive peak is at most
`M+W L h`. Sum the resulting necessary inequalities over the `n` nonzero
grid phases. The original grid identity retains only harmonics divisible by
`q`; the term `nr-1=n tau` is bounded by the stated nominal `U`. Completing
the full grid costs at most `W L`. This proves (FD.6). Each attack can use a
different fixed manufacturing-error vector because the guarantee quantifies
over every such vector.

There is a tighter finite-displacement version. Set

$$
 e_h(u)=\max\{0,K(u)-K(u-h),K(u)-K(u+h)\}.
$$

It is enough to use the legal three-choice phase perturbations `0,+h,-h`.
With `omega(h) >= sup_{u,|d|<=h}|K(u-d)-K(u)|`, robust success requires

$$
 \inf_x\sum_{j=0}^{q-1}e_h(x+2\pi j/q)
       -(1+nr)\omega(h)\le2qB_q+n\tau U.                 \tag{FD.7}
$$

This is (PC.12). The verifier uses the safe `omega(h)=hL`. Each of the two nonzero differences
has Lipschitz constant at most `hQ`, and so does their maximum with zero.
On `m` equal mesh cells of one period `2pi/q`, the full grid-sum minimum
therefore needs an error of only `pi h Q/m`. Its Fourier-tail error can be
bounded by `h` times the derivative tail. Evaluating the stable difference
formula avoids subtracting two almost equal outputs.

The derivative version similarly needs error `pi Q/m`. These are continuum
enclosures, not finite-sampling assumptions.

## 6. Exact arithmetic and physical Fourier tails

Write `s=sqrt(1-sigma)`, `rho=(1-s)/(1+s)`, `a=(1+s)/2`, and
`C_k=|binom(1/2,k)|`. The inherited formula is

$$
 |\widehat J_\sigma(k)|
  =a k C_k\rho^k
   \left[1-\sum_{\ell\ge1}\frac{C_{k+\ell}}{C_k}C_{\ell}\rho^{2\ell}\right].
$$

The bracket's omitted positive sum after `E` terms is at most
`rho^(2E+2)/(2(1-rho^2))`, because `C_{k+\ell}/C_k<1` and `C_ell<=1/2`.
Also `k C_k<=1/2`; hence the output, first-derivative and
second-derivative tails after degree `p` admit the following complete bounds.
With `d=p+1` and `C=a rho^d exp(-t d^2)`, put

$$
\begin{aligned}
 E_0&=\frac{C}{1-\rho},\\
 E_1&=C\left[\frac d{1-\rho}+\frac\rho{(1-\rho)^2}\right],\\
 E_2&=C\left[\frac{d^2}{1-\rho}
       +\frac{2d\rho}{(1-\rho)^2}
       +\frac{\rho(1+\rho)}{(1-\rho)^3}\right].
\end{aligned}                                                   \tag{FD.8}
$$

Then `||K_t-K_t^(p)|| <= E_0`, and its first and second derivatives have
tail bounds `E_1,E_2`. For a source normalized to mass one, these also bound
the corresponding output tails. The sampled-alias sum `B_q` is bounded by
its explicitly evaluated multiples of `q` up to `p`, plus `E_0/2`.
For the dual envelope, all three tail bounds are multiplied by
`1+(1+r) sum_j lambda_j`. This accounts for every omitted harmonic.

For the source moments `c_k=sum_i w_i exp(-ik psi_i)` at mass one, a useful
curvature bound is `2 sum_{k=1}^p k^2 b_k |c_k|+E_2`; the analogous bound
for the dual uses the complex coefficient
`1+r sum_j lambda_j+sum_j lambda_j exp(ik theta_j)`. These are the bounds
inserted into (FD.3), rather than a bound which discards the computed moments.

Every coefficient sign is alternating in the sine expansion. Therefore
`||K_t'||_infty=2 sum_{k>=1} k |Jhat(k)| exp(-t k^2)`; the upper bound is
attained in absolute value at phase `pi`.

`finite_design_certify.py` uses integer endpoints on the decimal lattice
`10^-40`, with outward rounding for multiplication, division and square root.
It encloses `pi` by the Machin arctangent series; cosine, sine and exponential
by Taylor polynomials with explicit remainders. Its asserted comparisons are
integer comparisons. Floating numerical optimization is confined to
`finite_design_lp.py`, whose outputs are expressly diagnostic candidates.
`finite_design_verify_lp.py` rechecks the resulting rational arrays and
nonnegative finite duals without importing SciPy or trusting solver status.

## 7. Finite source-supported working points

The physical transparency `sigma=19/20` is the common-kernel choice in the
published SciPost array construction [FD-R1, FD-R2].
External values of `t` in sensitivity studies remain declared model
scenarios, not measured experimental noise.

Actual exact-integer verification has established the following:

* With `sigma=19/20`, `t=0`, `r=1/24` (efficiency at least `23/25=.92`),
  an independent phase-error box of radius `1/200000` radians is impossible
  for every finite positive array, regardless of its number of arms and
  total weight. The derivative certificate has left side above
  `0.0000197257`, while the right side is below `0.0000158847`.
* With the same kernel and `r=1/10` (efficiency at least `9/11`), a box of
  radius `1/50` radians is impossible. The finite-displacement certificate
  has left side above `0.00781280`, while the right side is below
  `0.00643218`. The coarser Taylor certificate does not prove this case;
  that failed comparison is retained alongside the successful one.
* At `t=1/1000`, `r=1/24`, a box radius `3/1000000` radians is impossible;
  the derivative left side is above `0.0000119244`, while the right side
  is below `0.00000850238`.

These are necessary-limit statements for worst-case independent static phase
offsets. They neither say that a particular fabricated array fails under a
particular random error distribution nor identify independent phase offsets
with a common Gaussian external blur. They remain valid at arbitrarily low
nonzero normalized current, so merely rescaling the source budget cannot
evade the ratio guarantee.

## 8. Finite positive arrays and all-positive-source bounds

The following intervals are certified at total positive energy `W=1`.
Every displayed lower bound is rounded downward and every upper bound upward.
For any other positive `W`, multiply the current bounds and all arm weights
by `W`. Efficiency is always `eta=(1-r)/(1+r)`.

| Heat time `t` | Ratio target `r` | Guaranteed efficiency | Positive arms | Constructed `M/W` lower bound | All-positive-source optimum `A/W` upper bound |
|---|---:|---:|---:|---:|---:|
| `0` | `1/24` | `23/25=.92` | 66 | `0.00007349445370529` | `0.00008634343205353` |
| `0` | `79/2000` | `1921/2079` | 71 | `0.00004327764624055` | `0.00005149417351654` |
| `1/1000` | `1/24` | `23/25=.92` | 62 | `0.00004693342500940` | `0.00005550414752505` |

In each row the constructed array achieves more than `84%` of the optimum
for that row's exact ratio target, common transparency, noise time and total
positive-energy budget. The upper certificate applies to all positive source
measures and all arm counts, so this comparison is not restricted to a phase
grid or to arrays having the displayed number of arms. It does not assert
that the exact optimum was found.

The source phases are explicit rational multiples of `2pi` on a 512-point
grid; all strictly positive weights are explicit rational numbers with
denominators dividing `10^18` and sum exactly to one. The optimizer supplies
only candidates. Separate integer interval evaluation, using degree 80,
the complete tails (FD.8), and 4096 output phases followed by (FD.3), proves
the three strict all-phase anchored margins, respectively, to be at least

$$
 2.62778378772946\,10^{-8},\qquad
 1.42996997536926\,10^{-8},\qquad
 1.67898965358625\,10^{-8}.                              \tag{FD.9}
$$

The same independent verifier checks arbitrary finite nonnegative dual
weights, computes their entire source-phase envelope, and proves the upper
bounds. No solver success flag or floating-point feasibility tolerance is
used as a proof assertion. At `t=0`, explicit independent phase radii
`2*10^-8` radians for the 66-arm array and `10^-8` radians for the 71-arm
array satisfy (FD.5), including its positive-current condition. These are
sufficient radii of these particular arrays, not sharp manufacturing limits.

## 9. Exact reconstruction of the published finite reference

We compare with the `N=78`, transparency `.95`, power-two filtered discrete
Fourier construction specified in the published code [FD-R1, FD-R2]. The
mathematical reference is defined without relying on rounded saved weights.
Set `N=78`, `sigma=19/20`, `x_j=2pi j/N`,

$$
 s_0=\tfrac12,\quad s_j=j/N\ (1\le j< N),\qquad
 u_j=-\sqrt{1-\sigma\sin^2(x_j/2)},
$$

and use the unnormalized discrete transforms

$$
 S_k=\sum_j s_j e^{-ikx_j},\qquad
 U_k=\sum_j u_j e^{-ikx_j}.
$$

For signed frequencies `k=0,...,38,-39,...,-1`, let
`h_k=(sin(2pi k/N)/(2pi k/N))^2`, with `h_0=1` and the Nyquist factor
exactly zero. Define

$$
 v_j=\operatorname{Re}\frac1N\sum_k h_k\frac{S_k}{U_k}e^{ikx_j},
 \qquad a_j=v_j-\min_\ell v_\ell,
 \qquad f_{\rm ref}(\theta)=\sum_j a_jJ_\sigma(\theta+x_j).
                                                               \tag{FD.10}
$$

The original algorithm applies the shift when a negative component occurs.
Here its zero-frequency term and its zero-mean minimum are both negative,
so that branch is certified. The author convention `theta+x_j` means source
phase `psi_j=-x_j` in the convolution convention used throughout this paper.

The verifier exploits `S_k=i cot(pi k/N)/2` for nonzero frequencies and the
reality of `U_k`. The zero-frequency term cancels from the positive shift.
It encloses each inverse-transform term using integer intervals, certifies
the unique minimizing index `j=37`, and then certifies 77 positive weights
and one zero weight. With `W_ref=sum_j a_j`, it proves

$$
 3267659.41184926701047006104598
 < W_{\rm ref}<3267659.41184926701047006104978.
                                                               \tag{FD.11}
$$

Using 16384 output phases, second-derivative interpolation and the complete
physical Fourier tail gives the outward enclosures

$$
\begin{aligned}
1.4997302320459844\,10^{-6}
 &< M_{\rm ref}/W_{\rm ref}
 <1.4997342690926482\,10^{-6},\\
0.9239798579138995
 &<\eta_{\rm ref}<0.9239850369763073.
\end{aligned}                                                  \tag{FD.12}
$$

These describe the exact mathematical recipe in (FD.10), not a bitwise
reproduction of its original floating-point execution and not an experimental
measurement. High-frequency division in the DFT recipe amplifies rounding,
so a separate floating reconstruction need not have the identical resource
sum in (FD.11).

There are two distinct comparisons. At the shared requirement `eta>=.92`,
the 66-arm array in the first row has strictly more than 49 times the
reference's normalized positive critical current. Its guaranteed efficiency
threshold is lower than the reference's actual efficiency, so this is a
comparison at a common minimum requirement, not at identical efficiency.
For a stricter comparison, the 71-arm array satisfies

$$
 \eta\ge\frac{1921}{2079}=0.924001924\ldots
 >0.9239850369763073>\eta_{\rm ref},\qquad
 \frac{M/W}{M_{\rm ref}/W_{\rm ref}}>28.                 \tag{FD.13}
$$

It therefore has strictly higher guaranteed efficiency, more than 28 times
the normalized positive current, and fewer positive arms than the
77-positive-arm reference in the same common-transparency, continuous
positive-energy model at `t=0`. This is a comparison with the cited finite
construction, not a claim that it was optimal or that every implementation
constraint in a laboratory is covered. Quantized channel counts, bounds on
individual junction strengths and additional circuit constraints are not
part of the optimized class.

## 10. A nondegenerate heat-time and phase-error window

For the 62-arm array in the third row, choose

$$
 t_0=10^{-3},\qquad H=10^{-6},\qquad
 \epsilon=5\times10^{-9}\,\mathrm{radians}.
                                                               \tag{FD.14}
$$

All source moments remain fixed. Evaluating their heat-derivative bound at
the lower endpoint `t0-H=.000999`, with complete tails, certifies the
following admissible constants for (FC.1)--(FC.6):

$$
\begin{aligned}
 P_*&=0.00004693342500940, &
 S_*&=0.00000001678989653586,\\
 D_*&=0.00469321820744173, &
 L_*&=1.04649727534285.
\end{aligned}                                                  \tag{FD.15}
$$

The full integer calculation gives response-change bound below
`9.92570458416*10^-9` and residual all-phase ratio margin above
`6.45062092736*10^-9`. Thus every heat time in the positive interval

$$
 t\in[999/1000000,1001/1000000]
                                                               \tag{FD.16}
$$

and every independent fixed phase-error vector of radius at most `epsilon`
give, for this same finite array,

$$
             m/M\le1/24,\qquad M/W>0.00004692349930481.
                                                               \tag{FD.17}
$$

The calculation bounds `f(0)` and the anchored all-phase margin, so it does
not assume that the maximizing phase stays at zero as the heat time or
manufacturing offsets change. The interval in (FD.16) is a declared,
mathematically certified operating domain; it is not an experimental
confidence interval or a measured noise distribution. Section FC supplies
a separate statistical acceptance rule for deciding whether an unknown heat
time lies in such a window under an explicitly assumed detector model.
Its ideal-detector illustration uses this same `t0,H`, and the stated
`555,000,000` sufficient sample count is consistent with this deterministic
certificate. No samples are needed if membership in (FD.16) is already known.

The sufficient phase radius in (FD.14) and the impossible radius
`3*10^-6` radians at `t=1/1000` bound different sides of the finite problem.
Their gap is not closed by these calculations. In particular, an
all-positive-source impossibility result cannot be inferred from the
failure of one optimized candidate.

## 11. Reproducible finite certificates

The supplement contains three positive-array/dual certificates, three
phase-exclusion certificates, and the exact published-reference certificate.
Each records its verification source hash and, where applicable, its shared
integer-interval engine hash. Explicit source weights and phase fractions
are included in the positive-array certificates. Candidate-generation files
are separately marked as floating diagnostics; they are not mathematical
certificates.

The interval engine uses 40 decimal digits of directed integer arithmetic.
All certified inequalities are comparisons of exact integer
endpoints. Every Fourier evaluation includes the omitted tail, and every
claimed continuum extremum includes an interpolation bound. A finite grid
without those bounds is never identified with a universal certificate.

### References for the finite comparison

[FD-R1] A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov,
*Double-Fourier engineering of Josephson energy-phase relationships applied
to diodes*, SciPost Physics **15**, 204 (2023),
DOI: `10.21468/SciPostPhys.15.5.204`.

[FD-R2] Associated code and data, Zenodo DOI: `10.5281/zenodo.7707544`.
The mathematical reference uses `epr_engineering.py` functions
`epr_optimization_dft`, `sigma_approximation`, `sawtooth_signal` and
`diode_cpr`, with the `N=78`, `.95`, `power=2` settings of
`dft_optimization.py`.

---

# Calibration and independent arm-phase control

## 1. Model, implementation errors, and the comparison task

Calibration of an external phase law does not determine the phase offsets subsequently realized by the individual arms of an array. We treat these as separate uncertainties. The calibration law is a common unknown Gaussian averaging parameter; the implementation uncertainty consists of independently bounded, unobserved, deterministic errors in the arm phases.

The circle has normalized Haar measure. Let $J$ be a fixed real continuous mean-zero kernel, with

$$
 j_k=\widehat J(k),\qquad a_k=|j_k|>0\quad(k\ge1),\qquad
 0<\ell\le a_{k+1}/a_k\le u<\infty.                 \tag{PC.1}
$$

Fix a nondegenerate compact interval $I=[t_-,t_+]\subset(0,\infty)$. Write

$$
 K_t=T_tJ,\qquad \widehat K_t(k)=e^{-tk^2}j_k,
 \qquad b_k(t)=a_ke^{-tk^2}.                         \tag{PC.2}
$$

Gaussian smoothing makes all derivative Fourier series absolutely and uniformly convergent on $I\times\mathbb T$. A finite positive array has phases $\psi_1,\ldots,\psi_s$, weights $w_i>0$, and total weight $\sum_iw_i=W>0$. Its nominal output is

$$
 f_{t,\mu}(\theta)=\sum_{i=1}^s w_iK_t(\theta-\psi_i),
 \qquad \mu=\sum_{i=1}^s w_i\delta_{\psi_i}.          \tag{PC.3}
$$

The same formula, interpreted as an integral, defines the output of any positive measure of mass $W$. The source constraint is total positive weight; it does not impose a minimum arm weight or a bound on the number of atoms.

For an implementation-error vector $e=(e_1,\ldots,e_s)$, with $|e_i|\le\epsilon$, the actual output is

$$
 f_{t,\mu,e}(\theta)=\sum_{i=1}^s w_iK_t(\theta-\psi_i-e_i).
                                                               \tag{PC.4}
$$

All weights and their sum remain unchanged. Each error is fixed for a manufactured device. The robust quantifier covers every vector in the error box; it does not prescribe a probability law for manufacture. For arbitrary positive measures, the corresponding adversary may use a measurable displacement $e(\psi)\in[-\epsilon,\epsilon]$. Every attack below is such a measurable displacement, and is also valid for independent errors in a finite array, including arrays with repeated nominal phases.

For a real mean-zero output $f$, put $M_f=\max f$ and $m_f=-\min f$. As in (T.1)--(T.3), let $A_t^{\rm all}(r;W)$ and $A_t^{\rm fin}(r;W)$ denote the suprema of $M_f>0$ subject to $m_f\le rM_f$, over all positive measures and finite positive arrays of mass $W$, respectively. The comparison always uses the same kernel, budget, and tolerated ratio as the returned design.

Fix a performance fraction $c_0\in(0,1)$. An array is robustly successful at $t,r,W,\epsilon$ when every permitted vector satisfies

$$
 M_{t,\mu,e}>0,\qquad
 m_{t,\mu,e}\le r M_{t,\mu,e},\qquad
 M_{t,\mu,e}\ge c_0 A_t^{\rm all}(r;W).              \tag{PC.5}
$$

We also state results with $A_t^{\rm fin}$ in place of $A_t^{\rm all}$. The lower constructions meet the larger all-measure comparator. The finite exclusion results in the next section require only robust ratio feasibility, without any performance assumption.

## 2. Finite certificates excluding every positive array

The results in this section hold for a general real nonzero mean-zero $C^2$ kernel $K$. They do not require Gaussian smoothing, nonvanishing harmonics, or a large-$n$ limit. In particular, they apply to a smooth fixed microscopic kernel at zero external Gaussian time. The positive-time assumptions in section 1 are needed later for the uniform matching laws, not for these finite certificates.

Set

$$
 b_k=|\widehat K(k)|,\qquad B_m=\sum_{a\ge1}b_{am},\qquad
 L=\|K'\|_\infty,\qquad Q=\|K''\|_\infty.           \tag{PC.6}
$$

The Fourier series of a $C^2$ periodic function is absolutely convergent, so the alias sums $B_m$ are finite. Choose an integer $n\ge2$, put $q=n+1$, and write

$$
 r=1/n+\tau,\qquad \tau\ge0,\qquad
 d=1-(n-1)r>0,\qquad
 U=\frac{2nB_n}{d}.                                 \tag{PC.7}
$$

The condition on $d$ is part of the finite statement. Define the full derivative-grid quantity

$$
 G_q(K)=\inf_{x\in\mathbb T}
       \sum_{j=0}^{q-1}|K'(x+2\pi j/q)|.             \tag{PC.8}
$$

For $h>0$, also define

$$
 E_h(u)=\max\{0,K(u)-K(u-h),K(u)-K(u+h)\},
                                                               \tag{PC.9}
$$
$$
 \omega_K(h)=\sup_{u,\,|v|\le h}|K(u-v)-K(u)|\le hL,\qquad
 G_{q,h}(K)=\inf_x\sum_{j=0}^{q-1}E_h(x+2\pi j/q).
                                                               \tag{PC.10}
$$

The function $E_h$ records the largest decrease obtainable by choosing one of the three legal errors $-h,0,h$.

**Theorem PC.1 (finite independent-phase exclusions).** Suppose a positive source of total mass $W$ has a nonzero nominal output and is ratio-feasible at $r$. If every independent phase perturbation of magnitude at most $\epsilon$ is also ratio-feasible with a positive peak, then for every $0< h\le\epsilon$,

$$
 h\left[G_q(K)-(1+nr)L-\frac{nQh}{2}\right]
 \le 2qB_q+n\tau U,                                \tag{PC.11}
$$

and

$$
 G_{q,h}(K)-(1+nr)\omega_K(h)
 \le 2qB_q+n\tau U.                                \tag{PC.12}
$$

The conclusion holds for every finite arm count and for arbitrary positive measures with measurable phase displacement. A certified strict reversal of either inequality excludes the entire positive-source class. Increasing $W$ cannot change that exclusion, since $W$ cancels from both sides.

### 2.1 Grid bounds for nominal feasible outputs

We first recall the grid argument underlying Part D, Proposition C, and give its needed form. Translate a nominal maximizing phase to zero, and put $M=f(0)>0$, $m=-\min f\le rM$. Exact Fourier aliasing on the $n$-grid gives

$$
 dM\le M-(n-1)m
 \le\sum_{j=0}^{n-1} f(2\pi j/n)
 \le 2nWB_n.
$$

The final inequality uses $|\widehat\mu(k)|\le W$. Consequently

$$
 M/W\le U.                                         \tag{PC.13}
$$

For the $q$-grid, let $\theta_j=2\pi j/q$. Removing the peak from the alias sum gives the exact identity

$$
 \sum_{j=1}^{n}\{f(\theta_j)+rM\}
 =\sum_{j=0}^{q-1}f(\theta_j)+(nr-1)M.
$$

Since $nr-1=n\tau$, we obtain

$$
 \sum_{j=1}^{n}\{f(\theta_j)+rM\}
 \le 2qWB_q+n\tau M
 \le W\{2qB_q+n\tau U\}.                            \tag{PC.14}
$$

No grid point is assumed to be an actual minimum, and no bandlimited or Fejer form is assumed for the output.

### 2.2 Proof of the derivative certificate

For each $j=1,\ldots,n$, separately choose the fixed legal error vector

$$
 e_i^{(j)}=h\operatorname{sgn}K'(\theta_j-\psi_i),
$$

with zero chosen when the derivative vanishes. Taylor's theorem gives

$$
 f_{e^{(j)}}(\theta_j)
 \le f(\theta_j)-h\sum_iw_i|K'(\theta_j-\psi_i)|
                   +\frac{QWh^2}{2}.                \tag{PC.15}
$$

The uniform Lipschitz estimate gives $M_{e^{(j)}}\le M+hWL$. Robust feasibility for this particular vector therefore implies

$$
 f(\theta_j)+rM
 \ge h\sum_iw_i|K'(\theta_j-\psi_i)|
             -rhWL-\frac{QWh^2}{2}.                 \tag{PC.16}
$$

Sum over $j$. Positivity of the source implies

$$
 \sum_iw_i\sum_{j=1}^{n}|K'(\theta_j-\psi_i)|
 \ge W\inf_x\sum_{j=1}^{n}|K'(x+2\pi j/q)|
 \ge W\{G_q(K)-L\}.                                 \tag{PC.17}
$$

The last step removes one term, bounded by $L$, from the full grid. Combine (PC.14), (PC.16), and (PC.17), and divide by $W$, to obtain (PC.11).

The vectors $e^{(j)}$ need not be equal. Each summand is a necessary inequality for a different permitted manufactured device; the robust hypothesis covers all of them. The argument does not alter the errors of a single device while changing its observation phase. For a general positive measure, the sign choice in (PC.15) is a measurable displacement and the same integral proof applies.

### 2.3 Proof of the three-choice certificate

For each $j$ and each arm, choose a value in $-h,0,h$ attaining $E_h(\theta_j-\psi_i)$. This defines one fixed legal vector for that $j$. Its output at $\theta_j$ decreases by exactly

$$
 \sum_iw_i E_h(\theta_j-\psi_i),
$$

whereas its maximum increases by at most $W\omega_K(h)$. Robust feasibility yields

$$
 f(\theta_j)+rM
 \ge\sum_iw_i E_h(\theta_j-\psi_i)-rW\omega_K(h).
$$

Sum over the $n$ nonpeak grid points. Since $E_h\le\omega_K(h)$, positivity and the full-grid definition give

$$
 \sum_iw_i\sum_{j=1}^{n}E_h(\theta_j-\psi_i)
 \ge W\{G_{q,h}(K)-\omega_K(h)\}.
$$

Combining with (PC.14) proves (PC.12). For measures, select the first maximizing choice in a fixed ordering to obtain a measurable displacement. This proof uses exact finite differences and has no Taylor remainder. $\square$

### 2.4 Stronger incomplete-grid forms

The same proof, without bounding the omitted term, gives

$$
 h\left[
 \inf_x\sum_{j=1}^{n}|K'(x+2\pi j/q)|-nrL-\frac{nQh}{2}
 \right]\le2qB_q+n\tau U,                             \tag{PC.18}
$$

and

$$
 \inf_x\sum_{j=1}^{n}E_h(x+2\pi j/q)-nr\omega_K(h)
 \le2qB_q+n\tau U.                                   \tag{PC.19}
$$

The full-grid versions are convenient because the objective has period $2\pi/q$. Either version is a necessary condition only: failure to reverse its inequality is not a feasibility certificate.

## 3. Continuous-phase certification from finite computations

The absolute derivative $|K'|$ is Lipschitz with constant $Q$. Thus the full grid sum in (PC.8) is Lipschitz with constant $qQ$. On a uniform mesh with $m\ge1$ points over one period $2\pi/q$, the nearest-node distance is at most $\pi/(qm)$, and hence

$$
 G_q(K)\ge
 \min_{x\ {\rm on\ mesh}}\sum_{j=0}^{q-1}|K'(x+2\pi j/q)|
 -\frac{\pi Q}{m}.                                  \tag{PC.20}
$$

Similarly, each difference $K(u)-K(u\pm h)$ has derivative bounded by $hQ$, by the fundamental theorem of calculus. Taking the maximum with zero preserves that Lipschitz constant. Therefore

$$
 G_{q,h}(K)\ge
 \min_{x\ {\rm on\ mesh}}\sum_{j=0}^{q-1}E_h(x+2\pi j/q)
 -\frac{\pi hQ}{m}.                                 \tag{PC.21}
$$

These bounds certify the continuous infima; a grid minimum by itself does not do so.

Suppose a Fourier truncation $K_p$ has a certified derivative-tail bound $\|K'-K_p'\|_\infty\le R_1$. Then

$$
 |E_h^K(u)-E_h^{K_p}(u)|\le hR_1.                    \tag{PC.22}
$$

Indeed, each displacement increment of the difference $K-K_p$ is bounded by the integral of its derivative over an interval of length $h$; taking a maximum is nonexpansive in the coordinatewise uniform norm. Thus one may subtract $qhR_1$ from the truncated mesh lower bound in (PC.21), and use certified upper bounds for $L,Q,\omega_K(h)$ and the alias sums. The corresponding derivative-grid correction is $qR_1$. A strict lower-versus-upper interval comparison in (PC.11) or (PC.12) then gives an all-phase, all-source finite exclusion.

For the three-choice calculation, stable trigonometric difference identities or integrated derivatives can be used when $h$ is very small. Such a change improves numerical conditioning without changing the inequalities.

## 4. Matching independent-phase precision at Gaussian endpoints

Return to assumptions (PC.1)--(PC.2). Set

$$
 r_n=1/n+\tau,\qquad
 \rho_n(t)=\frac{b_{n+1}(t)}{b_n(t)}
          =\frac{a_{n+1}}{a_n}e^{-t(2n+1)},
$$
$$
 R_{n,\tau}(t)=b_{n+1}(t)+n^2\tau b_n(t),\qquad
 L_I=\max_{t\in I}\|K_t'\|_\infty>0.                \tag{PC.23}
$$

Let $\epsilon_{*,{\rm fin}}(n,t,\tau)$ be the supremum of radii permitting a finite array satisfying (PC.5), and define $\epsilon_{*,{\rm all}}$ by allowing arbitrary positive measures and measurable displacements. The performance fraction and budget in this notation are the fixed $c_0$ and arbitrary $W>0$.

**Theorem PC.2 (matching phase-control scale).** For every fixed $c_0\in(0,1)$, there exist $\varepsilon_0\in(0,1)$, $n_0$, and constants $c,C>0$, depending only on $J,I,c_0$, such that, for all $n\ge n_0$, $t\in I$, $W>0$, and $0\le\tau\le\varepsilon_0/n^2$,

$$
 c\,\frac{R_{n,\tau}(t)}{L_I}
 \le\epsilon_{*,{\rm fin}}(n,t,\tau)
 \le\epsilon_{*,{\rm all}}(n,t,\tau)
 \le C\,\frac{R_{n,\tau}(t)}{L_I}.                   \tag{PC.24}
$$

The finite lower construction has at most $n+2$ positive arms. The upper bound requires only robust ratio feasibility and consequently also bounds designs compared with $A_t^{\rm fin}$. The constants and threshold are uniform over the displayed parameters; the theorem does not take a joint $t_-\downarrow0$ or varying-kernel limit.

### 4.1 Uniform upper bound for every source

The coefficient ratio bound and Gaussian decay imply

$$
 B_m(t)\asymp b_m(t)
$$

uniformly on $I$ for all sufficiently large $m$. One elementary bound is $b_m\le B_m\le\sum_{k\ge m}b_k\le2b_m$, once the successive ratios after $m$ are at most $1/2$. Since

$$
 1-(n-1)r_n
 =\frac1n-(n-1)\tau\ge\frac{1-\varepsilon_0}{n},
$$

equation (PC.13) gives $U\le C_1n^2b_n(t)$.

Put $V_t=\int |K_t'(\theta)|\,d\theta/(2\pi)$. Its first Fourier coefficient gives

$$
 V_t\ge b_1(t)\ge a_1e^{-t_+}>0.                    \tag{PC.25}
$$

Partitioning the circle into the $q$ equal cells centered at the sampling points yields a uniform Riemann estimate:

$$
 G_q(K_t)\ge qV_t-\frac{\pi}{2}\|K_t''\|_\infty.    \tag{PC.26}
$$

To check the constant, the mean distance to the center of a cell of length $2\pi/q$ is $\pi/(2q)$. Multiply the average Lipschitz error by $q$. Let $Q_I=\max_{t\in I}\|K_t''\|_\infty<\infty$. By (PC.25)--(PC.26), $r_n=1/n+O(n^{-2})$, and the boundedness of $L_I,Q_I$, there is $v_*>0$ such that

$$
 G_q(K_t)-(1+nr_n)\|K_t'\|_\infty\ge v_* n         \tag{PC.27}
$$

for all sufficiently large $n$, uniformly on $I$.

Apply (PC.11), divide by $n$, and use the alias and peak bounds:

$$
 h\left(v_*-\frac{Q_Ih}{2}\right)
 \le C_2\{b_{n+1}(t)+n^2\tau b_n(t)\}
 =C_2R_{n,\tau}(t)                                  \tag{PC.28}
$$

for every $0< h\le\epsilon$. Choose a fixed $h_0>0$ small enough that $v_*-Q_Ih_0/2\ge v_*/2$. The right side tends to zero uniformly over the tolerance window. Thus a robust radius cannot be at least $h_0$ once $n$ is sufficiently large. Taking $h=\epsilon< h_0$ in (PC.28) now gives $\epsilon\le C_3R_{n,\tau}(t)$. Absorbing the fixed positive $L_I$ in the constant proves the upper bound in (PC.24). No near-optimality assumption has been used.

### 4.2 Finite positive construction with performance slack

We state precisely which inherited results are used. Equations (P5)--(P12), equivalently (T.24)--(T.26) at the true time, provide a positive atomic realization with at most $n+2$ arms and a controlled full Fourier tail. Equation (T.7) bounds the optimum for the same tolerated ratio. These are the same-class construction and comparison results; a comparator at the stricter ratio $1/n$ would not suffice here.

Choose constants $c_s,d_s>0$ with

$$
 c_0< c_s<1,\qquad c_s+d_s<1.
$$

Choose $\eta>0$ so small that $c_s(1-\eta)>c_0$, with a fixed positive slack. The tolerance constant $\varepsilon_0$ is then chosen sufficiently small for the inherited estimate (T.7) to give

$$
 A_t^{\rm all}(1/n+\tau;W)
 \le\frac{Wn(n+1)b_n(t)}{1-\eta}                    \tag{PC.29}
$$

uniformly for sufficiently large $n$. This order of choices is necessary when $c_0$ is close to one.

At the true time $t$, prescribe the normalized moments

$$
 z_0=1,\qquad
 z_k=c_s(q-k)\frac{b_n(t)}{j_ke^{-tk^2}}\quad(1\le k\le n),\qquad
 z_q=d_s\frac{a_q}{j_q},\qquad z_{-k}=\overline z_k.
                                                               \tag{PC.30}
$$

By Lemma P.1, the moment matrix is strictly positive for all sufficiently large $n$, uniformly in $t\in I$. Indeed, its diagonals of offsets $n$ and $q$ have combined operator norm at most $c_s+d_s<1$, while twice the sum of the smaller moment magnitudes tends uniformly to zero by Gaussian decay and the two-sided coefficient-ratio bound. The finite positive realization from Part D yields at most $q+1=n+2$ atoms and exact mass $W$. Define the Fejer kernel by

$$
 F_n(\theta)=\frac1q\left|\sum_{k=0}^{n}e^{ik\theta}\right|^2.
$$

Its degree is $n$, its mean is one, and $F_n(0)=q$. The array output through degree $q$ is

$$
 p=A(F_n-1)+B\cos(q\theta),\qquad
 A=c_sWq b_n(t),\qquad B=2d_sWb_q(t).                 \tag{PC.31}
$$

The full output is retained. Its tail after degree $q$ has norm

$$
 D_q(t)=2W\sum_{k>q}b_k(t)=o(Wb_q(t))
$$

uniformly on $I$. The inherited strict-margin bound (P10), or (T.29) with zero time mismatch, gives

$$
 M\ge c_sWnq b_n(t),\qquad
 \inf_\theta\{f(\theta)+r_nM\}
 \ge c_4W\{b_q(t)+n^2\tau b_n(t)\}                  \tag{PC.32}
$$

for a fixed $c_4>0$. The first term comes from $B-D_q(t)$, and the second from $\tau M$. In particular, the statement is not obtained by ignoring the higher moments of the finite atomic source.

Every permitted phase perturbation satisfies

$$
 \|f_e-f\|_\infty\le WL_I\epsilon,\qquad
 f_e+r_nM_e\ge f+r_nM-(1+r_n)WL_I\epsilon.           \tag{PC.33}
$$

Taking $\epsilon\le c_5R_{n,\tau}(t)/L_I$, for a sufficiently small fixed $c_5$, preserves a strictly positive ratio margin. For performance, the peak loss relative to $Wnq b_n(t)$ is at most

$$
 \frac{L_I\epsilon}{nq b_n(t)}
 \le c_5\frac{\rho_n(t)+n^2\tau}{nq}=o(1)           \tag{PC.34}
$$

uniformly over the tolerance window. Equations (PC.29), (PC.32), and the strict choice $c_s(1-\eta)>c_0$ therefore prove (PC.5) for all sufficiently large $n$. All errors leave the positive weights and total mass unchanged. This proves the finite lower bound in (PC.24). $\square$

## 5. Joint calibration and phase-control complexity

Let the detector law $\mathsf Q$ be fixed and known. At unknown $t\in I$, the algorithm receives $N$ independent observations from $w_t*\mathsf Q$, where $w_t$ is the wrapped Gaussian heat law. It may use independent randomization and returns a nominal source. Arm-phase errors are introduced afterwards; they are absent from the calibration data and are not revealed to the algorithm.

Fix $0<\delta<1/4$. The success event consists of those data and algorithmic seeds for which (PC.5) holds for every allowed error vector. Its probability must be at least $1-\delta$ at each $t\in I$. Thus the universal error quantifier is inside the success event. For finite arrays, extrema and minima over the compact phase-error box are continuous in the array parameters, so this event is measurable under a measurable design rule.

Set

$$
 b_n^+=a_ne^{-t_+n^2},\qquad
 \Gamma_{n,\tau}=\rho_n(t_+)+n^2\tau.                 \tag{PC.35}
$$

**Theorem PC.3 (joint feasibility up to fixed constants).** Suppose $\mathsf Q$ is nonuniform. For every fixed $c_0\in(0,1)$ and $0<\delta<1/4$, there are $\varepsilon_0>0$, $n_0$, and constants $0< c< C<\infty$, depending only on $J,I,\mathsf Q,c_0,\delta$, such that, for all $n\ge n_0$, $W>0$, integers $N\ge1$, and $0\le\tau\le\varepsilon_0/n^2$:

1. If

$$
 \frac{n^3}{\sqrt N}+\frac{L_I\epsilon}{b_n^+}
 \le c\Gamma_{n,\tau},                              \tag{PC.36}
$$

   a successful rule exists. It returns at most $n+2$ positive arms and exact total weight $W$ for every data set, including unsuccessful data sets.

2. If any successful rule exists, then

$$
 \frac{n^3}{\sqrt N}+\frac{L_I\epsilon}{b_n^+}
 \le C\Gamma_{n,\tau}.                              \tag{PC.37}
$$

   The converse permits randomized rules and arbitrary positive-measure outputs under the measurable-displacement version of robust success.

Both assertions hold with the finite-array optimum in place of the all-measure optimum. If $\mathsf Q$ is uniform, the task is impossible for all sufficiently large $n$, even with infinitely many observations and $\epsilon=0$.

The summed form in (PC.36)--(PC.37) is an order-equivalent description of two restrictions. It does not identify the exact boundary between $c$ and $C$, an exact additive tradeoff constant, or a mechanism by which arbitrarily many samples overcome an excessive independent phase-error radius.

### 5.1 Uniform estimation and a valid array on every data set

Nonuniformity of $\mathsf Q$ supplies an integer $k_0\ge1$ with $\widehat{\mathsf Q}(k_0)\ne0$. The empirical real part of

$$
 \frac{e^{-ik_0Y}}{\widehat{\mathsf Q}(k_0)}
$$

has expectation $e^{-k_0^2t}$ and is bounded. Clip its sample mean to $[e^{-k_0^2t_+},e^{-k_0^2t_-}]$, and apply $-k_0^{-2}\log$. A bounded-observation concentration inequality and the bounded derivative of this inverse on the clipped interval give a measurable estimator with

$$
 \mathbb P_t\{|\widehat t-t|\le R_N\}\ge1-\delta,\qquad
 R_N=C_{\rm est}/\sqrt N,                            \tag{PC.38}
$$

uniformly on $I$, where $C_{\rm est}$ depends on the fixed detector, interval, and confidence. This is the parameter experiment used in section 7 of the finite-tolerance theorem.

Use the lower confidence endpoint

$$
 a=\max\{t_-,\min\{t_+,\widehat t-R_N\}\}.
$$

On the event in (PC.38),

$$
 a\le t,\qquad s=t-a\le2R_N.                         \tag{PC.39}
$$

At $a$, prescribe (PC.30) with $a$ replacing $t$, and use the measurable finite positive realization. Since $a\in I$ for every data set, positivity, the $n+2$ arm bound, and the exact mass constraint hold without conditioning on the event.

### 5.2 Simultaneous time and phase losses

Use construction constants $c_s,d_s$ and a tolerated-comparator slack as in section 4.2. Equations (T.26)--(T.30), including their full atomic Fourier tail, give the following uniform form on the event (PC.39):

$$
 \inf_\theta\{f_{t,\mu}(\theta)+r_nM_{t,\mu}\}
 \ge c_6Wb_n(t)\{\rho_n(t)+n^2\tau\}
       -C_6Wb_n(t)n^3s.                             \tag{PC.40}
$$

Here is the dependence needed to use this estimate. The spare harmonic supplies a positive term comparable to $Wb_q(t)$. The tail after $q$ is $o(Wb_q(t))$. The tolerated term is at least a fixed multiple of $Wn^2\tau b_n(t)$. The time-mismatch loss is at most a fixed multiple of $Wn^3b_n(a)s$. Condition (PC.36) implies

$$
 sn^2\le C\Gamma_{n,\tau}/n=o(1),\qquad
 b_n(a)/b_n(t)=e^{sn^2}=1+o(1),                      \tag{PC.41}
$$

uniformly over the stated tolerance window. Thus the final loss has the form shown in (PC.40). This use of (T.29) preserves the one-sided heat comparison; it does not treat a general two-sided parameter error as if it were a heat semigroup.

The later phase perturbation subtracts at most $(1+r_n)WL_I\epsilon$ from the ratio margin, by (PC.33). Both $b_n(t)\ge b_n^+$ and $\rho_n(t)\ge\rho_n(t_+)$. Therefore a sufficiently small fixed $c$ in (PC.36) makes the combined losses at most half of the positive term in (PC.40). The robust ratio margin is strictly positive.

For performance, (T.31) gives the nominal lower bound

$$
 M_{t,\mu}\ge(c_s-o(1))Wnq b_n(t).
$$

The phase perturbation loses at most $WL_I\epsilon$, and (PC.36) gives

$$
 \frac{L_I\epsilon}{nq b_n(t)}
 \le c\frac{b_n^+\Gamma_{n,\tau}}{nq b_n(t)}
 \le c\frac{\Gamma_{n,\tau}}{nq}=o(1).               \tag{PC.42}
$$

Together with (PC.29) and $c_s(1-\eta)>c_0$, this proves the same-comparator performance requirement. The confidence event has probability at least $1-\delta$, and all estimates are uniform over $t,W,\tau$. This proves (PC.36).

### 5.3 Converse and its precise content

Set every phase error equal to zero. A rule successful for the joint task is then successful for the Gaussian finite-tolerance design task in Theorem T.1, with the identical ratio, budget, comparator, confidence and performance fraction. Its all-source testing lower bound yields

$$
 N\ge c_7\frac{n^6}{\Gamma_{n,\tau}^2},\qquad
 \frac{n^3}{\sqrt N}\le C_7\Gamma_{n,\tau}.           \tag{PC.43}
$$

Next fix the true time at $t=t_+$. A rule with positive success probability must return a robustly feasible source on at least one successful outcome. The all-source upper bound of Theorem PC.2 applies to every such source, whether randomized or deterministic and whether or not it is near-optimal. Hence

$$
 \epsilon\le C_8\frac{b_n^+\Gamma_{n,\tau}}{L_I},\qquad
 \frac{L_I\epsilon}{b_n^+}\le C_8\Gamma_{n,\tau}.      \tag{PC.44}
$$

Adding (PC.43) and (PC.44) proves (PC.37). The statistical and implementation restrictions are individually necessary; the sum combines them only up to fixed constants. No testing pair from the larger nonparametric noise family is used in this argument.

For a uniform detector law, the observations do not depend on $t$. The disjoint-success construction for the exact Gaussian family in Theorem T.1 already rules out the zero-error task, and therefore rules out the joint task. The statements for the finite-array comparator follow from the corresponding inherited testing bound, while the same construction remains successful against the larger all-measure optimum. $\square$

## 6. Consequences and scope

At the exact target $r=1/n$, the independent phase-control radius has scale

$$
 \epsilon_*\asymp\frac{a_{n+1}e^{-t(n+1)^2}}{L_I}.
                                                               \tag{PC.45}
$$

At a fixed small upper-edge tolerance $\tau=\varepsilon_0/n^2$, it has scale $a_ne^{-tn^2}/L_I$. The latter still includes the absolute attenuation of the useful-current harmonics. By comparison, the inherited precision of the common Gaussian parameter is of order $[\rho_n(t_+)+n^2\tau]/n^3$. These are different control requirements. Accurate measurement of one shared parameter does not remove the sensitivity to independent errors introduced later in the arm phases.

The finite exclusions can answer a bounded design question without applying an asymptotic threshold at an unverified value of $n$. They quantify over every positive source, every nominal phase configuration, and every arm count. A physical application must separately specify the kernel, the actual meaning of an independent phase tolerance, an operating target, and any required minimum current or energy budget. The results do not identify a particular platform's attainable phase precision or claim that independent adversarial phase error is its dominant imperfection.

Several distinctions are essential:

* If every arm has the same error $e_i=e$, the output is merely translated: $f_e(\theta)=f(\theta-e)$. Both extrema are unchanged. The independent-error obstruction cannot be applied to this common-mode model.
* Random centered manufacturing errors, restricted correlations, post-manufacture per-arm calibration, and feedback corrections impose different quantifiers or information. Replication may help in a stochastic model; the deterministic box theorem does not exclude that possibility.
* The finite theorem allows any smooth fixed kernel, including zero external heat time. The matching and joint laws keep $I\subset(0,\infty)$ fixed. They do not assert uniformity as $t_-$ tends to zero, as transparency tends to the ballistic endpoint, or as the kernel changes with $n$.
* A kernel chosen as $F_n-1$ while changing its degree with the target is a useful boundary check: a single arm has ratio $1/n$ and any individual phase shift merely translates it. The derivative-grid infimum can vanish, so the finite certificate is correctly inconclusive. Such a sequence does not satisfy the fixed-kernel hypotheses of the matching theorem.
* The source model permits arbitrarily small positive arm weights. No minimum classical-regime energy per arm, integer channel constraint, self-consistent inductance, or thermal switching dynamics has been inserted into the statement. The output remains the static externally averaged current--phase response.

All comparisons concern the same tolerated positive-source class and preserve the full Fourier tails. The finite numerical certificates and their physical parameter provenance are reported separately from the general proofs.

---

# Finite calibration and acceptance of a certified operating window

This section supplies an explicit finite calibration rule for a window certified for one fixed positive array. It is not a finite minimax lower bound and does not assert experimental applicability of an assumed detector or error model.

## FC.1 A deterministic window certificate

Let $\mu=\sum_i w_i\delta_{\psi_i}$ have positive weights and total mass $W$, and fix $t_0>0$. Write $f_t=T_tJ*\mu$. Suppose rigorous bounds give
$$
 f_{t_0}(0)\ge W P_*,\qquad
 \inf_\theta\{f_{t_0}(\theta)+r f_{t_0}(0)\}\ge W S_*,
 \qquad P_*,S_*>0.                                      \tag{FC.1}
$$
Let $0< H< t_0$, and assume
$$
 \sup_{|t-t_0|\le H}\|f_t''\|_\infty\le W D_*,
 \qquad
 \sup_{|t-t_0|\le H}\|K_t'\|_\infty\le L_* .              \tag{FC.2}
$$
The heat equation and the fundamental theorem of calculus imply
$\|f_t-f_{t_0}\|_\infty\le WD_*|t-t_0|$.
For independent fixed arm offsets $|\delta_i|\le\epsilon$, positivity and the same total budget give
$\|f_{t,\delta}-f_t\|_\infty\le WL_*\epsilon$.
Consequently the one number
$$
 E_*=D_*H+L_*\epsilon                                    \tag{FC.3}
$$
controls both errors. If
$$
 (1+r)E_*\le S_*,\qquad E_*< P_*,                         \tag{FC.4}
$$
then every $t\in[t_0-H,t_0+H]$ and every allowed fixed error vector obey
$$
 M_{t,\delta}\ge W(P_*-E_*)>0,\qquad
 -\min f_{t,\delta}\le rM_{t,\delta}.                    \tag{FC.5}
$$
Indeed, the all-phase expression with the actual value at zero is at least
$W[S_*-(1+r)E_*]$, and the actual maximum is at least that value at zero. This proves the desired ratio with the actual peak, without assuming that the nominal maximizing phase stays fixed.

A Fourier certificate for $D_*$ must use the lower time endpoint:
$$
 D_*\ \ge\ 2\sum_{k\ge1} k^2 |j_k|e^{-(t_0-H)k^2}
                    |\widehat\mu(k)|/W.                 \tag{FC.6}
$$
The full tail is included. A curvature bound only at $t_0$ cannot be used for the lower half of the window. Likewise one may bound $L_*$ by the kernel derivative Fourier sum at $t_0-H$. The actual array moments in (FC.6), rather than the coarse estimate $|\widehat\mu(k)|\le W$, can make the certified window substantially wider.

## FC.2 A finite statistical acceptance rule

For a known probability detector law $Q$, select a known nonzero Fourier coefficient $q_k=\widehat Q(k)$, $k\ge1$. Suppose the unknown heat time lies in a stated broad prior interval
$$
 0\le a< b<\infty.
$$
Observations $Y_i$ are independent with law $w_t*Q$. Define
$$
 X_i=\operatorname{Re}\!\left(
 e^{-ikY_i}\frac{\overline{q_k}}{|q_k|}
 \right),\qquad
 \mathbb E_t X_i=|q_k|e^{-k^2t}=m(t),\qquad |X_i|\le1.
$$
Let $m_{\min}=|q_k|e^{-k^2b}$ and $m_{\max}=|q_k|e^{-k^2a}$.
Clip $\overline X_N$ to this closed interval, obtaining $\widetilde m$, and put
$$
 \widehat t=-k^{-2}\log(\widetilde m/|q_k|).
$$
Clipping does not increase the distance to the true $m(t)$, while the inverse function is Lipschitz with constant $1/(k^2m_{\min})$. Thus for every $d>0$,
$$
 \Pr_t\{|\widehat t-t|>d\}
 \le 2\exp[-N k^4m_{\min}^2d^2/2],                     \tag{FC.7}
$$
by Hoeffding's inequality. A sufficient integer sample budget is
$$
 N\ge\left\lceil
 \frac{2\log(2/\alpha)}{k^4m_{\min}^2d^2}
 \right\rceil.                                         \tag{FC.8}
$$
This is an explicit sufficient count, not an assertion that it is optimal.

For the deterministic window of FC.1, take $d=H/4$ and accept the array only when
$$
 |\widehat t-t_0|\le H/2.                                \tag{FC.9}
$$
On the confidence event, acceptance implies $|t-t_0|\le3H/4< H$, so (FC.5) holds for every allowed manufacturing error. Conversely, if $|t-t_0|\le H/4$, the procedure accepts on that event. Uniformly on the broad prior interval, the probability of accepting outside the certified operating window is at most $\alpha$; uniformly on its inner quarter-window, acceptance probability is at least $1-\alpha$. A rejection is an inconclusive certification outcome, not a proof of physical impossibility.

The deterministic guarantee itself does not require data when it is already known that $t$ belongs to the certified window. The statistical rule is useful when that membership is unknown. It is distinct from the large-$n$ design theorem, which must return a near-optimal feasible design at every parameter in its stated interval.

## FC.3 A variance-sensitive count for an explicitly ideal detector

An ideal detector $Q=\delta_0$ is a permitted known nonuniform law, not an assumption inferred from any device experiment. With $k=1$, $X_i=\cos Y_i$,
$$
 m(t)=e^{-t},\qquad
 \operatorname{Var}_t X_i
 =\frac{1+e^{-4t}}2-e^{-2t}
 =\frac{(1-e^{-2t})^2}{2}
 \le v_b:=\frac{(1-e^{-2b})^2}{2}.                       \tag{FC.10}
$$
For $z=m_{\min}d=e^{-b}d$, a sharper sufficient sample count is
$$
 N\ge\left\lceil
 \frac{(2v_b+\frac43z)\log(2/\alpha)}{z^2}
 \right\rceil.                                         \tag{FC.11}
$$
For completeness, the classical bounded-variable Bernstein estimate used here follows directly from its exponential-series argument. For $Z=X-\mathbb EX$, one has $|Z|\le2$, $\mathbb EZ=0$, and
$\mathbb E|Z|^j\le2^{j-2}v_b$ for integers $j\ge2$.
The elementary factorial bound $j!\ge2\,3^{j-2}$ gives, for $0<\lambda<3/2$,
$$
 \mathbb E e^{\lambda Z}
 \le \exp\!\left[\frac{v_b\lambda^2}
                       {2(1-2\lambda/3)}\right].
$$
Independence, Markov's inequality and
$\lambda=z/(v_b+2z/3)$ give the upper tail
$\exp[-Nz^2/(2v_b+4z/3)]$. Apply the same argument to $-Z$ and add the two tails. The inverse-map argument of FC.2 proves (FC.11). This concentration argument is a standard tool and is not counted as a new research contribution.

For example, if a separate deterministic certificate establishes
$t_0=10^{-3}$, $H=10^{-6}$, and a permitted phase-error radius, the choices
$$
 [a,b]=[1/2000,3/2000],\quad
 d=1/4{,}000{,}000,\quad \alpha=1/20
$$
make (FC.11) a fully specified finite count. A conservative integer choice is
$N=555{,}000{,}000$. This can be checked using rational inequalities alone:
$v_b\le2b^2=9/2{,}000{,}000$,
$z\ge(1-b)d=1997/8{,}000{,}000{,}000$, and
$\log40<37/10$. The latter follows, for example, because the sum of
the first sixteen nonnegative terms of the exponential series at $37/10$
already exceeds 40. Substitution gives a bound strictly less than the
stated integer. The count is a deliberately explicit sufficient bound,
not a necessary sample cost. The certified output and phase-error radius
still come from (FC.1)-(FC.6); neither follows from the concentration
inequality alone.


---

# Retained cumulative manuscript: preceding complete edition

The following cumulative analysis supplies the earlier mathematical results in full. Statements about contributions and future work within these earlier sections describe their respective editions; the present contribution and scope are stated above. References T, P, S, G and the earlier numbered parts are resolved within this text.

# Finite-tolerance calibration of positive Josephson arrays under Gaussian phase noise

Research manuscript · 30 November 2026

## Abstract

Consider a positive array of translated copies of a known current–phase kernel, with fixed total source weight $W$, under an unknown wrapped Gaussian phase-averaging parameter $t$ in a fixed nondegenerate compact interval inside $(0,\infty)$. Calibration data are independent phase observations through a known, fixed, nonuniform detector law. At diode ratio $r_n=1/n+\tau_n$, success requires both feasibility and a fixed positive fraction of the optimum for that same relaxed ratio and the same source budget.

For sufficiently small fixed $\varepsilon_0>0$, uniformly over $0\le\tau_n\le\varepsilon_0/n^2$, we prove that the minimax number of calibration observations for design is
$$
 N_{\mathrm{design}}(n,\tau_n)\asymp
 \frac{n^6}{[\rho_n(t_+)+n^2\tau_n]^2},
 \qquad
 \rho_n(t)=\frac{|\widehat J(n+1)|}{|\widehat J(n)|}e^{-t(2n+1)}.
$$
The matching upper bound uses at most $n+2$ positive arms, retains the complete Fourier tail, and respects the budget on every dataset. The converse allows every positive source measure and randomized algorithm. Estimating the relaxed optimal current to any fixed relative accuracy requires $\asymp n^4$ observations throughout the same tolerance window.

The new geometric step bounds a sum of contact-point curvatures under short additional heat averaging. It replaces a uniform derivative approximation that loses the necessary scale when the ratio tolerance is nonzero. The tolerance crossover is $\tau_n\asymp\rho_n(t_+)/n^2$: above this exponentially small scale, the design cost becomes $\asymp n^2/\tau_n^2$. At $\tau_n=\varepsilon/n^2$, design costs $\asymp n^6$, leaving a factor $n^2$ relative to valuation. These are asymptotic results for an external static phase-averaging model. They do not constitute a switching-current theory or a device validation.

## Contribution and relation to earlier work

Supercurrent interferometers and higher harmonics provide physical motivation for synthesizing directional critical-current responses [R1]. Positive-arm Fourier engineering offers a related device construction framework [R2]. This manuscript fixes the kernel and total positive source weight and asks a statistical calibration question about the entire feasible design class.

The preceding cumulative manuscript established the exact Gaussian zero-tolerance endpoint, including its own optimal-current comparator, measurable finite-arm realization, and the separation between valuation and design. It also studied tolerance in a larger nonparametric experiment. Those mathematical results and their proofs are included in full below. A testing pair from the larger experiment cannot prove a lower bound inside the one-parameter Gaussian family.

The contribution here is the nonzero-tolerance theorem for that exact Gaussian family, measured against the same relaxed optimum. The proof has three coupled elements: a comparator estimate uniform over the small tolerance window, an all-design separation argument using summed bulk-contact curvature, and a finite positive-arm construction attaining the resulting statistical rate. The broad principle that strict constraints can require more data than relaxed constraints is already established in constrained statistical decision problems [R3]; that principle alone is not claimed as new.

Thermal fluctuations in a dynamical junction model are a different scientific question. Exact stationary formulas and low-temperature mechanisms in that setting already have substantial prior treatment [R4]. No claim about those dynamics is inferred from the external averaging model here.

## Reading map

Sections 1–2 state the experiment and control the full Fourier tail and relaxed comparator. Sections 3–5 prove the new contact-geometry estimate and the all-design lower bound. Sections 6–7 give the finite positive-arm upper bound and the calibration experiment. Section 8 records the crossover, valuation rate, and limits of the result.

All constants hidden by $\asymp$ may depend on the fixed kernel, parameter interval, detector, confidence, performance fraction, and valuation accuracy. They are uniform in $n,W,\tau_n$ on the stated range. The theorem does not predict a numerical sample count for a particular device.

## 1. Model and theorem

Use normalized Haar measure on the circle. Fix a real continuous mean-zero
kernel $J$, with $j_k=\widehat J(k)\ne0$ and $a_k=|j_k|$ for every $k\ge1$.
Assume $0< l\le a_{k+1}/a_k\le u<\infty$. Fix $W>0$ and a nondegenerate
compact interval $I=[t_-,t_+]\subset(0,\infty)$.
A source is a positive measure $\mu$ of total mass $W$, giving
$$
 f_{t,\mu}=T_t(J*\mu),\qquad
 \widehat f_{t,\mu}(k)=e^{-tk^2}j_k\widehat\mu(k).                 \tag{T.1}
$$
Write $M=\max f$, $m=-\min f$. Let $A_t^{\rm all}(r;W)$ and
$A_t^{\rm fin}(r;W)$ optimize $M>0$ under $m\le rM$, respectively over
all positive source measures and finite atomic positive sources.
The data are iid from $w_t*Q$, where $w_t$ is the wrapped Gaussian heat
law and $Q$ is a fixed known detector law. $Q$ need not be symmetric.

Fix performance fraction $0< c_0<1$, failure probability $0<\delta<1/4$,
and any fixed relative valuation error $0<\varepsilon_v<1$.
Put
$$
 q=n+1,\quad r_n=1/n+\tau_n,\quad d_n=a_q/a_n,\quad
 \rho_n(t)=d_ne^{-t(2n+1)},\quad
 C_n(t)=Wnq a_ne^{-tn^2},
$$
$$
 \lambda_n=\rho_n(t_+)/n^3,\qquad
 h_n=\lambda_n+\tau_n/n
     =\frac{\rho_n(t_+)+n^2\tau_n}{n^3}.                       \tag{T.2}
$$
Design success means
$$
 M>0,\qquad m\le r_nM,\qquad M\ge c_0A_t(r_n;W),              \tag{T.3}
$$
using the same relaxed ratio for feasibility and comparator.
All outputs must respect the mass budget even on sample failure events.
The converse allows every positive measure and independent randomized
algorithms. Valuation estimates the chosen relaxed optimum to relative
error $\varepsilon_v$. Both tasks require success probability at least
$1-\delta$, uniformly over $t\in I$.

**Theorem T.1.** Suppose $Q$ is nonuniform. There is
$\varepsilon_0>0$, depending only on the fixed model and performance and
valuation specifications, such that, for all sufficiently large $n$ and
every $0\le\tau_n\le\varepsilon_0/n^2$,
$$
 N_{\rm design}(n,\tau_n)\asymp h_n^{-2}
 =\frac{n^6}{[\rho_n(t_+)+n^2\tau_n]^2},\qquad
 N_{\rm val}(n,\tau_n)\asymp n^4.                            \tag{T.4}
$$
Each assertion holds with either comparator. The upper design has at most
$n+2$ atoms and succeeds against the all-measure comparator. Constants
are uniform in $n,W,\tau_n$, but may depend on the fixed kernel, interval,
detector, confidence, performance fraction, and valuation accuracy.
If $Q$ is uniform, neither fixed-confidence task is possible at any
sample size, including an infinite iid sequence.

The proof uses four explicit inherited inputs: finite trigonometric
positive-moment realization; the uniform endpoint law
$A_t^{\rm fin}(1/n;W)\sim A_t^{\rm all}(1/n;W)\sim C_n(t)$;
the moment construction recalled in section 6; and the Gaussian parameter
experiment recalled in section 7. No testing pair from the larger
nonparametric Fourier-envelope experiment is used.

## 2. Full tails and the same relaxed comparator

For integers $0\le r\le4$, the ratio hypothesis gives, uniformly on $I$,
$$
 D_{n,r}(t):=2W\sum_{k>n}k^r a_ke^{-tk^2}
 \le C_r Wq^r a_qe^{-tq^2}.                                \tag{T.5}
$$
To see this, consecutive terms after $q$ have ratio at most a fixed
polynomial factor times $u e^{-t_-(2k+1)}$, eventually at most $1/2$.
The first term therefore controls the sum. This also proves all needed
differentiated Fourier convergence. Put $D=D_{n,0}(t)$.
If $M\ge c_*C_n(t)$, for a fixed $c_*>0$, then
$$
 D_{n,r}/M\le Cn^{r-2}\rho_n(t).                             \tag{T.6}
$$

Given a fixed small $\eta>0$, choose $\varepsilon_0$ sufficiently small,
then $n$ sufficiently large. Uniformly for $0\le n^2\tau\le\varepsilon_0$,
$$
 (1-o(1))C_n(t)\le A_t^{\rm fin}(1/n+\tau;W)
 \le A_t^{\rm all}(1/n+\tau;W)\le C_n(t)/(1-\eta).            \tag{T.7}
$$
The lower bound follows from the strict endpoint. Here is the upper
argument, to ensure that the proof uses the same relaxed comparator.
Outputs with $M< C_n/2$ are trivial. For any other feasible output,
translate its maximizing phase to zero, let $p=P_nf$, and factor
$$
 P=p+rM+D\ge0,\qquad a=rM+D,\qquad
 P=a|V|^2,\quad V(\theta)=\sum_{k=0}^n v_ke^{ik\theta},
 \quad\sum|v_k|^2=1.
$$
Let $U=q^{-1/2}\sum_{k=0}^ne^{ik\theta}$, and phase-adjust $v$ so that its
inner product with $u=(1,\ldots,1)/\sqrt q$ is nonnegative.
Since $p(0)\ge M-D$,
$$
 |\langle v,u\rangle|^2\ge
 \frac{(1+r)M}{q(rM+D)}=\frac1{1+x},\qquad
 x=\frac{n\tau+qD/M}{1+r}.                                  \tag{T.8}
$$
With $E=V-U$, $e=\|v-u\|_2$, the elementary inequality
$2[1-(1+x)^{-1/2}]\le x$ gives
$$
 e^2\le x\le C\{n\tau+\rho_n(t)/n\},\qquad
 qe^2\le C\{n^2\tau+\rho_n(t)\}.                             \tag{T.9}
$$
Expansion of the endpoint product gives
$$
 |qv_n\overline v_0-1|\le2\sqrt q\,e+qe^2.
$$
This is at most $\eta$ by making $\varepsilon_0$ small and then $n$
large. Positivity of the source gives $|\widehat f(n)|\le Wa_ne^{-tn^2}$;
the factorization gives
$$
 |\widehat f(n)|=a|v_n\overline v_0|
 \ge\frac{rM+D}{q}(1-\eta)
 \ge\frac{M}{nq}(1-\eta).
$$
This proves (T.7). The same estimates work for any fixed lower bound
$M\ge c_*C_n(t)$. They do not assert a uniform prefactor over an
arbitrary fixed, large interval of $n^2\tau$.

## 3. Relative smooth rigidity and peak decay

Consider any successful source, even under the finite comparator.
For large $n$,
$$
 M\ge(c_0/2)C_n(t).                                        \tag{T.10}
$$
Let $F_n=|U|^2$, $\phi_n=(F_n-1)/n$. Uniformly over these outputs,
$$
 \left\|f^{(r)}/M-\phi_n^{(r)}\right\|_\infty
 \le\epsilon_n n^r,\qquad 0\le r\le4,\quad
 \epsilon_n\longrightarrow0.                              \tag{T.11}
$$
This is relative derivative control, not the old absolute $C^4$
approximation, which is not available at nonzero tolerance.

Indeed, coefficient Cauchy--Schwarz gives
$$
 \|E^{(r)}\|_\infty\le C_r n^{r+1/2}e,\qquad
 \|U^{(r)}\|_\infty\le C_r n^{r+1/2}.
$$
Leibniz's rule then bounds the $r$-th derivative of
$|V|^2-F_n$ by $C_rn^{r+1}(e+e^2)$. Also
$$
 p/M-\phi_n=(a/M)(|V|^2-F_n)+(\tau+D/M)(F_n-1).
$$
The explicit Fourier sum bounds $F_n^{(r)}$ by $C_rn^{r+1}$.
Equations (T.6) and (T.9), with $n^2\tau\le\varepsilon_0$, now prove
(T.11), after adding the full Fourier tail.
In particular,
$$
 \|f''\|_\infty\le CMn^2,\qquad
 \|f^{(4)}\|_\infty\le CMn^4.                               \tag{T.12}
$$

There are fixed $\gamma,c_1>0$ such that
$$
 \phi_n(\theta)\le1-\gamma\quad(1/n\le|\theta|\le\pi),\qquad
 \phi_n''(\theta)\le-c_1n^2\quad(|\theta|\le1/n).             \tag{T.13}
$$
For the first inequality in $1/n\le|\theta|\le4/n$, use
$$
 1-F_n(\theta)/q
 =\frac2{q^2}\sum_{k=1}^n(q-k)(1-\cos k\theta),
$$
restricting $k$ to $[n/8,n/4]$. For $|\theta|\ge4/n$, use
$F_n/q\le\pi^2/(q^2\theta^2)\le\pi^2/16<1$.
For the second inequality, every $\cos(k\theta)\ge\cos1>0$, and
$$
 \phi_n''(\theta)
 =-\frac2n\sum_{k=1}^n k^2(1-k/q)\cos(k\theta)
 \le-\frac{\cos1}{6}q(n+2).
$$

Let $f_s=T_sf$, $M_s=\max f_s$. There are fixed $s_*,b>0$ such that
$$
 M_s\le M-bMn^2s\qquad(0\le s\le s_*/n^2).                 \tag{T.14}
$$
To prove this, use heat contraction and
$\|T_sf-f\|_\infty\le s\|f''\|_\infty$.
Choose $s_*$ small relative to the peak gap. By (T.11)--(T.13), every
maximizer of $f_s$ then lies in $|\theta|<1/n$.
On that interval $f''\le-cMn^2$. The bound
$$
 \|(T_rf)''-f''\|_\infty\le r\|f^{(4)}\|_\infty
$$
preserves a fixed fraction of this curvature for every
$r\le s_*/n^2$, after another fixed reduction of $s_*$.
For any maximizing point $\theta_s$, integrate at that fixed point:
$$
 M_s=f(\theta_s)+\int_0^s(T_rf)''(\theta_s)\,dr
 \le M-bMn^2s.
$$
No differentiability or uniqueness of a moving maximum is used.

## 4. Summed bulk-contact heat estimate

Set $\theta_j=2\pi j/q$ and
$$
 \mathcal B_n=\{j:\lceil q/4\rceil\le j\le\lfloor3q/4\rfloor\}.
$$
For large $n$, this lies in $\{1,\ldots,n\}$ and has at least $q/3$
members. The key new estimate is
$$
 \sum_{j\in\mathcal B_n}|(T_sf)''(\theta_j)|\le CMn
 \qquad(0\le s\le s_*/n^2).                                \tag{T.15}
$$
It is a sum estimate; no claim that every individual bulk derivative
is $O(M)$ is required.

Fix $|z|\le\pi/4$. Every $\theta_j+z$, modulo $2\pi$, stays a
distance at least $\pi/4$ from zero. The geometric-sum formula
$$
 U(\theta)=q^{-1/2}\frac{1-e^{iq\theta}}{1-e^{i\theta}}
$$
and its first two derivatives give
$|U^{(r)}(\theta_j+z)|\le C_rn^{r-1/2}$, $r=0,1,2$.
Therefore
$$
 \Big(\sum_{j\in\mathcal B_n}|U^{(r)}(\theta_j+z)|^2\Big)^{1/2}
 \le C_rn^r.                                               \tag{T.16}
$$
Discrete Parseval is exact on the full $q$-point shifted grid:
$$
 \sum_{j=0}^{q-1}|E^{(r)}(\theta_j+z)|^2
 =q\sum_{k=0}^n k^{2r}|v_k-u_k|^2
 \le qn^{2r}e^2.                                           \tag{T.17}
$$
For $r=0$, $k^{2r}$ means 1 including $k=0$.
The degree $n=q-1$ prevents aliasing.
Since
$$
 p''=2a\{|V'|^2+\operatorname{Re}(V''\overline V)\},
$$
Cauchy--Schwarz and (T.16)--(T.17) imply
$$
 \sum_{j\in\mathcal B_n}|p''(\theta_j+z)|
 \le Ca n^2(1+\sqrt q\,e+qe^2)\le CMn.                     \tag{T.18}
$$
We used $a/M\le C/n$ and $qe^2\le C(\varepsilon_0+\rho_n)$.
The full tail adds at most $qD_{n,2}\le CMn\rho_n(t)\le CMn$.

For $s>0$, let $Z\sim N(0,2s)$. Periodicity gives
$T_sf''(\theta)=\mathbb E f''(\theta+Z)$.
On $|Z|\le\pi/4$ use (T.18); on the complement use
$\sum_{\mathcal B_n}|f''|\le CMn^3$, from (T.12).
The Gaussian bound
$$
 \Pr(|Z|>\pi/4)\le2e^{-\pi^2/(64s)}
$$
shows that $n^2$ times this probability is bounded uniformly when
$s\le s_*/n^2$. Thus taking expectations proves (T.15).
The case $s=0$ was already covered. Integrating in $s$ yields
$$
 \sum_{j\in\mathcal B_n}
       [T_sf(\theta_j)-f(\theta_j)]\le CMns.                \tag{T.19}
$$
The corresponding absolute-value bound also holds.

## 5. Separation for every successful source

Suppose the source succeeds at $t$, with relaxed ratio $r=1/n+\tau$.
Define $u_j=f(\theta_j)+rM\ge0$, $j=1,\ldots,n$.
If the same source is even feasible at $t+s$, with
$0< s\le s_*/n^2$, then
$$
 u_j\ge r(M-M_s)-[T_sf(\theta_j)-f(\theta_j)].
$$
Sum over the bulk. Equations (T.14), (T.19), $r\ge1/n$, and
$|\mathcal B_n|\ge q/3$ give, for $n$ large,
$$
 \sum_{j=1}^nu_j\ge\sum_{j\in\mathcal B_n}u_j\ge cMn^2s.     \tag{T.20}
$$
The first inequality uses actual initial feasibility at every contact.

Since $f(0)=M$, the exact full-output grid identity gives
$$
 \sum_{j=1}^nu_j
 =\sum_{j=0}^{q-1}f(\theta_j)+n\tau M
 =q\sum_{\ell\ne0}\widehat f(\ell q)+n\tau M
 \le CqWa_qe^{-tq^2}+n\tau M.                              \tag{T.21}
$$
Translation phases have modulus one and do not affect this bound.
Absolute convergence justifies interchanging grid and Fourier sums;
bounded kernel ratios and the Gaussian weights bound all nonzero aliases
by a fixed multiple of the first one.
Combining (T.10), (T.20) and (T.21) proves the necessary condition
$$
 s\le C_{\rm sep}\{\rho_n(t)/n^3+\tau/n\}.                   \tag{T.22}
$$
This is a converse for every positive source, not merely the proposed
construction or a particular estimator.

Choose fixed $K>4C_{\rm sep}$, and set
$$
 s_n=Kh_n,\qquad t_0=t_+-s_n,\qquad t_1=t_+.                \tag{T.23}
$$
Uniformly over the allowed tolerances, $s_n=O(n^{-3})$ and $ns_n\to0$.
Hence both parameters lie in $I$, $s_n\le s_*/n^2$, and
$\rho_n(t_0)\le2\rho_n(t_+)$, for all sufficiently large $n$.
A source successful at $t_0$ and feasible at $t_1$ would contradict
$$
 Kh_n\le C_{\rm sep}(2\lambda_n+\tau/n)\le2C_{\rm sep}h_n.
$$
Thus the two successful-source sets are disjoint.

## 6. Matching finite positive-arm design

Choose $c\in(c_0,1)$, $d>0$ with $c+d<1$, and then $\eta>0$ so small
that $c(1-\eta)>c_0$. Reduce $\varepsilon_0$ to ensure (T.7) with this
$\eta$. At a proposed time $a\in I$, prescribe moments through $q=n+1$:
$$
 z_0=1,\qquad
 z_k=c(q-k)\frac{a_ne^{-an^2}}{j_ke^{-ak^2}}\quad(1\le k\le n),
 \qquad z_q=d\,a_q/j_q,\qquad z_{-k}=\overline z_k.           \tag{T.24}
$$
For $n$ large, uniformly in $a$, the Toeplitz matrix is strictly positive.
Its $n$ and $q$ diagonals have combined operator norm at most $c+d<1$;
the sum of magnitudes from smaller diagonals tends to zero.
The inherited measurable atomic realization returns a positive measure
of mass $W$, with at most $n+2$ atoms. Its degree-$q$ output at time
$a$ is
$$
 p_0=A(F_n-1)+B\cos(q\theta),\quad
 A=cWq a_ne^{-an^2},\quad B=2dWa_qe^{-aq^2}.                 \tag{T.25}
$$
For true time $t=a+s$, $s\ge0$, put $G_s=T_sF_n$ and
$B_s=2dWa_qe^{-tq^2}$. The corresponding truncation is
$$
 p_s=A(G_s-1)+B_s\cos(q\theta),\qquad
 M_{p_s}=A(G_s(0)-1)+B_s.                                  \tag{T.26}
$$
Its cosine coefficients are nonnegative, so the maximum is indeed at zero.
The untruncated atomic tail has norm
$D_q(t)=2W\sum_{k>q}a_ke^{-tk^2}=o(B_s)$, uniformly on $I$.

The exact inequality $F_n\ge[1-\cos(q\theta)]/(2q)$, positive heat
averaging, and $B\le A/(2q)$ for $n$ large give
$$
 p_s+M_{p_s}/n
 \ge(1+1/n)B_s-\frac A n\{q-G_s(0)\}.                       \tag{T.27}
$$
The elementary second-moment identity gives
$$
 q-G_s(0)\le s n q(n+2)/6.                                  \tag{T.28}
$$
Maxima change by at most a uniform perturbation norm. Thus the true output
satisfies
$$
 f+rM_f\ge(1+1/n)(B_s-D_q(t))
       -A s q(n+2)/6+\tau M_f.                            \tag{T.29}
$$
Suppose $0\le s\le\gamma h_n$, for a sufficiently small fixed $\gamma>0$.
Then $sn^2\to0$ uniformly, and (T.26)--(T.28) give $M_f\ge An/2$.
For $n$ large, $D_q\le B_s/4$. Moreover,
$$
 B_s/A=\frac{2d}{cq}\rho_n(t)e^{-sn^2},\qquad
 s\le\gamma\{\rho_n(t)/n^3+\tau/n\}.                        \tag{T.30}
$$
Use $q$ comparable to $n$ and $e^{-sn^2}\ge1/2$.
The positive terms of (T.29) are at least a fixed positive multiple of
$A[\rho_n(t)/n+\tau n]$, and its loss is at most $CAn^2s$.
A sufficiently small $\gamma$, depending on $c,d$, makes the loss
at most half of the positive terms. This proves strict all-phase
feasibility at the actual $t$.

For performance, the same estimates give
$$
 M_f\ge An(1-O(sn^2))+B_s-D_q(t)\ge(c-o(1))C_n(t).          \tag{T.31}
$$
Here $An=cC_n(t)e^{sn^2}$ and $B_s-D_q\ge0$.
Combining (T.31), (T.7), and $c(1-\eta)>c_0$ proves success relative to
the same relaxed all-measure optimum.

Use an estimator $\widehat t$ with confidence radius
$r_N=L/\sqrt{\delta N}$, and take
$a=t_L=\max(t_-,\min(t_+,\widehat t-r_N))$.
On $|\widehat t-t|\le r_N$, $t_L\le t$ and $0\le t-t_L\le2r_N$.
For $N\ge Ch_n^{-2}$, $2r_N\le\gamma h_n$, proving the upper rate.
Even off the confidence event, $t_L\in I$, and the returned source
has positive weights, exact mass $W$, and at most $n+2$ atoms.

## 7. Statistics and valuation at the same relaxed target

For nonuniform $Q$, Fourier uniqueness gives fixed $k_*\ge1$ with
$\xi=\widehat Q(k_*)\ne0$. The bounded statistic
$$
 U(Y)=\operatorname{Re}(e^{-ik_*Y}\overline\xi/|\xi|)
$$
has mean $|\xi|e^{-tk_*^2}$.
Estimate its mean, clip to its range over $I$, and invert the logarithm.
Its inverse derivative is bounded, so
$$
 \Pr_t(|\widehat t-t|>r)\le L^2/(Nr^2).                     \tag{T.32}
$$
The observation density $w_t*Q$ has a uniform positive lower bound and
uniformly bounded time derivative on $I$. Hence
$$
 \chi^2(w_{t+s}*Q\,\|\,w_t*Q)\le C_I s^2.                  \tag{T.33}
$$
The product identity for chi-square divergence gives total variation at
most $1/4$ if $N\le c_I s^{-2}$.

Apply this to the pair (T.23). The success sets are disjoint by (T.22).
They are measurable: uniform Fourier tails make the map from positive
measures, with weak topology, to smooth outputs continuous, and extrema
are continuous in uniform norm. An algorithm succeeding with probability
at least $1-\delta$ on both alternatives induces a test with sum of
errors at most $2\delta<1/2$, contrary to total variation at most $1/4$.
Independent randomization cannot increase total variation.
This proves $N_{\rm design}\ge ch_n^{-2}$.

For valuation, first take $\eta$ and then $\varepsilon_0$ small in
terms of $\varepsilon_v$, so that (T.7) makes $C_n(t)$ a sufficiently
accurate fixed-relative approximation to either relaxed optimum.
Estimate $t$ to accuracy $\gamma_v/n^2$ and output $C_n(\widehat t)$.
Equation (T.32) gives this for $N\ge Cn^4$, and $\gamma_v$ controls
the extra relative factor $e^{(t-\widehat t)n^2}$.

For a matching converse, choose fixed $b>0$ with
$$
 (1-\eta)e^b>(1+\varepsilon_v)/(1-\varepsilon_v)
$$
with a strict margin. At $t_0=t_+-b/n^2$ and $t_1=t_+$, (T.7)
implies the same strict ratio separation between the true relaxed
optima for all large $n$.
Their relative-error success intervals are disjoint. Apply (T.33) with
$s=b/n^2$ to obtain $N_{\rm val}\ge cn^4$.
This completes the theorem.

For uniform $Q$, the observation law is independent of $t$.
The same disjoint-success arguments rule out success probability
strictly greater than $1/2$, even with an infinite iid sequence.

## 8. Consequences and boundaries

The crossover scale is
$$
 \tau_{\rm cross}(n)=\rho_n(t_+)/n^2
 =d_ne^{-t_+(2n+1)}/n^2.                                  \tag{T.34}
$$
At smaller tolerance, the zero-tolerance rate persists up to constants.
At larger tolerance within the specified window,
$$
 N_{\rm design}\asymp n^2/\tau_n^2.                        \tag{T.35}
$$
Thus a fixed small multiple of $n^{-2}$ changes the exponential
endpoint cost to polynomial order $n^6$, while the same relaxed
valuation task stays at $n^4$.
The extra design cost does not disappear completely:
$$
 N_{\rm design}/N_{\rm val}
 \asymp n^2/[\rho_n(t_+)+n^2\tau_n]^2.                      \tag{T.36}
$$
The performance resolution $n^{-2}$ never dominates $h_n$ inside this
window; even its upper edge has $h_n$ of order $n^{-3}$.
Extrapolating the formula to $\tau$ of order $n^{-1}$, and announcing
an $n^4$ saturation, would be invalid. The comparator changes its
effective harmonic order outside the small window; the next reciprocal
endpoint is already only order $n^{-2}$ above $1/n$.

The new mathematical device is (T.15): a summed, shifted-grid bulk
curvature bound for the full relaxed near-extremizer class.
The positive moment theorem, Fejer factorization, heat equation,
parameter estimation, and testing inequalities are inherited or
standard inputs, not claimed as inventions here.

The result still concerns independent external Gaussian averaging.
It does not treat internal thermal feedback, switching currents,
manufacturing precision, minimum arm weight, unknown kernel,
unknown Gaussian mean, or a joint $t_-\downarrow0$ limit.
It closes the exact Gaussian finite-tolerance gap left by the zero-tolerance analysis below.

## References and source scope

**[R1]** R. Seoane Souto, M. Leijnse, and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702).

**[R2]** A. M. Bozkurt, J. Brookman, V. Fatemi, and A. R. Akhmerov, “Double-Fourier engineering of Josephson energy-phase relationships applied to diodes,” *SciPost Physics* **15**, 204 (2023). DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204). Author manuscript: [arXiv:2307.04830](https://arxiv.org/abs/2307.04830).

**[R3]** S. Vaswani, L. F. Yang, and C. Szepesvári, “Near-Optimal Sample Complexity Bounds for Constrained MDPs,” *Advances in Neural Information Processing Systems* **35**, 3110–3122 (2022). [Proceedings paper](https://proceedings.neurips.cc/paper_files/paper/2022/file/14a5ebc9cd2e507cd811df78c15bf5d7-Paper-Conference.pdf).

**[R4]** G. S. Seleznev and Ya. V. Fominov, “Influence of capacitance and thermal fluctuations on the Josephson diode effect in asymmetric higher-harmonic SQUIDs,” *Physical Review B* **110**, 104508 (2024). DOI: [10.1103/PhysRevB.110.104508](https://doi.org/10.1103/PhysRevB.110.104508). Author manuscript: [arXiv:2407.05670](https://arxiv.org/abs/2407.05670).

These sources motivate or delimit the model; they are not citations for the new minimax theorem. The bibliography specifies the source versions and the scope of comparison. The precise statistical task is formulated here rather than attributed to an explicitly posed question in those sources.


\newpage

# Preserved preceding cumulative manuscript

The following cumulative analysis retains the assumptions, theorem labels, mathematical conclusions and proofs of the 29 November 2026 edition. The preceding finite-tolerance supplement extends those results; scope statements in the earlier sections refer to the results established there.

\newpage

# Learning strictly feasible Josephson arrays from phase-noise calibration

**Complete academic continuation draft — 29 November 2026.**

## Abstract

An estimated optimal current is not itself an implementable, truly feasible
array. We study this distinction for positive mixtures of a fixed Josephson
arm kernel, with a fixed total positive energy budget, after an independent
external common phase offset has been averaged out. The comparison is with
this source family's own optimal current, separately over all positive
measures and finite positive arrays. For a real continuous mean-zero kernel
with nonzero Fourier magnitudes $a_k$ and adjacent ratios bounded above
and away from zero, both optimal currents at reverse-to-forward ratio
$1/n$ are asymptotic to $Wn(n+1)a_nh_n$. Every fixed fraction below
one is achieved by a positive array of at most $n+2$ arms. Its generally
nonzero higher-harmonic tail is retained in the proof.

Our main new experiment restricts the unknown external noise to an exact
wrapped Gaussian with parameter $t$ in a fixed nondegenerate interval
$[t_-,t_+]\subset(0,\infty)$. For fixed relative precision, confidence
and performance fraction, minimax calibration sample complexities satisfy
$$
 N_{\rm value}^{\rm G}(n)\asymp n^4,\qquad
 N_{\rm design}^{\rm G}(n)\asymp
 n^6\left(\frac{a_n}{a_{n+1}}\right)^2e^{2t_+(2n+1)}.
$$
These are uniform worst-case rates over the parameter interval, not
pointwise formulas with an estimated parameter inserted. The upper rule
returns a finite positive array with its budget respected for every data
set. The lower bound permits every positive-measure source and randomized
selection. Its key step proves that a tiny extra heat time lowers the peak
of every successful source much faster than it raises a positive fraction
of the contact points. This separates successful design sets along the
Gaussian parameter path. It cannot be obtained by importing single-mode
nonparametric perturbations into a Gaussian family.

The Gaussian rates hold through any fixed known nonuniform detector noise
law; constants can depend on that law. One surviving fixed Fourier
coefficient estimates the common parameter. A uniform detector makes both
tasks unidentifiable. In particular fixed Gaussian detector blur changes
the parametric constants, whereas in the larger nonparametric experiment
it changes the leading sample exponent.

For the larger class $(1-\kappa)H_k\le h_k\le(1+\kappa)H_k$,
$H_k=e^{-tk^2}$, with a known symmetric detector having positive
nonincreasing coefficients $s_k$, we prove matching physical-class rates
$$
 N_{\rm value}^{\rm env}\asymp(s_nH_n)^{-2},\qquad
 N_{\rm design}^{\rm env}(n,\tau)\asymp
 \bigl[s_n\{d_nH_{n+1}+\tau n^2H_n\}\bigr]^{-2},
 \quad d_n=a_{n+1}/a_n,
$$
uniformly for $0\le n^2\tau\le\epsilon_0$, where the allowed ratio
is $1/n+\tau$ and the comparator has that same allowed ratio.
The extra harmonic supplies a feasibility margin without needing to be
estimated through the detector.

A fixed-transparency two-series-junction arm supplies an explicit physical
kernel satisfying the hypotheses. The ideal model allows continuously
weighted classical arms and exact phase tuning. It does not assert
manufacturability, switching-current behavior, a charging-energy floor,
or useful macroscopic current in the high-asymmetry limit. The complete
previous unrestricted-source results and their proofs are retained after
the new modules. The general moment, Fourier, heat-flow and statistical
testing tools are classical; the new claims concern the exact coupled
physical-design task and the difference between its noise priors.

## Two different calibration experiments

Both tasks observe iid noisy readings of external offsets and optimize the
same positive-energy family used for the returned design. A successful
design must obey its true whole-circle constraint and attain a fixed
fraction of the true optimum. Estimating that scalar optimum is a separate
task. A sample guarantee never certifies the model's structural prior.

| Feature | Exact Gaussian family | Gaussian spectral envelope |
| --- | --- | --- |
| Unknown object | One parameter $t\in[t_-,t_+]$ | A symmetric probability law with all-frequency bounds |
| Prior center | A fixed interval with $t_->0$ | Known $t>0$, known $0<\kappa<1$ |
| Detector for the upper theorem | Any fixed known nonuniform law | Known symmetric law, $s_1\ge s_2\ge\cdots>0$ |
| Value sample rate | $n^4$ | $(s_nH_n)^{-2}$ |
| Strict design sample rate | $n^6d_n^{-2}e^{2t_+(2n+1)}$ | $s_n^{-2}d_n^{-2}H_{n+1}^{-2}$ |
| Proven relaxed-constraint crossover | No parametric crossover asserted | $\tau=d_ne^{-t(2n+1)}/n^2$ |
| Identifiability boundary | All detector harmonics zero | A missing target harmonic obstructs the indicated uniform task |

All rate comparisons fix accuracy, confidence, performance fraction,
kernel and noise specifications before sending $n$ to infinity.
The notation $\asymp$ allows positive constants independent of $n,W$.
For a fixed nonsingular Josephson kernel $d_n\to\rho\in(0,1)$, the
Gaussian design rate is equivalently $n^6e^{4t_+n}$. This simplification
does not remove the kernel- and interval-dependent constants.

## Structure and notation

Part A proves the positive-energy comparator, construction and physical
kernel formulas. Part B proves the nonparametric statistical theorem.
Part C proves the exact-Gaussian theorem, including its new all-design
converse. Part D supplies the positive atomic moment realization and a
support-size obstruction. The retained baseline follows in full: its
quantitative Fejér factorization lemma is used by the new parts, while its
unrestricted $L^2$ and independent $H^1$ conclusions remain separate
statements with their original assumptions. Equation labels are local to
each part.

In the new parts, $W$ is positive arm energy, $j_k=\widehat J(k)$,
$a_k=|j_k|$, $h_k$ is operating-noise attenuation, $s_k$ is a
detector coefficient in the nonparametric experiment, and
$d_n=a_{n+1}/a_n$. Local proof variables are scoped to their subsection.
The physical module's microscopic $s_k$ is renamed $a_k$ in this
assembly; its optional vanishing spare-moment weight is renamed
$\omega_n$. The Gaussian testing-pair separation is $\Delta t_n$,
not a detector coefficient. These changes are purely notational.

## Relation to the previous manuscript and to published work

The previous complete manuscript established current limits and
nonparametric calibration over unrestricted $L^2$ sources. It explicitly
excluded an exact unknown-strength Gaussian family from its lower bounds
and did not establish a statistical guarantee relative to a positive
energy source class's own optimum. The present continuation addresses
those two precise gaps. It retains the previous exact claims and proofs;
it does not relabel the previous unrestricted comparator as physical.

Positive phase-shifted Josephson arms and Fourier synthesis already appear
in Bozkurt et al. [R1]. Higher-harmonic supercurrent interferometers and
array rectification are developed in Souto et al. [R2]. Strict feasibility
creating additional sample cost is established, for a different model,
in the constrained-MDP analysis of Vaswani et al. [R3]. Empirical Fourier
calibration and two-point inverse-problem lower bounds are established
tools [R4]. Positive Toeplitz moment representation is classical [R5].
None of those general tools is claimed as new here.

The technical distinction from [R3] is a derived whole-phase geometric
margin for a concrete continuous physical source family. In the Gaussian
case, a scalar parameter is ordinarily estimable at a parametric rate,
yet strict near-optimal synthesis forces accuracy on the scale
$d_ne^{-t_+(2n+1)}/n^3$. The proof bounds every possible successful
positive measure and constructs a finite physical member of the same
comparison class. This is not a generalization of all constrained MDPs.
The precise statistical question is formulated here rather than attributed to an explicitly posed question in the cited physical papers.

Gaussian harmonic-square attenuation also occurs in internal fluctuation
models [R6], but those self-consistent dynamics are not the independent
external iid experiment assumed here. Phase-diffusion parameter estimation
has an established metrology literature [R7]; only the accessible
abstract-level comparison is used here. Dynamic switching, retrapping and
voltage observables in [R8] remain outside this static-average model.

Known-noise positive-source resource frontiers and finite-support realization are supporting inputs to the unknown-jitter calibration law. The statistical contribution includes a separate converse for the one-parameter Gaussian family; the supporting inputs are not claimed as independent innovations.

## References for the new parts

**[R1]** A. M. Bozkurt, J. Brookman, V. Fatemi and A. R. Akhmerov,
“Double-Fourier engineering of Josephson energy-phase relationships applied
to diodes,” *SciPost Physics* **15**, 204 (2023).
DOI: [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204).
The final published institutional copy was read for the arm model and
Fourier synthesis, Sections 2–4.

**[R2]** R. Seoane Souto, M. Leijnse and C. Schrade, “Josephson Diode Effect
in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702
(2022). DOI: [10.1103/PhysRevLett.129.267702](https://doi.org/10.1103/PhysRevLett.129.267702).
Official publication metadata and the author manuscript were checked;
the final publisher text was not independently inspected.

**[R3]** S. Vaswani, L. F. Yang and C. Szepesvári, “Near-Optimal Sample
Complexity Bounds for Constrained MDPs,” *Advances in Neural Information
Processing Systems* **35**, 3110–3122 (2022), main conference track.
DOI: [10.52202/068431-0225](https://doi.org/10.52202/068431-0225).
The official paper's observation model, strict/relaxed tasks, Theorems 3
and 8 and lower-bound mechanism were inspected; its entire supplement
was not audited.

**[R4]** J. Johannes and M. Schwarz, “Adaptive circular deconvolution by
model selection under unknown error distribution,” *Bernoulli* **19**(5A),
1576–1611 (2013). DOI: [10.3150/12-BEJ422](https://doi.org/10.3150/12-BEJ422).
The author-hosted journal reprint was read for its observation model,
Theorems 2.3 and 2.5 and lower-bound perturbations.

**[R5]** Z. Yang and L. Xie, “Frequency-selective Vandermonde decomposition
of Toeplitz matrices with applications,” *Signal Processing* **142**,
157–167 (2018). DOI: [10.1016/j.sigpro.2017.07.024](https://doi.org/10.1016/j.sigpro.2017.07.024).
The accepted-paper author manuscript's Theorem 1, including its full-rank
case, was read. The underlying unconstrained positive moment theorem is
classical; the paper's frequency-selective extension is distinct.

**[R6]** F. Yang, C. Y. Dong, J. A. Robinson and L. Q. Chen,
“Superconducting decoherence and thermal quenching of the Josephson diode
effect in low-dimensional Josephson systems,” *Physical Review B*,
accepted 17 November 2026 according to the official record.
DOI: [10.1103/sm15-rsjt](https://doi.org/10.1103/sm15-rsjt).
The accessible author manuscript, arXiv:2602.16242v3, was read at its main
model and supplementary attenuation equations S28–S34. Final published
text equality is not asserted.

**[R7]** M. D. Vidrighin et al., “Joint estimation of phase and phase
diffusion for quantum metrology,” *Nature Communications* **5**, 3532
(2014). DOI: [10.1038/ncomms4532](https://doi.org/10.1038/ncomms4532).
Only accessible official indexed abstract/experiment information and
institutional metadata were used; no full-proof comparison is claimed.

**[R8]** G. S. Seleznev and Ya. V. Fominov, “Influence of capacitance and
thermal fluctuations on the Josephson diode effect in asymmetric
higher-harmonic SQUIDs,” *Physical Review B* **110**, 104508 (2024).
DOI: [10.1103/PhysRevB.110.104508](https://doi.org/10.1103/PhysRevB.110.104508).
The official abstract and metadata were checked only. No theorem-level
comparison with inaccessible full text is asserted.


# Part A. The positive-energy comparator and physical kernel

This part supplies the *same physical-class comparator and finite positive-arm construction* needed by the unknown-jitter statistical theorem. The positive phase-mixture model is an established modeling input and is not claimed as new.

## 1. Model and coefficient hypotheses

Let the circle have normalized Haar measure. Fix a real, continuous, mean-zero
kernel $J$, with complex Fourier coefficients $j_k$. Put $a_k=|j_k|$, and
assume $a_k>0$ for every $k\ge1$. Suppose there are finite constants

$$
0<\ell\le a_{k+1}/a_k\le u<\infty\quad(k\ge1).                 \tag{P1}
$$

An eventual bound is enough: the finitely many earlier positive ratios can be
incorporated into $\ell,u$. Let $W>0$ be a total positive resource budget.
For every positive finite measure $\nu$ of mass $W$, define

$$
g_\nu(\theta)=\int J(\theta-\psi)\,d\nu(\psi),\qquad
\widehat g_\nu(k)=j_k\widehat\nu(k).
$$

Its externally averaged output under a symmetric phase law with coefficients

$$
\alpha e^{-tk^2}\le h_k\le\beta e^{-tk^2},\quad
t>0,\quad0<\alpha\le1\le\beta<\infty                       \tag{P2}
$$

is $f_{h,\nu}=T_hg_\nu$. The law itself must of course be a probability law;
(P2) is only an additional known prior. Put $b_k=a_kh_k>0$. Absolute Fourier
convergence follows, and all extrema below exist. Write $M=\max f$,
$m=-\min f$, and require $M>0$. Let

$$
A_h^{\rm all}(r;W)=\sup\{M:m\le rM,\ \nu\ge0,\ \nu(\mathbb T)=W\},
$$

and let $A_h^{\rm fin}$ be the same supremum restricted to finite atomic
measures. Supremum over an empty feasible set is not needed below: the
construction proves nonemptiness at the displayed endpoints for all large
$n$. The total mass is a resource bound, not the number of atoms.

All claims below are uniform over (P2), with $J,t,\alpha,\beta,W$ fixed. They
do not assume independently selectable Fourier coefficients for $g$; all
construction moments are verified to arise from one positive measure.

## 2. Elementary coefficient estimates

Let $C=\beta/\alpha$, $q=n+1$, and

$$
R_n(h)=\sum_{k=1}^{n-1}(q-k)b_n/b_k,\qquad
T_m(h)=\sum_{k>m}b_k/b_m.
$$

Whenever $x_n=u e^{-tn}<1$ and $y_m=u e^{-t(2m+1)}<1$,

$$
R_n(h)\le \overline R_n
 :=C\frac{x_n(2-x_n)}{(1-x_n)^2},\qquad
T_m(h)\le\overline T_m:=C\frac{y_m}{1-y_m}.                  \tag{P3}
$$

Indeed, with $j=n-k\in\{1,\ldots,n-1\}$,

$$
(q-k)b_n/b_k\le C(j+1)u^j e^{-t(2nj-j^2)}
 \le C(j+1)x_n^j.
$$

Summing the geometric derivative gives the first claim. For $k=m+j$,

$$
b_{m+j}/b_m\le C u^j e^{-t(2mj+j^2)}\le C y_m^j,
$$

giving the second. In particular both bounds tend to zero. For any admissible
measure, $ |\widehat\nu(k)|\le W$; therefore

$$
\|f_{h,\nu}-P_mf_{h,\nu}\|_\infty
 \le D_m(h):=2Wb_mT_m(h)\le2Wb_m\overline T_m.              \tag{P4}
$$

The real output has both positive and negative frequencies, accounting for the
factor 2. These are deterministic uniform bounds, not numerical diagnostics.

## 3. Exact positive moments and a strict feasibility margin

Fix constants $c,d>0$ with $c+d<1$. Prescribe normalized moments through
degree $q=n+1$ by

$$
z_0=1,\qquad
z_k=c(q-k)\frac{b_n}{j_kh_k}\ (1\le k\le n),\qquad
z_q=d\frac{a_q}{j_q},\qquad z_{-k}=\overline z_k.             \tag{P5}
$$

Thus $|z_n|=c$, $|z_q|=d$, and
$\sum_{k< n}|z_k|=cR_n(h)$. These generally complex moments encode the
intrinsic phase of every microscopic harmonic; no evenness of $J$ is assumed.

**Lemma P.1 (strict positive-moment feasibility).** If $n\ge2$ and

$$
c+d+2cR_n(h)<1,                                           \tag{P6}
$$

the Hermitian Toeplitz matrix $T=(z_{j-i})_{i,j=0}^{q}$ is positive definite.
Consequently a positive measure of mass $W$, with at most $q+1=n+2$ atoms,
has the moments $\widehat\nu(k)=Wz_k$, $0\le k\le q$.

*Proof.* The $k=n$ diagonals have exactly the two off-diagonal pairs
$(0,n)$ and $(1,q)$; for $n\ge2$ they are disjoint. Their Hermitian
matrix has operator norm $c$, regardless of the phase of $z_n$. The
$k=q$ diagonals form one off-diagonal pair, of norm $d$. The two
$k$-th diagonals for each $k< n$ are a scalar truncated shift and its
adjoint, with total norm at most $2|z_k|$. Thus

$$
\lambda_{\min}(T)\ge1-c-d-2\sum_{k\lt  n}|z_k|>0.
$$

The last conclusion is the classical finite trigonometric moment theorem;
the companion research module proves an explicit positive atomic realization
with $q+1$ atoms and a measurable rule. It is used as a classical tool, not
claimed as an original theorem. $\square$

Let any such realizing measure be selected. Put $A=cWq b_n$ and
$B_q=2dWb_q$. Its degree-$q$ output truncation is exactly

$$
p(\theta)=A(F_n(\theta)-1)+B_q\cos(q\theta),               \tag{P7}
$$

where $F_n=\frac1q|\sum_{j=0}^{n}e^{ij\theta}|^2$ is the Fejér kernel.
All its cosine coefficients are nonnegative, so $M_p=An+B_q$. The classical
kernel identity yields

$$
F_n(\theta)=\frac{\sin^2(q\theta/2)}{q\sin^2(\theta/2)}
 \ge\frac{1-\cos(q\theta)}{2q}.
$$

If

$$
B_q\le A/(2q),\quad\text{equivalently}\quad
b_q/b_n\le c/(4d),                                      \tag{P8}
$$

then, for every angle,

$$
p(\theta)+M_p/n\ge B_q(1+1/n).                           \tag{P9}
$$

This follows by writing the left side as
$AF_n+B_q\cos(q\theta)+B_q/n$ and bounding
$AF_n\ge B_q(1-\cos(q\theta))$. The unknown higher moments of the atomic
measure cause a tail bounded by $D_q$. Since maxima are Lipschitz for the
uniform norm,

$$
f(\theta)+M_f/n\ge(1+1/n)(B_q-D_q).                       \tag{P10}
$$

In particular, if

$$
2T_q(h)\le d,                                           \tag{P11}
$$

then $D_q\le dWb_q=B_q/2$, so the full, *untruncated* output is strictly
feasible. It has

$$
M_f\ge An+B_q-D_q\ge cWnq b_n.                           \tag{P12}
$$

By (P3), (P6), (P8) and (P11) hold simultaneously for all sufficiently large
$n$, uniformly over the noise class. In (P8), one may use the known upper
bound $b_q/b_n\le C u e^{-t(2n+1)}$. This proves constructive positive
finite-arm lower bounds; no assumption of a bandlimited microscopic CPR or
zero alias tail was made.

## 4. Sharp current comparator for this physical class

Define $C_n(h)=Wn(n+1)a_nh_n=Wnq b_n$.

**Theorem P.2 (same-class endpoint comparator).** Under (P1)–(P2),

$$
\frac{A_h^{\rm fin}(1/n;W)}{C_n(h)}\longrightarrow1,\qquad
\frac{A_h^{\rm all}(1/n;W)}{C_n(h)}\longrightarrow1,         \tag{P13}
$$

uniformly over the noise class. Every fixed fraction $c_0<1$ is attained,
for all sufficiently large $n$, by an actual measure with at most $n+2$
positive arms, and the full output satisfies a strict all-phase margin.
This is not a claim that the finite-$n$ global optimum is attained by
$n+2$ arms, or that it equals $C_n(h)$ exactly.

*Upper proof.* If $M< C_n/2$, the desired eventual upper bound is trivial.
Otherwise truncate $f$ through degree $n$, let $D=D_n$, translate a
maximizer to zero, and put

$$
P=P_nf+M/n+D\ge0.
$$

The mean of $P$ is $a=M/n+D$, and
$P(0)\ge M(1+1/n)$. By scalar Fejér–Riesz factorization,

$$
P(\theta)=a\left|\sum_{j=0}^n v_j e^{ij\theta}\right|^2,\qquad
\sum|v_j|^2=1.
$$

With $u_0=(1,\ldots,1)/\sqrt q$, choose a common phase of $v$ so the
inner product is nonnegative. Then

$$
|\langle v,u_0\rangle|^2\ge\frac{1+1/n}{q(1/n+D/M)}
 =\frac1{1+nD/M}.
$$

It follows that $\|v-u_0\|_2\le\sqrt{2nD/M}$. More sharply,
$\|v-u_0\|_2^2\le nD/M$, because
$2[1-(1+x)^{-1/2}]\le x$ for $x\ge0$. Using this sharper
estimate to expand the endpoint product gives

$$
|qv_n\overline v_0-1|\le2\sqrt X+X,\qquad
X=nqD/M\le2D/(Wb_n)\le4\overline T_n.                    \tag{P14}
$$

Let $\eta_n=4\sqrt{\overline T_n}+4\overline T_n\to0$.
The $n$-th Fourier coefficient therefore obeys

$$
|\widehat f(n)|=a|v_n\overline v_0|
 \ge\frac{M}{nq}(1-\eta_n).
$$

But positivity of the source mixture implies
$|\widehat f(n)|=|j_nh_n\widehat\nu(n)|\le Wb_n$. For
$\eta_n<1$,

$$
A_h^{\rm all}(1/n;W)\le C_n(h)/(1-\eta_n).                \tag{P15}
$$

The finite mixture class is a subclass, so this also bounds its supremum.

*Lower proof.* Fix any $c<1$, choose $d>0$ with $c+d<1$, and apply
Lemma P.1 and (P12). Uniformly for sufficiently large $n$,
$A_h^{\rm fin}\ge cC_n$. First take $n\to\infty$, then $c\uparrow1$.
Together with (P15), this proves (P13). $\square$

An explicit vanishing lower error is also available. Let
$\epsilon_n=8(\overline R_n+\overline T_q)$,
$c_n=1-\epsilon_n$, $\omega_n=\epsilon_n/2$. Whenever
$0<\epsilon_n<1$ and (P8) holds with these choices, (P6) and (P11) hold
strictly and the construction proves

$$
(1-\epsilon_n)C_n(h)\le A_h^{\rm fin}\le A_h^{\rm all}
 \le C_n(h)/(1-\eta_n).                                  \tag{P16}
$$

For statistical design, fixed $c,d$ are preferable: their nonvanishing
slack is exactly the resource that protects true feasibility under noisy
calibration. The vanishing-$\omega_n$ choice is used only for the deterministic
prefactor.

## 5. The same construction from estimated multipliers

Let arbitrary estimates $\widetilde h_k\in[\alpha H_k,\beta H_k]$
be given through $n$. Define the moments in (P5) using
$\widetilde b_k=a_k\widetilde h_k$, including
$z_n=c a_n/j_n$ and $z_q=d a_q/j_q$. The moment matrix is positive
definite for every possible data set once (P6) is verified using
$\overline R_n$. The returned measure therefore always has positive
weights and exactly the declared resource $W$, independent of whether the
estimates are accurate.

No estimate of $h_q$ is used. In the proof, define the degree-$q$
comparison polynomial by using the estimated coefficients through $n$
and the true coefficient $h_q$ for its spare harmonic. Its amplitude is
$B_q=2dWa_qh_q$, uniformly bounded below by $2dW\alpha a_qH_q$.
Write this polynomial as $p_0$. The true output differs from it by at most

$$
E\le2W\sum_{k=1}^{n}|j_k z_k|\,|h_k-\widetilde h_k|
      +2W\beta\sum_{k>q}a_kH_k.                           \tag{P17}
$$

For the tolerated ratio $r_n=1/n+\tau$,

$$
p_0+r_nM_{p_0}
 \ge 2dW a_q h_q
       +\tau cWnq a_n\widetilde h_n.                      \tag{P18}
$$

Consequently an error smaller than a fixed fraction of
$W[a_qH_q+\tau n^2a_nH_n]$ retains a true all-phase feasibility margin.
The lower-frequency coefficient weights in (P17), after division by
$Wa_n$, are uniformly summable:

$$
\sum_{k=1}^{n}\frac{|j_kz_k|}{a_n}
 =c\sum_{k=1}^n(q-k)\frac{\widetilde h_n}{\widetilde h_k}
 \le cC\left[1+\frac{v_n(2-v_n)}{(1-v_n)^2}\right],\quad
v_n=e^{-tn}<1.                                           \tag{P19}
$$

The extra frequency has no estimation error. Thus a weighted first-moment
or concentration argument can control all coefficient errors without an
$n$-dependent union bound. In particular a blurred detector need not resolve
the $(n+1)$st coefficient: the known physical-noise prior already supplies
its strictly positive margin.
Equations (P17)–(P19) are deterministic inputs to the statistical theorem; they do not themselves establish its minimax converse.

## 6. Fixed-transparency short-junction kernel and energy normalization

Fix transparency $0<\sigma<1$, put

$$
F_\sigma(\theta)=\sqrt{1-\sigma\sin^2(\theta/2)},\qquad
J_\sigma(\theta)=-F_\sigma'(\theta)
 =\frac{\sigma\sin\theta}{4\sqrt{1-\sigma\sin^2(\theta/2)}}. \tag{P20}
$$

If an arm has ground-state energy $-E F_\sigma$, its current is
$(2e/\hbar)EJ_\sigma$. Thus a positive mixture with mass $W$ has total
energy weight $W$, and the physical current is $2e/\hbar$ times the
reduced current used above. This ideal additive, phase-shifted model is not
an assertion about integer channel counts, thermal switching, self-consistent
inductance, dynamical stability, or independently programmable microscopic
harmonics. Bozkurt, Brookman, Fatemi and Akhmerov, *Double-Fourier engineering
of Josephson energy-phase relationships applied to diodes*, SciPost Phys. 15,
204 (2023), DOI [10.21468/SciPostPhys.15.5.204](https://doi.org/10.21468/SciPostPhys.15.5.204),
Section 2, equations (2)–(5), gives this energy/current normalization and
positive parallel-arm model. The final published PDF at
[the TU Delft repository](https://pure.tudelft.nl/ws/portalfiles/portal/169408159/SciPostPhys_15_5_204.pdf)
was read directly. That model takes the classical limit of Josephson energy
large relative to charging energy. Here no minimum arm energy or fixed
nonzero charging-energy scale is imposed. Consequently the limit of growing
arm count at fixed total $W$ is an ideal-model asymptotic, not a uniform
claim that a fixed fabrication platform remains in its classical regime.

Set $s=\sqrt{1-\sigma}$, $a=(1+s)/2$ and
$\rho=(1-s)/(1+s)\in(0,1)$. Then

$$
F_\sigma(\theta)
 =a(1+\rho e^{i\theta})^{1/2}(1+\rho e^{-i\theta})^{1/2}.
$$

For $m\ge1$, let

$$
C_m=\left|\binom{1/2}{m}\right|
 =\frac{\binom{2m}{m}}{4^m(2m-1)},\qquad
C_{m+1}/C_m=\frac{m-1/2}{m+1}<1.
$$

The absolutely convergent binomial product gives, for $n\ge1$,

$$
\widehat F_\sigma(n)
 =a(-1)^{n-1}\rho^n C_n B_n,\qquad
B_n=1-\sum_{\ell\ge1}\frac{C_{n+\ell}}{C_n}C_\ell\rho^{2\ell}.
                                                               \tag{P21}
$$

Every ratio in the sum is strictly below one. Since
$\sum_{\ell\ge1}C_\ell x^\ell=1-\sqrt{1-x}$,

$$
\sqrt{1-\rho^2}< B_n<1.                                   \tag{P22}
$$

In particular no harmonic vanishes, and

$$
j_n=-in\widehat F_\sigma(n),\qquad
a_n=a n C_n\rho^nB_n>0.                                  \tag{P23}
$$

For each fixed $\ell$, $C_{n+\ell}/C_n\to1$. The summable majorant
$C_\ell\rho^{2\ell}$ permits dominated convergence, proving
$B_n\to\sqrt{1-\rho^2}$. Stirling's formula for the central binomial
coefficient then yields

$$
a_n\sim\frac{a\sqrt{1-\rho^2}}{2\sqrt\pi}
           n^{-1/2}\rho^n
     =\frac{(1-\sigma)^{1/4}}{2\sqrt\pi}
           n^{-1/2}\rho^n.                                \tag{P24}
$$

Moreover

$$
\frac{a_{n+1}}{a_n}
 =\rho\left(1-\frac1{2n}\right)\frac{B_{n+1}}{B_n}
 \longrightarrow\rho,                                   \tag{P25}
$$

and the finite global bounds

$$
\frac{\rho\sqrt{1-\rho^2}}2
 \le\frac{a_{n+1}}{a_n}
 \le\frac{\rho}{\sqrt{1-\rho^2}}
$$

verify (P1). Consequently the exactly Gaussian known-jitter comparator has

$$
A_H^{\rm fin}(1/n;W)\sim A_H^{\rm all}(1/n;W)
 \sim\frac{W(1-\sigma)^{1/4}}{2\sqrt\pi}
      n^{3/2}\rho^n e^{-tn^2}.                            \tag{P26}
$$

Multiplying by $2e/\hbar$ converts this to physical current. Transparency
is fixed before $n\to\infty$; no uniform joint ballistic limit is claimed.
The endpoint $\sigma=1$ is excluded from this continuous-kernel theorem.
The Fourier asymptotic and (P26) are supporting deterministic facts for the statistical design result.

## 7. Boundaries and exact dependencies

1. A positive trigonometric density of degree $n$ alone only allows its top
   Fourier moment up to $1/2$. Using it as the whole construction would fail
   to establish arbitrary $c_0<1$ performance relative to the physical
   optimum. The finite positive moment extension above removes this loss.
2. An atomic mixture is not bandlimited. The tail in (P10) is indispensable;
   simply equating its response with (P7) would be false.
3. Unknown jitter changes the output kernel, while $J$ and its microscopic
   parameter are known and fixed. Simultaneous unknown transparency is not
   covered by these results.
4. The output is the static CPR after an independent external phase average.
   It is not a stochastic switching current or useful power.
5. The supporting moment theorem, Fejér factorization and kernel identities
   are classical. The finite-arm construction is used to close the particular
   same-comparator gap, not to claim a new general moment-representation
   theory.
6. All statements are analytical. Numeric or exact finite certificates only
   check stated formulas and selected parameter instances.


# Part B. Nonparametric calibration with detector error

This part treats nonparametric calibration with detector error in the mathematical source model. It does not assert implementation in a physical device.

## S0. Shared definitions and the exact task

Use normalized Haar measure on the circle. Fix a real mean-zero continuous
kernel $J$, write $j_k=\widehat J(k)$ and $a_k=|j_k|>0$ for $k\ge1$.
Assume that the positive successive ratios $a_{k+1}/a_k$ are bounded above
and away from zero for all sufficiently large $k$. All finitely many lower
coefficients are nonzero. A change in finitely many bounds gives constants
$0< l\le u<\infty$ such that the ratio bounds hold for every positive $k$.
The physical application below fixes one nonsingular Josephson arm kernel;
it does not vary this kernel with the target index.

Fix total energy weight $W>0$. A design is a nonnegative measure $\mu$ of
mass $W$, with source $g_\mu=J*\mu$. A finite atomic design corresponds to
finitely many positive arms. Our constructed designs have at most $n+2$
atoms, while the lower bound permits every positive measure and all
independent randomized design rules. The complex moments satisfy
$|\widehat\mu(k)|\le W$, hence
$|\widehat g_\mu(k)|\le W a_k$.

Fix $t>0$ and $0<\kappa<1$, put $H_k=e^{-tk^2}$,
$a=1-\kappa$, $b=1+\kappa$. The unknown symmetric external offset law
$P$ belongs to
$$
 \mathcal P=\{P:aH_k\le h_k(P)=\mathbb E_P\cos(kX)\le bH_k,\ k\ge1\}.
 \tag{S.1}
$$
The all-frequency restriction is prior information. It is not inferred from
a sample, a variance estimate, or a finite set of Fourier moments.

The averaged output has coefficients
$\widehat f(k)=h_kj_k\widehat\mu(k)$. Its Fourier series is smooth, with
absolutely and uniformly convergent differentiated series. Let $M=\max f$
and $m=-\min f$. Define $A_h^{\rm all}(r;W)$ by optimizing $M>0$ over
all such measures satisfying $m\le rM$, and $A_h^{\rm fin}(r;W)$ over
finite atomic measures. These are the source class's own optima.

Calibration data may be blurred:
$$
 Y_i=X_i+Z_i\pmod {2\pi},\qquad i=1,\ldots,N.                 \tag{S.2}
$$
The $X_i$ are iid $P$, the $Z_i$ are iid with known symmetric law $Q$,
and the two sequences are independent. Write
$$
 1\ge s_1\ge s_2\ge\cdots>0,\qquad s_k=\mathbb E_Q\cos(kZ).
 \tag{S.3}
$$
Direct observations are included by $Q=\delta_0$, $s_k=1$. A wrapped
Gaussian detector with prewrapping variance $2v$, $v\ge0$, has
$s_k=e^{-vk^2}$. No assertion is made that every monotone positive
sequence is a probability-law spectrum; $Q$ is an actual known law.

For $q=n+1$, tolerated ratio $r_n=1/n+\tau$, and
$$
 d_n=\frac{a_q}{a_n},\qquad
 R_n(\tau)=d_nH_q+\tau n^2H_n,                               \tag{S.4}
$$
a design succeeds if
$$
 M>0,\quad m\le r_nM,\quad M\ge c_0 A_h^{\rm all}(r_n;W),
 \qquad 0< c_0<1.                                          \tag{S.5}
$$
The upper theorem returns finite designs even for the larger comparator.
The lower theorem will also hold with $A_h^{\rm fin}$ in (S.5).
Every returned design must satisfy the energy budget for every data set,
not merely on its success event.

## S1. Deterministic inputs and their precise uses

The deterministic module proves, uniformly for $h$ in (S.1),
$$
 A_h^{\rm fin}(1/n;W)\sim A_h^{\rm all}(1/n;W)
       \sim C_n(h),\qquad C_n(h)=Wnq a_nh_n.                \tag{S.6}
$$
Here and below the assertion about the two optima means that each divided
by $C_n(h)$ tends to one. It does not assert their equality at finite
$n$. In particular, for all sufficiently large $n$,
$$
 A_H^{\rm fin}(r_n;W)\ge \tfrac12 Wnq a_nH_n
 \quad\text{for every }\tau\ge0.                           \tag{S.7}
$$

We record the relaxed upper bound directly, because it is essential that
the near-optimality comparator has the same tolerated ratio. The tail
after degree $n$ obeys
$$
 \|f-p_n\|_\infty\le
 \Delta_n:=2bW\sum_{k>n}a_kH_k\le CWa_qH_q.                 \tag{S.8}
$$
Constants in this module depend only on the fixed kernel, $t,\kappa$,
performance, precision, and confidence, unless explicitly stated otherwise.
The elementary ratio estimates in the deterministic module also give
$$
 \frac{q^2\Delta_n}{Wnq a_nH_n}\longrightarrow0,\qquad
 \frac{\sum_{k>q}a_kH_k}{a_qH_q}\longrightarrow0.            \tag{S.9}
$$

For any feasible output with peak $M$, translate a maximizing phase to
zero and factor $p_n+r_nM+\Delta_n$ as a nonnegative trigonometric
polynomial of degree at most $n$. Put
$$
 \zeta=\frac{n\tau+q\Delta_n/M}{1+r_n},\quad x=q\zeta,
 \quad \beta=2\sqrt{x}+x.
$$
The elementary quantitative Fejer factorization estimate, proved in the
retained baseline, gives the phase-sensitive formula
$$
 j_n\widehat\mu(n)e^{in\theta_0}
   =\frac{r_nM+\Delta_n}{qh_n}w,\qquad |w-1|\le\beta.         \tag{S.10}
$$
This estimate concerns the output polynomial alone and does not assume an
$L^2$ source ball.

For every $0<\eta<1$, first choose $\epsilon_0>0$ small and then $n_0$
large. If $n\ge n_0$, $0\le n^2\tau\le\epsilon_0$, and
$M\ge C_n(h)/2$, equations (S.8)--(S.9) give $\beta\le\eta$.
Using $|j_n\widehat\mu(n)|\le Wa_n$ in (S.10) yields
$$
 M\le\frac{Wq a_nh_n}{r_n(1-\eta)}
     \le\frac{C_n(h)}{1-\eta}.
$$
Outputs below $C_n(h)/2$ satisfy this last bound as well. Therefore
$$
 A_h^{\rm all}(1/n+\tau;W)\le\frac{C_n(h)}{1-\eta}
 \quad(0\le n^2\tau\le\epsilon_0,\ n\ge n_0).              \tag{S.11}
$$
The order of choices matters: $\epsilon_0$ depends on the required
closeness. This is not an asymptotic prefactor uniformly over an arbitrary
fixed, large tolerance interval.

## S2. Valuation with the physical comparator

Fix $0<\varepsilon\le\min(\kappa/8,1/32)$ and
$0<\delta<1/4$. Let $N_{\rm val}^{\rm all}(n)$ be the least sample
size permitting relative error at most $\varepsilon$, probability at
least $1-\delta$, uniformly over $P\in\mathcal P$, for estimating
$A_h^{\rm all}(1/n;W)$. Define $N_{\rm val}^{\rm fin}$ analogously.

**Theorem S.1.** For all sufficiently large $n$, each of these two
sample complexities satisfies
$$
 N_{\rm val}(n)\asymp (s_nH_n)^{-2}.                        \tag{S.12}
$$
The implicit constants are independent of $n,W$, and the estimate
applies to a fixed known detector $Q$ satisfying (S.3).

**Upper proof.** Estimate $h_n$ by
$$
 \widehat h_n=\frac1{Ns_n}\sum_{i=1}^N\cos(nY_i)
$$
and clip this value to $[aH_n,bH_n]$, obtaining $\widetilde h_n$.
Clipping cannot increase its distance to $h_n$. The variance of the
unclipped estimator is at most $1/(Ns_n^2)$. Chebyshev's inequality,
or the bounded-variable exponential inequality, therefore gives
relative coefficient accuracy $\varepsilon/4$ with error at most
$\delta$ for $N\ge C_{\kappa,\varepsilon,\delta}(s_nH_n)^{-2}$.
Uniform (S.6) makes
$Wnq a_n\widetilde h_n$ a relative-$\varepsilon$ estimate of either
optimum after increasing the common $n_0$. This uses the physical
prefactor, not an $L^2$ optimum as surrogate. $\square$

**Lower proof.** Let $w_t$ be the wrapped Gaussian density relative to
normalized Haar measure and let $m_t=\min w_t>0$. Put
$e=4\varepsilon$ and
$$
 p_\pm(\theta)=w_t(\theta)\pm2eH_n\cos(n\theta).
$$
For sufficiently large $n$, both densities are positive and lie in
(S.1). All their Fourier coefficients other than $n$ agree exactly.
Under either of the optima in (S.6), their relative-$\varepsilon$
estimation intervals are disjoint for all sufficiently large $n$.

The observed densities are
$$
 p_\pm*Q=w_t*Q\pm2eH_ns_n\cos(n\theta).
$$
Since $w_t*Q\ge m_t$, their chi-square divergence is at most
$C_t e^2H_n^2s_n^2$. For $N$ independent observations, the identity
$1+\chi^2(P^N,R^N)=(1+\chi^2(P,R))^N$ and Cauchy--Schwarz imply
total variation at most $1/4$ when
$N\le c_{t,\varepsilon}(s_nH_n)^{-2}$.
An estimator successful in the two disjoint intervals would define a
test with each error at most $\delta<1/4$, contradicting the testing
bound. Independent randomization cannot increase total variation.
$\square$

## S3. A converse for every positive-energy design

We prove the deterministic separation before using statistical testing.
Let the first law be the wrapped Gaussian $H$ and the second law
$$
 p_-=w_t-2\Delta h\cos(n\theta),\qquad h_n^-=H_n-\Delta h.   \tag{S.13}
$$
Only one Fourier coefficient changes.

Suppose a measure $\mu$ is successful for the first law with the finite
comparator (the smaller one). By (S.7),
$$
 M_+\ge\tfrac12 c_0Wnq a_nH_n.
$$
For a sufficiently small $\epsilon_0$ and sufficiently large $n_0$,
(S.10) gives, at a maximizing phase $\theta_0$,
$$
 z=j_n\widehat\mu(n)e^{in\theta_0}=sw,\quad
 s=\frac{r_nM_++\Delta_n}{qH_n}\ge\tfrac12 c_0Wa_n,\quad
 |w-1|\le\tfrac14,\quad |z|\le Wa_n.                        \tag{S.14}
$$
The relaxed bound also gives $M_+\le 2Wnq a_nH_n$.

At the $n$ nonmaximizing grid points
$\theta_j=\theta_0+2\pi j/q$, $j=1,\ldots,n$, write
$$
 u_j=f_+(\theta_j)+r_nM_+\ge0,\qquad
 b_j=2\operatorname{Re}(ze^{-2\pi ij/q}).
$$
Uniform Fourier convergence and the root-of-unity sum imply
$$
 \sum_{j=1}^{n}u_j
  =q\sum_{\ell\ne0}H_{|\ell|q}j_{\ell q}
       \widehat\mu(\ell q)e^{i\ell q\theta_0}
       +n\tau M_+
  \le 2qW\sum_{\ell\ge1}a_{\ell q}H_{\ell q}+n\tau M_+.
                                                               \tag{S.15}
$$
This is at most $CqWa_qH_q+n\tau M_+$.
The maximizing grid point is deliberately absent.

For $q\ge12$, the set
$I=\{1,\ldots,\lfloor q/6\rfloor\}$ has at least $q/12$
elements. On this set, (S.14) and $\cos(2\pi j/q)\ge1/2$
give $b_j\ge s/2\ge c_0Wa_n/4$.
If the same source were feasible for $h^-$, its new maximum would obey
$$
 M_-\le M_++2\Delta h|z|.
$$
Feasibility at each $\theta_j$ would then require
$$
 u_j\ge\Delta h(b_j-2r_n|z|).
$$
For sufficiently large $n$, the parenthesis on $I$ is at least
$c_0Wa_n/8$. Sum over $I$ and use (S.15) and the displayed upper
bound on $M_+$. There is a constant $C_*=C_*(J,t,c_0)>0$
such that
$$
 \Delta h\le C_*\left(\frac{a_q}{a_n}H_q+\tau n^2H_n\right)
        =C_*R_n(\tau).                                      \tag{S.16}
$$
The argument permits different maximizing phases for the two laws.
It uses phase control in (S.14), not merely the coefficient magnitude.

Choose a fixed $K>2C_*$, and set $\Delta h=K R_n(\tau)$.
First decrease $\epsilon_0$ so that $K\epsilon_0<\kappa/4$;
then enlarge $n_0$ so that $Kd_nH_q/H_n<\kappa/4$ and
$\Delta h< m_t/4$. The two laws lie in the original class (S.1),
but their successful-design sets are disjoint. Indeed a source successful
under the first law cannot even be feasible under the second.

Under observation (S.2), only the $n$th coefficient changes, now by
$s_n\Delta h$. Since $w_t*Q\ge m_t$,
$$
 \chi^2(P_-*Q,P_H*Q)
       \le 2s_n^2(\Delta h)^2/m_t.
$$
The product-measure testing argument gives
$$
 N_{\rm design}^{\rm fin}(n,\tau),\
 N_{\rm design}^{\rm all}(n,\tau)
       \ \ge c\,[s_nR_n(\tau)]^{-2}.                         \tag{S.17}
$$
Here the superscript identifies the comparator, not a restriction on the
algorithm's output: the bound holds even if all positive measures are
allowed. Restricting output to finite physical arrays cannot invalidate it.

The success sets are measurable. The measure space of mass-$W$ positive
measures on the compact circle has its weak topology. Because the smoothed
kernel is continuous, finite Fourier truncations converge uniformly
independently of $\mu$; the output map into $C(\mathbb T)$ is continuous.
Maximum and minimum are continuous there. Thus the test used above is
measurable; randomized kernels obey the same bound.

## S4. A finite physical design with a matching guarantee

Choose constants
$$
 c=\frac{1+c_0}{2},\qquad d=\frac{1-c}{8}>0,
 \qquad \eta>0\ \text{small enough that}\ (c-2\eta)(1-\eta)>c_0.
$$
For $1\le k\le n$, form
$$
 \widehat h_k=\frac1{Ns_k}\sum_{i=1}^N\cos(kY_i),
 \qquad \widetilde h_k=\operatorname{clip}_{[aH_k,bH_k]}\widehat h_k.
$$
No estimate at the $q=n+1$ frequency is used. Prescribe the normalized
moments $m_0=1,\ m_{-k}=\overline{m_k}$ by
$$
 m_k=c(q-k)\frac{a_n\widetilde h_n}{j_k\widetilde h_k}
       \quad(1\le k\le n),\qquad
 m_q=d\,\frac{a_q}{j_q}.                                    \tag{S.18}
$$
In particular $|m_n|=c$, $|m_q|=d$, for every possible sample.

The Toeplitz moment matrix of orders $0,\ldots,q$ is positive definite
for all sufficiently large $n$, uniformly over all clipped estimates.
For $n\ge2$, the two edges of its $n$th diagonal form a matching and
have operator norm $c$; the $q$th corner has norm $d$; all lower
diagonals together have norm at most $2\sum_{k< n}|m_k|$.
The ratio bounds and Gaussian factors imply
$$
 2\sum_{k< n}|m_k|
 \le 2c(b/a)\sum_{k< n}(q-k)\frac{a_nH_n}{a_kH_k}
 \longrightarrow0.                                       \tag{S.19}
$$
Consequently the minimum eigenvalue is at least
$1-c-d-o(1)>0$.

The constructive moment lemma in the companion module supplies a
measurable positive atomic measure $\nu$ of total mass one, with at most
$q+1=n+2$ atoms, realizing these moments. Return $\mu=W\nu$.
This is an actual positive-energy finite array, not a signed Fourier
source subsequently assumed realizable. Its budget and atom bound hold
for every data set.

For the first $n$ modes, the response using the estimated coefficients
would be $A(F_n-1)$, with
$$
 A=cWq a_n\widetilde h_n.
$$
The actual $q$th coefficient is exactly positive real and has amplitude
$$
 B_q=2dWa_qh_q.
$$
Define the comparison polynomial
$$
 f_0=A(F_n-1)+B_q\cos(q\theta),\qquad M_0=An+B_q.             \tag{S.20}
$$
All its cosine coefficients are nonnegative, so its stated maximum is
at zero. This comparison is used in the proof; $h_q$ need not be known
to the algorithm.

The elementary inequality
$$
 F_n(\theta)\ge\frac{1-\cos(q\theta)}{2q}
$$
and $B_q\le A/(2q)$, valid uniformly for sufficiently large $n$,
give
$$
 f_0+M_0/n\ge B_q(1+1/n).
$$
Since $A\ge caWq a_nH_n$ and $B_q\ge2daWa_qH_q$, there is
a fixed $\sigma>0$ for which
$$
 f_0+r_nM_0\ge \sigma Wa_nR_n(\tau).                         \tag{S.21}
$$
This holds for every phase, not merely at a numerical mesh.

The true output differs from $f_0$ by a lower-frequency estimation error
and an unspecified atomic tail:
$$
 \|f-f_0\|_\infty\le
 2\sum_{k=1}^n |j_k\widehat\mu(k)|\,|\widetilde h_k-h_k|
       +2bW\sum_{k>q}a_kH_k.                               \tag{S.22}
$$
The tail is $o(Wa_qH_q)$, so is at most
$\sigma Wa_nR_n(\tau)/8$ for a common sufficiently large $n_0$.
It is not zero: the physical realization is atomic and has uncontrolled
high Fourier moments. The proof explicitly retains this tail.

For the random part, the coefficient amplitudes in (S.22) are bounded
deterministically by
$$
 U_k=2cW a_n(b/a)(q-k)\frac{H_n}{H_k},\qquad 1\le k\le n.
$$
Since $s_k\ge s_n$ for $k\le n$,
$$
 \sum_{k=1}^n\frac{U_k}{s_k}
       \le C\,\frac{Wa_n}{s_n}.                             \tag{S.23}
$$
The geometric estimate behind this bound is
$\sum_{j=0}^{n-1}(j+1)e^{-t(2nj-j^2)}\le \sum_{j\ge0}(j+1)e^{-tj}<\infty$.

Let $Z=\sum_{k=1}^nU_k|\widehat h_k-h_k|$.
The individual mean absolute errors are at most $1/(s_k\sqrt N)$.
Thus $\mathbb E Z\le CWa_n/(s_n\sqrt N)$. Markov's inequality gives
$$
 Z\le\frac{2CWa_n}{\delta s_n\sqrt N}
$$
with probability at least $1-\delta/2$.
For
$$
 N\ge C_1[s_nR_n(\tau)]^{-2},                               \tag{S.24}
$$
this makes the first part of (S.22) at most
$\sigma Wa_nR_n(\tau)/8$. There is no union bound over harmonics and
no logarithmic $n$ penalty. Constants may depend on fixed $\delta$.

If $E=\|f-f_0\|_\infty$, then $|M-M_0|\le E$.
Taking $r_n\le1$, (S.21) yields
$$
 f+r_nM\ge \sigma Wa_nR_n-(1+r_n)E>0.                        \tag{S.25}
$$
The constructed array is truly feasible with a positive margin.

A second event, of probability at least $1-\delta/2$, is
$|\widetilde h_n-h_n|\le\eta h_n$. Chebyshev's inequality shows it
holds under
$N\ge C_2(s_nH_n)^{-2}$.
Choose $\epsilon_0$ small and then $n_0$ large so that $R_n\le H_n$;
this condition is implied by (S.24) after enlarging its fixed constant.
The error in (S.22), divided by $C_n(h)$, is at most $\eta$ after
the same choices. Therefore
$$
 M\ge[c(1-\eta)-\eta]C_n(h)\ge(c-2\eta)C_n(h).
$$
Combine this with (S.11):
$$
 \frac{M}{A_h^{\rm all}(r_n;W)}
       \ge(c-2\eta)(1-\eta)>c_0.                            \tag{S.26}
$$
The two events give confidence at least $1-\delta$.
The physical output achieves the target relative to the all-measure
optimum at the same tolerated ratio.

## S5. Main matching theorem and consequences

**Theorem S.2 (physical feasible-design calibration).**
Under the fixed-kernel, external-noise and detector assumptions above, for
every fixed $c_0\in(0,1)$ and $\delta\in(0,1/4)$ there exist
$\epsilon_0>0,n_0$ and positive finite constants $C_-,C_+$ such that
for all $n\ge n_0$ and $0\le n^2\tau\le\epsilon_0$,
$$
 C_-[s_nR_n(\tau)]^{-2}\le N_{\rm design}(n,\tau)
       \le \left\lceil C_+[s_nR_n(\tau)]^{-2}\right\rceil.
                                                               \tag{S.27}
$$
This is true for either the finite-array or all-measure comparator.
The upper algorithm outputs at most $n+2$ positive arms and respects
total energy $W$ for every sample. The lower bound permits all positive
measures, arbitrary phases, and randomized data-dependent selection.
No $L^2$ comparator is substituted in either direction.

At the strict endpoint,
$$
 \frac{N_{\rm design}(n,0)}{N_{\rm val}(n)}
       \asymp d_n^{-2}\frac{H_n^2}{H_{n+1}^2}
       =d_n^{-2}e^{4tn+2t}.                                \tag{S.28}
$$
The known detector's $s_n^{-2}$ factor cancels from this ratio. In
particular, Gaussian detector variance $2v$ gives
$$
 N_{\rm val}(n)\asymp e^{2(t+v)n^2},\qquad
 N_{\rm design}(n,0)\asymp
 d_n^{-2}e^{2vn^2+2t(n+1)^2}.                               \tag{S.29}
$$
The appearance of $s_n$, rather than $s_{n+1}$, in the design law is
substantive: the spare physical harmonic uses the known prior lower
bound on $h_{n+1}$, so it need not be estimated through the detector.

The tolerance crossover is
$$
 \tau_{\rm cross}(n)=d_n\frac{e^{-t(2n+1)}}{n^2}.             \tag{S.30}
$$
For a fixed sufficiently small positive $n^2\tau$, the additional
endpoint cost disappears at the level of rates; design has scale
$(s_nH_n)^{-2}$. No universal extra exponential cost for all relaxed
physical specifications is claimed.

**Proposition S.3 (blind detector frequency).** Suppose instead that a
known symmetric detector has $s_n=0$ at a sufficiently large target
frequency $n$. At that target, no finite or infinite number of iid
detector observations permits either the relative valuation task above
or the design task in the small tolerance range with the stated uniform
confidence.

**Proof.** The two valuation alternatives in S2, or the two disjoint-design
alternatives in S3, differ only in their $n$th Fourier coefficients.
Convolution by $Q$ makes the two observed laws exactly equal when
$s_n=0$. An estimator with disjoint success intervals, or a design rule
with disjoint success sets, cannot have success probability greater than
one half for both hypotheses under identical data. The same statement
holds for arbitrary sequences of iid observations and independent
randomization, because their full data laws remain identical. $\square$

The proposition is an explicit identifiability boundary. The general
principle that a vanished transfer coefficient destroys that Fourier
information is established inverse-problem knowledge; it is not claimed
as a new deconvolution principle.

## S6. Limits and nonclaims

The central noise law is not an exactly Gaussian one-parameter family.
Its allowed single-harmonic perturbations are necessary to the minimax
lower bounds. The envelope width, smoothing parameter and detector law
are known. No finite sample certifies those structural priors.

The physical source budget is a sum of positive classical Josephson arm
energies in the ideal static, negligible-inductance, adiabatically reduced
model. It is not an integer-channel count, electrical power, fixed
junction area, or a uniform lower stability/thermal barrier bound. Small
arm energies and finely tuned flux offsets are allowed. Gaussian detector
blur models observation error, not endogenous phase dynamics.

Theorems concern exact real-valued observations and calculations. They
make no finite-bit, fabrication-tolerance, controlled-current switching,
finite-temperature internal stability, or experimental performance claim.
The useful physical output itself decays rapidly at high asymmetry.
Constructing an efficient ratio does not imply a useful macroscopic
current at fixed resource.

The positive-mixture source model, classical truncated moment extension,
Fejer geometry, empirical Fourier estimation, two-point testing and
strict-feasibility statistical principles are attributed to existing work.
The proposed incremental claim is the own-comparator, finite-positive-arm,
blurred-calibration matching law with its exact tolerance and observation
scales. Known-noise physical resource bounds are supporting comparison lemmas rather than independent statistical contributions.


# Part C. Exact Gaussian calibration and the all-design converse

This part treats an exact Gaussian parameter family using a separate converse. The preceding nonparametric single-harmonic
testing alternatives do not belong to this family and are not used here.
The physical source family, positive-moment realization, Fejér identities,
heat semigroup and elementary statistical testing tools are inherited or
classical. The claimed new research statement is the sharp calibration law
for the same positive-energy comparator in this different experiment.

## G1. Model and statement

Fix the real continuous mean-zero microscopic kernel $J$, total positive
energy weight $W>0$, and the nonzero Fourier magnitudes
$a_k=|\widehat J(k)|>0$. As in the deterministic module, assume
$$
 0<\ell\le a_{k+1}/a_k\le u<\infty \quad(k\ge1).
 \tag{G.1}
$$
Eventual bounds and finitely many earlier nonzero coefficients suffice.
Let the unknown external phase law be exactly the wrapped Gaussian with
Fourier coefficients $e^{-tk^2}$, where
$$
 0< t_-< t_+<\infty,\qquad t\in I=[t_-,t_+].                 \tag{G.2}
$$
The interval has positive length. If it were a singleton, no statistical
calibration of $t$ would be needed.

A source is $g_\mu=J*\mu$, with $\mu\ge0$ and total mass $W$, and
$$
 f_{t,\mu}=T_t g_\mu,\qquad
 \widehat{T_tg}(k)=e^{-tk^2}\widehat g(k).
$$
Use the same physical-class optima $A_t^{\rm all}(r;W)$ and
$A_t^{\rm fin}(r;W)$ over all positive measures and finite positive
arrays respectively. The pointwise extrema satisfy
$M=\max f>0$, $m=-\min f$. A design is successful at the strict target
$r=1/n$ if
$$
 m\le M/n,\qquad M\ge c_0 A_t^{\rm all}(1/n;W),\quad 0< c_0<1.
 \tag{G.3}
$$
The result also holds with the finite-array comparator. In the upper bound
the output is an actual array of at most $n+2$ positive arms. In the
lower bound every positive measure and randomized rule is allowed.

The observed data are
$$
 Y_i=X_{t,i}+Z_i\pmod{2\pi},\qquad i=1,\ldots,N,            \tag{G.4}
$$
where the $X_{t,i}$ are iid wrapped Gaussians at the same unknown $t$,
the detector errors $Z_i$ are iid from a fixed known probability law
$Q$, and the two sequences are independent. Assume initially that
$Q$ is not the uniform circle law. Equivalently, at least one fixed
Fourier coefficient $\widehat Q(k_*)$, $k_*\ge1$, is nonzero.
No symmetry of $Q$ is necessary. A known wrapped Gaussian detector with
variance $2v$, $v\ge0$, is included, with
$\widehat Q(k_*)=e^{-vk_*^2}$.

Let $N_{\rm val}(n)$ denote minimax sample complexity for relative error
$\varepsilon\in(0,1)$, confidence $1-\delta$, where
$0<\delta<1/4$, in estimating either physical optimum at $1/n$.
Let $N_{\rm design}(n)$ denote the corresponding design sample
complexity for (G.3), with the same fixed confidence. Put
$$
 d_n=\frac{a_{n+1}}{a_n},\qquad
 \Lambda_n=\frac{d_n}{n^3}e^{-t_+(2n+1)}.                 \tag{G.5}
$$

**Theorem G.1 (exact Gaussian calibration).** For all sufficiently large
$n$,
$$
 N_{\rm val}(n)\asymp n^4,\qquad
 N_{\rm design}(n)\asymp \Lambda_n^{-2}
  =n^6d_n^{-2}e^{\,2t_+(2n+1)}.                           \tag{G.6}
$$
All constants and the threshold in $n$ may depend on the fixed kernel,
interval, detector, confidence, target value accuracy and design fraction.
They do not depend on $n$ or $W$. Each statement holds for either
physical comparator. The upper design has at most $n+2$ arms and
respects the energy budget for every possible observation vector.

If instead $Q$ is uniform, neither task can be performed with the stated
uniform confidence at sufficiently large $n$, regardless of the number
of observations. This gives a complete detector identifiability criterion
for this exact one-parameter family.

In particular, fixed Gaussian detector blur changes only constants in
(G.6). It does not introduce an $e^{2vn^2}$ factor: a low-frequency
observation estimates the common parameter $t$. The nonparametric
single-harmonic lower bounds cannot be imported into this experiment.
Conversely, the present parametric upper bound does not apply to the
larger spectral-envelope class.

## G2. Uniform deterministic inputs

Write $q=n+1$. The deterministic positive-mixture theorem gives
$$
 A_t^{\rm fin}(1/n;W)\sim A_t^{\rm all}(1/n;W)
  \sim C_n(t),\qquad
 C_n(t)=Wnq\,a_n e^{-tn^2},                               \tag{G.7}
$$
uniformly on the compact interval $I$. Uniformity follows from the
explicit tail and lower-moment estimates in that proof by replacing
the smoothing parameter in every decaying remainder by $t_-$.
In particular, eventually
$$
 \tfrac12 C_n(t)\le A_t^{\rm fin}(1/n;W)
 \le A_t^{\rm all}(1/n;W)\le 2C_n(t).                     \tag{G.8}
$$
Whenever a smaller fixed relative error is needed, it is obtained by
increasing the same uniform threshold.

Fix $c,d>0$ with $c+d<1$. For any known $a\in I$, prescribe
probability moments through $q$ by
$$
 m_k=c(q-k)\frac{a_n e^{-an^2}}{j_k e^{-ak^2}}
       \quad(1\le k\le n),\qquad
 m_q=d\,\frac{a_q}{j_q},\qquad j_k=\widehat J(k).          \tag{G.9}
$$
For all sufficiently large $n$, uniformly in $a$, the associated
Toeplitz matrix is positive definite for every such input. The explicit
moment extension realizes these moments by $n+2$ positive atoms and
is a Borel function of $a$. Multiplying the probability weights by
$W$ gives the exact energy budget.

At smoothing time $a$, the degree-$q$ part of the output is
$$
 p_0=A(F_n-1)+B\cos(q\theta),\quad
 A=cWq a_n e^{-an^2},\quad
 B=2dWa_qe^{-aq^2}.                                      \tag{G.10}
$$
Here $F_n=q^{-1}|\sum_{j=0}^ne^{ij\theta}|^2$ and
$M_{p_0}=An+B$. The remaining atomic Fourier tail is real, generally
nonzero, and is always bounded at the *true* time $t$ by
$$
 D_q(t)=2W\sum_{k>q}a_ke^{-tk^2}
     =o\!\left(Wa_qe^{-tq^2}\right),                     \tag{G.11}
$$
uniformly on $I$. The estimates never discard this tail.

The heat semigroup is positivity preserving and is a contraction in
the uniform norm. For any smooth periodic function $h$,
$$
 T_s h-h=\int_0^s T_r h''\,dr,\qquad
 \|T_s h-h\|_\infty\le s\|h''\|_\infty.                   \tag{G.12}
$$
The same identity applies to derivatives. These statements follow
either from the positive heat kernel or from the absolutely convergent
Fourier series used here.

## G3. Uniform estimation of the common parameter

Let $\xi=\widehat Q(k_*)\ne0$. The real random variable
$$
 U(Y)=\operatorname{Re}\left(e^{-ik_*Y}\frac{\overline\xi}{|\xi|}\right)
$$
lies in $[-1,1]$ and has mean
$$
 \mathbb E_tU=|\xi|e^{-tk_*^2}.                           \tag{G.13}
$$
Divide its empirical mean by $|\xi|$, clip to
$[e^{-t_+k_*^2},e^{-t_-k_*^2}]$, and apply $-k_*^{-2}\log$.
Call the resulting estimator $\widehat t$. Clipping does not increase
distance from the true mean, and the logarithm has a bounded derivative
on this interval. Thus for a fixed finite
$L=L(I,Q,k_*)>0$,
$$
 \Pr_t\{|\widehat t-t|>r\}\le \frac{L^2}{Nr^2}
 \quad(r>0),                                             \tag{G.14}
$$
uniformly in $t$. Bounded-variable exponential bounds could improve
confidence constants, but are unnecessary for the fixed-confidence
rates. For Gaussian detector blur one can take $k_*=1$, and the
Lipschitz constant is bounded by $e^{t_++v}$.

The Gaussian density $w_t$ relative to normalized Haar measure is
positive and continuous jointly in $(t,\theta)$. On $I$ its minimum
is a positive constant $m$. Its time derivative is uniformly bounded,
as is seen from
$$
 \partial_t w_t=-2\sum_{k\ge1}k^2e^{-tk^2}\cos(k\theta).
$$
Convolution with any probability law $Q$ preserves the lower bound
and does not increase the derivative's uniform norm. Therefore for
$t,t+s\in I$,
$$
 \chi^2(w_{t+s}*Q\,\|\,w_t*Q)\le C_I s^2.                \tag{G.15}
$$
Indeed the numerator density difference has uniform norm at most a
constant times $|s|$, while the denominator density is at least $m$.
For $N$ iid observations,
$$
 1+\chi^2(P^{\otimes N}\|R^{\otimes N})
       =(1+\chi^2(P\|R))^N.
$$
It follows by Cauchy–Schwarz that total variation is at most $1/4$
when $N\le c_I s^{-2}$, for a sufficiently small fixed positive
constant. Independent randomization cannot increase this total
variation distance.

## G4. Valuation requires and suffices to have order $n^4$ samples

**Upper bound.** Choose a sufficiently small fixed
$\gamma=\gamma(\varepsilon)>0$. By (G.14), $N\ge Cn^4$
ensures $|\widehat t-t|\le\gamma/n^2$ with probability at least
$1-\delta$. Output
$$
 \widehat A=Wnq a_n e^{-\widehat t n^2}.
$$
Its ratio to $C_n(t)$ lies between $e^{-\gamma}$ and $e^\gamma$.
Uniform (G.7) then gives the required relative-$\varepsilon$ estimate
of either physical optimum, after increasing $n$. No all-$L^2$
surrogate is used.

**Lower bound.** Choose a fixed $b>0$ so
$e^b>(1+\varepsilon)/(1-\varepsilon)$, with a strict margin.
For all large $n$, the two parameters
$t_0=t_+-b/n^2$ and $t_1=t_+$ lie in $I$. Equation (G.7) gives
$$
 \frac{A_{t_0}(1/n;W)}{A_{t_1}(1/n;W)}\longrightarrow e^b.
$$
The two relative-$\varepsilon$ success intervals are disjoint
eventually. An estimator successful on both hypotheses would define
a test with both error probabilities at most $\delta<1/4$.
Equation (G.15) with $s=b/n^2$ rules this out when $N\le c n^4$.
This proves the first assertion in (G.6).

## G5. A one-sided robust physical design

Choose
$$
 c=(1+c_0)/2,\qquad d=(1-c)/8.
$$
Let $\widehat t$ be the preceding estimator. For a deterministic
confidence radius $r_N=L/\sqrt{\delta N}$, define
$$
 t_L=\max(t_-,\,\min(t_+,\,\widehat t-r_N)).
 \tag{G.16}
$$
On the event $|\widehat t-t|\le r_N$,
$$
 t_L\le t,\qquad 0\le s:=t-t_L\le2r_N.                    \tag{G.17}
$$
For every possible data set, $t_L\in I$. Apply the positive moment
construction (G.9) at $a=t_L$. It gives a valid positive array with
the declared energy and atom count even outside the confidence event.

To prove robustness on the event, write $G_s=T_sF_n$ and
$B_s=Be^{-sq^2}=2dWa_qe^{-tq^2}$. Its degree-$q$ output at the true
time is
$$
 p_s=A(G_s-1)+B_s\cos(q\theta),\qquad
 M_{p_s}=A(G_s(0)-1)+B_s.                                 \tag{G.18}
$$
All cosine coefficients are nonnegative, so the displayed maximum is
indeed at zero.

The exact kernel inequality
$$
 F_n\ge\frac{1-\cos(q\theta)}{2q}
$$
and positivity of heat averaging give
$$
 G_s\ge\frac{1-e^{-sq^2}\cos(q\theta)}{2q}.
$$
For large $n$, $B\le A/(2q)$, uniformly in $t_L$. Thus
$$
 p_s+M_{p_s}/n
 \ge B_s(1+1/n)-\frac{A}{n}\{q-G_s(0)\}.                  \tag{G.19}
$$
For completeness, the stronger intermediate lower bound has the
additional nonnegative term $A(1-e^{-sq^2})/(2q)$; discarding it
gives (G.19).

The exact second-moment sum is
$$
 2\sum_{k=1}^n k^2(1-k/q)=\frac{nq(n+2)}6.
$$
Using $1-e^{-sk^2}\le sk^2$,
$$
 q-G_s(0)\le s\,\frac{nq(n+2)}6.                          \tag{G.20}
$$
Consequently the possible loss of strict margin is at most
$$
 \frac{A s q(n+2)}6
   =\frac{cWq^2(n+2)a_ne^{-t_Ln^2}}6\,s.                 \tag{G.21}
$$
Its ratio to $B_s$ is
$$
 \frac{c}{12d}\,\frac{q^2(n+2)s}{d_n}
           e^{\,t(2n+1)+sn^2}.                            \tag{G.22}
$$
There is a fixed $\gamma_0>0$, depending on $c,d$, such that whenever
$$
 0\le s\le\gamma_0\Lambda_n,                              \tag{G.23}
$$
this ratio is at most $1/4$ for every sufficiently large $n$ and
every $t\in I$. To verify it, use $t\le t_+$,
$q^2(n+2)/n^3\le 9/2$ for $n\ge2$, and
$\Lambda_n n^2\to0$, which bounds the last factor $e^{sn^2}$
by two. A sufficiently small fixed $\gamma_0$ then suffices.

The atomic remainder at true time $t$ has norm $D_q(t)=o(B_s)$
by (G.11). Equations (G.19)–(G.23), together with
$|M_f-M_{p_s}|\le D_q(t)$, therefore give
$$
 f+M_f/n>0                                                \tag{G.24}
$$
uniformly over all phases. The source is strictly feasible for the
true parameter.

For performance, (G.20) and (G.18) give
$$
 M_f\ge A n\left(1-\frac{s q(n+2)}6\right)+B_s-D_q(t).
$$
The last two terms are nonnegative eventually; $s n^2\to0$ under
(G.23). Since $A n=cC_n(t)e^{sn^2}$, this is
$$
 M_f\ge(c-o(1))C_n(t).
$$
Uniform (G.7), with $c>c_0$, proves (G.3) at the same true $t$.

Taking $N\ge C\Lambda_n^{-2}$ in (G.14) makes
$2r_N\le\gamma_0\Lambda_n$, so the confidence event has probability
at least $1-\delta$. This proves the upper design bound. The
one-sided construction is essential to this proof: arbitrary signed
parameter errors have not been treated as if they were positivity-
preserving additional heat.

## G6. Rigidity needed for the all-design converse

The converse will not assume that the source was produced by (G.9).
Let $\mu$ be any positive measure of mass $W$, and suppose its
output $f=T_t(J*\mu)$ is feasible and satisfies
$$
 M\ge c_0 A_t^{\rm fin}(1/n;W)
       \ge \tfrac12c_0 C_n(t).                            \tag{G.25}
$$
Translate a maximizer to zero. Define
$$
 \phi_n(\theta)=\frac{F_n(\theta)-1}{n}.
$$
The following strong approximation is uniform over these outputs and
over $t\in I$:
$$
 \max_{0\le r\le4}
 \left\|\frac{f^{(r)}}M-\phi_n^{(r)}\right\|_\infty
 \longrightarrow0.                                      \tag{G.26}
$$
The comparison is an absolute derivative error; the derivatives of
$\phi_n$ themselves grow with $n$.

**Proof.** Let $p_n$ be the degree-$n$ truncation. For each fixed
$0\le r\le4$, the successive-ratio bound and Gaussian tail imply
$$
 D_{n,r}:=2W\sum_{k>n}k^r a_ke^{-tk^2}
 \le C_r Wq^r a_qe^{-tq^2}.                               \tag{G.27}
$$
Indeed the ratios after $q$, including the fixed polynomial weight,
are eventually dominated by a fixed summable geometric series.
After division by the lower bound (G.25),
$$
 D_{n,r}/M\le C_r n^{r-2}e^{-2t_-n}\longrightarrow0.
 \tag{G.28}
$$
Here and in this subsection constants absorb the bounded $d_n$ and
the fixed $e^{-t}$ factor.

Put $\Delta=D_{n,0}$, $a=M/n+\Delta$, and
$P=p_n+a\ge0$. Fejér–Riesz factorization gives
$$
 P=a|V|^2,\quad
 V(\theta)=\sum_{j=0}^n v_j e^{ij\theta},\quad
 \sum|v_j|^2=1.
$$
Because $P(0)\ge M(1+1/n)$, the phase-adjusted coefficient vector
satisfies
$$
 \|v-(1,\ldots,1)/\sqrt q\|_2
       \le\sqrt{2n\Delta/M}
       \le C n^{-1/2}e^{-t_-n}.                           \tag{G.29}
$$
Let this vector error be $e_n$, and let
$U=q^{-1/2}\sum_{j=0}^ne^{ij\theta}$. Then
$\|V-U\|_\infty\le\sqrt q\,e_n$,
$\|U\|_\infty=\sqrt q$, and
$$
 \||V|^2-F_n\|_\infty\le q(2e_n+e_n^2).
$$
Since
$$
 p_n/M-\phi_n
 =(1/n+\Delta/M)(|V|^2-F_n)
       +(\Delta/M)(F_n-1),
$$
we obtain
$$
 \|p_n/M-\phi_n\|_\infty
       \le C n^{-1/2}e^{-t_-n}.                           \tag{G.30}
$$
Each Fourier coefficient of this degree-$n$ difference is bounded
by its uniform norm. Its $r$-th derivative is consequently bounded
by $2\sum_{k=1}^n k^r$ times that norm for $r\ge1$.
This is $O(n^{r+1/2}e^{-t_-n})\to0$. Combine with (G.28);
the $r=0$ case follows directly. This proves (G.26). $\square$

In particular,
$$
 \|f''\|_\infty\le C M n^2,\qquad
 \|f^{(4)}\|_\infty\le C M n^4.                           \tag{G.31}
$$
These follow also from the explicit Fejér derivative sums. No source
smoothness not already produced by the strictly positive Gaussian
time is assumed.

## G7. The maximum decreases much faster than bulk contacts

We next quantify what a very small *additional* heat time does to an
arbitrary successful design. All constants below are positive and
independent of $n,t,\mu,W$.

### G7.1 A fixed gap outside the peak neighborhood

There is $\gamma>0$ such that, for all sufficiently large $n$,
$$
 \phi_n(\theta)\le1-\gamma\quad
       \text{when }1/n\le|\theta|\le\pi.                  \tag{G.32}
$$
Here angles are represented in $[-\pi,\pi]$.
For $1/n\le|\theta|\le4/n$, use
$$
 1-\frac{F_n(\theta)}q
 =\frac2{q^2}\sum_{r=1}^n(q-r)(1-\cos r\theta).
$$
Restrict to integers $r\in[n/8,n/4]$. For $n\ge16$
there are at least $n/16$ such integers, $q-r\ge3n/4$,
and $1/8\le|r\theta|\le1$. This gives a positive constant
lower bound for $1-F_n/q$. For $|\theta|\ge4/n$,
$$
 F_n(\theta)/q
 \le\frac1{q^2\sin^2(\theta/2)}
 \le\frac{\pi^2}{q^2\theta^2}\le\frac{\pi^2}{16}<1.
$$
Because $\phi_n=(q/n)(F_n/q)-1/n$, these estimates give
(G.32).

By (G.26), the original $f$ also has a fixed relative gap outside
$|\theta|<1/n$. For $0\le s\le n^{-4}$, (G.12) and
(G.31) give
$\|T_sf-f\|_\infty\le CM/n^2$.
It follows, for a single sufficiently large $n$, that every
maximizer of $T_sf$ lies in $|\theta|<1/n$, uniformly over
all such $s$.

### G7.2 Uniform negative curvature at all possible maxima

For $|\theta|\le1/n$, every $k\le n$ has
$\cos(k\theta)\ge\cos1>0$. Therefore
$$
 \phi_n''(\theta)
 =-\frac2n\sum_{k=1}^n k^2(1-k/q)\cos(k\theta)
 \le-\frac{\cos1}{6}\,q(n+2).                            \tag{G.33}
$$
By (G.26), $f''\le-cMn^2$ on this whole interval for some
fixed $c>0$. By (G.12) applied to $f''$ and (G.31),
$$
 \|(T_rf)''-f''\|_\infty
       \le r\|f^{(4)}\|_\infty\le CM
 \quad(0\le r\le n^{-4}).
$$
After enlarging $n$, there is $a>0$ such that
$$
 (T_rf)''(\theta)\le-aMn^2
 \quad(|\theta|\le1/n,\ 0\le r\le n^{-4}).                 \tag{G.34}
$$

Let $M_s=\max T_sf$, and select any maximizing point
$\theta_s$. Peak localization places $\theta_s$ inside this
interval. Integrate the heat equation at this *fixed* point:
$$
 M_s=f(\theta_s)+\int_0^s(T_rf)''(\theta_s)\,dr
       \le M-aMn^2s\quad(0\le s\le n^{-4}).               \tag{G.35}
$$
No differentiability or uniqueness assertion for the moving maximizer
is required, and no unproved rule for differentiating a maximum is used.

### G7.3 Slow change at bulk contact points

Let $\theta_j=2\pi j/q$, and choose the bulk set
$$
 \mathcal B_n=\{j:\lceil q/4\rceil\le j\le\lfloor3q/4\rfloor\}.
$$
For all sufficiently large $n$, it has at least $q/3$ points and
is contained in $\{1,\ldots,n\}$. At these Fejér zeros,
$$
 \phi_n''(\theta_j)
       =\frac{q}{2n\sin^2(\pi j/q)}\le2.                 \tag{G.36}
$$
Equations (G.26), (G.31), and (G.12) imply a fixed $B<\infty$
such that
$$
 (T_rf)''(\theta_j)\le BM
 \quad(j\in\mathcal B_n,\ 0\le r\le n^{-4}).
$$
Consequently
$$
 T_sf(\theta_j)\le f(\theta_j)+BMs.                       \tag{G.37}
$$
The bulk-contact gain is $O(Ms)$; the maximum loss divided by $n$
is of order $Mns$. This disparity is the required geometric fact.

## G8. No common successful source for two close Gaussian parameters

Suppose the original source is successful at time $t$ with the
finite-array comparator, so (G.25) holds. Put
$$
 u_j=f(\theta_j)+M/n\ge0,\qquad j=1,\ldots,n.
$$
If the same source were even feasible at $t+s$, with
$0< s\le n^{-4}$, then (G.35)–(G.37) force
$$
 u_j\ge(an-B)Ms\ge\tfrac12aMns
        \quad(j\in\mathcal B_n)                          \tag{G.38}
$$
for large $n$. Sum over the bulk set:
$$
 \sum_{j=1}^nu_j\ge\tfrac16aMnq s.                        \tag{G.39}
$$

On the other hand, the exact $q$-point Fourier identity at the
original maximizer gives
$$
 \sum_{j=1}^nu_j
   =\sum_{j=0}^{q-1}f(2\pi j/q)
   =q\sum_{\ell\ne0}j_{\ell q}\widehat\mu(\ell q)
                   e^{-t(\ell q)^2}.
$$
The uniform Gaussian tail and $|\widehat\mu(k)|\le W$
bound this by
$$
 2qW\sum_{\ell\ge1}a_{\ell q}e^{-t(\ell q)^2}
      \le CqWa_qe^{-tq^2}.                               \tag{G.40}
$$
Thus (G.25) and (G.39)–(G.40) imply the necessary condition
$$
 s\le C_{\rm sep}\frac{d_n}{n^3}e^{-t(2n+1)}              \tag{G.41}
$$
for simultaneous success at $t$ and feasibility at $t+s$.
The constant is uniform over the compact parameter interval and all
allowed sources. In particular, this is not a lower bound only for
the constructive family or for a chosen estimator.

Choose $K>4C_{\rm sep}$, set
$$
 \Delta t_n=K\Lambda_n,\qquad t_0=t_+-\Delta t_n,\qquad t_1=t_+.
$$
For large $n$, both parameters lie in $I$,
$\Delta t_n\le n^{-4}$, and $e^{\Delta t_n(2n+1)}\le2$.
If one source were successful under $t_0$ and feasible under $t_1$,
(G.41) would imply
$$
 K\Lambda_n
   \le C_{\rm sep}\Lambda_n e^{\Delta t_n(2n+1)}
   \le2C_{\rm sep}\Lambda_n,
$$
a contradiction. The two successful-design sets are therefore disjoint.

The output map from positive measures on the compact circle to the
smooth averaged CPR is continuous for the weak topology, by uniform
Fourier tails. Maxima and minima are continuous as well. Hence these
success sets are measurable. A design algorithm successful on both
parameters with probability at least $1-\delta$ would induce a
test with both errors at most $\delta$.

Equation (G.15) makes this impossible when
$N\le c \Delta t_n^{-2}=c'\Lambda_n^{-2}$. Independent randomization
does not evade the testing bound. This proves the lower design bound
in (G.6), with the finite comparator; the all-measure comparator
can only make the success requirement stronger.

## G9. Detector identifiability and comparison with the nonparametric task

If $Q$ is nonuniform, Fourier uniqueness ensures some
$\widehat Q(k_*)\ne0$, and G3 constructs the estimator used in both
upper bounds. If $Q$ is uniform, every observed $Y_i$ is uniform,
independently of $t$. The valuation pair in G4 has disjoint success
intervals, and the design pair in G8 has disjoint success sets.
Under identical data laws, the two success probabilities cannot
both exceed one half. This rules out the required confidence for
every finite sample size, an infinite iid sequence, and independent
randomization.

The distinction is exact. In the nonparametric spectral-envelope
experiment, two allowed phase laws can agree at every frequency
except the target $n$. A detector with a vanished $n$th coefficient
then removes the relevant information completely. In the present
exact Gaussian family, changing $t$ changes every nonzero Gaussian
harmonic together. A surviving fixed low detector harmonic can
therefore reveal $t$, even if a target-frequency detector harmonic
vanishes. Neither theorem contradicts the other; their prior classes
and allowed testing alternatives differ.

For a known Gaussian detector of any fixed variance $2v$,
Theorem G.1 implies
$$
 \frac{N_{\rm design}(n)}{N_{\rm val}(n)}
      \asymp n^2d_n^{-2}e^{\,2t_+(2n+1)}.                \tag{G.42}
$$
The corresponding finite-positive-arm current still decays on the
physical scale $Wnq a_n e^{-tn^2}$. A smaller statistical sample
exponent does not produce a macroscopic current or validate an
arbitrary fabrication platform.

## G10. Scope and boundaries

The theorem fixes the mean-zero Gaussian parameter family, a compact
positive nondegenerate interval for $t$, the known microscopic
kernel, exact observations modulo the circle, and exact real-valued
construction. The external Gaussian phase law is independent of
the designed circuit. The conclusion does not cover an unknown
Gaussian mean, unknown detector law, estimated kernel/transparency,
thermal feedback, phase-dependent internal noise, rounded phase
controls, manufacturing errors, a fixed positive charging-energy
floor, or a joint $t_-\downarrow0$ limit.

Only the strict ratio $r=1/n$ is proved here. A parametric finite-
tolerance transition has not been established by these arguments
and must not be inferred from the nonparametric tolerance formula.
All upper designs use positive variable energy weights, not equal
integer channel weights. The finite-arm classical construction
inherits the explicit ideal-model limitations in the deterministic
physical-source module.




# Part D. Finite positive realization and support bounds

The source family and statistical task are fixed by the preceding analysis. This part provides the positive finite realization used there; no claim of new Toeplitz moment theory is made.

## 1. Convention and role

Write the Fourier transform of a probability measure on the circle as

$$
m_k=\int e^{-ik\phi}\,d\mu(\phi),\qquad m_0=1,\quad m_{-k}=\overline{m_k}.
$$

The positive phase-mixture source is

$$
g(\theta)=W\int J(\theta-\phi)\,d\mu(\phi),
\qquad \widehat g(k)=W\widehat J(k)m_k.
$$

Here the microscopic current shape $J$ is fixed, real and continuous with zero mean; $W>0$ is the sum of nonnegative arm weights. An atomic measure gives an actual finite positive sum of shifted copies of this same shape. This model does not by itself prove fabrication, loop-inductance stability, quantization of the weights, or a switching-current law.

The parent construction prescribes moments only through $d=n+1$. Its unrestricted higher moments must not be silently set to zero: the realized finite array normally has nonzero higher moments. Their output is controlled separately by the damped-kernel tail. This distinction is essential.

## 2. A canonical positive atomic extension

**Lemma A (classical moment existence with an explicit continuous measure-valued choice).** Let $d\ge1$, $m_0=1$, and suppose the Hermitian Toeplitz matrix

$$
T(m)_{jk}=m_{k-j},\qquad 0\le j,k\le d
\tag{A.1}
$$

is positive definite. There is a probability measure with exactly $d+1$ distinct atoms and strictly positive weights whose first $d$ Fourier moments are the specified $m_k$. One can choose this measure continuously in the weak topology as a function of $T$ throughout the positive-definite cone. In particular the construction is Borel measurable. The representing measure is not claimed to be unique among all possible extensions.

**Proof.** Work in standard $\mathbb C^{d+1}$, with inner product conjugate-linear in the first argument. Let $R=T^{1/2}$ be the positive-definite Hermitian square root, and put $x_j=Re_j$. Then

$$
\langle x_j,x_k\rangle=T_{jk}=m_{k-j}.
$$

The vectors $x_0,\ldots,x_d$ are a basis. Put

$$
X_0=[x_0,\ldots,x_{d-1}],\quad
X_1=[x_1,\ldots,x_d],
$$

and let $D$ and $E$ be their column spaces. Toeplitz structure gives

$$
X_0^*X_0=X_1^*X_1=:G>0.
$$

Consequently

$$
S=X_1G^{-1}X_0^*
\tag{A.2}
$$

maps $x_j$ to $x_{j+1}$ for $j< d$, is an isometry on $D$, and is zero on $D^\perp$. Let

$$
P_D=X_0G^{-1}X_0^*,\qquad P_E=X_1G^{-1}X_1^*.
$$

The residuals $(I-P_D)x_d$ and $(I-P_E)x_0$ are nonzero, since the $x_j$ form a basis. Define the normalized residual vectors

$$
u=\frac{(I-P_D)x_d}{\|(I-P_D)x_d\|},\qquad
v=\frac{(I-P_E)x_0}{\|(I-P_E)x_0\|}.
$$

Both complements are one-dimensional. The explicit matrix

$$
U=S+vu^*
\tag{A.3}
$$

is unitary: $S^*S=P_D$, $SS^*=P_E$, and the cross terms vanish. It satisfies $Ux_j=x_{j+1}$ for $j< d$. Thus

$$
\langle x_0,U^k x_0\rangle=m_k\quad(0\le k\le d),
\qquad \|x_0\|^2=1.
\tag{A.4}
$$

Apply the finite-dimensional spectral theorem to $U$. For an eigenvalue $\lambda$ let $P_\lambda$ be its orthogonal spectral projection, and assign weight $p_\lambda=\|P_\lambda x_0\|^2$. The spectral measure on the unit circle has total mass one and moments $\sum p_\lambda\lambda^k=m_k$. Set $e^{-i\phi_\lambda}=\lambda$ to obtain the claimed phase measure.

The vector $x_0$ is cyclic, because $x_0,Ux_0,\ldots,U^dx_0$ is the basis $x_0,\ldots,x_d$. Cyclicity forces every eigenspace to be one-dimensional and every weight to be positive. Indeed, any eigenvector orthogonal to $x_0$ is orthogonal to every $U^kx_0$, which is impossible. An eigenspace of dimension at least two would contain such a vector. Therefore there are exactly $d+1$ distinct positive atoms.

All operations defining $R,G^{-1},u,v,U$ are continuous on the positive-definite cone. For every integer $k$, the spectral moment $\langle x_0,U^kx_0\rangle$ is continuous, using $U^{-1}=U^*$ when $k<0$. Trigonometric polynomials are uniformly dense in continuous functions on the compact circle. Uniform approximation then shows continuity of the integral of every continuous test function against the spectral measure, exactly the weak continuity asserted in the lemma. No eigenvector phase convention or unproved measurable-selection assertion is needed. If individually labeled physical arms are wanted, order the finitely many simple eigenvalues by their angle in $[0,2\pi)$; this gives Borel labels, with the usual harmless discontinuity at the angular cut. The unlabeled physical source is already continuous. $\square$

**Source attribution.** Positive Toeplitz matrices admitting positive atomic moment representations is classical Carathéodory–Fejér theory. Yang and Xie, *Signal Processing* **142** (2018), 157–167, DOI [10.1016/j.sigpro.2017.07.024](https://doi.org/10.1016/j.sigpro.2017.07.024), state the rank-sensitive theorem as Theorem 1. The full author version [arXiv:1605.02431v3](https://arxiv.org/pdf/1605.02431) was inspected at Theorem 1, pp. 4–5. Lemma A spells out the positive-definite unitary-extension choice needed for the data-dependent source map; it is a supporting implementation fact, not a novelty claim for moment theory.

## 3. A positivity certificate tailored to the two leading moments

**Lemma B.** Let $n\ge2$, $d=n+1$, and prescribe $m_0=1$, arbitrary complex $m_1,\ldots,m_d$. If

$$
\rho:=|m_n|+|m_{n+1}|+2\sum_{k=1}^{n-1}|m_k|<1,
\tag{B.1}
$$

then $T(m)\ge(1-\rho)I$. In particular Lemma A realizes these moments by $n+2$ positive arms, with total weight exactly $W$.

**Proof.** In the $(n+2)$-dimensional Toeplitz matrix, the $m_n$ entries connect the disjoint pairs of coordinates $(0,n)$ and $(1,n+1)$. The Hermitian matrix consisting of these two edges has operator norm $|m_n|$. The $m_{n+1}$ matrix has just the corner edge $(0,n+1)$, hence norm $|m_{n+1}|$. The matrix of the $k$-th upper and lower diagonals is $m_kS_k+\overline{m_k}S_k^*$, where $S_k$ is a truncated shift of norm at most one; its norm is at most $2|m_k|$. The triangle inequality proves $\|T-I\|\le\rho$, giving the claim. The matching argument requires $n\ge2$; it is not asserted for $n=1$. $\square$

This lemma is particularly useful when $|m_n|=c<1$ is fixed, $|m_{n+1}|\le d_0<1-c$, and the sum of lower moments tends to zero. The next-harmonic moment supplies an actual strict feasibility margin, while the physical mixture remains positive. After clipping all empirical multipliers to their prescribed envelope, the certificate must hold for **every** possible data set. It is not enough to prove positivity only on a high-probability estimation event.

## 4. Output continuity and the higher-harmonic remainder

For a fixed continuous $J$, weak convergence of probability measures implies uniform convergence of $J*\mu$: the family of translates of $J$ is uniformly bounded and equicontinuous, so a finite phase net followed by uniform continuity upgrades pointwise convergence of the integrals to uniform convergence. Hence the finite-array source in Lemma A is a Borel map from the clipped sample statistics to $C(\mathbb T)$.

Suppose the external phase map has real positive coefficients $h_k$ and

$$
\sum_{k\ge1}|\widehat J(k)|h_k<\infty.
$$

For any representing probability measure, $|m_k|\le1$. If only moments through $d$ were prescribed, the output remainder is therefore bounded uniformly by

$$
\left\|f-2W\operatorname{Re}\sum_{k=1}^d
\widehat J(k)h_km_ke^{ik\theta}\right\|_\infty
\le2W\sum_{k>d}|\widehat J(k)|h_k.
\tag{C.1}
$$

For $d=n+1$, the construction is exactly finite, not merely a continuum-density approximation. But (C.1) is a genuine extra error term; the parent strict-margin proof must absorb it. No higher moment has been specified by fiat.

## 5. A lower bound on the number of positive arms

The following support bound is a resource-accounting statement for this fixed positive-source model.

**Proposition C (finite-arm obstruction).** Let $a_k=|\widehat J(k)|>0$ and $b_k=a_kh_k>0$, with $\sum b_k<\infty$. Let $n\ge2$, and set

$$
B_n=\sum_{\ell\ge1}b_{\ell n},\qquad
E_n=4nB_n\sum_{k=1}^{n-1}b_k^{-1}.
\tag{C.2}
$$

If $E_n<1$, every nonzero positive phase-mixture output satisfying

$$
-\min f\le\frac1n\max f
\tag{C.3}
$$

requires at least $n$ distinct nonzero-weight arms. The statement applies to all positive total weights, and does not require a near-optimal current amplitude.

**Proof.** Divide the positive weights by their total $S>0$, and write their probability moments as $m_k$. Let $M=\max f>0$ and $m=-\min f>0$; positivity of both follows from a continuous, nonzero, mean-zero output. At a maximizing phase $\theta_0$, the exact $n$-point Fourier identity gives

$$
M-(n-1)m
\le\sum_{j=0}^{n-1}f(\theta_0+2\pi j/n)
=2nS\operatorname{Re}\sum_{\ell\ge1}
\widehat J(\ell n)h_{\ell n}m_{\ell n}e^{i\ell n\theta_0}
\le2nSB_n.
$$

Condition (C.3) makes the left side at least $M/n$, hence

$$
M\le2Sn^2B_n.
\tag{C.4}
$$

Since $f+m\ge0$ has integral $m$ under normalized Lebesgue measure, every nonzero Fourier coefficient obeys $|\widehat f(k)|\le m$. Therefore

$$
|m_k|\le\frac{m}{Sb_k}
\le\frac{2nB_n}{b_k}\quad(1\le k< n).
\tag{C.5}
$$

The $n$-by-$n$ Toeplitz moment matrix $T_{n-1}$ obeys

$$
\|T_{n-1}-I\|\le2\sum_{k=1}^{n-1}|m_k|\le E_n<1.
$$

It is thus positive definite and has rank $n$. A probability measure supported on $K$ points gives a sum of $K$ rank-one Vandermonde Gram matrices, of rank at most $K$. Hence $K\ge n$. $\square$

The same proof applies to a tolerated ratio $r$ whenever $1-(n-1)r>0$, replacing the sufficient condition $E_n<1$ by

$$
\frac{4nr}{1-(n-1)r}\,B_n\sum_{k=1}^{n-1}b_k^{-1}<1.
\tag{C.6}
$$

In particular it is uniform over $r=1/n+\tau$, $0\le n^2\tau\le\epsilon_0<1$, once the displayed tail condition is small enough.

## 6. Why the finite-arm condition holds in the fixed Gaussian-envelope regime

Assume $h_k\in[\alpha e^{-tk^2},\beta e^{-tk^2}]$, with fixed $t>0$, $0<\alpha\le\beta<\infty$. Suppose that $a_k>0$ and that for some fixed finite $R>0$, $a_{k+1}\le Ra_k$ for all $k\ge1$. Finitely many exceptional initial ratios can be absorbed by increasing $R$. For all sufficiently large $n$,

$$
B_n\le2\beta a_ne^{-tn^2},\qquad
\sum_{k=1}^{n-1}b_k^{-1}
\le\frac{2}{\alpha a_{n-1}e^{-t(n-1)^2}}.
$$

For the first estimate, bound $a_{\ell n}/a_n\le R^{(\ell-1)n}$ and sum the Gaussian-dominated tail. For the second, put $k=n-1-s$; then $a_{n-1}/a_k\le R^s$ and
$(n-1)^2-k^2=s(2n-2-s)\ge ns$ for $0\le s\le n-2$. The resulting geometric series is at most two once $Re^{-tn}\le1/2$. Consequently

$$
E_n\le16(\beta/\alpha)Rn\,e^{-t(2n-1)}\longrightarrow0.
\tag{C.7}
$$

The finite-arm lower bound therefore holds eventually, uniformly over the entire known Gaussian envelope. Combined with a parent construction satisfying Lemma B and the strict-margin bound, this yields $n\le K\le n+2$ for attaining any prescribed fixed fraction below one of the same physical-class optimum. The upper performance claim belongs to the parent current/calibration proof; Lemmas A–B alone establish positivity and finite implementation, not near-optimality.

## 7. Verification boundaries

The accompanying exact rational matrix certificate checks Lemma B and a concrete positive-definite input. Numerical diagonalization checks signs, unitary construction and moment reconstruction as implementation diagnostics. These are finite checks, not proofs of universal moment existence or the asymptotic arm bound. Weight errors, phase quantization, equal-strength atomic constraints, bounded loop count beyond this explicit number, and device stability need separate assumptions and are not silently included.

# Retained baseline: complete preceding manuscript

The following preceding analysis includes its assumptions, exact mathematical conclusions and proofs in full. Its statistical lower bounds concern the larger envelope class; Gaussian Part C above uses a different experiment and a separate converse.

# Calibration of phase-averaged current: optimal values, feasible sources, and tolerance

**Complete mathematical manuscript — 29 November 2026**

## Abstract

We study a mean-zero real periodic current source with a fixed $L^2$ budget, after an independent external phase offset has been averaged out. The unknown symmetric offset law has Fourier coefficients within a known fixed envelope around $H_k=e^{-tk^2}$. The data consist of independent phase offsets. Two operational tasks are different: estimating the optimal forward current under an asymmetry constraint, and selecting a source whose true averaged response is feasible and attains a fixed fraction of that optimum.

At reverse-to-forward ratio $1/n$, the optimum is uniformly asymptotic to $Bn(n+1)h_n/\sqrt2$. Fix relative estimation accuracy $0<\varepsilon\le\min\{\kappa/8,1/32\}$, failure probability $0<\delta<1/4$, and source-performance fraction $0< c_0<1$. Relative value estimation requires and suffices to have order $H_n^{-2}$ samples. In contrast, selecting a genuinely feasible source attaining fraction $c_0$ of the optimum requires and suffices to have order $H_{n+1}^{-2}$ samples. The converse covers every measurable source-selection rule, arbitrary phases, all real $L^2$ sources and independent randomization. It follows from a no-common-design argument: extremal Fourier geometry leaves only next-harmonic slack at the translated contact points. An explicit finite-harmonic construction supplies a matching feasibility margin.

For an allowed ratio $1/n+\tau$, the design sample scale is sharply
$$
\bigl[H_{n+1}+\tau n^2H_n\bigr]^{-2},\qquad 0\le n^2\tau\le\epsilon_0,
$$
with constants uniform in the indicated range. The crossover is $\tau=e^{-t(2n+1)}/n^2$; an allowance of order $1/n^2$ removes the extra exponential factor. Honest finite-target value intervals and exact finite-parameter arithmetic checks accompany the proof.

The deterministic foundations are included in full: the current exponent for general supersmooth multipliers, the Gaussian prefactor and optimizer rigidity, noise-law counterexamples, finite-degree endpoints and the independent $H^1$ roughness frontier. The model concerns extrema after static external averaging, not switching currents or manufactured-circuit feasibility. A known all-frequency spectral envelope, direct iid offset observations and exact real arithmetic are substantive assumptions. General deconvolution, strict-feasibility sensitivity, spectral factorization and testing methods are established tools; the stated contribution is the matching Fourier design law and its tolerance transition.

## Reading guide and notation

Part I defines the common experiment and proves the uniform value and estimation results (equations V.1–V.9). Part II proves the all-source design lower bound and matching construction (equations D.1–D.39). Part III interprets the tolerance transition and compares the exact scope with prior work. Part IV includes all deterministic foundations and their original proofs; its section and equation numbers are local to that part. The symbols $A_P$ and $\mathcal A_h$ denote the same optimum for a law and its multiplier sequence. $F_n$ and $K_n$ both denote the Fejér kernel in their respective parts. Local proof constants are not physical parameters. References N1–N5 supplement the physical and classical references S1–S9 and M1 in Part IV.


# Part I. Uniform values and calibration

## V1. Model and operational experiment

Put $d\mu=d\theta/(2\pi)$ on $\mathbb T$. Fix $t>0$, $0<\kappa<1$, and $B>0$. Write
$$
H_k=e^{-tk^2},\qquad a=1-\kappa,\quad b=1+\kappa,\quad R=b/a.
$$
The class $\mathcal P_{t,\kappa}$ consists of symmetric probability laws $P$ on $\mathbb T$ whose real Fourier coefficients $h_k(P)=\int\cos(kx)\,dP(x)$ satisfy
$$
aH_k\le h_k(P)\le bH_k\quad(k\ge1). \tag{V.1}
$$
The inequalities are prior restrictions, not estimates inferred from a finite data set. In particular $t$ is the known centre of a spectral envelope, not an estimated physical temperature. The class is nonempty: it contains the wrapped Gaussian law with real, prewrapping variance $2t$. A law in the class is not assumed Gaussian. Its absolutely summable Fourier coefficients give an analytic density with respect to $\mu$, which may vanish at some points.

For a real mean-zero $g\in L^2(\mathbb T)$ with $\|g\|_2\le B$, define $f=T_Pg$, $\widehat f(k)=h_{|k|}(P)\widehat g(k)$. The Fourier series and every derivative converge uniformly by Cauchy--Schwarz. For nonzero $f$, set $M(f)=\max f$ and $m(f)=-\min f$. Let
$$
A_P(r;B)=\sup\{M(T_Pg):\|g\|_2\le B,\ \widehat g(0)=0,\ T_Pg\ne0,\ m(T_Pg)\le rM(T_Pg)\}. \tag{V.2}
$$
All optimizations allow arbitrary real $L^2$ sources, arbitrary phases and arbitrarily many harmonics. The scalar $B$ rescales the optimum and does not affect the calibration sample rates below.

The calibration experiment observes independent offsets $X_1,\ldots,X_N\sim P$ directly. This is an ideal experiment with an explicit information content. An arbitrary noisy or controlled observation that can be generated from these offsets by a law-independent Markov kernel has no more statistical information. Neither the sample model nor the admissible source ball asserts that every source is a stable realizable Josephson circuit. The physical observable is the extrema of the externally averaged static CPR, as in Part IV; it is not a switching current.

## V2. A uniform version of the current prefactor

For $n\ge1$ put
$$
C_n(P)=\frac{Bn(n+1)h_n(P)}{\sqrt2},\qquad
\overline E_n=R^2\sum_{j=1}^{n-1}(j+1)^2e^{-2t(2nj-j^2)},
$$
$$
\overline\Delta_n=bB\left(2\sum_{k>n}H_k^2\right)^{1/2},\quad
D_n=\frac{2R\sqrt{1+\overline E_n}}{n(n+1)}
       \left(\sum_{k>n}(H_k/H_n)^2\right)^{1/2},
$$
$$
K_n^*=2\sqrt{n(n+1)D_n}+n(n+1)D_n,\qquad
\ell_n=(1+\overline E_n)^{-1/2},\quad u_n=(1-K_n^*)^{-1}. \tag{V.3}
$$
The last quantity is used only when $K_n^*<1$. These are computable deterministic quantities depending on $t,\kappa,n$.

**Theorem V.1 (uniform prefactor).** Whenever $K_n^*<1$, simultaneously for all $P\in\mathcal P_{t,\kappa}$,
$$
\ell_n C_n(P)\le A_P(1/n;B)\le u_n C_n(P). \tag{V.4}
$$
Furthermore $\ell_n,u_n\to1$. Thus the relative approximation $A_P(1/n;B)\sim C_n(P)$ is uniform over the whole class.

**Proof.** Denote the Fejer kernel by
$$
F_n(\theta)=\frac1{n+1}\left|\sum_{j=0}^n e^{ij\theta}\right|^2
=1+2\sum_{k=1}^n(1-k/(n+1))\cos(k\theta).
$$
It has mean one, maximum $n+1$ and minimum zero. Inverting its nonconstant Fourier coefficients and normalizing the source gives the exact admissible peak
$$
L_n(P)=\frac{Bn}{\sqrt{S_n(P)}},\qquad
S_n(P)=2\sum_{k=1}^n(1-k/(n+1))^2h_k^{-2}.
$$
Reindexing yields
$$
L_n(P)=\frac{C_n(P)}{\sqrt{1+E_n(P)}},\quad
E_n(P)=\sum_{j=1}^{n-1}(j+1)^2(h_n/h_{n-j})^2\le\overline E_n.
$$
This proves the lower bound. Every output tail after degree $n$ has uniform norm at most $\overline\Delta_n$. Moreover $\overline\Delta_n/L_n(P)\le D_n$.

For completeness, the coefficient argument giving the upper bound is recorded. Take an admissible output of peak $M\ge L_n(P)$ and translate a maximum to zero. If $p_n$ is its Fourier truncation, set $d=\overline\Delta_n/M$ and $Q=p_n+M/n+\overline\Delta_n$. Then $Q\ge0$, its mean is $A=M/n+\overline\Delta_n$, and $Q(0)\ge M(1+1/n)$. Classical scalar Fejer--Riesz factorization gives
$$
Q=A\left|\sum_{j=0}^n v_je^{ij\theta}\right|^2,\qquad \sum|v_j|^2=1.
$$
Writing $v_*= (1,\ldots,1)/\sqrt{n+1}$ and choosing the global phase of $v$,
$$
\|v-v_*\|_2^2\le2\left(1-(1+nd)^{-1/2}\right)\le2nd.
$$
Consequently
$$
|(n+1)v_n\overline v_0-1|
\le\sqrt{2(n+1)}\|v-v_*\|_2+\frac{n+1}{2}\|v-v_*\|_2^2
\le K_n^*.
$$
The coefficient $\widehat f(n)=A v_n\overline v_0$ therefore has modulus at least $M(1-K_n^*)/[n(n+1)]$. Reality and Parseval imply $B^2\ge2|\widehat f(n)/h_n|^2$, proving the upper bound. Outputs below $L_n(P)$ satisfy it as well.

Finally,
$$
\overline E_n\le R^2n^3e^{-2t(2n-1)},\qquad
\sum_{k>n}(H_k/H_n)^2
\le\frac{e^{-2t(2n+1)}}{1-e^{-2t(2n+3)}}.
$$
Both asserted limits follow. $\square$

The factorization is a classical ingredient proved and attributed in Part IV. The increment here is the uniformity needed to pass from a known noise law to a statistical experiment, not a new factorization theorem.

## V3. Minimax estimation of the nonlinear optimum

Fix $0<\varepsilon\le\min\{\kappa/8,1/32\}$ and $0<\delta<1/4$. Define $N_{\rm val}(n;\varepsilon,\delta)$ to be the least integer $N$ for which a measurable, possibly randomized estimator $\widehat A$ satisfies
$$
\inf_{P\in\mathcal P_{t,\kappa}}
P^{\otimes N}\{ |\widehat A/A_P(1/n;B)-1|\le\varepsilon\}\ge1-\delta. \tag{V.5}
$$
Independent algorithmic randomness is included in the probability. The restriction on $\varepsilon$ ensures that this is finer than what the prior envelope alone supplies.

**Theorem V.2 (valuation sample scale).** For all sufficiently large $n$,
$$
c_{t,\kappa,\varepsilon,\delta}H_n^{-2}
\le N_{\rm val}(n;\varepsilon,\delta)
\le C_{t,\kappa,\varepsilon,\delta}H_n^{-2}. \tag{V.6}
$$
In particular $\log N_{\rm val}=2tn^2+O(1)$ at fixed displayed parameters. The lower bound uses smooth positive laws with exactly equal Fourier coefficients at every frequency other than $n$.

**Upper proof.** Estimate $h_n$ by $\widehat h_n=N^{-1}\sum_i\cos(nX_i)$ and clamp it to $[aH_n,bH_n]$, obtaining $\widetilde h_n$. Clamping cannot increase error relative to a point of that interval. Since the summands belong to $[-1,1]$, Hoeffding's inequality gives
$$
P\{|\widehat h_n-h_n|>s\}\le2e^{-Ns^2/2}.
$$
Take $s=aH_n\varepsilon/4$ and $N\ge32a^{-2}\varepsilon^{-2}H_n^{-2}\log(2/\delta)$. The relative coefficient error is at most $\varepsilon/4$ with the required probability. For large $n$, (V.4) has $\max\{1-\ell_n,u_n-1\}\le\varepsilon/4$. The estimator $\widehat A=Bn(n+1)\widetilde h_n/\sqrt2$ then satisfies (V.5), since division by a number in $[1-\varepsilon/4,1+\varepsilon/4]$ changes the relative error by less than another $3\varepsilon/4$. $\square$

**Lower proof.** Let $w_t$ be the wrapped Gaussian density relative to $\mu$. Its periodic Gaussian representation is strictly positive, so $\underline m_t:=\min w_t>0$. Put $s=4\varepsilon$ and
$$
w_{n,\pm}(\theta)=w_t(\theta)\pm2sH_n\cos(n\theta). \tag{V.7}
$$
For sufficiently large $n$, these are positive probability densities. All Fourier coefficients except the $n$th are exactly $H_k$, and the $n$th coefficients are $(1\pm s)H_n$. Since $s\le\kappa/2$, both laws belong to the class. By uniform (V.4), for sufficiently large $n$ the two relative-error intervals $[(1-\varepsilon)A_\pm,(1+\varepsilon)A_\pm]$ are disjoint. Indeed $A_+/A_-\ge(\ell_n/u_n)(1+s)/(1-s)$, whose limit is strictly larger than $(1+\varepsilon)/(1-\varepsilon)$.

Because $w_{n,-}\ge \underline m_t/2$,
$$
\chi^2(P_+,P_-)=\int\frac{(w_{n,+}-w_{n,-})^2}{w_{n,-}}\,d\mu
\le\frac{16s^2H_n^2}{\underline m_t}. \tag{V.8}
$$
For product measures, $1+\chi^2(P_+^N,P_-^N)=(1+\chi^2(P_+,P_-))^N$. Cauchy--Schwarz gives $\operatorname{TV}\le\tfrac12\sqrt{\chi^2}$. If $N\le \underline m_t\log(5/4)/(16s^2H_n^2)$, the product total variation is at most $1/4$. Every test then has sum of its two error probabilities at least $3/4$. An estimator successful within the disjoint intervals would define a test with each error at most $\delta<1/4$, a contradiction. Randomization cannot increase total variation. $\square$

All lower-law coefficients below $n$ coincide exactly. Thus access to the exact values of finitely many low harmonics, even to all harmonics other than $n$, does not invalidate this particular lower bound. It is a bound for finite-target relative performance, not an assertion that no aspect of the noise law can be learned.

## V4. Honest finite-target certificates

When $K_n^*<1$, the following is a directly computable $(1-\delta)$ confidence interval for the optimum. Put $s_N=\sqrt{2\log(2/\delta)/N}$ and
$$
J_n=[aH_n,bH_n]\cap[\widehat h_n-s_N,\widehat h_n+s_N].
$$
If $J_n$ is nonempty, return
$$
\left[\frac{Bn(n+1)}{\sqrt2}\ell_n\inf J_n,
       \frac{Bn(n+1)}{\sqrt2}u_n\sup J_n\right]. \tag{V.9}
$$
If the intersection is empty, return the same interval using $[aH_n,bH_n]$. On the coefficient concentration event the true optimum belongs to the interval by (V.4). The fallback does not reduce coverage. To cover all integers for which $K_n^*<1$ simultaneously, replace $\delta$ by $\delta_n=6\delta/(\pi^2n^2)$ and use the union bound.

These certificates retain the deterministic prefactor error and do not substitute the asymptotic formula at finite $n$. They are conditional on (V.1), independence of the calibration offsets, and the static averaged-source model. The spectral envelope itself cannot be certified at all frequencies from a finite sample by these formulas.

# Part II. Feasible source design

## D1. Experiment, design task, and theorem

Fix $t > 0$, $0 < \kappa < 1$, set $a=1-\kappa$, $b=1+\kappa$, and $R=b/a$. Fix a source budget $B > 0$, a required approximation factor $0 < c_0 < 1$, and a failure probability $0 < \delta < 1/4$. This is the class $\mathcal P_{t,\kappa}$ defined in Part I. The arguments also work for any fixed $0< a<1< b$ and $\delta<1/2$. Write

$$
H_k=e^{-tk^2}.
$$

The statistical class consists of symmetric probability laws on the circle with Fourier coefficients

$$
h_k=\mathbb E\cos(kX),\qquad aH_k\le h_k\le bH_k\quad(k\ge1).
\tag{D.1}
$$

The constants and symmetry are known. The law itself is unknown. We observe $N$ independent phase offsets from this law. A possibly randomized procedure returns any real, mean-zero source $g\in L^2(\mathbb T)$ with $\|g\|_2\le B$. Its true output is

$$
T_hg(\theta)=\sum_{k\ne0}h_{|k|}\widehat g(k)e^{ik\theta}.
$$

All these outputs are smooth. For $q=n+1$, let

$$
r_n=\frac1n+\tau,\qquad
R_n(\tau)=H_q+\tau n^2H_n.
\tag{D.2}
$$

A design is successful when its true output satisfies

$$
M>0,\qquad m\le r_nM,\qquad
M\ge c_0\,\mathcal A_h(r_n;B).
\tag{D.3}
$$

Thus the comparator is the optimum at the **same tolerated ratio**, not the stricter endpoint optimum. A randomized source must meet the budget surely. Let $N_{\rm design}(n,\tau)$ be the least sample count for which (D.3) holds with probability at least $1-\delta$ uniformly over (D.1).

**Theorem D.1 (sharp design sample scale).** There are $\epsilon_0 > 0$, an integer $n_0$, and positive finite constants $C_{\rm lo},C_{\rm up}$, depending only on $t,a,b,c_0,\delta$, such that for every $n \ge  n_0$ and every

$$
0\le n^2\tau\le\epsilon_0,
$$

$$
\boxed{
C_{\rm lo}R_n(\tau)^{-2}
\le N_{\rm design}(n,\tau)
\le\left\lceil C_{\rm up}R_n(\tau)^{-2}\right\rceil .}
\tag{D.4}
$$

The lower bound permits arbitrary real mean-zero $L^2$ sources, arbitrary measurable data-dependent algorithms, and auxiliary randomization. The upper bound uses an explicit source with just the first $n+1$ harmonics. The constants are uniform over $\tau$ in the indicated interval. No logarithm of $n$ is needed in the sample upper bound.

In particular,

$$
N_{\rm design}(n,0)\asymp e^{2t(n+1)^2}.
\tag{D.5}
$$

The transition tolerance is

$$
\tau_{\rm crit}(n)=\frac{H_{n+1}}{n^2H_n}
=\frac{e^{-t(2n+1)}}{n^2}.
\tag{D.6}
$$

If $\tau n^2$ is a fixed sufficiently small positive constant, (D.4) instead has order $H_n^{-2}$. The additional endpoint difficulty therefore disappears under tolerances of order $1/n^2$; it must not be presented as a universal cost for all finite-precision physical specifications. The output efficiency changes by approximately $2 \tau$ when the ratio changes by $\tau$.

## D2. A spectral-factor estimate with a tolerated ratio

This section extends the quantitative Fejér estimate proved in Part IV. Let $f=T_hg$, $\|g\|_2\le B$, and $\min f\ge-rM$. Translate a maximizer to zero. Let $p_n$ be the Fourier truncation of $f$ through degree $n$, let $\|f-p_n\|_\infty\le\Delta$, and set

$$
d=\Delta/M,\quad A=rM+\Delta,\quad P=p_n+A.
$$

Then $P\ge 0$, its mean is $A$, and $P(0)\ge M(1+r)$. Scalar Fejer-Riesz factorization yields

$$
P(\theta)=A\left|\sum_{j=0}^n v_je^{ij\theta}\right|^2,
\quad \sum|v_j|^2=1.
$$

For $u=(1,\ldots,1)/\sqrt q$, with a suitable common phase of $v$,

$$
|\langle v,u\rangle|^2\ge\frac{1+r}{q(r+d)}.
$$

For $r=1/n+\tau$, define

$$
\zeta=\frac{n\tau+qd}{1+r},\qquad x=q\zeta.
\tag{D.7}
$$

The preceding lower bound is $1/(1+\zeta)$. Consequently

$$
\|v-u\|_2\le\sqrt{2\zeta},\qquad
|qv_n\overline{v_0}-1|\le 2\sqrt{x}+x=:\beta.
\tag{D.8}
$$

The second estimate follows by writing $v=u+w$ and bounding the two endpoint linear terms by $\sqrt{2/q}\|w\|_2$ and their product by $\|w\|_2^2/2$. In the original phase coordinates, if $\theta_0$ is a maximizer,

$$
\widehat g(n)e^{in\theta_0}
=\frac{A}{qh_n}w_0,
\qquad |w_0-1|\le\beta.
\tag{D.9}
$$

Here $w_0$ is a complex scalar, distinct from the coefficient vector $w$ in the proof. Formula (D.9) gives phase control, not merely an absolute-value lower bound.

For the envelope (D.1), put

$$
E_n^G=\sum_{j=1}^{n-1}(j+1)^2e^{-2t(2nj-j^2)},
\quad
L_n^G=\frac{BnqH_n}{\sqrt{2(1+E_n^G)}},
$$

$$
\Delta_n^G=B\sqrt{\frac{2e^{-2tq^2}}{1-e^{-2t(2n+3)}}}.
\tag{D.10}
$$

Then a valid tail bound is $\Delta=b \Delta_n^G$, and the inverse-Fejer feasible peak satisfies $L_n(h)\ge a L_n^G$. Moreover,

$$
E_n(h)\le (b/a)^2E_n^G\longrightarrow0,
\qquad q^2\Delta_n^G/L_n^G\longrightarrow0.
\tag{D.11}
$$

These limits are uniform in the class. They follow directly from the Gaussian factors. For example $E_n^G\le\sum_{j\ge1}(j+1)^2e^{-2tnj}$, and the latter tends to zero.

If a feasible peak is at least $L_n(h)$, (D.7) is bounded by

$$
x\le nq\tau+q^2\Delta/M
\le 2\epsilon_0+(b/a)q^2\Delta_n^G/L_n^G.
\tag{D.12}
$$

Choose $\epsilon_0$ small and then $n_0$ large. For any prescribed small $\eta>0$, (D.8) can consequently be made $\beta\le \eta$. Parseval and (D.9) imply

$$
M\le \frac{Bqh_n}{\sqrt2\,r(1-\beta)}
\le \frac{C_n(h)}{1-\eta},
\qquad C_n(h)=Bnqh_n/\sqrt2.
\tag{D.13}
$$

Peaks below $L_n(h)$ already obey this bound, since $L_n(h)\le C_n(h)$. Thus, uniformly in the indicated tolerance range,

$$
L_n(h)\le\mathcal A_h(r_n;B)\le C_n(h)/(1-\eta).
\tag{D.14}
$$

The right-hand factor can be made arbitrarily close to one by choosing $\epsilon_0$ sufficiently small and then increasing $n_0$. This does not claim uniform endpoint asymptotics when $\epsilon_0$ is fixed arbitrarily large.

## D3. No single near-optimal source works for two nearby noise laws

Use the wrapped Gaussian as the first law, with density $p_t$ relative to normalized Haar measure. It is everywhere positive; for example Poisson summation of the Gaussian gives the elementary lower bound

$$
p_t(\theta)\ge m_t:=\sqrt{\pi/t}\,e^{-\pi^2/(4t)}>0.
\tag{D.15}
$$

The second density is

$$
p_-(\theta)=p_t(\theta)-2\Delta h\cos(n\theta).
\tag{D.16}
$$

It changes only the nth Fourier coefficient: $h_n^-=H_n-\Delta h$. Every coefficient of order less than $n$, every coefficient above $n$, and normalization are exactly unchanged.

Suppose a single admissible source $g$ has output $f_+$ under the Gaussian, satisfies $m_+\le r_nM_+$, and has $M_+\ge c_0\mathcal A_H(r_n;B)$. In particular $M_+\ge c_0 L_n^G$. For $\epsilon_0$ small and $n$ large, (D.7)--(D.9) give $\beta\le 1/4$ and $E_n^G\le 1$. Write

$$
z=\widehat g(n)e^{in\theta_0}
=s w_0,
\quad s=\frac{r_nM_++\Delta_n^G}{qH_n},
\quad |w_0-1|\le1/4.
$$

Here

$$
s\ge\frac{M_+}{nqH_n}\ge c_0B/2,
\qquad 2|z|\le\sqrt2 B.
\tag{D.17}
$$

The last inequality is Parseval for a real source. The same argument also gives

$$
M_+\le 2Bn^2H_n.
\tag{D.18}
$$

For $\theta_j=\theta_0+2\pi j/q$, $j=1,\ldots,n$, define

$$
u_j=f_+(\theta_j)+r_nM_+\ge0,
\quad a_j=2\operatorname{Re}(z e^{-2\pi ij/q}).
$$

Finite grid filtering, valid by uniform Fourier convergence, gives

$$
\sum_{j=1}^n u_j
=q\sum_{\ell\ne0}H_{q|\ell|}\widehat g(q\ell)e^{iq\ell\theta_0}
+n\tau M_+
\le qB L_q+n\tau M_+,
\tag{D.19}
$$

where $L_q=(2\sum_{\ell\ge1}H_{q\ell}^2)^{1/2}\le2H_q$ for large $n$.

Let $J=\{1,\ldots,\lfloor q/6\rfloor\}$. For $q\ge 12$, its cardinality is at least $q/12$. Equations (D.17) and (D.9), and $\cos(2\pi j/q)\ge1/2$, imply

$$
a_j\ge 2s(1/2-1/4)\ge c_0B/4\quad(j\in J).
\tag{D.20}
$$

Now suppose the same source is even feasible under (D.16), with peak $M_-$. The output changes by $-2\Delta h\operatorname{Re}(\widehat g(n)e^{in\theta})$, so

$$
M_-\le M_++2\Delta h|z|.
$$

Feasibility at $\theta_j$ gives

$$
u_j\ge\Delta h(a_j-2r_n|z|).
\tag{D.21}
$$

For $n\ge\lceil24/c_0\rceil$ and $\epsilon_0\le 1$, the right side is at least $\Delta h c_0 B/8$ on $J$. Summing and using (D.18)--(D.19) yields

$$
\frac{\Delta h c_0Bq}{96}
\le qB L_q+n\tau M_+,
$$

and hence

$$
\boxed{\Delta h\le\frac{192}{c_0}
\left(H_q+\tau n^2H_n\right).}
\tag{D.22}
$$

This argument accommodates different maximizer locations of the two outputs. Only the Gaussian output's maximizer was fixed; the other maximum was bounded by a uniform output perturbation. It also uses the complex coefficient's phase control, avoiding an unjustified cosine alignment assumption.

Set $K=384/c_0$ and $\Delta h=K R_n(\tau)$. Equation (D.22) is violated, so the sets of successful designs for the two laws are disjoint. Choose

$$
\epsilon_0\le (1-a)/(4K),
$$

and increase $n_0$ so $H_q/H_n\le (1-a)/(4K)$ and $\Delta h\le m_t/4$. Then (D.16) is a strictly positive density and $h_n^-\ge aH_n$; all other envelope requirements also hold. Thus both alternatives are inside the original statistical class, not an enlarged artificial class.

## D4. Statistical lower bound

For the two densities,

$$
\chi^2(p_-\Vert p_t)
=\int\frac{4(\Delta h)^2\cos^2(n\theta)}{p_t(\theta)}\,d\mu
\le 2(\Delta h)^2/m_t.
\tag{D.23}
$$

The standard inequalities $\operatorname{KL}\le\chi^2$ and Pinsker's inequality imply

$$
\operatorname{TV}(P_-^N,P_t^N)
\le\Delta h\sqrt{N/m_t}.
\tag{D.24}
$$

A design procedure successful with error at most $\delta$ under both laws would produce a test with total error at most $2 \delta$: report the Gaussian when the returned source belongs to its success set, and report the second law otherwise. Disjointness proved above justifies this reduction. Additional randomization is independent of the data law and does not increase total variation. The two-hypothesis testing inequality requires $\operatorname{TV}\ge1-2\delta$. Therefore

$$
N\ge \frac{m_t(1-2\delta)^2}{K^2}\,R_n(\tau)^{-2}.
\tag{D.25}
$$

The success sets are measurable: $T_h:L^2(\mathbb T)\to C(\mathbb T)$ is continuous under (D.1), and maximum/minimum are continuous on $C(\mathbb T)$. The reduction does not assume computational restrictions, a finite Fourier source, or a nonrandom algorithm.

## D5. An explicit robust design

Choose

$$
\lambda=(1+c_0)/2,\qquad
\gamma=\sqrt{2(1-\lambda^2)},\qquad
\eta=(\lambda-c_0)/8.
\tag{D.26}
$$

Estimate each $h_k$, $k\le q$, by the empirical mean of $\cos(kX)$, and clip it to $[aH_k,bH_k]$, obtaining $\widetilde h_k$. Clipping cannot increase the error relative to the true coefficient. Put

$$
S_n(\widetilde h)=2\sum_{k=1}^n(1-k/q)^2\widetilde h_k^{-2},
\quad A=\frac{\lambda B}{\sqrt{S_n(\widetilde h)}},
\quad b_* =\gamma B\widetilde h_q.
$$

Return the source

$$
g(\theta)=2A\sum_{k=1}^n(1-k/q)\widetilde h_k^{-1}\cos(k\theta)
+\gamma B\cos(q\theta).
\tag{D.27}
$$

Its mean is zero and its norm is exactly $B$, for every possible data set, because the two disjoint frequency blocks have squared norms $\lambda^2 B^2$ and $\gamma^2 B^2/2$.

Under the estimated map, its output is

$$
\widetilde f=A(K_n-1)+b_*\cos(q\theta),
\quad \widetilde M=An+b_*.
\tag{D.28}
$$

All cosine coefficients are nonnegative, so the stated maximum is attained at zero. The key point is that the extra harmonic costs a fixed fraction of the source budget but opens a strict feasibility margin. For every angle,

$$
K_n(\theta)=\frac{\sin^2(q\theta/2)}{q\sin^2(\theta/2)}
\ge\frac{1-\cos(q\theta)}{2q},
$$

with the removable points interpreted continuously. If $b_*\le A/(2q)$, then

$$
\widetilde f+\widetilde M/n
\ge b_*(1+1/n).
\tag{D.29}
$$

Indeed the left side is $A K_n+b_*\cos(q\theta)+b_*/n$, and the displayed lower bound follows by separating $(A/(2q)-b_*)(1-\cos(q\theta))$.

The condition is uniform for sufficiently large $n$: using (D.11), $A/(2q)\ge \lambda a B H_n/4$, whereas $b_*\le \gamma b B H_q$. Because $H_q/H_n\to 0$, it holds after increasing $n_0$.

When $(b/a)^2 E_n^G\le 1$,

$$
An\ge\lambda a B n^2H_n/2,
\quad b_*\ge\gamma a B H_q.
$$

Let

$$
\sigma=a\min(\gamma,\lambda/2)>0.
$$

The tolerated ratio consequently gives the uniform margin

$$
\widetilde f+r_n\widetilde M
\ge \sigma B R_n(\tau).
\tag{D.30}
$$

If the true output differs from the estimated output by at most $E$, then $|M-\widetilde M|\le E$. Thus

$$
f+r_nM\ge\sigma B R_n(\tau)-(1+r_n)E.
\tag{D.31}
$$

For $r_n\le 1$, it suffices to make $E\le \sigma B R_n/4$; this even retains half the displayed strict margin.

## D6. Uniform error control without a log n loss

The random Fourier amplitudes in (D.27) have deterministic upper bounds. From the nth term in $S_n$,

$$
2A(1-k/q)/\widetilde h_k
\le U_k:=\sqrt2\lambda B(b/a)(q-k)e^{-t(n^2-k^2)}
\quad(1\le k\le n).
\tag{D.32}
$$

The amplitude of the qth harmonic is exactly $U_q=\gamma B$. Moreover

$$
\sum_{k=1}^q U_k\le BW,
\qquad
W=\frac{\sqrt2\lambda(b/a)}{(1-e^{-t})^2}+\gamma<\infty.
\tag{D.33}
$$

This follows after writing $j=n-k$ and using $2nj-j^2\ge nj$ for $0\le j< n$.

If $\widehat h_k$ is the empirical cosine mean, the true output error is at most

$$
Z=\sum_{k=1}^qU_k|\widehat h_k-h_k|.
\tag{D.34}
$$

Each summand's mean error is at most $1/\sqrt N$, so $\mathbb E Z\le BW/\sqrt N$. In particular Markov's inequality gives

$$
\Pr\!\left(Z>\frac{2BW}{\delta\sqrt N}\right)\le\delta/2.
\tag{D.35}
$$

This elementary estimate already proves the theorem for fixed confidence, with constants depending on $\delta$. Alternatively bounded differences improves the confidence factor: changing one observation changes $Z$ by at most $2BW/N$, and hence $Z\le BW(1+\sqrt{2\log(1/\delta)})/\sqrt N$ with probability at least $1-\delta$. No union bound over frequencies is used.

Choose

$$
N\ge [8W/(\delta\sigma)]^2 R_n(\tau)^{-2}.
\tag{D.36}
$$

Then the event in (D.35) yields $E\le Z\le \sigma B R_n/4$, giving true feasibility by (D.31). In addition Chebyshev's inequality gives

$$
\Pr(|\widehat h_n-h_n|>\eta a H_n)
\le 1/(N\eta^2a^2H_n^2).
\tag{D.37}
$$

After $n_0$ is large enough and $\epsilon_0<1/2$, we have $R_n\le H_n$. The second event therefore has probability at least $1-\delta/2$ whenever

$$
N\ge [2/(\delta\eta^2a^2)]R_n(\tau)^{-2}.
\tag{D.38}
$$

On it $\widetilde h_n\ge(1-\eta)h_n$. Choose $\epsilon_0$ smaller if necessary, then $n_0$ larger, so that uniformly:

* $(b/a)^2 E_n^G\le \eta$;
* the upper-bound spectral-factor error in (D.12) is at most $\eta$;
* $(\sigma/4)BR_n\le \eta C_n(h)$.

Then (D.28), (D.34), and (D.14) imply

$$
\frac{M}{C_n(h)}
\ge \frac{\lambda(1-\eta)}{\sqrt{1+\eta}}-\eta
\ge\lambda-3\eta,
\qquad
\frac{\mathcal A_h(r_n;B)}{C_n(h)}\le\frac1{1-\eta}.
$$

Therefore

$$
\frac{M}{\mathcal A_h(r_n;B)}
\ge(\lambda-3\eta)(1-\eta)
\ge\lambda-4\eta>c_0.
\tag{D.39}
$$

The two events together have probability at least $1-\delta$. Equations (D.36) and (D.38) prove (D.4), for example with their larger constant as $C_{\rm up}$ after accounting for an integer sample count. All conditions are met by first choosing $\epsilon_0$ positive and small, then a finite $n_0$; none depends on the unknown law or on the subsequently selected $\tau$.

For clarity, one admissible parameter-selection order is to choose the constants in (D.26), put $K=384/c_0$, and take $\epsilon_0\le\min(1/4,\eta^2/100,(1-a)/(4K))$. Then choose a single sufficiently large $n_0$ making both $(b/a) q^2 \Delta_n^G/L_n^G$ and $q^2 \Delta_n^G/(c_0 L_n^G)$ at most $\epsilon_0$, as well as the other displayed tail, envelope, positivity, degree, and small-error conditions. Equation (D.8) then has $\beta\le2\sqrt{3\epsilon_0}+3\epsilon_0<\eta$. Every required quantity tends in the asserted direction, so this common $n_0$ exists. The sampling upper bound can use the larger of the constants in (D.36) and (D.38), independent of $n,\tau,B$.

# Part III. Interpretation and scope

## I1. What the two experiments distinguish

Fix the known spectral envelope, a relative valuation accuracy $0<\varepsilon\le\min\{\kappa/8,1/32\}$ as in Part I, failure probability $0<\delta<1/4$, and source-performance fraction $0< c_0<1$. At the exact ratio $r=1/n$, the preceding theorems give
$$
N_{\rm val}(n)\asymp e^{2tn^2},\qquad
N_{\rm design}(n,0)\asymp e^{2t(n+1)^2},
$$
and therefore
$$
\frac{N_{\rm design}(n,0)}{N_{\rm val}(n)}\asymp e^{4tn+2t}. \tag{I.1}
$$
The constants depend on fixed confidence, target precision, source-performance fraction and envelope parameters. This is not an equality of actual finite laboratory sample counts. The two experiments have the same data access and noise class. Valuation means estimating a nonlinear supremum over all sources. Design means returning a source whose true response is both feasible and a fixed fraction of that same target's optimum.

The difference is caused by a deterministic obstruction, rather than by a particular plug-in estimator. A nearly optimal feasible output must be close to an extremal nonnegative trigonometric polynomial. The $n$ nonmaximizing points of its translated $(n+1)$-point grid have a small total slack controlled by the first omitted frequency. The maximizing grid point is excluded from that slack sum. A change in the noise's $n$th coefficient of order $H_{n+1}$ makes the sets of successful designs disjoint, even though it hardly changes the optimum itself. The constructive upper bound uses the $n+1$st source harmonic to supply exactly this missing slack. Randomization, phases and arbitrary higher-frequency tails are allowed in the converse.

## I2. Finite tolerances

For $r_n=1/n+\tau$ with $0\le n^2\tau\le\varepsilon_0$, design has sample scale
$$
[H_{n+1}+\tau n^2H_n]^{-2}.
$$
The three resulting regimes are:

| Tolerance regime | Design sample scale, up to fixed constants |
|---|---|
| $\tau n^2\ll e^{-t(2n+1)}$ | $e^{2t(n+1)^2}$ |
| $e^{-t(2n+1)}\ll\tau n^2\ll1$ | $e^{2tn^2}/(\tau n^2)^2$ |
| $\tau n^2=s$, fixed $0< s\le\varepsilon_0$ | $e^{2tn^2}$ |

The crossover is $\tau_{\rm crit}=e^{-t(2n+1)}/n^2$. Thus an allowance of order $1/n^2$ removes the extra exponential factor. The mathematical boundary effect should not be represented as the cost of every finite-precision physical specification.

For the standard efficiency $\eta(r)=(1-r)/(1+r)$, the exact efficiency change is
$$
\eta(1/n)-\eta(1/n+\tau)
=\frac{2\tau}{(1+1/n)(1+1/n+\tau)}. \tag{I.2}
$$
The expression is approximately $2\tau$ when $n\to\infty$ in the theorem's tolerance range. This conversion permits an efficiency specification to be expressed in the ratio used by the proof without confusing the two tolerances.

The valuation theorem was proved at $r=1/n$. Equation (I.1) compares the two tasks at that exact common target. The tolerance theorem compares design with the optimum at its own relaxed target; no separate sharp valuation theorem for every relaxed target is claimed here.

## I3. Data-processing scope

Suppose a calibration protocol produces its entire transcript from $N$ iid offsets and auxiliary randomness by a Markov kernel independent of the unknown phase law. This includes adaptive choices of a trial probe when its response is a known function of the current offset, the chosen probe and law-independent measurement noise. The kernel may depend on the algorithm and on the known envelope, but not directly on the unknown law. Total variation cannot increase under this map: for a bounded test function between zero and one, integrating it through the kernel produces another such function on the original sample space. The two-point lower bounds therefore remain valid for that protocol.

This statement does not include a coherent collective query, a sensor with a different law-dependent response, observations of an endogenous phase process, or access to an additional unknown-law-dependent resource. Direct offset observations give an information upper benchmark. The constructive design procedure is proved for that benchmark, not for every weaker sensor.

## I4. Prior knowledge matters

The class assumes known $t$ and known bounds at every Fourier frequency. It includes non-Gaussian, smooth positive alternatives whose lower Fourier coefficients agree exactly. Neither a measured variance, finitely many exact Fourier moments nor a finite-sample closeness diagnostic establishes the full envelope. Part IV's equal-variance and total-variation counterexamples remain relevant and are preserved.

If the complete noise law is known, no calibration sample is needed. If the law is restricted a priori to an exactly Gaussian parameter family, the single-harmonic alternatives used in both minimax converses are not available. The exponential lower bounds proved here cannot be transferred to that smaller experiment without a new argument. In particular the results are not an assertion that estimating a Gaussian variance requires exponentially many observations.

Unknown $t$, asymmetric phase laws, long-range dependent offsets, adaptive stopping, quantized phase readings and finite-precision implementation are outside the present rate theorem. None is silently treated as a corollary. The concentration proof assumes exact real arithmetic; a certified implementation must include rounding and measurement margins in addition to statistical uncertainty.

## I5. Physical and mathematical comparison

Josephson interferometer theory supplies concrete ways to obtain nonsinusoidal current-phase relations, while microscopic thermal-fluctuation work derives Gaussian harmonic attenuation under a self-consistent model. Those physical conclusions are prior art. Here the offset law is external and independent and the source budget is a mean square over phase. Current extrema after averaging are distinct from current-biased switching, activation barriers, stability of internal circuit phases and net electrical power. The theorem applies to the precise functional design task described in the model; no manufacture, measured device improvement or universal circuit-cost bound is claimed.

Unknown-error circular deconvolution and auxiliary-noise confidence inference already use empirical Fourier coefficients and exploit high-frequency information limits [N1,N2]. Expected-constraint sample-average approximation already couples objective and feasibility errors through regularity assumptions [N4]. Strict-feasibility sample complexity can exceed relaxed-feasibility complexity through a Slater-margin factor [N3]. The public abstract of a recent preprint also distinguishes learning an optimal value from recovering feasibility in infinite-dimensional constrained learning [N5]; its full text was not obtained, so no theorem-level equivalence or separation from that paper is asserted. These general principles are not claimed as new.

The specific increment is a matching solution of an infinite-dimensional, all-phase constrained design problem: the relevant information scale is the next harmonic, rather than the harmonic governing the value, and its interpolation under a finite tolerance is explicit. The proof identifies the required feasible margin from extremal Fourier geometry, proves a converse for every source-selection procedure in the class, and constructs a finite-harmonic source achieving it. The inherited prefactor theorem alone, or a generic concentration bound alone, does not establish this conclusion. This comparison is limited to the stated primary sources.

## I6. Bibliographic additions

- [N1] Jan Johannes and Maik Schwarz. *Adaptive circular deconvolution by model selection under unknown error distribution*. Bernoulli 19(5A), 1576-1611 (2013). DOI: [10.3150/12-BEJ422](https://doi.org/10.3150/12-BEJ422). [Author/reprint v3](https://arxiv.org/pdf/0912.1207).
- [N2] Kengo Kato and Yuya Sasaki. *Uniform confidence bands in deconvolution with unknown error distribution*. Journal of Econometrics 207(1), 129-161 (2018). DOI: [10.1016/j.jeconom.2018.07.001](https://doi.org/10.1016/j.jeconom.2018.07.001). The directly inspected [author text](https://sticerd.lse.ac.uk/seminarpapers/em200916.pdf) is the September 2016 version; it is distinguished from the journal metadata.
- [N3] Sharan Vaswani, Lin F. Yang and Csaba Szepesvari. *Near-Optimal Sample Complexity Bounds for Constrained MDPs*. Advances in Neural Information Processing Systems 35 (2022). [Official conference paper](https://proceedings.neurips.cc/paper_files/paper/2022/file/14a5ebc9cd2e507cd811df78c15bf5d7-Paper-Conference.pdf). The strict/relaxed feasibility definitions, Theorems 3 and 8, and lower-bound discussion in Section 7 are the relevant comparison.
- [N4] Roberto I. Oliveira and Philip Thompson. *Sample average approximation with heavier tails I: non-asymptotic bounds with weak assumptions and stochastic constraints*. Mathematical Programming 199, 1-48 (2023). DOI: [10.1007/s10107-022-01810-x](https://doi.org/10.1007/s10107-022-01810-x). [Author v5](https://arxiv.org/pdf/1705.00822). The model in equations (1)-(4) and the localized Slater/regularity discussion are the inspected scope; no identity with the present nonlinear Fourier problem is asserted.
- [N5] Herlock SeyedAbolfazl Rahimi, Spyridon Pougkakiotis and Dionysis Kalogerias. *Constrained Learning with Universally Learnable Concept Classes*. [arXiv:2608.08414](https://arxiv.org/abs/2608.08414) (2026). The official abstract was retrieved through the arXiv search index; the [author's publication list](https://www.dkalogerias.org/publications/) confirms the title and August 2026 date. Full text was unavailable in this check. Only an abstract-level comparison is made; no conclusion about equivalence of the precise theorems is asserted.

The bibliography in Part IV supplies the physical references, classical factorization and the earlier source-budget theorem. Its sources and their access limitations are retained separately, rather than represented as newly retrieved final journal versions.

# Part IV. Deterministic current limits and complete proofs

## Deterministic results at a glance

We study the extrema of a current-phase relation after an independently imposed random phase offset has been averaged out. A mean-zero source current has root-mean-square norm at most $B$, and its $k$-th Fourier harmonic is multiplied by $h_k>0$. Let $\mathcal A_h(r;B)$ be the largest positive output peak subject to a reverse-to-forward peak ratio at most $r$. If $-\log h_k\sim tk^\alpha$, with fixed $t,\alpha>0$, we prove
$$
\lim_{r\downarrow0}r^\alpha\log\frac{B}{\mathcal A_h(r;B)}=t.
$$
A finite phase-grid identity gives a universal upper certificate, and inverse-filtered Fejér profiles give matching constructions. For Gaussian offsets, $h_k=e^{-tk^2}$, we further prove the multiplicative asymptotic
$$
\mathcal A_t(1/n;B)\sim
\frac{B\,n(n+1)}{\sqrt2}e^{-tn^2}
$$
and explicit finite-$n$ error bounds. Every output retaining a fixed fraction of the constructive current approaches the normalized Fejér profile uniformly. Every asymptotically optimal source concentrates its $L^2$ budget in the $n$-th harmonic. The explicit sources have peak-to-RMS ratio tending to $\sqrt2$.

These conclusions depend on the phase distribution beyond its variance. Smooth mixtures with the same variance and arbitrarily small total-variation distance from a Gaussian can have a different sharp exponent. An arbitrarily small unsmeared component permits nonvanishing output at arbitrarily high asymmetry, even with a bounded source peak. Supporting results include the exact finite-degree endpoint optimum and an independent two-branch $H^1$ roughness frontier. All results concern averaged static CPR extrema; they do not identify them with stochastic switching currents or solve a self-consistent thermal phase model.

## 1. Physical question and relation to prior work

A Josephson current-phase relation (CPR) can have different positive and negative extrema when its harmonics interfere with suitable phases. Supercurrent interferometers provide concrete mechanisms for this effect [S1]. Higher Josephson harmonics are also experimentally relevant in tunnel-junction circuits [S5]. The question here is conditional and quantitative: after a specified independent phase uncertainty attenuates those harmonics, how much forward current can remain at a prescribed high asymmetry if the source CPR has a fixed RMS-current budget?

The observable is defined by averaging the CPR at each commanded phase and then taking its extrema. An idealized measurement interpretation is a phase-controlled protocol in which the actual phase in each trial is the commanded phase plus an independently sampled external offset, while the underlying CPR remains fixed. Averaging the measured static current at each commanded phase produces the function studied below. This is a model specification, not a claim that any cited experiment implements that protocol.

Three distinctions are essential. First, extrema of the averaged CPR are different observables from averaged switching currents or escape thresholds in a current sweep. Second, the offset law is fixed externally; it does not depend on the optimized CPR, bias, or junction state. Third, the budget is a mean square over phase, measured in current squared. It is not electrical power, dissipated energy, junction area, or a junction-count constraint.

Haenel and Can [S2] construct a consecutive-harmonic family with efficiency $(n-1)/(n+1)$, and the discussion after their Eq. (15) reports small-$n$ numerical optimality checks. The finite-degree theorem in Section 6 proves coefficient-and-phase optimality within that specified degree class. The Fejér extremizing family and the underlying classical inequality are not introduced here. Highest harmonic degree must not be identified with the number of junctions or the number of nonzero Fourier coefficients. Hosur [S3, Appendix B.1] gives a finite-harmonic obstruction using a Remez inequality and additional sign-support information. Our degree bound uses zero mean directly; no pointwise domination of every support-informed bound is asserted.

Gaussian harmonic attenuation also has direct prior work. Yang et al. [S6, Eq. (10) and supplemental Eq. (S28)] obtain the factor
$\exp[-k^2\langle\delta\phi^2\rangle/2]$. Their fluctuation variance is determined through collective modes and self-consistency, including their Eq. (15). Seleznev and Fominov [S4] study capacitance and thermal fluctuations within RCSJ dynamics. The present problem fixes an external averaging map and optimizes over all permitted source CPRs. It neither introduces the Gaussian attenuation mechanism nor substitutes for those dynamical or microscopic theories.

The relevant mathematics includes nonnegative trigonometric polynomials and spectral factorization. We state and prove the scalar Fejér–Riesz fact needed here; [S7, p. 2] gives a modern account and its classical attribution. Belov [S8] studies a minimum-constant-term problem under coefficient lower bounds, monotonicity, and a prescribed coefficient sum. Those constraints differ from the weighted Fourier square sum imposed here. Vasilchenkova and Danchenko [S9] use real amplitude and phase transformations to extract harmonics and derive Fejér-type bounds. Thus phase-shift filtering itself is an established technique. The object studied below is the full source-budget optimization, its asymptotic scale, and the structure of its near-optimal solutions. These comparisons do not establish global priority.

## 2. Model, normalization, and scope

Let $\mathbb T=\mathbb R/(2\pi\mathbb Z)$, equipped with normalized measure $d\mu(\theta)=d\theta/(2\pi)$. For a real source $g\in L^2(\mathbb T)$, use
$$
\widehat g(k)=\int_{\mathbb T}g(\theta)e^{-ik\theta}\,d\mu(\theta),
\qquad
\|g\|_2^2=\sum_{k\in\mathbb Z}|\widehat g(k)|^2.                \tag{2.1}
$$
The source constraints are
$$
\widehat g(0)=0,\qquad \|g\|_2\le B,\qquad B>0.                \tag{2.2}
$$

Let $h_k$ be finite and strictly positive for every integer $k\ge1$, and set $h_{-k}=h_k$. Define
$$
T_hg(\theta)=
\sum_{k\ne0}h_{|k|}\widehat g(k)e^{ik\theta}.                 \tag{2.3}
$$
Except in the explicitly separated finite-polynomial examples of Section 5, the multiplier hypothesis is
$$
\frac{-\log h_k}{k^\alpha}\longrightarrow t,
\qquad \alpha>0,\quad t>0.                                  \tag{H}
$$
No monotonicity is assumed. Changes at finitely many indices are permitted as long as the multipliers remain finite and strictly positive.

Hypothesis (H) implies $\sum_{k\ge1}k^{2s}h_k^2<\infty$ for every nonnegative integer $s$. For example, eventually $h_k\le e^{-(t/2)k^\alpha}$, whose square dominates any polynomial factor in the summability test. Cauchy–Schwarz then makes (2.3), together with every differentiated series, uniformly convergent. Its output $f=T_hg$ is therefore real, smooth, and mean zero.

For a nonzero continuous mean-zero function $f$, write
$$
M(f)=\max_{\mathbb T}f>0,\qquad
m(f)=-\min_{\mathbb T}f>0.
$$
For the orientation $M\ge m$, define
$$
r(f)=\frac{m(f)}{M(f)},\qquad
\eta(f)=\frac{M(f)-m(f)}{M(f)+m(f)}
       =\frac{1-r(f)}{1+r(f)}.                              \tag{2.4}
$$
For $0< r\le1$, the useful-current optimum is
$$
\mathcal A_h(r;B)=
\sup\left\{
M(T_hg):
\begin{array}{l}
g\in L^2(\mathbb T;\mathbb R),\ \widehat g(0)=0,\ \|g\|_2\le B,\\
T_hg\ne0,\quad m(T_hg)\le rM(T_hg)
\end{array}
\right\}.                                                  \tag{2.5}
$$
Thus $r$ is an upper bound on the actual ratio, and the efficiency is at least $(1-r)/(1+r)$. Equality of the ratio is not imposed. Scaling immediately gives
$$
\mathcal A_h(r;B)=B\,\mathcal A_h(r;1).                       \tag{2.6}
$$

### 2.1 When the multiplier represents phase uncertainty

For an independent phase offset $\xi$,
$$
f(\theta)=\mathbb E[g(\theta+\xi)]
$$
is convolution on the circle, with multiplier
$h_k=\mathbb E[e^{ik\xi}]$. For an $L^2$ source this identity is understood as the continuous representative supplied by (2.3), whenever (H) holds. A symmetric phase law gives real multipliers, but strict positivity and (H) remain additional hypotheses.

If the real offset before wrapping is Gaussian with mean zero and variance $\sigma^2=2t$, its integer characteristic function gives
$$
h_k=e^{-tk^2}.                                              \tag{2.7}
$$
Reduction modulo $2\pi$ does not change these Fourier moments. Throughout this paper, $\sigma^2$ refers to the variance **before wrapping**, not the variance of a chosen branch of the circular angle. The notation $T_t$ and $\mathcal A_t$ denotes this Gaussian specialization.

The general theorem for all $\alpha>0$ is a multiplier theorem. It does not claim that every positive sequence satisfying (H) is the characteristic function of a probability distribution.

## 3. A universal logarithmic current law

For every integer $q\ge1$, define
$$
L_q(h)=\left(2\sum_{\ell=1}^\infty h_{q\ell}^2\right)^{1/2}.   \tag{3.1}
$$

**Theorem 3.1 — Phase-grid upper certificate.** If $1-(q-1)r>0$, then
$$
\boxed{\quad
\frac{\mathcal A_h(r;B)}B
\le\frac{qL_q(h)}{1-(q-1)r}.
\quad}                                                       \tag{3.2}
$$

*Proof.* For an admissible output $f$, choose $\theta_0$ at a maximum. Since $m(f)\le rM(f)$,
$$
\sum_{j=0}^{q-1}f\left(\theta_0+\frac{2\pi j}{q}\right)
\ge [1-(q-1)r]M(f).
$$
Uniform Fourier convergence permits summation over the finite grid. The geometric sum cancels all frequencies that are not multiples of $q$:
$$
\sum_{j=0}^{q-1}f\left(\theta_0+\frac{2\pi j}{q}\right)
=q\sum_{\ell\ne0}h_{q|\ell|}\widehat g(q\ell)e^{iq\ell\theta_0}.
$$
Cauchy–Schwarz and Parseval bound its absolute value by $qBL_q(h)$. The lower bound is positive, so division proves (3.2). $\square$

In particular, $q=1$ gives
$$
\mathcal A_h(r;B)\le
B\left(2\sum_{k\ge1}h_k^2\right)^{1/2}.                     \tag{3.3}
$$

To obtain a matching construction, introduce the Fejér kernel
$$
K_n(\theta)=\frac1{n+1}\left|\sum_{j=0}^n e^{ij\theta}\right|^2
=1+2\sum_{k=1}^n\left(1-\frac{k}{n+1}\right)\cos(k\theta).
                                                                    \tag{3.4}
$$
The squared modulus is nonnegative, its mean is one, and the triangle inequality gives $\max K_n=n+1$, attained at zero. At any nontrivial $(n+1)$-st root of unity the geometric sum vanishes, so $\min K_n=0$.

Set
$$
S_n(h)=2\sum_{k=1}^n
\left(1-\frac{k}{n+1}\right)^2h_k^{-2}.                       \tag{3.5}
$$

**Theorem 3.2 — Inverse-filtered Fejér construction.** For $n\ge1$, the source
$$
g_n(\theta)=
\frac{2B}{\sqrt{S_n(h)}}\sum_{k=1}^n
\left(1-\frac{k}{n+1}\right)h_k^{-1}\cos(k\theta)              \tag{3.6}
$$
has zero mean and norm exactly $B$. Its output is
$$
T_hg_n=\frac B{\sqrt{S_n(h)}}(K_n-1),
$$
with
$$
M_n=\frac{Bn}{\sqrt{S_n(h)}},\qquad
m_n=\frac B{\sqrt{S_n(h)}},\qquad
r(T_hg_n)=\frac1n.                                          \tag{3.7}
$$
Consequently, whenever $1/n\le r$,
$$
\boxed{\quad
\frac{\mathcal A_h(r;B)}B\ge\frac n{\sqrt{S_n(h)}}.
\quad}                                                       \tag{3.8}
$$

*Proof.* Orthogonality gives
$$
\|g_n\|_2^2=
\frac{2B^2}{S_n(h)}
\sum_{k=1}^n\left(1-\frac{k}{n+1}\right)^2h_k^{-2}=B^2.
$$
Multiplication by $h_k$ cancels the inverse factors in each harmonic. Equation (3.4) then gives the output and its extrema. $\square$

Equations (3.3) and (3.8) establish $0<\mathcal A_h(r;B)<\infty$ for every $r>0$. They also explain why phase uncertainty alone cannot impose a universal efficiency ceiling below one in this unrestricted CPR class: a finite inverse filter realizes each Fejér output, although its amplitude at a fixed source budget can become very small.

**Lemma 3.3 — Multiplier logarithms.** Under (H),
$$
\frac{\log(1/L_q(h))}{q^\alpha}\longrightarrow t,\qquad
\frac{\log\sqrt{S_n(h)}}{n^\alpha}\longrightarrow t.          \tag{3.9}
$$

*Proof.* The first summand gives $L_q\ge\sqrt2h_q$, so the first limit superior is at most $t$. For $0<\varepsilon< t/2$, eventually $h_k\le e^{-(t-\varepsilon)k^\alpha}$. For sufficiently large $q$, every $q\ell$ is in this range, and
$$
h_{q\ell}^2
\le e^{-2(t-2\varepsilon)q^\alpha}e^{-2\varepsilon\ell^\alpha}.
$$
The second factor is summable in $\ell$, so
$L_q\le C_\varepsilon e^{-(t-2\varepsilon)q^\alpha}$.
This gives a limit inferior at least $t-2\varepsilon$; let $\varepsilon\downarrow0$.

For the second limit, the term $k=n$ gives
$$
\sqrt{S_n(h)}\ge\frac{\sqrt2}{n+1}h_n^{-1}.
$$
Conversely, for each $\varepsilon>0$, the finitely many exceptional indices contribute a constant and the remaining inverse multipliers satisfy
$h_k^{-1}\le e^{(t+\varepsilon)k^\alpha}$. Hence
$$
S_n(h)\le C_\varepsilon+2n e^{2(t+\varepsilon)n^\alpha}.
$$
Use $\log n/n^\alpha\to0$, then let $\varepsilon\downarrow0$. $\square$

**Theorem 3.4 — Sharp useful-current logarithmic law.** Under (H), for every $B>0$,
$$
\boxed{\qquad
\lim_{r\downarrow0}r^\alpha
\log\frac{B}{\mathcal A_h(r;B)}=t.
\qquad}                                                      \tag{3.10}
$$

*Proof.* Fix $0<\varepsilon<1$ and choose
$$
q(r)=\left\lfloor\frac{1-\varepsilon}{r}\right\rfloor+1.
$$
Then $1-(q-1)r\ge\varepsilon$ and $rq\to1-\varepsilon$. Theorem 3.1 yields
$$
\log\frac B{\mathcal A_h(r;B)}
\ge\log\frac1{L_q(h)}-\log q+\log\varepsilon.
$$
After multiplication by $r^\alpha$, Lemma 3.3 gives a limit inferior at least $t(1-\varepsilon)^\alpha$. Let $\varepsilon\downarrow0$.

For the other direction, choose $n(r)=\lceil1/r\rceil$. Then $1/n\le r$ and $rn\to1$. Theorem 3.2 gives
$$
\log\frac B{\mathcal A_h(r;B)}
\le\log\sqrt{S_n(h)}-\log n.
$$
Multiplication by $r^\alpha$ and Lemma 3.3 give a limit superior at most $t$. $\square$

Only the asymptotic multiplier decay determines this rate. Nonzero changes at finitely many indices do not change it. Zero multipliers are excluded: a missing harmonic can obstruct the inverse-filtered construction.

**Proposition 3.5 — Attainment.** Under (H), the supremum in (2.5) is attained.

*Proof.* A maximizing sequence of sources has a weakly convergent subsequence in the real mean-zero $L^2$ ball. Each Fourier coefficient converges along that subsequence. The output tail beyond degree $N$ is uniformly bounded, independently of the source, by
$$
B\left(2\sum_{k>N}h_k^2\right)^{1/2}\longrightarrow0.
$$
Convergence of finite Fourier sums therefore implies uniform convergence of the outputs to the output of the weak limit. Their maxima and minima converge. The source norm bound and zero mean pass to the weak limit, while Theorem 3.2 makes the limiting positive peak nonzero. The ratio constraint passes to the uniform limit. $\square$

## 4. Gaussian current scale and optimizer structure

In this section $h_k=e^{-tk^2}$, with fixed $t>0$. Theorem 3.4 gives
$$
\lim_{r\downarrow0}r^2\log\frac B{\mathcal A_t(r;B)}=t.        \tag{4.1}
$$
In efficiency variables,
$$
\lim_{\eta\uparrow1}(1-\eta)^2
\log\frac B{\mathcal A_t((1-\eta)/(1+\eta);B)}
=4t=2\sigma^2.                                               \tag{4.2}
$$
These are fixed-noise limits.

### 4.1 Finite-parameter certificates

For each integer $q\ge1$ with $1-(q-1)r>0$, the phase-grid bound implies
$$
\frac{\mathcal A_t(r;B)}B
\le
\frac{\sqrt2\,q\,e^{-tq^2}}
{[1-(q-1)r]\sqrt{1-e^{-6tq^2}}}.                             \tag{4.3}
$$
Indeed, the ratio of consecutive terms in
$\sum_{\ell\ge1}e^{-2tq^2\ell^2}$
is at most $e^{-6tq^2}$. The constructive lower bound is
$$
\frac{\mathcal A_t(r;B)}B
\ge
\frac n{
\left[2\sum_{k=1}^n(1-k/(n+1))^2e^{2tk^2}\right]^{1/2}},
\qquad 1/n\le r.                                             \tag{4.4}
$$
Both inequalities hold at finite parameters. We next sharpen their multiplicative relation along $r=1/n$.

Define
$$
C_n=\frac{B\,n(n+1)}{\sqrt2}e^{-tn^2},\qquad
E_n=\sum_{j=1}^{n-1}(j+1)^2e^{-2t(2nj-j^2)},\qquad
L_n=\frac{C_n}{\sqrt{1+E_n}}.                                \tag{4.5}
$$
The empty sum is zero. Reindexing (3.5) with $j=n-k$ gives
$$
S_n(t)=\frac{2e^{2tn^2}}{(n+1)^2}(1+E_n),
$$
so $L_n$ is exactly the peak in Theorem 3.2. In particular
$\mathcal A_t(1/n;B)\ge L_n$.

For every source satisfying (2.2), the output tail after degree $n$ has norm at most
$$
\Delta_n=
B\left[
\frac{2e^{-2t(n+1)^2}}{1-e^{-2t(2n+3)}}
\right]^{1/2}.                                              \tag{4.6}
$$
This follows from Cauchy–Schwarz and a geometric majorant for
$2\sum_{k>n}e^{-2tk^2}$. Its successive-term ratio is at most $e^{-2t(2n+3)}$.

Two estimates used below are
$$
0\le E_n\le n^3e^{-2t(2n-1)}\longrightarrow0,                 \tag{4.7}
$$
$$
\frac{\Delta_n}{L_n}
=
\frac{2\sqrt{1+E_n}\,e^{-t(2n+1)}}
{n(n+1)\sqrt{1-e^{-2t(2n+3)}}}.                             \tag{4.8}
$$
For (4.7), note $2nj-j^2\ge2n-1$ for $1\le j\le n-1$, and bound the sum of weights by $n^3$.

### 4.2 Classical factorization and its quantitative consequence

**Lemma 4.1 — Scalar Fejér–Riesz factorization.** Every nonnegative real trigonometric polynomial $P$ of degree at most $n$ has a representation
$$
P(\theta)=\left|\sum_{j=0}^n a_je^{ij\theta}\right|^2.        \tag{4.9}
$$
Its mean is $\sum_{j=0}^n|a_j|^2$.

*Proof of the classical fact.* The zero and constant cases are immediate. Otherwise let $d\le n$ be the actual degree and write $Q(z)=z^dP(z)$ using the Laurent polynomial of $P$. Its constant and leading coefficients are nonzero. Reality on the circle implies
$Q(z)=z^{2d}\overline{Q(1/\overline z)}$.
Thus roots off the circle occur in reciprocal conjugate pairs, with matching multiplicities. A root on the circle has even multiplicity because $P\ge0$ there. Select one root from each off-circle pair and half the multiplicity at each circle root, obtaining a polynomial $p$ of degree $d$. Its reversed conjugate polynomial $p^*(z)=z^d\overline{p(1/\overline z)}$ supplies the remaining roots. Hence $Q=cpp^*$. On the circle this reads $P=c|p|^2$, and positivity at a nonzero point gives $c>0$. Absorb $\sqrt c$ into $p$, append zero coefficients to degree $n$, and apply Parseval for the mean. $\square$

This is the classical theorem, with the root-pairing argument recorded in [S7]; it is not a new factorization result.

**Lemma 4.2 — Quantitative near-Fejér spectral factor.** Let $f=T_tg$ satisfy the source budget, let $M=\max f>0$, and assume $\min f\ge-M/n$. Translate the phase so $f(0)=M$. Write $f=p_n+R_n$, where $p_n$ is its degree-$n$ Fourier truncation, and put
$$
d=\Delta_n/M,\qquad a=M/n+\Delta_n,\qquad P=p_n+a.
$$
Then $P\ge0$, has mean $a$, and satisfies $P(0)\ge M(1+1/n)$. It admits
$$
P(\theta)=a\left|\sum_{j=0}^n v_je^{ij\theta}\right|^2,
\qquad \sum_{j=0}^n|v_j|^2=1.                               \tag{4.10}
$$
For $u=(1,\ldots,1)/\sqrt{n+1}$, a global phase of $v$ can be chosen such that
$$
\|v-u\|_2\le\varepsilon:=\sqrt{2nd},                         \tag{4.11}
$$
and
$$
\left|(n+1)v_n\overline{v_0}-1\right|
\le\kappa(d):=
\sqrt{2(n+1)}\,\varepsilon+\frac{n+1}{2}\varepsilon^2.        \tag{4.12}
$$

*Proof.* Since $\|R_n\|_\infty\le\Delta_n$,
$$
P=f-R_n+M/n+\Delta_n\ge0,
\qquad
P(0)\ge M-\Delta_n+M/n+\Delta_n.
$$
Lemma 4.1 gives (4.10). Consequently
$$
|\langle v,u\rangle|^2
=\frac{P(0)}{a(n+1)}
\ge\frac1{1+nd}.
$$
Choose the global phase to make $\langle v,u\rangle$ real and nonnegative. Then
$$
\|v-u\|_2^2
=2-2\langle v,u\rangle
\le2\left(1-\frac1{\sqrt{1+nd}}\right)\le2nd.
$$
Writing $w=v-u$, the endpoint product satisfies
$$
\left|v_n\overline{v_0}-\frac1{n+1}\right|
\le
\frac{|w_n|+|w_0|}{\sqrt{n+1}}+|w_nw_0|
\le\sqrt{\frac2{n+1}}\|w\|_2+\frac{\|w\|_2^2}{2}.
$$
This proves (4.12). $\square$

Appending zero coefficients makes the argument valid even when $P$ has actual degree below $n$. Positivity of $P(0)$ permits the stated global-phase normalization; uniqueness of the spectral factor is not required.

### 4.3 Prefactor and finite-$n$ error bounds

Set
$$
\varepsilon_n=\sqrt{\frac{2n\Delta_n}{L_n}},\qquad
\kappa_n=
\sqrt{2(n+1)}\,\varepsilon_n+\frac{n+1}{2}\varepsilon_n^2.     \tag{4.13}
$$

**Theorem 4.3 — Gaussian prefactor and explicit sandwich.** If $\kappa_n<1$, then
$$
\boxed{\qquad
\frac{C_n}{\sqrt{1+E_n}}
\le\mathcal A_t(1/n;B)
\le\frac{C_n}{1-\kappa_n}.
\qquad}                                                     \tag{4.14}
$$
In particular, for each fixed $t>0$,
$$
\boxed{\quad
\mathcal A_t(1/n;B)\sim
\frac{B\,n(n+1)}{\sqrt2}e^{-tn^2}.
\quad}                                                       \tag{4.15}
$$

*Proof.* The lower bound is the exact construction. For any admissible output with peak $M< L_n$, the upper bound follows immediately from $L_n\le C_n$. If $M\ge L_n$, apply Lemma 4.2. Now $d\le\Delta_n/L_n$, so $\kappa(d)\le\kappa_n$. The coefficient at frequency $n$ of $P$ is that of $f$:
$$
\widehat f(n)=a\,v_n\overline{v_0}.
$$
Thus
$$
|\widehat f(n)|
\ge\frac{a(1-\kappa_n)}{n+1}
\ge\frac{M(1-\kappa_n)}{n(n+1)}.
$$
Reality and Parseval yield
$$
B^2\ge\|g\|_2^2
\ge2|\widehat g(n)|^2
=2e^{2tn^2}|\widehat f(n)|^2.
$$
Solve for $M$, then take the supremum.

Equation (4.8) gives
$\varepsilon_n=O_t(n^{-1/2}e^{-tn})$ and
$\kappa_n=O_t(e^{-tn})$. Together with $E_n\to0$, this proves (4.15). $\square$

The finite-$n$ condition $\kappa_n<1$ is required for the prefactor upper certificate. When it fails, (4.3) remains available. The asymptotic fixes $t$ and restricts $r$ to $1/n$; an algebraic prefactor at every real $r\downarrow0$ is not asserted.

### 4.4 Rigidity of outputs and sources

**Theorem 4.4 — Uniform output rigidity.** Fix $c>0$. For a sequence of admissible outputs with $r(f_n)\le1/n$ and $M_n:=M(f_n)\ge cL_n$, choose a maximum point $\theta_n$. Put $d_n=\Delta_n/M_n$ and $\varepsilon=\sqrt{2nd_n}$. Then
$$
\left\|
\frac{f_n}{M_n}
-\frac{K_n(\,\cdot-\theta_n)-1}{n}
\right\|_\infty
\le
2(n+1)(1/n+d_n)\varepsilon+(n+1)d_n
\longrightarrow0.                                         \tag{4.16}
$$

*Proof.* Translate $\theta_n$ to zero and use Lemma 4.2. At each phase, the coefficient vectors $v,u$ give polynomials of modulus at most $\sqrt{n+1}$, and their difference has modulus at most $\sqrt{n+1}\varepsilon$. Therefore
$$
\|P-aK_n\|_\infty\le2a(n+1)\varepsilon.
$$
Since $a/M_n=1/n+d_n$ and $\|K_n-1\|_\infty=n$,
$$
\frac{f_n}{M_n}-\frac{K_n-1}{n}
=\frac{P-aK_n}{M_n}+d_n(K_n-1)+\frac{R_n}{M_n}.
$$
The tail bound proves (4.16). Its right side tends to zero by (4.8) and the assumed lower bound on $M_n$. $\square$

**Corollary 4.5 — Source harmonic concentration.** If moreover
$$
M_n/\mathcal A_t(1/n;B)\longrightarrow1,
$$
then
$$
\left\|
\frac{g_n}{B}-\sqrt2\cos[n(\,\cdot-\theta_n)]
\right\|_2\longrightarrow0.                                \tag{4.17}
$$

*Proof.* Theorem 4.3 gives $M_n/C_n\to1$, and eventually $M_n\ge L_n/2$, so Theorem 4.4 applies. With the maximum translated to zero, the complex estimate (4.12) yields
$$
\frac{n(n+1)\widehat f_n(n)}{M_n}
=(1+nd_n)(n+1)v_n\overline{v_0}\longrightarrow1.
$$
Consequently
$$
\frac{\widehat g_n(n)}B
=\frac{e^{tn^2}\widehat f_n(n)}B\longrightarrow\frac1{\sqrt2}.
$$
The unit-norm function $w_n=\sqrt2\cos(n\theta)$ satisfies
$$
\left\|\frac{g_n}B-w_n\right\|_2^2
\le2-2\sqrt2\,\operatorname{Re}\frac{\widehat g_n(n)}B
\longrightarrow0.
$$
Undo the translation. $\square$

This source concentration is compatible with an asymmetric normalized output: the output peak is exponentially small, and lower source harmonics with vanishing norm are attenuated much less. They remain significant after division by that output peak. The $L^2$ conclusion does not impose a uniform peak bound on every near-optimal source.

### 4.5 Peak control for the explicit sources

For the Gaussian source in Theorem 3.2, define
$$
D_n=\sum_{j=1}^{n-1}(j+1)e^{-t(2nj-j^2)}.
$$
Reindexing its harmonics gives
$$
\frac{g_n(\theta)}B
=
\frac{\sqrt2}{\sqrt{1+E_n}}
\left[
\cos(n\theta)+
\sum_{j=1}^{n-1}(j+1)e^{-t(2nj-j^2)}
\cos((n-j)\theta)
\right].                                                   \tag{4.18}
$$
All coefficients are positive, so the triangle inequality is attained at zero:
$$
\boxed{\quad
\frac{\|g_n\|_\infty}{B}
=\frac{\sqrt2(1+D_n)}{\sqrt{1+E_n}}\longrightarrow\sqrt2.
\quad}                                                       \tag{4.19}
$$
Indeed $D_n\le n^2e^{-t(2n-1)}\to0$; equation (4.18) even gives uniform convergence of $g_n/B-\sqrt2\cos(n\theta)$ to zero.

Thus the matching construction uses increasingly high harmonic order, not an unbounded source peak at fixed RMS. Every constructed source is an analytic trigonometric polynomial. This fact does not establish its realization in a particular superconducting circuit.

### 4.6 Finite illustrative values and reproducibility

For $t=0.02$, the pre-wrapping standard deviation is $0.2$ radians. The following entries are rounded evaluations of the explicit lower expression and a universal upper expression, normalized by $B$. The target is $r=1/n$.

| $n$ | Target $\eta=(n-1)/(n+1)$ | Evaluated lower expression | Evaluated upper expression |
|---:|---:|---:|---:|
| 20 | $19/21$ | $0.06181134336$ | $0.1897663192$ |
| 40 | $39/41$ | $1.346864870\times10^{-11}$ | $2.865573548\times10^{-11}$ |

These rows are high-precision evaluations, not interval-certified decimal endpoints and not experimental data. Their source is the accompanying [finite-parameter result file](reproduction/finite_parameter_bounds.json). The upper expression is the minimum of the evaluated phase-grid candidates and, when its condition holds, the upper expression in (4.14). Numerical sampling is not used to prove a universal bound.

The accompanying [reproduction program](reproduction/verify_resource_bounds.py) also treats $t=\log2$, where $h_k=2^{-k^2}$. It records [24 finite cases](reproduction/exact_certificates.json) using exact rational expressions for squared bounds and rational upper enclosures of square roots. Those exact fractions have a different status from their rounded decimal displays. Arithmetic checks verify finite evaluations and normalization; the proofs above supply the quantifiers over all admissible CPRs.

![Finite-current bounds and normalized Fejér output profiles](figures/resource_frontier.png)

*Figure 1.* Evaluations of the analytic bounds at three fixed noise strengths, and normalized constructive output profiles. The left panel is clipped below $\log_{10}(\mathcal A/B)=-100$; the complete numerical values remain in the result file. The right panel displays sampled curves, whose exact extrema follow from (3.4), not from the phase sampling.

## 5. The noise law cannot be reduced to its variance

Write $G_u=\mathcal N(0,2u)$ on the real line and wrap it modulo $2\pi$ for use as a phase law. Define total-variation distance by
$d_{\mathrm{TV}}(\mu,\nu)=\sup_A|\mu(A)-\nu(A)|$.
All variance statements in this section concern the real law before wrapping.

**Theorem 5.1 — Equal-variance distributional instability.** Fix $0< s< t$. For $0<\epsilon<1$, let
$$
v_\epsilon=\frac{t-\epsilon s}{1-\epsilon},\qquad
\mu_\epsilon=\epsilon G_s+(1-\epsilon)G_{v_\epsilon}.         \tag{5.1}
$$
Each law is centered, smooth, and has variance exactly $2t$. Moreover
$d_{\mathrm{TV}}(\mu_\epsilon,G_t)\to0$ as $\epsilon\downarrow0$, including after wrapping. Yet, for every fixed $\epsilon>0$, its multipliers obey
$$
h_k^{(\epsilon)}
=\epsilon e^{-sk^2}+(1-\epsilon)e^{-v_\epsilon k^2},
\qquad
\lim_{k\to\infty}\frac{-\log h_k^{(\epsilon)}}{k^2}=s,          \tag{5.2}
$$
and hence
$$
\lim_{r\downarrow0}r^2
\log\frac B{\mathcal A_{h^{(\epsilon)}}(r;B)}=s.              \tag{5.3}
$$

*Proof.* The variance identity is
$\epsilon s+(1-\epsilon)v_\epsilon=t$.
Also $v_\epsilon>t>s$ and $v_\epsilon\to t$. Convexity of total variation gives
$$
d_{\mathrm{TV}}(\mu_\epsilon,G_t)
\le\epsilon\,d_{\mathrm{TV}}(G_s,G_t)
 +(1-\epsilon)d_{\mathrm{TV}}(G_{v_\epsilon},G_t)\to0.
$$
Gaussian densities are continuous in their positive variance parameter in $L^1$, by dominated convergence on a compact neighborhood of $t$. Measurable pushforward cannot increase total variation, which proves the wrapped claim.

For fixed $\epsilon>0$,
$$
h_k^{(\epsilon)}
=\epsilon e^{-sk^2}
\left[1+\frac{1-\epsilon}{\epsilon}
e^{-(v_\epsilon-s)k^2}\right].
$$
Taking logarithms and dividing by $k^2$ gives (5.2), and Theorem 3.4 gives (5.3). $\square$

The order of limits is explicit: the mixture weight is fixed before taking the high-asymmetry limit. Variance and total-variation proximity alone therefore cannot certify the Gaussian sharp exponent.

**Proposition 5.2 — Unsmeared-component counterexample.** Let $0<\epsilon<1$ and
$$
\nu_\epsilon=(1-\epsilon)G_t+\epsilon\delta_0.
$$
Then $d_{\mathrm{TV}}(\nu_\epsilon,G_t)\le\epsilon$. For every $n\ge1$, there is a mean-zero trigonometric source with
$$
\|g_n\|_\infty\le B,\qquad \|g_n\|_2\le B,
$$
whose averaged output satisfies
$$
M(f_n)=\epsilon B,\qquad r(f_n)=1/n.                         \tag{5.4}
$$

*Proof.* Its multiplier is
$h_k=(1-\epsilon)e^{-tk^2}+\epsilon\ge\epsilon$.
Choose
$$
f_n=\frac{\epsilon B}{n}(K_n-1),\qquad
g_n(\theta)=\frac{2\epsilon B}{n}
\sum_{k=1}^n\left(1-\frac{k}{n+1}\right)h_k^{-1}\cos(k\theta).
$$
The output extrema follow from (3.4). The multiplier lower bound gives
$$
\|g_n\|_\infty
\le\frac{2B}{n}\sum_{k=1}^n
\left(1-\frac{k}{n+1}\right)=B,
$$
and $\|g_n\|_2\le\|g_n\|_\infty$ for normalized phase measure. The total-variation bound follows directly from the mixture. $\square$

This first atomic law has variance $2(1-\epsilon)t$. To match variance exactly, use
$$
\widetilde\nu_\epsilon
=(1-\epsilon)G_{t/(1-\epsilon)}+\epsilon\delta_0.
$$
It has variance $2t$, converges to $G_t$ in total variation, and still has all multipliers at least $\epsilon$. The proof of (5.4) is unchanged.

These atomic multipliers are not square summable and do not satisfy (H). Accordingly, Proposition 5.2 uses only finite polynomial sources and does not invoke a continuous-output theorem for all $L^2$ sources. The counterexamples delimit the assumption on the full phase law; they do not contradict the Gaussian theorem.

Fixed bounded CPRs retain ordinary total-variation continuity:
$$
\|T_\mu g-T_\nu g\|_\infty
\le2\|g\|_\infty\,d_{\mathrm{TV}}(\mu,\nu).
$$
This follows by applying the total-variation integral bound to each translate of $g$. In Proposition 5.2 the retained current $\epsilon B$ itself tends to zero as $\epsilon\downarrow0$. The nonuniformity concerns the sharp high-asymmetry limit at each fixed positive mixture weight; it is not a discontinuity assertion for a fixed-bandwidth response or a claim that finite measurements have no value.

## 6. Exact finite-degree endpoints

The next statements concern a highest harmonic degree, independently of how many circuit components generate it.

**Theorem 6.1 — Finite-degree Fejér bound and equality.** Let $n\ge1$ be an integer and let $p$ be a real mean-zero trigonometric polynomial of degree at most $n$, including $p=0$. Then
$$
\max p\le n(-\min p).                                       \tag{6.1}
$$
For nonzero $p$, equality holds precisely for
$$
p(\theta)=m[K_n(\theta-\theta_0)-1],\qquad m>0.               \tag{6.2}
$$
After choosing the orientation $M\ge m$, its efficiency is at most $(n-1)/(n+1)$.

*Proof.* The zero polynomial satisfies (6.1) directly. For a nonzero polynomial, sum its values over $n+1$ equally spaced phases beginning at a maximum. Every nonconstant Fourier harmonic cancels, so
$$
0=\sum_{j=0}^n p\left(\theta_0+\frac{2\pi j}{n+1}\right)
\ge M-nm.
$$
For equality, translate the maximum to zero and factor $P=p+m$ by Lemma 4.1. Write $P=|\sum_{j=0}^n a_je^{ij\theta}|^2$. Its mean is $m=\sum|a_j|^2$, while
$$
P(0)=M+m=(n+1)m.
$$
Equality in Cauchy–Schwarz for $|\sum a_j|^2\le(n+1)\sum|a_j|^2$ requires all $a_j$ equal. Thus $P=mK_n$. Formula (3.4) proves the converse, and (2.4) gives the efficiency bound. $\square$

This is a classical extremal fact applied to a CPR. It supplies the precise coefficient-and-phase endpoint corresponding to the consecutive-harmonic construction in [S2], without optimizing arbitrary circuit architectures.

**Corollary 6.2 — Truncation certificate, including a zero truncation.** Under (H), let
$$
\tau_N(h)=\left(2\sum_{k>N}h_k^2\right)^{1/2}.
$$
For integer $N\ge1$ with $Nr<1$,
$$
\frac{\mathcal A_h(r;B)}B
\le\frac{(N+1)\tau_N(h)}{1-Nr}.                             \tag{6.3}
$$

*Proof.* Write $f=p_N+R_N$, with
$\|R_N\|_\infty\le\delta:=B\tau_N(h)$.
Theorem 6.1 applies even when $p_N=0$, giving
$$
M(f)-\delta
\le\max p_N
\le N(-\min p_N)
\le N[m(f)+\delta].
$$
Use $m(f)\le rM(f)$ and divide by $1-Nr>0$. For $N=0$, the zero-mean truncation is zero and the separate elementary bound is $\|f\|_\infty\le B\tau_0(h)$. $\square$

For finite-degree sources it is enough to assume that $h_1,\ldots,h_n$ are finite and strictly positive; no tail hypothesis is needed. Denote by $\mathcal A_{h,\le n}$ the optimization with source degree at most $n$.

**Corollary 6.3 — Exact finite-degree budget endpoint.** At target $r=1/n$,
$$
\boxed{\quad
\mathcal A_{h,\le n}(1/n;B)
=\frac{Bn}{\sqrt{S_n(h)}}.
\quad}                                                       \tag{6.4}
$$
Every maximizing source is a phase translate of (3.6). For $0< r<1/n$, no nonzero source is feasible in this degree class.

*Proof.* Positive multipliers preserve the degree. At $r=1/n$, feasibility and (6.1) force equality, so the output is $a(K_n(\theta-\theta_0)-1)$ with $a>0$. Inverting its nonzero multipliers uniquely determines the source, whose squared norm is $a^2S_n(h)$. Its peak $na$ is therefore at most $Bn/\sqrt{S_n(h)}$, with equality exactly when the source uses the full budget. For $r<1/n$, feasibility contradicts (6.1). $\square$

For Gaussian multipliers the exact value in (6.4) is $L_n$. The unrestricted optimum can be larger at finite $n$, but Theorem 4.3 proves that the relative gain tends to zero at fixed $t$.

## 7. Interpretation and limitations

The main restriction is on **useful current at high static asymmetry**. Under a fixed Gaussian law and RMS source budget, asymmetry approaching one forces the retained peak toward zero at the sharp rate in Theorem 3.4. Along reciprocal ratios, Theorem 4.3 determines its multiplicative scale and Theorem 4.4 identifies the only asymptotically possible normalized output shape above a fixed fraction of that scale.

The source construction is analytic and has bounded peak-to-RMS ratio. Its challenge is increasingly high harmonic content and precise smaller components. Neither analytic admissibility nor bounded peak establishes fabrication within an available junction family. Bounds on channel transmission, inductance, microscopic free energy, junction count, phase resolution, or fabrication tolerance could shrink the admissible class and reduce the useful current further.

The external law is an equally substantive assumption. Section 5 shows that even equal variance and small total-variation distance are insufficient substitutes for its high-frequency Fourier decay. Therefore a variance measurement by itself does not justify the Gaussian high-efficiency cost. The theorem is conditional on a distribution or multiplier model, with the high-frequency assumption stated explicitly.

The following remain outside the results: self-consistent thermal fluctuations, current-biased escape and retrapping, phase slips, metastable branch selection, finite capacitance, magnetic feedback, missing Fourier modes, and a general joint limit $t\downarrow0$, $r\downarrow0$. We also do not solve the exact finite-parameter unrestricted envelope or the algebraic prefactor at nonreciprocal ratios.

All mathematical claims stated as theorems have proofs in this manuscript. Numerical evaluations supplement those proofs. The related-work comparison is bounded by the inspected sources and is not a global priority certification.

## Appendix A. An independent exact $H^1$ roughness frontier

The smoothing problem uses a source $L^2$ budget. A different mathematical quantity is the phase-derivative roughness
$$
E(f)=\int_{\mathbb T}|f'(\theta)|^2\,d\mu(\theta).
$$
It is not identified here with thermodynamic phase stiffness, dissipated energy, or a directly measured circuit resource. This appendix concerns the larger $H^1$ class, whose extremizers need not be analytic.

**Theorem A.1 — Exact-ratio $H^1$ frontier.** Let $f\in H^1(\mathbb T;\mathbb R)$ be nonzero and mean zero, choose $M\ge m$, and set the actual ratio $r=m/M\in(0,1]$. Then
$$
\frac{E(f)}{M^2}\ge\Phi(r),\qquad
\Phi(r)=
\begin{cases}
\dfrac{4(1+r)^3}{9\pi^2r},&0< r\le1/2,\\[5pt]
\dfrac{4(r^2-r+1)}{\pi^2},&1/2\le r\le1.
\end{cases}                                                \tag{A.1}
$$
Both branches are sharp. After fixing $M,r$, and orientation, the equality class is unique modulo phase translation.

*High-asymmetry branch.* Set $u=f+m\ge0$, $A=M+m$, and $Q=\int_{-\pi}^{\pi}u=2\pi m$, where this last integral is unnormalized. Cut the circle at a zero of $u$, and split it at a point where $u=A$. Write $Q_-,Q_+$ for the masses on its two sides, and $F_-,F_+$ for the corresponding unnormalized derivative energies. Both masses are positive. Absolute continuity and the chain rule give
$$
A^{3/2}=\frac32\left|\int\sqrt u\,u'\right|
\le\frac32\sqrt{Q_\pm F_\pm}.
$$
Hence
$$
\int_{-\pi}^{\pi}|u'|^2
\ge\frac{4A^3}{9}\left(\frac1{Q_-}+\frac1{Q_+}\right)
\ge\frac{16A^3}{9Q}.                                       \tag{A.2}
$$
Equality requires equal side masses and $u'=\pm c\sqrt u$ with constant $c$ on each side. Their constants agree because the masses and height agree. Solving gives, after translation,
$$
\frac{f(\theta)}M=
\begin{cases}
-r+(1+r)(1-|\theta|/a)^2,&|\theta|\le a,\\
-r,&a\le|\theta|\le\pi,
\end{cases}
\qquad a=\frac{3\pi r}{1+r}.                                \tag{A.3}
$$
Any zero portions contribute only the constant floor; no extra nonzero component is compatible with equality in the two Cauchy–Schwarz steps. The support fits on the circle precisely when $r\le1/2$. The mass is $2Aa/3=2\pi m$, and the unnormalized derivative energy is $8A^2/(3a)$. Dividing by $2\pi M^2$ proves the first branch and its equality classification.

*Low-asymmetry branch.* On the real mean-zero periodic $H^1$ space, use the inner product
$\langle u,v\rangle=\int u'v'\,d\mu$. Its evaluation kernel is the periodic function
$$
G(x)=\frac{\pi^2}{3}-\pi|x|+\frac{x^2}{2},
\qquad -\pi\le x\le\pi.
$$
It has mean zero. Integration by parts on the two sides of its corner gives
$$
\langle f,G(\,\cdot-\theta)\rangle=f(\theta).                \tag{A.4}
$$
Indeed its distributional second derivative is $1-2\pi\delta_0$, and the constant part integrates to zero against $f$.

Let a maximum and a minimum be separated by $\theta\ne0$. Write
$a_0=G(0)=\pi^2/3$, $b_0=G(\theta)$, and
$s=b_0/a_0\in[-1/2,1)$. Projection onto the two evaluation kernels, whose Gram matrix is
$\left(\begin{smallmatrix}a_0&b_0\\b_0&a_0\end{smallmatrix}\right)$, yields
$$
\frac{E(f)}{M^2}
\ge\frac1{a_0}\frac{1+r^2+2sr}{1-s^2}.                      \tag{A.5}
$$
The matrix is positive definite because $|s|<1$; (A.5) is its inverse quadratic form on $(1,-r)$, with a nonnegative orthogonal residual energy.

The derivative of the rational factor is
$$
\frac{2(s+r)(rs+1)}{(1-s^2)^2}.
$$
For $r\ge1/2$ this is nonnegative on $s\ge-1/2$, and is positive in the interior except possibly at the endpoint. Thus the minimum is at $s=-1/2$, corresponding to antipodal extrema. Equality in the projection gives
$$
\frac{f(\theta)}M
=1+(2r-4)\frac{|\theta|}{\pi}
 +3(1-r)\frac{|\theta|^2}{\pi^2}.                            \tag{A.6}
$$
This function is mean zero, has extrema $1$ and $-r$, and is nonincreasing on $[0,\pi]$ exactly when $r\ge1/2$. Integration of its squared derivative gives $4(r^2-r+1)/\pi^2$. Projection equality and the unique minimizing separation establish the equality class. $\square$

At $r=1/2$, the profiles and the two expressions for $\Phi$ match, including the first derivatives of the latter, and $\Phi(1/2)=3/\pi^2$. For $\eta\ge1/3$, the first branch is equivalently
$$
\frac{E(f)}{M^2}
\ge\frac{32}{9\pi^2(1-\eta)(1+\eta)^2}.                     \tag{A.7}
$$

The endpoint argument belongs to the classical Gagliardo–Nirenberg interpolation framework. General sharp-gradient-$L^2$ inequalities are treated in [M1]. The exact endpoint bibliographic correspondence has not been established from the available full text; no generic interpolation inequality is claimed as new here. Equations (A.2)–(A.6) supply the proof actually used.

**Corollary A.2 — At-most-ratio roughness envelope.** If the positive peak $M$ is fixed and $0< m(f)/M\le\bar r\le1$, then the sharp infimum is
$$
\inf\frac{E(f)}{M^2}
=
\begin{cases}
\Phi(\bar r),&0<\bar r\le1/2,\\
3/\pi^2,&1/2\le\bar r\le1.
\end{cases}                                                \tag{A.8}
$$

*Proof.* The function $\Phi$ decreases up to $r=1/2$ and increases afterward, as direct differentiation shows. Minimize (A.1) over $0< r\le\bar r$, and use the equality profiles for attainment. $\square$

Thus the second exact-ratio branch cannot be substituted directly into an at-most constraint such as (2.5). The profiles have a corner at their positive maximum; they are legitimate $H^1$ extremizers, with no claim of analytic equality.

## References

[S1] R. Seoane Souto, M. Leijnse, and C. Schrade, “Josephson Diode Effect in Supercurrent Interferometers,” *Physical Review Letters* **129**, 267702 (2022). [DOI](https://doi.org/10.1103/PhysRevLett.129.267702). [Inspected author manuscript](https://arxiv.org/pdf/2205.04469). The comparison uses the official record and the public author version, not an uninspected final journal full text.

[S2] R. Haenel and O. Can, “Superconducting diode from flux biased Josephson junction arrays,” arXiv:2212.02657v1 (2022). [Record and DOI](https://doi.org/10.48550/arXiv.2212.02657). [Full manuscript](https://arxiv.org/pdf/2212.02657). The inspected arXiv record supplies no journal reference; the relevant consecutive-harmonic construction is in Section II.B, Eqs. (10)–(15).

[S3] P. Hosur, “Thermodynamic constraints on perfect equilibrium superconducting diodes,” *Physical Review B* **114**, L020505 (2026). [DOI](https://doi.org/10.1103/p9rp-wc9d). [Inspected author version, including Appendix B](https://arxiv.org/html/2512.21384v3).

[S4] G. S. Seleznev and Ya. V. Fominov, “Influence of capacitance and thermal fluctuations on the Josephson diode effect in asymmetric higher-harmonic SQUIDs,” *Physical Review B* **110**, 104508 (2024). [DOI](https://doi.org/10.1103/PhysRevB.110.104508). [Full author version](https://arxiv.org/html/2407.05670v2).

[S5] D. Willsch et al., “Observation of Josephson harmonics in tunnel junctions,” *Nature Physics* **20**, 815–821 (2024). [DOI](https://doi.org/10.1038/s41567-024-02400-8). [Open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11116114/).

[S6] F. Yang, C. Y. Dong, J. A. Robinson, and L. Q. Chen, “Superconducting Decoherence and Thermal Quenching of the Josephson Diode Effect in Low-Dimensional Josephson Systems,” arXiv:2602.16242v3; *Physical Review B*, accepted 17 November 2026. [Official acceptance record and DOI 10.1103/sm15-rsjt](https://journals.aps.org/prb/accepted/10.1103/sm15-rsjt). [Inspected full author version](https://arxiv.org/html/2602.16242v3).

[S7] M. A. Dritschel and J. Rovnyak, “The Operator Fejér–Riesz Theorem,” arXiv:0903.3639v1 (2009). [Record and DOI](https://doi.org/10.48550/arXiv.0903.3639). [Full text](https://arxiv.org/pdf/0903.3639). Page 2 states the classical scalar theorem and describes its root-pairing proof.

[S8] A. S. Belov, “On the Asymptotic Solution of One Extremal Problem Related to Nonnegative Trigonometric Polynomials,” *Journal of Mathematical Sciences* **209**, 19–50 (2015). [DOI](https://doi.org/10.1007/s10958-015-2483-5). [Original Russian full text](https://www.mathnet.ru/php/getFT.phtml?jrnid=fpm&option_lang=eng&paperid=1541&what=fullt), *Fundamentalnaya i Prikladnaya Matematika* **18**(5), 27–67 (2013). The comparison concerns the definitions and main statements in Section 1 and the extremal problem in Section 5.

[S9] D. G. Vasilchenkova and V. I. Danchenko, “Extraction of Several Harmonics from Trigonometric Polynomials. Fejér-Type Inequalities,” *Proceedings of the Steklov Institute of Mathematics* **308**, 92–106 (2020). [English DOI](https://doi.org/10.1134/S0081543820010083). [Original journal record, DOI 10.4213/tm4078, and full-text link](https://www.mathnet.ru/eng/tm4078). The comparison concerns Problem A in Section 1 and the Fejér-type bounds in Section 10.

[M1] M. Agueh, “Gagliardo–Nirenberg inequalities involving the gradient $L^2$-norm,” *Comptes Rendus Mathématique* **346**(13–14), 757–762 (2008). [DOI](https://doi.org/10.1016/j.crma.2008.05.015). [Accessible metadata and abstract](https://numdam.org/articles/10.1016/j.crma.2008.05.015/). Used for classical context only; Appendix A provides its own endpoint proof.
