# Calibrated Josephson inverse response: finite-channel recovery and the singular precision cost of endpoint thermometry

# Abstract

We study two specified inverse experiments for the equilibrium short-junction current--phase law in series with a nonnegative inductance. First, for any fixed finite channel count, known current scale and known thermal parameter, normal conductance, the zero-current differential slope and exactly N−1 prescribed positive external-phase current readings identify the complete unordered transmission spectrum and inductance globally. The phases may be any strictly ordered design below π/2. On a fixed physical compact class, elementary-symmetric coordinates and inductance are Lipschitz in all these data, while individual sorted transmissions have the sharp uniform Hölder exponent 1/N at collisions. Matching lower bounds retain the same count, scale, inductance, conductance and slope, even when an entire bounded-aperture current curve is observed. Fewer than N−1 currents leave exact local ambiguity after the two calibrations.

Second, for one channel with unknown transmission, the zero-current slope and ideal static branch endpoint are compatible with a full half-line of inverse temperatures, despite known current scale. We prove a global concavity identity, classify the experiment for calibrated transmission, and quantify the loss of precision caused by transmission error. A fixed nonzero defect from perfect transmission gives exponentially small endpoint sensitivity at low temperature. When the defect shrinks as b(log ξ)^3/ξ^3, optimization of the branch endpoint produces three asymptotic regimes, including a critical loglog ξ correction. In a uniform near-perfect class ξ∈[R,2R], slope/endpoint error δ and independent transmission-calibration error ε give the sharp deterministic risk min{R, δR²/log R + εR⁴/(log R)^3}. These statements distinguish fixed spectral complexity from an unbounded channel union, calibrated thermal response from unknown-temperature response, and a static endpoint from quantum or noisy switching observations. Earlier complete zero-temperature and thermal results are retained in the analytical appendix.

# 0. Experiments, new conclusions and mathematical provenance

## 0.1 Physical conventions and the two experiments

Let C>0 be a known common current prefactor and let λ=Cκ≥0 be normalized series inductance. The inverse-temperature coordinate is ξ=Δ/(2k_B T); inference about T itself additionally requires a known gap Δ or a specified gap--temperature relation. A transmission τ belongs to (0,1]; a closed channel τ=0 carries no current. All channels in the finite-spectrum experiment share ξ and C and have unit microscopic multiplicity before repetitions in the list are counted. Effective positive measures in the analytical appendix form a different model class.

| Experiment | Supplied calibration and observations | New result |
|---|---|---|
| Finite microscopic spectrum | Fixed N, C and ξ; normal-conductance sum S; zero-current slope a; N−1 currents at specified external phases | Part A: global identification, optimal current count, Lipschitz symmetric coordinates and sharp collision exponent 1/N |
| Noiseless bounded-complexity spectrum | Known upper bound N, C and ξ; S>0, a and N−1 currents; zero padding permitted | Part A3: exact positive-channel count and spectrum, including perfect channels; no uniform noisy channel-count assertion |
| One channel, τ independently known | C, a and ideal branch endpoint E | Part N2: complete no-fold/fold inverse classification; Part N4: fixed-defect low-temperature precision |
| One channel, τ unknown | C, a and E only | Part N3: complete compatible half-line of ξ, with exactly fixed a and E |
| One near-perfect channel with imperfect calibration | C, a and E with error δ; independent τ with error ε | Parts N5–N6: optimized-endpoint crossover and a sharp joint precision law |

The slope a and the normal-conductance sum S in Part A are separate supplied measurements, each allowed bounded error. They are not extracted for free by differentiation of noisy finitely sampled currents. The thermal parameter in Part A is known. The endpoint experiment in Part N has exactly one channel and a possibly unknown thermal parameter. Its E is the endpoint of the stipulated positive-current static branch; only in the interior-fold region does it coincide with the first loss of local invertibility. No equivalence to a stochastic switching threshold is assumed.

## 0.2 Relation to prior work and inherited mathematical tools

Few-mode transmission fitting and its temperature, amplitude and phase assumptions already appear in Spanton et al. [S1] and Hart et al. [S2]. Spanton's supplementary fit explores transmission, temperature, amplitude and phase offsets; Hart's analysis calibrates thermal quantities using a nearly ballistic channel before testing further channel counts and reports amplitude-related systematic uncertainty. Josephson inductance as a transport probe and reconstruction of accessible current--phase information are established experimentally [S3]. The results here do not claim the first extraction of transmission parameters from such data. They provide exact sufficiency, necessity and deterministic precision statements for the explicitly calibrated observation operators above.

Willsch et al. [S4] and Kim et al. [S5] investigate higher-harmonic mechanisms using quantum spectroscopy and, in the latter case, scaling across devices. Those observations differ from the static single-device operators studied here. No result below substitutes for their experiments or refutes their attribution.

Equal-weight moment recovery, Newton identities and general analytic-kernel interpolation are classical. Chunaev [S6] treats generalized equal-weight sums and their recovery from Taylor/interpolation data; therefore arbitrary N and polynomial coefficient inversion alone are not new methods. Sontag [S7] proves generic finite-experiment identification for analytic parameterized systems, so the bare existence of a finite identifying experiment is likewise not the novelty. Collision instability in Prony reconstruction [S8] and the Hölder continuity of polynomial roots [S9] supply established comparison points. Part A proves the model-specific bridge from actual external-phase Josephson currents with noisy conductance/slope calibration to nonsingular symmetric coordinates, for every prescribed ordered grid below π/2, together with a sharp same-calibration real-root lower bound. The total-positivity and root-matching arguments are included rather than imported as unverified claims. The thermal kernel identity used in them follows from classical hyperbolic-function products and partial fractions [S10].

The general contrast between exponentially weak low-temperature information in gapped systems and algebraic behavior in gapless systems is known [S11]. Finite-resolution quantum thermometry has also been analyzed [S12]. Part N4 is a model-specific optimized-static-endpoint version of that familiar mechanism. The more distinctive conclusions are the full one-channel exact compatibility curve, the defect scale generated by simultaneous phase optimization, its critical logarithmic correction, and the matching two-noise precision law. Classical differentiation, envelope, implicit-function and two-point minimax arguments are tools, not separate novelty claims.

The source comparison is bounded by accessible primary materials; failure to find an equivalent combined theorem is not a proof of universal priority. The author versions of [S1], [S2], [S6]–[S8], the publisher or author-group text of [S3]–[S5], and the primary text of [S10]–[S12] were available for the relevant comparisons. For [S9], bibliographic metadata was verified but a reliably readable complete primary text was not available; it is a historical pointer, and the proof used here is given in Part A4. The version of [S5] used for technical comparison is the accessible author manuscript, not a certified verbatim copy of the final typeset article.

## 0.3 Reading route, constants and preserved analytical results

Read Part A1 for the finite-spectrum statement and Part A5 for the conversion from actual measurements. Parts A2–A4 prove the positive-kernel and collision-coordinate facts; A6–A7 prove the matching error and measurement lower bounds. In Part N, the global concavity lemma makes the endpoint definition rigorous; N2–N3 classify the calibrated and uncalibrated experiments; N4–N6 establish the fixed-defect, transition and joint-calibration precision laws. Constants in compact-class inequalities may depend on the displayed physical bounds, known ξ, channel count and fixed phase design, but not on the particular admissible spectrum or measurement error. No evaluated numerical laboratory condition number is asserted.

The analytical appendix reproduces the previous complete development, including exact fifth-order feasible inductance sets, boundary rigidity, finite-observation ambiguity, finite-channel local theory, two-channel global recovery, thermal full-germ identification and thermal exchange counterexamples, and the perfect-channel endpoint experiment. The original hypotheses, proofs and limitations remain part of this manuscript. Appendix section and reference numbering is local; the new parts use A/N labels and S references. No restricted new experiment silently upgrades an older conclusion with fewer supplied observations.

# Part A. Calibrated finite-current recovery, including channel collisions


## A1. Physical model and observation operator

Fix an integer N>=1, a known current prefactor C>0, and a known dimensionless inverse temperature xi in (0,infinity]. Put t_xi=tanh(xi), with t_infinity=1, and normalize current by C and series inductance by lambda=C*kappa. For an ordered multiset tau=(tau_1,...,tau_N), repetitions allowed, define


$$
h_\xi(s)=\frac{\tanh(\xi\sqrt{s})}{\sqrt{s}},\quad
h_\infty(s)=s^{-1/2},\quad
f_\tau(\theta)=\sin\theta\sum_{j=1}^N\tau_j h_\xi(1-\tau_j\sin^2(\theta/2)).
\tag{A1}
$$


The observed current J_p(phi) satisfies phi=theta+lambda f_tau(theta), J_p(phi)=f_tau(theta). Work on any fixed compact class


$$
\mathcal K=\{p=(\lambda,\tau):0\le\lambda\le L,\quad
0< \alpha\le\tau_1\le\cdots\le\tau_N\le\beta< 1\}.
\tag{A2}
$$


Fix 0< phi_1< ...< phi_(N-1)<=r< pi/2 (the list is empty for N=1). The actual data are


$$
\mathcal D(p)=(S(p),a(p),J_p(\phi_1),\ldots,J_p(\phi_{N-1})),
\quad S=\sum_j\tau_j,\quad a=J'_p(0)=\frac{t_\xi S}{1+\lambda t_\xi S}.
\tag{A3}
$$


S is a normal-conductance calibration under the common short-junction channel model; a is a separately observed zero-current differential slope. Neither is silently extracted without error from finitely many current samples. The theorem below allows bounded error in both scalars. C, xi, the count N, the external phase calibration and the compact physical bounds are given. It does not recover an unknown energy gap and temperature from their quotient, or an unknown current gain.

### Theorem A (global identification and sharp collision stability)

The data map A3 is injective on K. There are finite constants K_1,K_2 depending on the displayed class, xi and phase design, such that for all p,q in K,


$$
|\lambda_p-\lambda_q|+\max_{1\le k\le N}|e_k(\tau_p)-e_k(\tau_q)|
\le K_1\|\mathcal D(p)-\mathcal D(q)\|_\infty,
\tag{A4}
$$



$$
\max_j|\tau_{p,j}-\tau_{q,j}|
\le K_2\|\mathcal D(p)-\mathcal D(q)\|_\infty^{1/N}.
\tag{A5}
$$


Here e_k are the elementary symmetric polynomials. A least-residual fit over K therefore estimates lambda with error O(delta), all e_k with error O(delta), and the sorted channel list with error O(delta^(1/N)) under deterministic sup-norm data error delta. The statement is global, includes coinciding channel transparencies, and uses external phase readings on any fixed strictly ordered design inside (0,pi/2), not an infinitesimal phase grid.

For N>=2, the exponent 1/N cannot be replaced by any larger exponent uniformly on a class containing a neighborhood of a repeated interior transparency. The lower bound uses the same fixed N,C,xi,lambda,S and a for the two candidates, and holds even if the entire current curve on [-r,r] is supplied with error delta. Thus it is not caused by adding more unknown channels, changing the calibration, or granting the upper procedure different information. For N=1 the rate is Lipschitz and sharp in the ordinary scalar sense.

With exact S and a, N-1 fixed external-phase current readings are also the minimum number for local identification of distinct interior spectra in the specified experiment. This necessity concerns those fixed current readings; it makes no optimality assertion for other observation types or adaptive experiments.

## A2. Positivity of the thermal coefficient sequence

For finite xi the classical hyperbolic partial-fraction identity yields


$$
h_\xi(1-u)=\frac2\xi\sum_{n=0}^\infty\frac1{1+\gamma_n-u}
=\sum_{k=0}^\infty b_k u^k,
\quad\gamma_n=\frac{\pi^2(n+1/2)^2}{\xi^2},\quad
b_k=\frac2\xi\sum_{n=0}^\infty(1+\gamma_n)^{-k-1}>0.
\tag{A6}
$$


The series converges locally uniformly for |u|< 1+gamma_0. For xi=infinity, b_k=binom(2k,k)/4^k>0, with radius one. In either case b_0=t_xi. All differentiations below take place strictly inside these disks. This is an established positive Stieltjes/Andreev kernel representation, not a new general identity.

For F_z(t)=t h_xi(1-zt),


$$
F'_z(t)=K(z,t)=\sum_{k=0}^\infty(k+1)b_k z^k t^k.
\tag{A7}
$$


For 0=z_0< z_1< ...< z_(N-1)< 1 and 0< t_1< ...< t_N< 1, Cauchy--Binet applied first to truncated series gives


$$
\det[K(z_i,t_j)]\ge
\left(\prod_{k=0}^{N-1}(k+1)b_k\right)
V(z_0,\ldots,z_{N-1})V(t_1,\ldots,t_N)>0.
\tag{A8}
$$


Every other minor in the expansion is nonnegative: generalized monomial Vandermonde determinants are an ordinary Vandermonde times a Schur polynomial with nonnegative coefficients on nonnegative arguments. Local uniform convergence permits passage from the finite identity to A8. Divide by V(t), then let some t_j coalesce. Divided differences or repeated column subtraction gives the corresponding confluent determinant, with positive factorial factors. The lower bound stays positive. The same argument holds for every smaller ordered set of z's and every confluent multiplicity pattern. Therefore the functions K(z_i,t) form an extended complete Chebyshev system on any compact positive transparency interval. Replacing its first row by 1 rescales determinants by 1/b_0.

## A3. Equal-count spectra and the sign-change argument

For two ordered N-point multisets x,y, let H(t)=sum_j 1_(x_j<=t)-sum_j 1_(y_j<=t). Cancel coincident atoms of opposite signs. If the multisets differ, H is a nonzero step function with compact support and at most N-1 changes of sign among its nonzero intervals. To see this, split jumps of integer size into unit jumps and include the initial and terminal value zero. Each nonzero excursion of either sign consumes at least one upward and one downward unit in total over the full walk; there are only N units of each. A change of sign requires a new excursion, so there are at most N nonzero sign runs. This bound also allows jumps that cross zero at one location, by splitting such a jump into its unit components.

Suppose sum_j F_i(x_j)=sum_j F_i(y_j) for i=0,...,N-1, where F_0(t)=t and F_i=F_(z_i) for i>=1. Integration by parts gives int F_i'(t)H(t)dt=0 for each i. Choose one separating point for each consecutive pair of opposite nonzero sign runs of H, either in an intervening zero interval or at a jump crossing zero. Let their number be k<=N-1. For the first k+1 derivative functions, the determinant with columns at these k points and a variable t is a linear combination g of these functions. Ordered strict kernel minors show that its only zeros are the separating points and that its sign changes exactly there. For k=0 use a nonzero constant. Orient g to match H on its first nonzero interval. Then gH>=0 away from irrelevant jump points and gH>0 on a set of positive length, contradicting the orthogonality. Thus the multisets agree. This proof also works on [0,1], including zero atoms and atoms at one: the kernel arguments stay below one and the separating points lie in the interior whenever there is a genuine sign change.

**Noiseless boundary extension.** The identification part holds for any upper bound N on the number of positive channels, after zero padding, with 0<=tau_1<=...<=tau_N<=1 and S>0, any finite lambda>=0, and any fixed external phases inside (0,pi/2). Equal S and a first give equal lambda by A15; equal currents then give equal internal phases theta_i=phi_i-lambda J_i, so A3 applies on [0,1]. Positive channels and their multiplicities are identified exactly. Closed physical channels remain invisible; zero padding only specifies the known cap. The error bounds A4--A5 below retain the displayed compact interior class A2 and do not claim uniformly accurate channel-count selection as a positive channel vanishes.

## A4. Why elementary-symmetric coordinates remain regular at collisions

Let E be the compact set of elementary-symmetric vectors of sorted lists in [alpha,beta]^N. For fixed nodes z as above define


$$
T_z(e(\tau))=\left(\sum_j\tau_j,\sum_jF_{z_1}(\tau_j),\ldots,
\sum_jF_{z_{N-1}}(\tau_j)\right).
\tag{A9}
$$


This has a real-analytic extension to an open neighborhood of E in R^N, including collision points. One direct construction chooses a complex contour enclosing [alpha,beta] while avoiding the singularities of every F_z. For P_e(t)=t^N-e_1t^(N-1)+...+(-1)^N e_N, the root sum is the contour integral (2pi i)^(-1) int F_z(t)P_e'(t)/P_e(t)dt. The same contour works for all e in a sufficiently small neighborhood of compact E and all nodes in a fixed compact set of strictly ordered positive nodes. Thus parameter differentiability is genuine, not a formal division by a vanishing Vandermonde.

For distinct roots the chain rule gives


$$
\left|\det DT_z(e)\right|=
\frac{\left|\det[F_i'(\tau_j)]\right|}{V(\tau_1,\ldots,\tau_N)}
\ge \frac1{b_0}\left(\prod_{k=0}^{N-1}(k+1)b_k\right)V(z)>0.
\tag{A10}
$$


The contour extension and confluent limit prove the same strict nonvanishing at repeated roots. On E and a compact node-design set the smallest singular value is bounded below, and the derivative is uniformly continuous on a neighborhood. Taylor's formula therefore gives a common local Lipschitz inverse bound. For pairs whose coefficient distance exceeds the local radius, compactness and the injectivity proved in A3 give a positive minimum output separation. Combining the two regions yields a global bound


$$
\|e-e'\|\le B\|T_z(e)-T_z(e')\|,
\tag{A11}
$$


uniformly over that compact node set. Compactness here makes an already proved quantitative nondegenerate coordinate map uniform; it is not being used as a replacement for global identification or as a claimed explicit numerical condition number.

The classical root-matching estimate for monic degree-N polynomials on a fixed bounded root set gives


$$
\max_j|\tau_j-\sigma_j|\le B_N\|e(\tau)-e(\sigma)\|^{1/N}.
\tag{A12}
$$


For completeness, this follows by surrounding the roots of one polynomial by disks of radius rho proportional to coefficient_error^(1/N). On the boundary of the union, the modulus of its product is at least rho^N while the coefficient perturbation is smaller; Rouche's theorem preserves the number of roots in each connected component. A component contains at most N overlapping disks and has diameter at most 2N rho. Pair the roots within each component, then use monotone matching for real sorted roots. Slightly perturb rho to avoid tangent boundaries and pass to a limit. This argument explicitly preserves multiplicities, unlike a bare Hausdorff bound between distinct root sets.

## A5. Passing from actual external-phase data to the kernel coordinates

For 0<=theta<=r< pi/2, A6 shows h_xi>0 and h_xi'< 0. Each channel contribution has derivative


$$
\tau\cos\theta\,h_\xi(1-\tau z)
-\frac{\tau^2\sin^2\theta}{2}h'_\xi(1-\tau z)>0.
\tag{A13}
$$


It is uniformly positive and bounded on the compact class. Hence theta+lambda f(theta) is strictly increasing, and the physical solution for any external phi in [0,r] is unique with 0<=theta<=phi. With a common upper bound M_f for f', theta(phi)>=phi/(1+LM_f), and


$$
\theta(\phi_j)-\theta(\phi_i)\ge
\frac{\phi_j-\phi_i}{1+LM_f}.
\tag{A14}
$$


Consequently the internal nodes z_i(p)=sin^2(theta_p(phi_i)/2) range in a compact set of strictly ordered nodes bounded away from zero and from collisions. They are derived from the model and the measured external data; they are not additional observations.

The exact calibration identity is


$$
\lambda=\frac1a-\frac1{t_\xi S}.
\tag{A15}
$$


Since S and a have positive uniform lower bounds on K, differences in lambda are bounded by a constant times the data error eta=||D(p)-D(q)||. At each external phi_i,


$$
|\theta_p-\theta_q|=|\lambda_pJ_p-\lambda_qJ_q|\le C_0\eta.
\tag{A16}
$$


Evaluate the two intrinsic currents at theta_p. Their difference is bounded by |J_p-J_q|+M_f|theta_p-theta_q|<=C_1 eta. Divide by sin(theta_p), which has a positive uniform lower bound at every selected phase. Together with |S_p-S_q|<=eta this gives


$$
\|T_{z(p)}(e(\tau_p))-T_{z(p)}(e(\tau_q))\|\le C_2\eta.
\tag{A17}
$$


Apply A11 uniformly at the common node set z(p), then A12 and A15. This proves A4--A5 for the actual external data. A least-residual minimizer exists over K by continuity and compactness; its data differ from the true data by at most 2delta. This proves the deterministic upper risk statements without numerical differentiation of a noisy current grid.

## A6. Sharp same-calibration lower bound

Choose any two distinct monic degree-N polynomials P_+ and P_- whose coefficients agree except for the constant term and whose N roots x_j^+ and x_j^- are real and simple. Such a pair is obtained from a monic polynomial with N distinct real roots by adding two sufficiently close constants: simple-root stability keeps all N roots real in disjoint real neighborhoods. Translate the roots so their common sum is zero. Newton's identities imply


$$
\sum_j(x_j^+)^k=\sum_j(x_j^-)^k\quad (k=0,\ldots,N-1),
\qquad \max_j|x_j^+-x_j^-|=d_*>0.
\tag{A18}
$$


Fix tau_0 in (alpha,beta), lambda_0 in [0,L], and set tau_j^+(h)=tau_0+h x_j^+, tau_j^-(h)=tau_0+h x_j^- for h>0 sufficiently small. These are strictly ordered positive physical spectra in K, each with the same S=N tau_0 and hence the same a. Their sorted distance is d_*h. Taylor expansion of the analytic channel kernel in transparency about tau_0, uniformly over theta in [-r,r], and A18 yield


$$
\|f_{\tau^+(h)}-f_{\tau^-(h)}\|_{C[-r,r]}\le C_3h^N.
\tag{A19}
$$


The remainders are uniform because the parameter interval stays inside (0,1), xi is fixed, and r< pi/2. The de-embedding equation has derivative >=1 in theta. Therefore a uniform intrinsic error epsilon gives internal phase error <=lambda_0 epsilon; the observed current error is at most (1+lambda_0 M_f)epsilon. In particular


$$
\|J_{p_+(h)}-J_{p_-(h)}\|_{C[-r,r]}\le C_4h^N.
\tag{A20}
$$


Choose h=(2delta/C_4)^(1/N) within the physical window. The midpoint whole-curve report lies within delta of both models, while S,a,lambda,N,C,xi are identical. Any estimator of the sorted channel list has worst-case error at least d_*h/2. This proves the sharp lower risk order delta^(1/N), even under the richer whole-curve observation. It does not claim recovery of an unbounded unknown number of channels.

## A7. Minimal calibrated sample count and scope

A stronger, exact ambiguity statement proves minimality. Fix lambda and any M<=N-2 distinct prescribed phases in (0,pi/2). The analytic map from a strictly ordered interior N-spectrum to (S,J(phi_1),...,J(phi_M)) has Jacobian entries in a current row equal to sin(theta_i) K(z_i,tau_j)/(1+lambda f′(theta_i)). Its row factors are positive; with the S-row, every (M+1)-column minor is nonzero by A8. Its rank is therefore M+1. The implicit function theorem gives through every such spectrum an exact local analytic fiber of dimension N-M-1>=1. This fiber keeps S and lambda fixed, and consequently also a. Thus fewer than N-1 fixed-phase readings fail locally even with exact S and a. The positive result uses precisely N-1 currents. This count is conditional on supplying S and a as specified separate measurements; it does not concern additional observation types or arbitrary adaptive experiments.

Generalized moment separation, total positivity, coefficient coordinates, polynomial root perturbation and the midpoint minimax argument are established mathematical tools. The additional result is their exact, collision-inclusive, finite-temperature application to the calibrated external Josephson experiment, with optimal reading count and a same-calibration sharp error exponent. It neither supersedes quantum-spectroscopic experiments nor diagnoses an error in published few-mode fitting. Numerical constants in A4--A5 are finite compact-class constants, not claimed as an evaluated laboratory design certificate. Known common gain, known xi, fixed N, calibrated external phase and the stated channel bounds remain material assumptions.

# Part N. Transmission calibration and the singular endpoint thermometry limit

## 1. Model and observation

The common current prefactor C>0 and phase calibration are known, and there is exactly one current-carrying microscopic channel. Write j=I/C, λ=Cκ, transmission 0< τ≤1, thermal parameter ξ>0, and


$$
r_\tau(\theta)=\sqrt{1-\tau\sin^2(\theta/2)},\qquad
 f_{\xi,\tau}(\theta)=\tau\sin\theta\,
 \frac{\tanh(\xi r_\tau(\theta))}{r_\tau(\theta)},\qquad
 \Phi(\theta)=\theta+\lambda f_{\xi,\tau}(\theta).
 \tag{N1}
$$


At (τ,θ)=(1,π), the quotient is interpreted by continuity; at every finite ξ the current vanishes at θ=π. The branch issuing from zero is statically regular when Φ′>0. The two ideal observations are


$$
a=j'(0)=\frac{\tau\tanh\xi}{1+\lambda\tau\tanh\xi},
 \qquad E=\max_{0\le\theta\le\pi}\Phi(\theta).
 \tag{N2}
$$


The next lemma proves that this maximum is indeed the endpoint of the first statically regular positive-current branch. This is a statement about a deterministic static branch, not switching noise, activation, quantum dynamics or an experimental acquisition guarantee.

At a fixed observed slope a, the nonnegative inductance constraint is exactly


$$
0< a< \tau,\quad \xi\ge\xi_{\min}(a,\tau):=\operatorname{arctanh}(a/\tau),
 \quad \lambda(a,\xi,\tau)=a^{-1}-\tau^{-1}\coth\xi\ge0.
 \tag{N3}
$$


The spectral current weight of the calibrated one-channel model is M=Cτ. Under the stipulated common-channel normal-state calibration, the physical conductance is G=G_Qτ, where G_Q=2e²/h in the spin-degenerate convention [S13]. An independent conductance measurement therefore calibrates τ=G/G_Q and, when C is known, determines M=(C/G_Q)G. This is an extra datum; it is not supplied in the unknown-transmission theorem.

## 2. All-parameter concavity and exact fold criterion

**Lemma N1.** For every 0< τ≤1 and ξ>0, f is strictly concave on (0,π). Its derivative decreases from τ tanh ξ at zero to


$$
f'(\pi)=-\tau\,h_\xi(q),\qquad q=1-\tau,\qquad
 h_\xi(q)=\begin{cases}\tanh(\xi\sqrt q)/\sqrt q,&q>0,\\ \xi,&q=0.\end{cases}
 \tag{N4}
$$


Consequently E=π if λτhξ(q)≤1; otherwise Φ has a unique nondegenerate interior maximum, E>π, which is the first loss of static regularity.

*Proof.* Put x=cos(θ/2), r²=q+τx², z=ξr, and


$$
G=\frac{\tau[\tau x^4+q(2x^2-1)]}{r^3},\quad
 D=\frac{\xi\tau^2x^2(1-x^2)}{r^2},\quad
 g(x):=f'(\theta)=G\tanh z-D\operatorname{sech}^2z.
 \tag{N5}
$$


Define A=4q²+2qτx²+3qτ+τ²x⁴. Direct differentiation, without any approximation, gives


$$
g'(x)=\frac{\tau x}{r^5}\left\{
 A(\tanh z-z\operatorname{sech}^2z)
 +4r^4z\operatorname{sech}^2z
 +2\tau^2x^2(1-x^2)z^2\operatorname{sech}^2z\tanh z
 \right\}>0. \tag{N6}
$$


All coefficients are nonnegative, the middle term is strictly positive, and tanh z−z sech²z>0 for z>0, since its derivative is 2z sech²z tanh z. Since dx/dθ=−sqrt(1−x²)/2< 0, f″< 0. Endpoint limits give (N4). The derivative Φ′=1+λf′ is strictly decreasing when λ>0, starts positive, and has at most one zero. For λ=0 it is identically one. A zero in (0,π) is nondegenerate because Φ″=λf″< 0. This proves every assertion. ∎

The identity (N6) can be checked algebraically by separating the tanh, ξ sech², and ξ² sech² tanh factors. Before recombination their coefficients are A, B=3τ(2qx²−q+τx⁴), and 2τ²x²(1−x²)r². The key cancellation is A+B=4r⁴.

## 3. The complete experiment when transmission is calibrated

For τ< 1 write b(τ)=1−sqrt(1−τ); set b(1)=1. Define λ∞(a,τ)=a⁻¹−τ⁻¹ and the zero-temperature endpoint


$$
E_\infty(a,\tau)=\max_{0\le\theta\le\pi}
 \left\{\theta+\lambda_\infty(a,\tau)
 \frac{\tau\sin\theta}{r_\tau(\theta)}\right\}.
 \tag{N7}
$$


For τ=1, the expression uses the positive-side continuation f∞(π)=2, so E∞(a,1)=π+2(a⁻¹−1). For τ< 1 it has the usual zero endpoint current.

**Theorem N2.** Fix a calibrated τ and 0< a< τ.

1. If a≥b(τ), then E=π for every feasible finite ξ. The two observations identify no finite upper bound on ξ.
2. If a< b(τ), there is a unique ξc>ξmin satisfying

$$
(\tau/a-\coth\xi_c)h_{\xi_c}(1-\tau)=1. \tag{N8}
$$

   E=π is compatible exactly with ξ∈[ξmin,ξc]. On ξ>ξc, E(a,ξ,τ) is smooth and strictly increasing from π to E∞(a,τ)>π. Every π< E< E∞ has exactly one compatible ξ and λ.

*Proof.* On the feasible half-line both nonnegative factors (τ/a−coth ξ) and hξ(q) increase strictly after ξmin. Their product starts at zero. For q>0 its limit is (τ/a−1)/sqrt q, exceeding one exactly when a< τ/(1+sqrt q)=1−sqrt q. In the equality case the limit one is never attained at finite ξ. For τ=1 the product tends to infinity. Lemma N1 gives (N8) and all nonfold statements.

In the interior fold region let θ* denote the unique maximum and write f*=f(θ*), r*=rτ(θ*). Smoothness follows from the nonzero second derivative. Differentiating the maximum through its stationary point gives the exact derivatives, with τ and a held fixed,


$$
E_\xi=\frac{\operatorname{csch}^2\xi}{\tau}f_*
 +\lambda\tau\sin\theta_*\operatorname{sech}^2(\xi r_*)>0,
 \qquad E_a=-f_*/a^2. \tag{N9}
$$


The endpoint converges to (N7). For τ< 1 this follows from uniform convergence of the currents on [0,π]. For τ=1, the upper bound E≤π+2λ∞ and the values at θ approaching π from below give the claimed limit. Strictness of the finite upper endpoint follows from pointwise strict thermal reduction and λ< λ∞; for τ=1 the same upper bound is strict at the interior fold. This proves the inverse classification. ∎

This extends the baseline ideal τ=1 inverse classification to every calibrated single-channel transmission, and identifies a new exact no-fold region. It does not assert stable recovery there: E is identically π throughout that region.

## 4. Unknown transmission destroys endpoint identification already at N=1

**Theorem N3 (complete compatible half-line).** Suppose τ is unknown, while C remains known, the channel count remains exactly one, and the same two observations (a,E) are supplied. Feasible data with E>π are precisely


$$
0< a< 1,\qquad \pi< E< \pi+2(a^{-1}-1). \tag{N10}
$$


For every such pair, let ξB be the unique ballistic solution E(a,ξB,1)=E. Let τE be the unique root


$$
a(2-a)< \tau_E< 1,\qquad E_\infty(a,\tau_E)=E. \tag{N11}
$$


The entire compatible parameter set is a single smooth curve


$$
\xi\in[\xi_B,\infty),\quad
 \tau=\tau(\xi)\in(\tau_E,1],\quad
 \lambda=a^{-1}-\tau(\xi)^{-1}\coth\xi. \tag{N12}
$$


Here τ(ξB)=1, τ′(ξ)< 0, and τ(ξ)→τE as ξ→∞. Thus the exact noiseless data can be generated by arbitrarily large ξ; the one-ballistic-channel endpoint thermometer has no such robustness to unknown transmission. The compatibility family does not add channels, alter C, or let the signal vanish: a and E are exactly fixed.

*Proof.* For fixed feasible a,ξ, the partial derivative λτ=coth ξ/τ²>0. At 0< θ< π,


$$
\partial_\tau f=\frac{\sin\theta}{r}\tanh z
 +\frac{\tau\sin\theta\sin^2(\theta/2)}{2r^3}
       (\tanh z-z\operatorname{sech}^2z)>0. \tag{N13}
$$


Consequently, whenever E>π,


$$
E_\tau=\lambda_\tau f_*+\lambda(\partial_\tau f)_*>0. \tag{N14}
$$


For τ at its feasible lower endpoint a coth ξ, λ=0 and E=π. Thus for each fixed ξ, E rises strictly once it leaves π, and its largest attainable value is the ballistic E(a,ξ,1). The latter rises strictly on its fold region by the inherited τ=1 theorem, proving that the ξ-values compatible with (N10) are exactly [ξB,∞), each with one τ. Equations (N9) and (N14) show τ′=−Eξ/Eτ< 0.

In the zero-temperature model E∞=π for a< τ≤a(2−a). It increases continuously and strictly from π to π+2(a⁻¹−1) as τ runs from a(2−a) to one. Indeed the zero-temperature versions of (N13)–(N14) are positive at every interior maximum; continuity at τ=1 follows from a uniform upper bound by the ballistic limit and a fixed interior θ lower bound approaching that limit. This proves (N11). Every finite-temperature endpoint is strictly smaller than its zero-temperature endpoint at the same τ, hence τ(ξ)>τE. The decreasing τ(ξ) has a limit in [τE,1]. If its limit is below one, uniform convergence on a compact τ-interval below one identifies the limit as τE. If the limit were one, monotonicity and τ(ξ)< 1 for ξ>ξB would be contradicted. This proves (N12). ∎

For E=π, the complete compatible set is given directly by (N3) and (τ/a−coth ξ)hξ(1−τ)≤1. There is no additional identifiability claim on that set.

## 5. A fixed nonzero transmission defect makes endpoint information exponentially weak

**Theorem N4.** Fix 0< τ< 1 and 0< a< b(τ). Let θ0∈(0,π) be the unique zero-temperature fold, x0=cos(θ0/2), r0=sqrt(1−τ+τx0²), and λ0=a⁻¹−τ⁻¹. Then 0< r0< 1 and, as ξ→∞,


$$
E_\xi(a,\xi,\tau)
 =4\lambda_0\tau\sin\theta_0\,e^{-2r_0\xi}(1+o(1)), \tag{N15}
$$


$$
E_\infty(a,\tau)-E(a,\xi,\tau)
 =\frac{2\lambda_0\tau\sin\theta_0}{r_0}
       e^{-2r_0\xi}(1+o(1)). \tag{N16}
$$


In particular, on the fixed-a, fixed-τ class ξ∈[R,R+1], with a deterministic endpoint error allowance δ, the minimax absolute error for ξ satisfies


$$
\operatorname{Risk}_{a,\tau}(\delta,R)
 \asymp\min\{1,\delta e^{2r_0R}\},\qquad R\ge R_0. \tag{N17}
$$


The constants may depend on (a,τ), which stay fixed in this theorem.

*Proof.* For τ< 1 the limiting current and its derivatives converge uniformly near the interior zero-temperature fold. The zero-temperature version of Lemma N1 makes that fold nondegenerate. More quantitatively, the perturbation of the fold equation at θ0 is O(ξe⁻²ʳ⁰ξ)+O(e⁻²ξ). The local implicit function estimate therefore gives θ*−θ0=O(ξe⁻²ʳ⁰ξ), after a standard first coarse neighborhood estimate followed by substitution in the thermal exponential. In particular ξ(r*−r0)=o(1). Formula (N9), λ→λ0, and r0< 1 yield (N15); the term containing csch²ξ is of smaller exponential order. Integrating (N15) from ξ to infinity gives (N16). For (N17), on [R,R+1] the derivative is bounded above and below by positive constants times e⁻²ʳ⁰R. Least-residual inversion gives the upper bound. Two parameters separated by c min(1,δe²ʳ⁰R) have endpoint observations within 2δ for sufficiently small fixed c; their midpoint report gives the lower bound. ∎

Unlike a fixed-aperture argument, this exponent uses the zero-temperature *optimized endpoint* r0. The mathematical mechanism is that a nonunit channel removes the zero-energy endpoint singularity. The statement is confined to the stipulated endpoint experiment and calibrated transmission.

## 6. The singular near-ballistic crossover

The naive thermal factor ξ sqrt(1−τ) describes the gap at θ=π, whereas the observed endpoint is an interior maximizer. Its phase must be optimized simultaneously. That distinction changes the relevant defect scale.

Fix a∈(0,1), put Λ=a⁻¹−1>0 and L=log ξ, and evaluate the following sequences of parameter points:


$$
q_\xi=1-\tau_\xi=\frac{bL^3}{\xi^3},\qquad b\ge0\text{ fixed}. \tag{N18}
$$


All derivatives Eξ below are partial derivatives at those parameter points **holding τ fixed**, not derivatives along the sequence τξ. Let x*=cos(θ*/2).

**Theorem N5 (three crossover regimes).** The fold exists for all sufficiently large ξ. Put bc=1/(8Λ).

* If 0≤b< bc, then

$$
2\xi x_*=L+\log\frac{4\Lambda}{1-8\Lambda b}+o(1),\qquad
  E_\xi=(1-8\Lambda b)\frac{L}{\xi^2}(1+o(1)). \tag{N19}
$$

* If b=bc, let wξ be the positive solution wξ exp(wξ)=4ΛL/3. Then

$$
2\xi x_*=L+w_\xi+o(1),\qquad
  E_\xi=\frac{3w_\xi}{\xi^2}(1+o(1)),\qquad
  w_\xi\sim\log L. \tag{N20}
$$

* If b>bc and c=(Λb)^{1/3}>1/2, then

$$
\xi x_*=cL+o(1),\qquad
  E_\xi=8\Lambda c L\,\xi^{-(1+2c)}(1+o(1)). \tag{N21}
$$


In all three cases,


$$
E_\tau\sim\Lambda/x_*^2. \tag{N22}
$$


*Proof.* The zero-temperature fold derivative G in (N5) and the thermal factor D imply that, uniformly when x is between two positive constant multiples of L/ξ,


$$
r=x+O(L^2/\xi^2),\quad G=x-q/x^3+O(L/\xi),\quad
 D=\xi(1+O(L/\xi)),\quad \lambda=\Lambda+O(L^3/\xi^3+e^{-2\xi}).
 \tag{N23}
$$


For b=0 these bounds hold with q=0. Choose fixed c1< 1/2 and c2>max(1/2,(Λb)^{1/3}). At x=c1L/ξ the thermal contribution makes 1+λg negative for large ξ; at x=c2L/ξ it is positive. Lemma N1 places the unique root between them. Testing any constants below or above max(1/2,(Λb)^{1/3}) then proves


$$
\frac{\xi x_*}{L}\longrightarrow\max\{1/2,(\Lambda b)^{1/3}\}.
 \tag{N24}
$$


At the root, the thermal term is bounded (because G is bounded and 1+λg=0), so expanding sech² and tanh and using (N23) reduces the exact equation to


$$
\frac1\Lambda=\frac{q}{x_*^3}+4\xi e^{-2\xi x_*}+O(L^2/\xi).
 \tag{N25}
$$


The error stated here is deliberately larger than the elementary constituent errors. It is o(1), and also o((log L)/L). It follows since ξ(r−x)=O(L²/ξ), the thermal term is bounded, and 1−tanh(ξr)=O(1/ξ) at and above the minimal root scale. The first rough bound can first be made with an o(1) error; boundedness of the thermal term then supplies the displayed explicit remainder.

If b< bc, set w=2ξx*−L. Formula (N24) gives w=o(L). If w tended to positive infinity then (N25) would give 1/Λ=8b, impossible; if w tended to negative infinity, its thermal term would diverge. Thus w is bounded, and (N25) gives 4e⁻ʷ→Λ⁻¹−8b. This proves the phase formula in (N19).

If b=bc, again w=o(L), and (N25) becomes


$$
4e^{-w}=\Lambda^{-1}\{1-(1+w/L)^{-3}\}+O(L^2/\xi).
 \tag{N26}
$$


The equation first forces w→∞. Expanding the braces yields
4e⁻ʷ=(3w/(ΛL))(1+O(w/L))+O(L²/ξ). It follows that w=O(log L), then w exp(w)=(4ΛL/3)(1+o(1)); the logarithmic derivative of w exp(w) is 1+1/w≥1, so w=wξ+o(1). This proves the first part of (N20).

If b>bc, (N24) gives x*~cL/ξ with c>1/2. Let xZ be the zero-temperature fold at the same τ and a. Equation G=−1/λ∞ and (N23), using G′~3q/x⁴, give xZ=cL/ξ+O(L²/ξ²), hence ξxZ=cL+o(1). The thermal perturbation shifts the root by O(L ξ^{-2c}); multiplying this by ξ tends to zero because 2c>1. For a precise bound, first use (N24) with c replaced by c−ε, where 2(c−ε)>1; the resulting shift is o(1/ξ), and substitution into the exponential gives the displayed sharper estimate. Thus ξx*=cL+o(1), proving the phase formula in (N21).

For the sensitivities use exact (N9), not differentiation of phase remainders. Its leading term is


$$
E_\xi=8\Lambda x_*e^{-2\xi x_*}(1+o(1)); \tag{N27}
$$


the λξf term is exponentially smaller. Substitute the three phase formulas. In the critical case 4e⁻ʷ~3w/(ΛL), which gives 3w/ξ². Finally (N13) gives ∂τf~x*⁻², since r~x*, tanh z→1 and z sech²z→0. The λτf term in (N14) is O(1), whereas x*⁻² diverges, proving (N22). ∎

The critical law concerns the partial endpoint-temperature sensitivity in a jointly shrinking-transmission-defect family. It does not claim that all experimental effects follow this scale, or that q is itself measured by the endpoint. It explicitly distinguishes a gap at a fixed phase from the optimized load-line endpoint.

## 7. Matching precision with imperfect independent transmission calibration

Fix 0< a−< a+< 1. There are constants c0>0 and R0 such that the following theorem holds. For R≥R0 let


$$
Q_R=c_0\frac{(\log R)^3}{R^3},\qquad
 \mathcal P_R=\{(a,\xi,\tau):a\in[a_-,a_+],\ \xi\in[R,2R],\ \tau\in[1-Q_R,1]\},
 \tag{N28}
$$


with λ determined by (N3). All these models have a nonnegative inductance and an interior fold. The supplied deterministic data (ã,Ẽ,τ̃) obey


$$
|\widetilde a-a|\le\delta,\qquad |\widetilde E-E|\le\delta,
 \qquad |\widetilde\tau-\tau|\le\varepsilon.
 \tag{N29}
$$


The third coordinate is an independent transmission calibration. Under the same channel convention, its error allowance ε corresponds to a physical normal-conductance error allowance G_Qε, or, when C is known, a spectral-current-weight error allowance Cε. Let Riskcal(δ,ε,R) be the infimum worst-case absolute ξ error over all estimators and all reports satisfying (N29).

**Theorem N6 (sharp joint calibration/current precision).** There exist fixed positive constants c,C, depending only on [a−,a+] and the chosen sufficiently small c0, such that


$$
c\min\left\{R,\frac{\delta R^2}{\log R}
          +\frac{\varepsilon R^4}{(\log R)^3}\right\}
 \le \operatorname{Risk}_{\rm cal}(\delta,\varepsilon,R)
 \le
 C\min\left\{R,\frac{\delta R^2}{\log R}
          +\frac{\varepsilon R^4}{(\log R)^3}\right\}.
 \tag{N30}
$$


This holds for every δ,ε≥0. The constants are independent of R,δ,ε.

*Proof of the uniform derivatives.* Uniformly on (N28), one has


$$
x_*\asymp\frac{\log R}{R},\quad
 \operatorname{sech}^2(\xi r_*)\asymp R^{-1},\quad
 E_\xi\asymp\frac{\log R}{R^2},\quad
 E_\tau\asymp\frac{R^2}{(\log R)^2},\quad |E_a|\le C_1.
 \tag{N31}
$$


Here is a direct proof, avoiding nonuniform use of (N19). The inductance λ is bounded above and below by positive constants. At xL=(log R)/(8R), q/xL²=O(log R/R), and the thermal term D sech²(ξr) tends to infinity uniformly, so 1+λg< 0. At xU=2log R/R the thermal term tends to zero, and the magnitude of the negative part of G is at most a constant times c0. For c0 sufficiently small, 1+λg>0 uniformly. Thus xL< x*< xU. On this bracket q/x*³≤512c0. Decreasing c0 further makes G bounded in absolute value by less than (2λmax)⁻¹ for all sufficiently large R. The exact fold equation D sech²z=λ⁻¹+G tanh z and D~ξ now give sech²z~R⁻¹. Hence z=(log R)/2+O(1), r*/x*→1, and (N9), (N13), (N14) prove the remaining comparisons. The bound on Ea follows from f≤2 and a≥a−.

*Upper bound.* Fit any parameter point in the compact class whose reports obey the tolerances; the true point ensures the feasible set is nonempty. Between a fitted and true point, |Δa|≤2δ, |Δτ|≤2ε and |ΔE|≤2δ. Keep ξ fixed while changing a and τ within the rectangular class. The last two bounds in (N31) show that their contribution to E is at most C(δ+εR²/log²R). At the common a,τ, the lower bound on Eξ gives |Δξ|≤C(δR²/log R+εR⁴/log³R). The diameter bound is R. Compactness permits a deterministic measurable selector, for example a lexicographically smallest minimizer of the report residual; alternatively the worst-case set diameter gives the same minimax upper bound without imposing a computational complexity assertion.

*Lower bound from current/phase error.* Fix a in the interior and τ at the midpoint of its range. Select two ξ values near 3R/2 separated by h=c2 min(R,δR²/log R). The upper bound on Eξ in (N31) makes their endpoint difference at most 2δ for sufficiently small fixed c2; their a and τ coincide. A common midpoint report forces error at least h/2.

*Lower bound from calibration error.* Fix a in the interior, ξ0=3R/2, and τ0=1−QR/2. Along the exact constant-endpoint curve from Theorem N3,


$$
\left|\frac{d\tau}{d\xi}\right|
 =\frac{E_\xi}{E_\tau}\asymp\frac{(\log R)^3}{R^4}. \tag{N32}
$$


Continue this curve for a ξ displacement
h=c3 min(R,εR⁴/log³R), with c3 small enough (depending on c0 and the comparison constants). Its entire path stays inside (N28), and |Δτ|≤2ε. The two a,E observations are exactly identical; a midpoint τ report is valid for both. Every estimator therefore has error at least h/2. The larger of these two lower bounds is at least a constant times min(R,δR²/log R+εR⁴/log³R). This proves (N30), including δ=0 or ε=0. ∎

Thus, in this local-to-ballistic but nontrivial joint class, relative consistency requires both δ=o(log R/R) and ε=o(log³R/R³), and those two conditions suffice. A normal-conductance calibration with a fixed absolute precision cannot preserve the ideal ballistic endpoint precision at arbitrarily low temperature. This operational conclusion is stronger than simply noting a third nuisance parameter or applying a local inverse-function theorem: it gives the sharp coupled error exponents and matching exact-data confounding constructions.

## 8. Scope and inherited tools

The constitutive model, definition of a static endpoint, perfect-channel inverse theorem and its error law are baseline material. Hyperbolic-function differentiation, envelope identities, implicit-function estimates, and the two-point deterministic minimax argument are established tools. The additional conclusions are (i) the all-transmission fold geometry, (ii) the exact unknown-transmission compatible half-line at one channel and known scale, (iii) the calibrated finite-defect exponential sensitivity, (iv) the optimized-endpoint defect transition with its critical logarithmic correction, and (v) the matching two-noise-scale calibration law.

Known C, phase origin, equal equilibrium gap, exactly one channel and the stipulated ideal endpoint/slope observations are retained assumptions. There is no claim about recovering temperature independently of an unknown gap, unknown amplitude calibration, arbitrary microscopic N in this endpoint experiment, global dynamical stability, switching acquisition cost, or experimental verification. The near-ballistic asymptotic derivative explicitly keeps τ fixed when differentiating ξ.


# References for Parts A and N

[S1] E. M. Spanton et al., “Current–phase relations of few-mode InAs nanowire Josephson junctions,” Nature Physics 13, 1177–1181 (2017). DOI: https://doi.org/10.1038/nphys4224. Author text and supplement: https://arxiv.org/pdf/1701.01188.

[S2] S. Hart et al., Physical Review B 100, 064523 (2019). DOI: https://doi.org/10.1103/PhysRevB.100.064523. Author text and supplement: https://arxiv.org/pdf/1902.07804.

[S3] C. Baumgartner et al., “Josephson Inductance as a Probe for Highly Ballistic Semiconductor–Superconductor Weak Links,” Physical Review Letters 126, 037001 (2021). DOI: https://doi.org/10.1103/PhysRevLett.126.037001.

[S4] D. Willsch et al., “Observation of Josephson harmonics in tunnel junctions,” Nature Physics 20, 815–821 (2024). DOI: https://doi.org/10.1038/s41567-024-02400-8. Accessible primary text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11116114/.

[S5] J. Kim et al., “Higher-order harmonics in Josephson tunnel junctions due to series inductance,” Nature Physics 22, 897–902 (2026). DOI: https://doi.org/10.1038/s41567-026-03285-5. Accessible author manuscript: https://arxiv.org/html/2507.08171v1.

[S6] P. Chunaev, “Interpolation by generalized exponential sums with equal weights,” Journal of Approximation Theory 254, 105397 (2020). DOI: https://doi.org/10.1016/j.jat.2020.105397. Author text: https://arxiv.org/pdf/1906.01332.

[S7] E. D. Sontag, “For Differential Equations with r Parameters, 2r+1 Experiments Are Enough for Identification,” Journal of Nonlinear Science 12, 553–583 (2002). DOI: https://doi.org/10.1007/s00332-002-0506-0. Author text: https://sontaglab.org/FTPDIR/ident-experiments.pdf.

[S8] A. Akinshin, G. Goldman and Y. Yomdin, “Geometry of error amplification in solving Prony system with near-colliding nodes,” Mathematics of Computation 90, 267–302 (2021). DOI: https://doi.org/10.1090/mcom/3571. Author text: https://arxiv.org/pdf/1701.04058.

[S9] R. Bhatia, L. Elsner and G. Krause, “Bounds for the variation of the roots of a polynomial and the eigenvalues of a matrix,” Linear Algebra and its Applications 142, 195–209 (1990). DOI: https://doi.org/10.1016/0024-3795(90)90267-G. Bibliographic comparison only; the specific root bound used here is proved in A4.

[S10] NIST Digital Library of Mathematical Functions, §4.36, “Infinite Products and Partial Fractions.” https://dlmf.nist.gov/4.36.

[S11] K. V. Hovhannisyan and L. A. Correa, “Measuring the temperature of cold many-body quantum systems,” Physical Review B 98, 045101 (2018). DOI: https://doi.org/10.1103/PhysRevB.98.045101. Publisher text: https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevB.98.045101/fulltext.

[S12] P. P. Potts, J. B. Brask and N. Brunner, “Fundamental limits on low-temperature quantum thermometry with finite resolution,” Quantum 3, 161 (2019). DOI: https://doi.org/10.22331/q-2019-07-09-161.

[S13] C. W. J. Beenakker, “Quantum transport in semiconductor–superconductor microjunctions,” Les Houches lecture review (1994), arXiv:cond-mat/9406083v2 (2005), Eq. (1.2). Author text: https://arxiv.org/pdf/cond-mat/9406083. The normal-state Landauer formula is used only under the stipulated common-channel calibration.

# Analytical appendix. Complete preceding development

The following complete text preserves the earlier analytical scope and proofs. Its title, abstract, section numbering and references describe that preceding development; the current abstract and Parts A/N above state the additional results and supplied calibrations.


---
title: 'Josephson inverse response: global channel recovery, thermal spectral ambiguity and endpoint information'
author: 'Research manuscript prepared with a collaborative AI system'
date: '29 November 2026'
---

# Abstract

We study what a calibrated static current--phase response can identify about series inductance, transmission channels and a dimensionless thermal parameter. The analysis retains exact fifth-order inductance intervals, boundary rigidity, finite-observation ambiguity, and finite-channel local results, and adds three complementary conclusions. First, for exactly two distinct positive channels at zero temperature and known common current scale, derivatives through order seven identify the parameters globally. Four sufficiently small fixed-ratio phase readings consequently identify all parameters on each fixed strict compact class, with the sharp aperture exponent seven near an interior fold. Second, with an unknown thermal parameter and unknown effective spectral weights, a complete analytic response determines the inductance in the full positive-measure class. It determines the temperature parameter and spectrum whenever the positive transparencies are bounded away from zero, including every finite positive microscopic spectrum; unknown current scale and integer multiplicities retain only an explicit duplication ambiguity. Independently known physical total weight removes the support-gap requirement. Without either restriction, a classical thermal resolvent representation yields an exact temperature--spectrum exchange: distinct temperatures can have identical complete responses, including same-prefactor integer infinite-channel realizations of finite conductance. Finite truncations give whole-curve near-equivalence, even with the same known growing channel count and distinct channels, and an exact discontinuous deterministic minimax risk over the unbounded finite-count union. This persists with a common known nonzero slope, a fixed gap from unit transparency, and at least one uniformly strong channel; neither vanishing signal nor convergence to a sinusoidal response explains the construction. Third, for one calibrated perfectly transmitting channel, the zero-current slope and the endpoint phase of its statically regular branch give a complete global inverse classification. At low temperature this endpoint experiment has polynomial precision requirements, whereas a fixed-aperture whole current curve can conceal order-one relative differences in inverse temperature at exponentially small error. These are different specified observation models; the results do not infer noisy switching thresholds, quantum spectra, or temperature independently of an unknown energy gap.

# 1. Problem, observations and reading guide

Higher Josephson harmonics can reflect transmission structure, circuit inductance, and measurement assumptions. Willsch et al. [R1] study harmonics using transmission-channel models and quantum spectroscopy; Kim et al. [R2] distinguish inductive and intrinsic mechanisms through scaling across devices. Few-mode current--phase fitting, temperature calibration and systematic amplitude uncertainties already occur in Spanton et al. [R8] and Hart et al. [R9]. Baumgartner et al. [R4] use Josephson inductance as a probe of highly transmitting junctions. The question here is a mathematical one within a specified static model: which unknown parameters are uniquely determined by a given ideal observation, and which remain indistinguishable when that observation has bounded error? We do not claim that these papers state our exact inverse propositions as named open conjectures, or that the present results replace their different experimental observation operators.

The effective zero-temperature model is


$$
f(\theta)=A\sin\theta\int_{[0,1]}(1-T\sin^2(\theta/2))^{-1/2}\,d\nu(T),
\qquad \phi=\theta+\kappa f(\theta),\qquad I(\phi)=f(\theta). \tag{1}
$$


Here $A>0$, $\kappa\ge0$, and $\nu$ is a Borel probability measure. In electrical units $\kappa=2\pi L/\Phi_0$. The positive derivative $1+\kappa A$ makes the branch at zero analytic and locally unique. A finite microscopic model instead has the constrained weights


$$
f(\theta)=C\sum_{j=1}^{N}\frac{\tau_j\sin\theta}{\sqrt{1-\tau_j\sin^2(\theta/2)}},
\qquad C>0,\quad 0< \tau_j\le1. \tag{2}
$$


It gives $A=C\sum_j\tau_j$ and $\nu=\sum_j\tau_j\delta_{\tau_j}/\sum_j\tau_j$. Arbitrary effective weights are therefore a larger class. An effective atom at zero is a sinusoidal component, whereas a closed microscopic channel carries no current and is excluded from the channel count. The thermal model in Section 17 preserves this distinction and explicitly separates the physical total weight from the thermal intrinsic slope.

The complete analytic germ means exact current values in some neighborhood, equivalently all Taylor coefficients, with analytic continuation used only in the uniqueness proof. A finite jet contains only the specified derivatives. Finite phase readings, a corrupted whole curve on a fixed interval, and a branch-domain endpoint are different data. Their conclusions are summarized below; no observation is silently supplied to another experiment.

| Model and calibration | Observation | Result and location |
|---|---|---|
| Effective zero-temperature positive mixture | Three leading odd derivatives | Exact compatible inductance interval and sharp boundary stability, Sections 2--4 and 12 |
| Fixed finite microscopic count, known current scale | Finite derivatives or small-aperture currents | Generic local threshold and two-channel fold obstruction, Sections 13--14 |
| Strictly two microscopic channels, known scale, zero temperature | Four leading odd derivatives; four sufficiently small fixed-ratio currents on a fixed compact class | Global uniqueness and global finite-current recovery, Section 16 |
| Unknown thermal parameter and arbitrary positive effective spectrum | Complete analytic germ | Inductance always unique; temperature and spectrum unique with a positive support gap or known physical total weight, Sections 17.2--17.4 |
| Weak channels accumulating at zero, no total-weight calibration | Complete germ, or a bounded-error whole curve for finite approximants | Exact exchange ambiguity and discontinuous uniform thermal risk, Sections 17.5--17.8 |
| One perfectly transmitting channel, known scale and phase calibration | Zero-current slope and static branch endpoint | Exact inverse classification and sharp low-temperature precision law, Section 18 |

Sections 2--15 retain the previous exact statements and proofs, including results whose scope is explicitly local. Section 16 strengthens the two-channel statements to global recovery. Section 17 changes the thermal inverse question from fifth-order matching to full-response identification and its failure at unbounded spectral complexity. Section 18 analyzes an additional branch-domain observation. Symbols are local to each section; in Section 16 the normalized inductance is $\lambda=C\kappa$, and in Sections 17--18 the inverse-temperature parameter is $\xi=\Delta/(2k_BT)$, with $\xi=\infty$ denoting zero temperature. Inferring $T$ from $\xi$ requires a known gap or a prescribed gap--temperature relation. Unknown phase distortions, nonlinear circuit environments and quantum energy spectra are outside the model.

Classical moment inversion, inverse-function arguments and the thermal partial fraction formula are tools, rather than novelty claims [R3, R6, R10--R14]. The proposed contribution is the exact geometry, model-specific ambiguity, and observation-specific precision conclusions proved below.

# 2. Derivative and moment reduction

Write $m_1=\int T\,d\nu$, $m_2=\int T^2\,d\nu$. Expansion at zero gives


$$
\frac{\sin\theta}{\sqrt{1-T\sin^2(\theta/2)}}
=\theta+\left(\frac T8-\frac16\right)\theta^3
+\left(\frac{3T^2}{128}-\frac T{32}+\frac1{120}\right)\theta^5+O(\theta^7).
$$


The remainder is locally uniform for $T\in[0,1]$, because the binomial series converges uniformly in a complex neighborhood of zero. Consequently


$$
r=\frac{f'''(0)}A=-1+\frac34m_1,\qquad
s=\frac{f^{(5)}(0)}A=1-\frac{15}4m_1+\frac{45}{16}m_2. \tag{3}
$$


Put $a=I'(0)>0$, $p=-I'''(0)/a$, $S=I^{(5)}(0)/a$, and $x=(1+\kappa A)^{-1}=1-\kappa a$. Series inversion, an established circuit-expansion operation [R6], gives


$$
a=Ax,\qquad -p=rx^3,\qquad S=x^5\{s-10(1-x)r^2\}. \tag{4}
$$


For an explicit verification, if $f(\theta)=A\theta+B\theta^3+D\theta^5+O(\theta^7)$, the inverse of $\phi=(1+\kappa A)\theta+\kappa B\theta^3+\kappa D\theta^5+O(\theta^7)$ is


$$
\theta=x\phi-\kappa Bx^4\phi^3+
(3\kappa^2B^2x^7-\kappa Dx^6)\phi^5+O(\phi^7).
$$


Substitution yields $I'''=f'''x^4$ and $I^{(5)}=f^{(5)}x^6-10\kappa(f''')^2x^7$, proving (4).

**Lemma 1 (two-moment realizability).** A pair $(m_1,m_2)$ is realized by a probability measure on $[0,1]$ exactly when


$$
0\le m_1\le1,\qquad m_1^2\le m_2\le m_1. \tag{5}
$$


Necessity follows from variance nonnegativity and $T^2\le T$. If $m_1=0$, use $\delta_0$. Otherwise $m_2>0$ and the measure


$$
\nu=\left(1-\frac{m_1^2}{m_2}\right)\delta_0+
\frac{m_1^2}{m_2}\delta_{m_2/m_1} \tag{6}
$$


has the required moments, proving sufficiency. This elementary truncated moment fact is used as a classical tool, not claimed as a new theorem.

# 3. Exact inductance interval

For $p>0$, set $t=p^{1/3}$ and $B=\min((4p)^{1/3},1)$. Define, for $x>0$,


$$
\ell_p(x)=x^5-5px^2+10p^2-\frac{5p^2}{x},\qquad
u_p(x)=-\frac{x^5}4+\frac{5px^2}4+10p^2-\frac{10p^2}{x}. \tag{7}
$$


**Theorem 2 (complete fifth-order set identification).** For a proposed nonnegative $\kappa$, the data $(a,p,S)$ are realized by (1) if and only if


$$
0< p\le1,\qquad x=1-a\kappa\in[t,B],\qquad
\ell_p(x)\le S\le u_p(x). \tag{8}
$$


Every feasible point has a realization with at most two effective transparency atoms. The compatible inductances form a compact interval, possibly a singleton; if there is no feasible $x$, there is no compatible model.

**Proof.** For a model, $x\in(0,1]$. By (3), $-1\le r\le-1/4$, so $p\le x^3\le4p$. Conversely, for such $x$, define


$$
r=-p/x^3,\quad s=S/x^5+10(1-x)p^2/x^6,\quad
m_1=\frac43(1+r),\quad m_2=\frac{16}{45}(s+4+5r). \tag{9}
$$


The constraints on $m_2$ in (5) are precisely


$$
1+5r+5r^2\le s\le-\frac{1+5r}4,
$$


which give (8) after multiplication by $x^5$. Formula (6), $A=a/x$ and $\kappa=(1-x)/a$ construct a model realizing all three derivatives. Finally,


$$
\ell_p'(x)=\frac{5(x^3-p)^2}{x^2},\qquad
u_p'(x)=\frac{5(4p-x^3)(x^3+2p)}{4x^2}, \tag{10}
$$


and


$$
u_p(x)-\ell_p(x)=\frac{5(x^3-p)(4p-x^3)}{4x}. \tag{11}
$$


Both boundary functions are strictly increasing on any nondegenerate subinterval of $[t,B]$: their derivatives are nonnegative and vanish only at an endpoint. Thus $\{x:u_p(x)\ge S\}$ and $\{x:\ell_p(x)\le S\}$ are intervals whose intersection is closed. Reversing the affine coordinate $\kappa=(1-x)/a$ proves the interval assertion. $\square$

If $S=\ell_p(t)=u_p(t)$ the only feasible $x$ is $t$. Otherwise the left endpoint $x_-$ is the unique root $u_p(x_-)=S$, provided it exists in $[t,B]$. The right endpoint is $x_+=B$ when $S\ge\ell_p(B)$, and otherwise the unique root $\ell_p(x_+)=S$. The inductance interval is $[(1-x_+)/a,(1-x_-)/a]$.

**Corollary 3 (complete observable region).** There is some realization of $(a,p,S)$ if and only if $a>0$, $0< p\le1$, and


$$
10p^2-9p^{5/3}\le S\le
\begin{cases}
10p^2-9\,4^{-1/3}p^{5/3},&0< p\le1/4,\\
(5p-1)/4,&1/4\le p\le1.
\end{cases} \tag{12}
$$


Indeed, the lower endpoint is $\ell_p(t)$ and the upper endpoint is $u_p(B)$. The union of $[\ell_p(x),u_p(x)]$ over $x\in[t,B]$ has no gaps: for an $S$ in (12), monotonicity supplies a root of $u_p(x)=S$, where $\ell_p(x)\le S$. The lower boundary is realized by $\delta_0$. The upper boundary is realized by $\delta_1$ when $p\le1/4$, and by a mixture on $\{0,1\}$ with $\kappa=0$ when $p\ge1/4$.

For strictly positive effective transparencies, (5) must instead have $m_1>0$ and $m_2< m_1$, except for $m_1=m_2=1$. These conditions suffice: if the variance $v=m_2-m_1^2$ is positive, choose $0< \alpha< m_1$ sufficiently small and put $\beta=m_1+v/(m_1-\alpha)< 1$; the two-point distribution on $\{\alpha,\beta\}$ with mean $m_1$ has variance $v$. If $v=0$, use $\delta_{m_1}$. This describes exactly which closed-model endpoints are lost. It does not turn arbitrary effective weights into integer channel multiplicities.

# 4. Boundary rigidity and sharp stability

**Theorem 4 (nonnegative defect identity).** For any realization in Theorem 2, let


$$
\Delta=S-(10p^2-9p^{5/3}),\qquad t=p^{1/3}.
$$


Then


$$
\Delta=\frac{(x-t)^3}{x}
(x^3+3tx^2+6t^2x+5t^3)
+\frac{45}{16}x^5\operatorname{Var}_\nu(T). \tag{13}
$$


**Proof.** Substituting $m_2=m_1^2+\operatorname{Var}(T)$ into (3)--(4) gives $S=\ell_p(x)+(45/16)x^5\operatorname{Var}(T)$. Since $p=t^3$, direct expansion of $\ell_p(x)-\ell_p(t)$ factors as the first term of (13). Both terms are nonnegative because $x\ge t>0$. $\square$

Consequently $\Delta=0$ if and only if $x=t$ and $\nu=\delta_0$. The corresponding parameters are uniquely $\kappa_0=(1-t)/a$ and $A_0=a/t$. This is identification inside the full closed mixture class, not merely exclusion of the zero-inductance submodel.

Moreover,


$$
0\le\kappa_0-\kappa\le\frac1a\left(\frac\Delta{15t^2}\right)^{1/3},\quad
\mathbb E T\le4\left(\frac\Delta{15t^5}\right)^{1/3},\quad
\operatorname{Var}(T)\le\frac{16\Delta}{45t^5}. \tag{14}
$$


To prove the first bound, write


$$
\ell_p(x)-\ell_p(t)=\int_t^x5(u-t)^2(u+t+t^2/u)^2\,du
\ge15t^2(x-t)^3,
$$


using $u+t^2/u\ge2t$. For the mean, $m_1=\frac43[1-(t/x)^3]\le4(x-t)/t$. The variance bound follows directly from (13).

The exponent $1/3$ cannot be improved uniformly near this boundary. Fix $0< p< 1$ and take $\nu=\delta_\mu$ with $\mu>0$ small and $x=t(1-3\mu/4)^{-1/3}< 1$. Then


$$
\Delta=\frac{15}{64}t^5\mu^3+O(\mu^4),\qquad
\kappa_0-\kappa=\frac{t}{4a}\mu+O(\mu^2). \tag{15}
$$


Thus a bound with $\Delta^\gamma$ and any $\gamma>1/3$ fails for a fixed finite constant along these valid models. This first statement fixes $p$; Section 12 propagates joint observation uncertainty and proves the corresponding sharp deterministic exponent.

# 5. The initial source-exclusion consequence

For $\nu=\delta_0$ and $b=\kappa A>0$, direct substitution gives


$$
r_{\rm obs}=-(1+b)^{-3},\qquad s_{\rm obs}=(1-9b)(1+b)^{-6}.
$$


If these data were instead interpreted with $\kappa=0$, their inferred moment variance would be


$$
-\frac{16b^3(b^3+6b^2+15b+15)}{45(1+b)^6}< 0. \tag{16}
$$


Therefore no zero-inductance mixture in (1) can produce these three derivatives. Orders one and three alone do admit a zero-inductance single effective transparency when $0< b\le4^{1/3}-1$, after the amplitude is adjusted. Hence fifth order is the first additional odd derivative that distinguishes these models in that range. The discrepancy is cubic in small $b$, so the identity alone does not establish practical resolution.

# 6. A finite-observation exclusion certificate

The derivative criterion has a direct counterpart that does not extract numerical derivatives. This section concerns the zero-inductance submodel at finite internal/external phases $0< \phi< \pi$. Put $z=\sin^2(\phi/2)$ and


$$
H(z)=\frac{I(\phi)}{\sin\phi}
=A\int(1-Tz)^{-1/2}\,d\nu(T),\qquad W(z)=H(z)^{-2}. \tag{17}
$$


**Theorem 5 (three-point certificate).** For every zero-inductance mixture, $W$ is concave on $[0,1)$. It is strictly concave unless $\nu$ is supported at one transparency, in which case $W(z)=A^{-2}(1-Tz)$ is affine. For $0\le z_1< z_2< z_3< 1$, let $\lambda=(z_3-z_2)/(z_3-z_1)$. Then


$$
\lambda W(z_1)+(1-\lambda)W(z_3)-W(z_2)\le0. \tag{18}
$$


The concavity principle is classical: for a finite mixture, $A^2W$ is the power mean of order $-1/2$ of the positive affine functions $1-Tz$. It is a direct instance of weighted quasi-arithmetic mean concavity, for example [R7, Theorem 4.5], with generator $x^{-1/2}$ and ratio $f'/f''=-2x/3$. Approximation extends the statement to a probability measure. We give the direct variance proof to record strictness and normalization; the contribution claimed here is the Josephson source-exclusion application and its explicit error-bar certificate, not a new general concavity principle.

**Proof.** On each compact subinterval of $[0,1)$ all derivatives can be taken under the integral by uniform boundedness. Introduce the tilted probability measure $d\nu_z=(1-Tz)^{-1/2}d\nu/\int(1-Tz)^{-1/2}d\nu$ and $U=T/(1-Tz)$. Direct differentiation gives


$$
H'/H=\tfrac12\mathbb E_{\nu_z}U,\qquad
H''/H=\tfrac34\mathbb E_{\nu_z}U^2,
$$


and hence


$$
W''(z)=-\frac32H(z)^{-2}\operatorname{Var}_{\nu_z}(U)\le0. \tag{19}
$$


The tilt has a strictly positive density and $T\mapsto T/(1-Tz)$ is injective. Thus the variance vanishes exactly for a one-point spectrum. Concavity gives (18). $\square$

Suppose three measured currents have validated bounds $0< L_i\le I(\phi_i)\le U_i$, with known phases $0< \phi_1< \phi_2< \phi_3< \pi$. Define


$$
W_i^- =\frac{\sin^2\phi_i}{U_i^2},\qquad W_i^+=\frac{\sin^2\phi_i}{L_i^2}.
$$


The strict interval certificate


$$
\lambda W_1^-+(1-\lambda)W_3^- -W_2^+>0 \tag{20}
$$


excludes every zero-inductance mixture. This implication is exact and uses no Taylor truncation. It requires validated phase calibration and current error bars. The condition is sufficient, not a complete characterization of all three-point data.

For any positive analytic odd current with derivative ratios $r_o=I'''(0)/a$, $s_o=I^{(5)}(0)/a$, expansion of (17) gives


$$
W''(0)=-\frac8{15a^2}(s_o-1-5r_o-5r_o^2). \tag{21}
$$


For a pure sinusoid with $b=\kappa A>0$, equation (16) therefore gives $W''(0)>0$. By continuity, $W$ is strictly convex on some sufficiently small interval. Any three points there violate (18). This proves existence of a finite-data witness for each fixed $b>0$. It does not supply a uniform large separation: the curvature is of order $b^3/a^2$ at small $b$, and equally spaced small $z$ have a witness of order $b^3(\Delta z)^2/a^2$. The actual error budget must resolve this signal.

# 7. Exact complete-response identifiability

**Theorem 6 (complete analytic germ).** If two triples $(\kappa,A,\nu)$ in (1) generate the same observed current on an open interval about zero, then all three components are equal. Equality of every Taylor coefficient is equivalent. This is exact structural identifiability, with no assertion of stable numerical continuation.

**Proof.** The intrinsic germ is analytic by normal convergence of its binomial series. On imaginary phase, define the positive real function


$$
h_{A,\nu}(y)=A\sinh y\int(1+T\sinh^2(y/2))^{-1/2}\,d\nu(T),\qquad y\ge0. \tag{22}
$$


Near zero $f(iy)=ih(y)$. At any finite $y$, the denominators remain uniformly away from zero in a small complex neighborhood; thus (22) is real analytic along the entire positive axis. Setting $z=\sinh^2(y/2)$, the derivative of the single-transparency kernel is


$$
\frac{d}{dy}\frac{\sinh y}{\sqrt{1+T\sinh^2(y/2)}}
=\frac{1+2z+Tz^2}{(1+Tz)^{3/2}}>0.
$$


Integration preserves strict positivity. Also


$$
2A\sinh(y/2)\le h(y)\le A\sinh y. \tag{23}
$$


Therefore $h$ maps $[0,\infty)$ increasingly onto itself, with a real analytic inverse $v(q)$ at every finite $q\ge0$. Inverting (23) yields


$$
\operatorname{arsinh}(q/A)\le v(q)\le2\operatorname{arsinh}(q/(2A)),
$$


so $v(q)/q\to0$. Define $\Psi(q)=v(q)+\kappa q$. Near zero, $i\Psi(q)$ is exactly the inverse observed-current germ evaluated at $iq$. Equal observed germs have equal inverse germs, so their $\Psi$ functions agree near zero. Both are real analytic on the connected positive half-line. The real analytic identity principle gives equality for every $q>0$. Hence


$$
\kappa=\lim_{q\to\infty}\frac{\Psi(q)}q \tag{24}
$$


is uniquely determined. Subtraction gives equality of the inverse functions $v$, and thus of $h$ and the intrinsic germs. Their first derivative identifies $A$.

Finally divide the intrinsic germ by $A\sin\theta$ and put $z=\sin^2(\theta/2)$. The resulting analytic transform has coefficients


$$
\int(1-Tz)^{-1/2}\,d\nu=\sum_{k\ge0}\frac{\binom{2k}{k}}{4^k}
\left(\int T^k\,d\nu\right)z^k.
$$


All nonzero coefficient factors are known, so every moment of $\nu$ is identified. Polynomial approximation of continuous functions on $[0,1]$ and uniqueness of finite Borel measures identify $\nu$. These are classical compact-moment tools. The imaginary-axis construction is a proof of uniqueness, not an assumed laboratory observation or a physical continuation of a globally stable real branch. $\square$

For the microscopic class (2) with known $C$ and only positive transparencies, the identified pair $(A,\nu)$ determines the counting measure $\rho(dT)=(A/C)T^{-1}\nu(dT)$ on $(0,1]$, hence the positive-channel multiset including multiplicities. Arbitrary completely closed channels remain invisible.

# 8. Exact ambiguity of every fixed finite derivative order

**Theorem 7 (fixed microscopic channel count).** Fix an integer $n\ge0$, $N=n+1$, $C>0$, distinct $0< \tau_1^0< \cdots< \tau_N^0< 1$, and $\kappa_0\ge0$. There is a nontrivial local real analytic family of channel vectors $\tau(\kappa)$, with the same $N$ and $C$, for which the observed derivatives


$$
I'(0),I'''(0),\ldots,I^{(2n+1)}(0)
$$


all remain exactly constant. The physical parameter interval is two-sided when $\kappa_0>0$, and can be taken one-sided when $\kappa_0=0$.

**Proof.** Let $I_0$ be the initial germ and $a=I_0'(0)$. For nearby $\kappa$, the de-embedding map $\Theta_\kappa(\phi)=\phi-\kappa I_0(\phi)$ has derivative $1-\kappa a>0$ at zero. Its analytic inverse $\Phi_\kappa$ depends analytically on $\kappa$. The germ $\widetilde f_\kappa=I_0\circ\Phi_\kappa$ gives the intrinsic Taylor coefficients required to keep $I_0$ through any fixed order.

For (2), let $P_k=\sum_j\tau_j^k$. The coefficient of $\theta^{2k-1}$ is an invertible triangular linear function of $P_1,\ldots,P_k$. Its leading coefficient on $P_k$ is


$$
d_k=C\binom{2k-2}{k-1}/16^{k-1}>0. \tag{25}
$$


Indeed it comes from the leading term of $\sin\theta$ and the $(k-1)$st binomial term; every other contribution uses a lower power of the transparency. Thus the first $N$ de-embedded odd coefficients specify desired power sums $P_1(\kappa),\ldots,P_N(\kappa)$ analytically. The map from the ordered channels to these sums has Jacobian determinant


$$
\det[k\tau_j^{k-1}]_{k,j=1}^N
=N!\prod_{i< j}(\tau_j-\tau_i)\ne0. \tag{26}
$$


The inverse function theorem realizes the desired sums by a unique local ordered channel vector. Shrink the neighborhood to keep the channels distinct in $(0,1)$. Inversion and composition with a nonzero linear term preserve equality of finite jets, proving the stated derivative equality. The family is nonconstant: $P_1(\kappa)=a/[C(1-\kappa a)]$ is strictly increasing. Restriction to $\kappa\ge0$ handles the boundary case. $\square$

The theorem requires enough interior channels and does not say every boundary model is ambiguous. In particular it does not contradict the pure-sinusoid rigidity in Theorem 4. Nor does it assert ambiguity if a separately calibrated intrinsic slope is held fixed along with $I'(0)$.

# 9. Exact ambiguity of finitely many phase-current samples

This result works directly with current values, not derivatives. Fix $m\ge1$ calibrated external phases $0< \phi_1< \cdots< \phi_m$, a microscopic model with $N=m$ distinct channels in $(0,1)$ and fixed $C>0$, and $\kappa_0\ge0$. Suppose its selected internal solutions satisfy


$$
0< \theta_1^0< \cdots< \theta_m^0< \pi,\qquad
1+\kappa_0f'(\theta_i^0)>0. \tag{27}
$$


**Theorem 8 (finite-sample no-go).** Under (27), varying $\kappa$ over a nontrivial local physical interval can be compensated by varying the same $m$ channel transparencies so that all $m$ currents $I(\phi_i)$ remain exactly unchanged. If $N=m+1$ distinct channels are available, one can additionally preserve $\sum_j\tau_j$, and thus the normal conductance under the common-channel calibration model. More channels can be held fixed. The selected branches remain locally regular and stable; no global branch uniqueness is asserted.

**Proof.** Write the fixed observed currents as $J_i>0$. A candidate preserving them must have the explicit internal phases $\theta_i(\kappa)=\phi_i-\kappa J_i$. Consider


$$
F_i(\kappa,\tau)=f_\tau(\theta_i(\kappa))-J_i.
$$


With $z_i=\sin^2(\theta_i/2)$, the channel Jacobian is


$$
\partial_{\tau_j}F_i=C\sin\theta_i\,K(z_i,\tau_j),\quad
K(z,T)=\frac{1-Tz/2}{(1-Tz)^{3/2}}
=\sum_{k\ge0}(k+1)\frac{\binom{2k}{k}}{4^k}z^kT^k. \tag{28}
$$


We show this matrix is nonsingular. For strictly increasing positive nodes $x_i$ and increasing nonnegative integer exponents $k_j$, the generalized Vandermonde determinant $\det[x_i^{k_j}]$ is positive. To see nonvanishing, a nontrivial linear combination of $m$ increasing powers has at most $m-1$ distinct positive roots: divide by its lowest power, differentiate, and use Rolle's theorem inductively. The sign is constant on the connected ordered-node chamber. Coalescing the nodes to a positive point gives its sign from the Wronskian of the monomials, namely a positive power of that point times $\prod_{i< j}(k_j-k_i)>0$.

Let $K_M$ be the partial sum through exponent $M$. Finite Cauchy--Binet gives


$$
\det[K_M(z_i,\tau_j)]
=\sum_{0\le k_1< \cdots< k_m\le M}
\left(\prod_{r=1}^m a_{k_r}\right)
\det[z_i^{k_r}]\det[\tau_j^{k_r}],\quad a_k=(k+1)\binom{2k}{k}/4^k.
$$


Each summand is positive, and for $M\ge m-1$ the term with exponents $0,\ldots,m-1$ gives a positive lower bound independent of $M$. Entrywise convergence of the kernel series and continuity of the determinant preserve that bound in the limit. Thus $\det K>0$. The positive factors $C\sin\theta_i$ preserve nonsingularity. The implicit function theorem applied to $F_i=0$ produces the required channel family. Continuity preserves all strict inequalities in (27) after shrinking the interval; at $\kappa_0=0$ restrict to its positive side.

For the conductance-preserving extension, add the constraint $\sum\tau_j=$ constant and use $N=m+1$. The additional Jacobian row is $(1,\ldots,1)=K(0,\tau_j)$. The same Cauchy--Binet proof works for nodes $0,z_1,\ldots,z_m$: all summands are nonnegative by continuity and the consecutive-exponent term is still strictly positive. This completes the proof. $\square$

**Corollary 9 (auxiliary calibration boundary).** If the intrinsic slope $A$ is independently known and the exact derivative $a=I'(0)$ is observed, then


$$
\kappa=1/a-1/A. \tag{29}
$$


This is the usual inverse-slope addition rule, not a new physical effect. It does not contradict Theorem 8: finitely many values at positive phases do not contain the exact derivative at zero. The no-go theorems concern the specified finite observation schemes, not every possible additional measurement.
# 10. A finite-temperature obstruction to fifth-order identification

The preceding zero-temperature rigidity does not extend uniformly to positive temperature. Fix a finite thermal parameter $\xi>0$ and define


$$
h_\xi(z)=\frac{\tanh(\xi\sqrt{1-z})}{\sqrt{1-z}\tanh\xi}
=1+\alpha z+\beta z^2+O(z^3),\qquad
f_{\xi,\mu}(\phi)=\sin\phi\int h_\xi(T\sin^2(\phi/2))\,d\mu(T). \tag{30}
$$


This is the normalized equilibrium short-junction kernel [R4], with $\xi=\Delta_{\rm gap}/(2k_B T_{\rm temp})$. Its common positive linear scale has been removed. This section concerns arbitrary effective positive weights and does not claim a realization by exactly two microscopic channels with integer degeneracies.

**Lemma 10 (thermal coefficient inequality).** For every finite $\xi>0$, $\alpha>0$, $\beta>0$, and


$$
K=\frac{10\beta}{3\alpha^2}< 5. \tag{31}
$$


**Proof.** Let $y=2\xi$, $s=\sinh y$, $c=\cosh y$, and $\eta=1-y/s$. Direct differentiation of (30) gives


$$
\alpha=\eta/2,\qquad \beta=\frac{3\eta-y^2/(c+1)}8. \tag{32}
$$


The positive-coefficient series for $\sinh y-y$ proves $\alpha>0$. For $\beta$, multiply its numerator by $s(c+1)>0$. The result is


$$
3(s-y)(c+1)-y^2s
=\sum_{n\ge2}\frac{3\cdot4^n-4n(n+2)}{(2n+1)!}y^{2n+1}>0.
$$


Indeed, $D_n=3\cdot4^n-4n(n+2)$ has $D_2=16$ and $D_{n+1}=4D_n+12n^2+16n-12>0$ for $n\ge2$. Absolute convergence justifies collecting these terms. Finally $K< 5$ is algebraically equivalent to


$$
3\sinh y< y(\cosh y+2).
$$


The difference of the right side and left side is $\sum_{n\ge2}(2n-2)y^{2n+1}/(2n+1)!>0$. This proves (31). At zero temperature, corresponding to $\xi\to\infty$, the limits are $\alpha\to1/2$, $\beta\to3/8$ and $K\to5$. $\square$

**Theorem 11 (thermal fifth-order matching at every positive temperature).** Define


$$
b_*(\xi)=\min\left\{\frac12,\frac{3(5-K)}{10},\frac{\alpha K}{20}\right\}>0. \tag{33}
$$


For every $0< b\le b_*(\xi)$, there is a probability distribution $\mu$ supported on two distinct points strictly inside $(0,1)$, both with positive weights, such that the zero-inductance thermal current $f_{\xi,\mu}$ agrees through derivative order five with the unit-slope inductive sinusoid


$$
g_b(\phi)=(1+b)\sin\theta_b(\phi),\qquad
\phi=\theta_b+b\sin\theta_b. \tag{34}
$$


**Proof.** Put $d=1+b$. The target derivatives are $r=-d^{-3}$ and $q=(10-9d)/d^6$. Thermal mixture differentiation gives


$$
r=-1+\frac32\alpha m_1,\qquad
q=1-\frac{15}2\alpha m_1+\frac{15}2\beta m_2.
$$


Thus the required moments are $u=2(1+r)/(3\alpha)$ and $v=2(q+4+5r)/(15\beta)$. Direct factorization gives


$$
\frac v{u^2}=\frac{Q(d)}K,\qquad
Q(d)=4+\frac{3(d+2)}{(d^2+d+1)^2}. \tag{35}
$$


Here $Q(1)=5$, $Q'(d)=-9(d^2+3d+1)/(d^2+d+1)^3< 0$, and $Q(d)>4$ for finite $d>1$. Moreover


$$
0< 5-Q(d)\le\frac53(d-1),
$$


because $5-Q(d)=(d-1)(d^3+3d^2+6d+5)/(d^2+d+1)^2$ and


$$
5(d^2+d+1)^2-3(d^3+3d^2+6d+5)
=(d-1)(5d^3+12d^2+18d+10)\ge0.
$$


Condition (33) therefore implies $Q(d)\ge(5+K)/2>K$. Also $1-d^{-3}< 3b$ gives $0< u< 2b/\alpha\le K/10< 1/2$. Consequently


$$
u^2< v< u/2.
$$


Take


$$
T_- =u/2,\quad T_+=2v/u-u,\qquad
w_- =\frac{4(v-u^2)}{4v-3u^2},\quad
w_+=\frac{u^2}{4v-3u^2}. \tag{36}
$$


The strict inequalities just proved imply $0< T_-< u< T_+< 1-u< 1$ and $0< w_-,w_+< 1$. Algebra verifies $w_-+w_+=1$, $w_-T_-+w_+T_+=u$, and $w_-T_-^2+w_+T_+^2=v$. Thus $\mu=w_-\delta_{T_-}+w_+\delta_{T_+}$ has precisely the required moments. Both currents are odd, vanish at zero and have unit first derivative, so equality of the third and fifth derivatives proves equality of all derivatives through five. $\square$

The bound (33) is sufficient; the exact maximal interval in the same effective model is obtained in Section 15. It tends to zero as $\xi\to\infty$. Thus the theorem neither contradicts the zero-temperature exclusion nor says thermal corrections dominate in a particular cryogenic experiment. It proves a precise failure of a universal positive-temperature version of that exclusion, even when temperature is known. It also does not assert equality of the full analytic germs.

# 11. Reproducible certificates and scientific limits

The accompanying scripts are evidence for specified finite computations, not substitutes for the analytic proofs.

1. The symbolic script checks 14 identities: the two monotonicity derivatives, boundary gap, exact defect factorization, apparent variance, inverse-series composition, sensitivity kernel, cubic asymptotic coefficient, thermal ratio and atom identities. All equalities reduce exactly to zero over symbolic rational expressions.
2. An exact rational certificate uses $A=1$, $b=1/2$ and $z=(1/100,2/100,3/100)$. Its current centers are $(0.133291309816,0.188440436809,0.230712432649)$ with absolute error $10^{-7}$ at each point. Alternating Taylor bounds enclose the phase and implicit sinusoidal solution; the robust margin in (20) is strictly greater than $10^{-5}$. Decimal centers are exact rationals in this certificate, not measured device data.
3. A rational interval certificate at $\xi=1$, $b=1/100$ verifies (33)--(36). It encloses $K$ between $4.189158459159289$ and $4.189158459159290$, and gives transparencies in $(0.043710133361728,0.043710133361729)$ and $(0.120573198884259,0.120573198884260)$. The lower-atom weight lies in $(0.431324615215670,0.431324615215671)$. The interval calculations use an exact Taylor enclosure of $\exp(2)$ and rational arithmetic. The general theorem is proved independently above.

The current study leaves several distinctions intact. The interval characterization is complete for the effective closed mixture class, while Theorems 7--8 give exact non-identifiability in specified finite microscopic classes. The concavity test is only a necessary-condition rejection certificate. Complete-germ uniqueness alone does not provide a stable finite-data reconstruction procedure. Section 14 supplies a separate, direct finite-current recovery theorem in a fixed local two-channel class with known scale. Equation (14) initially fixes $a,p$; Section 12 gives an explicit joint-error extension on compact positive-slope, positive-$p$ ranges. No stochastic sampling-rate claim follows from that deterministic bound. The thermal theorem concerns finite jets and arbitrary positive mixture weights. We do not infer low-temperature experimental dominance from its high- or intermediate-temperature example.

The physical assumptions include an equal-gap short-junction constitutive model, equilibrium occupations for the stated temperature, calibrated phases and static classical series inductance. Full-circuit quantum dynamics, environmental nonlinearities, finite junction length, non-equilibrium quasiparticles and unknown phase distortion require separate analysis. In particular Akhmerov [R3] derives response constraints beyond the short-junction limit; those results do not license transplanting the present zero-temperature boundaries to arbitrary junctions. The new non-ergodic area-scaling study [R5] further motivates caution about cross-device distribution assumptions; only its abstract and metadata were available here.

The inverse geometry established so far consists of complete fifth-order inductance intervals and rigidity, exact finite-observation ambiguity, a finite-point exclusion certificate, complete-germ uniqueness and a sufficient thermal matching region. Sections 13--15 add exact fixed-channel fiber geometry, a sharp finite-aperture precision law and the full thermal matching frontier. The Andreev kernel, elementary moment inequalities, Cauchy--Schwarz, analytic inverse and identity theorems, Vandermonde determinants and compact-moment determinacy are established ingredients. A limited search did not locate the same combined statements; global originality, external peer review and flagship-level impact are not claimed by this manuscript.

# 12. Joint-error stability at the sinusoidal boundary

The fixed-$p$ stability statement has an explicit extension to jointly uncertain derivatives. Write $g(p)=10p^2-9p^{5/3}$. Fix an ideal boundary datum $a_0>0$, $0< p_0< 1$, $S_0=g(p_0)$, with $\kappa_0=(1-p_0^{1/3})/a_0$.

**Corollary 12 (sharp joint deterministic exponent).** Suppose another feasible zero-temperature model has normalized data satisfying


$$
|a-a_0|\le\delta_a< a_0/2,\quad |p-p_0|\le\delta_p< p_0/2,\quad |S-S_0|\le\delta_S.
$$


Put $a_-=a_0-\delta_a$, $p_-=p_0-\delta_p$, $p_+=\min(1,p_0+\delta_p)$, $M=20p_++15p_+^{2/3}$ and $E=\delta_S+M\delta_p$. Then


$$
|\kappa-\kappa_0|\le
\frac{\delta_a}{a_-a_0}
+\frac{\delta_p}{3a_0p_-^{2/3}}
+\frac1{a_-}\left(\frac{E}{15p_-^{2/3}}\right)^{1/3}. \tag{37}
$$


The transparency mean and variance obey


$$
\mathbb E T\le4\left(\frac{E}{15p_-^{5/3}}\right)^{1/3},\qquad
\operatorname{Var}(T)\le\frac{16E}{45p_-^{5/3}}. \tag{38}
$$


If the raw derivatives $c=I'''(0)$ and $e=I^{(5)}(0)$ have error bounds $\epsilon_c,\epsilon_e$ about $c_0=-a_0p_0$, $e_0=a_0S_0$, and $|a-a_0|\le\epsilon_a< a_0/2$, one may take


$$
\delta_a=\epsilon_a,\qquad
\delta_p=\frac{\epsilon_c+p_0\epsilon_a}{a_0-\epsilon_a},\qquad
\delta_S=\frac{\epsilon_e+|S_0|\epsilon_a}{a_0-\epsilon_a}, \tag{39}
$$


provided the stated $\delta_p< p_0/2$ condition is met.

**Proof.** On $[p_-,p_+]$, the derivative $g'(p)=20p-15p^{2/3}$ has absolute value at most $M$. Hence the nonnegative defect $\Delta=S-g(p)$ of the feasible model is at most $E$. Apply (14) with $t=p^{1/3}$ to compare $\kappa$ to the boundary parameter $k_b(a,p)=(1-p^{1/3})/a$. Separately,


$$
|k_b(a,p)-k_b(a_0,p_0)|
\le\frac{\delta_a}{a_-a_0}+\frac{\delta_p}{3a_0p_-^{2/3}},
$$


by inverse-slope subtraction and the derivative of the cube root. Combining the two bounds gives (37), and (38) follows by the same monotone substitutions in (14). The normalized-ratio identities give (39) directly, with denominators bounded below by $a_0-\epsilon_a$.

The exponent remains optimal for joint-error boxes: the family in (15) has $a=a_0$, $p=p_0$, $|S-S_0|=\Delta$ and parameter separation proportional to $\Delta^{1/3}$. The ideal boundary model and this perturbed model are both consistent with a data report centered at $(a_0,p_0,S_0)$ with $S$-error radius $\Delta$. Any estimator receiving only that report has worst-case error at least half their parameter separation. Thus no uniformly smaller exponent-based bound $O(\epsilon^\gamma)$ with $\gamma>1/3$ can hold near this boundary; (37) gives $O(\epsilon^{1/3})$ when the three radii are $O(\epsilon)$. This is a deterministic measurement-error statement, not a sample-complexity or stochastic-noise theorem. $\square$

# 13. Fixed microscopic complexity: exact jet geometry

Throughout this section, the integer $N\ge1$ and common prefactor $C>0$ are known, $\lambda\ge0$, and $0< \tau_1< \cdots< \tau_N< 1$, unless an explicit limiting argument is being used. Thus channel relabeling has been removed and channel collisions and endpoints are excluded.

For the known physical prefactor $C>0$, set $J=I/C$ and $\lambda=C*\kappa$. Then


$$
f_\tau(\theta)=\sum_{j=1}^N\frac{\tau_j\sin\theta}{\sqrt{1-\tau_j\sin^2(\theta/2)}},\qquad
\phi=\theta+\lambda f_\tau(\theta),\qquad J(\phi)=f_\tau(\theta).
$$


It therefore suffices to prove statements with prefactor one. Physical currents and inductance are recovered by the known linear rescalings. The assumed $\lambda\ge 0$ implies a unique odd analytic branch near zero. No assertion of global hysteresis-free response is used.

## 13.1. An exact Jacobian criterion for every channel count

Write


$$
c_k=\binom{2k}{k}/4^k,\quad P_r=\sum_j\tau_j^r,\quad
F(z)=\sum_j\frac{\tau_j}{\sqrt{1-\tau_jz}}=\sum_{k\ge0}c_kP_{k+1}z^k,
$$



$$
H_k=\sum_{\ell=0}^kc_\ell c_{k-\ell}P_{\ell+1}P_{k-\ell+1},\quad H_{-1}=0,
\quad h_k=(H_k-H_{k-1})/c_k.
$$


Let $q(t)=\prod_j(t-\tau_j)=\sum_{k=0}^N q_k t^k$ and define


$$
R_N(\tau)=\sum_{k=0}^Nq_kh_k. \tag{FC1}
$$


**Theorem 13.1 (generic local threshold).** The Jacobian of the first $N+1$ odd derivatives of $J$, as a map from $(\tau_1,\ldots,\tau_N,\lambda)$, is nonsingular exactly when $R_N(\tau) \ne  0$. This criterion is independent of the nonnegative inductance. $R_N$ is a nonzero polynomial, with rational coefficients. Consequently $N+1$ odd derivatives are generically locally sufficient, and $N$ are nowhere locally sufficient in the stated distinct interior class.

**Proof.** At a fixed base model, differentiating the implicit circuit equation at fixed external phase gives


$$
\delta J(\phi)=\frac{\delta f(\theta)-f(\theta)f'(\theta)\,\delta\lambda}{1+\lambda f'(\theta)}.
$$


Composition with the invertible odd germ $\theta(\phi)$ and multiplication by the analytic nonzero denominator are invertible triangular transformations on every finite odd jet. Dividing an odd germ by $\sin(\theta)$ and replacing $z=\sin^2(\theta/2)$ likewise is an invertible triangular transformation from coefficients through degree $2M-1$ to coefficients through degree $M-1$. Thus the relevant rank can be computed using $\delta f/\sin(\theta)-f f'/\sin(\theta) \delta \lambda$.

Channel differentiation gives


$$
\frac{\partial_{\tau_j}f}{\sin\theta}
=\frac{1-\tau_jz/2}{(1-\tau_jz)^{3/2}}
=\sum_{k\ge0}(k+1)c_k\tau_j^kz^k.
$$


Since $\sin^2(\theta)=4z(1-z)$ and $\cos(\theta)=1-2z$,


$$
\frac{ff'}{\sin\theta}=(1-2z)F^2+2z(1-z)FF'
=\sum_{k\ge0}(k+1)(H_k-H_{k-1})z^k.
$$


After division of row $k$ by the positive number $(k+1)c_k$, the matrix has rows


$$
(\tau_1^k,\ldots,\tau_N^k,-h_k),\quad k=0,\ldots,M-1. \tag{FC2}
$$


For $M=N+1$, replace its final row by the sum with coefficients $q_0,\ldots,q_N$. This operation has determinant one because $q_N=1$. Its first $N$ entries vanish and the last is $-R_N$. The remaining $N\times N$ determinant is the nonzero Vandermonde. This proves the exact criterion.

For nontriviality, when $N=1$, direct substitution gives $R_1(t)=t^2(t-2)$. For $N\ge 2$, evaluate the polynomial at the boundary tuple $(t,0,\ldots,0)$, where $0< t< 1$. There $P_r=t^r$, $H_k=t^{k+2}$, and $q(x)=x^{N-1}(x-t)$. Hence


$$
R_N(t,0,\ldots,0)
=t^{N+1}(t-1)(1/c_N-1/c_{N-1})< 0.
$$


The last inequality follows from $c_N/c_{N-1}=(2N-1)/(2N)< 1$. This boundary evaluation only proves that the polynomial is nonzero; it does not extend the physical parameter class to closed channels. Its zero set has empty interior and measure zero in each open ordered chamber, and interior distinct tuples approaching the displayed boundary have nonzero values. The inverse function theorem gives local analytic recovery off this proper algebraic set. Earlier Theorem 7 supplies a nontrivial exact curve preserving the first $N$ derivatives at every distinct interior point, including a one-sided physical curve when $\lambda=0$; thus $N$ cannot suffice. This proves the generic minimum and its precise local interpretation. $\square$

An independent algebraic check, not needed for the proof, is the coalescent evaluation


$$
R_N(t,\ldots,t)=(-1)^N N^2t^{N+1}\frac{2N-t}{2N-1},\quad N\ge1.
$$


The formula follows from $\sum_{k=0}^N(-1)^{N-k}\binom{N}{k}/c_k=(-1)^{N+1}/(2N-1)$. Coalescent tuples themselves do not have a nonzero ordered-channel Vandermonde.

## 13.2. One channel: global finite identification

Let $N=1$ and $\tau=s\in(0,1)$. Put


$$
a=J'(0)>0,\qquad u=-J'''(0)/a^4.
$$


Then


$$
u=\frac{1-3s/4}{s^3},\qquad \lambda=1/a-1/s. \tag{FC3}
$$


The function of $s$ has derivative $(-3+3s/2)/s^4< 0$ on $(0,1)$. Thus the first and third derivatives globally identify the one-channel model whenever it is feasible. Feasibility is simply that the unique root belongs to $(0,1)$ and is at least $a$. The first derivative alone permits the exact curve $\lambda=1/a-1/s$; hence the third-order cutoff is sharp for this class. This is a global statement, unlike Theorem 13.1 for arbitrary $N$.

## 13.3. Two channels: exact one-dimensional reduction

Fix $N=2$, let


$$
s=\tau_1+\tau_2,\quad v=\tau_1\tau_2,\quad
a=J'(0)>0,\quad u=-J'''(0)/a^4,
\quad w=J^{(5)}(0)/a^6-10u^2a.
$$


The strict channel chamber is


$$
0< s< 2,\qquad \max(0,s-1)< v< s^2/4. \tag{FC4}
$$


The first two derivatives are equivalent to


$$
v=v_u(s)=\frac23us^4+\frac12s^2-\frac23s,
\qquad \lambda=1/a-1/s. \tag{FC5}
$$


The fifth derivative is equivalent to the scalar equation


$$
w=W_u(s):=-10su^2-\frac{45u}{8s}+\frac{5u}{s^2}
-\frac{45}{32s^3}+\frac{45}{8s^4}-\frac4{s^5}. \tag{FC6}
$$


Once $s$ is known, the unique ordered spectrum is


$$
\tau_1=(s-\sqrt{s^2-4v_u(s)})/2,\quad
\tau_2=(s+\sqrt{s^2-4v_u(s)})/2.
$$


**Proof of the reduction.** $P_2=s^2-2v$, $P_3=s^3-3sv$. The intrinsic normalized third and fifth derivatives are


$$
r=-1+\frac34P_2/s,\quad r_5=1-\frac{15}4P_2/s+\frac{45}{16}P_3/s.
$$


The circuit identities give $a=s/(1+\lambda s)$, $J'''=r a^4/s^3$ and $J^{(5)}=a^6[r_5/s^5-10u^2s+10u^2a]$. Solving $r=-u s^3$ gives (FC5). Substitution of (FC5) into $r_5$ gives $-4+45s/8-45s^2/32+5us^3-45us^4/8$. Division by $s^5$ establishes (FC6). The open-root condition for two roots in $(0,1)$ is exactly (FC4). $\square$

### The feasible interval

Define strictly decreasing functions on their displayed domains:


$$
U_+(s)=\frac{1-3s/8}{s^3},\qquad 0< s< 2,
$$



$$
U_-(s)=
\begin{cases}
(1-3s/4)/s^3,&0< s\le1,\\
(-3s^2/4+5s/2-3/2)/s^4,&1\le s< 2.
\end{cases} \tag{FC7}
$$


They are continuous at $s=1$; both approach $1/32$ as $s$ tends to 2, and approach infinity as $s$ tends to zero. $U_-< U_+$ on $(0,2)$. Their derivatives are


$$
U_+'=(-3+3s/4)/s^4< 0,
\quad U_-'=(-3+3s/2)/s^4< 0\quad(s< 1),
$$



$$
U_-'=\frac{3(s-1)(s-4)}{2s^5}< 0\quad(1< s< 2).
$$


Consequently a strict two-channel spectrum at fixed $u$ exists exactly when $u>1/32$, and its possible sums form a **single open interval**


$$
\mathcal S_u=(s_-(u),s_+(u)),\quad
U_-(s_-)=u,\quad U_+(s_+)=u. \tag{FC8}
$$


For fixed observed slope, intersect this interval with $[a,\infty)$ to enforce $\lambda\ge 0$. The interval may then be empty. Equations (FC5) and (FC8) describe all physical candidates; no disconnected branches are suppressed.

## 13.4. Complete two-channel fifth-order fiber classification

**Theorem 13.2 (complete two-channel fifth-order fibers).** In the distinct interior two-channel model with known common prefactor:

1. Every feasible triple $(J'(0),J'''(0),J^{(5)}(0))$ has at most two ordered physical parameter triples.
2. If $1/32< u\le 1/4$, the fifth-order equation is strictly decreasing on the full feasible sum interval and has at most one solution.
3. If $u>1/4$, $W_u$ has exactly one critical point $s_*(u)$ in $S_u$, it lies below 1, and it is a nondegenerate strict global maximum. It is strictly increasing before $s_*$ and strictly decreasing after it. The nonnegative-inductance constraint may remove some or all of the increasing branch, but cannot create additional solutions.
4. Whenever $a< s_*(u)$, two distinct physical solutions exist for every $w$ sufficiently close to and below $W_u(s_*)$. Thus the upper bound two is attained on an open set of regular data. This is genuine ambiguity with three scalar observations and three continuous unknown parameters.

**Proof.** Put


$$
A(s,v)=2s^4-2s^3-11s^2v+16sv+8v^2.
$$


Direct differentiation of (FC6), followed by (FC5), gives


$$
W_u'(s)=-\frac{45}{16s^8}A(s,v_u(s)). \tag{FC9}
$$


For $1\le s< 2$, write $v=s-1+h$ with $h\ge 0$. Then


$$
A=(s-1)(2s^3-11s^2+24s-8)
+h(-11s^2+32s-16)+8h^2. \tag{FC10}
$$


The cubic in the first term is at least 7 on $[1,2]$: its derivative $6s^2-22s+24$ is strictly positive on the real line, since its discriminant is negative. The coefficient of $h$ is at least 4 on $[1,2]$, by concavity and endpoint evaluation. Strict interior feasibility makes $A>0$, including $s=1$, where $h=v>0$. Therefore $W_u'< 0$ for every feasible $s\ge 1$.

For a feasible $s< 1$, the original moment relation gives


$$
0< u s^3=1-\frac{3P_2}{4s}< 1.
$$


Differentiating (FC6) twice gives


$$
8s^7W_u''(s)
=u s^3(240-90s)-135s^2+900s-960
< -720+810s-135s^2\le-45. \tag{FC11}
$$


The final inequality holds for $0< s\le 1$, because the quadratic is increasing there and equals $-45$ at 1. Thus $W_u'$ is strictly decreasing throughout the feasible part below 1.

If $u\le 1/4$, then $s_-(u)\ge 1$, since $U_-(1)=1/4$, so strict decrease follows immediately. If $u>1/4$, then $s_-< 1$. At the lower endpoint, $v$ tends to zero and


$$
A(s_-,0)=2s_-^3(s_--1)< 0,
$$


so $W_u'>0$ near that endpoint. At the upper endpoint $v=s_+^2/4$ (coincident channels),


$$
A(s_+,s_+^2/4)=s_+^3(8-s_+)/4>0,
$$


so $W_u'< 0$ near that endpoint. If the interval reaches 1, the derivative is already negative there by (FC10). Strict decrease of the derivative below 1 therefore produces exactly one zero, and (FC11) shows it is nondegenerate. These signs prove all monotonicity and multiplicity statements. For $a< s_*$, a small two-sided neighborhood of $s_*$ remains feasible and satisfies $s>a$; each $w$ just below the maximum has one solution on each monotone side. Their sums, transparencies, and inductances are different. $\square$

## 13.5. An explicit exact double solution

Let $a=1/3$ and let $u$ be the unique positive root of


$$
21781872u^2+70198380u-415318493=0. \tag{FC12}
$$


The root belongs to $(3,31/10)$. Set $s_1=7/12$, $s_2=3/5$, and use (FC5) for the products. In particular


$$
v_1=(2401u-6804)/31104,\quad v_2=(108u-275)/1250,
\qquad \lambda_1=9/7,\quad\lambda_2=4/3.
$$


Both pairs of roots belong strictly to $(0,1)$ and are distinct. The two currents satisfy exactly


$$
J'(0)=1/3,\quad J'''(0)=-u/81,
\quad J^{(5)}(0)=\{W_u(s_i)+10u^2/3\}/729,
$$


because


$$
W_u(7/12)-W_u(3/5)
=\frac{21781872u^2+70198380u-415318493}{130691232}=0.
$$


All equalities and feasibility inequalities are checked with exact rational/algebraic arithmetic in `code/check_jacobian.py`. Approximate spectra, used only for readability, are $(0.0291420168,0.5541913165)$ and $(0.0830175101,0.5169824899)$.

## 13.6. Exact fold and deterministic precision limit

An entirely rational strict interior fold occurs at


$$
\tau_1=451/8386,\quad\tau_2=2255/4193,\quad
s_0=4961/8386,\quad a=1/3,
$$



$$
u_0=371333560129/122097755681,\qquad
\lambda_0=3-1/s_0>0.
$$


Exact substitution gives $W'_{u_0}(s_0)=0$ and


$$
W''_{u_0}(s_0)
=-\frac{130239465156941118362347542390}{73957903095934689325628321}< 0. \tag{FC13}
$$


The coordinate transformation from $(\tau_1,\tau_2,\lambda)$ to $(a,u,s)$ is locally analytic and nonsingular: the map to $(s,v,\lambda)$ has nonzero Vandermonde, $\partial a/\partial\lambda=-a^2$, and at fixed $s$, $\partial u/\partial v=3/(2s^4)>0$. The observation transformation to $(a,u,w)$ also is locally nonsingular for $a>0$. Hence (FC13) is an ordinary nondegenerate fold of the full three-output experiment, not merely a zero determinant with undetermined behavior.

For completeness, its local normal form can be obtained without invoking a classification theorem. By the implicit function theorem, the equation $W_s(u,s)=0$ gives an analytic $s_*(u)$ near the displayed point. Taylor expansion factors


$$
W_u(s_*(u))-W_u(s)=(s-s_*(u))^2H(u,s)
$$


with $H$ analytic and strictly positive. Taking the analytic positive square root and setting $t=(s-s_*(u))\sqrt{H(u,s)}$ is a local analytic coordinate change. The final observation is therefore $W_{\max}(u)-t^2$.

There are two different precision statements:

- On a full two-sided neighborhood, exact fifth-order data do not identify the model at all. For a value just below the maximum there are two distinct exact models; no single-valued recovery theorem is possible there.
- If the branch is supplied as additional information, the best local deterministic inverse modulus at the fold is of order $\delta^{1/2}$. Taylor's theorem bounds $W_{\max}-W$ above and below by positive constants times $(s-s_0)^2$, whereas $\lambda-\lambda_0$ and the total channel transparency vary linearly in $s-s_0$. Thus a validated observation error box of radius $\delta$ supports parameter separation of order $\sqrt{\delta}$, and the branch-restricted inverse achieves the same order. This is an error-bar statement, not a stochastic sampling rate.

## 13.7. Seventh order is the sharp uniform local cutoff for two channels

**Theorem 13.3 (everywhere local seventh-order recovery).** The map from the distinct interior two-channel parameters to the four odd derivatives of orders $1,3,5,7$ has rank three at every point with $\lambda\ge 0$. Thus those four derivatives locally identify the parameters everywhere in this class and admit locally Lipschitz recovery. The same statement is uniform on compact subsets bounded away from collisions and channel endpoints, with bounded inductance. The fifth-order fold proves that no lower odd cutoff has this everywhere-local property. Global injectivity of the four-output map is not asserted here.

**Proof.** Use the transformed matrix (FC2) with $M=4,N=2$. Its two channel columns have rank two. The remaining column lies in their span exactly when both annihilating polynomial conditions, from $q(t)=(t-\tau_1)(t-\tau_2)$ and $t q(t)$, vanish:


$$
R_0=h_2-sh_1+vh_0=0,\qquad
R_1=h_3-sh_2+vh_1=0.
$$


Expanding the finite definitions gives


$$
3R_0=A=2s^4-2s^3-11s^2v+16sv+8v^2,
$$



$$
\frac{15}2R_1=B=4s^5-4s^4-25s^3v+23s^2v+34sv^2-24v^2.
$$


Their exact resultant with respect to $s$ is


$$
\operatorname{Res}_s(A,B)
=10368v^7(49v^3-1888v^2+9408v+8192). \tag{FC14}
$$


This polynomial identity is a finite algebraic calculation, independently reconstructed and exactly verified in the accompanying script. Equivalently it is the determinant of the ordinary Sylvester matrix of the two displayed polynomials; the script expands that determinant and verifies its coefficient equality, so no numerical root finding is used. Since $0< v< 1$,


$$
49v^3-1888v^2+9408v+8192
>7520v+8192>0.
$$


Thus $A,B$ cannot have a common root in $s$; both annihilators cannot vanish. The transformed matrix therefore has rank three everywhere. At least one three-row minor is nonsingular at each point, so the inverse function theorem applied to that subexperiment provides a local analytic inverse. On a compact parameter set the least singular value of the complete Jacobian has a positive minimum, by continuity. Bounded second derivatives then give a common sufficiently small local neighborhood and a uniform local Lipschitz constant. This uniform local conclusion does not exclude well-separated exact double solutions globally. Finally the interior fold from Section 13.6 excludes an everywhere-local result through fifth order. $\square$

## 13.8. Scope of the fixed-channel conclusions

No claim above proves global seventh-order injectivity for all two-channel models, a global fixed-N threshold for general $N$, stability at transparency collisions or zero channels, recovery with unknown prefactor, positive-temperature microscopic identification, or full-circuit quantum spectroscopy. The generic theorem is explicitly local. The three-output double solution is genuine global ambiguity and not an artifact of channel relabeling. The old arbitrary effective-mixture results remain a different model and are not replaced by these microscopic statements.

The resulting hierarchy is exact in its stated senses: one channel has global recovery at order 3; arbitrary fixed N has generic local threshold 2N+1; two channels have a complete fifth-order at-most-two fiber classification, a real interior fold, and an everywhere-local sharp cutoff at order 7.

# 14. Finite-aperture recovery and optimal deterministic precision

## 14.1. Model and data

Normalize the known microscopic prefactor to one by setting $j=I/C$ and $\lambda=C\kappa$. The physical parameter is

$$
p=(\lambda,\tau_1,\tau_2),\qquad \lambda\ge0,\quad0< \tau_1< \tau_2< 1.
$$

The normalized intrinsic response is

$$
f_p(\theta)=\sum_{r=1}^2\frac{\tau_r\sin\theta}{\sqrt{1-\tau_r\sin^2(\theta/2)}},
\quad \phi=\theta+\lambda f_p(\theta),\quad j_p(\phi)=f_p(\theta).
$$

Write $j_p(\phi)=\sum_{k\ge1}c_k(p)\phi^{2k-1}$. Exact derivative jets and Taylor coefficients are related by nonzero factorials. On each compact subset of the strict channel domain with bounded $\lambda$, these expansions and their parameter derivatives converge uniformly on some common phase interval. This follows from the analytic implicit function theorem: at zero the implicit derivative is $1+\lambda(\tau_1+\tau_2)>0$. A small extension to negative $\lambda$ handles compact sets touching the physical boundary $\lambda=0$.

The seventh-order jet is $J_4(p)=(c_1,c_2,c_3,c_4)$. Theorem 13.3 states that it has differential rank three everywhere in the strict domain. There is also a physical interior point $p_*$ at which $J_3=(c_1,c_2,c_3)$ has a strict ordinary fold: after smooth local source and target coordinate changes it has the form $(x_1,x_2,s)\mapsto(x_1,x_2,H(x_1,x_2,s))$ with $H_s(p_*)=0$, $H_{ss}(p_*)\ne0$. Section 13.6 supplies these conditions directly, with the explicit rational point displayed there.

## 14.2. Theorem S1: Four direct current samples give uniform local recovery

Fix $0< t_1< t_2< t_3< t_4\le1$, and observe

$$
S_\epsilon(p)=(j_p(\epsilon t_i))_{i=1}^4.
$$

For every compact parameter set $K$ inside the strict channel domain there are $\epsilon_0,r,L>0$, depending on $K$ and the fixed nodes but not on $\epsilon$, such that, for $0< \epsilon\le\epsilon_0$, $p,q\in K$ and $\|p-q\|\le r$,

$$
\|p-q\|\le L\epsilon^{-7}\|S_\epsilon(p)-S_\epsilon(q)\|_\infty. \tag{S1}
$$

In particular, on a sufficiently small fixed closed neighborhood of $p_*$, the four-sample map is injective, and least-residual fitting under deterministic current errors of magnitude at most $\delta$ has parameter error at most $2L\delta\epsilon^{-7}$. This statement concerns a specified local parameter class; it does not claim global inversion on the whole channel domain.

**Proof.** Let $V_{ik}=t_i^{2k-1}$ for $1\le i,k\le4$, and $D_\epsilon=\operatorname{diag}(\epsilon,\epsilon^3,\epsilon^5,\epsilon^7)$. The matrix $V$ is invertible: factor $t_i$ from each row and use the ordinary Vandermonde determinant in $t_i^2$. The transformed data satisfy

$$
G_\epsilon(p):=D_\epsilon^{-1}V^{-1}S_\epsilon(p)=J_4(p)+O(\epsilon^2)
$$

in the $C^2$ norm on a fixed compact neighborhood of $K$. Indeed the Taylor remainder and its first two parameter derivatives are $O(\epsilon^9)$, and the transformation has norm $O(\epsilon^{-7})$.

The least singular value of $DJ_4$ has a positive minimum on $K$. Thus $DG_\epsilon$ has a uniform positive least singular value for small $\epsilon$, and $D^2G_\epsilon$ has a common bound. Taylor expansion along a sufficiently short parameter segment gives

$$
\|G_\epsilon(q)-G_\epsilon(p)\|\ge c\|q-p\|
$$

with a uniform $c>0$. The operator bound for $D_\epsilon^{-1}V^{-1}$ gives (S1). Choose a closed parameter ball of diameter below $r$, contained in the physical interior. A residual minimizer exists by compactness; the true parameter is feasible, so its fitted and true sample vectors differ by at most $2\delta$. This proves the error statement. No differentiation of measured data is assumed: the linear transformation is only an analysis of the actual finite sample map. $\square$

## 14.3. Theorem S2: Three shrinking-grid samples retain exact ambiguity near the fold

For any fixed $0< t_1< t_2< t_3\le1$ and any open parameter neighborhood of $p_*$, the three-sample map $p\mapsto(j_p(\epsilon t_i))_{i=1}^3$ is noninjective there for all sufficiently small positive $\epsilon$.

**Proof.** The analogous three-by-three scaled Vandermonde transformation converges to $J_3$ in $C^2$, with error $O(\epsilon^2)$. Use the same fixed local target coordinates as for the fold. The first two transformed output coordinates, together with $s$, are local coordinates on the parameter domain; this persists for small $\epsilon$ by the implicit function theorem. Keep these first two perturbed outputs fixed at their fold reference values. The remaining scalar function $H_\epsilon(s)$ is $C^2$-close to $H(s)$. Since $H'(s_*)=0$ and $H''(s_*)\ne0$, the intermediate value theorem and continuity of the second derivative give a unique critical point nearby, with the same strict extremum. Values on the appropriate side of that extremum have two distinct preimages. The coordinate change is invertible and the transformed data map is an invertible linear transformation of the measured samples, so the same pair has exactly equal three-current data. Taking the neighborhood sufficiently small keeps both models physical. $\square$

This is a fixed-complexity, equal-number-of-parameters-and-observations obstruction, not the baseline construction that adds another unknown channel for each datum. It is a statement about fixed-node, small-aperture designs; it does not exclude every possible large-phase or adaptive three-reading scheme.

## 14.4. Theorem S3: The phase-aperture exponent seven is optimal near the fold

There is a fixed closed neighborhood $U$ of $p_*$ and constants $c,C,\epsilon_0>0$ such that the deterministic minimax error over $U$, with current-value errors bounded by $\delta$ and available phases $|\phi|\le\epsilon$, obeys

$$
c\min\{1,\delta\epsilon^{-7}\}\le R_{\rm whole}(\delta,\epsilon;U)
\le R_{\rm four}(\delta,\epsilon;U)\le C\min\{1,\delta\epsilon^{-7}\},\qquad0< \epsilon\le\epsilon_0,\quad\delta>0. \tag{S2}
$$

Here $R_{\rm whole}$ is the infimum over all estimators from the entire reported curve of the worst parameter error over $p\in U$ and all additive errors of supremum norm at most $\delta$; $R_{\rm four}$ is the analogous minimax error for the four fixed samples. The whole curve contains these samples, so $R_{\rm whole}\le R_{\rm four}$. The lower bound permits observing the whole corrupted response curve on the interval and therefore also applies to any number of, or adaptively chosen, phase queries. The upper bound uses only the four fixed positive-phase samples of S1. The deterministic observation model allows an arbitrary additive error function with supremum norm at most $\delta$; it is not a Gaussian-noise or sample-size model. Constants depend on the fixed local class and units.

**Proof.** At the ordinary fold, choose two analytic branches $p_+(h),p_-(h)$, $0< h< h_0$, with

$$
J_3(p_+(h))=J_3(p_-(h)),\qquad
\|p_+(h)-p_-(h)\|\ge c_0h,
\quad\|p_+(h)-p_*\|+\|p_-(h)-p_*\|\le C_0h.
$$

Such branches follow from the one-dimensional nondegenerate extremum after holding the first two local output coordinates fixed. More explicitly, write $H(s_*)-H(s)=(s-s_*)^2A(s)$, where $A$ is positive analytic after choosing the sign of $H$; the local coordinate $(s-s_*)\sqrt{A(s)}$ has nonzero derivative and the two signs $\pm h$ have equal $H$.

Uniform analyticity and equality of the first three odd coefficients yield

$$
\sup_{|\phi|\le\epsilon}|j_{p_+(h)}(\phi)-j_{p_-(h)}(\phi)|\le C_1 h\epsilon^7.
$$

The factor $h$ follows by parameter differentiability of the Taylor coefficients and the uniformly bounded analytic remainder; the difference after removing its zero coefficients is divisible by $\phi^7$ with a uniformly Lipschitz parameter dependence. The midpoint of the two response curves is a common admissible report whenever $C_1h\epsilon^7\le2\delta$. An estimator, including one choosing queries adaptively, receives the same report in the two cases and incurs error at least half the parameter separation in one of them. Set $h=\min\{h_0/2,\delta/(C_1\epsilon^7)\}$ to obtain the lower bound.

For the upper bound, choose $U$ small enough for the uniform pairwise inequality S1. Four-current least-residual fitting gives $C\delta\epsilon^{-7}$; the parameter diameter gives a constant upper bound. Taking the smaller proves (S2). $\square$

## 14.5. Scope of the finite-aperture conclusions

The lower bound concerns joint recovery of $\lambda,\tau_1,\tau_2$; along the explicit fold branches the first two output coordinates $a,u$ are fixed and $\lambda(s)=1/a-1/s$ has derivative $1/s_0^2>0$, so the same rate applies to inductance alone in this local class. The prefactor $C$ and phase calibration are known. Channel collision, vanishing transparency, unknown microscopic scale, finite-temperature microscopic mixtures, model misspecification, and quantum-spectroscopic observations are not covered. No global seven-derivative injectivity claim is needed for S1–S3.

# 15. Exact thermal matching frontier

## 15.1. Definitions

Write $y=2\xi>0$, $s=\sinh y$, $c=\cosh y$, and

$$
\eta=1-y/s,\qquad \alpha=\eta/2,\qquad
\beta=\frac{3\eta-y^2/(c+1)}8,\qquad K=\frac{10\beta}{3\alpha^2}.
$$

For $d=1+b\ge1$, put

$$
Q(d)=4+\frac{3(d+2)}{(d^2+d+1)^2},\qquad
F(d)=(1-d^{-3})Q(d).
$$

The normalized inductive sinusoid is $g_b(\phi)=d\sin\theta$, with $\phi=\theta+b\sin\theta$. A zero-inductance thermal effective probability mixture has identical first, third and fifth derivatives exactly when its transparency moments are

$$
u=\frac{2(1-d^{-3})}{3\alpha},\qquad
v=u^2 Q(d)/K.
$$

At $b=0$ these are $u=v=0$, realized only by $\delta_0$.

## 15.2. Theorem T1: Strict thermal coefficient monotonicity

For all finite $y>0$, $0< \alpha< 1/2$, $4< K< 5$. Both $K$ and $\beta/\alpha$ are strictly increasing with $y$. Consequently $\alpha K=10\beta/(3\alpha)$ is strictly increasing from zero to $5/2$.

Proof of the new lower bound and monotonicity: algebra gives

$$
K-4=\frac{E(y)}{3(s-y)^2},\quad
E(y)=3s^2+9ys-7y^2-5y^2c.
$$

For $n\ge3$, the coefficients of $y^{2n}$ in the denominator and numerator, after multiplying by $(2n)!$, are respectively

$$
B_n=3(2^{2n-1}-4n)>0,\qquad
A_n=3\cdot2^{2n-1}+28n-20n^2.
$$

All earlier coefficients cancel; $A_3=0$. The coefficient ratios are

$$
\frac{A_n}{B_n}=1-\frac{20n(n-2)}{3(2^{2n-1}-4n)}.
$$

They strictly increase from zero to one: the cross-multiplied difference proving that $n(n-2)/(2^{2n-1}-4n)$ decreases is

$$
(3n^2-8n+1)2^{2n-1}+4n(n+1)>0\quad(n\ge3).
$$

For convergent positive power series, increasing coefficient ratios imply an increasing quotient, by the classical Biernacki--Krzyż coefficient-ratio lemma [R13, Lemma 1]. This follows directly by expanding its derivative numerator into terms indexed by $m>n$, each proportional to $(m-n)(A_m/B_m-A_n/B_n)$. Hence $K-4$ is strictly increasing and positive. Its endpoint limits are zero and one, obtained by Taylor expansion and dominant hyperbolic terms. This also proves $K< 5$, independently of the proof in Section 10.

For the second monotonicity,

$$
\frac\beta\alpha=\frac34-\frac14
\frac{y^2\sinh y}{(\sinh y-y)(\cosh y+1)}.
$$

The coefficients of numerator and denominator of the last ratio, at power $y^{2n+1}$, are $(2n)(2n+1)/(2n+1)!$ and $(4^n-2n)/(2n+1)!$, for $n\ge1$. Their ratios strictly decrease, because the relevant positive cross difference (after removing a positive factor 2) is

$$
(6n^2-n-3)4^n+4n(n+1)>0\quad(n\ge1).
$$

The same double-series argument proves the claim. All manipulations are justified on compact positive intervals by absolute convergence of the entire hyperbolic series. Finally $\alpha$ increases because $y\cosh y-\sinh y>0$.

## 15.3. Theorem T2: Exact matching interval and endpoint measures

There are unique numbers $d_V(y)>1$, $d_S(y)>1$ satisfying

$$
Q(d_V)=K,\qquad F(d_S)=\frac32\alpha K.
$$

Define $b_c(\xi)=\min\{d_V(2\xi),d_S(2\xi)\}-1$.
The normalized inductive sinusoid admits a zero-inductance thermal effective probability mixture matching every derivative through order five if and only if

$$
0\le b\le b_c(\xi).
$$

For $0< b< b_c$, two distinct strictly interior transparencies with positive weights suffice. If the active endpoint is $d_V< d_S$, the only endpoint measure is $\delta_u$, with $0< u< 1$. If $d_S< d_V$, the only endpoint measure is $(1-u)\delta_0+u\delta_1$, with $0< u< 1$. If the roots coincide, the only endpoint measure is $\delta_1$.

Proof. The classical two-moment conditions are $0\le u\le1$, $u^2\le v\le u$. For $b>0$, $u>0$; the last two inequalities imply $u\le1$ and reduce exactly to

$$
Q(d)\ge K,\qquad F(d)\le\frac32\alpha K.
$$

Direct differentiation gives

$$
Q'(d)=-\frac{9(d^2+3d+1)}{(d^2+d+1)^3}< 0,
\quad
F'(d)=\frac{3(d^4+2d^3+18d^2+14d+10)}{d^4(d^2+d+1)^2}>0.
$$

Here $Q(1)=5$, $Q(\infty)=4$, $F(1)=0$, $F(\infty)=4$, and $0< (3/2)\alpha K< 15/4< 4$. This proves existence, uniqueness and the interval characterization. The equality cases follow from zero variance and from $E[T(1-T)]=0$. In the strict interior, choose

$$
a=\frac12\min\{u,(u-v)/(1-u)\},\quad
z=u+\frac{v-u^2}{u-a},\quad
w_a=\frac{z-u}{z-a},\quad w_z=\frac{u-a}{z-a}.
$$

Then $0< a< u< z< 1$, both weights are positive, and this two-point measure has moments $u,v$. This is an effective positive-weight realization, not a fixed integer-channel realization.

## 15.4. Theorem T3: A unique thermal-parameter switch and a unique maximum ambiguity

Let

$$
d_0(y)=\left(1-\frac32\alpha(y)\right)^{-1/3}.
$$

There is exactly one $y_c>0$ satisfying

$$
K(y_c)=Q(d_0(y_c)).
$$

For $y< y_c$, $d_S< d_0< d_V$ and the support constraint is active. For $y>y_c$, $d_V< d_0< d_S$ and the variance constraint is active. At $y=y_c$, all three coincide. Moreover $d_S$ increases strictly and $d_V$ decreases strictly with $y$, so $b_c$ has one strict global maximum, at $\xi_c=y_c/2$.

Proof. The left side of the switch equation strictly increases from 4 to 5. The right side strictly decreases from 5 to $Q(4^{1/3})< 5$, since $d_0$ increases from 1 to $4^{1/3}$. Thus the difference crosses zero exactly once. At $d_0$ one has $u=1$, so the signs identify the ordering of the two roots as stated. Monotonicity of $d_S$ follows from T1 and the strict monotonicity of $F$; monotonicity of $d_V$ follows from T1 and the strict decrease of $Q$. The maximum and its uniqueness follow.

High precision diagnostic values, independently enclosed by the accompanying rational Taylor-interval calculation:

$$
\xi_c\simeq1.93739424369403034769,\qquad
b_c(\xi_c)\simeq0.39205686373771527831.
$$


## 15.5. Theorem T4: Sharp endpoint asymptotics

As $\xi\downarrow0$,

$$
b_c(\xi)\sim\frac{2}{15}\xi^2.
$$

As $\xi\to\infty$,

$$
b_c(\xi)\sim8\xi^2e^{-2\xi}.
$$

Proof. At small $y$, $\alpha=y^2/12+O(y^4)$, $K=4+11y^2/210+O(y^4)$, and $F(1+b)=15b+O(b^2)$. The support root is active and satisfies $b\sim y^2/30$. At large $y$, the variance root is active; the exact identity

$$
5-K=\frac{5y\{y(\cosh y+2)-3\sinh y\}}{3(\sinh y-y)^2}
$$

gives $5-K\sim(10/3)y^2e^{-y}$. Since $Q(1+b)=5-(5/3)b+O(b^2)$, $b\sim2y^2e^{-y}$. Substitution $y=2\xi$ yields the result.

## 15.6. Scope of the thermal conclusions

This completes the entire thermal-parameter–inductance matching region and distinguishes its two active moment obstructions, including the endpoint extremizers and exact high/low temperature scales. It is a strict strengthening of Theorem 11, not a claim that experimentally relevant finite-temperature CPRs all match an inductive sinusoid. The comparison target remains the normalized ideal inductive sinusoid; effective mixture weights need not equal microscopic integer multiplicities, and matching five derivatives is not equality of response germs.

The unique switch is stated in the dimensionless parameter $\xi$, not in physical temperature for an arbitrary temperature-dependent energy gap. The standard constant-gap interpretation may be used only with that assumption.


The exact rational enclosures produced by the supplied certificate are

$$
1.93739424369< \xi_c< 1.93739424370,\qquad
0.392056863736< b_c(\xi_c)< 0.392056863740.
$$

They use rational Taylor bounds for the exponential and rational cube-root brackets; displayed decimal endpoints are exact rationals. These finite certificates support the numerical values, while the uniqueness and asymptotic assertions follow from the proofs above.


# 16. Global two-channel recovery

## 16.1. Global statement and inverse-response coordinates

Let

$$
f_\tau(\theta)=\sum_{j=1}^2\frac{\tau_j\sin\theta}{\sqrt{1-\tau_j\sin^2(\theta/2)}},\qquad
\phi=\theta+\lambda f_\tau(\theta),\qquad J(\phi)=f_\tau(\theta),
$$

where $\lambda\ge0$ and $0< \tau_1< \tau_2< 1$. The common microscopic current scale and phase calibration are known. Only the analytic branch near zero is used.

**Theorem G1.** The map

$$
(\lambda,\tau_1,\tau_2)\longmapsto (J'(0),J'''(0),J^{(5)}(0),J^{(7)}(0))
$$

is globally injective on this entire strict physical domain. Order seven is the minimum cutoff among consecutive odd derivative jets with this property: the fifth-order exact double solutions in Section 13.5 have three equal leading odd derivatives.

This includes well-separated parameter triples and $\lambda=0$. It concerns exactly two positive distinct channels, known scale, and the stated zero-temperature static model. It is not an arbitrary-N, unknown-scale, or finite-temperature microscopic claim.

Put $a=J'(0)>0$, and define

$$
u=-\frac{J'''(0)}{a^4},\qquad
w=\frac{J^{(5)}(0)}{a^6}-\frac{10J'''(0)^2}{a^7},
$$


$$
z=-\frac{280J'''(0)^3}{a^{10}}+\frac{56J'''(0)J^{(5)}(0)}{a^9}-\frac{J^{(7)}(0)}{a^8}.
\tag{G.1}
$$

If $\Phi(j)=J^{-1}(j)$, direct odd-series composition gives $u=\Phi'''(0)$, $w=-\Phi^{(5)}(0)$, and $z=\Phi^{(7)}(0)$. The exact identity

$$
\Phi(j)=f_\tau^{-1}(j)+\lambda j
\tag{G.2}
$$

removes the inductance nuisance term from all three higher invariants.

Write $s=\tau_1+\tau_2$, $v=\tau_1\tau_2$. The inherited two-channel reduction gives

$$
v_u(s)=\frac23us^4+\frac12s^2-\frac23s,\qquad \lambda=\frac1a-\frac1s,
\tag{G.3}
$$


$$
W_u(s)=-10su^2-\frac{45u}{8s}+\frac{5u}{s^2}-\frac{45}{32s^3}+\frac{45}{8s^4}-\frac4{s^5}=w.
\tag{G.4}
$$

Its feasible sum interval is $S_u=(\ell(u),h(u))$, with $u>1/32$, as proved in Section 13.3. Theorem 13.2 proves W strictly decreasing for $u\le1/4$. For $u>1/4$, W increases to one nondegenerate maximum at $s_*(u)< 1$, then decreases. At the lower endpoint $\ell< 1$ one channel closes, $v=0$; at the upper endpoint h the channels coincide, $v=s^2/4$. These inherited results and their proofs are not counted as new.

The new seventh-order invariant is

$$
\begin{aligned}
Z_u(s)={}&280s^2u^3+\frac{2345}{8}u^2-\frac{280u^2}{s}
 +\frac{1785u}{16s^2}-\frac{350u}{s^3}+\frac{245u}{s^4}\\
&+\frac{1575}{128s^4}-\frac{105}{2s^5}+\frac{455}{8s^6}-\frac{20}{s^7}=z.
\end{aligned}
\tag{G.5}
$$

To verify it, let $P_k=\tau_1^k+\tau_2^k$. Direct kernel expansion gives

$$
\frac{f^{(7)}(0)}s=-1+\frac{63P_2}{4s}-\frac{315P_3}{8s}+\frac{1575P_4}{64s},
$$

where $P_2=s^2-2v$, $P_3=s^3-3sv$, $P_4=s^4-4s^2v+2v^2$. Apply (G.1) to f and substitute (G.3) to obtain (G.5).

The decisive new inequality is

$$
s_-< s_+,\quad W_u(s_-)=W_u(s_+)\quad\Longrightarrow\quad Z_u(s_+)< Z_u(s_-)
\tag{G.6}
$$

for every physical double fiber. It identifies s, then $\lambda$ by (G.3), then the ordered roots of $X^2-sX+v_u(s)$.

## 16.2. Every double fiber has total transparency below one

Fix $u>1/4$ and abbreviate $\ell=\ell(u)$, $h=h(u)$, $s_*=s_*(u)$. Then $0< \ell< s_*< 1$ and

$$
u=\frac{1-3\ell/4}{\ell^3}.
\tag{G.7}
$$

Both boundary spectra (one closed channel at $\ell$, two coincident channels at h) are effective single-atom spectra. On this boundary, at fixed u,

$$
W^{\rm atom}_u(s)=s^{-5}-5us^{-2}-5u^2s,\qquad
\frac{d}{ds}W^{\rm atom}_u(s)=-5\frac{(1-us^3)^2}{s^6}.
\tag{G.8}
$$

Hence $W_u(\ell)>W_u(h)$: integrate the nonnegative square, which cannot vanish identically on an interval.

There is therefore a unique t(u) on the decreasing branch such that

$$
s_*< t(u)< h,\qquad W_u(t(u))=W_u(\ell).
\tag{G.9}
$$

All two-solution values lie between $W_u(\ell)$ and $W_u(s_*)$, with both sums in $[\ell,t(u)]$. The lower endpoint is a limiting closed-channel model, excluded from strict physical fibers.

In fact t(u)< 1. This is immediate if h<=1. Otherwise 1 is on the decreasing feasible branch, and direct substitution of (G.7) gives

$$
W_u(1)-W_u(\ell)=\frac{(1-\ell)^2}{32\ell^6}
\bigl(7\ell^4+14\ell^3+36\ell^2+128\ell-320\bigr)< 0.
\tag{G.10}
$$

The positive terms in the parenthesis sum to 185 at $\ell=1$, so the inequality holds for $0< \ell< 1$. Strict decrease on the right branch places its first return t before 1.

## 16.3. Strict curvature, certified on the full physical domain

Differentiate with u held fixed and define

$$
K_u(s)=W'_u(s)Z''_u(s)-Z'_u(s)W''_u(s).
$$

For s< 1 in the strict feasible interval put $q=4v_u(s)/s^2\in(0,1)$. Exact differentiation gives

$$
K_u(s)=-\frac{14175}{4096s^{13}}P(s,q),
\tag{G.11}
$$

where

$$
\begin{aligned}
P(s,q)={}&s^3(12q^5-174q^4+834q^3-1739q^2+1568q-512)\\
&+s^2(256q^4-2112q^3+5648q^2-5520q+1920)\\
&+s(1472q^3-6400q^2+6576q-2560)+2560q^2-2560q+1152.
\end{aligned}
$$

Set $X=s/(1-s)>0$, $Y=q/(1-q)>0$. Then

$$
(1+X)^3(1+Y)^5P\!\left(\frac X{1+X},\frac Y{1+Y}\right)
=\sum_{i=0}^3\sum_{j=0}^5 b_{ij}X^iY^j,
\tag{G.12}
$$

with the exact coefficient table

| i \ j | 0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1152 | 3200 | 3840 | 3840 | 3200 | 1152 |
| 1 | 896 | 3376 | 5824 | 7648 | 6848 | 2544 |
| 2 | 256 | 1232 | 2896 | 4688 | 4592 | 1824 |
| 3 | 0 | 64 | 325 | 785 | 933 | 421 |

All coefficients are nonnegative and the constant coefficient is positive. Thus P>0 throughout the open square, and K< 0 at every point needed for a double fiber. This is an algebraic sign proof, not numerical sampling. The certificate script reconstructs both identities directly from W and Z.

## 16.4. Boundary separation by exact elimination

We prove

$$
Z_u(t(u))-Z_u(\ell(u))< 0\qquad(u>1/4).
\tag{G.13}
$$

First exclude equality by a finite polynomial identity. For formal positive x,y,u define

$$
A(x,y,u)=32x^5y^5\frac{W_u(x)-W_u(y)}{x-y},\quad
B(x,y,u)=128x^7y^7\frac{Z_u(x)-Z_u(y)}{x-y}.
\tag{G.14}
$$

The diagonal singularities cancel algebraically. At the lower endpoint put $x=\ell$, $y=rx$ with $r>1$ and $u=(1-3x/4)/x^3$, and define

$$
A_0(x,r)=x^{-4}A(x,rx,(1-3x/4)/x^3),\quad
B_0(x,r)=x^{-6}B(x,rx,(1-3x/4)/x^3).
\tag{G.15}
$$

These are polynomials of degrees two and three in x. Explicitly,

$$
\begin{aligned}
A_0={}&(-180r^5-90r^4+45r^3+45r^2)x^2\\
&+(480r^5+120r^4-60r^3-180r^2-180r)x\\
&-320r^5-32r^4-32r^3+128r^2+128r+128,
\end{aligned}
\tag{G.16}
$$

and $B_0=-5(b_3x^3+b_2x^2+b_1x+b_0)$, where

$$
\begin{aligned}
b_3={}&3024r^8+3024r^7-1827r^6-1827r^5+315r^4+315r^3,\\
b_2={}&-12096r^8-12096r^7+4200r^6+8232r^5+5376r^4-1344r^3-1344r^2,\\
b_1={}&16128r^8+16128r^7-1456r^6-12208r^5-12208r^4-3248r^3+1456r^2+1456r,\\
b_0={}&-7168r^8-7168r^7-1408r^6+5760r^5+5760r^4+5760r^3-512r^2-512r-512.
\end{aligned}
\tag{G.17}
$$

The ordinary 5-by-5 Sylvester determinant obeys

$$
\operatorname{Res}_x(A_0,B_0)=-33177600r^6(r-1)^3Q(r).
\tag{G.18}
$$

The exact coefficients of $Q(1+h)$, in ascending powers $h^0$ through $h^{19}$, are:

```
166698000, 2662206750, 17872506225, 70716003750,
189525665700, 371008239210, 556041516345, 658771762320,
631145532780, 496875867897, 324785686026, 177156081208,
80598057608, 30387852587, 9366504736, 2306400574,
437093220, 59910816, 5288384, 225792.
```

This identity is reproducible by expanding the determinant constructed from (G.16)–(G.17). The accompanying script actually constructs that Sylvester matrix, expands its exact determinant, and compares it both with (G.18) and with an independent resultant operation. Every listed coefficient is positive, so Q(r)>0 for r>1 and the determinant is nonzero. A common root of A0,B0 would make that determinant zero, a contradiction. Thus W equality in (G.9) cannot coexist with Z equality.

To fix the sign, put $x=1-e$ with $e$ decreasing to zero. Then $u=(1-3x/4)/x^3$ and $x< y=t(u)< 1$. Write $y=1-ce$, $0< c< 1$. Uniformly for $c\in[0,1]$, a divided-difference expansion gives

$$
\frac{W_u(y)-W_u(x)}{y-x}=\frac{45}{32}(7c-3)e+O(e^2).
$$

Hence $c=3/7+O(e)$ and $y=1-(3/7)e+O(e^2)$. The seventh-order difference is

$$
Z_u(1-ce)-Z_u(1-e)=\frac{315}{32}(c-1)(13c-1)e^2+O(e^3)
=-\frac{180}{7}e^2+O(e^3)< 0.
\tag{G.19}
$$

Uniformity follows from rational functions analytic near $(s,u)=(1,1/4)$. The nonzero derivative $W'_u(t)< 0$ gives continuous $t(u)$ by the implicit function theorem; $\ell(u)$ is continuous from (G.7). Therefore the left side of (G.13) is continuous and nowhere zero on the connected interval (1/4,infinity), and is negative near its left endpoint. It is negative everywhere, proving (G.13).

## 16.5. Convexity separates every interior double fiber

For $w$ between $w_0=W_u(\ell)$ and $w_*=W_u(s_*)$, let $s_L(w)< s_*< s_R(w)$ be the two solutions, and set

$$
D(w)=Z_u(s_R(w))-Z_u(s_L(w)).
$$

Branch inversion and two differentiations give

$$
D''(w)=\frac{K_u(s_R(w))}{W'_u(s_R(w))^3}
-\frac{K_u(s_L(w))}{W'_u(s_L(w))^3}>0.
\tag{G.20}
$$

Indeed $K< 0$, $W'(s_R)< 0$, and $W'(s_L)>0$. Thus $D$ is strictly convex and extends continuously to both endpoints. At $w_0$, the boundary separation (G.13) gives $D(w_0)< 0$. At $w_*$, both sums converge to $s_*$, giving $D(w_*)=0$. The convex chord bound yields $D(w)< 0$ in the interior, which is (G.6).

For u<=1/4, W was already injective. For u>1/4 each W fiber has at most two candidates, and (G.6) separates them by Z. Restricting further to s>=a to enforce nonnegative inductance only removes candidates. This proves G1 throughout the strict two-channel physical domain.

## 16.6. Global four-current recovery on any fixed strict compact class

**Theorem G2.** Fix four distinct nodes $0< t_1< t_2< t_3< t_4\le1$, and let K be any compact subset of

$$
\mathcal D=\{(\lambda,\tau_1,\tau_2):\lambda\ge0,\ 0< \tau_1< \tau_2< 1\}.
$$

There exist $\epsilon_0,L>0$, depending on $K$ and the nodes but not $\epsilon$, such that

$$
\|p-q\|\le L\epsilon^{-7}\max_{1\le i\le4}|J_p(\epsilon t_i)-J_q(\epsilon t_i)|
\tag{G.21}
$$

for all $p,q\in K$ and $0< \epsilon\le\epsilon_0$. There is no proximity or known-branch requirement. Four actual currents globally identify every model in K for every sufficiently small positive aperture.

**Proof.** Replace K by its compact convex hull, which retains positive margins from zero, collision, and unit-transparency boundaries and has bounded nonnegative inductance. Theorem 13.3 proves that the seventh-order coefficient map $F(p)=(c_1,c_2,c_3,c_4)$, where $J_p(\phi)=\sum_k c_k(p)\phi^{2k-1}$, has differential rank three throughout D. Together with G1, this implies

$$
\|F(p)-F(q)\|\ge b\|p-q\|\qquad(p,q\in K)
\tag{G.22}
$$

for some b>0. For near pairs, use the compact minimum singular value and uniform Hessian bound in Taylor expansion. For pairs at least a fixed distance apart, the ratio in (G.22) is continuous and positive on a compact set by global injectivity. A small extension to negative lambda provides open neighborhoods if K touches lambda=0.

Let $V_{ik}=t_i^{2k-1}$, $D_\epsilon=\operatorname{diag}(\epsilon,\epsilon^3,\epsilon^5,\epsilon^7)$, and $S_\epsilon(p)=(J_p(\epsilon t_i))_i$. V is an invertible scaled Vandermonde. Uniform analytic inversion yields

$$
G_\epsilon(p)=D_\epsilon^{-1}V^{-1}S_\epsilon(p)=F(p)+R_\epsilon(p),\qquad
\|DR_\epsilon\|\le B\epsilon^2
$$

on a neighborhood of K. Convexity gives $\|R_\epsilon(p)-R_\epsilon(q)\|\le B\epsilon^2\|p-q\|$ by integrating along a segment. Choose $B\epsilon_0^2< b/2$. Then (G.22) persists with $b/2$ for $G_\epsilon$; the norm of $D_\epsilon^{-1}V^{-1}$ is $O(\epsilon^{-7})$, proving (G.21).

Under arbitrary deterministic errors bounded by delta in each current, a minimum-residual fit over K exists and has error at most $2L\delta\epsilon^{-7}$. A diameter bound gives an upper bound of order $\min\{1,\delta\epsilon^{-7}\}$. If K contains the fixed interior fold neighborhood of Section 14.4, the inherited whole-curve two-point lower bound matches this rate even for arbitrary or adaptive numbers of current observations. The new upper bound is global over any fixed strict compact class, not conditional on a known small branch neighborhood.

Constants can deteriorate at closing channels, collisions, transparency one, or unbounded inductance. No uniform constant on the full noncompact domain is asserted. This existence theorem is not an explicit numeric design certificate.


# 17. Thermal spectrum and inductance identification

## 17.1. One model covering effective weights and microscopic channels

Let `xi in (0,infinity]`, `kappa >= 0`, and let `eta` be a finite nonzero positive Borel measure on `[0,1]`. Set `t_xi = tanh(xi)` for finite xi and `t_infinity = 1`. On the analytic branch at zero, define


$$
f_{\xi,\eta}(\theta)=\sin\theta\int_{[0,1]}
 \frac{\tanh(\xi\sqrt{1-\tau\sin^2(\theta/2)})}
 {\sqrt{1-\tau\sin^2(\theta/2)}}\,d\eta(\tau),
 \quad \phi=\theta+\kappa f_{\xi,\eta}(\theta),
 \quad I(\phi)=f_{\xi,\eta}(\theta). \tag{E1}
$$


For xi=infinity the numerator is 1. In a finite microscopic model,


$$
\eta=C\sum_{j=1}^{r}m_j\tau_j\delta_{\tau_j},
 \qquad C>0,\quad m_j\in\mathbb N_{>0},\quad0< \tau_1< \cdots< \tau_r\le1,
 \quad N=\sum_jm_j. \tag{E2}
$$


The integer multiplicity and distinct-support count are deliberately separated. An atom at zero in E1 is an effective sinusoidal component; it is not a current-carrying microscopic channel. The normalized effective model from Section 10 is E1 with `eta=(A/t_xi)nu`, so that its intrinsic slope is A. The physical normal-conductance scale is instead `M=eta([0,1])`; for E2, `M=C sum m_j tau_j`. These two calibrations must not be confused.

All assertions concern the specified static short-junction model. Unknown xi means an unknown dimensionless thermal parameter, and not independent recovery of both an unknown energy gap and an unknown temperature.

## 17.2. Inductance is identifiable without any transparency gap

**Proposition E1.** In the whole class E1, equality of observed analytic current germs implies equality of kappa. No known temperature, known total weight, atomicity, or positive lower transparency bound is needed.

**Proof.** On imaginary phase write `f(iy)=i h(y)`, where


$$
h(y)=\sinh y\int
 (1+\tau\sinh^2(y/2))^{-1/2}
 \tanh(\xi\sqrt{1+\tau\sinh^2(y/2)})\,d\eta(\tau),\qquad y\ge0.
$$


For each tau, the first factor `sinh y/sqrt(1+tau sinh^2(y/2))` has strictly positive derivative


$$
\frac{1+2s+\tau s^2}{(1+\tau s)^{3/2}},\qquad s=\sinh^2(y/2).
$$


Its thermal multiplier is positive and nondecreasing in y. Hence h is strictly increasing. This also holds at tau=0 and at xi=infinity. Compactness in tau and a denominator bounded away from zero in a small complex neighborhood of each finite y justify differentiation and local real analyticity. Let `M=eta([0,1])`. The explicit bounds are


$$
2Mt_\xi\sinh(y/2)\le h(y)\le M\sinh y. \tag{E3}
$$


Thus h maps `[0,infinity)` increasingly onto itself and has a real-analytic inverse v at every finite positive argument. Its inverse satisfies


$$
\operatorname{arsinh}(q/M)\le v(q)
 \le2\operatorname{arsinh}(q/(2Mt_\xi)),
 \qquad v(q)/q\longrightarrow0.
$$


The inverse observed germ at imaginary current `iq` is `i Psi(q)` with


$$
\Psi(q)=v(q)+\kappa q.
$$


Equality of germs gives equality of these real-analytic functions first near zero and then on all positive q by the identity principle. Therefore


$$
\kappa=\lim_{q\to\infty}\Psi(q)/q. \tag{E4}
$$


After subtracting this common linear part, v, h and the intrinsic germ are uniquely fixed. This is a uniqueness proof using analytic continuation; imaginary phase or exact high-order derivatives are not assumed laboratory measurements. QED.

## 17.3. Unknown temperature and arbitrary weights become identifiable under a positive spectral gap

**Theorem E2.** Restrict E1 to measures supported in `[a,1]` for some `a>0`, where a need not be known and may vary from model to model. The observed analytic germ uniquely determines all of `(kappa,xi,eta)`. The same conclusion holds for support in `{0} union [a,1]` if `eta((0,1])>0`. If eta is supported only at zero, the germ determines kappa and `eta({0})t_xi`, but does not separate eta from xi.

**Proof.** Proposition E1 first identifies kappa and the intrinsic germ. On the imaginary axis define


$$
H(s)=\frac{h(y)}{\sinh y}
 =\int(1+\tau s)^{-1/2}\tanh(\xi\sqrt{1+\tau s})\,d\eta(\tau),
 \qquad s=\sinh^2(y/2). \tag{E5}
$$


At s=0 the quotient is interpreted by continuity. It is identified as a real-analytic function on `[0,infinity)`.

First suppose support is in `[a,1]`. For finite xi, `0< 1-tanh u<=2exp(-2u)` gives


$$
\left|H(s)-\int(1+\tau s)^{-1/2}\,d\eta(\tau)\right|
 \le2e^{-2\xi\sqrt{1+as}}
 \int(1+\tau s)^{-1/2}\,d\eta(\tau). \tag{E6}
$$


For xi=infinity this difference is zero. Write `c_k=binom(2k,k)/4^k`. Taylor expansion of `(1+x)^(-1/2)` at x=0, uniformly for `x=(tau s)^(-1)<=1/(as)`, proves for every integer L>=0


$$
\sqrt{s}\,H(s)=\sum_{k=0}^{L}(-1)^kc_km_k s^{-k}
 +O_{L,a,\eta,\xi}(s^{-L-1}),\qquad
 m_k=\int\tau^{-k-1/2}\,d\eta(\tau). \tag{E7}
$$


The exponential error in E6 is smaller than any inverse power, so it does not affect a coefficient. Uniformity can be made explicit by fixing `s>=2/a` and using the bounded `(L+1)`st derivative of `(1+x)^(-1/2)` on `[0,1/2]`. Thus all m_k are determined recursively by limits of H, with nonzero known coefficient `(-1)^kc_k`.

Push the weighted measure `tau^(-1/2)eta(d tau)` to x=1/tau and call the result mu. Then `m_k=int x^k dmu`. It is a positive finite measure on `[1,1/a]`. For two candidate models the union of their reciprocal supports is still contained in one compact interval. Equality of all moments gives equality of integrals of polynomials, then of continuous functions by polynomial uniform approximation, hence equality of the measures. The inverse relation is


$$
\int g(\tau)\,d\eta(\tau)
 =\int g(1/x)x^{-1/2}\,d\mu(x).
$$


Consequently eta, and in particular its positive total mass M, are identified. Finally


$$
H(0)=Mt_\xi \tag{E8}
$$


determines xi uniquely, with ratio 1 interpreted as xi=infinity. Notice that exponentially small thermal remainders need not themselves be estimated to prove uniqueness; their role is to leave the algebraic asymptotic spectrum unchanged.

If eta has an additional atom eta0 at zero, dominated convergence gives


$$
H(\infty)=\eta_0t_\xi=:B_0.
$$


Subtract B0 from H and apply E6--E7 to its positive-support part eta+. This identifies eta+ and `M+=eta+((0,1])>0`. Now


$$
t_\xi=\frac{H(0)-B_0}{M_+},\qquad \eta_0=B_0/t_\xi.
$$


If M+=0, the intrinsic response is just `B0 sin theta`, and every finite xi>0 with `eta0=B0/tanh xi` gives it, as does xi=infinity with eta0=B0. This is an exact exception. QED.

**Finite microscopic corollary E3.** Without knowing N, C, multiplicities, or xi, the calibrated observed analytic germ of any finite positive-channel model identifies kappa, xi, the distinct tau_j, and the positive products `C m_j`. It need not separately identify C and the integer multiplicities.

To state the ambiguity completely, set `b_j=eta({tau_j})/tau_j`. A microscopic representation exists exactly when the positive vector b lies on a rational integer ray. Write uniquely


$$
(b_1,\ldots,b_r)=C_0(q_1,\ldots,q_r),\qquad
 q_j\in\mathbb N_{>0},\quad\gcd(q_1,\ldots,q_r)=1.
$$


All microscopic representations of the same germ are precisely


$$
C=C_0/\ell,\qquad m_j=\ell q_j,\qquad
 N=\ell\sum_jq_j,\qquad\ell\in\mathbb N_{>0}. \tag{E9}
$$


For necessity, if `b_j=Cm_j` then the m_j divided by their gcd is the unique primitive q, and C times that gcd is C0. Conversely every E9 yields identical eta and hence identical current. A known N fixes ell if compatible; a known C fixes every m_j if compatible. If every channel is assumed distinct, all m_j=1 and C is uniquely fixed by the common b_j. Completely closed microscopic channels remain invisible and are excluded from N throughout.

## 17.4. A known physical total weight removes the need for a transparency gap

**Theorem E4.** On all of E1, suppose the positive mass `M=eta([0,1])` is independently known. Then the analytic observed germ uniquely determines `(kappa,xi,eta)`, including arbitrary support accumulating at zero and an atom at zero.

**Proof.** Proposition E1 identifies kappa and the intrinsic slope `f'(0)=Mt_xi`, so xi is determined. For finite xi, introduce the normalized thermal kernel


$$
h_\xi(z)=\frac{\tanh(\xi\sqrt{1-z})}{\sqrt{1-z}\tanh\xi}.
$$


Section 17.5 below proves that its Taylor coefficient at every nonnegative integer order is strictly positive. At xi=infinity the coefficients are the positive binomial coefficients c_k. Therefore every coefficient of


$$
f(\theta)/(t_\xi\sin\theta)
 =\int h_\xi(\tau z)\,d\eta(\tau),\qquad z=\sin^2(\theta/2),
$$


gives a known strictly positive multiplier times `int tau^k deta`. Compact moment determinacy on `[0,1]` identifies eta. QED.

For the microscopic model, this calibration is `M=C sum m_j tau_j`. It can be supplied by a known microscopic prefactor and exact normal conductance in the adopted model. Merely knowing the *thermal intrinsic slope* is not the same information: that slope is already present in the de-embedded germ and contains the unknown tanh factor. The counterexamples below do not preserve M or normal conductance.

## 17.5. A common classical resolvent representation

The classical product [R14]


$$
\cosh u=\prod_{n=0}^{\infty}\left(1+\frac{4u^2}{\pi^2(2n+1)^2}\right)
$$


is NIST DLMF 4.36.E2, directly checked at https://dlmf.nist.gov/4.36 on 2026-11-29. Logarithmic differentiation, justified by normal convergence on compact subsets avoiding its zeros, gives


$$
\frac{\tanh u}{u}=\sum_{n=0}^{\infty}
 \frac{8}{\pi^2(2n+1)^2+4u^2}. \tag{E10}
$$


The singularity at u=0 is removable. Formula E10 is classical, not a new contribution. Substitution into the normalized kernel gives the useful exact representation


$$
b_n(\xi)=\left(1+\frac{\pi^2(2n+1)^2}{4\xi^2}\right)^{-1},\qquad
 p_n(\xi)=\frac{2b_n(\xi)}{\xi\tanh\xi},
$$



$$
h_\xi(z)=\sum_{n=0}^{\infty}\frac{p_n(\xi)}{1-b_n(\xi)z}
 =\mathbb E(1-B_\xi z)^{-1},\qquad
 \mathbb P(B_\xi=b_n(\xi))=p_n(\xi). \tag{E11}
$$


Indeed the terms are positive, `sum p_n=h_xi(0)=1`, and `0< b_n<=b_0< 1`; the series converges locally normally for `|z|< 1/b_0`. In particular every Taylor coefficient is `E B_xi^k>0` and


$$
\sum_{n=0}^{\infty}b_n(\xi)=\frac{\xi\tanh\xi}{2}. \tag{E12}
$$


For xi=infinity let B_infinity have the arcsine probability density `1/(pi sqrt(t(1-t)))` on `(0,1)`. Then


$$
h_\infty(z)=(1-z)^{-1/2}=\mathbb E(1-B_\infty z)^{-1}. \tag{E13}
$$


One proof substitutes `t=sin^2 u`, then `v=tan u`, in the integral; it becomes `(2/pi)int_0^infinity [1+(1-z)v^2]^{-1}dv` for real z< 1, and the analytic identity follows. This beta/resolvent identity is also classical. The exact model counterexamples in the next section are deductions from these established representations, not claims to have invented a new general partial-fraction or mixture-commutation principle.

## 17.6. Exact temperature-spectrum ambiguity when weak channels accumulate at zero

**Theorem E5 (effective complete-response temperature exchange).** For any different `xi_1,xi_2 in (0,infinity]`, define normalized effective model 1 with thermal parameter xi_1 and transparency distribution `nu_1=Law(B_xi_2)`, and model 2 with xi_2 and `nu_2=Law(B_xi_1)`. Give both the same normalized intrinsic slope A>0 and the same kappa>=0. They have exactly the same complete observed current germ. Their transparency measures have no zero atom but have support accumulating at zero. If both xi are finite the measures are countably atomic; if one is infinity an arcsine measure occurs.

**Proof.** For `|z|< 1`, Fubini is justified by absolute domination by `1/(1-|z|)`. With independent B_xi_1 and B_xi_2,


$$
\int h_{\xi_1}(Tz)\,d\nu_1(T)
 =\mathbb E\frac{1}{1-B_{\xi_1}B_{\xi_2}z}
 =\int h_{\xi_2}(Tz)\,d\nu_2(T). \tag{E14}
$$


Thus both intrinsic currents `A sin(theta)` times these transforms agree. The same kappa produces the same observed germ. For finite xi, b_n decreases strictly to zero and all p_n are positive; for infinity the arcsine support is `(0,1)`. There is no zero atom. The distributions are distinct when xi_1 differs from xi_2: finite cases have different maximal support point b0, and a finite-xi atomic law cannot equal the arcsine law. QED.

This is a counterexample to unrestricted unknown-temperature complete-response identification. It does not contradict E2, because neither positive support has a gap from zero, or E4, because the unnormalized mass `M=A/t_xi` differs across temperatures.

**Theorem E6 (same-prefactor integer-multiplicity counterexample).** Let finite positive xi_1,xi_2 and positive integers m_1,m_2 satisfy


$$
\frac{m_1}{\xi_1}=\frac{m_2}{\xi_2}. \tag{E15}
$$


Use a fixed known common microscopic prefactor C>0. Model 1 has temperature parameter xi_1 and transparency b_n(xi_2) with multiplicity m_1 for every n>=0. Model 2 has xi_2 and transparency b_n(xi_1) with multiplicity m_2. Both have infinitely many channels but finite total transmission; their intrinsic and, for the same kappa, observed analytic currents are exactly identical.

**Proof.** The first intrinsic transform divided by sin(theta), using E10, is


$$
\frac{2Cm_1}{\xi_1}\sum_{n,l\ge0}
 \frac{b_n(\xi_2)b_l(\xi_1)}{1-b_n(\xi_2)b_l(\xi_1)z}. \tag{E16}
$$


The second is the same double series with prefactor `2Cm_2/xi_2`. The series is absolutely locally normally convergent because both sums in E12 are finite, and it agrees by E15. Total transmission is respectively


$$
G_1=\frac{m_1\xi_2\tanh\xi_2}{2},\qquad
 G_2=\frac{m_2\xi_1\tanh\xi_1}{2}. \tag{E17}
$$


When xi_1 differs from xi_2 and E15 holds, these are different: their ratio is `tanh(xi_2)/tanh(xi_1)`. Thus a normal-conductance calibration would distinguish this pair. QED.

A completely explicit instance is `(xi_1,m_1)=(1,1)` and `(xi_2,m_2)=(2,2)`. Model 1 uses one channel at every b_n(2); model 2 uses two channels at every b_n(1). Both intrinsic slopes equal `C tanh(1)tanh(2)`, whereas their total transmissions are `tanh(2)` and `tanh(1)`. Infinite channel count is essential to exact equality here; no finite-count exception to E2/E3 is asserted.

## 17.7. Finite microscopic truncations: explicit whole-curve bounds

Let `f_i,M` truncate each model in E6 at indices n=0,...,M-1. The physical channel counts are `N_i=m_i M`, and all transparencies are strictly between zero and one. For M>=1,


$$
\sum_{n=M}^{\infty}b_n(x)
 \le\frac{4x^2}{\pi^2}\sum_{n=M}^{\infty}\frac1{(2n+1)^2}
 \le\frac{x^2}{\pi^2M}. \tag{E18}
$$


The last inequality uses `(2n+1)^2>4n(n+1)` and telescoping `sum_{n=M}^infinity 1/[n(n+1)]=1/M`. No asymptotic estimate or numerical integration is needed.

Fix `0< r<=pi/2`, put `z_r=sin^2(r/2)` and


$$
D_1(r)=\frac{Cm_1\xi_2^2\sin r}{\pi^2\sqrt{1-b_0(\xi_2)z_r}},\qquad
 D_2(r)=\frac{Cm_2\xi_1^2\sin r}{\pi^2\sqrt{1-b_0(\xi_1)z_r}},\qquad
 D(r)=\max\{D_1(r),D_2(r)\}. \tag{E19}
$$


**Theorem E7 (finite spectral-complexity near-equivalence).** On `|theta|<=r`,


$$
\|f_{1,M}-f_{2,M}\|_\infty\le D(r)/M. \tag{E20}
$$


For any fixed same kappa>=0, the corresponding local monotone observed responses satisfy on `|phi|<=r`


$$
\|I_{1,M}-I_{2,M}\|_\infty\le D(r)/M. \tag{E21}
$$


There is no bound on kappa required for this estimate. A weaker all-real-intrinsic-phase bound follows by replacing sin(r) by 1 and z_r by 1 in E19.

**Proof.** Let f denote the common infinite intrinsic current. Its omitted tail in each model has the sign of sin(theta), and its magnitude is bounded by `D_i(r)/M`: use tanh<=1, the lower denominator in E19, and E18. Both truncations lie on the same side of f at each theta. Therefore the difference of their two tails is bounded by the larger tail, proving E20 rather than a sum-of-tails bound.

For the observation map, first verify monotonicity of every truncated and infinite intrinsic current on `[-r,r]`. Put `q_xi(x)=tanh(xi sqrt(x))/sqrt(x)` for x>0. Its derivative is


$$
q_\xi'(x)=\frac{\xi\sqrt{x}\operatorname{sech}^2(\xi\sqrt{x})-\tanh(\xi\sqrt{x})}{2x^{3/2}}< 0.
$$


The numerator is negative because the function `tanh u-u sech^2u` vanishes at zero and has positive derivative `2u sech^2u tanh u`. For xi=infinity the claim is immediate. On `0<=theta< pi/2`, `sin(theta)` increases and `x=1-tau sin^2(theta/2)` decreases; hence the positive single-channel current increases strictly. Oddness yields monotonicity on the symmetric interval. At r=pi/2 the same conclusion follows by continuity; the derivative remains nonnegative and the function strictly increases.

Thus `theta+kappa f_i,M(theta)` is strictly increasing with derivative at least 1 on this interval, and its image contains `[-r,r]` because f has the sign of theta. Every external phase in that interval has a unique internal solution with `|theta|<=|phi|<=r`.

The map from a monotone intrinsic function to the same-kappa observed current is nonexpansive in the vertical sup norm. Indeed let two internal solutions be theta_f and theta_g. If kappa>0 and `I_f>=I_g`, then `theta_f<=theta_g`, and monotonicity gives


$$
I_f-I_g=f(\theta_f)-g(\theta_g)
 \le f(\theta_g)-g(\theta_g)\le\|f-g\|_\infty.
$$


The opposite ordering is symmetric, and kappa=0 is trivial. E20 therefore gives E21. QED.

In the explicit `(1,1)` versus `(2,2)` example, `D_1>D_2` and


$$
D(r)=\frac{4C\sin r}{\pi^2\sqrt{1-b_0(2)\sin^2(r/2)}}. \tag{E22}
$$


**Corollary E8 (exact discontinuous deterministic risk over unbounded finite channel count).** Fix C>0, kappa>=0 and `0< r<=pi/2`. Consider the union of all finite microscopic models, allowing repeated positive channels, with xi in `{1,2}`. Even if C and kappa are supplied to the estimator, the minimax absolute xi-error under deterministic sup-current noise delta>0 on the *entire* observed interval `[-r,r]` is exactly 1/2, for every delta>0. Real-valued estimates are allowed.

For a proof choose M so that `D(r)/M<=2delta` and report the midpoint of the two finite response curves in E21. This report is within delta of both curves while their xi values differ by 1. Any estimator has error at least 1/2 for one parameter. The constant estimator 3/2 supplies the matching upper bound. At delta=0 the deterministic set-theoretic exact inverse has zero error by E2, so this noiseless limit is discontinuous. No computational efficiency or measurable-reconstruction theorem is implied by that ideal exact inverse. The result covers all finite phase sampling strategies as consequences of whole-curve indistinguishability. It does not assert inconsistency for a fixed finite compact class or claim a sharp M-dependent upper bound.

## 17.8. Optional same-known-count refinement

The following adds a known, growing channel-count label to E8; it is not needed for the basic theorem.

In the explicit instance, keep model 2 with its 2M channels. Add M extra positive channels of transparency `epsilon_M=1/(8M^2)` to truncated model 1, so it too has exactly 2M channels. The new channels have common known C and temperature parameter 1. Their total transmission is `1/(8M)` and their extra intrinsic current on `[-r,r]` has magnitude at most


$$
\frac{C\sin r}{8M\sqrt{1-z_r/8}}. \tag{E23}
$$


Combining E20 with E23 and the same nonexpansiveness gives, for `N=2M`, a pair with the same known N, C and kappa, xi values 1 and 2, and observed sup distance at most


$$
\frac{2}{N}\left[D(r)+\frac{C\sin r}{8\sqrt{1-z_r/8}}\right]. \tag{E24}
$$


All added channels are positive. Multiplicities are permitted in this statement; no claim is made that the original strict distinct-channel chamber is preserved. Consequently an estimator receiving the exact N still has xi-error at least 1/2 whenever delta is at least half the E24 bound. This proves failure of uniform stability across growing known finite N, with an explicit sufficient noise scale. It is not a matching minimax rate theorem.

### 17.8.1. Removing all channel coincidences while preserving the known count

The preceding repeated spectra can be replaced by strictly distinct spectra without changing the conclusion. Define


$$
L_r=C\sin r\left[(1-z_r)^{-1/2}
 +\frac{z_r}{2(1-z_r)^{3/2}}\right]. \tag{E24a}
$$


For every finite xi>0, the absolute derivative of the physical one-channel current with respect to tau on `0< tau< 1`, `|theta|<=r<=pi/2` is at most L_r. To prove this, write its kernel as `C tau sin(theta) q_xi(1-tau z)`. The derivative magnitude is bounded by


$$
C|\sin\theta|\{(1-\tau z)^{-1/2}
 +\tau z/[2(1-\tau z)^{3/2}]\}.
$$


Here `0< q_xi(x)<=x^(-1/2)` and `|q'_xi(x)|<=1/(2x^(3/2))`; the second inequality follows from `0< tanh u-u sech^2u< 1`. Substitution of `z<=z_r` gives E24a.

For each of the two known-N spectra from E24, perturb its N transparency entries into distinct points in `(0,1)` with total absolute perturbation at most `1/N`. Such a perturbation always exists because the list is finite and lies strictly inside `(0,1)`; split repeated clusters into distinct arbitrarily near points and avoid the finitely many other entries. The same count N, the same C and the same xi are preserved. The two resulting intrinsic curves change by at most `L_r/N` each. Their observed same-kappa curves change by no more, by the monotone nonexpansiveness proof.

Thus the new pair has exactly the same known `N=2M`, C and kappa, every transparency within each spectrum is strictly different, the two xi values are 1 and 2, and the observed sup distance is bounded by


$$
\frac{2}{N}\left[D(r)+\frac{C\sin r}{8\sqrt{1-z_r/8}}+L_r\right]. \tag{E24b}
$$


Consequently, even when N is supplied as a data label, the minimax xi-risk on the union of all such strictly distinct finite spectra is exactly 1/2 for every positive noise allowance. Choose an even N sufficiently large for the midpoint argument; both candidate models have that same label. The constant estimator again gives the upper bound. There is no common lower bound on channel separation or transparency in this class. No instability is asserted on a fixed compact strictly separated N-channel class.

### 17.8.2. Exact leading discrepancy of the specified truncation

For the unpadded truncations in E7, the displayed inverse-count order cannot be improved along this particular family. It is not asserted to be the optimum approximation order among all possible finite models.

Elementary integral comparison and the expansion of b_n give


$$
\sum_{n=M}^{\infty}b_n(x)\sim\frac{x^2}{\pi^2M},\qquad
 \sum_{n=M}^{\infty}b_n(x)^2=O_x(M^{-3}).
$$


On each fixed compact real phase interval the single-channel current has the uniform small-transparency expansion


$$
\frac{\tau\sin\theta\tanh(\xi\sqrt{1-\tau\sin^2(\theta/2)})}
 {\sqrt{1-\tau\sin^2(\theta/2)}}
 =\tau\sin\theta\tanh\xi+O_\xi(\tau^2).
$$


Consequently, uniformly on that interval,


$$
M(f_{1,M}(\theta)-f_{2,M}(\theta))
 \longrightarrow-\frac{C\sin\theta}{\pi^2}
 [m_1\xi_2^2\tanh\xi_1-m_2\xi_1^2\tanh\xi_2]. \tag{E25}
$$


Under E15 and xi_2>xi_1, the bracket is strictly positive. Indeed `tanh x/x` is strictly decreasing, as follows from the derivative sign already proved for q_xi, so `xi_2 tanh xi_1>xi_1 tanh xi_2`.

For a fixed external phase `0< phi<=r` and fixed kappa>=0, let theta_star be the internal phase of the common infinite current f. A first-order expansion of the strictly monotone implicit equation, whose theta derivative is `1+kappa f'(theta_star)>=1`, gives


$$
M(I_{1,M}(\phi)-I_{2,M}(\phi))
 \longrightarrow-\frac{C\sin\theta_*}
 {\pi^2(1+\kappa f'(\theta_*))}
 [m_1\xi_2^2\tanh\xi_1-m_2\xi_1^2\tanh\xi_2]. \tag{E26}
$$


One can justify the expansion directly: the two intrinsic remainders and their first phase derivatives are uniformly o(1/M), by the same analytic small-tau expansion and the O(M^-3) squared-tail bound. The inverse equation first yields theta_i,M-theta_star=O(1/M); substitution then gives E26. Its nonzero limit proves the 1/M order for this specified pair.

## 17.9. Calibrated ambiguity with nonzero signal and a strong channel

### 17.9.1. Statement with all calibrations fixed

Fix an arbitrary common known microscopic current prefactor `C>0`, common known circuit parameter `kappa>=0`, and aperture `0< r<=pi/2`. Define


$$
A=C\tanh(1)\tanh(2)>0,\qquad
 a=\frac{A}{1+\kappa A}>0,\qquad q=\frac9{10}.
 \tag{NV1}
$$


For a finite list of microscopic transparencies, the intrinsic and observed currents are


$$
f_{\xi,\tau}(\theta)
 =C\sin\theta\sum_{j=1}^{N}
 \tau_j\frac{\tanh\!\left(\xi\sqrt{1-\tau_j\sin^2(\theta/2)}\right)}
 {\sqrt{1-\tau_j\sin^2(\theta/2)}},
 \qquad
 \phi=\theta+\kappa f_{\xi,\tau}(\theta),\quad
 I_{\xi,\tau}(\phi)=f_{\xi,\tau}(\theta).
 \tag{NV2}
$$


Consider the union over finite `N` of the parameter classes


$$
\mathcal P_N=
 \left\{(\xi,\tau):\;
 \xi\in\{1,2\},\quad 0< \tau_1< \cdots< \tau_N< q,\quad \tau_N\ge\tfrac14,\quad
 C\tanh(\xi)\sum_{j=1}^{N}\tau_j=A\right\}.
 \tag{NV3}
$$


The exact count `N` is a supplied data label. Both `A` and hence the exact observed slope `a` may also be supplied. The prefactor `C`, the circuit parameter `kappa`, the aperture, the common upper transparency bound, the presence of a channel with transparency at least `1/4`, and the temperature candidate set are fixed throughout this class. In particular this is not an instability produced by an unknown signal scale, by currents tending uniformly to zero, or by all channels becoming weak together and giving a purely sinusoidal limit.

**Theorem NV1.** There is an explicit finite constant `K_r`, depending only on `C,r`, such that for every integer `M>=2` there are two members of `P_(2M)`, one with `xi=1` and one with `xi=2`, whose observed currents obey


$$
\|I_1-I_2\|_{C[-r,r]}\le \frac{K_r}{M}=\frac{2K_r}{N}.
 \tag{NV4}
$$


Each candidate has exactly the same positive intrinsic slope `A`, the same positive observed slope `a`, the same known `N=2M,C,kappa`, and strictly distinct positive channels below `9/10`, with at least one channel above `1/4`. Its total transmission is, respectively, exactly


$$
S_1=\tanh(2),\qquad S_2=\tanh(1).
 \tag{NV5}
$$


Moreover every member of the whole class NV3 satisfies the positive response bound


$$
I(\phi)\ge
 \frac{A(\sin r/r)}{1+\kappa A(\sin r/r)}\,\phi,
 \qquad 0\le\phi\le r.
 \tag{NV6}
$$


Oddness supplies the corresponding bound for the magnitude at negative phase. Thus the ambiguity persists despite a common calibrated positive slope and a uniform positive lower response at every fixed positive phase.

### 17.9.2. Constructing the two exactly calibrated finite spectra

Write


$$
b_n(x)=\left(1+\frac{\pi^2(2n+1)^2}{4x^2}\right)^{-1},\qquad
 T_M(x)=\sum_{n=M}^{\infty}b_n(x).
$$


The established positive series identity and elementary telescoping bound give


$$
\sum_{n\ge0}b_n(x)=\frac{x\tanh x}{2},\qquad
 0< T_M(x)\le\frac{x^2}{\pi^2 M}.
 \tag{NV7}
$$


Start with the two finite lists, counting physical channels individually:

1. At `xi=1`, take `b_0(2),...,b_(M-1)(2)` and `M` additional channels, each equal to `epsilon_M=1/(8M^2)`.
2. At `xi=2`, take two copies of each of `b_0(1),...,b_(M-1)(1)`.

Both lists contain exactly `N=2M` channels. Their transmission sums are


$$
S_1-T_M(2)+\frac1{8M},\qquad S_2-2T_M(1).
$$


Adjust just the first main channel of each list by the real quantities


$$
d_{1,M}=T_M(2)-\frac1{8M},\qquad d_{2,M}=2T_M(1).
 \tag{NV8}
$$


For the second list, only one of the two copies of `b_0(1)` is adjusted. The sums now equal the target values NV5 *exactly*. A sign assertion for `d_1,M` is unnecessary. The sufficient bounds are


$$
-\frac1{8M}< d_{1,M}\le\frac4{\pi^2M},\qquad
 |d_{1,M}|\le\frac4{\pi^2M},\qquad
 0< d_{2,M}\le\frac2{\pi^2M}.
 \tag{NV9}
$$


All adjusted entries remain strictly between zero and `q=9/10` for every `M>=2`. Indeed, the smallest possible adjusted first entry of model 1 is greater than `b_0(2)-1/16>0`, whereas its largest is at most


$$
b_0(2)+\frac2{\pi^2}< \frac{16}{25}+\frac29< \frac9{10}.
$$


Here the coarse estimate uses `pi^2>9`; positivity of the lower bound is immediate from, for example, `pi^2< 10`. For model 2, the adjusted first entry is positive and at most


$$
b_0(1)+\frac1{\pi^2}< \frac4{13}+\frac19< \frac9{10}.
$$


Every other original entry is smaller, and every padding entry is at most `1/32`. This also gives a common gap from transparency one; the construction still has no common gap from zero.

#### Removing coincidences while retaining the sum exactly

For any finite list `t` in `(0,q)^N`, with `N>=2`, and any `epsilon>0`, there is a perturbation `u` satisfying


$$
\sum_j u_j=0,\qquad \sum_j|u_j|< \epsilon,
 \qquad 0< t_j+u_j< q,
 \qquad t_j+u_j\ne t_k+u_k\quad(j\ne k).
 \tag{NV10}
$$


To prove this, work in the linear hyperplane `H={u:sum u_j=0}`, which has positive dimension. A sufficiently small relative ball about zero stays inside the open box `(0,q)^N` after translation by `t`. Each forbidden coincidence `u_j-u_k=t_k-t_j` cuts out a proper affine hyperplane of `H`: the functional `u_j-u_k` is nonconstant on `H`. A finite union of these proper affine hyperplanes cannot fill a relative open ball. Choose a point of the complement with the prescribed `l1` size. Sorting the final entries changes no spectrum or sum.

Each corrected list already contains a channel strictly above `1/4`: the adjusted first entries are at least `b_0(2)-1/16>1/4` and `b_0(1)>1/4`, respectively. For each list let `g_i>0` be the margin of that designated entry above `1/4`. Apply NV10 separately with `epsilon=min(1/N,g_i/2)`. The designated entry stays above `1/4`; the sums NV5, channel count, thermal parameter, prefactor and circuit parameter are preserved exactly, while all channels within each spectrum become strictly distinct. Their slopes are therefore exactly


$$
f_1'(0)=C\tanh(1)S_1=A=C\tanh(2)S_2=f_2'(0),
 \qquad I_1'(0)=I_2'(0)=a.
 \tag{NV11}
$$


This is an existence construction with arbitrarily small perturbations. No uniform minimum spacing of channels is claimed.

### 17.9.3. Explicit uniform current bound

Put `z_r=sin^2(r/2)`, and define the following finite constants:


$$
\begin{aligned}
 D_r&=\frac{4C\sin r}{\pi^2\sqrt{1-b_0(2)z_r}},\\
 B_r&=\frac{C\sin r}{8\sqrt{1-z_r/8}},\\
 L_r&=C\sin r\left[(1-z_r)^{-1/2}
 +\frac{z_r}{2(1-z_r)^{3/2}}\right],\\
 K_r&=D_r+B_r+\left(1+\frac6{\pi^2}\right)L_r.
 \end{aligned}
 \tag{NV12}
$$


For the original, unpadded truncations, E20 gives intrinsic sup distance at most `D_r/M` on `[-r,r]`. Adding the `M` padding channels changes the first curve by at most `B_r/M`: their total transmission is `1/(8M)`, the thermal factor is at most one, and their denominator is at least `sqrt(1-z_r/8)`.

For completeness, the uniform one-channel sensitivity used for the subsequent edits is


$$
\sup_{0< \tau< 1,\,|\theta|\le r}
 \left|\partial_\tau\!\left[
 C\tau\sin\theta\,
 \frac{\tanh(\xi\sqrt{1-\tau\sin^2(\theta/2)})}
 {\sqrt{1-\tau\sin^2(\theta/2)}}\right]\right|\le L_r.
 \tag{NV13}
$$


It holds for every finite positive `xi`. Writing `q_xi(x)=tanh(xi sqrt(x))/sqrt(x)`, use


$$
0< q_\xi(x)\le x^{-1/2},\qquad
 |q_\xi'(x)|\le\frac1{2x^{3/2}}.
$$


The derivative bound follows from `0< tanh u-u sech^2u< 1`; differentiating this expression proves its positivity, and its upper bound follows from `tanh u< 1`. The chain rule and `x>=1-z_r` then give NV13. Integrating along the line segment between any two lists in `(0,1)^N` gives a curve-change bound `L_r` times their `l1` distance.

The two single-channel mass corrections NV8 therefore add at most


$$
L_r(|d_{1,M}|+|d_{2,M}|)\le\frac{6L_r}{\pi^2M}
$$


to the distance between the two curves. The two sum-preserving distinctness perturbations add less than `2L_r/N=L_r/M`. Adding these four contributions proves the intrinsic counterpart of NV4 with the stated `K_r`.

Every microscopic current in NV2 is odd and strictly increasing on `[-r,r]` for `r<=pi/2`. For nonnegative phase, `sin(theta)` increases and `q_xi(1-tau sin^2(theta/2))` increases; differentiation or continuity handles the endpoint. Thus `theta+kappa f(theta)` has derivative at least one and its image contains `[-r,r]`. For the same `kappa>=0`, the mapping from an intrinsic monotone current to its observed current is nonexpansive in sup norm: if `I_f(phi)>=I_g(phi)`, their internal phases obey `theta_f<=theta_g`, and


$$
I_f-I_g=f(\theta_f)-g(\theta_g)
 \le f(\theta_g)-g(\theta_g)\le\|f-g\|_\infty.
$$


The opposite inequality is symmetric; `kappa=0` is immediate. This proves NV4 on the whole observed interval, without imposing an upper bound on the fixed `kappa`.

Finally, for every member of NV3 and `0<=theta<=r`, kernel monotonicity gives `f(theta)>=A sin(theta)>=A (sin r/r)theta`. Insert `theta=phi-kappa I(phi)` and rearrange to obtain NV6. This lower bound applies to the constructed pair and to the entire exactly calibrated class.

#### A uniform separation from the purely sinusoidal intrinsic current

For the normalized thermal kernel, direct differentiation at zero gives


$$
h_\xi(z)=\frac{\tanh(\xi\sqrt{1-z})}{\sqrt{1-z}\tanh\xi}
 =1+\gamma_1(\xi)z+O(z^2),\qquad
 \gamma_1(\xi)=\frac12-\frac{\xi}{\sinh(2\xi)}>0.
 \tag{NV13a}
$$


Positivity follows from `sinh(2xi)>2xi`. Write `gamma_*=min(gamma_1(1),gamma_1(2))>0`. The Taylor expansions of `sin(theta)` and `sin^2(theta/2)` give, without a suppressed factorial,


$$
\frac{f'''(0)}{A}+1
 =\frac32\gamma_1(\xi)\frac{\sum_j\tau_j^2}{\sum_j\tau_j}
 \ge\frac{3\gamma_*}{32\tanh(2)}>0.
 \tag{NV13b}
$$


Here `sum tau_j^2>=1/16` follows from `max tau_j>=1/4`, and `sum tau_j<=tanh(2)` follows from the exact slope constraint. Thus the normalized cubic derivative stays uniformly away from its sinusoidal value `-1`.

The separation also holds for the curves themselves, not only their derivatives. The positive partial-fraction expansion E11 gives `h_xi(z)>=1+gamma_1(xi)z` for nonnegative `z< 1`. Consequently every member of NV3 satisfies


$$
f(\theta)-A\sin\theta
 \ge A\sin\theta\,
 \frac{\gamma_*\sin^2(\theta/2)}{16\tanh(2)}>0,
 \qquad 0< \theta\le r.
 \tag{NV13c}
$$


In particular these intrinsic currents cannot converge uniformly to `A sin(theta)` on any fixed positive aperture. For a fixed common `kappa`, their observed responses are likewise uniformly separated at `phi=r` from the observed response of `A sin(theta)`: use the monotonicity of the observation map with respect to its intrinsic input and the strictly larger common lower function in NV13c. The positive separation may depend on the fixed `C,kappa,r` and is not claimed uniform as the aperture tends to zero or the circuit parameter grows.

The constructed spectra still converge to the specific common infinite-spectrum current from E16, because each mass correction and distinctness perturbation changes the response by `O(1/M)`. That common intrinsic current is not sinusoidal. Its normalized transform is the resolvent of `B_1 B_2`, so its first nonconstant coefficient is `gamma_1(1)gamma_1(2)`, and


$$
\frac{f_\infty'''(0)}{A}+1
 =\frac32\gamma_1(1)\gamma_1(2)>0.
 \tag{NV13d}
$$


This uses the same normalized kernel convention as NV13a; the factor `3/2` comes from `6*(1/4)` in the cubic Taylor coefficient.

### 17.9.4. Sharp deterministic temperature risk, with nonzero signal

Let a reported curve be `Y=I_p+e` in `C[-r,r]`, with deterministic continuous error satisfying `||e||_infinity<=delta`. Estimators may use the exact count label `N` and all common constants in NV1--NV3, including the exact slope `a`; they may output any real number. Define


$$
R(\delta)=\inf_{\widehat\xi}
 \sup_{N\ge1}\sup_{p\in\mathcal P_N}
 \sup_{\|e\|_\infty\le\delta}
 \big|\widehat\xi(N,I_p+e)-\xi(p)\big|.
 \tag{NV14}
$$


Empty `P_N` contribute nothing to the supremum.

**Corollary NV2.** For every `delta>0`, `R(delta)=1/2`. At `delta=0`, a set-theoretic exact inverse has zero error.

For the lower bound, select an integer `M>=max(2,K_r/(2delta))` and the NV1 pair with its common label `N=2M`. The midpoint curve `Y=(I_1+I_2)/2` lies within `delta` of both responses. Both candidate models have the same supplied slope and count, so the estimator receives exactly the same data and labels in either case. At least one absolute error is at least `1/2`. The constant real estimate `3/2` proves the matching upper bound. Because each finite spectrum has a positive individual minimum transparency, the finite-spectrum complete-germ uniqueness theorem E2 gives the noiseless exact inverse; equality on a real interval implies equality of its analytic germ. No computable or measurable inverse is claimed.

At a specified *fixed* even count `N>=4`, this argument only yields the lower bound for `delta>=K_r/N`. It does not say that every positive noise level has risk `1/2` for each fixed `N`. The exact all-positive-noise assertion is for the union across unbounded finite `N`, even though the actual `N` is supplied for each data set. The constant `K_r` is sufficient and is not asserted sharp. With estimates restricted to `{1,2}` rather than arbitrary real values, the corresponding midpoint lower bound would be one; NV14 deliberately uses absolute loss with real estimates.

### 17.9.5. What this refinement establishes and what breaks it

The obstruction is present under a fixed known current scale, a fixed known circuit parameter, a common exact positive slope, a positive whole-curve lower response, a known finite channel-count label, strict channel distinctness, a common gap from transparency one, and a transparency of at least `1/4`. It therefore survives removal of the zero-signal, repeated-channel, and all-channels-weak sinusoidal special cases. Its common limiting current has a strictly nonzero normalized cubic excess over a sine. It still uses unbounded channel count and additional arbitrarily weak, arbitrarily close channels. No fixed-complexity or uniformly separated inverse is addressed.

The two total transmissions NV5 are unequal. If the exact physical total transmission or normal conductance is independently supplied, then `A/(C sum tau)=tanh(xi)` identifies the temperature parameter immediately. The theorem supplies the common interval `[tanh(1),tanh(2)]` for this positive quantity, not the exact value as an additional shared observation. Exact normal-conductance calibration therefore breaks this displayed ambiguity. The parameter `xi` is the dimensionless thermal parameter; independent recovery of an unknown superconducting gap and absolute temperature remains outside scope.


## 17.10. Classical ingredients, new deductions, and open boundaries

The cosh product, partial fractions, compact-moment determinacy, inverse analytic continuation, positive-kernel mixture interchange, and a two-model deterministic minimax argument are classical ingredients. The candidate contribution is their explicit combination into this Josephson nuisance-parameter classification: (i) unknown-temperature uniqueness for every finite positive-channel spectrum even with unknown N and C, together with its exact integer normalization ambiguity; (ii) arbitrary effective spectral uniqueness after a specified physical mass calibration; (iii) exact temperature-exchange counterexamples with no zero atom, including same-C integer microscopic spectra of infinite finite-conductance size; (iv) a quantified finite-count closure instability and its stable-circuit transfer.

There is no claim that every gapless spectrum is nonidentifiable. E5/E6 exhibit a family that prevents a general uniqueness theorem on the unrestricted class. A common positive gap is a sufficient structural assumption, not a necessary condition for identification of each individual spectrum. No practically stable analytic continuation algorithm follows from E2. The normal-conductance observation is separate and breaks the displayed exchange examples. Finite-temperature kernel identifiability at a prescribed finite derivative order, finite-sample sharp rates with temperature unknown, full-circuit quantum spectroscopy, unknown gap/temperature separation and nonlinear environmental inductance remain outside the proved scope.


# 18. Stable-branch endpoint information

## 18.1. Model and the information being measured

Consider one perfectly transmitting equilibrium short-junction channel with known positive current prefactor C. Write j=I/C, lambda=C kappa, and xi=Delta/(2 k_B T)>0. The phase and current units, the origin of phase, C, and the assertion that there is exactly one channel of transmission one are calibrated assumptions. The unknowns are lambda>=0 and xi. Inferring the physical temperature additionally requires a known gap Delta or a prescribed gap-temperature relation. We do not infer temperature from xi if the gap is independently unknown.

The intrinsic positive-current branch is


$$
f_\xi(\theta)=2\sin(\theta/2)\tanh(\xi\cos(\theta/2)),\qquad
 \Phi_{\lambda,\xi}(\theta)=\theta+\lambda f_\xi(\theta),\quad 0\le\theta\le\pi.
 \tag{B1}
$$


At each finite xi the intrinsic current f_xi is zero at both endpoints; the phase map Phi has endpoint values zero and pi. The branch issued from theta=0 is called statically regular while dPhi/dtheta>0. This is precisely the static load-line condition used here; it is not a theorem about noisy switching, thermally activated escape, quantum dynamics, or the experimental ability to follow a metastable branch.

The two proposed ideal observations are the zero-current observed slope a=dj/dphi at zero and the endpoint phase


$$
E(\lambda,\xi)=\max_{0\le\theta\le\pi}\Phi_{\lambda,\xi}(\theta).
 \tag{B2}
$$


The maximum is either the ordinary positive-current endpoint theta=pi, or the first interior loss of static regularity. Measuring this maximum is an extra observation about the domain of a branch. It is not one of the fixed phase-current readings in the baseline no-go results. The error model below supplies validated error bars for a and E; it does not claim to obtain an exact derivative from finitely many noisy currents at no cost.

The equilibrium kernel in (B1), current-phase fitting, and static series-inductance relation are established physical modeling ingredients. Only the inverse classification and the precision statements below are candidate new consequences.

## 18.2. Exact fold classification

Put x=cos(theta/2), u=xi x, and


$$
g_\xi(x)=x\tanh(\xi x)-\xi(1-x^2)\operatorname{sech}^2(\xi x).
$$


Direct differentiation gives f'_xi(theta)=g_xi(x) and


$$
g'_\xi(x)=\tanh(\xi x)+3\xi x\operatorname{sech}^2(\xi x)
 +2\xi^2(1-x^2)\operatorname{sech}^2(\xi x)\tanh(\xi x)>0
 \quad(0< x\le1).
 \tag{B3}
$$


Also g_xi(0)=-xi and g_xi(1)=tanh xi. Consequently:

* If lambda xi<=1, Phi is strictly increasing on [0,pi), E=pi, and there is no interior fold. At equality the derivative vanishes only at theta=pi.
* If lambda xi>1, there is a unique x_* in (0,1) such that


$$
1+\lambda x_*\tanh(\xi x_*)
 =\lambda\xi(1-x_*^2)\operatorname{sech}^2(\xi x_*).
 \tag{B4}
$$


Then theta_*=2 arccos x_* is the unique maximum of Phi, the first loss of regularity, and E>pi. The second derivative of Phi at theta_* is strictly negative by (B3), so the interior fold is nondegenerate.

These assertions include all finite positive xi and nonnegative lambda, not merely a low-temperature expansion.

## 18.3. Exact two-observation identification and its nonfold boundary

The observed slope is


$$
a=\frac{\tanh\xi}{1+\lambda\tanh\xi},\qquad
 \lambda=\frac1a-\coth\xi,\qquad 0< a< 1.
 \tag{B5}
$$


For a fixed a in (0,1), define xi_min(a)=arctanh a, and let xi_c(a) be the unique solution of


$$
\coth\xi_c+\frac1{\xi_c}=\frac1a.
 \tag{B6}
$$


Existence and uniqueness follow because coth xi+1/xi decreases continuously from infinity to one. It is larger than 1/a at xi_min, hence xi_c>xi_min. Every model with slope a is parameterized by xi>=xi_min and lambda=1/a-coth xi.

**Theorem B1 (complete endpoint experiment).** The feasible pairs (a,E) are exactly


$$
0< a< 1,\qquad \pi\le E< \pi+2(1/a-1).
 \tag{B7}
$$


For E=pi the full compatible set is


$$
\xi\in[\xi_{\min}(a),\xi_c(a)],\qquad \lambda=1/a-\coth\xi.
 \tag{B8}
$$


For every pi< E< pi+2(1/a-1), there is exactly one compatible pair (lambda,xi), and it satisfies lambda xi>1. Thus the interior-fold part of this two-observation experiment is globally identifying; the nonfold datum gives an exact nontrivial interval instead.

**Proof.** The classification in Section 18.2 proves (B8). On xi>xi_c set lambda(a,xi)=1/a-coth xi and let x_*(a,xi) be the unique fold. The implicit function theorem applied to (B4) makes the fold smooth, since its x derivative is positive. At the stationary point the derivative through theta_* vanishes. Since lambda_xi=csch^2 xi,


$$
\frac{\partial E(a,\xi)}{\partial\xi}
 =2\sqrt{1-x_*^2}\left[
 \lambda x_*\operatorname{sech}^2(\xi x_*)
 +\tanh(\xi x_*)\operatorname{csch}^2\xi\right]>0.
 \tag{B9}
$$


As xi decreases to xi_c, x_* tends to zero and E tends to pi. As xi tends to infinity, lambda tends to lambda_infty=1/a-1>0. Equation (B4) forces x_* to zero: otherwise its right side tends to zero while its left side is at least one. It also forces xi x_* to infinity, because bounded xi x_* and x_* tending to zero would make the right side diverge. Therefore f_xi(theta_*) tends to two and E tends to pi+2 lambda_infty. Strict monotonicity and continuity prove the full range and uniqueness. The strict upper endpoint is never attained at finite xi. This proves the theorem. QED.

This is a constructive one-dimensional inverse: given a and an admissible E>pi, solve the strictly increasing scalar equation E(a,xi)=E; at each xi the fold equation is itself strictly monotone in x. Interval bisection on validated function enclosures therefore gives a certified inverse, without assuming that nonlinear least-squares fitting has a unique solution. The statement does not extend to an unknown transmission or an unknown number of channels.

## 18.4. Low-temperature asymptotics with all nuisance parameters retained

Let a lie in a fixed compact interval [a_-,a_+] inside (0,1). Then lambda_infty=1/a-1 lies in a compact positive interval. All estimates in this section are uniform in a. For xi sufficiently large define u_*=xi x_* and L=log(4 lambda_infty xi).

**Theorem B2 (fold approach and endpoint sensitivity).** As xi tends to infinity,


$$
2u_*=L+O(\log\xi/\xi),\qquad
 x_*=\frac{L}{2\xi}+O(\log\xi/\xi^2),
 \tag{B10}
$$



$$
E_\infty(a)-E(a,\xi)
 =\frac{\log(4\lambda_\infty\xi)+1}{\xi}
 +O\!\left(\frac{(\log\xi)^2}{\xi^2}\right),
 \quad E_\infty(a)=\pi+2\lambda_\infty,
 \tag{B11}
$$


and


$$
\frac{\partial E(a,\xi)}{\partial\xi}
 =\frac{\log(4\lambda_\infty\xi)}{\xi^2}
 \left[1+O\!\left(\frac{\log\xi}{\xi}\right)\right].
 \tag{B12}
$$


**Proof.** Write lambda=lambda_infty+O(e^{-2xi}). The elementary arguments in Section 18.3 give x_*=o(1), u_* tending to infinity. Equation (B4) then implies sech^2 u_* asymptotic to 1/(lambda xi), initially yielding 2u_*=log(4 lambda xi)+o(1). In particular u_*=O(log xi). Substitute this back into (B4): its left side is 1+O(log xi/xi), the factor 1-x_*^2 is 1+O((log xi)^2/xi^2), and sech^2 u=4 e^{-2u}(1+O(e^{-2u})). Hence


$$
4\lambda\xi e^{-2u_*}=1+O(\log\xi/\xi).
$$


Taking logarithms proves (B10). It also gives tanh u_*=1-1/(2 lambda xi)+O(log xi/xi^2). Expand 2 arccos x_*=pi-2x_*+O(x_*^3) and sqrt(1-x_*^2)=1-x_*^2/2+O(x_*^4) in the exact expression for E; this proves (B11). Uniformity follows from the fixed positive upper and lower bounds on lambda_infty.

Do not differentiate a big-O remainder to prove (B12). Instead substitute (B4) directly into (B9): the first term is exactly


$$
\frac{2x_*}{\xi\sqrt{1-x_*^2}}
 (1+\lambda x_*\tanh u_*),
$$


and the second is O(e^{-2xi}). Inserting (B10) gives (B12). QED.

## 18.5. A matching deterministic precision law for this endpoint experiment

Fix 0< a_-< a_+< 1. For large R let the parameter class consist of a in [a_-,a_+] and xi in [R,2R], with lambda=1/a-coth xi. A data report is any (a_tilde,E_tilde) satisfying max(|a_tilde-a|,|E_tilde-E(a,xi)|)<=delta. Let Risk_end(delta,R) be the infimum, over all estimators of xi from that report, of the worst absolute xi error over this class and all such reports.

**Theorem B3 (sharp error order).** There are c,C,R_0>0 depending only on the fixed a interval such that for every R>=R_0 and delta>0,


$$
c\min\{R,\delta R^2/\log R\}
 \le \operatorname{Risk}_{\rm end}(\delta,R)
 \le C\min\{R,\delta R^2/\log R\}.
 \tag{B13}
$$


**Proof.** Formula (B12) gives positive uniform derivative bounds c_0 log R/R^2 <= E_xi <= C_0 log R/R^2 on the class. By the envelope identity, E_a=-f_xi(theta_*)/a^2, so |E_a|<=2/a_-^2. Select a least-residual fit over the compact parameter class. The true model is feasible, and the fitted and true observation vectors differ in each coordinate by at most 2delta. At a common value of a, changing the second fitted coordinate adds at most (4/a_-^2)delta to the phase discrepancy. The mean value theorem in xi therefore bounds the error by C delta R^2/log R. The class diameter also bounds the error by R, proving the upper bound.

For the lower bound keep a fixed in the interior of its interval. Choose two xi values around 3R/2, separated by h=c_1 min(R,delta R^2/log R) with a sufficiently small fixed c_1. The upper derivative bound ensures that their endpoint phases differ by at most 2delta. Their slope observations are identical. The midpoint of the two observation vectors is an admissible report for both models, so every estimator has error at least h/2 on one of them. This proves (B13). QED.

This result concerns a deterministic two-observation experiment and estimates the dimensionless inverse-temperature parameter. It does not claim a sample-complexity theorem or that real switching thresholds provide the stipulated error bars.

## 18.6. Comparison with fixed-aperture current observations

The endpoint moves with the parameter. To see why observing it supplies information that ordinary small-phase currents can lack, fix a in (0,1) and phi_0 in (0,pi). Let lambda_infty=1/a-1, and let theta_0 in (0,pi) be the unique solution of


$$
\phi_0=\theta_0+2\lambda_\infty\sin(\theta_0/2),\qquad
 r_0=\cos(\theta_0/2)>0.
 \tag{B14}
$$


For each large xi put lambda_xi=1/a-coth xi, and write j_xi(phi) for the regular observed branch. For large xi the entire fixed interval [-phi_0,phi_0] belongs to that branch.

**Theorem B4 (fixed-aperture indistinguishability).** Constants c,C>0 depending on a and phi_0 satisfy, for all sufficiently large R,


$$
c e^{-2r_0R}
 \le\sup_{|\phi|\le\phi_0}|j_{2R}(\phi)-j_R(\phi)|
 \le C e^{-2r_0R}.
 \tag{B15}
$$


These two models have exactly the same zero-current slope a. Thus if the deterministic whole-curve error allowance is at least C e^{-2r_0R}, a common report gives temperature-parameter error at least R/2 for one model. A single pair already establishes this lower bound even for any number of adaptive queries in the fixed aperture.

**Proof.** On the zero-temperature regular branch, f_infty(theta)=2 sin(theta/2), and d(theta+lambda_infty f_infty)/dtheta=1+lambda_infty cos(theta/2)>=1. The finite-temperature maps converge in C^1 on a compact interval slightly beyond [0,theta_0], since its cosine half-angle has a positive lower bound. Their inverse branches exist on the required fixed aperture for all sufficiently large xi.

At a fixed external phi>0, let theta_infty(phi) denote the limiting internal phase, r=cos(theta_infty/2), and s=sin(theta_infty/2). Since lambda_xi-lambda_infty=O(e^{-2xi}) and r< 1,


$$
j_\infty(\phi)-j_\xi(\phi)
 =\frac{4s}{1+\lambda_\infty r}e^{-2r\xi}(1+o(1)).
 \tag{B16}
$$


To justify this expansion, first use the implicit equation and its uniformly positive derivative to bound the phase displacement by O(e^{-2r xi})+O(e^{-2xi}); multiplication by xi tends to zero. Therefore replacing the perturbed phase in the exponential by theta_infty changes its relative factor by 1+o(1). Taylor expansion of the implicit equation then divides the intrinsic leading defect 4s e^{-2r xi} by 1+lambda_infty r. The inductance change has the smaller exponent e^{-2xi}.

For the uniform upper bound, first work on the slightly larger compact internal-phase interval used above. Its minimum cosine half-angle is some r_1< r_0, so the inverse-equation estimate uniformly gives a phase displacement O(e^{-2r_1 xi}). In particular xi times this displacement tends to zero uniformly. Substitution back into the exponential improves the bound to C e^{-2r_0 xi}, because the limiting phases satisfy r(phi)>=r_0. Near phi=0 the prefactor only decreases and the O(e^{-2xi}) inductance term remains bounded by this envelope. Applying (B16) at phi=phi_0 gives a positive leading coefficient and shows j_{2R}(phi_0)-j_R(phi_0) is asymptotic to that coefficient times e^{-2r_0R}. This proves both bounds. The midpoint report proves the statistical decision statement, with no probability model involved. QED.

The distinction is now quantitative and model-explicit: for a calibrated single ballistic channel, a branch-domain observation has the polynomial error law (B13), while whole-curve reports on a fixed aperture can hide order-R differences at exponentially small error. This does not override the infinite-weak-channel non-identification theorem, which belongs to a larger spectral class and different available information.

## 18.7. Boundaries and attribution

The envelope theorem, implicit function theorem, midpoint two-model argument, and tanh asymptotics are classical tools. The new scope proposed for review is their exact combination with the physical static branch to obtain (B7)–(B15), not a new general inverse-function or minimax principle. The zero-temperature finite-channel statements, arbitrary effective-mixture statements, and quantum energy spectroscopy remain separate experiments. Transmission below one, unknown scale, extra channels, thermal switching, and nonequilibrium occupations are not covered by B1–B4. Those exclusions are mathematical scope limits, not experimental diagnoses.

# 19. Consequences and remaining boundaries

The finite-channel and unrestricted-spectrum results are compatible. Every finite positive microscopic spectrum has a positive minimum transparency and is therefore pointwise identifiable from its exact complete thermal response. Yet the union of all such spectra has no common lower support bound or complexity bound. The explicit exchange approximants show that its inverse need not be uniformly continuous even when the estimator is told the common prefactor, the series inductance and the same growing channel count. Section 17.9 further fixes a common known positive intrinsic and observed slope, requires a channel of transparency at least one quarter, and bounds all transparencies below nine tenths. Its currents have a uniform positive signal and remain uniformly separated from a purely sinusoidal intrinsic response. The risk value one half in Section 17 refers precisely to the two allowed thermal parameters $\{1,2\}$ and arbitrary real-valued estimates; it is neither a nonzero noiseless risk nor a fixed-count compact-class impossibility result.

There are two different ways to change that information. Independently knowing the physical total weight identifies the thermal parameter from the de-embedded intrinsic slope and makes compact moments recover the entire effective spectrum. This statement covers gapless measures and is stronger than merely observing that the displayed exchange pair has different normal conductances. Alternatively, in the calibrated one-ballistic-channel class, following the statically regular branch supplies an endpoint phase whose low-temperature sensitivity is of order $(\log\xi)/\xi^2$. The endpoint measurement has not been obtained for free from a fixed-aperture current trace, and the analysis does not model activation-induced or quantum switching. These hypotheses determine the practical interpretation of the positive results.

The global seventh-order theorem resolves the remaining branch ambiguity of the strict two-channel zero-temperature model. Its compact four-current consequence is uniform over distant parameters in the same specified compact set, not merely within a local chart. Its constants are not made explicit as universal experimental design numbers and can deteriorate as channels close, collide, or approach unit transmission, or as inductance ranges grow. The local lower bound near the earlier fifth-order fold still proves the sharp aperture exponent for classes containing that fold neighborhood.

Several questions remain outside the proved results: a global finite-data threshold for arbitrary known channel count; finite-temperature finite-data recovery with unknown thermal parameter and a specified finite complexity; optimal approximation rates among all finite spectra; robustness to unknown phase or gain distortions; and the inference of microscopic channels from full quantum-circuit spectroscopy. A lower bound for a specified truncation sequence is not the optimum over all possible spectra. A sufficient spectral gap is not asserted to be necessary for every individual measure. The proofs use established inverse and asymptotic tools, while the exact physical-model statements require the separate arguments given here. Finite symbolic certificates and numerical diagnostics support only their stated computations; they are not experimental evidence or proof-assistant verification.

# References


[R1] D. Willsch et al., Observation of Josephson harmonics in tunnel junctions, Nature Physics 20, 815--821 (2024). DOI: [10.1038/s41567-024-02400-8](https://doi.org/10.1038/s41567-024-02400-8). [Official full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11116114/).

[R2] J. Kim et al., Higher-order harmonics in Josephson tunnel junctions due to series inductance, Nature Physics 22, 897--902 (2026). DOI: [10.1038/s41567-026-03285-5](https://doi.org/10.1038/s41567-026-03285-5). Technical text inspected: [arXiv:2507.08171v1](https://arxiv.org/html/2507.08171v1), including supplementary S2.1--S2.3. Publication metadata was verified separately; byte equality with the published final text was not checked.

[R3] A. R. Akhmerov, Transmission representation of the Josephson free energy beyond the short-junction limit, [arXiv:2610.18980v1](https://arxiv.org/html/2610.18980v1), 2026. Abstract, model statements, coefficient bounds and selected appendices were inspected. This is an adjacent broader intrinsic-response result, not a verified duplicate of the present inverse problem.

[R4] C. Baumgartner et al., Josephson Inductance as a Probe for Highly Ballistic Semiconductor-Superconductor Weak Links, Physical Review Letters 126, 037001 (2021). DOI: [10.1103/PhysRevLett.126.037001](https://doi.org/10.1103/PhysRevLett.126.037001). Equation (3), finite-temperature short-ballistic current--phase formula, checked in the [author-hosted paper](https://manfragroup.org/wp-content/uploads/2021/01/2021.01.21_Physical-Review-Letters_Josephson-Inductance-as-a-Probe-for-Highly-Ballistic-Semiconductor-Superconductor-Weak-Links.pdf).

[R5] D. J. Perello et al., Non-ergodic Area Scaling of Andreev Transport in Al/AlO$_x$/Al Tunnel Junctions, [arXiv:2611.17511v1](https://arxiv.org/abs/2611.17511), 2026. Abstract and metadata inspected; full text was not obtained in this study.

[R6] A. Miano et al., Hamiltonian Extrema of an Arbitrary Flux-Biased Josephson Circuit, PRX Quantum 4, 030324 (2023). DOI: [10.1103/PRXQuantum.4.030324](https://doi.org/10.1103/PRXQuantum.4.030324). Appendix A gives nonlinear inductance Taylor-composition machinery; the elementary series inversion used here is not asserted as a new general method.

[R7] Z. Páles and P. Pasteczka, On Kedlaya-type inequalities for weighted means, Journal of Inequalities and Applications 2018, article 99 (2018). DOI: [10.1186/s13660-018-1685-z](https://doi.org/10.1186/s13660-018-1685-z). Theorem 4.5 and section 4.5 provide the general weighted-mean concavity background for the finite-mixture part of Theorem 5. This reference is mathematical background, not a disciplinary flagship comparator.

[R8] E. M. Spanton et al., Current-phase relations of few-mode InAs nanowire Josephson junctions, Nature Physics 13, 1177--1181 (2017). DOI: [10.1038/nphys4224](https://doi.org/10.1038/nphys4224). Technical text inspected: [author preprint](https://arxiv.org/pdf/1701.01188), including the CPR fit and Methods discussion of self-inductance and instrumental uncertainty.

[R9] S. Hart et al., Current-phase relations of InAs nanowire Josephson junctions: From interacting to multimode regimes, Physical Review B 100, 064523 (2019). DOI: [10.1103/PhysRevB.100.064523](https://doi.org/10.1103/PhysRevB.100.064523). Technical text inspected: [author preprint](https://arxiv.org/pdf/1902.07804), especially Supplement III on channel fitting. The version of record was not compared line by line.

[R10] D. Batenkov and Y. Yomdin, Geometry and Singularities of the Prony Mapping, Journal of Singularities 10, 1--25 (2014). DOI: [10.5427/jsing.2014.10a](https://doi.org/10.5427/jsing.2014.10a). General finite-moment inversion background; the present series-inductance residual criterion is derived explicitly.

[R11] A. Akinshin, G. Goldman and Y. Yomdin, Geometry of error amplification in solving the Prony system with near-colliding nodes, Mathematics of Computation 90, 267--302 (2021). DOI: [10.1090/mcom/3571](https://doi.org/10.1090/mcom/3571). Background on inverse singularities and error amplification; no rate from that observation model is transferred here without proof.

[R12] P. Chunaev and I. Safiullin, Data Fitting by Exponential Sums with Equal Weights, Computational Science -- ICCS 2020. DOI: [10.1007/978-3-030-50417-5_27](https://doi.org/10.1007/978-3-030-50417-5_27). Equal-weight moment inversion background.

[R13] M. Biernacki and J. Krzyż, On the monotonity of certain functionals in the theory of analytic functions, Annales Universitatis Mariae Curie-Skłodowska, Sectio A 9, 135--147 (1955). [Original university archive](https://bc.umcs.pl/Content/30632/PDF/czas4050_9_1955_8.pdf), Lemma 1 on printed p.136. The coefficient-ratio monotonicity principle is classical; the thermal coefficient sequences and boundary classification in Section 15 are derived here.

[R14] NIST Digital Library of Mathematical Functions, Section 4.36, especially equation 4.36.2 (infinite product for the hyperbolic cosine). [Primary formula](https://dlmf.nist.gov/4.36). The logarithmic derivative gives the classical partial-fraction identity used in Section 17; the Josephson inverse consequences are derived in this manuscript.
